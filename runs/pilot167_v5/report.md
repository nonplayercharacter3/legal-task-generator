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
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s167-m0001 | accepted | test | qwen3-small 0.33 |  |
| s167-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s167-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: marine shipping (1), orthopedic implants (1), used car auctions (1)
- Agreement types: supply agreement (1), software license agreement (1), stock purchase agreement (1)
- Issue types: defined_term_inconsistency (2), governing_law_mismatch (2), change_of_control_consent (2), liability_cap_carveout (2), uncapped_indemnity (2), expired_notice_window (1), auto_renewal (1), missing_assignment_restriction (1), exclusivity_scope (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 629374 | 44013 | 0 |
| drafter | 27 | 1552509 | 316239 | 0 |
| fact_extractor | 3 | 316692 | 11979 | 0 |
| fact_matcher | 3 | 7094 | 1211 | 0 |
| instruction_writer | 3 | 3920 | 444 | 0 |
| issue_solo_verifier | 18 | 273687 | 8245 | 0 |
| issue_verifier | 15 | 1474903 | 14179 | 0 |
| judge | 21 | 186222 | 20870 | 0 |
| ledger_writer | 5 | 26531 | 82098 | 0 |
| rubric_writer | 3 | 23583 | 7579 | 0 |
| solver | 490 | 13157562 | 386351 | 8 |
