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
| s70-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s70-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s70-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: event furniture rental (1), solar panel installation (1), cold chain logistics (1)
- Agreement types: stock purchase agreement (2), software license agreement (1)
- Issue types: defined_term_inconsistency (2), missing_assignment_restriction (2), governing_law_mismatch (2), expired_notice_window (2), exclusivity_scope (1), auto_renewal (1), liability_cap_carveout (1), survival_gap (1), uncapped_indemnity (1), change_of_control_consent (1)
- Party names used in more than one matter: ostrel in s70-m0001, s70-m0002
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 579470 | 48221 | 0 |
| drafter | 22 | 1122995 | 287065 | 0 |
| fact_extractor | 3 | 290620 | 10451 | 0 |
| fact_matcher | 3 | 4777 | 871 | 0 |
| instruction_writer | 3 | 3929 | 464 | 0 |
| issue_solo_verifier | 20 | 366279 | 8909 | 0 |
| issue_verifier | 14 | 1268811 | 11930 | 0 |
| judge | 23 | 209659 | 20977 | 0 |
| ledger_writer | 3 | 14145 | 39318 | 0 |
| rubric_writer | 3 | 21096 | 5963 | 0 |
| solver | 610 | 15985903 | 484407 | 8 |
