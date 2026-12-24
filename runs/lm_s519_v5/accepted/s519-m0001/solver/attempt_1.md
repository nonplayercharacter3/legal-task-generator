# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Stonur Interactive Holdings, Inc. – Review of Deal Documents for Lanterncrow Games Acquisition; Identification of Issues

---

I have reviewed all eight documents in the matter folder. Below are the issues I identified, ordered roughly by severity to Stonur. For each, I cite the relevant document and section, explain why it matters, and recommend a fix.

---

## Issue 1: Survival Period for Non-Fundamental Representations Is Effectively ~5 Months, Not 12

**Documents and Sections:**
- SPA § 9.1 (Survival): non-fundamental reps survive "until the earlier of (i) the date that is twelve (12) months after the Closing Date and (ii) the Final Payment Date."
- SPA § 1.1 (Definitions): "Final Payment Date" means "the stated maturity date of the Seller Note or, if earlier, the date on which the Seller Note is paid in full."
- Seller Note § 2.1 (Maturity Date): the Note matures 150 days after the Issue Date (September 30, 2026), i.e., approximately **February 27, 2027**.

**Why It Matters to Stonur:**
The Closing Date is September 30, 2026. The 12-month survival anniversary would be September 30, 2027. But the Final Payment Date (the Note's maturity) is approximately February 27, 2027—only about **5 months** after closing. Because § 9.1 uses the *earlier* of the two dates, virtually all non-fundamental, non-tax representations (financial statements, material contracts, IP ownership, data privacy, employment matters, compliance with laws, etc.) expire in ~5 months. This is dramatically shorter than the 12-month survival the LOI contemplated (LOI ¶ 4.4: "The representations and warranties would survive the Closing for periods to be agreed in the Purchase Agreement").

The practical effect is that Stonur has only until late February 2027 to discover and assert indemnification claims for most breaches. Given that the Company's interim financial statements are as of June 30, 2026 (SPA § 3.6) and that the first full post-closing audit cycle will not be complete until well after February 2027, Stonur may lose the ability to recover for financial statement inaccuracies, undisclosed liabilities, or IP defects before it can even identify them.

This issue is compounded by the fact that Stonur's primary enforcement mechanism—setoff against the Seller Note (SPA § 9.8)—becomes unavailable once the Note is paid in full at maturity. After February 27, 2027, Stonur would have no security for any indemnification claim and, for most reps, no claim at all.

**Recommended Fix:**
Amend SPA § 9.1 to decouple the survival period from the Final Payment Date. The survival for non-fundamental reps should be a fixed 12 months after the Closing Date (or such longer period as is customary), regardless of when the Seller Note is paid. Alternatively, if the parties intend the Note's maturity to cap survival, the Note's maturity should be extended to at least 12 months after closing. In either case, the setoff right in § 9.8 should be preserved for the full survival period, which may require a holdback or escrow mechanism if the Note is to be paid before survival expires.

---

## Issue 2: Intellectual Property Representations Are Not Designated as Fundamental Representations

**Documents and Sections:**
- LOI ¶ 4.2: "The organization, authority, capitalization **and intellectual property** representations would be designated as 'fundamental representations' in the Purchase Agreement… Buyer regards the intellectual property representations as central to its valuation of the Company."
- SPA § 1.1 (Definitions): "Fundamental Representations" means those "designated as such in Part F of the Disclosure Schedule."
- Disclosure Schedule, Part F (§ 24.1): Only Sections 3.1 (Organization), 3.2 (Authority), and 3.3 (Capitalization) are designated. Section 3.14 (Intellectual Property) is **not** included.

**Why It Matters to Stonur:**
The LOI explicitly identifies the IP representations as fundamental and "central to [Stonur's] valuation." The SPA and Disclosure Schedule omit them. The consequences are significant:

1. **Cap:** Breach of a Fundamental Representation is subject to a cap equal to the full Purchase Price ($84 million) (SPA § 9.5(c)). Breach of a non-fundamental rep is subject to the 10% cap ($8.4 million) (SPA § 9.5(b)). If the Company's IP is defective (e.g., a missing contributor assignment, an open-source contamination issue, or a title defect in "Ashfall Requiem"), Stonur's maximum recovery is $8.4 million rather than $84 million.
2. **Deductible:** The $420,000 deductible does not apply to Fundamental Representations (SPA § 9.5(a)) but does apply to general reps.
3. **Survival:** Fundamental Representations survive until 60 days after expiration of the applicable statute of limitations (SPA § 9.1). General reps survive only ~5 months (see Issue 1). IP defects (e.g., a latent open-source license violation or a missing assignment from a former contractor) may not surface for years.

**Recommended Fix:**
Amend Part F of the Disclosure Schedule to add Section 3.14 (Intellectual Property) to the list of Fundamental Representations, consistent with the LOI. If Seller resists, at minimum ensure that the IP survival period is extended to match the statute of limitations (as is done for Fundamental Reps and tax reps), and that the cap for IP claims is raised above the general 10% cap.

---

## Issue 3: Engine License Agreement Change-of-Control Consent Is Not a Required Consent

**Documents and Sections:**
- Disclosure Schedule § 6.1: The Engine License Agreement (Pyrewind Engine Technologies Ltd.) provides that "any change of control of the Company… shall be deemed an assignment requiring Licensor's prior written consent," and that "any purported assignment made without that consent is void, and Licensor may terminate the Engine License Agreement on sixty (60) days' written notice." The Disclosure Schedule confirms: "The sale of the Shares to Buyer under the Agreement will constitute a change of control."
- SPA Annex B (Required Consents): Lists only the Office Lease landlord consent. The Engine License Agreement consent is **not** included.
- SPA § 6.2(c): Receipt of each Required Consent is a condition to Buyer's closing obligation.
- SPA § 5.4: Seller's covenant to obtain Required Consents applies only to consents listed in Annex B.

**Why It Matters to Stonur:**
The Engine License Agreement is the license for the game engine used to develop and operate "Ashfall Requiem" and "Project Emberlight" (Disclosure Schedule §§ 6.1, 10.2(a)). It is arguably the single most critical third-party contract in the deal. Because its consent is not in Annex B:

1. It is **not a condition to closing**—Stonur could close without it.
2. Seller has **no affirmative covenant** under § 5.4 to obtain it before closing.
3. If Pyrewind terminates the license post-closing (it has the right to do so on 60 days' notice for an unauthorized assignment), Stonur would have a claim under the reps and warranties (specifically § 3.5, as qualified by the Disclosure Schedule), but only subject to the 10% cap and the ~5-month survival period (Issues 1 and 2).
4. The Engine License Agreement is a Material Contract (listed in Disclosure Schedule § 10.1(a) and § 10.2(a)), so the rep in § 3.9(b) that it is "in full force and effect" is subject to the same limitations.

In short, Stonur is paying $84 million for a company whose core development tool could be pulled out from under it 60 days after closing, with limited recourse.

**Recommended Fix:**
Add the Pyrewind Engine License Agreement consent to Annex B as a Required Consent, making it a condition to closing under § 6.2(c) and triggering Seller's § 5.4 covenant to use "reasonable best efforts" to obtain it. If Pyrewind's consent cannot be obtained before closing, the parties should negotiate a specific condition or a price adjustment. At a minimum, the Engine License Agreement should be treated as a Fundamental Contract whose breach carries enhanced indemnification.

---

## Issue 4: TSA Extension Notice Was Delivered Four Days Late

**Documents and Sections:**
- TSA § 3.2 (Extension): "The Company may extend the term… by delivering written notice of extension to Provider **no later than forty-five (45) days prior to the expiration of the Initial Service Term**."
- TSA § 3.1: Initial Service Term = 120 days after the Closing Date (September 30, 2026), expiring **January 28, 2027**.
- 45 days before January 28, 2027 = **December 14, 2026**.
- TSA Extension Notice Letter: Dated **December 18, 2026**, sent via e-mail (PDF) and overnight courier.

**Why It Matters to Stonur:**
The extension notice was delivered 4 days after the contractual deadline. Under a strict reading of § 3.2, the Company (now owned by Stonur) failed to satisfy the condition precedent to the extension. If the extension is invalid:

1. The Backend Hosting Services and Platform Certification Services terminate on January 28, 2027.
2. The termination coincides with the holiday period and Q1 2027 seasonal live events for "Ashfall Requiem" (as the Extension Notice Letter itself acknowledges in § 3.3).
3. The live game servers, player account services, content delivery, and certification pipeline would all lapse, potentially causing a global outage.
4. Provider could argue it is released from its obligations and need not maintain infrastructure, personnel, or vendor arrangements through the Extension Term.

Even if Provider acquiesces (the letter requests acknowledgment under § 9.1), the late notice weakens Stonur's position if a dispute arises. Provider could later claim the extension was not validly exercised and that it is entitled to different terms or no obligation to continue services.

**Recommended Fix:**
Immediately obtain Provider's written acknowledgment of the extension (as requested in the letter's § 9.1) and, if possible, a ratification or waiver of the 4-day delay. Going forward, implement an internal calendar system for all contractual notice deadlines under the TSA and other Ancillary Agreements. If Provider refuses to acknowledge, consider whether Provider's continued performance (accepting invoices, continuing to provide services) constitutes a waiver of the timing requirement under Delaware law.

---

## Issue 5: Seller Note Is Governed by California Law with Los Angeles Jurisdiction, Inconsistent with the SPA

**Documents and Sections:**
- Seller Note § 9.1: "governed by and construed in accordance with the laws of the State of **California**."
- Seller Note § 9.2: Exclusive jurisdiction in "state or federal courts located in **Los Angeles County, California**."
- SPA § 11.9: Governed by Delaware law; exclusive jurisdiction in the Delaware Court of Chancery (or Superior Court / D. Del.).
- SPA § 11.12 (Order of Precedence): "In the event of any conflict between the provisions of this Agreement and the provisions of any Ancillary Agreement… the Ancillary Agreement shall control as to matters arising under it."

**Why It Matters to Stonur:**
The Seller Note is the primary security for Stonur's indemnification claims (via the setoff right in SPA § 9.8). A dispute over setoff, withholding, or the Note's terms could implicate both Delaware law (SPA) and California law (Note). The split creates:

1. **Forum uncertainty:** If Seller sues in California to enforce the Note (e.g., challenging a setoff), and Stonur counterclaims in Delaware under the SPA, the parties could be litigating in two forums simultaneously.
2. **Substantive law differences:** California and Delaware may interpret setoff rights, subordination provisions, or default standards differently.
3. **Practical burden:** Stonur (headquartered in Seattle) would need to defend in Los Angeles for Note-related disputes, in addition to Delaware for SPA disputes.

This appears to be a drafting error. The LOI (¶ 16) specifies Delaware governing law for the LOI's binding provisions, and the SPA, TSA, KEA, and NDA are all governed by Delaware law. The Seller Note is the outlier.

**Recommended Fix:**
Amend Seller Note §§ 9.1 and 9.2 to conform to the SPA: Delaware governing law and exclusive jurisdiction in the Delaware Court of Chancery (with fallback to the Superior Court or D. Del.). If the California forum was intentional (e.g., to accommodate the Senior Lenders' agent), the SPA should be amended to carve out Note disputes from its jurisdiction clause and to add a coordination mechanism (e.g., a requirement that setoff disputes be resolved in the SPA's forum).

---

## Issue 6: No Working Capital Adjustment Mechanism

**Documents and Sections:**
- LOI ¶ 2.3: "Buyer reserves the right to propose a customary working capital mechanism if confirmatory diligence shows that the Company's working capital fluctuates materially from period to period."
- SPA: Contains no working capital target, no post-closing adjustment, and no mechanism to address a discrepancy between the working capital assumed in the Purchase Price and the working capital actually delivered at closing.

**Why It Matters to Stonur:**
The LOI states the Purchase Price "assumes that the Company will deliver a normalized level of working capital at the Closing, sufficient to operate the business in the ordinary course." Without a working capital mechanism, if the Company closes with materially lower-than-expected working capital (e.g., due to a large payables balance, an inventory buildup, or a receivable that turns out to be uncollectible), Stonur has no contractual right to a purchase price adjustment. Its only recourse would be a claim under the financial statements rep (§ 3.6) or the undisclosed liabilities rep (§ 3.7), both subject to the cap, deductible, and shortened survival period (Issues 1 and 2).

For a live-service game company, working capital can fluctuate significantly with content release cycles, platform royalty payment timing, and seasonal revenue patterns.

**Recommended Fix:**
If the deal has not yet closed (though the documents suggest it has, with a September 30, 2026 Closing Date), this is a post-closing issue to monitor. If the deal is still pending, negotiate a working capital adjustment: define a target working capital (based on a trailing 12-month average or the interim financial statements), and provide for a dollar-for-dollar post-closing adjustment if actual working capital at closing deviates from the target by more than a de minimis threshold. If the deal has closed, assess whether the actual working capital at closing was consistent with the "normalized" level assumed in the LOI, and preserve any claims under § 3.6 or § 3.7 within the survival period.

---

## Issue 7: TSA Liability Cap Is Tied to Service Fees, Which Are Cost-Plus-Zero

**Documents and Sections:**
- TSA § 9.3 (Cap): "Each Party's aggregate liability under this Agreement will not exceed the **total Service Fees paid and payable** under this Agreement."
- TSA § 4.1 (Service Fees): Fees are "Provider's actual, documented cost of providing the Services, **without markup**."
- TSA Schedule A, Part 3 (Fee Methodology): Costs include third-party cloud charges, personnel fully-loaded cost, and platform fees—no profit margin.

**Why It Matters to Stonur:**
The TSA supports the live game servers, player accounts, and certification pipeline for "Ashfall Requiem," which has a global player base. If Provider's breach (e.g., a prolonged outage, a data security failure, or negligent decommissioning of infrastructure) causes significant harm to the Company—lost revenue, player churn, platform holder penalties—Stonur's recovery under the TSA is capped at the total service fees paid. For a cost-based arrangement with no markup, those fees may be relatively modest (e.g., a few hundred thousand dollars over 4–5 months of service), while the actual damages from a major outage could be many millions.

The exceptions to the cap (breach of data security/confidentiality, gross negligence/willful misconduct/fraud, indemnification obligations) help but are narrow. A simple failure to meet service levels (which is not gross negligence) would be subject to the cap.

**Recommended Fix:**
Negotiate a higher cap for the TSA—either a fixed dollar amount (e.g., 2–3x the expected annual service fees) or a cap tied to the Company's revenue from "Ashfall Requiem" during the Service Term. Alternatively, add service credits for missed SLAs (see Issue 8) that are not subject to the cap. At minimum, ensure that the cap does not apply to Provider's indemnification obligations under § 10 (which it currently does not, per § 9.3(d)), and that the § 10 indemnification is broad enough to cover third-party claims (e.g., from platform holders) resulting from a Provider-caused outage.

---

## Issue 8: No Service Credits or Liquidated Damages for SLA Failures

**Documents and Sections:**
- TSA § 5.2 (Service Levels): Provider must meet the availability and response targets in Schedule A, Part 1.6 (99.5% monthly availability; 15-minute response for severity 1 incidents).
- TSA § 5.2 (Remedy for Failure): "If Provider fails to meet an availability target in any calendar month, Provider will promptly investigate the root cause, deliver a written incident report to the Company within five (5) Business Days, and implement a corrective action plan."
- TSA Extension Notice Letter § 8.3: References a November 2026 matchmaking degradation incident and the corrective action plan delivered.

**Why It Matters to Stonur:**
The only consequence of missing a service level is an incident report and a corrective action plan. There are no service credits, no fee reductions, no liquidated damages, and no termination right for chronic SLA failures. For a live game with a global player base, even brief outages can result in player dissatisfaction, revenue loss, and reputational harm. The absence of financial consequences for underperformance reduces Provider's incentive to maintain the highest level of service.

The November 2026 incident (referenced in the Extension Notice Letter) suggests that SLA failures are not hypothetical.

**Recommended Fix:**
Amend the TSA to add a service credit schedule: for each month in which the 99.5% availability target is missed, the Company receives a credit equal to a percentage of that month's Service Fees (e.g., 5% for each 0.1% below target, capped at 50% of monthly fees). Add a termination right if availability falls below 99.0% for two consecutive months or 98.5% for any single month. These credits should be payable as a reduction of the next invoice and should not count toward the liability cap.

---

## Issue 9: D&O Insurance Coverage Ends at Closing With No Tail or Replacement Identified

**Documents and Sections:**
- Disclosure Schedule § 20.2: "The Company is an insured under Seller's directors' and officers' liability policy issued by Bridgemont Executive Risk Insurance Company, Policy No. DO-88213-26, for the policy period January 1, 2026 to January 1, 2027. **Coverage for the Company under that policy ends at the Closing**, subject to the run-off provisions of the policy."
- KEA § 5.4: Provides D&O coverage for Brenhaven under Parent's policy.
- SPA: Contains no representation, covenant, or condition addressing D&O tail coverage for the Company or its pre-closing directors and officers.

**Why It Matters to Stonur:**
At closing, the Company's existing D&O policy terminates. Brenhaven is covered under Parent's policy (KEA § 5.4), but other pre-closing directors and officers (including Maresa Quillfeather, who serves as a director per Disclosure Schedule § 21.3 and resigns at closing) may have no coverage for pre-closing acts. If a claim arises post-closing alleging misconduct by a pre-closing director or officer (e.g., related to the Company's financial reporting, employment practices, or business decisions before closing), the Company (now Stonur's subsidiary) could be exposed as the entity being sued, with no D&O insurance to respond.

The "run-off provisions" referenced in the Disclosure Schedule are not further described, and Stonur has no visibility into whether they provide adequate coverage or for what period.

**Recommended Fix:**
Before closing (or as a post-closing action item if closing has occurred), require Seller to purchase a "tail" policy (typically 6 years for public companies, but at minimum 3–5 years for a private company) under the existing D&O policy, at Seller's expense, covering all pre-closing directors and officers for acts or omissions occurring before the Closing Date. Alternatively, confirm that Parent's D&O policy provides "side-A" coverage for the Company and its pre-closing officers/directors for pre-closing acts, and obtain a certificate of insurance evidencing this.

---

## Issue 10: Key Employee Agreement Equity Award Is Subject to Committee Approval

**Documents and Sections:**
- KEA § 4.4: "Subject to approval by the compensation committee of Parent's board of directors, which Parent will seek at the committee's first regularly scheduled meeting after the Effective Date, Parent will grant Executive restricted stock units… with an aggregate grant-date value of $1,800,000."
- LOI ¶ 7.1: The KEA would contain "equity incentive participation in Buyer's long-term incentive plan" as a term.
- SPA § 6.2(f): Execution of the KEA is a condition to Buyer's closing obligation.

**Why It Matters to Stonur:**
The $1.8 million equity award is a key retention tool for Brenhaven, who is central to the Company's value (she is the studio head, the knowledge qualifier for Seller's reps, and the subject of the non-compete in the KEA). Making the award subject to committee approval introduces uncertainty:

