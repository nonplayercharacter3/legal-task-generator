# LAB's harness, and Qwen run through it (T46, 2026-11-11)

Plan step 3: score Qwen (`qwen3-small`, Qwen3.8-27B) with LAB's own run-and-grade tool, on LAB tasks and on ours, with
one setup for both. Code: PR #33 (`scripts/to_lab_format.py`, `scripts/lab_run.py`, `scripts/lab_sample.py`).
Only command and field names of LAB are quoted here.

Status: the harness runs end to end and the smoke is done. **The 50-task sample was not run**: its judge-call
projection is 2,554, over the 2,000 limit in the task. Sirui She decides how to cut it (below).

## Setup

- Installed with `brew install podman pandoc` (podman 6.2.0, pandoc 3.13; the older pandoc 2.12 from anaconda would
  shadow it, so runs put `/opt/homebrew/bin` first on PATH), `podman machine init` and `start` (5 CPUs, 2 GB), no sudo.
  The sandbox image `ghcr.io/harveyai/lab-sandbox:latest` (1.8 GB) was pulled and tagged `lab-sandbox:latest`.
- `lab-core` 1.3.0 is pip-installed from `../harvey-labs` into `runs/lab_venv`, with `claude-agent-sdk`. LAB declares no
  `httpx`, which its `meta` adapter imports at load time: install it by hand (`pip install httpx`).
- LAB root is `runs/lab_root` (`LAB_ROOT`): `tasks/<area>` are symlinks to `../harvey-labs/tasks/<area>`, our converted
  tasks are under `tasks/ours/`, results under `results/`. Nothing in `../harvey-labs` is written.

## How LAB works

- **Task folder:** `tasks/<area>/<task>[/<scenario>]/` with `task.json` and `documents/`. Fields: `title`,
  `work_type`, `tags`, `instructions`, `deliverables` (output filename to name), `criteria`. A criterion has `id`,
  `title`, `match_criteria` ("PASS if ... FAIL if ..."), `deliverables` (which output files the judge sees), optional
  `sources`. No gold answer. Documents are real .docx/.xlsx/.pptx. 2,010 tasks, about 57 criteria each.
- **Run** (`python -m lab_core.harness.run --model <provider/model> --task <id>`): a tool-calling agent loop (up to 200
  turns, we cap at 60) in a per-task podman container (no network), tools `bash`, `read`, `write`, `edit`, `glob`,
  `grep`, `finish`, plus skill manuals for .docx/.xlsx/.pptx. The instruction is the first user message; a fixed
  system prompt describes the workspace. Output goes to `results/<run-id>/output/`, with `transcript.jsonl`,
  `metrics.json`.
- **Model call:** one adapter per provider, native tool calling. The OpenAI adapter uses the **Responses API**, which
  NRP does not serve (empty-message error on `/v1/responses`). LAB's `baseten` adapter is a plain `/v1/chat/completions`
  adapter driven by `BASETEN_BASE_URL` and `BASETEN_API_KEY`; NRP's chat endpoint returns native `tool_calls` for
  Qwen. We use it, pointed at NRP, and add `reasoning_effort = "low"` (as in our solver config; the adapter's own
  switch only sets `enable_thinking`, which leaves NRP at its default "xhigh") and drop the reply's reasoning text
  from the history.
- **Grade** (`python -m lab_core.evaluation.run_eval`): one judge call per criterion (LAB's `rubric_criterion` prompt:
  task title, the output files named by the criterion, criterion title, `match_criteria`; reply `verdict` and
  `reasoning`). The default is **two judges** (Sonnet 4.6 and GPT-5.5) averaged; `--judges MODEL` uses one. A .docx
  deliverable is read as text with pandoc 3.5 or later on the host. Score is all-pass (1 only if every criterion
  passes), with `n_passed` and `n_criteria` as the diagnostic.
- **Deliverable:** whatever `deliverables` names; LAB's prompt tells agents to use `write` for plain Markdown and the
  skills for .docx. Most LAB tasks ask for .docx.
- **Needs at run time:** podman with a started machine, the sandbox image, pandoc 3.5+ for grading, a model key, a
  judge key (replaced here).

## Our glue (all in `scripts/`, PR #33)

- Judge: `SdkJudge` subclasses LAB's `Judge`; `evaluate()` sends LAB's own filled-in prompt to Opus through the Claude
  Agent SDK (Max plan, no API) and parses LAB's JSON. One judge in place of the pair, the same for both sets. LAB's
  prompt does not know our `claim_made` convention: a negative criterion is written as "PASS if the memo does not make
  the following claim", and the judge answers `verdict` directly. That is a different judge from the one in `ltg`.
