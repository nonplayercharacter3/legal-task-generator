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
| s117-m0001 | accepted | train | qwen3-small 0.33 |  |
| s117-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s117-m0003 | accepted (unsolved) | dev | qwen3-small 0.00 |  |

## Variety

- Industries: pet food manufacturing (1), precision agriculture drones (1), independent film distribution (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: missing_assignment_restriction (3), change_of_control_consent (2), survival_gap (2), expired_notice_window (2), uncapped_indemnity (2), defined_term_inconsistency (2), liability_cap_carveout (1), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 577134 | 49091 | 0 |
| drafter | 7 | 341009 | 89743 | 0 |
| fact_extractor | 3 | 285652 | 9309 | 0 |
| fact_matcher | 3 | 4472 | 381 | 0 |
| instruction_writer | 3 | 3951 | 440 | 0 |
| issue_solo_verifier | 20 | 368998 | 9508 | 0 |
| issue_verifier | 15 | 1335599 | 14248 | 0 |
| judge | 40 | 235243 | 24885 | 13 |
| ledger_writer | 1 | 5298 | 16806 | 0 |
| rubric_writer | 3 | 23909 | 7527 | 0 |
| solver | 1136 | 21274678 | 675169 | 17 |
