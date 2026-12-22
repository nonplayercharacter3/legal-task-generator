# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Preipoun AgroAero, LLC – Vaveir Systems, Inc. Software License: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all eight documents in the matter folder. I have identified **fourteen issues** ranging from a direct conflict in governing law to a structurally one-sided risk allocation in the spray-module Side Letter. Three issues are critical and should be addressed before Preipoun relies further on the deal. The remainder are significant but manageable with targeted amendments or operational safeguards.

---

## Issue 1 – Conflicting Governing Law and Forum in Order Form No. 1

**Where:** Order Form No. 1, Section 9; Software License Agreement, Sections 15.1–15.2; Term Sheet, Sections 17.1–17.2.

**The problem.** The Agreement (Section 15.1) and the Term Sheet (Section 17.1) both specify New York law. The Agreement (Section 15.2) and the Term Sheet (Section 17.2) both specify exclusive jurisdiction in New York County. Order Form No. 1, Section 9, however, provides:

> "This Order Form… are governed by and construed in accordance with the laws of the State of **Delaware**… Each party irrevocably submits to the exclusive jurisdiction of the state and federal courts located in **New Castle County, Delaware**…"

Under the Order of Precedence (Agreement Section 1.3), the Order Form ranks above the Agreement body. A court would likely apply Delaware law and Delaware forum to any dispute arising from the Order Form—which contains the fees, implementation scope, Go-Live acceptance mechanics, and fleet specifications. This creates a split-regime in which the same commercial relationship is governed by two different states' laws depending on which document the claim arises under.

**Why it matters.** This was not in the Term Sheet. It appears to be a Vaveir standard-form provision that survived into the executed Order Form. For Preipoun, a New York company operating in New York, litigating in Delaware is more costly and less convenient. More substantively, Delaware and New York differ on issues that could arise here (e.g., interpretation of limitation-of-liability clauses, enforceability of jury-trial waivers, and the standards for material breach).

**Recommended fix.** Amend Order Form No. 1, Section 9 to conform to Agreement Sections 15.1 and 15.2 (New York law; New York County forum). If Vaveir resists, at minimum add a proviso that Section 9 yields to Section 15 of the Agreement in the event of conflict, and that the Order of Precedence in Section 1.3 does not elevate a governing-law clause in an Order Form above the Agreement's dispute-resolution section.

---

## Issue 2 – Spray Module Side Letter: Broad One-Way Indemnity Combined with "As Is" Disclaimer and Known Product Limitations

**Where:** Side Letter, Section 3.1 (new Agreement § 10.2(c)); Side Letter, Section 5.2; Side Letter, Schedule 1, paragraph 4.

**The problem.** Three provisions operate together to create a heavily one-sided risk allocation:

1. **Section 3.1** adds a new indemnity obligating Preipoun to defend and hold Vaveir harmless against *any* Third-Party Claim "arising out of or relating to" an Application Operation using a Prescription Map. The enumerated claim types are exhaustive in their breadth: crop loss, chemical drift, off-target deposition, damage to crops, livestock, apiaries, water, real property, personal property, bodily injury, death, environmental contamination, or violation of any pesticide regulation. The trigger is use of a Prescription Map—not Preipoun's negligence.

2. **Section 5.2** disclaims all warranties (Agreement §§ 12.2 and 12.3) for the Module during the Beta Period. The Module is provided "as is."

3. **Schedule 1, paragraph 4** discloses that the Module (a) does not model drift, droplet behavior, or deposition; (b) does not account for wind or weather; (c) relies on a Crop Input library that "may not reflect state-specific labeling, supplemental labels or recent label amendments"; and (d) limits Prescription Maps to a single Crop Input or tank mix per operation.

**Why it matters.** If the Module generates a Prescription Map with an application rate that exceeds the actual label maximum (because the library is outdated), or a swath plan that causes drift in crosswind conditions (because the Module does not model wind), and a neighboring farm, apiary, or waterway is damaged, the resulting Third-Party Claim falls within Preipoun's indemnity to Vaveir under new § 10.2(c). Preipoun has no warranty recourse against Vaveir for the Module's deficiency (Section 5.2), and the Module is excluded from service-level protection (Section 5.3). In effect, Preipoun is self-insuring Vaveir's beta-product failures.

