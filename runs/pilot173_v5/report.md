# Run report

Backend: `claude_sdk`. Accepted **1 of 3** candidate matters.

## Gates

| Gate | Evaluated | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: | ---: |
| ledger_schema | 3 | 2 | 1 | 0 |
| consistency | 2 | 1 | 1 | 0 |
| issue_check | 1 | 1 | 0 | 0 |
| leak_check | 1 | 1 | 0 | 0 |
| rubric_trace | 1 | 1 | 0 | 0 |
| rubric_tests | 1 | 1 | 0 | 0 |
| decontamination | 1 | 1 | 0 | 0 |
| solver_check | 1 | 0 | 0 | 1 |

## Difficulty

Pass rates of the accepted tasks per labelling model. Difficulty is a label, not a filter: whoever trains picks the band that fits their model.

| Model | Tasks | Pass rate: tasks |
| --- | ---: | --- |

**1 accepted task(s) wait for `ltg label`: solver_check was deferred, so they have no difficulty label and no leak probe yet.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s173-m0001 | accepted (label pending) | train |  |  |
| s173-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F4", "key": "Order of precedence", "filename": "zupith_peimur_software_license_agreement.md", "ledger": "License Agreement, then DPA, the |
| s173-m0003 | rejected at ledger_schema |  |  | errors: ["issue I5 contradicts F4 inside D1, the document that states it; a contradiction needs the fact stated in a different document, otherwise leave it out" |

## Variety

- Industries: cold chain logistics (1), data center cooling (1), seed genetics (1)
- Agreement types: distribution agreement (2), software license agreement (1)
- Issue types: liability_cap_carveout (2), governing_law_mismatch (2), exclusivity_scope (2), uncapped_indemnity (2), change_of_control_consent (2), defined_term_inconsistency (2), expired_notice_window (2), auto_renewal (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 2 | 195984 | 13620 | 0 |
| drafter | 17 | 910283 | 208147 | 0 |
| fact_extractor | 2 | 210575 | 7834 | 0 |
| fact_matcher | 3 | 4874 | 924 | 0 |
| instruction_writer | 1 | 1309 | 156 | 0 |
| issue_solo_verifier | 6 | 101773 | 2543 | 0 |
| issue_verifier | 4 | 368705 | 3592 | 0 |
| judge | 3 | 20984 | 2121 | 0 |
| ledger_writer | 4 | 21055 | 57491 | 0 |
| rubric_writer | 1 | 7437 | 2172 | 0 |
