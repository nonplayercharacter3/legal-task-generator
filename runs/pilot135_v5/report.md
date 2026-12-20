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
| s135-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s135-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s135-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: elevator maintenance (1), data center cooling (1), organic dairy (1)
- Agreement types: stock purchase agreement (1), master services agreement (1), supply agreement (1)
- Issue types: missing_assignment_restriction (3), change_of_control_consent (2), liability_cap_carveout (2), expired_notice_window (2), uncapped_indemnity (2), defined_term_inconsistency (1), survival_gap (1), auto_renewal (1), governing_law_mismatch (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 517522 | 50860 | 0 |
| drafter | 15 | 735144 | 185171 | 0 |
| fact_extractor | 3 | 258174 | 10211 | 0 |
| fact_matcher | 2 | 3070 | 271 | 0 |
| instruction_writer | 3 | 3923 | 443 | 0 |
| issue_solo_verifier | 20 | 312513 | 9109 | 0 |
| issue_verifier | 16 | 1287165 | 13877 | 0 |
| judge | 27 | 227265 | 26176 | 2 |
| ledger_writer | 1 | 5282 | 15374 | 0 |
| rubric_writer | 3 | 23237 | 7406 | 0 |
| solver | 533 | 11719091 | 310240 | 8 |
