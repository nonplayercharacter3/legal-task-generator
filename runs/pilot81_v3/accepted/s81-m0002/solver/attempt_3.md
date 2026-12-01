# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Nasain Hearth Bakeries, Inc. – Review of Supply Agreement with Naipeix Milling Company and Related Documents

---

## Summary of Documents Reviewed

| # | Document | Date |
|---|---|---|
| 1 | Supply Agreement (executed) | January 15, 2025 |
| 2 | First Amendment to Supply Agreement | September 1, 2026 (signed Aug. 28, 2026) |
| 3 | Data Processing Addendum | February 3, 2025 |
| 4 | Side Letter re: 2026 Price Adjustment | September 14, 2026 |
| 5 | Prior Draft Supply Agreement (privileged, superseded) | December 9, 2024 |
| 6 | Certificate of Insurance (Revision 1) | September 8, 2026 |

---

## ISSUE 1 – CRITICAL: First Amendment Narrows "Specifications" to Exclude Allergen-Control Standards

**Where:** First Amendment § 1.1 (replacing Supply Agreement § 1.1 definition of "Specifications"); Supply Agreement § 1.1 (definitions of "Nonconforming Product," "Specifications"), § 6.1, § 7.1(a), Exhibit A-1 § 7.

**Explanation:**

The executed Supply Agreement defines "Specifications" as "collectively, the flour quality parameters set out in Exhibit A-1 **and the allergen-control standards set out in Exhibit A-2**" (supply_agreement.md § 1.1). The First Amendment deletes that definition in its entirety and replaces it with:

> "Specifications" means **solely** the flour quality parameters (protein, moisture, ash and falling number) set out in Exhibit A-1, as amended from time to time in accordance with this Agreement.
> — first_amendment.md § 1.1

The word "solely" makes the exclusion express. The practical consequences cascade through the Agreement:

- **"Nonconforming Product"** (supply_agreement.md § 1.1) is defined as product that "does not conform to the Specifications or to the warranties in Section 7.1, or that is adulterated or misbranded." A Lot that fails the 2.5 ppm cross-contact threshold in Exhibit A-2 § 4(b) but still meets the A-1 quality parameters and is not technically "adulterated" under FDA regulations may no longer qualify as Nonconforming Product.
- **Warranty § 7.1(a)** (supply_agreement.md) warrants conformance to "the Specifications." Allergen-control compliance is no longer within that warranty.
- **Rejection right § 6.1** (supply_agreement.md) permits Buyer to refuse delivery if the CoA "shows any result outside the Specifications." Cross-contact test results governed by A-2 may no longer be "outside the Specifications."
- **Exhibit A-1 § 7** still requires the CoA to "include the allergen statement required by Exhibit A-2," creating a circularity: A-1 (which *is* part of the Specifications) mandates compliance with A-2 (which *is not*).

What survives: Section 14.1(a) (immediate termination for allergen nonconformity), Section 5.2 (transport equipment), Section 3.8 (substitutions), Section 8.2 (specification changes), and Section 8.3 (audits) each reference "Exhibit A-2" or "allergen-control standards" directly rather than through the defined term "Specifications." So those provisions are not textually affected. However, the core rejection, warranty, and Nonconforming Product framework—which is the day-to-day mechanism for enforcing quality—is significantly weakened.

**Why it matters for Nasain Hearth:** Buyer markets its products as "produced without tree nuts or peanuts" (supply_agreement.md Recital B). A single allergen cross-contact event is an existential brand and liability risk. Under the amended definition, if a Lot tests at, say, 4 ppm peanut protein (above the 2.5 ppm LOQ in A-2 § 4(a) but below any FDA action level), Buyer may lack a clear contractual basis to reject it as Nonconforming Product, to claim a warranty breach under § 7.1(a), or to trigger the recall-cost allocation in § 7.3 (which keys off "Nonconforming Product" or "breach by Supplier of this Agreement").

**Recommended fix:**

