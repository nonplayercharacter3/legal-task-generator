"""Thorough answers and larger checklists on existing tasks (PROMPT.md M9), without touching the task's own files.

For each task folder: an Opus call adds "detail" criteria from the ledger and documents (target 30 or more criteria in
all), the answer writer rewrites gold and flawed as complete work product, and the judge tests the result: a detail
criterion the new gold fails is dropped, and so is one the flawed answer fails although it belongs to another issue or
a fact; the flawed answer may fail only criteria of the issue it omits. The stored
solver memos are then graded on the larger checklist. With --referee-config a model from another family rules on every
detail ("must", "optional", "broken") and only "must" stays: the gold is written with the rubric in view, so it cannot
show that a detail is too much to ask (first 9 tasks, 2026-12-28: DeepSeek ruled 109 of 260 optional). Writes
rubric.deep.json, answers.deep.json, instruction.deep.md (the instruction plus one fixed sentence asking for the depth
the details grade) and deep.json (the checks and grades) beside the task's files, which stay as they are.

  .venv/bin/python scripts/deepen_tasks.py configs/pilot_generate_v5.toml --referee-config configs/referee_nrp.toml \
      runs/pilot109_v5/accepted/s109-m0001 ...
"""

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ltg import prompts  # noqa: E402
from ltg.batch import limit_wait  # noqa: E402
from ltg.config import build_client, load_config  # noqa: E402
from ltg.models import CallLog, call_json, call_text, render_input  # noqa: E402
from ltg.schema import Rubric  # noqa: E402
from ltg.stages import judge_with_reasons, unmarked  # noqa: E402

# Words only someone who has seen the answer key would write ("planted in spring" is a seed company's word, so not alone).
KEY_WORDS = re.compile(r"\bdistractors?\b|\bplanted (?:issue|defect|error|problem)s?\b|\banswer key\b|\brubric\b", re.I)

DETAIL_WRITER = """You extend the grading rubric of a legal agent task. The rubric is graded all-pass and each criterion is
judged from the response alone. You receive the answer key (ledger: facts and planted issues), the instruction, the
documents and the existing rubric, which has one criterion per issue plus a few fact, format and negative criteria.

Add criteria of kind "detail": single points a complete, careful piece of work on this matter states, which the
existing criteria do not already require. A partner checking the work line by line would look for each of them.
Write 3 to 5 for each issue and at most 4 for the matter, fewer where the rules below leave fewer:
- for each issue (source = the issue id): the operative provision it turns on, named by document and section; each
  figure, date, period or threshold the conclusion depends on, as the documents state it; the result of each
  calculation the conclusion depends on (a date counted out, an amount, a percentage), with the result stated; the
  practical consequence for the client in this matter's own terms; and at most one on the fix, only when the ledger's
  `expected_finding` names one.
- for the matter (source = a fact id): key terms a complete review states because the advice rests on them.
Rules:
- One point per criterion, checkable as present or absent. Never two points joined by "and".
- Only what the documents themselves state or what follows from them by counting or arithmetic. Never anything found
  only in the ledger. Never a point the ledger hedges ("may", "could").
- Never demand one legal argument where another sound argument reaches the same conclusion; details are facts,
  figures, provisions and consequences, not routes.
- Test each point: take it out of a memo that finds the issue. If the conclusion, its size and the advice still stand,
  leave the point out. That excludes a precedence or definitions clause that only confirms the conclusion, a list of
  what a definition or schedule contains, and background such as a general cap or whether a letter of intent binds.
- Word a fix by the problem it must solve, so that any sound route passes ("recommends a change that lets the client
  recover losses found after the escrow ends"), never as one particular amendment, clause or drafting choice.
- Never repeat an existing criterion or another detail in different words.
- A response that misses an issue entirely must still be able to pass every detail whose source is another issue or
  a fact.
For each give `hints`: 1 to 3 short phrases a passing response would very likely contain.

Reply with ONLY a JSON object: {"criteria": [{"id": "D1", "text": str, "kind": "detail", "source": str, "hints": [str]}]}"""

