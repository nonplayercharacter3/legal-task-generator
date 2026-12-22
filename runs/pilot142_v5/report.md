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
| qwen3-small | 3 | 0.00: 3 |

**3 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s142-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s142-m0002 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s142-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: video game publishing (1), orthopedic implants (1), medical imaging equipment (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), supply agreement (1)
- Issue types: defined_term_inconsistency (2), auto_renewal (2), exclusivity_scope (2), uncapped_indemnity (2), change_of_control_consent (1), survival_gap (1), expired_notice_window (1), liability_cap_carveout (1), missing_assignment_restriction (1), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 553468 | 46326 | 0 |
| drafter | 23 | 1124482 | 277329 | 0 |
| fact_extractor | 3 | 276258 | 10170 | 0 |
| fact_matcher | 3 | 5434 | 598 | 0 |
| instruction_writer | 3 | 3942 | 442 | 0 |
| issue_solo_verifier | 18 | 278054 | 8438 | 0 |
| issue_verifier | 14 | 1237259 | 12924 | 0 |
| judge | 33 | 292065 | 37055 | 2 |
| ledger_writer | 3 | 15613 | 47350 | 0 |
| rubric_writer | 3 | 23112 | 7539 | 0 |
| solver | 643 | 17107762 | 471103 | 18 |
