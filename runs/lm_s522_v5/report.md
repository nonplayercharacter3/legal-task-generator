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
| qwen3-small | 3 | 0.00: 1, 0.33: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s522-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s522-m0002 | accepted | train | qwen3-small 1.00 |  |
| s522-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: marine shipping (1), medical imaging equipment (1), precision agriculture drones (1)
- Agreement types: asset purchase agreement (1), software license agreement (1), supply agreement (1)
- Issue types: governing_law_mismatch (3), expired_notice_window (3), defined_term_inconsistency (2), change_of_control_consent (2), auto_renewal (2), exclusivity_scope (2), uncapped_indemnity (1), survival_gap (1), missing_assignment_restriction (1), liability_cap_carveout (1)
- Party names used in more than one matter: kestrelline in s522-m0002, s522-m0003
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 622350 | 57080 | 0 |
| drafter | 26 | 1423502 | 307225 | 0 |
| fact_extractor | 3 | 311110 | 11798 | 0 |
| fact_matcher | 3 | 7079 | 1399 | 0 |
| instruction_writer | 3 | 4054 | 463 | 0 |
| issue_solo_verifier | 22 | 344311 | 11196 | 0 |
| issue_verifier | 18 | 1734003 | 15904 | 0 |
| judge | 22 | 241169 | 24007 | 0 |
| ledger_writer | 4 | 21448 | 78425 | 0 |
| rubric_writer | 3 | 25938 | 8735 | 0 |
| solver | 547 | 14936802 | 526646 | 20 |
