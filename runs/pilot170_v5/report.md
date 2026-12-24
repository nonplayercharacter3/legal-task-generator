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
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s170-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s170-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s170-m0003 | rejected at issue_check |  |  | missing: ["I2"] |

## Variety

- Industries: dental clinics (1), water treatment chemicals (1), veterinary diagnostics (1)
- Agreement types: stock purchase agreement (2), supply agreement (1)
- Issue types: governing_law_mismatch (3), expired_notice_window (2), uncapped_indemnity (2), survival_gap (2), missing_assignment_restriction (2), liability_cap_carveout (2), defined_term_inconsistency (1), auto_renewal (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| drafter | 6 | 278304 | 82980 | 0 |
| fact_extractor | 1 | 80217 | 3188 | 0 |
| fact_matcher | 1 | 1416 | 103 | 0 |
| issue_solo_verifier | 6 | 123353 | 3779 | 0 |
| issue_verifier | 4 | 302493 | 4037 | 0 |
| judge | 8 | 102279 | 11430 | 0 |
| solver | 349 | 9514726 | 293365 | 3 |
