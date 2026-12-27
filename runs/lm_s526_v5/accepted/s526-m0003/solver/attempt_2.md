# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Danar Hospitality Group, LLC – Stelox StayDesk Software License: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all ten documents in the matter folder. The arrangement consists of a Software License Agreement (March 3, 2025), Order Form No. 1, a Data Processing Addendum, an Implementation SOW, a Parent Guaranty from Stelox Group Holdings, Inc., and Amendment No. 1 (September 15, 2025). On November 18, 2026, Stelox delivered a notice of assignment transferring the contract to its affiliate, Stelox Hotel Collection LLC, effective January 4, 2027.

I have identified the following issues, in order of priority. For each, I cite the document and section, explain the practical risk to Danar, and recommend a fix.

---

## 1. Liability Cap Carve-Out for Information Security Was Inadvertently Lost in Amendment No. 1

**Where:** Software License Agreement § 10.3(b); Amendment No. 1, §§ 2.1–2.2 and 3.1–3.4.

**Explanation.** Section 10.3(b) of the Agreement carves out "Licensor's breach of Section 8" from the liability cap in § 10.2 (capped at fees paid in the preceding 12 months, approximately $412,800). In the original Agreement, Section 8 was "Information Security and Data Breach." Amendment No. 1 deleted and replaced Section 8 with a new "Service Levels" section (§ 2.1) and moved the information security provisions to new Section 15 (§ 2.2). The Amendment made conforming changes to §§ 7.2, 14.2, 17.7, and 14.6 (§ 3.1–3.4) but **did not update § 10.3(b)**. As a result, the uncapped-liability carve-out now refers to "Section 8" (Service Levels) rather than "Section 15" (Information Security). A breach of Stelox's security obligations (e.g., a data breach caused by inadequate safeguards) would fall **inside** the ~$412,800 cap.

**Why it matters.** A security breach at 14 hotels processing guest payment card data, government IDs, and personal information could generate notification costs, credit monitoring, forensic investigation, regulatory fines, and guest class actions well in excess of $412,800. The entire point of the carve-out was to leave Stelox fully exposed for security failures. As drafted, Danar bears the excess.

**Recommended fix.** Amend § 10.3(b) to read "Licensor's breach of Section 15" (or "Section 8 or Section 15" to preserve both). This is a one-line correction and should be raised immediately, before the assignment takes effect.

---

## 2. Exclusivity Clause Is Materially Broader Than What Was Agreed in the Term Sheet

**Where:** Software License Agreement § 3.4 and § 1.1 (definitions of "Competing Product" and "Customer Property"); Term Sheet §§ 6.1–6.2.

**Explanation.** The Term Sheet limited exclusivity to "property management software only, at the Licensed Properties, during the Term" (§ 6.1) and expressly stated it would not restrict "the software Danar uses for other functions at the Licensed Properties, the software Danar or its affiliates use at hotels that are not Licensed Properties, or Danar's selection of software after the Term ends" (§ 6.2).

The executed Agreement is broader in three respects:

- **Scope of properties.** § 3.4 prohibits use of a Competing Product "at any **Customer Property**," defined (§ 1.1) as any hotel "owned, managed, leased or franchised by Customer or any of its Affiliates, **whether at the Effective Date or at any time thereafter**." This captures hotels Danar acquires or opens in the future, not just the 14 Licensed Properties.
- **Scope of functionality.** "Competing Product" (§ 1.1) covers software providing "property management, **revenue management, channel management or guest engagement** functionality." The Term Sheet limited this to "property management software only."
- **Duration.** § 3.4 extends exclusivity "for twelve (12) months **after** the expiration or termination of this Agreement." The Term Sheet contained no post-termination tail.

**Why it matters.** If Danar opens a 15th hotel or acquires a small group, it cannot deploy an alternative PMS, a different revenue management tool (e.g., a standalone RMS), or a guest engagement platform at that property without breaching the Agreement. The 12-month tail means Danar is locked out even after it has terminated or the term expires. For a boutique hotel operator that may want to mix and match best-of-breed tools, this is a significant operational constraint.

