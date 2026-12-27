"""Level 1 referee audit (docs/autopilot/EVALUATION.md): one Opus call per accepted task.

The referee sees the instruction, every document, the ledger, the rubric and the solver's memos, and answers the four
audit questions: is each planted issue a real problem, would a correct memo pass every criterion, does a criterion
demand one route, is there an unplanted problem the rubric would punish or ignore. It also rules on every criterion the
solver failed in all its attempts (genuine miss, too strict, broken).

  .venv/bin/python scripts/referee_audit.py configs/pilot_nrp_solver.toml runs/audit_v3 runs/pilot6*_v3 --sample 4

Arguments may be run folders (every task under accepted/) or task folders. Replies are cached per task under <out>/;
<out>/summary.json holds the verdicts. No --sample audits every task given.

--drop removes every criterion the referee rules unfair: an always-failed one ruled too_strict or broken, and any listed
under unfair_criteria (too strict, route-bound or broken) even if the solver passed it sometimes, since a correct memo
can fail it (scripts/drop_criteria.py, no further model calls). It then relabels the task from its stored grades.

--original shows the referee the rubric as it was before any drop (rubric.original.json), to calibrate a new referee
model on criteria already ruled unfair. Use its own <out> folder: the cache does not record which rubric was read.
"""

import argparse
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ltg.config import build_client, load_config  # noqa: E402
from ltg.models import CallLog, ModelError, call_json, render_input  # noqa: E402

# Opus's safeguards refuse some referee prompts every time (s122-m0003, s127-m0003, 2026-12); retrying never helps.
REFUSAL = "safeguards flagged"
MAX_ERRORS = 5  # one task's failed call does not stop the others (2026-12-26); this many stop the run
from drop_criteria import relabel  # noqa: E402

REFEREE = """You audit one generated legal-review task before it is used to train models. You see the partner's
instruction, the matter documents, the answer key (the ledger: facts and planted issues), the grading rubric, and
memos a solver model wrote (with the criteria the grader failed). Answer as a careful senior associate under the
governing law the documents state.

1. For each planted issue: is it a real, still actionable problem for the client, findable where the ledger says?
2. Would a correct, thorough memo by a competent associate pass every criterion? Name any criterion it could fail.
3. Does any criterion demand one particular route, wording or background fact rather than the conclusion?
4. Is there an unplanted problem in the documents that a good memo would raise and the rubric would punish or ignore?
5. For each criterion listed in "always_failed": "genuine_miss" (a correct memo must say it and these memos do not),
   "too_strict" (a sound memo could leave it out or say it differently), or "broken" (the criterion misstates the
   documents or cannot be met).

The task is "clean" only if every issue is real, no criterion is too strict, route-bound or broken, and no unplanted
problem would be punished.

Reply with ONLY a JSON object: {"clean": bool, "issues": [{"id": str, "real": bool, "reason": str}],
"unfair_criteria": [{"id": str, "problem": "too_strict"|"one_route"|"broken", "reason": str}],
"unplanted": [{"description": str, "rubric_effect": "punished"|"ignored"}],
"always_failed": [{"id": str, "verdict": "genuine_miss"|"too_strict"|"broken", "reason": str}],
"summary": str (two or three sentences)}"""


def task_folders(paths: list[str]) -> list[Path]:
    out = []
    for p in map(Path, paths):
        out += sorted(x for x in (p / "accepted").iterdir() if x.is_dir()) if (p / "accepted").is_dir() else [p]
    return out


def always_failed(gates: dict) -> list[str]:
    """Criteria failed in every labelled attempt, over all solver models."""
    sc = next((g for g in gates.get("gates", []) if g["name"] == "solver_check"), None)
    runs = [r for rs in (sc or {}).get("details", {}).get("runs", {}).values() for r in rs]
    if not runs:
        return []
    sets = [set(r.get("failed_criteria", [])) for r in runs]
    return sorted(set.intersection(*sets))