- `to_lab_format.py` writes a matter folder as a LAB task: documents copied as they are (Markdown), instruction plus
  "Output: `memo.md`", one criterion per rubric line (`match_criteria` from `kind` and `text`; hints and ledger left
  out). **Deliverable is `memo.md`, not .docx**: LAB accepts any deliverable name, `write` produces Markdown natively,
  and no pandoc is needed to read it. This differs from the task text ("ask for .docx"); a .docx variant would also test
  Qwen's use of the docx skill, which the LAB tasks already do. Say so if you want it.
- `lab_run.py` runs one task and grades it; `lab_sample.py` draws (seed 46) and runs 4 at a time.

## Smoke (2 LAB tasks, 2 of ours, plus one rerun of ours)

Qwen on NRP at `reasoning_effort = low`, judge Opus; 5 runs, 0 grading errors, 113 judge calls, 1.11M input and
137k output Qwen tokens, 22 minutes of agent time in total (3 to 5.5 minutes per task, 4 in parallel), judge about
1.4 s per call.

| Task | Criteria passed | Turns | Qwen in / out tokens | Agent time | Judge calls |
|---|---|---|---|---|---|
| corporate-ma/compare-pa-vs-commitment-letter | 16 / 37 | 9 | 449k / 35k | 330 s | 37 |
| corporate-ma/review-proposed-acquisition-nda/scenario-01 | 47 / 48 | 13 | 346k / 23k | 231 s | 48 |
| ours s20-m0001 (label 0.33), first try | 2 / 9 | 4 | 54k / 31k | 297 s | 9 |
| ours s20-m0001, `max_tokens` 32000 | 8 / 9 | 8 | 155k / 31k | 307 s | 9 |
| ours s20-m0002 (label 0.33) | 10 / 10, all-pass | 7 | 107k / 17k | 180 s | 10 |

- The first try of s20-m0001 ended on turn 4 with no memo: the reply was cut at 16,000 tokens while Qwen was still
  thinking (turn 3 alone spent 14.9k at "low"), so no tool call and nothing written. `max_tokens` is now 32,000 and the
  rerun finished cleanly. Expect some of this on long matters even so.
- Read one graded result of each. LAB NDA task: C-042 failed with a counted reason (13 of 18 issues tied to the client,
  80% needed), a specific, sensible fail. Ours s20-m0002 C11 (negative) passed with the reason that the memo notes
  consent and an exception and does not claim the quoted wrong claim. The judge reasons look sensible on both sets.
- The compare task wrote a .docx through the skills, so Qwen can produce LAB's deliverable format; 16 of 37 there.
- s20-m0001 and s20-m0002 both carry the stored label 0.33 (1 of 3 on our own solver) and scored 8/9 and 10/10 here
  on a single attempt; one attempt cannot tell a harness difference from noise.

## The 50-task sample: projection and decision

`scripts/lab_sample.py draw` (seed 46) drew 20 LAB tasks from corporate-ma and contracts, 10 from other areas, and 20 of
ours (5 per label 0, 0.33, 0.67, 1.0; pool sizes 13, 15, 10, 15). Its criteria add up to **2,554 judge calls** (LAB 2,352:
one drawn task, `diligence/aerospace-vertical-integration`, alone has 498 criteria; ours 202). The rule in T46 says
stop after the smoke at over 2,000, so nothing of the sample was run. Time is not the limit: about 4.5 minutes of agent
time per task at 4 in parallel, so roughly 1.3 hours of agent time plus about 1 hour of judging, about 2.5 hours.
Options: (a) allow the 2,554 calls; (b) drop the 498-criteria task and redraw one (about 2,100, still over); (c) draw 15
LAB slice and 5 LAB other tasks (about 1,400 calls with ours). `lab_sample.py` takes the counts from one place; say which.
`runs/lab_smoke/summary.json` has the smoke rows; the draw is `runs/lab_sample/sample.json` (not committed).

Two things to know before the sample: LAB tasks are scored on their .docx files, so a run that fails on the docx skill
counts against Qwen as a harness result, not a legal one; and the label loop shares NRP's 8 slots, so keep it at 4
workers or fewer while the loop runs.

## Results: frozen LAB sample and our v2 tasks (M3, 2026-11-23)

