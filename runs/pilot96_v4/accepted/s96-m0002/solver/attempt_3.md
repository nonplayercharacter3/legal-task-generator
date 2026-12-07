# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Fapun Cold Chain, Inc. – Review of Lamir Systems, LLC Software License Arrangement: Identified Issues and Recommended Fixes

---

## Summary

I have reviewed all seven documents in the matter folder: the Software License Agreement (the "Agreement"), Statement of Work No. 1 ("SOW No. 1"), the Service Level Schedule, Amendment No. 1, the Quality Agreement, the Q3 2026 Steering Committee Minutes, and Lamir's Certificate of Insurance. I have identified twelve issues ranging from critical to moderate. The most urgent is that **Lamir has not consented to Fapun's pending merger with Norvessa Cold Logistics Group**, and the Amendment No. 1 expressly disclaims any such consent. If the merger closes without a separate consent, Fapun will be in an incurable material breach exposing it to termination and acceleration of all remaining fees.

---

## Issue 1: No Consent to Change of Control – Merger Will Trigger Incurable Breach

**Where:** Agreement § 16.2; Amendment No. 1, Recital C, § 2.1, and § 6.

**The problem.** Section 16.2 of the Agreement provides that no Change of Control of Licensee may occur without Lamir's prior written consent, which Lamir may "grant or withhold... in its sole discretion." A Change of Control that occurs without consent "is a material breach of this Agreement and is not capable of cure." Lamir may then (a) terminate the Agreement and all SOWs with immediate effect, and (b) accelerate all Fees payable for the remainder of the Term, including any Committed Period.

Amendment No. 1, Recital C, acknowledges that Fapun has entered the Merger Agreement with Norvessa (dated September 8, 2026). Section 2.1 constitutes Fapun's formal notice under § 16.2. However, § 6 of the Amendment states unequivocally:

> "Nothing in this Amendment constitutes a consent or waiver under the Agreement. Without limiting the preceding sentence, Lamir's execution of this Amendment, its acknowledgment of the notice in Section 2.1 and its continued performance under the Agreement do not constitute a consent to, or a waiver of any right or remedy in respect of, any transaction, event or circumstance..."

As of the date of the Amendment (October 15, 2026), Lamir has not consented. There is no document in the folder evidencing consent.

**Why it matters.** If the Norvessa merger closes without Lamir's written consent, Fapun will be in immediate, incurable material breach. Lamir could terminate the entire arrangement overnight and accelerate all remaining fees. The Committed Period runs 60 months from Go-Live (SOW No. 1 § 4.3); if Go-Live occurred around June 30, 2025 (Wave 1 target), the Committed Period runs to approximately June 30, 2030. Accelerated fees would include roughly 3.5 years of remaining subscription fees (~$4.4 million) plus remaining hardware installments (~$735,000), for a potential exposure in excess of $5 million, on top of losing the monitoring platform at all 14 facilities.

**Recommended fix.** Before the merger closes, Fapun must obtain Lamir's written consent to the Change of Control. I recommend:
- Engage Lamir immediately to negotiate a consent, potentially in exchange for additional consideration (e.g., a commitment to maintain the exclusive use covenant post-closing, a fee increase, or a shortened notice period for non-renewal).
- If Lamir demands a price for consent, model the cost against the alternative (breach, termination, fee acceleration, and loss of monitoring continuity).
- As a fallback, negotiate a side letter or Amendment No. 2 that (a) grants consent to this specific Change of Control, (b) waives the "sole discretion" standard for this transaction, and (c) limits Lamir's remedies for any technical breach to a negotiated termination fee rather than full fee acceleration.
- If consent cannot be obtained before closing, consider whether the Merger Agreement's conditions precedent can be adjusted or whether Fapun can structure the transaction to avoid triggering the § 16.2 definition (e.g., by ensuring Norvessa holds less than 50% of voting securities, though this is unlikely given the described all-shares acquisition).

---

## Issue 2: Exclusive Use Commitment Is Overly Broad in Scope and Geography

