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
| s93-m0001 | accepted | train | qwen3-small 0.33 |  |
| s93-m0002 | accepted | test | qwen3-small 0.67 |  |
| s93-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: event furniture rental (1), craft brewing (1), specialty pharmaceuticals (1)
- Agreement types: asset purchase agreement (1), master services agreement (1), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (3), governing_law_mismatch (2), change_of_control_consent (2), liability_cap_carveout (2), survival_gap (2), uncapped_indemnity (2), expired_notice_window (1), auto_renewal (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 556746 | 52536 | 0 |
| drafter | 21 | 978869 | 277772 | 0 |
| fact_extractor | 3 | 276066 | 9530 | 0 |
| fact_matcher | 4 | 5917 | 1533 | 0 |
| instruction_writer | 3 | 3930 | 442 | 0 |
| issue_solo_verifier | 20 | 334507 | 8955 | 0 |
| issue_verifier | 16 | 1369250 | 15113 | 0 |
| judge | 24 | 224048 | 24805 | 0 |
| ledger_writer | 5 | 26428 | 79074 | 0 |
| rubric_writer | 3 | 23613 | 7773 | 0 |
| solver | 602 | 15308128 | 680067 | 10 |
