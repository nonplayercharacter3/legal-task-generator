# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Traipol Bulk Carriers Corp. / Zisin Maritime Systems, Inc. – Software License Agreement: Issue Identification and Recommended Fixes

---

## 1. Termination Notice Likely Out of Time

**Where:** Service Level Schedule, Section 5.2(c); Notice Letter, paragraphs 1.2 and 3.1–3.2.

**Issue.** Section 5.2(c) of the Service Level Schedule provides that Traipol's notice of termination for Chronic Service Failure must be given "within forty-five (45) days after the date of the Monthly Service Report that records the third Severity 1 Incident in the relevant rolling six (6) month period." The February Report is dated 27 February 2026 and records three Severity 1 Incidents (14 November 2025, 22 December 2025, and 11 February 2026). Forty-five days after 27 February 2026 is **13 April 2026**. The termination notice is dated **14 May 2026** – 46 days after the deadline. Section 5.2(c) states expressly that if notice is not given within the 45-day window, "Licensee's right to terminate under this Section 5.2 lapses in respect of that Chronic Service Failure."

The Notice Letter (paragraph 1.1) states that the letter is given "in accordance with Section 11.4 of the Agreement and Section 5.2 of the Service Level Schedule," but does not address the 45-day time limit at all.

**Why it matters.** This is the single most serious problem in the file. Zisin will almost certainly respond that the termination is ineffective because the right has lapsed. If the termination fails, Traipol remains bound for the full Term (5-year Initial Term plus automatic 1-year renewals under Section 11.2 of the Agreement), continues to pay the Annual License Fee, and has no exit other than termination for material breach under Section 11.3 (which requires a 30-day cure period and does not apply to a service-level failure that Zisin has already "cured" by the absence of further Severity 1 Incidents).

**Recommended fix.**

- **Immediate:** Assess whether any of the three incidents could be re-characterised or whether a *later* Monthly Service Report (e.g., the March 2026 report) records a *new* third incident within its own rolling six-month window, which would restart the 45-day clock. If the March or April report records a fourth Severity 1 Incident, the rolling six-month window for that fourth incident may still be open and a new 45-day period may be running.
- **If no later report helps:** Consider whether Zisin's own conduct (failure to deliver root-cause analyses on time, failure to provide warnings for Incident 2, delay in rolling back the Release for Incident 3) constitutes a separate material breach under Section 11.3(a) of the Agreement, which carries its own 30-day cure period. A termination for material breach does not depend on the Chronic Service Failure mechanism.
- **Negotiating leverage:** Even if the Chronic Service Failure termination is technically out of time, the underlying service failures are serious. Use them as leverage in a commercial negotiation for early termination on agreed terms (refund, transition assistance, data return) rather than relying on the contractual right.
- **Going forward:** Implement a compliance calendar that tracks the date of every Monthly Service Report and the 45-day deadline from it. Assign ownership to the Fleet Performance Manager.

---

## 2. Traipol's Indemnity to Zisin Is Uncapped and Overly Broad

**Where:** Agreement, Section 9.2 (indemnity by Licensee); Section 10.3(a) (exclusion from cap); Section 5.5 (navigational responsibility).

**Issue.** Section 9.2 requires Traipol to indemnify Zisin against any third-party claim "arising out of or relating to Licensee's operation of any Vessel using the Licensed Software or any Routing Outputs." The scope expressly includes claims by cargo interests, charterers, crew, port authorities, salvors, other vessel owners, and governmental authorities. Section 10.3(a) excludes Section 9 obligations from the liability cap in Section 10.2 and from the indirect-loss exclusion in Section 10.1. This means Traipol's indemnity to Zisin is **uncapped**.

Section 5.5 provides that "the master of each Covered Vessel retains sole responsibility for the safe navigation of the Vessel." Read together, these provisions create a structure in which: (a) the master is solely responsible for navigation; (b) if a third party sues because of a navigational incident, Traipol indemnifies Zisin regardless of whether the Routing Outputs contributed to the incident; and (c) Traipol's recovery from Zisin for the software's contribution is subject to the $1.84M cap (Section 10.2) and the indirect-loss exclusion (Section 10.1).

**Why it matters.** In a serious maritime incident (collision, grounding, cargo loss) where the ZisinRoute output was a contributing factor, Traipol could face an uncapped indemnity payment to Zisin while its own recovery from Zisin is capped at roughly $1.84M and potentially excluded as "indirect" loss. The asymmetry is severe.

**Recommended fix.**

- Negotiate a carve-out from Section 9.2 for claims to the extent caused by or contributed to by an Error in the Licensed Software, a Security Incident, or a breach of the Service Level Schedule or Quality Agreement by Zisin.
- Alternatively, cap Traipol's Section 9.2 indemnity at a multiple of the Annual License Fee (e.g., 3× or 5×), with the uncapped treatment reserved for Traipol's own wilful misconduct or gross negligence.
- At minimum, ensure that Section 9.2 does not apply where the claim arises from Zisin's breach of Section 7 (Data Protection and Security) or its failure to meet the model accuracy thresholds in Quality Agreement Schedule 2, Part 2.
- If the termination proceeds (see Issue 1), these points become less urgent but should be addressed in any transition or settlement agreement.

