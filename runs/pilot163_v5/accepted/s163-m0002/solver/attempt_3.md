# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Nogon Orthopedics, Inc. – Peipart Surgical Systems License: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all eight documents in the matter folder. The relationship is governed by the Software License and Subscription Agreement dated January 15, 2026 (the "Agreement"), Order Form No. 1 (Knee Planning Module, supplemented by Amendment No. 1 to add the Hip Planning Module), the Service Level Schedule (Schedule 1), and the Parent Guaranty from Peipart Holdings, Inc. Nogon served a termination notice on October 9, 2026 for Chronic SLA Failure. I identify twelve issues below, ordered by urgency.

---

## Issue 1 – Termination Notice Falls Outside the 30-Day Window

**Where:** Service Level Schedule § 5.2; Termination Notice Letter §§ 1.2, 3.1, 4.1.

**The problem.** SLA § 5.2 permits termination for Chronic SLA Failure only by "written notice to Licensor given within thirty (30) days after delivery of the Monthly Service Report showing the third consecutive failure." The August 2026 Monthly Service Report (showing the third consecutive failure) was delivered to Nogon on **September 3, 2026** (Termination Letter § 3.1, table). Thirty days after September 3 is **October 3, 2026**. The termination letter is dated and dispatched **October 9, 2026**—six days outside the window.

**Why it matters.** Peipart will almost certainly argue the termination right has lapsed and that Order Form No. 1 remains in force for the balance of the 60-month Initial Term (through January 31, 2031), with auto-renewal for another 60 months under Agreement § 12.2. If the termination is invalid, Nogon is locked in, continues to owe fees, and the non-compete in Issue 2 remains in full effect for the entire term.

**Recommended fix.**

- **Immediately** assess whether there is any factual basis to argue the report was not "delivered" until after September 3 (e.g., sent to a wrong inbox, bounced, or received by a person without authority). The letter states delivery by e-mail to Margaret Hensley and operational contacts; confirm the actual timestamp of receipt.
- If the timing cannot be cured factually, prepare a **fallback position**: argue that the pattern of failures constitutes a material breach of the Agreement independent of the SLA (e.g., breach of § 10.2 software warranty, § 3.5 business continuity obligations, § 7.4 security program, or the SLA's own § 7.3 root-cause and § 7.4 remediation-plan obligations, which are not "Service Levels" within the meaning of § 12.3's carve-out). Send a supplemental notice under Agreement § 12.3 (30-day cure) citing those independent breaches.
- In parallel, open a dialogue with Peipart to seek **ratification** of the termination or a mutual termination agreement. Peipart has an incentive to accept: it avoids the cost of continuing to host and support the account during a dispute, and its own SLA reports document the failures.
- Do **not** make any payment or take any action that could be characterized as affirming the Order Form while this is unresolved (the Termination Letter § 10.2 already addresses this, but be vigilant in practice).

---

## Issue 2 – Extraordinarily Broad Non-Compete / Exclusivity Clause

**Where:** Order Form No. 1 § 6.1 ("Launch Partner Commitment").

**The problem.** During the Subscription Term **and for 24 months thereafter**, Nogon and its Affiliates are prohibited from, "directly or indirectly," using, licensing, procuring, developing, or commercializing "any surgical planning, navigation or robotic-guidance software for any orthopedic procedure anywhere in the world," other than Peipart's Software.

Key features that make this problematic:

- **Scope of procedures:** Not limited to knee or hip (the only modules licensed). Covers *any* orthopedic procedure—shoulder, spine, trauma, etc.
- **Scope of technology:** Covers planning, navigation, *and* robotic-guidance software.
- **Geography:** Worldwide.
- **Activity restricted:** Includes "develop," which could be read to restrict Nogon's internal R&D even if it never commercializes the result.
- **Duration if termination is valid:** 24 months from the end of the Subscription Term. If the Subscription Term ends October 9, 2026 (or January 7, 2027 at the end of transition), the restriction runs to approximately October 2028 or January 2029.
- **Duration if termination is invalid:** The full 60-month Initial Term (to January 2031) plus 24 months = through January 2033.

