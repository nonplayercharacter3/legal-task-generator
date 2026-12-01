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
| s79-m0001 | accepted (label pending) | train |  |  |
| s79-m0002 | accepted (label pending) | train |  |  |
| s79-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: solar panel installation (1), architectural glass (1), pet food manufacturing (1)
- Agreement types: stock purchase agreement (2), supply agreement (1)
- Issue types: missing_assignment_restriction (3), liability_cap_carveout (3), governing_law_mismatch (2), uncapped_indemnity (2), expired_notice_window (2), survival_gap (1), defined_term_inconsistency (1), change_of_control_consent (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 544982 | 47604 | 0 |
| drafter | 21 | 1265209 | 271811 | 0 |
| fact_extractor | 3 | 268768 | 9549 | 0 |
| fact_matcher | 3 | 5796 | 1186 | 0 |
| instruction_writer | 3 | 3899 | 436 | 0 |
| issue_solo_verifier | 20 | 360827 | 9356 | 0 |
| issue_verifier | 17 | 1444188 | 15516 | 0 |
| judge | 9 | 69056 | 8222 | 0 |
| ledger_writer | 3 | 15910 | 49530 | 0 |
| rubric_writer | 3 | 23074 | 7202 | 0 |