The indemnity also survives the Beta Period (Section 3.3) and applies to every Application Operation using a Prescription Map "whether before or after the end of the Beta Period."

**Recommended fix.**

- Narrow the indemnity trigger in Section 3.1 to claims arising from Preipoun's negligence, willful misconduct, or failure to comply with the operational responsibilities in Side Letter Section 4 (e.g., failure to review the Prescription Map, failure to check weather, failure to maintain required licenses).
- Add a carve-out: the indemnity does not apply to the extent the Third-Party Claim results from a defect, error, or omission in the Module itself, including errors in the Crop Input library or failure to account for conditions the Module is documented as not modeling.
- Alternatively, if Vaveir will not narrow the indemnity, require Vaveir to maintain a specific product-liability or professional-indemnity endorsement covering the Module with limits no less than $5,000,000, and name Preipoun as additional insured.
- Delete or narrow Schedule 1, paragraph 4(b) (the label-rate-check disclaimer) or require Vaveir to warrant that the Crop Input library is updated at least quarterly and that material errors will be corrected within 10 business days of discovery.

---

## Issue 3 – DPA Deletion of Agreement § 8.3 Creates Ambiguity in the Unlimited-Liability Carve-Out

**Where:** DPA, Section 1.2; Agreement, Section 11.3(b); Term Sheet, Section 14.3.

**The problem.** Agreement Section 11.3(b) removes the liability cap for "a party's breach of **Section 8** or Section 9." Section 8 is the "Customer Data" article, which originally included Section 8.3 (Data Security) with detailed security obligations. DPA Section 1.2 deletes Agreement § 8.3 and states that Licensor's security obligations are "set out exclusively in Section 6, Section 7 and Annex 2 of this DPA."

The DPA is a separate document. Although it is "part of the Agreement" under Section 1.3 (Order of Precedence), the carve-out in Section 11.3(b) specifically references "Section 8"—an article of the Agreement body. A breach of DPA Section 6 (Security Program) or DPA Section 7 (Security Incidents) is arguably not a "breach of Section 8" of the Agreement. The only remaining link is Agreement § 8.6, which states that the parties "shall comply with the DPA." Whether a breach of the DPA's security obligations constitutes a breach of § 8.6 (and thus falls within the § 11.3(b) carve-out) is uncertain.

**Why it matters.** The Term Sheet (Section 14.3) expressly flagged that Preipoun requested a higher cap or super-cap for Customer Data claims and that Vaveir had not agreed. The final Agreement retained the standard 12-month-fee cap ($486,000). If a material data breach occurs and Preipoun's damages (regulatory fines, Grower Customer claims, remediation costs, lost business) exceed $486,000, Preipoun may be unable to recover the excess if a court holds that the DPA security obligations are not "Section 8" obligations for purposes of the carve-out.

**Recommended fix.** Add a sentence to DPA Section 1.2 (or to Agreement Section 11.3(b) by amendment) stating: "For purposes of Section 11.3(b) of the Agreement, a breach of Section 6, Section 7, or Annex 2 of this DPA shall be deemed a breach of Section 8 of the Agreement." Alternatively, add the DPA expressly to the list in Section 11.3(b): "a party's breach of Section 8, Section 9, or the DPA."

---

## Issue 4 – No Super-Cap for Customer Data; Liability Cap Is $486,000

**Where:** Agreement, Section 11.2; Term Sheet, Section 14.3.

**The problem.** The Term Sheet identified this as an open point: "Preipoun has asked for a higher cap, or a separate super-cap, for claims involving Customer Data. Vaveir has not yet agreed to this." The executed Agreement contains no super-cap. The general cap is "fees paid or payable in the 12 months preceding the event giving rise to the claim" (Section 11.2), which equals $486,000 for Preipoun.

**Why it matters.** Preipoun's Customer Data includes field imagery, multispectral sensor data, Grower Customer identities and commercial terms, flight logs, and telemetry. A data breach, wrongful deletion, or unauthorized disclosure could generate costs (forensics, notification, regulatory response, Grower Customer claims, lost contracts) well in excess of $486,000. The insurance certificate (Section 3.4 of the cover letter) shows Vaveir carries $5,000,000 in cyber/tech E&O coverage, so the insurer's limits are far above the contractual cap—Preipoun is contractually giving up recovery that the insurance would otherwise support.

