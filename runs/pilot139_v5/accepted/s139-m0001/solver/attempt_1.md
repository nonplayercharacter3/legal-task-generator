# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Feiveirt Artisan Bakeries, Inc. – Valaith Software License Agreement: Issues for Proposed Acquisition by Pellmont Foods Holdings, LLC

---

## Summary

The Software License Agreement between Feiveirt and Valaith Software Systems, Inc. (dated March 16, 2026, with Order Form No. VSS-FAB-001 and a Data Processing Addendum) presents several material issues for the proposed acquisition. The most urgent are: (1) a change-of-control consent requirement that the Term Sheet has not addressed; (2) a definitional conflict in the Order Form that likely strips Feiveirt's recipe and formulation data of its protective status; (3) a late rejection notice that has probably resulted in deemed acceptance of the disputed Allergen-Scaling Module, undermining Feiveirt's basis for withholding $120,000; and (4) a split governing-law/jurisdiction structure between the Agreement and the DPA that complicates data-breach claims. Details and recommended fixes follow.

---

## Issue 1: Change of Control Requires Valaith's Consent – Term Sheet Omits This

**Where:** Software License Agreement § 14.2; § 1.5 (definition of "Change of Control"); Acquisition Term Sheet § 5.2(c).

**What it says:**

- § 14.2 provides: "A Change of Control of Customer shall be deemed an assignment of this Agreement for purposes of this Section 14. Any assignment by Customer, including any Change of Control of Customer, made without the prior written consent of Licensor shall be null and void, and Licensor may terminate this Agreement and all Order Forms upon written notice to Customer."
- § 1.5 defines Change of Control to include (a) acquisition of >50% of voting securities and (b) a merger where pre-transaction holders end up with ≤50% of the surviving entity.
- The Term Sheet (§ 2.1) contemplates a reverse triangular merger in which Merger Sub merges into Feiveirt and Feiveirt survives as a wholly owned subsidiary of Pellmont. This squarely triggers § 1.5(a) and (b).
- Term Sheet § 5.2(c) represents that "No third-party consents are required in connection with the Transaction other than the consent of the Company's senior lender, Brandywine Commercial Bank, N.A."

