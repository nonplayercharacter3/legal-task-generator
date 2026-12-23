# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 3 | 0 | 0 |
| rubric_trace | 3 | 3 | 0 | 0 |
| rubric_tests | 3 | 2 | 1 | 0 |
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
| s158-m0001 | accepted (label pending) | test |  |  |
| s158-m0002 | rejected at rubric_tests |  |  | flawed_wrongly_fails: ["C7"] |
| s158-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: data center cooling (1), craft brewing (1), specialty pharmaceuticals (1)
- Agreement types: asset purchase agreement (2), master services agreement (1)
- Issue types: liability_cap_carveout (3), survival_gap (2), uncapped_indemnity (2), defined_term_inconsistency (2), governing_law_mismatch (2), expired_notice_window (2), missing_assignment_restriction (1), change_of_control_consent (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 333534 | 37232 | 0 |
| drafter | 6 | 213852 | 69480 | 0 |
| fact_extractor | 2 | 163152 | 5950 | 0 |
| fact_matcher | 2 | 3917 | 384 | 0 |
| instruction_writer | 1 | 1319 | 147 | 0 |
| issue_solo_verifier | 14 | 221209 | 6522 | 0 |
| issue_verifier | 11 | 829420 | 11138 | 0 |
| judge | 6 | 52364 | 5051 | 0 |
| ledger_writer | 2 | 10582 | 30453 | 0 |
| rubric_writer | 2 | 16129 | 5783 | 0 |
