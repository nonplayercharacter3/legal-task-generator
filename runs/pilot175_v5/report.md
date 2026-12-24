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
| s175-m0001 | rejected at issue_check |  |  | missing: ["I4"] |
| s175-m0002 | accepted (label pending) | train |  |  |
| s175-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: medical imaging equipment (1), specialty pharmaceuticals (1), elevator maintenance (1)
- Agreement types: asset purchase agreement (1), software license agreement (1), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (2), uncapped_indemnity (2), liability_cap_carveout (2), expired_notice_window (2), governing_law_mismatch (1), change_of_control_consent (1), survival_gap (1), exclusivity_scope (1), auto_renewal (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 401194 | 33264 | 0 |
| drafter | 24 | 1375667 | 301631 | 0 |
| fact_extractor | 3 | 303239 | 10153 | 0 |
| fact_matcher | 3 | 5133 | 566 | 0 |
| instruction_writer | 2 | 2602 | 299 | 0 |
| issue_solo_verifier | 20 | 391605 | 10536 | 0 |
| issue_verifier | 14 | 1327414 | 12492 | 0 |
| judge | 6 | 45942 | 4233 | 0 |
| ledger_writer | 3 | 15620 | 53054 | 0 |
| rubric_writer | 2 | 14510 | 4518 | 0 |
