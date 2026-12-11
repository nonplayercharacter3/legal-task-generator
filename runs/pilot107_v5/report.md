# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.
2 matters were reloaded from an earlier run; model calls below cover this run only.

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
| qwen3-small | 2 | 0.00: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s107-m0001 | rejected at consistency |  |  | mismatches: [{"fact": "F6", "key": "MSA Change of Control threshold", "filename": "master_services_agreement.md", "ledger": "Direct or indirect acquisition of m |
| s107-m0002 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s107-m0003 | accepted | dev | qwen3-small 1.00 |  |

## Variety

- Industries: medical imaging equipment (1), architectural glass (1), seed genetics (1)
- Agreement types: master services agreement (1), asset purchase agreement (1), software license agreement (1)
- Issue types: change_of_control_consent (3), liability_cap_carveout (2), auto_renewal (2), governing_law_mismatch (1), uncapped_indemnity (1), missing_assignment_restriction (1), defined_term_inconsistency (1), survival_gap (1), expired_notice_window (1), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 260434 | 15136 | 0 |
| fact_extractor | 1 | 651438 | 4279 | 0 |
| fact_matcher | 1 | 1480 | 368 | 0 |
| issue_solo_verifier | 6 | 124275 | 3004 | 0 |
| issue_verifier | 6 | 734695 | 5205 | 0 |
| judge | 11 | 108223 | 11398 | 0 |
| solver | 337 | 8113979 | 245096 | 0 |
