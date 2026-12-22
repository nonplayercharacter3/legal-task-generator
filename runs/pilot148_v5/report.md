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
| s148-m0001 | accepted (label pending) | train |  |  |
| s148-m0002 | accepted (label pending) | test |  |  |
| s148-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: elevator maintenance (1), data center cooling (1), dental clinics (1)
- Agreement types: asset purchase agreement (2), master services agreement (1)
- Issue types: change_of_control_consent (3), expired_notice_window (3), liability_cap_carveout (2), governing_law_mismatch (2), missing_assignment_restriction (2), survival_gap (1), uncapped_indemnity (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: larchfield in s148-m0002, s148-m0003
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 734714 | 54384 | 0 |
| drafter | 29 | 1900896 | 375178 | 0 |
| fact_extractor | 3 | 370125 | 12642 | 0 |
| fact_matcher | 3 | 5140 | 680 | 0 |
| instruction_writer | 3 | 3974 | 544 | 0 |
| issue_solo_verifier | 22 | 353019 | 10517 | 0 |
| issue_verifier | 16 | 1840595 | 14878 | 0 |
| judge | 9 | 76611 | 7833 | 0 |
| ledger_writer | 3 | 15793 | 55251 | 0 |
| rubric_writer | 3 | 25470 | 8065 | 0 |
