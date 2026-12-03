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
| s88-m0001 | accepted (label pending) | dev |  |  |
| s88-m0002 | accepted (label pending) | train |  |  |
| s88-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: precision agriculture drones (1), cold chain logistics (1), pet food manufacturing (1)
- Agreement types: stock purchase agreement (1), software license agreement (1), supply agreement (1)
- Issue types: missing_assignment_restriction (2), governing_law_mismatch (2), change_of_control_consent (2), defined_term_inconsistency (1), survival_gap (1), auto_renewal (1), expired_notice_window (1), liability_cap_carveout (1), uncapped_indemnity (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 582614 | 39438 | 0 |
| drafter | 23 | 1193437 | 293586 | 0 |
| fact_extractor | 3 | 292122 | 10050 | 0 |
| fact_matcher | 3 | 4196 | 664 | 0 |
| instruction_writer | 3 | 3919 | 433 | 0 |
| issue_solo_verifier | 18 | 288696 | 8773 | 0 |
| issue_verifier | 13 | 1169271 | 12599 | 0 |
| judge | 9 | 59741 | 6906 | 0 |
| ledger_writer | 3 | 15540 | 41975 | 0 |
| rubric_writer | 3 | 22162 | 7645 | 0 |
