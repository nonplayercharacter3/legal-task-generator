# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Keipun Cold Chain Solutions, Inc. – Review of Supply Agreement with Vumath Thermal Packaging, LLC: Issues and Recommendations

---

## I. CRITICAL: CHANGE OF CONTROL CONSENT NOT OBTAINED; MASSIVE FINANCIAL EXPOSURE

**Where:** Supply Agreement §§ 15.1, 16.1, 16.2, 4.4; SOW No. 2 § 1.2; Amendment No. 1 (context)

**Issue.** SOW No. 2, § 1.2 (executed November 9, 2026) discloses that Keipun entered a Merger Agreement with Northfrost Logistics Group, Inc. on October 14, 2026, under which Keipun will become a wholly owned subsidiary of Northfrost, with closing expected February 2027. This is a "Change of Control" under § 1.1 (clause (c): "Customer becomes a subsidiary of another person").

Section 16.1 requires Keipun to obtain Supplier's **prior written consent** to any Change of Control, and specifies that consent is effective only if given "in a written instrument signed by an authorized officer of Supplier that **expressly refers to this Section 16.1**." No such instrument appears in the folder. Vumath's execution of SOW No. 2 with knowledge of the merger does not satisfy this requirement because the SOW does not refer to § 16.1.

If the merger closes without valid consent, § 16.2 permits Vumath to terminate within 180 days and requires Keipun to pay the **Shortfall Payment**. The Shortfall Payment (§ 4.4) is defined as (a) the current-year deficiency **plus** (b) the full Minimum Annual Purchase Commitment ($3,800,000) for **each full Contract Year remaining in the then-current Term**. If closing occurs in February 2027 (Contract Year 2: March 2026–February 2027), and Vumath terminates, Keipun could owe the Contract Year 2 deficiency plus $3,800,000 for Contract Year 3 (March 2027–February 2028)—a potential exposure exceeding **$7.6 million**.

Section 16.1 also requires Keipun to notify Supplier "promptly after Customer enters into a definitive agreement." The Merger Agreement was signed October 14, 2026; the SOW was not executed until November 9, 2026. There is no evidence of a separate, timely § 16.1 notice.

**Why it matters.** This is the single largest financial and operational risk in the file. If Vumath terminates post-closing, Keipun loses its exclusive supply arrangement mid-implementation of the SOW No. 2 monitoring standardization (Wave 2 go-live is February 12, 2027; hypercare close-out is March 19, 2027), owes a potentially seven-figure Shortfall Payment, and must transition to a new supplier on short notice.

**Recommended fix.**
1. Immediately deliver formal written notice of the proposed Change of Control to Vumath under § 16.1, referencing the Merger Agreement and requesting consent in the form required by that section.
2. Negotiate consent as a condition to (or in connection with) the SOW No. 2 implementation. Given that Vumath's President signed the SOW with full knowledge of the merger, there is a commercial basis to argue that consent was implied or that Vumath would be estopped from withholding it—but the contract language is explicit and should not be tested in litigation.
3. If consent is withheld, evaluate whether to (a) seek a waiver or amendment before closing, (b) structure the merger to avoid the § 1.1 definition (difficult given clause (c)), or (c) budget for the Shortfall Payment exposure.
4. Confirm whether the Merger Agreement contains any provision addressing the supply agreement or requiring Keipun to obtain third-party consents.

**Cannot resolve from documents alone.** We do not have the Merger Agreement, any communication between the parties regarding § 16.1 consent, or evidence of when (or whether) Keipun gave the "prompt" notice required by § 16.1.

---

## II. EXCLUSIVITY SCOPE DRAMATICALLY EXPANDED FROM TERM SHEET

**Where:** Term Sheet §§ 3.1–3.3; Supply Agreement §§ 1.1 ("Covered Products," "Territory"), 3.1; Draft v3 §§ 1.1 ("Exclusivity Territory"), 3.1–3.2

**Issue.** The Term Sheet negotiated a narrow exclusivity:
- **Product scope:** Passive Shippers only (§ 3.1).
- **Geographic scope:** Mid-Atlantic Region—Delaware, Maryland, New Jersey, Pennsylvania, Virginia, D.C. (§ 3.2).
- **Non-exclusive products:** Refrigerant Packs and Monitoring Devices were expressly non-exclusive; Keipun "will remain free to buy refrigerant packs, temperature data loggers and other monitoring products from other sources" (§ 3.3).

The final Agreement replaces this with:
- **Product scope:** "Covered Products" = "all insulated containers and passive shippers, refrigerant packs, temperature data loggers **and other temperature-controlled packaging or monitoring products, whether or not listed in Exhibit A**" (§ 1.1).
- **Geographic scope:** "Territory" = "the United States, Canada and Mexico" (§ 1.1).
- **Exclusivity:** "Customer shall purchase **all** of its requirements for Covered Products in the Territory exclusively from Supplier" (§ 3.1).

