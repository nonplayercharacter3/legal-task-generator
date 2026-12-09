# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 1 | 1 | 0 |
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
| s103-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F2", "key": "MSA governing law", "filename": "term_sheet.md", "ledger": "State of New York", "document": "the laws of the State of New Yo |
| s103-m0002 | rejected at issue_check |  |  | missing: ["I3"] |
| s103-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: marine shipping (1), commercial bakery (1), elevator maintenance (1)
- Agreement types: master services agreement (1), distribution agreement (1), supply agreement (1)
- Issue types: liability_cap_carveout (2), expired_notice_window (2), exclusivity_scope (2), change_of_control_consent (2), uncapped_indemnity (1), missing_assignment_restriction (1), governing_law_mismatch (1), defined_term_inconsistency (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 210486 | 15876 | 0 |
| drafter | 23 | 1060534 | 275363 | 0 |
| fact_extractor | 3 | 272720 | 12472 | 0 |
| fact_matcher | 4 | 6528 | 904 | 0 |
| instruction_writer | 1 | 1306 | 136 | 0 |
| issue_solo_verifier | 14 | 199425 | 6350 | 0 |
| issue_verifier | 9 | 741547 | 7020 | 0 |
| judge | 3 | 22298 | 2281 | 0 |
| ledger_writer | 5 | 26187 | 66283 | 0 |
| rubric_writer | 1 | 7257 | 2393 | 0 |
