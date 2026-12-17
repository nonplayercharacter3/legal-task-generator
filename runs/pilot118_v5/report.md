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
| qwen3-small | 3 | 0.00: 1, 0.33: 1, 0.67: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s118-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s118-m0002 | accepted | train | qwen3-small 0.33 |  |
| s118-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: elevator maintenance (1), organic dairy (1), event furniture rental (1)
- Agreement types: stock purchase agreement (2), master services agreement (1)
- Issue types: governing_law_mismatch (3), defined_term_inconsistency (3), missing_assignment_restriction (2), liability_cap_carveout (1), survival_gap (1), uncapped_indemnity (1), change_of_control_consent (1), auto_renewal (1), expired_notice_window (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 553550 | 45919 | 0 |
| drafter | 21 | 1049391 | 271079 | 0 |
| fact_extractor | 3 | 276042 | 10338 | 0 |
| fact_matcher | 2 | 3535 | 445 | 0 |
| instruction_writer | 3 | 3966 | 539 | 0 |
| issue_solo_verifier | 20 | 353477 | 8608 | 0 |
| issue_verifier | 15 | 1296782 | 12193 | 0 |
| judge | 27 | 226191 | 27130 | 1 |
| ledger_writer | 3 | 15635 | 46236 | 0 |
| rubric_writer | 3 | 24360 | 7894 | 0 |
| solver | 740 | 17563405 | 643747 | 10 |
