# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s134-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s134-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s134-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F3", "key": "Products", "filename": "faman_board_resolution.md", "ledger": "Teigas CT and MRI systems listed in Exhibit A", "document": " |

## Variety

- Industries: outdoor apparel (1), commercial bakery (1), medical imaging equipment (1)
- Agreement types: stock purchase agreement (1), master services agreement (1), distribution agreement (1)
- Issue types: uncapped_indemnity (2), missing_assignment_restriction (2), governing_law_mismatch (1), survival_gap (1), liability_cap_carveout (1), auto_renewal (1), defined_term_inconsistency (1), change_of_control_consent (1), exclusivity_scope (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 422308 | 29538 | 0 |
| drafter | 23 | 1166879 | 288763 | 0 |
| fact_extractor | 3 | 292966 | 11855 | 0 |
| fact_matcher | 4 | 7699 | 1589 | 0 |
| instruction_writer | 2 | 2614 | 440 | 0 |
| issue_solo_verifier | 8 | 132078 | 4146 | 0 |
| issue_verifier | 8 | 799839 | 8193 | 0 |
| judge | 31 | 201695 | 24990 | 4 |
| ledger_writer | 5 | 25974 | 54421 | 0 |
| rubric_writer | 2 | 14277 | 5530 | 0 |
| solver | 429 | 10245475 | 290221 | 14 |
