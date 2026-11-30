# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 3 | 0 | 0 |
| consistency | 3 | 3 | 0 | 0 |
| issue_check | 3 | 2 | 1 | 0 |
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
| s74-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s74-m0002 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s74-m0003 | rejected at issue_check |  |  | missing: ["I4"] |

## Variety

- Industries: water treatment chemicals (1), regional airline catering (1), orthopedic implants (1)
- Agreement types: master services agreement (2), stock purchase agreement (1)
- Issue types: missing_assignment_restriction (2), defined_term_inconsistency (2), governing_law_mismatch (2), uncapped_indemnity (2), liability_cap_carveout (2), expired_notice_window (2), exclusivity_scope (2), change_of_control_consent (1), survival_gap (1), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 469204 | 33001 | 0 |
| drafter | 26 | 1462727 | 327064 | 0 |
| fact_extractor | 3 | 328953 | 11490 | 0 |
| fact_matcher | 2 | 4944 | 1010 | 0 |
| instruction_writer | 2 | 2608 | 264 | 0 |
| issue_solo_verifier | 22 | 375229 | 10261 | 0 |
| issue_verifier | 17 | 1738463 | 15095 | 0 |
| judge | 14 | 129546 | 12990 | 0 |
| ledger_writer | 3 | 15159 | 55089 | 0 |
| rubric_writer | 2 | 15633 | 4660 | 0 |
| solver | 350 | 10162069 | 228510 | 0 |
