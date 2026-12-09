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
| qwen3-small | 2 | 0.00: 1, 0.33: 1 |

**1 accepted task(s) are marked unsolved (no attempt passed): check they are not broken.**

## Matters

| Matter | Result | Split | Pass rate per model | Reason |
| --- | --- | --- | --- | --- |
| s106-m0001 | accepted (unsolved) | train | qwen3-small 0.00 |  |
| s106-m0002 | rejected at consistency |  |  | mismatches: [{"fact": "F8", "key": "Change-of-control termination window", "filename": "toureis_letter_to_zotairt_2026-04-14.md", "ledger": "30 days after Toure |
| s106-m0003 | accepted | train | qwen3-small 0.33 |  |

## Variety

- Industries: battery recycling (1), school bus operations (1), specialty pharmaceuticals (1)
- Agreement types: distribution agreement (2), stock purchase agreement (1)
- Issue types: governing_law_mismatch (3), defined_term_inconsistency (2), liability_cap_carveout (2), change_of_control_consent (2), expired_notice_window (2), exclusivity_scope (1), missing_assignment_restriction (1), auto_renewal (1), survival_gap (1), uncapped_indemnity (1)
- Party names used in more than one matter: none
- Identical issue sets: none

## Model calls

| Role | Calls | Input tokens | Output tokens | Errors |
| --- | ---: | ---: | ---: | ---: |
| answer_writer | 4 | 363942 | 37734 | 0 |
| drafter | 24 | 1291567 | 301650 | 0 |
| fact_extractor | 3 | 302752 | 11993 | 0 |
| fact_matcher | 4 | 7113 | 919 | 0 |
| instruction_writer | 2 | 2616 | 315 | 0 |
| issue_solo_verifier | 14 | 256390 | 7892 | 0 |
| issue_verifier | 11 | 919659 | 10588 | 0 |
| judge | 14 | 144074 | 14382 | 0 |
| ledger_writer | 3 | 15864 | 56474 | 0 |
| rubric_writer | 2 | 16354 | 5709 | 0 |
| solver | 310 | 7243968 | 276194 | 0 |
