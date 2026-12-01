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
| qwen3-small | 3 | 0.00: 1, 0.33: 1, 0.67: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s81-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s81-m0002 | accepted | train | qwen3-small 0.67 |  |
| s81-m0003 | accepted | dev | qwen3-small 0.33 |  |

## Variety

- Industries: boutique hotels (1), commercial bakery (1), used car auctions (1)
- Agreement types: supply agreement (2), asset purchase agreement (1)
- Issue types: governing_law_mismatch (3), defined_term_inconsistency (3), uncapped_indemnity (2), expired_notice_window (2), auto_renewal (2), liability_cap_carveout (1), survival_gap (1), missing_assignment_restriction (1), change_of_control_consent (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 563462 | 48452 | 0 |
| drafter | 22 | 1121615 | 282238 | 0 |
| fact_extractor | 3 | 279684 | 10964 | 0 |
| fact_matcher | 3 | 5467 | 1161 | 0 |
| instruction_writer | 3 | 3956 | 543 | 0 |
| issue_solo_verifier | 20 | 325730 | 8844 | 0 |
| issue_verifier | 17 | 1497560 | 14343 | 0 |
| judge | 21 | 205650 | 20961 | 0 |
| ledger_writer | 4 | 21308 | 63412 | 0 |
| rubric_writer | 3 | 23610 | 7954 | 0 |
| solver | 436 | 10552238 | 348142 | 0 |
