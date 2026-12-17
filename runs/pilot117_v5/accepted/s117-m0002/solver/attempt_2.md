# MEMORANDUM

**TO:** [Partner]
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Zibouth Agronautics Holdings, Inc. / Brurein Capital Partners, LLC – Acquisition of Skyfurrow Robotics, Inc.: Document Review Issues

---

## I. CRITICAL ISSUES REQUIRING PARTNER ATTENTION BEFORE RE-ENGAGING BRUREIN

### Issue 1: Bill of Sale Conveys Object Code Only; Source Code and AgriSight Models Were Not Contributed

**Where it appears:**

- **Letter of Intent § 3.2(a)–(b):** Contemplates contribution of (a) flight-control software "in both source and object code, including all versions, releases, updates, patches, firmware builds, development branches, build scripts, compilers and toolchain configurations, libraries, application programming interfaces, technical documentation, design documents and comments" and (b) "the AgriSight crop-imaging models, including all trained and untrained machine-learning models, model weights and parameters, training and validation data sets, data labels and annotations, feature-engineering and image-processing pipelines, calibration files for multispectral and thermal sensors, and related documentation."
- **Letter of Intent § 3.3:** "Buyer considers ownership by the Company of the source code and the AgriSight models, and not merely a license or object-code copy, to be fundamental to its valuation and to the Company's ability to maintain, update and certify its aircraft and to operate its imaging services business after the Closing."
- **Bill of Sale § 1.1:** Defines "Contributed Assets" as "the flight-control software listed in Annex A, **in object code form only**, including each version, release, build and patch of that software listed in Annex A, together with" user documentation, license keys, and claims.
- **Bill of Sale, Annex A, Part 1:** Lists ten FCS modules (Core Autopilot, Navigation, Spray Management, Swath Planner, GCS Application, Failsafe, Payload Trigger, Bootloader, Flight Log Exporter) – all identified by binary hash. No source code. No AgriSight models. No ML weights, training data, or imaging pipelines.
- **SPA § 1.1 ("Contributed Assets"):** "'Contributed Assets' has the meaning given to such term in the Bill of Sale."
- **SPA § 4.10(a):** "Company Intellectual Property includes the Contributed Assets."
- **SPA § 6.9:** Requires Seller to vest "all right, title and interest in and to the Contributed Assets" in the Company.

**Why it matters for Zibouth:**

