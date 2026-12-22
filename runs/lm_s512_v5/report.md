# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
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
| s512-m0001 | accepted (label pending) | train |  |  |
| s512-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F10", "key": "Products", "filename": "tramis_parent_guaranty.md", "ledger": "ColdBay active refrigerated container units and integrated t |
| s512-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: water treatment chemicals (1), cold chain logistics (1), independent film distribution (1)
- Agreement types: supply agreement (2), master services agreement (1)
- Issue types: auto_renewal (3), change_of_control_consent (3), defined_term_inconsistency (2), liability_cap_carveout (2), uncapped_indemnity (2), governing_law_mismatch (1), exclusivity_scope (1), missing_assignment_restriction (1), expired_notice_window (1)
- Party names used in more than one matter: ashcombe in s512-m0001, s512-m0002
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 330434 | 33229 | 0 |
| drafter | 19 | 810237 | 245619 | 0 |
| fact_extractor | 3 | 240066 | 9472 | 0 |
| fact_matcher | 4 | 7862 | 1227 | 0 |
| instruction_writer | 2 | 2686 | 300 | 0 |
| issue_solo_verifier | 14 | 216606 | 7044 | 0 |
| issue_verifier | 12 | 901711 | 10873 | 0 |
| judge | 18 | 48182 | 5851 | 12 |
| ledger_writer | 5 | 26622 | 75770 | 0 |
| rubric_writer | 2 | 17244 | 5791 | 0 |
| solver | 40 | 34897 | 4044 | 1 |
