# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Febeix Medical Imaging, Inc. – Lousisk Analytics Corp. Software License Agreement: Issue Identification and Recommended Fixes

---

## Scope

I have reviewed all ten documents in the matter folder: the Software License Agreement ("**SLA**"), the Term Sheet, Order Form No. 001, Statement of Work No. 001, the Parent Guaranty, the Data Processing Addendum ("**DPA**"), the Service Level Schedule, the Quality Agreement, the joint Press Release, and Febeix's rejection letter dated September 9, 2026 (the "**Rejection Letter**"). Below I identify each material issue, its source, why it matters for Febeix, and a recommended fix.

---

## Issue 1 – Exclusivity Covenant Dramatically Expanded Beyond the Term Sheet

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Term Sheet | § 6.1 | Scope: "deep-learning CT reconstruction software, United States and Canada, Initial Subscription Term only" |
| Term Sheet | § 6.3(a)–(f) | Excludes MRI, non-US/Canada, conventional/iterative/denoising/post-processing software, AI-assisted diagnostic software, Febeix's own R&D, and any period after the Initial Subscription Term |
| Term Sheet | § 6.4 | Existing software "may continue to be used and developed" |
| SLA | § 3.5 | "during the Term and for twenty-four (24) months thereafter, Febeix shall not… directly or indirectly license, procure, use, develop or commission the development of any third-party or in-house **image reconstruction, denoising or AI-assisted diagnostic software**, in each case for use with **any imaging modality**, **anywhere in the world**" |
| SLA | § 3.5 (last sentence) | Existing software "is **not deployed** in any Febeix Product during the period" |
| SLA | § 12.10 | Section 3.5 survives termination |

**Why it matters for Febeix:**

The Term Sheet negotiated a narrow, time-limited, CT-only, US/Canada-only exclusivity with six express carve-outs (including in-house R&D and MRI). The SLA as signed strips out every one of those protections:

- **Modality:** CT only → any imaging modality (captures MRI, ultrasound, nuclear medicine, etc.)
- **Geography:** US and Canada → anywhere in the world
- **Duration:** Initial Subscription Term (24 months) → the entire Term (which runs until the last Order Form expires, potentially including 36-month renewal terms) plus 24 months
- **Software categories:** Only deep-learning CT reconstruction → all "image reconstruction, denoising or AI-assisted diagnostic software" (captures iterative reconstruction, conventional denoising, and AI triage/detection tools that the Term Sheet expressly excluded)
- **In-house development:** Permitted → prohibited ("develop or commission the development of any… in-house… software")
- **Existing software:** May continue to be used and developed → may not be "deployed in any Febeix Product"

The practical effect is that Febeix is locked out of developing or using *any* image-reconstruction-related technology, for *any* modality, *worldwide*, for the entire relationship plus two years, with no release if Lousisk breaches. This is an existential constraint on Febeix's product roadmap.

**Recommended fix:**

Amend SLA § 3.5 to conform to Term Sheet § 6. Replace the current text with a covenant limited to: (a) deep-learning CT reconstruction software; (b) Febeix CT products marketed in the United States and Canada; (c) the Initial Subscription Term only; and (d) insert the six carve-outs from Term Sheet § 6.3 verbatim. Add a release provision (see Issue 2 below). If Lousisk resists, the minimum concession should be to restore the MRI/modality carve-out and the in-house R&D carve-out, and to limit the tail to 12 months.

---

## Issue 2 – No Release from Exclusivity on Lousisk Breach or Loss of Regulatory Clearance

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Term Sheet | § 6.5 | "Febeix will be released from the exclusivity covenant if Lousisk materially breaches the License Agreement and fails to cure… or if the Software loses regulatory clearance in the United States or Canada on grounds attributable to the Software" |
| SLA | § 3.5 | No release provision |

**Why it matters for Febeix:**

If Lousisk materially breaches (as it arguably has done with the un-noticed model version change described in the Rejection Letter), or if the Software loses FDA clearance, Febeix remains bound by the exclusivity for the full Term plus 24 months. Febeix could be forced to continue paying Lousisk while being prohibited from using any alternative reconstruction technology to keep its products competitive or compliant.

**Recommended fix:**

Add to SLA § 3.5: "Febeix shall be released from this Section 3.5 in its entirety if (a) Lousisk materially breaches the Agreement and fails to cure within the applicable cure period under Section 12.3, or (b) any regulatory authority withdraws, suspends or refuses clearance or approval for the Software on grounds attributable to the Software."

---

## Issue 3 – Febeix Indemnity for Clinical Use Claims: Uncapped and Disproportionately Broad

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Term Sheet | § 14.2 | "The scope of any indemnity from Febeix relating to the clinical use of Febeix scanner products incorporating the Software is **to be negotiated** in the Definitive Agreements" |
| SLA | § 1.3 | "Clinical Use Claim" = any claim "arising out of or relating to any diagnosis, treatment or clinical decision made using images generated, reconstructed or processed with the Software, **regardless of whether caused by the Software**" |
| SLA | § 10.2 | "Febeix shall defend Lousisk… against any Clinical Use Claim, and shall indemnify and hold them harmless from and against **all Losses** arising out of or relating to any Clinical Use Claim, **regardless of whether caused by the Software**, including Losses arising from malpractice, product liability, recall or regulatory enforcement allegations" |
| SLA | § 11.4(a) | Section 10 obligations are excluded from the liability cap |

