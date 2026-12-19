# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Skyfurrow Aerial Systems, Inc. – Stock Purchase from Vaiveind Holdings LLC: Issue Identification and Recommended Fixes

---

## I. CRITICAL ISSUES

### 1. Deemed Waiver of Indemnification for FAA Investigation (SPA § 6.8; Disclosure Schedule, Schedule Supplement No. 1)

**Where:** SPA § 6.8 (Schedule Supplements); Disclosure Schedule, Schedule Supplement No. 1 (delivered October 20, 2026); Buyer's Acknowledgment (dated November 12, 2026).

**Issue:** Section 6.8 provides that if Buyer does not deliver a termination notice within ten (10) Business Days after delivery of a Schedule Supplement, Buyer is "deemed to have waived... its right to indemnification under Section 9.2(a) with respect to such matters," and the supplement is "deemed to have... cured any inaccuracy in or breach of any representation or warranty that otherwise would have existed by reason of such matters." Schedule Supplement No. 1 was delivered on October 20, 2026. Ten Business Days from that date expires on or about November 1, 2026. Buyer's Acknowledgment is dated November 12, 2026—eleven days after the deadline.

Buyer's Acknowledgment states that it "reserves all rights" and "does not accept Schedule Supplement No. 1 as curing any inaccuracy in or breach of any representation or warranty." However, a reservation of rights in an acknowledgment letter is not a termination notice, and the "deemed" waiver language in § 6.8 operates by its own terms regardless of a party's stated position. The only carve-out in § 6.8 is that the supplement does not cure a rep "for purposes of determining whether the condition set forth in Section 7.2(a) has been satisfied"—meaning Buyer can still refuse to close if the bring-down fails. But post-closing indemnification under § 9.2(a) for the FAA investigation appears to be waived.

**Why it matters:** The FAA is investigating potential violations of 14 C.F.R. §§ 137.39, 137.71, and the conditions of Exemption No. 21477A (maximum takeoff weight and visual-observer requirements for swarm operations). The investigation could result in civil penalties, operational restrictions, suspension or revocation of the Part 137 operator certificate, or conditions on the Exemption. Any of these outcomes could materially impair the Company's ability to operate. If the indemnification is waived, Buyer bears 100% of that risk with no recourse against Seller.

**Recommended fix:**
- Before going back to the other side, send a letter to Seller's counsel acknowledging the § 6.8 issue and proposing a side letter or amendment that (a) carves the FAA investigation (and any resulting penalties, permit actions, or operational restrictions) out of the deemed waiver, (b) adds a specific indemnity in § 9.2 for Losses arising from the FAA investigation that is not subject to the § 6.8 waiver, the Basket, or the General Cap, and (c) extends the escrow release date for amounts attributable to the FAA investigation until the earlier of (i) final resolution of the investigation and (ii) the expiration of the applicable statute of limitations.
- If Seller refuses, consider whether the risk justifies a purchase price reduction or an increase in the Indemnity Escrow Amount.
- **Flag:** If Seller argues that Buyer's Acknowledgment (which expressly disclaims acceptance of the cure) constitutes a sufficient objection that tolls or negates the deemed waiver, that argument is weak on the plain text of § 6.8. We should not rely on it.

---

### 2. "Business" Definition Excludes the Insight Platform – Non-Compete Gap (SPA § 1.1; KEA § 5.1; LOI § 6.3)

**Where:** SPA § 1.1 (definition of "Business"); KEA § 5.1 (Non-Competition); LOI § 6.3.

**Issue:** The SPA defines "Business" as "the design, manufacture, sale and servicing of unmanned aerial vehicles for agricultural spraying and seeding and related hardware." The KEA non-compete (§ 5.1) restricts Dr. Okonkwo-Lisle from competing with "the Business (as defined in the Purchase Agreement)." However, the LOI (§ 6.3) expressly states: "The agreed non-compete scope is agricultural drone hardware **and crop-analytics software, including the Insight platform**."

