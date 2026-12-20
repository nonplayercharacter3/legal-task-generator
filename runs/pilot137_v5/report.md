# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 2 | 1 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 0 | 0 | 2 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**2 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s137-m0001 | accepted (label pending) | train |  |  |
| s137-m0002 | rejected at leak_check |  |  | hits: [{"issue": "I4", "phrase": "Lease Guarantee", "in": "closing_side_letter_lease_guarantee.md"}] |
| s137-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: marine shipping (1), cold chain logistics (1), regional airline catering (1)
- Agreement types: asset purchase agreement (1), stock purchase agreement (1), software license agreement (1)
- Issue types: expired_notice_window (3), defined_term_inconsistency (3), uncapped_indemnity (2), liability_cap_carveout (2), missing_assignment_restriction (2), survival_gap (1), change_of_control_consent (1), governing_law_mismatch (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 331136 | 36455 | 0 |
| drafter | 6 | 234898 | 74607 | 0 |
| fact_extractor | 3 | 264410 | 9568 | 0 |
| fact_matcher | 2 | 4798 | 1064 | 0 |
| instruction_writer | 3 | 3967 | 446 | 0 |
| issue_solo_verifier | 22 | 417733 | 10620 | 0 |
| issue_verifier | 17 | 1385528 | 14998 | 0 |
| judge | 6 | 49645 | 5573 | 0 |
| ledger_writer | 1 | 5263 | 16660 | 0 |
| rubric_writer | 2 | 16972 | 5991 | 0 |