THOROUGH = """

This reference answer is also what models are trained to write, so it is complete work product, not a summary. For
every issue: cite the operative words with document and section, walk through how the provisions work together, show
every calculation with its numbers, state the consequence for the client in this matter, and give a specific fix with
proposed wording. Also state the deal terms the advice rests on, which document controls where they differ, the points
that were checked and are not problems and why, and the next steps in order of urgency. Use headings and, where it
helps, a table. Length follows completeness: usually 6,000 to 9,000 words. Never pad or repeat."""


DETAIL_REFEREE = """You check extra grading criteria added to a legal review task. The rubric is all-pass: a response fails
the task if it misses any one criterion. You see the partner's instruction, the documents, the answer key and the added
"detail" criteria. For each criterion decide, as a careful senior associate:
- "must": any complete, correct piece of work answering this instruction states this point; leaving it out is a real gap.
- "optional": a correct and thorough answer could reasonably leave it out, state it at a different level of precision,
  or reach the same advice another way. This includes a criterion that accepts only one particular fix where another
  would protect the client as well, and a clause that only confirms a conclusion which stands without it.
- "broken": it misstates the documents, depends on something the documents do not say, or cannot be judged from a response.
Be strict about "must": when in doubt, "optional".
Reply with ONLY a JSON object: {"verdicts": [{"id": str, "verdict": "must"|"optional"|"broken", "reason": str}]}"""

# Appended to the instruction, the same words for every task, so the details grade only what was asked for.
DEPTH = ("\n\nBe complete. For each point give the provision (document and section), the figures and dates it turns on "
         "with any calculation worked out, what it means for the client, and the change you recommend.\n")


