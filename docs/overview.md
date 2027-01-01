# Legal Task Generator Overview

High-level picture for people, kept current as the project moves (updated 2026-12-28). Working detail for Claude
Code sessions is in `CLAUDE.md` ("Now"); the plain-English history of rounds is in `docs/stage_and_plan.md`.

## What we're building

We are building a machine that writes LAB-like practice assignments, so other agents can be trained on them and do
better on Harvey's LAB benchmark. The generator itself is model-neutral: it makes sound assignments and labels how hard
each one is; whoever trains picks the slice that fits their model.

Each assignment looks like work a partner hands a junior lawyer: an instruction ("review these contracts for our
client"), a folder of invented contracts and letters, and a strict pass/fail checklist. The machine writes the answer
key first, so we always know what a correct answer must find.

Its final form, for now, is a batch tool we run to build a dataset (Pengtao, November 5). The "agent" is that machine: a chain of AI roles, each with one job (plan the matter, draft documents, write the
checklist, check the work), plus a test-taker that tries each assignment. LAB is used only as the final exam, never
copied from.

How the parts fit:

```
The machine (working today)
  Plan:   Opus invents a matter and writes the answer key first
    -> Build:  Opus drafts the documents, instruction and checklist
    -> Check:  8 checks; Qwen tries 3 times, its pass rate is stored as a difficulty label

Training and testing (ahead)
  Export:     kept assignments become training files (built)
    -> Fine-tune: Qwen trains on them on Nautilus A100s
    -> LAB exam:  score Qwen before and after training, compare
```

## The steps

Eight steps take us from an empty repo to a trained model. Steps 1 to 6 are done; steps 7 and 8 are under way with a small
pilot model.

1. **Build the machine with a fake model.** Every stage and check runs offline, so the plumbing can be tested for
   free. *Done (October).*
2. **Run it on real models and fix what breaks.** Small test rounds of 3 assignments each; every mistake found becomes
   a fix before the next round. *Done for phase 1 (October 18), and continuing.*
3. **Label difficulty instead of filtering on it.** Test models try each assignment 3 times and their pass rates are
   recorded on the assignment; only a pass without the documents (a leak) still rejects it. *Done (built November 4,
   past tasks relabelled November 8).*
4. **Package assignments as training files.** A standard chat-style format with the checklist attached for grading.
   *Done (merged November 4).*
5. **Measure Qwen on LAB before training.** The "before" score, so we can show improvement. *Done: on a fixed
   sample of 30 LAB tasks Qwen passes 86.1% of checklist items and 10% of whole checklists.*
6. **Scale up.** Move from a handful of assignments to hundreds. *Done (December 26): 268 assignments
   from generator version v5. No new ones are being made (Sirui She).*
7. **Fine-tune Qwen** on the assignments, most likely by handing them to the lab's own post-training agent, which picks
   the method, writes the training code and runs it on a GPU. *A small pilot of our own is trained (2026-12-27); the
   lab's agent has not been used yet.*
8. **Measure Qwen on LAB again** and compare with step 5. *Under way with the pilot model: 19 of 30
   tasks scored on 2026-12-28, no measurable gain so far.*

## Where we are

We are in steps 7 and 8: 268 labelled v5 assignments are ready, a pilot model is trained on them, and we are measuring whether
it does better on LAB. The history, oldest first:

- **Paused 2026-11-11 (Sirui She):** no new batches after seeds 37 to 44 until the LAB comparison is in; the generator gets the v2 changes first (bigger folders, more distractors, issues that need two documents).
- **From 2026-11-17 an autopilot drives the project** (`docs/autopilot/`: goal, milestones, state). Batches now run with one command, `ltg batch` (README). First v2 batch, seeds 46 to 53, started 2026-11-17 to get about 20 v2 tasks and judge whether v2 is hard enough.
- **Generator versions (2026-12-03):** v2 was as hard as LAB but its folders were too short; v3 (longer documents)
  fixed that, but a referee found unfair checklist items in 3 of 8 audited tasks, and its items pass rate sat 0.4
  points outside the LAB bar. v4 (more "wrong conclusion" items, plus a referee step in `ltg batch` that drops items it
  rules unfair) is the second hardening try; its first round is seed 88. The LAB comparison itself is done
  (`docs/research/lab_harness.md`).
- **v5 passed the evaluation (2026-12-13).** v4 missed because its format items asked for a named addressee; v5
  dropped that and matches LAB's item pass rate (86.0% vs 86.1%). Its whole-checklist pass rate (35%) is higher than
  LAB's (10%) only because our checklists are a sixth as long; Sirui She decided to compare it with LAB's checklists cut
  to our sizes (39.7%, `scripts/length_matched_allpass.py`). Scaling to 250 v5 tasks started on 2026-12-14 (seeds 109
  up on the laptop, 508 up for the lab mate) and reached 250 accepted tasks on 2026-12-24 (268 with the lab mate's last batch); generation was stopped on 2026-12-26 (Sirui She) to work on data quality; the first training pilot (arm A) raised our own test tasks but not LAB, so from 2026-12-28 the work is thorough reference answers and larger checklists on the existing tasks (done 2027-01-01 for 219 of the 235 train and dev tasks), then a second pilot (arm C, submitted the same day) (arm C).
  The same day a second check of every checklist removed 29 unfair items, a fresh audit passed (10 of 10), and all 268
  tasks are labelled: 204 to train on, 31 to tune with, 33 kept back as the test. A
  different model (DeepSeek) then read all 268, and 17 more items were dropped.
- **First training run on v5 (2026-12-27).** A small fine-tune of Qwen 27B on the 204 training tasks took it from 1 to 21
  of our 33 test tasks passed in full. That shows it learned our tasks; on all 30 LAB
  tasks (2026-12-29) the skill did not measurably carry over: where both models finished, 91.2% of items before and 90.5% after,
  with shorter work. The longer reference answers now being written for the training tasks are meant to fix that.
- **Waiting on a person:** a read-through of the round 9 assignments and s12-m0003, and someone with legal training to
  review the list of planted problems.

## Decided

The shape of the machine is settled; these choices hold unless Sirui She reopens them.

| Area | Decision | Why |
| --- | --- | --- |
| Ground truth | Answer key first: facts and 3 to 5 planted problems, each tied to a document and section; everything else is written from it | We know the right answer by construction instead of trusting a model's judgment |
| Relation to LAB | Same shape, our own content; every assignment screened against LAB's text; LAB used only as the final exam | Keeps the test honest; a reviewer pushed back on leaning on LAB |
| Scope | Contract review: commercial and M&A deals, Delaware and New York law | Narrow enough to get right first |
| Who sees what | Each AI role gets only what its job needs (the test-taker never sees the answer key), enforced in code | Prevents answers leaking into the assignment |
| Quality checks | Eight automatic checks, cheapest first: consistency, problems findable, no hints, checklist traces to the key, checklist unit-tested, LAB overlap, then the test-taker | Broken assignments are dropped early and cheaply |
| Author model | Claude Opus, through the Max subscription (Agent SDK), never pay-per-token API calls | Pengtao's direction; fixed, reimbursed cost |
| Difficulty | A label, not a filter: test models (Qwen 27B for now) try each assignment 3 times and their pass rates are stored with it; never-passed assignments are flagged for review | The generator serves any trainer; each picks the band that fits its model, and no sound assignment is thrown away |
| Model the lab trains | Qwen 27B (Qwen3.8-27B, the same model as `qwen3-small`), confirmed 2026-12-07; it stays the only labelling model, so the labels are already on the model being trained | Pengtao, relayed by Sirui She |
| Compute | Nautilus A100 GPUs, running Qwen with vLLM; the university's hosted Qwen as the faster option | Free for research; we control it |
| Format | Plain files (Markdown, JSON) at every stage; standard-library Python | Anyone can inspect any stage by hand |
| Final form | A batch tool we run to build a dataset, not a prompt-driven agent or a tool other agents call | Pengtao, November 5 |
| Workflow | Plan in the Claude app, code in the Claude Code terminal, tasks handed over through `inbox.md`; one worktree per task, main checkout always clean; the planning session reviews and merges PRs itself (Sirui She, November 9) | Keeps work traceable and the repo tidy |
| Lab mate | A lab mate contributes on his own machine and Max plan, working from GitHub issues (rules in `CLAUDE.md`) | Keeps his work separate from the laptop's inbox and board |

## Still open

Most open questions are about training, and most wait on Pengtao.

| Question | Options | Who decides |
| --- | --- | --- |
| How do we train? | Leaning: the lab's AIBuildAI post-training agent (`aibuildai-inc/aibuildai-llm-posttrain-agent`). It takes a task folder (task statement, training data, a grader script) and chooses the method itself. Open: which machine runs it (it needs a Linux GPU box with systemd and bubblewrap, which a Nautilus pod may not provide) | Pengtao |
| How many LAB tasks to grade? | Decided: our own Claude judge through the SDK, per Pengtao's no-API rule (scores comparable only to our own runs; the judge is about 40 lines of code). Open: grading 50 tasks is roughly 2,900 judge calls, a large share of a day's Max limit, so how big a sample | Sirui She |
| How many assignments do we need? | Depends on the training method; at least hundreds | Pengtao and Sirui She |
| How do we make assignments harder if needed? | Longer folders, more problems that only show across two documents | Sirui She, after the next rounds |
| Who checks the legal substance? | A lawyer or law student reviews the problem list and grades a few answers | Sirui She to find someone |
| Real contracts as drafting examples? | Pull public agreements from SEC filings (code exists, parked) or keep invented ones | Sirui She |
| Expand beyond contract review? | Other practice areas later | Later, once scale works |
| When is v1 done? | Proposed: the generator is trustworthy and runs on its own, a v1 dataset of a few hundred tasks with a real test split is handed to the lab's post-training agent; the project is done when Qwen's LAB score rises | Sirui She |
