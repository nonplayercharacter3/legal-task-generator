STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-02 19:05, autopilot iteration 49.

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
- Generation-only batch v3 seeds 83-86 (`--no-label`), PID 37300, log `runs/batch_v3_s83-86_gen.log`. Seeds 83, 84,
  85: 3 of 3 each (ddf443d, aa9141c, e6f9c1a). Seed 86 hit the session limit at 14:23 (all 3 matters in error), then
  the laptop slept about 16:10 to 18:55; the wall-clock wait (PR #60) resumes it. Expected end about 19:45.
- Chained labelling, PID 23687 (`.inbox/2026-12-02-label/chain.sh`, log `runs/batch_v3_s82-86_label.log`): waits for
  PID 37300 to exit, then `ltg batch --seeds 82-86` with `--label-config configs/pilot_nrp_solver.toml` (labels and
  commits finished seeds). NRP healthy again at 18:58 (streamed 400 words in 14 s). Expected end about 23:30.

## Strong-model check, v3 s71-78 (done 2026-11-30 17:43, 9469b22)
- Opus solved each Qwen-unsolved task once: s73-m0002 passed; s76-m0001 and s78-m0003 failed only C6, a background
  fact (product list; Initial Term length plus end date in one item). Both dropped: s76-m0001 Qwen 0/3 -> 1/3,
  s78-m0003 stays 0/3 (C3, Opus passed it: a genuine miss). So 3 of 3 "unsolved" are passable by a strong model.
- Fact criteria in v3 fail 16% of Qwen attempts; always-failed fact items: s69-m0003 C7 (not checked) and s76 C6.
  Too small a class for a prompt fix now; watch it in the 79-86 audit.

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

## Level 1 referee audit, v3 seeds 62-69 (4 tasks, 2026-11-28, bc07e71)
- 2 of 4 clean (s63-m0001, s68-m0001); target 90%. Summary in `docs/research/referee_audit_v3_s62-69.json`.
- s65-m0003: I3 not real (an Order Form definition scoped "in this Order Form" read as changing the License
  Agreement); C3 broken. s67-m0001: C3 too strict (one of two reasonable readings of "malt beverages"), C7 too strict
  (deal-terms recap). All three criteria dropped (`scripts/drop_criteria.py`); labels stay 0/3 (genuine misses left).
- Always-failed criteria in the 4 tasks: 4 genuine misses, 1 too strict, 1 broken: unsolved tasks are mostly hard.
- One prompt fix per class: PR #55, merged (e61e442), live from seed 71.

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
0. 2026-12-02 19:05: labels for 82-86 are chained (Running jobs). When they end: check the label commits, then item 1.
0. 2026-12-01 17:23 (Sirui She's session, her choice): NRP `qwen3-small` degraded from ~16:15 (about 3 tokens/s on a
   streamed test, 5 solver calls hung 20 min and failed "stream ended before a finish_reason"; not our rate limit:
   47,999 of 48,000 left). Batch s79-86 (PID 55040) was killed during seed 82's labels (SIGKILL, threads stuck in
   reads; lock removed by hand). Generation continues without labels: `ltg batch --seeds 83-86 --no-label`, PID 37300,
   log `runs/batch_v3_s83-86_gen.log`, expected end about 22:30. Seeds 79-81 are labelled; s82 (2 tasks, label_pending)
   and 83-86 are not. Next: once NRP answers a streamed 400-word test at normal speed (well under a minute), label
   them with `ltg batch --config configs/pilot_generate_v3.toml --seeds 82-86 --out-pattern 'runs/pilot{seed}_v3'
   --label-config configs/pilot_nrp_solver.toml --author "Sirui She <shesirui1902@gmail.com>"` (finished seeds only
   label and commit). If NRP is still slow the next morning, use the vLLM pod (`configs/vllm_nautilus_solver.toml`)
   and delete it after.
0. 2026-12-01 12:33 (Sirui She's session): batch s79-86 was stuck in seed 80's usage-limit wait (limit 20:08, laptop
   asleep 22:56 to 12:32, log still "103 min left"): `_wait` counted sleeps, which do not advance while macOS sleeps.
   Restarted by hand as PID 55040 (resumed seed 80); PR #60 merged (waits end by the wall clock). The running batch
   has the old code; batches started from now on have the fix.
1. When batch 79-86 ends: read its rejections, count findable-alone (PR #58's target; 5 of 24 in 71-78). Close #56
   once it ran through the night. Level 1 audit of 4 tasks from it (post-#55 sample to 8; target 90% clean).
2. Level 3 for v3 through LAB's harness, in the day, not during a batch: `runs/lab_venv/bin/python
   scripts/lab_sample.py draw-v3` (PR #59: 11 dev/test v3 tasks first, then train to 20), then `... run ours_v3`,
   then the regrade pass as in `runs/lab_sample/chain_v2.sh`. Compare with LAB's 30 (same tag s1).
3. Then decide M4 cycle 1 (v3): level 1 audit post-#55, level 2 (passes but soft checklist size), level 3.
   Qwen solved-once rate on v3 so far: about 8 of 36 (22%, needs 10%).
4. Lab mate labels his seeds 500-507 (issue #36, no reply since the reopen on 2026-11-23); do not label them here.
   When he finishes, post his next order in the same iteration: v3 seeds 508-515. Test-run first.

## Needs Sirui
- #56 again 2026-12-02: laptop slept 19:20 to 12:39; batch resumed by itself (PR #60 wall-clock wait worked).
- #56 (2026-11-29): laptop asleep with lid closed on battery; batch s71-78 stalled. Plug in and open the lid.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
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
