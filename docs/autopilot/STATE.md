STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-13 09:45, autopilot iteration 86.

## Goal
A one-command batch tool (`ltg batch`) that builds a dataset of LAB-like contract-review tasks, with the tasks shown
to be sound, LAB-like and useful for training (EVALUATION.md), at least 250 of them, handed to the lab's post-training
agent. Full definition of done: PROMPT.md.

## Where things are (2026-12-03)
- Pool: v1 87 tasks (too easy, too small), v2 33 ours + 20 lab mate's (unlabelled), v3 about 79 (seeds 62-87).
- v3 and v4 failed M4 (see below); v5 (cycle 3, 25 tasks s97-s108) passes level 2 and level 3 items but misses
  level 3 all-pass (35% vs 10%), a length effect: asked Sirui She in #77 (recommend length-matched all-pass). No v6.
- LAB baseline done (M3). `ltg batch` has a referee step (`--referee-config`, PR #64).
- Handoff code exists (`scripts/build_handoff.py`, `scripts/handoff_evaluate.py`). M6 plan in `docs/autopilot/pilot_finetune.md`.
- kubectl works again since 2026-11-27; no ltg pods or jobs in `ecepxie`.

## Milestones
- [x] M0 Bootstrap: docs in `docs/autopilot/`, loop script PR #37, label `needs-sirui`, lab-mate issue #36 (old #20 closed)
- [x] M1 `ltg batch` command: PR #39 (tests in `tests/test_batch.py`, README section); lab mate told on #36
- [x] M2 At least 20 v2 tasks, labelled: 30 accepted (s45-s60), 24 labelled by 2026-11-18
- [x] M3 LAB baseline frozen and scored; v2 tasks through LAB's tool: 264fbd2 (`docs/research/lab_harness.md`)
- [ ] M4 Generator passes EVALUATION.md levels 1-3. v2: level 2 miss (folder words). Cycle 1 v3 (PR #50): level 1 miss (5 of 8 clean), level 3 items 0.4 points out. Cycle 2 v4 (PR #63-#65): level 3 items 8.4 points out (addressee criteria). Cycle 3 v5 (PR #68): level 1 audit pass (9 of 10), level 2 pass, level 3 items pass, all-pass miss (25 points; length-matched 38.9% vs 35%); strong check done (no item failed by both Opus and Qwen); only #77 left
- [ ] M5 250 tasks on the passing version, test split at least 30
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB running, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- M6 (b) chunk 1, sixth try, `runs/m6/eval_b.sh 8` (PID 31734, log `runs/m6/eval_b1f.log`, started 2026-12-12 08:43).
  Try 5 got a pod at 22:36 and ran 8 LAB tasks 23:02 to 02:05, but every task died with `APIConnectionError` after
  4 to 11 turns (kubectl port-forward dropping) and none was scored: 0 judge calls, no Claude usage. Both curl lines
  (adapter load, model list) printed nothing, so there was no proof the adapter was served. Fixes: PR #86 (client
  retries 30 times on the pod, about 4 min); the script now waits for `/v1/models`, loads the adapter and exits
  (deleting the pod) unless `arm-b-v1` is listed. Partial `m6b` folders moved to `runs/_trash/2026-12-12/m6b_chunk1/`.
  2026-12-13 09:40: still Pending (25 h); pod recreated with 4 CPUs (no help, nodes full). 21:30 check: Pending since 08:42. Quota is not the block (10 of 12 A100s); all 10 allowed us-west
  A100 80GB nodes (Fullerton, SDSU, SDSC minus the 3 bad ones) are full (another group in `ecepxie` runs about 13
  eval pods). The script waits forever; leave it. If still Pending at 2026-12-14 08:42 (two days), record it, open
  a `needs-sirui` issue and stop it (PROMPT M6 rule). Do not widen to other regions: weights load ~2 h there.
  Node exclusion is now just the three SDSC nodes that crashed (node-1-3, node-1-4, node-2-2). A100 quota was 12/12
  at 08:40, so expect Pending for hours. When ready: "adapter served" in the log, then about 3 h of LAB tasks plus
  Opus judging (the only heavy Opus job running). Check: `grep -E 'adapter|ready|done|crash' runs/m6/eval_b1f.log`,
  then `find runs/lab_root/results -path '*m6b/scores.json'`. If "adapter not served": read the load reply in the
  log and fix before retrying. Before a rerun, delete any m6b `scores.json` with `n_grading_errors > 0`.
  Then chunks 2 and 3 the same way (12 more (b), then 10 (c)).

## M4 v5 level 1 (2026-12-10)
- Referee audit, 10 random post-drop v5 tasks (`--seed 5`, `docs/research/referee_audit_v5_s97-108.json`): 9 of 10
  clean, PASS (bar 90%). The first read said 7 of 10: s97-m0002 and s107-m0002 were flagged only for criteria the
  batch referee had already dropped (audit bug, PR #79 merged). The one finding: s101-m0003 C2 too strict (demands
  a disputed conclusion on per-component billing), dropped with `scripts/drop_criteria.py` (label 2/3 unchanged).
  Always-failed criteria: 5 genuine misses, 0 too strict, 0 broken.

## v5 rejections before seed 106
Read and written up in LOG.md (2026-12-07 to 12-08). False ones fixed by PR #70 and #74; the rest correct, known classes
(drafter qualifier 7 times in about 120 matters, two-document issue findable from one document).

## M4 v5 so far (2026-12-10)
- Level 3 (20 v5 tasks, 221 judge calls, 0 grading errors, 0 missing memos): items 190 of 221 (86.0%) vs LAB 86.1%,
  PASS; all-pass 7 of 20 (35%) vs 3 of 30 (10%), MISS by 10 points (bootstrap +1.7 to +48.3). LAB rubrics cut to our
  sizes (random subsets of real verdicts): LAB all-pass 38.9%. Per-task mean 85.5% vs 81.8%. Issue #77 asks Sirui She
  A (length-matched all-pass, recommended), B (v6 longer checklists) or C (bigger LAB sample). Committed 2f838e9.
- Level 2 (25 tasks, `runs/stats_v5_s97-108`): PASS. Docs median 8, words median 40,851, instruction median 74,
  0% name every file, issues median 5, 10 issue types; criteria median 11 (soft miss). Labeller grades: all-pass
  20 of 75 attempts, items 89.2% (issue 79.6%, fact 95.1%, negative 97.0%, format 96.7%).
- Seeds 106-108 rejections, both FALSE, one class (the extractor returned a neighbouring provision): s106-m0002 (a
  letter restates 17.3's 60-180 day effective range, not the 30-day notice window; leaving it out is issue I2) and
  s107-m0001 (Affiliate definition instead of the MSA's Change of Control definition, which states the value but
  for one "the"). Fixed by PR #76 (merged 58ef258): matcher `other_provision` counts as silence outside the fact's
  own document; the own-document verbatim rule ignores articles.

## M4 v4 result (2026-12-07): FAIL
Level 3 items 77.8% vs 86.1% (8.4 points; all 11 format fails were "addressed to the supervising partner"). Level 1
audit 3 of 4 clean (background-fact criteria). Detail and earlier rejections in LOG.md iterations 61 to 63.

## M3 result (LAB harness, same model and judge, tag s1, 0 grading errors)
- LAB 30: all-pass 3 (10%), criteria 1,660 of 1,927 (86.1%), median 60.5 criteria, 1,747 judge calls (last pass).
- Ours v2 20: all-pass 3 (15%), criteria 167 of 202 (82.7%), median 10 criteria, 202 judge calls.
- Level 3 passes on v2 (within 15 and 5 points; 18 of 33 labelled v2 tasks solved at least once). Bootstrap 95%:
  all-pass -13 to +25 points, items -11.8 to +6.4.

## Next
1. Level 1 for v5 is complete (strong check and drop rate written into `docs/research/lab_harness.md`).
2. Then decide M4 with #77's answer: A and level 1 pass -> M5 (batches on v5 with `ltg batch`); level 1 miss on
   background-fact or one-route items -> v6 per the 12-08 rule, but only after #77 is answered. No answer yet: keep
   v5 batches off; do M6 and M7 preparation.
3. M6 arm B: (a) written into `pilot_finetune.md`. (b)+(c): adapter on LAB in 3 daytime chunks (Running jobs),
   compared with M3's `s1` base scores; then write the arm B result into `docs/research/` and decide arm A (needs 150
   v5 train tasks, so after M5).
4. Lab mate labels his seeds 500-507 (issue #36, no reply since 2026-11-23, pinged 2026-12-05).

## Needs Sirui
- #77 (2026-12-10): level 3 all-pass bar for v5 (A length-matched, recommended; B v6 longer checklists; C larger
  LAB sample). M4 waits on it. Commented 20:00 that levels 1 and 2 and level 3 items now pass.
- #71 (2026-12-08): laptop slept 12 hours overnight with the lid closed on battery; `SleepDisabled` is 0 again.
  Asked: lid open and charger in, or `sudo pmset -a disablesleep 1`. Close after a night without sleep.
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-11: M6 (b)+(c) base = M3's tag `s1` LAB scores (NRP qwen3-small is the pod's checkpoint; same harness,
  reasoning low, judge); only the adapter is run, saving about 1,750 Opus calls. Re-run the base on the pod only if
  the adapter's change is borderline.