---

## 3. Amendment No. 1's Restructuring of Security Obligations Creates Precedence Ambiguity

**Where:** Agreement, Section 1.3 (Order of Precedence); Amendment No. 1, Sections 2.1–2.2 (deletion and replacement of Section 7.3); Quality Agreement, Section 9.

**Issue.** Section 1.3 of the Agreement establishes the following order of precedence: Amendments → Agreement → Service Level Schedule → Quality Agreement. The Quality Agreement has the **lowest** precedence. Amendment No. 1, Section 2.2, replaces the detailed security obligations in Section 7.3 with a single sentence: "Licensor's information-security and data-protection obligations… are set out in the Quality Agreement, which shall be the exclusive statement of those obligations."

This creates a structural problem: the security obligations now reside in the document with the lowest precedence, yet they are described as "exclusive." If any provision of the Agreement (which has higher precedence) is arguably inconsistent with a specific security standard in the Quality Agreement, the Agreement prevails. For example:

- Section 10.2 caps liability at 12 months' fees. Section 10.3(b) excludes "a Party's breach of Section 7 (Data Protection and Security)" from the cap. After the amendment, a breach of Quality Agreement Section 9 is technically a breach of Section 7.3 (by incorporation). But Zisin could argue that because the operative security standards are in the Quality Agreement (lowest precedence), the general limitation provisions of the Agreement (higher precedence) apply to them. This is a colourable argument that would undermine the uncapped treatment of security breaches.
- Similarly, Section 10.1 excludes indirect losses. If a security breach causes Traipol to lose charter hire, Zisin could argue the Quality Agreement's security provisions are subject to the Agreement's indirect-loss exclusion by virtue of the precedence order.

**Why it matters.** The entire purpose of moving security obligations to the Quality Agreement was presumably administrative convenience (consolidating technical standards in one document). But the side effect is to place the most important protective provisions for Traipol in the weakest position in the precedence hierarchy, creating ambiguity that Zisin's counsel will exploit in any dispute over a security incident.

**Recommended fix.**

- Add a clarifying provision (by amendment or side letter) stating that the Quality Agreement's Section 9 obligations, when incorporated by reference into Section 7.3, enjoy the same precedence and the same exclusions from limitation of liability as if they were set out in full in Section 7.3 of the Agreement.
- Alternatively, restore the original Section 7.3 text in the Agreement and have it state that the specific technical controls are "as further described in Section 9 of the Quality Agreement," preserving the Agreement's higher precedence for the security obligations as a category.
- In the interim, ensure that any Security Incident claim is framed as a breach of "Section 7" (not merely a breach of the Quality Agreement) to keep it within the uncapped category in Section 10.3(b).

---

## 4. Zisin's Unilateral Right to Assign

**Where:** Agreement, Section 14.2 (Assignment by Licensor); Section 14.1 (Assignment by Licensee).

**Issue.** Section 14.2 permits Zisin to assign the Agreement "in whole or in part, to any person on written notice and without the consent of Licensee." Section 14.1 requires Traipol to obtain Zisin's consent to assign (not to be unreasonably withheld). This is a significant asymmetry.

**Why it matters.** Zisin could sell the business, merge with a competitor, or assign the contract to a financially weaker affiliate. Traipol would be locked into a 5-year term (plus renewals) with an unknown counterparty, with no right to object. The Parent Guaranty (Section 5.2(e)) provides that the guaranty is not affected by "any change in the ownership or control of the Licensor, or the Licensor ceasing to be a subsidiary of the Guarantor" – so the guaranty survives, but only if Zisin Holdings remains the parent. If Zisin is assigned to a wholly unrelated entity, the guaranty's coverage depends on whether the "Licensor" under the Guaranty's definition (Recital A: "Zisin Maritime Systems, Inc.") is read to follow the assignment. Section 1.3(e) of the Guaranty says a reference to a person includes "successors in title and permitted assigns," which helps, but the guarantor is specifically Zisin Holdings plc, which may have no relationship to the assignee.

**Recommended fix.**

- Negotiate a requirement that Zisin obtain Traipol's consent (not to be unreasonably withheld) before assigning, or at minimum that the assignee have a net worth or credit rating no less than Zisin's, or that the Parent Guaranty be novated to a guarantor of equivalent or greater credit standing.
- Add a termination right for Traipol if Zisin assigns to a direct competitor of Traipol's charterers or to an entity that is the subject of sanctions.
- If the termination proceeds (Issue 1), this becomes less urgent, but should be addressed in any settlement.

---

## 5. Liability Cap Is Inadequate for Fleet-Scale Risk

**Where:** Agreement, Section 10.2 (Cap); Section 4.1 (Annual License Fee of USD 1,840,000).

