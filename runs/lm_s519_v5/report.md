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
| qwen3-small | 3 | 0.00: 1, 0.33: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s519-m0001 | accepted | train | qwen3-small 1.00 |  |
| s519-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s519-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: video game publishing (1), school bus operations (1), architectural glass (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: governing_law_mismatch (3), survival_gap (3), expired_notice_window (2), liability_cap_carveout (2), change_of_control_consent (2), uncapped_indemnity (2), missing_assignment_restriction (2), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 706684 | 52837 | 0 |
| drafter | 28 | 1807364 | 350455 | 0 |
| fact_extractor | 3 | 354630 | 12284 | 0 |
| fact_matcher | 3 | 6081 | 888 | 0 |
| instruction_writer | 3 | 4098 | 531 | 0 |
| issue_solo_verifier | 24 | 451441 | 11159 | 0 |
| issue_verifier | 17 | 1893377 | 16385 | 0 |
| judge | 21 | 215441 | 23377 | 0 |
| ledger_writer | 3 | 16013 | 59163 | 0 |
| rubric_writer | 3 | 25888 | 8738 | 0 |
| solver | 518 | 15256332 | 503190 | 0 |
