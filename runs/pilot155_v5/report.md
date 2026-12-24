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
| s155-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s155-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s155-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: veterinary diagnostics (1), boutique hotels (1), school bus operations (1)
- Agreement types: distribution agreement (1), software license agreement (1), supply agreement (1)
- Issue types: governing_law_mismatch (3), auto_renewal (3), change_of_control_consent (2), missing_assignment_restriction (2), liability_cap_carveout (2), uncapped_indemnity (1), defined_term_inconsistency (1), exclusivity_scope (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 621134 | 48959 | 0 |
| drafter | 28 | 1494685 | 310597 | 0 |
| fact_extractor | 3 | 312527 | 11453 | 0 |
| fact_matcher | 3 | 6655 | 740 | 0 |
| instruction_writer | 3 | 3927 | 444 | 0 |
| issue_solo_verifier | 20 | 290046 | 9415 | 0 |
| issue_verifier | 16 | 1557223 | 13106 | 0 |
| judge | 28 | 230074 | 23973 | 3 |
| ledger_writer | 3 | 15843 | 44145 | 0 |
| rubric_writer | 3 | 23799 | 7182 | 0 |
| solver | 623 | 17238738 | 427910 | 7 |
