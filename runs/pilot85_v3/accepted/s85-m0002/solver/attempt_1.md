# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Lameith Flight Kitchens, Inc. — Review of GalleyOps Software License Arrangement with Prigil Software Systems, LLC

---

## SUMMARY OF DOCUMENTS REVIEWED

| # | Document | Date |
|---|---|---|
| 1 | Mutual Nondisclosure Agreement | July 14, 2025 |
| 2 | Term Sheet (non-binding) | September 22, 2025 |
| 3 | Software License Agreement | November 3, 2025 |
| 4 | Statement of Work | November 3, 2025 |
| 5 | Service Level Schedule | November 3, 2025 |
| 6 | Amendment No. 1 | September 14, 2026 |
| 7 | Office Lease (Ashcombe Gateway Center) | February 12, 2024 |

---

## ISSUE 1 — EXCLUSIVITY: MATERIAL DEVIATION FROM TERM SHEET

**Where:** License Agreement §3.4; Term Sheet §§6.1–6.2.

**The problem.** The Term Sheet agreed in principle to a narrow exclusivity:

> "Lameith will source its **galley inventory forecasting software** exclusively from Prigil. The exclusivity will be limited to **galley inventory forecasting software** at **JFK, BOS and PHL kitchens**, **during the initial term only**." (Term Sheet §6.1)

> "Exclusivity will not extend to any other category of software or to any other location, and will not continue after the initial term." (Term Sheet §6.2)

The executed License Agreement §3.4 is dramatically broader:

> "During the Term and for a period of **twenty-four (24) months after** the expiration or termination of this Agreement for any reason, Licensee shall not, and shall cause its Affiliates not to, directly or indirectly license, subscribe to, procure, **develop (whether internally or through any third party)** or use **any software, platform or application for catering production, inventory, menu planning or flight provisioning** from or with any person other than Prigil, **at any location worldwide**."

The deviations are:

| Dimension | Term Sheet | License Agreement §3.4 |
|---|---|---|
| Software categories | Galley inventory forecasting only | Catering production, inventory, menu planning, AND flight provisioning |
| Geographic scope | JFK, BOS, PHL only | Any location worldwide |
| Duration | Initial Term only | Term + 24-month tail |
| Internal development | Not restricted | Expressly restricted ("develop (whether internally or through any third party)") |
| Affiliates | Not mentioned | Expressly bound |

**Why it matters for Lameith.** Lameith is locked into Prigil for every core operational software category, at every location it may ever open, for the entire 60-month term plus a 24-month tail (minimum 72 months), and it cannot even build an internal tool to replace or supplement GalleyOps. If the Sorvant Transaction adds new kitchens or Lameith's Affiliates open facilities, they are all swept in. The 24-month post-termination tail means that even if Lameith exits the relationship, it cannot migrate to a competing platform for two years — a significant operational risk for a business whose entire production planning depends on this software.

**Recommended fix.** Negotiate a restatement of §3.4 to conform to the Term Sheet: limit exclusivity to galley inventory forecasting software, at the three specified kitchens, during the Initial Term only. If Prigil insists on broader scope, at minimum: (a) remove the 24-month tail; (b) carve out internal development; (c) limit geographic scope to kitchens actually covered by the license; and (d) make the provision subject to a material-adverse-impact qualifier so it does not apply if Prigil is in material breach.

---

## ISSUE 2 — SERVICE LEVEL COVERAGE GAP: "OPERATING HOURS" DEFINITION CONFLICT

**Where:** License Agreement §1.1 (definition of "Operating Hours"); Statement of Work §1.2 (alternative definition); Service Level Schedule §§1.2, 2.1, 2.2, 5.4.

**The problem.** The Agreement defines:

> "**Operating Hours**" means 8:00 a.m. to 6:00 p.m. Eastern Time, Monday through Friday, excluding New York bank holidays. (License Agreement §1.1)

The SOW defines a different term for its own purposes:

> "**Operating Hours**" means, **for purposes of this Statement of Work only**, the production hours of Licensee's kitchens. Those hours are 03:00 to 23:00 local time at the relevant kitchen, seven days a week. (SOW §1.2)

The SLS does not define "Operating Hours" independently. Its §1.2 states: "Capitalised terms used but not defined in this Schedule have the meanings given in the Agreement." The SLS uses "Operating Hours" in:

