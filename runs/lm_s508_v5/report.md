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
| solver_check | 2 | 1 | 0 | 1 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.67: 1 |

**1 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s508-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F4", "key": "Products", "filename": "certificate_of_insurance_pedaind.md", "ledger": "Battery-grade lithium carbonate and nickel sulfate  |
| s508-m0002 | accepted (label pending) | train |  |  |
| s508-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: battery recycling (1), school bus operations (1), marine shipping (1)
- Agreement types: distribution agreement (1), master services agreement (1), stock purchase agreement (1)
- Issue types: defined_term_inconsistency (2), exclusivity_scope (2), change_of_control_consent (2), liability_cap_carveout (1), missing_assignment_restriction (1), uncapped_indemnity (1), auto_renewal (1), survival_gap (1), governing_law_mismatch (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 431418 | 34315 | 0 |
| drafter | 26 | 1432215 | 328660 | 0 |
| fact_extractor | 3 | 322621 | 13758 | 0 |
| fact_matcher | 4 | 6691 | 1404 | 0 |
| instruction_writer | 2 | 2682 | 289 | 0 |
| issue_solo_verifier | 8 | 139791 | 4086 | 0 |
| issue_verifier | 8 | 815715 | 7305 | 0 |
| judge | 32 | 185296 | 19633 | 12 |
| ledger_writer | 3 | 15670 | 44677 | 0 |
| rubric_writer | 2 | 15190 | 4338 | 0 |
| solver | 366 | 10181748 | 330554 | 9 |