**Where:** Amendment No. 1, §§ 1.1 (definitions of "Facility" and "Exclusive Functions"), 3.1, 3.2, and 3.6.

**The problem.** The Exclusive Use commitment in § 3.1 requires Fapun and its Affiliates to use Lamir as the "sole and exclusive provider" for:
- temperature monitoring;
- **warehouse management**;
- **transportation management**; and
- **route optimization**

at "any Facility owned, operated or managed by Licensee or any of its Affiliates **anywhere in the world**."

The definition of "Facility" (§ 1.1) includes "any warehouse, cold storage facility, cross-dock, distribution center, transportation depot, yard or other site, **whether or not temperature controlled**."

The prohibition in § 3.2 extends to licensing, subscribing to, purchasing, deploying, renewing, extending or "otherwise procure[ing] or us[ing]" any Third-Party Solution for any Exclusive Function, and further prohibits Fapun from "develop[ing], or engag[ing] any person to develop, any software or system" for those functions.

The remedy for breach (§ 3.6) allows Lamir to (a) end the discount prospectively and (b) **claw back all prior discounts** paid or credited during the entire Discount Period.

**Why it matters.**
- Lamir is a temperature-monitoring platform vendor. It is unclear whether Lamir offers competitive warehouse management, transportation management, or route optimization products at all, let alone for non-temperature-controlled facilities. Fapun may be contractually barred from using a purpose-built WMS or TMS at its dry warehouses, cross-docks, or yards, even if Lamir cannot serve those needs.
- The "anywhere in the world" geographic scope and the inclusion of Affiliates means that any Fapun affiliate operating a facility in another country is also bound.
- The clawback in § 3.6 creates a disproportionate penalty: a single inadvertent use of a third-party route optimization tool at one non-covered yard could trigger repayment of all $126,000/year discounts accumulated since the Discount Period began.
- Post-merger, Norvessa's existing TMS/WMS vendors (if any) could create immediate compliance risk if Norvessa entities become Affiliates of Fapun.

**Recommended fix.**
- Negotiate a narrowing of "Exclusive Functions" to temperature monitoring and alerting only (the function Lamir actually performs), or at minimum exclude warehouse management, transportation management, and route optimization.
- Limit the geographic and entity scope to "Covered Facilities" (as defined in SOW No. 1) rather than "any Facility... anywhere in the world."
- Add a carve-out for facilities that are not temperature-controlled and do not store pharmaceutical, biologic, or perishable food product.
- Add a materiality threshold or cure period to § 3.6 before the clawback is triggered (e.g., Lamir must give written notice and Fapun has 30 days to cure).
- If the merger proceeds, ensure that Norvessa's existing systems are identified in the § 3.3 list and that a transition plan is documented.

---

## Issue 3: Hardware Title Remains with Lamir for the Entire Committed Period

**Where:** Agreement § 5.2; SOW No. 1 § 3.4.

**The problem.** Section 3.4 of SOW No. 1 provides that "Title to each item of Hardware passes to Licensee when Licensee has paid in full the Hardware Charges allocable to that item." The Hardware Charges are $2,100,000, amortized at $35,000/month over the 60-month Committed Period (SOW No. 1 § 5.2). Fapun will not own any of the 1,860 sensors, 64 gateways, 118 repeaters, or 352 probes until the final installment is paid—approximately 60 months after Go-Live.

**Why it matters.**
- If the Agreement is terminated early (for any reason, including the Change of Control breach in Issue 1), Lamir retains title to all installed hardware. While § 12.9 provides up to 6 months of transition assistance, nothing in the documents requires Lamir to sell the hardware to Fapun or permits Fapun to continue using it post-termination.
- For a cold chain operator, the hardware is embedded in the facility infrastructure (mounted sensors, gateways, repeaters). If Lamir reclaims the hardware, Fapun loses monitoring capability immediately and must source replacement hardware on an emergency basis.
- During the Committed Period, Fapun is effectively leasing the hardware without a lease agreement, with no right to purchase at a discount if the relationship ends.

