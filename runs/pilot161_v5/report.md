# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 3 | 0 | 0 |
| rubric_trace | 3 | 3 | 0 | 0 |
| rubric_tests | 3 | 3 | 0 | 0 |
| decontamination | 3 | 3 | 0 | 0 |
| solver_check | 3 | 3 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 3 | 0.00: 1, 0.67: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s161-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s161-m0002 | accepted | train | qwen3-small 0.67 |  |
| s161-m0003 | accepted | train | qwen3-small 1.00 |  |

## Variety

- Industries: organic dairy (1), seed genetics (1), video game publishing (1)
- Agreement types: stock purchase agreement (1), software license agreement (1), distribution agreement (1)
- Issue types: change_of_control_consent (3), expired_notice_window (2), governing_law_mismatch (2), missing_assignment_restriction (2), exclusivity_scope (2), uncapped_indemnity (1), defined_term_inconsistency (1), auto_renewal (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 200680 | 17351 | 0 |
| drafter | 9 | 493321 | 100874 | 0 |
| fact_extractor | 2 | 212846 | 7768 | 0 |
| fact_matcher | 2 | 3249 | 270 | 0 |
| instruction_writer | 1 | 1307 | 149 | 0 |
| issue_solo_verifier | 12 | 204891 | 5134 | 0 |
| issue_verifier | 9 | 884757 | 8629 | 0 |
| judge | 26 | 227632 | 22006 | 3 |
| rubric_writer | 1 | 8233 | 2311 | 0 |
| solver | 548 | 13670819 | 443338 | 7 |
