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
| s153-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s153-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s153-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: veterinary diagnostics (1), school bus operations (1), boutique hotels (1)
- Agreement types: stock purchase agreement (1), asset purchase agreement (1), software license agreement (1)
- Issue types: liability_cap_carveout (2), expired_notice_window (2), uncapped_indemnity (2), governing_law_mismatch (2), defined_term_inconsistency (1), missing_assignment_restriction (1), survival_gap (1), exclusivity_scope (1), auto_renewal (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 615364 | 49377 | 0 |
| drafter | 27 | 1430373 | 309525 | 0 |
| fact_extractor | 3 | 309767 | 11312 | 0 |
| fact_matcher | 1 | 1433 | 103 | 0 |
| instruction_writer | 3 | 3910 | 471 | 0 |
| issue_solo_verifier | 20 | 322635 | 9354 | 0 |
| issue_verifier | 14 | 1333162 | 11896 | 0 |
| judge | 27 | 278554 | 25581 | 1 |
| ledger_writer | 3 | 15632 | 51821 | 0 |
| rubric_writer | 3 | 22575 | 7571 | 0 |
| solver | 611 | 16099715 | 400874 | 15 |