**Why it matters for Febeix:**

The Term Sheet flagged this as an open item. The SLA as signed gives Febeix an **uncapped** indemnity obligation for any claim that even tangentially relates to images processed by the Software, regardless of fault. Examples:

- A radiologist misreads a perfectly reconstructed CT scan → patient sues → hospital claims against Febeix and Lousisk → Febeix must defend and indemnify Lousisk for all Losses.
- A patient has an adverse outcome from a treatment decision influenced by an MRI that was reconstructed by the Software, but the Software performed exactly as documented → Febeix still indemnifies Lousisk.
- An FDA enforcement action arising from a labeling issue on a Febeix product that happens to incorporate the Software → Febeix indemnifies Lousisk.

Because § 11.4(a) carves Section 10 out of the cap, Febeix's exposure is unlimited. Meanwhile, Lousisk's exposure to Febeix for most claims (outside IP infringement, Security Breach, gross negligence, etc.) is capped at 12 months of fees (~$1.85M). This is a profoundly asymmetric risk allocation.

**Recommended fix:**

Narrow SLA § 10.2 and § 1.3 to cover only Clinical Use Claims **to the extent caused by or arising from a defect, non-conformity or failure of the Software or the Services**. Delete "regardless of whether caused by the Software" from both provisions. Add a cap or super-cap (e.g., 3× the 12-month fee cap) for Febeix's indemnity obligation. If Lousisk insists on breadth, at minimum exclude claims arising from (a) radiologist or clinician error, (b) Febeix's own product design or manufacturing defects unrelated to the Software, and (c) regulatory actions attributable to Febeix's submissions or labeling.

---

## Issue 4 – No Availability SLA for the Cloud Reconstruction Service

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SLA | § 1.9 | "Hosted Services" = "the image archive portal and model-update delivery services" |
| SLA | § 1.4 | "Cloud Reconstruction Service" defined separately |
| Service Level Schedule | § 2.1 | "Lousisk shall ensure that the Availability of the **Hosted Services** in each Measurement Month is at least 99.9%" |
| Service Level Schedule | § 2.3 | "Downtime" measured only for "the Hosted Services, or any material function of them" |
| Service Level Schedule | § 4.1 | Availability credits calculated only from "Availability" (i.e., Hosted Services) |
| Service Level Schedule | § 5.1 | Chronic Service Level Failure (termination trigger) based on "Availability" (i.e., Hosted Services) |

**Why it matters for Febeix:**

The Cloud Reconstruction Service is the primary clinical service—hospitals send raw scan data to it for real-time reconstruction. Yet the 99.9% availability commitment, the tiered service credits (up to 50% of Monthly Fee), and the Chronic Service Level Failure termination right all apply only to the "Hosted Services" (the archive portal and model-update channel). If the Cloud Reconstruction Service is down for days, Febeix's only remedies are:

- Support credits for Severity 1 Incident response/resolution failures (2% of Monthly Fee per failure, capped at 15% of Monthly Fee per month under § 4.2); and
- The general warranty remedy in SLA § 9.3 (correct or re-perform within 30 days, then terminate the affected Order Form with a refund of prepaid fees).

There is no availability-based service credit, no chronic-failure termination right, and no explicit uptime commitment for the service that clinicians depend on.

**Recommended fix:**

Amend Service Level Schedule § 2.1 to read: "Lousisk shall ensure that the Availability of the Hosted Services **and the Cloud Reconstruction Service** in each Measurement Month is at least 99.9%." Conform §§ 2.3, 2.4, 4.1 and 5.1 to include the Cloud Reconstruction Service in the measurement. Alternatively, add a separate availability commitment for the Cloud Reconstruction Service (e.g., 99.5%, given its real-time nature) with its own credit schedule and chronic-failure trigger.

---

## Issue 5 – Un-noticed Model Version Change in Production (Active Breach)

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Rejection Letter | ¶ 3.3(d) | Cloud-reconstructed MRI series at Saint Brendan produced by MR Engine v3.1.4; on-device series by v3.1.2 (the version in the approved integration design spec and site configuration record). No notice given. |
| SLA | § 4.2 | "for any Update that changes the reconstruction model or intended use, at least sixty (60) days' advance notice and such validation data as Febeix reasonably requires" |
| Quality Agreement | § 5.2(a) | Same 60-day notice requirement for model changes |
| Quality Agreement | § 5.3 | "Lousisk shall **not implement** in the production environment… any change to the reconstruction model version serving Febeix Products **until Febeix has confirmed in writing** that it has completed its assessment under Section 5.4" |
| Press Release | § 3.5 | "Febeix will receive advance notice and validation data for any update that changes a reconstruction model… Febeix will decide independently whether and when to deploy each update" |

