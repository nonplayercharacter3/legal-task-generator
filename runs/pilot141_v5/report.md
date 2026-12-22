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
| s141-m0001 | accepted | train | qwen3-small 0.67 |  |
| s141-m0002 | rejected at issue_check |  |  | missing: ["I2"] |
| s141-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: concert promotion (1), battery recycling (1), water treatment chemicals (1)
- Agreement types: asset purchase agreement (1), stock purchase agreement (1), master services agreement (1)
- Issue types: expired_notice_window (2), missing_assignment_restriction (2), survival_gap (2), defined_term_inconsistency (2), uncapped_indemnity (2), governing_law_mismatch (2), liability_cap_carveout (1), change_of_control_consent (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 389694 | 28667 | 0 |
| drafter | 22 | 1086818 | 272707 | 0 |
| fact_extractor | 3 | 273043 | 12117 | 0 |
| fact_matcher | 3 | 5481 | 669 | 0 |
| instruction_writer | 2 | 2627 | 311 | 0 |
| issue_solo_verifier | 22 | 376322 | 10594 | 0 |
| issue_verifier | 16 | 1344291 | 13423 | 0 |
| judge | 15 | 129807 | 15897 | 0 |
| ledger_writer | 3 | 15722 | 48738 | 0 |
| rubric_writer | 2 | 15866 | 5828 | 0 |
| solver | 358 | 9593150 | 272493 | 11 |
