# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 3 | 0 | 0 |
| rubric_trace | 3 | 2 | 1 | 0 |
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
| s97-m0001 | rejected at rubric_trace |  |  | errors: ["negative criterion C10 is about distractor D7; grade only wrong conclusions"] |
| s97-m0002 | accepted (label pending) | test |  |  |
| s97-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: regional airline catering (1), independent film distribution (1), concert promotion (1)
- Agreement types: stock purchase agreement (2), supply agreement (1)
- Issue types: uncapped_indemnity (3), missing_assignment_restriction (3), change_of_control_consent (2), liability_cap_carveout (2), governing_law_mismatch (2), survival_gap (2), defined_term_inconsistency (2), exclusivity_scope (1), expired_notice_window (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 694440 | 53154 | 0 |
| drafter | 27 | 1675298 | 346927 | 0 |
| fact_extractor | 3 | 348226 | 11590 | 0 |
| fact_matcher | 3 | 4359 | 620 | 0 |
| instruction_writer | 3 | 3935 | 444 | 0 |
| issue_solo_verifier | 20 | 374281 | 9339 | 0 |
| issue_verifier | 18 | 1951060 | 15755 | 0 |
| judge | 6 | 52687 | 5817 | 0 |
| ledger_writer | 1 | 5352 | 22818 | 0 |
| rubric_writer | 3 | 25444 | 8797 | 0 |
