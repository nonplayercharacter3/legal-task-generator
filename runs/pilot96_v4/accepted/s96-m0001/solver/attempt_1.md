# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Gusux Dental Group, LLC – Meinax Practice Software, Inc. Contract Review: Identified Issues and Recommended Fixes

---

## Issue 1: Order Form Governing Law and Venue Contradict the Agreement

**Where:** Order Form § 7.1 (Governing Law) and § 7.2 (Venue); SLA § 16.1 (Governing Law and Jurisdiction).

**The problem.** The Agreement specifies New York law and exclusive jurisdiction in New York County (SLA § 16.1). The Order Form specifies Texas law and exclusive jurisdiction in Travis County (Order Form §§ 7.1–7.2). Under the Order of Precedence in SLA § 16.4, the Order Form controls over the License Agreement in the event of a conflict. As a result, the operative governing law is Texas and the operative forum is Travis County, Texas—almost certainly not what the parties intended, given that Gusux is a New York LLC, all Licensed Locations are in New York, and the Agreement was drafted with New York law and venue in mind.

**Why it matters.** If a dispute arises (e.g., over the fee increase, a data breach, or a service-level failure), Gusux would be forced to litigate in Texas under Texas law. Texas law differs from New York law on issues that could be material here, including the enforceability of liability caps, the interpretation of indemnification obligations, and the availability of certain equitable remedies. The cost and inconvenience of defending or pursuing a claim in Austin, rather than New York City, is significant for a group whose operations are entirely in New York.

**Recommended fix.** Negotiate a correction to Order Form § 7 to conform to SLA § 16.1 (New York law, New York County venue). This should be raised in the upcoming meeting proposed in the October 2026 letter (Gusux Letter § 6.3). If Meinax resists, at minimum seek a provision that disputes arising under the DPA or involving PHI are governed by New York law, given that Gusux is a New York covered entity subject to New York privacy statutes (DPA § 1.3(f)).

---

## Issue 2: Fee-Increase Objection Appears to Be Eight Days Late

**Where:** Order Form § 4.2 (Fee Adjustment for Renewal Terms); Gusux Letter to Meinax, dated October 9, 2026, § 2.1 (receipt of Increase Notice on September 1, 2026).

**The problem.** Order Form § 4.2 provides that Gusux "may object to the increase by written notice to Licensor given within 30 days after receipt of the fee increase notice." The Increase Notice was received on September 1, 2026. Thirty days after September 1 is October 1, 2026. The objection letter is dated October 9, 2026—eight days after the deadline. The Order Form states: "Absent a timely objection, the increase takes effect on the first day of the Renewal Term stated in the notice."

**Why it matters.** If the objection is untimely, the 12% increase (from $264,000 to $295,680) has already taken effect for the Renewal Term beginning January 15, 2027. Gusux's letter asserts that the fee remains $264,000 (Gusux Letter § 2.3) and reserves the right to dispute any excess invoice under SLA § 5.3 (Gusux Letter § 4.2). However, a good-faith dispute over an amount that contractually became effective due to a missed deadline is a weaker position than a timely objection. Meinax could argue that the increase is undisputed as a matter of contract and that Gusux's refusal to pay the full $295,680 triggers the late-payment and suspension provisions (SLA §§ 5.4–5.5).

**Recommended fix.**

- **Immediate:** Assess whether there is any argument that the 30-day period had not yet begun to run as of October 1. For example, if the Increase Notice was sent by certified mail (three business days to become effective under SLA § 16.2) rather than overnight courier, the effective date of the notice could be later than the physical receipt date. Review the actual delivery method and dates. The Gusux Letter states the notice was delivered "by overnight courier" (Gusux Letter § 2.1), which under SLA § 16.2 is effective one business day after sending. If Meinax sent it on August 27 (the date on the notice), it would have been effective August 28, making the 30-day deadline September 27—still before October 9.
- **Negotiated:** Raise the timing issue transparently in the meeting proposed in the Gusux Letter. Frame it as a good-faith misunderstanding and seek Meinax's written confirmation that the fee remains $264,000. If Meinax will not agree, consider whether to pay the increased amount under a written protest (preserving the dispute under SLA § 5.3) rather than risk suspension of access to patient-care data.
- **Structural:** If the relationship continues, negotiate an amendment to Order Form § 4.2 that extends the objection period or provides that a dispute raised within a reasonable time after the deadline (and before the Renewal Term begins) is treated as timely.

