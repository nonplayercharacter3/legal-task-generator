STATUS: RUNNING

# Autopilot state

Plain-words picture of where the project is. The autopilot reads this first and rewrites it last, every iteration.
Keep it under about 150 lines; history goes to LOG.md.

Last updated: 2026-12-10 16:20, autopilot iteration 68.

## Goal
A one-command batch tool (`ltg batch`) that builds a dataset of LAB-like contract-review tasks, with the tasks shown
to be sound, LAB-like and useful for training (EVALUATION.md), at least 250 of them, handed to the lab's post-training
agent. Full definition of done: PROMPT.md.

## Where things are (2026-12-03)
- Pool: v1 87 tasks (too easy, too small), v2 33 ours + 20 lab mate's (unlabelled), v3 about 79 (seeds 62-87).
- v3 and v4 failed M4 (see below); v5 is hardening cycle 3 (the last before `needs-sirui`). Round seed 97: 2 of 3
  accepted, format criteria carry no addressee; batch 98-105 runs now.
- LAB baseline done (M3). `ltg batch` has a referee step (`--referee-config`, PR #64).
- Handoff code exists (`scripts/build_handoff.py`, `scripts/handoff_evaluate.py`). M6 plan in `docs/autopilot/pilot_finetune.md`.
- kubectl works again since 2026-11-27; no ltg pods or jobs in `ecepxie`.

## Milestones
- [x] M0 Bootstrap: docs in `docs/autopilot/`, loop script PR #37, label `needs-sirui`, lab-mate issue #36 (old #20 closed)
- [x] M1 `ltg batch` command: PR #39 (tests in `tests/test_batch.py`, README section); lab mate told on #36
- [x] M2 At least 20 v2 tasks, labelled: 30 accepted (s45-s60), 24 labelled by 2026-11-18
- [x] M3 LAB baseline frozen and scored; v2 tasks through LAB's tool: 264fbd2 (`docs/research/lab_harness.md`)
- [ ] M4 Generator passes EVALUATION.md levels 1-3. v2: level 2 miss (folder words). Cycle 1 v3 (PR #50): level 1 miss (5 of 8 clean), level 3 items 0.4 points out. Cycle 2 v4 (PR #63-#65): level 3 items 8.4 points out (addressee criteria). Cycle 3 v5 (PR #68): seed 97 2 of 3, batch 98-105 running
- [ ] M5 250 tasks on the passing version, test split at least 30
- [ ] M6 Usefulness pilot fine-tune: plan (`docs/autopilot/pilot_finetune.md`, Qwen 27B QLoRA since 2026-12-07); fit test Job queued (PR #69), then arm B (v1 control), after the batch
- [ ] M7 Handoff package and notes for Pengtao
- [ ] M8 Docs current, STATUS: DONE

## Running jobs
- v5 batch seeds 106-108 (to reach 20+ v5 tasks for level 3; labels and referee, commits each seed): PID 34043, log
  `runs/batch_v5_s106-108.log`, started 2026-12-08 20:40. Seed 106 done (2 of 3, labelled, referee); seed 107 2 of 3
  (ced103e), labelling at 16:10 on 2026-12-10; seed 108 still to run. Stalled 2026-12-09 07:00 to 2026-12-10 12:16:
  weekly Claude limit (reset 2026-12-09 20:00), then the laptop slept (#71). Expect the end around 21:00-22:00 on 2026-12-10.
- Batch 98-105 ended 2026-12-08 20:38 (exit 0): 16 accepted in 8 folders; with s97, 18 v5 tasks (labels 0.00: 9).
- M6 fit test, Job `ltg-fit-test` in `ecepxie`: the 2026-12-08 run expired unscheduled and its TTL removed it (no
  result kept). Re-applied 16:15 on 2026-12-10 (Pending at once). Deadline 6 h from 16:15. Read with
  `kubectl logs -n ecepxie job/ltg-fit-test | grep -E "loaded|seq|RESULT"` (result only in the log, TTL 1 day).
  Delete the Job and ConfigMap once read; if it expires again, re-apply at night.
- PR #74 merged (2026-12-08 17:10): the rubric writer
  stage drops negative criteria naming a distractor instead of rejecting the matter, from the next batch on.

## v5 round, seed 97 (2026-12-07)
- 2 of 3 accepted (s97-m0002 test, s97-m0003 train), both labelled 0.00 by Qwen; 0 model errors. Rubrics 11 and 12
  criteria, 4 negatives each; format criteria ask for the memo structure, no addressee (v5 works as meant).
- Referee: always-failed criteria 2 genuine misses, 1 too strict (dropped, s97-m0003, 2994da7).
- s97-m0001 rejected at rubric_trace: negative C10 names distractors (the de-icing agreement, the cart lease have a
  change-of-control trigger). Correct by the rule since 2026-10-18; first of about 120 rejections. With 3-4
  negatives per rubric it may grow: if it recurs, drop that criterion in code instead of rejecting the matter.

## v5 batch rejections read (2026-12-08)
- s98-m0002 ledger_schema (contradiction inside its own document, all issues in one document; correct, known class).
- s98-m0003 consistency, FALSE: the SPA states the whole two-sentence precedence fact on one line; the extractor kept
  the first sentence and the ledger paraphrases, so the verbatim rule missed it. Fixed by PR #70 (merged 75d3a54):
  the matcher sees the whole paragraph of a value in its own document.
- s100-m0003: error (laptop asleep mid-call), retried by the batch.
- Seeds 99-101: no rejections (9 of 9 accepted). s102-m0001 rubric_trace: negative C11 names distractor D7, the
  second in v5 after s97-m0001; fixed by PR #74 (drop the criterion, keep the matter). s104-m0003 issue_check: the
  drafter scoped the SOW's Delivery definition "for purposes of this SOW", defusing I5 (correct, known class).
  s105-m0003 consistency: drafter added "billing" to the TSA carve-out (correct, qualifier class, now 7). s102-m0003 consistency: drafter
  left out the merger trigger of the change-of-control fact (correct). s103-m0001 consistency: drafter added "general
  maritime law" to New York governing law (correct, known qualifier class, now 6). s103-m0002 issue_check: two-document
  issue I3 findable from the amendment alone (correct, known class).

## M4 v5 so far (2026-12-08)
- Level 2 (18 tasks, `runs/stats_v5_s97-105`): PASS. Docs median 8.5, words median 43,027, instruction median 74.5,
  0% name every file, two-document issues 54 of 89 (61%), 15 industries; checklist median 11 (soft miss).
  Labeller grades: all-pass 15 of 54 attempts, items 88.7% (issue 78.7%, fact 96.3%, negative 96.2%, format 97.0%).

## M4 v4 result (2026-12-07): FAIL, cycle 3 (v5) next
- Level 3 (LAB harness, 20 v4 tasks, 0 grading errors, 243 judge calls): all-pass 3 of 20 (15%) vs LAB 3 of 30 (10%)
  pass; items 189 of 243 (77.8%) vs 86.1%: 8.4 points, MISS (bootstrap -19.1 to +2.9; per-task means 78.2% vs 81.8%);
  solved once 11 of 22 (pass). 2 v4 tasks wrote no memo (Qwen stopped calling tools; LAB 3 of 30); without them on
  both sides 83.0% vs 91.2%, still out.
- Cause: format criteria pass 24 of 35 in written memos; all 11 fails are "addressed to the supervising partner"
  (Qwen in LAB's harness addresses the client; v3 had 6 of the same). Our labeller passes format 99%. With those
  11 passing, items 200 of 243 (82.3%), inside the bar. By kind (written memos): issue 75.9%, fact 91.7%, negative 95.8%.
- Level 1 strong check (Opus solves once, 4 unsolved v4 tasks): passes s90-m0001 and s92-m0002; fails s88-m0003
  on C6 (background fact, Qwen 1 of 3) and s89-m0003 on C5 (an issue Qwen found). Qwen's always-failed items (s88 C3,
  s89 C1) Opus passed: nothing to send to the referee.
- Level 1: post-drop referee audit 3 of 4 clean (`runs/audit_v4_s88-96`); s91-m0001 C6, C7 are background-fact
  criteria (recite a term, a closing date). Batch referee before drops 17 of 19.
- Level 2: pass except checklist median 12 (soft).
- Cycle 3 = v5 (the last before a `needs-sirui` issue): the rubric writer's format criterion asks for the memo
  structure the instruction gives, never a named addressee. Then round of 3, batch of 8, evaluate.

- Rejections read so far (2026-12-05): s90-m0002 issue_check (two-document issue findable from the side letter plus
  knowing the client; correct, known class), s90-m0003 and s94-m0003 consistency (drafter added a qualifier: a
  Quality Agreement proviso in the precedence order, a fallback court; correct, known class, now 5 in about 90
  matters: fix only if it passes about 10%), s92-m0003 issue_check (FALSE: detect term "does not apply to" vs the
  document's "do not apply to"; fixed by PR #67 (merged), stems in has_term; seeds 95-96 still run the old code). s95 had none; s96-m0003 issue_check (two-document issue I4 findable from the Disclosure Schedule alone; correct, known class).

## M3 result (LAB harness, same model and judge, tag s1, 0 grading errors)
- LAB 30: all-pass 3 (10%), criteria 1,660 of 1,927 (86.1%), median 60.5 criteria, 1,747 judge calls (last pass).
- Ours v2 20: all-pass 3 (15%), criteria 167 of 202 (82.7%), median 10 criteria, 202 judge calls.
- Level 3 passes on v2 (within 15 and 5 points; 18 of 33 labelled v2 tasks solved at least once). Bootstrap 95%:
  all-pass -13 to +25 points, items -11.8 to +6.4.

## Next
1. When PID 34043 ends: read seeds 106-108 rejections, then level 1 (post-drop referee audit of at least
   10 v5 tasks, strong check on 4 unsolved; see Decisions 2026-12-08), level 2 again with 106-108, level 3 (20+ v5 tasks through LAB's harness, dev and test first).
   One heavy Opus job at a time: level 3 and the strong check after the batch.
2. If v5 fails M4, see Decisions 2026-12-08 (v6 rule): one more cycle only for a level 1 miss on background-fact or
   one-route items with level 3 passing; otherwise a `needs-sirui` issue with the numbers. Keep working on M6 and M7.
3. Lab mate labels his seeds 500-507 (issue #36, no reply since 2026-11-23, pinged 2026-12-05).

## Needs Sirui
- #71 (2026-12-08): laptop slept 12 hours overnight with the lid closed on battery; `SleepDisabled` is 0 again.
  Asked: lid open and charger in, or `sudo pmset -a disablesleep 1`. Close after a night without sleep.
- Laptop ran its battery to 1% and hibernated 07:49-10:48 on 2026-12-03: keep it on AC while batches run.
- #56 closed 2026-12-03: batches now resume by themselves after the laptop sleeps (PR #60); lid open still saves hours.
- #53 closed 2026-11-29 (labels ran at normal speed). The laptop still needs its lid open while a batch runs.
- When all jobs are done for good: remind Sirui She to undo `sudo pmset -a disablesleep 0` (#44, closed 2026-11-21).
- Someone with legal training to read 10 tasks (EVALUATION.md level 1, human check). Not blocking batches.

## Decisions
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
  PR #46, fixed the tool in PR #47, told him on #36. Current order (2026-11-21): label his seeds 500-507.
  When he is done, post his next order in the same iteration (PROMPT.md "Never leave him idle").