**Why it matters for Febeix:**

Lousisk changed the model version serving Febeix Products in the production Cloud Reconstruction Service from 3.1.2 to 3.1.4 without any notice, without Febeix's written confirmation, and without providing validation data. This is a direct breach of three contractual provisions (SLA § 4.2, QA § 5.2(a), QA § 5.3) and contradicts the public statement in the Press Release. The un-noticed model change is also the likely cause of the clinically significant MRI artifacts identified by the reviewing radiologists (Rejection Letter ¶ 3.3(a)), which raises patient-safety and regulatory-reporting implications.

**Recommended fix:**

- Febeix should formally notify Lousisk of breach under SLA § 12.3 (30-day cure period) specifically citing §§ 4.2 and the Quality Agreement §§ 5.2(a) and 5.3.
- Require immediate rollback to model version 3.1.2 in the production environment pending Febeix's assessment of 3.1.4.
- Demand the verification and validation records for 3.1.4 (already requested in Rejection Letter ¶ 6.1(e)).
- Preserve the right to treat this as a material breach supporting release from the exclusivity covenant (once the release provision is added per Issue 2).
- Assess whether the artifacts constitute a Reportable Event under 21 C.F.R. Part 803 and whether a field safety corrective action is warranted.

---

## Issue 6 – DPA Executed Nearly Seven Weeks After the Main Agreements

**Where it appears:**

| Document | Date |
|---|---|
| SLA, Order Form, SOW, Service Level Schedule, Quality Agreement, Parent Guaranty | March 2, 2026 |
| DPA | April 20, 2026 |
| Order Form | § 11.1 | "Lousisk shall not process PHI… until the Data Processing Addendum has been executed" |
| SOW | § 12.1 | Same restriction |

**Why it matters for Febeix:**

The SOW project plan (Milestone 1: Week 2; Milestone 5: Week 24) was measured from the March 2 kick-off. The ~7-week gap before the DPA was signed compressed the timeline for any work involving PHI (site onboarding, Validation Period). While the DPA was in place before the Validation Period actually ran (July–August 2026, per the Rejection Letter), the delay:

- Created a period where the contractual framework for PHI processing was incomplete while the project was nominally underway;
- May have contributed to schedule pressure that affected the quality of Lousisk's deployment (e.g., the model version change may have been rushed);
- Raises the question of whether any PHI was processed in the interim in violation of the Order Form and SOW restrictions.

**Recommended fix:**

- Confirm in writing with Lousisk that no PHI was processed between March 2 and April 20, 2026.
- For future Order Forms or Statements of Work, make the DPA (or any required data-protection document) a condition precedent to the SOW Effective Date, not just to PHI processing.
- Consider adding a liquidated damages or fee-credit mechanism for delays in executing ancillary documents that are prerequisites to performance.

---

## Issue 7 – "Security Breach" Definition Requires Lousisk's Written Confirmation

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| DPA | § 1.8 | "Security Breach" = "a Security Incident that **Lousisk has confirmed in writing** resulted from Lousisk's failure to implement the safeguards in Annex 2" |
| SLA | § 11.4(c) | Liability cap does not apply to "Losses arising from a Security Breach" |

**Why it matters for Febeix:**

The only route to uncapped liability for a data breach is through the defined term "Security Breach." But that term requires Lousisk to *confirm in writing* that the incident resulted from its failure to implement Annex 2 safeguards. If Lousisk disputes causation or simply does not confirm, the breach remains subject to the 12-month-fee cap (~$1.85M). Given that a HIPAA breach involving patient data could generate eight- or nine-figure liabilities (notification costs, regulatory fines, class actions), this is a critical gap.

Note also that the definition is limited to failures to implement "Annex 2" safeguards. A breach caused by, e.g., a Subprocessor's failure (even though Lousisk is responsible for Subprocessors under DPA § 6.4) or by a failure outside Annex 2 (e.g., a failure to comply with the broader Security Rule under DPA § 4.1) may not qualify.

**Recommended fix:**

Amend DPA § 1.8 to define "Security Breach" as any Security Incident that results in unauthorized access to, acquisition, use, disclosure, alteration, loss or destruction of PHI, **without requiring Lousisk's written confirmation**. Alternatively: "A Security Incident shall be presumed to be a Security Breach unless Lousisk demonstrates by a preponderance of the evidence that it resulted solely from [Febeix's act or omission / a force majeure event / a third-party action not attributable to Lousisk or its Subprocessors]." Broaden the Annex 2 reference to include all safeguards under DPA §§ 4.1 and 4.2.

---

