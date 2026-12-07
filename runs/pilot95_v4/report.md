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
| s95-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s95-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s95-m0003 | accepted | dev | qwen3-small 1.00 |  |

## Variety

- Industries: seed genetics (1), boutique hotels (1), outdoor apparel (1)
- Agreement types: asset purchase agreement (2), software license agreement (1)
- Issue types: defined_term_inconsistency (3), uncapped_indemnity (2), governing_law_mismatch (2), survival_gap (2), liability_cap_carveout (2), change_of_control_consent (1), missing_assignment_restriction (1), expired_notice_window (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 666178 | 46622 | 0 |
| drafter | 27 | 1538080 | 335476 | 0 |
| fact_extractor | 3 | 334992 | 11740 | 0 |
| fact_matcher | 3 | 4439 | 809 | 0 |
| instruction_writer | 3 | 3936 | 442 | 0 |
| issue_solo_verifier | 16 | 265448 | 7066 | 0 |
| issue_verifier | 16 | 1686321 | 14087 | 0 |
| judge | 21 | 222702 | 23220 | 0 |
| ledger_writer | 5 | 26419 | 72255 | 0 |
| rubric_writer | 3 | 23526 | 9205 | 0 |
| solver | 513 | 14893379 | 436647 | 0 |
