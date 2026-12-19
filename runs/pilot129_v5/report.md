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
| s129-m0001 | accepted (label pending) | train |  |  |
| s129-m0002 | accepted (label pending) | test |  |  |
| s129-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: concert promotion (1), elevator maintenance (1), cold chain logistics (1)
- Agreement types: software license agreement (1), master services agreement (1), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (2), liability_cap_carveout (2), expired_notice_window (2), auto_renewal (2), governing_law_mismatch (2), uncapped_indemnity (2), exclusivity_scope (1), defined_term_inconsistency (1), change_of_control_consent (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 536956 | 47831 | 0 |
| drafter | 22 | 1038676 | 267350 | 0 |
| fact_extractor | 3 | 267261 | 10951 | 0 |
| fact_matcher | 2 | 3398 | 405 | 0 |
| instruction_writer | 3 | 3920 | 426 | 0 |
| issue_solo_verifier | 20 | 307062 | 8676 | 0 |
| issue_verifier | 16 | 1313122 | 13323 | 0 |
| judge | 9 | 71272 | 7668 | 0 |
| ledger_writer | 5 | 26375 | 73053 | 0 |
| rubric_writer | 3 | 24066 | 7796 | 0 |
