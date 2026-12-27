STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-26 21:30, autopilot iteration 139.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Generation stopped (Sirui She, 2026-12-26). This overrides every rule below about starting batches.** Start no new
generation batch, ours or the lab mate's, and no round of 3 either, until she says so. Labels, referee passes, audits,
the export and training go on. The work now is data quality, in this order: (1) second referee pass and fresh audit: **done 2026-12-26**;
(2) arm A, the only test of whether the data helps: **training since 21:18 on 2026-12-26**; (3) a referee from another model
family on the existing tasks, since Opus writes, verifies, judges and referees: **calibration running**; (4) the lawyer read (Needs Sirui). Generator changes for a later version (a wider issue library, larger checklists, the
drafter widening ledger clauses, harmless `defined_term_inconsistency` issues) may be prepared as PRs but not run.
The lab mate's order for 532-539 on #36 is not withdrawn yet: Sirui She decides whether to tell him.

**Speed-up to 250 (Sirui She, 2026-12-22; she raised her Claude limit). Started 18:28; standing rules:**
1. Up to two generation batches at once, `--no-label`. Batch B (165-172) ended and merged (#103); its worktree and branch
   are gone and its run files are in the main checkout. No new batch B unless the count says so.
2. One label run at a time, `--label-parallel 3` (6 NRP requests, the cap).
3. **Do not collide with the lab mate.** From issue #36 (order of 2026-12-26) he generates 532-539 (`lm/v5-s532-539`); **we label his merged
   524-531 here**. Folders `runs/lm_s<seed>_v5`, one PR per batch. Our seeds stay below 500 (next free: 181).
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
- [x] M5 250 tasks on v5, test split at least 30. Done 2026-12-26: 268 accepted and labelled (dbe8463); second referee pass dropped 29 unfair
  criteria in 23 tasks; level 1 audit 10 of 10 (same referee model as the pass, so not an independent check); level 2 on all 268 PASS.
  Export with `--ratios 0.76,0.10,0.14`: 204 train, 31 dev, 33 test. The other-family referee (Next 1) may still drop criteria.
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB done 2026-12-25: no measurable change. Arm A: see Running jobs
- [ ] M7 Handoff package and notes for Pengtao. A first `handoff/v5` is built (gitignored, 66 MB, from dbe8463); rebuild after any more drops. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **Arm A is training** (Job `ltg-train-sft` in `ecepxie`, `REF` f9f40c2, on an A100 since about 21:18 on 2026-12-26). The longest task now fits:
  `fit` event 61.9 GiB peak, 68.5 GiB used on the card. It resumed at row 32 of epoch 1 (`/cache/ltg-sft/arm-a-v5/state.pt`); 204 train, 31 dev, none
  dropped. About 18 hours. Check: `kubectl logs -n ecepxie job/ltg-train-sft | grep event | tail`. Do not apply it twice. When it ends: measures
  (a), (b) and (c) as for arm B, (a) on the checklists as they are now; then delete the Job.
- **DeepSeek referee calibration** (PID 64916, started about 21:12, log `runs/referee_ds_calib.log`, output `runs/referee_ds_calib/`): 20 tasks listed in
  `runs/referee_ds_calib.txt` (first 10: the second pass dropped a criterion there; last 10: Opus never dropped one), rubrics as before any drop.
  First verdict took about 4 minutes, others longer. If it failed on some tasks, run the command in Next 1 again: finished ones are cached.
- Labels for 524-531, the second referee pass and the audit are done.
- **M6 (b)+(c) for arm B done 2026-12-25: no measurable change** on 30 LAB tasks (criteria 88.6% against 86.1%, interval -4.7 to 11.4 points; -0.5 without the
  4 tasks where one side left no output file; all-pass 4 against 3). Table in `pilot_finetune.md`. Arm B is the control (63 v1 tasks), not the
  verdict on v5. The chain ended 16:23 and its pod is deleted; no ltg pods or jobs in `ecepxie`.
- **All 268 v5 tasks are labelled** (pass rates 0.00: 123, 0.33: 69, 0.67: 42, 1.00: 34).
- **Most label errors of last night were the laptop sleeping** on battery (22:42 to 00:10; `caffeinate -i` does not stop sleep with the lid shut): calls
  died with "Connection reset by peer". Check `pmset -g log` before blaming NRP for resets. Separate and rare: NRP itself ends a reply
  at about 1,200 s (2 of about 910 solver calls in 173-176, both s174-m0002). Perhaps the memo runs on without an end; not checked. The next try
  redoes it (s523-m0002 passed that way).
- **s122-m0003 and s127-m0003 (and s163-m0002 in the second pass) have no referee verdict** (Opus's safeguards refuse their referee prompt; PR #96 caches it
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
- First seeds with PR #107's prompt layout (162-164, 170-172, 15 matters): drafter output as before (8.2 documents and
  38k words a matter, against 8.3 and 38k). `issue_check` rejections among them: s170-m0003 and s164-m0001, both correct.
- Older rejections are in LOG.md (seeds 164, 173, 175 and 177: iteration 136; seeds 110-124: iteration 113; 133-148: iteration 116; 149-156: iteration 118; 157-170 and 516-522: iteration 126). Classes still open: `defined_term_inconsistency` harmless or findable from one document (3 or more cases; fix the ledger writer after M5); fix only if they grow:
  `ledger_schema` issues contradicting facts in their own document (3 of about 80); a filename holding a detect term
  (2 cases); a gold failing a format criterion on an aside (s110-m0001, 1 case).

## M3/M4 numbers
- In `docs/research/lab_harness.md` and LOG.md (moved out of STATE.md 2026-12-15 to keep it short).

## Next
1. **A referee from another model family** (Sirui She's order, step 3). PR #126 (merged): `configs/referee_nrp.toml` (DeepSeek V4.1 Flash on NRP) and
   `--original`. Rerun: `zsh -lc '.venv/bin/python scripts/referee_audit.py configs/referee_nrp.toml runs/referee_ds_calib $(cat runs/referee_ds_calib.txt)
   --original --workers 3'`. NRP allows 16 requests at once, but all together at most 35% of the context, so 3 workers.
   **When it ends:** (i) count how many criteria Opus dropped (either pass) DeepSeek also flags; (ii) read by hand each criterion only DeepSeek flags,
   above all in the last 10 tasks: is it right? Then decide on all 268, **verdicts only**. Never `--drop` on its word alone.
   First verdict, s119-m0002: it flags C8 (dropped by Opus) and C7 (kept: must state the whole order of precedence), not C1 and C2 (dropped).
2. Arm A: wait for the end, then measure (Running jobs).
3. Lab mate: when his `lm/v5-s532-539` PR is complete, check and merge it and post his next order in the same iteration. Not started as far as we can see
   (no branch, no comment at 21:08 on 2026-12-26). His new tasks need labels and a referee pass, and the export does not wait for them.
4. After 1: rebuild `handoff/v5` with the same options (LOG.md, iteration 138) and fill in the notes for Pengtao (M7).

## Needs Sirui
- Nothing blocking. The laptop slept on battery with the lid shut until about 14:00 on 2026-12-26; on AC with the lid open since. `SleepDisabled`
  is 0, so the lid must stay open (#120, closed, has the instructions).
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-26: the other-family referee is DeepSeek V4.1 Flash: strongest non-Qwen model NRP hosts by its own table, and `glm` allows only 2 requests.
  Calibration uses 20 tasks, not 10: the calls are free, and both kinds of task get 10.
- 2026-12-26: arm A restarts with the MLP in pieces instead of autocast or dropping long tasks: same arithmetic as arm B, every task kept.
- 2026-12-26: 524-531 are labelled here, not by the lab mate (no sign of a start by the 08:00 deadline); he generates 532-539 as a margin.
- 2026-12-25: the second referee pass starts on the 250 labelled tasks without waiting for 524-531. It only stores verdicts; dropping criteria
  still waits for all labels.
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
- 516-523 (PR #101) and 524-531 (PR #115, 18 of 24) done and merged. **New order posted 2026-12-26 on #36:
  generate seeds 532-539**, `--no-label`, PR from `lm/v5-s532-539`, no NRP key needed. Last seen: his comment of 23:55 on 2026-12-24.
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him). His older orders: LOG.md
  (iteration 122). When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