**Recommended fix.**
- Negotiate a provision in an amendment or side letter that (a) accelerates title transfer to Fapun upon any termination not caused by Fapun's non-payment, or (b) grants Fapun a right of first refusal to purchase all installed hardware at book value (or at the unamortized balance of Hardware Charges) upon any termination.
- At minimum, ensure that the § 12.9 Transition Period includes Lamir's obligation not to remove or disable Hardware during the transition, and that Fapun may continue to use the Hardware locally (including local logging) even if the hosted Platform is disconnected.

---

## Issue 4: Split Governing Law and Forum Creates Litigation Uncertainty

**Where:** Quality Agreement §§ 11.1–11.2 (New York law; Manhattan forum); Agreement §§ 18.1–18.2 (Delaware law; New Castle County forum); Amendment No. 1 § 9.1 (Delaware law; New Castle County forum); Agreement § 2.3 (order of precedence).

**The problem.** The Quality Agreement is governed by New York law with exclusive jurisdiction in Manhattan. The Agreement and the Amendment are governed by Delaware law with exclusive jurisdiction in New Castle County. The order of precedence (Agreement § 2.3) gives the Quality Agreement control "with respect to quality matters." The boundary between "quality matters" and other matters is not defined.

**Why it matters.**
- A dispute arising from a Temperature Excursion that causes product loss could be framed as a "quality matter" (NY law, Manhattan) or as a general contract claim (Delaware law, New Castle County). The choice of forum and law can materially affect outcomes (e.g., New York's approach to consequential damages, the economic loss rule, and the scope of implied warranties differs from Delaware's).
- The Quality Agreement § 11.2 explicitly states that the Manhattan forum "includes any dispute concerning a Temperature Excursion, a Monitoring Gap, the accuracy of temperature data or the delivery of Alerts, and any resulting product loss." This broad language pulls significant commercial disputes into New York.
- If Fapun is acquired by Norvessa (headquarters location unknown from the folder), the split forum could complicate post-closing dispute resolution.

**Recommended fix.**
- In the next amendment or at the biennial Quality Agreement review (due March 1, 2027 per QA § 13.1 and Steering Committee Minutes item 7.8), propose conforming the Quality Agreement's governing law and forum to Delaware to match the Agreement and Amendment.
- If Lamir resists, at minimum negotiate a provision that clarifies which specific disputes are "quality matters" subject to the NY forum and which are general contract disputes subject to the Delaware forum, to reduce threshold litigation over venue.

---

## Issue 5: Insurance – No Additional Insured Status Under Tech E&O or Cyber Policies; Short Notice for Non-Payment Cancellation

**Where:** Certificate of Insurance §§ 6, 13.1, 15.1–15.2, 17.1; Agreement § 17.2.

**The problem.**
- (a) Fapun is an additional insured only under the CGL, Auto, and Umbrella policies (Certificate § 13.1). It is **not** an additional insured under the Technology E&O policy or the Cyber Liability policy (Certificate § 6, column "Addl. Insd." shows "N" for both). This is consistent with Agreement § 17.2, which requires additional insured status only under §§ 17.1(a) (CGL), (e) (Auto), and (f) (Umbrella). So the certificate complies with the Agreement as drafted.
- (b) The Technology E&O policy has a $50,000 per-claim retention (Certificate § 11.4) and the Cyber policy has a $100,000 per-claim retention with an 8-hour waiting period for network interruption (Certificate § 12.4). These retentions are Lamir's, not Fapun's, but they mean that for smaller claims, the insurance tower does not respond and Lamir's ability to indemnify Fapun (Agreement § 14.1) depends on Lamir's own balance sheet for the first $50K–$100K.
- (c) Certificate § 17.1 provides that the insurer will give Fapun 30 days' notice of cancellation, non-renewal, or material reduction—**except** for cancellation for non-payment of premium, where notice is only **10 days**. Agreement § 17.3 requires Lamir to give Fapun "at least thirty (30) days' prior written notice of any cancellation, non-renewal or material reduction of any required coverage." The 10-day non-payment cancellation notice is shorter than the contractual 30 days.

