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
| qwen3-small | 3 | 0.00: 1, 0.33: 2 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s165-m0001 | accepted | dev | qwen3-small 0.33 |  |
| s165-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s165-m0003 | accepted | test | qwen3-small 0.33 |  |

## Variety

- Industries: marine shipping (1), battery recycling (1), pet food manufacturing (1)
- Agreement types: asset purchase agreement (1), supply agreement (1), stock purchase agreement (1)
- Issue types: change_of_control_consent (3), liability_cap_carveout (2), missing_assignment_restriction (2), defined_term_inconsistency (2), expired_notice_window (1), governing_law_mismatch (1), auto_renewal (1), uncapped_indemnity (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 711988 | 49757 | 0 |
| drafter | 28 | 1787099 | 359051 | 0 |
| fact_extractor | 3 | 359058 | 11413 | 0 |
| fact_matcher | 2 | 3278 | 293 | 0 |
| instruction_writer | 3 | 3955 | 438 | 0 |
| issue_solo_verifier | 16 | 293148 | 7711 | 0 |
| issue_verifier | 14 | 1561168 | 13062 | 0 |
| judge | 28 | 248089 | 26762 | 0 |
| ledger_writer | 4 | 20988 | 70301 | 0 |
| rubric_writer | 3 | 24052 | 7853 | 0 |
| solver | 688 | 19724306 | 525327 | 15 |
