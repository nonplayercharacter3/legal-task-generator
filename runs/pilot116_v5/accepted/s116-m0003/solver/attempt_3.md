# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** December 19, 2026
**RE:** Project Larkspur – Issue Identification and Risk Assessment (Brulus Transit Partners, Inc. / Pinewick Student Transit, Inc.)

---

## Summary

I have reviewed all six documents in the matter folder. I have identified **four critical issues**, **four high-priority issues**, and **several moderate and lower-priority items** that should be raised with the client. The two most urgent are (1) the apparent omission of the Westbrook City School District change-of-control consent from Schedule 4.5 and the closing checklist, and (2) the mismatch between the 12-month Aid Recoupment Losses indemnity period and the three-fiscal-year state audit window.

---

## CRITICAL ISSUES

### Issue 1: Westbrook Change-of-Control Consent Not Disclosed or Tracked

**Where it appears:**
- Buyer Board Consent, Recital F (buyer_board_consent.md, p. 1): "under the terms of the Westbrook Contract, any change in control of the Company requires the prior written approval of the Board of Education of the District, and the sale of the Shares to the Corporation will constitute such a change in control."
- Disclosure Schedule, Schedule 4.5 (disclosure_schedule.md, p. 1): Lists only the Ridgefold Fleet Leasing consent. The Westbrook consent is absent.
- Closing Logistics Email Thread, Message 4 (closing_logistics_email_thread.md, p. 2): The closing checklist item A-10 references only "Ridgefold consent form circulated to lessor 12/10." No Westbrook item appears anywhere in the checklist or the thread.
- SPA Section 4.4 (stock_purchase_agreement.md, p. 4): Represents that the transaction will not require consent under any Material Contract "except as set forth in Schedule 4.5."
- SPA Section 7.2(c) (stock_purchase_agreement.md, p. 9): Conditions Closing on receipt of "each of the consents, approvals and waivers set forth in Schedule 4.5."

**Why it matters:**
The Westbrook contract accounts for approximately 41% of Company revenue (Board Consent, Recital E) and runs through June 30, 2029. If the change-of-control consent is required but not obtained before Closing, the District may have a contractual right to terminate or refuse renewal. Because the consent is not in Schedule 4.5, it is not a condition to Closing under Section 7.2(c), meaning Brulus could close without it and then face a termination claim from its largest customer. Additionally, the absence from Schedule 4.5 means Section 4.4 is inaccurate as of signing, which is a rep breach—but since Section 4.4 is not a Fundamental Representation, any indemnity claim would be subject to the 10% cap ($8.64M) and the $648,000 deductible (SPA §§ 9.5(a)–(b)).

**Recommended fix:**
- Immediately confirm with Seller's counsel (Ashworth Mabry) whether the Westbrook Board of Education consent has been requested and, if so, its status.
- If not yet requested, add it to Schedule 4.5 by amendment before Closing and track it as a condition under Section 7.2(c).
- If the consent is already in hand, require Seller to deliver it at Closing as a Section 3.2(a) item and add it to Schedule 4.5 for the record.
- If the consent cannot be obtained before the target January 7 Closing, do not close without it. The Outside Date (March 31, 2027) provides runway.

---

### Issue 2: Aid Recoupment Losses Indemnity Period Shorter Than State Audit Window

**Where it appears:**
- SPA Section 9.2(c) (stock_purchase_agreement.md, p. 10): "no claim may be made under this Section 9.2(c) after the date that is twelve (12) months after the Closing Date."
- SPA Section 4.14(d) (stock_purchase_agreement.md, p. 6): "Seller acknowledges that the Aid Claims remain subject to audit, adjustment and recoupment by the State of Ohio and the Ohio Auditor of State for three fiscal years following submission."
- Disclosure Schedule, Schedule 4.14 (disclosure_schedule.md, pp. 3–4): Lists Aid Claims for FY2024 ($6,310,350), FY2025 ($6,619,450), and FY2026 ($7,175,600)—totaling approximately $20.1M in state funding.

