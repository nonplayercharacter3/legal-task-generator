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
| s98-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s98-m0002 | rejected at ledger_schema |  |  | errors: ["issue I4 contradicts F10 inside D1, the document that states it; a contradiction needs the fact stated in a different document, otherwise leave it out |
| s98-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F8", "key": "Order of precedence", "filename": "stock_purchase_agreement.md", "ledger": "SPA prevails over the TSA and Disclosure Schedul |

## Variety

- Industries: veterinary diagnostics (1), water treatment chemicals (1), specialty pharmaceuticals (1)
- Agreement types: supply agreement (1), software license agreement (1), stock purchase agreement (1)
- Issue types: liability_cap_carveout (3), governing_law_mismatch (2), uncapped_indemnity (2), defined_term_inconsistency (2), missing_assignment_restriction (2), auto_renewal (1), exclusivity_scope (1), change_of_control_consent (1), survival_gap (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 258716 | 13865 | 0 |
| drafter | 16 | 910897 | 213791 | 0 |
| fact_extractor | 2 | 214367 | 6852 | 0 |
| fact_matcher | 3 | 4629 | 1425 | 0 |
| instruction_writer | 1 | 1320 | 172 | 0 |
| issue_solo_verifier | 6 | 102763 | 3427 | 0 |
| issue_verifier | 5 | 615209 | 4260 | 0 |
| judge | 7 | 70225 | 6192 | 0 |
| ledger_writer | 4 | 21066 | 64506 | 0 |
| rubric_writer | 1 | 7741 | 2465 | 0 |
| solver | 161 | 5180858 | 69368 | 0 |
