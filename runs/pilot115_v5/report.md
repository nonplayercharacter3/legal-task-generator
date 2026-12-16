# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 2 | 1 | 0 |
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
| s115-m0001 | rejected at leak_check |  |  | hits: [{"issue": "I5", "phrase": "Street Date Protocol", "in": "side_letter_street_date_protocol.md"}] |
| s115-m0002 | accepted (label pending) | train |  |  |
| s115-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: video game publishing (1), regional airline catering (1), seed genetics (1)
- Agreement types: stock purchase agreement (2), distribution agreement (1)
- Issue types: missing_assignment_restriction (3), defined_term_inconsistency (2), uncapped_indemnity (2), liability_cap_carveout (2), expired_notice_window (2), auto_renewal (1), exclusivity_scope (1), change_of_control_consent (1), governing_law_mismatch (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 412016 | 34043 | 0 |
| drafter | 23 | 1428160 | 290026 | 0 |
| fact_extractor | 3 | 293386 | 10880 | 0 |
| fact_matcher | 2 | 3167 | 290 | 0 |
| instruction_writer | 3 | 3938 | 443 | 0 |
| issue_solo_verifier | 18 | 308348 | 7632 | 0 |
| issue_verifier | 16 | 1482732 | 13688 | 0 |
| judge | 6 | 45658 | 4944 | 0 |
| ledger_writer | 4 | 21215 | 61474 | 0 |
| rubric_writer | 2 | 15759 | 5216 | 0 |
