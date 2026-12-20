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
| s135-m0001 | accepted (label pending) | train |  |  |
| s135-m0002 | accepted (label pending) | train |  |  |
| s135-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: elevator maintenance (1), data center cooling (1), organic dairy (1)
- Agreement types: stock purchase agreement (1), master services agreement (1), supply agreement (1)
- Issue types: missing_assignment_restriction (3), change_of_control_consent (2), liability_cap_carveout (2), expired_notice_window (2), uncapped_indemnity (2), defined_term_inconsistency (1), survival_gap (1), auto_renewal (1), governing_law_mismatch (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 517522 | 50860 | 0 |
| drafter | 15 | 735144 | 185171 | 0 |
| fact_extractor | 3 | 258174 | 10211 | 0 |
| fact_matcher | 2 | 3070 | 271 | 0 |
| instruction_writer | 3 | 3923 | 443 | 0 |
| issue_solo_verifier | 20 | 312513 | 9109 | 0 |
| issue_verifier | 16 | 1287165 | 13877 | 0 |
| judge | 9 | 73700 | 7051 | 0 |
| ledger_writer | 1 | 5282 | 15374 | 0 |
| rubric_writer | 3 | 23237 | 7406 | 0 |
