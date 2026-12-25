# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 1 | 2 | 0 |
| leak_check | 1 | 1 | 0 | 0 |
| rubric_trace | 1 | 1 | 0 | 0 |
| rubric_tests | 1 | 1 | 0 | 0 |
| decontamination | 1 | 1 | 0 | 0 |
| solver_check | 1 | 0 | 0 | 1 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**1 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s531-m0001 | accepted (label pending) | train |  |  |
| s531-m0002 | rejected at issue_check |  |  | missing: ["I5"] |
| s531-m0003 | rejected at issue_check |  |  | missing: ["I3"] |

## Variety

- Industries: data center cooling (1), event furniture rental (1), commercial laundry services (1)
- Agreement types: stock purchase agreement (2), distribution agreement (1)
- Issue types: expired_notice_window (3), missing_assignment_restriction (2), defined_term_inconsistency (2), uncapped_indemnity (2), change_of_control_consent (2), survival_gap (2), liability_cap_carveout (2), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 165620 | 14333 | 0 |
| drafter | 20 | 961709 | 260807 | 0 |
| fact_extractor | 3 | 257834 | 9677 | 0 |
| fact_matcher | 3 | 5656 | 597 | 0 |
| instruction_writer | 1 | 1344 | 151 | 0 |
| issue_solo_verifier | 18 | 337068 | 8373 | 0 |
| issue_verifier | 16 | 1297365 | 16390 | 0 |
| judge | 3 | 21440 | 2119 | 0 |
| ledger_writer | 3 | 15901 | 53479 | 0 |
| rubric_writer | 1 | 7143 | 2343 | 0 |