1. If the committee does not approve (or approves a reduced award), Brenhaven may feel the deal terms have changed, increasing flight risk.
2. The SPA makes the KEA a closing condition but does not specifically condition closing on the equity award being granted. So Stonur could close, the committee could deny the award, and Brenhaven could resign (potentially for "Good Reason" under KEA § 6.4(d) if the denial constitutes a "material breach" of the KEA—though this is arguable).
3. The award is also the stated consideration for Brenhaven's restrictive covenants (KEA § 10.5). If the award is not granted, the covenants' enforceability could be challenged.

Since Stonur is the Parent and controls the committee, this is primarily an internal governance risk. But if Stonur's board has independent directors or if the committee has a different composition than Stonur's management expects, the outcome is not entirely within Stonur's control.

**Recommended Fix:**
Before the committee meeting, ensure that the award is pre-cleared by the board or that the committee's charter and Stonur's internal governance documents make the approval a formality. If the committee has discretion, document the business rationale for the award (retention of a key employee whose departure would materially impair the Company's value) to support approval. Alternatively, amend the KEA to make the award an unconditional obligation of Parent (with the committee's role being administrative rather than discretionary), or add a provision that if the award is not approved, Brenhaven is entitled to a cash payment of equivalent value.

---

## Issue 11: Interim Financial Statements Do Not Reflect Seller's Overhead Allocation

