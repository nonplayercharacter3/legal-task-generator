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
| s87-m0001 | accepted | train | qwen3-small 0.67 |  |
| s87-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s87-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: solar panel installation (1), outdoor apparel (1), water treatment chemicals (1)
- Agreement types: stock purchase agreement (3)
- Issue types: liability_cap_carveout (3), governing_law_mismatch (2), expired_notice_window (2), survival_gap (2), uncapped_indemnity (2), missing_assignment_restriction (2), defined_term_inconsistency (2), change_of_control_consent (2)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 658224 | 48429 | 0 |
| drafter | 24 | 1451677 | 331695 | 0 |
| fact_extractor | 3 | 327525 | 12531 | 0 |
| fact_matcher | 3 | 5043 | 840 | 0 |
| instruction_writer | 3 | 3932 | 443 | 0 |
| issue_solo_verifier | 24 | 515065 | 12391 | 0 |
| issue_verifier | 17 | 1728655 | 15200 | 0 |
| judge | 21 | 187114 | 20711 | 0 |
| ledger_writer | 4 | 21319 | 96678 | 0 |
| rubric_writer | 3 | 24504 | 7784 | 0 |
| solver | 508 | 14188997 | 465675 | 0 |
