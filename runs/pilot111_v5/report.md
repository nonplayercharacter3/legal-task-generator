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
| s111-m0001 | accepted (label pending) | train |  |  |
| s111-m0002 | accepted (label pending) | train |  |  |
| s111-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: cold chain logistics (1), independent film distribution (1), pet food manufacturing (1)
- Agreement types: master services agreement (2), stock purchase agreement (1)
- Issue types: uncapped_indemnity (3), expired_notice_window (2), governing_law_mismatch (2), defined_term_inconsistency (2), liability_cap_carveout (2), auto_renewal (1), missing_assignment_restriction (1), change_of_control_consent (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| fact_extractor | 1 | 114885 | 4618 | 0 |
| fact_matcher | 1 | 3792 | 671 | 0 |
| issue_solo_verifier | 6 | 95494 | 2447 | 0 |
| issue_verifier | 4 | 429615 | 3440 | 0 |
| judge | 3 | 23625 | 2327 | 0 |
