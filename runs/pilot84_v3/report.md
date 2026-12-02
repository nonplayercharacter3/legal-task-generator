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
| s84-m0001 | accepted (label pending) | train |  |  |
| s84-m0002 | accepted (label pending) | train |  |  |
| s84-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: outdoor apparel (1), event furniture rental (1), veterinary diagnostics (1)
- Agreement types: master services agreement (1), software license agreement (1), stock purchase agreement (1)
- Issue types: governing_law_mismatch (2), change_of_control_consent (2), expired_notice_window (2), uncapped_indemnity (2), liability_cap_carveout (2), defined_term_inconsistency (2), missing_assignment_restriction (2), auto_renewal (1), exclusivity_scope (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 503828 | 45651 | 0 |
| drafter | 14 | 673985 | 172338 | 0 |
| fact_extractor | 3 | 248701 | 9753 | 0 |
| fact_matcher | 3 | 4506 | 672 | 0 |
| instruction_writer | 3 | 3910 | 457 | 0 |
| issue_solo_verifier | 20 | 328388 | 8635 | 0 |
| issue_verifier | 17 | 1319854 | 14257 | 0 |
| judge | 9 | 68262 | 7248 | 0 |
| ledger_writer | 1 | 5301 | 22056 | 0 |
| rubric_writer | 3 | 24127 | 7773 | 0 |