**Why it matters:**
With a target Closing Date of January 7, 2027, the 12-month indemnity for Aid Recoupment Losses expires January 7, 2028. However:
- FY2025 Aid Claims remain subject to audit until approximately June 30, 2028 (three fiscal years after the FY ending June 30, 2025).
- FY2026 Aid Claims remain subject to audit until approximately June 30, 2029.

This means Brulus has no contractual recourse against Seller for recoupments arising from audits of FY2025 claims conducted between January 7 and June 30, 2028, or FY2026 claims conducted after January 7, 2028. The total Aid Claims exposed in this gap is approximately $13.8M (FY2025 + FY2026). A single material ridership or mileage error in any of those claims could trigger a seven-figure recoupment for which Brulus bears the loss with no indemnity.

**Recommended fix:**
- Amend Section 9.2(c) to extend the survival period for Aid Recoupment Losses to the later of (a) 12 months after the Closing Date or (b) the expiration of the applicable three-fiscal-year audit window for the relevant Aid Claim. Alternatively, extend the survival period to 36 months post-Closing.
- If Seller resists, consider increasing the Indemnity Escrow Amount to reflect the extended tail risk, or requiring Seller to maintain a separate escrow or letter of credit specifically for Aid Recoupment Losses through the audit window.
- As a fallback, negotiate a specific indemnity from Seller (outside the general cap) for Aid Recoupment Losses related to FY2025 and FY2026 claims, surviving until the applicable audit window closes.

---

## HIGH-PRIORITY ISSUES

### Issue 3: TSA Indemnity Structure Shifts Operational Risk to Brulus

**Where it appears:**
- TSA Section 8.2 (transition_services_agreement.md, p. 3): "Recipient shall, jointly and severally, indemnify, defend and hold harmless Provider... from and against all Losses arising out of or relating to the Services, Recipient's receipt or use of the Services, or the operation of the Company's vehicles and business during the Term, **including Losses arising from Provider's own negligence**, except to the extent such Losses are finally determined to have been caused by Provider's gross negligence or willful misconduct."
- TSA Section 9.3 (transition_services_agreement.md, p. 4): "The aggregate liability of Provider and its Affiliates... shall not exceed the total Fees actually paid by Recipient to Provider under this Agreement during the six months immediately preceding the event giving rise to the claim."

**Why it matters:**
Two compounding problems:

*First*, Section 8.2 requires Brulus (as Recipient, jointly with the Company) to indemnify Loumur for losses caused by Loumur's own ordinary negligence during the transition period. For a school bus operation, this is extraordinary. If a Loumur mechanic negligently performs a brake repair and a bus is involved in an accident, Brulus/Company would indemnify Loumur for the resulting third-party claims—unless the negligence rises to "gross negligence or willful misconduct," a high bar under Ohio law.

*Second*, Section 9.3 caps Provider's total liability at approximately $1.01M (six months of fees at $168,900/month), with no carve-out for gross negligence, willful misconduct, or third-party bodily injury claims. Even if Brulus successfully proves gross negligence, its recovery from Provider is limited to ~$1M.

The combination means that for the 9-month transition period, Brulus bears the operational risk of the bus fleet (including accidents, injuries, and student safety incidents) with only a thin indemnity from Provider that is capped at ~$1M and excludes ordinary negligence.

**Recommended fix:**
- Amend Section 8.2 to delete "including Losses arising from Provider's own negligence" or, at minimum, to exclude from Recipient's indemnity obligation any Losses caused by Provider's or Provider Personnel's negligence (of any degree).
- Amend Section 9.3 to carve out from the cap any Losses arising from Provider's gross negligence, willful misconduct, or breach of Section 4.2 (Vehicle Maintenance Standards).
- Confirm that Brulus's insurance program (being bound effective 12:01 a.m. on the Closing Date) provides adequate commercial auto and general liability coverage for the transition period, and that the policies do not exclude losses arising from a third-party service provider's negligence.
- If the TSA cannot be amended (it is described as "substantially in the form attached as Exhibit A" to the SPA and the Board approved it in that form), flag the risk to the client and confirm that Brulus's insurance tower is structured to absorb this exposure.

---