---

## Issue 3: Northlake Transaction Triggers Change-of-Control Consent Requirement

**Where:** SLA § 14.2 (Assignment; Change of Control); SOW § 1.3 (Northlake Transaction); Implementation Meeting Notes § 4.5 and Risk R6.

**The problem.** SLA § 1.3 defines "Change of Control" as the acquisition of more than 50% of the voting equity of a Party. SLA § 14.2 provides that "A Change of Control of a Party shall be deemed an assignment of this Agreement by that Party" and requires the other Party's prior written consent. Without consent, "the other Party may terminate this Agreement on thirty (30) days' written notice."

The SOW (Section 1.3) discloses that Northlake Dental Holdings, LLC has agreed to acquire all outstanding membership interests of Gusux, with a closing expected February 1, 2027. This is unambiguously a Change of Control of Gusux. There is no document in the folder evidencing Meinax's consent to this Change of Control. The SOW proceeds on the assumption that the transaction will close and that Phase 3 migration will begin afterward, but it does not address the consent requirement.

**Why it matters.** If the Northlake Transaction closes on February 1, 2027 without Meinax having given written consent, Meinax has the right to terminate the entire Agreement on 30 days' notice. That termination would end the license to the Platform for all twelve clinics (eight existing plus four Northlake), trigger the Data Retrieval Period (SLA § 13.5), and create an acute patient-care continuity risk. The SOW's Phase 3 work (migration of the Northlake Clinics) would also be disrupted.

**Recommended fix.**

- **Before the Closing Date:** Obtain Meinax's written consent to the Change of Control. This can be structured as a consent letter or an amendment to SLA § 14.2. Given that the SOW already discloses the transaction to Meinax (SOW § 1.3) and Meinax has staffed the project with knowledge of it, consent should be forthcoming. However, Meinax may use the consent as leverage to negotiate the fee increase or other commercial terms.
- **In the SOW or a side agreement:** Add a provision stating that Meinax's execution of the SOW with knowledge of the Northlake Transaction constitutes consent to the Change of Control for purposes of SLA § 14.2, or that Meinax's consent is a condition precedent to the Closing Date that the Parties will satisfy by [specific date].
- **If consent is withheld:** Evaluate the business impact of Meinax terminating on 30 days' notice after closing. The Data Retrieval Period (90 days) and transition assistance (SLA § 13.6) would provide some runway, but migrating twelve clinics off the Platform on an accelerated timeline is operationally risky.

---

## Issue 4: Side Letter Is Not Included in the Order of Precedence

**Where:** SLA § 16.4 (Order of Precedence); Side Letter § 11.1 (Effect of Side Letter).

**The problem.** SLA § 16.4 establishes the following order of precedence: (1) Order Form, (2) License Agreement, (3) Data Processing Addendum, (4) Statement of Work, (5) Quality Agreement. The Side Letter is not listed. Side Letter § 11.1 states that it "forms part of and amends the Agreement" and that it "also forms part of and amends the Data Processing Addendum." But because it is not in the § 16.4 hierarchy, its relative position is ambiguous.

**Why it matters.** The Side Letter contains enhanced security commitments (HITRUST, penetration testing, remediation timelines, immutable backups, incident response readiness) and the $750,000 Supplemental Cap for DPA claims. If a conflict arises between the Side Letter and the Order Form (which has top precedence), the Order Form would control. For example, if the Order Form's fee-increase mechanism were read to allow Meinax to pass through the cost of the Side Letter's security commitments, the Order Form would override Side Letter § 10.1 (which states those commitments are at no additional charge). More broadly, the ambiguity creates interpretive risk in any dispute.