**Issue.** The cap is "the fees paid or payable in the 12 months preceding the event giving rise to the claim." For the first two Contract Years, this is $1,840,000 (plus any Expansion Fees). For a fleet of 36+ dry-bulk carriers generating significant charter revenue, this cap is low. A single Severity 1 incident that causes a vessel to deviate from optimal routing could result in additional bunker costs, demurrage, or lost charter hire well in excess of $1.84M across the fleet.

The cap does not apply to: Section 9 (indemnities), Section 7 (data protection/security), Section 12 (confidentiality), fraud/gross negligence/wilful misconduct, or payment obligations (Section 10.3). But most service-level failures and software Errors fall within the cap.

**Why it matters.** If the termination fails (Issue 1) and Traipol continues under the Agreement, its maximum recovery for a serious software failure (short of a security breach or IP infringement) is approximately $1.84M. This is less than one quarter of a single voyage's fuel cost for a Capesize bulk carrier.

**Recommended fix.**

- Negotiate to increase the cap to at least 2× or 3× the Annual License Fee, or to a fixed amount (e.g., $5M) that reflects the commercial scale of the fleet.
- Add a "super-cap" for claims arising from Zisin's gross negligence in the operation of the routing algorithms (e.g., 5× the standard cap).
- Ensure that claims for additional fuel consumption directly caused by a materially inaccurate Routing Output are treated as direct losses (not excluded by Section 10.1). The current drafting of Section 10.1 excludes "loss of profits, revenue, hire, freight, charter opportunities or goodwill" but not "additional operating costs." However, Zisin could argue that extra fuel is a "consequential" result of the Error. Clarify this.

---

## 6. Indirect Loss Exclusion Sweeps in Most Commercial Damages

**Where:** Agreement, Section 10.1.

**Issue.** Section 10.1 excludes "any loss of profits, revenue, hire, freight, charter opportunities or goodwill, whether direct or indirect." For a bulk carrier, the primary commercial value of the ZisinRoute platform is fuel savings and on-time arrival (which protects charter hire and avoids demurrage). If the software fails and a vessel arrives late, the lost hire or demurrage exposure is arguably "loss of… hire, freight, charter opportunities" and is excluded.

The Notice Letter (paragraph 9.2) identifies Traipol's losses as including "the cost of reverting to manual voyage planning and third-party weather services, the additional bunker consumption on affected voyages, and the costs of the charter party performance discussions." The additional bunker consumption is likely a direct loss (recoverable). The cost of manual planning and third-party weather services is a direct out-of-pocket cost (recoverable). But the "costs of charter party performance discussions" and any resulting lost hire or demurrage would likely fall within the exclusion.

**Why it matters.** The exclusion removes Traipol's ability to recover the most significant commercial losses from a software failure, leaving only out-of-pocket costs and (arguably) extra fuel.

**Recommended fix.**

- Carve out of Section 10.1 any loss directly resulting from a Severity 1 Incident that affects Routing Outputs delivered to a Covered Vessel on passage. The rationale is that the whole point of the Severity 1 classification and the Chronic Service Failure termination right is to acknowledge that such incidents cause serious harm.
- Alternatively, provide that the indirect-loss exclusion does not apply to claims for which the cap in Section 10.2 is increased (per Issue 5).
- In any claim, carefully characterise losses as "direct" (extra fuel, extra port fees, cost of alternative services) rather than "consequential" (lost charter, demurrage) to the maximum extent the facts support.

---

## 7. Parent Guaranty May Not Cover Side Letter Obligations

**Where:** Parent Guaranty, Section 1.1 (definition of "License Agreement"); Side Letter, Sections 8.2 and 8.5.

**Issue.** The Guaranty defines "License Agreement" as "the Software License Agreement described in Recital (A), including its Schedules, together with the Service Level Schedule and the Quality Agreement (each as defined in it), in each case as amended, varied, supplemented or extended from time to time." The Side Letter is not a Schedule to the Agreement, nor is it the Service Level Schedule or the Quality Agreement. It is a separate document.

The Side Letter (Section 8.5) states: "Except as set out in this letter, the Agreement continues unchanged and in full force and effect. This letter does not amend Section 2.4 of the Agreement. It records the written agreement on fees that Section 2.4 contemplates." This characterises the Side Letter as the "written agreement" contemplated by Section 2.4, not as an amendment to the Agreement.

**Why it matters.** If Zisin fails to perform its obligations under the Side Letter (e.g., fails to activate Expansion Vessels within 10 Business Days, fails to deliver Fleet Count statements, or disputes the pricing), Traipol may be unable to make a Demand under the Guaranty because the Side Letter obligations are not "Guaranteed Obligations." The monetary exposure is limited (Expansion Fees are in arrears, so there is no large prepaid sum at risk), but the operational risk of non-activation is real.

**Recommended fix.**

