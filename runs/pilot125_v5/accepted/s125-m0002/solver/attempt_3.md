# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Febeix Medical Imaging, Inc. – Lousisk Analytics Corp. Software License Agreement: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all ten documents in the matter folder. I have identified fourteen issues ranging from critical (a likely deemed acceptance that undermines Febeix's rejection, and an exclusivity covenant that departs materially from the agreed commercial terms) to significant (risk allocation, SLA gaps, and an active breach of change-control obligations). Each issue is set out below with the relevant citation, an explanation of why it matters for Febeix, and a recommended fix.

---

## Issue 1: Rejection Likely Ineffective – Deemed Acceptance Has Occurred

**Where:** Statement of Work §5.3; Febeix Letter §§2.1, 5.2, 7.1

**Facts.** SOW §5.3 provides a Rejection Period of ten (10) Business Days after delivery of the Go-Live Notice. If Febeix does not give a rejection notice within that period, the deployment "shall be deemed accepted on the last day of the Rejection Period." The Go-Live Notice was delivered by email on August 14, 2026 (Febeix Letter §1.2). Counting forward, the tenth Business Day falls on or about August 28, 2026. Febeix's rejection letter is dated September 9, 2026—approximately eighteen Business Days after delivery.

**Why it matters.** Under the plain terms of SOW §5.3, the Cloud Reconstruction Service Deployment was deemed accepted on or about August 28, 2026. Consequences of deemed acceptance include:

- The $640,000 Acceptance Milestone Fee is "earned on Acceptance" (SOW §6.1) and Lousisk may invoice it (SOW §6.2).
- The hypercare period begins (SOW §4.5).
- Febeix's right to require correction and resubmission under SOW §5.4 is triggered only by a valid rejection; if deemed acceptance has occurred, §5.4 has no operative trigger.
- Febeix's right to terminate the SOW on a "second rejection" under SOW §5.5 is unavailable because there was no valid first rejection.

Febeix's letter attempts to circumvent this by relying on SOW §5.6 ("any use of the Cloud Reconstruction Service in production by Febeix or the Pilot Sites pending correction does not constitute Acceptance"), but §5.6 applies to use "pending correction under Section 5.4"—i.e., after a valid rejection has set the correction process in motion. It does not undo a deemed acceptance that has already occurred.

**Recommended fix.**

1. Immediately assess whether there is any basis to argue the Go-Live Notice was not validly "delivered" within the meaning of SOW §5.2 (e.g., if it failed to include the validation summary report or known-defect identification required by §5.2(b)–(c), one could argue the notice was defective and the Rejection Period never started). The letter states the Go-Live Notice "attaches a validation summary report, version 1.3" and identifies known defects, so this argument may be weak, but the radiologists' findings posted August 11 were omitted from the known-defect list (Letter §3.3(c)), which could support an argument that §5.2(c) was not satisfied.
2. If the deemed acceptance is likely to hold, negotiate with Lousisk a written agreement that (a) sets aside the deemed acceptance, (b) confirms the Acceptance Milestone Fee is not earned, and (c) places the parties in the position they would have been in had a timely rejection been given. Leverage the active breaches described in Issues 4 and 5 below.
3. In any event, ensure that Febeix's instruction to Pilot Sites to use on-device reconstruction only (Letter §5.1) is documented and that no cloud-reconstructed image is used for clinical diagnosis, to limit regulatory and patient-safety exposure.

---

## Issue 2: Exclusivity Covenant Departs Materially from the Term Sheet

**Where:** Agreement §3.5; Term Sheet §§6.1–6.5

**Facts.** The term sheet agreed to a narrow exclusivity:

| Parameter | Term Sheet | Agreement §3.5 |
|---|---|---|
| Modality | CT only (§6.1, §6.3(a)) | "any imaging modality" |
| Geography | United States and Canada (§6.1, §6.3(b)) | "anywhere in the world" |
| Duration | Initial Subscription Term only (§6.1, §6.3(f)) | "the Term and for twenty-four (24) months thereafter" |
| In-house R&D | Carved out (§6.3(e)) | Prohibited ("develop or commission the development of any… in-house… software") |
| Scope of prohibited activity | License or procure third-party DL CT reconstruction (§6.2) | License, procure, use, develop or commission development of any image reconstruction, denoising or AI-assisted diagnostic software |
| Release on Lousisk breach | Yes (§6.5) | Not provided |

