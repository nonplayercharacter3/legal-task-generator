"""M6 training (docs/autopilot/pilot_finetune.md): QLoRA SFT of a Qwen 27B base on an `ltg export` folder.

Runs inside the Job in deploy/nautilus/train-sft.yaml. Reads $DATA/train.jsonl and $DATA/dev.jsonl (never test.jsonl),
trains with loss on the assistant turn (the gold memo) only, thinking off in the chat template, and after each epoch saves the LoRA adapter to
$OUT/epoch<n>/ and the mean dev loss to $OUT/log.jsonl. Every SAVE_STEPS optimizer steps it saves adapter, optimizer and position to
$OUT/state.pt, and a restarted Job goes on from there (an arm A epoch takes about 6 hours).
Setup measured by fit test 3 (2026-12-11): 4-bit NF4 base, LoRA r16 on every language-model linear layer, gradient
checkpointing, batch 1; plain mode fits 32k tokens on one A100 80GB, OFFLOAD=1 (TRL activation offloading) fits 64k.
"""

import contextlib, json, os, random, time
import bitsandbytes, torch, torch.nn.functional as F, transformers
from peft import LoraConfig, get_peft_model, get_peft_model_state_dict, set_peft_model_state_dict
from torch.utils.checkpoint import checkpoint

MODEL, DATA, OUT = os.environ["MODEL"], os.environ["DATA"], os.environ["OUT"]
SEQ, EPOCHS, ACCUM, LR = int(os.environ["SEQ"]), int(os.environ["EPOCHS"]), int(os.environ["ACCUM"]), float(os.environ["LR"])
SAVE_STEPS = int(os.environ.get("SAVE_STEPS", "4"))
OFFLOAD = os.environ.get("OFFLOAD") == "1"
CHUNK = 2048  # memo tokens per piece of the loss
MLP_CHUNK = 8192  # tokens per piece of each MLP
os.makedirs(OUT, exist_ok=True)


def log(**row):
    print(json.dumps(row), flush=True)
    with open(f"{OUT}/log.jsonl", "a") as f:
        f.write(json.dumps(row) + "\n")


# Tokenize first, so a chat-template surprise fails in seconds, before the 54 GB download.
tok = transformers.AutoTokenizer.from_pretrained(MODEL)


def encode(row):
    msgs = row["messages"]
    assert msgs[-1]["role"] == "assistant"
    # Thinking off in the template: the prompt then ends with the empty "<think>\n\n</think>" block and carries no
    # reasoning-effort line, exactly what `handoff_evaluate.py --no-think` sends, and the loss covers the memo alone.
    # Until 2026-12-23 the prompt ended "<think>\n" and the target began "\n</think>", which trained the adapter to
    # close a thinking block it was asked to use (#104, part 2): adapters trained that way are not comparable.
    prompt = tok.apply_chat_template(msgs[:-1], tokenize=False, add_generation_prompt=True, enable_thinking=False)
    full = tok.apply_chat_template(msgs, tokenize=False, enable_thinking=False)
    assert full.startswith(prompt) and prompt.rstrip().endswith("</think>"), (prompt[-200:], full[len(prompt) - 200:len(prompt) + 50])
    # Tokenize the two parts apart, so the prompt tokens are exactly what the model sees at inference.
    p = tok(prompt, add_special_tokens=False)["input_ids"]
    ids = p + tok(full[len(prompt):], add_special_tokens=False)["input_ids"]
    return {"id": row["eval"]["task_id"], "ids": ids, "memo": len(ids) - len(p)}


def load(name):
    rows = [encode(json.loads(line)) for line in open(f"{DATA}/{name}.jsonl")]
    kept = [r for r in rows if len(r["ids"]) <= SEQ]  # never truncate: cutting documents changes the task
    lens = sorted(len(r["ids"]) for r in rows)
    dropped = {r["id"]: len(r["ids"]) for r in rows if len(r["ids"]) > SEQ}
    log(event="data", split=name, rows=len(rows), kept=len(kept), tokens_min=lens[0], tokens_max=lens[-1],
        memo_max=max(r["memo"] for r in rows), total_tokens=sum(lens), dropped=dropped)
    # The longest tasks are the hardest and the closest to LAB (76 of 177 v5 tasks were over 64k): leaving them out
    # is a choice someone makes with DROP_OK=1, not something the cap does quietly.
    if dropped and os.environ.get("DROP_OK") != "1":
        raise SystemExit(f"{len(dropped)} of {len(rows)} {name} tasks are over SEQ={SEQ} (longest {lens[-1]}): raise SEQ or set DROP_OK=1")
    return kept


train, dev = load("train"), load("dev")

q = transformers.BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_use_double_quant=True,
                                    bnb_4bit_compute_dtype=torch.bfloat16, llm_int8_skip_modules=["lm_head", "visual"])
Auto = getattr(transformers, "AutoModelForMultimodalLM", None) or transformers.AutoModelForImageTextToText
t0 = time.time()
model = Auto.from_pretrained(MODEL, quantization_config=q, dtype=torch.bfloat16, device_map={"": 0}, attn_implementation="sdpa")
log(event="loaded", seconds=round(time.time() - t0), gib=round(torch.cuda.memory_allocated() / 2**30, 1))
model.config.use_cache = False
model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})

targets = [n for n, m in model.named_modules() if isinstance(m, (torch.nn.Linear, bitsandbytes.nn.Linear4bit))
           and "visual" not in n and "vision" not in n and not n.endswith("lm_head")]
model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, target_modules=targets))


