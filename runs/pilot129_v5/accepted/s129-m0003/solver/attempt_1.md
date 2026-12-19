# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Glovousk Cold Chain Holdings, LLC – Arcticline Reefer Transport Acquisition: Issue Identification and Recommended Fixes

---

## URGENT ITEMS

### Issue 1: Transition Services Agreement – Recipient Indemnifies Provider for Provider's Own Negligence

**Document:** Transition Services Agreement, Section 9.2

**What it says:** Recipient (Glovousk) shall indemnify Provider (Mudeis Shared Services) against "any claim by any customer of Recipient or the Company for loss of, damage to, spoilage of or diminution in value of any cargo or stored product resulting from a temperature excursion, **including Losses arising from the negligence of Provider**."

**Why it matters:** This provision inverts the normal allocation of risk. If Provider's temperature monitoring desk fails to acknowledge a critical alarm within the 10-minute SLA (Schedule A, Service A-2), and a pharmaceutical shipment is spoiled as a result, the customer's claim against the Company is effectively Provider's fault—but the TSA requires Glovousk to indemnify Provider for it. Combined with the TSA's low liability cap (Issue 2 below), Glovousk bears nearly all cargo-spoilage risk during the transition period with no meaningful recourse against Provider. For a business handling pharmaceutical and life-sciences shipments, single-incident cargo claims can easily exceed $1 million.

**Recommended fix:** Amend Section 9.2 to exclude from Recipient's indemnity any Losses "to the extent arising from or attributable to the negligence, gross negligence, willful misconduct, or breach of this Agreement by Provider or its subcontractors." If Provider resists, at minimum exclude gross negligence and willful misconduct. This should be raised immediately given that the extended TSA period runs through November 27, 2026 and the risk is active now.

---

### Issue 2: Side Letter – Elimination of Fundamental Representation Exception from Indemnity Cap

**Document:** Post-Closing Side Letter, Section 3.1 (amending SPA Section 9.5(b))

**What it says:** The Side Letter amends and restates SPA Section 9.5(b) to read: "The limitation in Section 9.5(a) shall not apply to Losses arising from Fraud." The original provision also excluded breaches of Fundamental Representations (Organization, Authority, Capitalization, Title to Shares, Brokers) from the $6,200,000 cap.

**Why it matters:** If it were later discovered that Seller did not have clean title to the Shares (SPA § 4.4), or that the capitalization was misstated (§ 4.3), Glovousk's recovery would now be capped at $6.2 million—the same amount as the escrow. Because the escrow is released 180 days post-closing (August 26, 2026), any Fundamental Rep claim arising after that date would require pursuing Seller directly, with recovery limited to $6.2 million regardless of actual loss. In a $62 million transaction, a title defect could theoretically cost far more.

**Recommended fix:** This amendment is already executed. The practical mitigation is to (a) ensure the stock certificates, stock powers, and Secretary's certificate (SPA § 3.2(a), (h)) are properly recorded in the Company's stock ledger and that the New Jersey good standing certificate (delivered February 23, 2026 per Closing Certificate Annex A) is archived; and (b) confirm that no post-closing discovery of a title or capitalization defect would exceed the cap in any realistic scenario. If a defect is identified before the escrow release, file a Claim Notice immediately to preserve the escrow as the source of recovery. Going forward, in any renegotiation or amendment, seek to restore the Fundamental Rep exception.

---

### Issue 3: Buyer Notice of Disagreement Delivered 4 Days Late – No Explicit Waiver

**Document:** Post-Closing Side Letter, Recitals B and C; Section 4.1; SPA Section 2.4(b)

**What it says:** The Closing Statement was delivered by email at 10:14 a.m. ET on March 16, 2026 (a Monday, before the 5:00 p.m. cutoff, so deemed received that day under SPA § 11.2). SPA § 2.4(b) requires a Notice of Disagreement "within 45 days after receipt." Day 45 is April 30, 2026. Buyer delivered its notice on May 4, 2026—four days late. Side Letter § 4.1 confirms both dates but does not state that Seller waives any objection to timeliness.

**Why it matters:** SPA § 2.4(c) provides that if Buyer does not deliver a timely Notice of Disagreement, "the Closing Statement and the calculations in it shall be final and binding on the parties." Seller could argue the notice was untimely and that its (presumably higher) Closing Net Working Capital figure is final, denying Glovousk the purchase price adjustment it is disputing. The disputed items (Side Letter § 4.2) include receivables over 90 days old, inadequate cargo claim reserves, and equipment maintenance accruals—potentially material dollar amounts.

