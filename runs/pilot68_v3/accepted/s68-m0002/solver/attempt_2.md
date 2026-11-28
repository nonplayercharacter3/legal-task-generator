# MEMORANDUM

**To:** Partner
**From:** Associate
**Date:** [Current]
**Re:** Tailosk Linen & Uniform Services, Inc. – Review of Voupourt Software License Arrangement: Issues and Recommendations

---

## Executive Summary

I have reviewed all nine documents in the matter folder. I identify **eighteen issues**, of which five are high-priority and require immediate attention. The most urgent is the apparent lateness of Tailosk's Rejection Notice, which likely triggered deemed acceptance of the Production Release and may have cost Tailosk its right to a refund of $74,600 in Implementation Fees. Other significant issues include an uncapped customer-data indemnity running in Voupourt's favour, a parent guaranty that is effectively capped at the same level as the licensor's own liability, and auto-renewal terms that are materially less favourable than what the Term Sheet contemplated.

---

## Priority 1 – Critical / Act Now

### Issue 1: Rejection Notice Appears Late – Production Release Likely Deemed Accepted

**Where:** Quality Agreement §5.3; Amendment No. 1, Recital C; Implementation Project Plan §5.2 (Milestone M9); Order Form No. 001 §3.4.

**What happened:** The Production Release was delivered on April 6, 2026 (Project Plan, Milestone M9). Section 5.3 of the Quality Agreement gives Tailosk **15 Business Days** after the Delivery Date to serve a Rejection Notice. Counting from Monday, April 6, 2026, the 15th Business Day falls on **Monday, April 27, 2026**. The Rejection Notice referenced in Amendment No. 1, Recital C is dated **May 14, 2026** – eleven Business Days after the deadline.

**Why it matters:** Under §5.3, if no Rejection Notice is given within the 15-Business-Day window, the Production Release is **deemed accepted** on the last day of that period (April 27, 2026). Following deemed acceptance, Tailosk's remedy is limited to re-performance under Agreement §§11.2 and 11.3 – it **loses the right to elect a refund of all Implementation Fees** under §5.3(b). Practically, this means:

- The 40% Implementation Fee milestone ($74,600) under Order Form §3.4 has been triggered and is payable.
- Tailosk cannot walk away from the implementation or recover the $55,950 already paid at signing plus the $74,600 acceptance milestone (total $130,550).
- Tailosk is left with only the general warranty remedy (correction within 60 days, then termination of the affected Order Form with refund of prepaid Subscription Fees for the remainder of the term).

Amendment No. 1, Recital C states that "Nothing in this Amendment waives, releases or otherwise affects Licensee's rights in respect of the Rejection Notice." This language preserves the *substance* of the rejection (i.e., the identified defects remain live issues) but does **not** cure the timing defect. Voupourt can argue that the contractual right to reject and demand a fee refund was lost on April 27, 2026.

**Recommended fix:**
1. Immediately confirm with the project team whether any extension of the acceptance period was agreed informally (e.g., in a weekly status meeting or email). If so, document it.
2. If no extension was agreed, assess whether Voupourt's conduct (e.g., failure to deliver a complete pre-delivery test report, or continued material defects known before April 27) could support a waiver or estoppel argument.
3. In any event, treat the Rejection Notice as valid for the purpose of identifying defects and requiring correction under §5.4 (correction and redelivery), but **do not assume** the §5.3(b) refund right survives. Factor the $74,600 exposure into any negotiation with Voupourt.
4. If Voupourt disputes the Rejection Notice's validity, consider whether the parties' course of performance (the Amendment was negotiated and signed with full knowledge of the Rejection Notice) supports an implied waiver of the timing requirement.

---

### Issue 2: Customer Data Indemnity in the Side Letter is Uncapped and One-Way

**Where:** Side Letter §3.1–3.2; Agreement §12.2 (cap), §12.3(a) (exclusion of indemnification from cap).

**What it says:** Tailosk must defend and indemnify Voupourt against **all** Claims arising out of or relating to Customer Data, including claims by healthcare customers, individuals, and regulators. The covered claims include Patient-Linen Data, uniform-wearer records, Personnel Data, any alleged failure to obtain consents, any alleged breach of a Customer Contract, and any alleged violation of Data Protection Laws.

