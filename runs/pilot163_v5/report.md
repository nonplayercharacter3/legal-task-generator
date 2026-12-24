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
| solver_check | 3 | 3 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 3 | 0.00: 3 |

**3 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s163-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s163-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s163-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: solar panel installation (1), orthopedic implants (1), used car auctions (1)
- Agreement types: supply agreement (2), software license agreement (1)
- Issue types: governing_law_mismatch (2), expired_notice_window (2), missing_assignment_restriction (2), liability_cap_carveout (2), uncapped_indemnity (2), change_of_control_consent (2), auto_renewal (2), exclusivity_scope (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 586288 | 49421 | 0 |
| drafter | 25 | 1240173 | 294550 | 0 |
| fact_extractor | 3 | 292857 | 10902 | 0 |
| fact_matcher | 2 | 4651 | 725 | 0 |
| instruction_writer | 3 | 3929 | 427 | 0 |
| issue_solo_verifier | 22 | 323517 | 8571 | 0 |
| issue_verifier | 16 | 1450128 | 15555 | 0 |
| judge | 21 | 195323 | 19507 | 0 |
| ledger_writer | 4 | 21264 | 57927 | 0 |
| rubric_writer | 3 | 23943 | 8398 | 0 |
| solver | 473 | 12449223 | 339127 | 5 |