### Issue 4: Ridgefold Fleet Consent Still Pending – Condition to Closing

**Where it appears:**
- SPA Section 7.2(c) (stock_purchase_agreement.md, p. 9): Closing is conditioned on receipt of each consent in Schedule 4.5.
- Disclosure Schedule, Schedule 4.5 (disclosure_schedule.md, p. 1): Ridgefold consent is the only listed consent.
- Closing Logistics Email Thread, Message 5 (closing_logistics_email_thread.md, p. 3): "Ridgefold's counsel told me this morning that the signed consent is in Ridgefold's internal approval queue. They expect to release it early next week."
- Closing Logistics Email Thread, Message 9 (closing_logistics_email_thread.md, p. 6): Listed as an open item for the December 22 call.

**Why it matters:**
The Ridgefold Master Motor Vehicle Lease Agreement covers 48 school buses (24 Thomas Saf-T-Liner C2 and 24 IC Bus CE Series—Schedule 4.9(B)(1)), representing approximately 29% of the 164-vehicle fleet. Without the consent, the lease could be subject to termination or the change of ownership could constitute a default. This is a hard condition to Closing under Section 7.2(c). If Ridgefold does not deliver by January 7, Closing must be delayed.

**Recommended fix:**
- Confirm on the December 22 call that Ridgefold will deliver the executed consent before January 7.
- If there is any risk of delay, consider whether Brulus is willing to waive the condition under Section 7.2 (which would require Transaction Committee approval under Board Consent § 9.2) or whether to push the Closing Date.
- Request that Seller provide a copy of the Ridgefold lease's change-of-control provision to confirm the scope of the consent (e.g., whether it covers only the stock sale or also any subsequent pledge of the Shares to Harborline under the Credit Agreement joinder).

---

### Issue 5: Fundamental Representations Are Narrow; Key Reps Subject to Cap and Deductible

**Where it appears:**
- Disclosure Schedule, Section 1.1 (disclosure_schedule.md, p. 1): Designates only Sections 4.1 (Organization) and 4.2 (Authority) as Fundamental Representations.
- SPA Section 9.5(a) (stock_purchase_agreement.md, p. 11): Cap of 10% of Purchase Price ($8,640,000); Deductible of $648,000.
- SPA Section 9.5(b) (stock_purchase_agreement.md, p. 11): Cap and deductible do not apply to Fraud, Fundamental Representations, or Section 4.17 (Taxes).

**Why it matters:**
The representations most likely to generate post-Closing claims in a school bus acquisition—Financial Statements (4.6), Litigation (4.8), Material Contracts (4.9), Real Property (4.10), Vehicle Safety (4.11), Environmental (4.13), Pupil Transportation Aid (4.14), and Employees (4.15)—are all non-Fundamental. Any inaccuracy in these reps is subject to the $648,000 deductible and the $8.64M cap. For a company with $20M in state aid claims, a 164-bus fleet, and two owned properties, the cap may be insufficient if multiple issues surface simultaneously.

**Recommended fix:**
- Consider whether to negotiate additional reps into the Fundamental category (e.g., 4.6 Financial Statements and 4.14 Pupil Transportation Aid). This will likely require a corresponding increase in the Indemnity Escrow Amount.
- If Seller resists expanding Fundamental Reps, consider increasing the Indemnity Escrow Amount from $4.32M (5% of Purchase Price) to 7–10% to better align the escrow with the cap.
- At minimum, ensure the client understands that the first $648,000 of any non-Fundamental rep breach is its loss, and that aggregate recoveries for non-Fundamental breaches are capped at $8.64M.

---

### Issue 6: Customer Contract Expirations Create Near-Term Revenue Risk

**Where it appears:**
- Disclosure Schedule, Schedule 4.9(A) (disclosure_schedule.md, p. 2): Canal Fork Exempted Village School District contract runs through June 30, 2027; Mid-Ohio Educational Service Center contract runs through June 30, 2027.
- SPA Section 4.9(b) (stock_purchase_agreement.md, p. 5): Represents that no customer has given notice of intent to terminate, not renew, or materially reduce scope since January 1, 2025.

