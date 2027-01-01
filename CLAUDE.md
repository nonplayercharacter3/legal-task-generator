# CLAUDE.md

Context for any Claude Code session working in this repo (for people, `docs/stage_and_plan.md` says the same in plain
English). A person should read `docs/overview.md` first, the high-level picture. Then read this file, then README.md,
then "Working with other people and sessions" below before you change anything.

## Now (updated 2027-01-01)

**Autopilot (2026-11-17).** An unattended loop (`scripts/autopilot.sh`, prompt and state in `docs/autopilot/`) now
plans and runs the work; `docs/autopilot/STATE.md` is the current picture and supersedes `inbox.md`. `ltg batch`
(PR #39) runs a whole batch in one command; `ltg label` keeps a run's larger step budget (PR #38, v2 uses 40).
**2026-12-26: generation stopped (Sirui She).** No new batches or rounds until she says so; the work is data quality on the 268 v5 tasks (second referee pass, audit, export, arm A, a referee from another model family, the lawyer read; order in STATE.md).
Same day: the second referee pass dropped 29 unfair criteria in 23 tasks and the fresh audit passed (10 of 10), so M5 is done: 268 labelled v5 tasks, export 204 train, 31 dev, 33 test. Arm A ran out of GPU memory once, was started again with PR #124 and has been training since 21:20.
**2026-12-27:** DeepSeek (another model family, on NRP) read all 268 tasks; its flags were read by hand and 17 more criteria dropped (LOG.md, iteration 142).
Arm A finished training; on our 33 test tasks all-pass went from 1 (base) to 21 (adapter), items 67.9% to 95.4% (`docs/autopilot/pilot_finetune.md`). LAB with arm A is next, so whether the gain carries over is still open.
**2026-12-28:** arm A did not move LAB (19 of 30 scored); the trained model writes shorter LAB deliverables and misses more, and a habits prompt did not help the base model. Next: thorough gold answers and larger checklists on the existing tasks, then arm C (PROMPT.md M9 to M11; EVALUATION.md, "What the first pilot showed").
**2026-12-29:** arm A is scored on all 30 LAB tasks: no measurable gain (91.2% to 90.5% of items where both left a file, shorter deliverables on 24 of 27; `pilot_finetune.md`).
M9's first 9 tasks passed the read; the other 226 train and dev tasks are being rewritten. Reference answers no longer use answer-key words (PR #132). Next: arm C (M10).
**2027-01-01:** M9 is done: 219 of the 235 train and dev tasks have a thorough answer and a larger checklist that pass every check (189 train, 30 dev). Arm C (M10) is submitted and waits for a GPU.
**2026-12-03:** v3 (longer folders) missed M4 narrowly; generator v4 (`configs/pilot_generate_v4.toml`, more negative criteria) runs with `ltg batch --referee-config`, a referee that drops unfair criteria after labels (PR #63, #64). **2026-12-13:** Sirui She chose option A on #77 (all-pass read length-matched, `scripts/length_matched_allpass.py`, PR #87: LAB 39.7% vs ours 35%), so v5 passes M4; M5 (v5 batches toward 250, seeds 109 up, lab mate 508 up) started 2026-12-14. **2026-12-24:** v5 has 250 accepted tasks on `main`; still open are the last labels, a second referee pass and a fresh audit (STATE.md). **2026-12-10:** v5 (no named addressee in format criteria) passes level 2 and LAB item pass (86.0% vs 86.1%) but misses the all-pass bar (35% vs 10%), which is checklist length (LAB cut to our sizes: 38.9%); issue #77 asks Sirui She how to read the bar. v2 batch seeds 46 to 53 (2026-11-17): 13 of 24 accepted, labels running; 8 rejections were two-document issues findable from one document, 2 were matcher noise, both fixed in PR #40 from seed 54. The lab mate's v2 seeds 500 to 507 are issue #36.

**Goal.** Generate long-horizon contract-review tasks (instruction, matter folder, all-pass rubric) that the lab can
train open models on. The tasks must be sound by construction. The generator is model-neutral: every sound task is
kept and labelled with how hard it is; whoever trains picks the band that fits their model.

**Difficulty is a label, not a filter (Sirui She's decision, 2026-11-04).** `solver_check` no longer rejects a task
solved 3 of 3 or 0 of 3; only the probe without documents (a leak) rejects. Each role in `gates.solver_models`
(default `["solver"]`) makes `solver_attempts` attempts and its pass rate is stored per model under `difficulty` in
`gates.json` and `task.json`; a task no model ever passes is kept with `unsolved: true` for a person to check.
`ltg export --model <id> --min-pass --max-pass` selects a band (`--include-unsolved` to keep flagged tasks) and the
report shows the pass-rate spread per model. `scripts/relabel_past_runs.py` recovered 6 tasks that earlier rounds
rejected for a pass rate of 1.0 (s2-m0002, s3-m0002, s4-m0002 Sonnet; s6-m0001, s9-m0001, s9-m0003 Haiku), their
folders restored on the laptop from the commit before the slim; s9-m0003 is also an accepted Qwen task from the same
spec; since `fix/unique-task-ids` the export keys tasks `<run folder>/<matter id>` and keeps both, and `ltg run`
refuses a `--seed` another run folder has used (`--allow-seed-reuse` overrides). Tasks with a label: 16 on the laptop.

**Stage.** Phase 1 is done: its exit standard (see "Pilot standard") was met in cloud round 5 on 2026-10-18. On
2026-11-02 two laptop sessions ran pilot rounds in parallel, both with Opus generating on Sirui She's Max plan
(active since 2026-11-02):

- **Haiku solving**, rounds 6, 8 and 9, branch `pilot/round6-haiku`: 1 of 9 accepted. Every false rejection has a fix;
  in round 9 all three matters passed every quality gate, so what blocks the standard against Haiku is difficulty
  (Haiku passed 3 of 3 attempts on 3 of 9 matters).
- **Qwen solving** (NRP `qwen3-small`), rounds 7 to 11, branch `plan/phase2-unattended` (PR #3): accepted 0, 0, 2,
  0, 0. Round 9 meets the standard's numbers (2 of 3, no errors), pending Sirui She's read of the two tasks.
- Also done that day on `plan/phase2-unattended`: judge leniency measured (keep `judge_hints = true`) and Qwen served
  with vLLM on Nautilus.

**Both branches were merged into `main` on 2026-11-03.** They had fixed some defect classes independently; the merge
keeps one copy of each rule (see "Done steps"). All November rounds ran the LAB screen (every task under the cutoff),
so the "skipped" warning in the October cloud pilot reports no longer applies.

**Seeds 8 and 9 were used by both streams.** `runs/pilot8_haiku` and `runs/pilot8_nrp` (likewise `pilot9_*`) hold the
same six matter specs, drafted twice by different prompt versions, not separate rounds. Use seed 12 or higher next,
and give each round one seed across all solvers.

Totals for 2026-11-02 (8 rounds, 24 candidates): 3 accepted (s6-m0002 Haiku 0.33; s9-m0002 and s9-m0003 Qwen 0.33),
1,270 calls, ~16.7M input tokens, 0 model errors except 3 matters lost to NRP 403s (rounds 10 and 11). Accepted tasks
so far, all phases: 9 (4 from the October cloud pilot, 5 from November).

**Round 12 (2026-11-04, seed 12, Opus generating, Qwen 27B solving on the vLLM pod, PR #10):** 1 of 3 accepted
(s12-m0003, data center cooling distribution agreement, 5 documents, 5 issues, pass rate 0.33, to be read by Sirui She);
154 calls, ~1.49M input and ~245k output tokens, 0 model errors, 36 minutes. First real run of c0a90fa, 5c66350 and
c3f891c. Two defect classes, fixed on `fix/round12` (one commit each):
- Issue criteria bundled one particular harm and one particular remedy with the finding, and the judge enforced them
  (s12-m0001, false rejection at `solver_check` 0 of 3; 5c66350 did not prevent it). Now an issue criterion may require
  only the finding, where it is, that it matters and that a fix is recommended; a harm or remedy clause whose words
  the issue's `expected_finding` does not carry is sent back to the rubric writer once with the flagged clauses, and
  `rubric_trace` rejects only if the corrected rubric still has one (`gates.check_bundling`: `"repair"`, `"warn"`
  records only and is the default since round 13, `"off"`; the repair is in `gates.json` and counted in `report.md`). It is a repair, not a
  gate, because on past rubrics the word-overlap rule flagged 34 of 157 issue criteria in 19 of 31 real matters,
  6 of the 9 accepted ones among them, with some synonym false flags. The judge passes any sound route.
- An issue planted as history the client already ratified (s12-m0002, I3: a missed dispute window followed by a
  restated note the client signed, nothing in the folder objecting; `issue_check` rejected it, correctly). Now the
  ledger writer keeps every issue actionable and puts the client's position in the folder, the issue verifier asks
  whether it is still actionable, and `issue_check` stores the verifier's `reason` in `gates.json`.

**Round 13 (2026-11-05, seed 13, Opus generating, Qwen on NRP, PR #13):** 0 of 3 accepted, all three rejections false,
no solver call ran; 55 calls, ~1.11M input and ~211k output tokens, 0 model errors, 22 minutes. NRP is back since
2026-11-05, with a fresh key exported in `~/.zshenv`. Three defect classes, fixed on `fix/round13` (one commit each):
- The bundling check flagged allowed wording ("locates the issue in ... Section 3, explains why this matters to the
  client"; s13-m0002, s13-m0003): those words are now known vocabulary, and `gates.check_bundling` defaults to `"warn"`
  (records, never rejects). Past real rubrics: 34 to 33 flagged of 157 issue criteria; round 13's: 2 to 0.
- A double-negative negative criterion made the judge fail a correct gold (s13-m0001 C8): the rubric writer now states
  one wrong claim plainly, and the judge passes a memo that quotes, rejects or warns against it.
- `rubric_tests` kept no judge reasons: `gates.json` now stores them for every gold failure and flawed wrong pass.

**Round 14 (2026-11-05, seed 14, Opus generating, Qwen on NRP, PR #15):** 1 of 3 accepted (s14-m0003, SPA, elevator
maintenance, 5 documents, 4 issues, qwen3-small 0.33, to be read by Sirui She); 101 calls, ~1.23M input and ~220k
output tokens, 0 model errors, 27 minutes; 0 bundling flags in warn mode. Both rejections false, at `consistency`;
fixed on `fix/round14` (one commit each):
- A side letter deliberately reset a fact its issue's description names (s14-m0001, F5 120,000 to 100,000 lbs) but
  `contradicts` omitted: a mismatch now counts as planted when an issue in that document states the value found, or
  every number it adds; the ledger writer lists every fact an issue's document changes.
- A term sheet cited the same cap carve-outs by its own section numbers (s14-m0002): the matcher now sees which
  instrument each value comes from and judges substance, not numbering (real Opus matcher: same, 3 of 3).

**Round 15 (2026-11-05, seed 15, Opus generating, Qwen on NRP, results committed straight to `main`):** 2 of 3
accepted, the pilot standard's numbers, pending Sirui She's read: s15-m0001 (SPA, regional airline catering,
4 documents, 4 issues, qwen3-small 0.67) and s15-m0002 (distribution agreement, commercial bakery, 4 documents,
4 issues, 0.33); 169 calls, ~1.77M input and ~293k output tokens, 0 model errors, 28 minutes; 1 bundling flag
in warn mode (s15-m0002 C4). The one rejection is false, at `rubric_tests` (s15-m0003, APA, boutique hotels):
the flawed answer, which states plainly that the ground lessor is not a seller and that the APA does not override
the IP Assignment's Delaware clause, failed negative criteria C8 and C9. Re-judged twice: once all pass, once C8
`pass: false` with the reason "the response does not make this claim ... it passes". First round whose results went
straight to `main` (716908d). Two defect classes, fixed on `fix/round15` (one commit each; rounds 17 to 19 repeated
the first in 4 of 7 rejections):
- The judge sometimes set `pass` on a negative criterion to whether the claim is discussed, against its own reason.
  Now the judge answers only `claim_made` for a negative criterion and code sets `pass = not claim_made` (a reply
  without `claim_made` fails, with a note in the reason), in `rubric_tests` and `solver_check` alike.
- `rubric_tests` stored no judge reasons for a flawed answer's wrong fails; `gates.json` now keeps the reason for
  every disagreement (gold fails, flawed wrong passes and wrong fails).

**Rounds 16 to 27 (overnight batches, Opus generating, Qwen on NRP, results straight to `main`).** Rounds 16 to 19
(2026-11-05, bcc1302): 5 of 12 accepted, 4 false rejections, all the negative-criterion judge class. Rounds 20 to 27
(2026-11-06 to 07, seeds 20 to 27, main 81173a2 with that class fixed, 9224fd2 to de11391): **23 of 24 accepted**,
0 false rejections; the one rejection is correct (s22-m0001, `rubric_tests`: a fact criterion that only the omitted
issue uses, as s16-m0001). Labels (qwen3-small): 0.00: 13 (`unsolved`), 0.33: 6, 1.00: 4. In 11 of the 13 unsolved
tasks a positive criterion failed in all three attempts (an issue criterion in 8, a fact criterion in 5, 3 of those
a whole order of precedence the memos cite only in part), so a person should read a few before they count as hard.
1,740 calls, 0 model errors; Opus ~8.42M input and ~1.59M output tokens (~366k and ~69k per kept task), Qwen ~9.69M
and ~1.28M; 5 h 42 min wall time, about 4 kept tasks per hour, including one 30-minute pause after seed 27's first try
errored on all three matters (the error text was not kept); 3 bundling flags in warn mode. Full export over every real
run: 46 tasks (train 38, dev 5, test 3); without `--include-unsolved`, 33.

**Unsolved review and fixes (2026-11-08).** `docs/research/unsolved_review_2026-11.md` (an Opus referee, 16 calls):
of the 13 unsolved tasks of rounds 20 to 27, 8 are hard and 5 failed only on a too-strict criterion; none is broken.
`scripts/drop_criteria.py` dropped the 7 too-strict criteria with no model calls (329de68). Rounds 20 to 27 now label
0.00: 8, 0.33: 7, 0.67: 2, 1.00: 6. Two of the 7 were issue criteria (s22-m0003 C2, s24-m0001 C1), so each of those
tasks now has one issue ungraded. Full export: 46 tasks, 38 without unsolved. Defect classes, fixed on
`fix/rounds16-27` (PR #19, one commit each):
- Fact criteria that only one issue's finding states, or two facts in one: the rubric writer picks one fact any
  correct memo states; `rubric_trace` records `single_issue_facts` (warn only, 91 of 195 saved fact criteria).
- Too-strict criteria (T25): no whole ranking for one pair (`ranking_facts`, warn only), no background fact, one
  finding per issue criterion and nothing the ledger hedges, the conclusion and never a route.
- One industry 3 times in a night: the sampler puts industries used by sibling run folders last (`industries_before.json`).
- A resume overwrote the failed try's report and calls: it now copies them to `tries/<n>/` first.
- Instruction writer listed every ledger party as involved: it now sees only the client and the counterparty.

Code check (2026-11-04, `feat/difficulty-labels`): `configs/fake_demo.toml` rejects consistency 3, issue_check 1,
leak_check 2, rubric_trace 1, rubric_tests 1; `solver_check` rejects only leaks now, so 0 in the demo (it has no leak
fault), and 12 of 20 are accepted with labels (pass rates 0.33: 5, 0.67: 5, 1.00: 2).

**Plan.** Each step says what done looks like.
1. **Sirui She reads round 9 and s12-m0003:** `runs/pilot9_nrp/accepted/s9-m0002` (glass supply), `s9-m0003` (dental
   MSA renewal) and `runs/pilot12_vllm/accepted/s12-m0003` (data center cooling distribution agreement), against the
   checklist in "How to verify changes". Done: each holds up, or its defect is written down as a class to fix.
2. **Overnight batches on `main` toward a v1 dataset of about 250 tasks.** **Paused 2026-11-11 (Sirui She):** no new batches after seeds 37 to 44 until the LAB comparison (T45, T46) is in; the generator gets the v2 changes first (T47, T48). `configs/pilot_nrp_solver.toml` (the vLLM
   pod, `configs/vllm_nautilus_solver.toml`, is the fallback). Sirui She's seeds run from 28 up (`runs/pilot<seed>_nrp`),
   the lab mate's from 500 (`runs/lm_s<seed>_nrp`, see "Lab mate"). Each batch's results go to `main`, every rejection
   is read and each false rejection fixed as a defect class. Done: the full export holds about 250 sound tasks.
3. **LAB "before" score for Qwen.** LAB's tool runs Qwen unchanged; grading needs our own SDK judge, and the laptop
   needs podman and pandoc (Sirui She decides whether to install them). Done: a scored LAB sample for Qwen, with its
   size and the judge's call count recorded.
4. **Training handoff package for the lab's post-training agent** (`aibuildai-inc/aibuildai-llm-posttrain-agent`: task
   statement, training data, grader). Not started. Done: a task folder the agent accepts, built from the v1 export.

Done steps, for reference:
- **Merge of `pilot/round6-haiku` and `plan/phase2-unattended` (2026-11-03).** Overlaps resolved by keeping one copy
  of each rule: `consistency` keeps both trimmed-extraction rules (e144c20: the extraction is part of the ledger value
  and the document states the whole value; 3e4f5f7: a 4+ word ledger value stated verbatim in its own document);
  the ledger writer keeps c0a90fa's cross-reference rule with 238bbc2's remedy (cite the damaging subsection or say
  "notwithstanding"), and 6593250's deal-event rule plus c3f891c's "name that document"; the rubric writer keeps
  exactly one issue criterion per issue (e134b3f) with 5c66350's "require the conclusion, not one route" and
  "a fact criterion is passable by a response that misses every issue". Committed run output was slimmed (see
  "Working with other people and sessions"); the full output stays on the laptop under `runs/`.
- **Rounds 6, 8, 9 with Haiku (2026-11-02).** `configs/claude_pilot_opus.toml`, `runs/pilot{6,8,9}_haiku`, branch
  `pilot/round6-haiku`. 568 calls, ~8.7M input and ~1.8M output tokens, 0 errors, about 45 minutes per round.
  Accepted: s6-m0002 (distribution agreement, 5 documents, 5 issues, pass rate 0.33). Rejections and causes:
  - Too easy, correct (Haiku truly found every issue): s6-m0001, s9-m0001, s9-m0003.
  - s6-m0003 `rubric_tests`, correct: the fix for I1 was filed as a fact criterion. Fixed (69294e2, rubric writer).
  - s8-m0003 `consistency`, **false**: the extractor dropped "exclusively" from a forum clause. Fixed (3e4f5f7: a
    value of 4+ words found verbatim in its own document passes).
  - s8-m0002 `issue_check`, correct: "subject to the limitations set forth in Section 8.7" also pulled in 8.7(c),
    which exempted the very claims the issue said were capped. Fixed (238bbc2, ledger writer).
  - s8-m0001 `solver_check` 0 of 3, **false**: all memos found the issue but C3 also demanded citing a precedence
    clause the conclusion does not need. Fixed (5c66350, rubric writer: require the conclusion, not one route).
  - s9-m0002 `solver_check` 0 of 3, correct: issue I1 rested on a planned sale stated only in the ledger summary.
    Fixed (c3f891c, ledger writer). 5c66350 and c3f891c have not run on a real model yet.
- **Make qwen3-small write its memo: done 2026-10-27.** Every memo call had failed on 2026-10-24 (32k `max_tokens`
  or 600 s timeouts) because NRP runs the model at `reasoning_effort = "xhigh"` and it thinks for ~30k tokens
  (`docs/research/qwen_memo_length.md`). Fix: `extra_body` on a backend or role adds fields to each OpenAI-compatible
  request; `configs/pilot_nrp_solver.toml` sets `reasoning_effort = "low"` for the solver. `solve()` also unwraps
  `{"action": {...}}` replies. Rerun (`scripts/solve_only.py`, `runs/qwen_solver_smoke_low/`, not committed): 12 of
  12 memos written (2,600 to 6,900 words), 190 calls, 0 failed, 2 to 6 minutes per attempt, 20 wrapped actions
  handled. Proxy issue recall (NRP `qwen3` against the ledger, not our judge) 47 of 51; all 3 attempts on s5-m0001
  missed I2 (free assignment in the supply agreement).
- **Rounds 7 to 11 with Qwen (2026-11-02).** `configs/pilot_nrp_solver.toml`, `runs/pilot7_nrp` to
  `runs/pilot11_nrp`, branch `plan/phase2-unattended`. Accepted 0, 0, 2, 0, 0 of 3. Round 9 accepted s9-m0002 (glass
  supply, dev, 0.33) and s9-m0003 (dental MSA renewal, train, 0.33), 0 model errors; read in full by Claude, one weak
  criterion each (fixed upstream), still to be read by Sirui She. Defect classes fixed, one commit each: extractor
  trimming a value its own document states (e144c20); a contradiction not marked in `contradicts` but quoted in the
  issue (48206e3); a fix filed as a fact criterion (e134b3f; e2951d9, which allowed several issue criteria per issue,
  bloated rubrics to 15 to 17 criteria and caused round 8's 0 of 3); an issue resting on a deal event stated only in
  the ledger summary (6593250); a mutual clause called one-sided (261f669); a bare 403 from NRP not retried
  (4703747); issues cured by their own cross-references (c0a90fa, not yet run). Correct rejections: Qwen missed a
  detail in each of 3 attempts (s7-m0002, s10-m0002: never turned a renewal window into dates).
- **Judge leniency: done 2026-11-02, keep `judge_hints = true`.** `scripts/judge_leniency.py`, `runs/judge_leniency*`:
  11 matters, 67 responses, 1,352 criterion grades per condition. Hints on vs off: 0 settled flips (5 and 7 grades
  of noise), pass rates 0.923 vs 0.921; gold passed 99.5% and 100% of criteria; a flawed answer got credit for its
  omitted issue 2 and 1 times in 26. A ledger-aware referee (also Opus, so not lawyer calibration) regraded all 102
  Qwen issue grades: no judge pass it would fail, 3 judge fails it would pass, all on criteria bundling several asks.
- **GPUs on Nautilus: serving works (2026-11-02).** `deploy/nautilus/vllm-qwen.yaml` (on `plan/phase2-unattended`,
  merged there from PR #2) serves Qwen3.8-27B-FP8 (the same model as `qwen3-small`) with vLLM 0.30.0 on one A100
  80GB; weights cached on PVC `ltg-hf-cache` (100Gi, kept). Start with `kubectl apply`, then
  `kubectl port-forward pod/ltg-vllm-qwen 8000:8000` and use `configs/vllm_nautilus_solver.toml`. Queued ~20 minutes
  for an A100, ready ~7 minutes later, KV cache 623k tokens, honours `reasoning_effort = "low"`.
  `scripts/solve_only.py` against it (`runs/qwen_solver_smoke_vllm`): 12 of 12 memos, 0 failed calls, median 8.9
  minutes per attempt (NRP 2.5), all-pass 3 of 12 as on NRP. Delete the pod when done (it also stops itself after
  6 hours).

Loose ends: branch `claude/affectionate-perlman-e65dbe` (local only, worktree under `.claude/worktrees/`, 2 commits
from 2026-10-18) adds an EDGAR fetcher and is not merged; recommended parking it, Sirui She has not decided.
Work only in `~/Projects/legal-task-generator` (the old Desktop clone was removed on 2026-11-03).

## Working with other people and sessions

**Planning and coding are split (Sirui She's rule, 2026-11-03).** Sirui She plans with Claude in the Claude app; the
Claude Code terminal on the laptop does the coding. The app session assigns work through `inbox.md` at the repo root
(gitignored, one copy, attachments under `.inbox/`). In the terminal, `/ltg-inbox` (`.claude/skills/ltg-inbox/`) works
the next task: read `inbox.md` first, take the top open task, follow its steps, write the result under the task, and
set its status. **Never use the user-level `/inbox` skill in this repo**; it belongs to another project. Do not start work that is not in the
inbox or asked for by Sirui She directly.

**Keep the work tree clean.** The main checkout (`~/Projects/legal-task-generator`) stays on `main`, with nothing
uncommitted and nothing untracked outside `.gitignore`. Code changes and pilot rounds run in their own worktree on
their own branch (`git worktree add ../ltg-wt/<branch> -b <branch> main`), and the worktree and branch are removed
once the PR merges or the round's results are on `main`. Never switch the main checkout's branch. Before ending a
task, `git status` must be empty in the main checkout and `git worktree list` must show only live work.

**What needs a PR, and what goes straight to `main` (Sirui She's decision, 2026-11-05).** GitHub Actions
(`.github/workflows/tests.yml`) runs `python -m pytest -q` and the fake demo check on every push to `main` and every
pull request.
- **Code changes** (anything under `ltg/`, `tests/`, `configs/`, `scripts/`, `deploy/`, `.github/`, or
  `pyproject.toml`): worktree, branch, PR into `main`, do not merge. The planning session reviews and merges, without
  waiting for Sirui She's word (her decision, 2026-11-09): it reads the diff, runs the tests and merges once CI is green.
- **Round results** (the run-output rule's files, below), `docs/`, `README.md` text and `CLAUDE.md` "Now": commit
  directly to `main` from the main checkout (`git pull --ff-only` first, commit, `git push`), then check CI on that
  commit with `gh run list --limit 1`. A pilot round still runs in a worktree, but its results are committed to
  `main` from the main checkout afterwards, with the round's numbers and rejection causes in the commit message
  instead of a PR description. If a push is refused (branch protection) or CI fails, stop and report.
- Never mix code and results in one commit.

Two people work on this repo: Sirui She (owner, on the laptop) and a second contributor (on their own machine, with
their own Max plan). Each may run several Claude Code sessions.

**Between the two people: GitHub.** Questions, requests and hand-offs go in GitHub issues; code goes in pull
requests. The run-output rule: `runs/` is gitignored, so force-add only what reviewers need (`git add -f`):
`report.md`, `report.json`, `settings.json`, the whole `accepted/` folder except solver traces, and `spec.json`,
`ledger.json` and `gates.json` of each rejected matter; for analysis folders (`judge_leniency*`, solver smoke tests)
only `summary.json`. Never commit `calls.jsonl`, solver traces or logs. A round's commit message on `main` has the
round's numbers (accepted, pass rates, calls, tokens, errors) and the cause of every rejection. If a round leads to
code fixes, one commit per defect class, as in "Pilot standard". Pull `main` before starting work; whoever changes
the stage or plan updates "Now" in the same change.

**Lab mate** (GitHub `aarushnarayanan`, a collaborator since 2026-11-17). He works on his own machine with his own Max plan and his own NRP key. His tasks come only from GitHub
issues labelled `lab-mate`; `inbox.md` and `HANDOFF.md` exist only on Sirui She's laptop and are not for him. His seeds
are 500 to 999; his run folders are `runs/lm_s<seed>_nrp` (v2: `runs/lm_s<seed>_v2`); his current work order is the body of issue
#36. Code and round results both reach `main` only through his
PRs, which he never merges himself; the autopilot reviews and merges them. A round's PR follows
the run-output rule and the commit message rule above. He reports each round in a comment on its issue and writes up
every rejection's cause there; he fixes a defect only when an issue asks him to.

**Between sessions on Sirui She's laptop: the handoff board.**
`/Users/shesirui/Projects/legal-task-generator/HANDOFF.md`. It is gitignored on purpose, so there is exactly one copy:
sessions in a worktree edit it at that absolute path, never a copy on their branch. Its top section gives the rules.
Only that laptop has it. Sessions elsewhere (the second contributor's, cloud sessions) use GitHub as above, and a
laptop session logs what they report.

What belongs where: the board and GitHub issues hold who is doing what right now, requests and a running log.
Anything that stays true (stage, plan, decisions, results) also goes into this file, in the same change.
Whoever changes the stage, a step's status or a decision updates `docs/overview.md` in the same change.

## What this project is

Professor Pengtao Xie (AIBuildAI lab, UCSD) asked for an agent that automatically creates training data
similar to Harvey's Legal Agent Benchmark (LAB): long-horizon legal tasks made of a partner-style instruction,
a folder of matter documents, and an all-pass rubric. This repo is the preliminary implementation. The lab works
on LLM post-training; the goal is training data for legal agents, with LAB used only for evaluation.

## Decisions already made (don't relitigate without asking Sirui She)

- **Ledger-first design.** For each invented matter, write the answer key first (facts plus 3 to 5 planted issues,
  each tied to a document and section), then generate documents, instruction, rubric and reference answers from it.
  Ground truth is known by construction, not judged by a model.
- **Labelling model: Qwen 27B (`qwen3-small`) only (Sirui She, 2026-11-10).** The lab plans to train Qwen 27B itself (confirmed 2026-12-07), so the labels are on the model being trained and no second labeller is planned.
- **Difficulty is a label, not a filter (2026-11-04).** The generator is model-neutral: any sound task is kept, the
  solver models' pass rates are stored with it, and whoever trains picks the band. `solver_check` rejects only a leak
  (solved without the documents). Tasks no model passes are kept and flagged `unsolved` for a person to check.
- **Similar to LAB in shape, not content.** Our own taxonomy and issue library. Never use LAB tasks as seeds,
  examples or templates. Screen generated tasks against LAB text (n-gram containment). LAB stays fully held out.
  A reviewer (Ruiyi) has previously pushed back on work that leans too heavily on LAB specifically.
- **Start with contract review** (commercial and M&A agreements, Delaware and New York law).
- **Isolation is enforced in code** by what goes into each role's payload: the instruction writer never sees the
  issues, the solver sees only the instruction and documents, the judge sees only a response and the rubric.
  Keep it that way; `tests/test_pipeline_fake.py` checks it.
- **Skeleton first, costing later.** Pengtao approved a preliminary implementation. No cost modeling yet.
- **Backends.** Any OpenAI-compatible endpoint, or Claude through the Claude Agent SDK (`backend.kind = "claude_sdk"`).
  Pengtao's direction (2026-10-15): for Claude, use the $100/month subscription through the SDK (reimbursed), never
  direct API calls. He confirmed this means the Max plan; Sirui She is on Max from 2026-11-02 and runs Claude rounds on the laptop.
  The second contributor (from 2026-10-27) runs Claude rounds on their own Max plan (Sirui She's decision). For GPUs, Nautilus (namespace `ecepxie`, see "Background and history"). The runtime stays standard library only: the SDK
  is an optional extra (`pip install -e ".[claude]"`) imported only by that backend.
- **Final form (Pengtao, 2026-11-05):** a batch tool we run to build a dataset; not a prompt-driven agent or a tool
  other agents call, for now.

## Background and history (status as of 2026-10-24; "Now" supersedes it)

- All three stages and eight gates run end to end with the offline fake model (`ltg/fake.py`).
- Offline tests pass (`python3 -m pytest`; counts per branch in "Now"). Every gate, and each branch of `rubric_tests` and `solver_check`,
  was mutation-checked on 2026-10-14: disabling it makes a test fail.
- First real-model runs (2026-10-15, Claude Sonnet through the Agent SDK, one matter each, seed 1):
  runs 1 to 3 were rejected at `consistency`, each exposing a gap the fake model hid (exact string matching, facts
  written as clauses, references extracted as values, a contradiction pinned on the fact's own document); all fixed.
  Run 4 was accepted: 4 documents (3,925 words), 4 issues, 11 criteria, solver pass rate 1/3, 54 calls,
  ~313k input and ~56k output tokens, ~8 minutes of model time. Output in `runs/claude_test4/` (not committed).
- Pilot observations to follow up: the solver found every planted issue in every attempt and failed only on
  negative criteria, so issue spotting may be too easy when Sonnet solves Sonnet's tasks (try a different solver
  model); issue criteria often bundle find, explain and fix; the instruction writer can still nudge generically
  ("the documents may not line up").
- 3-matter pilot (2026-10-15, `configs/claude_pilot.toml`): 0 of 3 accepted, all three rejections correct. Two failed
  consistency on compatible added detail; one had a rubric criterion needing ledger-only background and an unplanted
  precedence conflict between documents. Prompts fixed in 8d01772; not yet rerun. 69 calls, ~346k input
  and ~93k output tokens, ~12 minutes of model time, no errors on the Pro plan.
- Pilot rerun (2026-10-17, `runs/claude_pilot2`): 0 of 3 again, with new causes only (the first round's did not
  recur): a forward reference in a term sheet judged a conflict; a detect term missed through Markdown bold; an
  issue verifier that saw only one document while the issue depended on a letter of intent in another; and a
  distractor drafted without seeing the order form, so their part numbers disagreed. Fixed in the next commit;
  not yet rerun. 66 calls, ~323k input and ~120k output tokens, ~16 minutes of model time, no errors.
- Cloud pilot (2026-10-18, five rounds of 3 matters, Opus generating, seeds 1 to 5, results under `runs/cloud_pilot*`
  on branch `claude/wonderful-bardeen-ecwx4o`; round 1 is on `pilot-results/cloud-opus-1`): **phase 1 standard met
  in round 5**, 2 of 3 accepted (solver pass rates 0.67 and 0.33), both read in full against the checklist.
  Accepted by round: 0, 1, 1, 0, 2. Defect classes fixed between rounds, one commit each: negative criteria that
  punished comments on distractors; fact keys not tied to an instrument (an NDA's own Effective Date); an
  instruction writer guessing document contents, the governing law and how to review; planted issues defused by
  their own drafting; one issue moving several facts (governing law and forum); added drafting detail around a
  fact (customary definition items, a fallback court); deadlines tied to "today"; detect terms that were document
  names; an issue verifier not told who the client is (last fix, not yet run).
  Rounds 2 to 4 used Sonnet as solver, which found every planted issue in 3 of 6 sound tasks; from round 5 Haiku
  solves (Sirui She's decision), as the closer reference for the open models the lab trains. 847 calls, ~11.9M input
  and ~2.1M output tokens over the five rounds, no errors, no usage limit hit.
- Nautilus (2026-10-18): Sirui She can read the lab namespace `ecepxie` through kubectl with UCSD login
  (`~/.kube/config` from https://nrp.ai/config; never commit it or any token). Our vLLM pod ran there on 2026-11-02 (see "Now", step 5).
  The pod freeze seen on 2026-10-18 (`reached-quota` at `pods: 0`) was lifted by 2026-10-24: the quota reads
  7/200, `kubectl auth can-i create pods` and `persistentvolumeclaims` say yes, and 0 of 12 A100s were in use.
  NRP limits a pod without a controller to 2 GPUs, 32 GB RAM and 6 hours. The namespace may hold up to 12 A100s at once, requested as `nvidia.com/a100` (opportunistic pods excepted), and no
  H100, H200 or GH200 (quota 0). The cluster lists 31 nodes with whole A100 80GB cards (22 SXM4, 9 PCIe; most at
  SDSC, SDSU, Missouri); counts are nodes, not cards. Plan: serve a ~8B Qwen with vLLM first, then ~30B, then
  fine-tune.
- LAB screen on (2026-10-18): `reference_dirs = ["../harvey-labs"]` (clone `harveyai/harvey-labs` beside the repo; never
  commit it). The index reads LAB's .docx/.xlsx/.pptx/.eml as well as text, and counts only wording found in a single
  LAB task (`decontam_group_depth = 3`): without that, standard clauses shared across LAB tasks pushed our own sound
  documents to 0.56, over the 0.5 cutoff.
- NRP hosted models (2026-10-18): `https://ellm.nrp-nautilus.io/v1`, OpenAI-compatible, key from the NRP portal in
  `NRP_LLM_API_KEY` (never in the repo or chat). `qwen3-small` is Qwen3.8-27B dense, the planned solver
  (`configs/pilot_nrp_solver.toml`); no ~8B Qwen chat model is hosted. Limits: 48k output tokens/min per key and model (NRP fair-use page, checked 2026-10-27; 200k was wrong),
  8 simultaneous requests for qwen3-small; non-commercial use only. The HTTP client now retries dropped connections
  and waits as long as a 429 asks. Running it from a cloud session needs `ellm.nrp-nautilus.io` allowed in the
  environment's network settings and the key set as an environment variable there.
- **Running pilot rounds (laptop or cloud).** One-time setup, about 40 minutes, no model calls:
  `python3 -m venv .venv && .venv/bin/pip install -e ".[dev,claude]"`; clone LAB beside the repo with
  `GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/harveyai/harvey-labs ../harvey-labs`; build the index
  with `.venv/bin/python -m ltg index --config configs/pilot_nrp_solver.toml` (~35 min, saved in `runs/.decontam_cache`,
  reused until LAB changes); check it with `.venv/bin/python scripts/check_lab_index.py`. On a laptop the NRP key must
  be exported in `~/.zshenv` (not only `~/.zshrc`, which non-interactive shells skip). Claude calls go through the SDK on
  the laptop's Claude Code login. In the cloud, the environment's setup script runs `scripts/cloud_setup.sh` (setup script:
  `cd /home/user/legal-task-generator && bash scripts/cloud_setup.sh; true`), which does the same in the background
  and logs to `/tmp/lab-index.log`; the environment allows `ellm.nrp-nautilus.io` and sets
  `NRP_LLM_API_KEY`. Then: `.venv/bin/python -m ltg run --config configs/pilot_nrp_solver.toml --seed <new> --out runs/<name>`.
- Grouped LAB index verified (2026-10-18, built by `scripts/cloud_setup.sh` in 41 minutes, 419M n-grams, 1.5% false
  positives): LAB excerpts score 0.97 to 1.00, our 4 accepted tasks 0.05 to 0.10 (ungrouped: 0.31 to 0.56, one over
  the 0.5 cutoff). `scripts/check_lab_index.py` repeats this check.
- Variety (2026-10-18, not yet run on a real model): the client was "Halvorsen" or "Harrowgate" in 10 of 12 pilot
  matters, and the same folder shapes and issue types recurred. The sampler now picks each matter's industry (30, none
  repeated before all are used), a made-up name stem per party (the validator enforces it, and rejects names in
  `taxonomy.OVERUSED_NAMES`), the supporting document kinds by practice area, and issue types weighted against those
  already used in the run. The report's Variety section lists industries, agreement and issue types, party names used
  in more than one matter, and identical issue sets. Issue types stay uneven where pools differ by practice area.
- qwen3-small solver smoke test (2026-10-24, `scripts/solve_only.py`, 3 attempts on each of the 4 accepted cloud
  pilot tasks, no judging; logs in `runs/qwen_solver_smoke/`, not committed): every attempt called `finish` after 9
  to 18 actions (limit 28) and read every page, so the tool protocol works. Slips were rare and recovered: 2 prose
  replies fixed by the JSON retry, 6 actions wrapped as `{"action": {...}}`. Every memo call failed (fixed, see "Now", step 2).
  The endpoint took a 31k-token prompt with `max_tokens` up to 200,000 (the server may clamp silently) and honours
  `chat_template_kwargs.enable_thinking = false`. 216 calls, ~1.95M input and ~568k output tokens, free on NRP.
- `ltg/data/precedents/` holds three short synthetic samples, not real agreements.
- The issue library in `ltg/taxonomy.py` is a draft and has not been reviewed by anyone with legal training.

Fixed after the 2026-10-14 independent review (one commit each):
- Drafter, solver and answer writer reply in raw Markdown, not JSON strings. The client rejects output cut off
  at `max_tokens` (`finish_reason: length`) and strips `<think>` blocks.
- A rerun no longer leaves rejected matters in `accepted/`. A run into a folder holding another run's matters stops.
- `consistency` checks every fact in every document. Issues that contradict a fact on purpose name it in `contradicts`.
- The exported rubric carries the hints the judge used (`gates.judge_hints` turns them off). The issue verifier no
  longer sees `detect_terms` (`gates.verifier_sees_terms`). Code checks the terms appear verbatim instead.
- `leak_check` also scans filenames and document kinds (punctuation ignored) and rejects HTML comments in documents.
- `rubric_tests` requires the flawed answer to pass every criterion except those for its omitted issue.
- The report shows decontamination as skipped, with a warning, when `reference_dirs` is empty.
- Matters run concurrently (`run.concurrency`, default 4).
- The solver is agentic (`ltg/solver.py`): it gets the file list and works through `read_file` (paged) and `search`
  tool calls, one JSON action per step, then writes its memo in raw Markdown. Plain JSON over `complete()`, not
  native tool calling, so any endpoint works. Each attempt's trace is saved as `solver/attempt_N.trace.json`.
  This raises solver calls from 1 to about (pages read + 2) per attempt, roughly doubling calls per matter.
- `ltg run --resume` keeps matters that already have a verdict and retries those that ended in an error. It refuses
  if `settings.json` in the output folder differs (run size, concurrency and folder may change). Resume is per
  matter, not per stage: a crash loses only the matters in flight. Ctrl-C no longer waits for queued matters.

## Pilot standard (phase 1 exit)

Phase 1 ends when one round meets every point below. Each round is 3 fresh matters
(Opus generating and Qwen solving: `configs/pilot_nrp_solver.toml`, or `configs/vllm_nautilus_solver.toml`; until
2026-11-02 `configs/claude_pilot_opus.toml` with Haiku solving; a new `--seed` each round so prompts are never tuned to
one set of matters).

1. At least 2 of 3 matters pass every quality gate (all gates except the difficulty label), with no model errors.
2. Every accepted task passes the quality checklist under "How to verify changes", read in full by a person:
   instruction realistic, free of hints and free of claims the documents contradict; each planted issue findable
   where the ledger says and a genuine problem for the client; every criterion traces to the ledger and a thorough,
   correct memo would pass it; gold passes and flawed fails the right criteria; documents read like real drafting.
3. Every rejection in the round is read and its cause written up. A false rejection (a gate wrong about a sound
   task) counts as a defect to fix even when the round reaches 2 of 3.
4. `python3 -m pytest` is green and `configs/fake_demo.toml` still rejects at least one matter at each gate it
   used to.

Between rounds: fix the root cause of every defect class seen, one commit per class, then run the next round.
Stop and ask Sirui She if a round hits the usage limit or after 5 rounds without meeting the standard.

## Known weaknesses (highest priority first)

1. **Solver context grows with the folder.** The transcript keeps every page read (~30k tokens for five long
   documents). If a model's window is too small, drop old page text and keep the solver's own notes.
2. **Short folders make the agentic solver read everything.** With 3 to 5 short documents the tool-using solver
   behaves like the old one-prompt solver. The difficulty filter only bites once folders get longer or larger.
3. **LAB index takes ~30 minutes to build.** LAB is ~455M words (mostly .docx); the index is saved under
   `runs/.decontam_cache` and reused while LAB is unchanged, but a fresh cloud container must rebuild it.

Smaller known gaps: no EDGAR fetcher (precedents come from local folders),
judge not calibrated against lawyer grades (hints on vs off measured, no difference; see "Now", step 4), `solver_attempts = 1` gives
only the labels 0 and 1, and one fact lives in one document, which limits cross-document reasoning.

## How to verify changes

- `python3 -m pytest` must stay green. Add a test for every new gate or behaviour; if you change a gate, check that
  disabling it still makes a test fail.
- `python3 -m ltg run --config configs/fake_demo.toml` then read `runs/fake_demo/report.md`. The demo injects
  faults into ~35% of matters; consistency, issue_check, leak_check, rubric_trace and rubric_tests should each
  reject at least one. solver_check rejects only leaks (none in the demo); the Difficulty section shows the labels.
- For real-model work: run 3 to 5 matters first and read every output before scaling.
- Quality checklist for a generated task: instruction realistic and does not hint at issues; each planted issue
  is findable where the ledger says; every rubric criterion traces to the ledger; gold passes, flawed fails the
  right criteria; documents read like real drafting.

## Conventions

- Python 3.11+, standard library only at runtime (pytest for dev). Keep it that way unless there's a clear reason.
- Every file that passes between stages is plain JSON or Markdown on disk, so any stage can be inspected by hand.
- Writing style for docs, README and messages: direct, no em dashes.
- **Git:** commits are authored by the person running the session (Sirui She, or the lab mate under his own name),
  with no Claude co-author, "Generated with" or other AI attribution lines in commit messages or PR descriptions.
