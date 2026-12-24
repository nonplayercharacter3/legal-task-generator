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
| s517-m0001 | accepted (label pending) | train |  |  |
| s517-m0002 | rejected at issue_check |  |  | missing: ["I5"] |
| s517-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: orthopedic implants (1), pet food manufacturing (1), battery recycling (1)
- Agreement types: stock purchase agreement (1), distribution agreement (1), master services agreement (1)
- Issue types: defined_term_inconsistency (2), expired_notice_window (2), change_of_control_consent (2), missing_assignment_restriction (2), liability_cap_carveout (2), survival_gap (1), uncapped_indemnity (1), exclusivity_scope (1), governing_law_mismatch (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 448382 | 45906 | 0 |
| drafter | 28 | 1663956 | 344646 | 0 |
| fact_extractor | 3 | 340125 | 12443 | 0 |
| fact_matcher | 3 | 4990 | 401 | 0 |
| instruction_writer | 2 | 2678 | 386 | 0 |
| issue_solo_verifier | 18 | 310844 | 9108 | 0 |
| issue_verifier | 15 | 1575437 | 14660 | 0 |
| judge | 6 | 53577 | 4887 | 0 |
| ledger_writer | 3 | 15843 | 54719 | 0 |
| rubric_writer | 2 | 15997 | 4966 | 0 |
