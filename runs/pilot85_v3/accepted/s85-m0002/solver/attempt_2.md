# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Lameith Flight Kitchens, Inc. — Review of Prigil Software Systems Agreement Package: Issues and Recommended Fixes

---

## Summary

I have reviewed all seven documents in the matter folder: the Software License Agreement (the "Agreement"), the Term Sheet, the Statement of Work (the "SOW"), the Service Level Schedule (the "SLS"), Amendment No. 1 (the "Amendment"), the Office Lease, and the Mutual NDA. I have identified **fourteen issues** ranging from critical to moderate. The four most urgent are: (1) a cross-reference error in the Amendment that likely subjects Prigil's new Data Security indemnity to the liability cap; (2) a fundamental mismatch between the "Operating Hours" used in the service levels and Lameith's actual 24/7 kitchen operations; (3) an unresolved dispute over whether the Core Platform was deemed accepted on March 16, 2026; and (4) the pending Sorvant change of control, which Prigil could treat as a terminable event under §18.2 of the Agreement.

---

## Issue 1 — Cross-Reference Error: Data Security Indemnity Likely Subject to Liability Cap

**Where:** Agreement §12.3(a); Amendment §2.1 (restated §11)

**What happened:** The original Agreement §12.3(a) carved out "a party's obligations under Section 11.1" from the liability cap in §12.1. In the original Agreement, §11.1 was Prigil's IP infringement indemnity to Lameith. The Amendment deleted and restated all of Section 11. In the restated section, Prigil's indemnities (both IP and the new Data Security indemnity) are in **§11.2**, while **§11.1** is now Lameith's indemnity *to* Prigil. The Amendment did not update the cross-reference in §12.3(a), which still says "Section 11.1."

**Why it matters:** As drafted, §12.3(a) carves out *Lameith's* indemnity obligation to Prigil from the cap (making it uncapped), while Prigil's Data Security indemnity—the very provision Lameith negotiated in the Amendment (Recital D)—remains subject to the 12-month-fee cap in §12.1. With annual subscription fees of $684,000 (SOW §4.1) plus implementation fees, the cap is roughly $700,000–$900,000. A single significant data breach affecting airline customers and passengers could easily produce costs (notification, credit monitoring, forensics, regulatory fines) well in excess of that amount. The Amendment's expanded cyber insurance ($10M, Amendment §3.1) helps, but insurance is not a substitute for the indemnity being uncapped.

**Recommended fix:** Amend §12.3(a) to read "a party's obligations under Section 11.2" (or "Sections 11.2 and 11.3") to carve out Prigil's indemnities from the cap. Alternatively, add a new sub-clause to §12.3 expressly excluding §11.2(b) (Data Security Claims). This should be raised with Prigil immediately, before any Security Incident occurs.

---

## Issue 2 — Operating Hours Mismatch: Service Levels Do Not Cover Actual Kitchen Operations

**Where:** Agreement §1.1 (definition of "Operating Hours"); SOW §1.2 (definition of "Operating Hours" for SOW purposes only); SLS §§2.1, 2.2, 5.4

**What happened:** The Agreement defines "Operating Hours" as **8:00 a.m. to 6:00 p.m. Eastern Time, Monday through Friday**, excluding New York bank holidays. The SOW defines its own "Operating Hours" as **03:00 to 23:00 local time, seven days a week**, but expressly limits that definition to "purposes of this Statement of Work only." The SLS does not define "Operating Hours" independently and therefore inherits the Agreement's definition (SLS §1.2: "Capitalised terms used but not defined in this Schedule have the meanings given in the Agreement").

The Availability Commitment (SLS §2.1) is 99.5% of Operating Hours. Downtime is measured only during Operating Hours (SLS §2.2). Severity 2, 3, and 4 incidents have response and resolution targets only during Operating Hours (SLS §5.4).

**Why it matters:** Lameith's kitchens operate from 3:00 a.m. to 11:00 p.m., seven days a week (SOW §1.2; Term Sheet §3.1). The service level regime covers only 10 hours per day, 5 days per week—approximately **28.6% of the time** Lameith's kitchens are actually running. A Severity 2 incident at 2:00 a.m. on a Saturday has no contractual response or resolution target. Downtime from 6:00 p.m. to 8:00 a.m. or on weekends does not count against the Availability Commitment. For a business that provisions flights around the clock, this is a material gap in protection.

