# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.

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
| qwen3-small | 3 | 0.00: 1, 0.33: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s91-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s91-m0002 | accepted | train | qwen3-small 1.00 |  |
| s91-m0003 | accepted | dev | qwen3-small 0.33 |  |

## Variety

- Industries: used car auctions (1), commercial laundry services (1), organic dairy (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: expired_notice_window (2), missing_assignment_restriction (2), defined_term_inconsistency (2), change_of_control_consent (2), survival_gap (2), uncapped_indemnity (2), liability_cap_carveout (2), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 639920 | 50735 | 0 |
| drafter | 25 | 1489991 | 322099 | 0 |
| fact_extractor | 3 | 320550 | 11895 | 0 |
| fact_matcher | 3 | 5148 | 769 | 0 |
| instruction_writer | 3 | 3963 | 438 | 0 |
| issue_solo_verifier | 20 | 385823 | 9167 | 0 |
| issue_verifier | 15 | 1498274 | 13564 | 0 |
| judge | 21 | 202876 | 23050 | 0 |
| ledger_writer | 4 | 21089 | 71950 | 0 |
| rubric_writer | 3 | 23909 | 8079 | 0 |
| solver | 481 | 13124495 | 415602 | 0 |
