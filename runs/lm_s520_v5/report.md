# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s520-m0001 | accepted | train | qwen3-small 0.33 |  |
| s520-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s520-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: commercial bakery (1), specialty pharmaceuticals (1), used car auctions (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: governing_law_mismatch (3), survival_gap (2), missing_assignment_restriction (2), expired_notice_window (2), defined_term_inconsistency (2), change_of_control_consent (2), uncapped_indemnity (2), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 216258 | 13573 | 0 |
| drafter | 8 | 458596 | 107720 | 0 |
| fact_extractor | 1 | 108412 | 3879 | 0 |
| fact_matcher | 1 | 1971 | 528 | 0 |
| instruction_writer | 1 | 1338 | 171 | 0 |
| issue_solo_verifier | 6 | 126508 | 3227 | 0 |
| issue_verifier | 5 | 506544 | 4396 | 0 |
| judge | 18 | 138493 | 17985 | 0 |
| rubric_writer | 1 | 8189 | 2541 | 0 |
| solver | 623 | 15620584 | 508316 | 15 |