**Mitigating factors:** Seller has confirmed the delivery date (Side Letter § 4.1), has agreed to provide working papers (§ 4.4), has agreed to meet with Buyer's finance team (§ 4.5), and has agreed to the Independent Accountant process (§ 4.6). Under New York law, this course of dealing may support a waiver or estoppel argument. But it is not airtight.

**Recommended fix:** Obtain a brief confirmatory writing from Seller (even an email exchange sufficient under the parties' notice provisions) stating that Seller does not object to the timeliness of the Buyer Notice and that the dispute resolution process under SPA § 2.4(d) proceeds as set forth in Side Letter Section 4. If Seller refuses, document the course of dealing meticulously and be prepared to raise waiver/estoppel as an affirmative defense if Seller later challenges timeliness.

---

### Issue 4: IP Assignment – Critical Third-Party API Subscriptions Held by Seller, Consent Required

**Document:** IP Assignment Agreement, Schedule C (rows 7 and 8); Section 4.2

**What it says:** Two commercially licensed components essential to FrostTrace operations are listed as "Commercial subscription held by Assignor":
- **Mapping and geocoding API** – used by FrostTrace Portal (real-time trailer location maps)
- **SMS and voice notification API** – used by FrostTrace Alarm Engine (critical alarm escalation to dispatchers, drivers, and customers)

Section 4.2 provides that if consent is required to assign these licenses, Assignor "shall use commercially reasonable efforts to obtain it promptly after the Closing," and until obtained, Assignor will "hold the benefit of that license for Assignee and pass through to Assignee the rights under it" only "to the extent permitted by the applicable license."

**Why it matters:** Without the SMS/voice API, the Alarm Engine cannot send the escalation calls that trigger the 15-minute first-escalation SLA (TSA Schedule A, Service A-2). Without the mapping API, the Portal cannot display real-time trailer locations. Both are operationally critical for a cold chain business serving pharmaceutical shippers. The "commercially reasonable efforts" standard is weak, and the pass-through is only as good as the underlying license permits. If the third-party licensors refuse consent or the licenses contain anti-assignment provisions that are not waivable, the Company could lose access to these services when the TSA ends (November 27, 2026) or even before if the licensor terminates for change of control.

**Recommended fix:** (1) Immediately confirm whether consent has been obtained for both subscriptions. (2) If not, require Seller to use its relationship with the licensors to secure written consent or novation before the TSA extension period ends. (3) Identify and budget for replacement APIs now so that the Migration Plan (due June 10, 2026 under Side Letter § 2.6) includes a parallel path for these services. (4) If the licenses are not assignable and consent is denied, treat this as a potential breach of SPA § 4.14 (IP representation) and § 4.23 (Sufficiency of Assets) and preserve the claim before the escrow release date.

---

### Issue 5: Risk Gap – Escrow Released Before TSA Services End

**Document:** Escrow Agreement, § 1.1 (Escrow Release Date = 180 days after Closing = August 26, 2026); Post-Closing Side Letter, § 2.1 and Annex 1 (all TSA services extended to nine months after Effective Date = November 27, 2026)

**What it says:** The $6.2 million escrow secures Seller's indemnification obligations under SPA Article IX. The Escrow Agent releases funds to Seller (less pending claims) within five Business Days after August 26, 2026. However, the TSA services—during which Provider has access to FrostTrace, hosts the WMS, and operates the 24/7 temperature monitoring desk—continue until November 27, 2026.

**Why it matters:** Between August 26 and November 27, 2026, if Provider's negligence causes a temperature excursion and cargo loss, Glovousk's remedies are: (a) a claim against Provider under TSA § 9.1, capped at approximately $700,000 (six months of service fees, per TSA § 9.4); and (b) potentially a claim against Seller under the SPA, but the escrow is gone and non-fundamental rep survival has expired (also 180 days). The TSA indemnity in § 9.2 actually requires Glovousk to indemnify Provider for cargo claims, including those caused by Provider's negligence (Issue 1). The net effect is that Glovousk is substantially self-insuring for cargo spoilage risk during the final three months of the transition with no meaningful recovery source.

**Recommended fix:** (1) Negotiate with Seller to either (a) extend the Escrow Release Date to 270 days (aligning with the extended TSA period plus a buffer), or (b) hold back a portion of the escrow (e.g., $2 million) until 30 days after the TSA services end. (2) Alternatively, require Provider to maintain a technology E&O insurance policy with a limit of at least $5 million during the Extension Period (TSA § 9.6 requires "customary" amounts, which may be insufficient—confirm the actual policy limits). (3) Ensure the Migration Plan (due June 10, 2026) front-loads the cut-over of the temperature monitoring services (A-1, A-2, A-5) to minimize the window of Provider-dependent risk.

---

## IMPORTANT ITEMS

### Issue 6: Short Survival Period for Non-Fundamental Representations

**Document:** SPA § 9.1(a); Escrow Agreement § 1.1

**What it says:** Non-fundamental, non-tax representations survive only until the Escrow Release Date (180 days after Closing = August 26, 2026). SPA § 9.1(c) bars any claim for which no Claim Notice is delivered before that date.

**Why it matters:** For a cold chain business handling pharmaceutical and life-sciences product, the following risks may not manifest within 180 days:
- Latent temperature excursion claims from pre-Closing loads (customer discovers spoilage upon use, not delivery)
- Regulatory audits (FDA, FMCSA) that look back 2+ years
- Environmental liabilities from refrigerant handling
- Employment misclassification claims (driver vs. independent contractor)
- Warranty claims on equipment that fail after initial use

The 180-day window is aggressive. The prior draft (December 2025) had the survival period as a blank "[●] months," suggesting this was negotiated down from a longer period.

**Recommended fix:** The SPA is executed and the 180-day period is running. Practical steps: (1) Complete all outstanding diligence before August 26, 2026, including reviewing the cargo claim register (SPA § 4.16(b)), temperature excursion logs (SPA § 4.13(c)), and any open regulatory correspondence. (2) If any potential claim is identified before the deadline, deliver a Claim Notice to Seller and a copy to the Escrow Agent (SPA § 9.4(a), (d); Escrow Agreement § 5.1) to preserve the claim. (3) For the Closing Statement dispute, ensure the Independent Accountant process is completed before August 26, 2026, or that a Claim Notice is delivered for any additional indemnity claims discovered during the working papers review (Side Letter § 4.4).

---

### Issue 7: TSA Liability Cap Is Inadequate for the Risk Profile

**Document:** Transition Services Agreement, § 9.4

**What it says:** Provider's aggregate liability under the TSA "shall not exceed the total Service Fees paid by Recipient to Provider under this Agreement during the six months immediately preceding the event giving rise to the claim."

**Why it matters:** Based on Schedule B fees, monthly service fees are approximately:
- A-1: $38/unit/month (assume ~200 active gateway units = ~$7,600)
- A-2: $62,000
- A-3: $41,500
- A-4: $9,500
- A-5: Included in A-1

Total: approximately $120,600/month. Six months: approximately $723,600.

A single spoiled pharmaceutical shipment can easily exceed $1–5 million. A WMS outage affecting multiple cold storage facilities could result in significant operational losses. The cap is less than 1.2% of the Purchase Price and may not cover a single major incident.

**Recommended fix:** (1) Negotiate a super-cap for Provider's negligence or willful misconduct (e.g., 3x the general cap or a fixed $5 million). (2) Confirm Provider's technology E&O and commercial general liability insurance limits (TSA § 9.6) and require certificates showing at least $5 million per occurrence. (3) If insurance limits are adequate, the cap is less concerning because the insurer backs the exposure—but confirm the policies name the Company as an additional insured.

---

### Issue 8: Knowledge Transfer Under IP Assignment Is Inadequate

**Document:** IP Assignment Agreement, § 3.3

**What it says:** Assignor shall make available employees with "material involvement in the development or maintenance of the FrostTrace Software" for "up to 80 hours in the aggregate" over 90 days post-Closing.

**Why it matters:** FrostTrace comprises seven major modules (Schedule A): Edge firmware, Cloud services, Alarm Engine, Portal, Compliance Reporter, Integration Adapters, and Documentation. It includes embedded firmware for telematics gateways, server-side time-series databases, rules-based excursion detection with customer-specific configurations, and validated compliance reporting for GxP environments. Eighty hours (roughly two weeks of full-time work) is insufficient for a complete knowledge transfer of a system this complexity, particularly if the Company's replacement platform team needs to understand alarm logic, calibration methods, and integration points.

Additionally, § 3.3 states: "Assignor is not required by this Section 3.3 to retain any particular employee." If the key developers leave Mudeis before the 90-day window closes, the knowledge transfer may be substantially less than 80 hours of useful engagement.

**Recommended fix:** (1) Request an extension of the knowledge transfer period to coincide with the Migration Plan timeline (through at least November 2026). (2) Require that the 80 hours include at minimum: a full architecture walkthrough, a session on the Alarm Engine's customer-specific configuration logic, a session on the Compliance Reporter's validation package, and a session on the Integration Adapters/EDI mappings. (3) If the TSA is extended, negotiate a corresponding extension of the knowledge transfer obligation, as the Service Provider will still be operating the system and the Company's team will still be learning it.

---

### Issue 9: Key Person Risk – CEO Employment

**Document:** Key Employee Agreement, §§ 2.2, 5.4, 5.5; SPA § 4.23

**What it says:** Renata Oyelaran-Vos is the Company's President and CEO (Key Employee Agreement § 3.1). Her employment is for a three-year initial term with auto-renewal. She can resign for Good Reason (including material diminution of authority) on 60-day notice, and the Company can terminate without Cause on 30-day notice. SPA § 4.23 represents that the Company's assets, together with FrostTrace and TSA services, are sufficient to conduct the Business—implicitly relying on her continued leadership.

**Why it matters:** Oyelaran-Vos is also the primary knowledge person for Seller's representations (SPA § 1.1, "Knowledge of Seller"). She has "substantial knowledge of the Company's temperature-controlled transportation and cold storage business, its customer relationships and its confidential information" (Key Employee Agreement Recital B). If she departs—whether for Good Reason (e.g., if Buyer's integration reduces her authority despite the § 5.4(b) safe harbor) or voluntarily—Glovousk loses its operational leader during a critical transition period, potentially triggering customer attrition and operational disruption.

**Recommended fix:** (1) Ensure the LTIP award (Key Employee Agreement § 4.3) is granted promptly with vesting terms that provide meaningful retention incentive through at least the end of the TSA period. (2) In integration planning, be mindful of the § 5.4(b) Good Reason trigger: while "ordinary integration" is excluded, a material reduction in her decision-making authority over the Company's operations could constitute Good Reason. (3) Develop a succession plan for the CEO role that does not depend on a single individual.

---

### Issue 10: TSA Section 7.5 – Regulatory Validation Maintenance

**Document:** Transition Services Agreement, § 7.5

**What it says:** "Provider shall maintain the audit trails, electronic signature functionality and validation status of the FrostTrace Software and the WMS as hosted by Provider at the Effective Date, and shall make available to Recipient, the Company and their customers, on reasonable notice, the records reasonably required to respond to any customer audit or inquiry by any Governmental Authority relating to the temperature records of the Business."

**Why it matters:** The Company serves pharmaceutical and life-sciences customers subject to FDA cGDP and the Drug Supply Chain Security Act. These customers (and the FDA) require that temperature monitoring systems remain in a validated state (IQ/OQ/PQ). If Provider's hosting environment changes (new server, updated OS, patched software) and validation status is not maintained, the Company could be out of compliance. A loss of validated status could trigger customer audit failures, contract terminations, or FDA warning letters. The representation in SPA § 4.13(a) (compliance with FDA Sanitary Transportation rule, cGMP, cGDP) would be implicated, but the survival period has likely expired by the time a validation gap is discovered.

**Recommended fix:** (1) Require Provider to deliver a current validation status report for both FrostTrace and the WMS before the end of the Extension Period, confirming that no changes have been made that would require revalidation. (2) Include in the Migration Plan (Side Letter § 2.6) a specific milestone for transfer of the validation package (referenced in IP Assignment Schedule A, item 7: "system validation package (installation, operational and performance qualification protocols and reports)") and for execution of any revalidation on the replacement platform. (3) Confirm that the Company's quality unit has access to all validation records during the transition.

---

## MODERATE ITEMS

### Issue 11: Conflicting Governing Law – Escrow Agreement (Delaware) vs. SPA (New York)

**Document:** Escrow Agreement, § 12.1 (Delaware law); SPA, § 11.10 (New York law)

**Why it matters:** If a dispute arises over the release of escrow funds (e.g., Seller refuses to deliver joint written instructions for a purchase price adjustment under SPA § 2.4(e)), the applicable law for the escrow mechanics is Delaware, while the underlying obligation is governed by New York law. The SPA § 11.6 order of precedence provides that the Escrow Agreement "shall control with respect to the holding, investment and release of the Escrow Funds," but this creates a two-law analysis for any escrow-related dispute. The Escrow Agreement's jurisdiction clause (§ 12.2) sends disputes to the Delaware Court of Chancery, while the SPA's (§ 11.11) sends them to New York courts.

**Recommended fix:** This is a structural issue that cannot be fixed post-closing without amending the Escrow Agreement (which requires all three parties under § 13.4). The practical mitigation is to ensure that any escrow-related instructions are documented clearly and that, if a dispute arises, the parties seek a Final Order (Escrow Agreement § 4.2) from the appropriate court rather than relying on joint instructions.

---

### Issue 12: Joint Written Instructions Requirement for Escrow Disbursement

**Document:** SPA § 2.4(e); § 9.6(a); Escrow Agreement § 4.1

**What it says:** To release escrow funds for a purchase price adjustment or indemnification claim, "Buyer and Seller shall deliver joint written instructions to the Escrow Agent." The Escrow Agent will only disburse on Joint Written Instructions or a Final Order.

**Why it matters:** If Seller refuses to join in instructions (e.g., disputing the amount of a purchase price adjustment or an indemnification claim), Buyer cannot unilaterally access the escrow. Buyer would need to litigate to obtain a Final Order, which is time-consuming and expensive. Given the 180-day escrow release, there is pressure to resolve disputes quickly.

**Recommended fix:** For the current Closing Statement dispute, ensure the Independent Accountant process (SPA § 2.4(d); Side Letter § 4.6) is completed promptly so that the determination can serve as the basis for joint instructions. If Seller continues to obstruct, be prepared to file an action in New York (SPA § 11.11) seeking a declaration that the amount is due and an order directing the Escrow Agent to release funds (which would constitute a "Final Order" under the Escrow Agreement once non-appealable).

---

### Issue 13: Tax Treatment of Escrow Earnings

**Document:** Escrow Agreement, §§ 6.1, 6.3

**What it says:** Buyer is treated as the owner of the Escrow Funds for tax purposes and is responsible for all interest and earnings. The Escrow Agent will issue a Form 1099 to Buyer. Section 6.3 provides for quarterly tax distributions of 40% of earnings at Buyer's request.

**Why it matters:** The $6.2 million escrow will generate interest income taxable to Glovousk. At current money market rates (~4-5%), annual earnings could be approximately $250,000–$310,000. The 40% quarterly distribution may not cover the full tax liability if Glovousk is in a high tax bracket or if state taxes apply. Additionally, because the escrow is non-interest-bearing (Escrow Agreement § 1.1, "Escrow Account" defined as "segregated, non-interest-bearing trust account"), the earnings come from the money market fund investment under § 3.1, not from the account itself. Confirm the actual yield.

**Recommended fix:** (1) Confirm the expected yield on the Ledgerpoint Government Obligations Money Market Fund and model the tax liability. (2) Make timely requests under § 6.3 for quarterly tax distributions (within 30 days after quarter-end). (3) Ensure the Company's tax department is aware of the 1099 income for proper reporting.

---

### Issue 14: Dual Reporting Structure for CEO

**Document:** Key Employee Agreement, § 3.1

**What it says:** Oyelaran-Vos "shall report to the Board and, for operational matters, to the Chief Executive Officer of Buyer or that officer's designee."

**Why it matters:** This creates an inherent tension. If Buyer's CEO directs operational matters in a way that Oyelaran-Vos considers a "material diminution" of her authority (Key Employee Agreement § 5.4(b)), she could claim Good Reason and trigger severance. The § 5.4(b) safe harbor for "ordinary integration" helps, but the line between "ordinary integration" and "material diminution" is fact-specific. The dual reporting structure also creates confusion about who has final operational authority.

**Recommended fix:** (1) In the first 90 days post-closing, establish clear governance protocols (e.g., a management charter) that define the respective authority of the Company's CEO and Buyer's CEO over operational decisions. (2) Ensure that any integration of reporting, finance, IT, or administrative functions is documented as "ordinary integration" within the meaning of § 5.4(b) to build a record that would defeat a Good Reason claim. (3) Maintain open communication between the two CEOs to avoid the appearance of marginalization.

---

### Issue 15: Migration Plan Deadline Imminent

**Document:** Post-Closing Side Letter, § 2.6; Annex 2

**What it says:** The Service Coordinators must agree on an updated Migration Plan within 30 days after May 11, 2026—i.e., by **June 10, 2026**. The plan must include revised cut-over milestones, data extraction schedule, a 14-day parallel run for temperature monitoring, and target cut-over dates no later than 15 days before the end of each extended Service Term (November 12, 2026).

**Why it matters:** The original Migration Plan was due 45 days after the Effective Date (April 13, 2026) under TSA § 6.1. The fact that it was not completed by the original Service Term end (August 27, 2026, now extended to November 27, 2026) indicates the transition is behind schedule. The updated plan is critical to ensure an orderly cut-over, particularly for the 24/7 temperature monitoring desk (Service A-2) where any gap in coverage could result in unacknowledged alarms and cargo loss.

**Recommended fix:** (1) Confirm that the Service Coordinators (identified in TSA Schedule C) are actively engaged and that a draft updated Migration Plan is in progress. (2) Ensure the parallel-run period for temperature monitoring (minimum 14 days per TSA § 6.1 and Side Letter § 2.6(c)) is scheduled well before November 12, 2026 to allow for issue resolution. (3) Verify that the replacement platform is procurement-complete and installation-ready before the parallel run begins. (4) Track the Annex 2 indicative milestones (WMS data extract within 30 days; FrostTrace Alarm Engine configuration transfer within 45 days; replacement gateway connectivity within 75 days) as internal deadlines.

---

### Issue 16: Omitted Services Window Closes May 28, 2026

**Document:** Transition Services Agreement, § 2.3

**What it says:** If within 90 days after the Effective Date (i.e., by May 28, 2026), Recipient identifies a service that Provider or its Affiliates provided to the Company before Closing that is "reasonably necessary to operate the Business" but is not in Schedule A, Provider must provide it at the comparable fee rate.

**Why it matters:** The 90-day window is nearly closed. If there are any services (e.g., specific IT support, data analytics, customer portal maintenance, or compliance reporting functions) that were provided informally by Mudeis Shared Services or its Affiliates before Closing but are not captured in Schedule A, the right to demand them under § 2.3 will expire. After that, any gap must be addressed as an "Additional Service" under § 2.4, which Provider can refuse.

**Recommended fix:** Immediately (before May 28, 2026) conduct a comprehensive review with the Company's operations team to identify any services received from Mudeis Shared Services or other Seller Affiliates pre-Closing that are not in TSA Schedule A. If any are identified, deliver a written request under § 2.3 before the deadline. The Closing Certificate Annex C lists three terminated intercompany contracts; confirm that all services under those contracts are either in the TSA or no longer needed.

---

### Issue 17: "Knowledge of Seller" Definition – Ambiguity Regarding CEO's Title

**Document:** SPA § 1.1 (definition of "Knowledge of Seller"); Key Employee Agreement § 3.1

**What it says:** The SPA defines "Knowledge of Seller" as "the actual knowledge of Renata Oyelaran-Vos, the Company's Chief Financial Officer, the Company's Vice President of Operations and Seller's General Counsel, in each case after reasonable inquiry of their direct reports." No title is given for Oyelaran-Vos. The Key Employee Agreement identifies her as President and CEO of the Company.

**Why it matters:** The comma placement creates ambiguity: is Oyelaran-Vos one of the listed individuals (without a stated title), or is the list "Renata Oyelaran-Vos [who is] the Company's Chief Financial Officer, [plus] the Company's Vice President of Operations, [plus] Seller's General Counsel"? If she is the CEO (as the Key Employee Agreement confirms), the reference to "the Company's Chief Financial Officer" is a separate person. The practical impact is limited because the broader knowledge group is favorable to Buyer (more people whose knowledge triggers a rep breach), but in a dispute, Seller could argue the knowledge group is narrower than intended if the CFO is not a separate individual.

**Recommended fix:** This is a minor drafting issue with limited practical impact given that the reps are already made. No action required unless a knowledge-based dispute arises. If it does, the Key Employee Agreement and the Seller's Closing Certificate (signed by Seller's CEO, a different individual) support the reading that Oyelaran-Vos is the Company's CEO and the CFO is a separate person.

