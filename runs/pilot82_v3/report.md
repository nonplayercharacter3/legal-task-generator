# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s82-m0001 | accepted (label pending) | train |  |  |
| s82-m0002 | rejected at leak_check |  |  | hits: [{"issue": "I3", "phrase": "Dethwick Employment Agreement", "in": "dethwick_employment_agreement.md"}] |
| s82-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: seed genetics (1), orthopedic implants (1), data center cooling (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: defined_term_inconsistency (2), survival_gap (2), governing_law_mismatch (2), liability_cap_carveout (2), uncapped_indemnity (2), missing_assignment_restriction (2), expired_notice_window (1), change_of_control_consent (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| drafter | 8 | 406036 | 101387 | 0 |
| fact_extractor | 1 | 102500 | 4401 | 0 |
| fact_matcher | 1 | 2046 | 409 | 0 |
| instruction_writer | 1 | 1304 | 143 | 0 |
| issue_solo_verifier | 4 | 66433 | 2999 | 0 |
| issue_verifier | 4 | 380132 | 3126 | 0 |