The "Term" is defined in Agreement §12.1 as running until the last Order Form or SOW expires. With Order Form §4.1 providing for automatic 36-month renewals, the Term—and therefore the exclusivity—could extend indefinitely.

**Why it matters.** Febeix is locked out of the entire AI imaging software market (all modalities, all geographies, including its own R&D lab) for the duration of the subscription plus 24 months. This goes far beyond the commercial bargain reflected in the term sheet and could prevent Febeix from developing or acquiring competing or complementary technology. The absence of a release-on-breach provision means Febeix remains bound even if Lousisk materially underperforms.

**Recommended fix.**

1. Amend Agreement §3.5 to conform to the term sheet: limit to deep-learning CT reconstruction software; limit to the United States and Canada; limit to the Initial Subscription Term; carve out in-house R&D; and add a release provision mirroring Term Sheet §6.5 (release on Lousisk's uncured material breach or loss of regulatory clearance).
2. If Lousisk resists amendment (the agreement is already signed), document the discrepancy as evidence that §3.5 does not reflect the Parties' actual agreement, and raise it in any future negotiation or dispute. Under New York law, a term sheet that is non-binding cannot override the definitive agreement, but the discrepancy is relevant to any argument about the parties' intent or to a claim of mutual mistake if Febeix can show it relied on the term sheet's narrower scope.

---

## Issue 3: Febeix's Clinical Use Claim Indemnity Is Broadly One-Sided

**Where:** Agreement §§1.3, 10.2; Term Sheet §14.2

**Facts.** Term Sheet §14.2 stated: "The scope of any indemnity from Febeix relating to the clinical use of Febeix scanner products incorporating the Software is to be negotiated in the Definitive Agreements." The final Agreement §10.2 provides that Febeix shall defend and indemnify Lousisk against *any* Clinical Use Claim "regardless of whether caused by the Software, including Losses arising from malpractice, product liability, recall or regulatory enforcement allegations." The definition of "Clinical Use Claim" (§1.3) captures any claim "arising out of or relating to any diagnosis, treatment or clinical decision made using images generated, reconstructed or processed with the Software, regardless of whether caused by the Software."

This indemnity is uncapped (Agreement §11.4(a) excludes Section 10 obligations from the liability cap).

**Why it matters.** Febeix bears 100% of clinical liability for any patient harm connected to images produced by the Software, even where the Software is the proximate cause. If a reconstruction artifact (such as those identified in the Febeix Letter §3.3) leads to a misdiagnosis and patient injury, Febeix must indemnify Lousisk for the resulting malpractice or product liability claim. Lousisk's only indemnity to Febeix is for IP infringement (§10.1), not for clinical harm caused by the Software.

**Recommended fix.**

1. Amend §10.2 to exclude from Febeix's indemnity any Clinical Use Claim to the extent caused by the Software, a defect in the Software, Lousisk's breach of warranty (§§9.2–9.3), or Lousisk's gross negligence or willful misconduct.
2. Alternatively, provide that where a Clinical Use Claim is caused by the Software, Lousisk shall contribute to Febeix's defense and indemnity obligations in proportion to fault.
3. Ensure Febeix's products liability insurance (§14.2(b), $10M per occurrence) is structured to cover the full scope of the §10.2 indemnity, and confirm with the insurer that claims arising from a third-party software vendor's product are covered.

---

## Issue 4: Unauthorized Model Version Change in Production (Active Breach)

**Where:** Agreement §4.2; Quality Agreement §§5.2(a), 5.3, 5.4; Febeix Letter §3.3(d)

**Facts.** The integration design specification approved at Milestone 3 (SOW §4.1) identified MR Engine model version 3.1.2. The site configuration record for Saint Brendan University Hospital also identifies version 3.1.2 (Letter §3.6(b)). However, Febeix's analysis shows that the cloud-reconstructed MRI series at Saint Brendan were produced by MR Engine model version 3.1.4 (Letter §3.3(d)). Febeix received no notice under Agreement §4.2 (60 days' advance notice for model changes) or Quality Agreement §5.2(a), and did not confirm the change under Quality Agreement §5.4.

