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

Bundled issue criteria (`gates.check_bundling`): 1 matter(s) flagged in the final rubric; 0 repair(s) ran, 0 cleared.

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 3 | 0.00: 3 |

**3 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s149-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s149-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s149-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: marine shipping (1), craft brewing (1), industrial textiles (1)
- Agreement types: stock purchase agreement (1), master services agreement (1), software license agreement (1)
- Issue types: missing_assignment_restriction (3), liability_cap_carveout (2), expired_notice_window (2), uncapped_indemnity (2), governing_law_mismatch (2), exclusivity_scope (2), change_of_control_consent (1), defined_term_inconsistency (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 605066 | 50269 | 0 |
| drafter | 25 | 1313000 | 302041 | 0 |
| fact_extractor | 3 | 301587 | 12295 | 0 |
| fact_matcher | 3 | 5606 | 777 | 0 |
| instruction_writer | 3 | 3940 | 568 | 0 |
| issue_solo_verifier | 20 | 312234 | 8942 | 0 |
| issue_verifier | 16 | 1517908 | 14471 | 0 |
| judge | 29 | 274801 | 30833 | 1 |
| ledger_writer | 3 | 15734 | 44976 | 0 |
| rubric_writer | 3 | 24613 | 7824 | 0 |
| solver | 569 | 14899259 | 404659 | 8 |
