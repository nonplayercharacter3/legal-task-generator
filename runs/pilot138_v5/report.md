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
| s138-m0001 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s138-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s138-m0003 | accepted | dev | qwen3-small 0.33 |  |

## Variety

- Industries: precision agriculture drones (1), commercial laundry services (1), elevator maintenance (1)
- Agreement types: asset purchase agreement (1), distribution agreement (1), stock purchase agreement (1)
- Issue types: governing_law_mismatch (2), uncapped_indemnity (2), defined_term_inconsistency (2), expired_notice_window (2), survival_gap (2), missing_assignment_restriction (2), liability_cap_carveout (1), change_of_control_consent (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 613856 | 49180 | 0 |
| drafter | 23 | 1252973 | 303424 | 0 |
| fact_extractor | 3 | 305144 | 10267 | 0 |
| fact_matcher | 3 | 5258 | 1066 | 0 |
| instruction_writer | 3 | 3920 | 452 | 0 |
| issue_solo_verifier | 20 | 400861 | 9147 | 0 |
| issue_verifier | 15 | 1465220 | 13958 | 0 |
| judge | 21 | 211023 | 21322 | 0 |
| ledger_writer | 4 | 21101 | 66399 | 0 |
| rubric_writer | 3 | 23748 | 7605 | 0 |
| solver | 467 | 13070249 | 432271 | 0 |