**Why it matters.** Nogon is an implant manufacturer. Surgical planning software is strategically important to its product ecosystem. This clause effectively gives Peipart a 2-to-5-year exclusive on Nogon's entire digital surgery strategy, as consideration for a modest discount off list price (Order Form § 3.5: $210/case vs. $265 list; $48,000 platform vs. $60,000 list). If Nogon terminates and tries to onboard a replacement vendor or build in-house, Peipart can enjoin it.

**Recommended fix.**

- **Negotiate a release or narrowing** as part of any settlement of the termination dispute (Issue 1). At minimum, seek to limit the clause to (a) knee and hip arthroplasty only, (b) the specific Sites listed in Exhibit A, and (c) a period no longer than 12 months from the effective termination date.
- If Peipart refuses, assess the clause's enforceability. A 24-month post-termination non-compete on *all* orthopedic procedures *worldwide*, imposed on a manufacturer as a condition of a software subscription, is arguably an unreasonable restraint of trade under New York law (the governing law, Agreement § 16.1). New York courts will enforce non-competes only to the extent necessary to protect a legitimate business interest (here, Peipart's investment in launch pricing and implementation). The breadth of this clause makes it vulnerable.
- **Do not** allow any Nogon affiliate or internal team to begin evaluating or piloting alternative surgical planning software until this issue is resolved, to avoid giving Peipart a clean breach claim.

---

## Issue 3 – "Sole and Exclusive Remedies" Caps Recovery for SLA Failures

**Where:** Service Level Schedule § 5.4; Agreement § 12.3 (second sentence).

**The problem.** SLA § 5.4 provides that service credits and the Chronic SLA Failure termination right are "Licensee's sole and exclusive remedies for any failure by Licensor to meet the Service Levels." Agreement § 12.3 confirms that "a failure by Licensor to meet a Service Level does not constitute a material breach."

The practical effect: Nogon cannot recover damages for the actual harm caused by the outages—surgeons unable to retrieve plans for scheduled procedures (June 11; August 19–20), delayed case-file creation (July imaging intake failures), cancelled training sessions (June 29; August 19–20), and the SSO lockout at all Sites (August 27). The only monetary recovery is the service credit: 10% of Monthly Fees for June (98.62%), 10% for July (98.91%), and 15% for August (98.37%)—likely in the range of a few thousand dollars per month.

**Why it matters.** The actual operational harm to Nogon and its Sites (postponed procedures, lost surgeon confidence, administrative burden of workarounds) almost certainly exceeds the service credits by an order of magnitude. Nogon needs to understand that, as a contractual matter, it has limited recourse for the SLA failures *qua* SLA failures.

**Recommended fix.**

- **Preserve the carve-outs.** SLA § 5.4 expressly preserves: (a) Agreement § 10.2 (software warranty), (b) Agreement §§ 7 and 11 (security incidents / indemnification), (c) Agreement § 16.8 (force majeure), and (d) SLA § 7 (root cause analysis and remediation plan). Ensure that any correspondence with Peipart does not inadvertently waive these.
- **Explore the § 10.2 angle.** If the repeated outages demonstrate that the Software does not "perform materially in accordance with the Documentation" (e.g., the Documentation presumably represents that the platform will be available for surgical planning), Nogon may have a warranty claim that is not subject to the sole-remedy limitation. This is a fact-intensive argument; gather the Documentation and assess.
- **Use the SLA § 7.3 and § 7.4 breaches as leverage.** Peipart's failure to deliver final root cause analyses (SLA § 7.3) and a remediation plan (SLA § 7.4) are independent obligations that are *not* "Service Levels" and therefore not captured by the sole-remedy clause. These breaches support both a § 12.3 material-breach argument (Issue 1 fallback) and a negotiating position.

---

## Issue 4 – Liability Cap Is Inadequate Relative to Risk

