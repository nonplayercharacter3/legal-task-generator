# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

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
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 1, 0.67: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s177-m0001 | rejected at issue_check |  |  | missing: ["I4"] |
| s177-m0002 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s177-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: regional airline catering (1), independent film distribution (1), veterinary diagnostics (1)
- Agreement types: master services agreement (1), stock purchase agreement (1), asset purchase agreement (1)
- Issue types: uncapped_indemnity (3), missing_assignment_restriction (2), expired_notice_window (2), defined_term_inconsistency (2), liability_cap_carveout (2), exclusivity_scope (1), change_of_control_consent (1), governing_law_mismatch (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 408048 | 37571 | 0 |
| drafter | 22 | 1089481 | 280796 | 0 |
| fact_extractor | 3 | 283014 | 9738 | 0 |
| fact_matcher | 2 | 3388 | 431 | 0 |
| instruction_writer | 2 | 2679 | 289 | 0 |
| issue_solo_verifier | 16 | 309495 | 7605 | 0 |
| issue_verifier | 11 | 1053828 | 9976 | 0 |
| judge | 15 | 138089 | 16224 | 0 |
| ledger_writer | 3 | 15696 | 49017 | 0 |
| rubric_writer | 2 | 16120 | 5225 | 0 |
| solver | 416 | 10508933 | 434170 | 6 |
