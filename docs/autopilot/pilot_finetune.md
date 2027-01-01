# M6 plan: usefulness pilot fine-tune (EVALUATION.md level 4)

Written 2026-11-27 by the autopilot, before anything runs; model changed to Qwen 27B on 2026-12-07 (Sirui She: the lab
trains Qwen 27B, so the pilot should measure that model). Nothing here has run yet.

## Question
Does supervised fine-tuning on our tasks move Qwen 27B's LAB score (the model the lab will train), and does the hardened generator (v3,
or whichever version passes M4) help more than v1?

## Model
Qwen3.8-27B, the same model as `qwen3-small` (our labeller and the M3 baseline), trained from its bf16 weights.
Measured before training with the same serving and settings as after: base and adapter on the same vLLM pod, same
`reasoning_effort` as M3 ("low"). M3's NRP numbers are a cross-check for the base model, not the "before" score,
because NRP's hosted copy may differ in quantization or settings.

**Fallback:** Qwen3-4B (instruct, thinking off) as a proxy, only if 27B is blocked as below. Record which ran and why.

## Data
- **Arm A (hardened):** the train split of the passing version, at least 150 tasks, from `build_handoff.py`'s
  `data/train.jsonl` (system, user = instruction plus every document, assistant = gold memo). Not available yet:
  about 10 v3 tasks exist on 2026-11-27, so arm A waits for M5.
- **Arm B (control, v1):** the same number of v1 tasks (87 exist; use all if arm A has fewer than 150 when it runs).
  Arm B can run first: it tests the whole pipeline (Job, training, serving the adapter, both graders) on data that
  exists now, so arm A only has to swap the data file.
- Dev split for early stopping; our test split and the LAB sample are never trained on.

## Context length (the main technical risk)
v3 and later user turns are 31,600 to 43,800 words, about 45k to 62k tokens at 1.4 tokens per word, plus a memo of a
few thousand. Check the 27B model card's native context first; if it is under 64k, use YaRN as below (Qwen3-4B, the
fallback, is 32k native, 128k with YaRN). So:
- train with YaRN factor 4 (`rope_scaling = {type: yarn, factor: 4, original_max_position_embeddings: 32768}`) and a
  64k sequence cap, gradient checkpointing and flash attention; serve with the same rope setting;
- v1 tasks (about 22k tokens) fit natively, so arm B also tells whether YaRN itself costs score (compare arm B's
  base model with and without YaRN on our test split, one extra cheap eval).
