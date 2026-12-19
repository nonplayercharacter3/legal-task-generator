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
| qwen3-small | 2 | 0.00: 1, 0.67: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s127-m0001 | accepted | train | qwen3-small 0.67 |  |
| s127-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F6", "key": "Order of precedence (Supply Agreement)", "filename": "malt_supply_agreement.md", "ledger": "signed amendments; Supply Agreem |
| s127-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: used car auctions (1), craft brewing (1), seed genetics (1)
- Agreement types: asset purchase agreement (1), supply agreement (1), stock purchase agreement (1)
- Issue types: defined_term_inconsistency (3), change_of_control_consent (2), liability_cap_carveout (2), survival_gap (2), expired_notice_window (2), missing_assignment_restriction (2), uncapped_indemnity (2), governing_law_mismatch (1), auto_renewal (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 457000 | 39512 | 0 |
| drafter | 27 | 1703641 | 352772 | 0 |
| fact_extractor | 3 | 346758 | 13428 | 0 |
| fact_matcher | 4 | 5970 | 1106 | 0 |
| instruction_writer | 2 | 2648 | 294 | 0 |
| issue_solo_verifier | 18 | 369194 | 9402 | 0 |
| issue_verifier | 12 | 1279562 | 11029 | 0 |
| judge | 20 | 205303 | 23877 | 1 |
| ledger_writer | 4 | 21420 | 83530 | 0 |
| rubric_writer | 2 | 17348 | 6406 | 0 |
| solver | 659 | 18880281 | 554987 | 10 |
