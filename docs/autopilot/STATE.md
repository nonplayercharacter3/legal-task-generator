STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2027-01-01 05:35, autopilot iteration 155.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Generation stopped (Sirui She, 2026-12-26). This overrides every rule below about starting batches.** Start no new
generation batch, ours or the lab mate's, and no round of 3 either, until she says so. Labels, referee passes, audits,
the export and training go on. The work now is data quality, in this order: (1) second referee pass and fresh audit: **done 2026-12-26**;
(2) arm A, the only test of whether the data helps: **done 2026-12-29; large gain on our own test tasks, none measurable on LAB**; (3) a referee from another model
family on the existing tasks, since Opus writes, verifies, judges and referees: **done 2026-12-27, 17 criteria dropped**; (4) the lawyer read (Needs Sirui). Generator changes for a later version (a wider issue library, larger checklists, the
drafter widening ledger clauses, harmless `defined_term_inconsistency` issues) may be prepared as PRs but not run.
The lab mate's order for 532-539 on #36 is not withdrawn yet: Sirui She decides whether to tell him.

**New program after arm A (Sirui She's session, 2026-12-28): M9 to M11 in PROMPT.md; findings in EVALUATION.md, "What the
first pilot showed".** Arm A did not move LAB; the trained model writes shorter deliverables and misses more. Next work: M9 (thorough gold answers and 30 or more criteria on the existing tasks, 10 tasks first),
then M10 (arm C, same Job, scored on the frozen 30 and on the fresh 40 in `runs/probe/sample.json`). No new matters.
M9's depth criteria are separate criteria traced to the ledger; if Sirui She objects to that on reading the first 10, stop.
**M9 done (2027-01-01).** 228 of the 235 train and dev tasks, and one test task, have a thorough answer and a larger checklist (19 to 41 criteria, median 29, below
the target of 30; answers median 8,608 words). 220 of the 229 pass every check; all files are on `main` (eb61d63). The `--deep` export gives 189 train, 30 dev and 1 test task,
over the bar of 150, and the level 1 audit passed (iterations 152 and 153). Left out:
- 9 written tasks where the check cannot tell that the flawed answer misses its omitted issue (s172-m0002 and the 8 listed in LOG.md, iteration 154). Their answers are fine.
- 7 tasks Opus declined or its safeguards stopped: s509-m0003, s134-m0002, s103-m0003, s520-m0003, s141-m0001, s149-m0003, s164-m0003. Do not resend or rephrase them.
**Issue #136 (outside reviewer t2ance, 2027-01-02), read by Sirui She's session. Do not answer it yourself; a reply is drafted for her to post.** Rules from it:
- **Arm C is read against a base run on the same pod, on the frozen 30 as well as the fresh 40** (arm A's base `s1` ran on NRP). Report the share of runs that left a
  deliverable separately from the item rate on tasks where both sides left one. The comparison with arm A also on the tasks both arms trained on only in words, not as a number (arm C has 15 fewer train tasks).
- Checked here: 964 of 4,028 kept details (23.9%) begin "The response recommends/proposes/advises" and repeat the parent criterion's "recommends a fix"; 261 are fact-sourced.
  Arm C trains on the data as it is. Before any later arm or wider use: drop those duplicates (no model calls: `scripts/drop_criteria.py` style), vary the fixed DEPTH sentence and the
  answer's four fixed sections, and check case names and `[date]` or `D<n>` strings in the deep answers (6 deep answers cite "GRT, Inc. v. ..."; 27 cite 10 Del. C. 8106). These go to the lawyer read too.
- If arm C is flat on LAB, do not lengthen memos further: M11 starts with training rows as tool-step sessions with thinking as in evaluation, and a second work type (redline). Needs Sirui She's word for rounds of 3.

**Next steps, in order:**
1. **Arm C trains (M10):** see Running jobs. Read `runs/m6/arm_c_watch.log`: GPU use must be over 40%, and the `data` lines must say 189 train, 30 dev, nothing dropped.
   If it is still Pending, leave it in the queue: do not submit a second one.
2. Once arm C has its GPU: run the base model on the pod over the fresh 40 LAB tasks (`runs/probe/sample.json`; driver `runs/probe/run_all.sh` ran them on NRP,
   it needs the pod endpoint and a new tag). About 11 tasks fit one 6-hour pod, so about 4 pods. Before that it would compete with arm C for the same few A100s.
3. When arm C ends: delete the Job, serve the epoch with the lowest dev loss, score the 30 frozen and the 40 fresh LAB tasks (`runs/m6/arm_a_chain.sh` is the pattern),
   read with EVALUATION.md level 4, table in `pilot_finetune.md`. The handoff builder does not read `.deep` files yet (M7).

**Speed-up to 250 (Sirui She, 2026-12-22; she raised her Claude limit). Started 18:28; standing rules:**
1. Up to two generation batches at once, `--no-label`. Batch B (165-172) ended and merged (#103); its worktree and branch
   are gone and its run files are in the main checkout. No new batch B unless the count says so.
2. One label run at a time, `--label-parallel 3` (6 NRP requests, the cap).
3. **Do not collide with the lab mate.** From issue #36 (order of 2026-12-26) he generates 532-539 (`lm/v5-s532-539`); **we label his merged
   524-531 here**. Folders `runs/lm_s<seed>_v5`, one PR per batch. Our seeds stay below 500 (next free: 181).
   Never generate, label or edit his folders while they exist only on his branch. Merge his batch PRs in seed order
   once a batch is complete. Never push to his branches.

**Review #104:** worked through on 2026-12-23 (PRs #105 to #117; details in LOG.md, iteration 147). A reply is drafted for Sirui She to post; do not answer it
yourself. For arm C: a task over 104,448 tokens would stop the training Job; none is.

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
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB done 2026-12-25: no measurable change. Arm A done 2026-12-29: up on our tasks, flat on LAB. Arm C is M10
- [x] M9 Thorough answers and larger checklists: 219 of 235 train and dev tasks pass every check, audit passed (eb61d63, 2027-01-01)
- [ ] M10 Arm C: training submitted 2027-01-01. M11 only if it gains, PROMPT.md
- [ ] M7 Handoff package and notes for Pengtao. `handoff/v5` rebuilt 2026-12-27 after the DeepSeek drops (gitignored; same 204/31/33 split; the older build is `handoff/v5_20261226`). Rebuild after any more drops. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **Arm C training:** Job `ltg-train-sft` in `ecepxie`, submitted 2027-01-01 03:30, still Pending at 05:35 (no node has a free A100 with enough CPU and memory; the quota has room, 7 of 12). Data pinned to eb61d63, output
  `/cache/ltg-sft/arm-c-v5`, 3 epochs. Each epoch is likely longer than arm A's estimated 6 hours (longer tasks). Progress: `kubectl logs -n ecepxie -f job/ltg-train-sft | grep event`.
  Delete the Job when it ends.
- **Laptop job:** PID 74379, `runs/m6/arm_c_watch.sh` (log beside it), waits for the first training step, records the data lines and a minute of GPU use, then ends.
  It makes no model calls. If it ended early, the log says why (a failed pod, or an expired cluster login).
- **Arm A on LAB done 2026-12-29, no measurable gain:** criteria 86.1% to 90.6% (interval -1.0 to 12.9), all of it from 3 tasks where the base left no file; on the
  27 where both did, 91.2% to 90.5% (-1.9 to 0.6). All-pass 3 and 2. Deliverables shorter on 24 of 27, median 9,628 to 7,622 words; failed criteria 160 to 172.
  Table in `pilot_finetune.md`. Pod deleted; no ltg pods in `ecepxie`. Failure kinds are in
  `pilot_finetune.md`: it misses fewer points than the base, but more are shallow or lack a detail.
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
2. M9 and M10: see the next steps at the top.
3. Lab mate: when his `lm/v5-s532-539` PR is complete, check and merge it and post his next order in the same iteration. Not started as far as we can see
   (no comment, branch or PR at 21:35 on 2026-12-31). His new tasks need labels and a referee pass, and the export does not wait for them.
4. M7: the notes draft has every number since 2026-12-29. The package is rebuilt after M10.

## Needs Sirui
- Nothing to do now. Training runs on the cluster, not on the laptop. The LAB scoring after it needs the laptop on AC with the lid open.
- The laptop slept on battery with the lid shut until about 14:00 on 2026-12-26; on AC with the lid open until 2026-12-28. `SleepDisabled`
  is 0, so the lid must stay open (#120, closed, has the instructions).
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.
  One question for that person: 17 reference answers cite 10 Del. C. § 8106(c) as the reason Delaware enforces a *shortened* claims period. The
  statute is mainly known for allowing periods up to 20 years. The conclusion looks right, but is it the right citation? (list: LOG.md, iteration 141)

## Decisions
- 2027-01-01: the 6 M9 tasks Opus declined or its safeguards stopped are left out, not sent again (this replaces the plan to retry s134-m0002). 219 tasks are enough.
  Arm C therefore trains on 189 of arm A's 204 train tasks (none new), so the two arms differ a little in their tasks as well as in the answers.
- 2026-12-29: arm C trains with a longer cap (104,448 tokens) instead of dropping 16 to 25 of the 235 tasks: they are the longest and closest to LAB, and PR #124 freed GPU memory.
- 2026-12-29: the full M9 set started although the pooled pass rate (75%) is under the 80% bar: what is left is mostly missed issues, not unfair details.
- 2026-12-29: the old reference answers keep their answer-key words (59 of 204 train rows); the M9 answers replace them for training. Do not train on the old ones again.
- 2026-12-29: M9 asks for 3 to 5 details an issue instead of 18 to 30 a task, and a fix is graded by the problem it solves. A fair checklist matters more than
  reaching 30 criteria: an unfair one would train the model to guess our wording. Hard but fair details stay, so none was dropped for being failed.
- 2026-12-28: the last 22 LAB tasks run as two pods of 11 instead of three of 8: every pod request can wait hours in the queue, and 11 tasks fit the 6-hour pod limit.
- 2026-12-27: criteria asking for one plain deal fact (price, closing date, cap amount) stay. DeepSeek flagged 97 of 314 as "background", but passed the same
  kind in other tasks, so dropping only its picks would be noise. They cost little: 23 of 804 attempts failed on such facts alone. The export marks them
  `kind: fact`, so whoever trains can leave them out. Dropped instead: the 12 that break our own "one fact, no list" rule, over all 314.
- Decisions from 2026-12-24 to 2026-12-26: moved to LOG.md (iteration 147).
- Decisions of 2026-12-23: moved to LOG.md (iteration 141); 2026-12-11 to 2026-12-22: iteration 140.
- Decisions from 2026-11-17 to 2026-11-29: moved to LOG.md (iteration 97).
- Decisions from 2026-12-03 to 2026-12-08: moved to LOG.md (iteration 114); 2026-12-14 to 2026-12-20: iteration 116.

## Lab mate
- 516-523 (PR #101) and 524-531 (PR #115, 18 of 24) done and merged. **New order posted 2026-12-26 on #36:
  generate seeds 532-539**, `--no-label`, PR from `lm/v5-s532-539`, no NRP key needed. Last seen: his comment of 23:55 on 2026-12-24.
- GitHub `aarushnarayanan`, collaborator since 2026-11-17. Work order: **body of issue #36** (assigned to him). His older orders: LOG.md
  (iteration 122). When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
