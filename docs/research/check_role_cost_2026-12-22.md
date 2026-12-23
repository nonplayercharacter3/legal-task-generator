# Where Opus output tokens and calls go (seeds 119 to 140)

Pulled from each run's `report.json` (`model_calls`), 22 seeds, 66 candidate matters, `pilot_generate_v5.toml`
(solver excluded below: it runs on NRP's qwen3-small, not Opus).

| Role | Opus calls | Opus output tokens |
| --- | ---: | ---: |
| drafter | 391 | 4,953,172 |
| ledger_writer | 56 | 876,235 |
| answer_writer | 102 | 853,075 |
| judge | 509 | 506,587 |
| issue_verifier | 270 | 245,648 |
| fact_extractor | 56 | 214,606 |
| issue_solo_verifier | 338 | 161,343 |
| rubric_writer | 49 | 129,777 |
| fact_matcher | 56 | 15,249 |
| instruction_writer | 50 | 7,959 |
| **total** | **1,877** | **7,963,651** |

The drafter alone is 62% of Opus output tokens (close to the "about 65%" estimate this was checked against).
`fact_extractor`, `fact_matcher`, `issue_verifier` and `issue_solo_verifier` (the model calls behind `consistency`
and `issue_check`, extracting a stated value or checking whether a planted problem is present) are 38% of Opus
*calls* (720 of 1,877) but only 8% of Opus *output tokens* (636,846): short JSON verdicts, not long documents.

6 of 66 candidates (9.1%) were rejected after the drafter had already run (`consistency` 3, `issue_check` 1,
`leak_check` 1, `rubric_tests` 1); 1 more failed at `ledger_schema`, before drafting. The drafter's tokens on a
rejected matter are not wasted in the sense of being thrown away unused (the run-output rule keeps the rejected
matter's `spec.json`, `ledger.json` and `gates.json` for review), but they do run out the Opus side of the
subscription without producing an accepted task.

## What changed here: route the four checks to Sonnet (`configs/pilot_generate_v5.toml`)

`fact_extractor`, `fact_matcher`, `issue_verifier` and `issue_solo_verifier` now run on Sonnet
(`[backend.models]`), via the project's existing per-role routing (`BackendCfg.models`,
`ClaudeAgentClient(models=...)`): no code change, same `claude_sdk` backend, one client.

Why these four and not more:
- They do not decide what a task says. `fact_extractor` copies a value a document states; `fact_matcher` says
  whether two short values mean the same thing; `issue_verifier`/`issue_solo_verifier` say whether a planted
  problem is present and still actionable. All four take the ledger and documents as given. The roles that
  invent the matter (`ledger_writer`, `drafter`, `instruction_writer`, `rubric_writer`, `answer_writer`) stay on
  Opus, since changing what writes the task would need `ledger_schema`, `consistency` and `issue_check` rerun
  against the new content.
- They are 38% of a round's Opus calls. Opus uses the subscription's usage limit several times faster than Sonnet
  (`pilot_generate_v5.toml`'s own header note), and the limit, not raw tokens, is what `ltg batch` actually waits
  on (`limit_wait` sleeps until the reset the server reports). Moving over a third of Opus calls to Sonnet should
  cut how often a batch hits that wall, independent of the token savings above.
- `judge` stays on Opus. It is also a check (grades `rubric_tests` and, in `ltg label`, every solver attempt), but
  grading quality is harder to reason about than value extraction, and the project already measured a judge
  change before trusting it (`scripts/judge_leniency.py`, hints on vs off, 2026-11-02) rather than assume it is
  neutral. Worth the same kind of before/after run before moving it, not assumed here.

Nothing about generated task content changes, so this does not require rechecking any already-accepted task.
It only changes which model runs four of the checks on matters generated from here on.

## Not done here, flagged for later

Shortening the drafter's own output (shorter documents, or skipping redundant redraft-on-repair calls) would cut
the largest share of Opus tokens directly, but it changes document content, which per the project's own rule needs
`ledger_schema`, `consistency` and `issue_check` rerun against the new drafts, and is more likely to shift which
tasks pass those gates. That is a larger, riskier change than a role-routing config edit and is left for a
follow-up once there is a specific drafting change to test, not attempted in this PR.
