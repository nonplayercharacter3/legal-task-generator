# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| qwen3-small | 3 | 0.00: 2, 0.67: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s144-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s144-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s144-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: commercial laundry services (1), specialty pharmaceuticals (1), event furniture rental (1)
- Agreement types: software license agreement (1), supply agreement (1), master services agreement (1)
- Issue types: auto_renewal (3), change_of_control_consent (2), uncapped_indemnity (2), governing_law_mismatch (2), expired_notice_window (2), missing_assignment_restriction (2), exclusivity_scope (1), defined_term_inconsistency (1), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 194698 | 20922 | 0 |
| fact_extractor | 1 | 97708 | 3602 | 0 |
| issue_solo_verifier | 6 | 72906 | 2517 | 0 |
| issue_verifier | 5 | 454168 | 4094 | 0 |
| judge | 17 | 168589 | 17616 | 0 |
| solver | 538 | 13682028 | 304544 | 7 |