**Why it matters:**
Two Material Contracts expire approximately 5.5 months after the target Closing Date. The Canal Fork contract generated $659,900 in FY2026 aid funding, and the Mid-Ohio ESC contract covers special-needs transportation (a higher-margin service). If either district decides not to renew or rebids, the Company loses revenue in the first school year of Brulus's ownership. The Section 4.9(b) representation only covers notices received since January 1, 2025—it does not prevent a district from deciding not to renew in 2027.

**Recommended fix:**
- Request that Seller use commercially reasonable efforts (under Section 6.3) to begin renewal discussions with Canal Fork and Mid-Ohio ESC before Closing, or at minimum to confirm that no rebid is planned.
- Add a specific covenant in the SPA (or a side letter) requiring Seller to notify Brulus immediately if any customer signals non-renewal intent before Closing.
- Model the financial impact of losing one or both contracts in the integration plan and confirm that the Purchase Price reflects this risk.

---

## MODERATE-PRIORITY ISSUES

### Issue 7: TSA Migration Assistance May Be Insufficient

**Where it appears:**
- TSA Section 11.2 (transition_services_agreement.md, p. 4): "Provider shall provide up to 80 hours of Migration assistance per Service without additional charge."
- TSA Schedule A (transition_services_agreement.md, p. 5): Four Services (A-1 through A-4), totaling 320 hours of included migration assistance.
- TSA Section 2.1 (transition_services_agreement.md, p. 1): Term is 9 months.

**Why it matters:**
Migrating dispatch/routing, payroll for 314 employees, fuel-card administration, and depot maintenance for 164 buses in 9 months—using only 320 hours of included Provider assistance—is aggressive. The school calendar compounds the problem: the term runs from approximately January 7, 2027 to October 7, 2027, meaning the Migration must be substantially complete before the 2027–2028 school year begins in August. Additional migration hours are billed at $145/hour (technical/payroll) and $110/hour (maintenance) per Schedule A.

**Recommended fix:**
- In the Migration plan (due within 45 days after Closing per TSA § 11.1), negotiate a realistic timeline that accounts for the school calendar and identify which Services can be migrated during summer break (June–August) versus which must be completed during the school year.
- Request that the 80-hour allocation per Service be increased, or that the hourly rates for additional assistance be capped.
- Confirm that Brulus has identified replacement vendors for dispatch software, payroll, and fuel cards before the end of the TSA term.

---

### Issue 8: Harmon v. Pinewick – Reservation of Rights

**Where it appears:**
- Disclosure Schedule, Schedule 4.8(A)(1) (disclosure_schedule.md, p. 1): "The claim has been tendered to and accepted by the Company's general liability carrier under a reservation of rights. The ad damnum is $350,000."

**Why it matters:**
A reservation of rights means the insurer (Great Plains Mutual Casualty, per Schedule 4.18) preserves the right to later deny coverage. If the insurer ultimately denies the claim, the Company (now owned by Brulus) would be liable for the full $350,000 less the $25,000 deductible already paid. The claim involves a student-on-student altercation, which could implicate the sexual abuse and molestation policy (Ironclad Specialty, $1M limit, $50,000 deductible) if the allegations evolve. The SPA's indemnity for this claim would be subject to the 12-month survival period and the $648,000 deductible (since Section 4.8 is not a Fundamental Rep).

**Recommended fix:**
- Request a status update from the insurer on the reservation of rights before Closing.
- Confirm that Brulus's post-Closing insurance program will pick up this claim (i.e., that the new general liability policy will cover pre-Closing acts, or that the claim will be handled under the old policy through the TSA period).
- If the reservation of rights is likely to mature into a denial, consider negotiating a specific indemnity from Seller for this claim outside the general cap/deductible structure.

---

### Issue 9: Fleet Age and Near-Term Capital Expenditure Pressure

