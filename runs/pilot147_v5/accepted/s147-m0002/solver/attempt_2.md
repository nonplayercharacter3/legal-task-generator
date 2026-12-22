# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Preipoun AgroAero, LLC – Vaveir Systems, Inc. Software License: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all eight documents in the matter folder. The deal is broadly workable, but I have identified **four critical issues**, **five high-priority issues**, and several lower-priority items. The most consequential problem is the interaction between the Side Letter's indemnity, the Module's "as is" beta status, and the Agreement's liability limitations, which together leave Preipoun bearing substantial uncompensated risk for aerial pesticide application operations. A secondary structural problem is a governing-law conflict between the Order Form and the Agreement that was not present in the Term Sheet.

---

## Critical Issues

### 1. Side Letter Indemnity Is Unconstrained by Module Defects, While Warranties Are Disclaimed

**Where:** Side Letter ¶3.1 (adding new Agreement §10.2(c)); Side Letter ¶5.2; Agreement §11.1–11.3; Side Letter Schedule 1 ¶4.

**Issue.** New §10.2(c) requires Preipoun to indemnify Vaveir for *any* Third-Party Claim "arising out of or relating to" an Application Operation using a Prescription Map, including claims for crop loss, chemical drift, off-target deposition, environmental contamination, bodily injury, death, and pesticide label violations. The indemnity has **no exclusion for claims caused by a defect in the Module itself**. Meanwhile, ¶5.2 disclaims all warranties (Agreement §§12.2 and 12.3) for the Module during the Beta Period, which can last until December 31, 2026.

Schedule 1 ¶4 discloses that the Module (a) does not model drift, droplet behavior, or weather conditions, and (b) its label-rate check "may not reflect state-specific labeling, supplemental labels or recent label amendments." Yet Preipoun indemnifies Vaveir for claims of "violation of any pesticide label."

The practical effect: if a software bug in the Module generates an incorrect application rate, or if the Crop Input library is stale and the label check fails to flag a non-compliant rate, and a grower or neighboring property owner sues for crop damage or contamination, Preipoun must indemnify Vaveir. Preipoun's own recovery from Vaveir for the underlying defect is limited by (i) the disclaimer of warranties (¶5.2), (ii) the exclusion of consequential damages including "loss of crops or yield" (Agreement §11.1), and (iii) the 12-month-fee cap (Agreement §11.2), none of which is carved out for Module performance failures.

**Why it matters.** Preipoun is a spray-application operator. Aerial pesticide application carries significant third-party liability (drift to neighboring crops, water contamination, apiary kills, personal injury). The current allocation makes Preipoun the sole economic bearer of Module-defect risk during the Beta Period, while Vaveir's maximum exposure is a refund of fees (and even that is subject to the cap unless it constitutes gross negligence or willful misconduct under §11.3(c)).

**Recommended fix.**

- Add an exclusion to new §10.2(c) for Third-Party Claims to the extent caused by a defect, error, or failure in the Module or its outputs (Prescription Maps), mirroring the logic of §10.3(a)–(b) which excludes Vaveir's IP indemnity for licensee-caused issues.
- Alternatively, or additionally, provide that if a Third-Party Claim under §10.2(c) is found to be caused in material part by a Module defect, Vaveir shall indemnify Preipoun for that portion (a reciprocal indemnity).
- Delete or narrow ¶5.2 to preserve at least the §12.2(a) warranty (material conformance with Documentation) for the Module, or provide a specific warranty that the Module will perform the functions described in Schedule 1 ¶1 without known material defects.
- If Vaveir resists all of the above, Preipoun should require Vaveir to maintain product liability or technology E&O coverage with a specific endorsement covering the Module, and Preipoun should confirm its own aviation liability and CGL policies adequately cover Module-related application claims (see Issue 5 below).

---

### 2. DPA Deletion of Agreement §8.3 Undermines the Liability Cap Carve-Out for Data Breaches

**Where:** DPA §1.2; Agreement §11.3(b); Agreement §8.3 (as deleted); DPA §§6–7 and Annex 2.

**Issue.** DPA §1.2 provides: "Section 8.3 of the Agreement is deleted, and Licensor's obligations for the security of Customer Data, and for the notification and handling of Security Incidents, are set out **exclusively** in Section 6, Section 7 and Annex 2 of this DPA."