def deepen(client, folder: Path, referee=None) -> dict:
    out = folder / "deep.json"
    if out.exists():
        return json.loads(out.read_text())
    ledger = json.loads((folder / "ledger.json").read_text())
    instruction = (folder / "instruction.md").read_text()
    docs = {p.name: p.read_text() for p in sorted((folder / "docs").glob("*"))}
    old = json.loads((folder / "rubric.json").read_text())
    omit = json.loads((folder / "answers.json").read_text())["flawed_omits"]
    base = {"ledger": ledger, "instruction": instruction, "documents": [{"filename": f, "content": c} for f, c in docs.items()]}

    added = call_json(client, "rubric_writer", DETAIL_WRITER, render_input({**base, "rubric": old})).get("criteria", [])
    ids = {i["id"] for i in ledger["issues"]} | {f["id"] for f in ledger["facts"]}
    added = [{"id": f"D{n}", "text": c["text"], "kind": "detail", "source": c.get("source"), "hints": c.get("hints", [])}
             for n, c in enumerate((c for c in added if c.get("text") and c.get("source") in ids), 1)]
    instruction = instruction.rstrip() + DEPTH
    base["instruction"] = instruction
    ruled = {}
    if referee:
        got = call_json(referee, "referee", DETAIL_REFEREE, render_input({**base, "detail_criteria": added}))
        ruled = {v["id"]: v for v in got.get("verdicts", []) if "id" in v}
        added = [c for c in added if ruled.get(c["id"], {}).get("verdict") == "must"]  # no verdict: not kept
    rubric = Rubric.from_dict({"criteria": old["criteria"] + added})

    def write(**what) -> str:
        user = render_input({**base, "ledger": unmarked(ledger), "rubric": rubric.to_dict(), **what})
        for _ in range(2):
            answer = call_text(client, "answer_writer", prompts.ANSWER_WRITER + THOROUGH, user)
            if not KEY_WORDS.search(answer):
                return answer
        raise ValueError(f"{what['write']} answer uses answer-key words: {sorted(set(KEY_WORDS.findall(answer)))}")

    gold, flawed = write(write="gold"), write(write="flawed", omit_issue=omit[0])
    for name, answer in (("gold", gold), ("flawed", flawed)):
        if len(answer.split()) < 1000:  # a refusal or a stub (s171-m0002, 47 words): store nothing
            raise ValueError(f"{name} answer is only {len(answer.split())} words: {answer[:200]}")
    g, g_why = judge_with_reasons(client, gold, rubric)
    # A detail the complete answer does not carry is not something a correct answer must say: drop it. The task's own
    # criteria are never dropped here; a gold that fails one of them fails the check.
    dropped = [c.id for c in rubric.criteria if c.kind == "detail" and not g[c.id]]
    rubric = Rubric(criteria=[c for c in rubric.criteria if c.id not in dropped])
    f, f_why = judge_with_reasons(client, flawed, rubric)
    may_fail = {c.id for c in rubric.criteria if c.source in omit}
    # A detail filed under a fact or another issue that the flawed answer still lacks hangs on the omitted issue: drop it.
    tied = {c.id: f_why[c.id] for c in rubric.criteria if c.kind == "detail" and c.id not in may_fail and not f[c.id]}
    rubric = Rubric(criteria=[c for c in rubric.criteria if c.id not in tied])
    f = {c: ok for c, ok in f.items() if c not in tied}
    gold_fails = [c.id for c in rubric.criteria if not g[c.id]]
    flawed_wrong = [c for c, ok in f.items() if not ok and c not in may_fail]
    solver = {}
    for memo in sorted((folder / "solver").glob("attempt_*.md")):
        s, _ = judge_with_reasons(client, memo.read_text(), rubric)
        solver[memo.stem] = [c for c, ok in s.items() if not ok]
    result = {
        "task": folder.name, "criteria": len(rubric.criteria), "details_kept": len(rubric.criteria) - len(old["criteria"]),
        "details_dropped": {c: g_why[c] for c in dropped}, "details_tied_to_omitted_issue": tied, "referee_dropped": {i: v for i, v in ruled.items() if v.get("verdict") != "must"}, "gold_words": len(gold.split()), "flawed_words": len(flawed.split()),
        "gold_fails": {c: g_why[c] for c in gold_fails}, "flawed_wrongly_fails": {c: f_why[c] for c in flawed_wrong},
        "flawed_fails_omitted_issue": any(not f[c.id] for c in rubric.criteria if c.kind == "issue" and c.source in omit),
        "solver_failed": solver,
    }
    result["ok"] = not gold_fails and not flawed_wrong and result["flawed_fails_omitted_issue"]
    (folder / "rubric.deep.json").write_text(json.dumps(rubric.to_dict(), indent=2, ensure_ascii=False) + "\n")
    (folder / "answers.deep.json").write_text(json.dumps({"gold": gold, "flawed": flawed, "flawed_omits": omit}, indent=2, ensure_ascii=False) + "\n")
    (folder / "instruction.deep.md").write_text(instruction)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    return result


def main(argv=None, client=None) -> list[dict]:
    p = argparse.ArgumentParser()
    p.add_argument("config")
    p.add_argument("folders", nargs="+")
    p.add_argument("--referee-config", help="config of the other-family model that rules on each detail")
    p.add_argument("--workers", type=int, default=2)
    a = p.parse_args(argv)
    client = client or build_client(load_config(a.config), CallLog())
    referee = build_client(load_config(a.referee_config), CallLog()) if a.referee_config else None

    def one(folder: str):
        while True:
            try:
                r = deepen(client, Path(folder), referee)
            except Exception as e:  # one task's failed call does not stop the others
                wait = limit_wait(str(e), 1800)
                if wait is not None:  # a usage limit: wait for the reset, then do this task again
                    print(f"{Path(folder).name}: usage limit, waiting {wait / 60:.0f} min", flush=True)
                    end = time.time() + wait
                    while wait > 0:  # wall clock, as in ltg/batch.py: time.sleep stands still while the laptop sleeps
                        time.sleep(min(wait, 600))
                        wait = min(wait - 600, end - time.time())
                    continue
                r = {"task": Path(folder).name, "error": f"{type(e).__name__}: {e}"}
            break
        print(json.dumps({k: (len(v) if isinstance(v, dict) and k != "solver_failed" else v) for k, v in r.items()}), flush=True)
        return r

    with ThreadPoolExecutor(a.workers) as pool:
        return list(pool.map(one, a.folders))


if __name__ == "__main__":
    main()