Same model (qwen3-small, reasoning low), same harness, same judge (Opus through the SDK, LAB's prompt, one call per
criterion), tag `s1`, 0 grading errors left on either side (10 LAB rows hit a usage limit and had only their errored
criteria re-judged, PR #49). Rows: `runs/lab_sample/summary.json`; task list: `docs/autopilot/lab_sample.md`.

| Set | Tasks | All-pass | Criteria passed (pooled) | Per-task mean | Median criteria | Median turns | Judge calls (last pass) |
|---|---|---|---|---|---|---|---|
| LAB, 30 (20 M&A and contracts, 10 other) | 30 | 3 (10%) | 1,660 of 1,927 (86.1%) | 81.8% | 60.5 | 16 | 1,747 |
| ours, v2 (7 dev/test, 13 train) | 20 | 3 (15%) | 167 of 202 (82.7%) | 82.4% | 10 | 9.5 | 202 |

LAB's 20-task M&A and contracts slice alone: all-pass 3 of 20, items 90.2%; the 10 others: 0 of 10, 78.6%. No output
file: LAB 3 of 30, ours 0 of 20.

Bootstrap (10,000 resamples of tasks on both sides), ours minus LAB, 95% interval: all-pass -13 to +25 points; pooled
item pass -11.8 to +6.4 points. Judge calls count only the last judge pass of each task (re-judges overwrite
`judge_calls.json`); the 10 re-judged LAB rows cost extra calls not counted here.

EVALUATION.md level 3: all-pass within 15 points (10% vs 15%, pass); item pass within 5 points (86.1% vs 82.7%, pass,
though the interval is wide); solved at least once in 3 labelling tries at least 10% (ours: 18 of 33 labelled v2
tasks, pass). Caveat: our tasks have a sixth of LAB's criteria, so an all-pass on ours needs far fewer items right.

## Our v3 tasks through the same harness (M4 cycle 1, 2026-12-03)

Same model, harness, judge and tag as above; 20 v3 tasks drawn from seeds 63 to 85 (11 dev/test, 9 train; the
previous sample is `runs/lab_sample/sample.before_v3.json`). 0 grading errors. None of the 20 drawn rubrics lost a
criterion to a referee drop, so the rubrics graded are the current ones.

| Set | Tasks | All-pass | Criteria passed (pooled) | Per-task mean | Median criteria | Median turns | Judge calls |
|---|---|---|---|---|---|---|---|
| LAB, 30 | 30 | 3 (10%) | 1,660 of 1,927 (86.1%) | 81.8% | 60.5 | 16 | 1,747 |
| ours, v3 | 20 | 4 (20%) | 163 of 202 (80.7%) | 81.3% | 10.5 | 10 | 202 |

Qwen's agent time on ours went from 167 minutes (v2) to 889 minutes (v3), longer folders. Bootstrap (5,000
resamples), ours minus LAB, 95% interval: all-pass -10 to +32 points; pooled items -13.3 to +3.9 points.

EVALUATION.md level 3 on v3: all-pass within 15 points (20% vs 10%, pass); item pass within 5 points (80.7% vs 86.1%,
5.4 points, a miss by 0.4 points, well inside the noise); solved at least once in 3 labelling tries (22 of 57
labelled v3 tasks, 39%, pass). The per-task means (81.3% vs 81.8%) are within a point: LAB's pooled rate is
pulled up by its 40- to 90-criterion tasks, where most criteria are easy items.

## Our v4 and v5 tasks through the same harness (M4 cycles 2 and 3, 2026-12-07 and 2026-12-10)

Same model, harness, judge and tag; 20 tasks each, dev and test split first, 0 grading errors.

| Set | Tasks | All-pass | Criteria passed (pooled) | Per-task mean | No memo | Judge calls |
|---|---|---|---|---|---|---|
| LAB, 30 | 30 | 3 (10%) | 1,660 of 1,927 (86.1%) | 81.8% | 3 | 1,747 |
| ours, v4 (s88-s96) | 20 | 3 (15%) | 189 of 243 (77.8%) | 78.2% | 2 | 243 |
| ours, v5 (s97-s108) | 20 | 7 (35%) | 190 of 221 (86.0%) | 85.5% | 0 | 221 |

