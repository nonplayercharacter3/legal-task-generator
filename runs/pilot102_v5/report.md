# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 1 | 1 | 0 |
| rubric_tests | 1 | 1 | 0 | 0 |
| decontamination | 1 | 1 | 0 | 0 |
| solver_check | 1 | 0 | 0 | 1 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**1 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s102-m0001 | rejected at rubric_trace |  |  | errors: ["negative criterion C11 is about distractor D7; grade only wrong conclusions"] |
| s102-m0002 | accepted (label pending) | train |  |  |
| s102-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F7", "key": "Change of Control threshold", "filename": "pidel_beilaix_distribution_agreement.md", "ledger": "acquisition of more than 50% |

## Variety

- Industries: elevator maintenance (1), organic dairy (1), craft brewing (1)
- Agreement types: distribution agreement (2), asset purchase agreement (1)
- Issue types: change_of_control_consent (2), governing_law_mismatch (2), uncapped_indemnity (2), expired_notice_window (2), survival_gap (1), liability_cap_carveout (1), defined_term_inconsistency (1), exclusivity_scope (1), missing_assignment_restriction (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 226024 | 14300 | 0 |
| drafter | 7 | 305016 | 88299 | 0 |
| fact_extractor | 2 | 196570 | 7622 | 0 |
| fact_matcher | 3 | 4745 | 651 | 0 |
| instruction_writer | 1 | 1306 | 137 | 0 |
| issue_solo_verifier | 8 | 148402 | 3887 | 0 |
| issue_verifier | 6 | 630577 | 5976 | 0 |
| rubric_writer | 1 | 9182 | 2946 | 0 |
