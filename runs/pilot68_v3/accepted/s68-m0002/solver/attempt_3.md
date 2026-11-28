# MEMORANDUM

**To:** Partner
**From:** Associate
**Re:** Tailosk Linen & Uniform Services, Inc. – Review of Voupourt Software License Arrangement
**Date:** [Current]

---

## Summary

I have reviewed all nine documents in the matter folder. I identify twelve issues, ranked by priority. The most urgent is that Tailosk's Rejection Notice of the Production Release appears to be untimely, triggering deemed acceptance under the Quality Agreement and likely making the $74,600 acceptance milestone payable. A second critical issue is that the Customer Data indemnity in the Side Letter is uncapped, creating potentially unlimited exposure for Tailosk in the event of a data breach at Licensor's facility.

---

## Issue 1 – Deemed Acceptance of the Production Release (CRITICAL)

**Where:** Quality Agreement §5.3; Implementation Project Plan §5.2 (Milestone M9); Amendment No. 1, Recital C; Order Form No. 001 §3.4.

**Facts:** The Production Release was delivered on April 6, 2026 (confirmed in Amendment No. 1, Recital B and Project Plan Milestone M9). Section 5.3 of the Quality Agreement gives Licensee fifteen (15) Business Days after the Delivery Date to issue a Rejection Notice. Counting Business Days from Monday, April 6, 2026, the deadline falls on Monday, April 27, 2026. The Rejection Notice referenced in Amendment No. 1, Recital C is dated May 14, 2026 – seventeen calendar days after the deadline.

**Why it matters:** Under Quality Agreement §5.3, failure to reject within the window results in deemed acceptance. The consequences are:

- Tailosk loses the right to elect a full refund of Implementation Fees under §5.3(b).
- The 40% Implementation Fee milestone ($74,600) becomes invoiceable under Order Form §3.4 and Quality Agreement §5.7.
- Tailosk's remaining remedy for a non-conforming release is the software warranty in Agreement §11.2: Licensor must correct the non-conformity within the Exhibit A response/resolution times, and if a *material* non-conformity is not corrected within sixty (60) days after notice, Tailosk may terminate the affected Order Form and recover prepaid Subscription Fees. This is a narrower remedy than the rejection right.

**Recommended fix:**
1. Immediately determine whether the $74,600 milestone invoice has been received. If so, assess whether it can be disputed in good faith under Agreement §6.3 (the dispute must be notified before the due date).
2. Send a formal notice under Agreement §11.2 identifying the specific non-conformities from the Rejection Notice as a material failure of the Software warranty, starting the 60-day correction clock.
3. Preserve all evidence of the non-conformities (test results, defect logs, parallel-processing data) in case the 60-day period expires without correction.
4. Consider whether Licensor's delivery of a non-conforming release while open Severity 1 or 2 defects existed (if applicable) constitutes a separate material breach under Agreement §9.3, independent of the acceptance procedure.

---

## Issue 2 – Uncapped Customer Data Indemnity (CRITICAL)

**Where:** Side Letter §3.1–3.2; Agreement §12.2–12.3(a); Agreement §7.4, §7.6.

**Facts:** Side Letter §3.1 requires Licensee to "defend, indemnify and hold harmless" Licensor against "all Claims arising out of or relating to the Customer Data," including claims by Healthcare Customers, individuals, and regulators (§3.2). Section 3.2(f) expressly includes "any alleged violation of Data Protection Laws in connection with the Customer Data."

Agreement §12.3(a) provides that the liability cap in §12.2 "does not apply to... each party's indemnification obligations under this Agreement." Because the Side Letter is incorporated into the Agreement (Side Letter §5.1), the §3.1 indemnity is an "indemnification obligation under this Agreement" and is therefore **uncapped**.

**Why it matters:** If Licensor suffers a security breach in the Hosted Environment – for example, a failure of the encryption, access controls, or subprocessor safeguards that Licensor is required to maintain under Agreement §7.4 and Exhibit B – and a Healthcare Customer or state regulator brings a claim against Licensor, Tailosk would be contractually obligated to defend and indemnify Licensor for that claim, with no cap on its exposure. This is despite the fact that the breach was caused by Licensor's own failure to meet its security obligations.

