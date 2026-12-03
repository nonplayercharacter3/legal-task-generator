# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 1, 0.67: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s86-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s86-m0002 | accepted | train | qwen3-small 0.67 |  |
| s86-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F5", "key": "Order of precedence", "filename": "stock_purchase_agreement.md", "ledger": "Buyer-Seller side letters and amendments, then t |

## Variety

- Industries: concert promotion (1), seed genetics (1), commercial bakery (1)
- Agreement types: distribution agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: expired_notice_window (3), missing_assignment_restriction (2), uncapped_indemnity (2), survival_gap (2), auto_renewal (1), exclusivity_scope (1), defined_term_inconsistency (1), change_of_control_consent (1), governing_law_mismatch (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 325834 | 30819 | 0 |
| drafter | 7 | 344197 | 90164 | 0 |
| fact_extractor | 3 | 251750 | 9289 | 0 |
| fact_matcher | 4 | 5820 | 1158 | 0 |
| instruction_writer | 2 | 2607 | 299 | 0 |
| issue_solo_verifier | 10 | 145669 | 4933 | 0 |
| issue_verifier | 9 | 682468 | 8663 | 0 |
| judge | 14 | 114098 | 12828 | 0 |
| ledger_writer | 1 | 5298 | 17487 | 0 |
| rubric_writer | 2 | 14340 | 4342 | 0 |
| solver | 277 | 6083608 | 213379 | 0 |