**Recommended fix.** Amend § 3.4 to: (a) limit the restriction to "Licensed Properties" (not all Customer Properties); (b) narrow "Competing Product" to property management functionality only (delete "revenue management, channel management or guest engagement"); and (c) delete the 12-month post-termination tail. If Stelox resists, a fallback is to limit the tail to six months and to exclude properties added after the Effective Date.

---

## 3. Automatic Renewal for 36-Month Terms with a Narrow 30-Day Notice Window

**Where:** Order Form No. 1, § 4.1; Term Sheet § 4.3.

**Explanation.** The Term Sheet provided for "successive **12-month** renewal terms" with non-renewal notice "at least sixty (60) days before the end of the then-current term" (§ 4.3). The executed Order Form provides for "successive **thirty-six (36) month** Renewal Terms" with notice required "no more than ninety (90) **and no less than sixty (60)** days before expiration" (§ 4.1).

The 30-day window (between day 90 and day 60 before expiration) is narrow. If Danar's legal team sends notice at day 91, it is premature and ineffective. If it sends notice at day 59, it is too late. Missing the window locks Danar in for another three years at the then-current fees (subject to the 5% annual increase cap in Agreement § 4.3).

**Why it matters.** A 36-month unintended renewal represents approximately $1.24 million in additional committed spend. For a company that may be evaluating alternatives or restructuring its portfolio, this is a significant trap.

**Recommended fix.** Amend Order Form § 4.1 to: (a) reduce the renewal term to 12 months (consistent with the Term Sheet); and/or (b) change the notice requirement to "no less than sixty (60) days" (deleting the 90-day upper limit) so that early notice is always effective. If Stelox insists on 36-month renewals, at minimum the notice window should be widened to "no less than 60 days and no more than 180 days."

---

## 4. Parent Guaranty May Not Cover the Assignee's Obligations

**Where:** Stelox Letter (Nov. 18, 2026), §§ 1.2, 3.1–3.3; Parent Guaranty, §§ 1.1, 2.1, 3.1(d).

**Explanation.** The Stelox Letter assigns the Agreement, Order Form, DPA, and Implementation SOW to Stelox Hotel Collection LLC effective January 4, 2027. The Letter's table of "Assigned Documents" (§ 3.1) does **not** include the Parent Guaranty. The Letter states that "the assignment does not amend any Assigned Document" (§ 3.3) and that references to "Licensor" in the Assigned Documents are to be read as references to the Assignee (§ 3.3).

The Parent Guaranty guarantees "Licensor's" obligations under the "Transaction Documents" (§ 2.1). "Transaction Documents" is defined as "the License Agreement, each Order Form, the DPA and each SOW" (§ 1.1). The Guaranty is not affected by "any change in the corporate existence, structure, ownership or control of Licensor" (§ 3.1(d)). However, an assignment of the contract to a different legal entity is not the same as a change in Licensor's corporate structure. Stelox Systems, Inc. still exists; it has simply transferred its contractual rights and obligations to its sister subsidiary.

It is arguable that § 3.1(d) covers this (the identity of the entity performing as "Licensor" has changed), but the point is not free. If Stelox Hotel Collection LLC defaults and Danar calls on the Guaranty, Stelox Group Holdings could argue that the Guaranty was given to back Stelox Systems, Inc. specifically and does not extend to a different obligor.

**Why it matters.** The Parent Guaranty is Danar's primary credit protection. If it does not clearly cover the Assignee, Danar's remedy for non-payment or non-performance is limited to the (uncapped, but practically constrained) claims against Stelox Hotel Collection LLC, a newly created entity that operates 11 hotels and may have a different balance sheet than Stelox Systems, Inc.

**Recommended fix.** Before the Assignment Effective Date, require Stelox Group Holdings, Inc. to deliver a written confirmation (or a short amendment to the Guaranty) stating that the Guaranty continues to cover all obligations of Stelox Hotel Collection LLC under the Assigned Documents as the successor Licensor. Alternatively, require the Assignee to provide its own credit support (e.g., a letter of credit or a parent guaranty from Stelox Group Holdings specifically naming the Assignee).

---

