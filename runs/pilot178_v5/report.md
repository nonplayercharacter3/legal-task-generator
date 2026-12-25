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
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s178-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s178-m0002 | accepted | train | qwen3-small 0.33 |  |
| s178-m0003 | accepted (unsolved) | test | qwen3-small 0.00 |  |

## Variety

- Industries: commercial laundry services (1), organic dairy (1), seed genetics (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: uncapped_indemnity (3), governing_law_mismatch (2), liability_cap_carveout (2), missing_assignment_restriction (2), expired_notice_window (2), change_of_control_consent (2), survival_gap (2), exclusivity_scope (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 653974 | 53320 | 0 |
| drafter | 27 | 1534272 | 324973 | 0 |
| fact_extractor | 3 | 328034 | 11537 | 0 |
| fact_matcher | 3 | 4631 | 401 | 0 |
| instruction_writer | 3 | 3928 | 458 | 0 |
| issue_solo_verifier | 22 | 335329 | 10508 | 0 |
| issue_verifier | 17 | 1735628 | 15207 | 0 |
| judge | 21 | 220196 | 22277 | 0 |
| ledger_writer | 5 | 26601 | 93209 | 0 |
| rubric_writer | 3 | 24883 | 8563 | 0 |
| solver | 508 | 15099312 | 469884 | 3 |