Zibouth is paying $48.5 million for a company that, as documented, does not own the source code for its flight-control software or the AgriSight crop-imaging models. The LOI made clear that ownership of source code and the AgriSight models was "fundamental to" Zibouth's valuation. Without source code, the Company cannot independently modify, debug, patch, or certify its aircraft software – a critical capability for maintaining FAA Part 137 certification and the § 44807 exemption (Disclosure Schedule § 4.12, Items 1–2). Without the AgriSight models, the Company's imaging services business (a core revenue stream – see Disclosure Schedule § 4.17, where Prairieline's imaging revenue is a significant component of its $6.31M FY2025 spend) may not be operable. The SPA's IP representation (§ 4.10(a)) that the Company is "the sole and exclusive legal and beneficial owner of all right, title and interest in and to the Company Intellectual Property" is only as good as the underlying contribution – and the contribution is materially narrower than what the LOI contemplated and what Zibouth's valuation assumed.

**Recommended fix:**

Before re-engaging Brurein, we should:
1. Confirm with our technical advisors whether the object code delivered (per Annex A hashes) is sufficient for the Company to operate, and identify specifically what source code and AgriSight model assets are missing.
2. Require Brurein to execute an amended and restated Bill of Sale (or a supplemental assignment) conveying (a) all source code for the FCS modules and (b) all AgriSight models, weights, training data, and related IP, consistent with LOI § 3.2.
3. Add a specific closing condition (or make it a condition under SPA § 7.2(f) via the existing "other items" deliverable in § 3.2(k)) that the amended contribution is complete and verified.
4. If Brurein resists, evaluate whether the Purchase Price should be reduced to reflect the diminished IP, or whether this constitutes a basis to walk under the SPA's termination provisions.

---

### Issue 2: Prairieline Change-of-Control Consent Not Listed as a Required Consent

**Where it appears:**

- **Prairieline Side Letter § 3.1:** "Skyfurrow shall not permit any change in the ownership of fifty percent (50%) or more of the outstanding voting securities of Skyfurrow without the prior written consent of Prairieline."
- **Prairieline Side Letter § 3.2:** Requires written notice to Prairieline "not less than 30 days before" completion of the transaction.
- **Prairieline Side Letter § 3.3:** If the change occurs without consent, Prairieline may terminate the Agreement and Side Letter within 180 days, and Skyfurrow must "refund to Prairieline all Prepaid Service Fees, without set-off or deduction, within 15 Business Days."
- **Disclosure Schedule, Schedule 6.4 (Required Consents):** Lists only two consents: (1) Ag-Lift Hangar Lease landlord consent and (2) Heartland Plains Bank Treasury Management consent. **Prairieline consent is absent.**
- **SPA § 4.3(c):** The No Conflicts representation is qualified only "except for the Required Consents and as set forth in Section 4.3 of the Disclosure Schedule."
- **SPA § 7.2(d):** Receipt of all Required Consents is a condition to Buyer's closing obligation.
- **Disclosure Schedule § 4.17:** Prairieline is the Company's largest customer ($6,310,000 FY2025 revenue, approximately 30%+ of total top-10 customer revenue of ~$13.1M).
- **Prairieline Side Letter § 2.3:** Total Prepaid Service Fees of $5,550,000 ($1.85M × 3 Program Seasons).

**Why it matters for Zibouth:**

This is a two-sided problem:

*Pre-closing:* Because Prairieline's consent is not a "Required Consent" under the SPA, it is not a condition to Zibouth's obligation to close (SPA § 7.2(d)). Zibouth could be forced to close even if Prairieline withholds consent. Moreover, the SPA representation in § 4.3(c) that the transaction will not "require the consent of" any person (other than Required Consents) is **inaccurate** – the transaction clearly requires Prairieline's consent under the Side Letter. This is a breach of a representation at signing, which gives Zibouth a post-closing indemnification claim but does not prevent the closing.

*Post-closing:* If the transaction closes without Prairieline's consent, Prairieline can terminate within 180 days and demand a $5,550,000 refund of all Prepaid Service Fees. Losing the Company's largest customer (30%+ of top-customer revenue) plus the $5.55M cash outflow would be a material adverse event. The territory restriction in Side Letter § 8.1 and the committed-fleet obligations in § 4.1 (14 spray aircraft, 6 imaging aircraft, 5 GCS stations) are all tied to this relationship.

Additionally, the 30-day advance notice requirement (Side Letter § 3.2) may already have been breached. The SPA was signed March 9, 2026; the expected closing is April 24, 2026. Notice was required by March 25, 2026. There is no document in the folder evidencing that notice was given.

**Recommended fix:**

1. **Immediately** add Prairieline's consent to Schedule 6.4 of the Disclosure Schedule as a Required Consent. This makes it a condition to Zibouth's closing obligation under SPA § 7.2(d), giving Zibouth the right to walk if Prairieline withholds consent.
2. Confirm whether the 30-day notice under Side Letter § 3.2 was given. If not, have Seller (who controls the Company pre-closing) give it immediately and document it. If the notice period has already lapsed, assess whether Prairieline's termination right under § 3.3 is still available (it runs 180 days from when Prairieline "first receives written notice of, or otherwise becomes aware of, that change").
3. Seek Prairieline's written consent before closing. Given that Prairieline is the Company's largest customer and has a commercial interest in continuity, consent is likely obtainable – but it must be obtained.
4. If Brurein resists adding the consent to Schedule 6.4, note that the inaccurate § 4.3 representation gives Zibouth an indemnification claim, but that is a poor substitute for the right not to close.

---

### Issue 3: Seller Support Obligations – Unlimited Fleet Lease Guaranty and Unaddressed Credit Support

**Where it appears:**

- **Disclosure Schedule § 1.1(c), Item 5:** "Guaranty and Suretyship Agreement" from Seller in favor of Meridian Equipment Leasing Trust, as lessor and agent, for the benefit of **Brurein Fleet Finance LLC** (an Affiliate of Seller), under a "Master Fleet Lease Facility dated August 22, 2024." Maximum Amount: "**Unlimited (guaranty of payment and performance); facility commitment $22,000,000.**"
- **SPA § 1.1 ("Seller Support Obligations"):** "the guaranties, keep-well agreements, comfort letters, letters of credit, surety bonds and other credit support obligations of Seller listed in Section 1.1(c) of the Disclosure Schedule."
- **SPA § 9.3(b):** Buyer (Zibouth) indemnifies Seller Indemnitees for "any Seller Support Obligation, including any demand, draw or claim made after the Closing against Seller or any of its Affiliates under any Seller Support Obligation."
- **SPA § 9.4(a):** The Buyer Cap ($4,850,000) "shall not apply to Losses based upon... any Seller Support Obligation under Section 9.3(b)."
- **Payoff Letter § 5.1:** Only the Heartland Plains Bank comfort letter (Item 6) terminates at the Payoff Time. No other Seller Support Obligations are addressed.
- **Disclosure Schedule, Schedule 6.4, Item 1:** The Ag-Lift landlord consent includes release of the Lease Guaranty (Item 1) and acceptance of a replacement guaranty from Buyer. No similar arrangement is described for Items 2, 3, 4, or 5.

**Why it matters for Zibouth:**

Zibouth has agreed to indemnify Brurein, **without cap**, for any claim under any Seller Support Obligation. The fleet lease guaranty (Item 5) is unlimited and supports a $22 million facility. If Brurein Fleet Finance LLC defaults on the fleet lease post-closing, Meridian can demand payment from Brurein, and Brurein can then turn to Zibouth for indemnification under SPA § 9.3(b) – with no cap.

Furthermore, the other Seller Support Obligations (Items 1–4, 6) are not being released or novated at closing (except Item 1 via the landlord consent and Item 6 via the Payoff Letter). This means:
- The Blackstem continuing guaranty (Item 2, $750,000) remains in effect post-closing. If the Company defaults on trade payables to Blackstem, Brurein is on the hook, and then Zibouth indemnifies Brurein.
- The pesticide applicator surety bond indemnity (Item 3, $150,000) remains in effect.
- The Ag-Lift standby letter of credit (Item 4, $153,000) is renewed through April 1, 2027.

The fleet lease issue is compounded by the fact that the leased aircraft are presumably part of the Committed Fleet required under the Prairieline Side Letter (§ 4.1). If the lease is in the name of Brurein Fleet Finance LLC (not the Company), the Company's right to use those aircraft post-closing depends on an arrangement that is not documented in any of the eight files.

**Recommended fix:**

1. Require Brurein to confirm the status of the Master Fleet Lease Facility: How many aircraft are leased? Are they in the Company's possession and operational? What is the arrangement by which the Company uses them? If the lease needs to be novated to the Company or a sublease granted, that should be a closing condition.
2. Negotiate a cap on Zibouth's indemnification for Seller Support Obligations under SPA § 9.3(b), or at minimum exclude the fleet lease guaranty (Item 5) from the uncapped category. The LOI (Section 5.4(e)) contemplated that "Buyer's indemnification of Seller would be reciprocal in scope and subject to limitations to be agreed" – the current draft gives Brurein an uncapped indemnity that goes beyond "reciprocal in scope."
3. Require release or novation of all Seller Support Obligations at or before closing, with evidence of release as a closing deliverable under SPA § 3.2.
4. If the fleet lease cannot be novated, require Brurein to confirm in writing that the Company's use of the leased aircraft is not dependent on Brurein Fleet Finance LLC's continued performance, and that no default under the fleet lease would affect the Company's operations.

---

## II. SIGNIFICANT ISSUES

### Issue 4: D&O Tail Policy Is Permissive, Not Mandatory

**Where it appears:**

- **SPA § 6.11:** "Before the Closing, the Company **may** obtain, at Seller's expense, a six-year 'tail' policy under its existing directors' and officers' liability insurance policy."
- **Insurance Certificate Cover Letter § 7.1:** Run-off quotation requested from Keystone; expected with April renewal quotations.
- **Insurance Certificate Cover Letter § 7.2:** "Whether and when to purchase the run-off extension is a decision for the Company and Brurein."
- **Disclosure Schedule § 4.16, Item 9:** D&O policy (KES-DO-30955) expires April 1, 2026.

**Why it matters for Zibouth:**

The D&O policy is claims-made and expires April 1, 2026 – before the expected closing date of April 24, 2026. Without a tail, any claim against a former director or officer for a pre-closing wrongful act would fall to the Company (now owned by Zibouth) to defend and indemnify under SPA § 6.11 (which preserves the Company's indemnification provisions for six years). The word "may" makes the tail optional. If Brurein decides not to purchase it, Zibouth inherits the D&O exposure with no insurance backstop.

**Recommended fix:**

Amend SPA § 6.11 to make the tail **mandatory**: "Before the Closing, the Company **shall** obtain, at Seller's sole cost and expense, a six-year tail policy..." Add delivery of the bound tail policy (or evidence of payment) as a Seller closing deliverable under § 3.2. Confirm the premium cost and ensure it is borne by Seller as stated.

---

### Issue 5: Insurance Coverage Gap – Policies Expire April 1, 2026; Closing Expected April 24, 2026

**Where it appears:**

- **Disclosure Schedule § 4.16:** Policies 1–6 and 9 expire April 1, 2026.
- **Insurance Certificate Cover Letter § 6.2:** Firm renewal quotations expected by March 25, 2026.
- **Insurance Certificate Cover Letter § 6.3:** "We will not bind any renewal without the Company's written instruction."
- **Disclosure Schedule § 6.1, Item 1:** Permits Seller to renew policies "on substantially similar terms, with premium increases not exceeding 12%."
- **Payoff Letter:** Dated April 20, 2026; Anticipated Payoff Date April 24, 2026.

**Why it matters for Zibouth:**

There is a 23-day gap between the expiration of the current policies (April 1) and the expected closing (April 24). If the renewals have not been bound, the Company could be operating without aviation liability, chemical drift, general liability, property, or D&O coverage during that gap. A single incident (e.g., a spray drift event or aircraft crash) during the gap would be uninsured. The Schreiber claim (Disclosure Schedule § 4.11) shows that drift events do occur.

**Recommended fix:**

1. Obtain written confirmation (endorsement or binder) that the April 1, 2026 renewals have been bound for all policies in Disclosure Schedule § 4.16, Items 1–6 and 9.
2. If the renewals have not been bound, make evidence of bound renewals a condition to closing under SPA § 7.2(f) (via the § 3.2 deliverables) or a specific new condition.
3. Confirm that the renewal policies maintain Prairieline as additional insured (required by Side Letter § 6.1) and that the limits meet the Side Letter's requirements ($5M aviation liability per occurrence; $2M/$4M chemical drift).

---

### Issue 6: Payoff Letter Expires April 30, 2026

**Where it appears:**

- **Payoff Letter § 1.4:** "The Payoff Amount and per diem amount in this Section 1 are valid only for payment received on or before April 30, 2026."
- **SPA § 10.1(b):** Outside Date is June 30, 2026.
- **Payoff Letter § 1.3:** Per diem of $433.89/day after April 24.

**Why it matters for Zibouth:**

If the closing is delayed even slightly past April 30 (e.g., due to the Prairieline consent issue, the insurance gap, or the Contributed Assets issue), the Payoff Letter expires and a new one must be obtained. The per diem accrual ($433.89/day) increases the payoff amount. More importantly, the Heartland Plains Bank consent under the Treasury Management Agreement (Schedule 6.4, Item 2) was given by separate letter dated April 15, 2026 (Payoff Letter § 7.1) – we should confirm that consent does not have its own expiration.

**Recommended fix:**

1. Target closing on or before April 30, 2026. If that is not feasible, request an updated Payoff Letter from Heartland Plains Bank now (the process should take only a few days).
2. Confirm the Treasury Management Agreement consent (April 15, 2026 letter) does not expire or require re-confirmation if closing is delayed.

---

### Issue 7: Seller Note – Broad Information Rights and Short Notice Periods

**Where it appears:**

- **Seller Note § 5.1:** Monthly unaudited Company balance sheet, income statement, cash flow, budget comparison, top-10 customer revenue, and spray/imaging acreage – due within 30 days after month-end.
- **Seller Note § 5.3:** Annual Company operating budget – due within 30 days after start of fiscal year.
- **Seller Note § 5.5:** "such other information about the business, operations, customers, contracts and financial condition of the Company as Payee reasonably requests."
- **Seller Note § 5.6:** Notice to Brurein within **5 Business Days** of (a) any Event of Default or potential Event of Default, (b) any default under the Senior Credit Agreement, or (c) any Bankruptcy Event.
- **Seller Note § 7.1(b):** Failure to perform information covenants is an Event of Default after 30 days' notice.

**Why it matters for Zibouth:**

The monthly reporting requirement (§ 5.1) is operationally burdensome – it requires the Company to produce management-level financials, budget variances, customer-level revenue, and operational metrics every month for three years. The "other information" right (§ 5.5) is open-ended. The 5-Business-Day notice requirement (§ 5.6) could conflict with Zibouth's confidentiality obligations to its senior lender or with internal decision-making timelines. A failure to deliver monthly statements on time could, after 30 days' cure notice, become an Event of Default triggering acceleration of the $7M note.

**Recommended fix:**

1. Negotiate to extend the monthly statement delivery from 30 days to 45 days (aligning with the quarterly statement deadline in § 5.2(a)).
2. Add a materiality qualifier to § 5.5: "as Payee reasonably requests **and that is material to Payee's assessment of Maker's ability to perform under this Note**."
3. Extend the § 5.6 notice period from 5 to 10 Business Days.
4. Clarify that § 5.6(b) notice regarding Senior Credit Agreement defaults does not require disclosure of the terms or conditions of any amendment or waiver being negotiated with the senior lender.

---

### Issue 8: Seller Note – Transfer Without Maker Consent

**Where it appears:**

- **Seller Note § 8.1:** "The Payee may assign, transfer, participate or pledge this Note, in whole or in part, to any Person **without the consent of Maker**."
- **Seller Note § 8.1 (continued):** "The transferee then has all of the rights of Payee under this Note for that portion, including the rights under Sections 5 and 7."

**Why it matters for Zibouth:**

Brurein can sell or pledge the $7M note to any third party – a distressed debt fund, a competitor, or an unknown entity – and that transferee would inherit all information rights (§ 5) and default/acceleration rights (§ 7). Zibouth has no approval right, no "qualified transferee" restriction, and no right to prepay upon transfer (though § 4.4 permits voluntary prepayment at any time, which is a partial mitigation).

**Recommended fix:**

Add a "permitted transferee" restriction: Brurein may transfer only to (a) its Affiliates, (b) an entity that agrees in writing to be bound by the information covenants in § 5 and the subordination in § 6, and (c) not to a direct competitor of the Company. Alternatively, add a provision that upon any transfer, Maker may prepay the note in full within 30 days without penalty.

---

## III. MODERATE / HOUSEKEEPING ISSUES

### Issue 9: Seller Note – Senior Credit Agreement Definition May Be Inoperative

**Where it appears:**

- **Seller Note § 1.3 ("Senior Credit Agreement"):** "the credit agreement, loan agreement or similar financing agreement under which Maker or any of its Subsidiaries obtains acquisition, term or working capital financing, **as in effect on the Issue Date**."
- **Letter of Intent § 2.4:** "Buyer expects to fund the cash portion of the Purchase Price from cash on hand and availability under its existing credit facilities. The Proposed Transaction would not be subject to a financing condition."

**Why it matters for Zibouth:**

If Zibouth does not have a new acquisition credit agreement in place on the Issue Date (Closing Date), the "Senior Credit Agreement" definition may be empty, and the entire subordination regime (§ 6) may be inoperative. This cuts both ways: it means Brurein's subordination protection is illusory (which Zibouth might actually prefer), but it also creates ambiguity that could be litigated if Zibouth later obtains senior financing. Conversely, if Zibouth does have an existing credit facility that qualifies, the subordination applies and Brurein's payment blockage rights (§ 6.3) are triggered by any default under that facility.

**Recommended fix:**

Confirm whether Zibouth will have a Senior Credit Agreement in place at closing. If yes, ensure the definition captures it. If no, consider whether the subordination provisions should be deleted or made conditional on the existence of a qualifying senior facility. This is less urgent because the subordination primarily protects Brurein's senior lenders, not Zibouth – but ambiguity is never good.

---

### Issue 10: Seller Note – Payment Blockage Creates Cash Flow Cliff

**Where it appears:**

- **Seller Note § 6.3:** During a Payment Blockage Period (up to 179 days), no payments may be made on the Note. "Upon the end of a Payment Blockage Period, Maker shall pay all amounts that would have been payable during that period but for this Section 6.3."

**Why it matters for Zibouth:**

If a Senior Credit Agreement default triggers a 179-day blockage, Zibouth would owe approximately 6 months of accrued interest (~$700,000) all at once when the blockage ends, on top of whatever senior debt obligations are causing the default. This creates a liquidity cliff at the worst possible time.

**Recommended fix:**

Negotiate to permit pro-rata payment of interest that accrued during the blockage period over the next two Interest Payment Dates rather than a lump sum. Alternatively, reduce the maximum blockage period from 179 days to 90 days.

---

### Issue 11: Kansas Department of Agriculture Inquiry – Not Reported to Insurer

**Where it appears:**

- **Disclosure Schedule § 4.11, Item 2:** KDA Pesticide and Fertilizer Program requested application records on October 8, 2025; records produced October 24, 2025; "no further communication."
- **Insurance Certificate Cover Letter § 5.1:** "That inquiry has not been reported to any insurer as a separate claim. We have not been asked to give a coverage opinion on it."

**Why it matters for Zibouth:**

If the KDA inquiry escalates into a formal enforcement action (e.g., for a pesticide application violation), the Company could face fines, license suspension, or additional liability. Because it was not reported to the insurer, there is no reservation of rights or coverage position on file. If it later develops into a claim, the Company (and thus Zibouth) could face a late-notice defense from the insurer. The Company's pesticide applicator licenses (Disclosure Schedule § 4.12, Items 3–4) are essential to the Business.

**Recommended fix:**

1. Require Seller to confirm in writing (as a closing certificate or via § 6.5 notification) that the KDA inquiry remains closed and no further action is contemplated.
2. Consider requiring the Company to provide a formal notice of circumstance to Prairie Mutual under Policy 2 (chemical drift) and to the general liability carrier, to preserve coverage rights.
3. Confirm that the Company's pesticide applicator licenses are in good standing and that no KDA action is pending.

---

### Issue 12: Prairieline Side Letter – Territory and MFN Restrictions Limit Growth

**Where it appears:**

- **Prairieline Side Letter § 8.1:** During the 2025–2027 Program Seasons, Skyfurrow "shall not provide aerial spray application services to any grain cooperative or agricultural retailer, other than Prairieline, whose principal place of business is in the Kansas counties of Saline, Ellsworth, Lincoln, Ottawa, McPherson or Dickinson."
- **Prairieline Side Letter § 8.2:** Most-favored-customer pricing – if Skyfurrow offers lower per-acre rates to any other Kansas or Nebraska customer, it must offer the same to Prairieline.

**Why it matters for Zibouth:**

These restrictions lock the Company out of six Kansas counties (a significant portion of its operating territory) for at least two more growing seasons (2026 and 2027). The MFN clause means Zibouth cannot offer competitive pricing to other customers in Kansas or Nebraska without extending the same pricing to Prairieline, compressing margins across the customer base. This is a commercial constraint, not a legal defect, but it affects the revenue model Zibouth is underwriting.

**Recommended fix:**

No legal fix required, but ensure the deal model accounts for these restrictions. If Zibouth's growth strategy includes expansion into those Kansas counties, the timing of that expansion is constrained to post-2027 (or requires a negotiated release from Prairieline).

---

### Issue 13: Bill of Sale – "No Other Representations" Clause Limits Recourse

**Where it appears:**

- **Bill of Sale § 6.6:** "Except for the representations and warranties in this Section 6, Assignor makes no other express or implied representation or warranty with respect to the Contributed Assets in this Bill of Sale."

**Why it matters for Zibouth:**

The Bill of Sale's representations (§ 6) cover organization, no conflicts, title, no infringement, and no prior grants. They do NOT cover: (a) that the software is free of defects or bugs, (b) that the software will function as represented in the User Documentation, (c) that the software complies with FAA software certification requirements, or (d) that no open-source components are embedded that could create copyleft obligations. The "no other representations" clause forecloses any implied warranty of merchantability or fitness for a particular purpose.

However, the SPA § 4.10 representations (IP ownership, no infringement, no open-source contamination, IT systems functioning) provide broader protection, and the SPA's indemnification (§ 9.2) applies to breaches of those representations. The key point is that the SPA reps are the primary protection, not the Bill of Sale reps.

**Recommended fix:**

No change to the Bill of Sale is strictly necessary given the SPA's broader IP representations. However, if the Bill of Sale is being amended to add source code and AgriSight models (per Issue 1), consider adding a representation that the source code is complete, compilable, and free of known defects, and that no open-source components with copyleft licenses are included.

---

### Issue 14: Interim Financial Statements Do Not Reflect Contributed Assets

**Where it appears:**

- **Disclosure Schedule § 4.4:** "The interim financial statements do not reflect the contribution of the Contributed Assets under the Bill of Sale. That contribution occurred on March 6, 2026."

**Why it matters for Zibouth:**

The January 31, 2026 interim balance sheet (the most recent financials delivered under SPA § 4.4) does not include the Contributed Assets. Since the contribution was recorded at "book value" (Bill of Sale § 2.2), and we don't know what that book value is, Zibouth cannot verify from the financial statements whether the Company's balance sheet properly reflects the IP it is acquiring. This is a minor issue if the Contributed Assets are being corrected (per Issue 1), but it means the financial statements representation in SPA § 4.4 is qualified.

**Recommended fix:**

Request an updated interim balance sheet (or a schedule of adjustments) reflecting the Contributed Assets at their recorded book value, to be delivered as a closing condition or as part of the § 3.2 deliverables.

---

## IV. SUMMARY OF ITEMS REQUIRING PARTNER DECISION BEFORE RE-ENGAGING BRUREIN

| Priority | Issue | Action Needed |
|----------|-------|---------------|
| **1** | Bill of Sale omits source code and AgriSight models (Issue 1) | Decide whether to demand amended contribution as a condition to closing, adjust price, or walk |
| **2** | Prairieline consent missing from Required Consents (Issue 2) | Demand addition to Schedule 6.4; confirm 30-day notice was given; obtain Prairieline consent pre-closing |
| **3** | Uncapped indemnity for $22M fleet lease guaranty (Issue 3) | Negotiate cap or exclusion; confirm fleet arrangement for Company's use of aircraft |
| **4** | D&O tail is permissive (Issue 4) | Amend SPA § 6.11 to make tail mandatory at Seller's cost |
| **5** | Insurance gap April 1–24 (Issue 5) | Confirm renewals are bound; add as closing condition if not |
| **6** | Payoff letter expires April 30 (Issue 6) | Confirm closing will occur by April 30 or request updated payoff |

Issues 7–14 can be addressed in the next round of negotiations but are less likely to be deal-breakers.

---

*Prepared based solely on the eight documents in the matter folder. I have not independently verified the status of the insurance renewals, the Prairieline notice, or the fleet lease arrangement. I recommend confirming those facts with the deal team before we send anything to Brurein.*