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
| s118-m0001 | accepted (label pending) | train |  |  |
| s118-m0002 | accepted (label pending) | train |  |  |
| s118-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: elevator maintenance (1), organic dairy (1), event furniture rental (1)
- Agreement types: stock purchase agreement (2), master services agreement (1)
- Issue types: governing_law_mismatch (3), defined_term_inconsistency (3), missing_assignment_restriction (2), liability_cap_carveout (1), survival_gap (1), uncapped_indemnity (1), change_of_control_consent (1), auto_renewal (1), expired_notice_window (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 553550 | 45919 | 0 |
| drafter | 21 | 1049391 | 271079 | 0 |
| fact_extractor | 3 | 276042 | 10338 | 0 |
| fact_matcher | 2 | 3535 | 445 | 0 |
| instruction_writer | 3 | 3966 | 539 | 0 |
| issue_solo_verifier | 20 | 353477 | 8608 | 0 |
| issue_verifier | 15 | 1296782 | 12193 | 0 |
| judge | 9 | 68923 | 7132 | 0 |
| ledger_writer | 3 | 15635 | 46236 | 0 |
| rubric_writer | 3 | 24360 | 7894 | 0 |