**Why it matters:** Without Valaith's written consent, the change of control is "null and void" under the contract, and Valaith has an express right to terminate the entire Agreement and all Order Forms. That would cut off Feiveirt's (and post-closing, the surviving company's) right to use the OvenPath Suite, which supports production planning and allergen scaling at all four facilities. The Term Sheet's consent representation is inaccurate as drafted, which creates disclosure-schedule and indemnification exposure for the Sellers and a potential closing-condition failure for the Buyer.

**Recommended fix:**

1. Add Valaith's consent to the list of required third-party consents in Term Sheet § 5.2(c) and ensure it is reflected in the disclosure schedule.
2. Begin the consent request with Valaith immediately (do not wait for signing of the Definitive Agreement). Given the active dispute (see Issue 3), Valaith has leverage and may condition consent on resolution of the withheld $120,000 or other commercial terms.
3. In the Definitive Agreement, consider making Valaith's consent a closing condition (or at minimum a condition to the accuracy of the no-conflicts representation at closing).
4. Negotiate a consent letter that also addresses the Order Form's Aggregated Data definition (Issue 2) as part of the package.

---

## Issue 2: Order Form Redefines "Aggregated Data" to Include Feiveirt's Recipe and Formulation Data

**Where:** Order Form § 7.3; Software License Agreement § 1.2; § 5.3; § 2.3 (Order of Precedence).

**What it says:**

- Agreement § 1.2 defines "Aggregated Data" as data that (a) is derived from Customer's use, (b) "has been aggregated with data from other Licensor customers and de-identified so that it does not identify, and cannot reasonably be used to identify, Customer," and (c) "excludes Customer's recipes, formulations, ingredient ratios, bake profiles, process parameters and any other Customer Formulation Data."
- Order Form § 7.3 states: "'Aggregated Data,' as used in this Order Form and the Agreement, means all data and information derived from Customer's use of the Software, including system performance metrics, usage statistics, feature utilization rates, production-volume trends, **recipe formulations, ingredient ratios, bake profiles and yield data**, in each case **whether or not de-identified and whether or not combined with data from other Licensor customers**."
- Agreement § 2.3 (Order of Precedence): the Order Form ranks second, above the body of the Agreement (third).
- Agreement § 5.3: "Licensor shall own all Aggregated Data and may use, reproduce, modify, distribute and disclose Aggregated Data for any lawful purpose…including to develop and offer benchmarking features to Licensor's other customers."

**Why it matters:** The Order Form's definition is irreconcilably broader than the Agreement's. It expressly includes recipe formulations, ingredient ratios, bake profiles and yield data – the very categories the Agreement's definition was drafted to exclude as "Customer Formulation Data." It also removes the de-identification and cross-customer aggregation requirements. Because the Order Form controls under § 2.3, Valaith likely has the contractual right to collect, own, and use Feiveirt's core proprietary recipes and formulations for any lawful purpose, including building benchmarking tools for Feiveirt's competitors. This directly contradicts the Term Sheet representation at § 5.2(h) that "The Company owns or has a valid right to use all intellectual property used in its business, including its proprietary recipes, formulations and brand names." If Valaith is already using this data (or begins using it post-closing), Feiveirt's most valuable intangible asset is at risk.

**Recommended fix:**

1. Treat this as a priority item in the Valaith consent negotiation. Seek an amendment to Order Form § 7.3 that conforms the definition to Agreement § 1.2 (i.e., excludes Customer Formulation Data and requires de-identification and aggregation).
2. If Valaith resists, at minimum negotiate a carve-out: "Notwithstanding the foregoing, 'Aggregated Data' shall not include Customer Formulation Data as defined in Section 1.9 of the Agreement."
3. In the Definitive Agreement, add a specific representation or disclosure-schedule item flagging this definitional conflict, and consider a special indemnity from the Sellers for pre-closing use of Feiveirt formulation data by Valaith.
4. Post-closing, conduct a data-use audit: request from Valaith (under § 5.3 and the DPA) confirmation of what data has been collected and whether any Feiveirt formulation data has been incorporated into Aggregated Data or made available to third parties.

---

## Issue 3: Late Rejection Notice Likely Results in Deemed Acceptance of the Allergen-Scaling Module

**Where:** Software License Agreement § 4.3; Order Form § 4.2; Term Sheet § 5.3(a); Order Form § 3.3(b); § 4.5.

**What it says:**

- Order Form § 4.2: Acceptance Period is "30 days following the Delivery Date."
- Term Sheet § 5.3(a): "Valaith made the OvenPath Allergen-Scaling Module available for download on June 2, 2026. On July 20, 2026, the Company delivered to Valaith a written rejection notice…"
- Agreement § 4.3: "If Customer does not deliver a written rejection notice within the Acceptance Period… the module or component shall be deemed accepted by Customer."
- Order Form § 3.3(b): The second $120,000 Implementation Fee installment "shall be invoiced upon acceptance of the OvenPath Allergen-Scaling Module."
- Order Form § 4.5: The second installment "shall become invoiceable upon acceptance of the OvenPath Allergen-Scaling Module, whether such acceptance is actual or deemed under Section 4.3 of the Agreement."

**Why it matters:** The Delivery Date was June 2, 2026. The 30-day Acceptance Period ended July 2, 2026. Feiveirt's rejection notice was delivered July 20, 2026 – 18 days after the deadline. Under the plain language of § 4.3, the module is deemed accepted. Once deemed accepted, the second $120,000 installment became invoiceable under Order Form § 4.5. Feiveirt's continued withholding of that payment likely constitutes a payment default, which gives Valaith:

- The right to charge late interest under Agreement § 11.3 (1% per month);
- The right to suspend Support Services after 15 days' notice under § 11.4 (if the amount is undisputed and unpaid >30 days past due); and
- Potential termination for material breach under § 12.3 (30-day cure period).

This weakens Feiveirt's negotiating position on the change-of-control consent (Issue 1) and creates a contingent liability that the Buyer should price in. It also means the Term Sheet's disclosure of the dispute at § 5.3(a) understates Feiveirt's exposure: the issue is not merely a "dispute" but a probable payment default.

**Recommended fix:**

1. Assess whether Feiveirt can argue that the Acceptance Period should be tolled or extended (e.g., if the module was not fully delivered or if Valaith's conduct prevented testing). This is a factual question – confirm whether Feiveirt actually had the module in a testable state on June 2.
2. If the deemed-acceptance position is strong (as it appears to be), recommend that Feiveirt pay the $120,000 (or place it in escrow) as part of the Valaith consent negotiation. This removes Valaith's leverage and the payment-default argument.
3. In the Definitive Agreement, reflect the true state of the dispute in the disclosure schedule and consider a specific indemnity or purchase-price adjustment for the $120,000 (plus any accrued interest) if Feiveirt's position fails.
4. Confirm whether Feiveirt used the module in "live production" before July 20. If so, deemed acceptance is triggered by the second prong of § 4.3 as well, making the position even weaker.

---

## Issue 4: Split Governing Law and Jurisdiction Between Agreement and DPA

**Where:** Software License Agreement § 15.1–15.2; DPA § 12.1–12.2; Agreement § 2.3.

**What it says:**

- Agreement § 15.1: Delaware law. § 15.2: Exclusive jurisdiction in New Castle County, Delaware.
- DPA § 12.1: New York law. § 12.2: Exclusive jurisdiction in New York County, New York.
- Agreement § 2.3: The DPA has first priority "with respect to matters within its scope."

**Why it matters:** A data security incident involving Feiveirt's employee or customer personal data would implicate both the Agreement (Section 7, Data Security) and the DPA. The parties could end up litigating related claims in two different forums under two different bodies of law. This creates practical difficulties (parallel proceedings, inconsistent outcomes, increased legal costs) and strategic uncertainty. For the Buyer, it complicates the risk assessment for data-privacy representations (Term Sheet § 5.2(i)) and any post-closing data-breach indemnity.

**Recommended fix:**

1. In the Valaith consent/amendment negotiation, seek to conform the DPA's governing law and jurisdiction to Delaware (matching the Agreement). If Valaith resists, at minimum add a provision that the parties shall litigate all claims arising from the same incident in a single forum.
2. For the Definitive Agreement, ensure the data-privacy representation and any related indemnity account for the split-law structure. The Buyer's R&W insurance underwriter will want to understand this.

---

## Issue 5: DPA Liability Cap Undercuts the Agreement's Exclusion for Data Security Breaches

**Where:** Agreement § 10.1 (cap); § 10.3(c) (exclusion for DPA breaches); DPA § 9.1 (DPA's own cap); Agreement § 2.3 (precedence).

**What it says:**

- Agreement § 10.1: General cap = fees paid in the 12 months preceding the claim (approximately $223,200 based on the Order Form fees).
- Agreement § 10.3(c): The cap "shall not apply to… Licensor's breach of Section 7 (Data Security) or of the DPA." Read in isolation, this suggests uncapped liability for data-security breaches.
- DPA § 9.1: "Processor's total aggregate liability arising out of or relating to this DPA, including any Security Incident…shall not exceed the Fees paid by Controller under the Agreement in the twelve (12) months preceding the event giving rise to the claim."
- Agreement § 2.3: The DPA has first priority "with respect to matters within its scope."

**Why it matters:** The Agreement appears to carve DPA breaches out of the general cap (implying uncapped exposure for Valaith), but the DPA itself imposes an identical cap (~$223,200). Because the DPA controls for matters within its scope, a data-breach claim by Feiveirt is almost certainly capped at roughly $223,000. For a company processing personal data of employees across four facilities, customers (retail grocery, foodservice, club-store buyers), and suppliers, a meaningful breach could generate notification costs, regulatory exposure, and third-party claims well in excess of that amount. The DPA § 7.5 cost-reimbursement provision (notification, credit monitoring, call center, forensics) helps, but it is itself subject to the § 9.1 cap.

**Recommended fix:**

1. In the amendment/consent negotiation, seek to raise the DPA cap to a multiple of annual fees (e.g., 2x or 3x) or to a fixed dollar amount (e.g., $1,000,000), consistent with the $5,000,000 TEO insurance limit Valaith carries.
2. Alternatively, negotiate that the DPA cap does not apply to Valaith's reimbursement obligations under DPA § 7.5 (incident response costs).
3. For the Definitive Agreement, the Buyer should factor this capped recovery into its data-privacy risk assessment and R&W insurance underwriting.

---

## Issue 6: Technology E&O Insurance Is Claims-Made; Policy Period Expires Before Target Closing Date

**Where:** Insurance Certificate Cover Letter § 5.2.2, § 5.2.8, § 7.1; Agreement § 13.1; Term Sheet § 6.1.

**What it says:**

- Cover Letter § 5.2.2: The TEO policy (Meridian Specialty, $5M) is "written on a claims-made and reported basis."
- Cover Letter § 7.1: Current policy period is January 1, 2026 to January 1, 2027.
- Term Sheet § 6.1: Target Closing Date is January 29, 2027.
- Cover Letter § 5.2.8: Valaith "intends to keep it, or a successor policy with a retroactive date no later than January 1, 2015, in force continuously." If cancelled, Valaith "will buy an extended reporting period endorsement."
- Agreement § 13.1: Requires coverage "during the term of this Agreement and for at least one (1) year thereafter."

**Why it matters:** At the Target Closing Date (January 29, 2027), the current TEO policy will have expired 28 days earlier. If Valaith's renewal has not yet bound, or if there is any gap, claims-made coverage for acts occurring in the prior policy year could be lost. The Cover Letter states Valaith's "intention" to maintain continuous coverage, but this is not a contractual obligation under the Agreement. The Agreement only requires that Valaith "maintain" the coverage – it does not require a specific retroactive date or extended reporting period. Post-closing, the surviving entity (now owned by Pellmont) would be the beneficiary of this insurance for any pre-closing software defects or data incidents, and a coverage gap would leave it exposed.

**Recommended fix:**

1. As a condition to closing (or as part of the Valaith consent process), require delivery of a certificate of insurance confirming that the TEO policy has renewed effective January 1, 2027, with a retroactive date no later than January 1, 2015.
2. In the Definitive Agreement, add a closing deliverable requiring the Company to provide evidence of current insurance compliance under the Software License Agreement.
3. Consider whether the R&W Policy should specifically cover the risk of a Valaith insurance gap (though this is an unusual ask).

---

## Issue 7: Asymmetric Assignment Rights Favor Valaith

**Where:** Software License Agreement § 14.1; § 14.2.

**What it says:**

- § 14.1: "Licensor may assign this Agreement in its entirety, without Customer's consent, to an Affiliate or to a successor in connection with a merger, acquisition, corporate reorganization or sale of all or substantially all of its assets or business relating to the Software."
- § 14.2: Customer's Change of Control requires Licensor's consent (see Issue 1).

**Why it matters:** The assignment rights are entirely one-sided. If Valaith is acquired by a competitor of Pellmont (or by a company with adverse interests), Valaith can assign the Agreement – including access to Feiveirt's operational data, usage patterns, and (under the Order Form's Aggregated Data definition, see Issue 2) potentially its recipe data – to the acquirer without Feiveirt's consent. Post-closing, Pellmont would be bound by the Agreement with a new counterparty it did not choose.

**Recommended fix:**

1. In the amendment/consent negotiation, seek to make § 14.1 mutual: require Licensor to obtain Customer's consent (not to be unreasonably withheld) for assignments to a direct competitor of Customer or its parent.
2. At minimum, add a notification requirement: Licensor must give Customer 30 days' prior written notice of any assignment, and Customer may terminate the affected Order Form within that period if the assignee is a direct competitor.
3. In the Definitive Agreement, add a representation that, to the Company's knowledge, Valaith is not the subject of any pending or threatened change of control.

---

## Issue 8: Auto-Renewal and Fee Escalation Create Ongoing Commitment

**Where:** Software License Agreement § 12.2; § 11.6; Order Form § 2.3–2.4.

**What it says:**

- § 12.2: After the Initial License Term (3 years, so through March 16, 2029), the License Term "shall automatically renew for successive one-year periods unless either party gives the other written notice of non-renewal at least ninety (90) days before the end of the then-current License Term."
- § 11.6: Valaith may increase annual license and support fees for any renewal term by up to 5% with 90 days' notice.
- Order Form § 2.4: Fee increases are locked during the Initial License Term but apply at renewal.

**Why it matters:** Post-closing, Pellmont inherits an auto-renewing contract with a built-in 5% annual escalator. The first renewal decision point is March 16, 2029 (90-day notice deadline: December 16, 2028). If Pellmont's post-closing integration plan involves consolidating bakery operations onto a different platform, it needs to be aware of this commitment and the notice deadline. The 5% escalator compounds over time.

**Recommended fix:**

1. Calendar the 90-day non-renewal notice deadline (December 16, 2028 for the first renewal) as part of post-closing integration planning.
2. In the Valaith consent negotiation, consider whether to negotiate a mutual termination right at the end of the Initial License Term (i.e., convert the auto-renewal to a renewal-only-upon-mutual-agreement structure) or a break clause tied to a change of control of either party.
3. For the Definitive Agreement, ensure the material contracts representation and disclosure schedule accurately reflect the auto-renewal structure and the 5% escalator so the Buyer is not surprised.

---

## Issue 9: Feiveirt Remains Responsible for Food Safety and Allergen Compliance Despite Software Defects

**Where:** Software License Agreement § 8.8; Support Escalation Matrix § 5.2; Order Form § 4.3(c).

**What it says:**

- § 8.8: "CUSTOMER REMAINS RESPONSIBLE FOR ITS FOOD SAFETY, ALLERGEN CONTROL AND LABELING COMPLIANCE PROGRAMS."
- Escalation Matrix § 5.2: "Feiveirt remains responsible for its own food safety, allergen control and labeling compliance decisions, including any hold or release of product."
- Order Form § 4.3(c): Acceptance criteria for the Allergen-Scaling Module include that it "generates allergen label data that matches the allergen declarations in Customer's master recipes."

**Why it matters:** The software is designed to generate allergen label data and sequence production to prevent cross-contact. If the module produces incorrect allergen data (a Severity 1 event under the support matrix), Feiveirt is contractually disclaimed from holding Valaith responsible for any resulting food-safety incident, recall, or regulatory action. The warranty (§ 8.2) covers only that the software "perform[s] in all material respects in accordance with the Documentation" for 12 months post-acceptance, and the remedies are limited to fix/workaround/replace (§ 8.4). There is no express indemnity from Valaith for product recalls or food-safety liability caused by software defects. Combined with the deemed-acceptance issue (Issue 3), the warranty period for the Allergen-Scaling Module may have already started running from July 2, 2026 (deemed acceptance), meaning it expires around July 2, 2027 – before or shortly after the Target Closing Date.

**Recommended fix:**

1. Confirm the exact date the warranty period for the Allergen-Scaling Module began (actual delivery vs. deemed acceptance) and whether it has already expired or is near expiration at closing.
2. In the Definitive Agreement, ensure the food-safety representation (Term Sheet § 5.2(g)) and the disclosed-dispute item (§ 5.3(a)) are cross-referenced, and consider a special indemnity for any pre-closing allergen-related recall or regulatory action attributable to the Allergen-Scaling Module.
3. Post-closing, ensure the surviving entity has robust manual allergen-verification procedures that do not depend solely on the software, consistent with the disclaimer in § 8.8.

---

## Issue 10: Insurance Certificate Does Not Name the Post-Closing Entity

**Where:** Insurance Certificate Cover Letter § 6.1; § 6.3; Agreement § 13.2.

**What it says:**

- Cover Letter § 6.1: The certificate holder is "Feiveirt Artisan Bakeries, Inc., 480 Harbor Street, Wilmington, Delaware 19801."
- Cover Letter § 6.3: "If Feiveirt would like the certificate holder name or address changed, or would like certificates issued to a Customer Affiliate that becomes party to an Order Form under Section 2.1 of the Agreement, please contact the Broker."
- Agreement § 13.2: Valaith must furnish certificates "upon execution of this Agreement and annually thereafter upon Customer's request."

**Why it matters:** In a reverse triangular merger, Feiveirt survives as the same legal entity (now a subsidiary of Pellmont). The certificate holder name should not change. However, if the deal structure were to change (e.g., to a forward merger or asset purchase), or if Pellmont reorganizes the surviving entity post-closing, the certificates would need to be updated. More practically, the Buyer's risk management team will want to confirm that the insurance program continues post-closing and that the certificate holder reflects the correct entity. This is a minor housekeeping item but should be addressed in the closing checklist.

**Recommended fix:**

1. Add to the closing deliverables a request for updated insurance certificates (or confirmation that existing certificates remain valid) reflecting the post-closing corporate structure.
2. Confirm with Valaith that the § 13.2 notice-of-cancellation obligation continues post-closing and that the notice address will be updated to the surviving entity's new legal department.

---

## Issue 11: Support Services Are Tied to "Then-Current" Policy – Valaith Can Unilaterally Change Terms

**Where:** Software License Agreement § 8.6; § 1.21; Support Escalation Matrix § 1.4, § 1.5, § 4.6.

**What it says:**

- § 1.21: "Support Services" means the services "described in Section 8.6 and Licensor's then-current support services policy."
- § 8.6: Valaith provides support "in accordance with Licensor's then-current support services policy" and "shall not materially reduce the level of Support Services provided to Customer during any paid support term."
- Matrix § 1.4: The Matrix "does not amend the Agreement, the Order Form or the DPA."
- Matrix § 4.6: Resolution objectives (workaround and permanent fix timelines) are "internal working objectives" that "guide Valaith's internal staffing and escalation decisions" – they are not contractual SLAs.

**Why it matters:** The only contractual support commitments are the initial response targets and status update frequencies in Order Form § 6.3. Everything else – resolution timelines, escalation procedures, coverage hours, tooling – is governed by Valaith's "then-current" policy, which Valaith can update unilaterally (subject only to the "no material reduction" standard in § 8.6). The "material reduction" standard is vague and would require Feiveirt (or post-closing, Pellmont) to argue that a change is "material" to have any protection. For a production-critical system handling allergen scaling, the absence of contractual resolution SLAs is a significant operational risk.

**Recommended fix:**

1. In the amendment/consent negotiation, seek to attach the current Support Escalation Matrix (or a summary of its key commitments) as an exhibit to the Order Form, making it contractually binding rather than a "then-current policy" reference.
2. At minimum, negotiate a contractual resolution SLA for Severity 1 issues (e.g., "workaround within 4 hours, permanent fix within 5 business days") with a service-credit or termination remedy for chronic failure.
3. For the Definitive Agreement, ensure the IT/technology due diligence report flags the absence of binding resolution SLAs as a risk item.

---

## Issue 12: Term Sheet Negative Covenant May Impede Resolution of the Valaith Dispute Pre-Closing

**Where:** Term Sheet § 7.2(d), § 7.2(g).

**What it says:**

- § 7.2(d): Between signing and closing, the Company will not "enter into, materially amend or terminate any material contract" without Buyer's prior written consent.
- § 7.2(g): The Company will not "settle any litigation or dispute involving payments in excess of $100,000" without Buyer's prior written consent.

**Why it matters:** Resolving the Valaith dispute (paying the $120,000, amending the Order Form to fix the Aggregated Data definition, obtaining change-of-control consent) will require the Company to "materially amend" a material contract and/or "settle a dispute involving payments in excess of $100,000." Both actions require Buyer's consent under the negative covenants. This creates a circularity: the Buyer needs the Valaith consent to close (to avoid the change-of-control termination right), but the Company cannot obtain that consent without Buyer approval under the Term Sheet covenants. The covenants state that consent shall be "not unreasonably withheld, conditioned or delayed," which should resolve the circularity in practice, but it adds friction and timing risk to a deal with a 45-day signing target and a January 29, 2027 closing target.

**Recommended fix:**

1. In the Definitive Agreement, add a specific carve-out from § 7.2(d) and (g) for actions reasonably necessary to obtain third-party consents required for the Transaction, including the Valaith Software License Agreement consent.
2. Alternatively, agree in the Term Sheet (or a side letter) that Buyer will not unreasonably withhold consent to the specific actions needed to resolve the Valaith relationship pre-closing.
3. Build time into the signing-to-closing period for the Valaith consent process, recognizing that Valaith may use the consent as leverage to resolve the module dispute and the Aggregated Data definition on its own terms.

---

## Priority Ranking for Client Advice

| Priority | Issue | Action Required | Timing |
|----------|-------|----------------|--------|
| 1 | Change of Control consent (Issue 1) | Request consent from Valaith; correct Term Sheet § 5.2(c) | Immediately |
| 2 | Aggregated Data definition (Issue 2) | Amend Order Form § 7.3 as part of consent package | With consent request |
| 3 | Deemed acceptance / $120K (Issue 3) | Assess Feiveirt's position; consider paying or escrowing | Before Valaith consent negotiation |
| 4 | Negative covenant circularity (Issue 12) | Carve-out in Definitive Agreement | At signing |
| 5 | DPA cap (Issue 5) | Negotiate higher cap or carve-out for § 7.5 costs | With consent package |
| 6 | Insurance timing (Issue 6) | Confirm renewal at closing | Closing checklist |
| 7 | Split governing law (Issue 4) | Conform DPA to Delaware law | With consent package |
| 8 | Asymmetric assignment (Issue 7) | Mutualize or add competitor carve-out | With consent package |
| 9 | Support SLA gap (Issue 11) | Bind matrix or add contractual resolution SLA | With consent package |
| 10 | Food safety disclaimer (Issue 9) | Special indemnity; confirm warranty status | Definitive Agreement |
| 11 | Auto-renewal (Issue 8) | Calendar notice deadline; consider break clause | Post-closing integration |
| 12 | Certificate holder (Issue 10) | Update post-closing | Closing checklist |

---

## Open Questions for Client / Diligence

1. Did Feiveirt use the Allergen-Scaling Module in live production before July 2, 2026? (If yes, deemed acceptance is triggered by both prongs of § 4.3.)
2. Has Valaith collected any data from Feiveirt's systems that could qualify as "Aggregated Data" under the Order Form's broader definition? If so, what has it done with that data?
3. Is Valaith currently the subject of any change of control, or is it in discussions with any acquirer? (Relevant to Issue 7.)
4. What is the status of the January 1, 2027 insurance renewal? Has Valaith confirmed binding of the renewed TEO policy?
5. Has Feiveirt received any communication from Valaith regarding the late rejection notice or the withheld $120,000? (A demand letter would change the urgency of Issue 3.)