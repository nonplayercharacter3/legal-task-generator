# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s123-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s123-m0002 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s123-m0003 | rejected at issue_check |  |  | missing: ["I6"] |

## Variety

- Industries: specialty pharmaceuticals (1), industrial textiles (1), marine shipping (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: change_of_control_consent (3), missing_assignment_restriction (2), expired_notice_window (2), defined_term_inconsistency (2), uncapped_indemnity (2), governing_law_mismatch (2), liability_cap_carveout (2), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 183390 | 18743 | 0 |
| fact_extractor | 1 | 88640 | 2709 | 0 |
| fact_matcher | 1 | 1919 | 277 | 0 |
| instruction_writer | 1 | 1312 | 131 | 0 |
| issue_solo_verifier | 6 | 127010 | 3375 | 0 |
| issue_verifier | 6 | 503808 | 5925 | 0 |
| judge | 11 | 105630 | 12406 | 0 |
| rubric_writer | 1 | 8564 | 3163 | 0 |
| solver | 308 | 6630118 | 260539 | 5 |