- The definition of "Downtime" (§1.2)
- The Availability Commitment (§2.1): "available to Authorized Users at each of Licensee's kitchens for at least 99.5% of **Operating Hours**"
- The Availability calculation (§2.2): "Scheduled Minutes" = "total number of minutes of **Operating Hours**"
- Response/Resolution coverage for Severity 2, 3, and 4 incidents (§5.4)

Under the order of precedence (License Agreement §19.4: amendments → License Agreement → SLS → SOW), the Agreement's definition controls. The SOW's broader definition is expressly limited to "this Statement of Work only."

**The practical effect.** Lameith's kitchens operate 03:00–23:00, seven days a week (140 hours/week). The SLA availability commitment covers only 08:00–18:00 ET, Monday–Friday (50 hours/week). The SLA therefore covers approximately **36% of the time Lameith actually needs the platform**. Downtime at 2 a.m. on a Saturday — when flight kitchens are in full production — does not count toward the availability calculation and does not trigger service credits. Severity 2, 3, and 4 incidents occurring outside 8 a.m.–6 p.m. ET on weekdays are not subject to the response and resolution targets.

Only Severity 1 incidents (total platform or Critical Function failure with no workaround) receive 24/7 coverage (SLS §5.4).

**Why it matters for Lameith.** A flight kitchen that cannot generate production plans or galley load lists at 4 a.m. on a Sunday cannot cater the morning departures. The current SLA provides no contractual remedy (no service credit, no termination trigger) for outages during the 64% of the week when Lameith is actually operating but the SLA is not measuring.

