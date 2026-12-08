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
| qwen3-small | 3 | 0.00: 1, 0.67: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s101-m0001 | accepted | train | qwen3-small 1.00 |  |
| s101-m0002 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s101-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: used car auctions (1), medical imaging equipment (1), video game publishing (1)
- Agreement types: asset purchase agreement (1), stock purchase agreement (1), supply agreement (1)
- Issue types: governing_law_mismatch (2), expired_notice_window (2), change_of_control_consent (2), missing_assignment_restriction (2), survival_gap (1), liability_cap_carveout (1), exclusivity_scope (1), defined_term_inconsistency (1), auto_renewal (1), uncapped_indemnity (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 559854 | 49885 | 0 |
| drafter | 21 | 1049179 | 282383 | 0 |
| fact_extractor | 3 | 280009 | 11164 | 0 |
| fact_matcher | 2 | 2961 | 654 | 0 |
| instruction_writer | 3 | 3921 | 480 | 0 |
| issue_solo_verifier | 15 | 259204 | 7023 | 0 |
| issue_verifier | 14 | 1189014 | 12693 | 0 |
| judge | 21 | 198211 | 22197 | 0 |
| ledger_writer | 5 | 26267 | 64132 | 0 |
| rubric_writer | 3 | 22325 | 7669 | 0 |
| solver | 446 | 10826701 | 327745 | 1 |
