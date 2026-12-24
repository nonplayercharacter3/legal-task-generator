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
| s154-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s154-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s154-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: regional airline catering (1), water treatment chemicals (1), concert promotion (1)
- Agreement types: asset purchase agreement (1), software license agreement (1), distribution agreement (1)
- Issue types: missing_assignment_restriction (2), expired_notice_window (2), change_of_control_consent (2), governing_law_mismatch (2), auto_renewal (2), exclusivity_scope (2), uncapped_indemnity (2), defined_term_inconsistency (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 587268 | 54314 | 0 |
| drafter | 24 | 1263790 | 302860 | 0 |
| fact_extractor | 3 | 294003 | 11065 | 0 |
| fact_matcher | 3 | 5592 | 642 | 0 |
| instruction_writer | 3 | 3904 | 444 | 0 |
| issue_solo_verifier | 26 | 404403 | 11734 | 0 |
| issue_verifier | 16 | 1513143 | 13790 | 0 |
| judge | 21 | 227449 | 21423 | 0 |
| ledger_writer | 4 | 21227 | 61698 | 0 |
| rubric_writer | 3 | 23675 | 8281 | 0 |
| solver | 468 | 11157786 | 311870 | 3 |