Quality Agreement §5.3 is explicit: "Lousisk shall not implement in the production environment of the Cloud Reconstruction Service any change to the reconstruction model version serving Febeix Products until Febeix has confirmed in writing that it has completed its assessment under Section 5.4."

**Why it matters.**

- This is a direct breach of both the Agreement and the Quality Agreement.
- It has regulatory implications: if Febeix's 510(k) or algorithm change protocol was submitted based on model version 3.1.2, the production use of 3.1.4 may place Febeix's product outside its cleared configuration, creating FDA exposure for Febeix as the legal manufacturer (Agreement §13.1).
- It undermines the validity of the Validation Period: the image quality comparisons (Criterion A-4) and artifact findings (Criterion A-5) were performed against an unapproved model version.
- It supports Febeix's position that the Go-Live Notice was defective (the known-defect list under SOW §5.2(c) should have identified the model version discrepancy).

**Recommended fix.**

1. Demand immediate rollback of the production environment to MR Engine version 3.1.2 (or such other version as Febeix confirms in writing after completing its §5.4 assessment).
2. Require Lousisk to deliver, within the 10-Business-Day period specified in Letter §6.1(e), the full V&V records for version 3.1.4, the change control records for the deployment, and an explanation of how the change was authorized internally at Lousisk.
3. Assess whether the unapproved model version constitutes a "Nonconformance" reportable under Quality Agreement §10.1 and whether it triggers any MDR or 30-day report obligation for Febeix under 21 C.F.R. Part 803.
4. Preserve this breach as a potential basis for (a) arguing the Go-Live Notice was defective (supporting Issue 1), (b) a material breach termination under Agreement §12.3, and (c) a claim for damages (uncapped if characterized as willful misconduct or as giving rise to a Security Breach under the DPA, though the latter stretch is unlikely).

---

## Issue 5: Validation Summary Report Contains Material Misrepresentations

**Where:** Febeix Letter §§3.1–3.6; SOW Appendix A; SOW §5.2

**Facts.** The Validation Summary Report (v1.3), attached to the Go-Live Notice, misrepresents the results in at least the following ways:

| Criterion | Report States | Febeix Finding |
|---|---|---|
| A-1 (CT latency) | 95th percentile = 41.8 seconds | 58.6 seconds overall; 71.2 seconds at Saint Brendan; 64.9 seconds for spectral series (Letter §3.1) |
| A-3 (success rate) | 99.61% | 98.73% overall when fallback completions excluded; 97.9% at Prairie Valley July 27–31 (Letter §3.2) |
| A-5 (image fidelity) | "No clinically significant artifacts were reported" | Four MRI studies with clinically significant artifacts identified by radiologists on August 11, three days before the Go-Live Notice (Letter §3.3) |
| A-7 (fallback) | All tests 4.2–8.9 seconds | Failed test on July 22 omitted; 14.6-second fallback on Meridian 1.5T reported as 8.9 seconds; no test on Vantis Advanced Workstation (Letter §3.4) |
| A-9 (audit logs) | Met | Administrative actions missing July 14–31; no model version in request logs (Letter §3.5) |
| A-10 (documentation) | Met | Missing site configuration record for Lakeshore; Saint Brendan record identifies wrong model version (Letter §3.6) |

**Why it matters.** SOW §5.2(b) requires the Go-Live Notice to "attach a validation summary report showing the results of the Validation Period against each Acceptance Criterion." A report that excludes data without contractual authority, counts fallback completions as cloud successes, omits known failed tests, and states "no clinically significant artifacts" when radiologists had identified them three days earlier is not a valid validation summary. This supports the argument (relevant to Issue 1) that the Go-Live Notice was defective and the Rejection Period may not have validly commenced. It also supports a claim for misrepresentation or, at minimum, a material breach of the SOW's acceptance framework.

**Recommended fix.**

1. In the correction plan response (due within 5 Business Days under SOW §5.4(a), if the rejection is treated as valid), require Lousisk to reissue the Validation Summary Report with (a) no exclusions without Febeix's prior written agreement, (b) fallback completions reported separately from cloud completions, (c) all induced-failure tests reported including failures, and (d) all known defects and radiologist findings included.
2. Treat the misrepresentations as evidence of a pattern of non-compliance that supports a material breach finding under Agreement §12.3 if the correction process fails.

