# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 1 | 2 | 0 |
| issue_check | 1 | 1 | 0 | 0 |
| leak_check | 1 | 1 | 0 | 0 |
| rubric_trace | 1 | 1 | 0 | 0 |
| rubric_tests | 1 | 1 | 0 | 0 |
| decontamination | 1 | 1 | 0 | 0 |
| solver_check | 1 | 1 | 0 | 0 |

Bundled issue criteria (`gates.check_bundling`): 1 matter(s) flagged in the final rubric; 0 repair(s) ran, 0 cleared.

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 1 | 0.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s525-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F6", "key": "Asset Purchase Agreement governing law", "filename": "closing_checklist.md", "ledger": "State of Delaware", "document": "Sta |
| s525-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s525-m0003 | rejected at consistency |  |  | mismatches: [{"fact": "F5", "key": "SPA definition of Fundamental Representations", "filename": "stock_purchase_agreement.md", "ledger": "Representations in Sec |

## Variety

- Industries: water treatment chemicals (1), school bus operations (1), concert promotion (1)
- Agreement types: asset purchase agreement (1), master services agreement (1), stock purchase agreement (1)
- Issue types: liability_cap_carveout (2), change_of_control_consent (2), expired_notice_window (2), uncapped_indemnity (1), missing_assignment_restriction (1), survival_gap (1), exclusivity_scope (1), governing_law_mismatch (1), auto_renewal (1), defined_term_inconsistency (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 244588 | 16795 | 0 |
| drafter | 30 | 2000157 | 389692 | 0 |
| fact_extractor | 3 | 390906 | 13307 | 0 |
| fact_matcher | 5 | 7877 | 1478 | 0 |
| instruction_writer | 1 | 1334 | 134 | 0 |
| issue_solo_verifier | 8 | 115164 | 3591 | 0 |
| issue_verifier | 5 | 578251 | 4577 | 0 |
| judge | 7 | 65208 | 6010 | 0 |
| ledger_writer | 5 | 26314 | 75751 | 0 |
| rubric_writer | 1 | 8066 | 2515 | 0 |
| solver | 176 | 4912617 | 112772 | 1 |
