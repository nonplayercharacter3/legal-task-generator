# Run report

Backend: `claude_sdk`. Accepted **3 of 3** candidate matters.
1 matters were reloaded from an earlier run; model calls below cover this run only.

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
| s529-m0001 | accepted (unsolved) | test | qwen3-small 0.00 |  |
| s529-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s529-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: organic dairy (1), solar panel installation (1), outdoor apparel (1)
- Agreement types: stock purchase agreement (2), asset purchase agreement (1)
- Issue types: missing_assignment_restriction (2), survival_gap (2), change_of_control_consent (2), expired_notice_window (2), liability_cap_carveout (2), uncapped_indemnity (2), defined_term_inconsistency (2), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 436912 | 33920 | 0 |
| drafter | 8 | 424930 | 97130 | 0 |
| fact_extractor | 2 | 218697 | 7393 | 0 |
| fact_matcher | 1 | 1927 | 161 | 0 |
| instruction_writer | 1 | 1334 | 154 | 0 |
| issue_solo_verifier | 14 | 254113 | 5734 | 0 |
| issue_verifier | 10 | 1024737 | 9978 | 0 |
| judge | 19 | 184441 | 19929 | 0 |
| ledger_writer | 1 | 5290 | 12709 | 0 |
| rubric_writer | 1 | 7938 | 2484 | 0 |
| solver | 529 | 14191650 | 567662 | 10 |
