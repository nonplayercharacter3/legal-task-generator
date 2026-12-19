# MEMORANDUM

**To:** Partner of Record
**From:** Associate
**Date:** [Current Date]
**Re:** Febeix Medical Imaging, Inc. – Review of Lousisk Analytics Software License Transaction: Issues and Recommended Fixes

---

## ISSUE 1: Febeix's Rejection Notice Is Likely Time-Barred; Deployment May Be Deemed Accepted

**Where:** Statement of Work § 5.3; Febeix Letter (Sept. 9, 2026) § 2.1; SOW § 5.2

**The problem.** SOW § 5.3 provides a Rejection Period of ten (10) Business Days after delivery of the Go-Live Notice, after which the Cloud Reconstruction Service Deployment is "deemed accepted." The Go-Live Notice was delivered by email on Friday, August 14, 2026. Ten Business Days from that date ends Friday, August 28, 2026. Febeix's rejection letter is dated Wednesday, September 9, 2026—eight Business Days after the deadline.

If the Rejection Period has lapsed, the deployment is deemed accepted under SOW § 5.3. The consequences are severe:

- The $640,000 Acceptance Milestone Fee becomes earned and payable (SOW § 6.1).
- Febeix loses its right to a second rejection and termination under SOW § 5.5.
- Hypercare (30 days) commences (SOW § 4.5).
- Febeix's leverage in the current dispute is materially diminished.

**Why it matters.** This is the single most urgent issue. Febeix's letter asserts in § 7.1 that "Acceptance of the Cloud Reconstruction Service Deployment has not occurred," but that assertion is difficult to sustain if the contractual deemed-acceptance mechanism has already operated.

**Potential arguments for Febeix.**

1. **Defective Go-Live Notice.** SOW § 5.2(c) requires the Go-Live Notice to "identify any known defects and the workarounds and planned correction dates for them." The radiologists' findings of clinically significant artifacts were posted to the shared project workspace on August 11, 2026 (Febeix Letter § 3.3(c)), three days before the Go-Live Notice. The failed fallback test of July 22, 2026 (Febeix Letter § 3.4(b)) was also known. Lousisk's omission of these known defects from the Go-Live Notice renders it non-compliant with § 5.2(c). One could argue that a non-compliant Go-Live Notice does not validly start the Rejection Period, or that Lousisk is estopped from relying on deemed acceptance where its own notice was defective.

2. **Materially misleading Validation Summary Report.** SOW § 5.2(b) requires the Go-Live Notice to attach "a validation summary report showing the results of the Validation Period against each Acceptance Criterion." The report excluded 312 requests as "network-attributable outliers" without identifying any network fault (Febeix Letter § 3.1(a)), counted fallback completions as successes (Febeix Letter § 3.2(a)), and reported "no clinically significant artifacts" when the radiologists had already identified four (Febeix Letter § 3.3(c)). A report that is materially inaccurate may not satisfy the contractual requirement, meaning the Go-Live Notice was ineffective.

**Recommended fix.**

- Immediately send a supplemental letter to Lousisk asserting that the Go-Live Notice was defective under SOW § 5.2(b)–(c) and that the Rejection Period did not validly commence. Cite the specific omissions and misstatements.
- In the alternative, request that Lousisk waive the deemed acceptance by agreement, given that Lousisk's own Go-Live Notice was non-compliant.
- Do not pay the Acceptance Milestone Fee. If Lousisk invoices it, dispute under Agreement § 6.4 and rely on § 5.5 (no suspension for good-faith disputes).
- Preserve all evidence of when Febeix became aware of the Go-Live Notice and when it began its review, to support any argument that the Rejection Period should be tolled or that Febeix acted promptly.
- If Lousisk refuses to waive, consider whether a court would equitably toll the deadline given Lousisk's defective notice, but treat this as a fallback position, not the primary strategy.

---

## ISSUE 2: Exclusivity Covenant in License Agreement Is Dramatically Broader Than the Term Sheet

**Where:** License Agreement § 3.5; Term Sheet §§ 6.1–6.5

**The problem.** The term sheet negotiated a narrow exclusivity:

| Element | Term Sheet (§ 6) | License Agreement (§ 3.5) |
|---|---|---|
| **Modality** | CT only (§ 6.1, 6.3(a)) | "Any imaging modality" |
| **Geography** | United States and Canada (§ 6.1, 6.3(b)) | "Anywhere in the world" |
| **Duration** | Initial Subscription Term only (§ 6.1, 6.3(f)) | "During the Term and for twenty-four (24) months thereafter" |
| **Software scope** | "Deep-learning CT reconstruction software" (§ 6.1) | "Any third-party or in-house image reconstruction, denoising or AI-assisted diagnostic software" |
| **In-house R&D** | Explicitly excluded (§ 6.3(e)) | Prohibited ("develop or commission the development") |
| **Denoising / iterative / post-processing** | Excluded (§ 6.3(c)) | Included ("denoising") |
| **AI-assisted diagnostic** | Excluded (§ 6.3(d)) | Included ("AI-assisted diagnostic software") |
| **Release on Lousisk breach** | Yes (§ 6.5) | None |
| **Release on loss of regulatory clearance** | Yes (§ 6.5) | None |

The agreement's exclusivity is not a refinement of the term sheet; it is a different and far more restrictive covenant. It would prevent Febeix from:

- Using any third-party or in-house denoising software in its MRI products (the term sheet excluded all non-CT modalities).
- Developing its own in-house reconstruction technology (the term sheet explicitly preserved this right).
- Licensing AI-assisted diagnostic software (the term sheet excluded this category).
- Deploying any covered software outside the US and Canada (the term sheet was limited to US/Canada).
- Continuing any of the above for 24 months *after* the Term ends (the term sheet excluded any period after the Initial Subscription Term).