- Confirm with Zisin (in writing) that the Side Letter is included within the definition of "License Agreement" for purposes of the Guaranty, or obtain a deed of adherence from Zisin Holdings plc expressly extending the Guaranty to the Side Letter.
- Alternatively, amend the Guaranty's definition to add "together with the side letter on fleet expansion pricing dated 3 November 2025."

---

## 8. Split Governing Law and Jurisdiction (Agreement vs. Guaranty)

**Where:** Agreement, Section 15.1–15.2 (New York law, New York courts); Parent Guaranty, Section 8.1–8.2 (English law, English courts).

**Issue.** The License Agreement and all related documents (Side Letter, Quality Agreement, Service Level Schedule, Amendment) are governed by New York law with exclusive jurisdiction in New York courts. The Parent Guaranty is governed by English law with exclusive jurisdiction in English courts.

**Why it matters.** If Traipol needs to enforce both the Agreement (against Zisin Maritime Systems) and the Guaranty (against Zisin Holdings plc), it must litigate in two jurisdictions under two different bodies of law. This increases cost, creates timing mismatches, and risks inconsistent outcomes. For example, a New York court might find that Zisin breached the Agreement, but an English court might construe the scope of the Guaranty differently (English law on guarantees is more protective of guarantors in some respects, e.g., the requirement of consideration for a continuing guarantee, though Section 1.4 of the Guaranty addresses this by deeming it a deed).

**Recommended fix.**

- This is difficult to fix now without Zisin Holdings' agreement (the Guaranty was executed as a deed and is a condition of Traipol entering the Agreement). If the relationship continues, negotiate a consent order or procedural agreement that the English and New York proceedings be coordinated.
- If the termination proceeds and Traipol makes a Demand under the Guaranty, be prepared for Zisin Holdings to argue English-law defences that might not be available under New York law.
- For any future guaranty or parent support arrangement, insist on the same governing law and jurisdiction as the underlying contract.

---

## 9. Automatic Renewal with 180-Day Notice Window

**Where:** Agreement, Section 11.2.

**Issue.** The Agreement renews automatically for successive 1-year terms unless either Party gives written notice of non-renewal at least 180 days before the end of the then-current term. The Initial Term ends on 31 August 2030. To prevent the first renewal, Traipol must give notice by **3 March 2030**.

**Why it matters.** A 180-day notice period is long. If Traipol is unhappy with the service in, say, January 2030, it has only about 60 days to decide whether to give non-renewal notice. Missing the window locks Traipol in for another 12 months at the then-current fee (which may have increased under Section 4.8).

**Recommended fix.**

- Calendar the non-renewal deadline immediately (3 March 2030 for the first renewal, and 180 days before each subsequent 1-year anniversary).
- Negotiate to reduce the notice period to 90 or 120 days, or to make the renewal optional (i.e., the Agreement expires at the end of the Initial Term unless Traipol affirmatively elects to renew).
- If the termination for Chronic Service Failure is upheld (or a settlement is reached), this issue becomes moot.

---

## 10. Fleet Count Does Not Reduce Below 36; Inactive Vessels Still Count

**Where:** Side Letter, Section 5.4 (no reduction in Annual License Fee); Section 2.2(c) (vessels in drydock/lay-up remain in Fleet Count).

**Issue.** Two related points:

(a) Section 5.4: "The Annual License Fee is not reduced by reason of the Fleet Count falling below thirty-six (36) in any Measurement Month." If Traipol sells vessels and its fleet drops to, say, 25, it still pays the full $1,840,000.

(b) Section 2.2(c): "a Vessel temporarily out of service for drydocking, repairs, lay-up or similar reasons remains in the Fleet Count unless Licensee removes it under Section 2.4 of the Agreement." A vessel in 6-month drydock is still counted. However, Section 7.1 permits removal at any time without penalty, and Section 3.5(b) waives the activation fee for re-additions within 12 months. So the practical cost of removing and re-adding is zero (no activation fee, no early-removal charge). The issue is administrative: Traipol must remember to remove vessels that go into extended lay-up.

**Why it matters.** Point (a) is a one-way ratchet that benefits Zisin. If Traipol's fleet contracts (e.g., due to market conditions or vessel sales), it pays for capacity it doesn't use. Point (b) is manageable but requires active fleet management.

**Recommended fix.**

- For point (a): negotiate a provision that if the Fleet Count is below 30 (or some other threshold) for more than 3 consecutive Measurement Months, the Annual License Fee reduces pro rata. This is unlikely to be accepted by Zisin given the fixed-fee structure, but it's worth raising in any renegotiation.
- For point (b): implement an internal process where the Fleet Performance Manager reviews the Fleet Count monthly and removes vessels entering extended drydock or lay-up (>60 days). Re-add them before the next voyage.

---

## 11. Model Accuracy Thresholds Do Not Apply for First 90 Days Per Vessel

**Where:** Quality Agreement, Schedule 2, Part 2 (final paragraph).

**Issue.** The model accuracy thresholds (±5% fuel consumption, ±0.3 knots speed, ±6 hours ETA) apply only "once its vessel performance profile has been calibrated with at least ninety (90) days of operating data." For new vessels, newbuildings, or vessels added to the fleet, there is a 90-day period with no objective accuracy benchmark.