- 2026-12-08 (Sirui She), v6 rule: if v5 passes level 3 but misses level 1 on items that demand a background fact or
  one route, run one more cycle (v6) aimed at that class (the rubric writer and/or the batch referee dropping such
  items), measured fresh like v5, without waiting for her. If v5 misses level 3 again (a third time), open a
  `needs-sirui` issue and do not start v6: the comparison itself needs rethinking (e.g. a larger LAB sample).
- 2026-12-08 (Sirui She): level 1 for v5 audits at least 10 random accepted v5 tasks after the batch's drops (still
  within EVALUATION.md's "10%, at least 3"; the 90% bar is unchanged): 4 tasks let one item decide it. The M4
  write-up also reports the batch referee's drop rate per seed (tasks with a drop, items dropped, by problem kind).
  Seed 99 had a drop in 3 of 3 tasks (5 items: background-fact and one-route), which v5 does not target; if the
  audit fails on that class again, it is the next defect class to fix.
- 2026-12-08: run the M6 fit test now, during the batch: it uses the GPU only, no Claude usage. Model facts from its
  HF config: `qwen3_5`, hybrid linear and full attention, native context 262k (no YaRN), vocab 248k (loss on the memo only).
- 2026-12-07 (Sirui She): the lab plans to train Qwen 27B, the labelling model; no second labeller is needed. The
  handoff targets Qwen 27B. M6 pilot trains Qwen 27B itself (QLoRA, 64k; fit order in
  `pilot_finetune.md`), with Qwen3-4B only as the fallback if 27B does not fit.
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
