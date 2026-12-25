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
| s524-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F6", "key": "SPA Fundamental Representations", "filename": "dogis_board_consent.md", "ledger": "Sections 4.1, 4.2, 4.3, 4.15 (Environment |
| s524-m0002 | accepted (label pending) | train |  |  |
| s524-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: water treatment chemicals (1), veterinary diagnostics (1), cold chain logistics (1)
- Agreement types: stock purchase agreement (1), distribution agreement (1), software license agreement (1)
- Issue types: change_of_control_consent (3), liability_cap_carveout (2), uncapped_indemnity (2), missing_assignment_restriction (2), exclusivity_scope (2), defined_term_inconsistency (1), governing_law_mismatch (1), expired_notice_window (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 285632 | 29403 | 0 |
| drafter | 21 | 1015340 | 257379 | 0 |
| fact_extractor | 3 | 258089 | 10482 | 0 |
| fact_matcher | 4 | 6972 | 838 | 0 |
| instruction_writer | 2 | 2676 | 290 | 0 |
| issue_solo_verifier | 16 | 245138 | 7621 | 0 |
| issue_verifier | 11 | 713298 | 9577 | 0 |
| judge | 6 | 44699 | 5611 | 0 |
| ledger_writer | 3 | 15817 | 44664 | 0 |
| rubric_writer | 2 | 16496 | 5645 | 0 |