**Why it matters.** During the first 90 days, if the software produces materially inaccurate routing for a newly added vessel, Traipol has no contractual benchmark to demonstrate non-conformance. The only recourse is the general warranty in Section 8.2(a) (software performs "materially in accordance with the Documentation"), which is vague. For a newbuilding delivered during the Term, the first 90 days of operation are often the most critical (breaking-in period, initial charter party with warranted performance).

**Recommended fix.**

- Negotiate a reduced threshold period for Sister Vessels (where a calibrated profile for the same hull design already exists) – e.g., 30 days instead of 90.
- Add a provision that if the deviation exceeds twice the Schedule 2 threshold (i.e., >10% fuel consumption) at any time during the first 90 days, Licensor shall recalibrate immediately and the period restarts.
- For newbuildings, require Licensor to validate the model against sea-trial data before the vessel's first commercial voyage (this is partially addressed by Side Letter Section 4.3, which requires calibration from model-test and sea-trial data, but there is no explicit accuracy guarantee).

---

## 12. Transition Period Costs Are Additive

**Where:** Agreement, Section 11.7; Side Letter, Section 8.3.

**Issue.** During the Transition Period (up to 180 days), Traipol pays: (a) a pro-rata portion of the Annual License Fee (Section 11.7), AND (b) Expansion Fees for any Measurement Month in which the Fleet Count exceeds 36 (Side Letter Section 8.3). Additionally, "any additional transition assistance" is charged at "Licensor's then-current professional services rates" (Section 11.7).

The Notice Letter (paragraph 4.4) requests that Zisin provide its proposed professional services rates within 10 Business Days and states that Traipol "will not be liable for any professional services charges that its project manager has not approved in writing in advance." This is good protection, but the base pro-rata fee plus Expansion Fees will still be significant: approximately $1,840,000 × (120/365) ≈ $605,000 for a 120-day Transition Period, plus any Expansion Fees.

**Why it matters.** Traipol is paying for a service it is terminating because of chronic failure. The cost is unavoidable under the current drafting (Section 11.7 is a right of Traipol, not an obligation of Zisin to provide free transition).

**Recommended fix.**

- In the termination negotiation (if Zisin disputes the termination, see Issue 1), seek to have Zisin waive or reduce the Transition Period fees as a gesture of good faith, given that the termination is triggered by Zisin's own service failures.
- If the transition proceeds as requested, ensure that the "professional services rates" for additional assistance are agreed in advance in writing (the Notice Letter already requires this). Set a cap or require itemised time-and-materials billing with pre-approval for any day-rate exceeding a specified threshold.
- Track the pro-rata calculation carefully. The Notice Letter (paragraph 6.2) proposes to set off the refund of prepaid fees against the Transition Period fees. Ensure this set-off is agreed in writing.

---

## 13. Deletion Timing: The "If Earlier" Trap in Section 11.6(e)

**Where:** Agreement, Section 11.6(e); Notice Letter, paragraph 5.4.

**Issue.** Section 11.6(e) provides that Licensor shall delete Vessel Data "following Licensee's written confirmation that it has received the Vessel Data, **or ninety (90) days after the effective date of termination or expiry if earlier**." The "if earlier" language means that if Traipol does not confirm receipt within 90 days of the Termination Date (13 June 2026), Zisin can delete the data on 11 September 2026 – which is *during* the 120-day Transition Period (ending 11 October 2026).

The Notice Letter (paragraph 5.4) expressly states: "Traipol does not consent to the period in Section 11.6(e) running from the Termination Date while the Licensed Software and the Services continue to be provided during the Transition Period." However, this is a request for Zisin's agreement, not a contractual right. The contract says "if earlier," and 90 days after 13 June is 11 September, which is earlier than Traipol's expected confirmation (after the Transition Period ends on 11 October).

**Why it matters.** If Zisin relies on the 90-day trigger and deletes Vessel Data on 11 September 2026, Traipol loses access to its own operational data (noon reports, voyage data, performance profiles, emissions data) while still operating the vessels under the Transition Period. This would be catastrophic for fleet operations and regulatory compliance (EU ETS, CII, EU MRV reporting).

**Recommended fix.**

- Obtain Zisin's written confirmation (as requested in paragraph 5.4) that deletion will occur only after Traipol's written confirmation of receipt of the final extract. If Zisin refuses, consider whether the provision is ambiguous enough to support Traipol's interpretation (arguably, "if earlier" should not operate to deprive Traipol of data it is still entitled to receive under Section 11.6(d) and the Transition Period).
- As a fallback, ensure the "initial extract" (requested by 12 June 2026 in paragraph 5.1(a)) is complete and verified before the 90-day deadline. If Traipol confirms receipt of the initial extract by 11 September 2026, the deletion trigger is satisfied, and the final extract (post-Transition Period) would be a separate obligation under Section 11.6(d) as applied during the Transition Period.
- Send a reminder to Zisin at day 60 after the Termination Date (12 August 2026) if confirmation has not yet been given, to preserve the argument that Traipol is acting diligently.