**Recommended fix.** Negotiate an amendment to SLA § 16.4 that inserts the Side Letter in the precedence order, most logically between the Order Form and the License Agreement (reflecting that it is a later, specific amendment) or at the top (reflecting that it is the most recent expression of the parties' intent). Alternatively, add a sentence to Side Letter § 11.1 stating: "In the event of any conflict between this Side Letter and any other document forming part of the Agreement, this Side Letter shall control with respect to the subject matter it addresses."

---

## Issue 5: $750,000 Supplemental Cap May Be Inadequate for a Multi-Clinic Data Breach

**Where:** Side Letter § 2.1 (Supplemental Cap); SLA § 11.3(a) (DPA breaches excluded from the § 11.2 cap); DPA § 6.6 (Breach costs); COI § 5.6 and § 11.1 (Cyber insurance limits and retention).

**The problem.** For claims arising from a breach of the DPA, SLA § 11.3(a) removes the standard § 11.2 cap (12 months of Fees, approximately $264,000). In its place, the Side Letter imposes a $750,000 Supplemental Cap (Side Letter § 2.1) that applies in the aggregate to all DPA-related claims during the Term and Data Retrieval Period (Side Letter § 2.3).

A data breach at a dental group with twelve clinics could easily generate costs well above $750,000: forensic investigation, notification to potentially tens of thousands of patients, credit monitoring for 12+ months, call center operations, regulatory defense (HHS OCR, New York AG), and third-party litigation. The DPA itself requires Meinax to reimburse these costs (DPA § 6.6), but the Side Letter caps Meinax's aggregate exposure at $750,000.

The cyber insurance policy (COI § 5.6) carries a $5,000,000 limit, but it has a $100,000 retention per claim or incident (COI § 11.1). In practice, this means Meinax's insurer will respond to the first $100,000 of a breach, and the policy covers up to $5,000,000 above that. However, the contractual cap limits what Gusux can recover from Meinax to $750,000 regardless of what the insurance pays. If Meinax is insolvent or the insurance is contested, Gusux's recovery is capped.

**Why it matters.** The gap between the $750,000 cap and the potential cost of a serious breach is the risk Gusux bears. For a group handling PHI for thousands of patients across twelve locations, this is a material exposure.

**Recommended fix.**

- Negotiate an increase in the Supplemental Cap, ideally tied to the number of Licensed Locations or the volume of patient records. A cap of $2,000,000–$5,000,000 would be more proportionate to the risk.
- Alternatively, seek a provision that the Supplemental Cap does not apply to Meinax's gross negligence or willful misconduct (SLA § 11.3(c) already carves these out of the § 11.2 cap, but the Side Letter's cap is a separate mechanism and its interaction with § 11.3(c) is unclear).
- At minimum, confirm that the cyber insurance policy's contractual liability coverage (COI § 6.1(e)) responds to Gusux's claims under the DPA and that the $100,000 retention does not reduce the amount available to Gusux. COI § 11.2 states that retentions are payable by the Named Insured and do not affect the additional insured, but Gusux is not an additional insured on the cyber policy (only on the CGL and umbrella, per COI § 9.1). This means the cyber policy is Meinax's first-party/contractual coverage, and Gusux's recovery depends on Meinax's ability to pay, not directly on the insurer.

---

## Issue 6: Suspension Risk During Fee Dispute

**Where:** SLA § 5.5 (Suspension); Quality Agreement § 4.3(e) (Excluded Downtime); Gusux Letter § 5.3.

**The problem.** If Meinax invoices the Renewal Term at $295,680 (the increased rate) and Gusux pays only $264,000 (disputing the excess under SLA § 5.3), Meinax could argue that the full $295,680 is an "undisputed amount" from its perspective. If the $31,680 difference remains unpaid 45 days after the due date, Meinax may suspend access under SLA § 5.5. Downtime caused by a suspension under § 5.5 is "Excluded Downtime" (Quality Agreement § 4.3(e)), meaning it does not count against the 99.9% availability commitment and no Service Credits are owed.

SLA § 5.5 does require Meinax to give 15 days' prior written notice and to "not suspend access to Licensee Data needed for continuing patient care." However, the line between data "needed for continuing patient care" and the broader Platform (scheduling, billing, imaging) is not clearly drawn. In practice, a suspension of the Platform would impair patient care at all twelve clinics.

**Why it matters.** A suspension, even a partial one, during the transition period (when the Northlake Clinics are being migrated and the existing clinics are operating on the Platform) could cause significant clinical disruption, patient complaints, and potential regulatory exposure.

**Recommended fix.**

