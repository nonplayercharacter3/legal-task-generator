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
| s128-m0001 | accepted (label pending) | train |  |  |
| s128-m0002 | accepted (label pending) | test |  |  |
| s128-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: precision agriculture drones (1), dental clinics (1), solar panel installation (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: survival_gap (3), liability_cap_carveout (2), uncapped_indemnity (2), expired_notice_window (2), governing_law_mismatch (2), missing_assignment_restriction (2), defined_term_inconsistency (1), change_of_control_consent (1)
- Party names used in more than one matter: ostrander in s128-m0002, s128-m0003
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 490736 | 32958 | 0 |
| drafter | 9 | 581686 | 119759 | 0 |
| fact_extractor | 3 | 357382 | 12905 | 0 |
| fact_matcher | 3 | 5676 | 727 | 0 |
| instruction_writer | 1 | 1299 | 169 | 0 |
| issue_solo_verifier | 20 | 388188 | 9128 | 0 |
| issue_verifier | 15 | 1663378 | 13617 | 0 |
| judge | 9 | 68469 | 8201 | 0 |
| ledger_writer | 2 | 10448 | 20029 | 0 |
| rubric_writer | 1 | 7220 | 2516 | 0 |