1. **Immediately** negotiate a Second Amendment restoring the original "Specifications" definition (or, at minimum, adding a sentence: "For purposes of Sections 6, 7 and 14 of the Agreement, the Specifications also include the allergen-control standards set out in Exhibit A-2").
2. If Supplier resists, add a standalone warranty in § 7.1: "Each Product shall comply with the allergen-control standards in Exhibit A-2," making A-2 compliance an independent warranty rather than a component of the Specifications definition.
3. Clarify in the Nonconforming Product definition that failure to comply with Exhibit A-2 constitutes nonconformity regardless of the Specifications definition.
4. **Flag:** I cannot determine from the documents why this change was made. The First Amendment recitals do not explain it. It is possible this was a drafting error (e.g., counsel intended to narrow only the *quality parameters* cross-reference for the Maspeth ramp-up context) or a negotiated trade-off for the Maspeth addition. **We need to confirm with the client's deal team whether this was intentional.** If it was unintentional, it should be corrected before the Maspeth Start Date.

---

## ISSUE 2 – HIGH: Buyer's Price Rejection Notice Was Likely Untimely

**Where:** Side Letter §§ 1.1, 2.1–2.2; Supply Agreement § 4.5.

**Explanation:**

Section 4.5 of the Supply Agreement provides:

> "Buyer may reject the adjusted prices for any affected Product by written notice to Supplier **delivered within thirty (30) days after receipt** of the Price Adjustment Notice."

The 2026 Price Notice was received by Buyer on **June 1, 2026** (side_letter_price_adjustment.md § 1.1). Thirty days after June 1 is **July 1, 2026**. Buyer's Rejection Notice was delivered by hand on **August 10, 2026** (side_letter_price_adjustment.md § 2.1)—**70 days** after receipt, 40 days outside the contractual window.

Under the plain text of § 4.5: "If Buyer does not deliver a rejection notice within that period, the adjusted prices stated in the Price Adjustment Notice shall apply from their effective date."

Supplier's position (side_letter_price_adjustment.md § 2.2) is that the Rejection Notice is ineffective. Buyer's position is that it was effective. The Side Letter is an interim arrangement that expressly preserves both positions (side_letter_price_adjustment.md § 8.1) and does not resolve the dispute.

**Why it matters for Nasain Hearth:** If the rejection was untimely, the 14% price increase is contractually binding, and Buyer is paying $28.33/$31.24/$33.74 per cwt rather than $24.85/$27.40/$29.60. At Buyer's volume (75% primary supplier obligation across two facilities, including the new Maspeth facility), the annual Differential could be substantial. More importantly, Buyer is currently paying the Adjusted Prices "under protest" (side_letter_price_adjustment.md § 2.3), which means cash is going out the door on a potentially losing position.

**Potential arguments for Buyer (not resolvable from the documents alone):**
- Whether the 30-day period should run from the *effective date* of the adjustment (July 1) rather than the *receipt date* (June 1)—but the text says "after receipt."
- Whether Supplier's cost statement was insufficiently detailed to constitute a valid Price Adjustment Notice under § 4.5 ("reasonably detailed statement of the changes in wheat, energy, freight and labor costs"), which might toll or invalidate the notice. The Side Letter § 5.1 requires a supplemental cost statement, suggesting the original may have been thin.
- Equitable estoppel or waiver if Supplier accepted payments at Prior Prices for any period (though the Side Letter § 1.3 states Supplier invoiced at Adjusted Prices from July 1 and Buyer paid at Prior Prices only, with the Differential unpaid).

**Recommended fix:**

1. **Assess litigation risk candidly.** On the plain text, Supplier has the stronger position. We should model the cost of the Differential over the remainder of the Contract Year (through June 30, 2027) and over a potential 5-year Renewal Term.
2. **Pursue the supplemental cost statement** (side_letter_price_adjustment.md § 5.1, due within 20 Business Days of the Side Letter). If the cost justification is inadequate, that supports both a negotiated settlement and a potential argument that the Price Adjustment Notice was defective.
3. **Set an internal deadline** for resolution. The Side Letter has no outside date (side_letter_price_adjustment.md § 9.1—it runs until Resolution, termination notice, or Agreement termination). If the dispute drags into 2027, Buyer will be paying inflated prices while the Maspeth facility ramps up. Consider whether to invoke § 18.3 escalation or file suit in New York County to force a resolution.
4. **Flag:** We cannot determine from the documents whether Buyer's August 10 rejection was late due to an internal processing error or a deliberate strategic choice. **Confirm with the client's procurement team why the rejection was not delivered by July 1.**

---

## ISSUE 3 – HIGH: Change of Control – Ostrevin Merger Triggers Supplier Termination Right

**Where:** Supply Agreement § 1.1 (definition of "Change of Control"), § 14.2; First Amendment Recital B.