The Side Letter §2.5 states that it "does not reduce Licensor's obligations under Section 7," but it does not condition the §3.1 indemnity on Licensor's compliance with those obligations. The indemnity is triggered by the claim "arising out of or relating to" the Customer Data, not by Licensee's fault.

**Recommended fix:**
1. Negotiate an amendment to Side Letter §3.1 to add a fault-based qualifier: the indemnity should not apply to the extent a Claim arises from Licensor's breach of Section 7 (Customer Data and Security), its gross negligence, or its willful misconduct.
2. In the interim, ensure that Tailosk's own cyber and technology E&O insurance (if any) covers defense costs for third-party data claims, and confirm that the policy does not exclude claims arising from a service provider's breach.
3. Track Licensor's compliance with its security obligations (SOC 2 report delivery under §7.5, penetration test summaries under Exhibit B §B.5, subprocessor notices under §7.9) so that any gap can be documented and used to resist an indemnity claim.

---

## Issue 3 – Renewal Term Extended from 12 to 36 Months (HIGH)

**Where:** Term Sheet §5.2; Agreement §9.2.

**Facts:** The Term Sheet contemplated automatic renewal "for successive 12-month renewal terms" with non-renewal notice "at least ninety (90) days before the end of the initial term or the then-current renewal term." The final Agreement §9.2 provides for "successive thirty-six (36) month Renewal Terms" with non-renewal notice "not more than 180 days nor less than 150 days before the end of the then-current Initial Term or Renewal Term."

**Why it matters:** If Tailosk misses the narrow 30-day non-renewal window (between 150 and 180 days before term end), it is locked in for another three years rather than one. For the Initial Term ending January 31, 2029, the window is approximately September 3, 2028 to August 4, 2028. This is a material regression from the negotiated position and significantly reduces Tailosk's flexibility to switch vendors or renegotiate pricing.

**Recommended fix:**
1. Calendar the non-renewal notice window immediately (August 4 – September 3, 2028 for the Initial Term) and set internal reminders at T-6 months and T-4 months.
2. In any future negotiation with Voupourt (e.g., the Order Form for Acquired Plants), seek to revert the renewal term to 12 months or at least widen the notice window.
3. If the relationship is going well, this may be acceptable in exchange for other concessions, but Tailosk should be aware of the lock-in effect.

---

## Issue 4 – Ambiguous Renewal Pricing (HIGH)

**Where:** Term Sheet §5.3; Agreement §9.2; Order Form No. 001 §3.6.

**Facts:** The Term Sheet stated that renewal fees "will be subject to a cap on increases" of no more than CPI. The final Agreement §9.2 says renewals are "on the same terms" but does not define what happens to fees. Order Form §3.6 fixes the unit rates "for the Subscription Term described in Section 2.1," which the Order Form defines as the 36-month Initial Term. After the Initial Term, there is no express pricing mechanism for Renewal Terms.

**Why it matters:** "On the same terms" could mean (a) the same fixed rates continue (favourable to Tailosk), or (b) the same contractual structure applies, allowing Licensor to propose new rates (favourable to Licensor). The absence of a CPI cap or any pricing formula for Renewal Terms creates uncertainty and potential for a pricing dispute at the first renewal.

**Recommended fix:**
1. Before the non-renewal window opens, send a written request to Licensor confirming its understanding that "same terms" in §9.2 means the unit rates in Order Form §3.2 continue unchanged during any Renewal Term.
2. If Licensor disagrees, negotiate a side letter or amendment specifying the renewal pricing mechanism (e.g., CPI cap, fixed rates, or a maximum increase percentage).

---

## Issue 5 – Order Form for Acquired Plants Not Yet Executed (HIGH)

**Where:** Amendment No. 1 §3.1, §11.5; Agreement §2.4.

**Facts:** Amendment §3.1 provides that "the parties shall execute an Order Form covering the Acquired Plants, the related usage metrics and any additional Fees in accordance with Sections 2.3 and 2.4 of the Agreement." No such Order Form appears in the folder. The Amendment is dated June 1, 2026.