The Insight crop-analytics platform is a software business. It is not "unmanned aerial vehicles... and related hardware." As drafted, Dr. Okonkwo-Lisle could leave and immediately join or found a competing crop-analytics software company (one that does not manufacture drones) without breaching the non-compete. Given that the Recital to the KEA identifies her as the leader of the Insight platform and that the LOI identifies the platform as central to the deal's value, this is a material gap.

**Why it matters:** The Insight platform is a key asset. Dr. Okonkwo-Lisle leads its data models, agronomic algorithms, field-imagery processing, and customer-facing analytics tools (KEA Recital B; LOI § 6.1). If she can compete in the software space without restriction, the non-compete fails to protect a significant portion of the goodwill Buyer is acquiring.

**Recommended fix:**
- Amend the SPA definition of "Business" to read: "the design, manufacture, sale and servicing of unmanned aerial vehicles for agricultural spraying and seeding and related hardware, **and the design, development, sale and licensing of crop-analytics software platforms, including the Insight crop-analytics platform**."
- Alternatively, add a separate definition in the KEA (e.g., "Competing Business") that expressly includes both hardware and the Insight platform, and use that definition in § 5.1.
- Confirm that the non-solicitation covenants in KEA §§ 5.2 and 5.3 (which refer to "the Business" and "the Company") are not similarly narrowed. Section 5.2 refers to "products or services that compete with the Business"—the same definitional gap applies.

---

### 3. TSA § 8.1 – Uncapped, Overly Broad Indemnity from Company to Seller

**Where:** Transition Services Agreement § 8.1 (Indemnification by Recipient); compare TSA § 8.2 (Indemnification by Provider) and § 9.2 (Cap on Provider Liability).

**Issue:** TSA § 8.1 requires the Recipient (the Company, now Buyer's subsidiary) to indemnify the Provider (Seller) for "all Losses arising out of or relating to Recipient's use of the Services, **including any claim alleging Provider's negligence**, and including **third-party claims for crop damage, property damage, personal injury or loss of or damage to aircraft that relate to mapping, field-boundary, flight or application data hosted or processed by Provider** in providing the Services." The section expressly states: "Recipient's obligations under this Section 8.1 **shall not be subject to the limitations of Section 9.2**" (the cap on Provider liability).

This creates a severely imbalanced risk allocation:
- Seller's liability to the Company is capped at ~$1.8M (12 months of Service Fees; TSA § 9.2), with carve-outs for data security breaches and fraud/gross negligence/willful misconduct.
- The Company's (Buyer's) liability to Seller is **uncapped** and extends to third-party claims for crop damage, personal injury, and aircraft damage that merely "relate to" data hosted by Seller.
- The Company must indemnify Seller even for "claims alleging Provider's negligence"—meaning if a farmer sues for crop damage and alleges that Seller's data hosting was negligent, the Company must defend and indemnify Seller.

