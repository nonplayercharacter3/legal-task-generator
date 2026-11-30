# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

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
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s73-m0001 | rejected at ledger_schema |  |  | errors: ["all issues sit in one document; spread them across documents"] |
| s73-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s73-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: industrial textiles (1), battery recycling (1), veterinary diagnostics (1)
- Agreement types: supply agreement (1), software license agreement (1), distribution agreement (1)
- Issue types: expired_notice_window (3), defined_term_inconsistency (2), change_of_control_consent (2), uncapped_indemnity (2), missing_assignment_restriction (1), liability_cap_carveout (1), exclusivity_scope (1), governing_law_mismatch (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 472509 | 26654 | 0 |
| drafter | 15 | 976933 | 189638 | 0 |
| fact_extractor | 2 | 189079 | 7718 | 0 |
| fact_matcher | 1 | 1979 | 286 | 0 |
| instruction_writer | 2 | 2610 | 286 | 0 |
| issue_solo_verifier | 14 | 214180 | 5938 | 0 |
| issue_verifier | 9 | 781798 | 8024 | 0 |
| judge | 14 | 119652 | 12870 | 0 |
| ledger_writer | 5 | 25061 | 68269 | 0 |
| rubric_writer | 2 | 14507 | 4477 | 0 |
| solver | 323 | 7813395 | 237598 | 0 |
