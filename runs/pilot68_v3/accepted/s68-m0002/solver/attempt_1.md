# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Tailosk Linen & Uniform Services, Inc. – Review of WashLoop Software License Arrangement with Voupourt Software, LLC

---

## Summary

I have reviewed all nine documents in the matter folder. I have identified **fourteen issues** ranging from critical to moderate. The two most urgent are: (1) Tailosk's Rejection Notice of the Production Release was delivered outside the contractual window, resulting in deemed acceptance and loss of the Quality Agreement's specific remedies; and (2) the Parent Guarantor never countersigned the confirmation required by Amendment No. 1, leaving the guaranty's extension to the amended obligations in doubt.

Issues are listed in priority order.

---

## 1. Rejection Notice Was Late – Production Release Deemed Accepted

**Where:** Quality Agreement §5.3; Amendment No. 1, Recital C; Implementation Project Plan §5.2 (Milestone M9)

**Issue.** The Production Release was delivered on April 6, 2026 (Implementation Plan, Milestone M9; confirmed in Amendment No. 1, Recital B). Quality Agreement §5.3 gives Licensee **fifteen (15) Business Days** after the Delivery Date to serve a Rejection Notice. Counting from April 7, 2026 (a Tuesday), the fifteenth Business Day falls on **April 27, 2026**. The Rejection Notice is dated **May 14, 2026** – eleven Business Days outside the window.

Under §5.3, failure to serve a timely Rejection Notice results in **deemed acceptance** on the last day of the period (April 27, 2026). Following deemed acceptance, §5.3 provides that "Licensee's remedy for any failure of the Production Release to meet the Acceptance Criteria is re-performance and correction under Sections 11.2 and 11.3 of the Agreement."

**Why it matters.** Tailosk has lost two significant remedies that would otherwise have been available:

- **Correction and redelivery within 20 Business Days at no charge** (Quality Agreement §5.4), with a further right to reject the redelivered release.
- **Recovery of all Implementation Fees paid** ($186,500) as an alternative to correction (Quality Agreement §5.3(b)).

Tailosk's remaining remedy is the general software warranty in Agreement §11.2: Licensor must correct the non-conformity "within the response and resolution times in Exhibit A," and if it fails to correct a *material* non-conformity within **sixty (60) days** after notice, Licensee may terminate the affected Order Form and receive a refund of prepaid Subscription Fees for the remainder of the term. This is a slower, less certain path, and the 60-day cure period is long for a production environment serving healthcare customers.

Additionally, the 40% Implementation Fee milestone ($74,600) tied to "Acceptance of the Production Release" (Order Form No. 001, §3.4) is arguably now payable, because deemed acceptance occurred on April 27, 2026. Quality Agreement §5.7 permits Licensor to invoice "on or after Acceptance," and deemed acceptance qualifies.

Amendment No. 1, Recital C states that "Nothing in this Amendment waives, releases or otherwise affects Licensee's rights in respect of the Rejection Notice." This recital preserves Tailosk's rights but does **not** cure the timing defect. It is not a waiver by Voupourt of the deemed-acceptance provision.

**Recommended fix.**

- Immediately assess whether the defects identified in the Rejection Notice are "material non-conformities" under Agreement §11.2. If so, send a formal notice of material non-conformity under §11.2 to start the 60-day clock (if not already running).
- Consider whether Voupourt may have, by its conduct in negotiating Amendment No. 1 while acknowledging the Rejection Notice in Recital C, waived strict compliance with the 15-Business-Day deadline or agreed to treat the late notice as effective. Document any such understanding in writing.
- If the defects are severe and Voupourt resists, evaluate whether the issues constitute a material breach of the Agreement giving rise to a termination right under §9.3 (30-day cure).
- As a fallback, ensure that all open defects are logged in the Defect log (Quality Agreement §7.2) with appropriate Severity Levels so that resolution targets in Exhibit A apply and chronic failure could support the §9.3 termination right (missed availability SLA in 3 of 6 months) or the §11.2 termination right (uncorrected material non-conformity after 60 days).

