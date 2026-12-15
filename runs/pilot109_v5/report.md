# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s109-m0001 | accepted (label pending) | dev |  |  |
| s109-m0002 | accepted (label pending) | train |  |  |
| s109-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: industrial textiles (1), commercial laundry services (1), craft brewing (1)
- Agreement types: distribution agreement (1), stock purchase agreement (1), asset purchase agreement (1)
- Issue types: change_of_control_consent (3), missing_assignment_restriction (2), governing_law_mismatch (2), uncapped_indemnity (2), liability_cap_carveout (1), auto_renewal (1), expired_notice_window (1), defined_term_inconsistency (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 213614 | 12599 | 0 |
| drafter | 8 | 455704 | 106253 | 0 |
| fact_extractor | 1 | 108103 | 3595 | 0 |
| fact_matcher | 1 | 2219 | 341 | 0 |
| instruction_writer | 1 | 1299 | 154 | 0 |
| issue_solo_verifier | 4 | 77852 | 2196 | 0 |
| issue_verifier | 4 | 404913 | 3713 | 0 |
| judge | 3 | 18908 | 2118 | 0 |
| rubric_writer | 1 | 7195 | 2094 | 0 |
