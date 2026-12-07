# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s96-m0001 | accepted (label pending) | train |  |  |
| s96-m0002 | accepted (label pending) | train |  |  |
| s96-m0003 | rejected at issue_check |  |  | missing: ["I4"] |

## Variety

- Industries: dental clinics (1), cold chain logistics (1), data center cooling (1)
- Agreement types: software license agreement (2), stock purchase agreement (1)
- Issue types: change_of_control_consent (3), governing_law_mismatch (2), liability_cap_carveout (2), expired_notice_window (1), exclusivity_scope (1), auto_renewal (1), survival_gap (1), uncapped_indemnity (1), missing_assignment_restriction (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| fact_extractor | 1 | 88729 | 2654 | 0 |
| fact_matcher | 1 | 1974 | 291 | 0 |
| issue_solo_verifier | 6 | 123938 | 4041 | 0 |
| issue_verifier | 6 | 506955 | 5999 | 0 |