Agreement §11.3(b) carves out from both the consequential-damages exclusion and the liability cap any "breach of Section 8 or Section 9." After the DPA's deletion, the detailed security obligations (encryption, access controls, penetration testing, incident notification, business continuity) now reside in the DPA, not in "Section 8" of the Agreement. Section 8 still exists (¶¶8.1, 8.2, 8.4–8.7 remain), but its core security content is gone.

A breach of the DPA's security provisions (e.g., failure to encrypt data at rest, failure to notify within 48 hours of a Security Incident, failure to maintain SOC 2 controls) is arguably a breach of the DPA, not a breach of "Section 8" of the Agreement. If so, it falls **inside** the cap (12 months' fees = $486,000) and **inside** the consequential-damages exclusion, meaning Preipoun could not recover regulatory fines, notification costs, or lost business from a Vaveir data breach.

The Term Sheet (§14.3) records that Preipoun specifically requested "a higher cap, or a separate super-cap, for claims involving Customer Data" and that this was an open point. The §11.3(b) carve-out appears to have been the negotiated resolution, but the DPA's deletion language has inadvertently undermined it.

**Why it matters.** Customer Data includes Field Data (imagery, sensor data, flight logs), Grower Customer information (names, addresses, field boundaries linked to individuals), and Customer Personal Data (pilot certificate numbers, landowner identities). A breach could trigger NY SHIELD Act notification obligations, CCPA/CPRA exposure (if any California grower data is involved), and regulatory action. Capping Preipoun's recovery at $486,000 and excluding consequential damages (which would include regulatory fines and third-party claims by Data Subjects) is materially inadequate.

**Recommended fix.** Amend Agreement §11.3(b) to read: "a party's breach of Section 8, Section 9, **or the DPA**." Alternatively, add a new §11.3(f): "Licensor's breach of its obligations under the DPA, including Annex 2." This restores the intended uncapped, full-damages exposure for data security failures.

---

### 3. Governing Law and Forum Conflict: Order Form Specifies Delaware, Agreement Specifies New York

**Where:** Order Form No. 1 §9; Agreement §§15.1–15.2; Term Sheet §§17.1–17.2; Agreement §1.3 (Order of Precedence).

**Issue.** The Agreement provides for New York governing law and exclusive jurisdiction in New York County (Agreement §§15.1–15.2). The Term Sheet confirmed this (§§17.1–17.2). However, Order Form No. 1 §9 provides:

> "This Order Form, and the Agreement as it applies to the subscriptions and services ordered under this Order Form... are governed by... the laws of the State of Delaware... Each party irrevocably submits to the exclusive jurisdiction of the state and federal courts located in New Castle County, Delaware."

Under the Agreement's order of precedence (§1.3), the Order Form ranks above the Agreement body. Therefore, Delaware law governs the subscription and the Agreement as it applies to Order Form No. 1, and disputes must be brought in Delaware, not New York.

This is a material deviation from the Term Sheet and from Preipoun's home jurisdiction. Delaware and New York law can differ on issues of contract interpretation, the enforceability of liability caps, the treatment of consequential damages exclusions, and the enforceability of forum-selection and jury-waiver clauses.

**Why it matters.** Preipoun is a New York LLC operating from Geneseo, NY. Litigating in New Castle County, Delaware adds cost and inconvenience. More substantively, Delaware courts may interpret the liability limitations, indemnities, or warranty disclaimers differently than New York courts would. The jury-trial waiver (§15.4) and the prevailing-party fee-shifting provision (§15.6) may also be analyzed under Delaware law.

**Recommended fix.** Delete Order Form §9 in its entirety, or replace it with a provision confirming that the Agreement's governing law and forum clauses (§15.1–15.2) apply. If Vaveir insists on Delaware law (perhaps for its own corporate-governance reasons), Preipoun should at minimum require that New York law governs the Agreement's limitation-of-liability, indemnification, and data-protection provisions, or that the forum be New York County where Preipoun is based.

---

### 4. Preipoun's Data Consent and Lawfulness Obligations May Already Be Breached