**Why it matters.** Febeix is a CT *and* MRI scanner manufacturer with an active R&D program. Section 3.5 as drafted would enshrine a multi-year, worldwide, all-modality exclusivity that strips Febeix of its ability to develop or procure alternative reconstruction, denoising, or AI-diagnostic technology. This is an existential constraint on Febeix's product roadmap and competitive positioning. If Lousisk's software underperforms (as the current rejection suggests) or is lost to regulatory action, Febeix would have no release and no ability to turn to an alternative vendor or its own engineering team.

**Recommended fix.**

- Amend § 3.5 to conform to the term sheet. Specifically:
  - Limit to "deep-learning CT reconstruction software" (not "any image reconstruction, denoising or AI-assisted diagnostic software").
  - Limit geography to the United States and Canada.
  - Limit duration to the Initial Subscription Term (delete "and for twenty-four (24) months thereafter").
  - Add back the exclusions in Term Sheet § 6.3(a)–(f).
  - Add the release provisions from Term Sheet § 6.5 (material breach uncured; loss of regulatory clearance attributable to the Software).
- If Lousisk resists, the minimum concession should be: (i) the in-house R&D exclusion, (ii) the non-CT modality exclusion, (iii) the release on Lousisk's material breach, and (iv) deletion of the 24-month tail.
- Note that § 3.5 is listed in the survival clause (Agreement § 12.10), meaning it survives termination. The overreach therefore has perpetual effect unless corrected now.

---

## ISSUE 3: No Availability SLA, Service Credits, or Chronic-Failure Termination Right for the Cloud Reconstruction Service

**Where:** Service Level Schedule §§ 2.1, 2.3; Agreement §§ 1.4, 1.9, 1.17, 5.1, 5.2; Term Sheet § 9.1

**The problem.** The SLS Availability Commitment (§ 2.1) applies only to the "Hosted Services" (defined in Agreement § 1.9 as the image archive portal and model-update delivery channel). The "Downtime" definition (§ 2.3) is likewise limited to the Hosted Services. The Cloud Reconstruction Service (Agreement § 1.4)—the real-time clinical inference service through which patient scans are reconstructed—has:

- No monthly availability percentage commitment.
- No service credits for unavailability.
- No chronic service-level-failure termination right (SLS § 5.1 triggers only on Hosted Services availability failures).

The Cloud Reconstruction Service is protected only by the Incident response/resolution targets in SLS § 6 (which apply to "the Services" broadly, per SLS § 6.1) and by the general warranty in Agreement § 9.3. If the Cloud Reconstruction Service is down for 50% of a month, Febeix's only remedies are to file Incidents and hope Lousisk meets the 4-hour Severity 1 resolution target. There is no availability percentage to breach, no credit to claim, and no termination right for chronic unavailability.

The term sheet (§ 9.1) contemplated a Service Level Schedule covering "availability commitments" without limiting them to the Hosted Services. The final SLS silently narrowed the scope.

**Why it matters.** The Cloud Reconstruction Service is the primary clinical service. If it is unreliable, Febeix's scanner products fall back to on-device reconstruction (which is acceptable but defeats the purpose of the cloud investment). Without an availability SLA, Febeix has no objective benchmark to measure performance, no automatic financial remedy for downtime, and no exit right if the service is chronically unreliable. This is particularly acute given that the current rejection letter documents latency failures, success-rate failures, and a fallback failure (Febeix Letter §§ 3.1, 3.2, 3.4).

**Recommended fix.**

- Amend the SLS to extend the Availability Commitment, Downtime definition, service credit schedule, and chronic-failure termination right to the Cloud Reconstruction Service.
- At minimum, add a separate availability commitment for the Cloud Reconstruction Service (e.g., 99.5% monthly, given the real-time nature of the service and the fallback protection).
- Add service credits for Cloud Reconstruction Service downtime, calibrated to the Monthly Fee.
- Add a chronic-failure termination trigger specific to the Cloud Reconstruction Service.
- If Lousisk resists extending the full SLS framework, negotiate a separate "Cloud Reconstruction Service Availability Schedule" as an annex to the SLS.

---

## ISSUE 4: Febeix's Indemnity to Lousisk Covers Clinical Use Claims "Regardless of Whether Caused by the Software"

**Where:** License Agreement §§ 1.3, 10.2; Term Sheet § 14.2

**The problem.** Term Sheet § 14.2 stated: "The scope of any indemnity from Febeix relating to the clinical use of Febeix scanner products incorporating the Software is to be negotiated in the Definitive Agreements." It was left open.

The final Agreement § 10.2 provides:

> "Febeix shall defend Lousisk, its Affiliates and their respective officers, directors and employees against any Clinical Use Claim, and shall indemnify and hold them harmless from and against all Losses arising out of or relating to any Clinical Use Claim, **regardless of whether caused by the Software**, including Losses arising from malpractice, product liability, recall or regulatory enforcement allegations."

And "Clinical Use Claim" (§ 1.3) is defined as any claim "arising out of or relating to any diagnosis, treatment or clinical decision made using images generated, reconstructed or processed with the Software, **regardless of whether caused by the Software**."

The double "regardless of whether caused by the Software" language means Febeix indemnifies Lousisk even when the Software itself is the cause of the patient harm. If a reconstruction artifact (such as the meniscal artifacts identified in the current dispute, Febeix Letter § 3.3(a)) leads to a misdiagnosis and a patient lawsuit, Febeix must defend and indemnify Lousisk.

**Why it matters.** This allocates 100% of the clinical-use risk to Febeix, including risk caused by Lousisk's own software defects. For a medical imaging company, product liability and clinical malpractice claims are among the most severe exposures. Febeix's products liability insurance (Agreement § 14.2(b): $10,000,000) is the primary backstop, but the indemnity is uncapped (it falls within the § 11.4(a) exclusion from the liability cap) and survives termination (§ 12.10).

The current dispute makes this concrete: if any of the four MRI knee studies with clinically significant artifacts (Febeix Letter § 3.3(a)) had been used for diagnosis before Febeix's interim instruction (Letter § 5.1) took effect, a patient could sue, and Febeix would owe Lousisk a full defense and indemnity.

**Recommended fix.**

