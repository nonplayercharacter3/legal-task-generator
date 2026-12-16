# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 1 | 1 | 0 |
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
| s114-m0001 | accepted (label pending) | train |  |  |
| s114-m0002 | rejected at issue_check |  |  | missing: ["I5"] |
| s114-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F7", "key": "Letter of Intent Exclusivity Period", "filename": "asset_purchase_agreement_draft.md", "ledger": "60 days after the date of  |

## Variety

- Industries: medical imaging equipment (1), craft brewing (1), cold chain logistics (1)
- Agreement types: master services agreement (1), supply agreement (1), asset purchase agreement (1)
- Issue types: expired_notice_window (3), defined_term_inconsistency (2), auto_renewal (2), change_of_control_consent (2), liability_cap_carveout (2), missing_assignment_restriction (1), exclusivity_scope (1), uncapped_indemnity (1), governing_law_mismatch (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 166126 | 21131 | 0 |
| drafter | 20 | 914725 | 263039 | 0 |
| fact_extractor | 3 | 261823 | 10922 | 0 |
| fact_matcher | 3 | 7160 | 2216 | 0 |
| instruction_writer | 1 | 1309 | 156 | 0 |
| issue_solo_verifier | 10 | 149453 | 4021 | 0 |
| issue_verifier | 11 | 783065 | 10541 | 0 |
| judge | 3 | 27819 | 2833 | 0 |
| ledger_writer | 4 | 21067 | 75352 | 0 |
| rubric_writer | 1 | 8116 | 3049 | 0 |