---

## Issue 6: Cloud Reconstruction Service Not Covered by Availability SLA

**Where:** Service Level Schedule §2.1; Agreement §1.9 (definition of "Hosted Services")

**Facts.** SLS §2.1 provides: "Lousisk shall ensure that the Availability of the **Hosted Services** in each Measurement Month is at least 99.9% monthly availability." "Hosted Services" is defined in Agreement §1.9 as "the image archive portal and model-update delivery services." The Cloud Reconstruction Service is a separate component (Agreement §1.4) and is not included in the definition of "Hosted Services."

The service credit table (SLS §4.1), the chronic failure termination right (SLS §5.1), and the business continuity recovery objectives (SLS §9.1) all key off the Availability Commitment in §2.1 and therefore apply only to the Hosted Services.

**Why it matters.** The Cloud Reconstruction Service is the core clinical service through which Febeix Products transmit scan data for reconstruction. If it is unavailable for an entire month, Febeix receives no service credits, cannot invoke the chronic failure termination right, and has no contractual availability remedy. The only protection is the general warranty (§9.3) and the support response/resolution targets (SLS §6.2), which address individual Incidents but not sustained unavailability.

**Recommended fix.**

1. Amend SLS §2.1 to extend the Availability Commitment to the Cloud Reconstruction Service, or add a separate availability commitment for the Cloud Reconstruction Service with an appropriate target (e.g., 99.5% given its clinical criticality).
2. Extend the service credit table (§4.1) and chronic failure termination right (§5.1) to cover the Cloud Reconstruction Service.
3. Extend the business continuity recovery objectives (§9.1) to the Cloud Reconstruction Service.

---

## Issue 7: "Security Breach" Definition Is Unnecessarily Narrow

**Where:** Data Processing Addendum §1.8; Agreement §11.4(c)

**Facts.** DPA §1.8 defines "Security Breach" as "a Security Incident that Lousisk has confirmed in writing resulted from Lousisk's failure to implement the safeguards in Annex 2." Agreement §11.4(c) excludes "Losses arising from a Security Breach" from the liability cap, meaning such losses are uncapped.

The definition requires: (a) a Security Incident (broadly defined in §1.9), AND (b) Lousisk's written confirmation, AND (c) that the incident resulted from Lousisk's failure to implement Annex 2 safeguards specifically.

**Why it matters.** In practice, this means the uncapped liability exclusion for data breaches applies only in the narrowest of circumstances. If a Subprocessor causes a breach (even though Lousisk is responsible for Subprocessors under DPA §6.4 and Agreement §15.7), Lousisk could argue it did not itself "fail to implement the safeguards in Annex 2" (the Subprocessor did). If the breach results from a failure outside Annex 2 (e.g., a novel attack vector not addressed by the listed safeguards), it is not a "Security Breach." And Lousisk controls whether to "confirm in writing." In all these scenarios, the $1.85M cap would apply to what could be a catastrophic data breach involving patient PHI.

**Recommended fix.**

