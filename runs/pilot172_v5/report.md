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
| solver_check | 3 | 0 | 0 | 3 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**3 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s172-m0001 | accepted (label pending) | train |  |  |
| s172-m0002 | accepted (label pending) | train |  |  |
| s172-m0003 | accepted (label pending) | dev |  |  |

## Variety

- Industries: orthopedic implants (1), used car auctions (1), battery recycling (1)
- Agreement types: asset purchase agreement (2), supply agreement (1)
- Issue types: liability_cap_carveout (2), missing_assignment_restriction (2), defined_term_inconsistency (2), uncapped_indemnity (2), change_of_control_consent (2), survival_gap (1), governing_law_mismatch (1), auto_renewal (1), expired_notice_window (1), exclusivity_scope (1)
- Party names used in more than one matter: ostrander in s172-m0001, s172-m0002
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 6 | 616236 | 49051 | 0 |
| drafter | 25 | 1458142 | 301258 | 0 |
| fact_extractor | 3 | 307332 | 10457 | 0 |
| fact_matcher | 2 | 3419 | 490 | 0 |
| instruction_writer | 3 | 3952 | 548 | 0 |
| issue_solo_verifier | 18 | 294090 | 8940 | 0 |
| issue_verifier | 15 | 1422402 | 15066 | 0 |
| judge | 9 | 71998 | 7974 | 0 |
| ledger_writer | 5 | 26358 | 75516 | 0 |
| rubric_writer | 3 | 24038 | 7865 | 0 |
