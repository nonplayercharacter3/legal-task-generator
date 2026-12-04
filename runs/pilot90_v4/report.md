# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 1 | 1 | 0 |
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
| s90-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s90-m0002 | rejected at issue_check |  |  | missing: ["I5"] |
| s90-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F7", "key": "Order of precedence", "filename": "distribution_agreement.md", "ledger": "Amendments, Distribution Agreement, Data Processin |

## Variety

- Industries: battery recycling (1), data center cooling (1), veterinary diagnostics (1)
- Agreement types: software license agreement (1), stock purchase agreement (1), distribution agreement (1)
- Issue types: change_of_control_consent (2), governing_law_mismatch (2), uncapped_indemnity (2), defined_term_inconsistency (2), liability_cap_carveout (1), expired_notice_window (1), missing_assignment_restriction (1), survival_gap (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 146942 | 15074 | 0 |
| drafter | 24 | 1405010 | 308006 | 0 |
| fact_extractor | 3 | 309705 | 10154 | 0 |
| fact_matcher | 4 | 6510 | 1472 | 0 |
| instruction_writer | 1 | 1306 | 139 | 0 |
| issue_solo_verifier | 14 | 271747 | 6274 | 0 |
| issue_verifier | 9 | 925985 | 8591 | 0 |
| judge | 7 | 66940 | 7103 | 0 |
| ledger_writer | 4 | 20988 | 56760 | 0 |
| rubric_writer | 1 | 6703 | 2344 | 0 |
| solver | 143 | 2597387 | 105311 | 11 |
