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
| s156-m0001 | rejected at issue_check |  |  | missing: ["I6"] |
| s156-m0002 | rejected at issue_check |  |  | missing: ["I3"] |
| s156-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: battery recycling (1), independent film distribution (1), outdoor apparel (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), distribution agreement (1)
- Issue types: missing_assignment_restriction (2), expired_notice_window (2), change_of_control_consent (2), liability_cap_carveout (2), auto_renewal (2), defined_term_inconsistency (2), uncapped_indemnity (1), governing_law_mismatch (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 157786 | 15389 | 0 |
| drafter | 25 | 1210294 | 280565 | 0 |
| fact_extractor | 3 | 281673 | 12258 | 0 |
| fact_matcher | 3 | 5672 | 959 | 0 |
| instruction_writer | 1 | 1311 | 154 | 0 |
| issue_solo_verifier | 18 | 245890 | 9619 | 0 |
| issue_verifier | 15 | 1292588 | 13322 | 0 |
| judge | 3 | 22771 | 2475 | 0 |
| ledger_writer | 1 | 5238 | 15932 | 0 |
| rubric_writer | 1 | 7727 | 3143 | 0 |
