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
| qwen3-small | 2 | 0.00: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s72-m0001 | accepted | train | qwen3-small 1.00 |  |
| s72-m0002 | rejected at issue_check |  |  | missing: ["I6"] |
| s72-m0003 | accepted (unsolved) | dev | qwen3-small 0.00 |  |

## Variety

- Industries: pet food manufacturing (1), dental clinics (1), medical imaging equipment (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: defined_term_inconsistency (3), uncapped_indemnity (3), expired_notice_window (3), survival_gap (2), missing_assignment_restriction (2), change_of_control_consent (2), liability_cap_carveout (1), governing_law_mismatch (1)
- Party names used in more than one matter: dr in s72-m0001, s72-m0003
- Identical issue sets: change_of_control_consent + defined_term_inconsistency + expired_notice_window + missing_assignment_restriction + survival_gap + uncapped_indemnity (2)

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 392764 | 30149 | 0 |
| drafter | 24 | 1477241 | 328490 | 0 |
| fact_extractor | 3 | 328188 | 10501 | 0 |
| fact_matcher | 3 | 5401 | 967 | 0 |
| instruction_writer | 2 | 2634 | 283 | 0 |
| issue_solo_verifier | 20 | 394854 | 9570 | 0 |
| issue_verifier | 17 | 1745730 | 15550 | 0 |
| judge | 14 | 141443 | 12664 | 0 |
| ledger_writer | 3 | 15215 | 66278 | 0 |
| rubric_writer | 2 | 16291 | 4780 | 0 |
| solver | 317 | 8022205 | 351832 | 0 |
