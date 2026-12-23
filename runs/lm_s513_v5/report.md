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
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s513-m0001 | accepted | train | qwen3-small 0.33 |  |
| s513-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s513-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: pet food manufacturing (1), data center cooling (1), veterinary diagnostics (1)
- Agreement types: asset purchase agreement (1), software license agreement (1), stock purchase agreement (1)
- Issue types: expired_notice_window (3), liability_cap_carveout (3), change_of_control_consent (2), missing_assignment_restriction (2), uncapped_indemnity (2), defined_term_inconsistency (2), survival_gap (1), governing_law_mismatch (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 370829 | 19829 | 0 |
| fact_extractor | 1 | 125175 | 4732 | 0 |
| fact_matcher | 1 | 3298 | 579 | 0 |
| instruction_writer | 1 | 1358 | 148 | 0 |
| issue_solo_verifier | 8 | 169994 | 4143 | 0 |
| issue_verifier | 6 | 697036 | 6441 | 0 |
| judge | 53 | 234170 | 25751 | 31 |
| rubric_writer | 1 | 8589 | 3097 | 0 |
| solver | 659 | 17758282 | 485004 | 11 |