**Recommended fix.** Amend the SLS (or the Agreement's definition of "Operating Hours") to align with Lameith's actual production hours: 03:00 to 23:00 local time at each kitchen, seven days a week. At minimum, the Availability Commitment and Downtime calculation should use the SOW's definition. If Prigil resists a full 24/7 commitment, negotiate a tiered structure: 99.5% during kitchen production hours, with a lower (e.g., 99.0%) commitment for the remaining hours, and 24/7 response for all Severity 1 and Severity 2 incidents.

---

## ISSUE 3 — CHANGE OF CONTROL: PRIGIL'S CONSENT NOT OBTAINED

**Where:** License Agreement §18.2; Amendment No. 1, Recital C.

**The problem.** Amendment No. 1, Recital C discloses:

> "Lameith Holdings LLC, the sole shareholder of Licensee, has entered into a stock purchase agreement dated June 15, 2026 with Sorvant Aviation Group, Inc. Under that agreement, Sorvant Aviation Group, Inc. will acquire all of the issued and outstanding equity of Licensee, subject to the satisfaction of the closing conditions set out in it (the 'Sorvant Transaction')."

License Agreement §18.2 provides:

> "Any direct or indirect Change of Control of a party shall be deemed an assignment of this Agreement by that party for purposes of Section 18.1."

Section 18.1 requires "the prior written consent of the other party" for any assignment. Section 18.2 further specifies that consent "shall be effective only if given in a writing signed by an authorized officer of the consenting party that expressly references this Section 18.2."

If a Change of Control occurs without consent:

> "the other party may terminate this Agreement by giving ten (10) days' written notice to the party that underwent the Change of Control, at any time after the Change of Control occurs." (License Agreement §18.2)

The Amendment acknowledges the Sorvant Transaction in a recital but **does not obtain Prigil's consent to the Change of Control**. No consent is attached or referenced.

**Why it matters for Lameith.** When the Sorvant Transaction closes, Prigil will have the right to terminate the entire Agreement (license, SOW, SLS) on ten days' notice. This would deprive Lameith of the GalleyOps platform mid-implementation, with the Core Platform still disputed and not Accepted. The ten-day window is extremely short for a business that depends on this platform for daily flight catering operations at three airports.

**Recommended fix.** Before the Sorvant Transaction closes, obtain Prigil's written consent to the Change of Control in the form required by §18.2 (signed by an authorized officer, expressly referencing §18.2). This should be a condition to closing in the stock purchase agreement. If Pril refuses consent, negotiate a waiver or a provision that the Change of Control will not be deemed an assignment where the acquirer assumes the Agreement in writing.

**CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE:** We do not have the stock purchase agreement with Sorvant. We cannot confirm whether Prigil's consent is a closing condition, whether Sorvant has agreed to assume the Agreement, or whether Prigil has informally indicated it will consent. This needs to be confirmed with the client and with Sorvant's deal team immediately.

---

## ISSUE 4 — DEEMED ACCEPTANCE DISPUTE: REJECTION NOTICE APPEARS LATE

**Where:** SOW §§5.1, 5.3; Amendment No. 1, Recitals E–F and §6.

**The problem.** The timeline:

- **March 2, 2026 (Monday):** Prigil delivers Readiness Notice (Amendment Recital E).
- **SOW §5.3:** Licensee must deliver a Rejection Notice "within ten (10) Business Days after receipt of a Readiness Notice."
- Counting 10 Business Days from March 2, 2026 (a Monday): March 3, 4, 5, 6, 9, 10, 11, 12, 13, **16**. The deadline is **March 16, 2026**.
- **March 24, 2026:** Licensee delivers Rejection Notice (Amendment Recital E) — **8 Business Days after the deadline**.

SOW §5.3 provides:

> "If Licensee does not deliver a Rejection Notice within that period, the Core Platform shall be **deemed accepted** on the last day of that period."

On its face, the Core Platform was deemed accepted on **March 16, 2026**.

Amendment Recital F states: "Licensee maintains that the Core Platform has not been Accepted. The parties have not reached agreement on that matter." Amendment §6.1 preserves both parties' positions and provides that nothing in the Amendment constitutes Acceptance.

**Why it matters for Lameith.** If Prigil successfully argues deemed acceptance:

1. **Warranty Period** began March 16, 2026 (90 days from Acceptance, per Agreement §1.1). It will expire approximately June 14, 2026. After that, only the general warranty in §10.2 ("thereafter for the remainder of the Term") applies, which is narrower.
2. **Milestone 3** ($310,000) is achieved (SOW §5.5(a)) and the fee becomes due.
3. **SOW §5.4 (Repeated Failure)** no longer applies: "The rights in this Section 5.4 apply only before Acceptance of the Core Platform." Lameith loses the right to terminate the SOW and recover all Implementation Fees if the platform fails a third time.
4. **Phase 2 and Phase 3 deployments** are triggered (SOW §5.5(c)): "Prigil shall proceed with the Phase 2 and Phase 3 deployments in accordance with the Project Plan."

If Lameith's position prevails (no Acceptance), it retains all of the above leverage.

**Recommended fix.** This is an active dispute that cannot be resolved from the documents alone. Lameith should:
- Assess whether it has a colorable argument that the Rejection Notice was timely (e.g., if "receipt" of the Readiness Notice was later than March 2 due to delivery method, or if a holiday intervened).
- If the notice was genuinely late, evaluate the commercial and legal consequences of deemed acceptance and determine whether to (a) accept the platform and shift focus to defect correction under the warranty, or (b) press the dispute through the escalation mechanism (Agreement §19.3) or the steering committee (SOW §6.5).
- Ensure that the $310,000 Milestone 3 fee is not paid until the acceptance question is resolved, invoking the disputed-invoice procedure (Agreement §7.4) if Prigil invoices it.

**CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE:** We do not have the actual Readiness Notice or Rejection Notice, the Project Plan, or any correspondence between the parties about the timeliness issue. We cannot confirm the exact date Prigil delivered the Readiness Notice or the method of delivery.

---

## ISSUE 5 — LIABILITY CAP MAY APPLY TO NEW DATA SECURITY INDEMNITY (DRAFTING ERROR)

**Where:** License Agreement §12.3(a); Amendment No. 1 §2.1 (restated §11).

**The problem.** Original License Agreement §12.3(a) provides that the liability cap and exclusion of indirect losses do not apply to:

> "(a) a party's obligations under **Section 11.1**"

In the original Agreement, §11.1 was **Prigil's IP indemnity** to Licensee. The uncapped treatment was intended to protect Lameith's remedy for IP infringement.

The Amendment deleted and restated Section 11 in its entirety (Amendment §2.1). In the restated Section 11:

- **§11.1** = Licensee's indemnity to Prigil (IP infringement of Licensee Data/Materials, data collection violations, breach of use restrictions)
- **§11.2(a)** = Prigil's IP indemnity to Licensee
- **§11.2(b)** = Prigil's **new Data Security indemnity** to Licensee

The Amendment did not conform §12.3(a). It still references "Section 11.1," which now means **Licensee's** indemnity obligation. The practical result:

- Licensee's indemnity to Prigil is **uncapped** (correct — you don't cap your own obligation).
- Prigil's IP indemnity (§11.2(a)) is **subject to the cap** (unintended — the original §11.1 was uncapped).
- Prigil's Data Security indemnity (§11.2(b)) is **subject to the cap** (unintended — this is the entire point of the Amendment).

