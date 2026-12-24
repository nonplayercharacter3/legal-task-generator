# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Nogon Orthopedics, Inc. / Peipart Surgical Systems, LLC – License Review and Termination Issues

---

## I. CRITICAL ISSUES

### 1. Termination Notice Appears Six Days Outside the Contractual Window

**Where:** Service Level Schedule §5.2; Termination Notice Letter §§1.2, 3.1, 4.1; Agreement §16.7.

**Issue.** SLS §5.2 permits termination for Chronic SLA Failure only by "written notice to Licensor given within thirty (30) days after delivery of the Monthly Service Report showing the third consecutive failure." Peipart's own Monthly Service Report for August 2026 (the third consecutive failure) was delivered to Nogon on **September 3, 2026** (Termination Letter §3.1, table). Thirty calendar days after September 3 is **October 3, 2026**. The termination notice is dated **October 9, 2026**—six days late.

Under Agreement §16.7, a notice sent by e-mail is effective when sent (provided a same-day courier copy is dispatched), and a notice sent by overnight courier is effective one Business Day after dispatch. The letter was sent "via e-mail and overnight courier." Even taking the most favorable construction (e-mail effective on the date sent), the notice became effective on October 9, 2026, which is outside the 30-day window.

**Why it matters.** If Peipart challenges the termination as untimely, Nogon loses its right to exit Order Form No. 1 under SLS §5.2. The consequence is severe: the Initial Term runs 60 months from February 1, 2026 (through January 31, 2031), and Agreement §12.2 provides for automatic renewal for successive 60-month terms absent 90 days' non-renewal notice. Nogon would be locked in for at least five more years, continuing to pay the $60,000 annual platform fee and Per-Case Fees, with no termination right for cause (SLS failures are expressly excluded from §12.3 material breach).

**Recommended fix.**

- **Immediately** send a supplemental letter to Peipart arguing that the 30-day period should be measured in Business Days (not calendar days) or that the window should run from Nogon's actual receipt and review of the report (the report was delivered September 3 but may not have been reviewed until later in the week). This is a weak argument—§1.3(f) of the Agreement defines "days" as calendar days unless Business Days are specified, and SLS §5.2 says "days" without qualification—so do not rely on it as the primary position.
- **Stronger alternative:** Argue that Peipart's concurrent breaches of SLS §7.3 (failure to deliver final root cause analyses, discussed in Issue 3 below) and SLS §7.4 (failure to deliver a remediation plan, discussed in Issue 4 below) constitute a material breach of the Agreement under §12.3, independent of the SLA regime. Section 12.3's carve-out applies only to "a failure by Licensor to meet a Service Level." The obligation to deliver RCAs and remediation plans is a separate contractual duty under SLS §7, preserved from the exclusive-remedy limitation by SLS §5.4(d). If Peipart's failure to deliver those items is a material breach of the Agreement (not merely a Service Level failure), Nogon may have a valid termination right under §12.3 with its own 30-day cure period.
- **Practical step:** Before Peipart responds, prepare a §12.3 cure notice identifying the undelivered RCAs and remediation plan as material breaches, with a 30-day cure period. This preserves the alternative termination right regardless of how the §5.2 timing issue is resolved. Send it now, in parallel with any response to Peipart's challenge.

---

### 2. Blanket Non-Compete Restricts Nogon's Ability to Transition to Alternative Software

**Where:** Order Form No. 1 §6.1 ("Launch Partner Commitment"); Termination Notice Letter (silent on this provision).

**Issue.** Order Form §6.1 provides:

> "during the Subscription Term and for twenty-four (24) months thereafter, Licensee shall not, and shall cause its Affiliates not to, directly or indirectly use, license, procure, develop or commercialize, or engage or assist any third party to develop or commercialize, any surgical planning, navigation or robotic-guidance software for any orthopedic procedure anywhere in the world, other than the Software licensed from Licensor."

The restriction covers **all** surgical planning, navigation, and robotic-guidance software for **all** orthopedic procedures **worldwide**. It is not limited to knee or hip planning, not limited to competitive products, and not limited to software that uses Nogon's Implant Templates.

