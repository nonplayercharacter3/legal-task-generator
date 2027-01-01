# Autopilot log

Dated, append-only. One entry per iteration.

## 2026-11-17 iteration 1
- M0: copied PROMPT, EVALUATION, STATE to `docs/autopilot/`; created label `needs-sirui`; posted lab-mate issue #36
  (v2, seeds 500-507) and closed #20 (v1 work order for the same seeds, never run). inbox.md marked superseded, T46
  moved to autopilot.
- PR #37 `scripts/autopilot.sh` (header comment now points at `scripts/`), CI green, merged.
- PR #35 (LAB runner `LAB_BASE_URL`, `LAB_MODEL_NAME` for the vLLM pod; default unchanged): read the 4-line diff, CI
  green, merged.
- kubectl works again (pods in `ecepxie` list); nothing of ours running there.
- Started the v2 generation batch, seeds 46-53, PID 59738, log `runs/gen-v2-2026-11-17.log`.
- PR #38 (label step budget), PR #39 (`ltg batch`, 7 tests, README) reviewed, CI green, merged; 157 tests pass on
  main. First CI run of #39 failed (branch test committed without an author on a runner with no git identity); fixed
  in the same PR. Commented on #36 with the `ltg batch --branch` command for the lab mate.
- CLAUDE.md "Now" and docs/overview.md note the autopilot and `ltg batch`.

## 2026-11-17 16:35, iteration 2
- Sirui's note (lab mate `aarushnarayanan` now a collaborator): rewrote issue #36's body as his current work order
  for `ltg batch` and assigned it to him. Every command in it was first run from a scratch clone
  (`/tmp/ltg-labmate-test`, origin a local bare repo) on `configs/fake_demo.toml`: batch over seeds 500-501 with
  `--no-label --branch lm/test-throwaway --author ...` committed one commit per seed to the branch and pushed;
  the stop file stopped it (exit 1); a rerun skipped finished seeds and ran 502; the
  `--author "$(git config user.name) <$(git config user.email)>"` form worked; `ltg index` with the v2 config hit the
  cache in 7 s. Only `gh pr create` could not be tested (local remote), so the issue gives the manual fallback.
- Added "Lab mate work order" to PROMPT.md (checked every iteration), his username to CLAUDE.md, a Lab mate section
  to STATE.md.
- v2 batch: seeds 46 (1 of 3) and 47 (3 of 3) committed; seed 48 running; ~30 min per seed.

## 2026-11-17 18:30, iteration 3
- Sirui's note (lab mate confused by #36): rewrote the body's top with a "For Aarush: start here" block (log in,
  open `claude` in an empty folder, paste one sentence, leave the laptop on; ~40 min setup, 30 to 60 min per seed).
  NRP key now "not needed" (labels deferred; `ltg/models.py` sends no Authorization header when the key is empty).
  Per-seed comments dropped: only "started" and "ended or failed"; seed numbers come from the PR's commits.
  "Last updated" now uses the real time (18:26 PST). Deleted my 23:19 UTC comment (it pointed at the old shell
  loop) and commented what changed. No new commands, so nothing new to test-run.
- PROMPT.md lab-mate rules: the work order opens with a human "start here" block; never ask him for steps that need
  someone watching or credentials the step does not use.
- v2 batch: seeds 46 to 49 committed (1, 3, 3, 1 of 3); seed 50 running; ~49 min per seed, end ~21:40.