Draft v3 (February 21, 2025) still tracked the Term Sheet: it defined "Exclusivity Territory" as the Mid-Atlantic, limited exclusivity to Passive Shippers (§ 3.1), and expressly stated that Refrigerant Packs and Monitoring Devices were non-exclusive (§ 3.2). The final executed agreement departed from both the Term Sheet and the last draft.

**Why it matters.** Keipun is locked into Vumath for **all** temperature-controlled packaging and monitoring products across North America, not just passive shippers in six states. This prevents Keipun from sourcing refrigerant packs or data loggers from competitors (potentially at lower cost or with better features), and it extends to products not yet in Exhibit A. Combined with the $3.8M annual commitment and the Shortfall Payment, this is a significant commercial constraint.

**Recommended fix.**
1. In the next amendment or at renewal, negotiate to restore the exclusivity scope to Passive Shippers only (or at minimum, limit it to Products listed in Exhibit A) and to the Mid-Atlantic Territory.
2. In the interim, ensure that any new product Keipun wishes to source from a third party is either (a) not a "Covered Product" under the definition, or (b) added to Exhibit A so it is a "Product" (though this does not cure the exclusivity issue, since § 3.1 covers all "Covered Products").
3. Document the negotiation history (Term Sheet → Draft v3 → Final) to support a potential argument of mutual mistake or non-conformity to agreed terms if the issue becomes disputed.

---

## III. "TEMPERATURE EXCURSION" DEFINITION NARROWED—SIGNIFICANTLY REDUCES REIMBURSEMENT RIGHTS

**Where:** Draft v3 § 1.1; Quality Agreement § 2.7; Supply Agreement §§ 1.4, 10.2

**Issue.** Draft v3 defined "Temperature Excursion" as "**any reading** recorded by a properly activated Monitoring Device placed in a Shipment showing an internal payload temperature outside the Specified Range." This is a single-reading trigger.

The final Supply Agreement does not define "Temperature Excursion" in § 1.1. Under § 1.4, undefined capitalized terms take their meaning from the Quality Agreement. Quality Agreement § 2.7 defines it as "a period of **more than 120 consecutive minutes** during which the internal payload temperature of a Shipment, as recorded by a Monitoring Device, is outside the Specified Range."

Section 10.2 (reimbursement of Excursion Losses) is triggered only by a "Temperature Excursion." Therefore, a 119-minute excursion that renders a pharmaceutical shipment unusable does **not** give rise to a reimbursement claim.

**Why it matters.** In cold-chain distribution, even a brief excursion can compromise product integrity (particularly for biologics). The 120-minute threshold creates a gap: Keipun bears the loss for any excursion of 120 minutes or less, regardless of actual product damage. This is a material reduction from what was drafted.

**Recommended fix.**
1. Negotiate an amendment to either (a) define "Temperature Excursion" in the Supply Agreement with a lower threshold (e.g., 30 or 60 consecutive minutes), or (b) add a separate provision in § 10.2 that covers Excursion Losses caused by any period outside the Specified Range exceeding a shorter duration (e.g., 15 minutes), even if it does not meet the Quality Agreement's "Temperature Excursion" definition.
2. In the Quality Agreement, consider whether the 120-minute definition should be limited to the deviation/investigation context (§ 7) rather than the reimbursement context (§ 10.2 of the Supply Agreement).
3. Until amended, ensure Monitoring Device alarm profiles (Order Form No. 3 § 7.2; SOW No. 2 § 5.3(b)) are set to alert at the first reading outside the Specified Range (which they are: high alert >8°C, low alert <2°C), so Keipun's operations team can intervene before the 120-minute threshold is reached.

---

## IV. WARRANTY REMEDY MADE SOLE AND EXCLUSIVE

**Where:** Draft v3 § 9.3; Supply Agreement § 9.3

**Issue.** Draft v3 § 9.3 provided: "For breach of Section 9.1 or Section 9.2, Supplier shall replace the nonconforming Product at its expense, including freight. **This remedy is in addition to Customer's rights under Section 10.**"

Final Agreement § 9.3 provides: "Customer's **sole and exclusive remedy**, and Supplier's **sole obligation**, for any breach of the warranties in Section 9.1 or Section 9.2 shall be the replacement, at Supplier's expense, of the nonconforming Product, including all freight and handling costs of replacement and return."

The "in addition to Section 10" language was deleted, and "sole and exclusive" was added.

