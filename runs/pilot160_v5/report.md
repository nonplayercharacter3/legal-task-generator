# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s160-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s160-m0002 | accepted | train | qwen3-small 1.00 |  |
| s160-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: cold chain logistics (1), dental clinics (1), elevator maintenance (1)
- Agreement types: supply agreement (1), master services agreement (1), stock purchase agreement (1)
- Issue types: change_of_control_consent (3), exclusivity_scope (2), expired_notice_window (2), governing_law_mismatch (2), missing_assignment_restriction (2), liability_cap_carveout (2), defined_term_inconsistency (1), uncapped_indemnity (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 236156 | 18524 | 0 |
| drafter | 9 | 567553 | 116963 | 0 |
| fact_extractor | 1 | 118139 | 3996 | 0 |
| fact_matcher | 1 | 1439 | 119 | 0 |
| instruction_writer | 1 | 1305 | 141 | 0 |
| issue_solo_verifier | 6 | 124090 | 2881 | 0 |
| issue_verifier | 6 | 663533 | 5167 | 0 |
| judge | 26 | 250675 | 24752 | 3 |
| rubric_writer | 1 | 8523 | 2932 | 0 |
| solver | 628 | 18509623 | 575276 | 20 |