If the termination is effective October 9, 2026, the 24-month tail runs through **October 9, 2028**. The covenant is not listed in Agreement §12.8 (Survival), but §12.8 also preserves "any other provision that by its nature is intended to survive." A post-termination restrictive covenant is, by its nature, intended to survive termination.

The termination letter does not address this provision, does not seek a release, and does not assert that the restriction should fall away due to Peipart's breach.

**Why it matters.** Nogon's stated purpose in terminating is to transition to another solution (Termination Letter §5.1). If Nogon procures or uses any alternative surgical planning software before October 9, 2028, Peipart has a breach-of-contract claim. The damages exposure could be significant given the scope of the restriction. This effectively neutralizes the benefit of termination for 24 months.

**Recommended fix.**

- **Before or simultaneously with** any transition to alternative software, send a letter to Peipart asserting that §6.1 should not be enforceable against Nogon because: (a) Peipart is in material breach (chronic SLA failure, failure to deliver RCAs and remediation plan); (b) the restriction was bargained for in exchange for launch pricing that is no longer of benefit where the Software is not performing; and (c) under New York law, a party in material breach cannot enforce a restrictive covenant against the non-breaching party (see, e.g., *Telecheck, Inc. v. Gehringer*, 24 N.Y.3d 375 (2014) (analogous principle in the employment context); *Matter of 1585 Third Ave. v. L.A. Cos. Corp.*, 97 N.Y.2d 951 (2001)).
- **In the alternative**, negotiate a mutual release of §6.1 as part of the transition. Peipart has an incentive to agree: if the termination is valid, Peipart loses the revenue stream and may prefer a clean exit over a protracted dispute in which the non-compete could be challenged as an unenforceable penalty.
- **Do not** procure or deploy alternative surgical planning software until the issue is resolved or a release is obtained.

---

## II. HIGH-PRIORITY ISSUES

### 3. Peipart Has Not Delivered Required Root Cause Analyses

**Where:** Service Level Schedule §7.3; Termination Notice Letter, Annex A.4.

**Issue.** SLS §7.3 requires, for each Severity 1 Incident: (a) a preliminary RCA within 3 Business Days after Resolution, and (b) a final written RCA within 10 Business Days after Resolution. The incidents in question:

| Incident | Resolution Date | Final RCA Due | Status per Termination Letter |
|---|---|---|---|
| June 11, 2026 (platform outage, 4 hr 20 min) | ~June 11, 2026 | ~June 25, 2026 | Preliminary only |
| August 19, 2026 (outage after Update deployment, 4 hr 05 min) | ~August 19/20, 2026 | ~September 3, 2026 | Not delivered |
| August 27, 2026 (SSO authentication failure, 2 hr 50 min) | ~August 27, 2026 | ~September 10, 2026 | Not delivered |

As of the termination letter date (October 9, 2026), Peipart has provided only a preliminary analysis for the June 11 incident and nothing for the August incidents. All final RCAs are overdue by at least 30 days.

**Why it matters.** SLS §5.4(d) expressly preserves "Licensor's obligations under Section 7 of this Service Level Schedule" from the sole-and-exclusive-remedies limitation. This means Nogon's right to demand RCAs (and potentially to claim damages for their non-delivery) is not capped at service credits. More practically, the RCAs are needed for: (a) Nogon's regulatory and quality management file; (b) assessing whether the August 19/20 outages (which occurred during Hip Module Go-Live hypercare) constitute a failure of the Software warranty under Agreement §10.2; and (c) supporting any claim for the Hip Implementation Fee (Termination Letter §7.5).

**Recommended fix.**

- The termination letter already requests final RCAs "within the Transition Period" (Annex A.4). This is appropriate but should be reinforced in the supplemental correspondence (see Issue 1) as part of the §12.3 material breach notice.
- If Peipart does not deliver the RCAs within the Transition Period, preserve the claim for damages (though subject to the §13.2 cap) and include the cost of obtaining equivalent analysis from a third party as a damages element.

---

### 4. Peipart Has Not Delivered the Required Remediation Plan

