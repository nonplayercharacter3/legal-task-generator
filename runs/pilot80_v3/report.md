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
| qwen3-small | 2 | 0.00: 1, 0.33: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s80-m0001 | accepted | train | qwen3-small 0.33 |  |
| s80-m0002 | rejected at issue_check |  |  | missing: ["I6"] |
| s80-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: school bus operations (1), elevator maintenance (1), independent film distribution (1)
- Agreement types: asset purchase agreement (2), supply agreement (1)
- Issue types: expired_notice_window (3), defined_term_inconsistency (2), change_of_control_consent (2), governing_law_mismatch (2), missing_assignment_restriction (2), survival_gap (2), exclusivity_scope (1), auto_renewal (1), liability_cap_carveout (1), uncapped_indemnity (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 339950 | 34313 | 0 |
| drafter | 20 | 918967 | 252280 | 0 |
| fact_extractor | 3 | 255758 | 10290 | 0 |
| fact_matcher | 3 | 4210 | 481 | 0 |
| instruction_writer | 2 | 2618 | 294 | 0 |
| issue_solo_verifier | 22 | 379828 | 11015 | 0 |
| issue_verifier | 17 | 1366787 | 15931 | 0 |
| judge | 14 | 136130 | 13427 | 0 |
| ledger_writer | 1 | 5311 | 17185 | 0 |
| rubric_writer | 2 | 15757 | 5120 | 0 |
| solver | 274 | 6400663 | 242807 | 0 |
