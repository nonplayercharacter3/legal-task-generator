"""Export tasks as JSONL training data, one file per split, optionally one difficulty band of one model.

Each line: `messages` (system, user = instruction plus every document, assistant = gold memo) for supervised
fine-tuning (`fmt="solver"`: the user turn is the agentic solver's own memo prompt after it has read every page), and `eval` (task metadata, rubric and difficulty labels) so reward-based training can grade a response.
The ledger, the planted issues, judge hints and the flawed answer are never written: they would leak the answers.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import prompts
from .solver import memo_input, read_all
from .splits import assign_split

SPLITS = ("train", "dev", "test")


def _settings(run_dir: Path) -> dict:
    try:
        return json.loads((run_dir / "settings.json").read_text())
    except (OSError, ValueError):
        return {}


def _solver_model(settings: dict) -> str:
    b = settings.get("backend", {})
    return b.get("roles", {}).get("solver", {}).get("model") or b.get("models", {}).get("solver") or b.get("default_model") or b.get("kind", "")


def difficulty(task: dict, settings: dict) -> list[dict]:
    """The task's labels; a task.json written before labels existed gets one from its pass rate and run settings."""
    if task.get("difficulty"):
        return task["difficulty"]
    rate, attempts = task.get("solver_pass_rate"), settings.get("gates", {}).get("solver_attempts", 3)
    if rate is None:
        return []
    return [{"model": _solver_model(settings), "attempts": attempts, "passes": round(rate * attempts), "pass_rate": rate}]


def task_id(matter: Path) -> str:
    """`<run folder name>/<matter id>`: matter ids come from the seed, so two runs with one seed share them (s9-m0003
    was drafted by both pilot9_haiku and pilot9_nrp). The split stays per matter id, so such drafts never straddle splits."""
    return f"{matter.parent.parent.resolve().name}/{matter.name}"


def parse_ratios(text: str) -> dict[str, float]:
    """`"0.7,0.15,0.15"` -> {"train": 0.7, "dev": 0.15, "test": 0.15}; three non-negative numbers summing to 1."""
    try:
        vals = [float(v) for v in text.split(",")]
    except ValueError:
        raise ValueError(f"--ratios takes three numbers TRAIN,DEV,TEST, not {text!r}") from None
    if len(vals) != 3 or min(vals) < 0 or abs(sum(vals) - 1) > 1e-6:
        raise ValueError(f"--ratios takes three non-negative numbers TRAIN,DEV,TEST summing to 1, not {text!r}")
    return dict(zip(SPLITS, vals))


_WHO_WHEN = re.compile(r"^[|\s*]*(to|from|date)\b[*\s]*:", re.I)


def training_memo(gold: str) -> str:
    """The gold memo without its To, From and Date header lines: 168 of 177 v5 memos carry "[Associate]" or
    "[Supervising Partner]" there, and the date is the day the generator ran, which a model trained on the memo would
    learn to write. answers.json keeps the memo as written."""
    lines = gold.splitlines()
    body = next((i for i, ln in enumerate(lines) if ln.startswith("## ") or ln.strip() == "---"), len(lines))
    return "\n".join([ln for ln in lines[:body] if not _WHO_WHEN.match(ln)] + lines[body:])


FORMATS = ("plain", "solver")


def is_deep(matter: Path) -> bool:
    f = matter / "deep.json"
    return f.exists() and json.loads(f.read_text())["ok"]


