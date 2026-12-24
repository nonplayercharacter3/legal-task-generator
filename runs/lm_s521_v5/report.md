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
| solver_check | 3 | 3 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 3 | 0.00: 3 |

**3 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s521-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s521-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s521-m0003 | accepted (unsolved) | test | qwen3-small 0.00 |  |

## Variety

- Industries: craft brewing (1), video game publishing (1), industrial textiles (1)
- Agreement types: supply agreement (1), software license agreement (1), asset purchase agreement (1)
- Issue types: liability_cap_carveout (2), uncapped_indemnity (2), exclusivity_scope (2), governing_law_mismatch (2), missing_assignment_restriction (1), expired_notice_window (1), auto_renewal (1), defined_term_inconsistency (1), survival_gap (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 658238 | 43061 | 0 |
| drafter | 28 | 1624542 | 331377 | 0 |
| fact_extractor | 3 | 333613 | 13954 | 0 |
| fact_matcher | 3 | 5581 | 776 | 0 |
| instruction_writer | 3 | 4027 | 415 | 0 |
| issue_solo_verifier | 18 | 289500 | 8471 | 0 |
| issue_verifier | 14 | 1442851 | 11485 | 0 |
| judge | 22 | 181916 | 23050 | 0 |
| ledger_writer | 4 | 21060 | 61481 | 0 |
| rubric_writer | 3 | 23832 | 6943 | 0 |
| solver | 550 | 15278151 | 389174 | 6 |
