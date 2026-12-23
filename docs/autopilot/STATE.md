STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-22 10:00, autopilot iteration 113.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Speed-up to 250 (2026-12-22 18:20, Sirui She; she raised her Claude limit). Do this when batch 149-156 ends:**
1. Two generation batches at once, `--no-label`, same flags as 149-156:
   - Batch A: seeds 157-164 in the main checkout, commits to `main` as usual (`runs/batch_v5_s157-164.log`).
   - Batch B: seeds 165-172 in its own worktree, `git worktree add ~/Projects/ltg-batch2 -b batch/v5-s165-172 main`
     (there, not under `ltg-wt/`: `reference_dirs = ["../harvey-labs"]` resolves from the working folder). In it,
     `ln -s ~/Projects/legal-task-generator/.venv .venv`, `mkdir runs && ln -s ~/Projects/legal-task-generator/runs/.decontam_cache runs/.decontam_cache`,
     then run with `--branch batch/v5-s165-172` (it cannot commit to `main` from a worktree; it opens one PR). Merge
     that PR when the batch ends, then remove the worktree and branch.
2. One label pass for everything pending (149-172 once committed, the lab mate's tasks once merged) with
   `--label-parallel 3` (3 x concurrency 2 = 6 NRP requests, the cap). Not beside another label run.
3. Commit the lab mate's 508-515 labels (`lm_label: end` at 18:00) first, by the run-output rule.
4. **PR #100 (lab mate, check roles to Sonnet): do not merge before M5 reaches 250.** v5's levels 1-3 passed with
   those roles on Opus; changing them mid-dataset changes v5. Say so on the PR; revisit after M5.
5. **Do not collide with the lab mate.** He now runs `runs/lm_autopilot.sh` nonstop: v5 seeds 516 up in batches of 8,
   branches `lm/v5-s<a>-<b>`, folders `runs/lm_s<seed>_v5`, one PR per batch (#101 is 516-523). Our seeds stay below
   500 (next free after 172: 173). Never generate, label or edit his folders while they exist only on his branch:
   label them only after his PR is merged into `main`. Merge his batch PRs in seed order (his loop stacks each
   branch on the previous one). Never push to his branches.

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
- [ ] M5 250 tasks on v5, test split at least 30. v5 so far: 148 accepted folders (ours 129 over s97-s148, lab mate 19 over 508-515; the "129" written on 2026-12-20 counted 3 twice). Level 2 at 148 PASSES (2026-12-22, LOG). Level 1 audit at 148 PASSES (2026-12-22): 9 of 10 clean (`docs/research/referee_audit_v5_s131-147.json`); s142-m0003 C3 (too strict) dropped. Split now: train 114, dev 18, test 16, so the final export needs `--ratios` to reach 30 test tasks. Next audit and level 2 at about 200
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB running, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **RUNNING: batch 149-156, `--no-label`** (PID 97548, started 2026-12-22 09:54, log `runs/batch_v5_s149-156.log`):
  generation only, because the lab mate label run is beside it. Expected end: 2026-12-22 evening. Its tasks stay
  `label_pending`; see Next 2 for the command that labels them.
- **(ended) Batch 141-148** (exit 0, 2026-12-22 09:53): 22 of 24 accepted, labels 0.00: 11, 0.33: 4, 0.67: 5, 1.00: 2;
  rejections read (below).
- **RUNNING: lab mate's 508-515 labels + referee, try 3** (PID 95537, started 2026-12-22 08:41, log
  `runs/lm_label/run.log`, 17 tasks pending, no generation beside it). Ends with "lm_label: end"; then commit
  `runs/lm_s5*_v5` by the run-output rule. Expected end: 2026-12-22 night.
- **s122-m0003 and s127-m0003 have no referee verdict** (Opus's safeguards refuse their referee prompt; PR #96 caches it
  as `refused`). Their criteria stay as labelled; not rephrasing around it.
- **M6 (b) stopped, not running.** Try 6 got an A100 at 2026-12-14 00:10 after about 40 h Pending (so the cluster can
  schedule it; the two-day rule is not hit), but the laptop slept on battery right after, the script's model-list wait
  ran out across the sleep, and it printed "adapter not served" at 01:11 and deleted the pod (log
  `runs/m6/eval_b1f.log`). Cause is laptop sleep, not vLLM. Done 2026-12-14 21:10: `runs/m6/eval_b.sh` now waits for AC power before
  applying the pod and deletes it if on battery at "ready", and saves `kubectl logs` when the adapter is not served.
  Next try after the generation hold lifts and between batches (LAB grading is Opus-heavy): chunks 1-3 as planned (8, 12 (b), 10 (c)). Before a rerun, delete any m6b `scores.json` with
  `n_grading_errors > 0`.

## M5 rejections (watch list)
- Seeds 141-148 (2 rejections, read 2026-12-22): s146-m0001 `issue_check`, FALSE: the Order Form defines Final
  Acceptance as planned, but with 13 words inside the detect term and the matcher allowed 4; fixed by PR #99 (59971f0,
  now 15). s141-m0002 `issue_check`, correct: I2 (change of control in the TSA) is findable from the TSA alone, the
  2026-11-17 two-document class. No `consistency` rejection in 24 matters, so the PR #98 drafter rule seems to work.
