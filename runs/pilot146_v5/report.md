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
| s146-m0001 | rejected at issue_check |  |  | missing: ["I2"] |
| s146-m0002 | accepted (label pending) | train |  |  |
| s146-m0003 | accepted (label pending) | dev |  |  |

## Variety

- Industries: solar panel installation (1), architectural glass (1), cold chain logistics (1)
- Agreement types: master services agreement (2), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (2), expired_notice_window (2), governing_law_mismatch (2), change_of_control_consent (2), defined_term_inconsistency (1), auto_renewal (1), liability_cap_carveout (1), uncapped_indemnity (1), survival_gap (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 369748 | 31621 | 0 |
| drafter | 22 | 1056819 | 273220 | 0 |
| fact_extractor | 3 | 271692 | 9979 | 0 |
| fact_matcher | 3 | 4554 | 368 | 0 |
| instruction_writer | 2 | 2641 | 289 | 0 |
| issue_solo_verifier | 16 | 234582 | 6237 | 0 |
| issue_verifier | 13 | 1092180 | 10679 | 0 |
| judge | 6 | 43864 | 4106 | 0 |
| ledger_writer | 3 | 15517 | 42697 | 0 |
| rubric_writer | 2 | 14202 | 4458 | 0 |
