# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s523-m0001 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s523-m0002 | accepted | train | qwen3-small 0.33 |  |
| s523-m0003 | accepted (unsolved) | test | qwen3-small 0.00 |  |

## Variety

- Industries: data center cooling (1), event furniture rental (1), boutique hotels (1)
- Agreement types: stock purchase agreement (2), software license agreement (1)
- Issue types: liability_cap_carveout (2), uncapped_indemnity (2), defined_term_inconsistency (2), survival_gap (2), change_of_control_consent (2), expired_notice_window (1), exclusivity_scope (1), missing_assignment_restriction (1), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 175458 | 12023 | 0 |
| drafter | 7 | 386601 | 84784 | 0 |
| fact_extractor | 1 | 87358 | 3210 | 0 |
| fact_matcher | 1 | 2202 | 348 | 0 |
| instruction_writer | 1 | 1342 | 151 | 0 |
| issue_solo_verifier | 4 | 70412 | 1440 | 0 |
| issue_verifier | 4 | 327688 | 3455 | 0 |
| judge | 18 | 164715 | 18626 | 0 |
| rubric_writer | 1 | 7444 | 2306 | 0 |
| solver | 484 | 11161847 | 443600 | 10 |