**Why it matters:** Without an Order Form:
- The usage metrics for the Dayton and Louisville Plants (number of RFID tags, route vehicles, named users) are not formally set, creating uncertainty about when excess-usage billing would trigger.
- Additional Subscription Fees are not agreed, so the financial commitment for the Acquired Plants is undefined.
- The Plant Management module unit rate ($38,400 per Plant per year under Order Form §3.2) presumably applies, but this is inferred rather than contracted.
- Implementation Fee milestones for the Acquired Plants are not set.

Tailosk has a right to use the Software at the Acquired Plants from the Amendment Effective Date (§3.1), but the commercial terms are in limbo.

**Recommended fix:**
1. Request that Licensor circulate a draft Order Form for the Acquired Plants promptly.
2. Ensure the Order Form specifies: (a) the licensed quantities for each Acquired Plant; (b) the annual Subscription Fee; (c) Implementation Fee milestones tied to the go-live dates in Amendment §4.3; and (d) whether the fixed-pricing protection in Order Form §3.6 extends to the Acquired Plants' fees.
3. Until the Order Form is executed, document all usage at the Acquired Plants to avoid any later dispute about excess usage.

---

## Issue 6 – Parent Guarantor Countersignature on Amendment Missing (MEDIUM)

**Where:** Amendment No. 1 §9.1–9.2; Parent Guaranty §4.2.

**Facts:** Amendment §9.1 requires Voupourt Holdings, Inc. to "countersign this Amendment in the space provided below" to confirm the Parent Guaranty extends to the amended obligations. §9.2 required delivery of the countersigned confirmation "on or before the Amendment Effective Date or, if later, within five (5) Business Days after Licensee's signature." The Guarantor Confirmation block on page 3 of the Amendment shows blank signature, name, title, and date fields.

**Why it matters:** Parent Guaranty §4.2 provides that the Guarantor's confirmation "is for evidentiary purposes only and is not a condition to the extension of this Guaranty to the modified obligations." So the Guaranty still covers the amended obligations regardless. However, the missing countersignature is a documentation gap that could create unnecessary friction if Tailosk ever needs to make a demand on the Guarantor – Voupourt Holdings could argue (incorrectly, given §4.2) that it never confirmed the extension.

**Recommended fix:**
1. Send a short letter to Voupourt Holdings requesting that it execute and return the Guarantor Confirmation page from Amendment No. 1.
2. File the returned confirmation with the Amendment.
3. Note that this is low-risk given §4.2, but it is a five-minute fix that removes a potential argument.

---

## Issue 7 – Standard Form Business Associate Agreement Not Agreed (MEDIUM)

**Where:** Side Letter §4.2; Amendment No. 1 §5.1; Agreement §7.7.

**Facts:** Side Letter §4.2 required the parties to "work together to agree a standard form of business associate agreement within sixty (60) days after the date of this Side Letter." The Side Letter is dated January 15, 2026, so the deadline was March 16, 2026. No standard form BAA appears in the folder.

Amendment §5.1 (June 1, 2026) acknowledges that the Acquired Plants serve hospitals, ASCs, and long-term care facilities, and requires Licensor to enter into BAAs "within thirty (30) days after Licensee's written request."

**Why it matters:** Without an agreed standard form, every BAA request becomes a bilateral negotiation, slowing down onboarding of new Healthcare Customers at the Acquired Plants. Healthcare customers (particularly hospital systems) typically require a signed BAA as a condition of doing business. Delays could affect Tailosk's ability to serve those customers from the Dayton and Louisville Plants.

**Recommended fix:**
1. Confirm with the business team whether any BAA requests have been made under Amendment §5.1 and, if so, whether Licensor has met the 30-day deadline.
2. Send a written request to Licensor to resume work on the standard form BAA, referencing the expired deadline in Side Letter §4.2.
3. If Licensor resists, propose that Tailosk's standard BAA form (or a form acceptable to its largest Healthcare Customers) be used as the baseline.

---

## Issue 8 – Quality Agreement at Bottom of Precedence Order (MEDIUM)

**Where:** Agreement §1.3.

**Facts:** The order of precedence is: (1) Amendments, (2) Side Letters, (3) the Agreement, (4) Order Forms, (5) the Quality Agreement. The Quality Agreement is last.

