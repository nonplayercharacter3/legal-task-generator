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
| qwen3-small | 3 | 0.00: 2, 0.67: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s157-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s157-m0002 | accepted | train | qwen3-small 0.67 |  |
| s157-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: architectural glass (1), medical imaging equipment (1), pet food manufacturing (1)
- Agreement types: software license agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (3), defined_term_inconsistency (2), expired_notice_window (2), liability_cap_carveout (2), governing_law_mismatch (2), uncapped_indemnity (2), survival_gap (2), auto_renewal (1), change_of_control_consent (1)
- Party names used in more than one matter: ostrander in s157-m0001, s157-m0003
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 676048 | 51655 | 0 |
| drafter | 28 | 1708593 | 336572 | 0 |
| fact_extractor | 3 | 337991 | 11325 | 0 |
| fact_matcher | 1 | 1621 | 161 | 0 |
| instruction_writer | 3 | 3913 | 444 | 0 |
| issue_solo_verifier | 20 | 312311 | 9275 | 0 |
| issue_verifier | 17 | 1817122 | 15561 | 0 |
| judge | 21 | 202049 | 23608 | 0 |
| ledger_writer | 4 | 21166 | 68628 | 0 |
| rubric_writer | 3 | 24950 | 8435 | 0 |
| solver | 503 | 13342680 | 448863 | 3 |