**Recommended fix.** Negotiate a super-cap of no less than 3× the annual fees (approximately $1.5 million) or, preferably, an uncapped or separately capped amount for (a) breach of data security obligations, (b) unauthorized disclosure of Customer Data, and (c) Vaveir's indemnification obligations under Section 10.1. If Vaveir will not agree to a super-cap, at minimum ensure Issue 3 is resolved so that the existing § 11.3(b) carve-out clearly covers DPA breaches.

---

## Issue 5 – Asymmetric Assignment Right

**Where:** Agreement, Section 14.2.

**The problem.** Preipoun may not assign the Agreement "whether by operation of law, merger, change of control or otherwise" without Vaveir's prior written consent. Vaveir may assign "to any third party upon written notice to Licensee and without Licensee's consent."

**Why it matters.** If Vaveir is acquired by a competitor of Preipoun, by a company with inferior security practices, or by a distressed entity, Preipoun has no right to object, terminate, or renegotiate. Preipoun's Customer Data—including Grower Customer identities, field boundaries, and operational patterns—would transfer to the assignee. The DPA's subprocessor consent mechanism (DPA § 8.2) does not help because an assignment of the Agreement is not the engagement of a new subprocessor.

**Recommended fix.** Amend Section 14.2 to provide that (a) Vaveir may not assign to a direct competitor of Preipoun without consent; (b) any assignment by Vaveir gives Preipoun the right to terminate the affected Order Form on written notice within 30 days after the assignment notice, with a pro-rata refund of prepaid Fees; and (c) the assignee must assume all obligations under the DPA and provide a new certificate of insurance meeting Section 16.3.

---

## Issue 6 – Module Excluded from Service Levels; Support Commitments Non-Binding

**Where:** Side Letter, Sections 5.3 and 8.1; Service Level Schedule, Sections 2.1 and 6.1.

**The problem.** During the Beta Period:
- The Module is excluded from the 99.5% Availability Commitment and all service credits (Side Letter § 5.3).
- Support response times for the Module are "not binding commitments" (Side Letter § 8.1). Vaveir will use "commercially reasonable efforts" to meet the Schedule's response times, but there is no remedy for failure.

**Why it matters.** Preipoun is using the Module for aerial application operations during the 2026 growing season (April–October). If the Module is down or unresponsive during a spraying window, Preipoun cannot claim service credits, cannot terminate for chronic failure (because the Module's downtime doesn't count), and has no enforceable support SLA. Given that the Module is integrated into the same Platform account, a Module failure that also degrades the core Platform would count (Side Letter § 5.3, last sentence), but a Module-only failure would not.

**Recommended fix.** At minimum, require that Module downtime exceeding four (4) consecutive hours during Peak Season counts as Downtime of the Platform for service-credit purposes, even if the core Platform remains available. Alternatively, negotiate a separate (lower) availability commitment for the Module (e.g., 97% during Peak Season) with corresponding service credits. Make the support response times in Section 8.1 binding for Severity Level 1 and 2 requests.

---

## Issue 7 – Vaveir May Terminate Module Access on 30 Days' Notice Mid-Season

**Where:** Side Letter, Section 9.2.

**The problem.** Vaveir may terminate Preipoun's access to the Module on 30 days' written notice "if Licensor decides not to release the Module generally." There is no requirement that the termination not occur during Peak Season, no transition period beyond 30 days, and no refund obligation specific to the Module (though the Module is free during the Beta Period, so no fee refund is at issue).

**Why it matters.** If Vaveir sends a termination notice in, say, mid-September, Preipoun would lose the Module by mid-October—potentially during the late-season application window. Preipoun would need to revert to fixed-rate application or an alternative planning tool on short notice, with associated operational and quality risks.

**Recommended fix.** Add a proviso that Vaveir shall not terminate Module access under Section 9.2 during Peak Season (April 1–October 31) except for the safety-risk grounds in the second sentence of Section 9.2. If termination is necessary for business reasons, require 90 days' notice and a transition period during which the Module remains available.

---

