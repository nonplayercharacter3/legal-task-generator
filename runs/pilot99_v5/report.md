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
| s99-m0001 | accepted | test | qwen3-small 0.33 |  |
| s99-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s99-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: precision agriculture drones (1), event furniture rental (1), architectural glass (1)
- Agreement types: master services agreement (1), software license agreement (1), supply agreement (1)
- Issue types: auto_renewal (2), expired_notice_window (2), change_of_control_consent (2), missing_assignment_restriction (2), liability_cap_carveout (2), exclusivity_scope (2), defined_term_inconsistency (2), governing_law_mismatch (1), uncapped_indemnity (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 548242 | 43481 | 0 |
| drafter | 24 | 1104284 | 275834 | 0 |
| fact_extractor | 3 | 273664 | 11222 | 0 |
| fact_matcher | 3 | 4386 | 691 | 0 |
| instruction_writer | 3 | 3930 | 451 | 0 |
| issue_solo_verifier | 20 | 262434 | 9142 | 0 |
| issue_verifier | 16 | 1364138 | 15045 | 0 |
| judge | 21 | 185555 | 21702 | 0 |
| ledger_writer | 2 | 10574 | 28360 | 0 |
| rubric_writer | 3 | 23483 | 8169 | 0 |
| solver | 450 | 11245228 | 364927 | 0 |