**Why it matters.**
- Fapun's primary recovery for a data breach or software failure is through Lamir's indemnification (Agreement § 14.1(c) for Security Incidents; § 14.1(a) for IP infringement), subject to the liability cap in § 15.2 (24 months of fees ≈ $3.36 million) or the data-specific cap in § 15.4 (3× that ≈ $10 million). Fapun cannot directly claim under Lamir's Tech E&O or Cyber policies. If Lamir becomes insolvent, Fapun's insurance-backed recovery is limited to the CGL/Auto/Umbrella tower (which covers bodily injury, property damage, and auto liability—not data breaches or software failures).
- The 10-day non-payment cancellation gap means Fapun could lose insurance coverage on shorter notice than the Agreement contemplates, potentially leaving a coverage gap if Lamir has a payment dispute with its insurer.

**Recommended fix.**
- Request that Lamir amend the insurance requirements (or provide a side letter) to (a) name Fapun as an additional insured under the Tech E&O and Cyber policies, or at minimum (b) require Lamir to maintain those policies with a "loss payee" or "direct action" provision in Fapun's favor.
- Require Lamir to contractually obligate its insurers to provide the full 30 days' notice even for non-payment cancellations, or to maintain a cash collateral or letter of credit to cover the premium for at least 30 days beyond any payment dispute.
- At the next renewal (March 1, 2027), verify that the new certificate maintains all required coverages and that the retroactive dates have not been moved forward.

---

## Issue 6: Release 5.0 Not Yet Classified Under Change Control

**Where:** Steering Committee Minutes, item 8.4; Quality Agreement § 9.2; Agreement § 7.2.

**The problem.** Release 5.0 (indicatively Q2 2027) includes "a new web user interface and updated user role model." Lamir has not yet classified it under its change control procedure. Ms. Brightwater undertook to confirm the classification "as soon as the design is frozen" (action item Q3-09).

If classified as **critical**, Fapun is entitled to 90 days' advance notice and must approve the change in writing before deployment (QA § 9.2(c)). If **major**, 30 days' notice with an impact assessment (QA § 9.2(b)). If **minor**, it appears only in release notes (QA § 9.2(a)).

**Why it matters.** A new user role model could affect Fapun's access controls, electronic signature configurations, and 21 CFR Part 11 compliance. If Lamir classifies it as "minor" or "major" when it should be "critical," Fapun could lose its approval right and be forced to revalidate on short notice. The Steering Committee Minutes (item 8.3) show that Fapun already had to request that new features in release 4.13 be "disabled by default"—a pattern that could repeat with 5.0.

**Recommended fix.**
- Track action item Q3-09 and follow up if classification is not provided by the Q4 2026 steering committee meeting (December 10, 2026).
- In the January 2027 Quality Contacts meeting (action item Q3-11), raise the classification of release 5.0 as a priority item.
- If the design includes changes to the user role model or electronic signature workflow, assert that the change is "critical" and require 90 days' notice and Fapun's written approval before deployment.
- Request that Lamir provide the supplier validation package and affected OQ test scripts well in advance so Fapun can assess revalidation impact.

---

## Issue 7: Auto-Renewal – 90-Day Non-Renewal Notice Deadline

**Where:** Agreement § 12.2; SOW No. 1 § 4.3.

**The problem.** The Initial Term is 36 months from March 1, 2025, expiring **February 28, 2028**. On expiry, the Agreement and each SOW renew automatically for a period equal to the Committed Period (60 months). To prevent renewal, Fapun must give written notice of non-renewal at least **90 days** before the expiry of the Initial Term—i.e., by approximately **November 30, 2027**.

**Why it matters.** If Fapun (or its post-merger successor) misses this deadline, it is locked in for another 60-month term. Given the pending merger, the new ownership group may have different technology strategies. The 90-day window is short and falls during a period when the organization may be integrating post-closing.

