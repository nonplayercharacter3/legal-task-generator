# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 1 | 2 | 0 |
| leak_check | 1 | 1 | 0 | 0 |
| rubric_trace | 1 | 1 | 0 | 0 |
| rubric_tests | 1 | 1 | 0 | 0 |
| decontamination | 1 | 1 | 0 | 0 |
| solver_check | 1 | 1 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s77-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s77-m0002 | rejected at issue_check |  |  | missing: ["I3", "I5"] |
| s77-m0003 | rejected at issue_check |  |  | missing: ["I4"] |

## Variety

- Industries: concert promotion (1), industrial textiles (1), cold chain logistics (1)
- Agreement types: supply agreement (1), distribution agreement (1), master services agreement (1)
- Issue types: uncapped_indemnity (3), exclusivity_scope (2), liability_cap_carveout (2), auto_renewal (2), change_of_control_consent (1), expired_notice_window (1), governing_law_mismatch (1), missing_assignment_restriction (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 146912 | 12530 | 0 |
| drafter | 22 | 1038461 | 274429 | 0 |
| fact_extractor | 3 | 267095 | 10047 | 0 |
| fact_matcher | 3 | 4793 | 612 | 0 |
| instruction_writer | 1 | 1295 | 146 | 0 |
| issue_solo_verifier | 14 | 219152 | 8094 | 0 |
| issue_verifier | 14 | 1219573 | 12857 | 0 |
| judge | 7 | 58672 | 6037 | 0 |
| ledger_writer | 4 | 19913 | 52021 | 0 |
| rubric_writer | 1 | 7006 | 2220 | 0 |
| solver | 138 | 2424743 | 101517 | 0 |
