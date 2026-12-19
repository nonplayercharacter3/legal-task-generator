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
| qwen3-small | 3 | 0.00: 1, 0.33: 2 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s132-m0001 | accepted | train | qwen3-small 0.33 |  |
| s132-m0002 | accepted | train | qwen3-small 0.33 |  |
| s132-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: event furniture rental (1), specialty pharmaceuticals (1), pet food manufacturing (1)
- Agreement types: stock purchase agreement (2), supply agreement (1)
- Issue types: expired_notice_window (2), missing_assignment_restriction (2), survival_gap (2), uncapped_indemnity (2), defined_term_inconsistency (2), liability_cap_carveout (1), governing_law_mismatch (1), change_of_control_consent (1), exclusivity_scope (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 189054 | 16300 | 0 |
| drafter | 7 | 354410 | 95211 | 0 |
| fact_extractor | 1 | 93446 | 3276 | 0 |
| fact_matcher | 1 | 1393 | 92 | 0 |
| instruction_writer | 1 | 1299 | 143 | 0 |
| issue_solo_verifier | 8 | 152909 | 3706 | 0 |
| issue_verifier | 6 | 525711 | 5115 | 0 |
| judge | 19 | 170431 | 20118 | 0 |
| rubric_writer | 1 | 7880 | 2437 | 0 |
| solver | 741 | 16604866 | 743905 | 32 |