- In the meeting proposed in the Gusux Letter, seek Meinax's written confirmation that it will not invoke SLA § 5.5 while a good-faith dispute under SLA § 5.3 is pending. The Gusux Letter already raises this point (§ 5.3), but a written acknowledgment from Meinax would be more protective.
- Consider paying the full invoiced amount under a written protest (preserving the dispute) if the risk of suspension outweighs the $31,680 at stake. This is a business decision for the client.
- Negotiate an amendment to SLA § 5.5 that clarifies "Licensee Data needed for continuing patient care" includes access to scheduling, clinical records, imaging, and medication/allergy alerts for all Licensed Locations, and that no suspension is permitted while a good-faith invoice dispute under § 5.3 is being resolved.

---

## Issue 7: Performance Standards Failures Classified Only as Severity 3

**Where:** Quality Agreement § 4.4 (Performance Standards) and § 6.2 (Severity Levels).

**The problem.** Quality Agreement § 4.4 sets performance standards (e.g., 95% of chart page loads within 2 seconds, 95% of 2D image opens within 3 seconds, CBCT rendering within 15 seconds). It provides that "Sustained failure to meet these standards in two (2) consecutive months shall be treated as a Severity 3 Incident." A Severity 3 has a resolution target of 15 business days (Quality Agreement § 6.4) and does not trigger a root cause analysis unless it recurs (Quality Agreement § 8.1).

**Why it matters.** Slow image loading or delayed chart access directly affects clinical workflow and patient throughput at twelve busy clinics. A 15-business-day resolution target for a performance issue that clinicians encounter daily is too long. Moreover, because the issue is classified as Severity 3 (not Severity 1 or 2), it does not trigger the enhanced escalation paths, the 24/7 response obligation, or the Service Credit for missed Resolution targets (which applies only to Severity 1 under Quality Agreement § 11.2).

**Recommended fix.** Negotiate an amendment to Quality Agreement § 4.4 that elevates sustained performance failures to Severity 2 (with a 1-business-day resolution target and 2-hour response) or provides for Service Credits if the standards are missed for two consecutive months, regardless of Severity classification.

---

## Issue 8: Cyber Insurance Business Interruption Waiting Period Aligns Unfavorably with the RTO

**Where:** COI § 11.1 (Cyber Liability: "8-hour waiting period for business interruption"); Quality Agreement § 10.2(b) (RTO: 8 hours).

**The problem.** The cyber insurance policy includes an 8-hour waiting period for business interruption coverage. The contractual Recovery Time Objective is 8 hours from disaster declaration. If the Platform is restored at exactly 8 hours, the insurance waiting period has just been satisfied, and there is no gap. But if recovery takes 8 hours and 1 minute, the insurer's BI coverage begins, while Meinax has already met (barely) its contractual RTO. The practical concern is the reverse: if a disaster is declared and the Platform is down for, say, 6 hours (within the RTO), Meinax has not breached the Quality Agreement, but Gusux has suffered 6 hours of lost clinical productivity with no insurance recovery (because the 8-hour waiting period has not been met) and no Service Credit (because the RTO was met).

**Why it matters.** This is a minor gap, but in a ransomware or extended-outage scenario, the first several hours of downtime are the most operationally painful for clinics that must see patients. Gusux has no contractual remedy for downtime that is short of the RTO but still clinically significant.

**Recommended fix.** This is difficult to fix contractually because the waiting period is in the insurance policy, not in the Agreement. However, consider:
- Negotiating a shorter RTO (e.g., 4 hours) in the Quality Agreement, which would create a larger gap between the RTO and the insurance waiting period in Meinax's favor (and thus more incentive for Meinax to restore quickly).
- Seeking a Service Credit for any downtime exceeding 4 hours, even if the RTO is not breached, as a partial mitigation for the "gap" period.

---

## Issue 9: SOW Does Not Address Meinax's Consent to Change of Control

**Where:** SOW § 1.3 (Northlake Transaction); SLA § 14.2 (Change of Control).

**The problem.** The SOW discloses the Northlake Transaction in detail and structures the entire project around the February 1, 2027 Closing Date. Phase 3 cannot begin until after closing. Yet the SOW does not include any provision addressing Meinax's consent to the Change of Control under SLA § 14.2, nor does it make the SOW's effectiveness conditional on that consent.

**Why it matters.** If Meinax withholds consent and the transaction closes, Meinax could terminate the Agreement (and with it the SOW) on 30 days' notice. Gusux would have invested in Phase 1 and Phase 2 work (discovery, planning, enterprise configuration) without being able to complete the migration. The SOW's termination-for-convenience right (SOW § 14.2) would entitle Gusux to a refund of unperformed work but not consequential damages (which are excluded by SLA § 11.1).