def chunk_mlp(mlp):
    # peft computes each LoRA output in float32: on the 17,408-wide MLP layers that is two 5.5 GiB blocks at 85k tokens,
    # and arm A's first run (2026-12-26) ran out of memory there after 48 tasks. An MLP treats every token alone, so
    # running it piece by piece gives the same result.
    whole = mlp.forward
    mlp.forward = lambda x: torch.cat([whole(piece) for piece in x.split(MLP_CHUNK, dim=1)], dim=1)


for n, m in model.named_modules():
    if n.endswith(".mlp") and "visual" not in n:
        chunk_mlp(m)
model.train()  # from_pretrained returns eval mode, where gradient checkpointing is silently skipped
opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=LR)
state = {"epoch": 1, "losses": [], "ids": [r["id"] for r in train]}
if os.path.exists(f"{OUT}/state.pt"):
    state = torch.load(f"{OUT}/state.pt", map_location="cpu")
    if state["ids"] != [r["id"] for r in train]:
        raise SystemExit(f"{OUT} was trained on other tasks: use a new OUT")
    set_peft_model_state_dict(model, state.pop("adapter"))
    opt.load_state_dict(state.pop("opt"))
elif os.path.exists(f"{OUT}/epoch1"):
    raise SystemExit(f"{OUT} holds epochs but no state.pt to resume from: use a new OUT")
log(event="model", epoch=state["epoch"], resumed_after_rows=len(state["losses"]), training=model.training,
    checkpointing=model.is_gradient_checkpointing)


def save(epoch, losses):
    # Written beside and renamed, so a pod killed while saving leaves the state before it intact.
    torch.save({"epoch": epoch, "losses": losses, "ids": state["ids"], "adapter": get_peft_model_state_dict(model),
                "opt": opt.state_dict()}, f"{OUT}/state.tmp")
    os.replace(f"{OUT}/state.tmp", f"{OUT}/state.pt")


def memo_loss(r):
    ids = torch.tensor([r["ids"]], device="cuda")
    # The memo's float32 logits over the 248k vocabulary took 7.6 GiB in one piece (fit test 4, out of memory), so the
    # loss runs in chunks that are recomputed in backward. fit-test.yaml checks it equals the one-piece loss.
    base = model.get_base_model()  # LoRA layers sit inside it
    hidden = base.model(input_ids=ids, use_cache=False).last_hidden_state[0, -r["memo"] - 1:-1]
    part = lambda h, y: F.cross_entropy(base.lm_head(h).float(), y, reduction="sum")
    return sum(checkpoint(part, h, y, use_reentrant=False)
               for h, y in zip(hidden.split(CHUNK), ids[0, -r["memo"]:].split(CHUNK))) / r["memo"]


def offload():
    if not OFFLOAD:
        return contextlib.nullcontext()
    from trl.models.activation_offloading import get_act_offloading_ctx_manager
    return get_act_offloading_ctx_manager(model)


# The linear-attention kernels are tuned on their first backward, and trying the variants makes the CUDA driver reserve
# gigabytes of stack: at 92k tokens that ran out of memory (fit test 6). The tuning does not depend on length, so do it
# on a short piece while the GPU is empty. No optimizer step, the gradients are thrown away.
memo_loss({"ids": train[0]["ids"][:4096], "memo": 1024}).backward()
opt.zero_grad(set_to_none=True)
torch.cuda.empty_cache()
# The longest task once, gradients thrown away: if it does not fit, the Job stops in minutes, not hours into an epoch.
with offload():
    memo_loss(max(train, key=lambda r: len(r["ids"]))).backward()
opt.zero_grad(set_to_none=True)
log(event="fit", peak_gib=round(torch.cuda.max_memory_allocated() / 2**30, 1),
    gpu_used_gib=round((lambda free, total: total - free)(*torch.cuda.mem_get_info()) / 2**30, 1))
torch.cuda.empty_cache()

for epoch in range(state["epoch"], EPOCHS + 1):
    order = train[:]
    random.Random(epoch).shuffle(order)
    t, tokens, losses = time.time(), 0, state["losses"] if epoch == state["epoch"] else []
    for i, r in enumerate(order[len(losses):], len(losses) + 1):
        with offload():
            loss = memo_loss(r)
            (loss / ACCUM).backward()
        losses.append(loss.item())
        tokens += len(r["ids"])
        if i % ACCUM == 0 or i == len(order):
            opt.step()
            opt.zero_grad(set_to_none=True)
            log(event="step", epoch=epoch, rows=i, train_loss=round(sum(losses[-ACCUM:]) / len(losses[-ACCUM:]), 4),
                tokens_per_s=round(tokens / (time.time() - t)), peak_gib=round(torch.cuda.max_memory_allocated() / 2**30, 1))
            if i % (ACCUM * SAVE_STEPS) == 0 or i == len(order):
                save(epoch, losses)
    with torch.no_grad():
        dev_loss = sum(memo_loss(r).item() for r in dev) / len(dev)
    model.save_pretrained(f"{OUT}/epoch{epoch}")
    log(event="epoch", epoch=epoch, train_loss=round(sum(losses) / len(losses), 4), dev_loss=round(dev_loss, 4),
        minutes=round((time.time() - t) / 60, 1))
    save(epoch + 1, [])

epochs = [json.loads(line) for line in open(f"{OUT}/log.jsonl") if '"event": "epoch"' in line]
best = min(epochs, key=lambda e: e["dev_loss"])
log(event="done", best_epoch=best["epoch"], best_dev_loss=best["dev_loss"])