## Issue 8 – Automatic Renewal for 36 Months at Lousisk's List Price

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Term Sheet | § 5.2 | "Renewal terms, renewal pricing and the mechanics for giving notice of non-renewal will be set out in the Definitive Agreements" |
| Order Form | § 4.1 | "renew automatically for successive Renewal Terms of **thirty-six (36) months** each" |
| Order Form | § 4.2 | "The Annual Subscription Fee for each Subscription Year of a Renewal Term shall be **Lousisk's then-current list price**" |
| SLA | § 12.2 | Non-renewal notice must be given "during the thirty (30) day period ending ninety (90) days before the expiry" |

**Why it matters for Febeix:**

- **Duration:** A 36-month renewal is 50% longer than the 24-month initial term. If Febeix misses the narrow non-renewal window (between 90 and 60 days before term end), it is locked in for three years.
- **Pricing:** "Then-current list price" gives Lousisk unilateral pricing power at renewal. There is no cap, no most-favored-customer clause, and no reference to the initial-term price. Lousisk could increase the fee by any amount.
- **Compounding effect:** Combined with the expanded exclusivity (Issue 1), a missed non-renewal notice could extend Febeix's lockout from alternative technologies by an additional 36 months plus the 24-month tail.

**Recommended fix:**

- Reduce the Renewal Term to 12 or 24 months (matching or shorter than the initial term).
- Cap renewal pricing (e.g., "no more than the Annual Subscription Fee in effect for the final Subscription Year of the preceding term, adjusted by no more than [3–5]% per year" or "no more than Lousisk's then-current list price for comparable customers, in no event exceeding [X]% above the initial-term fee").
- Extend the non-renewal notice window (e.g., 120 days before term end) and add a reminder obligation on Lousisk.
- Add a provision that if Febeix gives non-renewal notice, the exclusivity covenant terminates at the end of the then-current term (no tail).

---

## Issue 9 – Installed Base Support at "Lousisk's Rates in Effect at Termination"

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Term Sheet | § 4.4 | "Febeix's right to support and service those products, will survive expiry or termination" (no mention of a fee) |
| SLA | § 12.8(b) | "subject to payment of the applicable support Fees **at Lousisk's rates in effect at termination**" |

**Why it matters for Febeix:**

Febeix's scanners have a supported life of many years. After termination, Febeix must continue to support the installed base (warranty repairs, field service). The SLA permits Lousisk to charge whatever its "rates in effect at termination" are for that support. If the relationship ends acrimoniously, Lousisk could set prohibitively high support rates, effectively forcing Febeix either to pay a ransom or to leave its installed base without software support (a patient-safety and regulatory issue).

**Recommended fix:**

Cap the post-termination support fee. For example: "at a rate no greater than the Support Services fee component of the Annual Subscription Fee in effect immediately before termination, amortized per unit, or at Lousisk's then-standard professional services rates (as set out in Order Form § 3.5), whichever is lower." Add a most-favored-customer clause: "in no event greater than the rates Lousisk charges any other customer for equivalent post-termination support."

---

## Issue 10 – Press Release Statements Now Potentially Misleading

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Press Release | § 4.2 | "The companies will deploy the Cloud Reconstruction Service first at three U.S. healthcare provider sites…" |
| Press Release | § 8.1 | "The companies will provide updates as the program progresses, including when pilot site deployments enter production use" |
| Press Release | § 3.5 | "Febeix will receive advance notice and validation data for any update that changes a reconstruction model… Febeix will decide independently whether and when to deploy each update" |
| Rejection Letter | ¶¶ 3.3(d), 5.1 | Model changed without notice; cloud-reconstructed MRI knee series "must not be used for clinical purposes under any circumstances" |

**Why it matters for Febeix:**

The Press Release (dated March 4, 2026) made public statements about deployment timing and model governance that are now contradicted by the Rejection Letter. If Febeix is a public company or has creditors/investors relying on these statements, the discrepancy creates:

- **Securities law risk:** Forward-looking statements that are not updated when actual results differ materially (the deployment has been rejected, not merely delayed).
- **Reputational risk:** Healthcare provider customers who read the Press Release may question Febeix's quality controls if they learn that a model was changed without Febeix's approval and produced clinically significant artifacts.
- **Regulatory risk:** FDA may view the public statements as representations about the product's status that are now inaccurate.

**Recommended fix:**

- Issue a corrective or updating press release (or 8-K, if applicable) disclosing the rejection, the model version issue, and the interim clinical-use restrictions.
- Coordinate with Lousisk on the messaging (SLA § 7.7 requires mutual approval for press releases, but a factual correction about the status of the deployment should not be withheld).
- Implement a process for reviewing public statements against the contractual record before issuance.

---

## Issue 11 – Liability Cap Asymmetry

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SLA | § 11.3 | Each party's aggregate liability capped at "fees paid or payable in the 12 months preceding the claim" (~$1.85M) |
| SLA | § 11.4(a) | Cap does not apply to "a party's obligations under Section 10" (indemnification) |
| SLA | § 10.1 | Lousisk's IP indemnity (uncapped for Febeix's benefit) |
| SLA | § 10.2 | Febeix's Clinical Use Claim indemnity (uncapped for Lousisk's benefit) |