- Seeds 133-138 (3 rejections, read 2026-12-20): s133-m0003 and s134-m0003 `consistency`, correct by rule: a
  supporting document added items to a defined list fact (Facilities "together with the loading docks ..."; Products
  "together with related options, accessories ..."). 4th case of the class (s112-m0001, s512-m0002): fixed by drafter
  rule PR #98 (a5461df, from seed 141). s137-m0002 `leak_check`: ledger writer named a file
  `closing_side_letter_lease_guarantee.md`, holding I4's detect term "Lease Guarantee"; 2nd case with s115-m0001;
  prompt already forbids it; if a 3rd: check filenames against detect terms in `validate_ledger` with a ledger retry.
- Older rejections (seeds 110-124) are in LOG.md, iteration 113. Classes still open, each to fix only if it grows:
  `ledger_schema` issues contradicting facts in their own document (3 of about 80); a filename holding a detect term
  (2 cases); a gold failing a format criterion on an aside (s110-m0001, 1 case).

## M3/M4 numbers
- In `docs/research/lab_harness.md` and LOG.md (moved out of STATE.md 2026-12-15 to keep it short).

## Next
1. Level 1 for v5 is complete (strong check and drop rate written into `docs/research/lab_harness.md`).
2. When batch 149-156 ends: read its rejections, then wait for "lm_label: end" in `runs/lm_label/run.log` and commit
   `runs/lm_s5*_v5`. Then label 149-156 by running the same `ltg batch` command without `--no-label`, with
   `--label-config configs/pilot_nrp_solver.toml --referee-config configs/pilot_generate_v5.toml` (finished seeds are
   not regenerated, only pending labels run). A normal batch beside a label run hit the 5-hour limit on 2026-12-19.
   M6 (b) chunk 1 goes in when nothing else is running, if an A100 comes within about 3 h.
3. M6 arm B: (a) written into `pilot_finetune.md`. (b)+(c): adapter on LAB in 3 daytime chunks (Running jobs),
   compared with M3's `s1` base scores; then write the arm B result into `docs/research/` and decide arm A (needs 150
   v5 train tasks, so after M5).
4. Lab mate: v5 seeds 516-523 `--no-label` (#36, posted 2026-12-19 02:28; he reported 508-515 done 2026-12-19 12:27,
   19 of 24). He has not started 516-523 yet (checked 2026-12-22 09:54: no branch; Sirui She reminded him 2026-12-21 16:46).

## Needs Sirui
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #71 closed 2026-12-22: a full night without sleep (2026-12-21 to 22, on AC). `SleepDisabled` is still 0: keep the lid open.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-20: drafter rule against added items in list facts (PR #98) after 4 correct-but-wasted `consistency`
  rejections; prompt only, tightens the existing "exactly as given" rule, so v5 stays the evaluated version.
- 2026-12-19: label retries reuse finished solver attempts (PR #97): attempts are independent draws, so keeping
  the ones that finished does not bias the label, and a timeout no longer costs a whole task's hour.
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
- Decisions from 2026-11-17 to 2026-11-29: moved to LOG.md (iteration 97).

## Lab mate
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him),
  rewritten 2026-11-17 16:35 for `ltg batch`, and 18:26 with a "For Aarush: start here" block, no NRP key, and only
  two comments (started; ended or failed) (seeds 500-507, `configs/pilot_generate_v2.toml`, `runs/lm_s{seed}_v2`,
  `--no-label`, `--branch lm/v2-s500-507`); every command test-run on the fake backend in a scratch clone first.
- Done: v2 batch seeds 500-507, 20 of 24 accepted (his comment on #36, 2026-11-21 02:41 PST). Seed 500 via PR #45;
  501-507 sat on his branch with no PR because `ltg batch` cached the first PR as open: autopilot opened and merged
  PR #46, fixed the tool in PR #47, told him on #36. Order of 2026-11-21 (label 500-507) never started.
  Current order (2026-12-19 02:28, main 6cf9013): v5 batch seeds 516-523, branch `lm/v5-s516-523`, test-run on the fake backend first. Previous order: v5 batch seeds 508-515 (PR #95 seeds 513 3/3, 514 2/3, 515 2/3 merged 6cf9013; 19 of 24 over 508-515; s514-m0002 `issue_check` correct, detect term not carried verbatim; s515-m0003 `consistency` correct, MSA adds an SOW exception to the order of precedence F8; started 2026-12-18 00:17 PST, PID 17813 on his machine; PR #91 seed 508, PR #92 seed 509 merged 8435846, PR #93 seed 510 (3 of 3) merged 4600a30, PR #94 seeds 511 (3 of 3) and 512 (2 of 3; s512-m0002 `consistency` correct, the guaranty's Products adds spare parts and accessories, F10) merged 111316f; 513-515 still running; s509-m0001 `issue_check` correct, I5 findable from the APA alone, 2026-11-17 class), `runs/lm_s{seed}_v5`, `--no-label`,
  `--branch lm/v5-s508-515`; test-run on the fake backend in a scratch clone first.
  When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