The cap under §12.1 is "the total amount of fees paid or payable in the 12 months preceding the event giving rise to the claim" — approximately **$684,000** (one year of subscription fees) plus any implementation fees paid in that period.

**Why it matters for Lameith.** The Data Security indemnity was negotiated specifically in response to the Sorvant Transaction's due diligence (Amendment Recital D). It covers third-party claims from airline customers, passengers, and regulators, plus notification costs, credit monitoring, call center, and forensic investigation. A single data breach affecting airline passenger data across three airports could easily generate costs and liabilities well in excess of $684,000. If the cap applies, Lameith's express indemnity remedy is largely illusory.

**Recommended fix.** Amend §12.3(a) to read: "a party's obligations under **Section 11**" (the entire restated indemnification section), or specifically add "Section 11.2" to the list of exclusions from the cap. This should be done by a short side letter or Amendment No. 2. Given that the Amendment was signed only recently (September 14, 2026) and the error is apparent on the face of the documents, Prigil should have little resistance to correcting it.

---

## ISSUE 6 — AUTO-RENEWAL FOR SUCCESSIVE 60-MONTH TERMS

**Where:** License Agreement §14.2; SOW §2.1; Term Sheet §§7.2–7.4.

**The problem.** The Initial Term is 60 months (SOW §2.1). License Agreement §14.2 provides:

> "Upon expiration of the Initial Term, this Agreement shall **automatically renew** for successive renewal terms, **each equal in length to the Initial Term** (each, a 'Renewal Term'), unless either party gives the other written notice of non-renewal at least **thirty (30) days** before expiration of the then-current term."

The Term Sheet (§7.4) said: "The parties will agree the length of any renewal term, and the pricing for it, in the Definitive Agreements." The definitive agreements made the renewal term 60 months with a 4% price cap (SOW §4.5).

**Why it matters for Lameith.** Lameith faces a repeating 5-year commitment with only a 30-day window to exit. If the client's calendar or legal team misses the deadline, Lameith is locked in for another 60 months. Combined with the exclusivity provision (Issue 1), a missed non-renewal notice could extend the lock-in to 72+ months per cycle. The 30-day notice period is short relative to the 60-month commitment it controls.

**Recommended fix.** At minimum, Lameith should:
- Calendar the non-renewal deadline (30 days before the end of each term) with multiple internal reminders.
- Negotiate an extension of the non-renewal notice period to 90 or 120 days.
- Consider negotiating a right to terminate for convenience after the Initial Term with 180 days' notice and a pro-rata refund, in lieu of the auto-renewal structure.

---

## ISSUE 7 — SUBSCRIPTION FEES RUNNING SINCE EFFECTIVE DATE DESPITE NO ACCEPTANCE

**Where:** SOW §§2.1–2.2, 4.1; License Agreement §7.2.

**The problem.** SOW §2.2: "Licensee's subscription to the Licensed Software begins on the Effective Date." SOW §4.1: "Prigil shall invoice the first annual Subscription Fee on the Effective Date." The Effective Date is November 3, 2025. The annual fee is $684,000.

The Core Platform has not been Accepted (Issue 4). Prigil delivered its first Readiness Notice only on March 2, 2026 — nearly four months after the Effective Date. Lameith has been paying (or owing) $684,000/year for a platform that was not ready for production use during at least the first several months of the subscription period.

SOW §5.7 provides that production use before Acceptance "does not constitute Acceptance" and that "the Service Level Schedule applies" during such use. But the SLS's first Measurement Period begins "on the date on which Prigil first provides production access to the Core Platform for any kitchen" (SLS §1.2), which appears to have been around March 2026 at the earliest.

**Why it matters for Lameith.** Lameith is paying full subscription fees for a period during which the platform was not available or functional. There is no provision in the documents that abates or credits subscription fees for the pre-Go-Live period. The implementation fees (milestone-based) compensate Prigil for the build work, but the subscription fee is for the right to use the hosted platform — a right Lameith could not exercise until production access was provided.