**Why it matters for Febeix:**

The cap is mutual in form, but the practical effect is asymmetric because:

- Lousisk's main obligation to Febeix (provide working Software and Services) is subject to the cap. If the Software is defective and causes Febeix to lose customers, incur recall costs, or face regulatory action, Febeix's recovery from Lousisk is limited to ~$1.85M (unless the claim falls within a § 11.4 exclusion).
- Febeix's main obligation to Lousisk (indemnify for Clinical Use Claims) is uncapped.

The § 11.4 exclusions that would uncapped Lousisk's liability to Febeix are: gross negligence/willful misconduct/fraud, Security Breach, breach of confidentiality, and liabilities that cannot be limited by law. A simple warranty breach (Software doesn't perform as documented) or a service failure does not fall within any exclusion.

**Recommended fix:**

- Add a "super-cap" for Lousisk's obligations: e.g., "Notwithstanding Section 11.3, Lousisk's aggregate liability for breaches of Section 9 (Warranties) and Section 5 (Hosted Services and Cloud Reconstruction Service) shall not exceed [3×] the fees paid or payable in the 12 months preceding the claim."
- Alternatively, add Febeix's product liability and recall costs (to the extent caused by the Software) to the § 11.4 exclusions.
- Narrow Febeix's indemnity per Issue 3 to reduce the asymmetry at its source.

---

## Issue 12 – No Fee Reduction or Deferral for Delayed Go-Live

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Order Form | § 2.4 | "The Annual Subscription Fee is **not reduced or deferred** because of the timing of go-live at any site" |

**Why it matters for Febeix:**

Febeix pays the full $1.85M/year from March 2, 2026, regardless of when (or whether) the Cloud Reconstruction Service goes live at any site. Given that the deployment was rejected on September 9, 2026—six months into the subscription—Febeix has paid (or owes) ~$925,000 for Year 1 for a service that is not available for production clinical use. If the correction and re-validation process takes several more months, Febeix will have paid a significant portion of the annual fee without receiving the core clinical service.

**Recommended fix:**

This is difficult to fix prospectively (the Order Form is signed), but Febeix should:

- Argue that the rejection and Lousisk's breach of the acceptance process entitle Febeix to a fee abatement or credit for the period during which the Cloud Reconstruction Service is unavailable for production use, under SLA § 9.6 (warranty remedy: refund of prepaid fees for the period after termination if Febeix terminates the SOW) or as damages for breach.
- For any re-deployment, negotiate a revised go-live schedule with corresponding fee adjustments.
- In any renewal or new Order Form, add a provision that the Annual Subscription Fee for the Cloud Reconstruction Service component is prorated from the date of Acceptance at each site.

---

## Issue 13 – Service Level Schedule: Support Credits Insufficient for Cloud Reconstruction Service Outages

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Service Level Schedule | § 4.2 | Support credits: 2% of Monthly Fee for each Sev 1 response/resolution failure; 1% for Sev 2; **capped at 15% of Monthly Fee per month** |
| Service Level Schedule | § 4.3 | Total credits (availability + support) capped at 50% of Monthly Fee per month |
| Service Level Schedule | § 6.2 | Sev 1 Resolution target: 4 hours; Sev 2: 12 hours |

**Why it matters for Febeix:**

Even if the Cloud Reconstruction Service is down for an entire day (a Sev 1 Incident), Febeix's maximum recovery is 2% of the Monthly Fee (~$3,083) for the resolution failure, plus 2% for the response failure if that was also missed, subject to the 15% monthly cap on support credits. For a service that hospitals depend on for real-time patient imaging, this is a nominal remedy. The 4-hour Resolution target for Sev 1 is also generous given the clinical context—if the cloud service is down, scanners fall back to on-device reconstruction (which is slower and may produce lower-quality images), but patients are not necessarily delayed. The real cost to Febeix is reputational and the inability to offer the cloud-based value proposition to customers.

**Recommended fix:**

- Increase the support credit percentages for Sev 1 failures (e.g., 5% per failure rather than 2%).
- Raise or eliminate the monthly cap on support credits for Sev 1 failures.
- Add a specific "Cloud Reconstruction Service Availability" metric (see Issue 4) with its own credit schedule.
- Consider adding a "service failure" credit that accrues for each hour the Cloud Reconstruction Service is unavailable, regardless of Incident classification.

---

## Issue 14 – Quality Agreement: Field Action Costs Not Allocated

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Quality Agreement | § 9.5 | "This Quality Agreement does not allocate the costs of Field Actions or any other liability between the Parties. Those matters are governed by the Agreement" |
| SLA | § 10.2 | Febeix indemnifies Lousisk for Clinical Use Claims (which include "recall… allegations") |
| SLA | § 11.3 | Lousisk's liability capped at 12 months of fees |

**Why it matters for Febeix:**

