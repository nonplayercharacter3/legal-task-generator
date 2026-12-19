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
| s131-m0001 | accepted (label pending) | dev |  |  |
| s131-m0002 | accepted (label pending) | train |  |  |
| s131-m0003 | accepted (label pending) | dev |  |  |

## Variety

- Industries: seed genetics (1), boutique hotels (1), precision agriculture drones (1)
- Agreement types: distribution agreement (1), supply agreement (1), asset purchase agreement (1)
- Issue types: change_of_control_consent (3), exclusivity_scope (2), uncapped_indemnity (2), missing_assignment_restriction (2), liability_cap_carveout (2), expired_notice_window (1), defined_term_inconsistency (1), governing_law_mismatch (1), auto_renewal (1), survival_gap (1)
- Party names used in more than one matter: pellworth in s131-m0001, s131-m0003
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 588364 | 49411 | 0 |
| drafter | 24 | 1247146 | 293278 | 0 |
| fact_extractor | 3 | 292305 | 9947 | 0 |
| fact_matcher | 2 | 2918 | 336 | 0 |
| instruction_writer | 3 | 3923 | 467 | 0 |
| issue_solo_verifier | 20 | 312798 | 10080 | 0 |
| issue_verifier | 16 | 1425430 | 14305 | 0 |
| judge | 9 | 71303 | 7122 | 0 |
| ledger_writer | 4 | 21294 | 56519 | 0 |
| rubric_writer | 3 | 24085 | 8263 | 0 |
