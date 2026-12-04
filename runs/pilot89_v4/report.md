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
| qwen3-small | 3 | 0.00: 2, 1.00: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s89-m0001 | accepted | test | qwen3-small 1.00 |  |
| s89-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s89-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: marine shipping (1), architectural glass (1), industrial textiles (1)
- Agreement types: stock purchase agreement (3)
- Issue types: defined_term_inconsistency (3), missing_assignment_restriction (3), survival_gap (2), change_of_control_consent (2), expired_notice_window (2), uncapped_indemnity (2), governing_law_mismatch (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 195448 | 19100 | 0 |
| fact_extractor | 1 | 95433 | 2995 | 0 |
| fact_matcher | 1 | 1333 | 95 | 0 |
| instruction_writer | 1 | 1322 | 151 | 0 |
| issue_solo_verifier | 6 | 104868 | 3429 | 0 |
| issue_verifier | 6 | 540630 | 6297 | 0 |
| judge | 15 | 149943 | 18977 | 0 |
| rubric_writer | 1 | 8698 | 2738 | 0 |
| solver | 499 | 14008278 | 533927 | 4 |
