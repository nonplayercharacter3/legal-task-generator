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

Bundled issue criteria (`gates.check_bundling`): 1 matter(s) flagged in the final rubric; 0 repair(s) ran, 0 cleared.

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**3 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s130-m0001 | accepted (label pending) | train |  |  |
| s130-m0002 | accepted (label pending) | train |  |  |
| s130-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: independent film distribution (1), outdoor apparel (1), data center cooling (1)
- Agreement types: asset purchase agreement (1), distribution agreement (1), stock purchase agreement (1)
- Issue types: expired_notice_window (2), uncapped_indemnity (2), governing_law_mismatch (2), survival_gap (2), missing_assignment_restriction (1), liability_cap_carveout (1), exclusivity_scope (1), defined_term_inconsistency (1), change_of_control_consent (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 615652 | 48291 | 0 |
| drafter | 19 | 1135314 | 231936 | 0 |
| fact_extractor | 3 | 310211 | 11672 | 0 |
| fact_matcher | 3 | 4820 | 480 | 0 |
| instruction_writer | 3 | 3934 | 430 | 0 |
| issue_solo_verifier | 18 | 285374 | 8156 | 0 |
| issue_verifier | 14 | 1323126 | 12432 | 0 |
| judge | 9 | 69600 | 7369 | 0 |
| ledger_writer | 2 | 10458 | 28720 | 0 |
| rubric_writer | 3 | 22955 | 7662 | 0 |