**Where:** Service Level Schedule §7.4; Monthly Service Reports for June and July 2026 (referenced in Termination Letter §3.1).

**Issue.** SLS §7.4 provides: "If Monthly Availability for an Order Form falls below the Availability Commitment in any two (2) Measurement Months within any rolling period of six (6) Measurement Months, Licensor shall, within fifteen (15) Business Days after delivery of the Monthly Service Report showing the second failure, deliver a written remediation plan to Licensee and review it with Licensee's commercial contact."

- First failure: June 2026 (98.62%). Report delivered July 2, 2026.
- Second failure: July 2026 (98.91%). Report delivered August 4, 2026.
- 15 Business Days after August 4, 2026: approximately **August 25, 2026**.

There is no document in the folder evidencing delivery of a remediation plan. The termination letter does not specifically reference the §7.4 obligation (though it is implicit in the narrative of chronic failure).

**Why it matters.** Like the RCA obligation, SLS §7.4 is preserved from the exclusive-remedy limitation by §5.4(d). The failure to deliver a remediation plan is an independent breach of the Service Level Schedule. It also undermines any argument Peipart might make that it was taking corrective action. Combined with the missing RCAs, this strengthens the case that Peipart's breaches go beyond mere "Service Level failures" (which are carved out of §12.3) and constitute material breaches of the Agreement.

**Recommended fix.**

- Include the failure to deliver the §7.4 remediation plan in the supplemental §12.3 cure notice (see Issue 1).
- Request in writing that Peipart confirm whether a remediation plan was prepared and, if so, produce it. If none was prepared, this is a clear, documentable breach.

---

### 5. Data Export Deadline in Termination Letter Is More Generous to Peipart Than the Contract Requires

**Where:** Agreement §7.8; Termination Notice Letter §6.2.

**Issue.** Agreement §7.8 provides: "Within thirty (30) days after expiration or termination of an Order Form, Licensor shall, at Licensee's election, deliver a complete copy of all Licensee Data relating to that Order Form in a commonly used machine-readable format, and shall then securely delete all Licensee Data..."

The Order Form terminates on the Termination Date (October 9, 2026). The 30-day deadline is therefore **November 8, 2026**.

The termination letter §6.2 requests delivery "within thirty (30) days after the **end of the Transition Period**" (i.e., 30 days after January 7, 2027 = approximately **February 6, 2027**). This gives Peipart an additional ~3 months beyond what the Agreement requires.

**Why it matters.** Licensee Data includes patient imaging, surgical plans, and Implant Templates. The longer Peipart retains this data, the greater the risk of a Security Incident, the longer the PHI remains in Peipart's systems (with associated HIPAA exposure), and the more leverage Peipart has in any negotiation. Additionally, §7.8 requires Peipart to "securely delete" and "certify the deletion" after delivery. Delaying delivery delays deletion.

**Recommended fix.**

