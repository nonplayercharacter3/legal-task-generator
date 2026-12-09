# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** October 14, 2026
**RE:** Leirouv / Gleisuth – Review of Transaction Documents; Issues and Recommended Fixes

---

## I. CRITICAL ISSUES

### A. Thessvik IP Assignment – Competitor Change of Control Trigger

**Where:** `thessvik_ip_assignment_agreement.md`, Section 8.3 (Competitor Change of Control); Section 1.1 (definitions of "Spinal Competitor" and "Competitor Change of Control"); `stock_purchase_agreement.md`, Recital C; Schedule 4.4 (Required Consents).

**Why it matters:** The Thessvik agreement defines "Spinal Competitor" as "any Person, other than the Company, that, directly or through one or more of its Affiliates, markets spinal fusion or fixation implants in the United States." SPA Recital C states that Leirouv "designs, manufactures and markets spinal fusion and fixation implants in the United States." Leirouv is therefore a Spinal Competitor. A "Competitor Change of Control" is defined as "an acquisition by a Spinal Competitor, directly or indirectly … of more than 50% of the outstanding voting stock of the Company." Our acquisition of 100% of the Shares is squarely within that definition.

Under Thessvik § 8.3, the Company "shall not undergo, and shall not enter into any agreement providing for, a Competitor Change of Control without the prior written consent of Assignor." If a Competitor Change of Control occurs without consent, Thessvik may, within 12 months after it becomes aware of the closing, "require reassignment of the Assigned Patents to Assignor." The Assigned Patents (Schedule A) include the core porous-titanium-coating patents: US 9,874,312, US 10,416,057, US 2020/0281644, EP 2 963 118, EP 3 215 902, JP 6 702 415, CN 106 377 920, and PCT/SE2021/050118. No portion of the $18.5M Upfront Payment or any milestone or royalty already paid would be refundable, but the patents would be stripped from the Company.

The Board consent (`leirouv_board_consent.md`, § 2.1(b)) identifies "ownership of the Company's porous titanium coating platform and associated manufacturing know-how" as a principal strategic rationale. Loss of these patents would gut the deal.

**Compounding gap:** Schedule 4.4 of the SPA lists five Required Consents (Corvanne Alloys, Harrowgate REIT, Meridel Health, Vantrow GPO notice, Bellmark Bank). Thessvik's consent is **not** listed. SPA § 7.2(c) makes each Required Consent a condition to Buyer's closing obligation, but only those in Schedule 4.4. If Thessvik's consent is not added, we could close without it and then face a patent reassignment demand within 12 months.

Additionally, SPA § 4.7(a)(iv) requires the Disclosure Schedule to list "each Contract under which the Company licenses, acquires or otherwise obtains rights in any Intellectual Property from any Person." The Thessvik agreement should be on that schedule. If it is not, that is a breach of a representation (though not a Fundamental Representation, so capped at the Escrow Amount).

