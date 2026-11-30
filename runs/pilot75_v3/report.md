# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 2 | 1 | 0 |
| consistency | 2 | 1 | 1 | 0 |
| issue_check | 1 | 1 | 0 | 0 |
| leak_check | 1 | 1 | 0 | 0 |
| rubric_trace | 1 | 1 | 0 | 0 |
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
| s75-m0001 | accepted (label pending) | dev |  |  |
| s75-m0002 | rejected at ledger_schema |  |  | errors: ["all issues sit in one document; spread them across documents"] |
| s75-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F6", "key": "APA forum", "filename": "asset_purchase_agreement.md", "ledger": "Delaware Court of Chancery (exclusive)", "document": "the  |

## Variety

- Industries: organic dairy (1), precision agriculture drones (1), commercial laundry services (1)
- Agreement types: software license agreement (1), distribution agreement (1), asset purchase agreement (1)
- Issue types: missing_assignment_restriction (2), governing_law_mismatch (2), expired_notice_window (2), defined_term_inconsistency (2), uncapped_indemnity (2), liability_cap_carveout (1), exclusivity_scope (1), change_of_control_consent (1), auto_renewal (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 213784 | 10890 | 0 |
| drafter | 17 | 1330351 | 197332 | 0 |
| fact_extractor | 2 | 207253 | 8832 | 0 |
| fact_matcher | 3 | 6142 | 2038 | 0 |
| instruction_writer | 1 | 1312 | 147 | 0 |
| issue_solo_verifier | 8 | 123029 | 3557 | 0 |
| issue_verifier | 5 | 503590 | 5075 | 0 |
| judge | 3 | 17684 | 2125 | 0 |
| rubric_writer | 1 | 7549 | 2008 | 0 |
