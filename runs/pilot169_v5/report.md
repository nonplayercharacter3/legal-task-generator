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
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s169-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F3", "key": "Software License Agreement renewal term length", "filename": "software_license_agreement.md", "ledger": "36 months each", "d |
| s169-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s169-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: industrial textiles (1), architectural glass (1), pet food manufacturing (1)
- Agreement types: software license agreement (1), stock purchase agreement (1), master services agreement (1)
- Issue types: uncapped_indemnity (3), governing_law_mismatch (2), change_of_control_consent (2), missing_assignment_restriction (2), expired_notice_window (1), defined_term_inconsistency (1), auto_renewal (1), exclusivity_scope (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 451618 | 31007 | 0 |
| drafter | 25 | 1326400 | 292321 | 0 |
| fact_extractor | 3 | 295647 | 11487 | 0 |
| fact_matcher | 3 | 6456 | 1730 | 0 |
| instruction_writer | 2 | 2606 | 272 | 0 |
| issue_solo_verifier | 10 | 173077 | 4773 | 0 |
| issue_verifier | 9 | 946683 | 8272 | 0 |
| judge | 16 | 142741 | 14867 | 0 |
| ledger_writer | 1 | 5221 | 13398 | 0 |
| rubric_writer | 2 | 15098 | 4101 | 0 |
| solver | 397 | 10094111 | 474008 | 11 |
