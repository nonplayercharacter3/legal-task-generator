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
| s171-m0001 | accepted (label pending) | train |  |  |
| s171-m0002 | accepted (label pending) | train |  |  |
| s171-m0003 | accepted (label pending) | train |  |  |

## Variety

- Industries: event furniture rental (1), school bus operations (1), marine shipping (1)
- Agreement types: stock purchase agreement (2), distribution agreement (1)
- Issue types: uncapped_indemnity (3), liability_cap_carveout (2), change_of_control_consent (2), survival_gap (2), governing_law_mismatch (2), defined_term_inconsistency (1), expired_notice_window (1), missing_assignment_restriction (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: ostrander in s171-m0002, s171-m0003; renata in s171-m0001, s171-m0002
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 686118 | 49095 | 0 |
| drafter | 28 | 1731862 | 343799 | 0 |
| fact_extractor | 3 | 347222 | 12980 | 0 |
| fact_matcher | 3 | 4322 | 332 | 0 |
| instruction_writer | 3 | 3911 | 420 | 0 |
| issue_solo_verifier | 18 | 331017 | 8118 | 0 |
| issue_verifier | 16 | 1733501 | 14919 | 0 |
| judge | 9 | 71432 | 8115 | 0 |
| ledger_writer | 4 | 21308 | 77101 | 0 |
| rubric_writer | 3 | 23735 | 7945 | 0 |
