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
| s105-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s105-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s105-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F7", "key": "Order of precedence among transaction documents", "filename": "asset_purchase_agreement.md", "ledger": "APA prevails, except |

## Variety

- Industries: orthopedic implants (1), veterinary diagnostics (1), dental clinics (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: change_of_control_consent (2), defined_term_inconsistency (2), survival_gap (2), expired_notice_window (2), liability_cap_carveout (2), missing_assignment_restriction (1), uncapped_indemnity (1), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 488310 | 30451 | 0 |
| drafter | 25 | 1514443 | 334207 | 0 |
| fact_extractor | 3 | 338033 | 11117 | 0 |
| fact_matcher | 4 | 5597 | 1037 | 0 |
| instruction_writer | 2 | 2646 | 286 | 0 |
| issue_solo_verifier | 12 | 254090 | 6196 | 0 |
| issue_verifier | 9 | 1052415 | 8445 | 0 |
| judge | 14 | 125908 | 14219 | 0 |
| ledger_writer | 2 | 10344 | 41599 | 0 |
| rubric_writer | 2 | 15463 | 4761 | 0 |
| solver | 352 | 10405225 | 276893 | 0 |