**Why it matters:** The Quality Agreement contains Tailosk's key quality protections – the acceptance criteria, the rejection right, the defect management procedures, and the root cause analysis obligations. If any provision of the Quality Agreement conflicts with a provision of the Order Form or the Agreement, the Quality Agreement yields. For example:

- Order Form §3.4 ties a payment milestone to "Acceptance of the Production Release under the Quality Agreement." If there were any ambiguity about whether the milestone triggers on deemed acceptance or only on express acceptance, the Order Form's language (which simply says "Acceptance") would prevail over the Quality Agreement's more detailed procedure.
- The Agreement's warranty in §11.2 (60-day correction period) could be read to override the Quality Agreement's shorter resolution targets in Exhibit A for post-acceptance defects, depending on how "material non-conformity" is characterized.

In practice, the documents appear to be internally consistent, but the precedence order removes a layer of protection for Tailosk's quality rights.

**Recommended fix:**
1. This is a structural point that is difficult to fix after signing. However, in the Order Form for the Acquired Plants (see Issue 5), include express language confirming that the Quality Agreement's acceptance and rejection procedures apply to the Acquired Plants' releases and that no Order Form provision modifies those procedures.
2. Going forward, in any amendment or new order form, ensure that quality-related provisions are stated in the amendment or order form itself (which have higher precedence) rather than relying on cross-references to the Quality Agreement.

---

## Issue 9 – Project Plan Supplement for Acquired Plants Not in Folder (MEDIUM)

**Where:** Amendment No. 1 §4.2.

**Facts:** Amendment §4.2 required Licensor to deliver a supplement to the implementation project plan "within fifteen (15) Business Days after the Amendment Effective Date" (i.e., by approximately June 22, 2026). The supplement was to set out "milestones, dependencies, resourcing and go-live dates for the Acquired Plants." No supplement appears in the folder.

**Why it matters:** Without an approved supplement, the target go-live dates in Amendment §4.3 (September 14, 2026 for Dayton; November 2, 2026 for Louisville) lack the supporting project structure. If there is a delay, it will be harder to establish that Licensor is in breach because there is no agreed baseline schedule with specific milestones and dependencies.

**Recommended fix:**
1. Confirm whether the supplement has been delivered and approved. If not, request it immediately.
2. Once received, review it carefully for: (a) whether the go-live dates are achievable given the resource plan; (b) whether Licensee dependencies (data extracts, equipment, training availability) are clearly identified; and (c) whether the supplement addresses the data migration from the Legacy System (Amendment §4.5).
3. Ensure the supplement is signed by both project leads to make it binding under Amendment §4.2.

---

## Issue 10 – Transition Assistance at "Then-Current" Rates (LOW)

**Where:** Agreement §9.7; Order Form No. 001 §3.7.

**Facts:** Agreement §9.7 provides that transition assistance post-termination is at "Licensor's then-current professional services rates." Order Form §3.7 sets specific rates (e.g., $215/hour for implementation manager, $240/hour for solutions architect) and states they "apply during the Subscription Term."

**Why it matters:** If Tailosk terminates or the agreement expires, Licensor could argue that its "then-current" rates are higher than the Order Form rates (which are fixed only "during the Subscription Term"). For a six-month transition period involving data migration, reconfiguration, and parallel running, the cost difference could be material.

**Recommended fix:**
1. In the Order Form for the Acquired Plants, include a provision that transition assistance rates are capped at the rates in Order Form No. 001 §3.7 (as amended).
2. Alternatively, negotiate a side letter confirming that "then-current professional services rates" in §9.7 means the rates set out in the most recent Order Form, not rates published on Licensor's website or in a new rate card.

---

## Issue 11 – Insurance Renewal Tracking (LOW)

**Where:** Agreement §13.1–13.2; Insurance Cover Letter §5.3, §8.2.

**Facts:** The technology E&O and cyber liability policies are claims-made, with a policy period of February 1, 2026 to February 1, 2027. The Subscription Term runs to January 31, 2029, and §13.1 requires coverage for two years thereafter (to January 31, 2031). The cover letter states Licensor "intends to renew" annually and will deliver renewal certificates.

