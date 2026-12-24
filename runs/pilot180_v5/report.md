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
| s180-m0001 | accepted (label pending) | test |  |  |
| s180-m0002 | accepted (label pending) | train |  |  |
| s180-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: solar panel installation (1), water treatment chemicals (1), cold chain logistics (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: governing_law_mismatch (3), expired_notice_window (2), defined_term_inconsistency (2), missing_assignment_restriction (2), change_of_control_consent (2), uncapped_indemnity (2), exclusivity_scope (1), liability_cap_carveout (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 737520 | 49952 | 0 |
| drafter | 30 | 1960932 | 372063 | 0 |
| fact_extractor | 3 | 371975 | 11677 | 0 |
| fact_matcher | 2 | 5345 | 821 | 0 |
| instruction_writer | 3 | 3927 | 561 | 0 |
| issue_solo_verifier | 22 | 400260 | 9266 | 0 |
| issue_verifier | 16 | 1860024 | 14662 | 0 |
| judge | 9 | 70304 | 6869 | 0 |
| ledger_writer | 3 | 15814 | 54636 | 0 |
| rubric_writer | 3 | 24906 | 8465 | 0 |
