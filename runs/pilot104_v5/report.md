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
| s104-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s104-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s104-m0003 | rejected at issue_check |  |  | missing: ["I5"] |

## Variety

- Industries: commercial bakery (1), used car auctions (1), regional airline catering (1)
- Agreement types: supply agreement (1), asset purchase agreement (1), distribution agreement (1)
- Issue types: expired_notice_window (2), defined_term_inconsistency (2), change_of_control_consent (2), liability_cap_carveout (2), governing_law_mismatch (2), missing_assignment_restriction (1), uncapped_indemnity (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 473424 | 33904 | 0 |
| drafter | 25 | 1425694 | 315975 | 0 |
| fact_extractor | 3 | 317807 | 10880 | 0 |
| fact_matcher | 3 | 4317 | 480 | 0 |
| instruction_writer | 2 | 2614 | 356 | 0 |
| issue_solo_verifier | 14 | 231000 | 6096 | 0 |
| issue_verifier | 14 | 1375521 | 12305 | 0 |
| judge | 14 | 131598 | 13411 | 0 |
| ledger_writer | 4 | 21010 | 57569 | 0 |
| rubric_writer | 2 | 15130 | 5243 | 0 |
| solver | 353 | 10552670 | 266967 | 0 |
