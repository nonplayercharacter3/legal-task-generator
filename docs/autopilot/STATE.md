STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-23 21:15, autopilot iteration 122.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Speed-up to 250 (Sirui She, 2026-12-22; she raised her Claude limit). Started 18:28; standing rules:**
1. Up to two generation batches at once, `--no-label`. Batch B (165-172) ended and merged (#103); its worktree and branch
   are gone and its run files are in the main checkout. No new batch B unless the count says so.
2. One label run at a time, `--label-parallel 3` (6 NRP requests, the cap).
3. **PR #100 (lab mate, check roles to Sonnet): do not merge before M5 reaches 250** (said on the PR 2026-12-22).
4. **Do not collide with the lab mate.** He runs v5 batches of 8 from issue #36, now seeds 524-531,
   branches `lm/v5-s<a>-<b>`, folders `runs/lm_s<seed>_v5`, one PR per batch. Our seeds stay below 500 (next free: 181).
   Never generate, label or edit his folders while they exist only on his branch. Merge his batch PRs in seed order
   once a batch is complete. Never push to his branches.

**Review #104 (outside reviewer t2ance) worked through on 2026-12-23 (Sirui She's session). Three PRs, rules for each:**
- **PR #106** (gold memo header): the export filter is safe now; its one `ANSWER_WRITER` line changes v5's gold, so
  merge after M5 reaches 250. Rebuild any handoff export after the merge (168 of 177 gold memos had `[Associate]`).
- **PR #107** (issue verifier and drafter laid out for the cache): **merged 2026-12-23 (3aaa1f7) on Sirui She's word**, before
  250: she read the two flipped verdicts (s114-m0002 I2, s141-m0002 I2) and found both sound. Not neutral (74 of 76
  verdicts as stored) and the 3-matter round was not run, so read the `issue_check` rejections and the drafter's
  output of the first seeds generated after the merge. Batches restarted after it use the new layout.
- PRs #105, #108 to #112 merged 2026-12-23 (details in LOG.md). `issue_check` details may now carry `not_verified`.
- **PR #113** (a52407d): the attention kernels are tuned on a short backward before training. Merged 2026-12-23.
- **M6 arm A fits one A100 with every task kept:** v5's longest task is 91,217 tokens (198 tasks counted) and fit test 7
  passed at 92,160 (70.6 GiB peak); 94,208 and autocast at 98,304 ran out of memory. Train with `SEQ` 92,160, offload, no
  autocast. Recount tokens on the final export first: a task over 92,160 stops the Job.
- A reply to #104 is drafted for Sirui She to post; do not answer it yourself.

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
- [ ] M5 250 tasks on v5, test split at least 30. v5 at 21:10 on 2026-12-23: **240 accepted**
  (219 ours up to s177-m0002, 21 the lab mate's 516-523, PR #101 merged). The final export needs `--ratios` to reach 30 test tasks. Level 2 at 209 PASS.
  **Level 1 audit of 148-156: 8 of 10 clean, MISS (bar 90%)**; all four v5 audits together 35 of 40. Both misses are fact
  criteria that demand a background fact. Fix: a second referee pass over every v5 task before the final export, then a fresh audit (Next 5)
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB running, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- Laptop battery ran out at about 12:55 on 2026-12-23; all jobs restarted with resume at 14:17, now on AC power.
- (ended, Jobs and ConfigMap deleted 2026-12-23 19:05) Fit test 7: 92,160 fits, log `runs/m6/fit_test7.log`. Arm B retrain: 3
  epochs, dev loss 0.779, 0.747, 0.736, so epoch 3 is best; adapters in `/cache/ltg-sft/arm-b-v1-solver/epoch{1,2,3}`, log
  `runs/m6/train_arm_b_solver.log`. No ltg pods or jobs on the cluster.
- **RUNNING: batch A, seeds 173-180, `--no-label`** (PID 34003, log `runs/batch_v5_s173-180.log`, started 16:13), main
  checkout, commits to `main`. First batch with PR #112's matcher fix. Seeds 173 to 176: 1, 3, 2, 3 of 3;
  seed 177 running at 21:10. It does not have PR #114. Expected end: about midnight (35 to 45 minutes a seed).
- (ended) 157-164: 21 of 24 accepted (16:04). 165-172: 20 of 24 accepted (16:02), PR #103 merged.
- **RUNNING: labels and referee for 157-164 (21 tasks)** (PID 66679, log `runs/label_v5_s157-164.log`, started 21:02, lock
  `runs/.batch-label.lock`). It commits by itself; modified `runs/pilot157_v5` to `pilot164_v5` files in the checkout are
  its live output: leave them alone. Expected end: 2026-12-24 morning (a guess).
- (ended) Labels 149-156, exit 0, 20:52: 20 of 20 labelled (0.00: 11, 0.33: 4, 0.67: 4, 1.00: 1).
- (ended) Labels for the lab mate's 508-515, exit 0, 08:43: 19 of 19 labelled (0.00: 6, 0.33: 8, 0.67: 3, 1.00: 2).
- **s122-m0003 and s127-m0003 have no referee verdict** (Opus's safeguards refuse their referee prompt; PR #96 caches it
  as `refused`). Their criteria stay as labelled; not rephrasing around it.
- M6 (b) is ready to start: `runs/m6/eval_b.sh 8` now serves the retrained adapter (`arm-b-v1-solver`, LAB tag `m6b2`;
  override with `AD=`, `EP=`, `TAG=`). Start it only once batch A has ended (LAB grading is a heavy Opus job); it waits for AC power by itself.

## M5 rejections (watch list)
- Seeds 175 and 177 (2 rejections, read 2026-12-23). **s177-m0001 `issue_check` I4, FALSE**: detect term "delivered on 3 July
  2026" drafted with 21 words inside, the matcher allowed 15; fixed by PR #114 (b30f0bf, now 30). s175-m0001 `issue_check` I4, correct:
  a two-document issue findable from the disclosure schedule alone (`uncapped_indemnity`).
- Seed 173 (2 rejections, read 2026-12-23), both correct. s173-m0002 `consistency` F4: the drafter added a proviso to the
  order of precedence (3rd case, with s515-m0003 and s518-m0002): **fix the drafter after M5**. s173-m0003 `ledger_schema`:
  I5 contradicts a fact inside its own document, and all issues sit in one document.
- s164-m0001 `issue_check` I5 (read 2026-12-23), correct: `defined_term_inconsistency`, the MSA alone shows the harm. With
  s168-m0001 and s517-m0002 this issue type is now 3 of the recent cases: fix the ledger writer for this type after M5.
- First seeds with PR #107's prompt layout (162-164, 170-172, 15 matters): drafter output as before (8.2 documents and
  38k words a matter, against 8.3 and 38k). `issue_check` rejections among them: s170-m0003 and s164-m0001, both correct.
- Seeds 161-170 (4 rejections, read 2026-12-23). **s169-m0001 `consistency`, FALSE**: initial and renewal term are both
  36 months, and the matcher was shown only the first clause with that value; fixed by PR #112 (0b4d182), which the
  running batches do not have yet (they loaded the old code). `issue_check`, correct: s168-m0001 I3 and s170-m0003 I2,
  two-document issues findable from one document; s168-m0003 I2, the drafter wrote "except to an Affiliate" for a
  carve-out meant to allow Affiliates, so the issue turned in the client's favour (new class, 1 case).
- Seeds 157-160, 168 (partly) and the lab mate's 516-522 (6 rejections, read 2026-12-23). `issue_check`, two-document
  issue findable from one document, correct: s168-m0001 I3, s517-m0002 I5, both `defined_term_inconsistency` where the
  second document alone shows the gap. The class is still growing: tighten the ledger writer after M5. `consistency`,
  correct: s159-m0001 F6 (cap looks back from the event, not the claim), s518-m0002 F4 (drafter added a proviso to the
  order of precedence; 2nd case with s515-m0003 F8). `rubric_tests`, correct: s158-m0002 C7, a fact only the omitted issue
  uses (as s16-m0001). s516-m0003 `issue_check`: detect term "liability under Section 9.3(a)" not found verbatim;
  **cause open**, the documents are only on the lab mate's machine, so it may be a false rejection.
- Older rejections are in LOG.md (seeds 110-124: iteration 113; 133-148: iteration 116; 149-156: iteration 118). Classes still open, each to fix only if it grows:
  `ledger_schema` issues contradicting facts in their own document (3 of about 80); a filename holding a detect term
  (2 cases); a gold failing a format criterion on an aside (s110-m0001, 1 case).

## M3/M4 numbers
- In `docs/research/lab_harness.md` and LOG.md (moved out of STATE.md 2026-12-15 to keep it short).

## Next
1. When batch A (173-180) ends: read its rejections and count. If the count is under 250, run 181-182 here, `--no-label`; the lab
   mate's 524-531 add about 21 more as a margin.
2. When batch A has ended, start M6 (b): `runs/m6/eval_b.sh 8` (adapter `arm-b-v1-solver`, epoch 3, the defaults), 3 chunks,
   against M3's `s1` base scores.
3. Labels, one run at a time, when 157-164 ends: `ltg batch --config configs/pilot_generate_v5.toml --seeds 165-172
   --out-pattern "runs/pilot{seed}_v5" --label-config configs/pilot_nrp_solver.toml --referee-config
   configs/pilot_generate_v5.toml --label-parallel 3 --retry-wait 5 --lock runs/.batch-label.lock --author ...`, then the lab
   mate's 516-523 (`--out-pattern "runs/lm_s{seed}_v5"`), then 173-180.
4. At 250: merge PR #100 or close it, merge PR #106, then arm A (rebuild the export first).
5. **Second referee pass, once all v5 tasks are labelled and no label run is active**: `scripts/referee_audit.py
   configs/pilot_generate_v5.toml runs/referee2_v5 runs/pilot*_v5 runs/lm_s*_v5 --drop` (a new out folder, so nothing is cached; about 250
   Opus calls, a heavy job: run it alone). Record items dropped, then audit 10 random tasks with a new `--seed` and out folder. It must
   reach 9 of 10 before the final export. This pass comes before arm A trains.

## Needs Sirui
- #71 closed 2026-12-23 19:10: the laptop is on AC power again (42%, charging).
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-23: the level 1 miss on 148-156 is fixed in the data, not with a v6: a second referee pass over all v5 tasks drops what the
  first pass let through. Sirui She's rule of 2026-12-08 allows the referee route, and v5 is 10 tasks short of 250.
  The rubric writer's fact criteria are the class to fix in the generator after M5.
- 2026-12-23: arm A stays without autocast if 92,160 fits, so both arms are trained with the same arithmetic.
- 2026-12-23: M6 (b) with the old adapter dropped; arm B is retrained on the solver format first, else it cannot be compared with arm A.
- 2026-12-22: labels do not wait for batches A and B: 149-156 are labelled next, one label run at a time, so NRP is
  not idle overnight. The judge's Opus use is light, and `ltg batch` waits out a limit by itself.
- 2026-12-22: `referee_audit.py --drop` skips tasks without labels (PR #102). The earlier 508-515 run hit the usage
  limit; its referee then judged 13 unlabelled tasks without memos and cut 7 rubrics. Those rubrics were restored
  before anything was committed, and the 13 verdicts are redone after labelling.
- 2026-12-13 (Sirui She, #77 option A): level 3 all-pass is read length-matched; v5 passes M4; no v6.
- 2026-12-11: M6 (b)+(c) base = M3's tag `s1` LAB scores (NRP qwen3-small is the pod's checkpoint; same harness,
  reasoning low, judge); only the adapter is run, saving about 1,750 Opus calls. Re-run the base on the pod only if
  the adapter's change is borderline.
- Decisions from 2026-11-17 to 2026-11-29: moved to LOG.md (iteration 97).
- Decisions from 2026-12-03 to 2026-12-08: moved to LOG.md (iteration 114); 2026-12-14 to 2026-12-20: iteration 116.

## Lab mate
- **2026-12-23 21:03: he reported 516-523 done** (21 of 24, PR #101 merged 42ba816). #36 now orders seeds 524-531 on branch
  `lm/v5-s524-531` (command run on the fake backend first); commented. Waiting for his "started" comment. No open batch PR of his.
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him),
  rewritten 2026-11-17 16:35 for `ltg batch`, and 18:26 with a "For Aarush: start here" block, no NRP key, and only
  two comments (started; ended or failed) (seeds 500-507, `configs/pilot_generate_v2.toml`, `runs/lm_s{seed}_v2`,
  `--no-label`, `--branch lm/v2-s500-507`); every command test-run on the fake backend in a scratch clone first.
- Done: v2 batch seeds 500-507, 20 of 24 accepted (his comment on #36, 2026-11-21 02:41 PST). Seed 500 via PR #45;
  501-507 sat on his branch with no PR because `ltg batch` cached the first PR as open: autopilot opened and merged
  PR #46, fixed the tool in PR #47, told him on #36. Order of 2026-11-21 (label 500-507) never started.
  Issue body updated 2026-12-22 18:31: nothing for him to do, his loop goes on with 524-531 and so on. Order before (2026-12-19 02:28, main 6cf9013): v5 batch seeds 516-523, branch `lm/v5-s516-523`, test-run on the fake backend first. Previous order: v5 batch seeds 508-515 (PR #95 seeds 513 3/3, 514 2/3, 515 2/3 merged 6cf9013; 19 of 24 over 508-515; s514-m0002 `issue_check` correct, detect term not carried verbatim; s515-m0003 `consistency` correct, MSA adds an SOW exception to the order of precedence F8; started 2026-12-18 00:17 PST, PID 17813 on his machine; PR #91 seed 508, PR #92 seed 509 merged 8435846, PR #93 seed 510 (3 of 3) merged 4600a30, PR #94 seeds 511 (3 of 3) and 512 (2 of 3; s512-m0002 `consistency` correct, the guaranty's Products adds spare parts and accessories, F10) merged 111316f; 513-515 still running; s509-m0001 `issue_check` correct, I5 findable from the APA alone, 2026-11-17 class), `runs/lm_s{seed}_v5`, `--no-label`,
  `--branch lm/v5-s508-515`; test-run on the fake backend in a scratch clone first.
  When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