**Recommended fix.**
- Calendar the November 30, 2027 deadline immediately and assign ownership to the General Counsel's office.
- As part of merger due diligence and integration planning, determine whether the post-closing entity intends to continue with Lamir or transition to another platform. If transition is possible, the non-renewal notice should be given well before the deadline to allow time to negotiate transition terms under § 12.9.
- Note that § 12.9 transition assistance is available for up to 6 months on expiry (but not on termination for non-payment), so planning a managed exit is feasible if decided in time.

---

## Issue 8: Data Export Window and Post-Termination Retention

**Where:** Agreement § 9.9; Quality Agreement § 6.6.

**The problem.** On expiry or termination, Fapun must request export of Licensee Data within **60 days** (Agreement § 9.9). After that 60-day window, the Quality Agreement (§ 6.6) provides that Lamir retains an archive copy for **12 months** after the end of the Term or Transition Period, available for export on request. However, the Agreement provides that after the 60-day window, "subject to any retention obligations in the Quality Agreement, Lamir shall securely delete Licensee Data and certify the deletion."

**Why it matters.**
- In a contested termination (e.g., following the Change of Control breach), Fapun may be under time pressure and may not request export within 60 days. If it misses the window, the full export (with audit trails and calibration records "at no additional charge") is no longer available—only the QA archive copy remains, and the terms of that copy are less clearly specified.
- The 12-month QA archive is measured from "the end of the Term or any Transition Period." If the Transition Period is 6 months, the archive could last 18 months post-termination. But if there is no Transition Period (e.g., Lamir terminates immediately for the Change of Control breach and Fapun does not request transition), the 12-month clock starts at termination.
- For a cold chain operator with pharmaceutical and biologics customers, the temperature data, audit trails, and calibration records are regulatory records. Loss of access could create compliance gaps.

**Recommended fix.**
- Implement an internal procedure to request data export within 30 days of any termination or expiry notice (half the contractual window), to avoid missing the 60-day deadline.
- Negotiate an extension of the export window in the next amendment (e.g., 180 days), or clarify in the Quality Agreement that the 12-month archive includes full audit trails and calibration records in machine-readable format at no charge.
- Ensure that Fapun's own record retention systems (per its quality manual) capture exported data promptly and that the export includes all data elements required by 21 CFR Part 11 and USP <1079>.

---

## Issue 9: Cascading Termination Risk – Change of Control → Fee Acceleration → Non-Payment → No Transition Assistance

**Where:** Agreement §§ 16.2, 12.4, 12.7, 12.8, 12.9.

**The problem.** The following chain of events is possible if the merger closes without Lamir's consent:
1. Change of Control occurs without consent → material breach, not capable of cure (§ 16.2).
2. Lamir accelerates all Fees for the remainder of the Term (§ 16.2(b)).
3. If Fapun disputes the acceleration and does not pay, the accelerated amount becomes "undisputed" only if Fapun fails to dispute it in good faith under § 8.3. If Fapun does dispute it, Lamir "shall not suspend performance on account of amounts that Licensee disputes in good faith" (§ 8.3). However, Lamir can still terminate for the original Change of Control breach.
4. If Lamir terminates under § 12.4 (material breach) and Fapun has not paid the (disputed) accelerated fees, Lamir could argue the termination is for non-payment, which would exclude Fapun from § 12.9 transition assistance.

**Why it matters.** Without transition assistance, Fapun loses the Platform immediately upon termination. For 14 facilities storing pharmaceutical and biologics product, an immediate loss of temperature monitoring is a patient safety and regulatory compliance emergency.

**Recommended fix.**
- This issue is best addressed by resolving Issue 1 (obtaining consent before closing).
- As a protective measure, negotiate a provision (in an amendment or side letter) that clarifies: (a) a Change of Control termination under § 16.2 is not a "non-payment" termination for purposes of § 12.9; and (b) Fapun is entitled to transition assistance regardless of the ground for termination, provided Fapun pays undisputed fees accrued through the termination date.
- Ensure that § 12.7's protection ("Lamir shall not suspend local data logging on the Hardware or the delivery of temperature Alerts in any circumstances") is understood to apply during any transition or dispute period.

