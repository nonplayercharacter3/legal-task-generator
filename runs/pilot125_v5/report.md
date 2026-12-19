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
| qwen3-small | 3 | 0.00: 1, 0.33: 2 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s125-m0001 | accepted | train | qwen3-small 0.33 |  |
| s125-m0002 | accepted | train | qwen3-small 0.33 |  |
| s125-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: orthopedic implants (1), medical imaging equipment (1), event furniture rental (1)
- Agreement types: stock purchase agreement (1), software license agreement (1), asset purchase agreement (1)
- Issue types: defined_term_inconsistency (2), change_of_control_consent (2), missing_assignment_restriction (2), expired_notice_window (2), uncapped_indemnity (2), liability_cap_carveout (2), governing_law_mismatch (1), survival_gap (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 595076 | 50582 | 0 |
| drafter | 24 | 1297035 | 295970 | 0 |
| fact_extractor | 3 | 295198 | 11463 | 0 |
| fact_matcher | 3 | 6551 | 945 | 0 |
| instruction_writer | 3 | 3958 | 433 | 0 |
| issue_solo_verifier | 16 | 249287 | 7892 | 0 |
| issue_verifier | 16 | 1494631 | 13648 | 0 |
| judge | 32 | 254688 | 26552 | 4 |
| ledger_writer | 3 | 15791 | 48020 | 0 |
| rubric_writer | 3 | 24770 | 7459 | 0 |
| solver | 1006 | 21619255 | 754861 | 38 |
