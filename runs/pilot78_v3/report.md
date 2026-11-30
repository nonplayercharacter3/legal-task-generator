# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s78-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s78-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F9", "key": "Base malt price", "filename": "term_sheet.md", "ledger": "$0.62 per pound, FOB Gouveil's Buffalo malt house", "document": "$ |
| s78-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: water treatment chemicals (1), craft brewing (1), video game publishing (1)
- Agreement types: supply agreement (2), distribution agreement (1)
- Issue types: exclusivity_scope (3), governing_law_mismatch (2), change_of_control_consent (2), auto_renewal (2), liability_cap_carveout (1), uncapped_indemnity (1), missing_assignment_restriction (1), expired_notice_window (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 397646 | 28148 | 0 |
| drafter | 26 | 1426235 | 321078 | 0 |
| fact_extractor | 3 | 324879 | 12303 | 0 |
| fact_matcher | 4 | 6259 | 1119 | 0 |
| instruction_writer | 2 | 2603 | 290 | 0 |
| issue_solo_verifier | 12 | 180162 | 5158 | 0 |
| issue_verifier | 9 | 846462 | 7717 | 0 |
| judge | 14 | 134422 | 12374 | 0 |
| ledger_writer | 3 | 15067 | 39449 | 0 |
| rubric_writer | 2 | 14343 | 4185 | 0 |
| solver | 343 | 8820479 | 231642 | 0 |