- Amend § 10.2 to exclude from Febeix's indemnity any Clinical Use Claim to the extent caused by (a) a defect, error or non-conformity in the Software or the Services, (b) Lousisk's breach of the Agreement, the Quality Agreement or the DPA, or (c) Lousisk's gross negligence or willful misconduct.
- At minimum, add a carve-out: "Febeix's obligations under this Section 10.2 do not apply to the extent the Clinical Use Claim is caused by the Software's failure to perform in accordance with the Documentation or by Lousisk's breach of its obligations under this Agreement."
- Consider whether the indemnity should be several rather than joint (i.e., Febeix indemnifies only for claims asserted against Lousisk that arise from Febeix's own acts or omissions, not for the Software's performance).
- Confirm that Febeix's products liability policy expressly covers the indemnity obligation and that the $10M limit is adequate given the installed base.

---

## ISSUE 5: Order of Precedence Gives the General Agreement Priority Over the Negotiated Order Form and SOW

**Where:** License Agreement § 15.4

**The problem.** Agreement § 15.4 sets the following order of precedence:

> (1) Data Processing Addendum (for PHI processing)
> (2) This Agreement [License Agreement]
> (3) Service Level Schedule
> (4) Order Form
> (5) Statement of Work

The Order Form and Statement of Work—which contain the specific, negotiated commercial terms (unlimited units, specific acceptance criteria, milestone fees, platform lists, pilot site details)—are at the *bottom* of the hierarchy. Any inconsistency is resolved in favor of the more general License Agreement.

**Why it matters.** In practice, this means that if the Agreement's general provisions conflict with a specific term in the Order Form or SOW, the Agreement wins. Examples:

- The Order Form provides for "an unlimited number of Febeix Product units" (§ 7.1). If any provision in the Agreement could be read to limit units, the Agreement controls.
- The SOW sets specific acceptance criteria (Appendix A). If the Agreement's warranty standard (§ 9.2: "perform materially in accordance with the Documentation") is read differently, the Agreement controls.
- The SOW's detailed change-control and notice provisions (§ 5.2, § 10) could be overridden by the Agreement's general update provisions (§ 4.2).

This is the reverse of the conventional approach, where more specific documents prevail over more general ones.

**Recommended fix.**

- Amend § 15.4 to reverse the order for the Order Form and SOW: DPA (for PHI) > Order Form > SOW > Service Level Schedule > License Agreement. Alternatively, provide that "in the event of conflict between this Agreement and an Order Form or Statement of Work, the Order Form or Statement of Work shall prevail with respect to the Software, Services and Fees governed by it."
- At minimum, add a proviso: "provided that nothing in this Section 15.4 limits the specific rights and obligations set out in an Order Form or Statement of Work for the matters expressly addressed in that Order Form or Statement of Work."

---

## ISSUE 6: "Security Breach" Definition in the DPA Is Unnarrowly Narrow, Undermining the Uncapped-Liability Carve-Out

**Where:** DPA § 1.8; Agreement § 11.4(c); Term Sheet § 15.3

**The problem.** Agreement § 11.4(c) excludes "Losses arising from a Security Breach" from the liability cap and the indirect-damages exclusion. However, "Security Breach" is defined in DPA § 1.8 as:

> "a Security Incident that **Lousisk has confirmed in writing** resulted from Lousisk's failure to implement the safeguards in Annex 2."

This definition has two limiting conditions that make the uncapped-liability carve-out nearly illusory:

1. **Lousisk must confirm in writing.** If Lousisk refuses to confirm (or is slow to confirm), no "Security Breach" exists as a matter of contract, and the cap applies. Febeix cannot unilaterally declare a Security Breach.
2. **Must result from failure to implement Annex 2 safeguards.** A breach caused by a zero-day exploit, a Subprocessor's independent failure (even though Lousisk is responsible for Subprocessors under DPA § 6.4), or a failure outside the Annex 2 list (e.g., a social-engineering attack on personnel) would not be a "Security Breach" under this definition.

The term sheet (§ 15.3) contemplated that "data security breaches" would be excluded from the cap. The final DPA definition is far narrower than that.

