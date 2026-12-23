STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-23 04:10, autopilot iteration 115.

**Weekly limit lifted early (2026-12-21, Sirui She):** Opus jobs run again; ignore "resets 2026-12-23" in older logs.

**Speed-up to 250 (Sirui She, 2026-12-22; she raised her Claude limit). Started 18:28; standing rules:**
1. Two generation batches at once, `--no-label` (Running jobs). Batch B lives in the worktree `~/Projects/ltg-batch2`
   (not under `ltg-wt/`: `../harvey-labs` resolves from the working folder) and opens one PR; merge it when the batch
   ends, then remove the worktree and branch. **After the merge and before removing it, copy its
   uncommitted run files over** (`rsync -a --ignore-existing ~/Projects/ltg-batch2/runs/pilot1[67]*_v5 runs/`, plus the
   log): calls.jsonl and stage files live only there.
2. One label run at a time, `--label-parallel 3` (6 NRP requests, the cap).
3. **PR #100 (lab mate, check roles to Sonnet): do not merge before M5 reaches 250** (said on the PR 2026-12-22).
4. **Do not collide with the lab mate.** He runs `runs/lm_autopilot.sh` nonstop: v5 seeds 516 up in batches of 8,
   branches `lm/v5-s<a>-<b>`, folders `runs/lm_s<seed>_v5`, one PR per batch. Our seeds stay below 500 (next free: 173).
   Never generate, label or edit his folders while they exist only on his branch. Merge his batch PRs in seed order
   once a batch is complete. Never push to his branches.

**Review #104 (outside reviewer t2ance) worked through on 2026-12-23 (Sirui She's session). Three PRs, rules for each:**
- **PR #105** (prompt cache, answer writer): merged 2026-12-23 (8ae18d1). Batches started after that use it; A and B do not.
- **PR #106** (gold memo header): the export filter is safe now; its one `ANSWER_WRITER` line changes v5's gold, so
  merge after M5 reaches 250. Rebuild any handoff export after the merge (168 of 177 gold memos had `[Associate]`).
- **PR #107** (issue verifier and drafter laid out for the cache; now based on `main`): **do not merge before 250, and not
  before Sirui She has read the two flipped verdicts in its description.** Not neutral: 74 of 76 verdicts as stored.
- **M6 arm A, new finding (real Qwen tokenizer, 177 v5 tasks):** 76 exceed `train_sft.py`'s 64k cap (median 60.5k,
  p90 76.1k, max 84.9k), 35 of them unsolved, so arm A as planned would train on about 57% of v5 and lose the longest
  tasks. Over 80k: 5. Before arm A: run the fit test at about 86k tokens; if it does not fit one A100, ask Sirui She.
- #104's judge "12.9% errors" are usage limits and one expired login (64 of 64 in `calls.jsonl`), not a judge defect.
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
- [ ] M5 250 tasks on v5, test split at least 30. v5 on `main` at 04:09 on 2026-12-23: **178 accepted**; also committed on open PRs: 9 on #103 (batch B) and 18 on #101 (lab mate), so 205 in all. Split: train 133, dev 19, test 16, so the final export needs `--ratios` to reach 30 test tasks. Level 1 and level 2 at 148 PASS (2026-12-22, LOG); **next audit and level 2 are due as soon as #101 and #103 are merged** (over 200 then)
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA). Fit test 3 (2026-12-11): fits one A100, plain 32k 58.5 GiB, offload 64k 59.4 GiB. Training Job PR #81 (`deploy/nautilus/train-sft.yaml`); arm B (v1, 63 train, 5 dev) trained 2026-12-11 (3 epochs, dev loss 0.781, 0.748, 0.736; adapters `/cache/ltg-sft/arm-b-v1/epoch{1,2,3}`); measure (a) done: base 0/9 all-pass, 73.8% items; adapter 4/9, 94.3% (thinking off; base handicapped by the format, labels say about 4.7/9 agentic). (b)+(c) on LAB running, adapter only
- [ ] M7 Handoff package and notes for Pengtao. Draft of the notes: `docs/autopilot/handoff_notes_draft.md` (2026-12-12)
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- **RUNNING: batch A, seeds 157-164, `--no-label`** (PID 40848, started 2026-12-22 18:28, log
  `runs/batch_v5_s157-164.log`), main checkout, commits to `main`. At 04:06: seeds 157-160 done (10 of 12), 161 running. Expected end: 2026-12-23 evening (the 5-hour limit cost 00:30-03:42 or more).
