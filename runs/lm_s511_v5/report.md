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
| qwen3-small | 3 | 0.33: 1, 0.67: 2 |

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s511-m0001 | accepted | test | qwen3-small 0.33 |  |
| s511-m0002 | accepted | train | qwen3-small 0.67 |  |
| s511-m0003 | accepted | dev | qwen3-small 0.67 |  |

## Variety

- Industries: craft brewing (1), commercial laundry services (1), solar panel installation (1)
- Agreement types: supply agreement (2), master services agreement (1)
- Issue types: missing_assignment_restriction (3), exclusivity_scope (3), auto_renewal (3), expired_notice_window (2), change_of_control_consent (2), governing_law_mismatch (2), uncapped_indemnity (1), liability_cap_carveout (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 203634 | 18546 | 0 |
| drafter | 8 | 425943 | 99697 | 0 |
| fact_extractor | 1 | 101789 | 4379 | 0 |
| fact_matcher | 1 | 2702 | 487 | 0 |
| instruction_writer | 1 | 1355 | 130 | 0 |
| issue_solo_verifier | 6 | 101601 | 2860 | 0 |
| issue_verifier | 6 | 566912 | 5205 | 0 |
| judge | 37 | 166702 | 17573 | 21 |
| rubric_writer | 1 | 8496 | 2399 | 0 |
| solver | 441 | 10284530 | 329414 | 4 |