**Why it matters:** Claims-made policies only cover claims first made and reported during the policy period (or an extended reporting period). If Licensor fails to renew the cyber or technology E&O policy, or renews with a later retroactive date, there could be a gap in coverage for claims arising from acts that occurred during the Subscription Term but are reported after a policy lapse. The $100,000 retention on each claim also means Tailosk (or its customers) could bear the first $100,000 of any technology or cyber claim before the policy responds.

**Recommended fix:**
1. Calendar the policy renewal dates (February 1, 2027; February 1, 2028; February 1, 2029) and request renewal certificates promptly.
2. On each renewal, verify that: (a) the retroactive date remains March 1, 2019 or earlier; (b) the limits meet or exceed §13.1; and (c) the insurer's A.M. Best rating remains A- VII or better.
3. If Licensor fails to deliver a renewal certificate within 30 days of the renewal date, treat it as a potential material breach under §13.2 and send a formal notice.

---

## Issue 12 – Narrow Dispute Escalation Window Before Litigation (LOW)

**Where:** Agreement §16.2–16.3.

**Facts:** Before commencing any proceeding (other than for injunctive relief), a party must: (a) give written notice; (b) have project leads meet within 10 Business Days; (c) if unresolved in a further 15 Business Days, escalate to senior executives who meet within 10 Business Days. Only after 45 Business Days from initial notice may a party bring proceedings (§16.3).

**Why it matters:** 45 Business Days is approximately nine calendar weeks. For a time-sensitive dispute – such as a recurring service-level failure that is causing operational disruption at a Plant, or a security incident where Licensor is slow to remediate – this mandatory escalation period delays Tailosk's ability to seek judicial relief. The injunctive relief carve-out helps for urgent matters, but a breach of contract claim for damages must wait.

**Recommended fix:**
1. This is a standard provision and difficult to change post-signing. However, Tailosk should be aware of it and, when a dispute arises, start the escalation clock early rather than waiting until the issue is fully developed.
2. For the Rejection Notice / deemed acceptance issue (Issue 1), if Tailosk wishes to challenge the deemed acceptance or seek a declaration that the warranty remedy applies, it should consider whether an application for injunctive or declaratory relief falls within the §16.2 carve-out (arguably yes, as it is not a "proceeding" for damages but for a declaration of rights).

---

## Priority Summary

| Priority | Issue | Action Needed | Timeframe |
|---|---|---|---|
| 1 | Deemed acceptance / late Rejection Notice | Issue §11.2 warranty notice; dispute $74,600 invoice if received | Immediate |
| 2 | Uncapped Customer Data indemnity | Negotiate fault-based qualifier; review insurance | Next 30 days |
| 3 | 36-month renewal term | Calendar non-renewal window; seek amendment at next negotiation | Calendar now; negotiate with Acquired Plants Order Form |
| 4 | Ambiguous renewal pricing | Request written confirmation from Licensor | Next 30 days |
| 5 | Acquired Plants Order Form missing | Request draft from Licensor | Next 2 weeks |
| 6 | Guarantor countersignature missing | Request execution from Voupourt Holdings | Next 2 weeks |
| 7 | Standard form BAA not agreed | Request Licensor to resume; confirm any pending BAA requests | Next 30 days |
| 8 | Quality Agreement precedence | Address in Acquired Plants Order Form language | With Issue 5 |
| 9 | Project plan supplement missing | Confirm delivery; review if received | Next 2 weeks |
| 10 | Transition rates | Cap in Acquired Plants Order Form | With Issue 5 |
| 11 | Insurance renewal tracking | Calendar renewals; verify on receipt | Ongoing |
| 12 | Escalation delay | Awareness; use injunctive carve-out if needed | As disputes arise |

---

## Open Questions for the Client

1. Has the $74,600 acceptance milestone invoice been received? If so, has it been paid or disputed?
2. What specific non-conformities were identified in the May 14, 2026 Rejection Notice? Are they still open?
3. Has a written request been made under Amendment §5.1 for BAAs for the Healthcare Customers at the Acquired Plants?
4. Has the project plan supplement for the Acquired Plants been delivered and approved?
5. Does Tailosk carry its own cyber liability or technology E&O insurance that would respond to a data breach claim by a Healthcare Customer?