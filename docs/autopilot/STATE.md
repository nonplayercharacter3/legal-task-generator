STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-24 09:55, autopilot iteration 125.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Speed-up to 250 (Sirui She, 2026-12-22; she raised her Claude limit). Started 18:28; standing rules:**
1. Up to two generation batches at once, `--no-label`. Batch B (165-172) ended and merged (#103); its worktree and branch
   are gone and its run files are in the main checkout. No new batch B unless the count says so.
2. One label run at a time, `--label-parallel 3` (6 NRP requests, the cap).
3. **Do not collide with the lab mate.** He runs v5 batches of 8 from issue #36, now seeds 524-531,
   branches `lm/v5-s<a>-<b>`, folders `runs/lm_s<seed>_v5`, one PR per batch. Our seeds stay below 500 (next free: 181).
   Never generate, label or edit his folders while they exist only on his branch. Merge his batch PRs in seed order
   once a batch is complete. Never push to his branches.

**Review #104 (outside reviewer t2ance) worked through on 2026-12-23 (Sirui She's session). Three PRs, rules for each:**
- **PR #106** (gold memo header): merged 2026-12-24 (0b821d4), after v5 reached 250. The export now drops the To, From and Date
  lines (250 of 250 v5 memos checked: no placeholder left). Rebuild any handoff export made before it. Arm B was trained on
  v1 memos that still had those lines; arm A's will not: say so when the two are compared.
- **PR #107** (issue verifier and drafter laid out for the cache): **merged 2026-12-23 (3aaa1f7) on Sirui She's word**, before
  250: she read the two flipped verdicts (s114-m0002 I2, s141-m0002 I2) and found both sound. Not neutral (74 of 76
  verdicts as stored) and the 3-matter round was not run, so read the `issue_check` rejections and the drafter's
  output of the first seeds generated after the merge. Batches restarted after it use the new layout.
- PRs #105, #108 to #112 merged 2026-12-23 (details in LOG.md). `issue_check` details may now carry `not_verified`.
- **PR #113** (a52407d): the attention kernels are tuned on a short backward before training. Merged 2026-12-23.
- **M6 arm A fits one A100 with every task kept:** recounted 2026-12-24 on all 250 tasks: longest 91,165 tokens, median 67,466, none over
  92,160 (133 over 64k). Only the lab mate's 524-531 still need counting. A task over 92,160 stops the Job.
- **PR #117 (training Job, merged 2026-12-24):** `deploy/nautilus/train-sft.yaml` now defaults to arm A, exports with the final splits, and
  saves about every hour (killed and resumed on a tiny CPU model: same adapters; not yet run on the GPU). Set `REF` to a commit.
- **PR #116 (merged 2026-12-24):** `build_handoff.py` counts documents and issues from the shipped tasks and takes `--format solver`.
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
- [ ] M5 250 tasks on v5, test split at least 30. **250 accepted at 01:00 on 2026-12-24** (210 ours, seeds up to 180; 40 the lab
  mate's, 508-523), all on `main`; his 524-531 come on top as a margin (524: 2, 525: 1 so far). Still open: labels for 165-180 and
  516-523, the second referee pass, a fresh level 1 audit (the last was 8 of 10, bar 9; Next 3), the export with `--ratios`
  (stored splits: 200 train, 25 dev, 25 test). Level 2 at 209 PASS.
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB waiting for a GPU, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- Laptop battery ran out at about 12:55 on 2026-12-23; all jobs restarted with resume at 14:17, now on AC power.
- (ended, Jobs and ConfigMap deleted 2026-12-23 19:05) Fit test 7: 92,160 fits, log `runs/m6/fit_test7.log`. Arm B retrain: 3
  epochs, dev loss 0.779, 0.747, 0.736, so epoch 3 is best; adapters in `/cache/ltg-sft/arm-b-v1-solver/epoch{1,2,3}`, log
  `runs/m6/train_arm_b_solver.log`. No ltg pods or jobs on the cluster.
- (ended) Batch A, seeds 173-180, exit 0, 00:56 on 2026-12-24: 20 of 24 accepted (1, 3, 2, 3, 2, 3, 3, 3).
- **WAITING: M6 (b) chunk 1** (PID 7958, log `runs/m6/eval_b2_chunk1.log`, restarted 09:50): `runs/m6/eval_b.sh 8`, adapter
  `arm-b-v1-solver` epoch 3, LAB tag `m6b2`. The first pod waited almost 9 hours for a free A100 and never started. The new one asks for 4 CPUs
  instead of 8 (one node seemed to have a free card but too few CPUs) and may also use node-1-3 and node-2-2, where colleagues' GPU jobs run now;
  only node-1-4 is left out. If a node fails, the script leaves it out and tries again. Still Pending at 09:52. The script deletes the pod at
  the end; if the script is dead, delete the pod by hand. If it has not started by 2026-12-26 01:00 (two days), open a `needs-sirui` issue.
- **RUNNING: label chain** (PID 86903, `runs/label_chain.sh`, log `runs/label_chain.log`): on 165-172 since 04:58, 15 of 20 labelled at 09:55, seeds 171 and 172 left (log
  `runs/label_v5_s165-172.log`), then the lab mate's 516-523, then 173-180. About 8 hours a group, so done about 2026-12-25 05:00 (a guess).
  Some NRP solver calls time out after 10 minutes (about 2%); the batch retries by itself, up to 12 tries. It stops at the first group that
  fails. Modified `runs/pilot165_v5` to `pilot172_v5` files in the checkout are its live output: leave them alone.
- (ended) 157-164: 21 of 24 accepted (16:04). 165-172: 20 of 24 accepted (16:02), PR #103 merged.
- (ended) Labels 157-164, exit 0, 04:58: 21 of 21 labelled (0.00: 8, 0.33: 6, 0.67: 3, 1.00: 4).
- (ended) Labels 149-156, exit 0, 20:52: 20 of 20 labelled (0.00: 11, 0.33: 4, 0.67: 4, 1.00: 1).
- (ended) Labels for the lab mate's 508-515, exit 0, 08:43: 19 of 19 labelled (0.00: 6, 0.33: 8, 0.67: 3, 1.00: 2).
- **s122-m0003 and s127-m0003 have no referee verdict** (Opus's safeguards refuse their referee prompt; PR #96 caches it
  as `refused`). Their criteria stay as labelled; not rephrasing around it.

## M5 rejections (watch list)
- Lab mate's 524 and 525 (3 rejections, read 2026-12-24 on his branch), all `consistency`, all correct. s524-m0001 F6 and s525-m0003 F5:
  the drafter added the buyer's Sections 5.1 and 5.2 to the Fundamental Representations (new class, 2 cases). s525-m0001 F6: the closing
  checklist adds a Louisiana carve-out to the APA's Delaware law. With the order-of-precedence provisos, the drafter widening a
  ledger clause is the largest open class: fix after M5. Seeds 178 to 180 had no rejection.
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
1. M6 (b): when chunk 1 ends, check its scores (delete any with `n_grading_errors > 0`), then run `eval_b.sh 8` again, 4 chunks for
   the 30 tasks, against M3's `s1` base scores. No other heavy Opus job beside it.
2. When the lab mate's 524-531 are done: read the rejections, check and merge PR #115, post his next order (no more generation is
   needed at 250 unless the audits cut tasks: pick a job then), and add 524-531 to the labels after the chain.
3. **Second referee pass, once all v5 tasks are labelled and no label run is active**: `scripts/referee_audit.py
   configs/pilot_generate_v5.toml runs/referee2_v5 runs/pilot*_v5 runs/lm_s*_v5 --drop` (a new out folder, so nothing is cached; about 250
   Opus calls, a heavy job: run it alone). Record items dropped, then audit 10 random tasks with a new `--seed` and out folder. It must
   reach 9 of 10 before the final export. This pass comes before arm A trains.
4. Then the final export, `--format solver --ratios 0.76,0.10,0.14` (188 train, 31 dev, 31 test on the 250), and train arm A with the same
   ratios: `SPLITS` in the Job must match the export, or arm A trains on test tasks.

## Needs Sirui
- #71 closed 2026-12-23 19:10: the laptop is on AC power again (42%, charging).
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-24: final splits are `--ratios 0.76,0.10,0.14`: the stored splits give only 25 test tasks, the goal is 30. A task's split
  depends only on its id, so the lab mate's extra tasks do not move others.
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
- 516-523 done and merged (PR #101). **524-531 running since 2026-12-23 22:58** (his PID 62930), branch `lm/v5-s524-531`, PR #115 open:
  seeds 524 to 528 are in (2, 1, 3, 3, 3 of 3), the last at 02:49 on 2026-12-24. Leave the PR until all 8 seeds are in. #36 matches this.
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him). His older orders: LOG.md
  (iteration 122). When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