---

## 2. Parent Guarantor Did Not Countersign Amendment No. 1

**Where:** Amendment No. 1, §9.1–9.2 and Guarantor Confirmation signature block (page 3); Parent Guaranty §4.2

**Issue.** Amendment No. 1, §9.1 requires Voupourt Holdings, Inc. to "countersign[] this Amendment in the space provided below to confirm that the Parent Guaranty continues in full force and effect and extends to Licensor's obligations under the Agreement as amended by this Amendment." §9.2 required delivery of the countersigned confirmation "on or before the Amendment Effective Date or, if later, within five (5) Business Days after Licensee's signature."

The Guarantor Confirmation block on page 3 of the Amendment shows **blank lines** for Name, Title, and Date. The confirmation was never executed.

**Why it matters.** The Parent Guaranty itself is strong: §4.2 provides that the Guarantor "consents in advance to every amendment, supplement and other modification of the Guaranty Documents" and that "the Guarantor's confirmation of any such modification, if requested by the Beneficiary, is for evidentiary purposes only and is not a condition to the extension of this Guaranty." So the guaranty likely extends to the amended obligations regardless of the missing signature.

However, the missing countersignature creates an **evidentiary gap**. In a dispute, Voupourt Holdings could argue that it never confirmed the extension, or that the Amendment introduced obligations (e.g., implementation at two new plants, hypercare, data migration from the Legacy System) that it did not intend to guarantee. While §4.2 makes confirmation "not a condition," the argument would still require litigation to resolve, and Tailosk would prefer a clean paper trail.

**Recommended fix.** Send a written request to Voupourt Holdings (c/o Lydia C. Ferrant, CFO, per the Guaranty notice address in §12.1) to execute and deliver the Guarantor Confirmation immediately, referencing Amendment No. 1 §9.1–9.2. Cite the Parent Guaranty §8.4 (right to request a written confirmation within 10 Business Days). If Voupourt Holdings resists, consider whether the missing signature constitutes a failure by Licensor to cause the Parent Guaranty to "remain in full force and effect" under Agreement §14.2, which is stated to be a material breach.

---

## 3. Customer Data Indemnity Is One-Way and Uncapped, With No Carve-Out for Licensor-Caused Breaches

**Where:** Side Letter §3.1–3.2; Agreement §12.2–12.3; Agreement §7.2, §7.4, Exhibit B

**Issue.** Side Letter §3.1 requires **Licensee** to defend and indemnify **Licensor** against "all Claims arising out of or relating to the Customer Data," including claims by Healthcare Customers, individuals, and regulators. §3.2 expands this to cover "any alleged violation of Data Protection Laws in connection with the Customer Data."

There is **no corresponding indemnity from Licensor** for claims arising from Licensor's own breach of its data-protection obligations (e.g., a security failure under §7.4 or Exhibit B, an unauthorized use under §7.2, or a subprocessor breach under §7.9).

Furthermore, Agreement §12.3(a) excludes "each party's indemnification obligations under this Agreement" from the liability cap in §12.2. Because the Side Letter is incorporated into the Agreement (§5.1), the Side Letter §3.1 indemnity is **uncapped**. Tailosk's exposure for any data-related claim – even one caused entirely by Voupourt's security failure – is unlimited.

**Why it matters.** Tailosk serves hospitals and healthcare systems. A data breach at Voupourt's Hosted Environment could trigger:

- Regulatory actions (HIPAA OCR, state AGs) with six- or seven-figure penalties.
- Class actions or individual claims by patients or uniform wearers.
- Claims by Healthcare Customers under their contracts with Tailosk.

Under the current Side Letter, if any of those claims are characterized as "arising out of or relating to the Customer Data," Tailosk must indemnify Voupourt – even if Voupourt's own failure to encrypt data, to patch a vulnerability, or to control subprocessor access caused the breach. Meanwhile, Voupourt's own liability to Tailosk for the same breach is capped at 12 months of fees (approximately $412,800) under Agreement §12.2, unless the breach constitutes gross negligence or willful misconduct (a high bar).