**Recommended fix:** Amend the SLS (or the Agreement's definition) to define "Operating Hours" for service level purposes as the kitchen production hours (03:00–23:00 local time, 7 days), or at minimum extend the Availability Commitment and Severity 1/2 response targets to cover 03:00–23:00, 7 days. If Prigil resists a full 24/7 commitment, negotiate an intermediate position: extend coverage to 06:00–23:00, 7 days, and ensure Severity 1 remains 24/7 (which it already is under SLS §5.4).

---

## Issue 3 — Unresolved Acceptance Dispute: Core Platform May Have Been Deemed Accepted

**Where:** SOW §§5.1, 5.3, 5.5, 5.7; Amendment Recitals E–F, §6

**What happened:** Prigil delivered the first Readiness Notice on **March 2, 2026** (Amendment Recital E). Under SOW §5.3, Lameith had **10 Business Days** from receipt to deliver a Rejection Notice. Counting from March 2, 2026 (a Monday), the 10th Business Day was **March 16, 2026**. Lameith delivered its Rejection Notice on **March 24, 2026**—six Business Days late. SOW §5.3 provides: "If Licensee does not deliver a Rejection Notice within that period, the Core Platform shall be deemed accepted on the last day of that period."

On its face, the Core Platform was **deemed accepted on March 16, 2026**. Consequences of Acceptance under SOW §5.5: (a) Milestone 3 is achieved and the $310,000 fee becomes payable; (b) the 90-day Warranty Period begins (expiring approximately June 14, 2026); and (c) Prigil may proceed with Phase 2 (BOS) and Phase 3 (PHL) deployments.

The Amendment (Recital F; §6.1) records that "Licensee maintains that the Core Platform has not been Accepted" and that the parties "have not reached agreement." Section 6.1 expressly provides that the Amendment does not constitute Acceptance or a waiver. Section 6.2 requires Prigil to continue correction work and preserves the dispute for the steering committee and §19.3 escalation.

**Why it matters:** If deemed acceptance occurred on March 16, 2026:
- Lameith owes the $310,000 Milestone 3 fee (SOW §4.3).
- The Warranty Period has already expired (90 days from March 16 = June 14, 2026), though the ongoing warranty under Agreement §10.2 continues "for the remainder of the Term."
- Prigil is entitled to proceed with BOS and PHL deployments, and Lameith may owe Milestone 4 and 5 fees ($248,000 each) upon Go-Live and hypercare completion.
- Lameith loses its right under SOW §5.4 to terminate for repeated failure (which "apply[ies] only before Acceptance of the Core Platform").
- The SOW §5.7 protection (production use before Acceptance does not constitute Acceptance) is moot.

Conversely, if Lameith's position prevails (no acceptance), Prigil remains in a correction loop, Milestone 3 is not yet achieved, and Lameith retains its §5.4 termination right.

**Recommended fix:** This cannot be resolved from the documents alone. The parties are in active dispute. I recommend:
1. Immediately assess whether Lameith has a colorable argument that the Rejection Notice was timely (e.g., if the Readiness Notice was not actually *received* until after March 2, or if there was a defect in the Readiness Notice that tolled the period under SOW §5.1).
2. If no such argument exists, consider whether the commercial equities support a negotiated resolution: Prigil continues correction work, Milestone 3 is held in abeyance, and the parties agree on a revised acceptance timeline.
3. Document Lameith's position clearly in writing to Prigil, referencing Amendment §6.1(c) (no waiver) and SOW §5.7.
4. Escalate through the steering committee (SOW §6.5) and, if necessary, §19.3 of the Agreement.

**Flag:** This issue cannot be resolved from the documents alone. The factual record (exact date of receipt of the Readiness Notice, content of the Rejection Notice, subsequent communications) is not in the folder.

---

## Issue 4 — Sorvant Change of Control: Risk of Prigil Termination

**Where:** Agreement §18.2; Amendment Recital C; Office Lease §10.3

**What happened:** Amendment Recital C discloses that Lameith Holdings LLC (sole shareholder of Lameith) entered into a stock purchase agreement on **June 15, 2026** with Sorvant Aviation Group, Inc. for all of Lameith's equity. Under Agreement §18.2, a Change of Control (defined to include acquisition of >50% of voting equity) "shall be deemed an assignment" requiring the other party's prior written consent. Without consent, Prigil may terminate on **10 days' written notice**.

The Amendment mentions the Sorvant Transaction in its recitals but does **not** grant consent under §18.2. Recitals are not operative provisions. The Amendment's §8.1 states that the Agreement remains "unchanged" except as expressly amended, and §18.2 is not amended.

By contrast, the Office Lease §10.3(c) expressly provides that a transfer of equity interests in Tenant or its parent "is not an assignment of this Lease." So the lease is not at risk.

**Why it matters:** If the Sorvant Transaction closes without Prigil's written consent under §18.2, Prigil has the right to terminate the entire software arrangement on 10 days' notice. This would be catastrophic for Lameith mid-implementation, with the acceptance dispute still unresolved and BOS/PHL deployments pending.

**Recommended fix:** Before the Sorvant Transaction closes, obtain Prigil's written consent under §18.2 in a form that satisfies the section's requirements: "a writing signed by an authorized officer of the consenting party that expressly references this Section 18.2." This should be a standalone consent letter or a further amendment. Do not rely on the recital in Amendment No. 1.

**Flag:** We do not know from the documents whether the Sorvant Transaction has closed or what its closing conditions are. Confirm status with the client.

---

## Issue 5 — Exclusivity Clause Far Broader Than Term Sheet

**Where:** Term Sheet §§6.1–6.2; Agreement §3.4

**What happened:** The Term Sheet limited exclusivity to:
- **Category:** "galley inventory forecasting software" only (Term Sheet §6.1)
- **Geography:** JFK, BOS, and PHL kitchens only (Term Sheet §6.1)
- **Duration:** "during the initial term only" (Term Sheet §6.1); "will not continue after the initial term" (Term Sheet §6.2)

The Agreement §3.4 expands this to:
- **Category:** "any software, platform or application for catering production, inventory, menu planning or flight provisioning"—effectively all four core functions
- **Geography:** "at any location worldwide"
- **Duration:** "During the Term and for a period of twenty-four (24) months after the expiration or termination of this Agreement for any reason"
- **Scope:** Prohibits Lameith and its Affiliates from licensing, subscribing to, procuring, **developing (whether internally or through any third party)**, or using such software from anyone other than Prigil

**Why it matters:**
1. **Post-termination lockout.** For 24 months after termination, Lameith cannot use *any* catering operations software from any vendor, nor develop its own. Since the license itself terminates (Agreement §15.1(a)), Lameith would be contractually barred from operating its flight kitchens with any production planning, inventory, menu, or provisioning system for two years. This is commercially unreasonable and potentially unenforceable as an overbroad restraint.
2. **Internal development ban.** Lameith previously operated on "legacy on-premises tools, spreadsheets and manual processes" (Term Sheet §3.2). The prohibition on internal development means Lameith cannot even maintain or enhance its own spreadsheets or internal tools for these functions.
3. **Auto-renewal interaction.** The Agreement auto-renews for successive 60-month terms (Agreement §14.2). If Lameith misses the 30-day non-renewal notice, the "Term" extends by another 5 years, and the exclusivity extends with it.
4. **Deviation from agreed terms.** This is a material departure from what the parties agreed in principle in the Term Sheet.

**Recommended fix:**
- Negotiate a reduction of the post-termination exclusivity tail to 6–12 months, limited to the same three airports.
- Carve out internal development and use of legacy tools/spreadsheets.
- Limit the category to "galley inventory forecasting" per the Term Sheet, or at most the four Core Platform functions, but not "any software... for catering production."
- If Prigil will not agree to a reduction, assess enforceability under New York law (overbroad non-competes in the software licensing context are scrutinized; a 24-month worldwide ban on all catering software post-termination is vulnerable).
- **Calendar the non-renewal notice deadline** (30 days before the end of the then-current term) to avoid inadvertent auto-renewal.

---

## Issue 6 — Subscription Fees Accrue Before Production Access

**Where:** SOW §§2.1, 2.2, 4.1; SLS §1.2 (Measurement Period)

**What happened:** The Subscription Period begins on the Effective Date (November 3, 2025) (SOW §2.1). The first annual Subscription Fee of $684,000 was invoiced on the Effective Date (SOW §4.1). However, the first Readiness Notice was not delivered until March 2, 2026 (Amendment Recital E), and production access has not been confirmed. The SLS Measurement Period does not begin until "the date on which Prigil first provides production access to the Core Platform for any kitchen" (SLS §1.2).

**Why it matters:** Lameith has been paying $57,000/month in subscription fees since November 3, 2025, for a platform that is not in production. There is no abatement, credit, or "free period" before Go-Live. If the acceptance dispute (Issue 3) results in a prolonged correction period, Lameith continues to pay full subscription fees with no service level protection (because the Measurement Period hasn't started) and no production system.

**Recommended fix:**
- Negotiate a retroactive credit or abatement for the period from the Effective Date until the first Go-Live, or at minimum until Acceptance.
- If the acceptance dispute resolves in Lameith's favor (no deemed acceptance), argue that the subscription should not have commenced until production access was available.
- Going forward, ensure that if Go-Live is delayed beyond a certain date (e.g., 90 days from the Effective Date), Lameith has a right to terminate without penalty or receive a fee credit.

---

## Issue 7 — Service Credit Cap Is Low Relative to Operational Risk

**Where:** SLS §§6.1–6.4

**What happened:** Maximum service credits per Measurement Period are capped at **35% of the Monthly Subscription Fee** (SLS §6.4). The Monthly Subscription Fee is $57,000 ($684,000 ÷ 12). The maximum credit is therefore **$19,950 per month**.

**Why it matters:** If the platform is down for an entire day during Operating Hours (480 minutes out of 4,800 scheduled minutes = 90% availability), the credit is 25% = $14,250. But the operational cost to Lameith of a full day's downtime across three airport kitchens—missed flight provisions, manual workarounds, potential airline customer penalties—would far exceed $14,250. The service credit is a weak deterrent and inadequate compensation.

**Recommended fix:**
- Increase the maximum credit cap to 50% or 75% of the Monthly Subscription Fee.
- Add a "catastrophic failure" tier: if Availability falls below 90% in a Measurement Period, the credit should be 100% of the Monthly Subscription Fee for that period.
- Make clear (as SLS §6.7 already does) that credits are without prejudice to other remedies, and consider adding an express right to terminate for a single month's Availability below 95%.

---

## Issue 8 — SOW §5.4 "Three Strikes" May Be Unreachable Given Acceptance Dispute

**Where:** SOW §5.4; Amendment Recital F, §6.1

**What happened:** SOW §5.4 gives Lameith the right to terminate the SOW (and optionally the Agreement) if the Core Platform "fails to meet the Acceptance Criteria following Prigil's **third** Readiness Notice." However, if the Core Platform was deemed accepted on March 16, 2026 (Issue 3), then SOW §5.4 is unavailable because its rights "apply only before Acceptance of the Core Platform" (SOW §5.4, last sentence).

**Why it matters:** If deemed acceptance occurred, Lameith has lost its most powerful leverage tool (termination for repeated failure with full refund of implementation fees). Prigil can drag out correction work indefinitely, and Lameith's only remedies are the general warranty (Agreement §10.2) and termination for material breach (Agreement §14.3), both of which require a 30-day cure period and are harder to invoke.

**Recommended fix:** This is inseparable from Issue 3. If Lameith can establish that acceptance did not occur (e.g., the Readiness Notice was defective under SOW §5.1, or receipt was later than March 2), then the §5.4 rights are preserved. If not, negotiate a side letter or further amendment that restores a termination right if Prigil fails to correct the identified Defects within a specified period (e.g., 60 days from the Amendment Effective Date).

---

## Issue 9 — Amendment §11.1 Expands Lameith's Indemnity to Prigil

**Where:** Original Agreement §11.2; Amendment §2.1 (restated §11.1)

**What happened:** The original Licensee indemnity (Agreement §11.2) covered claims that Licensee Data or Licensee Materials (a) infringe IP or were collected "in violation of Applicable Law," or (b) arise from use in breach of §3.1 or §3.2.

The restated §11.1(b) expands this to: "arises from Licensee Data as provided by Licensee, including any allegation that Licensee Data was collected, provided or used by Licensee in violation of Applicable Law **or of any notice given to, or consent obtained from, any individual**."

**Why it matters:** The added language ("or of any notice given to, or consent obtained from, any individual") could expose Lameith to indemnification obligations for passenger-level consent issues. For example, if an airline passenger claims that Lameith collected their special meal request or dietary information without proper notice or consent, and that passenger sues Prigil (as the data processor/host), Prigil could seek indemnification from Lameith under this clause. This is a broader exposure than the original, which was limited to violations of "Applicable Law."

**Mitigating factor:** Restated §11.1 includes a carve-out: "Licensee has no obligation under this Section 11.1 to the extent a claim arises from a Security Incident or from any act or omission of Prigil or its subcontractors for which Prigil is responsible under Section 11.2." This limits the expansion to claims truly arising from Lameith's own data collection practices.

**Recommended fix:** Acceptable as drafted given the carve-out, but Lameith should ensure its own data collection practices (passenger meal preferences, special requests) comply with all applicable privacy laws and that airline customer contracts clearly allocate data collection responsibility. No amendment needed, but flag for the client's privacy compliance team.

---

## Issue 10 — Agreement §3.4 Exclusivity Survives Termination (Expressly Listed in §15.4)

**Where:** Agreement §§3.4, 15.4

**What happened:** Section 15.4 (Survival) expressly lists "Section 3.4" as surviving expiration or termination. Combined with §3.4's own language ("During the Term and for a period of twenty-four (24) months after the expiration or termination"), the exclusivity is doubly confirmed as a post-termination obligation.

**Why it matters:** This reinforces Issue 5. The 24-month post-termination exclusivity is not merely an interpretive question—it is expressly preserved. Lameith is locked out of the catering software market (worldwide) for 2 years after any termination, even if Prigil caused the termination.

**Recommended fix:** Same as Issue 5. Negotiate a reduction or deletion of the post-termination tail, particularly where termination is caused by Prigil's breach or insolvency.

---

## Issue 11 — SLS §2.4 Monitoring: Prigil Controls the Measurement

**Where:** SLS §2.4

**What happened:** "Prigil shall measure Availability using automated synthetic monitoring tools." The tools test at intervals of no more than 1 minute from at least 2 locations. Downtime begins at the earlier of (a) the first failed test confirmed by a second consecutive failed test, or (b) the time Lameith reports the Downtime.

**Why it matters:** Prigil controls the monitoring infrastructure. While SLS §2.5 provides that "Prigil's monitoring records are not conclusive" and Lameith's contemporaneous records are "taken into account," the practical burden is on Lameith to maintain its own records (kitchen incident logs, screen captures, support tickets) to challenge Prigil's measurements. If Lameith's kitchen staff do not systematically log outages, Lameith may struggle to prove Downtime that Prigil's monitoring missed.

**Recommended fix:**
- Ensure Lameith's kitchen operations teams maintain a simple incident log (time of outage, functions affected, time of restoration) for every disruption, even minor ones.
- Request from Prigil (under SLS §7.2) the raw monitoring data monthly to cross-check against Lameith's logs.
- Consider negotiating a provision that if Lameith reports Downtime and Prigil's monitoring shows no corresponding failure, the burden shifts to Prigil to explain the discrepancy.

---

## Issue 12 — NDA Disclosure Period May Have Ended

**Where:** NDA §9.1

**What happened:** The NDA's Disclosure Period ends on the earlier of (a) the second anniversary of the NDA Effective Date (July 14, 2025 + 2 years = **July 14, 2027**), or (b) termination by either party. As of the Amendment date (September 14, 2026), the NDA is still within its Disclosure Period. However, it will expire on July 14, 2027 unless terminated earlier.

**Why it matters:** The NDA protects information exchanged during the evaluation phase (demonstrations, scoping workshop, security questionnaires, sample data). Once the Disclosure Period ends, no *new* information is covered by the NDA. However, the obligations for information already disclosed continue for 3 years after the end of the Disclosure Period (NDA §9.2), i.e., until July 14, 2030. The License Agreement's own confidentiality provisions (§13) cover information exchanged under the definitive agreements and have a 5-year post-termination tail. There is no gap in protection for information already disclosed, but Lameith should be aware that the NDA will not cover any new pre-contractual disclosures after July 14, 2027 (unlikely to be an issue given the agreements are already signed).

**Recommended fix:** No action required. The License Agreement §13 provides ongoing protection. Note for the file.

---

## Issue 13 — SOW §7.2 Assumptions: Risk of Change Orders

**Where:** SOW §7.2

**What happened:** The Implementation Fees assume: (a) airline customer feeds in standard formats (IATA SSIM, SFTP/API, or Prigil's CSV template per Exhibit A.2); (b) legacy data in delimited text or spreadsheet formats; and (c) no more than 4 airline customer specification libraries require bespoke configuration. If any assumption is wrong, "either party may request a change order under Section 9."

**Why it matters:** If Lameith's airline customers provide feeds in non-standard formats, or if legacy data is in a more complex format (e.g., proprietary database exports), or if more than 4 specification libraries need bespoke work, Prigil can issue a change order with additional fees at the rates in SOW §4.4(d) (up to $285/hour for a Solution Architect). Given that Lameith currently uses "a combination of legacy on-premises tools, spreadsheets and manual processes" that "differ from kitchen to kitchen" (Term Sheet §3.2), there is a real risk that the data migration assumptions will prove incorrect.

**Recommended fix:**
- Before the BOS and PHL data migrations begin, confirm with Lameith's IT team that legacy data is in the assumed formats.
- Confirm with each airline customer that their feeds conform to Exhibit A.2.
- If any assumption is at risk, proactively negotiate a fixed-fee change order rather than allowing hourly billing.
- Track all change orders and ensure they are signed by authorized representatives (SOW §9.1; Agreement §4.6).

---

## Issue 14 — Amendment §4.2 Tabletop Exercise: One-Sided Obligation on Prigil

**Where:** Amendment §4.2 (adding to Agreement §8.3)

**What happened:** "Prigil shall, at least once in each Term year and at Licensee's request, participate with Licensee in a joint tabletop exercise simulating a Security Incident affecting Licensee Data, and shall provide Licensee with a written summary of any lessons learned and corrective actions identified."

**Why it matters:** This is favorable to Lameith. However, note that it is "at Licensee's request"—Lameith must actually request the exercise. If Lameith does not request it, Prigil has no obligation to initiate. Also, the exercise is a "tabletop" (discussion-based), not a technical penetration test or failover drill. It does not replace the annual penetration testing required by Agreement §8.3 or the BCDR testing required by Agreement §5.5 / SLS §10.3.

**Recommended fix:** Calendar an annual request for the tabletop exercise (e.g., Q1 each year). Ensure the written summary is filed and any corrective actions are tracked to completion. This is a low-cost, high-value assurance activity.

---

## Items I Cannot Resolve From the Documents Alone

| # | Item | What I Need |
|---|---|---|
| A | **Acceptance dispute (Issue 3):** Was the Readiness Notice actually *received* by Lameith on March 2, 2026, or later? Was there any defect in the Readiness Notice (e.g., missing items required by SOW §5.1) that would toll the 10-Business-Day period? | The Readiness Notice itself, delivery/receipt records, and any correspondence between March 2 and March 24, 2026. |
| B | **Sorvant Transaction status (Issue 4):** Has the transaction closed? What are the closing conditions? Has Prigil been asked for consent under §18.2? | The stock purchase agreement (or a summary), and any correspondence with Prigil regarding consent. |
| C | **Project Plan (SOW §6.3):** Was a Project Plan delivered within 15 Business Days of November 3, 2025? What are the target Go-Live dates for BOS and PHL? | The Project Plan document. |
| D | **Insurance certificate (Amendment §3.2):** Did Prigil deliver the updated cyber insurance certificate within 30 days of September 14, 2026 (i.e., by October 14, 2026)? | The certificate or confirmation of delivery. |
| E | **Milestone 3 invoice:** Has Prigil invoiced the $310,000 Milestone 3 fee? If so, has Lameith paid or disputed it? | Invoice records and payment/dispute correspondence. |
| F | **Second or third Readiness Notice:** Has Prigil delivered any further Readiness Notices after the initial one? If so, when, and has Lameith responded? | Correspondence and notices. |
| G | **BOS/PHL travel expenses (SOW §4.6):** Have any expenses been incurred or invoiced for BOS/PHL travel? Are they within the $60,000 cap? | Expense reports and invoices. |
| H | **Airline customer feed formats (SOW §7.2, Exhibit A.2):** Do Lameith's actual airline customers provide feeds in the assumed standard formats? | Confirmation from Lameith's operations/IT team. |

---

## Priority Action Items

1. **Immediately:** Fix the §12.3(a) cross-reference error (Issue 1). Draft a proposed amendment or side letter.
2. **Before Sorvant closing:** Obtain Prigil's written consent to the Change of Control under §18.2 (Issue 4).
3. **This week:** Escalate the acceptance dispute through the steering committee (SOW §6.5) with a clear statement of Lameith's position and the factual basis (Issue 3).
4. **Next renewal negotiation cycle:** Address the Operating Hours mismatch (Issue 2) and the exclusivity overreach (Issues 5, 10).
5. **Ongoing:** Implement internal incident logging (Issue 11), calendar the tabletop exercise (Issue 14), and track the non-renewal notice deadline (Issue 5).