## Issue 8 – Side Letter Section 4.7: Broad Incident Reporting Obligation

**Where:** Side Letter, Section 4.7.

**The problem.** Preipoun must notify Vaveir within five (5) business days of "any complaint, claim, regulatory inquiry or investigation alleging off-target application, drift or crop damage arising from an Application Operation," and must provide "the relevant Prescription Map and application log."

**Why it matters.** This obligation is not limited to incidents where the Module is at fault. If a Grower Customer complains about drift caused by a pilot's error in manual override, Preipoun must still notify Vaveir and share the Prescription Map and application log. This creates two risks: (a) the information may be discoverable in subsequent litigation or regulatory proceedings, potentially undermining Preipoun's position; and (b) sharing Grower Customer operational data with Vaveir may conflict with confidentiality obligations Preipoun owes to that Grower Customer (the section does include the qualifier "subject to any confidentiality obligations Licensee owes to its Grower Customers," but this is a weak protection if the Grower Customer has not imposed a specific contractual confidentiality obligation on Preipoun regarding data sharing with third-party software vendors).

**Recommended fix.** Narrow the trigger to incidents where Preipoun reasonably believes the Module or a Prescription Map generated by the Module contributed to the alleged harm. Add a privilege/logical-divider provision: materials shared under this section are for the sole purpose of Vaveir's internal investigation and product improvement, are deemed Vaveir's Confidential Information, and shall not be disclosed by Vaveir except as required by law. Require Vaveir to return or destroy the materials within 30 days after the matter is resolved, unless a pending claim requires retention.

---

## Issue 9 – Processing Time Objectives Are Non-Binding

**Where:** Service Level Schedule, Section 7.1; Agreement, Section 4.1.

**The problem.** The processing time objectives (45 minutes to 8 hours depending on dataset size) are stated as "commercially reasonable efforts" targets. They are not service-credit commitments except in the narrow case where processing exceeds 3× the objective for more than 60 consecutive minutes (Section 2.5), at which point the excess counts as Downtime.

**Why it matters.** Preipoun's business model depends on turning around survey data quickly. A Grower Customer who commissions a multispectral survey expects vegetation index maps and zonal reports within 24–48 hours. If Vaveir's processing queue is backed up during peak season and a 5,000-image dataset takes 10 hours (2.5× the 4-hour objective), no Downtime is triggered and no credit is owed. Preipoun has no contractual lever to compel faster processing short of a chronic-availability termination (which requires three missed months in a rolling six).

**Recommended fix.** Convert the processing time objectives into binding commitments during Peak Season, with a service credit (e.g., 1% of Monthly Fee per hour beyond the objective, up to 5%) for each flight dataset that exceeds the objective by more than 50%. Alternatively, add a "Peak Season Processing Commitment" that Vaveir will provision sufficient capacity to ensure that no more than X% of datasets exceed the objective by more than Y% during any Peak Season month.

---

## Issue 10 – "Unlimited Processing" Subject to Undefined Fair-Use Limits

**Where:** Order Form No. 1, Section 8.4; Service Level Schedule, Section 7.3.

**The problem.** Order Form Section 8.4 provides "unlimited processing of Field Data… subject to the Documentation's fair-use limits on concurrent processing jobs per Drone Seat as in effect on the Order Form Effective Date." The Documentation is not in the folder. We cannot verify what those fair-use limits are or whether they are adequate for Preipoun's 40-drone fleet operating simultaneously during peak season.

**Why it matters.** If the Documentation limits concurrent processing jobs to, say, 2 per Drone Seat, and Preipoun has 24 survey multirotors all uploading at end of day, the queue could back up significantly. The seasonal capacity review (Service Level Schedule § 7.3) is supposed to address this, but it occurs before March 1 and the outcome is not documented in the folder.

**Recommended fix.** Request a copy of the relevant Documentation section defining "fair-use limits on concurrent processing jobs per Drone Seat" and confirm in writing (via the implementation plan or a side letter) that the limits are adequate for 40 simultaneous Drone Seats during Peak Season. If the limits are restrictive, negotiate an increase or a committed processing queue priority for Preipoun during Peak Season.

---

## Issue 11 – Deemed Go-Live Acceptance After Five Business Days