def payload(folder: Path, original: bool = False) -> dict:
    gates = json.loads((folder / "gates.json").read_text())
    first = folder / "rubric.original.json"
    rubric = json.loads((first if original and first.exists() else folder / "rubric.json").read_text())["criteria"]
    ids = {c["id"] for c in rubric}  # labels predate a referee drop: skip criteria no longer in the rubric
    return {
        "instruction": (folder / "instruction.md").read_text(),
        "documents": {p.name: p.read_text() for p in sorted((folder / "docs").glob("*"))},
        "ledger": json.loads((folder / "ledger.json").read_text()),
        "rubric": rubric,
        "memos": {p.stem: p.read_text() for p in sorted((folder / "solver").glob("attempt_*.md"))},
        "always_failed": [i for i in always_failed(gates) if i in ids],
    }


def audit(client, folder: Path, out: Path, original: bool = False) -> dict:
    name = f"{folder.parent.parent.name}/{folder.name}"
    cache = out / folder.parent.parent.name / f"{folder.name}.json"
    if cache.exists():
        got = json.loads(cache.read_text())
    else:
        try:
            got = call_json(client, "referee", REFEREE, render_input(payload(folder, original)))
        except ModelError as e:
            if REFUSAL not in str(e):
                raise
            print(f"{name}: referee refused by safeguards; criteria left as they are")
            got = {"refused": True}  # cached, so a rerun does not call again
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(got, indent=2))
    return {"task": name, **got}


def main(argv: list[str] | None = None, client=None) -> dict:
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("out")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--sample", type=int, help="audit this many tasks, picked at random")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--drop", action="store_true", help="drop criteria the referee rules unfair")
    ap.add_argument("--original", action="store_true", help="audit the rubric as it was before any drop")
    a = ap.parse_args(argv)
    if a.drop and a.original:
        ap.error("--original only calibrates a referee; it cannot be combined with --drop")

    folders = task_folders(a.paths)
    if a.drop:  # an unlabelled task has no memos to judge and nothing to relabel; its verdict would be cached too
        waiting = [f for f in folders if json.loads((f / "task.json").read_text()).get("label_pending")]
        folders = [f for f in folders if f not in waiting]
        if waiting:
            print(f"skipped, still waiting for labels: {', '.join(f.name for f in waiting)}")
    if a.sample and a.sample < len(folders):
        folders = sorted(random.Random(a.seed).sample(folders, a.sample))
    if client is None:
        client = build_client(load_config(a.config), CallLog())
    out = Path(a.out)
    errors: list[ModelError] = []

    def one(folder: Path) -> dict | None:
        if len(errors) >= MAX_ERRORS:  # a usage limit or a dead endpoint: do not call for every task left
            return None
        try:
            return audit(client, folder, out, a.original)
        except ModelError as e:
            print(f"{folder.parent.parent.name}/{folder.name}: {str(e)[:300]}", flush=True)
            errors.append(e)
            return None

    with ThreadPoolExecutor(a.workers) as pool:
        results = list(pool.map(one, folders))
    if errors:  # nothing dropped on part of the verdicts; those already in are cached, so a rerun asks only for the rest
        raise errors[-1]

    verdicts = [v.get("verdict") for r in results for v in r.get("always_failed", [])]
    summary = {
        "tasks": len(results),
        "clean": sum(bool(r.get("clean")) for r in results),
        "refused": [r["task"] for r in results if r.get("refused")],
        "always_failed": {k: verdicts.count(k) for k in ("genuine_miss", "too_strict", "broken")},
        "results": results,
    }
    if a.drop:
        summary["dropped"] = {}
        for f, r in zip(folders, results):
            ids = {c["id"] for c in json.loads((f / "rubric.json").read_text())["criteria"]}  # a rerun skips dropped ones
            bad = {v["id"] for v in r.get("always_failed", []) if v.get("verdict") in ("too_strict", "broken")}
            bad = sorted((bad | {u["id"] for u in r.get("unfair_criteria", [])}) & ids)
            if bad:
                old, new = relabel(f, bad, f"referee_audit --drop {out.name}")
                summary["dropped"][r["task"]] = {"criteria": bad, "before": old, "after": new}
                print(f"{r['task']}: dropped {', '.join(bad)}")
    out.mkdir(parents=True, exist_ok=True)
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"{summary['clean']} of {summary['tasks']} clean; always-failed criteria: {summary['always_failed']}")
    return summary


if __name__ == "__main__":
    main()
