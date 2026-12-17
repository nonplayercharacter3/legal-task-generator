# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s116-m0001 | accepted | train | qwen3-small 0.33 |  |
| s116-m0002 | accepted | train | qwen3-small 0.33 |  |
| s116-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: outdoor apparel (1), architectural glass (1), school bus operations (1)
- Agreement types: stock purchase agreement (3)
- Issue types: uncapped_indemnity (3), change_of_control_consent (3), liability_cap_carveout (3), expired_notice_window (2), survival_gap (2), defined_term_inconsistency (2), governing_law_mismatch (2), missing_assignment_restriction (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 498032 | 32298 | 0 |
| drafter | 19 | 1280189 | 252871 | 0 |
| fact_extractor | 2 | 249814 | 7670 | 0 |
| fact_matcher | 2 | 3101 | 273 | 0 |
| instruction_writer | 2 | 2595 | 284 | 0 |
| issue_solo_verifier | 14 | 288577 | 6547 | 0 |
| issue_verifier | 12 | 1400994 | 12524 | 0 |
| judge | 36 | 251581 | 32858 | 10 |
| rubric_writer | 2 | 17491 | 5629 | 0 |
| solver | 1152 | 27078605 | 926269 | 12 |
