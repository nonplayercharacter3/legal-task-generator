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
| qwen3-small | 3 | 0.00: 3 |

**3 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s151-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s151-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s151-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: independent film distribution (1), outdoor apparel (1), video game publishing (1)
- Agreement types: asset purchase agreement (2), distribution agreement (1)
- Issue types: change_of_control_consent (3), uncapped_indemnity (2), liability_cap_carveout (2), missing_assignment_restriction (2), defined_term_inconsistency (1), expired_notice_window (1), auto_renewal (1), exclusivity_scope (1), governing_law_mismatch (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 540470 | 47670 | 0 |
| drafter | 23 | 1112787 | 267465 | 0 |
| fact_extractor | 3 | 268227 | 11389 | 0 |
| fact_matcher | 3 | 5030 | 757 | 0 |
| instruction_writer | 3 | 3897 | 461 | 0 |
| issue_solo_verifier | 16 | 233693 | 7452 | 0 |
| issue_verifier | 15 | 1259623 | 13669 | 0 |
| judge | 36 | 260860 | 27916 | 4 |
| ledger_writer | 4 | 21260 | 55092 | 0 |
| rubric_writer | 3 | 23079 | 7959 | 0 |
| solver | 751 | 18000393 | 546426 | 27 |