v4: item pass 8.4 points under LAB, a miss; all 11 failed format criteria asked for a memo addressed to the
supervising partner (Qwen in LAB's harness addresses the client). v5 removed the named addressee.

v5: item pass matches LAB (86.0% vs 86.1%, pass). All-pass 35% vs 10%, 25 points apart, a miss (bar: 15).
Bootstrap (10,000 resamples), ours minus LAB, 95% interval: all-pass +1.7 to +48.3 points; pooled items -8.8 to
+9.7 points. Median 11 criteria on ours against 60.5 on LAB: at the same item pass rate a checklist a sixth as long
is far more often passed whole, so the all-pass bar mostly measures checklist length once item rates match.
Qwen agent time on v5: 142 minutes, median 11 turns. All-pass v5 tasks: s99-m0001, s99-m0002, s100-m0002,
s102-m0002, s105-m0002, s107-m0003, s108-m0003.

Length-matched view (no new calls): drawing, 20,000 times, one of the 30 graded LAB tasks and a checklist size from
our 20 v5 rubrics, and keeping a random subset of that LAB task's real verdicts of that size, the LAB all-pass rate
is 38.9% (ours 35%). The 25-point gap is the checklist length, not difficulty. This is a second view for Sirui She's
decision (issue #77), not a replacement bar.

## v5 levels 1 and 2 beside level 3 (M4 cycle 3, 2026-12-11)

Level 1, referee audit: 10 random accepted v5 tasks after the batch's drops (`docs/research/referee_audit_v5_s97-108.json`),
9 clean (bar 90%, pass). The one finding (s101-m0003 C2, too strict) was dropped; its label stayed 2 of 3.

Level 1, strong-model check (Opus solving once, 50 steps, on the 4 tasks Qwen never solved): s108-m0002, s105-m0001
and s108-m0003 passed whole. s105-m0002 failed only C6 (the purchase price; Opus's memo never states it), which Qwen
passed in 3 of 3 attempts. No item failed for both models, so nothing went to the referee: the unsolved v5 tasks are
hard for Qwen, not broken.

Batch referee drops (after labelling, before export): 13 items in 11 of 25 tasks. By seed 97 to 108 (tasks with a
drop / items): 2/2, 0/0, 3/5, 0/0, 1/1, 0/0, 0/0, 1/1, 2/2, 1/1, 1/1, 0/0; seed 101's one is the audit drop above.
Always-failed criteria the referee ruled on: 13 genuine misses (kept), 4 too strict (dropped), 0 broken; the other
drops are unfair criteria Qwen sometimes passed (PR #63). Seed 99's 5 were background-fact and one-route items.

Level 2 (25 tasks, `runs/stats_v5_s97-108`): pass. So v5 passes levels 1 and 2 and level 3 item pass; only the level 3
all-pass bar is open, waiting on issue #77.

## Level 3 all-pass: the decision and a second way to cut (2026-12-13 and 12-15)

Decision (Sirui She, issue #77, 2026-12-13): option A. Level 3 compares all-pass against LAB checklists cut to our
length, with a random subset of each LAB task's real verdicts. `scripts/length_matched_allpass.py` (PR #87) computes
it exactly: LAB 39.7% vs ours 35% on v5, so v5 passes level 3 and M4 is done.

Recorded beside it so a reviewer sees that the way of cutting decides the result. A random subset ignores how our
checklists are built: one item per planted problem, passed only if the memo gets everything about that problem
right, plus fact, negative and format items. A cut shaped like that, on the same verdicts (no new calls):

- LAB items carry no problem field, but 14 of the 30 graded LAB tasks title their items `ISSUE_<n>: ...` with at
  least 5 problems; only those 14 can be cut this way. A problem counts as passed only if all its `ISSUE_<n>` items
  passed; every other item is an "other" item. Untitled items that belong to a problem land among the others, so
  LAB's problems look smaller here than they are (median 2 titled items per problem).
- Each draw (20,000, seed 46) takes one of the 14 LAB tasks and one v5 rubric's shape (4 to 6 issue items, 4 to 8
  others), keeps that many LAB problems and other items at random, and counts all-pass.

| Cut of the LAB checklists | LAB all-pass | Ours (v5) |
|---|---|---|
| none (as graded, 30 tasks) | 10.0% | 35% |
| random subset, 30 tasks (option A; sampled 39.3%, exact 39.7%) | 39.3% | 35% |
| random subset, the 14 titled tasks | 35.2% | 35% |
| problem-shaped, the 14 titled tasks | 19.4% | 35% |

Problem-shaped, ours minus LAB is 15.6 points, just outside the 15-point bar; bootstrap (1,000 resamples of both
sides) 95% interval -9.7 to +41.8, so inside the noise either way. The difference between the two cuts is in the
problem items: our issue items pass 74.2% (97 graded), LAB's problems pass whole 68.1%, while other items pass
alike (95.2% vs 94.6%). LAB grades a problem on more points (its effect on the client, a priority, a recommended
fix as separate items), so a whole problem is harder to get right there. Splitting our issue item into finding and
place, why it matters to the client, and the fix (about 20 items per task) would make the two cuts agree; not done,
since option A was chosen.