- Memory at 64k on 27B: base weights in 4-bit (QLoRA, about 15 GB), gradient checkpointing, flash attention, and
  logits only for the assistant turn (or a fused linear cross-entropy such as Liger's): full-sequence logits alone are
  about 64k x 152k vocabulary, tens of GB.
- Fit order, each step only after a measured run of the one before: (1) QLoRA on 1 A100 80GB at batch 1;
  (2) QLoRA sharded over 2 A100s (FSDP) or sequence parallelism; (3) the Qwen3-4B fallback. Never shorten the
  documents (that changes the task).

**Measured 2026-12-11 (fit test 3, `deploy/nautilus/fit-test.yaml`):** QLoRA r16 on Qwen3.8-27B, one A100 80GB,
batch 1, gradient checkpointing, loss on the last 4,096 tokens: 16k 43.5 GiB (18 s per step), 32k 58.5 GiB (39 s),
64k out of memory in plain mode, 64k with TRL activation offloading 59.4 GiB (91 s, 112Gi pod RAM). Step 1 of the fit
order holds: one GPU, plain at 32k (arm B, v1 tasks up to about 25k tokens), offload at 64k (arm A). Native context is
262k, so no YaRN.

**Measured 2026-12-23 (fit test 5, solver format, memo of 8,192 tokens, loss in chunks of 2,048, expandable segments):**
the chunked loss equals the one-piece loss (12.9655 both). With offloading, 81,920 tokens fit (64.8 GiB peak, 118 s for
the second step); 98,304 ran out (6.38 GiB asked, 5.79 free). Real token counts in the solver format: v5 (198 tasks)
longest 91,217, 20 over 81,920, none over 92,160; arm B (78 v1 tasks) longest 34,057, so it trains at 36,864 in plain
mode. Fit test 6 ran out of memory at 92,160 while tuning the attention kernels, not on the task itself; fit test 7 tuned them on a short backward first (PR #113).

**Measured 2026-12-23 (fit test 7):** 92,160 tokens fit with offloading (70.6 GiB peak, 157 s for the second step); 94,208 ran
out (6.11 GiB asked, 5.55 free), and so did 98,304 with autocast. So arm A trains at 92,160 on one A100, without autocast,
and keeps every v5 task (250 counted on 2026-12-24, longest 91,165). At about 110 s a task, an epoch of 188 tasks takes about
6 hours (an estimate), so the Job saves its state about every hour and has a 48-hour deadline (PR #117).

**Arm B retrained on the solver format (2026-12-23):** 63 train tasks, 3 epochs of about 30 minutes, 51.2 GiB peak. Train loss
0.850, 0.767, 0.700; dev loss 0.779, 0.747, 0.736. Epoch 3 is used (`/cache/ltg-sft/arm-b-v1-solver/epoch3`).

**Arm C lengths (2026-12-29):** on the first 8 train and dev tasks the thorough memos are 12,800 to 15,700 tokens and add 7,300 to 11,400 a task. Applied to
all 235 tasks, the longest would be about 100k to 103k, with 16 to 25 over 92,160. Since PR #124 arm A's longest task (91,159) took 61.9 GiB instead of
about 70, so fit test 8 tries 98,304, 104,448 and 108,544 tokens with a 16,384-token memo (PR #133). Result
(2026-12-31): 98,304 fits (67.4 GiB peak, 154 s for the second step), 104,448 fits (72.1 GiB, 167 s), and at 108,544 the pod was killed for using more than its
160Gi of CPU memory. So arm C trains at 104,448. Counted on the 96 thorough train and dev tasks finished by then: longest 91,946, longest memo 16,550,
5,794 to 11,407 tokens added a task; the longest task still to be rewritten (91,160 now) should end under about 103,000, so none is dropped.
Final count (2027-01-01) on the 189 train and 30 dev tasks arm C trains on: longest 101,471, longest memo 17,429, 15 tasks over 92,160, none over 104,448. Arm A had 204 and 31;
the 16 missing ones have no passed thorough version. Job submitted 2027-01-01 03:30 on commit eb61d63.

## Method
QLoRA SFT (4-bit NF4 base, bf16 compute; rank 16, alpha 32, all linear layers), loss on the assistant turn only, learning rate 1e-4, 3 epochs,
batch 1 with gradient accumulation 8, keep the checkpoint with the lowest dev loss. `transformers` + `peft` + `trl`,
`bitsandbytes`; pinned versions, installed in the Job's start command.

## Compute (NRP rules in PROMPT.md)
- Read https://nrp.ai/llms.txt before writing any YAML, and follow it.
- Training: one Kubernetes **Job**, 1 A100 80GB (2 if the fit order says so), requests from a first measured run
  (start: 8 CPU, 64Gi; the 27B bf16 weights, about 54 GB, are quantized on load), limits
  within 20% of requests, no `sleep` anywhere, the script ends when training ends. Base weights and outputs on PVC
  `ltg-hf-cache`; save a checkpoint to the PVC every 30 minutes so a preempted Job resumes. Check GPU use stays above 40% (`nvidia-smi` in the pod) in the first 10 minutes; if it does not,
  stop and fix before going on.
- Evaluation: the vLLM pod from `deploy/nautilus/vllm-qwen.yaml` with the base model and `--enable-lora`, serving base
  and adapter at once, deleted as soon as the evals end (and after 30 idle minutes at most).
  Ready since PR #82 (2026-12-11): the pod loads an adapter from the PVC at run time (vLLM 0.30 supports LoRA on
  Qwen3.5's linear-attention projections, so no merge step); `handoff_evaluate.py --endpoint` generates (a)'s memos
  there. Adapters train on the bf16 base and are served on the FP8 base, the same base the base-model eval uses.
- Expected (27B, rough, to be replaced by the first measured run): arm A about 12 to 20 hours (150 tasks x about 50k
  tokens x 3 epochs, about 22M tokens, QLoRA on one A100); arm B (87 v1 tasks x about 22k tokens) about 3 to 6 hours.
  Evaluation about 3 to 5 hours per model (27B is slower to serve than 4B). Total about 3 to 4 days of wall time with
  queueing, 3 models (base, B, A).

## Measures (before and after, same settings)
- (a) our test split through `grade/evaluate.py` (frozen grader, greedy, 12k new tokens): all-pass and item rate.
  About 30 tasks, one judge call per criterion (about 300 calls per model).
- (b) the 20 contracts and corporate-ma tasks of the frozen LAB sample (`docs/autopilot/lab_sample.md`) through LAB's
  harness (`scripts/lab_run.py`, the vLLM backend from PR #35);
- (c) its 10 other tasks, to catch the model getting worse outside contract review.
- (b) plus (c) cost about 1,750 judge calls per model (M3's last pass), so 3 models are about 5,300 Opus calls: grade
  in daytime chunks of about 8 tasks, never alongside a generation batch (one heavy Opus job at a time).

## Arm B result, measure (a) (2026-12-11)
Arm B test split (9 v1 tasks, 122 criteria), same vLLM pod, greedy, 12k new tokens, thinking off for both
(`--no-think`), Opus judge, 244 calls, 0 grading errors (`runs/m6/a_<model>.json`, not committed):

| model | all-pass | items | memo words (median) |
|---|---|---|---|
| base `qwen3.8-27b` | 0 of 9 | 90 of 122 (73.8%) | about 2,000 |
| `arm-b-v1` (epoch 3) | 4 of 9 (44%, stderr 17) | 115 of 122 (94.3%) | about 3,000 |

The adapter did not get worse on any task's item count and gained on 6 of 9. Caveat: in this one-shot, thinking-off
format the base is handicapped. The same 9 tasks' stored labels (agentic solver, reasoning "low", 3 attempts each) have
a mean pass rate of 0.52, so the base model, used the way the labeller uses it, solves about 4.7 of 9. Measure (a) shows
the pipeline works end to end (Job, adapter, serving, grader) and that the adapter learned the memo format; whether it
learned skill is for (b), LAB's agentic harness, where both models run the same way.

Base for (b)+(c): M3's tag `s1` scores (NRP `qwen3-small`, the same checkpoint as the pod's base, same harness,
reasoning "low", same judge), so only the adapter is run (tag `m6b`, `runs/m6/eval_b.sh`, chunks of 8). This saves
about 1,750 Opus calls; if the adapter's change is borderline, re-run the base on the pod to rule out a serving gap.

## Arm B result, measures (b) and (c) (2026-12-25)
All 30 frozen LAB tasks, adapter `arm-b-v1-solver` epoch 3 (tag `m6b2`) against the base's M3 scores (tag `s1`), one run per task, same harness and Opus
judge, 0 grading errors on either side. Intervals are 95% bootstraps over tasks.

| set | tasks | base criteria | adapter criteria | change (points) | all-pass, base and adapter |
|---|---|---|---|---|---|
| (b) contracts and corporate-ma | 20 | 1132 of 1255 (90.2%) | 1121 (89.3%) | -0.9 (-9.2 to 6.5) | 3 and 4 |
| (c) other areas | 10 | 528 of 672 (78.6%) | 586 (87.2%) | +8.6 (-2.0 to 30.1) | 0 and 0 |
| all | 30 | 1660 of 1927 (86.1%) | 1707 (88.6%) | +2.4 (-4.7 to 11.4) | 3 and 4 |

**No measurable change.** The large differences come from runs that left no output file: 3 for the base (one at the 60-turn cap, two that stopped
after 7 and 14 turns) and 1 for the adapter (at the cap). Without those 4 tasks the change is -0.5 points over 26 tasks. Fewer empty runs
(1 against 3) may be chance: each task was run once.

Limits: the base ran on NRP's endpoint and the adapter on our pod, so a serving gap is not ruled out. One adapter task
(`employment-agreement-playbook-escalation/scenario-01`) ended on a context overflow and its existing output was graded.
Arm B is the control (63 v1 tasks); this says nothing yet about v5, which arm A tests.

## Arm A result, measure (a) (2026-12-27)
Arm A is `arm-a-v5`: 204 v5 train tasks, 3 epochs, dev loss 0.726, 0.695, 0.695 (epoch 3 is lowest by 0.0007 and is used). The 33 v5 test tasks (none in
the train split), 368 criteria, base and adapter on the same vLLM pod, greedy, 12k new tokens, thinking off for both, Opus judge, one run per task.

| model | all-pass | items | issue items | fact items | negative items | format items |
|---|---|---|---|---|---|---|
| base `qwen3.8-27b` | 1 of 33 (3%) | 250 of 368 (67.9%) | 65 of 159 | 13 of 33 | 127 of 131 | 45 of 45 |
| `arm-a-v5` (epoch 3) | 21 of 33 (64%, stderr 8) | 351 of 368 (95.4%) | 144 of 159 | 32 of 33 | 130 of 131 | 45 of 45 |

The change in items is +27.4 points (95% bootstrap over tasks 22.9 to 32.1). The adapter passed more items than the base on 32 of 33 tasks and the same
number on one. The gain is in finding the planted issues, not in the layout: the base already passed every format item.

The base is weaker in this one-shot format with thinking off. The fairer reference is the stored labels (base model, agentic, reasoning "low", 3 attempts):
they add up to about 9 of 33. The adapter's 21 is well above that, and it solved 9 of the 17 tasks that no labelling attempt solved.

Limits: the test tasks come from the same generator as the training tasks, and the training memos were written by the model that judges (Opus). So this
shows the adapter learned to do our tasks. Whether that carries over is for (b) and (c) on LAB. Arm B was not run on these 33 tasks.

## Arm A result, measures (b) and (c) (2026-12-29)
All 30 frozen LAB tasks, adapter `arm-a-v5` epoch 3 (tag `m6a`) against the base's M3 scores (tag `s1`), one run per task, same harness and Opus judge,
0 grading errors on either side. Intervals are 95% bootstraps over tasks.

| set | tasks | base criteria | adapter criteria | change (points) | all-pass, base and adapter |
|---|---|---|---|---|---|
| (b) contracts and corporate-ma | 20 | 1132 of 1255 (90.2%) | 1162 (92.6%) | +2.4 (-1.7 to 9.9) | 3 and 2 |
| (c) other areas | 10 | 528 of 672 (78.6%) | 584 (86.9%) | +8.3 (-1.8 to 29.1) | 0 and 0 |
| all | 30 | 1660 of 1927 (86.1%) | 1746 (90.6%) | +4.5 (-1.0 to 12.9) | 3 and 2 |
| all, where both left a file | 27 | 1660 of 1820 (91.2%) | 1648 (90.5%) | -0.7 (-1.9 to 0.6) | 3 and 2 |

**No measurable change in the quality of the work.** The whole gain comes from 3 tasks where the base left no output file and the adapter did (the
adapter always did). That may be a real effect or chance: each task was run once, and arm B, trained on easier tasks, showed the same pattern.
On the 27 tasks both finished, the adapter's deliverables are shorter on 24 (median 9,628 words to 7,622) and it fails 172 criteria against 160. By the
rule in EVALUATION.md ("shortens the deliverable") arm A is a fail, though our own test split went from 1 to 21 of 33. This is why M9 writes longer
reference answers and larger checklists.

Failed criteria by kind on those 27 tasks, sorted by DeepSeek from the judge's reasons (a rough sort by one model, not checked by hand):

| model | missed the point | shallow | detail absent | wrong | form | total |
|---|---|---|---|---|---|---|
| base | 55 | 49 | 24 | 25 | 7 | 160 |
| `arm-a-v5` | 42 | 58 | 39 | 26 | 7 | 172 |

The adapter misses fewer points outright, but treats more of them thinly. This fits the shorter deliverables, and it is what the M9 answers aim at.

Also found on 2026-12-29: 59 of the 204 training memos used words from our answer key ("distractor", "planted issue"). The adapter repeated them in 2 of its
33 answers on our test split and in none on LAB. Fixed for the M9 answers (PR #132). Same limit as arm B: the base ran on NRP, the adapter on our pod.

## Reading the result
As in EVALUATION.md level 4: (a) and (b) up with (c) not down more than 2 points means useful; (a) up and (b) flat
means the model learned our format, not LAB's skill; (a) flat means check training first. With 20 LAB tasks a change
under about 10 all-pass points is noise: report item rates and bootstrap intervals, as M3 did.

## Order
1. Arm B now-ish (after the current generation batch, so the judge does not compete): base-model evals (a, b, c),
   train on v1, re-eval. This proves the pipeline.
   Before training, a 10-minute fit test: one 64k-token step on the Job's GPU, peak memory recorded here; walk the fit
   order above until one fits.
2. Arm A once M5 has 150 train tasks of the passing version: train, eval.
3. Write the result into `docs/research/` and STATE.md; if the cluster cannot schedule the Job within two days of
   trying, record that and open a `needs-sirui` issue.
