STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-03 01:15, autopilot iteration 50.

## Goal
A one-command batch tool (`ltg batch`) that builds a dataset of LAB-like contract-review tasks, with the tasks shown
to be sound, LAB-like and useful for training (EVALUATION.md), at least 250 of them, handed to the lab's post-training
agent. Full definition of done: PROMPT.md.

## Where things are (2026-11-17)
- Pool: 101 accepted tasks. 87 are v1 (too easy and too small next to LAB); 14 are v2 (s45-m0003, plus 13 from
  seeds 46-53: 1, 3, 3, 1, 1, 2, 1, 1 of 3), the 13 being labelled now.
- v2 batch rejections (11 of 24), all read: 8 at issue_check, a two-document issue findable from one document
  (correct; the ledger writer planted a one-sided clause as one half); 3 at consistency, 2 false (matcher noise,
  s46-m0001, s49-m0001) and 1 correct (s53-m0001). Both classes fixed in PR #40 (merged), from seed 54 on.
- 250 target paused since 2026-11-11 until v2 is shown hard enough.
- v2 generator merged (`configs/pilot_generate_v2.toml`). First round, seed 45: 1 of 3 kept, both rejections correct;
  Qwen failed the kept one 3 of 3, on the second-document half of one problem.
- LAB baseline: 12 of 30 LAB sample tasks scored, 0 grading errors: all-pass 2 of 12, items 625 of 714 (87.5%).
  18 LAB tasks and all of our side still to run. See inbox.md T46 "Continue 2" for how to resume.
