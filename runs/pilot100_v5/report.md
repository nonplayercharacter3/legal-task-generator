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
| s100-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s100-m0002 | accepted | test | qwen3-small 0.33 |  |
| s100-m0003 | accepted (unsolved) | test | qwen3-small 0.00 |  |

## Variety

- Industries: solar panel installation (1), commercial laundry services (1), orthopedic implants (1)
- Agreement types: stock purchase agreement (3)
- Issue types: change_of_control_consent (3), uncapped_indemnity (2), missing_assignment_restriction (2), survival_gap (2), governing_law_mismatch (2), expired_notice_window (2), defined_term_inconsistency (2), liability_cap_carveout (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 170936 | 18588 | 0 |
| drafter | 6 | 288097 | 80915 | 0 |
| fact_extractor | 1 | 83575 | 3637 | 0 |
| fact_matcher | 1 | 2049 | 796 | 0 |
| instruction_writer | 1 | 1296 | 139 | 0 |
| issue_solo_verifier | 8 | 165563 | 4215 | 0 |
| issue_verifier | 5 | 392081 | 4212 | 0 |
| judge | 15 | 167000 | 18320 | 0 |
| rubric_writer | 1 | 8298 | 2684 | 0 |
| solver | 487 | 13419717 | 457400 | 1 |
