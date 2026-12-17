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
| s122-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s122-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s122-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: boutique hotels (1), regional airline catering (1), architectural glass (1)
- Agreement types: asset purchase agreement (1), master services agreement (1), supply agreement (1)
- Issue types: change_of_control_consent (2), expired_notice_window (2), uncapped_indemnity (2), exclusivity_scope (2), defined_term_inconsistency (2), missing_assignment_restriction (1), liability_cap_carveout (1), governing_law_mismatch (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 729548 | 48999 | 0 |
| drafter | 30 | 1894952 | 364182 | 0 |
| fact_extractor | 3 | 371660 | 14286 | 0 |
| fact_matcher | 3 | 5366 | 578 | 0 |
| instruction_writer | 3 | 3946 | 547 | 0 |
| issue_solo_verifier | 16 | 287152 | 7326 | 0 |
| issue_verifier | 14 | 1608358 | 12120 | 0 |
| judge | 24 | 234000 | 23274 | 3 |
| ledger_writer | 4 | 20976 | 57154 | 0 |
| rubric_writer | 3 | 23532 | 7617 | 0 |
| solver | 562 | 15310187 | 400610 | 9 |
