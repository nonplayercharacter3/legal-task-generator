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
| s166-m0001 | accepted (label pending) | train |  |  |
| s166-m0002 | accepted (label pending) | train |  |  |
| s166-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: dental clinics (1), video game publishing (1), school bus operations (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: liability_cap_carveout (3), governing_law_mismatch (2), missing_assignment_restriction (2), change_of_control_consent (2), defined_term_inconsistency (1), uncapped_indemnity (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 713900 | 41702 | 0 |
| drafter | 19 | 1159885 | 237525 | 0 |
| fact_extractor | 3 | 363948 | 13157 | 0 |
| fact_matcher | 3 | 4801 | 616 | 0 |
| instruction_writer | 3 | 3923 | 516 | 0 |
| issue_solo_verifier | 14 | 230967 | 6093 | 0 |
| issue_verifier | 12 | 1355020 | 10328 | 0 |
| judge | 9 | 64218 | 7108 | 0 |
| ledger_writer | 1 | 5184 | 17642 | 0 |
| rubric_writer | 3 | 22590 | 7947 | 0 |