**Why it matters:** Agreement §12.3(a) excludes "each party's indemnification obligations" from the liability cap in §12.2. This Side Letter indemnity is therefore **uncapped**. In a scenario where Voupourt's hosting environment suffers a data breach exposing Patient-Linen Data or Personnel Data, a healthcare customer or regulator could sue both Voupourt and Tailosk. Tailosk would be obligated to indemnify Voupourt for Voupourt's own share of the loss – with no ceiling. Meanwhile, Voupourt's own indemnity to Tailosk (Agreement §10.1) covers only IP infringement claims, not data-security failures.

The practical effect is that **Tailosk bears the entire financial risk of a data breach at Voupourt's facility**, to the extent a third party sues Tailosk and Tailosk must in turn indemnify Voupourt. Voupourt's insurance (cyber liability, $5M) should respond, but the $100,000 retention per claim (Insurance Cover Letter §3.3) and any coverage disputes leave a gap that falls on Tailosk.

**Recommended fix:**
1. Negotiate a mutual data-breach indemnity: Voupourt should indemnify Tailosk for Claims arising from Voupourt's breach of Section 7 (Customer Data and Security) or Exhibit B, and this indemnity should be carved out of the liability cap (as it already is for Voupourt's benefit under the Side Letter).
2. Alternatively, cap the Side Letter indemnity at a multiple of annual fees (e.g., 3× or 5×) and make it subject to Tailosk's own negligence or failure to comply with the Side Letter's data-handling restrictions.
3. In the interim, ensure Tailosk's own cyber insurance programme adequately covers the scenario where Tailosk is sued by a healthcare customer for a breach originating at Voupourt's facility.

---

### Issue 3: Parent Guaranty Is Co-Extensive with the Liability Cap – Limited Practical Value

**Where:** Parent Guaranty §2.4; Agreement §12.2.

**What it says:** Section 2.4 of the Guaranty provides that the Guarantor's liability is "co-extensive with, and no greater than, the liability of Licensor under the Guaranty Documents, as determined in accordance with their terms." The Guarantor "may assert any defense, limitation or exclusion of liability available to Licensor."

**Why it matters:** Because Agreement §12.2 caps Voupourt Software LLC's liability at fees paid or payable in the 12 months preceding the claim (approximately $412,800 for Subscription Fees, plus any Implementation Fees in the period), the Parent Guaranty is **capped at the same amount** for most claims. The Guaranty is only uncapped for the §12.3 exclusions: indemnification obligations, confidentiality breaches, gross negligence/fraud/willful misconduct, and fee payment obligations.

For the most likely disputes – software performance failures, missed service levels, implementation delays – the Guaranty adds no meaningful credit enhancement beyond Voupourt Software LLC's own balance sheet. The purpose of a parent guaranty is to provide recourse to a deeper-pocketed entity; here, that purpose is largely defeated by the co-extensive limitation.

**Recommended fix:**
1. Negotiate an amendment to the Guaranty (or a side letter) providing that the Guarantor's liability for payment of refunds, service credits, and amounts due under §9.6–9.7 (termination and transition) is **not** subject to the §12.2 cap. These are the amounts Tailosk is most likely to need in a failure scenario.
2. At minimum, confirm that the Guaranty covers Voupourt's obligation to pay the $74,600 acceptance milestone refund if the §5.3(b) right is found to survive (see Issue 1).
3. Monitor Voupourt Holdings' financial statements delivered under Guaranty §8.1 for any deterioration in creditworthiness.

---

### Issue 4: Auto-Renewal for 36 Months with a Narrow 30-Day Notice Window

**Where:** Agreement §9.2; Term Sheet §5.2 (for comparison).

**What it says:** Upon expiry of the Initial Term (January 31, 2029), the Agreement renews automatically for successive **36-month** terms unless either party gives written notice of non-renewal "not more than 180 days nor less than 150 days before the end of the then-current Initial Term or Renewal Term."

**Why it matters:** The notice window is only **30 days wide** (from 180 to 150 days before term end). For the Initial Term ending January 31, 2029, Tailosk must give notice between **August 4, 2028** (180 days) and **September 3, 2028** (150 days). Miss the window by a day on either side, and Tailosk is locked in for another three years.

The Term Sheet §5.2 contemplated **12-month** renewal terms with **90 days'** notice. The final Agreement is materially less favourable: three times the lock-in period and a much harder-to-hit notice window. This appears to be a negotiated change that was not flagged in the Term Sheet's open points (Annex A).

