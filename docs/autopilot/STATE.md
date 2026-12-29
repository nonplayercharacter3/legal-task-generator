STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-29 02:40, autopilot iteration 147.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Generation stopped (Sirui She, 2026-12-26). This overrides every rule below about starting batches.** Start no new
generation batch, ours or the lab mate's, and no round of 3 either, until she says so. Labels, referee passes, audits,
the export and training go on. The work now is data quality, in this order: (1) second referee pass and fresh audit: **done 2026-12-26**;
(2) arm A, the only test of whether the data helps: **trained; large gain on our own test tasks (2026-12-27), LAB still to run**; (3) a referee from another model
family on the existing tasks, since Opus writes, verifies, judges and referees: **done 2026-12-27, 17 criteria dropped**; (4) the lawyer read (Needs Sirui). Generator changes for a later version (a wider issue library, larger checklists, the
drafter widening ledger clauses, harmless `defined_term_inconsistency` issues) may be prepared as PRs but not run.
The lab mate's order for 532-539 on #36 is not withdrawn yet: Sirui She decides whether to tell him.

**New program after arm A (Sirui She's session, 2026-12-28): M9 to M11 in PROMPT.md; findings in EVALUATION.md, "What the
first pilot showed".** Arm A did not move LAB; the trained model writes shorter deliverables and misses more. Next work,
after arm A's last 11 LAB tasks: M9 (thorough gold answers and 30 or more criteria on the existing tasks, 10 tasks first),
then M10 (arm C, same Job, scored on the frozen 30 and on the fresh 40 in `runs/probe/sample.json`). No new matters.
M9's depth criteria are separate criteria traced to the ledger; if Sirui She objects to that on reading the first 10, stop.
**M9, the first 10 tasks (running since 02:32 on 2026-12-29).** PR #129 (`scripts/deepen_tasks.py`) and PR #130 (`--deep` in `ltg export` and
`scripts/to_lab_format.py`) are merged. The first try (9 tasks, Sirui She's session) had 37 to 44 criteria and golds of 8,000 to 10,000 words, but DeepSeek
ruled 109 of 260 details optional. So the 9 and s509-m0003 run again with DeepSeek ruling on each detail; the first versions are in
`runs/_trash/2026-12-29/deepen_first9/`. **Next steps, in order:** (1) read `runs/deepen10b.log`, then 3 of the 10 in full (are the kept details fair, is
the gold right); (2) read `runs/probe/deep10_lab.log`: one fresh Qwen run per task on the new instruction, graded on the new checklist. Item pass should be
near LAB's 86%; under 80%, tighten DETAIL_WRITER before going on (the old memos passed 71.8%, a floor); (3) then every train and dev task,
2 workers; (4) export with `--deep`. The handoff builder does not read the `.deep` files yet (M7 waits for M10).
If s509-m0003 is refused by Opus's safeguards again, leave it out; do not rephrase around it.
Arm C's memo is about 12,000 tokens longer than arm A's, so check the 92,160-token fit and the 8,192-token loss window before M10. The handoff grader's
limit of 12,000 new tokens may also be too short for memos of this length.
**The probe jobs of that session were stopped at 02:28 on 2026-12-29** (runs hung on NRP calls for hours; the 10 graded pairs are the result, `runs/probe/cmp.py`). Eight idle `lab-sandbox-*` podman containers from them (tags `pc`, `ph`) are still up: remove them only when no LAB run of yours is going.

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
  Export with `--ratios 0.76,0.10,0.14`: 204 train, 31 dev, 33 test. The DeepSeek referee then led to 17 more drops (3f1a7ab, 2026-12-27).
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB done 2026-12-25: no measurable change. Arm A: see Running jobs
- [ ] M9 Thorough answers and larger checklists: first 10 tasks running (see top). M10 (arm C) and M11 follow, PROMPT.md
- [ ] M7 Handoff package and notes for Pengtao. `handoff/v5` rebuilt 2026-12-27 after the DeepSeek drops (gitignored; same 204/31/33 split; the older build is `handoff/v5_20261226`). Rebuild after any more drops. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **M9 rerun:** PID 61781, log `runs/deepen10b.log`, 4 workers, started 02:32, expected end about 03:15.
- **M9 check through LAB's harness:** PID 62683, log `runs/probe/deep10_lab.log`, tag `deep1`. It waits for the rerun, then runs Qwen on NRP (4 at a time, one hour
  limit each) and grades. Expected end about 04:30. After a usage limit, grade the errors again with `LAB_TAG=deep1 .venv/bin/python runs/lab_sample/regrade2.py`.