**Explanation:**

The First Amendment recites that Nasain Group Holdings, LLC (Parent, owner of all Buyer voting securities) has signed a merger agreement with Ostrevin Food Partners, L.P., with closing expected in Q1 2027 (first_amendment.md Recital B).

Section 14.2 of the Supply Agreement provides:

> "Buyer shall notify Supplier in writing within ten (10) Business Days after Buyer undergoes a Change of Control. If Buyer undergoes a Change of Control **without Supplier's prior written consent**, Supplier may terminate this Agreement by giving Buyer not less than thirty (30) days' written notice, which notice must be given within ninety (90) days after Supplier receives Buyer's notice of the Change of Control or otherwise becomes aware of it."

The definition of "Change of Control" (supply_agreement.md § 1.1) includes "the acquisition, directly or indirectly, by any Person or group of Persons acting in concert … of more than 50% of the voting securities of Buyer **or any parent of Buyer**." Ostrevin's acquisition of Parent (which holds 100% of Buyer) is squarely within this definition.

The First Amendment does not address the Change of Control consent requirement. It recites the merger but does not obtain Supplier's consent or waive § 14.2.

**Why it matters for Nasain Hearth:** If the Ostrevin merger closes in Q1 2027 without Supplier's prior written consent, Supplier can terminate the entire Agreement on 30 days' notice (within 90 days of learning of the CoC). This would eliminate Buyer's flour supply at both the LIC and Maspeth facilities at the worst possible time—Maspeth is still in ramp-up (90-day Ramp-Up Period under first_amendment.md § 3.6), and Buyer has a 75% primary supplier obligation that would be disrupted. The transition assistance in § 14.5 (up to 90 days of continued supply) would apply, but only if the termination is not for Buyer's uncured failure to pay.

**Recommended fix:**

1. **Obtain Supplier's prior written consent to the Change of Control before the Ostrevin merger closes.** This is the cleanest solution. Given that Supplier has already signed the First Amendment acknowledging the merger (Recital B) and warranting capacity for both facilities (§ 7.2), there is a commercial basis to request consent.
2. If Supplier demands consideration (e.g., a price increase, a longer term, or a volume commitment), negotiate that in a written consent or a Second Amendment.
3. **Calendar the 10-Business-Day notification obligation** under § 14.2 for the date the merger actually closes. Failure to notify within that window could itself be a breach.
4. **Flag:** We do not have the Ostrevin merger agreement in the folder. We cannot confirm the expected closing date or whether there are any conditions that might delay it past the Maspeth Start Date. **Request the merger agreement or a summary of its key dates from the client.**

---

## ISSUE 4 – MODERATE: Five-Year Auto-Renewal with Narrow Notice Window

**Where:** Supply Agreement § 2.2.

**Explanation:**

The Initial Term is three years from January 15, 2025, expiring **January 14, 2028**. Upon expiration, the Agreement "renews automatically for successive renewal terms of **five (5) years** each" unless a Party gives non-renewal notice during the window that "begins one hundred fifty (150) days before, and ends one hundred twenty (120) days before, the expiration."

For the Initial Term expiration on January 14, 2028:
- 150 days before = **August 17, 2027**
- 120 days before = **September 16, 2027**

Buyer has a **30-day window** (August 17 – September 16, 2027) to deliver non-renewal notice. Missing that window locks Buyer into a five-year term through January 2033.

The prior draft (prior_draft_supply_agreement.md § 2.2) had a mutual-agreement extension model with 180-day advance discussions—significantly more flexible. The executed agreement replaced this with auto-renewal, a change that favors Supplier.

**Why it matters for Nasain Hearth:** The Ostrevin merger is expected to close in Q1 2027. By the August–September 2027 notice window, the post-merger entity will have only 5–7 months of operating history. If the merged company wants to restructure its supply chain, consolidate bakeries, or negotiate with a different miller, it will already be locked in for five years. Additionally, § 2.2 provides that "the prices then in effect under Section 4 shall continue to apply during each Renewal Term"—but § 4.5 still permits annual adjustments, so prices are not truly fixed.

**Recommended fix:**

1. **Calendar the non-renewal notice window (August 17 – September 16, 2027) now** and assign ownership. Set internal reminders at 6 months and 3 months before the window opens.
2. In connection with the Change of Control consent (Issue 3), consider negotiating a modification to § 2.2—e.g., reducing the renewal term from 5 years to 1 or 2 years, or widening the notice window.
3. If the Ostrevin merger materially changes Buyer's volume profile, assess whether the 75% primary supplier obligation (§ 3.2) remains appropriate for a 5-year term.

