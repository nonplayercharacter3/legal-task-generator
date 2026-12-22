# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 2 | 1 | 0 |
| consistency | 2 | 2 | 0 | 0 |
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
| s152-m0001 | rejected at ledger_schema |  |  | errors: ["issue I3 contradicts F4 inside D1, the document that states it; a contradiction needs the fact stated in a different document, otherwise leave it out" |
| s152-m0002 | accepted (label pending) | train |  |  |
| s152-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: orthopedic implants (1), commercial bakery (1), battery recycling (1)
- Agreement types: master services agreement (1), stock purchase agreement (1), software license agreement (1)
- Issue types: expired_notice_window (3), missing_assignment_restriction (2), liability_cap_carveout (2), change_of_control_consent (1), defined_term_inconsistency (1), uncapped_indemnity (1), governing_law_mismatch (1), survival_gap (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 385158 | 30783 | 0 |
| drafter | 16 | 784183 | 193261 | 0 |
| fact_extractor | 2 | 192648 | 7013 | 0 |
| fact_matcher | 2 | 3409 | 445 | 0 |
| instruction_writer | 2 | 2605 | 293 | 0 |
| issue_solo_verifier | 12 | 206574 | 5310 | 0 |
| issue_verifier | 10 | 902137 | 9098 | 0 |
| judge | 6 | 44981 | 4595 | 0 |
| rubric_writer | 2 | 14846 | 5282 | 0 |
