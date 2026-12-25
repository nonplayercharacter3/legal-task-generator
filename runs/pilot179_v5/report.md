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
| qwen3-small | 3 | 0.00: 3 |

**3 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s179-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s179-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s179-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: regional airline catering (1), elevator maintenance (1), outdoor apparel (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: defined_term_inconsistency (3), liability_cap_carveout (3), uncapped_indemnity (2), survival_gap (2), missing_assignment_restriction (2), change_of_control_consent (2), expired_notice_window (2), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 243100 | 18306 | 0 |
| drafter | 10 | 685051 | 119133 | 0 |
| fact_extractor | 1 | 123009 | 4839 | 0 |
| fact_matcher | 1 | 2250 | 563 | 0 |
| instruction_writer | 1 | 1330 | 155 | 0 |
| issue_solo_verifier | 8 | 145189 | 3608 | 0 |
| issue_verifier | 5 | 574134 | 4654 | 0 |
| judge | 16 | 145054 | 19093 | 0 |
| rubric_writer | 1 | 8065 | 2706 | 0 |
| solver | 534 | 14894172 | 426362 | 4 |
