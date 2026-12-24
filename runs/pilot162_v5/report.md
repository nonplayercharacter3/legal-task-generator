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
| qwen3-small | 3 | 0.00: 1, 0.33: 2 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s162-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s162-m0002 | accepted | train | qwen3-small 0.33 |  |
| s162-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: industrial textiles (1), event furniture rental (1), marine shipping (1)
- Agreement types: master services agreement (1), stock purchase agreement (1), asset purchase agreement (1)
- Issue types: governing_law_mismatch (3), missing_assignment_restriction (2), uncapped_indemnity (2), expired_notice_window (2), liability_cap_carveout (2), defined_term_inconsistency (2), survival_gap (2), exclusivity_scope (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 244372 | 16457 | 0 |
| drafter | 10 | 645640 | 121056 | 0 |
| fact_extractor | 1 | 123233 | 5372 | 0 |
| fact_matcher | 1 | 1634 | 192 | 0 |
| instruction_writer | 1 | 1337 | 145 | 0 |
| issue_solo_verifier | 8 | 144466 | 3932 | 0 |
| issue_verifier | 6 | 689826 | 4823 | 0 |
| judge | 17 | 186519 | 21205 | 0 |
| rubric_writer | 1 | 8454 | 2597 | 0 |
| solver | 593 | 15882790 | 424980 | 17 |