**Documents and Sections:**
- Disclosure Schedule § 7.2: "The Interim Financial Statements do not reflect the allocation of Seller's corporate overhead to the Company for the six-month period ended June 30, 2026, which Seller historically recorded at fiscal year-end. Seller has made available to Buyer in the Data Room a schedule of these allocations for fiscal years 2024 and 2025."
- SPA § 3.6: The Financial Statements "fairly present in all material respects the financial condition of the Company."

**Why It Matters to Stonur:**
The interim financial statements (the most recent financial data available at signing) overstate the Company's profitability because they exclude Seller's overhead allocation. The 2024 and 2025 audited financial statements presumably include this allocation (since it was "historically recorded at fiscal year-end"), but the interim statements do not. This means:

1. Stonur's analysis of the Company's run-rate earnings based on the interim statements is optimistic.
2. If the overhead allocation is material (e.g., $1–2 million annually for shared services like email, HR, payroll—see Disclosure Schedule § 12.2), the Company's true standalone profitability is lower than the interim statements suggest.
3. Post-closing, the Company will bear its own standalone costs (or Buyer's overhead allocation, if any), which may differ from Seller's historical allocation.

The Disclosure Schedule discloses this, so it is not a rep breach. But Stonur should ensure its valuation and post-closing budgeting account for the overhead that will no longer be absorbed by Seller.

**Recommended Fix:**
Quantify the overhead allocation using the schedule in the Data Room and adjust Stonur's post-closing financial model accordingly. If the allocation is material (e.g., exceeds the $420,000 deductible), consider whether the Purchase Price should have been adjusted. Post-closing, ensure the Company's standalone cost structure is accurately reflected in budgeting and that any cost savings from eliminating Seller's overhead are captured.

---

## Issue 12: Employee Benefits Gap Between December 31, 2026 and Buyer's Plan Effective Date

**Documents and Sections:**
- Disclosure Schedule § 18.2: "Company employees will continue to participate in those plans [Seller's master health, dental, vision, life, and disability policies] through **December 31, 2026** under the terms of the master policies, after which coverage will be provided under plans maintained by Buyer or the Company."
- SPA § 10.1: Buyer must maintain base salary/wage for 12 months post-closing but says nothing about benefits continuity.
- KEA § 5.1: Brenhaven is eligible for Parent's benefit plans "as in effect from time to time."

**Why It Matters to Stonur:**
There is a potential coverage gap starting January 1, 2027. If Buyer/Company has not put its own benefit plans in place by that date, all Company employees (not just Brenhaven) would lose health, dental, vision, life, and disability coverage. This creates:

1. Employee retention risk—losing health coverage on January 1 is a significant detriment.
2. Potential breach of the SPA § 10.1 covenant if the loss of benefits is argued to make the overall compensation package "less favorable" (though § 10.1 is limited to "base salary or hourly wage rate").
3. Morale and productivity impact during a critical post-closing integration period.

**Recommended Fix:**
Confirm that Buyer/Company has benefit plans in place (or has arranged for a bridge) effective January 1, 2027. If not, negotiate with the insurers (Lone Star Mutual, Bridgemont Life) to extend the master policy coverage for the Company employees beyond December 31, 2026, at Seller's or the Company's expense. Document the transition plan and communicate it to employees well in advance of year-end.

---

## Issue 13: "Knowledge of Seller" Is Defined by Individuals Who Will Be Stonur's Employees Post-Closing

**Documents and Sections:**
- SPA § 1.1: "Knowledge of Seller" means "the actual knowledge of **Odalys Brenhaven** and the Company's **Head of Finance** and **Head of Technology**, after reasonable inquiry of their direct reports."
- KEA: Brenhaven is employed by the Company (Stonur's subsidiary) post-closing.
- SPA § 9.1: Knowledge-qualified reps survive for ~5 months (see Issue 1).

**Why It Matters to Stonur:**
Post-closing, the individuals whose knowledge defines "Seller's Knowledge" are Stonur's own employees. If a dispute arises over whether Seller had "knowledge" of a matter (e.g., a threatened IP infringement, a data privacy issue, or a contract default), the knowledge witnesses are now on Stonur's side. This creates:

1. **Credibility issues:** Seller may argue that the knowledge qualifiers are now unenforceable or that the witnesses are adverse.
2. **Practical difficulty:** Stonur would be "proving" Seller's knowledge through its own employees, which is awkward and potentially subject to challenge.
3. **Limited window:** Given the ~5-month survival period (Issue 1), Stonur must act quickly to preserve evidence of what these individuals knew before their employment relationship with the Company changes the dynamic.

**Recommended Fix:**
Before the survival period expires, conduct internal interviews with Brenhaven, the Head of Finance, and the Head of Technology to document their knowledge of all material matters (pending litigation, IP issues, contract compliance, data privacy, etc.). Preserve all relevant communications. If a claim is identified, assert it in writing within the survival period to preserve it under SPA § 9.1 (the last sentence: "Any claim asserted in good faith… before the expiration of the applicable survival period shall not thereafter be barred").

---

## Summary Table

| # | Issue | Primary Document(s) | Severity |
|---|-------|---------------------|----------|
| 1 | Survival period effectively ~5 months | SPA §§ 9.1, 1.1; Seller Note § 2.1 | **Critical** |
| 2 | IP reps not Fundamental | SPA § 1.1; Disclosure Schedule Part F; LOI ¶ 4.2 | **Critical** |
| 3 | Engine License consent not a Required Consent | SPA Annex B; Disclosure Schedule § 6.1 | **Critical** |
| 4 | TSA extension notice 4 days late | TSA § 3.2; Extension Notice Letter | **High** |
| 5 | Seller Note governed by CA law / LA forum | Seller Note §§ 9.1–9.2; SPA § 11.9 | **High** |
| 6 | No working capital adjustment | LOI ¶ 2.3; SPA (absent) | **Medium** |
| 7 | TSA liability cap = service fees (no markup) | TSA §§ 9.3, 4.1 | **Medium** |
| 8 | No service credits for SLA failures | TSA § 5.2; Schedule A Part 1.6 | **Medium** |
| 9 | D&O coverage gap at closing | Disclosure Schedule § 20.2 | **Medium** |
| 10 | KEA equity award subject to committee approval | KEA § 4.4 | **Low-Medium** |
| 11 | Interim financials exclude overhead | Disclosure Schedule § 7.2 | **Low-Medium** |
| 12 | Employee benefits gap after 12/31/26 | Disclosure Schedule § 18.2 | **Low-Medium** |
| 13 | Knowledge qualifiers are now Stonur's employees | SPA § 1.1 | **Low** (but time-sensitive) |

---

I am available to discuss any of these items in more detail or to begin drafting amendment language for the most critical issues (1–4).