---

### Issue 18: TSA Pass-Through Costs – Mapping and SMS APIs

**Document:** Transition Services Agreement, Schedule B (Pass-through costs)

**What it says:** Pass-through costs include "mapping and geocoding API and SMS and voice notification API usage charges, to the extent not assigned to the Company under the IP Assignment Agreement."

**Why it matters:** This language acknowledges that these APIs may or may not have been assigned to the Company. If they have not been assigned (because consent was required under IP Assignment § 4.2 and not yet obtained), the usage charges are passed through to Glovousk as a TSA cost, but the underlying license remains with Seller. This creates a situation where Glovousk pays for the privilege of using a license it doesn't own, and if the licensor terminates or changes terms, Glovousk has no contractual privity to object.

**Recommended fix:** (1) Confirm the current status of the API license assignments. (2) If not assigned, require Seller to either (a) complete the assignment with licensor consent, or (b) novate the licenses to the Company. (3) In the interim, track all pass-through charges for these APIs separately to ensure they are at "actual cost without mark-up" (TSA § 5.2) and to build a record for the purchase price adjustment or indemnification claim if the licenses are ultimately lost.

---

## SUMMARY TABLE

| # | Issue | Document / Section | Urgency |
|---|-------|-------------------|---------|
| 1 | Recipient indemnifies Provider for Provider's negligence (cargo claims) | TSA § 9.2 | **URGENT** |
| 2 | Fundamental Rep exception removed from cap | Side Letter § 3.1 | **URGENT** |
| 3 | Buyer Notice 4 days late; no explicit waiver | Side Letter Recitals B-C, § 4.1; SPA § 2.4(b) | **URGENT** |
| 4 | Mapping/SMS API licenses held by Seller; consent needed | IP Assignment Sch. C; § 4.2 | **URGENT** |
| 5 | Escrow released (Aug 26) before TSA ends (Nov 27) | Escrow Agt § 1.1; Side Letter § 2.1 | **URGENT** |
| 6 | 180-day survival for non-fundamental reps | SPA § 9.1(a); Escrow Agt § 1.1 | Important |
| 7 | TSA liability cap ~$724K | TSA § 9.4 | Important |
| 8 | Knowledge transfer only 80 hours | IP Assignment § 3.3 | Important |
| 9 | Key person risk (CEO) | Key Employee Agt §§ 2.2, 5.4 | Important |
| 10 | Regulatory validation maintenance | TSA § 7.5 | Important |
| 11 | Conflicting governing law (DE vs. NY) | Escrow Agt § 12.1; SPA § 11.10 | Moderate |
| 12 | Joint instructions required for escrow release | SPA §§ 2.4(e), 9.6(a); Escrow Agt § 4.1 | Moderate |
| 13 | Tax on escrow earnings | Escrow Agt §§ 6.1, 6.3 | Moderate |
| 14 | Dual reporting for CEO | Key Employee Agt § 3.1 | Moderate |
| 15 | Updated Migration Plan due June 10, 2026 | Side Letter § 2.6 | Moderate |
| 16 | Omitted services window closes May 28, 2026 | TSA § 2.3 | Moderate |
| 17 | Knowledge of Seller – title ambiguity | SPA § 1.1 | Moderate |
| 18 | API pass-through costs without ownership | TSA Sch. B; IP Assignment § 4.2 | Moderate |

---

## IMMEDIATE ACTION ITEMS (Next 14 Days)

1. **Before May 28, 2026:** Complete review for omitted services under TSA § 2.3 and deliver any requests in writing.
2. **Immediately:** Confirm status of mapping API and SMS/voice API license assignments (IP Assignment Sch. C). If consent not obtained, escalate to Seller.
3. **Immediately:** Seek confirmatory writing from Seller regarding timeliness of the Buyer Notice (Issue 3).
4. **By June 10, 2026:** Ensure updated Migration Plan is agreed (Side Letter § 2.6), with particular attention to the temperature monitoring parallel run and API replacement strategy.
5. **Before August 26, 2026:** Complete review of all potential indemnification claims (cargo claims, temperature excursions, regulatory matters) and deliver any Claim Notices before the Escrow Release Date.
6. **Ongoing:** Monitor Provider's compliance with TSA § 7.5 (validation status) and § 3.2 (monthly service level reports). Request and review the first monthly report covering the Extension Period.