**Recommended fix.**

- Negotiate an amendment to Side Letter §3.1 to add a carve-out: the indemnity does not apply to the extent a Claim arises from Licensor's breach of Section 7 (Customer Data and Security), Exhibit B, or its obligations under Section 7.2 (Use Restrictions) or Section 7.9 (Subprocessors).
- Alternatively, add a mutual indemnity: Licensor indemnifies Licensee for Claims to the extent arising from Licensor's breach of its data-protection, security, or use-restriction obligations.
- In the interim, ensure that Tailosk's own cyber insurance (if any) and its Healthcare Customer contracts allocate breach risk appropriately, so that a Voupourt-caused incident does not leave Tailosk with a net uncapped loss.

---

## 4. No Order Form Executed for the Acquired Plants (Dayton and Louisville)

**Where:** Amendment No. 1, §3.1 and §11.5; Agreement §2.4

**Issue.** Amendment No. 1, §3.1 provides that "the parties shall execute an Order Form covering the Acquired Plants, the related usage metrics and any additional Fees in accordance with Sections 2.3 and 2.4 of the Agreement." §11.5 (Further Assurances) references "the Order Form described in Section 3.1" as a document to be executed.

No such Order Form appears in the folder. The Acquired Plants are identified in Amendment Schedule 1, and target go-live dates are set (September 14, 2026 for Dayton; November 2, 2026 for Louisville, per Amendment §4.3), but there is no document fixing:

- The usage metrics (number of additional Plants, RFID tag blocks, route vehicles, named users) for the Acquired Plants.
- The additional Subscription Fees.
- Any additional Implementation Fees for the Acquired Plants (Amendment §4.1 describes substantial implementation scope: configuration, RFID enablement, route-dispatch configuration, data migration from the Legacy System, and training).
- The Subscription Term for the Acquired Plants (whether it runs concurrently with the Initial Term or has its own term).

**Why it matters.** Without an Order Form, the fee basis for the Acquired Plants is uncertain. Agreement §2.3 provides that excess usage is billed "at the unit rates stated in the original Order Form, prorated for the remainder of the then-current year." But the Acquired Plants add two entire facilities with their own tag populations, route vehicles, and personnel – this is not "excess usage" in the ordinary sense; it is a new deployment that should be documented in its own Order Form. The absence creates billing disputes, makes it harder to track usage against licensed quantities, and leaves the Implementation Fee for the Acquired Plants unaddressed (Amendment §4.1 describes the scope but does not state a fee).

**Recommended fix.** Request that Voupourt draft and deliver an Order Form No. 002 for the Acquired Plants before the Dayton go-live date (September 14, 2026). The Order Form should specify: (a) the additional Plants and their usage metrics; (b) the Subscription Fees (using the unit rates in Order Form No. 001 §3.2, per Agreement §2.3); (c) any additional Implementation Fees for the scope in Amendment §4.1; (d) the term (should align with the remaining Initial Term or have its own term); and (e) the milestone schedule for Implementation Fee payments. Do not allow go-live at either Acquired Plant before the Order Form is executed.

---

## 5. Renewal Term Changed from 12 Months to 36 Months (Deviation from Term Sheet)

**Where:** Term Sheet §5.2; Agreement §9.2

**Issue.** The Term Sheet (December 12, 2025) contemplated "successive **12-month** renewal terms" with non-renewal notice "at least **ninety (90) days** before the end of the initial term or the then-current renewal term."

The executed Agreement §9.2 provides for "successive **thirty-six (36) month** Renewal Terms" with non-renewal notice "not more than **180 days** nor less than **150 days** before the end of the then-current Initial Term or Renewal Term."