**Where:** Agreement §§ 13.1, 13.2, 13.3.

**The problem.** The general cap (§ 13.2) is the total fees paid and payable in the 12 months preceding the claim. For the first contract year, that is approximately $48,000 (platform) + Implementation Fee ($35,000) + Per-Case Fees (volume-dependent). Even with the Hip Module addition ($12,000 prorated + $20,000 implementation), the trailing-12-month fee base is likely in the range of $100,000–$200,000 depending on case volume. The data-breach cap (§ 13.3) is 3× that amount.

The exclusions from the cap (§ 13.4) cover indemnification obligations (other than § 11.1(b) security-incident indemnity, which is subject to the 3× cap), gross negligence/fraud/willful misconduct, confidentiality breaches (other than Licensee Data), and bodily injury/death.

**Why it matters.** If a Security Incident exposed patient PHI at eight hospital and ASC Sites, the regulatory fines, notification costs, and third-party claims could easily exceed $500,000–$1,000,000. The 3× cap may not be sufficient. More immediately, if Nogon's termination is held invalid and it seeks damages for Peipart's breach (e.g., failure to meet SLAs, failure to deliver root cause analyses), the cap limits recovery to the fee base.

**Recommended fix.**

- This is a structural issue that cannot be fixed unilaterally. If Nogon renegotiates (e.g., in connection with a settlement of the termination dispute), seek to (a) increase the data-breach cap to a fixed dollar amount (e.g., $5,000,000, matching the cyber insurance limit), and (b) add Peipart's failure to deliver root cause analyses or remediation plans to the "Excluded Claims" list in § 13.4.
- In the interim, ensure the insurance program (Issue 5) provides a backstop.

---

## Issue 5 – Insurance Policy Period Expires Before End of Transition Period; Claims-Made Tail Not Confirmed

**Where:** Certificate of Insurance §§ 5.2, 5.3, 8.5; Agreement § 14.3; Termination Letter § 5.1.

**The problem.** The Technology E&O and Cyber Liability policies are **claims-made** with a policy period of **January 1, 2026 to January 1, 2027** (Certificate §§ 5.2, 5.3). The transition period runs from October 9, 2026 to **January 7, 2027** (Termination Letter § 5.1). This creates a **six-day gap** (January 1–7, 2027) during which the claims-made policies have expired but Nogon is still in the transition period and Peipart still hosts Licensee Data including PHI.

Certificate § 8.5 states that the Insured "has advised the producer" that it will maintain coverage or purchase an extended reporting period for at least two years post-termination. However, this is the *Insured's advice to the broker*, not a confirmed purchase. There is no evidence in the folder that the extended reporting period has actually been bought.

**Why it matters.** A claims-made policy only covers claims *made during the policy period* (or during a purchased extended reporting period). If a Security Incident occurs on January 3, 2027 (during the gap), or if a claim is first made in February 2027 relating to an incident that occurred in December 2026, coverage may be unavailable unless the extended reporting period is in place. Given that Peipart is still hosting PHI during the transition, the risk is real.

**Recommended fix.**

- **Demand written confirmation** from Peipart (or its broker, Halverson Crane) that an extended reporting period of at least 36 months has been purchased on both the TEO and Cyber policies, effective January 1, 2027. The Certificate notes that a 36-month ERP is available (Certificate § 8.5).
- If Peipart has not purchased the ERP, require it to do so immediately at its own expense, as required by Agreement § 14.3.
- Consider requiring Peipart to renew the policies through at least January 7, 2027 (the end of the transition period) to eliminate the gap entirely.
- Make this a condition of Nogon's continued cooperation during the transition.

---

## Issue 6 – No Business Associate Agreement in the File

**Where:** Order Form No. 1 § 8.2; Agreement § 7.7; Termination Letter § 6.5.

**The problem.** Order Form § 8.2 acknowledges that Licensee Data will include PHI and states that Peipart shall handle it "in accordance with Section 7.7 of the Agreement **and any business associate or subcontractor agreement entered into by the parties**." The Termination Letter (§ 6.5) similarly references "any business associate or subcontractor agreement between the parties." However, **no BAA is included in the document folder.**

