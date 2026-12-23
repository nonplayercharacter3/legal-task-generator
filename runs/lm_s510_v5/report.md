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
| solver_check | 3 | 1 | 0 | 2 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.33: 1 |

**2 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s510-m0001 | accepted | train | qwen3-small 0.33 |  |
| s510-m0002 | accepted (label pending) | train |  |  |
| s510-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: used car auctions (1), dental clinics (1), water treatment chemicals (1)
- Agreement types: master services agreement (1), software license agreement (1), distribution agreement (1)
- Issue types: liability_cap_carveout (3), expired_notice_window (2), uncapped_indemnity (2), change_of_control_consent (2), governing_law_mismatch (2), missing_assignment_restriction (1), defined_term_inconsistency (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 681596 | 50568 | 0 |
| drafter | 30 | 1756057 | 353050 | 0 |
| fact_extractor | 3 | 346088 | 12678 | 0 |
| fact_matcher | 2 | 4017 | 917 | 0 |
| instruction_writer | 3 | 4007 | 434 | 0 |
| issue_solo_verifier | 20 | 300540 | 9592 | 0 |
| issue_verifier | 15 | 1604330 | 13594 | 0 |
| judge | 41 | 172425 | 17842 | 22 |
| ledger_writer | 3 | 15824 | 47862 | 0 |
| rubric_writer | 3 | 24394 | 8008 | 0 |
| solver | 509 | 14530229 | 331734 | 13 |