**Where:** Order Form No. 1, Section 5.6.

**The problem.** If Preipoun neither confirms Go-Live Acceptance nor notifies a material deficiency within five (5) Business Days after Vaveir's Go-Live notice, acceptance is deemed to occur. The second installment of the implementation fee ($19,250) is due on Go-Live Acceptance (Order Form § 3.1).

**Why it matters.** During the pre-Go-Live period, Preipoun's team is likely managing active flight operations, training, and data migration. A five-business-day window is short. If the project lead is unavailable or the notice is missed in email, Preipoun could be deemed to have accepted a platform with unresolved deficiencies, triggering the payment obligation and forfeiting the right to require correction under Section 5.6.

**Recommended fix.** Extend the deemed-acceptance period to ten (10) Business Days. Add a requirement that Vaveir's Go-Live notice include a detailed acceptance checklist (as Vaveir's CSM proposed in the kickoff email, Section 7.3) so that Preipoun can systematically verify each item before the deadline expires.

---

## Issue 12 – Claims-Made Insurance Policy: Renewal and Retroactive Date Risk

**Where:** Insurance Certificate Cover Letter, Sections 3.4, 7.1, 7.3; Agreement, Section 16.3.

**The problem.** Vaveir's technology E&O and cyber liability policy is written on a **claims-made and reported** basis with a policy period of March 1, 2026 to March 1, 2027 and a retroactive date of March 1, 2019. Key risks:

- A claim must be both made **and reported** during the policy period (or an extended reporting period) to be covered.
- The cover letter states Vaveir "intends to keep the March 1, 2019 retroactive date on renewal"—this is an intention, not a contractual commitment.
- If Vaveir lets the policy lapse or renews with a later retroactive date, there is a coverage gap for wrongful acts that occurred before the new retroactive date but are only claimed after the old policy expires.
- The Agreement (Section 16.3) requires Vaveir to maintain the specified coverage "during the Term" (36+ months), but the mechanism for enforcing this is limited to Preipoun's right to request certificates. The broker's courtesy notice (Cover Letter § 8.2) is explicitly "not a guarantee."

**Why it matters.** If a data breach occurs in February 2027 (within the current policy period) but is not discovered until June 2027 (after the policy expires on March 1, 2027), the claim must be reported under the renewal policy. If the renewal policy has a retroactive date later than the date of the breach, coverage is lost. Preipoun would then be looking to the contractual cap (Issue 4) for recovery.

**Recommended fix.** Add to the Agreement (or a side letter) a requirement that Vaveir (a) maintain the claims-made policy with a retroactive date no later than March 1, 2019 for the duration of the Term plus six years; (b) provide Preipoun with at least 30 days' prior written notice of any non-renewal, material change, or increase in retention; and (c) if Vaveir replaces the policy, the replacement must have a retroactive date no later than the prior policy's retroactive date and limits no lower than those in Section 16.3.

---

## Issue 13 – Module is Vaveir's Confidential Information: Marketing Restriction

**Where:** Side Letter, Section 10.1; Agreement, Section 16.9.

**The problem.** The existence of the Module, its features, performance, and planned release date are Vaveir's Confidential Information until general availability (Side Letter § 10.1). Preipoun may tell Grower Customers it uses "a variable-rate application tool" (Section 10.2) but cannot name the Module or describe its specific capabilities. Separately, Agreement Section 16.9 permits Vaveir to list Preipoun by name as a customer (opt-out).

**Why it matters.** Preipoun's competitive positioning in the aerial application market may depend on being able to market specific technology capabilities to Grower Customers (e.g., "we use AI-driven variable-rate prescription mapping"). The confidentiality restriction limits Preipoun's ability to differentiate its service. The restriction lifts only upon general availability, which may not occur until after the 2026 season (the Beta Period runs to December 31, 2026 at the latest).

**Recommended fix.** Negotiate a narrow exception in Section 10.1 permitting Preipoun to describe the Module's general category of functionality (e.g., "variable-rate spray application planning using multispectral analytics") in proposals and marketing materials to its Grower Customers, without disclosing specific product names, performance metrics, or release timelines. This should be sufficient to protect Vaveir's trade secrets while allowing Preipoun to market its service.

---

