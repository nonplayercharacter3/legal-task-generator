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
| s136-m0001 | accepted (label pending) | train |  |  |
| s136-m0002 | accepted (label pending) | train |  |  |
| s136-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: independent film distribution (1), boutique hotels (1), specialty pharmaceuticals (1)
- Agreement types: master services agreement (2), asset purchase agreement (1)
- Issue types: governing_law_mismatch (3), liability_cap_carveout (2), expired_notice_window (2), missing_assignment_restriction (2), uncapped_indemnity (2), defined_term_inconsistency (2), exclusivity_scope (1), change_of_control_consent (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 576178 | 52218 | 0 |
| drafter | 23 | 1205470 | 283617 | 0 |
| fact_extractor | 3 | 283790 | 10402 | 0 |
| fact_matcher | 3 | 4578 | 526 | 0 |
| instruction_writer | 3 | 3963 | 530 | 0 |
| issue_solo_verifier | 20 | 351151 | 9784 | 0 |
| issue_verifier | 16 | 1418999 | 16095 | 0 |
| judge | 9 | 74558 | 7982 | 0 |
| ledger_writer | 4 | 21186 | 72678 | 0 |
| rubric_writer | 3 | 25273 | 8056 | 0 |
