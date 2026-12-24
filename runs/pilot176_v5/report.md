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
| s176-m0001 | accepted (label pending) | train |  |  |
| s176-m0002 | accepted (label pending) | dev |  |  |
| s176-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: precision agriculture drones (1), organic dairy (1), solar panel installation (1)
- Agreement types: asset purchase agreement (1), master services agreement (1), distribution agreement (1)
- Issue types: liability_cap_carveout (3), change_of_control_consent (2), uncapped_indemnity (2), governing_law_mismatch (2), expired_notice_window (2), exclusivity_scope (2), missing_assignment_restriction (2), defined_term_inconsistency (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 579872 | 51552 | 0 |
| drafter | 25 | 1311064 | 292726 | 0 |
| fact_extractor | 3 | 290556 | 11417 | 0 |
| fact_matcher | 3 | 4856 | 722 | 0 |
| instruction_writer | 3 | 3929 | 456 | 0 |
| issue_solo_verifier | 24 | 402557 | 11314 | 0 |
| issue_verifier | 17 | 1539758 | 15891 | 0 |
| judge | 9 | 74337 | 7437 | 0 |
| ledger_writer | 4 | 21207 | 69795 | 0 |
| rubric_writer | 3 | 24271 | 8251 | 0 |