**Where:** Agreement §§5.3, 12.5; DPA §3.2(a)–(b); DPA Annex 1 ¶¶5–6.

**Issue.** Agreement §5.3 makes Preipoun "responsible for... obtaining all consents and rights from Grower Customers and landowners necessary for Licensee to collect Field Data and to submit it to the Platform for processing." Agreement §12.5 is a warranty that Preipoun "has obtained and will maintain all rights, consents and authorizations necessary to submit Customer Data to the Platform and to permit Licensor to process Customer Data." DPA §3.2(b) repeats this: Preipoun is responsible for "giving any notices to, and obtaining any consents from, Data Subjects, Grower Customers and landowners that Applicable Data Protection Laws require."

DPA Annex 1 ¶6 identifies the types of Customer Personal Data processed, including "names, addresses, telephone numbers and email addresses of Grower Customers, landowners and their representatives" and "field boundaries, parcel identifiers and geospatial coordinates linked to an identified individual."

For Preipoun to comply, its service agreements with each Grower Customer and landowner must authorize (i) collection of field data, (ii) transmission of that data (including personally identifiable information) to a third-party processor (Vaveir), and (iii) processing of that data by Vaveir in the United States. If Preipoun's existing grower contracts predate this engagement and do not contain data-sharing or processing-authority language, Preipoun is in breach of its warranty (§12.5) from the Effective Date.

**Why it matters.** A breach of §12.5 gives Vaveir a termination right under §13.3(a) (material breach uncured after 30 days). More practically, if a Data Subject or regulator challenges the lawfulness of processing, Preipoun bears full responsibility under the DPA. Preipoun could also face direct liability under the NY SHIELD Act or CCPA for failing to obtain required consents.

**Recommended fix.** Before Go-Live (April 13, 2026), Preipoun should:
- Audit its existing Grower Customer and landowner agreements for adequate data-processing authorization language.
- Where language is absent or insufficient, execute amendments or addenda authorizing collection, transmission to, and processing by Vaveir (identified as a service provider/processor) of field data and associated personal information.
- Implement a process for obtaining such authorization from new Grower Customers before their data is uploaded.
- Document the consent/authorization basis for each category of Data Subject identified in DPA Annex 1 ¶5.

**Flag:** I cannot verify from the documents in the folder whether Preipoun's existing grower contracts contain adequate data-processing language. This requires review of Preipoun's commercial agreements, which are not in the matter folder.

---

## High-Priority Issues

### 5. Insurance: No Additional Insured Status; Claims-Made Policy Creates Renewal Risk

**Where:** Insurance Certificate Cover Letter §§6.1–6.3, 7.3; Agreement §16.3.

**Issue (a) – No additional insured status.** The cover letter confirms (§6.1) that Preipoun is "certificate holder only" and is "not an insured, an additional insured or a loss payee under any policy." If a third party (e.g., a neighboring farmer, a beekeeper, a resident downwind of a spray operation) sues both Vaveir and Preipoun, Preipoun cannot look to Vaveir's $5M technology E&O/cyber policy or $2M CGL policy for its own defense. Preipoun must rely solely on the contractual indemnity in Agreement §10.1 (which covers only IP infringement) or on its own insurance.

There is no general indemnity from Vaveir to Preipoun for third-party bodily injury or property damage caused by the Platform or Module. The only Vaveir-to-Preipoun indemnity is for IP claims (§10.1). For all other third-party claims, Preipoun's protection is limited to its own insurance and any direct damages recoverable from Vaveir (subject to the cap and consequential-damages exclusion).

**Issue (b) – Claims-made policy and renewal continuity.** The technology E&O and cyber policy (§3.4) is claims-made with a policy period of March 1, 2026 to March 1, 2027. A claim must be both made *and reported* during the policy period to be covered. The Initial Term runs to March 1, 2029. If a data breach occurs in 2026 but a third-party claim is not filed until 2028, the 2026–2027 policy will not respond. Coverage depends entirely on Vaveir renewing with the same (or earlier) retroactive date. The cover letter (§7.3) states Vaveir "intends to keep the March 1, 2019 retroactive date on renewal," but this is not a contractual obligation owed to Preipoun.

