STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-15 11:25, autopilot iteration 94.

## Goal
A one-command batch tool (`ltg batch`) that builds a dataset of LAB-like contract-review tasks, with the tasks shown
to be sound, LAB-like and useful for training (EVALUATION.md), at least 250 of them, handed to the lab's post-training
agent. Full definition of done: PROMPT.md.

## Where things are (2026-12-03)
- Pool: v1 87 tasks (too easy, too small), v2 33 ours + 20 lab mate's (unlabelled), v3 about 79 (seeds 62-87).
- **M4 done 2026-12-13:** Sirui She chose A on #77 (closed): level 3 all-pass is read length-matched
  (`scripts/length_matched_allpass.py`, PR #87: LAB 39.7% vs ours 35% on v5), so v5 passes levels 1 to 3. No v6.
  M5 runs on v5 (`configs/pilot_generate_v5.toml`).
- LAB baseline done (M3). `ltg batch` has a referee step (`--referee-config`, PR #64).
- Handoff code exists (`scripts/build_handoff.py`, `scripts/handoff_evaluate.py`). M6 plan in `docs/autopilot/pilot_finetune.md`.
- kubectl works again since 2026-11-27; no ltg pods or jobs in `ecepxie`.

## Milestones
- [x] M0 Bootstrap: docs in `docs/autopilot/`, loop script PR #37, label `needs-sirui`, lab-mate issue #36 (old #20 closed)
- [x] M1 `ltg batch` command: PR #39 (tests in `tests/test_batch.py`, README section); lab mate told on #36
- [x] M2 At least 20 v2 tasks, labelled: 30 accepted (s45-s60), 24 labelled by 2026-11-18
- [x] M3 LAB baseline frozen and scored; v2 tasks through LAB's tool: 264fbd2 (`docs/research/lab_harness.md`)
- [x] M4 Generator passes EVALUATION.md levels 1-3. v2: level 2 miss (folder words). Cycle 1 v3 (PR #50): level 1 miss (5 of 8 clean), level 3 items 0.4 points out. Cycle 2 v4 (PR #63-#65): level 3 items 8.4 points out (addressee criteria). Cycle 3 v5 (PR #68): level 1 audit pass (9 of 10), level 2 pass, level 3 items pass, all-pass miss (25 points; length-matched 38.9% vs 35%); strong check done (no item failed by both Opus and Qwen); M4 PASSED on #77 option A (2026-12-13), length-matched all-pass script PR #87
- [ ] M5 250 tasks on v5, test split at least 30. v5 so far: 36 tasks (s97-s111). First M5 batch s109-116 running (seed 112 since 11:17)
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB running, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **HOLD (Sirui She, 2026-12-15 13:50): no Opus generation until she says go.** Do not start any batch that
  generates (seeds 114 up) and do not run Opus-heavy work; labelling and the referee may run. A watcher (Sirui She's
  session) lets the 112-124 batch finish seed 112, kills it the moment it logs "seed 114 try 1", then labels and
  referees seed 113 only (`ltg batch --seeds 113`, log `runs/batch_v5_s113_label.log`). On "go": seeds 114-124 with
  `--retry-wait 5 --label-parallel 2` (PR #89 code).
- **M5 v5 batch seeds 112-124, pipelined** (PID 59988, log `runs/batch_v5_s112-124.log`, started 2026-12-15 11:54 by
  Sirui She's session): PR #88 merged (ad19938), `--retry-wait 5`. Seed 112 relabels s112-m0002 while seed 113
  generates. Replaced the 109-116 batch below, stopped at 11:53 during s112-m0002's first label attempt (SIGTERM
  did not end it within 30 s, blocked in NRP calls; SIGKILL, lock folder removed by hand, nothing committed lost).
  Check: `grep "batch:" runs/batch_v5_s112-124.log | tail`. Seed 112's two rejections are still to be read.
- **(ended) M5 v5 batch seeds 109-116** (PID 70492, log `runs/batch_v5_s109-116.log`, started 2026-12-14 07:17): generate,
  label (qwen3-small), referee drops, commits to main per seed. The only heavy Opus job. Seed 109 try 1 (07:17-17:15)
  lost all 3 matters to `ENOTFOUND` (laptop slept); try 2 and 3 (17:56-22:03): **3 of 3 accepted** (s109-m0002's
  content-filter error passed on try 3), committed 2709c24; labelling seed 109 since 22:03. Laptop on AC, 100% (23:10).
  Seed 109 labelled (fc8e5e9; 1 label error retried once, referee 3 of 3 clean). Seed 110 (01:12-01:54): 2 of 3
  accepted (5d1190b), labelled and refereed (82b3132, bc56f93). Seed 111 try 1 (03:58-04:42): 2 of 3, 1 error at a
  Claude usage limit; the batch waited 89 min and resumed: **3 of 3 accepted** (df2aff9), labelling since 06:14.
  Seed 111 label try 1 (06:14-08:06): all 3 tasks errored on solver read timeouts (NRP slow; endpoint answered
  in 0.5 s at 08:17); the batch waits 30 min and retries (about 08:37) by itself.
  Seed 111 labelled after 3 tries (3676955): m0001 1.00, m0002 0.67, m0003 1.00; referee 2 of 3 clean, one
  sometimes-passed criterion dropped in s111-m0002 (83681f6). Seed 112 try 1 started 11:17.
  v5 tasks now 36.
  Check: `grep "batch:" runs/batch_v5_s109-116.log | tail`.
  Read every rejection (M5 rule). If the content filter blocks s109-m0002 on every try, leave it as an error (not a
  defect class unless it recurs on other seeds).
- **M6 (b) stopped, not running.** Try 6 got an A100 at 2026-12-14 00:10 after about 40 h Pending (so the cluster can
  schedule it; the two-day rule is not hit), but the laptop slept on battery right after, the script's model-list wait
  ran out across the sleep, and it printed "adapter not served" at 01:11 and deleted the pod (log
  `runs/m6/eval_b1f.log`). Cause is laptop sleep, not vLLM. Done 2026-12-14 21:10: `runs/m6/eval_b.sh` now waits for AC power before
  applying the pod and deletes it if on battery at "ready", and saves `kubectl logs` when the adapter is not served.
  Next try after the batch (one heavy Opus job at a time): chunks 1-3 as planned (8, 12 (b), 10 (c)). Before a rerun, delete any m6b `scores.json` with
  `n_grading_errors > 0`.

## M5 rejections (watch list)
- s110-m0001 `rubric_tests`, FALSE: gold failed format criterion C8 ("for each issue it raises, gives the location
  (document and section)...") because the judge applied it to an "Other observations" aside with no section. First
  gold failure on a format criterion in v3-v5; not fixed (one case). If it recurs: the rubric writer scopes format
  criteria to the memo's issues, or the answer writer gives every aside a location.

## M4 v5 level 1 (2026-12-10)
- Referee audit, 10 random post-drop v5 tasks (`--seed 5`, `docs/research/referee_audit_v5_s97-108.json`): 9 of 10
  clean, PASS (bar 90%). The first read said 7 of 10: s97-m0002 and s107-m0002 were flagged only for criteria the
  batch referee had already dropped (audit bug, PR #79 merged). The one finding: s101-m0003 C2 too strict (demands
  a disputed conclusion on per-component billing), dropped with `scripts/drop_criteria.py` (label 2/3 unchanged).
  Always-failed criteria: 5 genuine misses, 0 too strict, 0 broken.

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

## M3 result (LAB harness, same model and judge, tag s1, 0 grading errors)
- LAB 30: all-pass 3 (10%), criteria 1,660 of 1,927 (86.1%), median 60.5 criteria, 1,747 judge calls (last pass).
- Ours v2 20: all-pass 3 (15%), criteria 167 of 202 (82.7%), median 10 criteria, 202 judge calls.
- Level 3 passes on v2 (within 15 and 5 points; 18 of 33 labelled v2 tasks solved at least once). Bootstrap 95%:
  all-pass -13 to +25 points, items -11.8 to +6.4.

## Next
1. Level 1 for v5 is complete (strong check and drop rate written into `docs/research/lab_harness.md`).
2. M5: chain v5 batches (next 125-137) with the same command as the running 113-124 batch (`ps` or STATE above:
   `--label-config configs/pilot_nrp_solver.toml --referee-config configs/pilot_generate_v5.toml --retry-wait 5
   --label-parallel 2`, pipelined by default since PR #88, generation never waits since PR #89); level 1 audit and level 2 stats every 50 new v5 tasks.
3. M6 arm B: (a) written into `pilot_finetune.md`. (b)+(c): adapter on LAB in 3 daytime chunks (Running jobs),
   compared with M3's `s1` base scores; then write the arm B result into `docs/research/` and decide arm A (needs 150
   v5 train tasks, so after M5).
4. Lab mate: v5 seeds 508-515 `--no-label` (#36, posted 2026-12-14); label and referee his tasks here after his PR.

## Needs Sirui
- #71 (2026-12-08): laptop slept 12 hours overnight with the lid closed on battery; `SleepDisabled` is 0 again.
  Asked: lid open and charger in, or `sudo pmset -a disablesleep 1`. Close after a night without sleep.
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-15 (Sirui She): PR #89: generation never waits for labels, and `--label-parallel 2` labels two seeds at once
  (2 x concurrency 2 = 4 tasks, under NRP's 8). After #88 alone, seed 114 waited an hour (12:37-13:39) on seed 112's
  one-task relabel. Labelling also calls the Opus judge, but lightly; generation stays the one heavy Opus job.
- 2026-12-15 (Sirui She): speed up M5. (1) PR #88: `ltg batch` labels a seed while the next one generates (labelling
  took about 75% of a seed's time, Opus idle); still one heavy Opus job, since labelling runs Qwen. (2) Batches from
  seed 117 pass `--retry-wait 5` (the 30-minute wait after NRP timeouts cost 30 to 90 min in 3 of seeds 109-112).
  Expected: about 1 to 1.5 h per seed instead of 2.5 to 3, so M5 in about a week instead of two.
- 2026-12-14: lab mate's order changed from labelling v2 seeds 500-507 (no reply since 2026-11-23, and v2 tasks do
  not count toward the 250) to a v5 batch, seeds 508-515, `--no-label`; we label and referee his tasks.
- 2026-12-14: length-matched all-pass computed exactly (math.comb), not by 20,000 draws (which moved about a point by seed).
- 2026-12-13 (Sirui She, #77 option A): level 3 all-pass is read length-matched; v5 passes M4; no v6.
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
  PR #46, fixed the tool in PR #47, told him on #36. Order of 2026-11-21 (label 500-507) never started.
  Current order (2026-12-14 11:21, main ab4b66b): v5 batch seeds 508-515, `runs/lm_s{seed}_v5`, `--no-label`,
  `--branch lm/v5-s508-515`; test-run on the fake backend in a scratch clone first.
  When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
