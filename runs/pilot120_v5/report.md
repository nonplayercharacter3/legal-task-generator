# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 3 | 0 | 0 |
| leak_check | 3 | 3 | 0 | 0 |
| rubric_trace | 3 | 3 | 0 | 0 |
| rubric_tests | 3 | 2 | 1 | 0 |
| decontamination | 2 | 2 | 0 | 0 |
| solver_check | 2 | 2 | 0 | 0 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |
| qwen3-small | 2 | 0.33: 1, 0.67: 1 |

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s120-m0001 | rejected at rubric_tests |  |  | gold_fails: ["C9", "C10", "C11", "C12"] |
| s120-m0002 | accepted | train | qwen3-small 0.33 |  |
| s120-m0003 | accepted | train | qwen3-small 0.67 |  |

## Variety

- Industries: boutique hotels (1), commercial laundry services (1), dental clinics (1)
- Agreement types: asset purchase agreement (2), master services agreement (1)
- Issue types: defined_term_inconsistency (3), governing_law_mismatch (3), change_of_control_consent (2), missing_assignment_restriction (2), liability_cap_carveout (2), expired_notice_window (2), auto_renewal (1), uncapped_indemnity (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 557978 | 51136 | 0 |
| drafter | 21 | 1095425 | 275181 | 0 |
| fact_extractor | 3 | 274783 | 10371 | 0 |
| fact_matcher | 3 | 5747 | 1015 | 0 |
| instruction_writer | 3 | 3961 | 428 | 0 |
| issue_solo_verifier | 22 | 400906 | 9842 | 0 |
| issue_verifier | 17 | 1480301 | 15527 | 0 |
| judge | 19 | 192722 | 17688 | 0 |
| ledger_writer | 4 | 21144 | 72905 | 0 |
| rubric_writer | 3 | 24725 | 7889 | 0 |
| solver | 434 | 10858999 | 346525 | 18 |
