STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-25 07:45, autopilot iteration 134.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Speed-up to 250 (Sirui She, 2026-12-22; she raised her Claude limit). Started 18:28; standing rules:**
1. Up to two generation batches at once, `--no-label`. Batch B (165-172) ended and merged (#103); its worktree and branch
   are gone and its run files are in the main checkout. No new batch B unless the count says so.
2. One label run at a time, `--label-parallel 3` (6 NRP requests, the cap).
3. **Do not collide with the lab mate.** From issue #36 he now labels his own 524-531 (branch `lm/labels-s524-531`);
   without an NRP key he generates 532-539 (`lm/v5-s532-539`). Folders `runs/lm_s<seed>_v5`, one PR per batch. Our seeds stay below 500 (next free: 181).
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
- **M6 arm A fits one A100 with every task kept:** recounted 2026-12-24 on all 268 tasks: longest 91,165 tokens, none over
  92,160 (the lab mate's 18 from 524-531: median 65,220, longest 82,375). A task over 92,160 stops the Job.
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
  mate's, 508-523); **268 on `main` now** with his 524-531 (18 of 24). Still open: labels for 174-180 and 524-531, the second referee pass, a fresh level 1 audit (the last was 8 of 10, bar 9; Next 3), the export with `--ratios`
  (stored splits: 200 train, 25 dev, 25 test). Level 2 at 209 PASS.
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB waiting for a GPU, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **RUNNING, POD QUEUED: M6 (b) chunk 3** (PID 30858, log `runs/m6/eval_b2_chunk3.log`, started 07:41 on 2026-12-25): `runs/m6/eval_b.sh 8`,
  adapter `arm-b-v1-solver` epoch 3, LAB tag `m6b2`. Chunk 2 took 1 h 45 min once its pod was ready. If the pod is still Pending on
  2026-12-27, open a `needs-sirui` issue (PROMPT.md M6). The first start (06:53) scored nothing: its pod was ready at 07:26, but the adapter took longer
  than the script's 60 s limit to load (45 s before), so the script deleted the pod. The limit is now 15 minutes. The script deletes the pod at the end; if the script is dead, delete the pod by hand.
- **M6 (b) after chunks 1 and 2: 16 of 30 tasks scored, 0 grading errors, no movement.** Adapter 784 of 887 criteria (88.4%), base 784;
  all-pass 4 against 3. This is arm B (trained on 63 v1 tasks), so it is the control, not the verdict on v5. One task of chunk 2
  overflowed the context after its memo was written (the model read page images as text) and the run crashed; its memo was graded
  afterwards (57 of 57), as LAB's own loop does at an overflow. PR #123 (merged) makes `lab_run.py` do that by itself.
  Old runs are in `runs/_trash/2026-12-24/m6b2_131k_context`; do not mix them in.
- **RUNNING: label chain** (PID 87918, `runs/label_chain.sh`, log `runs/label_v5_s173-180.log`): 516-523 finished 21:49; now our 173-180. At 07:40: 173 to 179
  done and refereed, only s180-m0003 left (attempts running). The batch retries by itself, up to 12 tries, then commits and referees 180.
  Modified files in `runs/pilot180_v5` are its live output: leave them alone.
- **Most label errors of last night were the laptop sleeping** on battery (22:42 to 00:10; `caffeinate -i` does not stop sleep with the lid shut): calls
  died with "Connection reset by peer". Check `pmset -g log` before blaming NRP for resets. Separate and rare: NRP itself ends a reply
  at about 1,200 s (2 of about 910 solver calls in 173-176, both s174-m0002). Perhaps the memo runs on without an end; not checked. The next try
  redoes it (s523-m0002 passed that way).
- **s122-m0003 and s127-m0003 have no referee verdict** (Opus's safeguards refuse their referee prompt; PR #96 caches it
  as `refused`). Their criteria stay as labelled; not rephrasing around it.

## M5 rejections (watch list)
- Seed 531 (2 rejections, read 2026-12-24), both `issue_check`, both correct. s531-m0002 I5 (`defined_term_inconsistency`): the Bill of
  Sale's own Section 9.2 keeps the seller's obligation alive, so the claimed discharge fails. s531-m0003 I3 (`survival_gap`): a two-document
  issue findable from the escrow agreement alone.
- s530-m0002 (read 2026-12-24 on his branch), `consistency` F8, correct: the drafter added the platform subscriptions to the "Products"
  definition. Same class as the next entry: the drafter widening a ledger clause.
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
- Older rejections are in LOG.md (seeds 110-124: iteration 113; 133-148: iteration 116; 149-156: iteration 118; 157-170 and 516-522: iteration 126). Classes still open, each to fix only if it grows:
  `ledger_schema` issues contradicting facts in their own document (3 of about 80); a filename holding a detect term
  (2 cases); a gold failing a format criterion on an aside (s110-m0001, 1 case).

## M3/M4 numbers
- In `docs/research/lab_harness.md` and LOG.md (moved out of STATE.md 2026-12-15 to keep it short).

## Next
1. M6 (b): when chunk 3 ends, check that all 8 tasks have scores (`lab_chunk.py` hides a crashed task: compare its printed list with the
   `scores.json` files; delete any with `n_grading_errors > 0`), then run `eval_b.sh 8` again (chunk 4, the last 6 of 30 tasks), against M3's `s1` base scores. No other heavy Opus job beside it.
2. Lab mate: when his `lm/labels-s524-531` PR is complete, check and merge it (or the fallback `lm/v5-s532-539`; then label 524-531
   here), and post his next order in the same iteration. If there is no branch and no comment from him by 08:00 on 2026-12-26, say on #36 that
   we label 524-531 here, change his order to the fallback, and start the labels: they are the last thing the second referee pass waits for.
3. **Second referee pass, once all v5 tasks are labelled and no label run is active**: `scripts/referee_audit.py
   configs/pilot_generate_v5.toml runs/referee2_v5 runs/pilot*_v5 runs/lm_s*_v5 --drop` (a new out folder, so nothing is cached; about 250
   Opus calls, a heavy job: run it alone). Record items dropped, then audit 10 random tasks with a new `--seed` and out folder. It must
   reach 9 of 10 before the final export. This pass comes before arm A trains.
4. Then the final export, `--format solver --ratios 0.76,0.10,0.14` (188 train, 31 dev, 31 test on the 250), and train arm A with the same
   ratios: `SPLITS` in the Job must match the export, or arm A trains on test tasks.

## Needs Sirui
- Nothing blocking. #120 (charger) closed 2026-12-25: on AC since 00:10. `SleepDisabled` is 0, so the lid must stay open.
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-24: the lab mate's next job is labelling his own 524-531, not more seeds: 250 is reached and labels are the bottleneck before the
  second referee pass.
- 2026-12-24: the adapter is served with the same long context as the base had on NRP (YaRN factor 4 from the model card; NRP does not publish
  its exact flags). The two tasks already scored without it are rerun, so all 30 adapter runs share one setting.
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
- 516-523 (PR #101) and 524-531 (PR #115, 18 of 24) done and merged. **New order posted 2026-12-24 19:52 on #36: label and referee
  524-531** on his own NRP key, PR from `lm/labels-s524-531`; fallback without a key: seeds 532-539. His
  agent's 23:55 comment only reported 524-531 as done, so a pointer to the new order was posted 00:40 on 2026-12-25. No `lm/labels-s524-531` branch at 07:40.
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him). His older orders: LOG.md
  (iteration 122). When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
