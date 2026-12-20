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
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s133-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s133-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s133-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F9", "key": "Facilities", "filename": "bill_of_sale.md", "ledger": "catering kitchens at Medford, Eugene and Redding airports", "document |

## Variety

- Industries: architectural glass (1), concert promotion (1), regional airline catering (1)
- Agreement types: distribution agreement (1), stock purchase agreement (1), asset purchase agreement (1)
- Issue types: expired_notice_window (2), missing_assignment_restriction (2), defined_term_inconsistency (2), change_of_control_consent (2), uncapped_indemnity (2), governing_law_mismatch (1), liability_cap_carveout (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 433800 | 32768 | 0 |
| drafter | 28 | 1773411 | 351474 | 0 |
| fact_extractor | 3 | 351744 | 13425 | 0 |
| fact_matcher | 4 | 6685 | 1032 | 0 |
| instruction_writer | 2 | 2628 | 287 | 0 |
| issue_solo_verifier | 10 | 182087 | 5245 | 0 |
| issue_verifier | 8 | 818467 | 7827 | 0 |
| judge | 29 | 266407 | 26469 | 2 |
| ledger_writer | 3 | 15649 | 49299 | 0 |
| rubric_writer | 2 | 15409 | 5559 | 0 |
| solver | 535 | 14041877 | 368710 | 17 |