---

## ISSUE 5 – MODERATE: Split Governing Law and Forum (DPA vs. Supply Agreement)

**Where:** Data Processing Addendum §§ 11.1–11.2; Supply Agreement §§ 18.1–18.2, 19.3.

**Explanation:**

| Document | Governing Law | Forum |
|---|---|---|
| Supply Agreement (§ 18.1–18.2) | New York | New York County (state & federal) |
| Data Processing Addendum (§ 11.1–11.2) | **New Jersey** | **Camden County, NJ** (state & federal) |
| Side Letter (§ 10.4) | New York (incorporates § 18.1, 18.2) | New York County |

Section 19.3 of the Supply Agreement (order of precedence) provides that the DPA "shall prevail as to its subject matter." So for data protection disputes, New Jersey law and Camden County forum control.

**Why it matters for Nasain Hearth:** A single incident—e.g., a cyberattack on the VMI Portal that exposes Buyer Personal Data *and* disrupts delivery scheduling—could implicate both the DPA (data breach, NJ law/Camden County) and the Supply Agreement (delivery failure, NY law/New York County). This creates:
- Risk of inconsistent legal standards (NJ vs. NY contract interpretation, data privacy law).
- Potential forum-fighting or anti-suit injunction issues.
- Increased cost and complexity for Buyer (a New York company) to litigate in two jurisdictions.

The DPA's NJ governing law is somewhat understandable (Supplier is a NJ corporation, and the VMI Portal infrastructure is hosted in Virginia/Ohio/Pennsylvania/Texas per Annex 3), but the split is still operationally burdensome.

**Recommended fix:**

1. In the next amendment (e.g., the Second Amendment addressing Issue 1), propose conforming the DPA's governing law and forum to New York / New York County, consistent with the Supply Agreement.
2. If Supplier resists, at minimum add a provision that the Parties shall attempt to consolidate related claims in a single forum, or that the DPA forum clause yields to the Supply Agreement forum clause where claims arise from the same factual matrix.
3. **Lower priority** given the other issues, but worth raising in the next negotiation.

---

## ISSUE 6 – MODERATE: Product Contamination and Recall Insurance Is First-Party Only

**Where:** Certificate of Insurance § 7.5; Supply Agreement § 13.2; Certificate of Insurance § 5.6(f).

**Explanation:**

Section 13.2 of the Supply Agreement requires additional insured status on the CGL (§ 13.1(a)), Auto (§ 13.1(c)), and Umbrella (§ 13.1(d)) policies. It does **not** require additional insured status on the Product Contamination and Recall policy (§ 13.1(b)).

The Certificate confirms this: "The Product Contamination and Recall policy is a first-party policy and does not provide additional insured status" (certificate_of_insurance.md § 7.5). However, the policy covers "third-party recall expenses incurred by the Named Insured's customers, including the certificate holder" as covered loss (§ 5.6(f)), and the policy includes a "Third-Party Recall Expenses" insuring agreement (§ 5.6(b)(4)).

**Why it matters for Nasain Hearth:** In an allergen contamination recall:
- Supplier's own recall costs are covered as first-party loss under the PCR policy.
- Nasain Hearth's recall costs (notification, retrieval, destruction, replacement, customer chargebacks) are covered as "third-party recall expenses" under the same policy.
- But Nasain Hearth is **not** an additional insured. It cannot make a direct claim under the policy. It must rely on (a) Supplier's indemnity under § 7.3 of the Supply Agreement, or (b) Supplier's cooperation in filing a claim under the PCR policy for the third-party recall expenses component.
- If Supplier disputes the claim, becomes insolvent, or the insurer denies coverage, Nasain Hearth has no direct privity with the PCR insurer.

The $50,000 per-event retention (§ 5.6(e)) is Supplier's, not Buyer's, so that is not a direct exposure.

**Recommended fix:**

