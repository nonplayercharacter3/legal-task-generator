STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-07 13:25, autopilot iteration 62.

## Goal
A one-command batch tool (`ltg batch`) that builds a dataset of LAB-like contract-review tasks, with the tasks shown
to be sound, LAB-like and useful for training (EVALUATION.md), at least 250 of them, handed to the lab's post-training
agent. Full definition of done: PROMPT.md.

## Where things are (2026-12-03)
- Pool: v1 87 tasks (too easy, too small), v2 33 ours + 20 lab mate's (unlabelled), v3 about 79 (seeds 62-87).
- v3 failed M4 narrowly (see below); v4 is hardening cycle 2. Round seed 88: 3 of 3 accepted, sound; batch 89-96 runs now.
- LAB baseline done (M3). `ltg batch` has a referee step (`--referee-config`, PR #64).
- Handoff code exists (`scripts/build_handoff.py`, `scripts/handoff_evaluate.py`). M6 plan in `docs/autopilot/pilot_finetune.md`.
- kubectl works again since 2026-11-27; no ltg pods or jobs in `ecepxie`.

## Milestones
- [x] M0 Bootstrap: docs in `docs/autopilot/`, loop script PR #37, label `needs-sirui`, lab-mate issue #36 (old #20 closed)
- [x] M1 `ltg batch` command: PR #39 (tests in `tests/test_batch.py`, README section); lab mate told on #36
- [x] M2 At least 20 v2 tasks, labelled: 30 accepted (s45-s60), 24 labelled by 2026-11-18
- [x] M3 LAB baseline frozen and scored; v2 tasks through LAB's tool: 264fbd2 (`docs/research/lab_harness.md`)
- [ ] M4 Generator passes EVALUATION.md levels 1-3. v2: level 2 miss (folder words). Cycle 1 v3 (PR #50): level 1 miss (5 of 8 clean), level 3 items 0.4 points out. Cycle 2 v4 (PR #63-#65): level 3 items 8.4 points out (addressee criteria). Cycle 3 v5 (PR #68): seed 97 next
- [ ] M5 250 tasks on the passing version, test split at least 30
- [ ] M6 Usefulness pilot fine-tune: plan written (`docs/autopilot/pilot_finetune.md`); arm B (v1 control) first, after the batch
- [ ] M7 Handoff package and notes for Pengtao
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- Level 1 strong-model check (Opus solves once, 50 steps) on s88-m0003, s89-m0003, s90-m0001, s92-m0002 in
  `runs/strong_v4_s88-96`: restarted 12:45 as PID 32128 (log `chain.log` there). The first try labelled 0: the copies
  lacked `task.json`, now restored from the referee'd source with `label_pending`.
- v5 round of 3, seed 97 (`runs/pilot97_v5`, labels and referee step): `runs/chain_v5_s97.sh`, PID 37337, log
  `runs/chain_v5_s97.log`; waits for PID 32128, then `ltg batch` commits results itself. Ends with `chain done`.

## M4 v4 result (2026-12-07): FAIL, cycle 3 (v5) next
- Level 3 (LAB harness, 20 v4 tasks, 0 grading errors, 243 judge calls): all-pass 3 of 20 (15%) vs LAB 3 of 30 (10%)
  pass; items 189 of 243 (77.8%) vs 86.1%: 8.4 points, MISS (bootstrap -19.1 to +2.9; per-task means 78.2% vs 81.8%);
  solved once 11 of 22 (pass). 2 v4 tasks wrote no memo (Qwen stopped calling tools; LAB 3 of 30); without them on
  both sides 83.0% vs 91.2%, still out.
- Cause: format criteria pass 24 of 35 in written memos; all 11 fails are "addressed to the supervising partner"
  (Qwen in LAB's harness addresses the client; v3 had 6 of the same). Our labeller passes format 99%. With those
  11 passing, items 200 of 243 (82.3%), inside the bar. By kind (written memos): issue 75.9%, fact 91.7%, negative 95.8%.
- Level 1: post-drop referee audit 3 of 4 clean (`runs/audit_v4_s88-96`); s91-m0001 C6, C7 are background-fact
  criteria (recite a term, a closing date). Batch referee before drops 17 of 19.
- Level 2: pass except checklist median 12 (soft).
- Cycle 3 = v5 (the last before a `needs-sirui` issue): the rubric writer's format criterion asks for the memo
  structure the instruction gives, never a named addressee. Then round of 3, batch of 8, evaluate.

- Rejections read so far (2026-12-05): s90-m0002 issue_check (two-document issue findable from the side letter plus
  knowing the client; correct, known class), s90-m0003 and s94-m0003 consistency (drafter added a qualifier: a
  Quality Agreement proviso in the precedence order, a fallback court; correct, known class, now 5 in about 90
  matters: fix only if it passes about 10%), s92-m0003 issue_check (FALSE: detect term "does not apply to" vs the
  document's "do not apply to"; fixed by PR #67 (merged), stems in has_term; seeds 95-96 still run the old code). s95 had none; s96-m0003 issue_check (two-document issue I4 findable from the Disclosure Schedule alone; correct, known class).

## M4 hardening cycle 2: v4 (decided 2026-12-03, PR #64)
- v3 result: level 2 pass (folder words median 32k, documents 7); checklist median 10 (soft miss).
  Level 3 (LAB harness, 20 v3 tasks, 0 grading errors): all-pass 4 of 20 (20%) vs LAB 3 of 30 (10%) pass; items 163 of
  202 (80.7%) vs 86.1%: 5.4 points, a miss by 0.4 (bootstrap -13.3 to +3.9; per-task means 81.3% vs 81.8%); solved
  once 22 of 57 (pass). After referee drops on the 20 drawn: 157 of 195 (80.5%), drops do not close it.
  Level 1: post-#55 audits 5 of 8 clean (bar 90%); every miss a too-strict background fact or route-bound criterion.
- Referee drop pass, 31 v3 tasks (24 with an always-failed criterion, 7 of the LAB-drawn 20): 21 of 31 clean.
  Dropped: always-failed 2 (s69-m0003 C7, s86-m0001 C6); unfair but sometimes passed (PR #63) 10: s66-m0002 C7,
  s68-m0002 C5, s68-m0003 C6 C7, s63-m0002 C7, s65-m0001 C3 C6 C8, s66-m0003 C1, s81-m0003 C7, s84-m0001 C10.
  All drops committed (abaca5a, 93f3c66, c0f1a2f).
- Seed 88 (v4, 3 matters): 3 of 3 accepted, 0 errors; rubrics 11, 12, 12 criteria with 4 negatives each; labels 0.67,
  0.00, 0.00; referee 3 of 3 clean (2 always-failed criteria judged genuine misses). Checklist median 12 (v3: 10).
- v4 = v3 + `spec.negative_criteria = [3, 4]` (checklist +2 items at about 94% pass: projected items about 82.6%)
  + `ltg batch --referee-config` (referee drop after each seed's labels). Measure on seed 88 (3 matters), then a batch of
  8: level 1 audit (independent of the drop: use the strong-model check, Opus solving, on unsolved tasks, plus a
  referee audit; say the audit uses the same referee), level 2 checklist size, level 3 on 20 v4 tasks.
- Cycle count: 1 = v3, 2 = v4. After a third failed cycle, open a `needs-sirui` issue (PROMPT.md M4).

## M3 result (LAB harness, same model and judge, tag s1, 0 grading errors)
- LAB 30: all-pass 3 (10%), criteria 1,660 of 1,927 (86.1%), median 60.5 criteria, 1,747 judge calls (last pass).
- Ours v2 20: all-pass 3 (15%), criteria 167 of 202 (82.7%), median 10 criteria, 202 judge calls.
- Level 3 passes on v2 (within 15 and 5 points; 18 of 33 labelled v2 tasks solved at least once). Bootstrap 95%:
  all-pass -13 to +25 points, items -11.8 to +6.4.

## v2 numbers (seeds 45-61, ours; lab mate 500-507)
- Lab mate's seeds 500-507: 20 of 24 accepted, on main (PR #45, #46), not labelled yet. Rejections, read 2026-11-21:
  s501-m0003 consistency (drafter's lookback runs from the event, ledger says the claim; correct, same as s59-m0001),
  s503-m0001 issue_check (two-document issue findable from the schedule alone; correct), s507-m0001 ledger_schema
  (a 21-word fact; correct), s502-m0002 issue_check (detect term "delivered on August 3, 2026" not verbatim in SOW
  No. 2; likely false, the drafter wrote "delivered the ... Module on August 3, 2026"; documents are on his machine
  only). Paraphrased detect terms: 1 in about 70 v2 matters, fix only if it recurs.
- Ours: 33 accepted, labels 0.00: 15, 0.33: 7, 0.67: 9, 1.00: 2, mean 0.31.
- Seeds 45-60: 30 accepted of 46 matters; seeds 54-60 (after PR #40): 16 of 21. Rejections 54-60, all read: s54-m0001 and
  s59-m0001 consistency (drafter added a qualifier that changes the fact: a governing-law proviso, a lookback from
  the event not the claim; correct), s56-m0003 issue_check (two-document issue findable from one; correct),
  s59-m0003 ledger_schema (all issues in one document; correct), s60-m0002 issue_check (false: the verifier used the
  real date; fixed in PR #42). issue_check losses 8 of 24 before PR #40, 2 of 21 after.
- Labels (24): 0.00: 10, 0.33: 6, 0.67: 7, 1.00: 1, mean 0.32; items passed 90.7%.
- EVALUATION level 2 (`scripts/dataset_stats.py`, 30 tasks): documents median 8 (pass), instruction 71.5 words
  (pass), naming every file 0% (pass), two-document problems 64% (pass), industries 23 (pass), folder words median
  15,704 (MISS, needs 20,000), checklist median 10 (soft miss, needs 20).

## Next
1. v5 merged (PR #68, 715b8b5): `spec.format_addressee = false` in `configs/pilot_generate_v5.toml`.
2. When PID 32128 ends: read the strong check (Opus fails the same item as Qwen 3 of 3: referee it, drop if unfair).
3. When PID 37337 ends: read every seed-97 result (format criteria carry no addressee? rejections' causes), then
   batch of 8 v5 seeds 98-105, then level 1 to 3 again (level 3 on 20 v5 tasks).
3. Lab mate labels his seeds 500-507 (issue #36, no reply since 2026-11-23, pinged 2026-12-05).

## Needs Sirui
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-07: v4 fails M4 (level 3 items 8.4 points out). Cycle 3 = v5 targets the one criterion class behind
  the miss (format criteria demanding the addressee). Not editing v4 rubrics after the fact: v5 is measured fresh.
- 2026-12-05 (Sirui She): the v3 0.4-point items miss is NOT a pass; EVALUATION.md level 3 bars stay as written and
  v4 decides M4. The pooled items comparison is noise-limited at 20 tasks (pulled up by LAB's 40-90 criterion
  rubrics): report the per-task mean beside it as a second view, never as a replacement bar. If v4 lands just outside
  on pooled items, grow the LAB and ours samples rather than waive the bar.
- 2026-12-03: v3 fails M4 (level 1 at 5 of 8 clean; level 3 items 0.4 points out). Cycle 2 = v4: more negative
  criteria (grows the checklist without new fact criteria) plus the referee drop step in every batch. The 0.4-point
  miss is inside the noise, but the bar is the bar; not relaxing EVALUATION.md alone.
- 2026-12-03: `--drop` also drops unfair criteria the solver sometimes passed (PR #63): a correct memo can fail them.
- 2026-12-03: the v3 batch 87-94 stopped after seed 87 so the batch after the v4 round is all v4.
- 2026-12-03: unfair fact criteria are handled by a referee ruling on always-failed criteria after labelling (PR #62),
  not another prompt rule: the prompt already forbids them and the warn checks do not predict them.
- 2026-11-29: no prompt fix after the s64/s70 audit; its three unfair criteria are PR #55's classes, and s71-78 measure PR #55.
- 2026-11-27: kubectl login works again (checked by Sirui She's session: `kubectl get pods -n ecepxie` answers; no ltg pods or jobs, PVC `ltg-hf-cache` kept). M6 and the vLLM fallback are unblocked. Still cap every kubectl call (`--request-timeout=20s`).
- 2026-11-23: v2 fails M4 on level 2 folder length only; hardening cycle 1 is v3 = v2 with longer documents (drafter
  asked for 6,000-9,000 words main, 2,500-4,000 others) and 50 solver steps; checklist size (soft) left alone so one
  change is measured at a time.
- 2026-11-18: M2 met; the two consistency rejections where the drafter added a meaning-changing qualifier stay
  rejections (the answer key must match the documents); fix only if the class grows.
- 2026-11-17: issue_check rejections for a two-document issue findable alone stay rejections (v2 is meant to be
  harder); fixed upstream in the ledger writer instead of relaxing the gate.
- 2026-11-17: chain seeds 54-61 right after labelling so the night is used; still one heavy job at a time.
- 2026-11-17: start the v2 batch at 15:00 instead of waiting for night: it is the only heavy Opus job, and M1 work is light.
- 2026-11-17: the autopilot replaces the planning-chat-plus-inbox flow (Sirui She does not want to decide each step).
- 2026-11-17: our seeds 46-499, the lab mate's 500-999; his work reaches main only through PRs the autopilot merges.
- 2026-11-17: one heavy Opus job at a time on Sirui She's plan, since the 2026-11-11 limit pile-up.

## Lab mate
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him),
  rewritten 2026-11-17 16:35 for `ltg batch`, and 18:26 with a "For Aarush: start here" block, no NRP key, and only
  two comments (started; ended or failed) (seeds 500-507, `configs/pilot_generate_v2.toml`, `runs/lm_s{seed}_v2`,
  `--no-label`, `--branch lm/v2-s500-507`); every command test-run on the fake backend in a scratch clone first.
- Done: v2 batch seeds 500-507, 20 of 24 accepted (his comment on #36, 2026-11-21 02:41 PST). Seed 500 via PR #45;
  501-507 sat on his branch with no PR because `ltg batch` cached the first PR as open: autopilot opened and merged
  PR #46, fixed the tool in PR #47, told him on #36. Current order (2026-11-21): label his seeds 500-507.
  When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