## 5. Insurance Certificate Names the Wrong Entity After the Assignment

**Where:** Stelox Certificate of Insurance (April 3, 2026), §§ 3, 6, 7.1, 7.5; Stelox Letter, §§ 5.1, 8.1; Software License Agreement § 9.5.

**Explanation.** The current Certificate of Insurance (policy period April 1, 2026 – April 1, 2027) names **Stelox Systems, Inc.** as the Named Insured. The additional insured endorsements (§ 7.5) cover Danar "with respect to liability arising out of the **Named Insured's** operations or services described in Section 7.1." Section 7.1 describes Stelox Systems, Inc.'s performance under the Agreement.

After January 4, 2027, the contracting party will be Stelox Hotel Collection LLC. The Letter (§ 8.1) states the Assignee "will maintain the insurance required" and that a certificate "will be furnished on request," but no such certificate is in the folder. The existing policy remains in the name of Stelox Systems, Inc. through April 1, 2027.

Additionally, the Technology E&O / Cyber policy (§ 6.6) is **claims-made**. If coverage is not renewed continuously (or an Extended Reporting Period is purchased), claims first made after the policy expires will not be covered, even for wrongful acts that occurred during the policy period.

**Why it matters.** If a claim arises between January 4, 2027 and April 1, 2027 (or after, if the policy lapses), there is a risk that: (a) Danar's additional insured status does not attach because the operations giving rise to the claim are now those of Stelox Hotel Collection LLC, not the Named Insured; and (b) the claims-made policy may not respond if it is not renewed in the Assignee's name with the same or earlier retroactive date.

**Recommended fix.** Before the Assignment Effective Date, require the Assignee to: (a) be added as a Named Insured (or at minimum as an additional insured with the same scope) on all policies listed in the certificate, or to bind its own policies meeting the § 9.5 requirements; and (b) confirm in writing that the claims-made cyber/technology E&O policy will be renewed with a retroactive date no later than January 1, 2015 (or that a tail/ERP has been purchased). Request a revised certificate naming the Assignee.

---

## 6. DPA Governing Law and Jurisdiction Conflict with the Main Agreement

**Where:** Data Processing Addendum, §§ 11.1–11.2; Software License Agreement, §§ 17.1–17.2; Agreement § 1.3 (Order of Precedence).

**Explanation.** The main Agreement is governed by Delaware law with exclusive jurisdiction in New Castle County, Delaware (§§ 17.1–17.2). The DPA is governed by **New York** law with exclusive jurisdiction in **New York County, New York** (§§ 11.1–11.2). The Order of Precedence (§ 1.3) provides that the DPA "shall prevail with respect to the Processing of Personal Data."

This creates a split: a data breach dispute that involves both processing issues (governed by the DPA / New York law) and other contractual issues (governed by the Agreement / Delaware law) could require parallel or sequential litigation in two different jurisdictions under two different bodies of law.

**Why it matters.** In a Security Incident, Danar will want to assert claims for breach of security obligations, indemnification, and possibly the uncapped liability under § 10.3. If the DPA's New York forum clause is read to capture all "disputes arising out of or relating to the Processing of Personal Data," Stelox could argue that Danar must litigate the entire data breach claim in New York under New York law, even the parts that implicate the Agreement's indemnification and liability provisions.