If a Field Action (recall, safety notice, correction) is required because of a Software defect, the cost allocation is unclear. The Quality Agreement defers to the SLA. Under the SLA, Febeix's indemnity to Lousisk for Clinical Use Claims (which includes "recall" allegations) is uncapped, while Lousisk's liability to Febeix is capped. In practice, this means Febeix bears substantially all the cost of a Software-caused recall, and can recover at most ~$1.85M from Lousisk (and only if the recall costs constitute "Losses" for a breach of warranty or the SLA, not for a Clinical Use Claim).

**Recommended fix:**

Add a cost-allocation provision to the Quality Agreement (or SLA): "Where a Field Action is required due to a defect, non-conformity or failure of the Software or the Services, Lousisk shall bear [100% / a specified percentage] of the reasonable costs of the Field Action, including notification, logistics, parts, labor and regulatory filing costs, in addition to any indemnification obligations under the Agreement." At minimum, clarify that Field Action costs caused by the Software are not "Clinical Use Claims" subject to Febeix's indemnity under SLA § 10.2.

---

## Issue 15 – Parent Guaranty Subject to the Same Liability Cap

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| Parent Guaranty | § 2.4 | "The limitations and exclusions of liability in Section 11 of the License Agreement apply to the Guarantor's liability under this Guaranty **to the same extent** that they apply to Lousisk's liability" |

**Why it matters for Febeix:**

The Parent Guaranty (from Lousisk Group Holdings Ltd., a UK parent) is intended to give Febeix additional credit support. However, because the Guarantor's liability is co-extensive with Lousisk's and subject to the same cap, the Guaranty adds no incremental recovery for claims that are capped under SLA § 11.3. Its practical value is limited to:

- Ensuring that if Lousisk is in bankruptcy, Febeix can still recover (up to the cap) from the parent;
- Covering the § 11.4 exclusions (indemnification, Security Breach, confidentiality, gross negligence) which are uncapped;
- Covering payment obligations (fees, refunds, service credits).

For a company like Febeix that is taking on uncapped indemnity exposure (Issue 3), the fact that its recourse against Lousisk's parent for most performance failures is capped at ~$1.85M is underwhelming.

**Recommended fix:**

This is difficult to fix (the Guaranty is signed), but Febeix should:

- Monitor Lousisk Group Holdings' financial condition under Parent Guaranty § 10.2 (annual audited financials; ad hoc information on request).
- In any amendment to the SLA that increases Lousisk's liability (e.g., a super-cap per Issue 11), require a corresponding amendment to the Guaranty to remove or raise the cap for the Guarantor.
- Consider requiring the Guarantor to maintain a minimum net worth or liquidity covenant.

---

## Issue 16 – Order of Precedence Favors the SLA Over the Order Form and SOW

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SLA | § 15.4 | "the Data Processing Addendum (for PHI processing), then **this Agreement**, the Service Level Schedule, the Order Form, the Statement of Work" |

**Why it matters for Febeix:**

The Order Form and SOW contain several Febeix-favorable terms (unlimited product units, no per-scan fees, detailed acceptance criteria, Key Personnel protections, etc.). If any of those terms are arguably in tension with a general provision of the SLA, the SLA prevails. For example:

- Order Form § 7.1 (unlimited units) vs. SLA § 3.1 (license to "Febeix and its Affiliates" for integration with "Febeix Products")—the SLA's definition of "Febeix Products" (§ 1.24) is broad, but if Lousisk argued that "unlimited" in the Order Form is inconsistent with the SLA's license scope, the SLA would win.
- SOW § 9.2 (Key Personnel replacement requires Febeix consent) vs. SLA § 15.7 (Lousisk may subcontract)—if Lousisk argued it could replace Key Personnel with subcontractors under the SLA's general subcontracting right, the SLA would prevail over the SOW.

**Recommended fix:**

This is a structural issue that is hard to fix after signing. However, in any amendment or renewal, Febeix should:

- Add specific "notwithstanding" language in the Order Form and SOW for critical terms (e.g., "Notwithstanding Section 15.4 of the Agreement, the terms of this Order Form shall prevail over the Agreement with respect to [Fees, license scope, usage parameters]").
- Ensure that future Order Forms and SOWs include an express precedence clause that elevates them above the SLA for the specific terms they address.

---

## Issue 17 – Rejection Letter: Deemed Acceptance Risk if Rejection Period Has Passed

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SOW | § 5.3 | "If Febeix does not give a rejection notice within the Rejection Period [10 Business Days after delivery of the Go-Live Notice], the Cloud Reconstruction Service Deployment shall be **deemed accepted** on the last day of the Rejection Period" |
| Rejection Letter | ¶ 1.2 | Go-Live Notice delivered by email on August 14, 2026 |
| Rejection Letter | ¶ 2.1 | Rejection notice dated September 9, 2026 |

**Why it matters for Febeix:**

The Go-Live Notice was delivered August 14, 2026. The Rejection Period is 10 Business Days. Counting from August 14 (a Friday):

