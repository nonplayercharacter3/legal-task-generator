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
| s76-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s76-m0002 | accepted | train | qwen3-small 0.67 |  |
| s76-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F4", "key": "Annual License Fee", "filename": "license_agreement_amendment_no1.md", "ledger": "$412,000", "document": "$412,000 for the C |

## Variety

- Industries: dental clinics (1), precision agriculture drones (1), regional airline catering (1)
- Agreement types: distribution agreement (1), asset purchase agreement (1), software license agreement (1)
- Issue types: expired_notice_window (2), missing_assignment_restriction (2), exclusivity_scope (2), uncapped_indemnity (1), survival_gap (1), liability_cap_carveout (1), governing_law_mismatch (1), defined_term_inconsistency (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 411612 | 29601 | 0 |
| drafter | 25 | 1426374 | 314265 | 0 |
| fact_extractor | 3 | 319087 | 11403 | 0 |
| fact_matcher | 2 | 2753 | 308 | 0 |
| instruction_writer | 2 | 2612 | 296 | 0 |
| issue_solo_verifier | 8 | 152124 | 3706 | 0 |
| issue_verifier | 8 | 780451 | 7671 | 0 |
| judge | 16 | 135098 | 15378 | 0 |
| ledger_writer | 4 | 19778 | 44905 | 0 |
| rubric_writer | 2 | 13701 | 4241 | 0 |
| solver | 422 | 10536379 | 342838 | 2 |
