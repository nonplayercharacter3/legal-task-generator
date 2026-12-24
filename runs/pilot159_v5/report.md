# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 1, 0.33: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s159-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F6", "key": "Supply Agreement liability cap", "filename": "padel_zisend_supply_agreement.md", "ledger": "Fees paid or payable in the 12 m |
| s159-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s159-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: precision agriculture drones (1), commercial laundry services (1), commercial bakery (1)
- Agreement types: supply agreement (1), distribution agreement (1), stock purchase agreement (1)
- Issue types: auto_renewal (2), governing_law_mismatch (2), liability_cap_carveout (2), expired_notice_window (2), exclusivity_scope (2), defined_term_inconsistency (1), uncapped_indemnity (1), change_of_control_consent (1), survival_gap (1), missing_assignment_restriction (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 374564 | 31574 | 0 |
| drafter | 21 | 1001658 | 276918 | 0 |
| fact_extractor | 3 | 274333 | 9774 | 0 |
| fact_matcher | 3 | 5256 | 1300 | 0 |
| instruction_writer | 2 | 2595 | 305 | 0 |
| issue_solo_verifier | 12 | 212933 | 6764 | 0 |
| issue_verifier | 9 | 781842 | 7919 | 0 |
| judge | 16 | 151105 | 15716 | 0 |
| ledger_writer | 4 | 20994 | 53635 | 0 |
| rubric_writer | 2 | 14649 | 5106 | 0 |
| solver | 370 | 9338828 | 270216 | 5 |
