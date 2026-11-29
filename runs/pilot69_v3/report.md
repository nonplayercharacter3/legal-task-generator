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
| s69-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s69-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s69-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: data center cooling (1), specialty pharmaceuticals (1), concert promotion (1)
- Agreement types: software license agreement (1), distribution agreement (1), supply agreement (1)
- Issue types: missing_assignment_restriction (2), uncapped_indemnity (2), liability_cap_carveout (2), expired_notice_window (2), exclusivity_scope (1), defined_term_inconsistency (1), change_of_control_consent (1), governing_law_mismatch (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 549992 | 51947 | 0 |
| drafter | 24 | 1179631 | 274299 | 0 |
| fact_extractor | 3 | 280707 | 12284 | 0 |
| fact_matcher | 3 | 5465 | 1544 | 0 |
| instruction_writer | 3 | 3916 | 423 | 0 |
| issue_solo_verifier | 16 | 230482 | 7029 | 0 |
| issue_verifier | 13 | 1133414 | 9734 | 0 |
| judge | 21 | 203717 | 18054 | 0 |
| ledger_writer | 6 | 28518 | 66099 | 0 |
| rubric_writer | 3 | 20915 | 5534 | 0 |
| solver | 467 | 11902578 | 338817 | 9 |
