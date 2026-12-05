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
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s92-m0001 | accepted | train | qwen3-small 1.00 |  |
| s92-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s92-m0003 | rejected at issue_check |  |  | missing: ["I2"] |

## Variety

- Industries: independent film distribution (1), boutique hotels (1), school bus operations (1)
- Agreement types: stock purchase agreement (1), supply agreement (1), distribution agreement (1)
- Issue types: liability_cap_carveout (3), governing_law_mismatch (2), expired_notice_window (2), defined_term_inconsistency (2), exclusivity_scope (2), change_of_control_consent (1), auto_renewal (1), uncapped_indemnity (1), missing_assignment_restriction (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 396410 | 28201 | 0 |
| drafter | 24 | 1241580 | 306236 | 0 |
| fact_extractor | 3 | 307993 | 12179 | 0 |
| fact_matcher | 3 | 4796 | 662 | 0 |
| instruction_writer | 2 | 2614 | 291 | 0 |
| issue_solo_verifier | 22 | 380601 | 10892 | 0 |
| issue_verifier | 14 | 1331846 | 12705 | 0 |
| judge | 14 | 124645 | 15779 | 0 |
| ledger_writer | 4 | 21121 | 65581 | 0 |
| rubric_writer | 2 | 15606 | 5918 | 0 |
| solver | 315 | 7603698 | 268478 | 0 |