**Why it matters.** This is a material deviation from the commercial deal as initially agreed. A 36-month renewal term (vs. 12 months) means that if Tailosk misses the narrow 30-day notice window, it is locked in for **three years** rather than one. Combined with the lack of a pricing cap on renewal (see Issue 6), this significantly reduces Tailosk's negotiating leverage and exit flexibility.

The Initial Term ends **January 31, 2029** (36 months from February 1, 2026). The non-renewal notice window is therefore approximately **August 3, 2028 through September 1, 2028** (150 to 180 days before January 31, 2029). If Tailosk misses this 30-day window, it is committed through January 31, 2032.

**Recommended fix.**

- Calendar the notice window immediately (August 3 – September 1, 2028) with multiple internal reminders. Assign ownership to the Chief Legal Officer or VP, IT.
- If the relationship is going well and Tailosk intends to renew, consider negotiating an amendment now that (a) shortens the renewal term to 12 months, (b) widens the notice window, or (c) at minimum adds a price cap on renewal (see Issue 6). The pending disputes (Rejection Notice, missing Guarantor Confirmation, missing Order Form for Acquired Plants) provide leverage for a discussion.

---

## 6. No CPI Cap on Renewal Pricing (Deviation from Term Sheet)

**Where:** Term Sheet §5.3; Agreement §9.2; Order Form No. 001 §3.6

**Issue.** Term Sheet §5.3 states: "Subscription fees for any renewal term will be subject to a cap on increases... not more than the change in the U.S. Consumer Price Index over the preceding twelve months."

The Agreement contains **no such cap**. §9.2 provides that renewal is "on the same terms" – which could be read to mean the same fees, but this is ambiguous and does not expressly cap increases. Order Form No. 001 §3.6 fixes pricing only "for the Subscription Term described in Section 2.1" (i.e., the initial 36 months). It says nothing about renewal pricing.

**Why it matters.** On renewal (whether at the end of the Initial Term in January 2029 or at the end of a Renewal Term), Voupourt could argue that "same terms" permits a fee increase, or that the Order Form must be amended to reflect new pricing. Without a cap, Tailosk has no contractual protection against a significant price increase at renewal.

**Recommended fix.** Negotiate an amendment or side letter that expressly caps renewal fee increases at CPI (or a fixed percentage, e.g., 3%) for the duration of the arrangement. If Voupourt resists, at minimum require that any renewal Order Form be negotiated in good faith and that fees not increase by more than a stated percentage without Tailosk's consent.

---

## 7. Auto-Renewal Notice Window Is Only 30 Days

**Where:** Agreement §9.2

**Issue.** As noted in Issue 5, the non-renewal notice must be given "not more than 180 days nor less than 150 days before the end of the then-current Initial Term or Renewal Term." This creates a **30-day window** (e.g., days 150 through 180 before term end). Notice given at day 149 or day 181 is ineffective.

**Why it matters.** A 30-day window is narrow and easy to miss, particularly for a 36-month term where the relevant date is far in the future. The consequence of missing it is another 36-month commitment. The Term Sheet contemplated a simpler "at least 90 days" requirement, which would have given a much wider window.

**Recommended fix.** Calendar the window now (see Issue 5). If negotiating an amendment, request that the notice requirement be changed to "at least 120 days before the end of the then-current term" (no outer limit), which is more standard and less prone to error.

---

## 8. Security Incident Notification Period (48 Hours) May Not Satisfy Healthcare Customer Requirements

**Where:** Agreement §7.6; Side Letter §1.1 (definition of "Data Protection Laws"); Side Letter §4.1

**Issue.** Agreement §7.6 requires Licensor to notify Licensee of a Security Incident "without undue delay, and in any event within **forty-eight (48) hours**." Many hospital and healthcare system BAAs and vendor management policies require the vendor to notify the healthcare customer within **24 hours** (or even shorter) of discovering a breach. If Voupourt uses the full 48 hours to notify Tailosk, and Tailosk's Healthcare Customer requires notification within 24 hours of the customer's vendor (Tailosk) becoming aware, Tailosk could be in breach of its Healthcare Customer contract before it even receives Voupourt's notification.