**Recommended fix.** Add a provision to the SOW (or a separate consent letter) in which Meinax confirms its consent to the Change of Control described in SOW § 1.3, effective as of the Closing Date. Alternatively, add a condition that the SOW is void if Meinax does not provide written consent to the Change of Control by [a date before the Closing Date]. This should be raised with Meinax immediately, as the Closing Date is February 1, 2027.

---

## Issue 10: Order Form Section 4.2 Does Not Require Meinax to Justify the Increase

**Where:** Order Form § 4.2 (Fee Adjustment for Renewal Terms).

**The problem.** The Order Form permits Meinax to increase the Annual License Fee for any Renewal Term by written notice, so long as the notice states the amount and is given at least 90 days before the Renewal Term begins. There is no cap on the percentage increase, no requirement that the increase be reasonable or tied to inflation, and no requirement that Meinax provide justification. Gusux's only remedy is to object (within 30 days) or to give notice of non-renewal (within 90 days before the end of the term, under SLA § 3.2).

**Why it matters.** This gives Meinax unilateral pricing power at each renewal. The 12% increase proposed for 2027 is within Meinax's contractual rights. If Gusux misses the objection deadline (as it appears to have done—see Issue 2), the increase is effective. At each subsequent renewal, Meinax could propose another increase. Over multiple Renewal Terms, this could erode the economic value of the Agreement significantly.

**Recommended fix.**

- In the upcoming negotiation (Gusux Letter § 6.3(c) already proposes a "multi-year renewal commitment in exchange for fixed or capped Annual License Fees"), seek a cap on annual increases (e.g., the lesser of 3% or CPI) for a defined period (e.g., three Renewal Terms).
- If a cap is not achievable, at minimum negotiate a longer objection period (e.g., 60 days) and a requirement that the increase notice include a brief statement of the factors supporting the increase, to give Gusux time to evaluate and respond.

---

## Summary Table

| # | Issue | Document(s) / Section | Severity | Recommended Action |
|---|---|---|---|---|
| 1 | Texas governing law/venue in Order Form overrides NY law in Agreement | Order Form §§ 7.1–7.2; SLA §§ 16.1, 16.4 | **Critical** | Correct Order Form § 7 to conform to SLA § 16.1 |
| 2 | Fee-increase objection 8 days past the 30-day deadline | Order Form § 4.2; Gusux Letter §§ 2.1–2.2 | **Critical** | Assess timing arguments; seek written confirmation from Meinax; consider paying under protest |
| 3 | Northlake Transaction is a Change of Control requiring Meinax consent | SLA § 14.2; SOW § 1.3 | **Critical** | Obtain written consent before February 1, 2027 closing |
| 4 | Side Letter absent from Order of Precedence | SLA § 16.4; Side Letter § 11.1 | **Significant** | Amend § 16.4 or add controlling-language to Side Letter |
| 5 | $750K Supplemental Cap may be inadequate for a multi-clinic breach | Side Letter § 2.1; DPA § 6.6; COI §§ 5.6, 11.1 | **Significant** | Negotiate higher cap; confirm insurance responds to contractual claims |
| 6 | Suspension risk during fee dispute; suspended time is Excluded Downtime | SLA § 5.5; QA § 4.3(e) | **Moderate** | Obtain written confirmation no suspension during good-faith dispute |
| 7 | Performance standard failures classified as Severity 3 only | QA §§ 4.4, 6.2, 6.4 | **Moderate** | Elevate to Severity 2 or add Service Credits |
| 8 | 8-hour insurance BI waiting period vs. 8-hour RTO | COI § 11.1; QA § 10.2(b) | **Low** | Negotiate shorter RTO or interim Service Credit |
| 9 | SOW silent on Change-of-Control consent | SOW § 1.3; SLA § 14.2 | **Critical** (see #3) | Add consent provision to SOW |
| 10 | No cap on renewal fee increases | Order Form § 4.2 | **Moderate** | Negotiate multi-year price cap or CPI limit |

---

*This memo is based solely on the nine documents in the matter folder. It does not address issues that may arise from documents not provided (e.g., the Increase Notice itself, the Northlake purchase agreement, or any prior correspondence not in the folder).*