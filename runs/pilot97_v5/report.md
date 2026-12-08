# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 3 | 0 | 0 |
| rubric_trace | 3 | 2 | 1 | 0 |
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
| s97-m0001 | rejected at rubric_trace |  |  | errors: ["negative criterion C10 is about distractor D7; grade only wrong conclusions"] |
| s97-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s97-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: regional airline catering (1), independent film distribution (1), concert promotion (1)
- Agreement types: stock purchase agreement (2), supply agreement (1)
- Issue types: uncapped_indemnity (3), missing_assignment_restriction (3), change_of_control_consent (2), liability_cap_carveout (2), governing_law_mismatch (2), survival_gap (2), defined_term_inconsistency (2), exclusivity_scope (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 694440 | 53154 | 0 |
| drafter | 27 | 1675298 | 346927 | 0 |
| fact_extractor | 3 | 348226 | 11590 | 0 |
| fact_matcher | 3 | 4359 | 620 | 0 |
| instruction_writer | 3 | 3935 | 444 | 0 |
| issue_solo_verifier | 20 | 374281 | 9339 | 0 |
| issue_verifier | 18 | 1951060 | 15755 | 0 |
| judge | 14 | 147957 | 16788 | 0 |
| ledger_writer | 1 | 5352 | 22818 | 0 |
| rubric_writer | 3 | 25444 | 8797 | 0 |
| solver | 348 | 10499674 | 361539 | 0 |
