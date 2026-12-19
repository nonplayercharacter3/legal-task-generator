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
| s126-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s126-m0002 | accepted | train | qwen3-small 0.33 |  |
| s126-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: veterinary diagnostics (1), commercial laundry services (1), organic dairy (1)
- Agreement types: stock purchase agreement (2), software license agreement (1)
- Issue types: governing_law_mismatch (3), liability_cap_carveout (2), missing_assignment_restriction (2), change_of_control_consent (2), uncapped_indemnity (2), defined_term_inconsistency (2), survival_gap (2), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 245282 | 14516 | 0 |
| fact_extractor | 1 | 123672 | 6064 | 0 |
| fact_matcher | 1 | 1559 | 148 | 0 |
| issue_solo_verifier | 8 | 151375 | 4231 | 0 |
| issue_verifier | 5 | 578267 | 4435 | 0 |
| judge | 26 | 198956 | 23286 | 3 |
| solver | 1053 | 22494192 | 967926 | 37 |
