# Run report

Backend: `claude_sdk`. Accepted **2 of 3** candidate matters.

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
| qwen3-small | 2 | 0.00: 1, 0.67: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s530-m0001 | accepted | train | qwen3-small 0.67 |  |
| s530-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F8", "key": "Products", "filename": "distribution_agreement.md", "ledger": "ThermaVault passive pallet shippers and ColdTrace data logger |
| s530-m0003 | accepted (unsolved) | train | qwen3-small 0.00 |  |

## Variety

- Industries: orthopedic implants (1), cold chain logistics (1), school bus operations (1)
- Agreement types: distribution agreement (2), stock purchase agreement (1)
- Issue types: change_of_control_consent (3), governing_law_mismatch (3), liability_cap_carveout (2), uncapped_indemnity (2), expired_notice_window (2), missing_assignment_restriction (1), auto_renewal (1), defined_term_inconsistency (1), exclusivity_scope (1), survival_gap (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 438684 | 29104 | 0 |
| drafter | 28 | 1803247 | 337027 | 0 |
| fact_extractor | 3 | 336254 | 13825 | 0 |
| fact_matcher | 4 | 10107 | 1889 | 0 |
| instruction_writer | 2 | 2681 | 303 | 0 |
| issue_solo_verifier | 14 | 244792 | 5996 | 0 |
| issue_verifier | 11 | 1201595 | 10829 | 0 |
| judge | 14 | 128239 | 14909 | 0 |
| ledger_writer | 3 | 16085 | 54535 | 0 |
| rubric_writer | 2 | 17231 | 5326 | 0 |
| solver | 370 | 9432673 | 264421 | 7 |
