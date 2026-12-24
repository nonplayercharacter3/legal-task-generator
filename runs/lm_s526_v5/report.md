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
| solver_check | 3 | 0 | 0 | 3 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**3 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s526-m0001 | accepted (label pending) | train |  |  |
| s526-m0002 | accepted (label pending) | train |  |  |
| s526-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: solar panel installation (1), regional airline catering (1), boutique hotels (1)
- Agreement types: stock purchase agreement (2), software license agreement (1)
- Issue types: liability_cap_carveout (2), uncapped_indemnity (2), change_of_control_consent (2), expired_notice_window (2), governing_law_mismatch (2), survival_gap (1), defined_term_inconsistency (1), auto_renewal (1), exclusivity_scope (1), missing_assignment_restriction (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 687918 | 41235 | 0 |
| drafter | 29 | 1753976 | 347932 | 0 |
| fact_extractor | 3 | 347215 | 13073 | 0 |
| fact_matcher | 2 | 3959 | 573 | 0 |
| instruction_writer | 3 | 4021 | 442 | 0 |
| issue_solo_verifier | 16 | 253975 | 7748 | 0 |
| issue_verifier | 15 | 1599056 | 14708 | 0 |
| judge | 9 | 64435 | 7348 | 0 |
| ledger_writer | 4 | 21243 | 74221 | 0 |
| rubric_writer | 3 | 24461 | 8715 | 0 |
