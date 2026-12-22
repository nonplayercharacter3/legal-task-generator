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
| s143-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s143-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s143-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: event furniture rental (1), solar panel installation (1), outdoor apparel (1)
- Agreement types: asset purchase agreement (1), stock purchase agreement (1), supply agreement (1)
- Issue types: governing_law_mismatch (2), expired_notice_window (2), defined_term_inconsistency (2), change_of_control_consent (2), missing_assignment_restriction (1), uncapped_indemnity (1), liability_cap_carveout (1), survival_gap (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 734040 | 53851 | 0 |
| drafter | 30 | 1907232 | 369876 | 0 |
| fact_extractor | 3 | 370974 | 13143 | 0 |
| fact_matcher | 3 | 4871 | 482 | 0 |
| instruction_writer | 3 | 3911 | 464 | 0 |
| issue_solo_verifier | 20 | 349468 | 8957 | 0 |
| issue_verifier | 14 | 1620031 | 13543 | 0 |
| judge | 30 | 232792 | 24154 | 3 |
| ledger_writer | 4 | 21190 | 63939 | 0 |
| rubric_writer | 3 | 24424 | 7777 | 0 |
| solver | 671 | 20103706 | 547682 | 15 |
