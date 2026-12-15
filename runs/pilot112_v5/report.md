# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 2 | 1 | 0 |
| consistency | 2 | 1 | 1 | 0 |
| issue_check | 1 | 1 | 0 | 0 |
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
| s112-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F9", "key": "SPA definition of Business IP", "filename": "stock_purchase_agreement_executed.md", "ledger": "IP owned by Seller or its Aff |
| s112-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s112-m0003 | rejected at ledger_schema |  |  | errors: ["issue I1 contradicts F5 inside D1, the document that states it; a contradiction needs the fact stated in a different document, otherwise leave it out" |

## Variety

- Industries: data center cooling (1), video game publishing (1), outdoor apparel (1)
- Agreement types: stock purchase agreement (1), distribution agreement (1), asset purchase agreement (1)
- Issue types: change_of_control_consent (2), expired_notice_window (2), defined_term_inconsistency (2), missing_assignment_restriction (2), liability_cap_carveout (2), survival_gap (1), uncapped_indemnity (1), governing_law_mismatch (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 238084 | 12050 | 0 |
| drafter | 16 | 871530 | 213053 | 0 |
| fact_extractor | 2 | 208505 | 7820 | 0 |
| fact_matcher | 3 | 5578 | 1265 | 0 |
| instruction_writer | 1 | 1301 | 144 | 0 |
| issue_solo_verifier | 4 | 65514 | 1723 | 0 |
| issue_verifier | 4 | 453195 | 3109 | 0 |
| judge | 9 | 78479 | 8113 | 0 |
| ledger_writer | 5 | 26314 | 69021 | 0 |
| rubric_writer | 1 | 7230 | 2192 | 0 |
| solver | 316 | 8131571 | 239188 | 7 |