**Why it matters:** Agricultural drone operations carry inherent product liability and crop damage risk. Flight data, spray-application records, and field-mapping data are central to any such claim. If a farmer alleges that incorrect application data (hosted by Seller's systems) caused crop damage, the Company would be contractually obligated to indemnify Seller for that claim, with no cap. This effectively transfers Seller's operational and product liability risk back to Buyer for the 9-month transition period.

**Recommended fix:**
- Delete "including any claim alleging Provider's negligence" from § 8.1. Provider's negligence is already addressed in § 8.2 (Provider indemnifies for its gross negligence, willful misconduct, or material breach).
- Narrow the third-party claim language to: "third-party claims for crop damage, property damage, personal injury or loss of or damage to aircraft **to the extent arising from Recipient's operations or use of the Services, and not arising from Provider's breach of this Agreement, negligence, or willful misconduct**."
- Make § 8.1 subject to the same cap as § 8.2 (i.e., delete the sentence "Recipient's obligations under this Section 8.1 shall not be subject to the limitations of Section 9.2" or add a mutual cap).
- At minimum, require that the indemnity be subject to a cap equal to the total Service Fees for the Service Term (~$1.38M).

---

### 4. Cyber Insurance Gap – No Tail for Claims-Made Policy (Disclosure Schedule § 18; Insurance Letter §§ 5.1, 9.3; SPA § 6.11)

**Where:** Disclosure Schedule § 18 (Insurance); Insurance Certificate Cover Letter §§ 5.1, 7.2, 9.3; SPA § 6.11 (D&O Tail only).

**Issue:** The Company's cyber liability and data breach response policy (CCU-ENT-90331, $5M aggregate) is a **claims-made** enterprise policy maintained by Seller. Per the Disclosure Schedule and the Insurance Letter (§ 5.1), the Company will "cease to be covered under this policy for occurrences or claims after the Closing." Unlike the D&O policy (for which a 6-year tail is being arranged under SPA § 6.11), **no tail or extended reporting period has been arranged for the cyber policy.**

The Insurance Letter (§ 9.3) confirms: "Because the enterprise policies will cease to cover the Company for post-Closing occurrences and claims, Buyer will need to extend its own cyber and directors' and officers' coverage to the Company, or arrange stand-alone coverage, effective as of the Closing Date."

**Why it matters:** A data breach that occurs before Closing but is discovered or reported after Closing would not be covered by the Seller's claims-made cyber policy (because the claim is made after the policy ceases to apply to the Company). The replacement policy Buyer arranges will typically only cover claims made during its own policy period for breaches that occur during that period (or, if negotiated, a "prior acts" period). Without a cyber tail or a prior-acts provision in the replacement policy, there is a coverage gap for pre-Closing cyber incidents. Given that the Company hosts Customer Flight Data (including geospatial, telemetry, and customer account data) on Seller's systems, a pre-Closing breach could be material.

**Recommended fix:**
- Request that Seller negotiate an extended reporting period (tail) for the cyber policy, analogous to the D&O tail, at Seller's expense (or as a Transaction Expense). A 6-year tail would be consistent with the D&O tail.
- If a tail is unavailable, require that the replacement cyber policy (which Buyer will arrange) include a "prior acts" or "retroactive date" provision that reaches back to at least the inception of the current policy period (or January 1, 2023, consistent with the look-back period in SPA § 3.10(d)).
- Add a specific indemnity in the SPA for pre-Closing cyber incidents that are not covered by any insurance policy.
- **Flag:** We cannot confirm from the documents whether Coastline Cyber Underwriters offers a tail. This requires a direct inquiry to the insurer or Seller's broker (Harrowgate).

---

### 5. Tax Indemnification Survival Period Is Only 9 Months (SPA §§ 9.1, 9.2(c), 3.12)

**Where:** SPA § 9.1 (Survival); § 9.2(c) (Pre-Closing Taxes indemnity); § 3.12 (Tax representations); § 1.1 (definition of "Pre-Closing Taxes").

**Issue:** Section 9.1 sets the general survival period at nine (9) months after the Closing Date. Section 3.12 (Taxes) is not a Fundamental Representation, so it gets only the 9-month survival. Section 9.2(c) (the tax indemnity) expressly provides that "Seller's obligations under this Section 9.2(c) shall survive until the expiration of the survival period applicable to Section 3.12"—i.e., 9 months.

The "Pre-Closing Taxes" definition is broad: it includes all Taxes for periods ending on or before the Closing Date, the pre-Closing portion of Straddle Period taxes, and Taxes of Seller or its affiliated group under Treas. Reg. § 1.1502-6 (successor liability for consolidated group taxes).

**Why it matters:** Tax audits routinely take 2–5 years to resolve. The federal statute of limitations is generally 3 years from filing (6 years for substantial omissions). A 9-month survival means that if the IRS (or a state) opens an audit of the Company's 2025 return (filed in 2026) six months after Closing, and the audit resolves 18 months after Closing, the indemnification claim would be time-barred. Given that the Company was a member of Seller's consolidated group (Disclosure Schedule § 14; SPA § 3.12(e)), there is a risk of successor liability for the group's tax positions.

**Recommended fix:**
- Amend § 9.1 to provide that the representations in § 3.12 (Taxes) and the indemnity in § 9.2(c) shall survive until the expiration of the applicable statute of limitations (including extensions) plus sixty (60) days. This is market-standard for tax matters.
- Alternatively, if Seller resists a full statute-of-limitations survival, negotiate a minimum of three (3) years for the tax indemnity.
- Ensure the escrow release in § 9.6(c) is adjusted so that the portion of the escrow attributable to tax claims is not released at 9 months.

---

## II. SIGNIFICANT ISSUES

### 6. Dividend Exception in Interim Operating Covenants Is Overly Broad (SPA § 6.1(c))

**Where:** SPA § 6.1(c); Disclosure Schedule § 8.

**Issue:** Section 6.1(c) prohibits the Company from declaring or paying "any dividend or distribution other than cash dividends paid prior to the Measurement Time." The "Measurement Time" is defined as 11:59 p.m. Eastern Time on the day immediately preceding the Closing Date. This exception therefore permits the Company to pay a cash dividend at any time before the day prior to Closing—including a dividend declared and paid one week before Closing. The evident intent was to carve out dividends that were **declared before signing** (September 15, 2026) but not yet paid.

The $1,750,000 dividend disclosed in the Disclosure Schedule (§ 8) was paid on July 31, 2026, before signing, so it is not affected. But the drafting error creates a loophole: Seller could declare and pay a new dividend on the last day before Closing and argue it is permitted under the exception.

**Recommended fix:** Amend § 6.1(c) to read: "other than cash dividends **declared** prior to the date of this Agreement." This preserves the carve-out for the July 2026 dividend while closing the loophole.

---

### 7. Boone Hangar Lease Is Month-to-Month (Disclosure Schedule § 17)

**Where:** Disclosure Schedule § 17 (Leased Real Property), second entry.

**Issue:** The Company's flight testing and fleet storage facility at 600 Airport Road, Hangar 4, Boone, Iowa is on a month-to-month lease (converted from a fixed-term lease expiring March 1, 2025). The Bill of Sale Schedule 1 lists multiple test drones and equipment at the Boone Hangar. A month-to-month lease can be terminated by either party with typically 30 days' notice.

**Why it matters:** If the City of Boone (the landlord) terminates the month-to-month lease after Closing, the Company could lose its flight testing and fleet storage facility on short notice. This would disrupt operations and could strand the Seller-Held Assets located there. The SPA § 3.16 represents that the leases are "valid, binding and in full force and effect," which is technically true for a month-to-month lease, but the lack of term certainty is a material operational risk.

**Recommended fix:**
- Require Seller, as a condition to Closing or in the interim covenants, to use commercially reasonable efforts to convert the month-to-month lease to a fixed-term lease (minimum 2–3 years) before Closing.
- If that is not achievable, add a specific indemnity for Losses arising from the termination of the Boone Hangar lease within 12 months after Closing.
- Confirm the notice period required for termination under the month-to-month lease and whether the City of Boone has any obligation to provide extended notice for a facility of this type.

---

### 8. Illinois and Kansas Pesticide Licenses Expire Before the Outside Date (Disclosure Schedule § 12; SPA § 1.1 "Outside Date")

**Where:** Disclosure Schedule § 12 (Permits); SPA § 1.1 (Outside Date = January 29, 2027).

**Issue:** The Illinois Pesticide Business License (IL-PB-118402) and the Kansas Commercial Applicator Business License (KS-AB-2240) both expire on **December 31, 2026**. The Disclosure Schedule states that renewal applications are pending and that "each license continues in effect while its renewal application is pending." The Outside Date is January 29, 2027.

**Why it matters:** If Closing occurs in January 2027 and the renewals have not been granted by the respective state departments of agriculture, the Company could be operating without valid licenses in Illinois and Kansas. This would breach the representation in SPA § 3.11(b) (all Permits are "valid and in full force and effect") and could trigger the § 7.2(a) closing condition. More practically, it could interrupt the Company's ability to conduct aerial pesticide application in those states.

**Recommended fix:**
- Require Seller to confirm in writing, as a closing deliverable, that the Illinois and Kansas renewals have been granted (or that the licenses remain in effect under applicable state law).
- Add to § 7.2 (Conditions to Buyer's Obligations) a specific condition that all Permits listed in Disclosure Schedule § 12 are valid and in full force and effect as of the Closing Date.
- If the renewals are not granted before Closing, negotiate a specific indemnity or escrow holdback for any regulatory gap.

---

### 9. Cloud Infrastructure Provider Consent Not a Closing Condition (Disclosure Schedule § 5.3; TSA § 2.5)

**Where:** Disclosure Schedule § 5.3 (Cloud Services Arrangements); TSA § 2.5 (Third-Party Consents); SPA Article VII (Conditions to Closing).

**Issue:** The Disclosure Schedule discloses that the Company's customer portal, fleet-management dashboard, and Customer Flight Data hosting are provided through cloud infrastructure accounts "contracted in the name of Seller." Before Seller can provide those services under the TSA after Closing, "the cloud infrastructure provider must be notified of the Company's change in ownership in accordance with its standard enterprise terms." The TSA (§ 2.5) requires Provider to use "commercially reasonable efforts" to obtain the consent, but there is **no closing condition** in the SPA requiring that the consent be obtained before Closing.

**Why it matters:** If the cloud provider does not consent (or imposes conditions such as a new contract, additional fees, or data localization requirements), the TSA may not be fully operational at Closing. The Company could lose access to its customer portal and flight data on day one. The TSA's fallback (§ 2.5) requires the parties to "cooperate in good faith to implement a reasonable alternative arrangement," but this is not a guarantee of service continuity.

**Recommended fix:**
- Add to SPA § 7.2 (Conditions to Buyer's Obligations) a condition that Provider has obtained the cloud infrastructure provider's consent (or implemented an alternative arrangement providing substantially equivalent services) before Closing.
- Alternatively, require Seller to deliver the cloud provider's written consent as a closing deliverable under § 2.4(a).
- If Seller resists, at minimum require that the consent be obtained within five (5) Business Days after Closing, with a specific indemnity for any service interruption.

---

### 10. KEA Equity Award Subject to Board Approval with No Remedy (KEA § 3.4; LOI § 6.2)

**Where:** Key Employee Agreement § 3.4 (Equity Award); LOI § 6.2.

**Issue:** Section 3.4 provides: "Subject to approval by the board of directors of Buyer, as soon as practicable after the Closing Date, Executive shall receive a grant of restricted stock units... with a grant-date value of $1,200,000." The LOI (§ 6.2) described this as "a recommendation to Buyer's board of directors for a grant of restricted stock units." The KEA elevates this to a contractual obligation, but conditions it on board approval. If the board does not approve, there is no specified remedy—no liquidated damages, no specific performance, no alternative compensation.

**Why it matters:** Dr. Okonkwo-Lisle's continued service is a closing condition (SPA § 7.2(f)) and a material inducement to the deal (SPA Recital C). The $1.2M RSU grant is part of the overall compensation package that supports her retention. If the board fails to approve the grant (whether through oversight, a change in compensation philosophy, or a dispute), Dr. Okonkwo-Lisle may feel the deal terms have been breached, creating retention risk. Conversely, if Buyer's board approves but the grant is delayed, the "as soon as practicable" language is vague.

**Recommended fix:**
- Amend § 3.4 to provide that Buyer's board of directors **shall** approve the grant (i.e., make it a binding obligation of Buyer rather than a condition), or at minimum provide that if the board does not approve within 90 days after Closing, the Company shall pay Executive a cash amount equal to the grant-date value ($1,200,000) in lieu of the RSUs, subject to the same vesting schedule.
- Add a specific timeline: "no later than ninety (90) days after the Closing Date."
- **Flag:** Buyer's board should be aware of this obligation before Closing so that approval can be scheduled.

---

### 11. Retention Bonus Transaction Expense Treatment Is Ambiguous (SPA § 1.1 "Transaction Expenses"; KEA § 3.3; Disclosure Schedule § 15(8))

**Where:** SPA § 1.1 (definition of "Transaction Expenses"); KEA § 3.3 (Retention Bonus); Disclosure Schedule § 15, item 8.

**Issue:** The SPA defines "Transaction Expenses" to include "any change-of-control, retention or transaction bonuses payable by the Company as a result of the Closing." Dr. Okonkwo-Lisle's Retention Bonus is $900,000, paid in three $300,000 installments: (a) within 30 days after Closing, (b) within 30 days after the first anniversary, and (c) within 30 days after the second anniversary. Installments (b) and (c) are contingent on continued employment.

The Disclosure Schedule (§ 15, item 8) identifies the retention bonuses for Thiele, Ostrander, and Abernathy as Transaction Expenses, but does not expressly address Dr. Okonkwo-Lisle's KEA Retention Bonus (which is structured differently—paid over two years and contingent on continued service).

**Why it matters:** If the full $900,000 is treated as a Transaction Expense, it is deducted from the Purchase Price at Closing (SPA § 2.2(a)(iii)), reducing the amount Seller receives. If only the first $300,000 installment is a Transaction Expense (because only that portion is "payable... as a result of the Closing" in the near term), Seller receives $600,000 more. This is a material economic point in the closing statement negotiation.

**Recommended fix:**
- Clarify in the Estimated Closing Statement (SPA § 2.5(a)) whether the full $900,000 or only the first $300,000 installment is included in Transaction Expenses.
- From Buyer's perspective, the full $900,000 should be included (it is all "as a result of the Closing"—she would not receive it absent the transaction). However, be prepared for Seller to argue that only the first installment qualifies because the later installments are contingent on future service.
- Add a sentence to KEA § 3.3 confirming that the full Retention Bonus amount is a Transaction Expense under the Purchase Agreement.

---

### 12. Cross-Disclosure Provision Is Broadly Seller-Favorable (SPA § 11.10)

**Where:** SPA § 11.10 (Disclosure Schedule); Disclosure Schedule § 1.3.

**Issue:** Section 11.10 provides: "Any matter disclosed in any Section of the Disclosure Schedule shall be deemed disclosed for purposes of each other Section of Article III to which the relevance of such matter is reasonably apparent on the face of such disclosure." This means a single disclosure can qualify multiple representations.

In the context of the FAA investigation (Schedule Supplement No. 1, Section S-1), the disclosure is made under § 3.11(c) (Aviation Enforcement Matters). Under § 11.10, it is "deemed disclosed" for § 3.11(a) (Compliance with Laws), § 3.11(b) (Permits), § 3.14 (Litigation), and potentially § 3.7 (Undisclosed Liabilities) and § 3.8 (Absence of Certain Changes), because the relevance of an FAA investigation to compliance, permit validity, and pending litigation is "reasonably apparent on the face" of the disclosure.

**Why it matters:** Combined with the § 6.8 deemed waiver (Issue 1 above), the cross-disclosure provision means that even if the FAA investigation was not specifically disclosed under § 3.11(a) or § 3.14, it is deemed disclosed there. This further insulates Seller from claims that the investigation reveals a breach of the compliance or litigation representations.

**Recommended fix:**
- This provision is common in M&A agreements and difficult to negotiate out entirely. However, in the context of the side letter proposed in Issue 1, we should seek to confirm that the § 11.10 cross-disclosure does not apply to the specific indemnity being negotiated for the FAA investigation.
- Going forward (for any future Schedule Supplements), ensure that any reservation of rights language expressly addresses the § 11.10 cross-disclosure.

---

## III. MODERATE AND PRACTICAL ISSUES

### 13. TSA and KEA Effective Dates Are Blank

**Where:** TSA, first page ("dated as of [●], 20[●]"); KEA, first page ("dated as of [●], 20[●]").

**Issue:** Both documents have placeholder effective dates. Under the SPA, the TSA is to be executed at Closing (§ 2.4(a)(iii), (b)(iii)) and the KEA is to be executed at Closing (§ 2.4(a)(v), (b)(iv)). The effective date for both should be the Closing Date.

**Recommended fix:** Confirm that the execution versions of both documents will be dated as of the Closing Date. The TSA § 2.1 (Service Term) begins "on the Closing Date," and the KEA § 2.1 (Employment) begins "on the Closing Date," so the effective date should align.

---

### 14. D&O Tail Quotation Expires Close to the Outside Date (Insurance Letter § 6.2–6.3)

**Where:** Insurance Certificate Cover Letter §§ 6.2, 6.3; SPA § 1.1 (Outside Date = January 29, 2027).

**Issue:** The binding quotation for the 6-year D&O tail from Ironbridge Specialty Insurance Company "remains open through January 31, 2027" (Insurance Letter § 6.2). The Outside Date is January 29, 2027. If the Outside Date is extended by even a few days, the quotation lapses. Section 6.3 provides that if Closing has not occurred by January 22, 2027, Harrowgate will "at Seller's request" ask Ironbridge to extend the quotation, based on Ironbridge's "informal indication" of willingness.

**Why it matters:** If the quotation lapses and must be re-requested, the premium could increase (especially if the FAA investigation results in a claim or adverse development before the new quote is obtained). The D&O tail is a required closing deliverable (SPA § 6.11), and failure to bind it could delay Closing.

**Recommended fix:**
- Confirm that the funds flow and closing checklist include binding the D&O tail no later than January 15, 2027 (allowing a buffer before the January 22 extension trigger and the January 31 expiration).
- Require Seller to deliver evidence of binding as a closing deliverable (the Insurance Letter § 6.2 states this will be done, but it is not expressly listed in SPA § 2.4(a)).
- Add to SPA § 2.4(a): "evidence that the six-year tail policy required by Section 6.11 has been bound, together with the premium invoice."

---

### 15. Employee Health Insurance Gap at Closing (Disclosure Schedule § 15(2))

**Where:** Disclosure Schedule § 15, item 2.

**Issue:** The Company's employees participate in "Group medical, dental and vision coverage through Seller's group health plan (participation by the Company ends at the Closing; replacement coverage is to be arranged by Buyer)." There is no transition arrangement for health coverage between the Closing Date and the effective date of Buyer's replacement plan.

**Why it matters:** If Buyer's replacement coverage does not become effective on the same day as the Closing, employees could experience a gap in health coverage. This is a retention risk (particularly for key employees other than Dr. Okonkwo-Lisle) and could violate the SPA § 6.1 covenant to preserve employee relationships.

**Recommended fix:**
- Confirm with Buyer's benefits team that replacement coverage will be effective as of the Closing Date (or that a bridge arrangement is in place).
- If there will be a gap, require Seller to maintain the existing group health plan for a short bridge period (e.g., 30–60 days) after Closing, at Seller's expense, with the cost treated as a Transaction Expense.

---

### 16. Escrow Agent Fees Must Be Paid Separately from the Escrow Deposit (Escrow Fee Letter § 5.2)

**Where:** Escrow Agent Fee Letter § 5.2; SPA § 2.2(b).

**Issue:** Halvorsen states: "We will not deduct our fees from the Indemnity Escrow Amount deposited at the Closing. We ask that the funds flow memorandum show the payment of our fees as a separate line item." The total fees payable at Closing are $8,500 ($4,250 Buyer / $4,250 Seller).

**Why it matters:** If the funds flow memorandum is not prepared correctly, there could be a discrepancy at Closing. The $3,200,000 escrow deposit and the $8,500 fee payment must be separate wire transfers (or separately identified in the funds flow).

**Recommended fix:** Ensure the Closing funds flow memorandum (to be prepared by Buyer's counsel) shows:
- Wire of $3,200,000 to Halvorsen (Escrow Account)
- Separate wire of $4,250 from Buyer to Halvorsen (fees)
- Separate wire of $4,250 from Seller to Halvorsen (fees)
- Or, if Buyer pays the full $8,500 at Closing, a separate settlement between Buyer and Seller for Seller's $4,250 share.

---

### 17. Joint Physical Count of Seller-Held Assets Must Be Scheduled (Bill of Sale, Schedule 1)

**Where:** Bill of Sale, Schedule 1 (introductory paragraph).

**Issue:** Schedule 1 states: "They will be confirmed by a joint physical count by Seller and the Company within five (5) Business Days before the Closing Date." This is a precondition to accurate delivery at Closing.

**Why it matters:** If the count reveals that items listed in Schedule 1 are missing or damaged, the Bill of Sale conveyance is affected, and there could be a dispute at Closing. The count also affects the working capital calculation (inventory/spare parts are current assets).

**Recommended fix:**
- Schedule the joint physical count no later than 10 Business Days before the anticipated Closing Date to allow time to resolve any discrepancies.
- Designate a representative from Buyer (or the Company) to participate in the count.
- Document the count results in a written schedule initialed by both parties, to be attached to the Bill of Sale as executed.

---

### 18. Escrow Investment Election (Escrow Fee Letter § 4.1)

**Where:** Escrow Agent Fee Letter § 4.1 (Permitted Investment).

**Issue:** The default investment for the $3,200,000 escrow is a "non-interest-bearing demand deposit account." The alternative is the Halvorsen Government Obligations Money Market Fund, which would generate investment earnings (credited to the Escrow Account per § 4.4). The election requires "joint written election of Buyer and Seller."

**Why it matters:** Over a 9-month escrow period, the difference between zero interest and a money market yield (currently ~4–5%) on $3.2M is approximately $60,000–$75,000 in earnings. The earnings become part of the Escrow Funds and are disbursed per the Escrow Agreement. While this is not a large amount relative to the transaction, it is money that should go to the party that ultimately benefits from the escrow (Buyer, if claims are made).

**Recommended fix:**
- Coordinate with Seller to make a joint election of the money market fund, or confirm in the Escrow Agreement that earnings inure to the benefit of the party entitled to the escrow funds upon release.
- This is a low-priority item but should be addressed in the Escrow Agreement execution.

---

## IV. ITEMS THAT CANNOT BE RESOLVED FROM THE DOCUMENTS

| # | Item | What We Need |
|---|------|-------------|
| A | Whether Coastline Cyber Underwriters LLC will offer a tail (extended reporting period) for the cyber policy (CCU-ENT-90331) | Direct inquiry to Harrowgate or the insurer |
| B | Whether the cloud infrastructure provider (identity not disclosed in the documents) will consent to the change of ownership and on what terms | Identity of the provider and its standard enterprise terms (should be in the Data Room) |
| C | Status of the Illinois and Kansas pesticide license renewals as of the most recent date | Confirmation from Seller or the respective state departments |
| D | Whether the $1.75M dividend (July 31, 2026) was reflected in the Target Working Capital calculation | Confirmation from Buyer's financial advisors |
| E | The identity of the Company's "top customer" (Prairieline) consent status—whether Prairieline has indicated it will consent | Status update from Seller; the consent is a closing condition (SPA § 7.2(d)) but no evidence of progress is in the folder |
| F | Whether the FAA investigation has progressed since October 20, 2026 (date of Schedule Supplement No. 1) | Updated status from Seller under SPA § 6.6 |
| G | The content of the Escrow Agreement (Exhibit A to the SPA)—not included in the folder | The full executed or agreed form of Exhibit A |
| H | Whether Buyer's board has scheduled or approved the RSU grant for Dr. Okonkwo-Lisle (KEA § 3.4) | Internal confirmation from Buyer |
| I | The terms of the month-to-month Boone Hangar lease (notice period, renewal rights) | The lease document from the Data Room |

---

## V. SUMMARY OF RECOMMENDED ACTIONS BEFORE RESPONDING TO SELLER

1. **Draft a side letter or amendment** addressing the § 6.8 deemed waiver (Issue 1), the "Business" definition (Issue 2), the TSA § 8.1 indemnity (Issue 3), the cyber insurance gap (Issue 4), and the tax survival period (Issue 5). These are the items most likely to require negotiation with Seller.

2. **Send a separate request** to Seller for: (a) confirmation of Prairieline consent status, (b) updated FAA investigation status, (c) confirmation of Illinois/Kansas license renewal status, (d) identity of the cloud infrastructure provider and its consent requirements, and (e) confirmation that the D&O tail will be bound before the Outside Date.

3. **Internally confirm:** (a) Buyer's board approval of the RSU grant, (b) replacement health and cyber insurance arrangements effective at Closing, (c) funds flow memorandum reflecting escrow fees as a separate line item, and (d) scheduling of the joint physical count.

4. **Review the Escrow Agreement (Exhibit A)** when it becomes available to confirm that the release mechanics align with the extended survival periods we are seeking for tax and the FAA investigation.