---

## Issue 10: Discount Period Does Not Begin Until the Next Subscription Year

**Where:** Amendment No. 1, § 1.1 (definition of "Discount Period"), § 4.1.

**The problem.** The "Discount Period" begins "on the first day of the first Subscription Year that begins after the Amendment Effective Date" (October 15, 2026). A "Subscription Year" is "each twelve (12) month period beginning on Go-Live or on an anniversary of Go-Live under SOW No. 1." If Go-Live occurred on or around June 30, 2025, the Subscription Years run July 1 to June 30. The first Subscription Year beginning after October 15, 2026 is the one starting **July 1, 2027**.

This means Fapun pays the full $1,260,000 Annual Subscription Fee (invoiced around June 30, 2026, covering July 1, 2026 through June 30, 2027) without any discount. The 10% discount ($126,000) applies only from the invoice issued around June 30, 2027.

**Why it matters.** Fapun effectively funds approximately 8.5 months of subscription fees (~$892,500) without the benefit of the discount it negotiated. The total "lost" discount during the gap is approximately $89,250 (8.5/12 × $126,000). While not enormous, it reflects a drafting choice that delays the commercial benefit.

**Recommended fix.**
- This is a minor commercial point. If Fapun is negotiating further amendments (e.g., to address Issues 1–3), it could request that the Discount Period be retroactive to the Amendment Effective Date or that the first partial Subscription Year be discounted pro rata.
- Alternatively, confirm with Lamir that the next invoice (due ~June 30, 2027) will reflect the discount as a separate line item per § 4.2, and that no true-up is required for the gap period.

---

## Issue 11: Cyber Insurance – 8-Hour Waiting Period for Network Interruption

**Where:** Certificate of Insurance § 12.4.

**The problem.** The Cyber Liability policy's network interruption coverage includes an **8-hour waiting period**. This means that if the Platform experiences a business interruption of less than 8 hours, the cyber insurance does not respond for business interruption loss or extra expense.

**Why it matters.** The Service Level Schedule's RTO is 4 hours for Platform Availability (SSL § 7.2(a)). A failure that is restored in 4–8 hours would trigger service credits (SSL § 8.1) but would not trigger the cyber insurance's network interruption coverage. If Fapun suffers product loss from a 6-hour monitoring gap (e.g., a freezer excursion that goes undetected), the insurance tower does not respond, and Fapun's recovery is limited to service credits (capped at 50% of the Monthly Subscription Fee per month, SSL § 8.5) and the general liability cap (Agreement § 15.2).

**Recommended fix.**
- This is a feature of Lamir's insurance program, not a drafting error in the Agreement. However, Fapun should be aware that for interruptions under 8 hours, its recovery is limited to contractual remedies (service credits, damages within the cap).
- Consider whether Fapun's own business interruption or product liability insurance covers losses from a monitoring gap, and whether the policy excludes losses caused by a third-party service provider's failure.
- In the next insurance renewal, request that Lamir reduce or eliminate the waiting period, or that the Agreement be amended to require Lamir to carry network interruption coverage with no waiting period.

---

## Issue 12: iOS Electronic Signature Defect – Regulatory Exposure

**Where:** Steering Committee Minutes, item 5.4 (Ticket TT-26-04590); Service Level Schedule § 5.2 (Severity 2 definition); Quality Agreement § 6.4.

**The problem.** On August 19, 2026, the iOS app (version 4.12.0) failed to display the electronic signature prompt. This affected a 21 CFR Part 11 function. The incident was classified as Severity 2 (consistent with the SSL definition, which lists "failure of compliance reporting or electronic signature functions" as an example of Severity 2). Fapun confirmed that no incorrect signatures were applied because the Platform blocked signature completion until the prompt was shown.