1. Amend DPA §1.8 to define "Security Breach" as any Security Incident involving unauthorized access to, or acquisition, use, disclosure, alteration, loss or destruction of, PHI or Customer Data, regardless of whether Lousisk confirms it or whether it resulted from a failure to implement Annex 2 safeguards. Remove the "confirmed in writing" and "Annex 2" qualifiers.
2. Alternatively, if Lousisk resists, at minimum add that a Security Incident caused by a Subprocessor is deemed a Security Breach (consistent with Lousisk's responsibility for Subprocessors under DPA §6.4).

---

## Issue 8: Renewal Terms Create Significant Lock-In Risk

**Where:** Order Form §§4.1–4.3; Agreement §12.2

**Facts.**

- Order Form §4.1: The Order Form renews automatically for successive **36-month** Renewal Terms.
- Order Form §4.2: Renewal fees are "Lousisk's then-current list price"—no cap, no formula, no escalation limit.
- Agreement §12.2: Either Party may prevent renewal by giving notice "during the thirty (30) day period ending ninety (90) days before the expiry of the then-current term."

For the Initial Subscription Term (ending March 1, 2028), the non-renewal window opens December 1, 2027 and closes December 31, 2027—a single 30-day window.

**Why it matters.** If Febeix misses the 30-day window, it is locked in for 36 months at whatever price Lousisk sets. There is no price cap, no most-favored-customer clause, and no right to renegotiate. Given that the Software is embedded in Febeix's scanner products and the Cloud Reconstruction Service is operationally integrated, switching costs are extremely high. The 36-month renewal term is also longer than the initial 24-month term, meaning each successive lock-in period is longer.

**Recommended fix.**

1. Amend Order Form §4.2 to cap renewal fee increases (e.g., no more than 5% per year, or CPI-linked).
2. Extend the non-renewal notice window to at least 90 days (i.e., notice must be given during the 90-day period before expiry, rather than a 30-day window ending 90 days before expiry).
3. Add a provision that if the Parties are in a dispute under the Agreement at the time the non-renewal window opens, the window is extended until 30 days after resolution of the dispute.
4. Calendar the non-renewal deadline (December 1, 2027) immediately and assign ownership to the relationship manager.

---

## Issue 9: Parent Guaranty Subject to the Same Liability Cap

**Where:** Parent Guaranty §2.4; Agreement §11.3

**Facts.** Parent Guaranty §2.4 provides: "The limitations and exclusions of liability in Section 11 of the License Agreement apply to the Guarantor's liability under this Guaranty to the same extent that they apply to Lousisk's liability for the corresponding Guaranteed Obligation."

**Why it matters.** The purpose of a parent guaranty is to provide Febeix with additional credit support beyond the operating subsidiary. But if the Guarantor's liability is subject to the same $1.85M cap as Lousisk's, the guaranty adds little value for the most common scenario (general breach of contract, service failure, etc.). The guaranty is effectively uncapped only for the items already excluded from the cap under Agreement §11.4 (indemnification, gross negligence/willful misconduct/fraud, Security Breach, confidentiality breach, payment obligations). For a service provider that fails to perform, the guaranty is capped at the same amount as the subsidiary's own liability.

**Recommended fix.**

1. Amend Parent Guaranty §2.4 to provide that the Guarantor's liability is not subject to the cap in Agreement §11.3, or at minimum that the cap applicable to the Guarantor is a multiple of the cap applicable to Lousisk (e.g., 2x or 3x).
2. Alternatively, add a "minimum guaranty amount" (e.g., $10,000,000) below which the cap does not apply to the Guarantor.
3. Confirm that Lousisk Group Holdings Ltd. has sufficient assets to support the guaranteed obligations. The guaranty requires annual delivery of audited financial statements (Guaranty §10.2(a)); ensure Febeix is receiving and reviewing them.

---

## Issue 10: Audit Logging and Model Traceability Deficiencies

**Where:** Quality Agreement §12.3; SOW Appendix A, Criterion A-9; Febeix Letter §3.5

**Facts.**

- Quality Agreement §12.3: "Lousisk shall maintain records sufficient to identify, for each reconstruction performed by the Cloud Reconstruction Service for a Febeix Product, the model version and inference engine version used."
- SOW Appendix A, Criterion A-9: Requires "Complete audit logs of reconstruction requests, user access and administrative actions, available to Febeix through the Hosted Services."
- Febeix Letter §3.5(a): Administrative actions are missing from the audit log export for July 14–31, 2026.
- Febeix Letter §3.5(b): The reconstruction request log does not record the model version or inference engine version for each request.

**Why it matters.**

- The model traceability failure means Febeix cannot determine which model version produced any given cloud-reconstructed image. This is a regulatory compliance issue: if a patient complaint or adverse event arises, Febeix cannot identify the exact software configuration that produced the image, impairing its ability to investigate, file an MDR, or determine the scope of a potential field action.
- The missing administrative action logs mean Febeix cannot verify what changes were made to the production environment during the Validation Period—directly relevant to the unauthorized model version change (Issue 4).
- These are not minor gaps; they go to the core of Febeix's quality system obligations as the legal manufacturer.

**Recommended fix.**

1. Require Lousisk to implement model version and inference engine version tagging in the reconstruction request log immediately, and to backfill the information for the Validation Period to the extent available from internal records.
2. Require Lousisk to identify and explain the gap in administrative action logs for July 14–31, 2026, and to implement a control to prevent recurrence.
3. Treat these deficiencies as Nonconformances under Quality Agreement §10.1 and require a CAPA under §10.2.
4. In the correction plan (SOW §5.4(a)), require Lousisk to demonstrate that Criterion A-9 can be met before resubmission.

---

## Issue 11: Documentation Deficiencies (Criterion A-10)

**Where:** SOW Appendix A, Criterion A-10; Febeix Letter §3.6

**Facts.** Criterion A-10 requires "Delivery of updated Documentation for the deployed configuration, including the site configuration record for each Pilot Site." Febeix has identified three deficiencies:

- No site configuration record delivered for Lakeshore Regional Medical Center (Letter §3.6(a)).
- The Saint Brendan site configuration record identifies MR Engine 3.1.2, but the actual production version was 3.1.4 (Letter §3.6(b)).
- The updated integration guide does not describe the retry behavior of the Febeix Product connectivity module or the conditions under which it triggers fallback (Letter §3.6(c)).

**Why it matters.** Accurate documentation is required for Febeix's design history file, its regulatory submissions, and its field service engineers' ability to support the products. An incorrect site configuration record is particularly problematic because it could lead field service engineers to troubleshoot against the wrong model version.

**Recommended fix.**

1. Require delivery of the missing Lakeshore site configuration record.
2. Require correction of the Saint Brendan record to reflect the actual deployed version (and, following the rollback demanded in Issue 4, to reflect the corrected version).
3. Require the integration guide to be updated to document the retry logic, fallback trigger conditions, and the interface between the connectivity module and the Cloud Reconstruction Service.
4. Make delivery of corrected documentation a condition of the next Go-Live Notice.

---

## Issue 12: No Fee Reduction for Delayed Go-Live

**Where:** Order Form §2.4

**Facts.** Order Form §2.4 provides: "Febeix's right to access the Cloud Reconstruction Service for production clinical use at each site begins when that site goes live under the Statement of Work." But the next sentence states: "The Annual Subscription Fee is not reduced or deferred because of the timing of go-live at any site."

**Why it matters.** Febeix has been paying the full $1,850,000 annual subscription fee since March 2, 2026. The Cloud Reconstruction Service has not been accepted (or, if deemed accepted under Issue 1, is the subject of a rejection and correction process). The on-device software may be in use, but the cloud service—a significant component of what Febeix is paying for—has not been available for production clinical use. If the correction process extends the go-live by months, Febeix continues to pay the full fee with no abatement.

**Recommended fix.**

1. Negotiate a provision that if the Cloud Reconstruction Service is not accepted by a long-stop date (e.g., 12 months from the Order Form Effective Date), the Annual Subscription Fee is reduced pro rata to reflect the loss of the cloud component, or Febeix may terminate the Order Form with a full refund of prepaid fees.
2. In the current correction process, seek a commercial concession (e.g., a credit against the next invoice) for the period during which the Cloud Reconstruction Service is not available for production use due to Lousisk's non-conformities.

---

## Issue 13: Installed Base Support at Lousisk's Discretionary Rates

**Where:** Agreement §12.8(b)

**Facts.** Upon termination (other than for Febeix's uncured breach of the license restrictions), Febeix retains the right to use the Software to service its installed base, "subject to payment of the applicable support Fees at Lousisk's rates in effect at termination."

**Why it matters.** Febeix sells CT and MRI scanners with multi-year service contracts to hospitals. If the Agreement terminates, Febeix must continue to support those installed machines. But the support fee is set by Lousisk at its "rates in effect at termination"—with no cap, no formula, and no obligation to provide support at a reasonable rate. Lousisk could set prohibitively high rates, effectively forcing Febeix to either pay excessive fees or lose the ability to service its installed base (which would breach Febeix's own service contracts with hospitals).

**Recommended fix.**

1. Amend §12.8(b) to cap post-termination support fees at a stated multiple of the then-current Annual Subscription Fee (e.g., no more than 50% of the Annual Subscription Fee per year, on a declining basis over the supported life of the products).
2. Add a most-favored-customer clause: post-termination support fees shall not exceed the rates Lousisk charges any other customer for equivalent support.
3. Add a long-stop: if the Parties cannot agree on support fees within 60 days after termination, either Party may apply to the court for a reasonable rate.

---

## Issue 14: DPA Executed Nearly Seven Weeks After the Agreement

**Where:** Agreement (Effective Date: March 2, 2026); DPA (Addendum Effective Date: April 20, 2026); Order Form §11.1; SOW §12.1

**Facts.** The Agreement, Order Form, and SOW were all effective March 2, 2026. The DPA was not executed until April 20, 2026. Order Form §11.1 and SOW §12.1 both provide that Lousisk shall not process PHI until the DPA is executed.

**Why it matters.**

- If any PHI was transmitted to or processed by Lousisk between March 2 and April 20, it was processed without the benefit of the DPA's safeguards, business associate terms, or breach notification obligations. This would be a HIPAA violation for both Febeix (as business associate) and Lousisk.
- The 7-week gap delayed the start of any PHI-processing activities, including the Validation Period (which involves parallel reconstruction at Pilot Sites using real patient data). This likely contributed to the overall project delay.
- The gap raises the question of whether Lousisk's SOC 2 report, security assessments, and Subprocessor agreements were in place before the DPA was signed.

**Recommended fix.**

1. Confirm with Lousisk in writing that no PHI was processed between March 2 and April 20, 2026. If any was, require a gap analysis and risk assessment under DPA §8.5.
2. In future dealings, make execution of the DPA a condition precedent to the Order Form Effective Date, or include the DPA as an exhibit to the Agreement signed simultaneously.
3. Verify that the Subprocessors listed in DPA Annex 3 (Stratacore, Meridale, Northgate) had business associate agreements in place before April 20, as required by DPA §6.3.

---

## Additional Observations (Lower Priority)

**A. Press Release Forward-Looking Statements.** The press release (dated March 4, 2026) describes the Cloud Reconstruction Service and integration program in terms that, while technically forward-looking, could be read as implying near-term clinical availability. Section 7.1 appropriately states the products are "not currently cleared or approved." No action required, but Febeix should ensure that any future communications (including the "technical briefings at upcoming radiology and medical imaging industry meetings" referenced in §8.3) maintain the same regulatory caution.

**B. Quarterly Business Review Reporting.** Order Form §10.6 requires Lousisk to circulate a written service performance report at least 5 Business Days before each quarterly meeting. SLS §8.2 requires this report to "summarize the information in the monthly reports for the quarter, identify trends, and describe any service improvement measures." Ensure these reports are actually received and reviewed; they are the primary mechanism for detecting chronic service level issues before they trigger the termination right in SLS §5.

**C. Febeix Letter §7.2 Drafting.** The letter states "As provided in Section 5.5 of the Agreement and Section 7.5 of the term sheet arrangements reflected in it, Lousisk may not suspend any Service because of an amount Febeix disputes in good faith." The reference to "Section 7.5 of the term sheet arrangements reflected in it" is awkward. The operative provision is Agreement §5.5 (last sentence). The term sheet reference should be deleted or clarified to avoid any argument that Febeix is relying on a non-binding document.

---

## Recommended Next Steps (Priority Order)

| Priority | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Assess validity of rejection / deemed acceptance (Issue 1) and determine whether to seek negotiated set-aside | Legal | Immediate |
| 2 | Demand rollback of MR Engine to approved version 3.1.2 (Issue 4) | Project Lead + Quality | Within 5 Business Days |
| 3 | Send formal notice of breach to Lousisk re: model version change, audit logging gaps, and Validation Summary Report misrepresentations (Issues 4, 5, 10) | Legal | Within 5 Business Days |
| 4 | Assess regulatory exposure from unapproved model version in production (Issue 4) | Regulatory Affairs | Within 10 Business Days |
| 5 | Open CAPA for model traceability and audit logging Nonconformances (Issue 10) | Quality | Within 10 Business Days |
| 6 | Begin negotiation of amendments for Issues 2, 3, 6, 7, 8, 9, 12, 13 | Legal + Commercial | Next quarterly business review or sooner |
| 7 | Calendar non-renewal deadline (December 1, 2027) (Issue 8) | Relationship Manager | Immediate |
| 8 | Confirm no PHI processed before DPA execution (Issue 14) | Privacy/Security | Within 10 Business Days |