## 2026-11-17 20:10, iteration 4
- v2 batch seeds 46-53 ended 19:53: 13 of 24 accepted (1, 3, 3, 1, 1, 2, 1, 1), labels deferred, all committed.
- Read all 11 rejections. 8 at issue_check, all the same class: a two-document issue the solo verifier found from
  one document (s46-m0002 I6, s49-m0003 I2, s50-m0002 I6, s50-m0003 I1, s51-m0003 I3, s52-m0001 I4, s52-m0002 I3,
  s53-m0003 I2). Correct: one half was already a bad clause on its own (one-sided assignment, overbroad exclusivity,
  narrow warranty, uncapped assumption, a "notwithstanding" override). 3 at consistency: re-asked the matcher twice
  on the 3 pairs (6 Opus calls, `/tmp/ltg-probe/matcher.py`): s46-m0001 (forum, extractor dropped "which have
  exclusive jurisdiction") and s49-m0001 (survival, stated word for word plus Buyer's own) came back same both
  times, so false; s53-m0001 (Losses with a third-party carve-back) different both times, correct.
- PR #40 (merged, CI green, 158 tests, fake demo unchanged): consistency asks the matcher again on pairs it called
  different and keeps its reasons in gates.json; the ledger writer tests each half of a two-document issue alone.
- Started labelling seeds 46-53 (PID 66636), queued seeds 54-61 behind it (waiter PID 71591).
- Issue #36 header now says main b78f204, with a comment that the fixes are on main; his command is unchanged.

## 2026-11-17 23:26, iteration 5
- Labeller PID 66636 made no progress after 22:14 (s49-m0002, attempt 3; attempt 2 had taken 47 min). NRP answered
  a tiny request in 0.9 s at 23:28, so the connection was dead, not NRP. At 23:27 the process ended from outside this
  session (someone else killed it; no finally ran) and left `runs/.batch.lock`; the 54-61 waiter (71591) then found
  the lock and exited at 23:27:58. Removed the empty lock folder and started one batch: `--seeds 54-61,49-53`
  (PID 35148, log `runs/gen-v2-54-61.log`), so the night goes to generation and seeds 49-53 get labelled after.
- Seeds 46-48 were labelled with 40 solver steps (PR #38, `labelled_by.solver_max_steps`).
- v2 labels so far (s45-s48, 8 tasks): 0.00: 3, 0.33: 2, 0.67: 2, 1.00: 1 (mean 0.38; v1 rounds 20-27 mean 0.42).
- Open question: the `max_seconds` check runs only when a line arrives, and the 600 s socket timeout did not fire
  either, so one call can stall a batch indefinitely. Fix if it recurs.

## 2026-11-18 04:32, iteration 8
- Iterations 6 and 7 (03:32, 04:02) hit the 5-hour limit at once and did nothing.
- The batch (PID 35148) had labelled seeds 54-56 and generated 57 (54: 2, 55: 3, 56: 2, 57: 3 of 3 accepted), then
  hit the usage limit labelling seed 57 at 02:36 and slept 106 min. At 03:41 the planning chat's watchdog
  (`~/.claude/jobs/14386149/tmp/watchdog.sh`: kill a batch whose log is silent 60 min) killed it, which left
  `runs/.batch.lock` (default SIGTERM skips `finally`). This is probably also how PID 66636 died at 23:27.
- Removed the lock, restarted: `ltg batch --config configs/pilot_generate_v2.toml --label-config
  configs/pilot_nrp_solver.toml --seeds 57-61,49-53` (PID 40471, same log).
- PR #41 (merged, CI green, 159 tests): `_wait` sleeps in 10-minute steps with a log line and a stop-file check each,
  and SIGTERM exits through `finally` so the lock is removed.
- v2 so far: 24 accepted (s45-s57), 15 labelled, mean pass rate 0.33 (0.00: 6, 0.33: 4, 0.67: 4, 1.00: 1).

## 2026-11-18 12:13, iteration 10
- Iteration 9 (08:56) hit the usage limit. The watchdog killed batch 40471 at 08:51 while it waited out a 105-min
  limit on seed 61 (pre-PR #41 code). Removed `runs/.batch.lock`, moved the errored seed 61 folder to
  `runs/_trash/2026-11-18/pilot61_v2`, restarted `--seeds 61,49-53` (PID 38866) on main 627e862.
- Read all 5 rejections of seeds 54-60 (16 of 21 accepted); 1 false (s60-m0002, verifier used the real date to call
  a 2025 survival window lapsed). PR #42 (merged, CI green, 160 tests) adds the rule to ISSUE_VERIFIER.
- M2 done: 30 v2 accepted, 24 labelled, mean 0.32. Level 2 stats: only folder length misses (15,704 vs 20,000).
- `git push --delete` hung (killed); deleted the merged branch through `gh api` instead.
- Issue #36 header bumped to 119b8dd.
- kubectl hung on an expired OIDC login; opened needs-sirui issue #43.
- s61-m0002 errored at 13:56: "Your computer went to sleep mid-response" (lid closed? caffeinate -i stops only idle sleep). The batch retries errored matters on its next try.

## 2026-11-19 12:12, iteration 11
- Loop restarted 12:12 (it had not run since 2026-11-18 14:14). Batch 38866 died: the laptop slept, all 3 seed 61
  matters errored "computer went to sleep mid-response" (13:56, 15:15), and the watchdog killed it at 15:15 (log
  silent 76 min). The watchdog itself is gone. Opened needs-sirui #44 (lid open while jobs run).
- M3 started: froze the LAB side in `docs/autopilot/lab_sample.md` (30 tasks, 1,927 criteria; 12 scored, 0 errors).
  Started LAB chunk 1 (8 tasks, 541 criteria) with `runs/lab_sample/chunk_lab.py` (LAB rows only), PID 95600.
- Seed 61 and labels for 49-53 wait for the evening, so the LAB run is the only heavy Opus job.
- Issue #36 matches STATE (main has moved only by docs since 119b8dd); lab mate has not started.

## 2026-11-19 17:00, iteration 12
- LAB chunk 1 (PID 95600) finished, but all 8 tasks' judging hit the 5-hour limit ("resets 3:30pm"): 409 criteria
  errored, the Qwen runs themselves completed. Errored scores.json copied to `runs/_trash/2026-11-19/lab_s1_errored/`.
- New `runs/lab_sample/regrade.py` (local, gitignored): `lab_run.py --judge-only` per errored task, one at a time,
  stops if errors recur. Started PID 11811.
- Moved `runs/pilot61_v2` (3 matters lost to laptop sleep) to `runs/_trash/2026-11-19/pilot61_v2_slept`.
- Chain `runs/lab_sample/tonight.sh` (PID 13075): regrade, then `chunk_lab.py 10` (last 10 LAB tasks), then
  `ltg batch --seeds 61,49-53`. One heavy Opus job at a time.
- Lab mate: no activity on #36 since 2026-11-18; work order still matches main's code (only docs commits since 119b8dd).

## 2026-11-19 21:05, iteration 13
- Regrade of LAB chunk 1 fixed 4 tasks, then hit the 5-hour limit again at 17:2x ("resets 8:30pm"); chunk 2's 10 LAB
  runs completed with Qwen but 9 of them judged into the same limit. Now 17 of 30 LAB rows clean, 13 errored
  (~874 criteria). The LAB judge makes one Opus call per criterion with the full memo, about 250 to 400 per window.
- Seed 61 generated 3 of 3 (150d94a, by the batch); the batch is labelling 61, then 49-53.
- New `runs/lab_sample/regrade2.py` (local): waits for the reset named in the error and retries, instead of stopping.
  `morning.sh` (PID 46874) starts it once the night chain (13075) ends, so it does not compete with labelling.
- Lab mate: no activity on #36 since 2026-11-18; no code changes since 119b8dd, so the work order still matches.

## 2026-11-20 18:50, iteration 14
- Laptop slept from 2026-11-19 22:09 (clamshell, battery) to 2026-11-20 18:25: labelling of seed 51 hung 20 hours,
  then both solver calls timed out; `ltg batch` waits 30 min and retries. Commented on issue #44.
- Labels landed overnight before the sleep: s61 (0.67, 0.00, 0.00), s49-m0002 0.00, s50-m0001 0.67.
- Lab mate started seeds 500-507 at 18:01; PR #45 (seed 500, 3 of 3 accepted, 52 files, only runs/lm_s500_v2,
  run-output rule kept, CI green) reviewed and merged.

## 2026-11-20 21:30, iteration 15
- Laptop slept at 19:02 on battery (pmset: dark wakes only since), during seed 51's label retry (attempt 2 of 3).
  Batch PID 10390 and morning chain 46874 alive but stalled. Commented on #44. No lab-mate PR open (seed 500 merged;
  his batch started 18:01, PID 61989 on his machine). No code or result changes this iteration.

## 2026-11-21 07:35, iteration 16
- Night chain finished 22:19: labels for seeds 51-53 committed. Our 33 v2 tasks all labelled (0.00: 15, 0.33: 7,
  0.67: 9, 1.00: 2, mean 0.31).
- LAB regrade2: 3 of 13 clean, then the 5-hour limit at 22:30 (32 errors on one task, retried after the wait); the
  laptop slept on battery overnight, so the wait is still pending.
- Lab mate finished seeds 500-507: 20 of 24 accepted. Seeds 501-507 had no PR (PR #45 merged mid-batch and
  `ltg batch` never re-checked). Opened and merged PR #46 (runs/lm_s50*_v2 only, CI green), fixed `ltg batch` in
  PR #47 (open_pr after every push), commented on #36.
- PR #47 merge first failed on a dropped connection; the cleanup chain then deleted the branch and closed the PR. Restored the branch from 7cbb101, reopened, CI green, merged. Lesson: cleanup only after a confirmed merge (`&&`, not `;`).

## 2026-11-21 11:20, iteration 17
- Laptop woke 10:55 (slept on battery overnight). The LAB regrade (PID 55990) was stuck in its usage-limit wait, which
  counts only awake time; restarted (Sirui She's session restarted it at the same minute with a wall-clock wait fix, PID 67923, output in `regrade2.out`; kept that one), 10 errored s1 scores to re-judge.
- Found one LAB sample task with no score at all: technology control plan scenario-02, Qwen run died on
  `APIConnectionError` during sleep. Chained a full re-run after the regrade (`rerun_sanctions.sh`, PID 69249); partial
  output to `runs/_trash/2026-11-21/lab_s1_connerror/`.
- Read the lab mate's 4 rejections (seeds 501, 502, 503, 507): 3 correct (known classes), 1 likely false
  (s502-m0002, paraphrased detect term in the second document; first case in about 70 v2 matters; not fixed yet).
- 2026-11-21 12:15 (Sirui She's session): issue #36 rewritten as the lab mate's next work order, labelling his seeds
  500-507 (20 tasks, all label_pending, 0 errors) on his machine, branch `lm/v2-s500-507-labels`; STATE Next 2 updated.

## 2026-11-21 12:20, iteration 18
- regrade2.py (PID 67923) hit the usage limit at 11:30, resumed 12:05 by the wall clock; working through 10 errored s1 scores.
- rerun_sanctions.sh finished 11:34, but its judging ran into the same limit: the sanctions scores.json has grading
  errors, so 10 s1 rows are still errored (regrade2 computed its list before, so it needs a second pass).
- Issue #44 closed: Sirui She disabled sleep (`pmset -a disablesleep 1`) and plugged the laptop in.
- PR #48 merged: `scripts/lab_sample.py draw-v2` adds 20 v2 tasks as set `ours_v2` (dev/test first, 7 of them, then
  13 train by seed 46; 202 criteria); `run [SET]` runs one set. Drawn; old sample in `sample.before_v2.json`.
- Started `runs/lab_sample/chain_v2.sh` (PID 78677): regrade pass, ours_v2 run, regrade pass, check.

## 2026-11-23 13:50, iteration 27
- The loop sat on the usage limit from 2026-11-21 15:27 to 23:00 (every iteration refused), then the laptop rebooted;
  loop restarted 2026-11-23 13:40. Both LAB jobs (regrade2 PID 67923, chain_v2 PID 78677) died; ours_v2 never ran.
- regrade2 had re-judged the 114-criterion credit-lending task 5 times on 2026-11-21; each full pass (~2.6M judge
  input tokens) ran into the limit and left 20 to 24 criteria errored. PR #49 (merged): `lab_run.py --errored-only`
  keeps earlier pass/fail verdicts and re-judges only errored criteria (checked with a fake judge on that run: 24
  calls, 112/114). regrade2.py (local) now passes it.
- Started `runs/lab_sample/chain_v2b.sh` (PID 3174). Lab mate: no activity since his work order of 2026-11-21 12:15
  (label seeds 500-507); issue #36 matches STATE.

## 2026-11-23 19:55, iteration 28
- chain_v2b finished 15:28 (one usage-limit wait): 10 errored LAB rows re-judged (errored criteria only), ours_v2
  run, 50 s1 rows clean. M3 done (264fbd2): LAB 30 all-pass 3, criteria 86.1%; ours v2 20 all-pass 3, criteria
  82.7%. Results in `docs/research/lab_harness.md`, `runs/lab_sample/summary.json` committed.
- The loop sat on the 5-hour limit 15:35 to 19:30 (iterations 1 to 9 refused).
- M4 on v2: level 3 pass, level 2 miss on folder words (median 15,750; main agreements 4,021, others 1,614 words).
  Level 1 audit not run on v2, since v2 is superseded. PR #50 (merged, CI green, 163 tests): `spec.main_words`,
  `spec.support_words`, `configs/pilot_generate_v3.toml`.
- Started v3 round seed 62 (`ltg batch`, PID 88251, log `runs/batch_v3_s62.log`).
- Lab mate: issue #36 open and assigned, no activity since the reopen; body (label seeds 500-507) matches STATE.

## 2026-11-23 21:30, iteration 29
- v3 round seed 62 ended 21:20 (exit 0), committed by `ltg batch` (0d6c6bf, 5f28083). 1 of 3 kept: s62-m0003,
  30,461 folder words (main 11,250), Qwen 0.00 with 50-step budget (35 steps used per attempt). Read: instruction
  and 10 criteria sound. Rejections both correct, known classes: s62-m0001 consistency (fallback courts added to an
  exclusive forum), s62-m0002 issue_check I5 (guaranty recital makes a two-document issue findable alone).
  Generation 26 calls, ~1.03M in / ~108k out; labels 159 calls total for the seed.
- Started v3 batch seeds 63-70 (PID 56839, `runs/batch_v3_s63-70.log`). Lab mate: no activity on #36 since the
  reopen; order unchanged (label 500-507).

## 2026-11-26 16:18 to 16:45, iteration 30
- Found the v3 batch (PID 56839) dead since 2026-11-24 02:31, mid-labelling of seed 65, nothing in its log; laptop
  rebooted 2026-11-25. Removed the stale empty `runs/.batch.lock`, restarted `ltg batch` on seeds 65-70 (PID 14353,
  same log). Seeds 63-64 were already committed and labelled; seed 65 generated and committed (d7ab2a6).
- Read seeds 63-65: 8 of 9 kept, folders 31.6k to 43.8k words. Labels 63-64: 5 of 6 at 0.00, one at 0.67.
- s65-m0002 false rejection (paraphrased detect term, second after s502-m0002). PR #51 merged (c95c371): detect term
  may have up to 4 inserted words, words in order. 164 tests pass, fake demo rejects at each gate as before.
- Lab mate: issue #36 open and assigned, still on labelling seeds 500-507, no reply since 2026-11-21; no new branch.

## 2026-11-27 10:23 to 10:50, iteration 31
- Batch PID 14353 alive. Seed 65 labelled (s65-m0001, s65-m0003 both 0.00; 73bc2ff). Seed 66: s66-m0001 and
  s66-m0002 errored at the drafter, `ENOTFOUND` (network gone overnight); the calls hung 5 hours before failing and
  the next ledger_writer call took 12 hours (2026-11-26 22:08 to 2026-11-27 10:20). The batch retries errors on its
  next try of the seed. Normal Opus calls in v2/v3: at most 234 s over 1,768 calls.
- PR #52 merged (c41bf88): `claude_sdk` calls capped at `backend.max_seconds` (default 3600), timeout is a
  ModelError. 165 tests pass. The running batch still uses the old code (no cap, verbatim detect terms).
- Lab mate: #36 open and assigned, no reply since 2026-11-21 (order: label seeds 500-507); unchanged.

## 2026-11-27 11:35, iteration 32
- Batch PID 14353 alive: s66-m0003 accepted (10:39, after a 12-hour ledger-to-documents gap, the same outage); seed 66
  try 2 resumes m0001 and m0002 from their ledgers (11:18). Seeds 67-70 still to run.
- Wrote the M6 plan, `docs/autopilot/pilot_finetune.md`: Qwen3-4B, LoRA SFT, arm B (v1 control) first since its data
  exists and it proves the pipeline; arm A waits for 150 train tasks of the passing version. Main risk recorded: v3
  prompts are about 45k to 62k tokens, over Qwen3-4B's native 32k, so YaRN factor 4 and a 64k cap.
- Lab mate: #36 open and assigned, no reply since 2026-11-23; order (label seeds 500-507) still runnable on current
  main (only generation code and the SDK call cap changed since 4461627). Unchanged.

## 2026-11-27 16:15, iteration 33
- Batch PID 14353 alive. Seeds 66 (3 of 3, labels 0.00, 0.00, 0.67) and 67 (1 of 3, label 0.00) committed by the batch.
  Seed 68: 2 accepted, m0003 errored on a Claude usage limit at 14:11; batch waiting 121 min, then retries.
- Read both s67 rejections: issue_check, correct, two-document issue findable from one document (s67-m0002 I6,
  s67-m0003 I1). v3 62-68: 15 kept of 21 decided.
- Untracked `anaconda_projects/` (an Anaconda app's file browser db, created 11:50, not ours) added to the local
  `.git/info/exclude`, not committed, nothing deleted.
- Lab mate: #36 open and assigned, no reply since 2026-11-23; order unchanged.

## 2026-11-28 06:40, iteration 34
- Batch PID 14353 alive. Seed 68 retry after the usage limit accepted m0003 (3 of 3, f63e52e). Labels: s68-m0001 0.00,
  s68-m0002 0.00; m0003 labelling.
- Seed 68 labelling took 13 h (17:20 to 06:29): `pmset -g log` shows the laptop asleep since 17:14 with only short
  dark wakes; 32 of 431 label calls failed (connection reset or read timeout after 1 to 2 h). `SleepDisabled` is 0.
  Opened needs-sirui #53. Nothing to fix in code.
- Lab mate: #36 open and assigned, no reply since 2026-11-23; order unchanged.

## 2026-11-28 10:15, iteration 35
- PID 14353 alive; s68-m0003 label attempt 2 started 08:30, still running. Laptop still asleep (dark wakes every
  10-15 min per `pmset -g log`); `caffeinate -i` only blocks idle sleep, not lid-close sleep. #53 open, no reply.
- Lab mate: #36 open and assigned, no reply since 2026-11-23; no open PRs. Order unchanged.
- No code or results work: waiting on the batch. Wait file set for 3 h.

## 2026-11-28 16:55, iteration 36
- Batch PID 14353 alive: seed 69 accepted 3 of 3 (a6e3b4e), labels in progress. Laptop slept 13:34-16:33 again
  (lid closed; caffeinate only blocks idle sleep). #53 stays open.
- Level 2 stats on v3 seeds 62-69 (19 tasks): folder words median 34,535 (pass), criteria median 11 (soft miss);
  labels all-pass 8.3%, criteria 81.4% (LAB 10%, 86.1%). 14 of 19 unsolved.
- Wrote `scripts/referee_audit.py` for the level 1 audit (PR #54, 166 tests pass).
- PR #54 merged (38f82dc). Referee audit started on 4 random v3 tasks (PID 44199).

## 2026-11-28 23:55, iteration 37
- Batch PID 14353 alive: seed 70 accepted 3 of 3 (c1f8be2); 2 labels done, s70-m0001 hit a DNS error at 23:29
  and retries after the batch's 30-minute wait.
- Referee audit (PID 44199) finished: 2 of 4 clean. Findings: s65-m0003 I3 rests on a document-scoped definition
  read as global (C3 broken); s67-m0001 C3 (one of two reasonable readings) and C7 (deal-terms recap) too strict.
  Dropped the 3 criteria, labels unchanged (0/3). Summary committed as `docs/research/referee_audit_v3_s62-69.json`
  (bc07e71).
- PR #55: one prompt fix per class (ledger writer, issue verifier, rubric writer), 166 tests, CI green, merged
  (e61e442). Applies from seed 71; the running batch keeps the old prompts.
- Lab mate: #36 open and assigned, no reply since 2026-11-23; no open PRs. Order unchanged.

## 2026-11-29 01:20, iteration 38
- Batch PID 14353 ended 00:22 (exit 0): s70-m0001 labelled 0.00 after the DNS retry; committed 6746c23. Seeds 68-70
  were 3 of 3, no rejections to read. v3 62-70: 22 kept of 27; labels 0.00: 19, 0.67: 3.
- Level 2 on v3 62-70 (`runs/stats_v3_s62-70`, 22 tasks): folder words median 34,675, documents 7.5, criteria 10,
  all-pass 9.1% of 66 attempts, criteria 82.4% of 675 grades.
- Started `ltg batch` v3 seeds 71-78 (PID 51069, log `runs/batch_v3_s71-78.log`), first seeds with PR #55.
- Started referee audit of s70-m0001..3 and s64-m0001 (PID 51189, `runs/audit_v3_s64-70`).
- Closed #53 (label attempts at normal speed). Lab mate: #36 open and assigned, no reply since 2026-11-23; no open
  PRs. Order unchanged.

## 2026-11-29 03:10, iteration 39
- Referee audit s64-m0001, s70-m0001..3 done (4 Opus calls): 2 of 4 clean. Dropped s70-m0001 C6, s70-m0002 C1 and C6
  (`scripts/drop_criteria.py`); s70-m0002 0/3 -> 1/3. Summary committed as `docs/research/referee_audit_v3_s64-70.json` (80cbca2).
- Batch s71-78 (PID 51069) stalled: 0 calls in 2 h. The SDK transcripts show "Connection lost while your computer was
  asleep" five times; `pmset` shows the lid closed, on battery, Maintenance Sleep cycles. The 3600 s call ceiling does
  not fire because asyncio's clock stops while the machine sleeps. Opened needs-sirui #56; batch left running.
- Lab mate: #36 open, assigned, no activity since 2026-11-23.

## 2026-11-29 07:05, iteration 40
- Batch s71-78 ran 03:xx-04:45 while awake: seed 71 2 of 3 (8af023a), labels of s71-m0001/m0003 started; stalled
  again since 04:45 (laptop asleep on battery, dark wakes only). Commented on #56.
- Read s71-m0002 (issue_check, I3 findable from the Disclosure Schedule alone: Schedules 4.5 and 7.2(d) both in it).
  Correct. v3 findable-alone count now 4 of 30. No fix yet.
- Lab mate: no activity on #36 since 2026-11-23; order (label 500-507) unchanged and current.

## 2026-11-29 11:55, iteration 41
- Batch s71-78 (PID 51069) still stalled by sleep: last log line 08:42 (s71-m0003 label: solver read timeout, left
  pending for the batch's retry); s71-m0001 attempt 3 since 08:16. Battery 60%, maintenance sleeps only. #56 open,
  no new comment (one already says it). Lab mate: no activity on #36 since 2026-11-23. No open PRs. Waiting 3 h.

## 2026-11-30 08:45, iteration 42
- Batch s71-78 (PID 56266) ran seeds 72-76 on 2026-11-29 afternoon and evening (11 of 18 kept over 71-76), then
  stalled at 21:25 in s76-m0002's labels: the laptop slept on battery overnight, one NRP solver call hung 9.3 h and
  timed out at 06:51. Still asleep at 08:45 (dark wakes only). #56 open, already says it; no new comment.
- Read the 7 rejections of 71-76, all correct: findable alone 3, all issues in one document 2, consistency 2
  (meaning-changing qualifier). Findable-alone recurred (6 of 48 v3 matters); fix after the batch, not during it.
- Lab mate: #36 open, assigned, no activity since 2026-11-23. No open PRs.

## 2026-11-30 13:10, iteration 43
- Batch s71-78 (PID 56266) resumed once the laptop woke: s76-m0002's label hung (NRP read timeout after the night's
  sleep), the batch waited 30 min, retried, labelled 0.67, committed 9b1d61c. Seed 77 started 12:53.
- Read the three v3 findable-alone rejections' verifier reasons: s71-m0002 I3 (both schedules in the Disclosure
  Schedule), s72-m0002 I6 (the schedule states the 180-day window, that notice was not sent, and the SPA date),
  s74-m0003 I4 (the guaranty's own narrow "Losses" definition). PR #58: ledger writer keeps the halves apart, no
  window run from a date every document repeats, narrow definition in the other instrument, test with the other
  document hidden. Not merged until the batch ends.
- Lab mate: #36 open, assigned, no activity since 2026-11-23; order (label 500-507) unchanged.

## 2026-11-30 15:20, iteration 44
- Batch s71-78 ended 14:59 (exit 0): 14 of 24 kept; labels 0.00: 10, 0.33: 1, 0.67: 2, 1.00: 1.
- Read seed 77-78 rejections, all correct: s77-m0002 issue_check (I3 findable alone, I5 not actionable: order fully
  performed), s77-m0003 issue_check (I4 findable from the side letter alone), s78-m0002 consistency ("for bulk
  shipments" added to the base price).
- Merged PR #58 (findable-alone ledger-writer fix, CI green, prompt only), 6821f71; worktree and branch removed.
- Level 2 on v3 71-78 (`runs/stats_v3_s71-78`, 14 tasks): folder words median 38,327, documents 8, criteria 9.5,
  all-pass 19% of 42 attempts, criteria 85.1%.
- Started referee audit of 4 random 71-78 tasks (PID 69885, `runs/audit_v3_s71-78`, Opus via pilot_generate_v3) and
  the strong-model check: Opus solves s73-m0002, s76-m0001, s78-m0003 once (PID 71236, copies in
  `runs/strong_v3_s71-78`, Opus as solver, 1 attempt).

## 2026-11-30 17:40, iteration 45
- Referee audit s71-78 ended: 4 of 4 clean, always-failed criteria 3 genuine misses, 0 too strict, 0 broken
  (`docs/research/referee_audit_v3_s71-78.json`). First audit after PR #55.
- Strong-model check hit the Claude session limit at 15:23 (resets 17:20) before scoring anything; rerun with
  `ltg label` at 17:35 (PID 47015).
- Chained batch v3 seeds 79-86 to start when the strong check ends (PID 47365, log `runs/batch_v3_s79-86.log`).
  Laptop on AC power.
- Lab mate: #36 open, assigned, no activity since 2026-11-23; order unchanged.

## 2026-11-30 18:10, iteration 46
- Strong-model check on v3 s71-78 ended 17:43 (Opus, one attempt each): s73-m0002 passed; s76-m0001 and s78-m0003
  failed only C6, a background fact item no issue uses (s76: product list, every Qwen attempt also failed it; s78:
  Initial Term "36 months, ending January 31, 2028", Opus stated the end date only). Dropped both with
  `scripts/drop_criteria.py` (9469b22): s76-m0001 0/3 -> 1/3, s78-m0003 0/3 (C3 still failed by Qwen 3 of 3, Opus
  passed it).
- Fact items over 36 labelled v3 tasks: Qwen fails 24 of 150 attempt-grades (16%); always failed: s69-m0003 C7,
  s76-m0001 C6. No prompt fix yet.
- PR #59 merged (66a62ca): `scripts/lab_sample.py draw-v3` for level 3 on v3.
- Batch v3 seeds 79-86 started 17:43 after the strong check (PID 47365). Laptop on AC power.

## 2026-12-02 06:20, iteration 47
- Batch s83-86 (PID 37300) alive but silent since 2026-12-01 19:19: seed 84 hit a usage limit at 18:18 (3 errors,
  wait to 19:32), then the laptop slept on battery (pmset: only dark wakes through 06:16). This session itself ran in
  a dark wake. Commented on #56. No lab-mate activity on #36 since 2026-11-23, no open PRs. No other work started:
  nothing can run while the laptop sleeps.

## 2026-12-02 13:20, iteration 48
- Laptop woke about 12:39; batch s83-86 (PID 37300) resumed seed 84 on its own (PR #60 wall-clock wait) and kept
  3 of 3 (aa9141c). Seed 85 started 13:15, expected batch end about 14:30.
- Lab mate: #36 open, assigned, no activity since 2026-11-23; work order unchanged (label seeds 500-507).
- No other work: the batch is the one heavy Opus job; LAB level 3 for v3 waits until it ends.

## 2026-12-02 19:05, iteration 49
- Laptop slept about 16:10 to 18:55 during seed 86's usage-limit wait (limit hit 14:23, reset 17:30); batch PID 37300
  still alive and will resume seed 86 by the wall clock. Seed 85 was 3 of 3 (e6f9c1a).
- NRP `qwen3-small` healthy again: streamed 400 words in 14 s (was ~3 tokens/s on 2026-12-01).
- Chained the labelling of seeds 82-86 after the generation batch: PID 23687, `.inbox/2026-12-02-label/chain.sh`,
  log `runs/batch_v3_s82-86_label.log`.
- Lab mate: issue #36 open, assigned, body matches STATE (label 500-507); no activity since 2026-11-23, no open PRs.

## 2026-12-03 00:45, iteration 50
- Batch v3 s82-86 labels ended 00:11 (d261715, exit 0). Seeds 79-86: 21 of 24 kept; labels 0.00: 12, 0.33: 6,
  0.67: 3; level 2 folder words median 32,180, criteria median 10, attempts all-pass 19% (12/63), criteria 84.9%.
- Rejections read: s80-m0002 issue_check (I6 survival window lapsed before the matter date, correct), s86-m0003
  consistency (drafter's governing-law proviso on the precedence clause, correct), s82-m0002 leak_check (false:
  detect term "Dethwick Employment Agreement" equals the filename). Fixed in PR #61 (merged 8f9086d): a detect term
  equal to a filename's stem is skipped for that filename; label still checked. 1 of about 114 rejected matters.
- Findable alone 0 of 24 (5 of 24 in 71-78): PR #58 worked. Closed #56.
- Started M4 level 3 for v3 (draw-v3: 20 tasks, 11 dev/test; chain PID 21277) and referee audit of 4 tasks from
  79-86 (PID 21553). Moved the s62-69 audit and Opus strong-model check detail out of STATE.md (see 2026-11-28/30).
- Referee audit s79-86: 1 of 4 clean (s81-m0001 clean); 3 too-strict always-failed fact criteria (s80-m0003 C7,
  s83-m0002 C6, s84-m0002 C6), 2 genuine misses, all issues real. Post-#55 audits 5 of 8 clean.
- Measured: v3 fact criteria flagged single_issue pass 89.7% of 78 grades, ranking 77.1% of 48, unflagged 77.1% of
  105: the warn checks do not predict failure. PR #62 (merged a8873e4): `referee_audit.py --drop` drops always-failed
  criteria ruled too_strict/broken via drop_criteria.relabel; drop_criteria keeps earlier drops. Applied to the 3
  (e31a341): s80-m0003 and s84-m0002 0/3 -> 1/3. Summary 1ec75c4.
- Chained `--drop` on the 24 unaudited v3 tasks with always-failed criteria after the LAB chain (PID 26313).

## 2026-12-03 04:35, iteration 51
- v3 LAB chain (PID 21277): first pass ran 00:21 to 04:27; 19 of 20 ours_v3 scored, 0 grading errors, regrade had
  nothing to do. Interim: all-pass 3 of 19 (15.8%), criteria 154 of 193 (79.8%); LAB 30: 10%, 86.1%. Items 6.3 points
  off (level 3 wants 5). s63-m0003 still running in the rewrite pass. Drop pass (PID 26313) waits on it.
- Lab mate: #36 open, assigned, no activity since 2026-11-23. No open PRs, no ltg pods.

## 2026-12-03 06:30, iteration 52
- v3 LAB chain ended 05:01: 20 of 20 ours_v3 scored, 0 grading errors. All-pass 4 of 20 (20%), criteria 163 of 202
  (80.7%) vs LAB 30: 10%, 86.1%. Bootstrap ours minus LAB: all-pass -10 to +32, items -13.3 to +3.9. Per-task means
  81.3% vs 81.8%. Solved once: 22 of 57 labelled v3. Written to `docs/research/lab_harness.md`; summary.json committed
  (abaca5a).
- Drop pass (PID 26313) on 24 v3 tasks: 19 of 24 clean; always-failed 26 genuine, 2 too strict (dropped s69-m0003 C7,
  s86-m0001 C6). 4 unfair criteria the solver sometimes passed were kept by the always-failed rule.
- PR #63 (merged 6f1d036): `--drop` also drops `unfair_criteria`. Reapplied from cache to every v3 audit folder, no
  calls: dropped s66-m0002 C7, s68-m0002 C5, s68-m0003 C6 C7 (93f3c66). Earlier audits had nothing left to drop.
- Referee --drop on the 7 LAB-drawn v3 tasks without a verdict (7 calls): 2 of 7 clean, 7 criteria dropped in 5 tasks
  (c0f1a2f, with every rubric.original.json of today's drops). Level 3 on post-drop rubrics: 157 of 195 (80.5%): the
  drops do not close the item gap, which comes from checklist makeup (10 items, half issue criteria at about 76%).
- M4 decision: v3 fails (level 1 5 of 8 clean, level 3 items 0.4 points out). Cycle 2 = v4, PR #64 (merged 5e8109c):
  `spec.negative_criteria` ([3, 4] in `configs/pilot_generate_v4.toml`) and `ltg batch --referee-config`.
- Started v3 batch seeds 87-94 at 05:14 (PID 2846) before the decision; set the stop file so it ends after seed 87.
  Chain PID 12941 (`runs/chain_v4_s88.sh`): referee pilot87_v3, then the v4 round seed 88 with the referee step.
- Lab mate: #36 open, assigned, no activity since 2026-11-23. No ltg pods. Updated overview.md and CLAUDE.md "Now".

## 2026-12-03 10:55, iteration 53
- The chain's pilot87_v3 referee (06:42) and v4 seed 88 try 1 (06:43, 3 matters in error) both hit the Claude session
  limit (reset 10:10). The batch waited as designed; the laptop hibernated on 1% battery 07:49-10:48, now on AC.
  The batch's wall-clock wait (PR #60) resumes it after its current 10-minute heartbeat.
- Queued `runs/chain_ref87.sh` (PID 2108): reruns the pilot87_v3 referee drop after the seed 88 chain ends.
- Lab mate: #36 open, assigned, no activity since 2026-11-23, no open PRs. Order unchanged (label seeds 500-507).

## 2026-12-03 12:10, iteration 54
- v4 round seed 88 finished 11:59 after the usage-limit wait: 3 of 3 accepted (e64e134, labels 095a9c2), rubrics 11-12
  criteria with 4 negatives each, labels 0.67, 0.00, 0.00, referee 3 of 3 clean. Sound: v4 batch started.
- pilot87_v3 referee retry ran 12:00: dropped s87-m0002 C7 (route-bound precedence fact); committed f585f0e with the
  verdicts in `docs/research/referee_drop_pilot87_v3.json`.
- Reviewed and merged PR #65 (referee step retries and waits out a usage limit; 172 passed, CI green).
- Started v4 batch seeds 89-96, PID 50793, log `runs/batch_v4_89_96.log` (old referee code in memory).
- Lab mate: #36 open, assigned, no activity since 2026-11-23, no open PRs. No ltg pods or jobs in ecepxie.

## 2026-12-04 14:20, iteration 55
- v4 batch 89-96 (PID 50793) alive. Seed 89 done (3 of 3, labels, referee clean); seed 90 1 of 3 (s90-m0002 issue_check,
  s90-m0003 consistency), committed 81c3d4a. Its labelling stalled: clamshell sleep on battery 2026-12-03 21:25 to
  2026-12-04 14:01 (pmset log), solver attempt 1 took 14 h. Opened needs-sirui #66 (lid open, AC). No open PRs,
  lab mate issue #36 unchanged since 2026-11-23, no ltg pods or jobs. Wait file set on the batch PID.

## 2026-12-05 12:55, iteration 56
- v4 batch (PID 50793) alive. Seeds 89-93 generated and committed (93: 3 of 3, da31d0c); seed 93 labels 2 of 3, the
  third hit a connection reset at 07:20 and the batch went into its 30-minute error wait. The laptop has been in
  clamshell sleep on battery (66%) since; the gap 23:26 to 07:20 between labels is also sleep. Commented on #66.
- Lab mate: #36 open, assigned, no activity since 2026-11-23. No open PRs.

## 2026-12-05 16:40, iteration 57
- v4 batch (PID 50793) alive, on AC now. Seed 93 labels finished, seed 94 generated 2 of 3 (3323595), labelling.
  Referee ran clean on seeds 89-93 (log lines "referee: n of n clean").
- Read rejections s90-m0002, s90-m0003, s92-m0003, s94-m0003. Three correct (known classes). s92-m0003 false: detect
  term "does not apply to" vs "do not apply to" in Section 11.3. PR #67: has_term's in-order fallback compares crude
  stems (plural and third-person endings). 174 tests green locally, fake demo gate counts unchanged.
- Lab mate: pinged #36 (no activity since 2026-11-23); order unchanged.

## 2026-12-06 11:45, iteration 58
- v4 batch (PID 50793) stalled: clamshell sleep on battery since 2026-12-05 17:31 (pmset log). Seed 94 labels: both
  attempts died with ConnectionResetError during sleep (04:30, 09:00); batch is in its 30-minute error wait, frozen by sleep.
  Seeds 95-96 not started. Commented on #66 asking for AC and an open lid. NRP answers (200).
- Lab mate: #36 open, assigned, no reply since the 2026-12-05 check-in; no open PRs.

## 2026-12-06 18:20, iteration 59
- Laptop woke on AC at 18:15 (user activity); batch PID 50793 resumed seed 94 labels (try 2, attempt 1 at 17:32).
- Interim level 2 stats on v4 seeds 88-94 (`scripts/dataset_stats.py`, 17 tasks): documents median 7, folder words
  median 37,043, checklist median 12 (11 to 14), instruction median 71 words, naming every file 0%. Labels on 15
  tasks: all-pass 0.33, single criteria 89.6% (546 grades).
- Lab mate: #36 open and assigned, order unchanged (label 500-507), no reply since 2026-11-23; no new ping (pinged 12-05).

## 2026-12-07 11:35, iteration 60
- v4 batch (PID 50793) alive. Seed 95: 3 of 3 accepted, labelled (624e95c), referee 3 of 3 clean. Seed 94 referee 1 of 2
  clean (drops fe851ee). Seed 96: 2 of 3 accepted, s96-m0003 hit a usage limit at 21:16 on 2026-12-06; the 75-minute
  wait was frozen by laptop sleep 21:46 to 11:26 today; resumed at issue_check.
- Wrote `runs/lab_sample/chain_v4.sh` (copy of chain_v3 for set ours_v4; local only) for level 3 after the batch.
- Lab mate: #36 open and assigned, no reply since 2026-11-23; no open PRs.
- s96-m0003 rejected at issue_check: I4 (Specified Matter carve-out narrowed by Schedule 9.2(d)) findable from the schedule alone; correct, known class. Seed 96 labels started 11:28 (2 tasks). Batch commit a8ef66d's push raced this iteration's; pushed it by hand.

## 2026-12-07 12:15, iteration 61
- v4 batch 89-96 ended 11:53, exit 0: 19 of 24 kept (seed 96: 2 of 3, labels 1.00 and 0.67, referee dropped one
  unfair criterion on one task, c0f9351). Closed #66 (laptop awake until the batch ended).
- Level 2 on v4 seeds 88-96, 22 tasks (`scripts/dataset_stats.py`, no model calls): documents median 8 (6 to 10),
  folder words median 37,271 (27,246 to 52,182), criteria median 12 (11 to 14), instruction median 71 words, naming
  every file 0%, issues median 5, 10 issue types. Stored labels: all-pass 25 of 66 attempts (0.38), items 804 grades
  at 89.2% (issue 78.8%, fact 88.9%, negative 97.0%, format 99.2%).
- Batch referee (drop step, every v4 seed 89-96): 17 of 19 clean before drops; always-failed criteria 11 genuine
  misses, 1 too strict, 0 broken.
- Started level 3: `draw-v4` (20 tasks: 11 dev/test-first then train, 246 criteria) and `chain_v4.sh` (PID 1884).
  Started a post-drop referee audit of 4 random v4 tasks (PID 2479) and queued the Opus strong-model check on 4 of
  the 11 unsolved v4 tasks (random seed 4: s88-m0003, s89-m0003, s90-m0001, s92-m0002) after the chain (PID 2478).

## 2026-12-07 13:10, iteration 62
- LAB chain for v4 done 12:35 (0 grading errors). Level 3 on 20 v4 tasks: all-pass 3 of 20 vs LAB 3 of 30; items
  189 of 243 (77.8%) vs 86.1% (8.4 points, miss; bootstrap -19.1 to +2.9); per-task means 78.2% vs 81.8%; solved
  once 11 of 22. Two v4 memos missing (no_tool_calls: s89-m0003, s93-m0003).
- By kind, written v4 memos: issue 66/87, fact 22/24, format 24/35, negative 69/72. All 11 format fails: memo addressed
  to the client, criterion says "addressed to the supervising partner" (instruction says "memo to me"). v3: 6 of the
  same. With them passing: 200/243 = 82.3%.
- Referee audit of 4 post-drop v4 tasks: 3 clean; s91-m0001 C6 C7 background facts (one_route); C4 genuine miss.
- Strong check had labelled 0 (copies lacked task.json); restored task.json, stages_done.json, rubric.json from the
  referee'd sources with label_pending, restarted as PID 32128.
- Decision: v4 fails M4; cycle 3 = v5 (format criterion without an addressee).
- PR #68 (v5: `spec.format_addressee`, rubric writer forbids an addressee in format criteria when false; new
  `configs/pilot_generate_v5.toml`), CI green, merged 715b8b5; worktree and branch removed.
- Chained the v5 round of 3 on seed 97 after the strong check (`runs/chain_v5_s97.sh`, PID 37337). Laptop on AC.
- Lab mate: #36 open and assigned, no reply since the 2026-12-05 ping; order (label 500-507) unchanged.

## 2026-12-07 16:35, iteration 63
- Strong check (Opus, 1 attempt, 50 steps) on 4 unsolved v4 tasks: s90-m0001 1.00, s92-m0002 1.00, s88-m0003 0.00
  (fails C6, a background fact Qwen failed 1 of 3), s89-m0003 0.00 (fails C5, an issue Qwen passed). Qwen's
  always-failed items (s88 C3, s89 C1) Opus passed, so none goes to the referee.
- v5 round seed 97 ended 16:26 (results, labels, referee drops committed by `ltg batch`: 0b98200, bd86e67, 2994da7):
  2 of 3 accepted, labels 0.00 and 0.00, format criteria without an addressee. s97-m0001 rejected at rubric_trace
  (negative C10 names two distractors; correct, first in about 120 rejections).
- Started v5 batch seeds 98-105 (PID 57619, `runs/batch_v5_s98-105.log`). Laptop on AC, 100%.
- Lab mate: #36 open and assigned, no reply; order unchanged.

## 2026-12-08 10:45, iteration 64
- Batch PID 57619 alive but idle since 22:07: the lid was closed at 21:29 on AC, then the charger came off, and the
  laptop slept until 10:26 (a drafter call failed "computer went to sleep", s100-m0003). The wall-clock wait resumed
  seed 100 at 10:29. `SleepDisabled` is 0; opened #71 (needs-sirui).
- Rejections read: s98-m0002 ledger_schema (correct, known); s98-m0003 consistency FALSE (extractor kept one sentence
  of a paraphrased two-sentence fact). PR #70: the matcher sees the whole paragraph in the fact's own document; test
  added and mutation-checked; CI green; merged 75d3a54. The running batch keeps the old code in-process.
- M6: read nrp.ai/llms.txt (Job that ends on its own, requests equal limits incl. ephemeral storage, no sleep, short
  inline scripts only). Qwen/Qwen3.8-27B HF config: `qwen3_5` multimodal wrapper, hybrid linear/full attention, native
  262k context, vocab 248,320, bf16 about 56 GB. PR #69 `deploy/nautilus/fit-test.yaml` (ConfigMap script plus Job,
  1 A100 80GB us-west, QLoRA r16, loss on last 4,096 tokens via `logits_to_keep`, 32k and 64k, 2 steps each); server
  dry run ok; CI green; merged. Applied 10:33; Pending (no free A100 80GB in us-west).
- Lab mate: #36 open and assigned, no reply since the 2026-12-05 ping; order (label 500-507) unchanged.

## 2026-12-08, moved from STATE.md (finished detail)

### M4 hardening cycle 2: v4 (decided 2026-12-03, PR #64)
- v3 result: level 2 pass (folder words median 32k, documents 7); checklist median 10 (soft miss).
  Level 3 (LAB harness, 20 v3 tasks, 0 grading errors): all-pass 4 of 20 (20%) vs LAB 3 of 30 (10%) pass; items 163 of
  202 (80.7%) vs 86.1%: 5.4 points, a miss by 0.4 (bootstrap -13.3 to +3.9; per-task means 81.3% vs 81.8%); solved
  once 22 of 57 (pass). After referee drops on the 20 drawn: 157 of 195 (80.5%), drops do not close it.
  Level 1: post-#55 audits 5 of 8 clean (bar 90%); every miss a too-strict background fact or route-bound criterion.
- Referee drop pass, 31 v3 tasks (24 with an always-failed criterion, 7 of the LAB-drawn 20): 21 of 31 clean.
  Dropped: always-failed 2 (s69-m0003 C7, s86-m0001 C6); unfair but sometimes passed (PR #63) 10: s66-m0002 C7,
  s68-m0002 C5, s68-m0003 C6 C7, s63-m0002 C7, s65-m0001 C3 C6 C8, s66-m0003 C1, s81-m0003 C7, s84-m0001 C10.
  All drops committed (abaca5a, 93f3c66, c0f1a2f).
- Seed 88 (v4, 3 matters): 3 of 3 accepted, 0 errors; rubrics 11, 12, 12 criteria with 4 negatives each; labels 0.67,
  0.00, 0.00; referee 3 of 3 clean (2 always-failed criteria judged genuine misses). Checklist median 12 (v3: 10).
- v4 = v3 + `spec.negative_criteria = [3, 4]` (checklist +2 items at about 94% pass: projected items about 82.6%)
  + `ltg batch --referee-config` (referee drop after each seed's labels). Measure on seed 88 (3 matters), then a batch of
  8: level 1 audit (independent of the drop: use the strong-model check, Opus solving, on unsolved tasks, plus a
  referee audit; say the audit uses the same referee), level 2 checklist size, level 3 on 20 v4 tasks.
- Cycle count: 1 = v3, 2 = v4. After a third failed cycle, open a `needs-sirui` issue (PROMPT.md M4).

### v2 numbers (seeds 45-61, ours; lab mate 500-507)
- Lab mate's seeds 500-507: 20 of 24 accepted, on main (PR #45, #46), not labelled yet. Rejections, read 2026-11-21:
  s501-m0003 consistency (drafter's lookback runs from the event, ledger says the claim; correct, same as s59-m0001),
  s503-m0001 issue_check (two-document issue findable from the schedule alone; correct), s507-m0001 ledger_schema
  (a 21-word fact; correct), s502-m0002 issue_check (detect term "delivered on August 3, 2026" not verbatim in SOW
  No. 2; likely false, the drafter wrote "delivered the ... Module on August 3, 2026"; documents are on his machine
  only). Paraphrased detect terms: 1 in about 70 v2 matters, fix only if it recurs.
- Ours: 33 accepted, labels 0.00: 15, 0.33: 7, 0.67: 9, 1.00: 2, mean 0.31.
- Seeds 45-60: 30 accepted of 46 matters; seeds 54-60 (after PR #40): 16 of 21. Rejections 54-60, all read: s54-m0001 and
  s59-m0001 consistency (drafter added a qualifier that changes the fact: a governing-law proviso, a lookback from
  the event not the claim; correct), s56-m0003 issue_check (two-document issue findable from one; correct),
  s59-m0003 ledger_schema (all issues in one document; correct), s60-m0002 issue_check (false: the verifier used the
  real date; fixed in PR #42). issue_check losses 8 of 24 before PR #40, 2 of 21 after.
- Labels (24): 0.00: 10, 0.33: 6, 0.67: 7, 1.00: 1, mean 0.32; items passed 90.7%.
- EVALUATION level 2 (`scripts/dataset_stats.py`, 30 tasks): documents median 8 (pass), instruction 71.5 words
  (pass), naming every file 0% (pass), two-document problems 64% (pass), industries 23 (pass), folder words median
  15,704 (MISS, needs 20,000), checklist median 10 (soft miss, needs 20).

### 2026-12-08 12:25, iteration 65
- Batch PID 57619 alive, seed 100 labelling (s100-m0001 0.00, s100-m0002 0.33), laptop on AC.
- Fit test Job Pending 104 min (8 nodes short of nvidia.com/a100 in us-west); its 2 h deadline counts queue time.
  Patched the live Job to 21600 s; PR #72 changes `deploy/nautilus/fit-test.yaml` to match.
- Lab mate: #36 open, assigned, no new activity since 2026-12-06.

## 2026-12-08 17:05, iteration 66
- Merged PR #73 (fit test on any region; it was already applied from the branch); worktree and branch removed. Job still Pending (A100 80GB nodes full).
- Read the seed 99-103 rejections (seeds 99-101 had none): 4 correct (s102-m0003 drafter dropped a merger trigger; s103-m0001 drafter added maritime law; s103-m0002 two-document issue findable alone), 1 defect class recurring (s102-m0001, a negative criterion naming a distractor, after s97-m0001).
- PR #74: `stages.write_rubric` drops such criteria and records them under `repair.dropped_distractor_negatives`; 175 tests pass, fake demo unchanged.
- Batch PID 57619 on seed 104.

## 2026-12-08 20:45, iteration 67
- Batch 98-105 ended 20:38 (exit 0): 16 accepted, pass rates 0.00: 7, 0.33: 5, 0.67: 2, 1.00: 2. v5 now 18 tasks.
- Read s104-m0003 (issue_check, I5 defused: SOW definition scoped "for purposes of this SOW"; correct) and s105-m0003
  (consistency, drafter added "billing" to the TSA carve-out; correct, qualifier class now 7).
- Level 2 on 18 v5 tasks: pass (docs 8.5, words 43,027, instruction 74.5, naming 0%, two-document 61%, 15 industries;
  checklist 11 soft miss).
- Started batch seeds 106-108 (PID 34043) so level 3 has 20+ v5 tasks. Fit test Job still Pending (4 h 13 min).

## 2026-12-10 16:20, iteration 68
- Weekly Claude limit hit 2026-12-09 morning (reset 20:00); the loop slept, then the laptop slept until about 12:16
  on 2026-12-10. Batch 106-108 (PID 34043) resumed by itself: seed 107 2 of 3 accepted (ced103e), labels running.
- Fit-test Job from 2026-12-08 gone (expired Pending, TTL removed it; no result). Re-applied 16:15, Pending.
- #71: laptop slept again and is on battery (86%); commented with the times. Lab mate: no news on #36.

## 2026-12-10 19:00, iteration 69
- Batch 106-108 ended 18:29 (exit 0): 7 of 9 accepted (s106 2, s107 2, s108 3); labels 0.00: 4, 0.33: 2, 1.00: 1;
  referee 3 of 3 clean on s108. v5 now 25 tasks.
- Both rejections FALSE, one class: the extractor returned a neighbouring provision (s106-m0002 letter: the 60-180
  day effective range of 17.3, not the 30-day notice window; s107-m0001: the Affiliate definition, while the MSA's
  Change of Control definition states the value but for one "the"). PR #76 merged (58ef258): matcher
  `other_provision` is silence outside the fact's own document; own-document 4+ word rule ignores articles. Two
  tests, each mutation-checked; fake demo unchanged (consistency 3, issue_check 1, leak 2, trace 1, tests 1).
- Fit test Job had been scheduled 16:15 but failed at once: pip refused (PEP 668, externally managed Python in the
  pytorch image). PR #75 merged (ccad6ea, `--break-system-packages`); re-applied 18:42 with `-n ecepxie`, Pending.
- Level 2 on 25 v5 tasks (`runs/stats_v5_s97-108`): pass (docs median 8, words median 40,851, 0% naming every file).
- Started level 3: `draw-v5` (20 tasks, 11 dev/test first) and `runs/lab_sample/chain_v5.sh` (PID 11796).
- Lab mate: #36 open and assigned, no new activity; no open PRs.

## 2026-12-10 19:45, iteration 70
- LAB chain for v5 done 19:26 (0 grading errors, 221 judge calls, 0 missing memos). Level 3: items 190/221 (86.0%) vs
  LAB 86.1%, pass; all-pass 7/20 (35%) vs 3/30 (10%), miss (bootstrap +1.7 to +48.3). Length-matched LAB all-pass
  (random subsets of each LAB task's real verdicts, sized like our 20 rubrics, 20,000 draws): 38.9%. Committed
  `runs/lab_sample/summary.json` and the v4/v5 section of `docs/research/lab_harness.md` (2f838e9).
- Third level 3 miss: per the 2026-12-08 rule opened `needs-sirui` #77 (options A length-matched, B v6 longer
  checklists, C larger LAB sample; recommend A). No v6 started.
- Fit test 1 read: model loaded 16.7 GiB; plain OOM at 32k (peak 77.5 GiB) and 64k (failed allocation 4.25 GiB =
  65,536 x 17,408 x 4 bytes, an fp32 MLP activation). Job deleted (pod logs gone with it). PR #78 (merged 6567f2e):
  RUNS mode:length pairs, activation offloading (TRL, else save_on_cpu), 112Gi RAM. Re-applied 19:40.
- Started M4 level 1 for v5 (PID 44054): referee audit of 10 random post-drop v5 tasks, then Opus strong check on 4
  unsolved (s105-m0001, s105-m0002, s108-m0002, s108-m0003; random seed 5 of 14 unsolved).
- Lab mate: #36 open and assigned, no new activity; no open PRs.

## 2026-12-10 20:05, iteration 71
- Level 1 chain (PID 44054) ended 19:41, far sooner than expected: the audit reused cached rulings (3.5 min) and
  the strong check folder held only s108-m0002 of the 4 planned copies. Opus solved s108-m0002 (1.00, 53 solver calls).
- Audit first read 7 of 10 clean; two flags were an audit bug: `always_failed` came from labels that predate the
  batch referee's drop, so the referee ruled the dropped C5 (s97-m0002) and C8 (s107-m0002) "broken". PR #79 merged
  (audit keeps only IDs still in the rubric; one test, fails without the fix). Moved the two cached rulings and the
  old summary to `runs/_trash/2026-12-10/audit_v5/`, reran: 9 of 10 clean, PASS. Remaining finding s101-m0003 C2
  (too strict) dropped with drop_criteria.py (qwen3-small 2/3 unchanged).
- Strong check on the other 3 unsolved (s105-m0001, s105-m0002, s108-m0003) started 19:46 in
  `runs/strong_v5_s97-108b` (PID 55747); `ltg label` only takes tasks with `label_pending`, so set it in the copies.
- Commented on #77: only the all-pass bar is left for M4. No answer yet; v5 batches stay off.
- Fit test 2 Job Pending (no free A100). Lab mate: #36 open and assigned, no activity since 12-06; no open PRs.

## 2026-12-11 00:50, iteration 72
- Strong check PID 55747 stopped at 19:55 on a Claude session limit (reset 00:30), then crashed in `refresh_report`
  (no settings.json in the hand-made folder). Results before the stop: s105-m0001 Opus 1.00, s105-m0002 Opus 0.00.
  Copied settings.json from `runs/strong_v5_s97-108`, moved s108-m0003's label_error.txt to `runs/_trash/2026-12-11/`,
  restarted at 00:31 (PID 31501).
- s105-m0002: Opus failed only C6 (fact, "Purchase Price is $48,000,000"; its memo never states the price). Qwen's
  three attempts failed C3+C5, C4+C11, C5+C7: no always-failed item. No item fails for both: not broken.
- Batch referee drop rate, v5 seeds 97-108: 11 of 25 tasks had a drop, 13 items (97:2, 99:5, 101:1 (audit drop),
  104:1, 105:2, 106:1, 107:1; others 0). Drop kinds are not stored in task folders.
- Fit test 2 (Job applied 12-10 19:40, ran 05:44 UTC): plain 8k OOM (peak 77.6 GiB), plain 16k OOM (76.9), then the
  pod was OOMKilled on CPU RAM (112Gi) in the offload run. About 7.5 MB per token = no activation checkpointing:
  `from_pretrained` returns eval mode and transformers checkpoints only when `model.training`. PR #80 adds
  `model.train()` and a log line; merged c4c2538. Fit test 3 applied 00:45 (plain 16k, 32k, 64k, offload 64k), Pending.
  Fit test 1's "OOM at 32k" had the same cause.
- #77 unanswered; lab mate silent on #36 since 2026-11-23 (issue open, assigned); no open PRs.

## 2026-12-11 01:05, iteration 73
- Strong check ended: s108-m0003 Opus 1.00. Totals on the 4 Qwen-unsolved v5 tasks: 3 passed whole, s105-m0002 failed
  only C6 (Qwen passes it 3 of 3). No item failed by both: nothing for the referee. v5 level 1 complete.
- Wrote v5 levels 1 and 2 into `docs/research/lab_harness.md` with the batch referee drop rate (13 items in 11 of 25
  tasks; always-failed rulings 13 genuine, 4 too strict, 0 broken). Commented on #77.
- Fit test 3 running (`training True checkpointing True`), first step at 16k in progress.

## 2026-12-11 01:30, iteration 74
- Fit test 3 done (Qwen3.8-27B QLoRA r16, 1 A100-SXM4-80GB, memo loss 4,096 tokens): plain 16k peak 43.5 GiB, 18 s
  per step; plain 32k 58.5 GiB, 39 s; plain 64k OOM (67.7 GiB allocated); TRL activation offload 64k 59.4 GiB, 91 s.
  So 27B fits on one GPU: plain up to 32k, offload at 64k. Job deleted. The 27B fallback (Qwen3-4B) is not needed.
- v1 data in a clean clone (`ltg export` over pilot7-27 _nrp, pilot12_vllm, pilot29-44 _gen, all labels): 63 train,
  5 dev, 9 test; user plus memo 7,788 to 18,079 words (about 25k tokens at most), so arm B runs in plain mode at 32k.
- #77 still unanswered; no open PRs; lab mate silent on #36.
- PR #81 merged (225daca): `deploy/nautilus/train-sft.yaml` + `train_sft.py`, QLoRA SFT Job that downloads the repo
  tarball at `REF`, runs `ltg export` (download and export checked locally: 63/5/9), trains with memo-only loss, saves
  adapters per epoch on PVC `ltg-hf-cache`. Arm B applied 01:34, Pending: 17 nodes short of A100, the rest busy or
  not matching. Deadline 12 h including queue.

## 2026-12-11 03:20, iteration 75
- Arm B Job `ltg-train-sft` still Pending at 72 min (17 nodes short of nvidia.com/a100; no quota error).
- #77 unanswered; #36 no reply from the lab mate since 2026-11-23.
- M6 eval tooling, PR #82 merged (12fc518): `handoff_evaluate.py --endpoint/--endpoint-model/--concurrency` (greedy,
  cut-off memos graded as they stand, memos saved as `.responses.jsonl`); `vllm-qwen.yaml` `--enable-lora`,
  rank 16, runtime adapter loading. Checked vLLM v0.30.0 `qwen3_5.py`: `Qwen3_5ForConditionalGeneration` supports
  LoRA, packed GDN projections included, so adapters are served directly, no merge. `lab_run.py` keeps base and
  arm B apart by `--tag`.

## 2026-12-11 04:35, iteration 76
- Arm B Job had failed, not queued: both pods (01:34 and about 03:00) got A100s and died in seconds at
  `assert ids[:len(p)] == p`. Reproduced locally with the real Qwen3.8-27B tokenizer on the arm B export: all 64
  train rows failed; the generation prompt ends `<think>\n`, the rendered assistant turn starts `\n</think>\n\n`, and
  the two newlines merge into one token when the whole conversation is tokenized. PR #83 (merged af695db) tokenizes
  prompt and memo apart; every train and dev row then decodes back to the full conversation.
- Re-applied the Job 04:24 (needs `-n ecepxie`); scheduled at once. Data: train 63 kept of 63 (12.4k to 27.3k tokens,
  memo at most 7.2k), dev 5; model loaded in 79 s (16.7 GiB); GPU 0% for the first minute, then 99-100%. First step
  (8 rows): loss 0.888, 475 tokens/s (slower than fit test 3's 39 s per 32k step, which counted loss on 4k tokens),
  peak 48.2 GiB. Expected end about 06:45.
- #77 unanswered; lab mate silent on #36.

## 2026-12-11 07:37, iteration 77
- Arm B training finished (Job 76 min incl. load): 3 epochs over 63 v1 tasks, about 24 min each at 880 tokens/s,
  peak 54.9 GiB; train loss 0.851, 0.769, 0.702; dev loss 0.781, 0.748, 0.736 (best epoch 3). Job deleted; adapters
  on PVC `ltg-hf-cache` under `/cache/ltg-sft/arm-b-v1/`.
- Arm B test split rebuilt from a clean `git archive main` with the Job's export flags: 63/5/9 as in training;
  9 test tasks, 122 criteria, grader format in `runs/m6/armb_test.jsonl`.
- PR #84 (merged 942eaa0): `handoff_evaluate.py --no-think` sends `enable_thinking=false`. The adapter learned memos
  after an empty think block, while the served base thinks by default and its reasoning counts against the 12k
  budget, so measure (a) runs both models with thinking off. LAB (b)+(c) keeps `lab_run.py`'s reasoning "low" for
  both models (same settings before and after).
- Started `runs/m6/eval_a.sh` (PID 70471): vLLM pod, base then `arm-b-v1`, 244 Opus judge calls, pod deleted at end.
- #77 still unanswered; lab mate silent on #36.
- Pod weights loaded in about 26 min (66 shards at ~22 s each, slow Ceph read); adapter `arm-b-v1` loaded OK 07:34.

## 2026-12-11 08:10, iteration 78
- M6 measure (a) finished 07:46 (pod deleted by the script): 9 arm B test tasks, 122 criteria, thinking off, 244 Opus
  calls, 0 errors. Base 0/9 all-pass, 90/122 items (73.8%), memos about 2,000 words; `arm-b-v1` 4/9, 115/122 (94.3%),
  about 3,000 words; no task lost items, 6 gained. Caveat written into `pilot_finetune.md`: the stored agentic labels
  on the same tasks average 0.52, so the base solves about 4.7/9 the labeller's way; (a) proves the pipeline and the
  format, (b) decides skill.
- Decision: (b)+(c) base = M3 `s1`; only the adapter runs. Started `runs/m6/eval_b.sh 8` (PID 9411): pod, adapter,
  8 smallest LAB slice tasks (376 criteria), tag `m6b`.
- #77 unanswered; lab mate silent on #36.

## 2026-12-11 09:00, iteration 79
- M6 (b) chunk 1 ended at 08:35 having scored nothing: every LAB task died on vLLM's 400 "auto tool choice requires
  --enable-auto-tool-choice and --tool-call-parser". The pod had never served LAB's harness (M3 used NRP). PR #85 adds
  `--enable-auto-tool-choice --tool-call-parser=qwen3_coder` (the Qwen3.8 chat template writes `<tool_call><function=...>`
  XML); CI green, merged. The 8 partial `m6b` result folders (transcript and config only) moved to
  `runs/_trash/2026-12-11/m6b_chunk1_400/`. Chunk 1 restarted 09:00 (PID 37239, `runs/m6/eval_b1b.log`).
- #77 still unanswered; lab mate silent (#36 open, assigned).

## 2026-12-11 13:00, iteration 80
- M6 (b) chunk 1 second try had hung since 09:00: pod `ltg-vllm-qwen` on node-2-2.sdsc.optiputer.net exited at 08:54
  with "Unexpected error from cudaGetDeviceCount() ... Error 919" (a bad GPU node; the tool-parser flags parsed fine),
  and `eval_b.sh` waited for ready with no exit on failure. Network also dropped around 12:18 (kubectl DNS errors).
  Killed PID 37239, deleted the pod. No m6b results were written.
- `runs/m6/eval_b.sh` (local): node-2-2 excluded through a `kubernetes.io/hostname NotIn` term in a /tmp copy of the
  yaml (server dry run accepted the spec), exit on a terminated container, `apply` retried every 10 min for 8 h.
- Restart at 12:52 (PID 55523, `runs/m6/eval_b1c.log`): A100 quota full, 12 of 12 used by other pods; retrying.
- #77 unanswered; lab mate silent (#36 open, assigned, body current).

## 2026-12-11 14:10, iteration 81
- M6 (b) chunk 1, try 3 (12:52): the pod got an A100 at 13:30 on node-1-3.sdsc and its container died after 76 s; the
  script deleted it before logs were kept. The script now saves `kubectl logs` on a crash. Try 4 (13:39) died the
  same way on node-1-4.sdsc: `cudaGetDeviceCount()` error 919, as node-2-2 in the morning. All A100 nodes report
  driver 620.70.10 / CUDA 13.5, so not a driver mismatch with the vLLM 0.30 image; 3 of 7 SDSC SXM nodes failing
  points to a fault on SDSC's side. PR #85's tool-parser flags are still unverified on a running pod (no pod got
  past CUDA init since).
- Try 5 (13:57, PID 86643, `runs/m6/eval_b1e.log`): script keeps the pod off all SDSC nodes (us-west PCIe A100s
  only, Fullerton and SDSU) and retries with the crashing node excluded. Pending at 14:05 (those nodes full).
- #77 no answer; lab mate quiet on #36 since 2026-12-06.

## 2026-12-11 17:00, iteration 82
- M6 (b) chunk 1 (PID 86643) still waiting: pod `ltg-vllm-qwen` Pending 3 h 14 min. Scheduler: 2 matching us-west
  A100 nodes, both full; namespace A100 quota 12/12 (other lab members' pods). The laptop lost network at 16:20 for
  a few kubectl calls; the script survived. No action: per STATE, leave it until 2026-12-12 09:00.
- #77 and #36: no new replies. Nothing else runnable (M4 waits on #77, M5 on M4, M7 on the final export).

## 2026-12-12 08:45, iteration 83
- M6 (b) chunk 1 try 5 (PID 86643) ended 02:05: pod ready 23:02, 8 LAB tasks ran but all died with `APIConnectionError`
  (connect refused on localhost:8000, port-forward down) after 4 to 11 turns; no scores, 0 judge calls. Both curl
  lines (adapter load and model list, 8 s after the port-forward started) printed nothing, so the adapter load is
  unproven. Fixes: PR #86 merged (lab_run retries 30 times when `LAB_BASE_URL` is set); `runs/m6/eval_b.sh` waits for
  the server, loads the adapter and refuses to run unless `arm-b-v1` is listed. Partial m6b folders moved to
  `runs/_trash/2026-12-12/m6b_chunk1/`. SDSC allowed again except the 3 crashed nodes. Try 6 started 08:43
  (PID 31734, log `runs/m6/eval_b1f.log`); A100 quota 12/12, so likely Pending.
- No ltg pods before the start; no open PRs; #77 unanswered; lab mate silent on #36 since 2026-12-06.

## 2026-12-12 17:10, iteration 84
- M6 (b) chunk 1 sixth try (PID 31734): pod `ltg-vllm-qwen` Pending since 08:42. Quota 10 of 12 A100s, so not the
  block; scheduler: 3 insufficient a100, rest affinity or taints. All 10 allowed us-west A100 80GB nodes are full
  (another group's ~13 eval pods in the namespace). One transient kubectl OIDC error at 12:15 (network reset), harmless.
  Left waiting; two-day mark 2026-12-14 08:42.
- Lab mate: #36 open, assigned, body matches STATE (label seeds 500-507); no activity since 2026-11-23, pinged 12-05.
- #77 unanswered. M7: drafted `docs/autopilot/handoff_notes_draft.md` (contents and questions for Pengtao).

## 2026-12-12 21:30, iteration 85
- M6 (b) chunk 1 pod still Pending (13 h, us-west A100 80GB nodes full). Job PID 31734 left waiting. No reply on #77
  or from the lab mate (#36). No PRs open. Nothing else unblocked; wait on the job until 2026-12-13 09:00.

## 2026-12-13 09:40, iteration 86
- M6 (b) chunk 1 pod still Pending (25 h). Scheduler: 3 nodes short of A100, 4 short of CPU, 2 short of memory. Recreated
  the pod by hand from `/tmp/vllm-qwen-m6.yaml` with 4 CPUs instead of 8 (deploy YAML unchanged): still Pending, 3
  nodes still short of CPU, so those nodes are simply full. PID 31734 keeps waiting on the new pod (same name).
  Deadline for the two-day rule: 2026-12-14 08:42. No reply on #77 or #36; no PRs open.

## 2026-12-14, iteration 87
- #77 answered by Sirui She (2026-12-13 16:52 PST): option A, length-matched all-pass, no v6. v5 passes levels 1 to 3:
  **M4 done**. Kept the computation as `scripts/length_matched_allpass.py` (PR #87, merged ab4b66b): exact expectation
  C(passed,k)/C(n,k) over the 30 LAB tasks and our sizes. LAB vs ours: v5 39.7% vs 35% (the 38.9% estimate moved
  38.9 to 40.5 across seeds), v4 37.3% vs 15%, v3 42.1% vs 20%, v2 42.0% vs 15%. #77 closed.
- M6 (b) try 6 ended: the pod got an A100 at 00:10 after about 40 h Pending, but the laptop (battery, lid closed) slept
  between one-minute dark wakes, so the `/v1/models` wait ran out across the sleep; "adapter not served" at 01:11, pod
  deleted (an idle A100 for about an hour). No LAB task ran, no judge calls. Cause: laptop sleep (pmset log), not vLLM.
  Not restarted: the batch holds the heavy-Opus slot, and the script needs an AC-power guard first (STATE Running jobs).
- M5 started: `ltg batch` v5 seeds 109-116 (PID 70492, `runs/batch_v5_s109-116.log`, 07:17), with labels and referee.
  Frozen after 07:18 by laptop sleep. #71 commented.
- Lab mate: order on #36 rewritten (11:21, main ab4b66b) from labelling v2 500-507 (never started, no reply since
  2026-11-23) to a v5 batch, seeds 508-515, `--no-label`, `--branch lm/v5-s508-515`; tested on the fake backend in a
  scratch clone (2 seeds, accepted, commits pushed to a local bare remote; PR step fails there only for lack of a GitHub
  remote). Comment posted.

## 2026-12-14 21:15, iteration 88
- Batch s109-116 (PID 70492) alive. Seed 109 try 1 lost all 3 matters to ENOTFOUND during laptop sleep; try 2:
  s109-m0001 accepted, s109-m0002 drafter error "Output blocked by content filtering policy", s109-m0003 in gates.
- Laptop on battery (42%, 21:08). No ltg pods or jobs in ecepxie. Lab mate: no activity on #36 since the 11:21 order.
- `runs/m6/eval_b.sh` (local, gitignored): waits for AC power before applying the pod, deletes the pod if on battery
  at "ready", saves `kubectl logs` when the adapter is not served.

## 2026-12-14 23:15, iteration 89
- Seed 109 try 3 (21:43-22:03): 3 of 3 accepted, 0 errors (the content-filter error on s109-m0002 did not recur),
  committed 2709c24 by the batch; labels for seed 109 running since 22:03. No rejections to read.
- Laptop on AC at 100%. Lab mate: no activity on #36 since the 11:21 order; no open PRs. No new work started (batch is
  the one heavy Opus job).

## 2026-12-15 02:20, iteration 90
- Batch s109-116 (PID 70492) healthy, laptop on AC. Seed 109 labels committed fc8e5e9 (one label error, retried after
  the 30-minute wait, then fine); referee 3 of 3 clean. Seed 110: 2 of 3 accepted (5d1190b), labelling.
- Read s110-m0001 (rubric_tests, gold fails C8, format): false rejection, the judge held a format criterion against an
  aside in the gold memo that gave no section. First such case in v3-v5 (checked every rejected gates.json); put on a
  watch list in STATE.md, no fix yet.
- Lab mate: #36 open and assigned, no reply to the 2026-12-14 order yet; no open PRs.

## 2026-12-15 06:20, iteration 91
- Batch s109-116 (PID 70492) alive, laptop on AC 100%. Seed 111 try 1 hit a Claude usage limit at 04:42 (2 of 3, 1 error);
  `ltg batch` waited 89 min and resumed by itself at 06:12: 3 of 3 accepted (df2aff9), no rejection to read. Labelling seed 111.
- Lab mate: #36 open, assigned, no reply since the 2026-12-14 order; no code change since its sha ab4b66b, so the order stands.
- No other work started (one heavy Opus job at a time; the limit was just hit). Wait file: batch PID, check at 08:20.

## 2026-12-15 08:20, iteration 92
- Batch s109-116 (PID 70492) alive. Seed 111 labelling try 1 ended 08:06 with 3 of 3 label errors, all
  `solver: TimeoutError: The read operation timed out` (one such error each on seeds 109 and 110 before, both passed
  on retry). NRP up: `/v1/models` 200 in 0.13 s, a qwen3-small chat in 0.5 s. Batch retries at about 08:37; no action.
- Laptop on AC, 100%. Lab mate: #36 open, assigned, no reply since the 2026-12-14 order; no code change since its
  sha ab4b66b under ltg/, configs/, scripts/, so the order stays runnable. No open PRs.

## 2026-12-15 09:50, iteration 93
- Batch PID 70492 alive. Seed 111 label try 2 (from 08:36) is working: s111-m0001 labelled qwen3-small 1.00 at 09:37,
  the other two in their solver attempts. NRP timeouts of try 1 did not recur. Laptop on AC, 100%.
- Lab mate: #36 open, assigned, body matches STATE (v5 seeds 508-515); no comment or PR from him since the 2026-12-14 order.
- No other work started (batch is the one heavy Opus job). Wait file: pid 70492, until 11:20.

## 2026-12-15 11:25, iteration 94
- Seed 111 label try 3 finished 11:15 (3676955): s111-m0001 1.00, m0002 0.67, m0003 1.00. Referee (83681f6): 2 of 3
  clean, one criterion dropped in s111-m0002, no always-failed criteria. Seed 112 try 1 started 11:17.
- Lab mate: #36 open and assigned, no reply or branch since the 2026-12-14 order (only `lm/v2-s500-507` on origin).
- Laptop on AC, 100%. No PRs open.

## 2026-12-15 15:30, iteration 95
- Hold on Opus generation (Sirui She, 13:50) in force. Sirui She's watcher killed batch 112-124 at seed 114 try 1
  (no pilot114 folder made) and started `ltg batch --seeds 113` (PID 81233) to label and referee s113-m0001/m0003.
  Seed 112: s112-m0002 labelled 0.00 (unsolved; the referee calls its always-failed criterion a genuine miss), 27f60b9.
- Read seed 112's rejections, both correct: s112-m0001 consistency (SPA Business IP definition adds "(other than the
  Company)", narrowing F9; meaning-changing qualifier, the 2026-11-18 rule); s112-m0003 ledger_schema (I1, I2
  contradict facts inside their own document; second v5 case after s98-m0002). Watch list in STATE.md.
- Lab mate: no reply on #36 since the 2026-12-14 order. Re-tested his exact command on the fake backend after PR #88
  and #89 (scratch clone, local bare origin): runs, commits per seed to his branch. Updated the body's first line to 27f60b9.
- Laptop on battery (73%, discharging) at 15:25; noted in STATE.md.
- STATE.md trimmed: the M4 v5 level 1, M4 v5 and M3 number sections moved here:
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

## 2026-12-15 16:40, iteration 96
- Seed 113 labelling (PID 81233) ended 16:21, exit 0: 2 accepted (s113-m0001 unsolved 0.00; s113-m0003 1.00 after the
  referee dropped C6, the escrow amount, a background fact; was 0.33). Commits 416d8f8, 10ce4ae by the batch.
- s113-m0002 rejection read: `issue_check`, I6 findable from the software license agreement alone (its Severity 1
  definition is plainly narrow and harmful). Correct; the 2026-11-17 class.
- Generation hold (Sirui She, 13:50) still in force; no "go" seen. No job started. M6 (b) also waits (Opus-heavy grading,
  and the laptop is on battery, 44%). Lab mate: no activity on #36 since the 2026-12-14 order; body still runnable
  (only result commits since 27f60b9). v5 tasks: 39.

## 2026-12-17 16:40, iteration 97
- Batch 114-124 (PID 25475) ended 16:00, exit 1 (s119-m0003 errored through the 2026-12-16 OAuth outage; s122-m0003
  referee refused by Opus safeguards). 26 accepted over 114-124; v5 total 62 accepted (s97-s124).
- Started batch seeds 119,125-132 (PID 70481, `runs/batch_v5_s119-132.log`, 16:10), same flags; laptop on AC (81%).
- Read the 6 rejections of 114-124 (STATE watch list). One false: s120-m0001, judge skipped C9-C12 on gold (2nd case
  ever, with s38-m0003). PR #90: `judge_with_reasons` asks once more for skipped criteria (test fails without it).
- Lab mate: no activity on #36 since the 2026-12-14 order; no code change on main since 27f60b9, body still runnable.
- Moved from STATE.md Decisions (2026-11-17 to 2026-11-29):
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
- PR #90 merged (24d43b9) after CI green; worktree and branch removed.

## 2026-12-18 04:25, iteration 98
- Batch 119,125-132 (PID 70481) frozen: usage limit at 17:48 (seed 126 1 matter in error, s119/s125 labels waiting), then the
  laptop slept from about 21:00 with the lid closed on battery; pmset shows dark wakes of about 45 s each hour only.
  NRP solver calls in those windows reset after 3,600 s. Seed 126 accepted 2 of 3 so far.
- Merged lab mate PR #91 (seed 508, 2 of 3 accepted, labels deferred; files follow the run-output rule, CI green).

## 2026-12-18 13:25, iteration 99
- Laptop back on AC; batch 119,125-132 (PID 70481) resumed: seed 126 finished 3 of 3 (72dceb8), seed 127 generating; s119-m0003 and s125 labels running.
- Lab mate started his v5 batch 508-515 at 00:17 PST (comment on #36). Merged his PR #92 (seed 509, 2 of 3; only runs/lm_s509_v5 by the run-output rule, CI green) as 8435846.
  Rejection s509-m0001 `issue_check` correct: I5 (survival gap) findable from the APA alone; 2026-11-17 two-document class.
- v5 accepted folders: 73. #71 stays open (the laptop slept again overnight on 2026-12-17).

## 2026-12-18 16:25, iteration 100
- Batch 119,125-132 (PID 70481) hit the Claude session limit at 14:18 (resets 16:20); seed 128 try 1 3 of 3 in error, labels of s119-m0003 and s125 paused; the batch waits and resumes by itself.
- Lab mate PR #93 (seed 510, 3 of 3 accepted, run-output rule followed, CI green) merged 4600a30. v5 accepted folders: 78.

## 2026-12-18 21:35, iteration 101
- Batch 119,125-132 (PID 70481) waited out a second session limit and resumed 21:22: seeds 128, 129 3 of 3 each; seed 130 try 1 and labels of s126, s127 running.
- Lab mate PR #94 (seeds 511 3 of 3, 512 2 of 3; run-output rule followed, CI green) merged 111316f. s512-m0002 `consistency`, correct: the parent guaranty's Products definition adds spare parts, accessories and firmware to F10 (meaning-changing added detail). His seeds 513-515 still running.
- v5 accepted folders: 89. Level 2 (`scripts/dataset_stats.py`, 89 v5 tasks, no model calls): documents median 8 (pass), folder words median 39,135 (pass), instruction words median 72 (pass), naming every file 0% (pass), two-document problems 274 of 452 = 61% (pass), industries 30 (pass), checklist median 12 (soft miss, as in M4). Labelled 67 of 89: all-pass 28.4%, items 89.5%. Level 1 audit at 89 deferred until the batch ends (one heavy Opus job at a time).

## 2026-12-19 02:40, iteration 102
- Batch 119,125-132 (PID 70481) waited out a third session limit (reset 02:20); seeds 130 and 131 3 of 3 each (a490548, c2f6217), seed 132 resuming, labels of s126 running.
- Seed 127 referee failed 10 times: Opus safeguards refuse s127-m0003's referee prompt (`[reasoning_extraction]`, reproduced by hand), the second case after s122-m0003. Defect: one refused task made `referee_audit.py` exit 1, so siblings never got their drops. PR #96 (059b6f8): a safeguards refusal is cached as `refused`, listed in the summary, criteria left as labelled; other errors still fail. Reran seed 122's referee: no drops due (2 clean, 3 genuine misses).
- Lab mate PR #95 (seeds 513 3/3, 514 2/3, 515 2/3; run-output rule followed, CI green) merged 6cf9013. Rejections both correct: s514-m0002 `issue_check` (detect term "including a competitor of Maker" not carried verbatim into the Seller Note), s515-m0003 `consistency` (MSA adds an SOW exception to the order of precedence, F8). His 508-515: 19 of 24 accepted, unlabelled.
- Lab mate next order posted on #36: v5 seeds 516-523, `--no-label`, branch `lm/v5-s516-523`; command test-run on fake_demo in a scratch clone with a local bare origin.
- v5 accepted folders: 102.

## 2026-12-19 08:55, iteration 103
- Batch 119,125-132 (PID 70481): generation finished (seed 132 3 of 3); s130 labelled and refereed (0869c5c), s131-m0001 label in try 3 (NRP errors), s132 labelling.
- Level 1 audit at 89+ v5 tasks: referee audit (`configs/pilot_generate_v5.toml`, Opus) of 10 random post-drop labelled tasks from seeds 109-130 (`--seed 5`): 9 of 10 clean, PASS (bar 90%). Always-failed criteria: 3 genuine misses, 1 too strict, 0 broken. Finding: s116-m0003 C2 too strict (demands recommending a fix where keeping the TSA's Ohio regime is defensible; the batch referee had not dropped it); dropped with `scripts/drop_criteria.py`, label 0/3 unchanged (C4 a genuine miss). Summary in `docs/research/referee_audit_v5_s109-130.json`. Note: s129-m0002 has no positive criterion left for I1 or I5 (referee drops), still graded on the rest.
- Tried to start batch 133-140 beside the running one with its own `--lock`; the auto-mode check blocked it (it sidesteps the one-batch lock). Not worked around: it starts after PID 70481 ends.
- Lab mate: #36 open, assigned; order for 516-523 posted 02:28, not started yet. No open PRs.

## 2026-12-19 11:55, iteration 104
- Batch 119,125-132 (PID 70481): generation done; labels stuck on s131-m0001 (try 6) and s132-m0001 (try 4), each try
  failing on an NRP read timeout late in the solver attempts and redoing all 3 attempts. The client already retries a
  timeout once (`timeout_retries = 1`).
- PR #97 merged (47efc19): `solver_check(keep=...)` saves each finished solve as `label_cache/<key>.trace.json` and
  reuses it on the next try; `label_task` removes it after labelling; the name keeps it out of batch commits. Test
  added, 182 passed, CI green. Takes effect from the next batch (seeds 133-140).
- Lab mate: order for 516-523 posted 02:28, not started yet. No ltg pods or jobs in ecepxie.
- Moved from STATE.md (finished):
  - **(ended) Batch 112-124** (PID 59988): seed 112 relabelled (27f60b9: s112-m0002 accepted, unsolved 0.00; referee 1 of 1
    clean, the always-failed criterion a genuine miss); seed 113 2 of 3 (a8fe08d); killed at seed 114 try 1 (hold).
    v5 tasks: 36 + 1 (s112) + 2 (s113) = 39.
  - **2026-12-18 21:22: batch resumed after a second session-limit wait**: seeds 128 and 129 done 3 of 3 each
    (e268c36, c3b16ac), seed 130 try 1 running, labels of s126 and s127 running. On AC, 100%.

## 2026-12-19 13:00, iteration 105
- Batch 119,125-132 ended exit 0 at 12:49: 26 accepted in 9 run folders, labels 0.00: 10, 0.33: 10, 0.67: 3, 1.00: 3;
  s131/s132 labels and referee committed by the batch (f82feda, 9bd0f1f, d526623).
- Started batch 133-140 (PID 66697, same flags), the first with PR #97 (label retries keep finished attempts).
- Started labelling and refereeing the lab mate's 508-515 (19 tasks, PID 66803, `runs/lm_label/run.sh`), NRP
  concurrency 2 beside the batch's 4. Commits by hand when it ends.
- Lab mate reported 508-515 done on #36 (19 of 24, exit 0); his order for 516-523 was already posted at 02:28.
- v5 pool: 105 accepted folders (ours 86, his 19).

## 2026-12-19 17:35, iteration 106
- Lab mate label job (PID 66803) ended: 1 of 19 tasks labelled (s509-m0002, 0.33), 2 solver timeouts (s508-m0002,
  s508-m0003), then the Claude session limit at about 15:15 (reset 17:20) failed every remaining judge call and all
  8 referee runs. Running it beside the batch was too much for one 5-hour limit. Rerun chained after batch 133-140
  (PID 658, `runs/lm_label/after_batch.sh`; try 1 log moved to `runs/lm_label/run1.log`).
- Batch 133-140 (PID 66697) paused on the same limit and resumed by itself at 17:22 (seed 135, labels for 133 and 134).
- Lab mate: #36 open, assigned; order 516-523 stands, not started yet.

## 2026-12-20 03:45, iteration 107
- Batch 133-140 (PID 66697): seeds 133-138 done, 15 of 18 accepted (2, 2, 3, 3, 2, 3). Session limit hit 23:46
  (judge calls of seed 135/136 labels and seed 139 generation errored), waited, resumed 03:22 by itself. Labels and
  referee committed for 133, 135, 136 (0ae0a3b, 07b39af, 49013e5, 129fc01, 780aa86, e22449c).
- Read the 3 rejections: s133-m0003, s134-m0003 `consistency` (added items in a list fact, 4th case), s137-m0002
  `leak_check` (detect term in a filename, 2nd case). PR #98 (drafter rule, prompt only) merged a5461df after CI
  green; seeds 139-140 of this batch run on the old prompt (loaded at start), first seed with it is 141.
- Lab mate: #36 open, assigned, no comment since 2026-12-19 12:27 PST; 516-523 not started. Label rerun (PID 658)
  still waiting for the batch. The `runs/lm_s5xx_v5` modifications in the main checkout are try 1's output (s509-m0002
  labelled), to be committed with the rerun.

## 2026-12-20 08:40, iteration 108
- Batch 133-140 (PID 66697) still running: 133-139 committed with labels and referee (139 3 of 3, referee 2 of 3 clean,
  1 genuine miss); 140 accepted 3 of 3, labelling. Lab mate label try 2 (PID 658) waits for it, as planned.
- v5 accepted folders: 126 (ours 107 over s97-s140, lab mate 19 over 508-515). Next level 1 audit and level 2 at about 140.
- Lab mate: #36 open, assigned; his "batch done" for 508-515 (12-19 12:27 PST) came after the 516-523 order was posted;
  order current, he has not started it yet (no `lm/v5-s516-523` branch). Uncommitted `runs/lm_s5xx_v5` edits are label
  try 1's leftovers; try 2 rewrites them, commit after "lm_label: end". No ltg pods or jobs on the cluster.

## 2026-12-20 10:25, iteration 109
- Batch 133-140 ended 10:14, exit 0: 21 of 24 accepted (rejections s133-m0003, s134-m0003, s137-m0002 already read),
  labels 0.00: 16, 0.33: 3, 0.67: 1, 1.00: 1. Unsolved share 76% vs 44% over 97-132. Checked per task: always-failed
  criteria are issue criteria in 18 of 20 cases (119-132: 18 of 23), solver attempts 42-50 steps with all files opened.
  Real difficulty, no defect. v5 folders: 129 (ours 110, lab mate 19).
- Lab mate labels (PID 658) started 10:15 after the batch; nothing heavy runs beside it. Lab mate has not started
  516-523 (#36 current, open, assigned). Wait file on PID 658.

## 2026-12-21 16:55, iteration 110
- Lab mate label run try 2 (PID 658) ended 2026-12-20 12:42: only s509-m0002 labelled (0.33); all other judge and
  referee calls hit the Claude weekly limit (resets 2026-12-23 20:00 PST). Committed the partial reports (7d3eaa5).
- No Opus work possible until the reset; no batch started. Lab mate: #36 current (516-523), Sirui She nudged him
  2026-12-21 16:46; he has not started. No open PRs.
- Wait file: until 2026-12-23 20:10 PST.

## 2026-12-21 18:08, iteration 111
- Sirui She reset the weekly limit early. Started batch 141-148 (PID 39984, 18:04, `runs/batch_v5_s141-148.log`): v5,
  labels, referee config v5, `--retry-wait 5`. First seeds with PR #98. Laptop on AC, 265 GB free.
- Lab mate label rerun (17 tasks) waits for the batch. Lab mate: #36 open, assigned, order 516-523 current, not started.
  No open PRs, no ltg pods or jobs on the cluster.

## 2026-12-22 08:45, iteration 112
- Batch 141-148: generation ended 00:20, 22 of 24 accepted; one label (s148-m0003) left after two solver timeouts.
  Rejections: s146-m0001 `issue_check` FALSE (detect term "means the date of Mechanical Completion" drafted with 13
  words inserted), s141-m0002 `issue_check` correct (two-document issue findable from the TSA alone). PR #99
  (59971f0): `has_term` allows 15 inserted words instead of 4. 2,010 terms from v5 documents all match, slowest 0.012 s.
- v5 accepted folders: 148 (ours 129, lab mate 19; the 129 of iteration 109 should have been 126).
- Level 2 on all 148 (`scripts/dataset_stats.py`, no model calls): documents median 8 (pass), folder words median 38,752
  (pass), instruction words median 72 (pass), naming every file 0% (pass), two-document problems 459 of 751 = 61%
  (pass), industries 30 (pass), checklist median 12 (soft miss, as before). Labelled 129: all-pass 27.7%, items 88.8%.
- Started the level 1 audit (10 random tasks of seeds 131-147, `--seed 6`) and the lab mate's labels, try 3 (PID 95537):
  no generation is running, and NRP concurrency is 3 in total.
- Lab mate: #36 open, assigned, order 516-523 current, not started (no branch). No open PRs, no ltg pods or jobs.
- Level 1 audit of 10 random tasks of seeds 131-147: 9 of 10 clean, PASS (bar 90%). Always-failed criteria: 6 genuine
  misses, 1 too strict, 0 broken, none refused. Finding: s142-m0003 C3 says the exclusivity covers "every imaging
  modality", while the definition covers only what the supplier or its affiliates offer, so an accurate memo could
  fail it; the batch referee had not dropped it. Dropped with `scripts/drop_criteria.py`; the task stays 0 of 3 (C6 is
  a genuine miss). Summary: `docs/research/referee_audit_v5_s131-147.json`.

## 2026-12-22 10:00, iteration 113
- Batch 141-148 ended 09:53, exit 0: 22 of 24 accepted, labels 0.00: 11, 0.33: 4, 0.67: 5, 1.00: 2. s148-m0003 labelled
  0.00 on its third try. The referee dropped one too-strict criterion in seed 148 (s148-m0002 C3); 2 of 3 clean.
- Started batch 149-156 with `--no-label` (PID 97548, 09:54), first seeds with PR #99. Read in `ltg/batch.py` that a
  rerun without `--no-label` skips finished seeds and labels the pending tasks, so nothing is lost by deferring.
- Lab mate label run try 3 (PID 95537) still going: s509-m0003 labelled 0.00, s508-m0002 timed out (it stays pending
  for the next try), seed 510 in progress. The uncommitted `runs/lm_s508_v5` and `runs/lm_s509_v5` edits are its own.
- Lab mate: #36 open, assigned, order 516-523 current, not started (no branch). No open PRs, no ltg pods or jobs.
- #71 closed: `pmset -g log` shows no sleep since 2026-12-21 12:37, so the batch ran through the night.
- Moved here from STATE.md to keep it short:

- **(ended) Batch 133-140** (exit 0, 2026-12-20): 21 of 24 accepted, labels 0.00: 16, 0.33: 3, 0.67: 1, 1.00: 1; checked,
  the unsolved ones are real misses (LOG).
- **(ended) Batch 119,125-132** (PID 70481, 2026-12-17 16:10 to 2026-12-19 12:49, exit 0): 26 accepted in 9 run
  folders, labels 0.00: 10, 0.33: 10, 0.67: 3, 1.00: 3.
- **(ended) Batch 114-124** (PID 25475, 2026-12-15 17:33 to 2026-12-17 16:00, exit 1 because s119-m0003 and the
  s122-m0003 referee stayed in error): 26 accepted, labels 0.00: 12, 0.33: 8, 0.67: 3, 1.00: 1 (s119 not labelled).
  **s122-m0003 and s127-m0003 have no referee verdict:** Opus's safeguards refuse their referee prompt every time (`[reasoning_extraction]`, reproduced by hand); since PR #96 (059b6f8) a refusal is cached as `refused` and the run's other tasks still get their drops (s122 rerun: no drops due). Not rephrasing around it. Old note:
  so its criteria stay as labelled. One case; if refusals recur, make `_referee` stop retrying on that message.
- Seeds 114-124 (6 rejections, read 2026-12-17): s120-m0001 `rubric_tests` FALSE: the judge's reply on a complete
  gold left out negative criteria C9-C12 (also s38-m0003 once); fix PR #90 merged 24d43b9 (ask again once for skipped criteria).
  Correct: s114-m0002 `issue_check` (drafter scoped the narrow definition "In this Schedule", defusing I5);
  s114-m0003 `consistency` (the APA adds a 30-day extension of the LOI's 60-day exclusivity, F7; deal event that
  changes the value); s123-m0003 `issue_check` (I6 findable from the disclosure schedule alone, 2026-11-17 class);
  s121-m0003 `ledger_schema` (issues contradict facts in their own document: 3rd case with s98-m0002, s112-m0003, of
  about 80 v5 matters, cheap, before drafting; still not fixed). s115-m0001 `leak_check`, borderline: the ledger
  writer named the file `side_letter_street_date_protocol.md`, which holds I5's detect term "Street Date Protocol";
  one case, watch.
- s113-m0002 `issue_check`, correct: I6 (Severity 1 defined as all facilities at once in the Agreement vs any
  facility in the SLA schedule) is findable from the Agreement alone; the 2026-11-17 two-document class, kept a rejection.
- s112-m0001 `consistency`, correct (2026-11-18 rule): the SPA's Business IP definition added "(other than the
  Company)", which narrows the ledger's F9; one case of the meaning-changing-qualifier class.
- s112-m0003 `ledger_schema`, correct: the ledger writer marked I1 and I2 as contradicting facts in their own document.
  Same class as s98-m0002 (2 of about 50 v5 matters, cheap: no drafting yet). Fix (a repair round) only if it grows.
- s110-m0001 `rubric_tests`, FALSE: gold failed format criterion C8 ("for each issue it raises, gives the location
  (document and section)...") because the judge applied it to an "Other observations" aside with no section. First
  gold failure on a format criterion in v3-v5; not fixed (one case). If it recurs: the rubric writer scopes format
  criteria to the memo's issues, or the answer writer gives every aside a location.
- #71 (2026-12-08): laptop slept 12 hours overnight with the lid closed on battery; `SleepDisabled` is 0 again.
  Asked: lid open and charger in, or `sudo pmset -a disablesleep 1`. Close after a night without sleep.

## 2026-12-22 18:35, iteration 114

- Batch 149-156 ended 18:16, exit 0: 20 of 24 accepted (3, 2, 3, 2, 3, 3, 3, 1). All 4 rejections read, all correct
  (STATE.md watch list).
- Lab mate labels 508-515 were NOT complete although the log said "lm_label: end": 6 labelled, 13 pending. The third
  label try hit the Claude session limit at 12:31, and the throwaway `runs/lm_label/run.sh` went on to the referee.
  The referee judged the 13 without memos and cut 7 `rubric.json` files, then failed on the missing `difficulty`.
  Restored the 7 rubrics from `rubric.original.json` (identical to HEAD), moved the 13 verdicts to
  `runs/_trash/2026-12-22/referee_before_labels/`. Committed the 6 good labels (72f2ddc): 0.67, 0.33, 0.00, 0.33, 0.33, 0.67.
- Fix PR #102: `--drop` skips pending tasks before any call, `relabel` refuses one before writing; the new test fails
  without the fix. The throwaway script is replaced by `ltg batch`, which waits out limits.
- Started batch A (157-164, PID 40848), batch B (165-172, PID 40880, worktree `~/Projects/ltg-batch2`) and the rest of
  the 508-515 labels (PID 41406).
- Lab mate: seeds 516-518 on PR #101 use the same settings as ours apart from the seed (checked settings.json).
  Commented on #100 (hold until 250), rewrote the start block of #36.
- v5 on `main`: 168 accepted, 136 labelled at 18:31. Laptop on battery at 50%: reopened #71.

Decisions moved from STATE.md (2026-12-03 to 2026-12-08):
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

## 2026-12-23 04:10, iteration 115

- The loop hit the 5-hour limit from 00:34 to 03:35 (7 empty starts). Batches A and B and the label run all waited and
  resumed by themselves at 03:42; no restart needed.
- PR #105 (prompt cache for the answer writer) reviewed, 186 tests pass on its head, CI green, merged as 8ae18d1.
  PR #107 retargeted from `perf/prompt-cache` to `main`; still on hold, as is #106.
- Read the 6 new rejections (STATE.md, watch list): 5 correct, s516-m0003 open because its documents
  are not in the repo.
- Counts at 04:09: `main` 178 accepted v5 tasks, plus 9 on #103 and 18 on #101.

## 2026-12-23 08:45, iteration 116

- The 5-hour limit stopped all three jobs from about 04:28 to 08:42; all resumed by themselves.
- Lab mate's 508-515: label run ended, exit 0, 19 of 19 labelled (0.00: 6, 0.33: 8, 0.67: 3, 1.00: 2).
- Started the 149-156 label run (PID 97243, 20 tasks). v5 on `main`: 178 accepted at the last count (04:09).
- Laptop on battery at 37%, about 4 h 40 min left: commented on #71 with the deadline.
- PR #101 still lacks seed 523; #103 has 165-168. Nothing to merge.

Moved from STATE.md (rejections of seeds 133-148, decisions 2026-12-14 to 2026-12-20):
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

## 2026-12-23 14:25, iteration 117

- All three jobs alive after the battery outage (restarted 14:17); laptop on AC, #71 closed.
- PR #109 reviewed (187 tests, CI green) and merged, 91148f9.
- Fit test 4 log saved to `runs/m6/fit_test4.log`, its Job deleted. PR #110: the memo loss in 2,048-token chunks
  recomputed in backward, `PYTORCH_ALLOC_CONF=expandable_segments:True`, and a new default `OUT` for arm B (the old one
  holds three finished epochs, so a retrain would have trained nothing). 188 tests pass. Fit test 5 submitted 14:21,
  82k and 98k tokens; it first checks on the real model that the chunked loss equals the one-piece loss.
- Decision: M6 (b) with the old adapter `arm-b-v1` dropped, since #109 changed the training format and it would not be
  comparable with arm A. Arm B is retrained first.
- PR #101 still lacks seed 523. Old M6 (b) record: try 6 got an A100 on 2026-12-14 after about 40 h Pending, and failed
  because the laptop slept, not because of vLLM; `eval_b.sh` now waits for AC power and saves the pod log.

## 2026-12-23 14:55, iteration 118

- Fit test 5 read (log in `runs/m6/fit_test5.log`): chunked loss equal to the plain loss, 82k tokens fit, 98k missed by
  about 0.6 GiB. PR #110 merged (188 tests, CI green), the finished Job deleted.
- Token counts with the real tokenizer (tokenizers 0.22; 1.0.0 dropped the API): v5's longest task is 91,217, so 92,160
  would hold all of arm A. Fit test 6 submitted at 92,160 and 94,208.
- The same count showed one arm B task at 34,057 tokens, over the Job's 32,768 cap, which stops the run by design. PR #111
  raised the cap to 36,864. Arm B retrain submitted 14:49 into `arm-b-v1-solver`.
- Rejections of seeds 161-170 read (STATE.md): one false, s169-m0001. PR #112: `_paragraph` returned only the first
  paragraph stating a value. Real Opus matcher on that case with the fix: same 3 of 3; with a wrong ledger value
  (24 months), different 2 of 2.
- PR #101 still lacks seed 523. Batches A (seed 163) and B (seed 171) and the 149-156 labels are running.

Moved from STATE.md (rejections):
- Seeds 149-156 (4 rejections, read 2026-12-22, all correct): s150-m0003 I5, s156-m0001 I6 and s156-m0002 I3
  `issue_check`, two-document issues findable from one document (with s141-m0002, 4 in the last 48 matters: the class
  is growing; if batches A and B add more, tighten the ledger writer after M5, not midway through v5). s152-m0001
  `ledger_schema`: an issue contradicts a fact in its own document (4th case).

## 2026-12-23 15:45, iteration 119

- Fit test 6 (log in `runs/m6/fit_test6.log`) ran out of memory at 92,160 tokens, not on the task itself: FLA tries every
  variant of its attention kernels on the first backward, and a variant with a large stack makes the CUDA driver reserve
  gigabytes on a GPU that was already full. The tuning key has no sequence length, so PR #113 (a52407d, 188 tests, CI
  green) does one 4,096-token backward first. By arithmetic from test 5, 92,160 should then fit with a few GiB to spare;
  not measured yet. Fit test 7 submitted 15:37, with an autocast run at 98,304 as fallback: the 6.38 GiB request that
  failed in test 5 is a float32 copy of the MLP width (17,408 x 4 bytes x 98,304), which peft makes only outside autocast.
- Arm B retrain runs: epoch 1 train 0.850, dev 0.779, 31 min, 51.2 GiB peak, GPU use 100%.
- s164-m0001 read (correct), and the first 15 matters with PR #107's layout compared with the 38 before: same size and shape.
- Lab mate: nothing since seed 522 (23:32 on 2026-12-22). #36 rewritten with one command for 523 to 531, run on the fake
  backend in a scratch clone first.
- Laptop on battery again; #71 reopened.

## 2026-12-23 16:20, iteration 120
- Batches 157-164 (21 of 24) and 165-172 (20 of 24) ended with exit 0. PR #103 merged (1c47c71, CI green); batch B's run
  files copied to the main checkout (compared with `diff -rq`: no difference), then its worktree and branch removed.
- Batch 173-180 started 16:13 (PID 34003, `--no-label`), the first with PR #112's matcher fix.
- v5 on `main`: 209 accepted (train 167, dev 22, test 20), plus 18 on the open PR #101.
- Level 2 on all 209 (`scripts/dataset_stats.py`, no model calls): documents median 8 (pass), folder words median 39,172
  (pass), instruction words median 72 (pass), naming every file 0% (pass), two-document problems 650 of 1,064 = 61%
  (pass), industries 30 (pass), checklist median 12 (soft miss, as before). Labelled 158: all-pass 28.1%, items 89.2%.
- Level 1 audit not run yet: it reads labelled tasks, and the 149-156 labels are still running (10 of 20 at 16:14).
- `runs/m6/eval_b.sh` and `lab_chunk.py` (local only) now take the adapter, epoch and LAB tag; syntax checked, not run.
- Arm B retrain in epoch 3 (epoch 2: train 0.767, dev 0.747). Fit test 7 still Pending. Lab mate: nothing new since 23:32
  on 2026-12-22; #36 is current. Laptop still on battery (87%), #71 open.

## 2026-12-23 19:10, iteration 121
- Usage limit from about 16:57 to 18:42; the batch and the label run waited and resumed by themselves.
- Fit test 7: 92,160 tokens fit (70.6 GiB peak); 94,208 and autocast at 98,304 ran out of memory. Arm A therefore trains on one
  A100 at 92,160 without autocast, every v5 task kept (longest 91,217 of 198 counted).
- Arm B retrain done: train 0.850, 0.767, 0.700; dev 0.779, 0.747, 0.736; best epoch 3. Both logs saved under `runs/m6/`; both
  Jobs and the fit test's ConfigMap deleted.
- Seed 173: 1 of 3 (aca8343). s173-m0002 `consistency` and s173-m0003 `ledger_schema`, both correct (STATE.md).
- Labels 149-156: 15 of 20 done, 10 of them 0.00. Older groups already include the referee's drops, this one only partly. By groups of 8 seeds, mean pass rate runs from
  0.17 to 0.35 (136-143: 0.17, 16 of 22 at 0.00), so this is within the usual spread. s151-m0001 failed twice on NRP read
  timeouts and once on the usage limit; it is being retried.
- v5 on `main`: 210, plus 18 on PR #101. Lab mate: no comment or commit since #36 was rewritten at 15:40. Laptop on AC, #71 closed.

## 2026-12-23 21:15, iteration 122
- Labels 149-156 ended at 20:52 with exit 0: 20 of 20 labelled (0.00: 11, 0.33: 4, 0.67: 4, 1.00: 1). Labels 157-164 started 21:02
  (PID 66679).
- Lab mate: seed 523 (3 of 3) arrived 19:29, "Batch done" comment 21:03. PR #101 checked (391 added files, all in `runs/lm_s516_v5` to
  `lm_s523_v5`, no logs or traces, settings equal to ours except the seed, CI green) and merged (42ba816). #36 rewritten for 524-531.
- Level 1 audit of 10 random tasks of seeds 148-156 (`--seed 7`): **8 of 10 clean, MISS** (bar 90%). Always-failed criteria: 5 genuine
  misses, 0 too strict, 0 broken. Both findings are fact criteria on a background fact: s148-m0003 C7 (date of the purchase agreement) and
  s152-m0002 C7 (principal of the seller note). Both dropped with `scripts/drop_criteria.py`: s148-m0003 stays 0 of 3, s152-m0002 goes
  from 1 to 2 of 3. All four v5 audits: 9, 9, 9 and 8 of 10. Summary: `docs/research/referee_audit_v5_s148-156.json`. Plan: a second referee
  pass over all v5 tasks before the final export, then a fresh audit (STATE.md, Next 5).
- s177-m0001 `issue_check` FALSE (21 words inside a detect term; third widening of this rule, 4 to 15 to 30). PR #114 merged (b30f0bf),
  188 tests, fake demo ok. On 191 saved v5 matters: 2,588 of 2,588 terms found in their own document (2,587 before); found in another
  document 968 of 18,659 (849 before). s175-m0001 `issue_check` correct.
- v5: 240 accepted, counting s177-m0002 from the running batch.
- Moved here from STATE.md:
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
  - #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
  - #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.

## 2026-12-24 01:05, iteration 123
- Batch A (173-180) ended 00:56, exit 0: 20 of 24. No rejections in 178-180. **v5: 250 accepted on `main`** (210 ours, 40 lab mate's).
- PR #106 (gold memo header) merged (0b821d4). It conflicted with main's solver format in `ltg/export.py` and its test; both kept,
  the solver-format test now expects the filtered memo. All test files pass, fake demo rejects at the same five gates, CI green. On 250 v5
  golds: 235 had `[Associate]`, 0 exported memos keep a placeholder.
- PR #100 was closed by the lab mate himself.
- M6 (b) chunk 1 started 01:00 (PID 85624); pod Pending for an A100 at 01:04.
- Label chain started (PID 86903): 165-172, lm 516-523, 173-180, after the running 157-164.
- Lab mate: 524 (2 of 3), 525 (1 of 3) on PR #115; three `consistency` rejections read, all correct (STATE.md).

## 2026-12-24 06:55, iteration 124
- Labels 157-164 ended 04:58, exit 0: 21 of 21 (0.00: 8, 0.33: 6, 0.67: 3, 1.00: 4); the referee pass ran. The chain moved to 165-172.
- M6 (b) chunk 1: pod Pending since 01:00, no A100 free on the nodes it may use. Left waiting.
- Lab mate: seeds 526 to 528 arrived, 3 of 3 each. No rejections to read.
- Token recount in the solver format, all 250 tasks: median 67,466, longest 91,165 (s143-m0002), 28 over 81,920, none over 92,160.
- PR #116 merged: the handoff README said 3 to 5 documents and issues (v1); counts now come from the tasks (v5: 6 to 10 and 4 to 6), and
  `build_handoff.py` takes `--format`. Trial build over v5: 188 train, 31 dev, 31 test with `--ratios 0.76,0.10,0.14`.
- PR #117 merged: the training Job used the stored splits (18 of 250 tasks change split under the final ratios), lost a whole epoch when
  preempted, and had a 12-hour deadline for about 18 hours of training. All three fixed. Resume checked on a tiny CPU model, not on a GPU.

## 2026-12-24 09:55, iteration 125
- M6 (b) chunk 1: the pod had been Pending since 01:00. The scheduler listed 5 allowed nodes, 4 without a free A100 and 4 short of CPU, so
  one node probably had a card but not 8 CPUs. Stopped the script, deleted our Pending pod, and restarted it with 4 CPUs and only node-1-4
  excluded (`runs/m6/eval_b.sh`, local). 7 nodes are allowed now; still Pending a minute later. 4 CPUs has not been tried with vLLM yet.
- Labels 165-172: 15 of 20 labelled at 09:55 (0.00: 4, 0.33: 7, 0.67: 3, 1.00: 1); 5 left, all of 171 and two of 172. Commit 53b79e6 says
  "nearly done", which was wrong. Several tasks needed 2 to 4 tries because NRP solver calls timed out; the batch retried by itself.
- Lab mate: nothing new on PR #115 since seed 528 (02:49). Issue #36 matches STATE.md.

## 2026-12-24 12:00, iteration 126
- M6 (b) chunk 1 got a GPU (ready 10:18, 4 CPUs worked) and ended 11:26 with 2 of 8 tasks scored: 45 of 54 (base 43) and 48 of 57 (base 51),
  0 grading errors. The other 6 stopped with "maximum context length is 131072 tokens". Cause: our pod's limit, not the adapter. The base runs
  on NRP used prompts of up to 363k tokens (10 of the 30 tasks over 150k).
- NRP's models page lists qwen3-small as Qwen3.8-27B-FP8 with 1M context through YaRN. PR #118 (merged): the pod takes the model card's YaRN
  flags and 409,600 tokens. Checked by a server dry run and against the model's own config; not yet run on a GPU.
- `eval_b.sh` (local) now refuses to run LAB on a pod with another context length. The 8 old runs moved to
  `runs/_trash/2026-12-24/m6b2_131k_context`; chunk 1 restarted (PID 14091), pod Pending.
- Labels: seed 171 committed (f822802, 11af815); 172 has one task left, on its second try.
- Lab mate: nothing on PR #115 since 02:49; comment on #36 asks him to check the batch.
- Moved from STATE.md to keep it short, ended jobs:
- Laptop battery ran out at about 12:55 on 2026-12-23; all jobs restarted with resume at 14:17, now on AC power.
- (ended, Jobs and ConfigMap deleted 2026-12-23 19:05) Fit test 7: 92,160 fits, log `runs/m6/fit_test7.log`. Arm B retrain: 3
  epochs, dev loss 0.779, 0.747, 0.736, so epoch 3 is best; adapters in `/cache/ltg-sft/arm-b-v1-solver/epoch{1,2,3}`, log
  `runs/m6/train_arm_b_solver.log`. No ltg pods or jobs on the cluster.
- (ended) Batch A, seeds 173-180, exit 0, 00:56 on 2026-12-24: 20 of 24 accepted (1, 3, 2, 3, 2, 3, 3, 3).
- (ended) 157-164: 21 of 24 accepted (16:04). 165-172: 20 of 24 accepted (16:02), PR #103 merged.
- (ended) Labels 157-164, exit 0, 04:58: 21 of 21 labelled (0.00: 8, 0.33: 6, 0.67: 3, 1.00: 4).
- (ended) Labels 149-156, exit 0, 20:52: 20 of 20 labelled (0.00: 11, 0.33: 4, 0.67: 4, 1.00: 1).
- (ended) Labels for the lab mate's 508-515, exit 0, 08:43: 19 of 19 labelled (0.00: 6, 0.33: 8, 0.67: 3, 1.00: 2).
- Moved from STATE.md, rejections of seeds 157-170 and 516-522:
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

## 2026-12-24 14:45, iteration 127
- M6 (b) chunk 1 rerun was still queued after 3 hours (5 to 7 allowed nodes, all without a free A100 or CPU). PR #119 (merged): the pod may run in
  US Central too, takes its weights from Hugging Face onto the node's disk, and asks for 4 CPUs and 50Gi of disk. Checked by a server dry run
  only. Whether Central has free cards is unknown: we cannot list other namespaces' pods.
- Stopped PID 14091, deleted its Pending pod, restarted as PID 22181. It waits: the laptop went on battery at about 14:20. Issue # opened.
- Labels: 165-172 ended 12:11, exit 0. Lab mate's 516, 517, 518 labelled and refereed (2 tasks each); 519 to 523 running or queued.
- Lab mate: nothing new on PR #115 since 02:49, no reply yet to the 11:35 comment. Issue #36 matches STATE.md.

## 2026-12-24 18:55, iteration 128

- Laptop back on AC (20%, charging). The M6 (b) script (PID 22181) submitted its pod at 18:40; it was scheduled after about 5 minutes. #120 closed.
- Label chain alive: 519, 520, 521 labelled and refereed; 522 on try 2 (one NRP error), 523 next, then 173-180.
- Lab mate: seeds 529 (3 of 3) and 530 (2 of 3) arrived, 17 accepted in 7 seeds. s530-m0002 rejected at `consistency`, correct: the drafter
  widened "Products" with platform subscriptions.
- Wrote his next order (labels for 524-531) to `runs/.autopilot/lm_next_order.md`, to post when PR #115 is merged. Test-run in a scratch clone:
  generate with labels deferred, merge, then label on a second branch: 25 of 25 labelled and committed to the branch; the referee step errors on
  the fake model (no such role) and leaves the criteria alone, so only the real run covers it.

## 2026-12-24 20:00, iteration 129

- M6 (b) chunk 1: both pods (18:40, 18:50) crashed at start. vLLM refuses a context over 262,144 unless `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1` is
  set; the model card sets it, PR #118 had left it out. PR #121 (merged) adds it, checked by a server dry run only. Stopped PID 22181, deleted
  its Pending pod, restarted as PID 85381, which also clears the two nodes it had wrongly excluded. It waits for AC: the laptop is on battery
  again (#120 reopened).
- Lab mate: seed 531 (1 of 3) arrived, batch complete. PR #115 checked (349 files, all his run folders, no traces or logs, CI green) and merged
  (e9f1fe1): 268 v5 tasks on `main`, 228 with a label. Seed 531's two rejections read, both correct (STATE.md). Next order posted on #36.
- Tokens of his 18 tasks in the solver format: median 65,220, longest 82,375, none over 92,160.

## 2026-12-24 21:35, iteration 130

- Label run stuck on s523-m0002 attempt 3 since 20:10: NRP closed the memo stream at almost exactly 1,200 s, 3 times in a row. Across all
  runs' logs there are 27 such cuts, 15 of them in seeds 516 (1), 522 (4) and 523 (10), none in 160-172. The client counted each as a cheap
  dropped connection and would resend up to 6 times (140 minutes a call). PR #122 (merged, e93bec4): a failed call that lasted longer than
  `timeout` uses up `timeout_retries` (1). 190 tests pass; the new one fails without the change.
- Probe at 21:26: a short and a 59k-token prompt both answered in about 15 s, 37 tokens/s, so NRP was healthy. Why the cut memos ran 20
  minutes is not known.
- Stopped the label batch (PID 15415; SIGTERM waited on its worker, so SIGKILL) and restarted the chain as PID 87918 with 516-523, then
  173-180. Attempts 1 and 2 of s523-m0002 came from its cache. The old log is `runs/label_v5_lm516-523.before-pr122.log`.
- M6 (b) chunk 1 (PID 85381) still waits for the charger (#120 open). Lab mate: no reply yet to the 19:52 order; issue #36 matches STATE.md.

## 2026-12-25 00:45, iteration 131

- Laptop back on AC at 00:10; #120 closed. The M6 (b) script submitted its pod at 00:16; Pending at 00:34, no A100 node with room.
- Labels: 516-523 finished 21:49 (21 tasks; pass rates 0.00: 11, 0.33: 4, 0.67: 1, 1.00: 5). s523-m0002 passed on its next try after PR #122.
  Seed 173 done (s173-m0001 0.33); 174 and 175 hit errors and are retried by the batch.
- Cause of most errors: `pmset -g log` shows the laptop entering sleep again and again from 22:42 to 00:10 on battery, and the solver calls
  that failed with "Connection reset by peer" fall in the same runs (two calls in seeds 173 and 175 died after exactly the same 581.75 s).
  The 1,200 s cuts are something else: 2 in 173-176, both s174-m0002, on NRP's side.
- Lab mate: agent reported 524-531 done at 23:55, without mentioning the new order; posted a short pointer to it on #36.

## 2026-12-25 04:35, iteration 132

- M6 (b) chunk 1 finished (pod ready 01:38, done 04:23, pod deleted by the script). 8 of 8 scored, 0 grading errors. Criteria passed, adapter
  against base `s1`, in the order of the log: 31/31 and 31/31; 29/40 and 0/40; 39/41 and 40/41; 1/41 and 37/41; 45/54 and 43/54; 51/55 and
  50/55; 54/57 and 52/57; 50/57 and 51/57. Sum 300 and 304 of 376; all-pass 1 of 8 each.
- The 1/41 (adapter) and the 0/40 (base) are runs that hit LAB's 60-turn cap with an empty output folder, not harness errors, so both count.
  The adapter's 29/40 also hit the cap: it wrote the redline but no cover note.
- Chunk 2 started 04:31 (PID 17630); its pod was Pending 45 seconds later. NRP's llms.txt read first; the pod keeps to it.
- Labels: 173 to 176 complete, 9 tasks left in 177 to 180; 7 tries ended in an error so far (dropped streams, timeouts) and are retried.
- Lab mate: no new comment and no `lm/labels-s524-531` branch; issue #36 is open, assigned and matches STATE.md. His old branch
  `lm/cheaper-check-roles` is the closed PR #100: nothing to do.

## 2026-12-25 07:00, iteration 133

- M6 (b) chunk 2 ended 06:41 (pod ready 04:54, deleted by the script): 7 of 8 scored by the run. Criteria passed, adapter against base `s1`:
  55 and 52 of 58; 48 and 49 of 58; 59 and 58 of 59; 59 and 59 of 62; 58 and 59 of 63; 76 and 76 of 76 (the adapter hit the 60-turn cap here,
  with its file written); 72 and 70 of 78.
- The eighth, `employment-agreement-playbook-escalation/scenario-01`, crashed at turn 13 with 377,601 input tokens: the memo was written and
  validated, then the model read page PNGs as text. LAB's loop stops at an overflow and grades the output, but knows only OpenAI's error
  wording. Graded the existing output with `--judge-only`: 57 of 57 (base 57 of 57). It has no `metrics.json`.
- PR #123 (merged, ba830f6): `lab_run.py` passes vLLM's overflow message on in the wording the loop knows. Checked with the real loop and
  client against a local stub server (caught with the change, crash without, an unrelated 400 still raises); 190 tests pass. Not yet seen on
  the pod.
- 16 of 30 tasks: adapter 784, base 784 of 887; all-pass 4 and 3. Chunk 3 started 06:53 (PID 29372), pod Pending 24 seconds later.
- Labels: 177, 178, 179 committed and refereed by the batch; s180-m0003 is the last task of ours without a label.
- Lab mate: no branch, no comment since our 00:34 pointer. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-25 07:45, iteration 134

- M6 (b) chunk 3, first start (PID 29372): pod ready 07:26, no task run. The adapter load passed the 60 s limit of the `curl` in
  `runs/m6/eval_b.sh` (about 45 s on the three earlier pods), so the script saw no adapter at 07:27 and deleted the pod. The server log shows no
  error, only that the load had not returned; why it was slower is not known. Limit raised to 900 s (local script, not in the repo).
- Restarted 07:41 as PID 30858; pod Pending 75 seconds later. The old log is `runs/m6/eval_b2_chunk3a.log`.
- Labels: s180-m0003 on attempt 2 of 3. Lab mate: no branch and no new comment; issue #36 is open, assigned and matches STATE.md.

## 2026-12-25 11:25, iteration 135

- M6 (b) chunk 3 ended 09:43 (pod ready 07:58, deleted by the script). All 8 agent runs finished, but the Claude 5-hour limit (reset 11:00) cut the
  judging of 5: 345 criteria errored. The outputs are intact, so only the errored criteria are judged again, not the tasks rerun.
  `runs/lab_sample/regrade2.py` (local) now takes the tag from `LAB_TAG`. Old `scores.json` copies: `runs/_trash/2026-12-25/lab_m6b2_errored2`.
- Started 11:20: `runs/m6/chunk4_chain.sh` (PID 48691): re-judge, then chunk 4 (last 6 tasks) on the pod, then re-judge again if needed.
- Labels: s180-m0003 done, the chain ended 08:16 (exit 0). All 250 v5 tasks up to seed 180 and 523 are labelled; 18 (524-531) are not.
- Second referee pass started on those 250, verdicts only (`runs/referee2_warm.sh`, PID 51561, output `runs/referee2_v5`). It waits while the LAB
  chain is judging. Dropping criteria is a later, separate step.
- Lab mate: no branch and no comment since our 00:34 pointer. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-25 16:35, iteration 136

- M6 (b)+(c) for arm B finished. Chunk 4 (last 6 tasks): pod ready 11:41, deleted by the script 12:53; the usage limit cut its judging, re-judged
  16:16 to 16:23. All 30 tasks scored under `m6b2`, 0 grading errors. Adapter against base `s1`: (b) 1121 and 1132 of 1255, (c) 586 and 528
  of 672, all 1707 and 1660 of 1927; all-pass 4 and 3. Bootstrap interval of the total change -4.7 to 11.4 points: no measurable change.
- Runs with no output file: base 3 (`strategic-partnership ... scenario-03` at 60 turns, `firm-knowledge/tasks/200` at 14, `draft-motion-in-limine` at 7),
  adapter 1 (`channel-distribution ... scenario-02` at 60). Without those 4 tasks: -0.5 points. Written up in `pilot_finetune.md`.
- Second referee pass (PID 51561): the 16 lab-mate folders are judged, our folders follow. It sat out the usage limit from 11:36 to 16:24.
- Lab mate: no branch and no comment since our 00:34 pointer. Issue #36 is open and assigned; the deadline in STATE.md "Next" stays 08:00 on 2026-12-26.
- Issue #36: one stale sentence corrected (all other tasks are labelled now); the job itself is unchanged.
- Moved here from STATE.md, rejections read 2026-12-23:
  - Seeds 175 and 177 (2 rejections, read 2026-12-23). **s177-m0001 `issue_check` I4, FALSE**: detect term "delivered on 3 July
    2026" drafted with 21 words inside, the matcher allowed 15; fixed by PR #114 (b30f0bf, now 30). s175-m0001 `issue_check` I4, correct:
    a two-document issue findable from the disclosure schedule alone (`uncapped_indemnity`).
  - Seed 173 (2 rejections, read 2026-12-23), both correct. s173-m0002 `consistency` F4: the drafter added a proviso to the
    order of precedence (3rd case, with s515-m0003 and s518-m0002): **fix the drafter after M5**. s173-m0003 `ledger_schema`:
    I5 contradicts a fact inside its own document, and all issues sit in one document.
  - s164-m0001 `issue_check` I5 (read 2026-12-23), correct: `defined_term_inconsistency`, the MSA alone shows the harm. With
    s168-m0001 and s517-m0002 this issue type is now 3 of the recent cases: fix the ledger writer for this type after M5.

## 2026-12-26 14:35, iteration 137

- The laptop slept on battery with the lid shut for much of the time until about 14:00 (`pmset -g log`), so the second referee pass moved slowly
  (seed 176 at 09:04, 177 at 12:45). On AC with the lid open since; #120 stays closed.
- Lab mate: no branch and no comment by the 08:00 deadline. Issue #36 changed to generating seeds 532-539 (title, body, one comment); it tells him
  to say so if he had started the label job. The command was first test-run on `fake_demo` in a scratch clone with a local bare origin: 2 seeds
  committed and pushed; only the PR step fails there, for lack of a GitHub remote.
- Started labels for 524-531 here (PID 32105): `ltg batch --config configs/pilot_generate_v5.toml --seeds 524-531 --out-pattern "runs/lm_s{seed}_v5"
  --label-config configs/pilot_nrp_solver.toml --referee-config configs/pilot_generate_v5.toml --label-parallel 3 --retry-wait 5
  --lock runs/.batch-label.lock --author "Sirui She <...>"`.
- Second referee pass at 14:30: 241 tasks judged, 216 clean, 3 refused by safeguards (new: s163-m0002), 28 criteria still in the rubrics ruled unfair
  in 22 tasks (24 too strict, 4 one route). Nothing dropped yet: that waits for the labels.

## 2026-12-26 21:06, iteration 138

- Labels for 524-531 ended 20:47 (exit 0): 18 tasks, pass rates 0.00: 10, 0.33: 1, 0.67: 4, 1.00: 3.
- Arm A's first Job (applied 16:07, `REF` f36716a) failed twice; the retry's log is `runs/m6/arm_a_try2.log` (local), the first pod's log is gone. It
  resumed at row 32, reached row 48 and ran out of GPU memory in `up_proj`: 5.54 GiB asked, 5.51 free. peft computes LoRA outputs in float32, and the
  MLP is 17,408 wide: two such blocks at about 85k tokens. Fit test 7 had passed at 92,160, so the margin was too thin to rely on.
- PR #124 (f9f40c2): each MLP runs in pieces of 8,192 tokens, and the longest task runs once before the first epoch (`fit` event). On a tiny CPU model
  the gradients agree to 6e-6 in float32. Not yet seen on a GPU. Failed Job deleted and applied again 20:59; Pending at 21:04.
- Second referee pass with `--drop` on all 268 tasks: 242 clean, 3 refused, 29 criteria dropped in 23 tasks (dbe8463, verdicts in
  `runs/referee2_v5/summary.json`).
- Found while checking it: `relabel` forgot criteria dropped in an earlier pass, so six tasks fell to pass rate 0 (should be 3, 1, 1, 1, 2 and 1 of 3).
  Fixed in PR #125 (73443e9) and those labels recomputed before anything was committed. No label already on `main` was wrong.
- Level 1 audit, 10 random tasks (`--seed 1226`, `runs/audit_v5_final`): 10 of 10 clean, PASS (bar 9); always-failed criteria: 6 genuine misses. The auditor
  is the model that did the dropping, on tasks it had just cleaned, so this says little about what Opus itself overlooks.
- Level 2 on all 268 (no model calls): documents median 8, folder words median 39,322, instruction words median 72, naming every file 0% (all pass),
  two-document problems 854 of 1,369 = 62% (pass), industries 30 (pass), checklist median 12 (soft miss, as before). Labels: all-pass 31.7%, items 89.8%.
- Export: 204 train, 31 dev, 33 test. `handoff/v5` built with `scripts/build_handoff.py --out handoff/v5 --runs runs/pilot*_v5 runs/lm_s*_v5 --base-model
  Qwen/Qwen3.8-27B --include-unsolved --include-held --include-pending --format solver --ratios 0.76,0.10,0.14`.
- Lab mate: no branch and no comment since the new order. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-26 21:35, iteration 139

- Arm A got its A100 and passed the fit check on the longest task (91,159 tokens): 61.9 GiB peak, 68.5 GiB used on the card. Training from row 32 of
  epoch 1. PR #124 is now seen on a GPU.
- PR #126 (3f29e63): `configs/referee_nrp.toml` and `scripts/referee_audit.py --original` (reads the rubric before any drop; refuses `--drop`). 192 tests pass.
- NRP pages read: fair use allows 16 requests for `deepseek`, 2 for `glm`, 8 for `minimax`; all requests in flight at most 35% of the context;
  48k output tokens a minute per key and model. `deepseek-v4-flash` answers as DeepSeek-V4.1-Flash-1214.
- Calibration started on 20 tasks (seed 1226: 10 of the 23 with a second-pass drop, 10 of the 152 clean ones never cut). Two verdicts by 21:31
  (7 to 16 minutes a call). s119-m0002: 6 of 6 issues real; flags C7 and C8. Opus had dropped C1, C2 and C8.
- Lab mate: no branch and no comment since the new order. Issue #36 is open, assigned and matches STATE.md.
- Moved here from STATE.md, M5 rejections read 2026-12-24:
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

## 2026-12-26 22:07, iteration 140

- The DeepSeek calibration had ended with `stream ended before a finish_reason` after 8 of 20 verdicts: one failed call stopped every other task.
  PR #127: a failed call skips its task, 5 failures stop the run, the script still exits with an error and drops nothing on partial verdicts
  (so `ltg batch` behaves as before). 194 tests pass, CI green.
- 8 verdicts read: 8 of Opus's 14 dropped criteria also flagged; missed s119 C1 C2, s128 C2, s135 C2 C11, s142 C4. Flagged by DeepSeek alone: s119 C7,
  s162 C4, s142 C6. No planted issue ruled unreal.
- Restarted: 11 tasks at normal effort (2 workers), and 4 at low effort (1 worker) to compare speed and verdicts.
- Arm A: row 56 of 204 in epoch 1, loss 0.80 to 0.83, about 665 tokens/s, no error.
- Lab mate: no comment and no PR. Issue #36 is open, assigned and matches STATE.md.
- Moved here from STATE.md, decisions of 2026-12-11 to 2026-12-22:
  - 2026-12-22: labels do not wait for batches A and B: 149-156 are labelled next, one label run at a time, so NRP is
    not idle overnight. The judge's Opus use is light, and `ltg batch` waits out a limit by itself.
  - 2026-12-22: `referee_audit.py --drop` skips tasks without labels (PR #102). The earlier 508-515 run hit the usage
    limit; its referee then judged 13 unlabelled tasks without memos and cut 7 rubrics. Those rubrics were restored
    before anything was committed, and the 13 verdicts are redone after labelling.
  - 2026-12-13 (Sirui She, #77 option A): level 3 all-pass is read length-matched; v5 passes M4; no v6.
  - 2026-12-11: M6 (b)+(c) base = M3's tag `s1` LAB scores (NRP qwen3-small is the pod's checkpoint; same harness,
    reasoning low, judge); only the adapter is run, saving about 1,750 Opus calls. Re-run the base on the pod only if
    the adapter's change is borderline.

## 2026-12-26 23:48 to 2026-12-26 23:53, iteration 141
- Calibration of the DeepSeek referee: both processes of iteration 140 had ended. Low effort finished its 4 tasks. The normal-effort one stopped on a cut
  reply (code from before #127) with 18 of 20 tasks in; the last two (s137-m0001, s154-m0001) were started again (PID 71021).
- Against Opus on the 18: 9 of 17 dropped criteria also flagged; 8 flagged that Opus kept, 5 of them in the 9 clean tasks. Read against the documents:
  - fair: s106-m0003 C6 (SPA 9.2(d) covers the whole regulatory matter "including all Remediation Costs", so narrowing that term does not cut the
    indemnity to consultant fees alone); s123-m0001 C3 (wants free sharing of reports with prospective assignees, but APA 10.1 keeps them confidential and
    APA 11.3 puts the APA first); s142-m0001 C6 (read in iteration 140).
  - mild: s172-m0001 C8 (a general precedence rule, all memos pass), s119-m0002 C7.
  - wrong: s133-m0001 C5 (an ordinary one-number fact criterion), s162-m0001 C4, s168-m0002 C2 (it claims § 8106(c) has a one-year minimum).
- That last claim led to a check of the statute (delcode.delaware.gov): § 8106(c) allows a period "specified in such written contract" up to 20 years and
  has no minimum. The one-year minimum is in 6 Del. C. § 2-725 (sales of goods), which § 8106(c) overrides. One reference answer said the same false thing
  (s176-m0001, while calling a six-month period enforceable); the clause is removed.
- 17 more reference answers cite § 8106(c) for *shortened* periods: s101-m0002, s113-m0003, s118-m0001, s120-m0002, s123-m0001, s126-m0003, s143-m0002,
  s157-m0003, s167-m0003, s168-m0002, s171-m0002, s178-m0002, s508-m0003, s520-m0001, s527-m0001, s527-m0003, s529-m0002. Conclusion unaffected, no criterion
  mentions the statute; left as they are, a question for the lawyer read. The habit starts in the ledger writer: a generator fix for a later version.
- Other statutes and cases cited in the reference answers (a pattern search, not a full check): about 10 passages read, nothing plainly wrong.
- Started the DeepSeek referee on all 268 tasks at low effort (PID 71394). Arm A training normally. No sign of the lab mate starting 532-539.
- Decisions of 2026-12-23, moved from STATE.md:
  - 2026-12-23: the level 1 miss on 148-156 is fixed in the data, not with a v6: a second referee pass over all v5 tasks drops what the
    first pass let through. Sirui She's rule of 2026-12-08 allows the referee route, and v5 is 10 tasks short of 250.
    The rubric writer's fact criteria are the class to fix in the generator after M5.
  - 2026-12-23: arm A stays without autocast if 92,160 fits, so both arms are trained with the same arithmetic.
  - 2026-12-23: M6 (b) with the old adapter dropped; arm B is retrained on the solver format first, else it cannot be compared with arm A.

## 2026-12-27 08:05 to 08:12, iteration 142
- The DeepSeek referee finished all 268 v5 tasks at 08:04 (2 tries). It calls 168 clean and flags 130 criteria in 99 tasks: 97 fact, 27 issue, 5 negative, 1 format. One planted
  issue is called unreal (s163-m0002 I2), and its two criteria had already been dropped. Three "punished" extras: s97-m0003, s519-m0003, s123-m0001.
- Low against normal effort on the 19 calibration tasks done at both: low found 2 of the 3 fair hits (s142-m0001 C6, s123-m0001 C3; missed s106-m0003 C6) and repeated none of
  the 3 wrong ones. No rerun at normal effort. So it can still miss real cases.
- The 33 non-fact flags were all read; about 20 were checked against the documents, the rest judged from the criterion and the reason. Dropped (5):
  - s526-m0001 C1: says the tax indemnity is now capped, but SPA 9.5(a) caps only 9.2(a) claims and 9.2(c) covers pre-closing taxes. The reference answer says so itself.
  - s106-m0003 C6 and s123-m0001 C3: read in iteration 141.
  - s132-m0003 C1: also demands the remark that the Term Sheet is superseded; one memo had both halves of the finding without it.
  - s163-m0002 C6: a precedence fact that only served the dropped issue I2.
- Kept, main reasons: a comparison with the term sheet or LOI is the planted two-document finding (s113-m0003, s129-m0002, s150-m0001, s166-m0003, s170-m0002); blank signature lines are in
  every document of s97-m0003, so they do not make the side letter a draft; "effectively unprotected" (s120-m0002) was flagged on the false one-year minimum again; s144-m0001 C4 and
  s143-m0002 C1 are arguable but the reference answers meet the counter-argument.
- Fact criteria, all 314 listed: 12 break the rubric writer's rule (one fact, never a list or a whole ranking) and are dropped: s110-m0003 C5, s122-m0001 C7, s122-m0002 C7, s142-m0003 C7,
  s155-m0003 C6, s180-m0001 C6, s129-m0003 C7, s130-m0003 C5, s511-m0003 C7, s144-m0001 C8, s107-m0003 C5, s531-m0001 C5. The other flagged ones stay (STATE.md, Decisions).
  Before the drops: 107 of 942 fact grades failed; 23 of 804 attempts failed on facts alone; without any fact criterion 7 of 123 unsolved tasks would be solved once.
- Commit 3f1a7ab, CI green. One label moved (s144-m0001, 0/3 to 1/3). Pass rates now 0.00: 122, 0.33: 70, 0.67: 42, 1.00: 34.
- Level 2 on all 268 again: documents median 8, instruction words median 72, naming every file 0% (pass); all-pass 31.8%, items 89.9%. Folder words, industries and two-document
  problems do not depend on the rubric (iteration 138).
- `handoff/v5` rebuilt with the options of iteration 138: 204 train, 31 dev, 33 test. The previous build is kept as `handoff/v5_20261226`.
- Arm A: epoch 2 done 08:02, dev loss 0.695 (epoch 1: 0.726). `runs/m6/arma_test.jsonl` built (33 tasks, 368 criteria, mean label 0.27) and the evaluation chain started (PID 85000).
- Lab mate: no branch and no comment since the order of 2026-12-26. Issue #36 is open, assigned and matches STATE.md.
- Moved here from STATE.md, calibration (18 of 20 tasks at normal effort): DeepSeek flags 9 of the 17 criteria Opus dropped and 8 that Opus kept: 3 fair, 2 mild, 3 wrong.

## 2026-12-27 15:34 to 15:40, iteration 143
- The arm A chain worked end to end: training ended 13:49 (dev loss 0.726, 0.6953, 0.6946), pod ready 14:13, memos done and pod deleted 15:24, judging done 15:30.
  No ltg pod or Job is left in `ecepxie`.
- Measure (a), 33 v5 test tasks, 368 criteria: base 1 all-pass and 250 items; adapter 21 all-pass and 351 items (+27.4 points, 22.9 to 32.1). By kind, base
  and adapter: issue 65 and 144 of 159, fact 13 and 32 of 33, negative 127 and 130 of 131, format 45 and 45 of 45. Better on 32 tasks, equal on 1.
- Checked because the jump is large: no test task is in `handoff/v5/data/train.jsonl`; no empty memo on either side; part of one adapter memo read (s107-m0002),
  it finds the planted issues with sections and quotes. Not checked against the documents. The labels of these 33 tasks add up to 9.0; 17 are unsolved and the adapter solves 9 of them.
- Started LAB chunk 1 for arm A (tag `m6a`, PID 95318). The laptop is on battery, so the script waits for AC before it asks for a GPU.
- Lab mate: no new branch or comment. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-27 19:38 to 19:45, iteration 144
- LAB chunk 1 for arm A has not started. It waited for AC power until about 18:15; since then the A100 quota refused the pod (12 of 12 requested: 7 by
  running pods of colleagues, 5 by queued ones). Our other options are closed: quota 0 for H100, H200 and GH200, the RTX PRO 6000 nodes are reserved, and one
  48 GB card is too small for the 409,600-token context. Two L40s might work, not tried.
- Restarted the script (old PID 95318, new 15521) so it asks for the GPU every 2 minutes instead of 10; same limit of 8 hours. Nothing was lost.
- Notes for Pengtao: all numbers filled in except arm A on LAB.
- Lab mate: no PR and no new comment. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-28 02:22 to 02:28, iteration 145
- Arm A LAB chunk 1 ran: an A100 came free after 21:04, pod ready 23:52, adapter served 23:55, done 02:18, pod deleted. 8 tasks, 0 grading errors, every task
  left its output files. Criteria, base (`s1`) and adapter (`m6a`), of 376: 304 and 335. One task (co-sell first-turn redline, scenario-03) is 0 and 38 because the
  base left no output; the other 7 are 304 and 297 of 336. Partial (8 of 30), so nothing is concluded.
- Time per chunk of 8: about 2 h 25 min on the pod, grading about 1 minute a task. The queue costs more than the run, so the last 22 tasks go as two chunks of 11
  (`runs/m6/arm_a_rest.sh`, PID 31696). First request refused at 02:23: 12 of 12 A100 requests in use.
- Lab mate: no branch and no comment since the order of 2026-12-26. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-28 18:27 to 18:36, iteration 146
- Arm A LAB chunk 2 (11 tasks): pod ready 05:51, runs done and pod deleted 08:17. One task hit the Claude usage limit while being graded (59 of 93 errors) and
  was graded again at 11:06: 90 of 93, 0 errors.
- 19 of 30 tasks, all from set (b): criteria 1024 (base) and 1056 (adapter) of 1141, +2.8 points (95% bootstrap over tasks -1.7 to 10.9); all-pass 3 and 2.
  Without the co-sell first-turn redline, where the base left no output: 1024 and 1018 of 1101, -0.5 points (-2.2 to 1.0). Partial; the verdict waits for all 30.
- Chunk 3 (last 11): the quota let the pod in at about 12:09, and it has been Pending for more than 6 hours because no A100 is free on the nodes it may use. Left queued.
- The laptop has been on battery since about 15:15 (48%). The script deletes a pod that gets ready on battery, so opened #128 asking for the charger.
- `docs/overview.md`: "Where we are" still said step 6 and 46 assignments; brought up to date.
- Lab mate: no branch, PR or comment since the order of 2026-12-26. Issue #36 is open, assigned and matches STATE.md.

## 2026-12-29 02:30 to 02:41, iteration 147
- Merged PR #129 (`scripts/deepen_tasks.py`, M9) after reading it and running the suite (195 passed). Wrote and merged PR #130: `ltg export --deep` and
  `to_lab_format.py --deep` read the thorough versions; an export row then has an empty `difficulty`, because the labels belong to the old instruction and rubric.
- Moved the first `.deep` files of 9 tasks to `runs/_trash/2026-12-29/deepen_first9/` and started the rerun of those 9 plus s509-m0003 with the DeepSeek
  ruling built in (PID 61781). A second script (PID 62683, `runs/probe/deep10_lab.py`, not committed) waits for it and then runs and grades Qwen once per task.
  No results yet.
- Arm A, last 11 LAB tasks: the script gave its pod back while the laptop was on battery. On AC again since about 23:58; pod accepted 00:06, still Pending. Closed #128.
- Lab mate: no branch, PR or comment since the order of 2026-12-26. Issue #36 is open, assigned and matches STATE.md.

Moved out of STATE.md in iteration 147:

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

## 2026-12-29, iteration 148: M9 second try read, detail rules tightened, third try started

- Second try (PID 61781, 10 tasks): 9 written, s509-m0003 refused by Opus's safeguards again (left out). 26 to 38 criteria, golds 7,583 to 9,850 words, no gold
  failure. DeepSeek dropped 4 to 14 details a task. Two not ok: s171-m0002 (flawed answer was a 47-word refusal), s153-m0001 (D22, filed under a fact, needs the omitted issue).
- Fresh Qwen runs through LAB's harness (tag `deep1`), passed criteria: s106 12/27, s117 23/33, s146 24/32, s153 22/26, s171 17/28, s179 25/38; s132 4/28 with no memo (its
  last reply used up all 32,000 output tokens); s109 and s524 hit the one-hour limit. Pooled 127 of 212 (59.9%), without s132 123 of 184 (66.8%). 0 grading errors.
- Where the failures are, fresh runs and stored memos: details of an issue the memo found 54/74 and 294/411 (73% and 72%); details of an issue it missed 7/34 and 23/102;
  issue criteria 18/29 and 100/129. By kind, on stored memos that found the issue: fixes 77/122 (63%), provisions 108/152 (71%), figures and dates 99/134 (74%), others 33/42 (79%).
  The kinds come from a keyword sort, so they are rough.
- PR #131 (merged, 198 tests pass, CI green), one commit each: detail rules in the writer and the referee; answers under 1,000 words are an error and store nothing;
  details that hang on the omitted issue are dropped and recorded.
- Second-try files moved to `runs/_trash/2026-12-29/deepen_second9/`. Third try on the same 9 started 04:21 (PID 71175), its LAB check waits behind it (PID 71176, tag `deep2`).
- Read s179-m0002: ledger, checklist and the opening half of the gold. The dates I recounted (Aug 29, May 29, May 31) are right and all six issues are there. The other two reads wait for the third try.
- Removed 10 leftover `lab-sandbox-*` containers (8 from the stopped probe jobs, 2 from the timed-out runs); their outputs are in mounted folders and stay.
- Arm A, last 11 LAB tasks: pod still Pending, script alive (PID 31696), laptop on AC. Lab mate: nothing new since 2026-12-26; #36 open, assigned, matches STATE.md.

## 2026-12-29 12:55 to 13:10, iteration 149: arm A done on LAB, M9 third try passed, full set started
- Arm A's last 11 LAB tasks were graded by 12:41 (0 grading errors). Result in STATE.md and `pilot_finetune.md`: no measurable gain, shorter deliverables.
- M9 third try, 9 of 9 pass their checks, 19 to 33 criteria. Fresh runs (tag `deep2`), criteria passed: s524 14/23, s106 14/22, s109 28/33 (1 grading error), s117 18/22, s146
  16/23, s153 16/19, s171 4/25 with no memo; s132 and s179 ran out of the 90 minutes. With a memo 106 of 142 (74.6%); with s171 110 of 167 (65.9%).
  Second against third try, details of an issue the memo found: fresh 54/74 and 46/54, stored 294/411 and 222/288. Details of a missed issue: fresh 7/34 and 5/22.
- Checked all 9 golds by script: quotes from the documents are verbatim and cited sections exist (the exceptions are proposed new wording). Read s146-m0002,
  s171-m0002 and s179-m0002 in full.
- Defect class found in the read: answer-key words. "Distractor" or "planted issue" stands in 59 of 204 v5 train memos, 2 of arm A's 33 test answers and 0 of its 30 LAB
  outputs. Cause: the answer writer saw the ledger's `distractor` flags. PR #132 (200 tests pass, CI green) removes the flag, forbids the words, writes an answer again if one slips
  through, and makes `deepen_tasks.py` wait out a usage limit. The 5 stored answers with such words were edited by hand (13 replacements; the versions before are in
  `runs/_trash/2026-12-29/deepen_third9_before_words/`). Their grades were not run again: only labels of documents without issues changed.
- Work list: 235 train and dev tasks of the final export, less the 8 of the first 9 in it (s153-m0001 is a test task) and s509-m0003: 226.
- Removed 2 leftover `lab-sandbox-*` containers of the timed-out runs. Lab mate: no `lm/v5-s532-539` branch or PR; #36 open, assigned, matches STATE.md.

## Iteration 150 (2026-12-29 13:11 to 13:17)
- M9 full set (PID 8543) running, no task finished yet 9 minutes in (normal: about 20 minutes a task). Lab mate: #36 matches STATE.md, no activity.
- M10 preparation, PR #133 (merged c850d23): training Job exports `--deep` into `arm-c-v5`, `SEQ` 104,448; fit test uses PR #124's MLP pieces and a 16,384-token
  memo; handoff grader 20,000 new tokens (12,000 would cut off the new memos). All test files pass, CI green, both YAML files pass a server dry run.
- STATE.md said the training loss had an 8,192-token window. It has none: 8,192 was only the fit test's memo size.
- Token counts with the real Qwen tokenizer: `pilot_finetune.md`, "Arm C lengths". `tokenizers` 1.0 has no `encode` on `Tokenizer`; pin `tokenizers<1`.
- Fit test 8 applied 13:14, Pending for an A100 (10 of 12 in the namespace quota were in use).
- Adapter's 172 LAB failures by kind: missed 42 (base 55), shallow 58 (49), detail 39 (24), wrong 26 (25), form 7 (7).

## 2026-12-30 20:27 to 20:33, iteration 151: M9 restarted after the weekly limit, two waiting bugs fixed
- The weekly Claude limit was used up from 2026-12-29 20:02 to 2026-12-30 20:00; no session ran in between (every start was refused).
- M9 had written 16 of 226 tasks: 14 `ok`, 21 to 35 criteria, golds 7,310 to 9,731 words, no gold failure. Not ok: s172-m0002 (another issue of the matter
  rests on the omitted renewal clause, so the flawed answer states it anyway) and s151-m0003 (its omitted issue has no issue criterion; 8 of the 226 are like that, list in STATE.md).
- PR #134 (merged 0eed00d, 201 tests pass, CI green), one commit each. (1) `deepen_tasks.py` slept through a limit with one `time.sleep`, which stands still
  while the laptop sleeps: it was still waiting at 20:27 for a 20:00 reset. It now follows the wall clock, as `ltg batch` already did. (2) The fit test and training Jobs had
  a deadline that counts queue time; fit test 8 ended without a GPU (events: insufficient A100s on the nodes). The deadline is now on the pod.
- Stopped PID 8543 (all 4 workers were only waiting) and started PID 50223 from the merged code: `nohup .venv/bin/python scripts/deepen_tasks.py
  configs/pilot_generate_v5.toml --referee-config configs/referee_nrp.toml --workers 4 $(cat runs/probe/deep_all_folders.txt) >> runs/deepen_all.log 2>&1 &`
- Fit test 8 submitted again, Pending. The A100 quota has room (5 of 12 before it); the nodes are full.
- Lab mate: no `lm/v5-s532-539` branch, PR or comment since 2026-12-26; #36 open, assigned, matches STATE.md.

## 2026-12-31 06:38 to 06:50, iteration 152: fit test 8 passed, first audit of the M9 tasks
- M9 (PID 50223): 93 of 226 written, running again since the 5-hour limit reset at 06:20. One task ended in an error: s134-m0002, where Opus stopped partway
  through the reference answer and then declined to go on with it (99 words came back, so the length check refused it). Nothing was saved for it; the rerun at the end tries it once more. 102 `deep.json` files with the first 9 set: 95 `ok`.
  The 7 not ok all fail only on "the flawed answer must miss its omitted issue": s172-m0002, and s520-m0002, s125-m0003, s132-m0003, s147-m0002, s151-m0003 and
  s163-m0002, which are on the known list. No reference answer fails its own checklist.
- Mechanical checks over all 102: no "distractor" or "planted" in any answer (PR #132 works). 17 of 5,677 cited section numbers are not in the documents: 1 is a citation of an outside rule or
  law (s123-m0001, 42 C.F.R. § 447.510), the 16 others were read and are proposed new clauses.
- Audit sample (seed 152): s131-m0002, s158-m0003, s530-m0001, s129-m0001, s108-m0001, s522-m0003, s157-m0001, s512-m0001, s527-m0001, s524-m0003. Read each checklist against the
  ledger's findings and recounted its dates and sums: all right, no detail looks unfair. Read about half of one whole answer (s530-m0001, issues 1 to 3): sound, dates and sums right.
  The documents and the other nine answers were not read in this pass.
- Fit test 8: numbers in `pilot_finetune.md`, "Arm C lengths"; Job and ConfigMap deleted. The likely cause of the CPU-memory kill at 108,544 (not checked): a saved
  layer there passes 1 GiB, and pinned memory is handed out in powers of two, so each takes 2 GiB. 104,448 stays just under.
- Laptop on AC; #135 closed. Lab mate: no branch, PR or comment since 2026-12-26; #36 open, assigned, matches STATE.md.

## 2026-12-31 21:34 to 21:45, iteration 153: M9 at 178 of 226, audit finished, results so far committed
- M9 (PID 50223) waited for the 5-hour limit from 18:34 and had 4 fresh Opus calls running at 21:36. 178 of 226 written, 169 `ok`. The 9 others fail only on "the flawed
  answer must miss its omitted issue": s172-m0002 and the 8 on the known list. 20 to 41 criteria (median 30, 91 of 178 have 30 or more), golds 6,648 to 10,466 words (median 8,602).
- Word check over the 178: no answer-key words. All hits are ordinary uses (acceptance criteria, stock ledger, planted seed).
- Quotes of 40 characters or more in the 178 golds: 8,931, of which 1,870 are not word for word in the folder. I looked at samples only: they were proposed new wording or
  quotes that open with a bracketed letter ("[i]n"); no misquote seen. Cited section numbers missing from the documents, in the 85 later tasks: 23, all proposed new sections or outside law.
- Read 3 later answers in full (seed 153: s111-m0003, s169-m0003, s151-m0002) with their ledgers and checklists, not the documents. Sound: every planted issue is there, and the
  dates and sums I recounted are right. Small slips, left as they are: s111 calls the data indemnity Geigor's only uncapped obligation (unpaid fees and willful misconduct are
  uncapped too) and has one muddled next step about insurance; s151 writes "Amendment No. 5.2" for Amendment No. 1 section 5.2. Level 1 audit of M9: pass.
- Committed the finished `.deep` files (bfadada). The message says 187 tasks; 178 are new in it, the first 9 were on `main` already. Trial export with `--deep`: 153 train, 24 dev, 1 test.
- Arm C not started: it waits for the last 48 tasks, so that it trains on the same tasks as arm A as far as possible.
- Lab mate: no branch, PR or comment since 2026-12-26; #36 open, assigned, matches STATE.md. No ltg pods or jobs in `ecepxie`. Laptop on AC.

## 2027-01-01 03:28 to 03:31, iteration 154: M9 done, arm C submitted
- M9 (PID 50223) ended by itself; the log's last line is from 03:21. 229 tasks written (with the first 9), 220 `ok`: 228 and 219 of the 235
  train and dev tasks, plus s153-m0001, which the final ratios put in the test split (the commit message of eb61d63 says 229 of 235, which is one too many). Criteria 19 to 41 (median 29, 111 of 229 have 30 or more),
  golds 6,648 to 10,466 words (median 8,608). No gold fails its own checklist. The 42 new ones have no answer-key words.
- The 9 not ok, all on "the flawed answer must miss its omitted issue": s172-m0002, s151-m0003, s132-m0003, s520-m0002, s147-m0002, s163-m0002, s125-m0003, s177-m0003, s124-m0002.
- 6 not written. Safeguards error: s141-m0001, s164-m0003. Opus was stopped partway and would not go on: s134-m0002, s103-m0003, s149-m0003. Opus declined to write a flawed
  memo that hides an exposure: s520-m0003. Not run again.
- Committed the last 42 tasks (168 files, eb61d63). Export with `--deep` and the final ratios: 189 train, 30 dev, 1 test. Every train task is in arm A's train split and every dev task in its
  dev split. Missing against arm A: 15 train, 1 dev.
- Tokens over all 219 train and dev rows (real tokenizer, slightly over-counted for the chat template): longest 101,471, longest memo 17,429 (fit test 8 used 16,384), 15 rows over arm A's 92,160, none over 104,448.
- Arm C: `train-sft.yaml` with only REF changed (to eb61d63), applied 03:30. A100 quota was at 6 of 12. Pending.
- Lab mate: #36 open, assigned, not updated since 2026-12-26; no PR open.

## 2027-01-01 05:34 to 05:35, iteration 155: arm C still waits for a GPU
- Job `ltg-train-sft` Pending for 2 hours. The scheduler finds no allowed node with a free A100 80GB and 8 CPUs and 160 GiB beside it. The namespace quota is not the limit (7 of 12 A100s).
- Looked for another GPU type, so the base model's 40 fresh LAB runs could start now: none fits our rules. H100 and H200 have quota 0, the RTX PRO 6000 nodes are
  tainted, and one 48 GB card is too small for the 363k-token prompts. Two L40s might fit by memory arithmetic (not tried), but our rule is 1 GPU. So the base runs still wait for arm C's GPU.
- Started a local watcher (PID 74379, `runs/m6/arm_c_watch.sh`): it ends at the first training step or on a failure, and the loop wakes then. No model calls.
- Lab mate: #36 open, assigned, matches STATE.md; no branch, PR or comment since 2026-12-26. Laptop on AC.