**Recommended fix:**
1. **Calendar the notice window immediately.** Set internal reminders for no later than July 1, 2028 (giving a month's buffer before the 180-day deadline of August 4, 2028). Assign ownership to the CLO's office.
2. Negotiate an amendment to (a) shorten renewal terms to 12 months, or (b) widen the notice window (e.g., "not more than 180 days nor less than 90 days"), or (c) add a right to non-renew on 12 months' notice at any time after the Initial Term.
3. If Voupourt resists, at minimum negotiate a price cap on renewal terms (see Issue 5 below).

---

### Issue 5: No CPI Cap on Renewal Pricing – Term Sheet Promise Not Carried Through

**Where:** Term Sheet §5.3; Agreement §9.2; Order Form No. 001 §3.6.

**What it says:** Term Sheet §5.3 states: "Subscription fees for any renewal term will be subject to a cap on increases... not more than the change in the U.S. Consumer Price Index over the preceding twelve months." Agreement §9.2 says renewal is "on the same terms" but does not define what happens to fees. Order Form §3.6 fixes pricing only for the Initial Term.

**Why it matters:** "On the same terms" is ambiguous. It could mean the same fee structure (unit rates × quantities) but with the right to increase unit rates, or it could mean literally the same dollar amounts. If Voupourt interprets it as the former, it could increase prices at renewal by any amount. The Term Sheet's CPI cap was a protection for Tailosk that has **no counterpart in the definitive documents**.

**Recommended fix:**
1. Negotiate an amendment or side letter confirming that, on any Renewal Term, the Annual Subscription Fee may increase by no more than the change in CPI-U over the preceding 12 months.
2. If Voupourt resists a formal amendment, send a letter putting Voupourt on notice that Tailosk's understanding (based on the Term Sheet) is that renewal pricing is CPI-capped, and that Tailosk will treat any increase above CPI as a material change requiring mutual agreement.

---

## Priority 2 – Significant / Address in Next Negotiation

### Issue 6: Quality Agreement Has the Lowest Precedence

**Where:** Agreement §1.3 (Order of Precedence).

**What it says:** The order is: Amendments → Side Letters → Agreement → Order Forms → **Quality Agreement** (last).

**Why it matters:** The Quality Agreement contains Tailosk's most important quality protections: acceptance criteria, rejection rights, defect management, and update testing/deferral rights. If any provision of the Quality Agreement conflicts with the Order Form or the main Agreement, the Quality Agreement **loses**. For example, if the Order Form's milestone structure (which ties payment to "Acceptance") is read more broadly than the Quality Agreement's definition of Acceptance, the Order Form controls. This subordination could be used by Voupourt to argue that Tailosk's acceptance rights are narrower than they appear.

**Recommended fix:**
1. Negotiate a reordering that places the Quality Agreement above the Order Form (but below the main Agreement and Amendments/Side Letters). Rationale: the Quality Agreement is a specialist document governing a specific process and should control over general commercial terms.
2. In the interim, ensure that any future Order Form for the Acquired Plants (see Issue 9) expressly states that the Quality Agreement governs testing and acceptance for those Plants and that nothing in the Order Form modifies the Quality Agreement's acceptance procedure.

---

### Issue 7: Guarantor Confirmation on Amendment No. 1 Appears Unsigned

**Where:** Amendment No. 1 §9.1–9.2; signature block on page 3 of the Amendment.

**What it says:** Section 9.1 requires Voupourt Holdings to "countersign this Amendment" to confirm the Parent Guaranty extends to the amended obligations. Section 9.2 requires delivery of the countersigned confirmation "on or before the Amendment Effective Date or, if later, within five (5) Business Days after Licensee's signature."

The signature block for the Guarantor Confirmation at the end of the Amendment shows **blank fields** for Name, Title, and Date.

**Why it matters:** If the confirmation was not delivered, Voupourt is in breach of Amendment §9.2. While Parent Guaranty §4.1(a) and §4.2 provide that the Guaranty is not affected by amendments and the Guarantor consents in advance to modifications, the absence of the required confirmation is a technical default that Voupourt could raise if it later disputes the scope of the Guaranty. More practically, it signals that Voupourt Holdings may not have formally approved the extension of the Guaranty to cover the Acquired Plants.

**Recommended fix:**
1. Request the executed Guarantor Confirmation immediately. If Voupourt says it was sent but not filed, obtain a copy.
2. If it was not signed, send a formal notice under Agreement §17.1 requiring delivery within 5 Business Days, and note that failure constitutes a material breach under Agreement §14.2 (which makes failure to maintain the Parent Guaranty a material breach).
3. Do not execute the Acquired Plants Order Form (see Issue 9) until the confirmation is in hand.

---

### Issue 8: Acquired Plants Order Form Not Yet Executed – Fee Uncertainty

**Where:** Amendment No. 1 §3.1; Agreement §2.4.

**What it says:** Amendment §3.1 provides that the Acquired Plants "are added to Licensee's deployment under Section 2.4 of the Agreement, and the parties shall execute an Order Form covering the Acquired Plants, the related usage metrics and any additional Fees." No such Order Form is in the folder.

**Why it matters:** Without an Order Form, there is no documented agreement on:
- The usage metrics for the Dayton and Louisville Plants (number of RFID tags, route vehicles, named users).
- The additional Subscription Fees.
- The Implementation Fees for the Acquired Plants (Amendment §4.1 describes the scope but does not state a fee).
- The go-live dates and milestone structure for fee invoicing.

Tailosk is (or will be) using the Software at the Acquired Plants without a clear fee basis. If a dispute arises, Voupourt could argue that Tailosk is in excess usage under §2.3 and demand fees at the unit rates, potentially retroactively.

**Recommended fix:**
1. Push for execution of the Acquired Plants Order Form before the Dayton go-live (target September 14, 2026). Include:
   - Specific usage metrics (tags, vehicles, users) for each Acquired Plant.
   - A fixed Implementation Fee for the work described in Amendment §4.1.
   - Milestone structure for invoicing.
   - Confirmation that the Quality Agreement governs acceptance for the Acquired Plants.
2. Until the Order Form is executed, send a letter confirming Tailosk's understanding of the fee arrangement and requesting Voupourt's agreement in writing.

---

### Issue 9: Insurance Coverage Gap – January 15 to January 31, 2026

**Where:** Insurance Cover Letter §§3.1–3.3, 5.1; Order Form No. 001 §2.3; Agreement §13.1.

**What it says:** The insurance policies (CGL, TEO, Cyber) all have a policy period beginning **February 1, 2026**. The Agreement's Effective Date is **January 15, 2026**. During the period January 15–31, Voupourt was provisioning non-production environments (Order Form §2.3). The TEO and Cyber policies are **claims-made and reported**: a claim must be first made *and* reported during the policy period (or extended reporting period).

**Why it matters:** If a security incident occurred in the non-production environment between January 15 and 31, 2026, and a claim was first made against Voupourt during that same window (before February 1), the claims-made policies would not respond. The retroactive date (March 1, 2019) ensures the *act* is within coverage, but the *claim* must still be made during the policy period. This is a 16-day gap.

The risk is low (non-production environment, no Customer Data loaded without consent per Order Form §9.3), but it is a technical gap in the insurance programme during a period when the Agreement was already in effect.

**Recommended fix:**
1. Request confirmation from Voupourt that no security incident occurred during the January 15–31 window.
2. For future renewals, ensure the policy period aligns with the Agreement's Effective Date or that a "prior acts" endorsement bridges any gap.
3. Note this in the file as a minor reservation; it is unlikely to be material but should not be overlooked.

---

## Priority 3 – Moderate / Monitor and Address Opportunistically

### Issue 10: Suspension Right for "Imminent Material Harm" Is Broad

**Where:** Agreement §9.5(b).

**What it says:** Voupourt may suspend Tailosk's access to the hosted components "to the extent and for the period reasonably necessary to prevent imminent material harm to the Hosted Environment," with "as much advance notice as is practicable."

**Why it matters:** Tailosk operates 24/7/365 plants (Columbus: three shifts, seven days; Louisville: three shifts, seven days). A suspension – even of a few hours – could halt production, disrupt hospital deliveries, and breach Tailosk's own customer contracts. The standard ("imminent material harm to the Hosted Environment") is defined by reference to Voupourt's infrastructure, not Tailosk's operations. Voupourt could argue that a DDoS attack or a security vulnerability in the shared hosting environment constitutes "imminent material harm" and suspend all tenants, including Tailosk, with minimal notice.

**Recommended fix:**
1. Negotiate an amendment requiring (a) a minimum notice period (e.g., 4 hours) except in genuine emergencies, (b) a duty to restore access within a specified time (e.g., 12 hours), and (c) service credits for any suspension exceeding 4 hours regardless of cause.
2. Ensure Tailosk's operational team has a documented fallback procedure for manual processing if the Software is suspended.

---

### Issue 11: Healthcare Customer Audit Cooperation Is Chargeable Beyond Limited Scope

**Where:** Side Letter §4.3.

**What it says:** Voupourt will complete one security questionnaire per Healthcare Customer per 12 months, provide one SOC 2 report, and make a security team member available for one 1-hour call per Healthcare Customer per 12 months. "Licensor may charge assistance beyond these limits at the professional services rates in Order Form No. 001."

**Why it matters:** Tailosk serves hospitals, healthcare systems, and other institutional customers. With the addition of the Dayton and Louisville Plants (which serve healthcare customers per Amendment Schedule 1), the number of Healthcare Customers will grow. If each hospital requests a questionnaire, a site visit, or additional calls, Tailosk faces recurring charges at $160–$240/hour. Over 20–30 healthcare customers, this could amount to tens of thousands of dollars per year.

**Recommended fix:**
1. Negotiate an increase in the included scope: e.g., two questionnaires and two calls per Healthcare Customer per 12 months, or a flat annual fee for unlimited healthcare customer audit support up to a reasonable cap.
2. Track all Voupourt requests for payment beyond the Side Letter limits and challenge any that are not clearly "beyond" the stated scope.

---

### Issue 12: CGL General Aggregate "Per Project" – Ambiguous

**Where:** Insurance Cover Letter §3.1; Agreement §13.1(a).

**What it says:** The CGL policy shows "General aggregate: $4,000,000, applying per project." Agreement §13.1(a) requires "$4,000,000 in the aggregate" without a "per project" qualifier.

**Why it matters:** "Per project" is non-standard. If Voupourt has multiple "projects" (i.e., multiple licensee engagements), the total available aggregate could be $4M × number of projects, which is favourable. But if a dispute arises about what constitutes a "project" (is Tailosk's engagement one project or multiple, given the multiple Plants and the Amendment?), the available coverage could be less clear. The ambiguity cuts both ways but creates uncertainty.

**Recommended fix:**
1. Request clarification from Voupourt's broker (Calderwood Risk Partners) on what "per project" means in the policy and how it interacts with the Agreement's requirement.
2. If the policy provides $4M per project and Tailosk's engagement is one project, this is compliant and potentially more favourable than required. Document the confirmation.

---

### Issue 13: "Material Non-Conformity" Undefined in Software Warranty

**Where:** Agreement §11.2.

**What it says:** If the Software does not perform materially in accordance with Documentation, Voupourt must correct it. "If Licensor fails to correct a **material non-conformity** within sixty (60) days after notice, Licensee may terminate the affected Order Form and receive a refund."

**Why it matters:** "Material non-conformity" is not defined. A defect that affects one plant's RFID read accuracy at 99.3% (below the 99.5% acceptance criterion in Quality Agreement Schedule 1, RF-2) might be "material" to Tailosk's operations but Voupourt could argue it is not "material" as a matter of contract interpretation. The 60-day termination right is only available for "material" non-conformities, so the undefined term gates Tailosk's most important warranty remedy.

**Recommended fix:**
1. Negotiate a definition: e.g., "material non-conformity" means a failure to meet any Acceptance Criterion in Schedule 1 to the Quality Agreement, or a failure that prevents a core module from performing its primary function at any Plant.
2. In the interim, when notifying Voupourt of a defect, always characterize it as "material" and explain why, to build a record.

---

### Issue 14: Annual Prepayment with Limited Refund Rights

**Where:** Agreement §6.1; Order Form §8.1; Agreement §9.6(c).

**What it says:** Subscription Fees are invoiced "annually in advance." A refund of prepaid fees is available only if Tailosk terminates under §9.3 (material breach / chronic SLA failure) or §9.4 (insolvency). If the service underperforms but does not rise to a terminable breach, Tailosk has paid for the full year with no refund right.

**Why it matters:** Tailosk pays $412,800 (plus any Acquired Plants fees) upfront each year. If Voupourt's service degrades gradually – missing SLAs occasionally but not hitting the 3-in-6-months termination threshold – Tailosk has no lever other than service credits (max 30% of monthly fees, i.e., ~$10,320/month). The economic mismatch between what Tailosk pays (full annual fee) and what it receives (degraded service) is not addressed.

**Recommended fix:**
1. Negotiate a provision allowing Tailosk to terminate with a pro-rata refund if the average monthly service credit over any consecutive 6-month period exceeds 15% of monthly Subscription Fees.
2. Alternatively, negotiate quarterly invoicing in lieu of annual in advance, at least for the first two Contract Years.

---

### Issue 15: Service Bureau Restriction May Limit Growth Strategy

**Where:** Agreement §3.1(d).

**What it says:** Tailosk shall not "use the Software to provide service-bureau, time-sharing or outsourced laundry-management services to third-party laundry operators."

**Why it matters:** Tailosk is growing through acquisitions (Brightwater). If Tailosk ever wants to offer managed laundry operations to smaller regional operators – using WashLoop to run their plants on their behalf – this restriction prohibits it. Given the consolidated nature of the commercial laundry market, this could be a meaningful competitive limitation over the 36-month (potentially 72-month with renewal) term.

**Recommended fix:**
1. Assess with the business team whether a service-bureau model is part of Tailosk's 3–5 year strategy.
2. If so, negotiate a carve-out: e.g., Tailosk may use the Software to provide outsourced laundry-management services to entities it acquires or with which it has a management agreement, provided those entities are identified in an Order Form and the applicable usage metrics and fees are paid.

---

### Issue 16: Seasonal Variation Tolerance May Be Insufficient for Acquired Plants

**Where:** Order Form No. 001 §5.4; Amendment No. 1, Schedule 1.2 (Louisville Plant).

**What it says:** A temporary increase in active RFID tags or route vehicles of up to **10%** above licensed quantities, lasting no more than **60 consecutive days**, is not excess usage.

**Why it matters:** The Louisville Plant operates "three production shifts, seven days a week" and handles "hospitality linen, healthcare linen, food-service textiles" (Amendment Schedule 1.2). Hospitality volumes in Louisville (and the broader Kentucky/Indiana market) can spike significantly during conventions, sporting events, and summer travel. A 10% tolerance over 60 days may be insufficient. If exceeded, Tailosk triggers excess usage billing under §2.3 at the unit rates.

**Recommended fix:**
1. When negotiating the Acquired Plants Order Form, request a higher seasonal tolerance for the Louisville Plant (e.g., 15–20%) or a longer duration (e.g., 90 days).
2. Implement internal monitoring of RFID tag counts and route vehicle assignments to track usage against licensed quantities and the seasonal tolerance threshold.

---

### Issue 17: Aggregated Data Clause – De-Anonymization Risk in a Small Market

**Where:** Agreement §7.3.

**What it says:** Voupourt may compile "anonymized, aggregated statistical data relating to the performance and use of the Software," provided it "does not identify Licensee, its Affiliates, its customers or any individual and does not include any pricing, route or customer-specific information."

**Why it matters:** The commercial laundry market is relatively small and concentrated. If Voupourt licenses WashLoop to only 5–10 large laundry operators, "aggregated" data (e.g., "average pounds per operator hour," "typical rewash rate," "RFID read accuracy benchmarks") could be traceable to individual operators, including Tailosk. While the clause excludes "customer-specific information," operational performance metrics are not "customer-specific" – they are about the plant, not the end-customer. A competitor laundry operator could potentially infer Tailosk's operational metrics from industry benchmarking data Voupourt publishes.

**Recommended fix:**
1. Negotiate an amendment adding: "Aggregated data shall not be published or disclosed in a form that identifies or is reasonably likely to be identifiable as relating to fewer than five (5) licensees."
2. Require that any benchmarking or industry reporting be approved by Tailosk in advance if it includes data derived from Tailosk's operations.

---

### Issue 18: Implementation Resource Competition – Initial and Acquired Plants Running in Parallel

**Where:** Implementation Project Plan §5.1 (Phase 4–5 dates); Amendment No. 1 §4.3 (Acquired Plant target dates).

**What it says:** The Project Plan (approved February 6, 2026) schedules:
- Indianapolis go-live: July 13, 2026
- Project closure: August 21, 2026

Amendment No. 1 (signed June 1, 2026) schedules:
- Dayton go-live: September 14, 2026
- Louisville go-live: November 2, 2026

Voupourt's dedicated implementation manager (Elena V. Marchetti) is allocated "full time until go-live at the last Initial Plant" (Project Plan §4.1). The Acquired Plants implementation begins while the Initial Plants are still in hypercare/closure.

**Why it matters:** The same implementation team is responsible for both workstreams. If the Indianapolis go-live (July 13) slips, it compresses the window for Dayton preparation. Resource competition could delay the Acquired Plants go-lives, which in turn extends the Transition Period and the period during which Tailosk is running parallel legacy systems at Dayton and Louisville – increasing operational cost and risk.

**Recommended fix:**
1. At the next monthly steering meeting, request a resourcing plan showing how Voupourt will staff both workstreams simultaneously. Confirm whether additional implementation resources will be allocated for the Acquired Plants.
2. If Voupourt's resourcing is inadequate, negotiate a milestone-based liquidated damages provision in the Acquired Plants Order Form for go-live delays attributable to Voupourt.
3. Track the Indianapolis go-live closely; if it slips beyond July 20, escalate to the senior executive level under Agreement §16.2.

---

## Summary Table

| # | Issue | Document / Section | Priority | Recommended Action |
|---|---|---|---|---|
| 1 | Rejection Notice late; deemed acceptance | QA §5.3; Amend. Recital C | **Critical** | Confirm timing; assess waiver/estoppel; factor $74.6K exposure |
| 2 | Uncapped customer-data indemnity (one-way) | Side Letter §3.1; Agr. §12.3(a) | **Critical** | Negotiate mutual data-breach indemnity or cap |
| 3 | Parent Guaranty co-extensive with liability cap | Guaranty §2.4; Agr. §12.2 | **Critical** | Amend Guaranty to uncapped for refunds/credits |
| 4 | 36-month auto-renewal; 30-day notice window | Agr. §9.2 | **Critical** | Calendar window; negotiate 12-month terms or wider window |
| 5 | No CPI cap on renewal pricing | Term Sheet §5.3 vs. Agr. §9.2 | **Critical** | Negotiate CPI cap amendment |
| 6 | Quality Agreement lowest precedence | Agr. §1.3 | High | Renegotiate precedence order |
| 7 | Guarantor Confirmation unsigned | Amend. §9; signature block | High | Demand executed confirmation; notice of breach if refused |
| 8 | Acquired Plants Order Form not executed | Amend. §3.1 | High | Execute before Dayton go-live (Sept 14) |
| 9 | Insurance gap Jan 15–31, 2026 | Ins. Cover Letter §3; OF §2.3 | Moderate | Confirm no incident; align future policy periods |
| 10 | Broad suspension right | Agr. §9.5(b) | Moderate | Negotiate notice period and restoration deadline |
| 11 | Healthcare audit cooperation chargeable | Side Letter §4.3 | Moderate | Increase included scope or flat fee |
| 12 | CGL aggregate "per project" ambiguity | Ins. Cover Letter §3.1 | Low | Obtain broker clarification |
| 13 | "Material non-conformity" undefined | Agr. §11.2 | Moderate | Negotiate definition tied to Acceptance Criteria |
| 14 | Annual prepayment; limited refund | Agr. §6.1, §9.6(c) | Moderate | Negotiate termination right for chronic underperformance |
| 15 | Service-bureau restriction | Agr. §3.1(d) | Low | Assess strategy; negotiate carve-out if needed |
| 16 | 10% seasonal tolerance may be insufficient | OF §5.4; Amend. Sch. 1.2 | Low | Request higher tolerance in Acquired Plants OF |
| 17 | Aggregated data de-anonymization risk | Agr. §7.3 | Low | Add minimum-cell-size requirement |
| 18 | Resource competition (parallel implementations) | Project Plan §5.1; Amend. §4.3 | Moderate | Request resourcing plan; track Indianapolis go-live |

---

## Immediate Next Steps (This Week)

1. **Issue 1:** Pull the project email trail and weekly meeting minutes from April 6–May 14, 2026 to determine whether Voupourt agreed to extend the acceptance period or whether there were circumstances (e.g., incomplete test environment, missing test scripts) that would support a waiver argument. Prepare a short analysis for the partner.
2. **Issue 7:** Send a letter to Voupourt's General Counsel requesting the executed Guarantor Confirmation under Amendment §9.2, with a 5-Business-Day deadline.
3. **Issues 4 & 5:** Enter the renewal notice window (August 4 – September 3, 2028) into the firm's conflict/calendar system and notify Tailosk's CLO.
4. **Issue 8:** Draft the Acquired Plants Order Form for Tailosk's review, incorporating the fixes identified above (seasonal tolerance, resource commitments, Quality Agreement precedence).