- Handoff package code exists (`scripts/build_handoff.py`, `scripts/handoff_evaluate.py`).
- kubectl login expired again on 2026-11-18 (issue #43); no ltg pods or jobs were left in `ecepxie` on 2026-11-17.
- PR #35 (LAB runner can use the vLLM pod) merged; PR #37 (`scripts/autopilot.sh`) merged.
- PR #38: `ltg label` uses the larger of the label config's and the run's step budget (v2: 40), and records it in
  `labelled_by.solver_max_steps`. Seed 45 was labelled with 28 (its attempts took 17 actions, so the cap did not bite).

## Milestones
- [x] M0 Bootstrap: docs in `docs/autopilot/`, loop script PR #37, label `needs-sirui`, lab-mate issue #36 (old #20 closed)
- [x] M1 `ltg batch` command: PR #39 (tests in `tests/test_batch.py`, README section); lab mate told on #36
- [x] M2 At least 20 v2 tasks, labelled: 30 accepted (s45-s60), 24 labelled by 2026-11-18
- [x] M3 LAB baseline frozen and scored; v2 tasks through LAB's tool: 264fbd2 (`docs/research/lab_harness.md`)
- [ ] M4 Generator passes EVALUATION.md levels 1-3. v2: level 3 pass, level 2 miss (folder words). Hardening cycle 1: v3 (PR #50), round s62 1 of 3, batch s63-70 running
- [ ] M5 250 tasks on the passing version, test split at least 30
- [ ] M6 Usefulness pilot fine-tune: plan written (`docs/autopilot/pilot_finetune.md`); arm B (v1 control) first, after the batch
- [ ] M7 Handoff package and notes for Pengtao
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- M4 level 3 for v3 through LAB's harness: `runs/lab_sample/chain_v3.sh`, PID 21277, log `runs/lab_sample/chain_v3.out`.
  20 v3 tasks drawn (set ours_v3: 11 dev/test, 9 train; `sample.before_v3.json` is the old sample). Runs Qwen (NRP,
  4 at a time) plus the SDK judge, then a regrade pass, then rewrites `runs/lab_sample/summary.json`. Started 00:40;
  v2's 20 took 45 min, expect 1.5 to 2 h (longer folders).
- Then, chained (PID 26313, `runs/referee_drop_v3.sh`, log `runs/referee_drop_v3.log`): `referee_audit.py --drop`
  on the 24 unaudited v3 tasks with an always-failed criterion (list `runs/referee_drop_v3.list`, out
  `runs/referee_drop_v3/`). 24 Opus calls; drops too-strict or broken always-failed criteria and relabels.

## Level 1 audit v3 s79-86 (2026-12-03, `docs/research/referee_audit_v3_s79-86.json`)
- 1 of 4 clean. Every issue real; 3 unfair criteria, all always-failed fact criteria: s80-m0003 C7 (both halves of
  the precedence clause), s83-m0002 C6 (a signing date), s84-m0002 C6 (a precedence pair no issue uses). Dropped
  (e31a341): s80-m0003 and s84-m0002 0/3 -> 1/3, s83-m0002 stays 0/3. Post-#55 audits: 5 of 8 clean (target 90%).
- The warn-only checks do not predict unfair fact criteria (flagged and unflagged both pass 77% of v3 grades), so
  PR #62 adds `referee_audit.py --drop` as a post-label step instead of another prompt rule.

## Seeds 79-86 (v3, after PR #58; read 2026-12-03)
- Kept 21 of 24: 3, 2, 3, 2, 3, 3, 3, 2. Labels: 0.00: 12, 0.33: 6, 0.67: 3. Level 2 (`runs/stats_v3_s79-86`):
  folder words median 32,180 (pass), documents median 7, criteria median 10 (soft miss), attempts all-pass 19%
  (12 of 63), criteria 84.9%.
- Rejections: s80-m0002 issue_check (I6 a survival window that lapsed before the matter date: not actionable,
  correct), s86-m0003 consistency (drafter added a governing-law proviso to the order of precedence, correct),
  s82-m0002 leak_check (false: a detect term was the document's own name and matched its filename; fixed in PR #61,
  merged 8f9086d). Findable alone: 0 of 24 (5 of 24 in 71-78), so PR #58 worked.

## Level 1 referee audits (details in LOG.md)
- v3 s62-69 (pre-#55): 2 of 4 clean; 3 unfair criteria dropped; PR #55 fixed their classes. Strong-model check
  (Opus, s71-78): 3 of 3 Qwen-unsolved tasks passable by a strong model after dropping 2 background-fact criteria.
## Level 1 referee audit, v3 seeds 71-78 (4 tasks, first after PR #55, 2026-11-30)
- 4 of 4 clean (s71-m0003, and one each from seeds 75, 77, 78); always-failed criteria: 3 genuine misses, 0 too
  strict, 0 broken. Summary in `docs/research/referee_audit_v3_s71-78.json`. v3 after PR #55: 4 of 4; overall v3 8 of 12.

## Seeds 71-78 (v3, before PR #58; read 2026-11-30)
- Kept 14 of 24: 2, 2, 2, 2, 1, 2, 1, 2. Labels: 0.00: 10, 0.33: 1, 0.67: 2, 1.00: 1.
- Level 2 (`runs/stats_v3_s71-78`): folder words median 38,327 (pass), documents median 8, criteria median 9.5
  (soft miss), attempts all-pass 19% (8 of 42), criteria passed 85.1% (LAB 10%, 86.1%: within 15 and 5 points).
  Issue criteria 75.8%, fact 86.7%, negative 93.6%.
- Seed 77-78 rejections, all correct: s77-m0002 issue_check (I3 findable from the agreement alone; I5 order fully
  performed, not actionable), s77-m0003 issue_check (I4: the side letter restates the whole amended renewal clause,
  findable alone), s78-m0002 consistency (drafter added "for bulk shipments" to the base malt price).
- Findable alone in 71-78: 5 of 24 matters. PR #58 (ledger writer keeps the halves apart) merged 15:08 (6821f71),
  live from seed 79.

## v3 seeds 62-70 overall (2026-11-29)
- 22 kept of 27 matters. Seeds 68, 69, 70 all 3 of 3, so no new rejections to read. Losses: issue_check findable
  alone 3, consistency 1 (all correct), issue_check false 1 (s65-m0002, fixed PR #51).
- Labels: 0.00 on 19 of 22, 0.67 on 3. Level 2 (`runs/stats_v3_s62-70`): folder words median 34,675 (pass),
  documents median 7.5, criteria median 10 (soft miss), attempts all-pass 9.1% (6 of 66), criteria 82.4%.
- 19 of 22 unsolved is the open worry: the level 1 audit and the strong-model check (Opus solves an unsolved task
  once) must show they are hard, not unfair.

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
1. When the LAB chain (PID 21277) ends: check `runs/lab_sample/chain_v3.out` (0 grading errors), compare ours_v3 with
   LAB's 30 (all-pass 10%, criteria 86.1%; level 3 wants within 15 and 5 points), write both into
   `docs/research/lab_harness.md`, commit `runs/lab_sample/summary.json`. (The drawn v3 rubrics are the pre-drop ones.)
2. When the drop pass (PID 26313) ends: commit the relabelled task files (run-output rule, `git add -f` the changed
   accepted/ files without solver/), and its summary as `docs/research/referee_drop_v3.json`; record drops per class.
3. Decide M4 cycle 1 (v3). Level 1 is the miss (5 of 8 post-#55 clean, all misses fact criteria). If the drop step is
   adopted as part of the pipeline, the next audit must be on a fresh batch after the drop step, on tasks the drop
   pass has seen (an audit by the same referee is then a check of residual unfairness; say so). Level 2: folder words
   pass, checklist soft miss. Level 3: from item 1. If v3 plus the drop step is good enough, add the drop step to
   `ltg batch` (after labels, `--referee-config`), then M5 from seed 87 at night, and the lab mate's next order.
4. Lab mate labels his seeds 500-507 (issue #36, no reply since the reopen on 2026-11-23); do not label them here.

## Needs Sirui
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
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