**Issue (c) – No waiver of subrogation.** §6.3 confirms no waiver of subrogation in favor of Preipoun. In theory, if Vaveir's insurer pays a loss and then seeks recovery from Preipoun (e.g., arguing Preipoun's negligent data handling contributed to a breach), Preipoun has no contractual bar.

**Recommended fix.**

- Request that Vaveir add Preipoun as an additional insured on its CGL and technology E&O/cyber policies, at least for the duration of the Term. If Vaveir resists, require a waiver of subrogation in favor of Preipoun.
- Require Vaveir to contractually commit (in the Agreement or a side letter) to maintain the technology E&O/cyber policy on a claims-made basis with a retroactive date no later than March 1, 2019, for the full Term, and to provide evidence of renewal annually.
- Confirm that Preipoun's own aviation liability and CGL policies (required by Agreement §16.3) have limits sufficient to cover the full spectrum of spray-application risk, including the Module-related indemnity under new §10.2(c). The Agreement specifies only that Preipoun's coverage be "customary for operators of its size and type" — there is no minimum. Given the Side Letter indemnity, Preipoun should ensure its limits are adequate (this requires input from Preipoun's insurance broker, which I cannot assess from the folder).

---

### 6. Asymmetric Assignment Rights

**Where:** Agreement §14.2; Term Sheet §17.5.

**Issue.** Preipoun may not assign the Agreement "whether by operation of law, merger, change of control or otherwise" without Vaveir's prior written consent. Vaveir may assign "to any third party upon written notice to Licensee and without Licensee's consent."

This means if Vaveir is acquired by, or assigns its customer contracts to, a competitor or a less capable entity, Preipoun has no right to object, terminate, or renegotiate. Preipoun's data, its grower relationships (as processed through the Platform), and its operational dependency on the Platform would transfer to an unknown third party. Conversely, if Preipoun is acquired or reorganized, it cannot transfer the Agreement without Vaveir's consent.

The Term Sheet (§17.5) referred only to "customary provisions... including... assignment" without flagging this asymmetry.

**Recommended fix.** Amend §14.2 to provide that Vaveir may not assign to a direct competitor of Preipoun or to an entity that does not assume Vaveir's obligations in full, and that any assignment by Vaveir gives Preipoun the right to terminate the affected Order Form on written notice with a pro-rata refund of prepaid fees. Alternatively, require mutual consent for assignment by either party.

---

### 7. Module Continuity Risk at End of Beta Period

**Where:** Side Letter ¶¶1.2(b), 5.1, 6.2, 9.2; Agreement §4.7.

**Issue.** The Beta Period ends on the *earliest* of: (i) Vaveir's general availability of the Module, (ii) December 31, 2026, or (iii) termination. Vaveir controls event (i) — it can declare general availability at any time, which would end the Beta Period and trigger the transition rules in ¶6.2.

Under ¶6.2, after the Beta Period, Preipoun may continue using the Module "only under an additional Order Form executed by both parties." If no new Order Form is in place by the Beta Period end date, Vaveir disables the Module. The most-favored pricing protection (¶6.3: 80% of list price) applies only for 60 days after the Beta Period ends.

Additionally, Side Letter ¶2.3 excludes the Module from Agreement §4.7 (the aircraft-compatibility warranty) during the Beta Period. After the Beta Period, if Preipoun executes a new Order Form for the Module, §4.7 would apply again — but only if the new Order Form is in place.

For the 2026 season, Preipoun's spray operations depend on the Module. If Vaveir accelerates general availability (e.g., in August 2026) and Preipoun has not negotiated a new Order Form, the Module could be disabled mid-season. Even with 30 days' advance notice (¶6.2), that is operationally disruptive for a time-sensitive application window.

**Recommended fix.**

- Negotiate a firm commitment that the Module will remain available (under the existing Order Form or a successor) for the full Initial Term (through March 1, 2029), subject to Preipoun's payment of applicable fees.
- Extend the most-favored pricing window from 60 days to the end of the Initial Term.
- Require 90 days' (not 30 days') advance notice before any transition from Beta to GA pricing.
- Clarify that Vaveir's declaration of "general availability" cannot be used to force a pricing transition before Preipoun has had a reasonable opportunity to negotiate successor terms.