- Aug 17 (Mon), 18 (Tue), 19 (Wed), 20 (Thu), 21 (Fri) = 5 Business Days
- Aug 24 (Mon), 25 (Tue), 26 (Wed), 27 (Thu), 28 (Fri) = 10 Business Days

The Rejection Period ended on August 28, 2026. The Rejection Letter is dated September 9, 2026—**12 calendar days (8 Business Days) after the Rejection Period expired**.

On its face, this means the Cloud Reconstruction Service Deployment was **deemed accepted** on August 28, 2026, and the Acceptance Milestone Fee of $640,000 was earned on that date.

However, Febeix's position (Rejection Letter ¶¶ 2.1, 7.1–7.2) is that the rejection is timely and valid. Febeix may argue:

- The Go-Live Notice was defective because it failed to identify the known defects required by SOW § 5.2(c) (the radiologists' findings were posted to the shared workspace on August 11, three days before the Go-Live Notice, but are not listed). A defective Go-Live Notice may not start the Rejection Period.
- The model version change (3.1.2 → 3.1.4) means the deployment that was validated is not the deployment that was noticed, so the Go-Live Notice does not comply with SOW § 5.2.
- Equitable tolling or waiver arguments.

This is a significant legal risk. If deemed acceptance is upheld, Febeix owes the $640,000 Acceptance Milestone Fee and loses its leverage under SOW § 5.5 (repeated failure/termination right).

**Recommended fix:**

- Urgently assess the timeliness issue with outside counsel. If the Rejection Period has indeed passed, consider whether Febeix can still assert the non-conformities under the warranty (SLA § 9.2, preserved by SOW § 5.7: "Acceptance is without prejudice to Lousisk's warranties") and seek a refund or credit.
- Argue that the Go-Live Notice was non-compliant with SOW § 5.2(c) (failure to identify known defects) and therefore did not validly start the Rejection Period. The radiologists' findings were in the shared workspace before the Go-Live Notice was issued; Lousisk had actual knowledge.
- If deemed acceptance is upheld, negotiate a commercial resolution: Lousisk corrects the non-conformities, and Febeix agrees to pay the Acceptance Milestone Fee in exchange for a service credit, extended hypercare, or a price adjustment.
- Preserve all evidence of when the Go-Live Notice was received and when the radiologists' findings were communicated to Lousisk.

---

## Issue 18 – SLA § 3.5 Uses "the Term" (Not "Initial Subscription Term")

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SLA | § 1.21 | "Term" = "the meaning given in Section 12.1" |
| SLA | § 12.1 | "This Agreement begins on the Effective Date and continues until the expiry or termination of the **last Order Form or Statement of Work in effect under it**" |
| SLA | § 3.5 | "during the **Term** and for twenty-four (24) months thereafter" |

**Why it matters for Febeix:**

"Term" is not limited to the Initial Subscription Term. It runs until the last Order Form or SOW expires. If the Order Form renews for 36 months (Issue 8), the Term extends accordingly, and the exclusivity runs for the entire renewed Term plus 24 months. In the worst case (initial 24 months + one 36-month renewal + 24-month tail), Febeix could be locked out of alternative technologies for **84 months (7 years)**.

Even if Febeix gives non-renewal notice, the Term runs until the end of the Initial Subscription Term (March 1, 2028), plus 24 months = March 1, 2030. If Febeix terminates early for Lousisk's breach, the Term ends on the termination date, but the 24-month tail still applies (and § 3.5 survives under § 12.10).

**Recommended fix:**

Amend SLA § 3.5 to replace "the Term" with "the Initial Subscription Term" (matching the Term Sheet). If Lousisk insists on a longer period, cap the tail at 12 months and add the release provision from Issue 2.

---

## Issue 19 – SLA § 10.1(b): Combination Exclusion Carve-Out Is Narrow

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SLA | § 10.1(b) | Lousisk's IP indemnity does not apply to "combination of the Software with products, data or processes not provided by Lousisk, where the claim would not have arisen but for the combination, **except combination with Febeix Products in accordance with the Documentation**" |

**Why it matters for Febeix:**

The carve-back ("except combination with Febeix Products in accordance with the Documentation") protects Febeix only if the combination is "in accordance with the Documentation." If the Documentation is ambiguous, incomplete, or if Febeix's integration engineers make a judgment call that Lousisk later argues was not "in accordance with" the Documentation, Lousisk could argue the combination exclusion applies and deny the IP indemnity. Given that the Software is deeply integrated into Febeix's console software (custom integration code, interface control documents, etc.), the line between "in accordance with" and "not in accordance with" the Documentation may be disputed.

**Recommended fix:**

Broaden the carve-back: "except combination with Febeix Products, whether or not in accordance with the Documentation, so long as the combination does not involve the use of the Software outside its documented intended use." Alternatively, add: "Lousisk shall not assert the combination exclusion where the alleged infringement arises from the Software's own functionality, regardless of the specific Febeix Product configuration."

---

## Issue 20 – SOW § 5.5: Termination Right for Repeated Failure Requires Second Rejection

**Where it appears:**

| Document | Section | Key Language |
|---|---|---|
| SOW | § 5.5 | "If the Cloud Reconstruction Service Deployment is **rejected under Section 5.3 for a second time**, Febeix may… terminate this Statement of Work under Section 9.6 of the Agreement, in which case no Acceptance Milestone Fee shall be payable" |

**Why it matters for Febeix:**

Febeix's right to terminate the SOW (and avoid the Acceptance Milestone Fee) only arises after a *second* rejection. If Lousisk corrects the non-conformities inadequately and Febeix rejects again, Febeix can then terminate. But if Lousisk's correction is slow (the SOW allows 20 Business Days for correction under § 5.4(b), plus a repeated Validation Period of at least 15 Business Days under § 5.1(b)), Febeix could be waiting 35+ Business Days (nearly 3 months) before it even gets a second Go-Live Notice to reject. During that time, Febeix continues to pay the Annual Subscription Fee for a service it cannot use clinically.

If the deemed-acceptance issue (Issue 17) is resolved against Febeix, this provision is moot for the first rejection but still relevant for any future deployment.

**Recommended fix:**

- Add a time limit: if Lousisk fails to deliver a new Go-Live Notice within [60] days after a rejection, Febeix may terminate the SOW without a second rejection.
- Clarify that the Validation Period for the repeated deployment can be shorter (e.g., 5 Business Days rather than 15) if the non-conformities are limited and Febeix agrees.
- Add a service credit or fee abatement for the period between rejection and re-acceptance.

---

## Summary Table

| # | Issue | Severity | Status |
|---|---|---|---|
| 1 | Exclusivity scope expanded (modality, geography, duration, categories, in-house R&D) | **Critical** | Signed – requires amendment |
| 2 | No release from exclusivity on breach/loss of clearance | **Critical** | Signed – requires amendment |
| 3 | Febeix Clinical Use Claim indemnity: uncapped, "regardless of cause" | **Critical** | Signed – requires amendment |
| 4 | No availability SLA for Cloud Reconstruction Service | **High** | Signed – requires amendment |
| 5 | Un-noticed model version change in production (v3.1.2 → v3.1.4) | **High** | Active breach – Rejection Letter sent |
| 6 | DPA executed 7 weeks after main agreements | **Medium** | Historical – confirm no interim PHI processing |
| 7 | "Security Breach" requires Lousisk's written confirmation | **High** | Signed – requires amendment |
| 8 | 36-month auto-renewal at list price; narrow non-renewal window | **High** | Signed – calendar the notice deadline |
| 9 | Installed base support at Lousisk's termination rates (uncapped) | **Medium** | Signed – requires amendment |
| 10 | Press Release statements now contradicted by Rejection Letter | **Medium** | Active – issue corrective communication |
| 11 | Liability cap asymmetry (Febeix uncapped; Lousisk capped) | **High** | Signed – requires amendment |
| 12 | No fee reduction for delayed/non-existent go-live | **Medium** | Signed – assert as damages/abatement |
| 13 | Support credits nominal for cloud service outages | **Medium** | Signed – requires amendment |
| 14 | Field Action costs not allocated | **Medium** | Signed – requires amendment |
| 15 | Parent Guaranty subject to same liability cap | **Medium** | Signed – monitor; amend with SLA |
| 16 | Order of precedence: SLA overrides Order Form/SOW | **Low** | Structural – address in amendments |
| 17 | **Deemed acceptance risk: Rejection Letter may be 8 Business Days late** | **Critical** | **Active – urgent legal assessment needed** |
| 18 | Exclusivity runs for "the Term" (includes renewals) + 24 months | **High** | Signed – requires amendment |
| 19 | IP indemnity combination exclusion: narrow carve-back | **Low** | Signed – address in amendment |
| 20 | No termination right until second rejection; no time limit on correction | **Medium** | Signed – requires amendment |

---

## Immediate Action Items

1. **Urgent:** Assess the deemed-acceptance timing issue (Issue 17). If the Rejection Period has passed, evaluate arguments for a defective Go-Live Notice and prepare a fallback position (warranty claims, commercial negotiation).
2. **This week:** Send a formal breach notice under SLA § 12.3 to Lousisk for the un-noticed model version change (Issue 5), starting the 30-day cure clock.
3. **This week:** Issue a corrective public communication (Issue 10) in coordination with Febeix's communications team and, if possible, Lousisk.
4. **30 days:** Prepare a proposed amendment package addressing Issues 1, 2, 3, 4, 7, 8, 11, 14 and 18. Present to Lousisk as a condition of continuing the commercial relationship.
5. **Ongoing:** Calendar the non-renewal notice deadline for the Initial Subscription Term (notice must be given between December 1 and December 31, 2027, per SLA § 12.2). Set internal reminders at 120 days and 90 days before the deadline.
6. **Ongoing:** Monitor Lousisk Group Holdings' financial condition under Parent Guaranty § 10.2. Request the first annual audited financials when due.