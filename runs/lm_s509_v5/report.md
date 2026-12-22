# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 2 | 1 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 1 | 0 | 1 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.33: 1 |

**1 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s509-m0001 | rejected at issue_check |  |  | missing: ["I5"] |
| s509-m0002 | accepted | train | qwen3-small 0.33 |  |
| s509-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: veterinary diagnostics (1), video game publishing (1), battery recycling (1)
- Agreement types: asset purchase agreement (2), supply agreement (1)
- Issue types: governing_law_mismatch (3), survival_gap (2), defined_term_inconsistency (2), expired_notice_window (2), uncapped_indemnity (1), missing_assignment_restriction (1), liability_cap_carveout (1), exclusivity_scope (1), auto_renewal (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| drafter | 9 | 566907 | 116809 | 0 |
| fact_extractor | 1 | 117366 | 3916 | 0 |
| fact_matcher | 1 | 1459 | 80 | 0 |
| issue_solo_verifier | 8 | 153674 | 4633 | 0 |
| issue_verifier | 5 | 550117 | 4385 | 0 |
| judge | 12 | 70967 | 8492 | 5 |
| ledger_writer | 1 | 5284 | 21308 | 0 |
| solver | 311 | 8034213 | 197087 | 7 |