- **RUNNING: batch B, seeds 165-172, `--no-label`** (PID 40880, started 18:28, log
  `~/Projects/ltg-batch2/runs/batch_v5_s165-172.log`), branch `batch/v5-s165-172`, PR #103. 165-167 done (9 of 9), 168 running. Same expected end.
- **RUNNING: labels and referee for the lab mate's 508-515** (PID 41406, started 18:29, log
  `runs/label_lm_s508-515.log`, lock `runs/.batch-label.lock`): the 13 tasks the earlier run left pending. It is `ltg batch`, so
  it waits out usage limits and commits by itself. It waited out the usage limit and resumed at 03:42; 508, 511 and 512 are committed. The modified
  `runs/lm_s513_v5` to `lm_s515_v5` files in the checkout are its live output: leave them alone. Expected end: 2026-12-23 morning.
- (ended) Batch 149-156, exit 0, 18:16: 20 of 24 accepted, not labelled yet (Next 1).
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
- Seeds 157-160, 168 (partly) and the lab mate's 516-522 (7 rejections, read 2026-12-23). `issue_check`, two-document
  issue findable from one document, correct: s168-m0001 I3, s517-m0002 I5, both `defined_term_inconsistency` where the
  second document alone shows the gap. The class is still growing: tighten the ledger writer after M5. `consistency`,
  correct: s159-m0001 F6 (cap looks back from the event, not the claim), s518-m0002 F4 (drafter added a proviso to the
  order of precedence; 2nd case with s515-m0003 F8). `rubric_tests`, correct: s158-m0002 C7, a fact only the omitted issue
  uses (as s16-m0001). s516-m0003 `issue_check`: detect term "liability under Section 9.3(a)" not found verbatim;
  **cause open**, the documents are only on the lab mate's machine, so it may be a false rejection.
- Seeds 149-156 (4 rejections, read 2026-12-22, all correct): s150-m0003 I5, s156-m0001 I6 and s156-m0002 I3
  `issue_check`, two-document issues findable from one document (with s141-m0002, 4 in the last 48 matters: the class
  is growing; if batches A and B add more, tighten the ledger writer after M5, not midway through v5). s152-m0001
  `ledger_schema`: an issue contradicts a fact in its own document (4th case).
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
2. When the 508-515 label run ends: check its log and that all 19 are labelled, then label 149-156 (20 tasks) with
   `ltg batch --config configs/pilot_generate_v5.toml --seeds 149-156 --out-pattern "runs/pilot{seed}_v5" --label-config
   configs/pilot_nrp_solver.toml --referee-config configs/pilot_generate_v5.toml --label-parallel 3 --retry-wait 5 --lock
   runs/.batch-label.lock --author ...` (finished seeds are not regenerated). It runs beside batches A and B. Then
   157-172 the same way once committed, and the lab mate's 516-523 once PR #101 is complete and merged.
   M6 (b) chunk 1 goes in when nothing else is running, if an A100 comes within about 3 h.
3. M6 arm B: (a) written into `pilot_finetune.md`. (b)+(c): adapter on LAB in 3 daytime chunks (Running jobs),
   compared with M3's `s1` base scores; then write the arm B result into `docs/research/` and decide arm A (needs 150
   v5 train tasks, so after M5).
4. Lab mate: seeds 516-523 running since 2026-12-22 16:08 (516-522 in PR #101, 18 of 21; 523 not in at 04:09).
   Rejections read. Merge #101 when seed 523 is in, then label 516-523.

## Needs Sirui
- **#71 reopened 2026-12-22 18:35: laptop on battery with three jobs running (70%, about 7 h left at 04:09 on 2026-12-23).** Charger in, lid open.
  Close it once `pmset -g batt` says AC.
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
- 2026-12-22: labels do not wait for batches A and B: 149-156 are labelled next, one label run at a time, so NRP is
  not idle overnight. The judge's Opus use is light, and `ltg batch` waits out a limit by itself.
- 2026-12-22: `referee_audit.py --drop` skips tasks without labels (PR #102). The earlier 508-515 run hit the usage
  limit; its referee then judged 13 unlabelled tasks without memos and cut 7 rubrics. Those rubrics were restored
  before anything was committed, and the 13 verdicts are redone after labelling.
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
- Decisions from 2026-11-17 to 2026-11-29: moved to LOG.md (iteration 97).
- Decisions from 2026-12-03 to 2026-12-08: moved to LOG.md (iteration 114).

## Lab mate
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