The Side Letter does not address this gap. §4.1 contemplates that Tailosk will request BAAs, but the 48-hour notification in the Agreement is the outer limit Voupourt has committed to.

**Why it matters.** A delay in notification could (a) breach Tailosk's obligations to its Healthcare Customers, (b) aggravate regulatory exposure (HHS OCR considers timeliness of notification in penalty determinations), and (c) trigger the Side Letter §3.1 indemnity (Tailosk indemnifying Voupourt for claims "arising out of or relating to" the Customer Data, including regulatory claims).

**Recommended fix.** Negotiate an amendment to §7.6 reducing the notification deadline to **24 hours** for Security Incidents involving Patient-Linen Data or data of Healthcare Customers, with 48 hours remaining the outer limit for other Customer Data. Alternatively, add a provision that Voupourt shall notify Tailosk immediately upon becoming aware of any incident that Tailosk reasonably believes requires notification to a Healthcare Customer or regulator, and in no event later than 24 hours.

---

## 9. Standard Form BAA Deadline Has Passed

**Where:** Side Letter §4.2; Amendment No. 1 §5.1

**Issue.** Side Letter §4.2 requires the parties to "agree a standard form of business associate agreement within **sixty (60) days** after the date of this Side Letter." The Side Letter is dated January 15, 2026, so the deadline was **March 16, 2026**. No standard form BAA appears in the folder.

Additionally, Amendment No. 1, §5.1 requires Licensor to enter into BAAs for Healthcare Customers of the Acquired Plants "within thirty (30) days after Licensee's written request." If Tailosk has made such a request, the 30-day clock is running.

**Why it matters.** Without a standard form BAA, every Healthcare Customer that requires one will need a bespoke negotiation, slowing onboarding of the Acquired Plants' healthcare accounts and creating inconsistency in the data-protection terms Voupourt accepts. It also increases the risk that Voupourt will resist or delay executing BAAs, leaving Tailosk in potential breach of its Healthcare Customer contracts.

**Recommended fix.** Send a written request to Voupourt under Side Letter §4.1 and §4.2 to (a) confirm whether a standard form BAA has been agreed (and if so, produce it), or (b) propose a form within 15 Business Days. Simultaneously, make a formal written request under Amendment §5.1 for BAAs covering the Healthcare Customers of the Dayton and Louisville Plants, to start the 30-day clock.

---

## 10. Implementation Project Plan – Licensee Project Lead Signature Block Is Blank

**Where:** Implementation Project Plan, §14 (Approval), page 5

**Issue.** The Plan's approval block shows:

| Voupourt Software, LLC | Tailosk Linen & Uniform Services, Inc. |
|---|---|
| Name: Elena V. Marchetti | Name: ______________________ |
| Title: Implementation Manager | Title: Director, Plant Systems (Project Lead) |

The Licensee name is **blank**. The Plan header states "Version 1.0 (Approved)" and "Approved by: Project leads of Voupourt Software, LLC and Tailosk Linen & Uniform Services, Inc." However, without a signed name, there is no clear evidence that the Licensee project lead actually approved the Plan.

**Why it matters.** The Plan is referenced throughout the Agreement and Order Form as "the implementation project plan agreed by the parties" (Agreement §1.1, definition of "Implementation Services"; §4.1; Order Form §7.1). If a dispute arises over whether a particular milestone date, scope item, or responsibility was agreed, the unsigned Licensee block weakens Tailosk's position that the Plan was mutually approved. It also creates a minor but real risk that Voupourt could argue the Plan was not "agreed" for purposes of §4.1.

**Recommended fix.** Obtain a retroactive signature from the Director, Plant Systems (or his successor if he has left) on the Plan, or have both project leads initial a one-page confirmation that the Plan as set out in Version 1.0 dated February 6, 2026 was approved by both parties. File it with the contract records.

---

## 11. Claims-Made Insurance – No Contractual Obligation to Maintain Retroactive Date or Purchase Extended Reporting Period