**Where it appears:**
- Disclosure Schedule, Schedule 4.11 (disclosure_schedule.md, p. 3): 22 buses are 2016 model year; 26 are 2017 model year. Total fleet: 164 buses.
- Disclosure Schedule, Schedule 4.9(C)(4) (disclosure_schedule.md, p. 2): School Bus Purchase Agreement for six 2027 Blue Bird Vision buses, delivery July 2027, $912,000 total, $45,600 deposit paid.
- SPA Section 6.1(f) (stock_purchase_agreement.md, p. 8): Prohibits capital expenditures over $500,000 pre-Closing "other than as set forth in the capital budget made available to Buyer."

**Why it matters:**
48 buses (29% of the fleet) are 10–11 years old at Closing. School buses in Ohio typically operate 12–15 years before replacement. The six-bus purchase order (delivery July 2027) addresses only a small fraction of the impending replacement need. Brulus should expect to replace 30–50 buses in the 12–24 months following Closing, at an estimated $150,000–$155,000 per bus (based on the $912,000 / 6-bus price), implying $4.5M–$7.75M in capex. This should be reflected in the integration plan and the credit facility sizing.

**Recommended fix:**
- Confirm the capital budget referenced in Section 6.1(f) and ensure it is consistent with the six-bus purchase order.
- Model the 3-year fleet replacement schedule and confirm that the Harborline credit facility (or a supplemental facility) can accommodate the capex.
- Verify that the 2016–2017 buses have passed their most recent Ohio State Highway Patrol inspection (per SPA § 4.11(b)) and that no safety-related defects are noted in the inspection records.

---

### Issue 10: Insurance Transition – Certificates of Insurance for School Districts

**Where it appears:**
- Closing Logistics Email Thread, Message 7 (closing_logistics_email_thread.md, p. 4): "Tarrant & Wiles has also asked for the name of Brulus's broker so that the two can coordinate certificates of insurance for the school district customers. Several of the customer contracts require updated certificates naming the district as additional insured within a set number of days after any change in coverage."

**Why it matters:**
If the customer contracts require updated certificates of insurance within a fixed window (e.g., 30 days) after a change in coverage, and the binders or certificates are delayed, the Company could be in technical breach of those contracts. For a school bus operator, this could trigger a customer's right to terminate or withhold payment.

**Recommended fix:**
- Confirm the specific deadline in each Material Customer Contract for delivering updated certificates of insurance.
- Ensure Brulus's broker issues the certificates (naming each district as additional insured) no later than the contractual deadline, which should be well within the first 30 days post-Closing.
- Add this to the post-Closing checklist with a specific owner and deadline.

---

## LOWER-PRIORITY / HOUSEKEEPING ITEMS

### Issue 11: Governing Law Split Between SPA and TSA

**Where it appears:**
- SPA Section 11.7 (stock_purchase_agreement.md, p. 12): Delaware law; exclusive jurisdiction in Delaware Court of Chancery.
- TSA Section 12.1 (transition_services_agreement.md, p. 4): Ohio law; exclusive jurisdiction in Franklin County, Ohio state courts.

**Why it matters:**
If a dispute arises that implicates both the SPA and the TSA (e.g., a claim that a transition service failure caused a rep breach), the parties could face forum and choice-of-law conflicts. SPA Section 11.10 provides that the TSA "shall control as to the Services," which helps, but the split-law structure adds complexity.

**Recommended fix:**
No immediate action required, but be aware of this structure when advising on any post-Closing dispute. If a dispute arises, analyze whether it is properly characterized as a "Services" issue (TSA/Ohio) or a rep/covenant issue (SPA/Delaware).

---

### Issue 12: "Knowledge of Seller" Defined Narrowly

**Where it appears:**
- SPA Section 1.1 (stock_purchase_agreement.md, p. 2): "the actual knowledge of the Chief Executive Officer, the Chief Financial Officer, the Vice President of Operations and the Director of Fleet Maintenance of the Company, in each case after reasonable inquiry of their direct reports."

**Why it matters:**
Only four individuals' knowledge is imputed to Seller. If, for example, a depot-level manager knew about a recurring maintenance issue or a driver qualification problem but did not report it up to the four named individuals, Seller would not be deemed to have knowledge. This narrows the scope of knowledge-qualified reps (e.g., Sections 4.8, 4.9(b), 4.13(e), 4.14(c), 4.15(b)).

