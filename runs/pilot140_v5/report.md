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
| solver_check | 3 | 0 | 0 | 3 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**3 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s140-m0001 | accepted (label pending) | test |  |  |
| s140-m0002 | accepted (label pending) | train |  |  |
| s140-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: seed genetics (1), craft brewing (1), industrial textiles (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: liability_cap_carveout (2), uncapped_indemnity (2), governing_law_mismatch (2), expired_notice_window (2), survival_gap (2), defined_term_inconsistency (1), exclusivity_scope (1), auto_renewal (1), missing_assignment_restriction (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 657656 | 51146 | 0 |
| drafter | 27 | 1572988 | 332381 | 0 |
| fact_extractor | 3 | 331422 | 11572 | 0 |
| fact_matcher | 3 | 6046 | 940 | 0 |
| instruction_writer | 3 | 3959 | 541 | 0 |
| issue_solo_verifier | 20 | 348389 | 9478 | 0 |
| issue_verifier | 15 | 1542603 | 12494 | 0 |
| judge | 9 | 72944 | 7301 | 0 |
| ledger_writer | 3 | 15704 | 48947 | 0 |
| rubric_writer | 3 | 24229 | 7564 | 0 |