**Why it matters.** If a Passive Shipper has a latent defect (e.g., a vacuum panel with micro-leakage) that causes product damage but the resulting temperature deviation does not exceed 120 consecutive minutes (see Issue III), Keipun's only remedy is replacement of the shipper—not compensation for the damaged product. The § 10.2 reimbursement right is unavailable because no "Temperature Excursion" (as defined) occurred. The exclusive remedy clause forecloses any claim for consequential product loss based on the warranty breach itself.

Section 13.3(d) preserves § 10.2 amounts as Excluded Claims (outside the cap), but only if the § 10.2 conditions are met. The warranty claim for a sub-120-minute event has no independent damages remedy.

**Recommended fix.**
1. Negotiate to restore the Draft v3 language: make the replacement remedy "in addition to" (not "sole and exclusive of") Customer's rights under § 10 and any other rights under the Agreement.
2. Alternatively, add a carve-out: "Notwithstanding the foregoing, if a breach of Section 9.1 or 9.2 causes Excursion Losses that do not arise from a Temperature Excursion as defined in the Quality Agreement, Customer may recover such Excursion Losses under Section 10.2."
3. Until amended, mitigate by ensuring pack-out procedures are strictly followed (to avoid the § 10.2(b) exclusion for Customer's failure to follow Documentation) and by maintaining adequate product-level insurance.

---

## V. SECTION 10.2 CONDITION: DELIVERY WITHIN RATED HOLD TIME

**Where:** Supply Agreement § 10.2

**Issue.** Section 10.2 requires, as a condition to reimbursement, that the Shipment "was delivered to its destination **within the Rated Hold Time** of the applicable configuration." If a carrier delays a shipment beyond the Rated Hold Time—even if the Product performed exactly as qualified and the ambient conditions were within the tested profile—Keipun loses its § 10.2 reimbursement right.

The exclusions in § 10.2(a)–(c) address carrier-caused excursions (ambient conditions "materially more severe" than qualified), Customer's failure to follow Documentation, and post-delivery damage. But a carrier delay that exceeds the Rated Hold Time while ambient conditions remain within the qualified profile is not expressly excluded from the condition precedent.

**Why it matters.** In multi-stop distribution, carrier delays at hubs or due to weather are common. If a shipment's transit time exceeds the Rated Hold Time (which we cannot verify because the Documentation is not in the folder), Keipun has no reimbursement right even if the Product performed as warranted.

**Recommended fix.**
1. Negotiate to delete or modify the "delivered to its destination within the Rated Hold Time" condition. Replace with: "provided that the Products performed in accordance with the Documentation throughout the Shipment." This shifts the focus to Product performance rather than transit duration.
2. Alternatively, add: "For purposes of this condition, transit delays caused by the carrier that are not attributable to a defect in the Products shall not defeat Customer's right to reimbursement under this Section 10.2."
3. In the interim, ensure that lane planning (Order Form No. 3 § 8.2; SOW No. 2 § 5.1) accounts for realistic transit times including hub dwell, and that the Rated Hold Time in the Documentation has sufficient margin over expected transit.

**Cannot resolve from documents alone.** We do not have the Documentation, so we cannot determine the Rated Hold Time for any configuration or assess whether current lanes are at risk of exceeding it.

---

## VI. DATA PROCESSING ADDENDUM GOVERNS UNDER NEW YORK LAW—CONFLICT WITH DELAWARE

**Where:** Supply Agreement § 19.1; DPA §§ 11.1–11.2; Supply Agreement § 18.3

**Issue.** The Supply Agreement is governed by Delaware law with exclusive jurisdiction in New Castle County, Delaware (§ 19.1–19.2). The DPA is governed by New York law with exclusive jurisdiction in New York County, New York (DPA §§ 11.1–11.2).

Section 18.3 (Order of Precedence) provides that the Supply Agreement prevails over all other Agreement Documents "except that with respect to the processing of Customer Data, the Data Processing Addendum shall prevail." So for data processing disputes, New York law and New York courts govern. For all other disputes, Delaware law and Delaware courts govern.

**Why it matters.** This creates a split-law, split-forum regime. A single incident (e.g., a Platform outage that causes both a service credit dispute and a data integrity issue) could implicate both regimes. The parties could end up litigating related claims in different courts under different substantive laws. This increases cost, creates procedural complexity, and introduces uncertainty about which law applies to mixed claims.

**Recommended fix.**
1. Negotiate an amendment to the DPA to conform its governing law and forum to Delaware (matching the Supply Agreement), or at minimum add a provision that permits consolidated litigation in Delaware when claims arise from the same transaction or occurrence.
2. If Vumath resists (New York law may have been Vumath's position), consider whether the practical risk is acceptable given that most disputes will be commercial (governed by Delaware law) and the DPA provisions are largely operational.

---

## VII. PRICE ADJUSTMENT: AUTO-APPLICATION IF KEIPUN MISSES REJECTION WINDOW

**Where:** Supply Agreement § 5.4

**Issue.** Section 5.4 provides that if Customer does not deliver a written rejection within 30 days after receipt of a Price Adjustment Notice, "the adjusted prices stated in the Price Adjustment Notice shall **apply automatically** to all Purchase Orders issued on or after its stated effective date, and Exhibit B shall be **deemed amended** accordingly."

Keipun's rejection letter (November 20, 2026) timely rejected Vumath's September 30, 2026 notice (received October 2, 2026; 30-day deadline was approximately October 31, 2026). The rejection was effective. However, the structural risk remains for future Contract Years.

**Why it matters.** A 30-day window to evaluate a complex, multi-product price increase (including Tranche pricing under Order Form No. 3 and Refurbished Shipper pricing under § 7.6(f)) is short. If Keipun's legal team misses the deadline (e.g., due to a holiday, staffing issue, or misdirected notice), prices increase automatically and Exhibit B is deemed amended. The only recourse would be to argue the notice was defective or that the adjustment was unreasonable—but the contract language is clear.

**Recommended fix.**
1. Implement an internal protocol: upon receipt of any Price Adjustment Notice, immediately calendar the 30-day rejection deadline and assign ownership to the General Counsel's office.
2. Negotiate an amendment to extend the rejection period to 45 or 60 days, or to require that a Price Adjustment Notice include specific cost data (as Keipun requested in its rejection letter, § 5.2) as a condition to the notice's validity.
3. Consider adding: "A Price Adjustment Notice that does not identify the specific cost components supporting the proposed adjustment is ineffective, and the rejection period does not begin to run."

---

## VIII. MOST FAVORED PRICING: NO SPECIFIC REMEDY OR AUDIT RIGHT

**Where:** Supply Agreement § 3.4; Term Sheet § 7.3

**Issue.** Section 3.4 provides that Supplier "represents" that Exhibit B prices are no less favorable than those charged to other customers, and that if Supplier offers more favorable pricing, it "shall promptly offer the same pricing to Customer." However:
- It is structured as a representation, not a continuing covenant with a specific remedy.
- It is not an Excluded Claim under § 13.3, so any damages for breach are subject to the § 13.2 cap.
- There is no audit right, information right, or verification mechanism tied to this section.
- The "comparable volumes" qualifier is undefined and could be disputed.

Keipun's rejection letter (§ 3.4) requests written confirmation from Vumath regarding whether comparable increases were offered to other customers—a reasonable step, but Vumath is under no contractual obligation to provide it.

**Why it matters.** If Vumath is charging a competitor $10 less per shipper, Keipun has no practical way to discover this or enforce the provision without a litigation hold or subpoena. The remedy (price adjustment for the "remainder of the Term") is also unclear in amount.

**Recommended fix.**
1. Negotiate an amendment adding: (a) an annual certification by Supplier's CFO that the § 3.4 representation remains true; (b) a right for Customer to request, once per Contract Year, a summary comparison of pricing offered to other customers in the Territory for Products in comparable volume bands; and (c) a specific remedy (e.g., refund of the price differential plus interest) for breach.
2. In the interim, use the quarterly business reviews (§ 4.6) to raise pricing competitiveness and request informal confirmation.

---

## IX. TECHNOLOGY E&O / CYBER INSURANCE: KEIPUN NOT AN ADDITIONAL INSURED

**Where:** Supply Agreement § 12.5; Certificate of Insurance §§ 5.2, 9, 12.3, Schedule 2

**Issue.** Section 12.5 requires Supplier to name Customer as an additional insured on the CGL (§ 12.5(a)), Umbrella (§ 12.5(b)), and Auto (§ 12.5(d)) policies. It does **not** require additional insured status on the Technology E&O / Cyber policy (§ 12.5(c)). The certificate confirms: the Tech E&O/Cyber policy (Insurer E, Ostrander) shows "Addl Insd: N."

The Tech E&O/Cyber policy is also **claims-made** (Certificate § 9.1) with a $50,000 retention per claim and defense costs eroding the limits (Schedule 1, § S1.5).

**Why it matters.** If a Platform data breach or firmware failure causes a claim against Keipun (e.g., from Keipun's pharmaceutical customers or a regulator), Keipun cannot look directly to Vumath's $3M Tech E&O policy. It must rely on:
- The indemnity in § 12.1(b) (IP infringement) or § 12.1(c) (breach of § 11.4 or § 11.6);
- Vumath's ability to pay (i.e., the policy responding to Vumath, with Vumath then indemnifying Keipun);
- The § 13.3 Excluded Claims provisions (breach of § 11.4 or § 11.6 is uncapped).

The claims-made structure adds risk: if the policy is not renewed or is cancelled, claims first made after the policy period (and after any extended reporting period) are not covered, even if the wrongful act occurred during the policy period.

**Recommended fix.**
1. Negotiate an amendment to § 12.5 requiring Keipun to be named as an additional insured (or at minimum, a "loss payee" or "direct beneficiary") under the Tech E&O/Cyber policy.
2. Require Vumath to maintain the policy on a claims-made basis with a retroactive date no later than the Agreement Effective Date (currently 01/01/2019—acceptable) and to provide 30 days' prior notice of any non-renewal or material change.
3. Consider requiring Vumath to purchase an extended reporting period (tail coverage) of at least 24 months upon termination or non-renewal of the policy.

---

## X. ORDER FORM NO. 3: PROGRAM PERIOD ENDS AT INITIAL TERM EXPIRATION—NO AUTO-EXTENSION

**Where:** Order Form No. 3 § 2.3; Supply Agreement § 2.2

**Issue.** The "Program Period" ends on "the earlier of (a) the expiration of the Initial Term and (b) the expiration or earlier termination of the Agreement." The Initial Term expires March 3, 2028. If the Agreement renews automatically under § 2.2 (which it will unless either party gives 90 days' non-renewal notice), the Order Form No. 3 Tranche pricing **does not extend** into the Renewal Term. After March 3, 2028, Program Products revert to Exhibit B pricing (Order Form No. 3 § 10.3(b)).

**Why it matters.** The Tranche discounts (up to ~9% for Passive Shippers, ~5% for Refrigerant Packs, ~9% for Monitoring Devices) are a significant cost saving for the Biologics Lane Expansion Program. If Keipun is not aware of this deadline and does not negotiate a new Order Form or extension before March 3, 2028, it will lose the Tranche pricing automatically.

**Recommended fix.**
1. Calendar the 90-day non-renewal notice deadline (approximately December 3, 2027) and the Program Period end date (March 3, 2028).
2. Begin negotiations for a successor Order Form (or an amendment to Order Form No. 3 extending the Program Period into any Renewal Term) no later than Q3 2027.
3. Consider negotiating an amendment now that ties the Program Period to the full "Term" (Initial + Renewal) rather than just the Initial Term.

---

## XI. LIABILITY CAP: "PAID AND PAYABLE" IS AMBIGUOUS

**Where:** Supply Agreement § 13.2

**Issue.** The cap is "the greater of (a) the amounts **paid and payable** by Customer under this Agreement during the twelve (12) months preceding the event giving rise to the claim and (b) $3,800,000."

"Payable" is not defined. Does it include:
- Disputed invoices that Keipun has withheld under § 5.5?
- The Shortfall Payment (which is "payable" only upon a deficiency)?
- Amounts that would have been paid but for a Force Majeure Event?

**Why it matters.** If Keipun's actual annual spend is below $3.8M (e.g., $3.2M in a soft year), the $3.8M floor in clause (b) protects the cap from being too low. But if spend exceeds $3.8M, clause (a) controls, and the ambiguity of "payable" could lead to a dispute about whether the cap is, say, $4.2M or $4.5M depending on how disputed amounts are treated.

**Recommended fix.**
1. Negotiate a clarifying amendment: "For purposes of Section 13.2(a), 'paid and payable' means amounts actually paid by Customer plus undisputed amounts invoiced and due, excluding amounts withheld under Section 5.5 and any Shortfall Payment."
2. This is a lower-priority item given the $3.8M floor, but it avoids a threshold dispute in a large claim.

---

## XII. EXCURSION CLAIMS: NO DISPUTE RESOLUTION TIMELINE IF VUMATH DISPUTES

**Where:** Supply Agreement § 10.3

**Issue.** Section 10.3 requires Supplier to pay a claim within 30 days of receipt "unless Supplier disputes the claim in good faith by written notice stating its reasons in reasonable detail within that period." If Supplier disputes, there is **no stated deadline** for resolving the dispute. Section 10.4 provides that the parties shall investigate per the Quality Agreement procedures, and that "Completion of the investigation is not a condition to Supplier's payment obligation"—but this cuts both ways: it means Vumath can't delay payment pending investigation, but it also doesn't create a deadline for Vumath to either pay or formally escalate a disputed claim.

The general dispute resolution mechanism (§ 19.3) requires executive meeting within 15 Business Days of notice, then 30 days to resolve before litigation. But nothing in § 10.3 requires Vumath to invoke § 19.3 on a disputed excursion claim.

**Why it matters.** If Vumath disputes a significant excursion claim (e.g., a $500K biologic shipment loss), the claim could sit in limbo for months with no contractual deadline forcing resolution. Keipun's pharma customers may have their own timelines for resolution.

**Recommended fix.**
1. Negotiate an amendment adding: "If Supplier disputes a claim under this Section 10.3, the Parties shall refer the dispute to the procedure in Section 19.3 within fifteen (15) Business Days after Supplier's dispute notice. If the dispute is not resolved within sixty (60) days after such referral, Customer may commence proceedings in accordance with Section 19.2."
2. Alternatively, add: "Supplier shall pay the undisputed portion of any claim within the period stated above, and the disputed portion shall be resolved in accordance with Section 19.3."

---

## XIII. SOW NO. 2: SCHEDULE CONFLICT WITH MERGER CLOSING AND HOLIDAY PERIOD

**Where:** SOW No. 2 §§ 7.1, 7.3, 1.2; Supply Agreement § 16

**Issue.** The SOW schedule has Wave 2 go-live (M10) on February 12, 2027, and Hypercare close-out (M11) on March 19, 2027. The merger is expected to close in February 2027. The holiday period (§ 7.3) blocks on-site activity from December 23, 2026 to January 3, 2027.

If the merger closes and Vumath has not given § 16.1 consent, Vumath has 180 days from receiving notice to terminate. If Vumath terminates in, say, April 2027, the SOW terminates automatically (§ 12.3), but the Integration Interface maintenance obligation continues for the Term (§ 12.1, § 5.4(e)). However, if the Agreement itself terminates, the SOW terminates and § 17.4/17.5 transition provisions apply.

**Why it matters.** Keipun is investing in a network-wide monitoring standardization that is designed to be complete by March 19, 2027. If Vumath terminates the Agreement post-merger, Keipun could be left with a partially implemented system, no contractual right to complete the SOW, and a Shortfall Payment obligation.

**Recommended fix.**
1. Resolve the § 16.1 consent issue (see Issue I) **before** the merger closes.
2. If consent cannot be obtained, consider whether to delay the merger closing until after SOW completion (March 19, 2027), or to negotiate a standstill agreement with Vumath providing that it will not exercise its § 16.2 termination right before a specified date.
3. Ensure the SOW's termination provisions (§ 12.3) are supplemented by a transition assistance commitment specific to the Integration Interface and Platform configuration.

---

## XIV. QUALITY AGREEMENT: CUSTOMER'S 5-BUSINESS-DAY EXCURSION REPORTING OBLIGATION

**Where:** Quality Agreement § 7.2; Supply Agreement § 10.3

**Issue.** Quality Agreement § 7.2 requires Customer to report each Temperature Excursion to Supplier's Quality Contact "within five (5) Business Days after Customer identifies it." Supply Agreement § 10.3 requires Customer to notify Supplier of a claim "within thirty (30) days after Customer becomes aware of the relevant event."

These are separate obligations with different triggers ("identifies" vs. "becomes aware") and different deadlines (5 Business Days vs. 30 days). Missing the Quality Agreement deadline is not expressly stated to forfeit the § 10.3 claim right, but Vumath could argue that failure to report within 5 Business Days constitutes a breach of the Quality Agreement that contributed to the loss (e.g., by delaying investigation) and invoke the § 10.2(b) exclusion (Customer's failure to follow the Documentation—though the Quality Agreement is not "Documentation" as defined).

**Why it matters.** In practice, Keipun may identify a Temperature Excursion only after reviewing Platform data, which could take days. If the excursion occurred during a weekend or holiday, the 5-Business-Day clock could be very tight.

**Recommended fix.**
1. Negotiate an amendment to Quality Agreement § 7.2 extending the deadline to 10 Business Days, or clarifying that "identifies" means "concludes after reasonable review that a Temperature Excursion occurred."
2. Implement an internal SOP that triggers the Quality Agreement report immediately upon the first alarm notification (which occurs in real-time under the alarm profiles in Order Form No. 3 § 7.2 and SOW No. 2 § 5.3(b)), rather than waiting for full data review.

---

## XV. INSURANCE: WORKERS' COMPENSATION STATE COVERAGE

**Where:** Certificate of Insurance § 10.1

**Issue.** The Workers' Compensation policy covers Pennsylvania (Part One) and "All states except monopolistic states (North Dakota, Ohio, Washington and Wyoming) and states designated in Item 3.A" (Part Three). Keipun's facilities and Deployment Sites are in Delaware, New Jersey, Maryland, Pennsylvania, and Virginia. None of these are monopolistic states, so Part Three should cover them for non-resident employees. However, the reference to "states designated in Item 3.A" is to the underlying policy, which is not in the folder.

**Why it matters.** Low risk. If Vumath sends personnel to Keipun's sites in New Jersey, Maryland, Delaware or Virginia for training, surveys or support (as contemplated by SOW No. 2 and Order Form No. 3), they should be covered under Part Three. But if Item 3.A excludes any of those states, there could be a gap.

**Recommended fix.** Request a copy of the Workers' Compensation policy declarations page (permitted under Certificate Schedule 3, § S3.3) to confirm Item 3.A does not exclude any state where Vumath personnel will work.

---

## XVI. SECTION 17.5: TRANSITION ASSISTANCE EXCLUSION IS NARROWER THAN IT APPEARS

**Where:** Supply Agreement § 17.5

**Issue.** Section 17.5 provides transition assistance "after expiration or termination of this Agreement **other than termination by Supplier under Section 17.1 or Section 17.2**." This means transition assistance IS available after:
- Expiration (non-renewal);
- Termination by Customer under § 17.1 (Supplier's material breach);
- Termination by Customer under § 17.2 (Supplier's insolvency);
- Termination by Customer under § 17.3 (quality failure);
- Termination by Supplier under § 16.2 (Change of Control without consent).

Transition assistance is NOT available after:
- Termination by Supplier under § 17.1 (Customer's material breach);
- Termination by Supplier under § 17.2 (Customer's insolvency).

**Why it matters.** If Vumath terminates under § 16.2 (the Change of Control scenario in Issue I), Keipun IS entitled to 6 months of transition assistance under § 17.5. This is important: even in the worst-case CoC scenario, Keipun gets 6 months of continued supply at current prices and cooperation to transition. However, Keipun still owes the Shortfall Payment.

**Recommended fix.** No change needed—this is favorable. But ensure the transition assistance request is made in writing promptly after any termination to preserve the right.

---

## XVII. DPA: CELLULAR TRANSMISSION DATA LOCATION ACKNOWLEDGMENT

**Where:** DPA § 7.3; Annex 3 (Tessaline Connectivity Corp.)

**Issue.** DPA § 7.3 acknowledges that VTP-ML-400C devices "transmit data over third-party cellular networks, which may involve transit through network infrastructure located in the jurisdictions in which a Shipment travels." Supplier's obligation is to "encrypt all such transmissions in accordance with Annex 2."

Annex 2, item 2 provides for TLS 1.2+ encryption in transit. However, the data physically transits through cell towers and network infrastructure in whatever jurisdictions the shipment travels through. If a shipment crosses into Mexico (within the Territory), the data may transit Mexican network infrastructure. DPA § 7.2 prohibits transfer outside the US and Canada "without Customer's prior written consent," but § 7.3's acknowledgment arguably carves out cellular transit.

**Why it matters.** If Keipun ships to Mexico (permitted under the Territory definition), the cellular data transit through Mexican infrastructure could be characterized as a "transfer" under § 7.2, potentially requiring consent. The § 7.3 acknowledgment may be Vumath's position that this is not a "transfer" requiring consent, but it is not expressly stated.

**Recommended fix.**
1. Clarify in an amendment to the DPA that § 7.3 cellular transit does not constitute a "transfer" under § 7.2 and does not require Customer consent, provided the encryption in Annex 2 is maintained.
2. If Keipun does not currently ship to Mexico, this is a lower-priority item.

---

## XVIII. AMENDMENT NO. 1, SECTION 3.5: INTRODUCTORY ALLOCATION INTERACTION WITH MINIMUM COMMITMENT

**Where:** Amendment No. 1 § 3.5; Supply Agreement § 4.3, 4.5

**Issue.** During the 90-day introductory allocation period for VTP-PS-72, Supplier could limit acceptance to 1,500 units/month. Declined quantities were not counted toward the Minimum Annual Purchase Commitment, and the commitment was reduced by the invoiced value of the declined quantity, with § 4.5 applying "as if it resulted from Supplier's failure to deliver conforming Products."

Order Form No. 3 § 6.6 confirms this period has ended. However, the language "Section 4.5 shall apply to that reduction as if it resulted from Supplier's failure to deliver conforming Products" is unusual. Section 4.5 provides for proportional reduction of the commitment for force majeure, Supplier's failure to deliver conforming Products, or Supplier's suspension of deliveries. Treating an allocation cap as equivalent to a "failure to deliver conforming Products" is a stretch that could have implications for the § 17.3(b) termination right (three or more accepted/finalized § 10.2 claims in 12 months)—though that right is triggered by excursion claims, not allocation issues.

**Why it matters.** This is a historical issue (the allocation period has ended). It is noted for completeness and because the drafting approach could be relevant if similar allocation provisions appear in future Order Forms.

**Recommended fix.** None needed at this time. If future allocation provisions are negotiated, ensure they are expressly stated to be a mutual business arrangement and not a "failure to deliver conforming Products."

---

## XIX. ITEMS THAT CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE

| # | Item | Why It Cannot Be Resolved |
|---|---|---|
| 1 | **Rated Hold Times** for each Passive Shipper configuration | The Documentation (specifications, pack-out instructions, thermal qualification reports) is not in the folder. These values are critical to § 9.1, § 10.2, and lane planning. |
| 2 | **Vumath's Price Adjustment Notice** (September 30, 2026) | Only Keipun's rejection letter describing it is in the folder. We cannot verify the exact terms, delivery method, or whether it complied with § 5.4's requirements. |
| 3 | **§ 16.1 notice and consent status** | No evidence in the folder that Keipun gave the "prompt" notice required by § 16.1 after signing the Merger Agreement (October 14, 2026), or that Vumath has responded. |
| 4 | **The Merger Agreement** | Not in the folder. We cannot assess its conditions, timing certainty, or any provisions addressing the supply agreement. |
| 5 | **Actual delivery performance, excursion history, and claim status** | No Purchase Orders, invoices, delivery records, or excursion reports are in the folder. We cannot assess whether Vumath is meeting its obligations in practice. |
| 6 | **Platform availability history** | No monthly availability reports (required by Amendment No. 1 § 7.1) are in the folder. We cannot verify whether service credits have been properly calculated. |
| 7 | **Safety Stock levels** | No weekly Safety Stock reports (required by § 7.7(d)) are in the folder. We cannot verify compliance. |
| 8 | **Vumath's ISO 9001 certification status** | The Agreement requires maintenance throughout the Term (§ 9.5), but no certificate or audit report is in the folder. |
| 9 | **SOC 2 Type II report or ISO 27001 certification** for the Platform | Required by DPA § 5.3, but not in the folder. |
| 10 | **Documentation for VTP-PS-72 and VTP-RP-05L** | Amendment No. 1 § 2.4 required delivery within 10 Business Days after September 15, 2025 (i.e., by approximately September 29, 2025). No evidence of delivery is in the folder. If not delivered, Vumath was prohibited from shipping those part numbers against a Purchase Order. |
| 11 | **Workers' Compensation policy Item 3.A** | Referenced in the certificate but not provided. Cannot confirm which states (if any) are excluded from Part Three coverage. |
| 12 | **Actual pack-out configurations in use** | The Documentation defines qualified configurations, but we don't have it. We cannot verify that Keipun's actual pack-outs conform. |

---

## XX. SUMMARY OF RECOMMENDED ACTIONS (PRIORITIZED)

| Priority | Action | Deadline / Timing |
|---|---|---|
| **1** | Deliver formal § 16.1 notice of Change of Control and request consent from Vumath | Immediately; before merger closing (expected February 2027) |
| **2** | Negotiate § 16.1 consent or a standstill agreement with Vumath | Before merger closing |
| **3** | Assess Shortfall Payment exposure if consent is withheld; model financial impact | Within 2 weeks |
| **4** | Negotiate amendment to "Temperature Excursion" definition (lower the 120-minute threshold or add a sub-threshold reimbursement provision) | Next amendment cycle; ideally before Contract Year 3 |
| **5** | Negotiate amendment to § 9.3 (remove "sole and exclusive" or add carve-out for sub-threshold product losses) | Same as above |
| **6** | Negotiate amendment to § 10.2 (remove or modify the "delivered within Rated Hold Time" condition) | Same as above |
| **7** | Negotiate amendment to § 3.1 (restore exclusivity to Passive Shippers / Mid-Atlantic, or at minimum limit to Products in Exhibit A) | Next amendment cycle or renewal negotiation |
| **8** | Calendar Order Form No. 3 Program Period end (March 3, 2028) and begin successor negotiations | Q3 2027 |
| **9** | Request copies of: Documentation (all configurations), Vumath's Price Adjustment Notice, ISO 9001 certificate, SOC 2 report, Workers' Comp declarations page | Immediately |
| **10** | Implement internal protocol for Price Adjustment Notice rejection deadlines | Immediately |
| **11** | Negotiate DPA governing law alignment (New York → Delaware) | Next DPA amendment |
| **12** | Negotiate additional insured status under Tech E&O/Cyber policy | Next insurance certificate renewal (March 2027) |

---

*This memorandum is based solely on the ten documents in the matter folder. It does not constitute legal advice to Keipun and should be reviewed in light of facts not contained in the folder (particularly items in Section XIX).*