## Issue 14 – Preipoun's Own Insurance Compliance Unverified

**Where:** Agreement, Section 16.3 (second sentence); Insurance Certificate Cover Letter, Section 1.3.

**The problem.** Agreement Section 16.3 requires Preipoun to maintain "commercial general liability insurance and aviation liability insurance covering its unmanned aircraft operations, each in amounts customary for operators of its size and type." The insurance certificate cover letter explicitly states: "This letter covers Vaveir's insurance only. It does not address insurance that Preipoun maintains." No certificate of Preipoun's own insurance is in the folder.

**Why it matters.** "Customary for operators of its size and type" is undefined. If a Third-Party Claim arises from an Application Operation (e.g., chemical drift damaging a neighboring farm), the claimant may pursue both Preipoun and Vaveir. Preipoun's aviation liability insurance is the primary source of recovery for the claimant. If Preipoun's coverage is inadequate or has a gap, Preipoun's out-of-pocket exposure could be substantial—and under the Side Letter indemnity (Issue 2), Preipoun would also owe Vaveir an indemnity for the same claim.

**Flag – cannot resolve from documents.** I do not have Preipoun's insurance policies or certificates in the folder. Please confirm with Preipoun that it currently maintains (a) commercial general liability and (b) aviation liability (including product liability for aerial application) with limits adequate for its 40-aircraft fleet and spray operations. Given the Side Letter indemnity, I would recommend aviation liability limits of no less than $5,000,000 per occurrence, and confirmation that the policy covers claims arising from the use of third-party software-generated flight plans or prescription maps.

---

## Items Flagged but Not Requiring Amendment

| # | Item | Reference | Note |
|---|---|---|---|
| A | Security contact designation deadline | DPA § 12.1; Kickoff email § 10.3(c) | Deadline was ~March 16, 2026. Lena's reply confirms Desmond will send it. Please confirm it was actually delivered. |
| B | Module Activation Date | Side Letter § 1.2(f), § 2.1 | No document in the folder confirms the actual activation date. Please obtain Vaveir's email confirmation. |
| C | Travel policy attachment | Kickoff email (Lena's reply) | The travel policy PDF is referenced as an attachment but not in the folder. Not a legal issue, but relevant to expense reimbursement under Agreement § 6.7. |
| D | Implementation plan | Order Form § 5.2; Kickoff email § 7.1 | The written implementation plan was to be agreed "promptly after kickoff." Not in the folder. Please obtain the final signed plan, particularly to confirm the Go-Live target date and any changes to the Exhibit B milestones. |
| E | Vaveir's SOC 2 Type II report | Agreement § 8.3(e) [now DPA § 6.3]; Term Sheet § 10.5 | Preipoun was to review this during negotiations. Not in the folder. Please confirm Preipoun received and reviewed it, and note any exceptions. |

---

## Priority Action List

| Priority | Issue | Action |
|---|---|---|
| **1** | Issue 1 (Governing law conflict) | Send amendment to Order Form § 9 before any dispute arises; low risk of Vaveir resistance since it contradicts the Term Sheet. |
| **2** | Issue 2 (Side Letter indemnity) | Open negotiation with Vaveir on narrowing § 3.1 and adding a Module-defect carve-out. Time-sensitive: Preipoun is already using the Module for the 2026 season. |
| **3** | Issue 3 + 4 (Liability cap / DPA carve-out) | Amend DPA § 1.2 or Agreement § 11.3(b) to clarify that DPA security breaches are uncapped. Pursue super-cap. |
| **4** | Issue 5 (Assignment) | Amend § 14.2 to add competitor restriction and termination right. |
| **5** | Issue 12 (Insurance renewal) | Add contractual commitment on retroactive date continuity and notice of non-renewal. |
| **6** | Issues 6, 7, 8, 9, 10, 11, 13 | Address in next amendment cycle or at renewal. Lower urgency but should be on the negotiation list. |
| **7** | Issue 14 (Preipoun's own insurance) | Internal action: confirm coverage adequacy with Preipoun's broker. |

---

*All references are to the documents as provided in the matter folder. I have not independently verified the Documentation, the SOC 2 report, the implementation plan, or Preipoun's insurance policies, as those items are not in the folder.*