**Recommended fix:**
This is a standard (if Seller-favorable) definition. No amendment is likely to be accepted at this stage. Ensure the client understands the limitation when assessing the reliability of knowledge-qualified representations.

---

### Issue 13: UST Pollution Legal Liability Policy Expiration

**Where it appears:**
- Disclosure Schedule, Schedule 4.13(B)(1) (disclosure_schedule.md, p. 3): Two 12,000-gallon USTs at Groveport, Facility ID 25003417.
- Disclosure Schedule, Schedule 4.18(A) (disclosure_schedule.md, p. 4): Pollution legal liability policy (Hartwell Environmental Insurance Co., Policy No. PLL-55091) expires September 1, 2027.
- Groveport Environmental Summary, Section 6.1 (groveport_depot_environmental_summary.md, p. 3): "Financial responsibility for the tanks is maintained through the Company's pollution legal liability policy with Hartwell Environmental Insurance Co., Policy No. PLL-55091, which expires September 1, 2027."

**Why it matters:**
BUSTR requires continuous financial responsibility for registered USTs. If the policy lapses or is not renewed, the Company could be in regulatory non-compliance, potentially triggering enforcement action or requiring the tanks to be taken out of service.

**Recommended fix:**
Add to the post-Closing checklist: renew or replace the Hartwell PLL policy before September 1, 2027, and confirm that the new policy satisfies BUSTR financial responsibility requirements. The Phase I ESA recommendations (Section 11.2(a)) also call for this.

---

### Issue 14: Post-Closing Joinder and Lien Perfection Timing

**Where it appears:**
- Buyer Board Consent, Section 5.3 (buyer_board_consent.md, p. 3): Authorizes Company joinder as guarantor and grantor under the Credit Agreement, and pledge of the Shares.
- Closing Logistics Email Thread, Message 8 (closing_logistics_email_thread.md, p. 5): "our Credit Agreement requires the Company to join as a guarantor and grantor within the period stated in the agreement after Closing. Harborline will also want notations of lien on the certificates of title for the Company's owned vehicles once Fifth Meridian's notations are released."

**Why it matters:**
The Credit Agreement presumably specifies a deadline for the Company's joinder (commonly 30–60 days post-Closing). If Fifth Meridian's lien releases are delayed, Harborline cannot perfect its notations of lien on the vehicle titles, which could put Brulus in default under the Credit Agreement.

**Recommended fix:**
- Confirm the joinder deadline in the Credit Agreement and calendar it.
- Ensure Fifth Meridian's payoff letter commits to a specific date for delivering lien releases (the email thread suggests "promptly after receipt of the payoff amount"—get a firm date).
- Sequence the post-Closing title work so that Harborline's notations are filed with the Ohio BMV within the Credit Agreement deadline.

---

## PRIORITY SUMMARY AND RECOMMENDED NEXT STEPS

| Priority | Issue | Action Needed | Owner | Deadline |
|----------|-------|---------------|-------|----------|
| 1 | Westbrook consent missing from Schedule 4.5 and closing checklist | Confirm status; add to Schedule 4.5 by amendment; track as closing condition | Seller's counsel / Brulus legal | Before Dec 22 call |
| 2 | Aid Recoupment Losses 12-month tail vs. 3-year audit window | Negotiate amendment to § 9.2(c) or increased escrow | Brulus legal | Before Closing |
| 3 | TSA § 8.2 / § 9.3 risk allocation | Negotiate amendment or confirm insurance coverage absorbs the gap | Brulus legal / CFO | Before TSA execution |
| 4 | Ridgefold consent pending | Confirm delivery date; do not close without it | Seller's counsel | Before Jan 7 |
| 5 | Fundamental Reps narrow / cap and deductible | Assess whether to negotiate; at minimum brief client on exposure | Brulus legal | Before Closing |
| 6 | Canal Fork / Mid-Ohio ESC contract expirations | Request renewal status; model revenue impact | Brulus ops / legal | Before Closing |

I am available to discuss any of these items or to draft the amendment language for Issues 1–3 at your direction.