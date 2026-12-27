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
| qwen3-small | 3 | 0.00: 2, 0.67: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s527-m0001 | accepted | train | qwen3-small 0.67 |  |
| s527-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s527-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: independent film distribution (1), elevator maintenance (1), outdoor apparel (1)
- Agreement types: asset purchase agreement (1), distribution agreement (1), stock purchase agreement (1)
- Issue types: expired_notice_window (3), liability_cap_carveout (2), survival_gap (2), change_of_control_consent (2), defined_term_inconsistency (2), governing_law_mismatch (1), exclusivity_scope (1), auto_renewal (1), uncapped_indemnity (1), missing_assignment_restriction (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 595556 | 48104 | 0 |
| drafter | 22 | 1147037 | 289942 | 0 |
| fact_extractor | 3 | 294376 | 9355 | 0 |
| fact_matcher | 3 | 4721 | 338 | 0 |
| instruction_writer | 3 | 4048 | 580 | 0 |
| issue_solo_verifier | 22 | 389488 | 9364 | 0 |
| issue_verifier | 16 | 1475878 | 15074 | 0 |
| judge | 27 | 256885 | 25946 | 0 |
| ledger_writer | 5 | 26622 | 86046 | 0 |
| rubric_writer | 3 | 24702 | 8187 | 0 |
| solver | 629 | 17492925 | 488339 | 12 |
