# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
| issue_check | 2 | 2 | 0 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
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
| s94-m0001 | accepted (label pending) | dev |  |  |
| s94-m0002 | accepted (label pending) | train |  |  |
| s94-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F5", "key": "Stock Purchase Agreement dispute forum", "filename": "stock_purchase_agreement.md", "ledger": "Delaware Court of Chancery, e |

## Variety

- Industries: orthopedic implants (1), medical imaging equipment (1), school bus operations (1)
- Agreement types: supply agreement (1), distribution agreement (1), stock purchase agreement (1)
- Issue types: governing_law_mismatch (2), defined_term_inconsistency (2), uncapped_indemnity (2), expired_notice_window (2), missing_assignment_restriction (1), auto_renewal (1), exclusivity_scope (1), change_of_control_consent (1), survival_gap (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 354044 | 30813 | 0 |
| drafter | 24 | 1246856 | 302382 | 0 |
| fact_extractor | 3 | 296024 | 11484 | 0 |
| fact_matcher | 4 | 5991 | 925 | 0 |
| instruction_writer | 2 | 2606 | 300 | 0 |
| issue_solo_verifier | 12 | 177847 | 5825 | 0 |
| issue_verifier | 10 | 833140 | 7792 | 0 |
| judge | 6 | 44634 | 5026 | 0 |
| ledger_writer | 4 | 20911 | 62356 | 0 |
| rubric_writer | 2 | 15978 | 5906 | 0 |
