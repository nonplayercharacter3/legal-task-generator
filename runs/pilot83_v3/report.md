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
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s83-m0001 | accepted | train | qwen3-small 0.33 |  |
| s83-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s83-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: marine shipping (1), specialty pharmaceuticals (1), organic dairy (1)
- Agreement types: software license agreement (1), master services agreement (1), supply agreement (1)
- Issue types: uncapped_indemnity (2), expired_notice_window (2), governing_law_mismatch (2), change_of_control_consent (2), auto_renewal (2), defined_term_inconsistency (2), liability_cap_carveout (1), missing_assignment_restriction (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 555734 | 51101 | 0 |
| drafter | 23 | 1096976 | 283732 | 0 |
| fact_extractor | 3 | 278486 | 9834 | 0 |
| fact_matcher | 2 | 2857 | 295 | 0 |
| instruction_writer | 3 | 3926 | 451 | 0 |
| issue_solo_verifier | 22 | 318949 | 11391 | 0 |
| issue_verifier | 15 | 1296662 | 14218 | 0 |
| judge | 21 | 208108 | 21137 | 0 |
| ledger_writer | 3 | 15650 | 40858 | 0 |
| rubric_writer | 3 | 22689 | 7307 | 0 |
| solver | 460 | 11663121 | 384969 | 1 |