**Why it matters.**
- While no incorrect signatures were applied, the defect created a period during which Authorized Users on iOS devices could not complete required electronic signatures. If any user attempted to sign a record during the defect window and was blocked, this could create a gap in the electronic record that would need to be explained in a regulatory inspection.
- The defect was in a released version (4.12.0), meaning it passed Lamir's release testing. This raises questions about Lamir's software development life cycle (QA § 4.1(a)) and whether its GAMP 5 Category 4 supplier validation package adequately covers mobile application regression testing.
- CAPA-L-2026-013 (additional iOS regression test for signature prompts) had a target date of September 30, 2026, with "effectiveness check pending" as of the meeting. Fapun should confirm closure.

**Recommended fix.**
- Confirm at the Q4 2026 steering committee meeting (December 10, 2026) that CAPA-L-2026-013 is closed and the effectiveness check is complete (action item Q3-03).
- Request that Lamir include mobile application signature functionality in its periodic regression test suite and that the supplier validation package for each release explicitly attest to Part 11 signature function testing.
- Ensure Fapun's own SOPs address the scenario where an Authorized User is unable to complete an electronic signature due to a Platform defect (e.g., use of a backup signing method, documentation of the delay).
- Review whether the incident needs to be reported in Fapun's deviation log or to any customer, even though no incorrect signatures were applied.

---

## Additional Observations (Lower Priority)

| # | Observation | Location | Comment |
|---|---|---|---|
| A | Delay remedy for late Go-Live is modest | SOW No. 1 § 4.4 | 1%/week of Implementation Fees, capped at 10% (max $38,500). Given the operational impact of a delayed deployment, this is a weak remedy. However, all Go-Live targets appear to have been met per the Steering Committee Minutes, so this is not currently live. |
| B | Insurance certificate expires March 1, 2027 | Certificate § 6 | The Agreement requires coverage "during the Term and for at least two (2) years thereafter" (Agreement § 17.1). The Term could extend to 2033 or beyond with auto-renewals. Fapun should track each annual renewal and verify the new certificate meets all § 17 requirements. |
| C | Fapun has 512 of 600 Authorized Users | Steering Committee Minutes, item 9.5 | Fapun is at 85% of its user limit. If headcount grows (including post-merger), Fapun should plan for a change request under SOW § 11 before hitting the cap. |
| D | Biennial Quality Agreement review due March 1, 2027 | QA § 13.1; Minutes item 7.8 | Use this review to address Issues 4 (governing law), 8 (data retention), and 11 (cyber insurance waiting period). |
| E | Amendment § 5.3 adds a copy-to for VP Procurement | Amendment § 5.3 | Notices to Fapun now go to the CLO with a copy to the VP Procurement. Ensure the VP Procurement is aware of this obligation and has the capacity to handle notices. |

---

## Priority Action Items

| Priority | Action | Deadline |
|---|---|---|
| **Critical** | Obtain Lamir's written consent to the Norvessa Change of Control, or restructure the transaction | Before merger closing |
| **High** | Negotiate narrowing of Exclusive Use commitment (Amendment § 3) | In connection with consent negotiation |
| **High** | Negotiate hardware title acceleration or right of first refusal on termination | In connection with consent negotiation |
| **Medium** | Track release 5.0 classification; assert "critical" if user role model changes | Q4 2026 steering committee (Dec 10, 2026) |
| **Medium** | Calendar non-renewal notice deadline | By November 30, 2027 |
| **Medium** | Verify insurance renewal certificate at March 1, 2027 renewal | March 2027 |
| **Medium** | Confirm CAPA-L-2026-013 closure | Q4 2026 steering committee |
| **Low** | Prepare for biennial Quality Agreement review | January 2027 meeting |
| **Low** | Implement internal data export procedure (30-day internal deadline) | Immediate |

---

*This memorandum is based solely on the seven documents provided in the matter folder. I have not independently verified Go-Live dates, current user counts, or the status of the Norvessa merger. Facts inferred from the documents (e.g., that Go-Live occurred around June 30, 2025) should be confirmed with the client before relying on them in negotiations.*