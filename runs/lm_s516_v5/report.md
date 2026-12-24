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

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s516-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s516-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s516-m0003 | rejected at issue_check |  |  | missing: ["I3"] |

## Variety

- Industries: marine shipping (1), battery recycling (1), used car auctions (1)
- Agreement types: distribution agreement (2), asset purchase agreement (1)
- Issue types: change_of_control_consent (2), governing_law_mismatch (2), defined_term_inconsistency (2), uncapped_indemnity (2), missing_assignment_restriction (2), liability_cap_carveout (2), expired_notice_window (1), exclusivity_scope (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 336774 | 31370 | 0 |
| drafter | 20 | 893987 | 253447 | 0 |
| fact_extractor | 3 | 255679 | 10008 | 0 |
| fact_matcher | 3 | 6678 | 894 | 0 |
| instruction_writer | 2 | 2694 | 314 | 0 |
| issue_solo_verifier | 18 | 310089 | 8896 | 0 |
| issue_verifier | 14 | 1101358 | 12843 | 0 |
| judge | 14 | 132189 | 12143 | 0 |
| ledger_writer | 3 | 15859 | 50715 | 0 |
| rubric_writer | 2 | 15578 | 5728 | 0 |
| solver | 295 | 6293885 | 205874 | 1 |
