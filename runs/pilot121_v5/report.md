# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 2 | 1 | 0 |
| consistency | 2 | 2 | 0 | 0 |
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
| qwen3-small | 2 | 0.00: 2 |

**2 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s121-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s121-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s121-m0003 | rejected at ledger_schema |  |  | errors: ["issue I2 contradicts F6 inside D1, the document that states it; a contradiction needs the fact stated in a different document, otherwise leave it out" |

## Variety

- Industries: specialty pharmaceuticals (1), battery recycling (1), solar panel installation (1)
- Agreement types: asset purchase agreement (2), stock purchase agreement (1)
- Issue types: change_of_control_consent (3), liability_cap_carveout (2), expired_notice_window (2), survival_gap (2), defined_term_inconsistency (2), missing_assignment_restriction (1), uncapped_indemnity (1), governing_law_mismatch (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 416852 | 32933 | 0 |
| drafter | 15 | 838230 | 204943 | 0 |
| fact_extractor | 2 | 208240 | 6808 | 0 |
| fact_matcher | 2 | 2901 | 234 | 0 |
| instruction_writer | 2 | 2669 | 390 | 0 |
| issue_solo_verifier | 10 | 192136 | 4384 | 0 |
| issue_verifier | 8 | 787979 | 7053 | 0 |
| judge | 18 | 152605 | 16958 | 1 |
| ledger_writer | 4 | 21057 | 66786 | 0 |
| rubric_writer | 2 | 14478 | 4899 | 0 |
| solver | 560 | 14705690 | 317533 | 13 |
