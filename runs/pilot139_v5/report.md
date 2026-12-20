# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s139-m0001 | accepted | train | qwen3-small 0.33 |  |
| s139-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s139-m0003 | accepted (unsolved) | dev | qwen3-small 0.00 |  |

## Variety

- Industries: commercial bakery (1), architectural glass (1), school bus operations (1)
- Agreement types: software license agreement (1), stock purchase agreement (1), master services agreement (1)
- Issue types: change_of_control_consent (2), defined_term_inconsistency (2), liability_cap_carveout (2), uncapped_indemnity (2), expired_notice_window (2), missing_assignment_restriction (2), governing_law_mismatch (1), survival_gap (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 430692 | 30508 | 0 |
| drafter | 17 | 958902 | 219864 | 0 |
| fact_extractor | 2 | 216060 | 7931 | 0 |
| fact_matcher | 2 | 4197 | 696 | 0 |
| instruction_writer | 2 | 2612 | 299 | 0 |
| issue_solo_verifier | 10 | 173330 | 4952 | 0 |
| issue_verifier | 10 | 1028996 | 10312 | 0 |
| judge | 22 | 206912 | 21566 | 1 |
| rubric_writer | 2 | 15981 | 5023 | 0 |
| solver | 469 | 11706020 | 413006 | 1 |