**Recommended fix:**
1. Add Thessvik's written consent to the Competitor Change of Control to Schedule 4.4 as a new Required Consent, making it a condition to Closing under § 7.2(c).
2. Confirm the Thessvik agreement is listed on the § 4.7(a) Disclosure Schedule. If not, require Seller to add it before signing.
3. As a backstop, consider requiring Seller to obtain Thessvik's consent (or a waiver of the reassignment right) as a Closing deliverable under § 3.2, with a specific representation in Article IV that no Competitor Change of Control consent is required or, if required, has been obtained.
4. If Thessvik refuses consent, evaluate whether the deal can proceed without the coating patents (almost certainly not, given the Board's stated rationale) or whether a renegotiated arrangement with Thessvik (e.g., a license-back, buyout of the reassignment right, or consent for a fee) is feasible.

---

### B. Unlimited Buyer Indemnification for Product Liability Claims

**Where:** `stock_purchase_agreement.md`, § 9.3(b) (Buyer indemnifies Seller for "any Product Liability Claims"); § 1.1 (definition of "Product Liability Claims" – covers claims "relating to any implant manufactured or sold by the Company, whether before or after the Closing Date"); § 1.1 (definition of "Excluded Claims" – includes "claims under Section 9.3(b)"); § 9.5(b) (Buyer Cap of $20.6M); § 9.5(c) ("The Buyer Cap shall not apply to Excluded Claims"). Compare `spa_prior_draft_2026-09.md`, § 9.3 (no product liability indemnification by Buyer; § 9.5(c) excludes only Fraud from caps).

**Why it matters:** In the prior draft, Buyer's indemnification obligations were limited to (a) breaches of its own reps and (b) breaches of its covenants, capped at $20.6M. The final draft adds § 9.3(b), making Buyer indemnify Seller for **all** Product Liability Claims, and the "Excluded Claims" definition carves § 9.3(b) out of the Buyer Cap. The result: **Buyer's product liability indemnification exposure is uncapped.**

The Product Liability Claims definition reaches back to all implants "manufactured or sold by the Company, whether before or after the Closing Date." In a stock deal, the Company (now our subsidiary) retains its product liability exposure as a matter of corporate law. The § 9.3(b) indemnity is relevant when Seller (or its members, managers, etc., as "Seller Indemnitees") is named in a product liability action – e.g., as a former parent or alter ego. In that scenario, we would indemnify Seller with no cap.

For a company selling porous-coated hip, knee, and spinal implants, a single catastrophic failure (e.g., a coating delamination leading to revision surgeries) could generate eight- or nine-figure exposure. Because the indemnity is uncapped and the Escrow Fund is only $41.2M, our balance sheet is directly exposed beyond the escrow.

**Recommended fix:**
1. Delete § 9.3(b) or, at minimum, subject it to the Buyer Cap. If Seller insists on a product liability indemnity (to protect against alter-ego or veil-piercing theories), cap it at the Escrow Amount or a negotiated multiple.
2. If Seller will not agree to a cap, narrow the definition of "Product Liability Claims" in § 9.3(b) to exclude claims arising from pre-Closing manufacturing (i.e., limit to post-Closing products only), on the theory that pre-Closing product risk is already addressed through the § 4.10 representations and the Seller's § 9.2(a) indemnification (which is capped at the Escrow Amount for non-fundamental reps).
3. Confirm that the Company's product liability insurance (to be added to Leirouv's program per `leirouv_board_consent.md`, § 8) has adequate limits and that the policy expressly covers pre-Closing products. The insurance should be the primary source of recovery, with the § 9.3(b) indemnity as a backstop only for amounts above the policy limits.
4. Add a provision that the § 9.3(b) indemnity is reduced by insurance proceeds actually received (consistent with § 9.5(d)'s general insurance-offset rule, which currently applies to "Losses under this Article IX" but confirm it applies to § 9.3(b) given the Excluded Claims carve-out).

---

## II. HIGH-PRIORITY ISSUES

### C. Transitional Services Letter – Unilateral Assignment Right for Seller

**Where:** `transitional_services_side_letter.md`, § 7 (Assignment; Successors).

**Why it matters:** Section 7 provides: "Seller may assign this letter agreement, or any of its rights or obligations under it, in whole or in part, to any Person without the consent of Buyer or the Company." There is no qualification (e.g., assignee must have equivalent capability, must assume the insurance requirements of § 5.9, or must be approved by the Company). Seller could assign the sterilization and packaging obligations to an unqualified or under-resourced third party, potentially compromising product quality and FDA compliance during the 18-month transition.

The flip side is asymmetric: "Neither Buyer nor the Company may assign this letter agreement … without the prior written consent of Seller."

**Recommended fix:** Amend § 7 to require that any assignee (a) has demonstrated capability to perform the Services in compliance with 21 C.F.R. Part 820 and the Specifications, (b) assumes all of Seller's obligations under the TSA (including the insurance requirements of § 5.9 and the indemnity in § 9.1), and (c) is reasonably acceptable to the Company (consent not to be unreasonably withheld). Alternatively, require the Company's prior written consent for any assignment.

---

### D. Thessvik Consent Missing from Required Consents (Schedule 4.4)

**Where:** `stock_purchase_agreement.md`, Schedule 4.4; `thessvik_ip_assignment_agreement.md`, § 8.3.

**Why it matters:** As detailed in Issue A above, the Thessvik consent is not listed in Schedule 4.4. This is the mechanical gap that allows the Competitor Change of Control to occur without a closing condition protecting us. Even if we obtain Thessvik's consent informally, it should be a formal Required Consent so that § 7.2(c) and § 3.2(i) (evidence of Required Consents as a Closing deliverable) give us a walk-right if it is not delivered.

**Recommended fix:** Add to Schedule 4.4: "Consent of Thessvik Surface Sciences AB to the Competitor Change of Control under Section 8.3 of the Patent and Know-How Assignment Agreement dated March 3, 2021 between Thessvik Surface Sciences AB and the Company."

---

### E. Varnholt Equity Award – Non-Binding "Recommendation"

**Where:** `varnholt_key_employee_agreement.md`, § 3.4 (Equity Award).

**Why it matters:** Section 3.4 provides that "the Company shall recommend to the compensation committee of Buyer's board of directors that the Executive be granted restricted stock units … with a grant-date value of $1,200,000." This is a recommendation obligation on the Company (which we control), not a binding obligation on Buyer to actually grant the RSUs. If the compensation committee declines or delays, Dr. Varnholt has no contractual remedy against Buyer. Given that the Key Employee Agreement is a condition to our closing obligation (§ 7.2(f)) and the Board has identified retention of senior technical personnel as important (`leirouv_board_consent.md`, § 2.5), a failure to deliver the equity award could undermine the retention purpose and create a Good Reason claim under § 4.3(a) (material reduction in compensation) or § 4.3(d) (material breach).

**Recommended fix:** Either (a) amend § 3.4 to make the grant a binding obligation of Buyer (with Buyer as a third-party beneficiary or guarantor), or (b) have the compensation committee pre-approve the grant in advance of Closing and reflect that approval in the Board consent, so that the Company's "recommendation" is a formality. Option (b) is likely more practical and avoids amending a signed employee agreement.

---

## III. MODERATE-PRIORITY ISSUES

### F. TSA Service Level Baseline

**Where:** `transitional_services_side_letter.md`, § 2.2 (Service Levels).

**Why it matters:** Service levels are pegged to "those at which Seller provided the same services to the Company during the twelve months before the Closing Date." If the pre-Closing service levels were suboptimal (e.g., frequent late releases, high deviation rates), the Company would be contractually locked into that baseline for 18 months. Schedule A sets minimum weekly capacity and standard turnaround times, which provides some objective floor, but the "at least equal to" language in § 2.2 could be read to mean Seller need only match its historical performance, not any higher standard.

**Recommended fix:** Add language requiring Seller to meet or exceed the service levels in Schedule A in all cases, and that the "twelve months before the Closing Date" baseline is a floor, not a ceiling. Consider adding a service-level credit mechanism (e.g., fee reduction for missed turnaround times) if one does not already exist in Schedule A.

---

### G. MCA Financing Source Restrictions

**Where:** `mutual_confidentiality_agreement.md`, § 3.3 (Financing Sources).

**Why it matters:** Section 3.3 restricts Leirouv from disclosing Company Parties' Evaluation Material to "any potential source of debt financing other than the administrative agent and lenders under Leirouv's existing credit facility" without Gleisuth's prior written consent. The Board consent (`leirouv_board_consent.md`, § 6) authorizes borrowings under the existing Credit Agreement up to $275M. If the existing facility is sufficient, this is not an issue. However, if we need to expand the facility or bring in additional lenders (e.g., for a bridge or takeout), we would need Gleisuth's consent to share diligence materials with those lenders. This could create a timing risk if the HSR waiting period is short.

**Recommended fix:** Confirm with the CFO that the existing Credit Agreement has sufficient capacity. If not, either (a) obtain Gleisuth's consent in advance (it should be given in connection with signing the SPA, which contemplates our financing), or (b) negotiate a carve-out in the MCA for lenders under any credit facility that is an "existing" facility as of the SPA date, even if the commitment is upsized.

---

### H. Board Consent – Company Guaranty and Liens

**Where:** `leirouv_board_consent.md`, § 6 (Financing of the Acquisition), third RESOLVED FURTHER clause.

**Why it matters:** The Board has authorized the Company, post-Closing, to "become a guarantor under the Credit Agreement and to grant liens on its assets to secure the obligations under it." This will encumber the Company's assets (including IP, inventory, and equipment) with liens in favor of Leirouv's lenders. While this is standard for a parent guaranty in an acquisition financing, it could trigger change-of-control or consent provisions in the Company's Material Contracts (e.g., the Corvanne Alloys supply agreement, the Harrowgate lease, or the Bellmark revolving credit facility). We should confirm that none of the Required Consents in Schedule 4.4 or other Material Contracts are triggered by the addition of a parent guaranty and asset liens.

**Recommended fix:** Confirm through the disclosure schedule and Material Contract review that no consent is required for the Company to become a guarantor or grant liens to a parent. If any are required, add them to Schedule 4.4.

---

### I. SPA § 9.2(c) – Pre-Closing Taxes Qualifier

**Where:** `stock_purchase_agreement.md`, § 9.2(c); compare `spa_prior_draft_2026-09.md`, § 9.2(c).

**Why it matters:** The final draft adds the qualifier "to the extent not taken into account as a current liability in the final calculation of Closing Working Capital." This prevents double recovery (once through the working capital adjustment, once through indemnification), which is fair. However, it creates a practical issue: if a pre-Closing tax liability is not yet reflected as a current liability on the balance sheet (e.g., because the tax return has not yet been filed or the audit has not yet concluded), it would not be "taken into account" in the working capital calculation, and the indemnity would apply. Conversely, if it IS reflected in working capital, we have already "paid for" it through a lower Closing Payment, and the indemnity is unavailable. The net effect is neutral, but we should ensure our tax due diligence is thorough so that all known pre-Closing tax exposures are either (a) reflected in the working capital target or (b) covered by the indemnity.

**Recommended fix:** No change to the language (it is standard), but ensure the quality-of-earnings review (Brayfield Courtney, per `leirouv_board_consent.md`, § 2.3) specifically identifies all open tax items and confirms they are reflected in the Estimated Closing Working Capital.

---

## IV. FAVORABLE CHANGES FROM PRIOR DRAFT (NO ACTION NEEDED)

The following changes from the prior draft (`spa_prior_draft_2026-09.md`) to the final SPA are favorable to Leirouv and should be preserved:

| Change | Location | Benefit |
|--------|----------|---------|
| Indebtedness definition now includes interest rate/currency hedging arrangements | § 1.1 | Hedging obligations are paid off at Closing, reducing net amount to Seller |
| Transaction Expenses now expressly includes change-of-control, retention, and transaction bonuses | § 1.1 | These reduce the Closing Payment to Seller |
| MAE definition adds carve-out for failure to meet projections (but not underlying cause) | § 1.1 | Prevents Seller from arguing a projection miss is an MAE, while preserving our right to walk for the underlying cause |
| § 4.6 adds bring-down tied to § 6.1(b) conduct covenants | § 4.6(c) | Gives us a reps-and-warranties closing condition if Seller causes the Company to breach conduct covenants pre-Closing |
| § 6.1(b) enumerates specific prohibited actions (i)–(xii) | § 6.1(b) | Clearer than prior draft's general language; includes $750K cap-ex limit and recall consultation right |
| § 6.8 (D&O tail) added | § 6.8 | Protects incoming directors; cost is a Transaction Expense (reduces Seller's proceeds) |
| § 6.9 (Termination of Affiliate Arrangements) added | § 6.9 | Eliminates ongoing related-party entanglements |
| § 6.10 (Seller Release) added | § 6.10 | Cleans up pre-Closing claims against the Company |
| § 9.5(d) materiality disregarded for Losses calculation | § 9.5(d) | Once a breach is established, full economic loss is recoverable |
| § 9.5(e) no double recovery for working capital items | § 9.5(e) | Prevents Seller from arguing we double-dipped; standard |
| § 11.12 Order of Precedence added | § 11.12 | SPA controls over TSA and Key Employee Agreement in case of conflict |

---

## V. SUMMARY OF RECOMMENDED ACTIONS (PRIORITY ORDER)

1. **Thessvik consent** – Add to Schedule 4.4; make a Closing condition. Begin outreach to Thessvik immediately. (Issues A, D)
2. **Product liability indemnity** – Negotiate cap or deletion of § 9.3(b); confirm insurance adequacy. (Issue B)
3. **TSA assignment** – Require Company consent for Seller's assignment of the TSA. (Issue C)
4. **Varnholt equity** – Pre-approve RSU grant at compensation committee level before Closing. (Issue E)
5. **TSA service levels** – Clarify that Schedule A is the floor, not the ceiling. (Issue F)
6. **Financing** – Confirm Credit Agreement capacity; address MCA § 3.3 if upsizing needed. (Issue G)
7. **Guaranty/liens** – Confirm no Material Contract consents triggered. (Issue H)
8. **Tax** – Confirm QofE review covers all open tax items. (Issue I)

---

*All references are to the documents in the matter folder as provided. I have not independently verified the Disclosure Schedules (which are referenced but not included in the folder) and recommend confirming that the Thessvik agreement, the Corvanne supply agreement, and the Bellmark credit facility are all listed on the § 4.7(a) schedule.*