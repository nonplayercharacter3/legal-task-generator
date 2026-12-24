# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 1 | 2 | 0 |
| leak_check | 1 | 1 | 0 | 0 |
| rubric_trace | 1 | 1 | 0 | 0 |
| rubric_tests | 1 | 1 | 0 | 0 |
| decontamination | 1 | 1 | 0 | 0 |
| solver_check | 1 | 1 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s168-m0001 | rejected at issue_check |  |  | missing: ["I3"] |
| s168-m0002 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s168-m0003 | rejected at issue_check |  |  | missing: ["I2"] |

## Variety

- Industries: industrial textiles (1), craft brewing (1), boutique hotels (1)
- Agreement types: supply agreement (1), stock purchase agreement (1), software license agreement (1)
- Issue types: defined_term_inconsistency (3), liability_cap_carveout (2), governing_law_mismatch (2), change_of_control_consent (2), uncapped_indemnity (2), missing_assignment_restriction (2), auto_renewal (1), expired_notice_window (1), survival_gap (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 266282 | 20069 | 0 |
| drafter | 27 | 1598460 | 332943 | 0 |
| fact_extractor | 3 | 332983 | 11576 | 0 |
| fact_matcher | 2 | 5356 | 1004 | 0 |
| instruction_writer | 1 | 1319 | 139 | 0 |
| issue_solo_verifier | 22 | 386135 | 10670 | 0 |
| issue_verifier | 17 | 1764414 | 14700 | 0 |
| judge | 9 | 82490 | 9513 | 0 |
| ledger_writer | 1 | 5215 | 18089 | 0 |
| rubric_writer | 1 | 9755 | 2645 | 0 |
| solver | 288 | 7979241 | 170911 | 10 |
