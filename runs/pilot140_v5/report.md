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
| qwen3-small | 3 | 0.00: 2, 1.00: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s140-m0001 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s140-m0002 | accepted | train | qwen3-small 1.00 |  |
| s140-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: seed genetics (1), craft brewing (1), industrial textiles (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: liability_cap_carveout (2), uncapped_indemnity (2), governing_law_mismatch (2), expired_notice_window (2), survival_gap (2), defined_term_inconsistency (1), exclusivity_scope (1), auto_renewal (1), missing_assignment_restriction (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 657656 | 51146 | 0 |
| drafter | 27 | 1572988 | 332381 | 0 |
| fact_extractor | 3 | 331422 | 11572 | 0 |
| fact_matcher | 3 | 6046 | 940 | 0 |
| instruction_writer | 3 | 3959 | 541 | 0 |
| issue_solo_verifier | 20 | 348389 | 9478 | 0 |
| issue_verifier | 15 | 1542603 | 12494 | 0 |
| judge | 23 | 224767 | 23193 | 0 |
| ledger_writer | 3 | 15704 | 48947 | 0 |
| rubric_writer | 3 | 24229 | 7564 | 0 |
| solver | 570 | 16395252 | 466374 | 10 |
