STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-11-29 01:20, autopilot iteration 38.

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
- `ltg batch` v3, seeds 71-78 (PID 51069, log `runs/batch_v3_s71-78.log`, out `runs/pilot{seed}_v3`), started
  2026-11-29 01:09 on main 6746c23, so with PR #51, #52 and #55 (first seeds with the level 1 fixes). Generates and
  labels each seed and commits it; about 2 h per seed generated plus labels, expected end around 2026-11-30 00:00.
- Referee audit of s70-m0001..3 and s64-m0001 (PID 51189, log `runs/audit_v3_s64-70.log`, out
  `runs/audit_v3_s64-70`), 4 Opus calls, about 15 min. Result goes to `docs/research/referee_audit_v3_s64-70.json`.

## v3 seeds 62-70 overall (2026-11-29)
- 22 kept of 27 matters. Seeds 68, 69, 70 all 3 of 3, so no new rejections to read. Losses: issue_check findable
  alone 3, consistency 1 (all correct), issue_check false 1 (s65-m0002, fixed PR #51).
- Labels: 0.00 on 19 of 22, 0.67 on 3. Level 2 (`runs/stats_v3_s62-70`): folder words median 34,675 (pass),
  documents median 7.5, criteria median 10 (soft miss), attempts all-pass 9.1% (6 of 66), criteria 82.4%.
- 19 of 22 unsolved is the open worry: the level 1 audit and the strong-model check (Opus solves an unsolved task
  once) must show they are hard, not unfair.

## Level 1 referee audit, v3 seeds 62-69 (4 tasks, 2026-11-28, bc07e71)
- 2 of 4 clean (s63-m0001, s68-m0001); target 90%. Summary in `docs/research/referee_audit_v3_s62-69.json`.
- s65-m0003: I3 not real (an Order Form definition scoped "in this Order Form" read as changing the License
  Agreement); C3 broken. s67-m0001: C3 too strict (one of two reasonable readings of "malt beverages"), C7 too strict
  (deal-terms recap). All three criteria dropped (`scripts/drop_criteria.py`); labels stay 0/3 (genuine misses left).
- Always-failed criteria in the 4 tasks: 4 genuine misses, 1 too strict, 1 broken: unsolved tasks are mostly hard.
- One prompt fix per class: PR #55, merged (e61e442), live from seed 71.

## v3 level 2 stats, seeds 62-69 (19 tasks, `scripts/dataset_stats.py`, 2026-11-28)
- Folder words median 34,535 (min 26,507; pass, needs 20,000). Documents median 8, instruction median 71 words,
  naming every file 0%, criteria median 11 (soft miss, needs 20). 98 issues, 10 issue types.
- Labels (16 tasks, 48 attempts): all-pass 8.3%, criteria 81.4% (LAB 10% and 86.1%: within 15 and 5 points).
  Unsolved 14 of 19: the level 1 referee audit must say whether they are hard or too strict.
  Issue criteria pass 69.8%, fact 85.3%, negative 92.7%.
- Referee audit script: PR #54, merged (`scripts/referee_audit.py`, one Opus call per task).

## v3 seeds 66-67 (read 2026-11-27)
- 66: 3 of 3 (labels 0.00, 0.00, 0.67). 67: 1 of 3 (label 0.00). Both 67 rejections at issue_check, correct, known
  class: a two-document issue findable from one document (s67-m0002 I6: the side letter alone shows it rewrites the
  Fundamental Representations definition; s67-m0003 I1: the TSA's narrow definition alone shows the gap).
- v3 so far (62-68): 15 kept of 21 decided; issue_check findable-alone losses 3 (s62-m0002, s67-m0002, s67-m0003).
  Decide after seed 70 whether that class is rising with longer drafting.

## v3 seeds 63-65 (read 2026-11-26)
- 8 of 9 kept (63: 3, 64: 3, 65: 2). Folder words 31,600 to 43,800 per task (level 2 length met on all).
- Labels 63-64 (qwen3-small): 0.00 on 5 of 6, 0.67 on 1. Too many unsolved to trust yet: the level 1 audit must check
  whether they fail on too-strict criteria (as 5 of 13 did in rounds 20-27) or are truly hard.
- s65-m0002 rejected at issue_check, **false**: detect term "received on September 3, 2026", letter says "received
  the September Notice on September 3, 2026". Second of this class (s502-m0002). Fixed in PR #51 (`gates.has_term`:
  the term's words in order, up to 4 words inserted).

## v3 round seed 62 (read 2026-11-23)
- 1 of 3 kept: s62-m0003 (SPA, boutique hotels, 6 documents, 5 issues, 10 criteria), Qwen 0.00 (unsolved; C2 and C5
  failed in all 3 attempts, 35 of 50 steps, every file opened). Folder 30,461 words (main 11,250, others 2,741 to
  4,483): level 2 folder length met on this task. Instruction and rubric read: sound.
- Both rejections correct, known classes: s62-m0001 consistency (drafter added fallback courts to an exclusive
  Chancery forum); s62-m0002 issue_check I5 (two-document issue findable from the guaranty alone, its recital lists
  the services). Longer drafting may make both classes more frequent; seeds 63-70 will show it.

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
1. When PID 51189 ends: read its summary, commit it as `docs/research/referee_audit_v3_s64-70.json`, drop any broken
   or too-strict criteria (`scripts/drop_criteria.py`), and fix any new defect class by PR (live for later seeds).
   Level 1 rate so far: 2 of 4 clean on v3 before PR #55.
2. As seeds 71-78 land: read every rejection; then audit 4 of their tasks to see whether PR #55 raised the clean
   rate toward 90%. That decides M4 cycle 1 (v3 + PR #55) pass or fail.
3. Strong-model check on 3 unsolved v3 tasks (Opus solves once, EVALUATION.md level 1) after the batch, not during
   it (one heavy Opus job at a time). Then level 3 through LAB's harness (set `ours_v3`).
4. Lab mate labels his seeds 500-507 (issue #36, no reply since the reopen on 2026-11-23); do not label them here.
   When he finishes, post his next order in the same iteration: v3 seeds 508-515 if the s71-78 audit is clean
   enough, else 8 more seeds on v2. Test-run first.

## Needs Sirui
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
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