**Where:** Agreement §13.1–13.2; Insurance Cover Letter §5.1–5.3, §1.2

**Issue.** The Technology E&O and Cyber Liability policies are written on a **claims-made and reported** basis (Cover Letter §3.2, §3.3, §5.1). Coverage requires that the claim be made and reported during the policy period (or an extended reporting period) and that the wrongful act occur on or after the retroactive date (March 1, 2019).

Cover Letter §5.3 states that Licensor "intends to renew the claims-made Policies annually and to keep the retroactive date at March 1, 2019 or earlier on each renewal or replacement," and that if it does not renew, it "will buy an extended reporting period." However, Cover Letter §1.2 expressly states: "It does not amend the Agreement or any Order Form, and it does not change any party's rights or obligations under them."

The Agreement itself (§13.1) only requires that Licensor "maintain" the specified insurance with the stated limits. It does not require:
- That the retroactive date be maintained or moved earlier;
- That an extended reporting period be purchased if the policy is not renewed;
- That the policy be claims-made vs. occurrence (though the limits are specified).

**Why it matters.** If Voupourt lets the claims-made policy lapse at renewal (February 1, 2027) and does not purchase an extended reporting period, any claim first made after the lapse – even for a wrongful act that occurred during the Subscription Term – would not be covered. The two-year post-term coverage requirement in §13.1 could be technically satisfied by purchasing a new policy, but if the new policy has a later retroactive date, prior acts are not covered. Tailosk would then be relying on Voupourt's (or the Guarantor's) balance sheet rather than insurance.

**Recommended fix.** Add a sentence to the insurance provisions (by amendment or side letter) requiring that: (a) for any claims-made policy, the retroactive date shall not be later than March 1, 2019; and (b) if Licensor does not renew a claims-made policy, it shall purchase an extended reporting period lasting at least until the end of the two-year post-term period required by §13.1, at its own cost. Request that Voupourt's broker confirm in writing that the next renewal (due February 1, 2027) will maintain the retroactive date.

---

## 12. Liability Cap Is Low Relative to Tailosk's Exposure

**Where:** Agreement §12.2

**Issue.** Each party's aggregate liability is capped at "the fees paid or payable in the 12 months preceding the claim." For the initial deployment, this is approximately **$412,800** (the Annual Subscription Fee). If the Acquired Plants Order Form adds, say, $200,000+ in annual fees, the cap would rise proportionally, but it remains tied to only 12 months of fees.

The exclusions from the cap (§12.3) are: indemnification obligations, breach of confidentiality, gross negligence/fraud/willful misconduct, and Licensee's payment obligations. Notably, a **breach of the security obligations** (§7.4, Exhibit B) that does not rise to gross negligence is **capped**. A data breach caused by ordinary negligence would therefore limit Voupourt's exposure to ~$412,800, while Tailosk's exposure under the Side Letter indemnity is uncapped (see Issue 3).

**Why it matters.** The asymmetry is stark: Tailosk's maximum recovery for most breaches (including a negligent data breach) is ~$412,800, while its maximum exposure under the Side Letter indemnity is unlimited. For a company processing healthcare data across five plants, this risk allocation is unfavorable.

**Recommended fix.** In connection with the Side Letter indemnity fix (Issue 3), also negotiate to either: (a) raise the cap to 24 or 36 months of fees; (b) add a "super-cap" of 2x the general cap for breaches of Section 7 (Customer Data and Security); or (c) exclude breaches of §7.4 and Exhibit B from the cap entirely (treating them like confidentiality breaches under §12.3(b)).

---

## 13. TEO and Cyber Policies Carry a $100,000 Retention Per Claim

**Where:** Insurance Cover Letter §3.2, §3.3

**Issue.** Both the Technology E&O and Cyber Liability policies have a **$100,000 retention** (deductible) per claim. For any claim below $100,000, the insurance does not respond at all. The Agreement does not address retentions.

