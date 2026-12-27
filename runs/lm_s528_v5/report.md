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
| s528-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s528-m0002 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s528-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: concert promotion (1), specialty pharmaceuticals (1), water treatment chemicals (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: uncapped_indemnity (3), liability_cap_carveout (3), change_of_control_consent (2), governing_law_mismatch (2), survival_gap (2), defined_term_inconsistency (1), missing_assignment_restriction (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 644090 | 51204 | 0 |
| drafter | 24 | 1457575 | 325682 | 0 |
| fact_extractor | 3 | 320867 | 12843 | 0 |
| fact_matcher | 3 | 6240 | 1039 | 0 |
| instruction_writer | 3 | 4019 | 440 | 0 |
| issue_solo_verifier | 22 | 468680 | 11313 | 0 |
| issue_verifier | 15 | 1533222 | 15245 | 0 |
| judge | 21 | 200252 | 22655 | 0 |
| ledger_writer | 3 | 15847 | 60669 | 0 |
| rubric_writer | 3 | 24689 | 8692 | 0 |
| solver | 513 | 13987124 | 471893 | 7 |
