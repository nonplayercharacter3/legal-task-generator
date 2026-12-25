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
| s174-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s174-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s174-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: concert promotion (1), commercial bakery (1), commercial laundry services (1)
- Agreement types: supply agreement (1), distribution agreement (1), stock purchase agreement (1)
- Issue types: change_of_control_consent (2), uncapped_indemnity (2), defined_term_inconsistency (2), liability_cap_carveout (2), auto_renewal (2), missing_assignment_restriction (2), exclusivity_scope (1), governing_law_mismatch (1), survival_gap (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 671510 | 40249 | 0 |
| drafter | 10 | 704069 | 132178 | 0 |
| fact_extractor | 3 | 341260 | 13367 | 0 |
| fact_matcher | 2 | 3077 | 677 | 0 |
| instruction_writer | 3 | 3908 | 445 | 0 |
| issue_solo_verifier | 24 | 375458 | 10826 | 0 |
| issue_verifier | 16 | 1677736 | 14505 | 0 |
| judge | 27 | 250754 | 25182 | 0 |
| ledger_writer | 1 | 5259 | 16263 | 0 |
| rubric_writer | 3 | 24452 | 7436 | 0 |
| solver | 649 | 17609750 | 363982 | 18 |
