# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 3 | 0 | 0 |
| rubric_trace | 3 | 3 | 0 | 0 |
| rubric_tests | 3 | 2 | 1 | 0 |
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
| s110-m0001 | rejected at rubric_tests |  |  | gold_fails: ["C8"] |
| s110-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s110-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: event furniture rental (1), precision agriculture drones (1), concert promotion (1)
- Agreement types: asset purchase agreement (1), stock purchase agreement (1), supply agreement (1)
- Issue types: governing_law_mismatch (3), missing_assignment_restriction (2), liability_cap_carveout (2), defined_term_inconsistency (1), survival_gap (1), uncapped_indemnity (1), change_of_control_consent (1), expired_notice_window (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 646198 | 44750 | 0 |
| drafter | 26 | 1564182 | 329173 | 0 |
| fact_extractor | 3 | 327237 | 12118 | 0 |
| fact_matcher | 3 | 4738 | 732 | 0 |
| instruction_writer | 3 | 3929 | 428 | 0 |
| issue_solo_verifier | 14 | 259758 | 6683 | 0 |
| issue_verifier | 13 | 1344336 | 12885 | 0 |
| judge | 18 | 152394 | 16194 | 0 |
| ledger_writer | 3 | 15600 | 41866 | 0 |
| rubric_writer | 3 | 22226 | 7319 | 0 |
| solver | 384 | 9453432 | 356530 | 6 |