**Recommended fix.** Amend DPA §§ 11.1–11.2 to conform to the Agreement (Delaware law, New Castle County jurisdiction). If there is a business reason for the New York forum (e.g., Stelox's standard form), at minimum add a provision clarifying that the DPA's forum clause applies only to disputes exclusively about the DPA's data protection obligations, and that all other disputes (including indemnification, liability, and payment) are governed by the Agreement's forum clause.

---

## 7. The Assignee Is a Direct Competitor

**Where:** Stelox Letter, § 2.2.

**Explanation.** The Letter discloses that Stelox Hotel Collection LLC "operates eleven boutique hotels." Danar operates 14 boutique hotels in the same Northeast corridor (Philadelphia, Baltimore, Washington, New York, Boston, etc.). The Assignee will have access to Danar's Customer Data, which includes "rate and pricing data," "operational reports," and "room inventory" (Agreement § 1.1, definition of "Customer Data").

While the Agreement's confidentiality provisions (§ 12) and the DPA's processing restrictions (§ 4.1) prohibit Stelox from using Danar's data for its own commercial benefit, the structural conflict is real: the entity holding Danar's pricing and occupancy data is also operating competing hotels.

**Why it matters.** Even with contractual protections, the risk of inadvertent or intentional data leakage increases when the counterparty is a direct competitor. In a dispute, Danar would have to prove misuse, which is difficult. The practical effect is that Danar's competitive intelligence (rates, RevPAR, group business, guest preferences) is in the hands of a competitor.

**Recommended fix.** This is a business decision for Danar's management. From a legal standpoint, consider: (a) requiring the Assignee to implement information barriers between its hotel operations team and its software services team; (b) adding a specific covenant that the Assignee shall not use Danar's Customer Data, Aggregated Data, or any operational metrics derived therefrom in connection with the Assignee's own hotel operations; and (c) reserving the right to audit compliance with that covenant. If Danar is uncomfortable with the competitive overlap, this may be a point to raise in negotiations about renewal or termination rights.

---

## 8. Fees Are Non-Cancellable and Non-Refundable; No Right to Reduce Scope

**Where:** Software License Agreement § 5.1; Order Form No. 1, § 3.1.

**Explanation.** Section 5.1 provides that "Fees are non-cancellable and non-refundable, and the number of Licensed Properties and modules licensed may not be reduced during the then-current Subscription Term." There is no provision permitting Danar to remove a property from the subscription if it sells, closes, or franchises out a hotel.

**Why it matters.** Danar's business model may involve portfolio changes. If Danar sells The Hudson Tannery (29 rooms) or closes a property, it continues to pay the full $412,800 annual fee with no credit. Over a 36-month term, that is up to $1.24 million in fees for properties no longer in the subscription.

**Recommended fix.** Add a provision permitting Danar to remove a Licensed Property on 90 days' written notice, with a pro rata credit (or reduction in the Annual Subscription Fee for the remainder of the term) calculated on a per-property basis. The per-property rate is implied: $412,800 ÷ 14 properties ≈ $29,486 per property per year. If Stelox resists a true-up, at minimum allow Danar to remove properties without penalty if the property is sold, closed, or ceases to be a "Customer Property."

---

## 9. Service Credits Are the Sole Remedy for Availability Failures; Maximum Credit Is Inadequate

**Where:** Software License Agreement § 7.2 (as amended by Amendment No. 1, § 2.1, new § 8.7); Order Form No. 1, Schedule C, §§ C.2, C.4; Agreement § 14.2.

**Explanation.** Service credits are Danar's "sole and exclusive remedy" for any failure to meet the 99.9% Availability Commitment, except for the right to terminate under § 14.2 (which requires missed availability in 3 of any rolling 12 months). The maximum monthly credit is 30% of one-twelfth of the Annual Subscription Fee = 30% × $34,400 = **$10,320** (Schedule C, § C.4).

For context: a single 8-hour outage across all 14 properties would reduce monthly availability to approximately 94.4% (8 hours ÷ 720 hours in a 30-day month). The credit would be 30% × $34,400 = $10,320. Meanwhile, 14 boutique hotels at an average of ~$250 ADR × ~65% occupancy × 693 rooms × 8 hours of lost front-desk operations represents a revenue exposure in the hundreds of thousands of dollars, plus guest dissatisfaction and reputational harm.

**Why it matters.** The service credit regime provides a trivial financial remedy for what is, for a hotel operator, a critical business disruption. Danar has no termination right for a single catastrophic month and no damages remedy beyond the credit.

**Recommended fix.** (a) Add a termination right if availability falls below 95% in any single calendar month (not just the 3-in-12-months trigger in § 14.2); (b) increase the maximum monthly service credit to 50% or 100% of the monthly fee for availability below 95%; and/or (c) carve out Severity 1 events lasting more than 4 consecutive hours from the "sole remedy" language, permitting Danar to claim actual damages for those events.

---

## 10. Assignment Clause Permits Transfer to Any "Successor" Without Consent

**Where:** Software License Agreement § 16.2.

**Explanation.** Section 16.2 permits either party to assign the Agreement "to any of its Affiliates without the other party's consent, **or to a successor to all or substantially all of its business or assets to which this Agreement relates, whether by merger, acquisition, reorganization, sale of assets or otherwise, upon written notice to the other party**."

This means Stelox (or its parent) could sell the StayDesk business to a third party—a competitor, a private equity firm, or a company with inferior security practices—and Danar would have no consent right, only notice.

**Why it matters.** Danar selected Stelox after a competitive process (Term Sheet § 1.1) and conditioned execution on a satisfactory security review and reference calls (Term Sheet § 13.4). A forced assignment to an unknown successor could undermine those conditions. The November 2026 assignment to an affiliate that operates competing hotels (Issue 7) is a preview of the risk.

**Recommended fix.** Delete the "successor" language from § 16.2, limiting permitted assignments without consent to Affiliates only. If Stelox insists on retaining the successor right, add conditions: (a) the successor must be a bona fide competitor or business with comparable security certifications (SOC 2 Type II, PCI DSS); (b) the successor must assume the Parent Guaranty or provide equivalent credit support; and (c) Danar may terminate the affected Order Form without penalty if the assignment is to a successor that does not meet those conditions.

---

## 11. DPA Backup Deletion Period of 90 Days Is Long for Sensitive Guest Data

**Where:** Data Processing Addendum, § 12.3; Agreement § 6.6.

**Explanation.** After the Data Retrieval Period (60 days post-termination, Agreement § 14.5), the DPA requires Licensor to delete Personal Data, "including backup copies in accordance with its standard backup rotation, which shall not exceed ninety (90) days" (DPA § 12.3). The Agreement requires daily backups retained for "at least thirty (30) days" (§ 6.6).

This means that after termination, guest Personal Data (including payment card tokens, government IDs, and stay history) could remain in Stelox's backups for up to 90 days beyond the 60-day retrieval period—a total of up to 150 days post-termination.

**Why it matters.** For a hotel operator handling sensitive guest data, a 150-day tail of data retention by a former vendor (who may now be a competitor, per Issue 7) is longer than ideal from a data minimization and privacy risk perspective.

**Recommended fix.** Amend DPA § 12.3 to reduce the maximum backup retention to 30 days (aligning with the minimum backup period in Agreement § 6.6), or require that backup copies be encrypted with a key that is destroyed at the end of the Data Retrieval Period, rendering the data unrecoverable.

---

## 12. Deemed Acceptance in Implementation SOW Is Aggressive

**Where:** Implementation SOW, § 7.5.

**Explanation.** If Danar does not respond to an acceptance request within 5 Business Days, and then does not respond to a reminder within 3 additional Business Days, the Property Go-Live is "deemed accepted." The total response window is 8 Business Days.

While § 7.6 preserves Danar's warranty rights, deemed acceptance shifts the practical burden: once a go-live is "accepted," Stelox can bill the corresponding milestone (e.g., M2 at 20% = $37,280 for the pilot) and Danar's leverage to require corrections is reduced to a warranty claim rather than a pre-acceptance condition.

**Why it matters.** During implementation, Danar's property teams are running live hotels. The project manager may be stretched thin. An 8-Business-Day window is tight, and a missed deadline could result in payment of a milestone for a go-live that still has open issues.

**Recommended fix.** Extend the initial response period to 10 Business Days and the reminder response period to 5 Business Days. Alternatively, provide that deemed acceptance does not apply if there are any open Severity 1 or Severity 2 defects (consistent with the Acceptance Criteria in § 7.2(b)).

---

## 13. DPA Assistance Cost Threshold May Be Inadequate

**Where:** Data Processing Addendum, § 9.5.

**Explanation.** Licensor provides assistance with Consumer Requests, regulatory inquiries, and data protection assessments "at no additional charge, except that Licensor may charge its then-current professional services rates for assistance requested by Customer that exceeds forty (40) hours in any calendar year."

**Why it matters.** In a year with a Security Incident, Danar could easily exceed 40 hours of assistance requests (regulator calls, consumer response coordination, forensic support, data mapping for assessments). At Stelox's professional services rates (Implementation SOW § 10.4 shows rates of $185–$250/hour), 100 excess hours could cost $18,500–$25,000. This is an unexpected out-of-pocket cost triggered by Stelox's own security failure.

**Recommended fix.** (a) Increase the free threshold to 80 hours per year; and/or (b) provide that all assistance required as a result of a Security Incident caused by Licensor's breach is free (i.e., the 40-hour cap does not apply to incident-related assistance). This is consistent with the cost-reimbursement obligation in Agreement § 15.5(d) (as renumbered by Amendment No. 1).

---

## 14. No Right to Object to or Condition the Assignment

**Where:** Software License Agreement § 16.2; Stelox Letter, § 1.2.

**Explanation.** Because the assignment is to an Affiliate, it is permitted under § 16.2 "without the other party's consent" upon written notice. Danar had no opportunity to review the Assignee's financial condition, security posture, or operational capabilities before the assignment took effect. The Letter requests that Danar "countersign the acknowledgment of receipt" (§ 11.1(d)), but this is characterized as "for administrative purposes" (§ 11.3) and does not constitute consent.

**Why it matters.** Danar is now contractually bound to a counterparty it did not select. The Assignee operates competing hotels (Issue 7), is a newly formed entity with no independent financial track record in the folder, and the insurance and guaranty gaps (Issues 4–5) have not been resolved.

**Recommended fix.** While Danar cannot retroactively block the assignment, it should: (a) make the acknowledgment of receipt conditional on Stelox Group Holdings delivering the guaranty confirmation (Issue 4) and the Assignee delivering a compliant certificate of insurance (Issue 5); (b) update its contract management and vendor risk records to reflect the new counterparty; and (c) calendar the January 4, 2027 effective date for internal briefing of AP, IT, and legal teams per the Letter's transition timetable (§ 4.2).

---

## Items Reviewed and Found Acceptable

For completeness, the following were reviewed and present no material issue for Danar:

- **Data location** (Agreement § 6.5; DPA § 12.1; Order Form § 10.1): U.S.-only storage, with consent required for any change. Consistent across documents.
- **Security controls** (Agreement § 15, as renumbered; DPA Annex B): Comprehensive and appropriate for a hospitality PMS.
- **Security Incident notification** (Agreement § 15.4; DPA § 8.1): 48-hour notice, with specified content and cooperation obligations.
- **Customer Data ownership** (Agreement § 6.1): Clear.
- **Data Retrieval Period** (Agreement § 14.5): 60 days, standard format, no charge. Reasonable.
- **Go-live delay abatement** (Order Form § 2.4): Pro rata daily abatement for Licensor-caused delays. Consistent with Term Sheet § 5.7.
- **Force majeure** (Agreement § 17.7): Does not excuse BC/DR obligations; 15-day termination right with refund. Reasonable.
- **Non-solicitation** (Agreement § 16.5): Mutual, 12 months post-SOW. Standard.
- **Implementation SOW fixed fee** (§ 9.1, 9.6): $186,400 fixed, not subject to increase for additional effort. Favorable to Danar.

---

## Recommended Next Steps

1. **Immediately** (before January 4, 2027): Raise Issues 1, 4, and 5 with Stelox. The liability cap error (Issue 1) is a drafting defect that should be corrected by amendment. The guaranty and insurance gaps (Issues 4–5) should be closed before the assignment takes effect.
2. **In connection with the Year 3 invoice (April 1, 2027):** Raise Issues 2, 3, 8, 9, and 10 as part of a broader amendment or as conditions to renewal. Danar's leverage is greatest before the renewal notice window opens (approximately January–February 2028 for the Initial Term expiration on March 31, 2028).
3. **Internally:** Brief Danar's AP, IT, and legal teams on the transition timetable in the Stelox Letter (§ 4.2). Calendar the non-renewal notice window. Update the vendor risk file to reflect Stelox Hotel Collection LLC as the counterparty and note the competitive overlap (Issue 7).