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
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s180-m0001 | accepted | test | qwen3-small 0.33 |  |
| s180-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s180-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: solar panel installation (1), water treatment chemicals (1), cold chain logistics (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: governing_law_mismatch (3), expired_notice_window (2), defined_term_inconsistency (2), missing_assignment_restriction (2), change_of_control_consent (2), uncapped_indemnity (2), exclusivity_scope (1), liability_cap_carveout (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 737520 | 49952 | 0 |
| drafter | 30 | 1960932 | 372063 | 0 |
| fact_extractor | 3 | 371975 | 11677 | 0 |
| fact_matcher | 2 | 5345 | 821 | 0 |
| instruction_writer | 3 | 3927 | 561 | 0 |
| issue_solo_verifier | 22 | 400260 | 9266 | 0 |
| issue_verifier | 16 | 1860024 | 14662 | 0 |
| judge | 21 | 200271 | 20846 | 0 |
| ledger_writer | 3 | 15814 | 54636 | 0 |
| rubric_writer | 3 | 24906 | 8465 | 0 |
| solver | 532 | 15279056 | 320696 | 0 |
