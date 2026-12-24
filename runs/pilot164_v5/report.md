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
| s164-m0001 | rejected at issue_check |  |  | missing: ["I5"] |
| s164-m0002 | accepted | train | qwen3-small 0.67 |  |
| s164-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: craft brewing (1), outdoor apparel (1), video game publishing (1)
- Agreement types: stock purchase agreement (2), master services agreement (1)
- Issue types: liability_cap_carveout (2), expired_notice_window (2), defined_term_inconsistency (2), survival_gap (2), change_of_control_consent (2), uncapped_indemnity (2), missing_assignment_restriction (1), auto_renewal (1), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 500120 | 33749 | 0 |
| drafter | 25 | 1475686 | 319217 | 0 |
| fact_extractor | 3 | 325904 | 11730 | 0 |
| fact_matcher | 3 | 4316 | 1121 | 0 |
| instruction_writer | 2 | 2612 | 278 | 0 |
| issue_solo_verifier | 16 | 294243 | 7558 | 0 |
| issue_verifier | 15 | 1534182 | 13621 | 0 |
| judge | 14 | 129216 | 14994 | 0 |
| ledger_writer | 3 | 15689 | 43591 | 0 |
| rubric_writer | 2 | 15586 | 5285 | 0 |
| solver | 363 | 10280122 | 290390 | 6 |