**Recommended fix.** Seek a credit or abatement of Subscription Fees for the period from the Effective Date (November 3, 2025) until the first production Go-Live at JFK. This could be structured as:
- A service credit under the SLS (if production access was provided but the platform was not meeting the Availability Commitment); or
- A commercial credit negotiated as part of resolving the Acceptance dispute (Issue 4); or
- A claim for breach of the implied obligation that the platform be available for subscription use during the Subscription Period.

**CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE:** We do not know the exact date Prigil first provided production access to the Core Platform at JFK, or whether Lameith has already paid the first $684,000 invoice. We need to confirm the payment status and the actual Go-Live date.

---

## ISSUE 8 — SECURITY INCIDENT NOTIFICATION: 48-HOUR WINDOW

**Where:** License Agreement §8.4; Amendment No. 1 §4.1.

**The problem.** The base Agreement requires Prigil to notify Lameith of a Security Incident "without undue delay, and in any event within **forty-eight (48) hours** after becoming aware" (Agreement §8.4). The Amendment improves the mechanics (telephone + email to a designated security contact, followed by written notice, with specific content requirements) but does not shorten the 48-hour outer limit.

**Why it matters for Lameith.** Lameith processes personal information of airline passengers (meal preferences, dietary requirements, itineraries). If Lameith's airline customers or applicable data protection laws (e.g., state breach notification statutes) require Lameith to notify individuals or regulators within 24 or 72 hours, a 48-hour notification from Prigil leaves Lameith very little time to assess, prepare, and issue its own notifications. The 48-hour clock starts when Prigil "becomes aware" — not when the incident occurred — so the actual delay from incident to Lameith's notice could be significantly longer.

**Recommended fix.** Negotiate a reduction to 24 hours (or "without undue delay and in any event within 24 hours"). Alternatively, add a provision that if Prigil determines the Security Incident involves personal information, the notification deadline is 24 hours. Also confirm that Lameith's airline customer contracts do not impose shorter notification obligations that Prigil's 48-hour window would make impossible to meet.

**CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE:** We do not have Lameith's contracts with its airline customers. We cannot confirm whether they impose data breach notification deadlines shorter than 48 hours.

---

## ISSUE 9 — SOW §5.4 "REPEATED FAILURE" RIGHT MAY BE UNAVAILABLE

**Where:** SOW §5.4; Amendment No. 1, Recital F and §6.1.

**The problem.** SOW §5.4 gives Lameith the right to terminate the SOW (and recover all Implementation Fees) if the Core Platform fails Acceptance testing a third time. However:

> "The rights in this Section 5.4 apply only **before Acceptance** of the Core Platform." (SOW §5.4, last sentence)

If Prigil prevails on the deemed-acceptance argument (Issue 4), this termination right is lost. Even if Lameith prevails, the right is only triggered after a **third** Readiness Notice and Rejection. Currently, there has been only one Readiness Notice (March 2, 2026) and one Rejection Notice (March 24, 2026).

**Why it matters for Lameith.** Lameith's strongest contractual lever to exit the implementation and recover the $1,240,000 in Implementation Fees is contingent on (a) the Core Platform not being deemed accepted, and (b) two more cycles of Readiness Notice / Rejection. If Prigil is making slow progress on corrections (Amendment §6.2 requires continued correction and weekly status reports but sets no deadline), Lameith could be stuck in a prolonged implementation limbo.

**Recommended fix.** In the next amendment or side letter, add a deadline for Prigil to achieve Acceptance (e.g., 90 or 120 days from the Amendment Effective Date), failing which Lameith may terminate the SOW under §5.4 regardless of the number of Readiness Notices, or treat the failure as a material breach under Agreement §14.3.

---

## ISSUE 10 — NDA DISCLOSURE PERIOD EXPIRY

**Where:** Mutual NDA §9.1.

**The problem.** The NDA's Disclosure Period ends on the earlier of (a) July 14, 2027 (second anniversary) or (b) written termination notice. The NDA is still in effect. Information exchanged during the evaluation phase (July 2025 – November 2025) remains protected.

