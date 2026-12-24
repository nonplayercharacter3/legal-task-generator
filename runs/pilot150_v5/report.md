# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 2 | 1 | 0 |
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
| s150-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s150-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s150-m0003 | rejected at issue_check |  |  | missing: ["I5"] |

## Variety

- Industries: water treatment chemicals (1), regional airline catering (1), medical imaging equipment (1)
- Agreement types: software license agreement (2), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (3), governing_law_mismatch (2), liability_cap_carveout (2), uncapped_indemnity (2), exclusivity_scope (1), auto_renewal (1), expired_notice_window (1), change_of_control_consent (1), survival_gap (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 376358 | 32115 | 0 |
| drafter | 26 | 1364357 | 304470 | 0 |
| fact_extractor | 3 | 304240 | 12585 | 0 |
| fact_matcher | 3 | 6923 | 1024 | 0 |
| instruction_writer | 2 | 2616 | 292 | 0 |
| issue_solo_verifier | 18 | 278897 | 8447 | 0 |
| issue_verifier | 15 | 1383097 | 13917 | 0 |
| judge | 14 | 145665 | 14260 | 0 |
| ledger_writer | 3 | 15655 | 51399 | 0 |
| rubric_writer | 2 | 15667 | 5467 | 0 |
| solver | 325 | 7942781 | 232890 | 1 |
