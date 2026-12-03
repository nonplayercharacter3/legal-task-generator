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
| qwen3-small | 3 | 0.00: 2, 0.67: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s85-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s85-m0002 | accepted | test | qwen3-small 0.67 |  |
| s85-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: medical imaging equipment (1), regional airline catering (1), elevator maintenance (1)
- Agreement types: master services agreement (1), software license agreement (1), distribution agreement (1)
- Issue types: auto_renewal (3), liability_cap_carveout (2), governing_law_mismatch (2), change_of_control_consent (2), missing_assignment_restriction (2), exclusivity_scope (2), defined_term_inconsistency (2), uncapped_indemnity (2), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 573612 | 56651 | 0 |
| drafter | 23 | 1179376 | 283727 | 0 |
| fact_extractor | 3 | 284878 | 10874 | 0 |
| fact_matcher | 3 | 4660 | 1081 | 0 |
| instruction_writer | 3 | 3931 | 442 | 0 |
| issue_solo_verifier | 24 | 363479 | 11551 | 0 |
| issue_verifier | 18 | 1587308 | 15820 | 0 |
| judge | 21 | 224070 | 23310 | 0 |
| ledger_writer | 4 | 21378 | 75589 | 0 |
| rubric_writer | 3 | 25530 | 8112 | 0 |
| solver | 436 | 10805215 | 354485 | 2 |
