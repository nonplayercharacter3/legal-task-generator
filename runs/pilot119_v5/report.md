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

Bundled issue criteria (`gates.check_bundling`): 1 matter(s) flagged in the final rubric; 0 repair(s) ran, 0 cleared.

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 3 | 0.00: 2, 0.33: 1 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s119-m0001 | accepted | train | qwen3-small 0.33 |  |
| s119-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s119-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: concert promotion (1), data center cooling (1), industrial textiles (1)
- Agreement types: distribution agreement (1), master services agreement (1), supply agreement (1)
- Issue types: change_of_control_consent (2), expired_notice_window (2), uncapped_indemnity (2), governing_law_mismatch (2), missing_assignment_restriction (2), auto_renewal (2), defined_term_inconsistency (2), liability_cap_carveout (2), exclusivity_scope (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 182514 | 19742 | 0 |
| drafter | 7 | 319323 | 94904 | 0 |
| fact_extractor | 1 | 90765 | 3590 | 0 |
| fact_matcher | 2 | 4167 | 1057 | 0 |
| instruction_writer | 1 | 1327 | 151 | 0 |
| issue_solo_verifier | 8 | 135468 | 3664 | 0 |
| issue_verifier | 6 | 505418 | 6011 | 0 |
| judge | 25 | 224236 | 26604 | 2 |
| rubric_writer | 1 | 8055 | 3140 | 0 |
| solver | 855 | 17379214 | 521726 | 22 |