- Send a supplemental notice (or include in the response to Peipart's first reply) clarifying that Nogon's election under §7.8 requires delivery of the complete data copy by **November 8, 2026** (30 days after the Termination Date), not 30 days after the Transition Period.
- Separately, Nogon may still request a **final** export at the end of the Transition Period to capture any data generated during the 90-day transition (new case files, updated plans). Frame this as a supplemental request under §7.8's "at any time" export right (first sentence of §7.8), not as the §7.8 post-termination delivery obligation.
- Do not agree to any extension of the November 8 deadline without consideration.

---

## III. MEDIUM-PRIORITY ISSUES

### 6. Seven-Day Gap in Insurance Coverage During the Transition Period

**Where:** Certificate of Insurance §5 (all policies); Termination Notice Letter §5.1; Agreement §14.

**Issue.** All policies shown on the Certificate of Insurance (issued February 9, 2026) have a policy period of **January 1, 2026 to January 1, 2027**. The Transition Period runs through **January 7, 2027**. There is a **7-day gap** (January 1–7, 2027) during which the current policies have expired but Nogon is still using the Software and Peipart is still hosting Licensee Data (including PHI).

Agreement §14.1 requires Licensor to maintain the specified insurance "during the term of this Agreement and for at least two (2) years thereafter." The Transition Period is part of the contractual relationship (access continues "on the terms of the expiring Order Form" under §12.7). Peipart is obligated to have renewed the policies or purchased an extended reporting period before January 1, 2027.

**Why it matters.** If a Security Incident or other covered loss occurs during January 1–7, 2027, and the policies have lapsed without renewal or ERP, Nogon's additional insured status (under CGL, Products Liability, and Umbrella) and Peipart's own coverage would be in question. Given that the Transition Period involves continued hosting of PHI and active surgical planning, the risk is not theoretical.

**Recommended fix.**

- Request written confirmation from Peipart, before December 15, 2026, that the policies have been renewed for the period beginning January 1, 2027, or that an extended reporting period has been purchased covering at least through January 7, 2027 (and preferably through the full 2-year tail required by §14.1).
- If Peipart cannot confirm, raise this as an additional item in the §12.3 cure notice (failure to maintain required insurance is a breach of §14.1).

---

### 7. Certificate of Insurance Does Not Reference the Hip Planning Module or Amendment No. 1

**Where:** Certificate of Insurance §§5.4, 8.2; Amendment No. 1 (in its entirety).

**Issue.** The Certificate was issued February 9, 2026, before Amendment No. 1 (June 22, 2026) added the Hip Planning Module. The "Description of Operations" in §8.2 references only "Order Form No. 1 – Knee Planning Module." The Products Liability policy in §5.4 schedules "the Knee Planning Module and all modules marketed under the Insured's surgical planning platform," which arguably covers the Hip Module by the "all modules" language. However, the certificate as a whole does not reference the Amendment or the Hip Module.

Agreement §14.2 requires a certificate "upon each renewal of the policies." The policies renew January 1, 2027. No obligation is triggered by the Amendment itself, but the certificate should be updated at renewal to reflect the full scope of operations.

**Why it matters.** If a product liability claim arises from the Hip Planning Module (e.g., a templating error leads to a surgical complication), Peipart or its insurer could argue that the certificate does not evidence coverage for that module. While the policy language likely covers it ("all modules marketed under the Insured's surgical planning platform"), an ambiguous certificate creates unnecessary friction in a claim.

**Recommended fix.**

- At the January 1, 2027 renewal, request an updated Certificate of Insurance that references both the Knee and Hip Planning Modules and Amendment No. 1 in the Description of Operations.
- In the interim, send a brief letter to Peipart's broker (Halverson Crane, contact: Teresa M. Vaughn) requesting a supplemental endorsement or certificate notation confirming that the Products Liability policy covers the Hip Planning Module added by Amendment No. 1.

---

### 8. No Evidence That Peipart Delivered the Hip Module Regulatory Status Summary

**Where:** Amendment No. 1 §8.1.

**Issue.** Amendment §8.1 requires: "Licensor shall provide Licensee, within ten (10) Business Days after the Amendment Effective Date, with a written summary of the regulatory status of the Hip Planning Module, including any applicable clearance number and the date of its listing."

The Amendment Effective Date is June 22, 2026. Ten Business Days later is approximately **July 6, 2026**. No document in the folder evidences delivery of this summary.

**Why it matters.** The regulatory status (510(k) clearance number, listing date) is needed for Nogon's own regulatory file and for any communication with Sites about the software's cleared indications. If the Hip Module is not properly cleared, Nogon's use of it at Sites could implicate Nogon in a regulatory violation. Agreement §10.3 warrants that Licensor "holds and will maintain all clearances, registrations and listings required." The absence of the summary raises a due-diligence question.

**Recommended fix.**

- Request the regulatory status summary immediately. If Peipart cannot produce it, escalate under Agreement §12.5 (Termination for Regulatory Reasons) as a potential additional ground for termination, and assess whether the Hip Module was being used without valid clearance (which would be a far more serious issue).
- Include the request in the transition planning call (Termination Letter §5.4).

---

## IV. LOWER-PRIORITY / CONFIRMATORY ISSUES

### 9. Service Credits: Confirm Payment Mechanics Post-Termination

**Where:** SLS §§5.1, 5.3; Termination Notice Letter §7.1.

**Issue.** The Monthly Service Reports for June, July, and August 2026 each state a service credit. SLS §5.3 provides that credits are applied against the next invoice; if no further invoice is issued or the next invoice is insufficient, Licensor shall "pay the unapplied amount to Licensee within thirty (30) days after delivery of the relevant Monthly Service Report or the effective date of expiration or termination of the Order Form, whichever is later."

For the August 2026 credit: the later of (a) September 3, 2026 (report delivery) and (b) October 9, 2026 (termination) is October 9. Payment is due by **November 8, 2026**.

The termination letter correctly requests confirmation within 10 Business Days. No issue with the letter's approach, but Nogon should calendar the November 8 deadline and be prepared to send a Guaranty Demand (see Issue 11) if payment is not received.

**Recommended fix.** Calendar the deadline. If Peipart does not confirm payment by mid-October, send a formal demand.

---

### 10. Refund of Prepaid Platform Subscription Fee

**Where:** SLS §5.2; Agreement §12.6(c); Termination Notice Letter §7.2.

**Issue.** The termination letter requests a refund of "the portion of those prepaid amounts attributable to the period after the end of the Transition Period, calculated on a daily basis." This is the correct interpretation: during the Transition Period, Nogon pays for continued access under §12.7, so the refund should cover only the period after January 7, 2027 through January 31, 2027 (24 days).

Peipart might argue for a refund from October 9, 2026 (the Termination Date) on the theory that §12.6(c) says "the period after the effective date of termination." However, §12.7 expressly contemplates continued payment during the transition period "on the terms of the expiring Order Form (including payment of the applicable Fees)." The two provisions are harmonized by reading §12.6(c) as referring to the period after the transition assistance ends.

**Recommended fix.** Maintain the position in the letter. If Peipart disputes, the stronger reading favors Nogon because §12.7 explicitly preserves the fee obligation during transition.

---

### 11. Parent Guaranty: Separate Demand Required for Enforcement

**Where:** Parent Guaranty §§2.3, 11.1–11.2; Termination Notice Letter §12.1, cc line.

**Issue.** The termination letter reserves rights under the Parent Guaranty (§12.1) and is cc'd to Peipart Holdings, Inc. at the correct notice address (§11.2 of the Guaranty). However, the letter is a notice of termination under the Agreement/SLS, not a "Guaranty Demand" as defined in Guaranty §1.1 and triggered under §2.3. The Guarantor's payment obligation is triggered only by a written Guaranty Demand that "describes the Guaranteed Obligation in respect of which it is made in reasonable detail."

**Why it matters.** If Peipart Surgical Systems, LLC fails to pay the service credits, refund the prepaid fees, or perform transition obligations, Nogon cannot simply rely on the termination letter to enforce the Guaranty. A separate, specifically drafted Guaranty Demand is required.

**Recommended fix.**

- Prepare a template Guaranty Demand now, identifying the specific Guaranteed Obligations (service credits for June–August 2026; refund of prepaid platform fee; transition assistance under §12.7; data export and deletion under §7.8).
- If Peipart does not respond to the termination letter within the 10 Business Days requested (by approximately October 23, 2026), or if any specific obligation goes unpaid/performance is not rendered within the applicable deadline, issue the Guaranty Demand to Peipart Holdings, Inc. at the address in Guaranty §11.2.
- Note that Guaranty §2.3 gives the Guarantor only 10 Business Days from receipt of the Demand to pay or perform. This is a short window and creates urgency for the Guarantor, which is favorable to Nogon.

---

### 12. Sole and Exclusive Remedies Limitation: Scope of Operational Harm

**Where:** SLS §5.4; Termination Notice Letter, Annex A.

**Issue.** SLS §5.4 makes service credits and the §5.2 termination right the "sole and exclusive remedies for any failure by Licensor to meet the Service Levels." The incidents in Annex A caused real operational harm: surgeons at Sites 2, 4, and 8 used printed backup plans on June 11; scheduled knee procedures at Site 2 proceeded without digital plans on August 20; surgeon training was postponed in August. Nogon cannot recover damages for these operational disruptions beyond the service credits.

The carve-outs in §5.4 do not help here: the incidents are not Security Incidents (§5.4(b)), not Force Majeure (§5.4(c)), and (arguably) not a failure of the Software to perform "materially in accordance with the Documentation" (§5.4(a))—they are availability failures, which is what the Service Levels address.

**Why it matters.** Nogon should not include a damages claim for the operational disruption in any demand to Peipart. It would be contractually barred. The service credits (5–15% of Monthly Fees per the SLS §5.1 table) are the only monetary remedy for the SLA failures themselves.

**Recommended fix.** Do not assert a damages claim for the SLA incidents. Focus the financial demands on: (a) the service credits (which are owed); (b) the refund of prepaid fees (which is owed under SLS §5.2 and §12.6(c)); and (c) any amounts owed for undelivered RCAs or remediation plans (which fall outside the §5.4 limitation under §5.4(d)).

---

### 13. Hip Implementation Fee: Reserved Position Is Weak but Preserved

**Where:** Termination Notice Letter §7.5; Amendment No. 1 §§4.3, 5.1; Agreement §10.5.

**Issue.** The termination letter reserves Nogon's position on whether the Hip implementation services were "fully performed" given the August outages. The Go-Live criteria (Exhibit B §B.3, applied by Amendment §5.4) were technically met: the module was provisioned, SSO worked, templates were approved, and a user signed off a plan. The August 19/20 outages occurred *after* Go-Live (during hypercare). They are Service Level failures, not implementation failures.

The Services Warranty (Agreement §10.5) requires notice within 60 days after performance. The Hip Go-Live was August 17, 2026. Sixty days later is October 16, 2026. The termination letter (October 9) is within that window, but the claim is factually weak.

**Why it matters.** The reservation preserves the option but is unlikely to succeed. The $20,000 Hip Implementation Fee (both installments paid) is probably not recoverable on this theory.

**Recommended fix.** Maintain the reservation in the file but do not build the financial case around it. If Peipart's response to the termination letter is cooperative, consider dropping this point to preserve goodwill for the transition. If the response is adversarial, the reservation costs nothing to maintain.

---

## V. SUMMARY OF IMMEDIATE ACTION ITEMS

| # | Action | Deadline | Priority |
|---|---|---|---|
| 1 | Send supplemental letter: (a) assert alternative §12.3 termination right based on failure to deliver RCAs (SLS §7.3) and remediation plan (SLS §7.4); (b) clarify data export deadline is November 8, 2026 under §7.8; (c) request Hip Module regulatory status summary (Amendment §8.1) | Within 5 Business Days | Critical |
| 2 | Address non-compete (Order Form §6.1): assert unenforceability due to Peipart's material breach or negotiate mutual release as part of transition | Before any alternative software is procured | Critical |
| 3 | Prepare template Guaranty Demand (Peipart Holdings, Inc.) | Before October 23, 2026 (10 BD after termination letter) | High |
| 4 | Request written confirmation of insurance renewal/ERP for January 1–7, 2027 gap | Before December 15, 2026 | Medium |
| 5 | Calendar service credit payment deadline (November 8, 2026) and refund deadline | Now | Medium |
| 6 | Request updated Certificate of Insurance at January 1, 2027 renewal referencing Hip Module | January 2027 | Low |

---

## VI. DOCUMENTS REVIEWED

1. Software License and Subscription Agreement (January 15, 2026), including Schedule 1 reference
2. Order Form No. 1 – Knee Planning Module (PSS-NOG-2026-001), including Exhibits A and B
3. Parent Guaranty from Peipart Holdings, Inc. (January 15, 2026), including Secretary's Certificate
4. Amendment No. 1 (PSS-NOG-2026-A1) (June 22, 2026), including Guarantor Acknowledgment and Schedule 1
5. Nogon Termination Notice Letter (October 9, 2026), including Annexes A and B
6. Service Level Schedule (Schedule 1 to the Agreement)
7. Implementation Email Thread (January 16 – May 20, 2026), 30 messages
8. Certificate of Liability Insurance (CHI-PSS-2026-0147) (February 9, 2026), including Attachments 1 and 2