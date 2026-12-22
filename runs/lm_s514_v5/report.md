# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 2 | 1 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 0 | 0 | 2 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**2 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s514-m0001 | accepted (label pending) | train |  |  |
| s514-m0002 | rejected at issue_check |  |  | missing: ["I3"] |
| s514-m0003 | accepted (label pending) | dev |  |  |

## Variety

- Industries: dental clinics (1), organic dairy (1), used car auctions (1)
- Agreement types: stock purchase agreement (2), master services agreement (1)
- Issue types: governing_law_mismatch (3), missing_assignment_restriction (3), change_of_control_consent (3), liability_cap_carveout (2), expired_notice_window (2), uncapped_indemnity (2), survival_gap (2), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 432202 | 36597 | 0 |
| drafter | 24 | 1300951 | 305186 | 0 |
| fact_extractor | 3 | 298071 | 10781 | 0 |
| fact_matcher | 3 | 5239 | 791 | 0 |
| instruction_writer | 2 | 2715 | 315 | 0 |
| issue_solo_verifier | 20 | 334130 | 9037 | 0 |
| issue_verifier | 17 | 1598487 | 15553 | 0 |
| judge | 18 | 50729 | 5271 | 12 |
| ledger_writer | 6 | 32409 | 115275 | 0 |
| rubric_writer | 2 | 16431 | 6513 | 0 |
| solver | 30 | 22097 | 3579 | 0 |
