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
| qwen3-small | 2 | 0.00: 1, 1.00: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s518-m0001 | accepted (unsolved) | dev | qwen3-small 0.00 |  |
| s518-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F4", "key": "Order of precedence among transaction documents", "filename": "tunein_breirox_supply_agreement.md", "ledger": "Amendment, Su |
| s518-m0003 | accepted | train | qwen3-small 1.00 |  |

## Variety

- Industries: dental clinics (1), industrial textiles (1), marine shipping (1)
- Agreement types: asset purchase agreement (1), supply agreement (1), distribution agreement (1)
- Issue types: missing_assignment_restriction (3), expired_notice_window (2), defined_term_inconsistency (2), change_of_control_consent (2), exclusivity_scope (2), survival_gap (1), liability_cap_carveout (1), auto_renewal (1), governing_law_mismatch (1), uncapped_indemnity (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 329790 | 34911 | 0 |
| drafter | 23 | 1164905 | 284563 | 0 |
| fact_extractor | 3 | 281945 | 11807 | 0 |
| fact_matcher | 4 | 6756 | 1196 | 0 |
| instruction_writer | 2 | 2670 | 289 | 0 |
| issue_solo_verifier | 14 | 231962 | 7082 | 0 |
| issue_verifier | 10 | 778087 | 9185 | 0 |
| judge | 14 | 133391 | 12627 | 0 |
| ledger_writer | 6 | 32044 | 116289 | 0 |
| rubric_writer | 2 | 14797 | 4886 | 0 |
| solver | 298 | 6259276 | 240097 | 0 |
