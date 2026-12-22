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
| qwen3-small | 3 | 0.00: 1, 0.67: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s145-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s145-m0002 | accepted | dev | qwen3-small 1.00 |  |
| s145-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: used car auctions (1), seed genetics (1), concert promotion (1)
- Agreement types: distribution agreement (1), supply agreement (1), asset purchase agreement (1)
- Issue types: governing_law_mismatch (3), missing_assignment_restriction (2), change_of_control_consent (2), liability_cap_carveout (1), auto_renewal (1), uncapped_indemnity (1), exclusivity_scope (1), defined_term_inconsistency (1), survival_gap (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 495958 | 47627 | 0 |
| drafter | 20 | 847899 | 251046 | 0 |
| fact_extractor | 3 | 243826 | 9614 | 0 |
| fact_matcher | 3 | 5835 | 685 | 0 |
| instruction_writer | 3 | 3924 | 449 | 0 |
| issue_solo_verifier | 18 | 284938 | 9170 | 0 |
| issue_verifier | 14 | 1066496 | 12520 | 0 |
| judge | 24 | 191481 | 19973 | 3 |
| ledger_writer | 4 | 21099 | 63677 | 0 |
| rubric_writer | 3 | 22951 | 7350 | 0 |
| solver | 401 | 8663264 | 315520 | 3 |
