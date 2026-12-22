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
| s147-m0001 | accepted (label pending) | train |  |  |
| s147-m0002 | accepted (label pending) | train |  |  |
| s147-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: organic dairy (1), precision agriculture drones (1), pet food manufacturing (1)
- Agreement types: software license agreement (2), master services agreement (1)
- Issue types: expired_notice_window (2), governing_law_mismatch (2), liability_cap_carveout (2), missing_assignment_restriction (2), auto_renewal (1), defined_term_inconsistency (1), uncapped_indemnity (1), exclusivity_scope (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 513752 | 49768 | 0 |
| drafter | 23 | 1004374 | 256387 | 0 |
| fact_extractor | 3 | 259242 | 11492 | 0 |
| fact_matcher | 3 | 4544 | 672 | 0 |
| instruction_writer | 3 | 3936 | 454 | 0 |
| issue_solo_verifier | 16 | 211857 | 7204 | 0 |
| issue_verifier | 13 | 1044446 | 12540 | 0 |
| judge | 9 | 67957 | 6550 | 0 |
| ledger_writer | 3 | 15424 | 32488 | 0 |
| rubric_writer | 3 | 21374 | 7383 | 0 |
