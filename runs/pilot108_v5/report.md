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
| s108-m0001 | accepted (label pending) | train |  |  |
| s108-m0002 | accepted (label pending) | train |  |  |
| s108-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: solar panel installation (1), water treatment chemicals (1), marine shipping (1)
- Agreement types: software license agreement (1), asset purchase agreement (1), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (3), liability_cap_carveout (2), governing_law_mismatch (2), defined_term_inconsistency (1), uncapped_indemnity (1), auto_renewal (1), exclusivity_scope (1), change_of_control_consent (1), expired_notice_window (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 640278 | 47350 | 0 |
| drafter | 25 | 1417359 | 323420 | 0 |
| fact_extractor | 3 | 319921 | 10646 | 0 |
| fact_matcher | 2 | 3362 | 425 | 0 |
| instruction_writer | 3 | 3931 | 445 | 0 |
| issue_solo_verifier | 14 | 222297 | 7637 | 0 |
| issue_verifier | 14 | 1366586 | 13133 | 0 |
| judge | 9 | 69288 | 7215 | 0 |
| ledger_writer | 4 | 20938 | 61952 | 0 |
| rubric_writer | 3 | 22723 | 7633 | 0 |
