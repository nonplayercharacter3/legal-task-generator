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
| solver_check | 2 | 1 | 0 | 1 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.33: 1 |

**1 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s71-m0001 | accepted | train | qwen3-small 0.33 |  |
| s71-m0002 | rejected at issue_check |  |  | missing: ["I3"] |
| s71-m0003 | accepted (label pending) | dev |  |  |

## Variety

- Industries: boutique hotels (1), architectural glass (1), commercial bakery (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: uncapped_indemnity (3), missing_assignment_restriction (2), liability_cap_carveout (2), change_of_control_consent (2), expired_notice_window (2), defined_term_inconsistency (2), governing_law_mismatch (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 434144 | 33360 | 0 |
| drafter | 26 | 1682943 | 345474 | 0 |
| fact_extractor | 3 | 346495 | 10681 | 0 |
| fact_matcher | 3 | 4690 | 598 | 0 |
| instruction_writer | 2 | 2602 | 295 | 0 |
| issue_solo_verifier | 18 | 365988 | 9268 | 0 |
| issue_verifier | 15 | 1623231 | 14836 | 0 |
| judge | 11 | 104363 | 10768 | 0 |
| ledger_writer | 3 | 70781 | 50514 | 0 |
| rubric_writer | 2 | 14666 | 4343 | 0 |
| solver | 228 | 5180994 | 197656 | 10 |