---

## 14. Publicity: Default Permission for Zisin to Name Traipol

**Where:** Agreement, Section 16.11; Notice Letter, paragraph 8.4.

**Issue.** Section 16.11 provides that "Licensor may identify Licensee as a customer by name in customer lists after the go-live of the initial Covered Vessels, **unless Licensee objects in writing**." The default is permission; Traipol must actively opt out. The Notice Letter (paragraph 8.4) objects "with effect from the Termination Date" and requests removal from all customer lists by 13 June 2026.

**Why it matters.** If the termination is disputed (Issue 1) and the Agreement continues, Traipol's objection may not be effective until the Termination Date actually takes effect. In the interim, Zisin could continue to list Traipol as a customer, potentially with negative implications for Traipol's commercial relationships (charterers may inquire why a fleet is using a voyage-optimization platform that is in termination dispute).

**Recommended fix.**

- Send a separate, immediate written objection under Section 16.11 (not relying on the termination notice), effective from the date of the objection. This is within Traipol's existing rights and does not require Zisin's agreement.
- If the termination is upheld, the objection in paragraph 8.4 is sufficient. If it is not upheld, the separate objection preserves Traipol's position.

---

## 15. NDA Evaluation Data Restrictions vs. Agreement License

**Where:** Mutual NDA, Section 5.2(c) (Zisin shall not use Evaluation Data "to calibrate, train or improve any model, algorithm or product other than for the Evaluation"); Agreement, Section 7.1(b) (license to use Vessel Data to "calibrate the vessel performance models applied to the Covered Vessels").

**Issue.** During the pre-contract Evaluation, Traipol provided Zisin with historical voyage data for up to 6 vessels (NDA Schedule, paragraph 1). Section 5.2(c) of the NDA prohibits Zisin from using that data to improve its platform. However, once the License Agreement is in place, Section 7.1(b) grants Zisin a license to use Vessel Data (which includes the same categories of data) to calibrate models. The question is whether the NDA restriction on the specific Evaluation Data survives and limits the broader Agreement license.

The NDA (Section 9.2) provides that obligations continue for 3 years after expiry (i.e., until 10 March 2030) and for trade secrets, source code, Evaluation Data and Personal Data, "for as long as the information remains confidential." So the NDA restriction on Evaluation Data is still in force.

**Why it matters.** If Zisin used Traipol's Evaluation Data (specific noon reports, sea-trial data, fuel consumption records for the 6 evaluation vessels) to improve the ZisinRoute platform for *other* customers, that would be a breach of the NDA. Traipol has no way of knowing whether this has occurred. The NDA provides for injunctive relief (Section 10.1) and an indemnity for breaches by Zisin's Representatives (Section 10.2), but enforcement would require Traipol to detect the misuse.

**Recommended fix.**

- In the termination/transition process, request written confirmation from Zisin that the Evaluation Data has been segregated from the general model calibration database and has not been used to improve the platform for other customers.
- If the relationship continues (termination fails), consider requesting an audit right specifically over the use of Evaluation Data, or a certification from Zisin's Quality Representative.
- Preserve the NDA and all Evaluation Data delivery records. The NDA is Traipol's only protection for this data (the Agreement's Vessel Data provisions apply to data provided *under* the Agreement, not data provided during the pre-contract Evaluation).

---

## 16. Short-Term Vessel Minimum Charge

**Where:** Side Letter, Section 3.3.

**Issue.** A Short-Term Vessel (time or trip charter of less than 12 months) is charged USD 4,250 per Measurement Month, with a minimum of one month. For a 2-week trip charter, Traipol pays $4,250 for approximately 14 days of use. The equivalent daily rate is ~$304/day. By comparison, a Tier 1 Expansion Vessel costs $46,000/year = ~$126/day. The Short-Term rate is roughly 2.4× the daily cost of a Tier 1 vessel.

**Why it matters.** If Traipol regularly takes in vessels on short trip charters (common in the dry-bulk market), the Short-Term Vessel fee can become expensive. However, the fee is only payable if the vessel is an *Expansion* Vessel (i.e., the Fleet Count exceeds 36). If Traipol's fleet is within the 36-vessel base allowance, Short-Term Vessels are free.

**Recommended fix.**

- Monitor the Fleet Count. If it is consistently below 36, Short-Term Vessels are no-cost and this issue is moot.
- If the Fleet Count regularly exceeds 36, negotiate a daily proration option for Short-Term Vessels of less than 14 days (e.g., a minimum charge of 50% of the monthly rate for charters of 8–14 days).
- Ensure that the designation of a vessel as a Short-Term Vessel is made in the activation notice (Side Letter Section 4.1(c)) to avoid being charged at the higher Pricing Tier rate by default.

---

## 17. Service Credits Are Not the Exclusive Remedy – But the Cap Still Applies