**Why it matters.** In a data breach involving patient PHI, Febeix faces regulatory exposure (HHS OCR), notification costs, class-action litigation, and reputational harm. If the liability cap applies (because Lousisk won't confirm in writing or the cause is technically outside Annex 2), Febeix's recovery is limited to 12 months of fees (~$1.85M–$2.49M), which is inadequate for a significant breach.

**Recommended fix.**

- Amend DPA § 1.8 to: "a Security Incident that results in unauthorized access to, or acquisition, use, disclosure, alteration, loss or destruction of, PHI or other Customer Data, whether or not Lousisk has confirmed the cause." Delete the "confirmed in writing" and "failure to implement the safeguards in Annex 2" conditions.
- Alternatively, provide that a Security Incident is presumed to be a Security Breach unless Lousisk demonstrates within 30 days that it did not result from a failure in its systems, personnel or Subprocessors.
- Add that the uncapped-liability carve-out in Agreement § 11.4(c) applies to all Security Incidents involving PHI, not only those meeting the narrow "Security Breach" definition.

---

## ISSUE 7: No Release from Exclusivity on Lousisk's Material Breach or Loss of Regulatory Clearance

**Where:** License Agreement § 3.5 (silent); Term Sheet § 6.5

**The problem.** Term Sheet § 6.5 provided:

> "Febeix will be released from the exclusivity covenant if Lousisk materially breaches the License Agreement and fails to cure within the applicable cure period, or if the Software loses regulatory clearance in the United States or Canada on grounds attributable to the Software."

License Agreement § 3.5 contains no such release. The exclusivity runs for the full stated period regardless of Lousisk's performance.

**Why it matters.** This is directly relevant to the current dispute. Lousisk has:

- Changed the production model version without Febeix's written confirmation (breach of Quality Agreement § 5.3; Febeix Letter § 3.3(d)).
- Delivered a Go-Live Notice with a materially inaccurate Validation Summary Report (potential breach of SOW § 5.2).
- Failed to meet multiple Acceptance Criteria.

If any of these constitute a material breach of the Agreement that Lousisk fails to cure within 30 days (Agreement § 12.3), Febeix would expect to be released from the exclusivity so it can procure alternative CT reconstruction software. As drafted, § 3.5 provides no such release. Febeix would remain locked into exclusivity even while Lousisk is in material breach.

**Recommended fix.**

- Add to § 3.5: "Febeix shall be released from this Section 3.5 upon (a) Lousisk's material breach of this Agreement that is not cured within the applicable cure period under Section 12.3, or (b) the withdrawal, suspension or refusal of regulatory clearance for the Software in the United States or Canada on grounds attributable to the Software."
- This restores the protection negotiated in the term sheet.

---

## ISSUE 8: Installed-Base Support Right Is Subject to Ongoing Fees Not Contemplated in the Term Sheet

**Where:** License Agreement § 12.8(b); Term Sheet § 4.4

**The problem.** Term Sheet § 4.4 provided that Febeix's right to support and service products shipped before termination "will survive expiry or termination." It did not mention any ongoing fee.

License Agreement § 12.8(b) provides:

> "Febeix's right to continue to use and reproduce the Software solely to provide service, support and warranty repair for those Febeix Products for the remainder of their supported life, **subject to payment of the applicable support Fees at Lousisk's rates in effect at termination**."

Febeix CT and MRI scanners have supported lives of 10–15 years or more. This provision creates an open-ended, annually recurring cost for the entire installed base, at rates set by Lousisk, for the life of every scanner ever shipped with the Software embedded.

**Why it matters.** If the relationship ends (for whatever reason), Febeix cannot simply stop paying. It must continue to pay Lousisk's support fees for every scanner in the field for the remainder of its supported life. For a large installed base, this could be a significant perpetual cost. Lousisk also has leverage to set those rates at termination.

**Recommended fix.**

- Amend § 12.8(b) to either (a) delete the fee requirement (making the installed-base right free, as the term sheet contemplated), or (b) cap the support fee at a stated percentage of the then-current Annual Subscription Fee (e.g., 25% per year, declining over time), or (c) provide that the fee applies only for a stated period (e.g., 5 years post-termination) after which the right becomes royalty-free.
- Add that the fee shall not exceed the rate in effect at the time of termination (to prevent Lousisk from increasing rates specifically to penalize Febeix).

---

## ISSUE 9: Parent Guaranty Is Subject to the Liability Cap, Reducing Its Value

**Where:** Parent Guaranty § 2.4; Agreement § 11.3; Term Sheet § 19.1

**The problem.** Parent Guaranty § 2.4 provides:

> "The limitations and exclusions of liability in Section 11 of the License Agreement apply to the Guarantor's liability under this Guaranty to the same extent that they apply to Lousisk's liability for the corresponding Guaranteed Obligation."

This means Lousisk Group Holdings Ltd.'s guarantee is capped at the same 12-months-of-fees limit as Lousisk itself. If Lousisk becomes insolvent and owes Febeix $10M in damages (e.g., from a Security Breach, which is uncapped against Lousisk under Agreement § 11.4(c)), the Guarantor's liability is still subject to the cap for obligations that are capped, and only uncapped for those that are uncapped.

More critically, the guaranty's primary purpose—protecting Febeix against Lousisk's insolvency—is undermined. If Lousisk is insolvent, its liability is what it is (capped or not). The Guarantor steps into Lousisk's shoes but with the same cap. The Guarantor is not providing additional financial backing beyond what Lousisk itself would owe.

Term Sheet § 19.1 contemplated "a guaranty of Lousisk's payment and performance obligations" "in a form reasonably acceptable to Febeix." A guaranty that is co-extensive with the cap may not be "reasonably acceptable" because it provides no incremental protection.

**Why it matters.** The entire point of a parent guaranty is to provide Febeix with a creditworthy backstop if Lousisk (a subsidiary) cannot perform. If the guaranty is subject to the same cap, it only guarantees that Febeix will receive up to the cap from someone. It does not guarantee that Febeix will be made whole.

**Recommended fix.**

- Amend Parent Guaranty § 2.4 to provide that the Guarantor's liability is not subject to the cap in Agreement § 11.3, but is instead limited to the full amount of the Guaranteed Obligations as determined under the Guaranteed Agreements (i.e., the cap applies to Lousisk's direct liability to Febeix, but the Guarantor's obligation to Febeix is for the full amount Lousisk owes, up to a separate, higher cap or no cap at all).
- Alternatively, provide that the cap does not apply to the Guarantor's obligation to pay (a) indemnification amounts under Agreement § 10, (b) losses from a Security Breach, (c) gross negligence, willful misconduct or fraud, and (d) refunds of prepaid Fees.
- At minimum, confirm that the Guarantor's financial capacity (per the annual financial statements required by Guaranty § 10.2) is sufficient to cover the uncapped obligations.

---

## ISSUE 10: Lousisk Changed the Production Model Version Without Febeix's Written Confirmation—Breach of Quality Agreement

**Where:** Quality Agreement § 5.3; Febeix Letter § 3.3(d); Agreement § 4.2

**The problem.** Quality Agreement § 5.3 provides:

> "Lousisk shall not implement in the production environment of the Cloud Reconstruction Service any change to the reconstruction model version serving Febeix Products until Febeix has confirmed in writing that it has completed its assessment under Section 5.4."

Febeix Letter § 3.3(d) establishes that:

- The cloud-reconstructed MRI series at Saint Brendan were produced by MR Engine model version **3.1.4**.
- The on-device series (and the integration design specification approved at Milestone 3) used version **3.1.2**.
- Febeix received no notice under Agreement § 4.2 or Quality Agreement §§ 5.2–5.3 of the change.
- Febeix did not confirm the change.

This is a clear, unambiguous breach of Quality Agreement § 5.3. It also likely breaches Agreement § 4.2 (60 days' advance notice for model changes with validation data) and Quality Agreement § 5.2(a).

**Why it matters.**

- The model version change may be the root cause of the clinically significant artifacts identified by the radiologists (Febeix Letter § 3.3(a)). If so, Lousisk deployed an unvalidated model version into a clinical environment, creating patient-safety risk.
- The validation performed during the Validation Period was against the wrong model version, calling into question the entire acceptance process.
- This is a reportable event under the Quality Agreement (potential Nonconformance under § 10.1; potential Complaint under § 7.2).
- It may affect the regulatory status of the Febeix Products (the 510(k) or De Novo clearance is for a specific algorithm; an unapproved model change could constitute a "change in intended use" or a modification requiring new submission).
- It strengthens Febeix's position on the late-rejection issue (Issue 1) by demonstrating that the Go-Live Notice was based on a non-compliant deployment.

**Recommended fix.**

- Formally notify Lousisk of breach under Agreement § 12.3 (30-day cure period). The Febeix Letter § 10.1(d) reserves rights under Agreement § 4.2 and Quality Agreement § 5, but a formal breach notice with a cure deadline should be sent if one has not already been.
- Require Lousisk to immediately revert the production environment to model version 3.1.2 (or such other version as Febeix confirms in writing) pending Febeix's assessment.
- Require the verification and validation records for version 3.1.4 (already requested in Febeix Letter § 6.1(e)).
- Assess whether the model change requires a new regulatory submission or falls within an existing algorithm change protocol.
- Document the breach as a Nonconformance under Quality Agreement § 10 and require a CAPA.
- If Lousisk fails to cure within 30 days, Febeix may terminate the SOW (and potentially the Order Form) under Agreement § 12.3, with refund of prepaid Fees under § 12.7.

---

## ISSUE 11: Automatic 36-Month Renewal at List Price with a Narrow 30-Day Non-Renewal Window

**Where:** Order Form §§ 4.1–4.2; Agreement § 12.2

**The problem.** Order Form § 4.1 provides for automatic renewal for successive 36-month terms. Order Form § 4.2 sets the renewal fee at "Lousisk's then-current list price." Agreement § 12.2 requires non-renewal notice to be given "during the thirty (30) day period ending ninety (90) days before the expiry of the then-current term."

For the Initial Subscription Term ending March 1, 2028, Febeix must give notice between approximately December 1, 2027 and December 31, 2027. If it misses this 30-day window, it is locked in for 36 months at whatever Lousisk's list price is at that time—potentially significantly above the current $1,850,000/year.

**Why it matters.**

- A 36-month renewal term is long. Combined with the (overbroad) exclusivity in § 3.5, Febeix could be locked in for 36 months with no ability to use alternative technology.
- "List price" is uncontrolled. Lousisk could raise prices substantially between the initial term and the renewal.
- The 30-day notice window is narrow and easy to miss, especially given that the Initial Subscription Term doesn't end until March 2028 (nearly two years away).
- There is no price-protection mechanism, no most-favored-customer clause, and no cap on renewal increases.

**Recommended fix.**

- Amend Order Form § 4.2 to cap the renewal fee increase (e.g., "no more than five percent (5%) above the Annual Subscription Fee in effect for the final Subscription Year of the preceding term, or Lousisk's then-current list price, whichever is lower").
- Extend the non-renewal notice window from 30 days to 60 or 90 days, and move it earlier (e.g., "during the 90-day period ending 180 days before expiry").
- Add a provision that if Febeix gives notice of non-renewal, the exclusivity in § 3.5 (as amended per Issue 2) terminates at the end of the Initial Subscription Term.
- Calendar the non-renewal deadline immediately (December 2027) with multiple internal reminders.

---

## ISSUE 12: DPA Was Executed Nearly Seven Weeks After the Agreement, Creating a Gap in PHI Protection

**Where:** DPA (Effective Date: April 20, 2026); Order Form § 11.1; SOW § 12.1; Agreement (Effective Date: March 2, 2026)

**The problem.** The Agreement, Order Form, SOW, Service Level Schedule, Quality Agreement and Parent Guaranty were all executed on March 2, 2026. The DPA was not executed until April 20, 2026—a gap of 49 days.

Order Form § 11.1 and SOW § 12.1 both prohibit Lousisk from processing PHI until the DPA is executed. This means:

- From March 2 to April 20, 2026, Lousisk could not process any PHI. The Cloud Reconstruction Service could not be used with real patient data.
- The SOW project timeline (kick-off within 10 Business Days of March 2, i.e., by ~March 16) was underway, but the Validation Period (which requires real patient scans) could not begin until April 20 at the earliest.
- The Annual Subscription Fee ($1,850,000) was invoiced on March 2, 2026 (Order Form § 9.1) and is not reduced for the period during which the Cloud Reconstruction Service was unavailable due to the DPA gap (Order Form § 2.4).

**Why it matters.**

- Febeix paid for a full year of service starting March 2, but the cloud service was non-operational for PHI until April 20 and didn't go live (even contestedly) until August 14. That is approximately 5.5 months of the first year during which the primary clinical service was unavailable.
- The DPA delay may have compressed the project timeline, contributing to the quality issues now in dispute.
- If any PHI was processed between March 2 and April 20 (e.g., in the staging or development environments), it would have been processed without the DPA's protections, creating regulatory exposure.

**Recommended fix.**

- Confirm in writing that no PHI was processed between March 2 and April 20, 2026. If any was, assess HIPAA exposure and notify affected Covered Entity Customers.
- Consider whether the 5.5-month unavailability of the Cloud Reconstruction Service entitles Febeix to a fee abatement or credit. The Order Form § 2.4 provision ("The Annual Subscription Fee is not reduced or deferred because of the timing of go-live at any site") was likely drafted to address site-by-site go-live timing, not a 49-day regulatory gap caused by Lousisk's failure to execute the DPA on the signing date. Argue that the DPA gap is outside the scope of § 2.4.
- For future Order Forms, require the DPA to be executed simultaneously with the Agreement, or provide that the Subscription Term (and fee obligation) does not begin until the DPA is in effect.

---

## ISSUE 13: 24-Hour Data Retention in the Cloud Reconstruction Service May Be Inadequate for Complaint Investigation and Regulatory Compliance

**Where:** DPA Annex 1 ("Retention in the Cloud Reconstruction Service"); Quality Agreement §§ 7.5, 12.2–12.3; Febeix Letter § 6.1(a)

**The problem.** DPA Annex 1 provides:

> "Raw scan data and reconstructed images are retained only for the time needed to complete and return the reconstruction, and in any event deleted within twenty-four (24) hours, unless Febeix configures archiving to the image archive portal."

Quality Agreement § 7.5 requires Lousisk to "preserve all logs, reconstruction requests, model version records, monitoring data and other records relevant to a Complaint." Section 12.3 requires model traceability records for "each reconstruction performed by the Cloud Reconstruction Service for a Febeix Product."

If raw scan data and reconstructed images are deleted within 24 hours, Lousisk cannot preserve the actual data relevant to a complaint or adverse event—only the metadata (timestamps, model versions, etc.). This creates a tension: the DPA says delete in 24 hours; the Quality Agreement says preserve records relevant to complaints.

**Why it matters.**

- In the current dispute, Febeix has requested "the complete request-level logs for all reconstruction requests" (Letter § 6.1(a)). If the underlying data was deleted, the logs may be insufficient to reproduce or investigate specific reconstructions.
- For regulatory purposes (FDA complaint investigation, MDR reporting), the ability to trace a specific clinical image back to the exact model version, input data and processing parameters is critical. 24-hour deletion undermines this.
- If a patient is harmed by a reconstruction artifact, and the raw data and cloud-reconstructed image are deleted within 24 hours, Febeix (as the entity indemnifying Lousisk under § 10.2) may be unable to establish the cause of the artifact or defend against the claim.

**Recommended fix.**

- Amend DPA Annex 1 to extend retention of raw scan data and reconstructed images for at least 30 days (or such longer period as is needed to complete any open complaint investigation or regulatory request), with automatic extension where a Complaint, Nonconformance or Reportable Event is open.
- Clarify the interplay between the DPA's 24-hour deletion and the Quality Agreement's preservation obligations: provide that the Quality Agreement's preservation requirements override the DPA's default retention period where they conflict.
- Confirm that the "request-level logs" (which are separate from the raw data) retain sufficient detail (model version, inference engine version, input parameters, output hash) to enable traceability even after the raw data is deleted.

---

## ISSUE 14: Febeix's Letter References a Nonexistent "Section 7.5 of the Term Sheet"

**Where:** Febeix Letter § 7.2

**The problem.** Febeix Letter § 7.2 states:

> "As provided in Section 5.5 of the Agreement and Section 7.5 of the term sheet arrangements reflected in it, Lousisk may not suspend any Service because of an amount Febeix disputes in good faith."

There is no "Section 7.5 of the term sheet arrangements reflected in [the Agreement]." The term sheet's Section 7.5 addresses "Disputed amounts" and provides that "Lousisk will not suspend services for amounts under good-faith dispute." The Agreement's corresponding provision is § 5.5 (last sentence): "Lousisk shall not suspend the Services for non-payment of Fees that Febeix is disputing in good faith under Section 6.4."

The reference in the letter is garbled. It appears to conflate the term sheet § 7.5 with the Agreement § 5.5. While the substantive point is correct (Lousisk cannot suspend for good-faith disputes), the citation is erroneous.

**Why it matters.** In a formal dispute letter, citation errors undermine credibility and could be exploited by opposing counsel to question Febeix's precision. If this letter is later filed as evidence or referenced in litigation, the incorrect citation will be noticed.

**Recommended fix.**

- If a response or supplemental letter is sent, correct the citation to: "Section 5.5 of the Agreement (and Section 7.5 of the Term Sheet, as reflected in the Agreement)."
- Review the letter for any other citation errors before it is relied upon further. (The letter otherwise appears to cite the Agreement and SOW provisions accurately.)

---

## ISSUE 15: The SLS Does Not Define How the Cloud Reconstruction Service's Performance Is Measured for Support Purposes

**Where:** Service Level Schedule §§ 1.3(e), 6.1, 6.2; Agreement § 1.17

**The problem.** SLS § 6.1 provides that Support Services cover "the Software, all versions supported under Section 4.2 of the Agreement, and the Services." "Services" (Agreement § 1.17) includes the Cloud Reconstruction Service. So if the Cloud Reconstruction Service fails, it is an "Incident" subject to the response/resolution targets in SLS § 6.2.

However, the SLS does not define what constitutes a "failure" of the Cloud Reconstruction Service for Incident-classification purposes. The "Incident" definition (§ 1.3(e)) is: "any failure of the Software or any Service to operate in accordance with the Documentation, or any interruption or degradation of any Service, that Febeix reports to Lousisk support or that Lousisk detects through its monitoring."

The "Documentation" for the Cloud Reconstruction Service presumably includes latency and performance specifications. But unlike the Hosted Services (which have a clear 99.9% availability benchmark), the Cloud Reconstruction Service has no quantitative availability or performance threshold in the SLS. A "degradation" is subjective.

**Why it matters.** In the current dispute, the Cloud Reconstruction Service's CT latency was 58.6 seconds (vs. the 45-second acceptance criterion) and its success rate was 98.73% (vs. the 99.5% criterion). These are clear failures of the Acceptance Criteria. But post-acceptance (or post-deemed-acceptance), what is the benchmark? The Documentation's "image quality and performance specifications" (Agreement § 9.2) may set some thresholds, but the SLS does not incorporate them as measurable service levels with associated credits.

**Recommended fix.**

- Add to the SLS a section specifically addressing the Cloud Reconstruction Service, defining:
  - Performance thresholds (e.g., 95th percentile CT latency ≤ 45 seconds; success rate ≥ 99.5%) as ongoing service levels, not just acceptance criteria.
  - What constitutes an "Incident" for the Cloud Reconstruction Service (e.g., any period in which the performance thresholds are not met for more than X minutes).
  - Service credits for Cloud Reconstruction Service performance failures (separate from or in addition to the Hosted Services availability credits).
- Alternatively, incorporate the Acceptance Criteria from SOW Appendix A as ongoing performance benchmarks in the SLS.

---

## ISSUE 16: The Agreement's Warranty Remedy Is Limited to Correction/Re-performance, With Termination and Refund Only as a Secondary Remedy

**Where:** Agreement § 9.6; Term Sheet § 13.5

**The problem.** Agreement § 9.6 provides:

> "If Lousisk breaches the warranty in Section 9.2 or Section 9.3, Lousisk shall, at its expense and within thirty (30) days after written notice from Febeix, correct the non-conformity or re-perform the non-conforming Services. If Lousisk fails to do so within that period, Febeix may terminate the affected Order Form or Statement of Work and receive a refund of prepaid Fees..."

The primary remedy is Lousisk's self-help: 30 days to fix it. Only if Lousisk *fails* to fix it within 30 days does Febeix get termination and refund. There is no right to immediate termination, no right to a credit or abatement during the 30-day cure period, and no right to have a third party perform the correction at Lousisk's expense.

**Why it matters.** The Software warranty period is 12 months from delivery (Agreement § 9.2). The Software was delivered around March 2026, so the warranty expires around March 2027. If Febeix discovers a warranty breach in, say, January 2027, it has only ~2 months of warranty remaining. The 30-day cure period eats into that. And if Lousisk "cures" by issuing a patch that Febeix then has to validate (potentially requiring regulatory re-review), the practical cure time is much longer than 30 days.

In the current dispute, the non-conformities identified in the rejection letter (latency, success rate, artifacts, fallback, audit logging, documentation) are arguably warranty breaches (the Software and Services do not "perform materially in accordance with the Documentation"). Febeix's remedy under § 9.6 is to give notice and wait 30 days. But Febeix has instead used the SOW rejection process, which is the correct primary mechanism for the deployment. The warranty is a backstop.

**Recommended fix.**

- This is a structural feature of the agreement that is difficult to change post-signing without Lousisk's agreement. However, Febeix should:
  - Ensure that any formal warranty notice is sent in parallel with the SOW rejection/correction process, to preserve the § 9.6 remedy.
  - If Lousisk's "correction" requires a new model version or significant rework, argue that 30 days is insufficient and that the cure period should be extended (which paradoxically helps Febeix by keeping the warranty claim alive longer).
  - For future Order Forms, negotiate a warranty remedy that includes (a) service credits during the cure period, (b) the right to have a third party perform at Lousisk's cost if Lousisk fails to cure, and (c) a longer warranty period for the Cloud Reconstruction Service (e.g., 24 months from go-live at each site, rather than 12 months from initial delivery).

---

## ISSUE 17: The Press Release Was Issued Two Days After Signing Without Evident Written Approval

**Where:** License Agreement § 7.7; Term Sheet § 19.5; Press Release (dated March 4, 2026)

**The problem.** Agreement § 7.7 provides: "Neither Party shall issue any press release concerning this Agreement without the other Party's prior written approval of its content." The press release is dated March 4, 2026—two days after the March 2 signing.

There is no document in the file evidencing Lousisk's prior written approval of the press release content, or Febeix's approval of Lousisk's content. The term sheet (§ 19.5) contemplated that "the Parties expect to issue a joint announcement following signing," which suggests a collaborative process. But the contractual requirement is "prior written approval."

**Why it matters.** If the press release was issued without the other party's written approval, it is a (minor) breach of § 7.7. More practically, the press release makes public statements about the scope and nature of the collaboration that could be used against Febeix in the current dispute. For example, it describes the cloud reconstruction service as a core part of the "collaboration" and quotes Febeix's CEO expressing confidence in the technology. If the relationship sours, these public statements create a reputational problem.

The press release also states that "Febeix and Lousisk expect to deploy the Cloud Reconstruction Service first at a small group of U.S. healthcare provider pilot sites, then make it more widely available to Febeix customers, in each case subject to applicable regulatory requirements." This public expectation, now undermined by the rejection, could create customer and investor concerns.

**Recommended fix.**

- Confirm whether written approval was exchanged (email may suffice). If not, document the oversight and ensure all future public communications are approved in writing before release.
- If the relationship deteriorates, be prepared to issue a corrective or updated public statement. Coordinate with Lousisk to the extent possible (the § 7.7 requirement is mutual).
- For future communications, implement an internal approval workflow requiring CLO sign-off on any public statement referencing the Lousisk relationship.

---

## ISSUE 18: Agreement § 12.10 Survival Clause Includes § 3.5 (Exclusivity) but Not § 12.8 (Installed Base)

**Where:** Agreement § 12.10; § 3.5; § 12.8

**The problem.** The survival clause (§ 12.10) lists: "Sections 1, 3.5, 3.6, 6 (as to amounts accrued), 7, 8, 9.7, 10, 11, 12.7 through 12.10, 13.4, 14 and 15."

Section 3.5 (exclusivity) survives termination. Section 12.8 (installed base) is within the "12.7 through 12.10" range, so it also survives. This is consistent—both the exclusivity and the installed-base right continue after termination.

However, the interaction is problematic: if the exclusivity survives for "the Term and for 24 months thereafter" (as § 3.5 states), and the Term itself continues until the last Order Form or SOW expires (§ 12.1), the exclusivity could effectively run well beyond the Initial Subscription Term. For example, if a Renewal Term is in effect when the Agreement is terminated for cause, the "Term" has not expired, and the 24-month tail in § 3.5 runs from the end of the Renewal Term, not from the termination date.

**Why it matters.** This compounds the exclusivity overreach (Issue 2). The survival clause ensures that even after termination, the (overbroad) exclusivity continues for 24 months. Febeix could be locked out of alternative CT reconstruction technology for years after the commercial relationship has ended.

**Recommended fix.**

- When amending § 3.5 (per Issue 2), also clarify that the exclusivity period runs from the *earlier* of (a) expiry of the Initial Subscription Term and (b) termination of the Agreement for Lousisk's material breach.
- Add to § 3.5: "For purposes of this Section 3.5, 'Term' means the Initial Subscription Term only, and shall not include any Renewal Term."

---

## ISSUE 19: SOW § 5.5 Termination Right for Repeated Failure Is Lost If Deemed Acceptance Occurs

**Where:** SOW § 5.5; SOW § 5.3

**The problem.** SOW § 5.5 provides:

> "If the Cloud Reconstruction Service Deployment is rejected under Section 5.3 for a second time, Febeix may, by written notice to Lousisk, either: (a) require Lousisk to make a further attempt to correct the non-conformities under Section 5.4; or (b) terminate this Statement of Work under Section 9.6 of the Agreement, in which case no Acceptance Milestone Fee shall be payable."

This is Febeix's "nuclear option": if the first correction fails and the deployment is rejected a second time, Febeix can terminate the SOW without paying the $640,000 milestone fee.

But if the first rejection is time-barred (Issue 1) and the deployment is deemed accepted, there is no "first rejection" and therefore no "second rejection." The § 5.5 termination right is never triggered. Febeix is left with only the general termination-for-bright remedies under Agreement § 12.3 (material breach, 30-day cure) and the warranty remedy under § 9.6.

**Why it matters.** The § 5.5 right was specifically negotiated to give Febeix a clean exit from the SOW (without the milestone fee) if Lousisk cannot deliver a conforming deployment. Losing this right due to the late-rejection problem significantly weakens Febeix's position.

**Recommended fix.**

- This is a consequence of Issue 1. The primary fix is to resolve the deemed-acceptance problem (assert the Go-Live Notice was defective; seek waiver).
- In the alternative, if deemed acceptance is upheld, Febeix should pivot to:
  - Formal breach notice under Agreement § 12.3 for Lousisk's failure to meet the Acceptance Criteria (which are incorporated into the SOW and thus into the Agreement) and for the Quality Agreement § 5.3 breach (unauthorized model change).
  - Warranty claim under Agreement § 9.6.
  - If Lousisk fails to cure within 30 days, terminate the SOW (and potentially the Order Form) under § 12.3, with refund of prepaid Fees under § 12.7.
  - Note that termination under § 12.3 (for Lousisk's breach) entitles Febeix to a refund of prepaid Fees for the post-termination period (§ 12.7), but does not explicitly waive the Acceptance Milestone Fee. If acceptance is deemed to have occurred, the fee is "earned" under SOW § 6.1. Febeix should argue that the deemed acceptance is voidable due to Lousisk's defective Go-Live Notice, or that the fee should be offset against damages for Lousisk's breaches.

---

## ISSUE 20: The SLS Monthly Report and Service Credit Process May Not Capture Cloud Reconstruction Service Issues

**Where:** Service Level Schedule §§ 4.4, 8.1; Order Form § 10.6

**The problem.** SLS § 8.1 requires a monthly report showing "Availability, with the calculation under Section 2.2" and "each failure to meet a target in this Schedule." Because the Availability calculation (§ 2.2) applies only to the Hosted Services, the monthly report will not include any availability data for the Cloud Reconstruction Service.

SLS § 4.4 provides that Lousisk calculates Service Credits and states them in the monthly report. Febeix "is not required to request a Service Credit." But if the Cloud Reconstruction Service has no availability-based credits (Issue 3), the only credits that can arise are support credits for missed Severity 1/2 response/resolution targets (§ 4.2). These are capped at 15% of the Monthly Fee per month.

**Why it matters.** Febeix's primary visibility into service performance will come from the monthly report and the quarterly business review (Order Form § 10.6). If the Cloud Reconstruction Service's performance (latency, success rate, image quality) is not reported, Febeix may not discover degradation until it manifests as a clinical problem at a pilot site.

**Recommended fix.**

- Require Lousisk to include in the monthly report (SLS § 8.1) the following metrics for the Cloud Reconstruction Service:
  - 95th percentile reconstruction latency (CT and MRI, by site).
  - Request success rate (by site).
  - Fallback event count and duration.
  - Model version in production for each Febeix Product platform.
  - Any changes to the production environment (per Quality Agreement § 5.2).
- Add these metrics to the quarterly business review agenda (Order Form § 10.6).
- This is particularly important given the current dispute: the issues Febeix identified (latency, success rate, model version change, fallback failure) were all discoverable from data that Lousisk possessed but did not proactively report.

---

## SUMMARY OF PRIORITY ACTIONS

| Priority | Issue | Action | Timeline |
|---|---|---|---|
| **1** | Deemed acceptance / late rejection (Issue 1) | Send supplemental letter asserting defective Go-Live Notice; request waiver of deemed acceptance; do not pay milestone fee | Immediate (this week) |
| **2** | Model version change breach (Issue 10) | Formal breach notice under Agreement § 12.3; demand reversion to approved model version; require CAPA | Immediate (this week) |
| **3** | Exclusivity overreach (Issue 2) | Open amendment negotiation; propose conforming § 3.5 to term sheet | Within 30 days |
| **4** | No Cloud Reconstruction Service SLA (Issue 3) | Propose SLS amendment adding availability commitment and credits for CRS | Within 30 days |
| **5** | Febeix indemnity breadth (Issue 4) | Propose § 10.2 amendment adding software-fault carve-out | Within 30 days |
| **6** | Security Breach definition (Issue 6) | Propose DPA § 1.8 amendment | Within 60 days |
| **7** | Order of precedence (Issue 5) | Propose § 15.4 amendment | Within 60 days |
| **8** | Parent Guaranty cap (Issue 9) | Propose Guaranty § 2.4 amendment | Within 60 days |
| **9** | Installed base fees (Issue 8) | Propose § 12.8(b) amendment | Within 60 days |
| **10** | Renewal terms (Issue 11) | Calendar non-renewal deadline (Dec. 2027); propose Order Form § 4.2 amendment | Within 90 days |

---

*This memorandum is based solely on the ten documents in the matter folder. It does not address issues that may arise from facts not reflected in those documents (e.g., the content of the Validation Summary Report itself, the actual radiologist worksheets, or the project test logs referenced in the Febeix Letter).*