---

### 8. Consequential Damages Exclusion Specifically Targets Preipoun's Core Revenue Risk

**Where:** Agreement §11.1; Term Sheet §14.1.

**Issue.** Section 11.1 excludes "loss of crops or yield" from recoverable damages. This language is tailored to Preipoun's industry. In the event of a Platform failure during the growing season (e.g., a processing outage that delays analytics outputs needed for application decisions, or a Module error that causes an incorrect spray), Preipoun's most significant losses — damaged crops, lost yield, breach of its own contracts with Grower Customers — are expressly excluded from recovery.

The §11.3 exceptions do not cover simple Platform performance failures. They cover: indemnification obligations (§10), data/confidentiality breaches (§§8–9), gross negligence/fraud/willful misconduct, fee payment obligations, and Preipoun's own IP/restriction breaches. A negligent Platform defect that causes crop damage falls outside all exceptions.

**Why it matters.** Preipoun's business model depends on the Platform for both survey analytics and spray application. A material Platform failure during peak season could result in six- or seven-figure losses to Preipoun (from its own grower contracts) that it cannot recover from Vaveir. Its only remedies would be the service credits (capped at 50% of the Monthly Fee = $20,250 per month per §6.4 of the SLS) and a refund of prepaid fees upon termination (§13.5(c)).

**Recommended fix.**