**Where:** Agreement, Section 10.4; Service Level Schedule, Section 5.1(e).

**Issue.** Section 10.4 states: "Service credits paid or credited under the Service Level Schedule shall count towards Licensor's liability under Section 10.2. Service credits are not Licensee's exclusive remedy for a failure to meet the service levels." This is important: it confirms that Traipol can claim damages *in addition to* service credits. However, those additional damages are still subject to the cap in Section 10.2 (unless they fall within a Section 10.3 exclusion).

The Notice Letter (paragraph 9.2) correctly reserves Traipol's rights and cites Section 10.4. But the practical recovery is limited: service credits (capped at 15% of the monthly fee per Reporting Period, i.e., ~$23,000 per month) plus damages up to the annual cap (~$1,840,000), less any service credits already applied.

**Why it matters.** This is not a drafting error but a commercial limitation. Traipol should be realistic about the quantum recoverable for the three Severity 1 Incidents. The service credits for the affected Reporting Periods will be modest. The damages claim (extra fuel, cost of alternative services, operational disruption) may be significant but is capped.

**Recommended fix.**

- Quantify the damages claim now (additional bunker cost, third-party weather service fees, manual planning costs, any charter party claims that are *direct* losses). This will be needed whether or not the termination is upheld.
- If the termination fails and Traipol remains under the Agreement, consider whether the accumulated service credits plus a damages claim are sufficient to justify continued use, or whether a commercial renegotiation (fee reduction, enhanced service levels) is more appropriate.
- Ensure that the damages claim is framed to avoid the Section 10.1 indirect-loss exclusion (see Issue 6).

---

## 18. Quality Agreement Audit Rights Are Limited to Once Per Year

**Where:** Quality Agreement, Section 9.9 (security audit); Section 12.1 (quality audit).

**Issue.** Traipol may audit Zisin's compliance with security (Section 9) "once in each Contract Year, and additionally following any Security Incident." It may audit quality compliance (Sections 3–8, 10–11) "once in each Contract Year," with an additional audit "following any Severity 1 Incident or any Quality Incident affecting the Routing Outputs of more than one Covered Vessel."

**Why it matters.** Given the three Severity 1 Incidents, Traipol is entitled to additional quality audits. But the security audit right is triggered only by a "Security Incident" (defined in the Agreement as unauthorised access to data or compromise of the Hosting Environment). None of the three incidents in the Notice Letter appears to be a Security Incident. So Traipol's next security audit is not until the next Contract Year anniversary (1 September 2027), unless a Security Incident occurs.

**Recommended fix.**

- Exercise the additional quality audit right now (triggered by the Severity 1 Incidents). Focus the audit on: (a) the change control process that allowed the Release in Incident 3 to be deployed with corrupted models; (b) the monitoring and alerting process that failed to detect the stale weather feed in Incident 2; and (c) the business continuity process that allowed the Hosting Environment failure in Incident 1 to persist for 11 hours.
- Request the SOC 2 Type II report and penetration test summary (Quality Agreement Section 9.5) immediately, without waiting for a formal audit.
- If the termination proceeds, include in the transition planning meeting (Notice Letter paragraph 10.3) a request for Zisin to provide all audit reports, validation reports, and change logs as part of the data handover.

---

## 19. Deferred Vessels: Two Still Not Live at Termination

**Where:** Amendment No. 1, Section 3.3 (go-live by 31 March 2026); Notice Letter, paragraph 7.1.

**Issue.** Amendment No. 1 required go-live for all five Deferred Vessels by 31 March 2026. The Notice Letter (paragraph 7.1) states that "go-live for two (2) of the Deferred Vessels has not yet occurred" as at 14 May 2026. Zisin was therefore in breach of the Amendment's deadline. Traipol elects not to require installation and will remove those two vessels from Schedule A.