def example(matter: Path, labels: list[dict], split: str | None = None, fmt: str = "plain", deep: bool = False) -> dict:
    task = json.loads((matter / "task.json").read_text())
    x = ".deep" if deep else ""
    instruction = (matter / "instruction.deep.md").read_text(encoding="utf-8").rstrip() if deep else task["instruction"]
    if fmt == "solver":
        # What `ltg label` sends when the solver writes its memo: same system prompt, same JSON transcript, the
        # documents in the order and page size the labeller used. The plain format pastes the folder in one block,
        # which no evaluation of ours or LAB's does (#104, part 2).
        done = matter / "stages_done.json"
        names = json.loads(done.read_text())["docs"] if done.exists() else sorted(task["documents"])
        folder = {n: (matter / "docs" / n).read_text(encoding="utf-8") for n in names}
        page_chars = _settings(matter.parent.parent).get("gates", {}).get("solver_page_chars", 6000)
        user = memo_input(instruction, folder, read_all(folder, page_chars))
    else:
        docs = "\n\n".join(f"### {name}\n\n{(matter / 'docs' / name).read_text()}" for name in sorted(task["documents"]))
        user = f"{instruction}\n\n## Documents\n\n{docs}"
    criteria = json.loads((matter / f"rubric{x}.json").read_text())["criteria"]
    return {
        "messages": [
            {"role": "system", "content": prompts.SOLVER_WRITE},
            {"role": "user", "content": user},
            {"role": "assistant", "content": training_memo(json.loads((matter / f"answers{x}.json").read_text())["gold"])},
        ],
        "eval": {
            "task_id": task_id(matter),
            "matter_id": task["task_id"],
            "split": split or task["split"],
            "practice_area": task["practice_area"],
            "agreement_type": task["agreement_type"],
            "jurisdiction": task["jurisdiction"],
            "rubric": [{"id": c["id"], "kind": c["kind"], "text": c["text"]} for c in criteria],
            "difficulty": [] if deep else labels,  # the labels are on the task's own instruction and rubric
        },
    }


def export(runs: list[str], out: str, model: str | None = None, min_pass: float = 0.0, max_pass: float = 1.0,
           include_unsolved: bool = False, include_held: bool = False, include_pending: bool = False,
           ratios: dict[str, float] | None = None, fmt: str = "plain", deep: bool = False) -> dict:
    """Write <out>/{train,dev,test}.jsonl from every matter folder holding a task.json (accepted, or relabelled
    under rejected/). A task held by a person (`hold: {"reason", "by"}` in task.json) is left out unless
    `include_held`, and one still waiting for `ltg label` (`label_pending`: no label, no leak probe) unless
    `include_pending`. With `model`, keep only tasks that model labelled with min_pass <= pass_rate <= max_pass.
    With `deep`, use the thorough version scripts/deepen_tasks.py wrote beside the task (instruction, rubric, gold) and
    leave out tasks without one whose checks passed; the filters still read the task's own labels.
    With `ratios` ({"train", "dev", "test"}), each task's split is assigned again from its matter id and its run's
    salt, ignoring the stored one: hashing keeps it deterministic, stable when tasks join, and twin drafts of one matter
    id in the same split. Returns counts per split, the task ids dropped as duplicates (two run folders with one name),
    how many the filters left out, and how many tasks `moved` split under `ratios`."""
    found: dict[str, list[Path]] = {}
    for r in runs:
        for m in sorted(Path(r).glob("*/*/task.json")):
            found.setdefault(task_id(m.parent), []).append(m.parent)
    dupes = sorted(k for k, v in found.items() if len(v) > 1)
    lines: dict[str, list[str]] = {s: [] for s in SPLITS}
    skipped = {"held": 0, "pending": 0, "unsolved": 0, "outside_band": 0}
    if deep:
        skipped["not_deep"] = 0
    moved = 0
    for tid, (matter, *rest) in sorted(found.items()):
        if rest:
            continue
        task = json.loads((matter / "task.json").read_text())
        settings = _settings(matter.parent.parent)
        labels = difficulty(task, settings)
        if task.get("hold") and not include_held:
            skipped["held"] += 1
            continue
        if task.get("label_pending") and not include_pending:
            skipped["pending"] += 1
            continue
        if task.get("unsolved") and not include_unsolved:
            skipped["unsolved"] += 1
            continue
        if model is not None:
            mine = [d for d in labels if d["model"] == model]
            if not mine or not min_pass <= mine[0]["pass_rate"] <= max_pass:
                skipped["outside_band"] += 1
                continue
        if deep and not is_deep(matter):
            skipped["not_deep"] += 1
            continue
        split = None
        if ratios is not None:
            split = assign_split(task["task_id"], ratios, settings.get("splits", {}).get("salt", "ltg-v0"))
            moved += split != task["split"]
        ex = example(matter, labels, split, fmt, deep)
        lines[ex["eval"]["split"]].append(json.dumps(ex, ensure_ascii=False))
    Path(out).mkdir(parents=True, exist_ok=True)
    for s, ls in lines.items():
        (Path(out) / f"{s}.jsonl").write_text("".join(l + "\n" for l in ls), encoding="utf-8")
    return {"counts": {s: len(ls) for s, ls in lines.items()}, "duplicates": {k: [str(p) for p in found[k]] for k in dupes}, "skipped": skipped, "moved": moved}
