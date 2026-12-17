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

Bundled issue criteria (`gates.check_bundling`): 1 matter(s) flagged in the final rubric; 0 repair(s) ran, 0 cleared.

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s124-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s124-m0002 | accepted | train | qwen3-small 0.33 |  |
| s124-m0003 | accepted (unsolved) | test | qwen3-small 0.00 |  |

## Variety

- Industries: school bus operations (1), commercial bakery (1), pet food manufacturing (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: governing_law_mismatch (2), survival_gap (2), missing_assignment_restriction (2), change_of_control_consent (2), expired_notice_window (2), liability_cap_carveout (2), uncapped_indemnity (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 639508 | 49448 | 0 |
| drafter | 24 | 1431107 | 318385 | 0 |
| fact_extractor | 3 | 321198 | 11905 | 0 |
| fact_matcher | 3 | 5664 | 665 | 0 |
| instruction_writer | 3 | 3981 | 512 | 0 |
| issue_solo_verifier | 18 | 331996 | 9000 | 0 |
| issue_verifier | 14 | 1409987 | 13354 | 0 |
| judge | 22 | 214205 | 24429 | 0 |
| ledger_writer | 3 | 15668 | 45741 | 0 |
| rubric_writer | 3 | 23968 | 7796 | 0 |
| solver | 580 | 14324319 | 357436 | 4 |