- Negotiate a "super-cap" or separate cap for claims arising from Vaveir's breach of its obligations under §4 (Licensor Obligations) or §12.2 (Platform Warranty), set at a multiple of the 12-month fee (e.g., 2x or 3x).
- Alternatively, carve out from the §11.1 exclusion any loss of crops or yield directly caused by a Platform defect (as opposed to Preipoun's operational decisions), subject to a higher cap.
- At minimum, confirm that Preipoun's own crop-hail and liability insurance covers the gap, and factor this into the commercial decision to proceed.

---

### 9. Side Letter Incident Reporting May Conflict with Grower Customer Confidentiality

**Where:** Side Letter ¶4.7; Agreement §9.1 (Licensee's Confidential Information includes "the identity of, and commercial terms with, Licensee's Grower Customers"); DPA Annex 1 ¶5(b).

**Issue.** Side Letter ¶4.7 requires Preipoun to notify Vaveir within five business days of any complaint, claim, regulatory inquiry, or investigation alleging off-target application, drift, or crop damage, and to "provide Licensor with the relevant Prescription Map and application log, subject to any confidentiality obligations Licensee owes to its Grower Customers."

The Prescription Map contains field boundaries, application rates, zone geometries, and Crop Input identities — all of which are likely confidential to the Grower Customer (and constitute Customer Data / Confidential Information under the Agreement). The "subject to" qualifier acknowledges the conflict but does not resolve it. In practice, Vaveir will expect the data to support its defense under the §10.2(c) indemnity, and Preipoun will be caught between its contractual obligation to Vaveir and its confidentiality obligations (contractual or tortious) to the Grower Customer.

**Recommended fix.**

- Amend ¶4.7 to provide that Preipoun shall provide Vaveir with a redacted version of the Prescription Map and application log, with Grower Customer-identifying information removed, unless a court order or regulatory requirement compels full disclosure.
- Add a provision that Vaveir shall hold any Grower Customer information received under ¶4.7 as Licensee's Confidential Information and shall not use it for any purpose other than defending the specific Third-Party Claim.
- Clarify the interaction with the §10.5 indemnification procedure: Vaveir controls the defense, but Preipoun should have the right to review any disclosure of Grower Customer data as part of that defense.

---

## Moderate-Priority Issues

### 10. Deemed Go-Live Acceptance on Silence

**Where:** Order Form §5.6.

**Issue.** If Preipoun neither confirms Go-Live Acceptance nor notifies a material deficiency within five Business Days of Vaveir's Go-Live notice, acceptance is deemed to occur. The second 50% of the implementation fee ($19,250) then becomes due. Given that Go-Live is targeted for April 13, 2026 — the start of peak operational season — Preipoun's team may be focused on flights rather than contract administration.

The partial protection is that "Licensee's use of the Platform in its commercial operations before Go-Live Acceptance does not by itself constitute Go-Live Acceptance." But silence does.

**Recommended fix.** Extend the deemed-acceptance period from five to ten Business Days, or require that Vaveir's Go-Live notice include a specific acceptance checklist (as proposed in the kickoff email, §7.3) and that Preipoun's project lead confirm receipt of the notice before the clock starts.

---

### 11. Module Excluded from Service Levels During Beta

**Where:** Side Letter ¶5.3; Service Level Schedule §§2.1, 6.1.

**Issue.** The Module is excluded from the 99.5% availability commitment and all service credits during the Beta Period. If the Module is down during a critical application window, Preipoun has no service credit and cannot count the outage toward the chronic-failure termination right (§13.4). The only protection is that "Unavailability of the rest of the Platform caused by the Module counts as unavailability of the Platform" (¶5.3, second sentence).

**Recommended fix.** Provide that Module unavailability exceeding four (4) consecutive hours during Peak Season triggers a service credit equal to 5% of the Monthly Fee, even though the Module is otherwise excluded from the SLS. Alternatively, provide that three or more Module outages exceeding four hours in a rolling six-month period give Preipoun the right to terminate the Module (without terminating the rest of the Platform) with a pro-rata refund of any fees paid for the Module.

---

### 12. Vaveir's Unilateral Right to Suspend Module for "Material Safety Risk"

**Where:** Side Letter ¶9.2.

**Issue.** Vaveir may "suspend Licensee's access to the Module immediately on written notice if Licensor reasonably determines that continued use of a particular version of the Module presents a material safety risk." The determination is unilateral and subject only to a "reasonableness" standard. There is no dispute mechanism, no independent assessment, and no requirement that Vaveir specify the nature of the risk.

For a time-sensitive agricultural operation, an immediate suspension without explanation could force Preipoun to abort spray operations or switch to manual methods, with associated cost and regulatory risk.

**Recommended fix.** Require Vaveir to (a) specify the nature of the safety risk in writing at the time of suspension, (b) provide a timeline for resolution, and (c) allow Preipoun to request a good-faith discussion within two Business Days. If the suspension exceeds five Business Days, Preipoun should have the right to terminate the Module (and receive a pro-rata refund) if the risk is not resolved.

---

### 13. "Unlimited" Storage and Processing — Fair-Use Qualifier

**Where:** Order Form §§8.3–8.4; Service Level Schedule §7.1.

**Issue.** Order Form §8.3 provides "unlimited storage" and §8.4 provides "unlimited processing," but §8.4 is qualified by "the Documentation's fair-use limits on concurrent processing jobs per Drone Seat as in effect on the Order Form Effective Date." The Documentation is defined as "Licensor's then-current" materials (Agreement §1.1(e)), and Vaveir can update it. The fair-use limits are not specified in any document in the folder.

**Recommended fix.** Request a copy of the current Documentation's fair-use limits and confirm they are adequate for Preipoun's operational volumes (as discussed in the seasonal capacity review). Consider having the specific fair-use parameters (e.g., maximum concurrent jobs per Drone Seat) stated in the Order Form or a schedule, so they cannot be unilaterally reduced by a Documentation update.

---

### 14. Insurance: Preipoun's Own Coverage Minimums Are Unspecified

**Where:** Agreement §16.3 (second sentence).

**Issue.** Preipoun must maintain "commercial general liability insurance and aviation liability insurance covering its unmanned aircraft operations, each in amounts customary for operators of its size and type." There is no numerical minimum. "Customary" is subjective and could be disputed by Vaveir in the event of a loss.

Given the Side Letter's broad indemnity (new §10.2(c)), Preipoun's insurance needs to be robust. If a catastrophic spray incident occurs and Preipoun's insurance is deemed insufficient, Vaveir could argue Preipoun breached §16.3.

**Recommended fix.** Either (a) specify minimum limits in the Agreement (e.g., CGL $5M per occurrence / $10M aggregate; aviation liability $10M per occurrence), or (b) confirm with Preipoun's insurance broker that current limits are adequate for the full scope of the Side Letter indemnity and document that confirmation.

---

## Lower-Priority / Administrative Issues

### 15. DPA Security Contact Designation Deadline

**Where:** DPA §12.1; Kickoff Email §10.3(c).

**Issue.** Each party must designate a security contact in writing within 10 Business Days of the DPA Effective Date (March 2, 2026), i.e., by approximately March 16, 2026. The kickoff email confirms Lena Vosburgh will handle this and Desmond Okafor-Leith will send the designation before March 16. This appears to be on track but should be verified.

**Recommended fix.** Confirm the designation was sent by the deadline. If missed, document the cure to avoid a technical breach.

---

### 16. Vaveir's Project Lead Formal Designation

**Where:** Order Form §5.3; Kickoff Email §3.1.

**Issue.** Order Form §5.3 requires each party to designate its project lead "by written notice before the kickoff meeting." The kickoff email (March 4) states that Tobias Marchetti's "formal designation notice will reach you separately today." If the formal notice was not delivered before March 11, there is a technical non-compliance. This is minor but could be raised by Vaveir in a dispute over implementation responsibilities.

**Recommended fix.** Confirm that the formal written designation was received before March 11. If not, request retroactive confirmation.

---

### 17. Implementation Fee Delay Credit Mechanism Is Unclear

**Where:** Order Form §5.7.

**Issue.** If Go-Live is delayed for reasons attributable to Vaveir, Vaveir "shall credit Licensee five percent (5%) of the implementation fee for each full week of further delay, up to a maximum credit of fifty percent (50%)." The mechanism for applying the credit is not specified. Is it a reduction of the second installment? A credit against subscription fees? A cash refund?

**Recommended fix.** Clarify in the implementation plan (or by side letter) that delay credits are applied as a reduction of the second implementation installment (due on Go-Live Acceptance), with any excess credited against the next subscription invoice.

---

### 18. Publicity: Preipoun Should Decide Whether to Object to Customer List Inclusion

**Where:** Agreement §16.9.

**Issue.** Vaveir may list Preipoun by name as a customer "without logos or further description, unless Licensee notifies Licensor in writing that it objects." No objection has been documented in the folder.

**Recommended fix.** Confirm with Preipoun whether it objects. If it does, send written notice to Vaveir under §16.1. If it does not object, no action is needed, but the decision should be documented.

---

## Items I Cannot Resolve from the Documents

| # | Item | Reason |
|---|---|---|
| A | Whether Preipoun's existing Grower Customer agreements contain adequate data-processing authorization (Issue 4) | Preipoun's commercial contracts with growers are not in the folder |
| B | Whether Preipoun's current aviation liability and CGL insurance limits are adequate for the Side Letter indemnity (Issues 5, 14) | Preipoun's own insurance policies are not in the folder |
| C | The specific fair-use limits on concurrent processing jobs referenced in Order Form §8.4 (Issue 13) | The Documentation is not in the folder; it is a "then-current" Vaveir publication |
| D | The content of Preipoun's Travel and Expense Policy 2026 (referenced in Kickoff Email, attached by Lena Vosburgh) | The PDF attachment is not reproduced in the folder |
| E | Whether Vaveir's formal project lead designation notice was delivered before the March 11 kickoff (Issue 16) | The notice itself is not in the folder |
| F | Whether Preipoun's DPA security contact designation was delivered by March 16 (Issue 15) | The designation notice is not in the folder |
| G | The current state of the Module: whether it has been activated, the Module Activation Date, and whether any features have been changed during the Beta Period | No post-signing correspondence regarding Module activation is in the folder |

---

## Suggested Next Steps

1. **Immediately:** Send a draft amendment to Vaveir's General Counsel addressing Issues 1–4 (critical) and 5–9 (high priority). Package as a single markup of the Agreement, DPA, and Side Letter with a cover letter explaining the business context (aerial pesticide application using a beta product).
2. **Before Go-Live (April 13):** Complete the Grower Customer consent audit (Issue 4) and confirm insurance adequacy (Issues 5, 14).
3. **Before the 2026 Peak Season:** Confirm Module activation status, fair-use parameters, and that the seasonal capacity review has been documented (Issues 7, 13).
4. **Ongoing:** Calendar the DPA security contact confirmation, the first monthly SLS report (due ~May 11, 2026), and the first quarterly service review.