**Why it matters.** This breach is additional evidence of Zisin's pattern of non-performance and supports Traipol's case that the service failures were not isolated. It also means that for those two vessels, Traipol paid the Annual License Fee (which covers up to 36 vessels) without receiving the service. While the fee is not vessel-specific (it's a flat fee for up to 36), the failure to deliver is still a breach.

If the termination is upheld, this is a further point in Traipol's favour. If the termination fails, this breach could support a termination for material breach under Section 11.3(a) (with 30-day cure), or at minimum a claim for damages or a fee credit.

**Recommended fix.**

- Document the breach precisely: the Amendment deadline was 31 March 2026; as at 14 May 2026, two vessels were not live; the Implementation Status Reports (required every 2 weeks under Amendment Section 3.4) should evidence the delay and its causes.
- Include this in any claim for damages or in the negotiation of a settlement.
- Remove the two vessels from Schedule A by notice under Section 2.4 as stated in paragraph 7.1, to stop any argument that Traipol is still "using" the service for those vessels.

---

## 20. Emissions Reporting Enhancements: Late Delivery and Partial Non-Delivery

**Where:** Amendment No. 1, Section 4.3 (delivery dates); Notice Letter, paragraphs 7.2–7.3.

**Issue.** The EU ETS (maritime) reporting and verifier export (Sections 4.2(a) and 4.2(d)) were due by 31 March 2026 but were delivered on 6 April 2026 – 6 days late. The FuelEU Maritime intensity calculation and charterer allocation (Sections 4.2(b) and 4.2(c)) were due by 30 June 2026. Traipol states it does not require these (paragraph 7.3) but "does not waive any right… in respect of any delay in those deliverables before the date of this letter."

**Why it matters.** The EU ETS maritime reporting has a compliance deadline. If Traipol's 2026 reporting period requires the data and the 6-day delay caused any issue with Traipol's submission timeline, this is a further breach. More importantly, the late delivery undermines any argument by Zisin that it was meeting its contractual obligations. The reservation of rights in paragraph 7.3 is appropriate.

**Recommended fix.**

- Confirm that the EU ETS reports and verifier exports delivered on 6 April 2026 are fit for purpose for Traipol's 2026 regulatory submissions. Test them against Traipol's verifier's requirements before the submission deadline.
- If the FuelEU enhancements are not delivered by 30 June 2026 (and the termination is still in effect), this is a further breach that can be added to the damages claim.
- Ensure that the EU ETS data is included in the Vessel Data extract (as requested in paragraph 7.2) so that Traipol has the raw data even if the software is decommissioned.

---

## 21. Office Lease: Committed Cost Context

**Where:** Office Lease, Sections 1.1, 4.1, 17.

**Issue.** Traipol has a 10-year lease (1 August 2025 to 31 July 2035) for 18,400 sq ft at 140 Broadway, 22nd Floor, with Fixed Rent of $1,104,000/year (rising to $1,195,000/year from August 2030). The Permitted Use includes "a fleet operations centre staffed on a continuous basis." The lease has a 5-year renewal option (Section 17) exercisable between 15 and 24 months before expiry (i.e., between June 2033 and March 2034).

**Why it matters.** This is not an issue with the Zisin documents per se, but it provides important context. Traipol has a significant committed cost for its New York operations centre that is independent of the software licensing. If the ZisinRoute platform is terminated and Traipol migrates to a replacement vendor, the operations centre (and its associated infrastructure: supplemental HVAC, 75kW emergency generator connection, satellite antennas) will still be needed. The lease is not at risk. However, if Traipol were to consider relocating its operations centre (e.g., to be closer to a new vendor's support team), the lease would be a constraint (assignment requires Landlord's consent under Section 12.1, with 50% profit share under Section 12.2).

**Recommended fix.** No action required in respect of the Zisin relationship. Note for the client's commercial team that the operations centre is secured through 2035 and is not a factor in the platform decision.

---

## 22. NDA Non-Solicitation Clause

**Where:** Mutual NDA, Section 11.1.

**Issue.** For the NDA term (2 years from 10 March 2025, i.e., until 10 March 2027) and 12 months afterwards (i.e., until 10 March 2028), neither Party may solicit the other's employees with whom it had "material contact in connection with the Purpose."

**Why it matters.** If Traipol is considering hiring Zisin personnel (e.g., a domain expert in voyage optimization) as part of its transition to a replacement platform, the non-solicit would be breached if the approach is characterised as "solicitation." A general advertisement or a candidate's spontaneous approach is excluded (Section 11.2). The risk is low but worth noting.

**Recommended fix.** If Traipol intends to recruit any Zisin personnel during the transition, ensure the approach is through a general recruitment process (not targeted at Zisin employees) or wait until 10 March 2028.

---

## Summary of Priority Actions

| Priority | Issue | Action | Deadline |
|----------|-------|--------|----------|
| **1** | Termination notice out of time (Issue 1) | Assess alternative termination grounds; prepare fallback negotiation strategy | Immediate |
| **2** | Deletion "if earlier" trap (Issue 13) | Obtain Zisin's written confirmation re: deletion timing | Before 11 September 2026 |
| **3** | Publicity opt-out (Issue 14) | Send separate immediate objection under Section 16.11 | Immediate |
| **4** | Quantify damages claim (Issue 17) | Instruct operations team to compile cost data for Incidents 1–3 | Before transition planning meeting (week of 25 May 2026) |
| **5** | Security obligations precedence (Issue 3) | Raise in any renegotiation or settlement; frame future claims as "breach of Section 7" | Ongoing |
| **6** | Assignment right (Issue 4) | Raise in any renegotiation; monitor for any assignment notice | Ongoing |
| **7** | Guaranty / Side Letter gap (Issue 7) | Request confirmation or deed of adherence from Zisin Holdings | Before making any Demand under the Guaranty |
| **8** | Quality audit (Issue 18) | Exercise additional audit right; request SOC 2 and pen test reports | Within 30 days |

---

*This memorandum is prepared for internal discussion purposes and does not constitute legal advice to the client. All recommendations should be reviewed in light of the full factual record and the client's commercial objectives before any communication with Zisin.*