**Why it matters.** Under HIPAA (45 C.F.R. §§ 164.502(e), 164.504(e)), a covered entity (or its business associate) that discloses PHI to a vendor for a function involving PHI must have a written BAA in place. If no BAA was executed, both Nogon (as the entity receiving PHI from Sites and disclosing it to Peipart) and the Sites themselves may be in regulatory non-compliance. This is an OCR enforcement risk that survives termination.

**Recommended fix.**

- **Confirm immediately** whether a BAA was executed but simply not placed in this folder. Check with Kevin Albright and the compliance team.
- If no BAA exists, this is a significant gap. It does not affect the termination analysis, but it (a) creates regulatory exposure for Nogon and the Sites, (b) strengthens Nogon's position that Peipart has not performed in accordance with the Agreement (since § 7.7 and Order Form § 8.2 both presuppose a BAA), and (c) should be raised with Peipart as part of the transition negotiations—Peipart needs to execute a BAA (or a termination/addendum to an existing one) that addresses the return and destruction of PHI during the transition period.
- Notify the Sites (through Nogon's project lead, per Termination Letter § 9.2) that a BAA is being regularized, to avoid independent Site-level escalation.

---

## Issue 7 – Peipart Has Not Delivered Required Root Cause Analyses or Remediation Plan

**Where:** Service Level Schedule §§ 7.3, 7.4; Termination Letter, Annex A § A.4.

**The problem.**

- **Root cause analyses (SLA § 7.3):** For each Severity 1 Incident, Peipart must deliver a preliminary RCA within 3 Business Days of Resolution and a final written RCA within 10 Business Days. The June 11 outage (4 hr 20 min, full platform, surgeons unable to retrieve plans for scheduled procedures) clearly meets the Severity 1 definition (SLA § 6.2). The August 19 (4 hr 05 min) and August 20 (3 hr 10 min) outages likewise. The August 27 SSO failure (2 hr 50 min, all Sites locked out) also qualifies. As of the Termination Letter date, Peipart has provided only a *preliminary* analysis for June 11 and nothing for the August incidents (Annex A § A.4).
- **Remediation plan (SLA § 7.4):** Required when Monthly Availability falls below the commitment in any 2 Measurement Months within a rolling 6-month period. June and July both failed, triggering the obligation after the July report (delivered August 4). The plan was due within 15 Business Days of that report—approximately August 25, 2026. There is no evidence in the folder that one was delivered.

**Why it matters.** These are independent contractual obligations that are *not* "Service Levels" and therefore fall outside the sole-remedy limitation in SLA § 5.4 (which is expressly preserved by SLA § 5.4(d): "Licensor's obligations under Section 7 of this Service Level Schedule"). Peipart's failure to perform them constitutes a separate breach that Nogon can:

- Cite in a supplemental § 12.3 termination notice (supporting Issue 1 fallback);
- Use as leverage in negotiations; and
- Potentially claim as damages (subject to the cap, but the cap excludes indemnification obligations and gross negligence).

**Recommended fix.**

- Send a formal demand (under Agreement § 16.7) requiring Peipart to deliver (a) final RCAs for the June 11, August 19, August 20, and August 27 incidents, and (b) the remediation plan required by SLA § 7.4, within 10 Business Days.
- State that failure to comply will be treated as an additional material breach supporting termination under Agreement § 12.3.
- Preserve all support tickets and Site reports as evidence (SLA § 3.5 contemplates this).

---

## Issue 8 – August 19 Outage Followed an Update; Possible Breach of § 2.4 Notice Obligation

**Where:** Agreement § 2.4; Termination Letter, Annex A § A.3 (August 19 and 20 entries).

**The problem.** The August 19 incident is described as a "Full platform outage following deployment of Update" (4 hr 05 min), with a recurrence during rollback on August 20 (3 hr 10 min). Agreement § 2.4 requires Licensor to give "not less than thirty (30) days' prior written notice of any Update that materially changes user workflows, clinical outputs, data formats or integrations." There is no evidence in the folder that Peipart gave 30 days' notice of the Update deployed on or about August 19.

Additionally, § 2.4 provides that "Licensor shall not deploy any Update that materially reduces the functionality of a module licensed under an Order Form." A Update that causes a 4-hour full platform outage and a 3-hour recurrence on rollback arguably "materially reduces functionality," at least for the duration of the incidents.

**Why it matters.** If the Update required 30 days' notice and Peipart did not provide it, this is a breach of the Agreement independent of the SLA. It strengthens the § 12.3 material-breach fallback (Issue 1) and provides an additional negotiating point. It also supports an argument that the August 19–20 downtime should not be treated as a mere SLA failure but as a warranty breach under § 10.2 (Software not performing materially in accordance with the Documentation).

**Recommended fix.**

- Request from Peipart: (a) the release notes or changelog for the Update deployed on August 19; (b) evidence of the 30-day prior notice required by § 2.4; and (c) the risk assessment Peipart performed before deploying the Update.
- If no notice was given, add this to the supplemental breach notice (Issue 1) and to the root-cause demand (Issue 7).

---

## Issue 9 – Termination Letter Cites § 12.6(c) for Refund; Better Basis Is SLA § 5.2

**Where:** Termination Letter § 7.2; Agreement § 12.6(c); SLA § 5.2.

**The problem.** The Termination Letter requests a refund of prepaid platform fees "under Section 12.6(c) of the Agreement." Section 12.6(c) provides for a refund "where termination results from Licensor's breach or occurs under Section 11.2, 12.4 (by Licensee) or 12.5." However, Agreement § 12.3 expressly states that "a failure by Licensor to meet a Service Level does not constitute a material breach." Peipart could argue that a Chronic SLA Failure termination under SLA § 5.2 is not a termination "resulting from Licensor's breach" within the meaning of § 12.6(c).

The cleaner basis is **SLA § 5.2 itself**, which states: "On termination under this Section 5.2, Licensor shall refund any Fees prepaid for the period after the effective date of termination."

**Why it matters.** If Peipart disputes the refund under § 12.6(c), Nogon has a fallback under SLA § 5.2. But the letter as drafted gives Peipart an easy argument.

**Recommended fix.**

- In the next communication with Peipart (e.g., the response to the termination letter or the supplemental notice under Issue 1), **re-state the refund claim under SLA § 5.2** to eliminate the § 12.6(c) vulnerability.
- The amount should be: the portion of the $48,000 platform fee for the contract year beginning February 1, 2026, attributable to the period after the Termination Date (October 9, 2026), plus the prorated Hip Module increase for the same period, minus any fees properly attributable to the Transition Period (for which Nogon agrees to pay under § 12.7).

---

## Issue 10 – Data Return Deadline in Termination Letter Is More Generous Than the Agreement Requires

**Where:** Termination Letter § 6.2; Agreement § 7.8.

**The problem.** Agreement § 7.8 requires Peipart to deliver a complete copy of Licensee Data "within thirty (30) days after expiration or termination of an Order Form." If "termination" means the effective date (October 9, 2026), the deadline is **November 8, 2026**. The Termination Letter, however, requests delivery "within thirty (30) days after the end of the Transition Period"—i.e., approximately **February 6, 2027**. This gives Peipart roughly three extra months.

**Why it matters.** The longer Peipart retains Licensee Data (including PHI and Implant Templates), the greater the risk of a Security Incident, the longer the BAA obligations run, and the more complex the deletion certification becomes. It also means Nogon's surgeons and Sites are operating without full data portability for an extended period.

**Recommended fix.**

- If the termination is upheld (or ratified), **shorten the data return deadline** to 30 days from the Termination Date (November 8, 2026), as the Agreement provides. Nogon can still export data during the transition period under the first sentence of § 7.8 ("During the Subscription Term, Licensee may export Licensee Data at any time").
- If a negotiated settlement extends the transition, make the data return deadline a fixed date (e.g., 30 days after the last Site completes its final scheduled procedure) rather than tied to the full 90-day period.

---

## Issue 11 – Broadened "Affiliate" Definition Permits Assignment to Acquirer Without Consent

**Where:** Amendment No. 1 § 2.1 (replacing Agreement § 1.1 definition of "Affiliate"); Agreement § 15.3.

**The problem.** Amendment No. 1 § 2.1 adds to the "Affiliate" definition: "and includes any successor by merger, consolidation or acquisition of all or substantially all of the business or assets of a party to which this Agreement relates." Combined with Agreement § 15.3 (which permits assignment to an Affiliate without the other party's consent), this means that if Peipart is acquired by or merges into another entity, the acquirer automatically becomes an "Affiliate" and Peipart can assign the entire Agreement to it without Nogon's approval.

**Why it matters.** In the context of a disputed termination, this creates two risks: (a) Peipart could be acquired by a well-capitalized entity that is more aggressive in litigating the termination timing issue (Issue 1) and the non-compete (Issue 2); and (b) the non-compete in Order Form § 6.1 binds Nogon not to use software from *any* third party—if Peipart's acquirer is itself a surgical planning software vendor with a broader product line, the practical effect of the non-compete changes.

**Recommended fix.**

- Monitor for any change-of-control events at Peipart Holdings, Inc. (the Guarantor). The Parent Guaranty § 7.3 requires notice within 10 Business Days if the Guarantor ceases to own a majority of Licensor, and § 7.4 requires assumption of the Guaranty by any successor in a merger or asset sale.
- If a change of control occurs, assess whether to invoke Agreement § 15.3's general prohibition (no assignment without consent) by arguing that the broadened "Affiliate" definition does not apply to an *acquirer of Peipart* but only to Peipart's own successors. The definition says "successor by merger, consolidation or acquisition of all or substantially all of the business or assets **of a party**"—this is ambiguous as to whether it covers the party's acquirer or the party's own successor entity. Seek clarification or reserve rights.

---

## Issue 12 – Parent Guaranty Provides Strong Recourse, But Confirm Scope Covers Transition Obligations

**Where:** Parent Guaranty §§ 2.1, 2.3, 2.4, 2.5, 10.1; Termination Letter § 12.1.

**The problem (opportunity).** The Parent Guaranty from Peipart Holdings, Inc. is a continuing guaranty of payment *and performance*, as primary obligor, covering all "Guaranteed Obligations" under the "Contract Documents" (defined to include the Agreement, SLA, Order Forms, amendments, and SOWs). It expressly covers obligations to "provide the Software, support, hosting and Professional Services," "meet the Service Levels and pay or credit service credits," "refund prepaid Fees," "protect Licensee Data and Confidential Information," and "defend and indemnify" (Guaranty § 2.1). The Guaranty remains in effect "until all Guaranteed Obligations have been fully paid and performed and all Contract Documents have expired or been terminated, **including any period of transition assistance under Section 12.7**" (Guaranty § 10.1).

The Termination Letter correctly reserves rights under the Guaranty (§ 12.1) and copies Peipart Holdings on the notice.

**Why it matters.** If Peipart Surgical Systems, LLC (the direct counterparty) is undercapitalized or becomes subject to a Bankruptcy Event, Nogon can demand performance or payment directly from Peipart Holdings, Inc. without first proceeding against the LLC (Guaranty § 2.2). The 10-Business-Day demand window (Guaranty § 2.3) is short—be prepared to act quickly if Peipart LLC defaults on transition obligations.

**Recommended fix.**

- **Confirm** that Peipart Holdings, Inc. has acknowledged the Amendment No. 1 (it has—see the "Guarantor Acknowledgment" at the end of Amendment No. 1) and that the Guaranty extends to the Hip Module obligations.
- If Peipart fails to perform any transition obligation (data export, deletion certificate, service credits, refund) within the applicable deadline, issue a **Guaranty Demand** under Guaranty § 2.3 to Peipart Holdings within 10 Business Days of the default. The demand should describe the specific Guaranteed Obligation in reasonable detail.
- Track the Guarantor's financial-information delivery obligations (Guaranty § 7.1: annual audited financials within 120 days of fiscal year-end; quarterly unaudited within 45 days). Request the most recent delivery to assess creditworthiness.

---

## Additional Observations (Lower Urgency)

| # | Observation | Where | Note |
|---|---|---|---|
| A | The Termination Letter requests a transition planning call within 5 Business Days (§ 5.4). Agreement § 16.3 requires account managers to meet within 10 Business Days of a dispute notice. The 5-day request is tighter than the Agreement provides; Peipart may push back. | Termination Letter § 5.4; Agreement § 16.3 | Not a defect, but expect friction. |
| B | Order Form § 4.5 requires invoices to reference a valid PO number or they "are not considered received." During the transition period, ensure Nogon's AP team continues to reference the existing PO (4500-118327, per email thread Message 14) or issues a change order covering the Amendment fees. | Order Form § 4.5; Amendment § 4.6; Email Thread Msg. 14 | Administrative, but a missed PO reference could delay payment and complicate the "undisputed" analysis under § 6.6. |
| C | The Certificate of Insurance lists the policy period as January 1, 2026 – January 1, 2027 for all lines. The CGL, Products Liability, and Umbrella are occurrence-based, so they cover incidents that *occur* during that period regardless of when the claim is made. The TEO and Cyber are claims-made (see Issue 5). | Certificate §§ 5.1–5.6 | The occurrence policies provide a backstop for bodily injury / property damage claims arising from the transition period, even if filed after January 1, 2027. |
| D | SLA § 5.5 provides that service credits accrue only "from the first Measurement Month in which Go-Live has occurred at any Site." Wave 1 Go-Live was March 16, 2026. The June–August failures are well after Go-Live, so credits are properly accruing. No issue here, but worth confirming Peipart has not attempted to argue otherwise. | SLA § 5.5; Email Thread Msg. 21 | Confirm in the next invoice reconciliation. |
| E | The implementation email thread (Messages 15–17) documents a template loading error (Arclight size 4 medial tibial component displaying size 3 geometry). Peipart corrected it within the 5-Business-Day window in Order Form § 5.4. This is not a current issue, but it is evidence that Peipart's loading process has had errors—relevant context if Peipart argues the SLA failures were caused by "Licensee's or a Site's own" systems (SLA § 3.4(c)). | Email Thread Msgs. 15–17; SLA § 3.4(c) | Preserve the thread. |

---

## Recommended Next Steps (Priority Order)

1. **Today:** Confirm the actual delivery timestamp of the August 2026 Monthly Service Report. If it was received after September 3, the termination timing issue (Issue 1) may resolve itself.
2. **Within 3 Business Days:** Send a supplemental letter to Peipart that (a) re-states the termination under SLA § 5.2 *and* under Agreement § 12.3 (citing the independent breaches in Issues 7 and 8), (b) demands the outstanding RCAs and remediation plan, (c) re-states the refund claim under SLA § 5.2, and (d) requests written confirmation of the insurance extended reporting period (Issue 5).
3. **Within 5 Business Days:** Confirm whether a BAA exists (Issue 6). If not, escalate internally to compliance and include in the supplemental letter as a further breach.
4. **Within 10 Business Days:** Prepare a position paper on the non-compete (Issue 2) for the client's business team, so they understand the constraint on alternative-vendor evaluation while the termination is contested.
5. **Ongoing:** Track the Guarantor's financial statement deliveries (Issue 12) and monitor for any Peipart change-of-control (Issue 11).

---

*This memo is based solely on the eight documents in the matter folder. I have not independently verified the availability percentages, the delivery dates of the Monthly Service Reports, or the existence of a BAA. Those facts should be confirmed with the client's operations and compliance teams before any supplemental notice is sent.*