1. The current structure is workable because § 7.3 of the Supply Agreement (uncapped per § 12.3(a)) requires Supplier to bear all recall costs and indemnify Buyer. The PCR policy is Supplier's funding mechanism for that obligation.
2. **Request a copy of the PCR policy** (or at minimum the Third-Party Recall Expenses insuring agreement and any exclusions) to confirm that Nasain Hearth's recall costs—particularly customer chargebacks, slotting fees, and lost profits on finished goods—are within the scope of "third-party recall expenses." The Certificate's description is high-level.
3. Consider requesting that the PCR policy name Buyer as a "designated customer" with direct claim rights (the waiver of subrogation endorsement AUI-WS-12 already uses the term "Designated Customer," suggesting the policy has a mechanism for this).
4. **Flag:** We do not have the full PCR policy in the folder. The Certificate is "a matter of information only" (§ 13.1). **Request the policy from Supplier or its broker (Brantwell Risk Partners, certificates@brantwellrisk.com).**

---

## ISSUE 7 – MODERATE: Side Letter Lacks an Outside Resolution Date

**Where:** Side Letter § 9.1.

**Explanation:**

The Side Letter remains in effect until the earliest of: (a) a Resolution (written settlement or final non-appealable judgment); (b) 30 days after either Party gives termination notice; or (c) expiration/termination of the Agreement (§ 9.1).

There is no outside date, no deadline for the § 6.1 commercial meeting, and no consequence for failure to resolve. The § 6.1 meeting is to occur "within thirty (30) days after Buyer receives the supplemental statement" (§ 5.1, due 20 Business Days after the Side Letter). So the earliest the meeting could occur is roughly 50–55 days after September 14, 2026 (mid-November 2026). If that meeting fails, § 6.2 provides for an executive meeting within 30 more days. But if *that* fails, there is no further mechanism short of litigation.

Meanwhile, Buyer is paying the 14% Differential on every invoice (§ 2.3, § 4.2).

**Why it matters for Nasain Hearth:** If the dispute is not resolved by, say, March 2027 (when the Ostrevin merger may close and the Maspeth facility is in full production), Buyer will have paid approximately 6–8 months of inflated prices. The cash outflow is real even if ultimately recoverable under § 6.6(a). Additionally, an unresolved price dispute creates uncertainty for Buyer's own pricing to its customers during the Maspeth ramp-up.

**Recommended fix:**