**Why it matters for Lameith.** This is not a problem per se, but it is worth noting that the NDA's confidentiality obligations (3 years after the Disclosure Period, per §9.2) will expire no later than July 14, 2030. The License Agreement's confidentiality obligations (§13.6) run for 5 years after the Term (i.e., at least until November 2035). If the NDA expires before the License Agreement, any information that was shared under the NDA but is not also "Confidential Information" under the License Agreement (e.g., information about Prigil's other customers, product roadmaps shared during the evaluation) would lose its contractual protection.

**Recommended fix.** No immediate action required. But when the NDA Disclosure Period is approaching expiry (mid-2027), confirm that all sensitive information from the evaluation phase is captured within the License Agreement's definition of Confidential Information (§13.1) or otherwise protected.

---

## ISSUE 11 — OFFICE LEASE: NO CONFLICT IDENTIFIED

**Where:** Office Lease §§10.3, 10.4.

The Sorvant Transaction (change of control of Lameith) does not trigger an assignment under the lease. Section 10.3(c) expressly provides: "A transfer of equity interests in Tenant or in any entity controlling Tenant is not an assignment of this Lease." Section 10.3 also permits occupancy by persons "in connection with a sale, issuance or transfer of any equity interest in Tenant."

No action required. The lease is not affected by the Change of Control issue described in Issue 3.

---

## ISSUE 12 — AMENDMENT §2.3: RETROACTIVE APPLICATION OF NEW INDEMNITIES

**Where:** Amendment No. 1 §2.3.

> "Section 11 of the Agreement as restated by Section 2.1 applies to claims **first made on or after the Amendment Effective Date, including claims arising from events occurring before the Amendment Effective Date**."

**Why it matters for Lameith (positively).** This means the new Data Security indemnity (§11.2(b)) covers Security Incidents that occurred before September 14, 2026, as long as the claim is first made on or after that date. If a data breach occurred during the implementation period (November 2025 – September 2026) and a third-party claim arises now, Lameith can invoke the indemnity. This is favorable and should be noted for the client's risk file.

However, this benefit is undermined by Issue 5 (the cap may apply to §11.2).

---

## ITEMS REQUIRING INFORMATION NOT IN THE DOCUMENTS

| # | Item Needed | Why |
|---|---|---|
| A | Sorvant stock purchase agreement | Confirm whether Prigil's consent to Change of Control is a closing condition; confirm whether Sorvant will assume the Agreement |
| B | Actual Readiness Notice (March 2, 2026) and proof of delivery | Determine exact date of "receipt" for purposes of the 10-Business-Day rejection deadline |
| C | Actual Rejection Notice (March 24, 2026) and proof of delivery | Confirm content and delivery method |
| D | Project Plan (SOW §6.3) | Confirm scheduled Go-Live dates and whether Prigil is in delay |
| E | Payment records for Subscription Fees and Implementation Fee milestones | Determine what has been paid and whether the Milestone 3 fee has been invoiced |
| F | Lameith's airline customer contracts | Confirm data breach notification deadlines and any flow-down requirements |
| G | Any correspondence between the parties regarding Acceptance status | Understand the current state of the dispute and whether Prigil has asserted deemed acceptance |
| H | Prigil's current SOC 2 Type II report | Confirm the hosting environment remains compliant (Agreement §5.3, §8.6) |
| I | Certificate of insurance for the increased $10M cyber policy (Amendment §3.2) | Confirm Prigil delivered it within 30 days of September 14, 2026 (i.e., by October 14, 2026) |

---

## PRIORITY RECOMMENDATIONS

1. **Immediately** (before Sorvant closing): Secure Prigil's written consent to the Change of Control in the form required by §18.2. Make it a condition to closing. *(Issue 3)*
2. **Urgently**: Correct the cross-reference in §12.3(a) so that Prigil's indemnities under restated §11.2 are excluded from the liability cap. *(Issue 5)*
3. **This quarter**: Resolve the Acceptance dispute. Determine Lameith's position (assert no acceptance, or accept and shift to warranty/defect correction). If asserting no acceptance, prepare for Prigil to argue deemed acceptance. *(Issue 4)*
4. **Next amendment cycle**: Renegotiate the exclusivity provision (§3.4) to conform to the Term Sheet. *(Issue 1)*
5. **Next amendment cycle**: Fix the Operating Hours definition so the SLA covers Lameith's actual production hours. *(Issue 2)*
6. **Administrative**: Calendar the non-renewal deadline (30 days before end of each 60-month term). *(Issue 6)*