- **Arm A on LAB: 19 of 30 tasks scored, no measurable gain so far; the last 11 wait for a GPU.** Criteria, base and adapter: 1024 and 1056 of 1141
  (+2.8 points, 95% interval -1.7 to 10.9). Without the one task where the base left no output file: 1024 and 1018 of 1101 (-0.5, -2.2 to 1.0).
  All-pass 3 and 2. 0 grading errors, every adapter run left its output files. The 19 are all from set (b); 1 task of (b) and the 10 of (c) are left.
  Running: `runs/m6/arm_a_rest.sh` (PID 31696, log `runs/m6/arm_a_rest.log`), now in chunk 3 (`runs/m6/eval_a_chunk3.log`). Its pod `ltg-vllm-qwen` was
  given back on battery on the evening of 2026-12-28, accepted again at 00:06 on 2026-12-29, and is Pending: no A100 is free. Leave it queued. Once up it needs about 3.5 hours.
  **On battery the script deletes a pod that becomes ready** and queues again. If the script is gone, check for a left-over pod, delete it, and
  run the script again: scored tasks are skipped. Table: `.venv/bin/python runs/m6/cmp.py m6a` (base is tag `s1`). When done: no ltg pod may be left.
- **Arm A measure (a) done 2026-12-27:** on the 33 test tasks all-pass 1 (base) to 21 (adapter), items 67.9% to 95.4%. The base's agentic labels add up to
  about 9 of 33. Not yet evidence about LAB. Table and limits in `pilot_finetune.md`. Training Job and pod are deleted.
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
- Generator classes to fix later (nothing runs now): the drafter widening a ledger clause (largest open class; order-of-precedence provisos, added
  sections or products, a Louisiana carve-out), and the ones in the next entry. Reads of seeds 524-531 and 162-172: LOG.md, iteration 139.
- Older rejections are in LOG.md (seeds 164, 173, 175 and 177: iteration 136; seeds 110-124: iteration 113; 133-148: iteration 116; 149-156: iteration 118; 157-170 and 516-522: iteration 126). Classes still open: `defined_term_inconsistency` harmless or findable from one document (3 or more cases; fix the ledger writer after M5); fix only if they grow:
  `ledger_schema` issues contradicting facts in their own document (3 of about 80); a filename holding a detect term
  (2 cases); a gold failing a format criterion on an aside (s110-m0001, 1 case).

## M3/M4 numbers
- In `docs/research/lab_harness.md` and LOG.md (moved out of STATE.md 2026-12-15 to keep it short).

## Next
1. The other-family referee is done (LOG.md, iteration 142). Nothing open there.
2. Arm A: (b) and (c) on LAB, the last 11 tasks (see Running jobs; one heavy Opus job at a time). Then compare with `s1` in pairs, as for arm B.
3. Lab mate: when his `lm/v5-s532-539` PR is complete, check and merge it and post his next order in the same iteration. Not started as far as we can see
   (no comment, branch or PR at 02:31 on 2026-12-29). His new tasks need labels and a referee pass, and the export does not wait for them.
4. After 2: put the LAB result into `docs/autopilot/handoff_notes_draft.md` (every other number is in since 2026-12-27) and copy it to `handoff/v5/NOTES_FOR_PENGTAO.md` (M7).

## Needs Sirui
- Nothing urgent. The laptop is on AC again since about 23:58 on 2026-12-28 (#128 closed): keep it plugged in with the lid open.
- The laptop slept on battery with the lid shut until about 14:00 on 2026-12-26; on AC with the lid open until 2026-12-28. `SleepDisabled`
  is 0, so the lid must stay open (#120, closed, has the instructions).
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.
  One question for that person: 17 reference answers cite 10 Del. C. § 8106(c) as the reason Delaware enforces a *shortened* claims period. The
  statute is mainly known for allowing periods up to 20 years. The conclusion looks right, but is it the right citation? (list: LOG.md, iteration 141)

## Decisions
- 2026-12-28: the last 22 LAB tasks run as two pods of 11 instead of three of 8: every pod request can wait hours in the queue, and 11 tasks fit the 6-hour pod limit.
- 2026-12-27: criteria asking for one plain deal fact (price, closing date, cap amount) stay. DeepSeek flagged 97 of 314 as "background", but passed the same
  kind in other tasks, so dropping only its picks would be noise. They cost little: 23 of 804 attempts failed on such facts alone. The export marks them
  `kind: fact`, so whoever trains can leave them out. Dropped instead: the 12 that break our own "one fact, no list" rule, over all 314.
- 2026-12-26: DeepSeek reads all 268 at low effort, verdicts only: 3 of its 8 extra flags were fair, the calls are free and the key is idle.
- 2026-12-26: one false legal sentence removed by hand from the reference answer of s176-m0001 (a one-year minimum that § 8106(c) does not have). Arm A
  is training on the old sentence; not worth a restart. The next handoff build picks up the fix.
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
- Decisions of 2026-12-23: moved to LOG.md (iteration 141); 2026-12-11 to 2026-12-22: iteration 140.
- Decisions from 2026-11-17 to 2026-11-29: moved to LOG.md (iteration 97).
- Decisions from 2026-12-03 to 2026-12-08: moved to LOG.md (iteration 114); 2026-12-14 to 2026-12-20: iteration 116.

## Lab mate
- 516-523 (PR #101) and 524-531 (PR #115, 18 of 24) done and merged. **New order posted 2026-12-26 on #36:
  generate seeds 532-539**, `--no-label`, PR from `lm/v5-s532-539`, no NRP key needed. Last seen: his comment of 23:55 on 2026-12-24.
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him). His older orders: LOG.md
  (iteration 122). When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