1. **Use the § 6.1 meeting (expected ~November 2026) as a decision point.** If Supplier's supplemental cost statement (§ 5.1) does not justify the full 14%, press for a reduced adjustment or a split-the-difference settlement for the remainder of the Contract Year.
2. If no progress by the § 6.2 executive meeting, evaluate filing suit in New York County under § 18.2 to force adjudication. The Side Letter § 6.5 requires a "final, non-appealable judgment" for Resolution, so a trial-level decision is not enough—factor in appeal time.
3. **Consider whether to terminate the Side Letter** under § 9.1(b) (30 days' notice) if the dispute is not progressing. Upon termination, § 9.2 provides that Buyer's obligation to pay the Differential "shall be determined under the Agreement"—which, if the rejection was untimely (Issue 2), means the Adjusted Prices apply. So termination of the Side Letter does not help Buyer on the price question, but it does remove the "under protest" framework and the monthly statement obligation.
4. **Flag:** We cannot assess the merits of the price dispute without seeing Supplier's original cost statement (May 29, 2026) and the supplemental statement (due ~October 2026). **Request both from the client's procurement team.**

---

## ISSUE 8 – LOW: Insurance Certificate – General Aggregate Limit Applies Per Location

**Where:** Certificate of Insurance § 5.2(c).

**Explanation:**

The CGL policy states: "General Aggregate Limit Applies Per: Location." This means the $4,000,000 general aggregate is available separately at each scheduled location. For the Named Insured's own facilities, this is standard. For the certificate holder's additional insured coverage, the practical effect is that if a claim arises at the LIC Bakery and another at the Maspeth Facility, each could draw on a separate $4M aggregate (subject to the policy's terms).

This is not a deficiency—it is potentially favorable to Buyer (more available limits). However, it is worth confirming that both Delivery Locations are scheduled on the CGL policy. The Certificate § 6.2 lists both locations in the "Operations and Locations" description, and the CG 25 04 endorsement (Designated Location(s) General Aggregate Limit, § 11.1) confirms the per-location structure.

**Recommended fix:** No action needed. Note for the file that both locations are covered under the per-location aggregate structure.

---

## ISSUE 9 – LOW: DPA Subprocessor – Tallowmere Telemetry Has Access to Audit Logs

**Where:** Data Processing Addendum, Annex 3.

**Explanation:**

Tallowmere Telemetry Systems, LLC (Pittsburgh, PA) performs "Operation of the silo telemetry data platform and its integration with the VMI Portal; **access to user audit logs for support purposes only**" (data_processing_addendum.md, Annex 3).

Audit logs include "each user's log-in, log-out, confirmation of replenishment orders and download of documents" (§ 5.3). If Tallowmere personnel can view these logs, they can see which Buyer employees are accessing the portal, when, and what documents they download. This is Buyer Personal Data under the DPA.

The DPA requires that Subprocessors be bound by agreements "no less protective" than the DPA itself (§ 6.3), and that Supplier remains responsible for Subprocessor acts (§ 6.4). But we do not have the Tallowmere subprocessor agreement in the folder.

**Why it matters for Nasain Hearth:** Limited. The data involved is operational (who confirmed a replenishment order), not highly sensitive. Annex 1 § 3 confirms no sensitive data (SSNs, biometrics, etc.) is collected. But if Buyer has personnel it wishes to keep off certain logs (e.g., during an internal investigation), Tallowmere's access could be a concern.

**Recommended fix:**

1. Request a copy of the Tallowmere subprocessor agreement to confirm data protection terms (per DPA § 6.3).
2. Confirm that Tallowmere's access to audit logs is read-only and that logs are not retained at Tallowmere beyond what is necessary for support.
3. **Low priority** relative to Issues 1–3.

---

## ISSUE 10 – LOW: Prior Draft Confirms Auto-Renewal Was a Negotiated Change Favorable to Supplier

**Where:** Prior Draft § 2.2 vs. Supply Agreement § 2.2.

**Explanation:**

The prior draft (December 9, 2024) provided for extension only by mutual written agreement, with good-faith discussions beginning 180 days before expiration. The executed agreement (January 15, 2025) replaced this with automatic 5-year renewals subject to a 30-day non-renewal notice window. This was a material change between draft and execution that favored Supplier.

This is relevant context for Issue 4 and for any negotiation with Supplier going forward (e.g., in connection with the Change of Control consent or the Specifications fix). It demonstrates that the executed agreement was not the last word in the negotiation and that Supplier obtained favorable terms at the execution stage.

**Recommended fix:** No direct fix. Use as leverage context in future negotiations.

---

## Issues I Cannot Resolve From the Documents Alone

| # | Item | What We Need |
|---|---|---|
| A | Why the First Amendment narrowed "Specifications" to exclude A-2 | Confirmation from client's deal team whether this was intentional; if so, the business rationale |
| B | Why Buyer's Rejection Notice was delivered August 10 rather than by July 1 | Internal timeline from procurement; whether there was a dispute about the adequacy of the cost statement that delayed the rejection |
| C | Ostrevin merger closing date and conditions | The merger agreement or a summary from the client's M&A counsel |
| D | Supplier's original 2026 cost statement (May 29, 2026) and supplemental statement (due ~Oct. 2026) | Both documents from the client's procurement/AP team |
| E | Full PCR policy (AUI-PCR-61207) | Request from Brantwell Risk Partners or Supplier |
| F | Tallowmere subprocessor agreement | Request from Supplier under DPA § 6.3 / § 9.1 |
| G | Whether Supplier has given or will give "prior written consent" to the Change of Control | Confirmation from client; if not yet requested, this is urgent |
| H | Current status of Maspeth Start Date notification | Whether Buyer has given the § 3.4 notice and what date was set |

---

## Priority Action Items

1. **Immediately:** Confirm with client whether the Specifications narrowing (Issue 1) was intentional. If not, prepare a Second Amendment to restore A-2 to the Specifications definition or add a standalone allergen warranty.
2. **Before Ostrevin closing (expected Q1 2027):** Obtain Supplier's written consent to the Change of Control (Issue 3). Calendar the 10-Business-Day notification obligation.
3. **By mid-November 2026:** Review Supplier's supplemental cost statement (due ~Oct. 2026) and prepare for the § 6.1 commercial meeting on the Price Dispute (Issue 7).
4. **By August 17, 2027:** Decide whether to deliver non-renewal notice under § 2.2 (Issue 4). Set internal reminder now.
5. **Ongoing:** Track the Side Letter's monthly statements and cumulative Differential payments. Model total exposure if the Price Dispute is resolved in Supplier's favor.