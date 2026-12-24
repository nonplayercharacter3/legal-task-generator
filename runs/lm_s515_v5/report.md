# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 2 | 1 | 0 |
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
| qwen3-small | 2 | 0.00: 1, 0.33: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s515-m0001 | accepted | train | qwen3-small 0.33 |  |
| s515-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s515-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F8", "key": "MSA order of precedence", "filename": "steiveil_vaidex_master_services_agreement.md", "ledger": "DPA (as to Processing of Pe |

## Variety

- Industries: industrial textiles (1), video game publishing (1), orthopedic implants (1)
- Agreement types: stock purchase agreement (1), software license agreement (1), master services agreement (1)
- Issue types: change_of_control_consent (3), uncapped_indemnity (3), liability_cap_carveout (3), defined_term_inconsistency (2), missing_assignment_restriction (2), governing_law_mismatch (2), expired_notice_window (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 366666 | 29391 | 0 |
| drafter | 21 | 994696 | 257714 | 0 |
| fact_extractor | 3 | 258909 | 11781 | 0 |
| fact_matcher | 4 | 7819 | 1653 | 0 |
| instruction_writer | 2 | 2659 | 283 | 0 |
| issue_solo_verifier | 12 | 216176 | 5513 | 0 |
| issue_verifier | 12 | 1014768 | 9816 | 0 |
| judge | 41 | 183687 | 20724 | 21 |
| ledger_writer | 4 | 21406 | 66573 | 0 |
| rubric_writer | 2 | 16332 | 5387 | 0 |
| solver | 321 | 7511242 | 333394 | 4 |
