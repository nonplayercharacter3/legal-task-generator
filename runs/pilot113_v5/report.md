# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 2 | 1 | 0 |
| leak_check | 2 | 2 | 0 | 0 |
| rubric_trace | 2 | 2 | 0 | 0 |
| rubric_tests | 2 | 2 | 0 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 2 | 0 | 0 |

Bundled issue criteria (`gates.check_bundling`): 2 matter(s) flagged in the final rubric; 0 repair(s) ran, 0 cleared.

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 1, 0.33: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s113-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s113-m0002 | rejected at issue_check |  |  | missing: ["I6"] |
| s113-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: organic dairy (1), commercial bakery (1), used car auctions (1)
- Agreement types: supply agreement (1), software license agreement (1), asset purchase agreement (1)
- Issue types: change_of_control_consent (3), uncapped_indemnity (2), exclusivity_scope (2), expired_notice_window (2), governing_law_mismatch (2), defined_term_inconsistency (2), liability_cap_carveout (1), auto_renewal (1), missing_assignment_restriction (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 369664 | 34817 | 0 |
| drafter | 25 | 1284908 | 300946 | 0 |
| fact_extractor | 3 | 293866 | 12371 | 0 |
| fact_matcher | 3 | 7252 | 1754 | 0 |
| instruction_writer | 2 | 2642 | 298 | 0 |
| issue_solo_verifier | 22 | 341530 | 11141 | 0 |
| issue_verifier | 17 | 1568378 | 14542 | 0 |
| judge | 14 | 135197 | 16641 | 0 |
| ledger_writer | 3 | 15879 | 60261 | 0 |
| rubric_writer | 2 | 17010 | 5769 | 0 |
| solver | 294 | 7582902 | 291183 | 0 |