**Why it matters.** While §13.3 provides that insurance "does not limit Licensor's liability," the retention means that for smaller claims (e.g., a minor data incident affecting a limited number of records, or a modest E&O claim), Voupourt's insurer will not pay. Voupourt remains contractually liable, but in practice, if Voupourt is a small LLC with limited assets, collecting a sub-$100,000 judgment may be difficult. The Parent Guaranty helps, but the Guarantor (Voupourt Holdings) may also be reluctant to pay small amounts.

**Recommended fix.** This is a lower-priority item. Note it for risk management awareness. If negotiating an amendment to the insurance provisions, request that the retention not exceed $50,000, or that the Agreement expressly state that the retention is for Licensor's account and does not reduce the amount Licensor must pay to Licensee.

---

## 14. Order of Precedence Places the Quality Agreement Last

**Where:** Agreement §1.3

**Issue.** The order of precedence is: "Amendments, then Side Letters, then the Agreement, then Order Forms, then the Quality Agreement." The Quality Agreement has the **lowest** priority.

**Why it matters.** In the unlikely event of a conflict between the Quality Agreement and a higher-priority document, the Quality Agreement yields. For example, if an Order Form milestone payment term were read to require payment before acceptance (contrary to the Quality Agreement's rejection regime), the Order Form would prevail. This is not a live issue today, but it is structurally unfavorable to Tailosk, which relies on the Quality Agreement for its acceptance and rejection rights.

**Recommended fix.** No immediate action required. Flag for awareness in any future negotiation. If the Quality Agreement is ever amended, ensure that the amendment is executed as a formal Amendment (which would give it top precedence under §1.3).

---

## Additional Observations (Not Numbered as Issues)

- **Amendment No. 1 §4.2 – Project Plan Supplement.** Licensor was required to deliver a supplement to the implementation project plan for the Acquired Plants within 15 Business Days after June 1, 2026 (i.e., by approximately June 22, 2026). No supplement appears in the folder. Confirm whether it has been delivered; if not, send a reminder.

- **Amendment No. 1 §3.3 – Brightwater Transition Personnel.** Tailosk is responsible for ensuring that Brightwater transition service providers are "bound by confidentiality obligations at least as protective as Section 8." Confirm that executed confidentiality agreements are in place for all Brightwater personnel with Software access.

- **Agreement §9.5 – Suspension.** Licensor may suspend access if Tailosk fails to pay undisputed fees more than 30 days after written notice. Given the annual-in-advance invoicing (§6.1), a dispute over a single invoice could, if not properly managed under §6.3, create suspension risk. Ensure that any disputed amount is formally notified in writing before the due date, per §6.3.

- **Term Sheet §15 – Exclusivity.** The exclusivity period (no other vendor for the initial plants) ran until January 31, 2026 and has lapsed. No action needed.

---

## Priority Action List

| # | Action | Deadline / Urgency |
|---|---|---|
| 1 | Send formal notice of material non-conformity under Agreement §11.2 for defects in the Production Release (if not already done) | Immediate – starts 60-day clock |
| 2 | Request Voupourt Holdings to execute the Guarantor Confirmation under Amendment §9.1 | Immediate |
| 3 | Request Order Form No. 002 for Acquired Plants before Dayton go-live | Before September 14, 2026 |
| 4 | Calendar the non-renewal notice window (Aug 3 – Sep 1, 2028) | Now |
| 5 | Send written request for standard form BAA (Side Letter §4.2) and BAAs for Acquired Plant Healthcare Customers (Amendment §5.1) | Immediate |
| 6 | Obtain retroactive signature on Implementation Project Plan | Within 2 weeks |
| 7 | Negotiate amendment: Side Letter indemnity carve-out, renewal term/price cap, security notification period, insurance retroactive date requirement | Next business cycle / Q3 2026 |
| 8 | Confirm Brightwater transition personnel have signed confidentiality agreements | Before any further access |
| 9 | Confirm project plan supplement for Acquired Plants has been delivered (Amendment §4.2) | Immediate |