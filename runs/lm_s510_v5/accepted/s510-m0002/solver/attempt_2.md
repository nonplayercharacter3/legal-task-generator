# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Vapax Dental Partners, LLC / Kamer Clinical Software, Inc. — Review of Transaction Documents; Identified Issues

---

## Summary

I have reviewed all ten documents in the matter folder. I identify twelve issues ranging from critical drafting conflicts that should be corrected before the client relies on the agreements, to practical gaps that Vapax should be aware of in managing the relationship. The two most urgent items are (1) a definition conflict in the Order Form that would make routine use of the software by billing and front-desk staff a material breach, and (2) a Side Letter amendment that narrows the defined term "Security Incident" in a way that likely removes backup and disaster-recovery environments from the liability-cap exclusion for data-breach damages.

---

## Issue 1 — "Authorized User" Definition in the Order Form Is Inconsistent with the Term Sheet and the License Agreement

**Where:** Order Form § 2.1; Term Sheet § 4.3; License Agreement § 1 (definition of "Authorized User") and § 3.2.

**The conflict.** The Order Form defines "Authorized User" as "an individual who is a dentist, dental hygienist or dental assistant, who holds a current state license, certification or registration required to practice in that capacity in the state in which the relevant Licensed Site is located, and who is employed by Customer at a Licensed Site" (Order Form § 2.1). The Term Sheet, by contrast, states that "Customer's users will include its dentists, hygienists and clinical assistants, together with front-desk, scheduling, central billing and administrative personnel, and Customer's outsourced revenue-cycle contractor" (Term Sheet § 4.3). The License Agreement uses the broadest definition: "any employee or contractor of Customer whom Customer authorizes to use the Software" (License Agreement § 1).

**Why it matters.** Under License Agreement § 17.3(b), the Order Form controls "with respect to the scope of the license, quantities and Fees, including … the number and categories of Authorized Users." The Order Form's narrow definition therefore governs. Because License Agreement § 3.2 provides that "[a]ny access to or use of the Software by a person who is not an Authorized User constitutes a material breach," every front-desk receptionist, scheduler, central-billing analyst, and revenue-cycle contractor who logs into the system would be using it in material breach. This is not a theoretical risk: the Billing module (claims submission, remittance posting, patient statements) and the Scheduling module are operated by exactly those non-clinical staff. In addition, License Agreement § 15.6 requires an annual written certification of "the number of Licensed Sites and Authorized Users then using the Software." If usage exceeds the Order Form quantities, Customer must "execute an amendment to the Order Form covering the additional quantities at the unit rates set out in the Order Form, prorated from the date the additional usage began." Under the narrow definition, the entire non-clinical workforce would be "additional usage" from day one, creating a recurring compliance and cost exposure.

**Recommended fix.** Amend Order Form § 2.1 to conform to the License Agreement's definition ("any employee or contractor of Customer whom Customer authorizes to use the Software") or, at minimum, to track the Term Sheet's description by adding front-desk, scheduling, billing, administrative personnel, and the outsourced revenue-cycle contractor. The per-site enterprise pricing in § 3.4 already contemplates unlimited users at each site (§ 2.2), so the commercial deal does not change.

---

## Issue 2 — Side Letter Narrows "Security Incident" to Exclude Backup and DR Environments

**Where:** Side Letter § 2.1 (replacing DPA § 1.1); DPA § 5.1; License Agreement § 7.6 and § 11.4(b); Subprocessor Notice Letter, Attachment 1 and § 3.3.

**The conflict.** Original DPA § 1.1 defined "Security Incident" as "any breach of security leading to unauthorized access to Customer Data processed by Licensor or any Subprocessor." Side Letter § 2.1 deletes and replaces that definition with: "any breach of security leading to the accidental or unlawful destruction, loss or alteration of, or unauthorized disclosure of or access to, Customer Data **within Licensor's production environment**." The Side Letter's stated rationale is terminological alignment with Kamer's internal security program and SOC 2 report (Side Letter § 2.2).

**Why it matters.** DPA § 5.1 expressly provides that the 48-hour notification obligation "applies whether the event occurs within systems operated by Licensor or within systems operated by any Subprocessor, **including any backup, storage or disaster recovery environment**." The Granitefield subprocessor will hold complete copies of all Customer Data (Subprocessor Notice Letter § 3.3) in Ohio and Arizona. If a breach occurs at Granitefield, the Side Letter's definition would not classify it as a "Security Incident" because it is not in "Licensor's production environment." The downstream consequence is severe: License Agreement § 11.4(b) excludes "damages arising from a Security Incident" from the liability cap in § 11.3. If a Granitefield breach is not a "Security Incident" under the Side Letter, those damages fall back under the cap (12 months of fees ≈ $684,000). For a multi-site dental operator holding PHI for thousands of patients, a $684,000 cap on a data-breach claim is inadequate. Additionally, License Agreement § 7.6 (Licensor's obligation to notify, investigate, contain and remediate "Security Incidents") would not be triggered for a backup-environment breach, even though DPA § 5.1's freestanding notification language would still apply. The result is an incoherent regime in which the DPA's operational notification duties survive but the License Agreement's financial and remedial obligations keyed to the defined term do not.

**Recommended fix.** Delete Side Letter § 2.1 in its entirety, or amend it to read: "…Customer Data processed by Licensor or any Subprocessor, including in production, backup, storage and disaster recovery environments." If Kamer insists on the broader enumeration of event types (destruction, loss, alteration), that can be accommodated without the geographic limitation to "production environment." As drafted, the Side Letter should not be countersigned.

---

## Issue 3 — Customer's Indemnity to Licensor Is Uncapped in Scope

**Where:** License Agreement § 10.2.

**The issue.** Section 10.2 requires Customer to "defend, indemnify and hold harmless" Licensor from "all third-party claims, suits and proceedings, and all resulting damages … arising out of or relating to use of the Software by Customer or any Authorized User, **regardless of the cause**." The phrase "regardless of the cause" means Customer must indemnify Licensor even where the underlying claim is caused by Licensor's own defective software, Licensor's negligent hosting, or a Licensor-side security failure. Compare § 10.1, under which Licensor's indemnity to Customer is limited to IP-infringement claims and is subject to three exclusions. The asymmetry is stark.

**Why it matters.** In a dental-practice context, a plausible scenario is: the Software misattributes a clinical chart to the wrong patient (a "Clinical Data Integrity Error" under the Quality Agreement § 1.2), the patient sues, and the patient also names Kamer. Under § 10.2, Vapax would owe Kamer a full defense and indemnity for that claim "regardless of the cause," even though the root cause was Kamer's software defect. Vapax's own remedy against Kamer would be a separate contract claim subject to the § 11.3 cap.

**Recommended fix.** Add a carve-out: Customer's indemnity in § 10.2 does not apply to the extent the claim arises from (a) Licensor's breach of this Agreement, (b) a defect in the Software or the Services, (c) a Security Incident for which Licensor is responsible, or (d) Licensor's gross negligence or willful misconduct. Alternatively, limit the indemnity to claims arising from Customer's "use of the Software in a manner not contemplated by the Documentation or Applicable Law."

---

## Issue 4 — Split Governing Law and Jurisdiction (Delaware vs. New York)

**Where:** License Agreement § 17.1 (Delaware / Wilmington); DPA §§ 11.1–11.2 (New York / New York County); Quality Agreement § 17.1 (incorporates License Agreement § 17.1, i.e., Delaware); Parent Guaranty §§ 13.1–13.2 (Delaware / Wilmington); Side Letter § 9.6 (incorporates License Agreement § 17.1, i.e., Delaware).

**Why it matters.** A single data-breach event will implicate both the DPA (notification, security measures, individual rights) and the License Agreement (liability cap, indemnification, termination). Under the current drafting, Vapax could be required to litigate the data-protection aspects in New York and the commercial aspects in Delaware. This increases cost, creates the risk of inconsistent rulings, and complicates the enforcement of the Parent Guaranty (Delaware) for obligations arising under the DPA (New York). License Agreement § 17.3(a) gives the DPA precedence "with respect to personal data matters," which helps allocate which law governs which issue, but does not eliminate the dual-forum risk.

**Recommended fix.** Conform DPA §§ 11.1–11.2 to Delaware law and Wilmington jurisdiction, consistent with every other document in the suite. If Kamer's position is that New York law is required for its HIPAA business-associate compliance posture, at minimum add a provision that the Parties will seek to consolidate related actions or that a judgment in one forum is conclusive in the other.

---

## Issue 5 — Parent Guaranty Is Subject to the License Agreement's Liability Cap

**Where:** Parent Guaranty § 2.5; License Agreement §§ 11.3–11.4.

**The issue.** Guaranty § 2.5 provides that "The Guarantor's liability under this Guaranty is coextensive with Licensor's liability under the Agreement" and that the Guarantor "may assert against Customer any defense to the Guaranteed Obligations that Licensor could assert under the terms of the Agreement." The License Agreement caps Licensor's aggregate liability at 12 months of fees (~$684,000) under § 11.3, with exclusions in § 11.4. The Guarantor can therefore raise the cap as a defense, meaning the Guaranty does not provide uncapped recourse.

**Why it matters.** Vapax negotiated the Parent Guaranty (Term Sheet § 10; License Agreement § 16.1) as credit support for Kamer Clinical Software, Inc., a subsidiary. The practical value of the Guaranty is to reach Kamer Holdings' balance sheet if the subsidiary cannot pay. But if the Guarantor can invoke the same $684,000 cap, the Guaranty adds little beyond what Vapax already has against the subsidiary, except in the narrower set of scenarios where the subsidiary is judgment-proof but the parent is not. For the excluded categories in § 11.4 (indemnification, Security Incident damages, gross negligence, confidentiality breach), the Guaranty is fully effective. For everything else, it is capped.

**Recommended fix.** Add a sentence to Guaranty § 2.5: "Notwithstanding the foregoing, the Guarantor may not assert the limitation of liability in Section 11.3 of the License Agreement as a defense to a demand under this Guaranty." Alternatively, negotiate a higher cap (e.g., 2× or 3× annual fees) in § 11.3, which would automatically raise the ceiling on the Guaranty.

---

## Issue 6 — No Financial Remedy Tied to Support and Resolution-Target Failures

**Where:** Quality Agreement § 9.4 (targets), § 9.7 (escalation), § 13.3 (performance improvement plan); License Agreement § 4.4 (service credits for availability only), § 4.5 (support hours).

**The gap.** The Quality Agreement sets specific response, workaround and resolution targets for each severity level. For Severity 1, the resolution target is 2 calendar days; for Severity 2, 10 Business Days. If Kamer misses these targets, the consequences are: (a) automatic escalation to Kamer's VP of Customer Support and then CTO (Quality Agreement § 9.7); (b) a performance improvement plan if more than 10% of Sev 1/2 targets are missed in a quarter (Quality Agreement § 13.3); and (c) the general termination right for material breach after a 30-day cure period (License Agreement § 13.3). There are no service credits, fee reductions, or other financial penalties for missing support targets. The only service-credit mechanism (License Agreement § 4.4) applies exclusively to the 99.9% availability commitment.

**Why it matters.** A dental practice cannot operate if the charting or billing module is degraded for days. The current regime gives Vapax escalation and a quarterly improvement plan but no immediate economic leverage. If Kamer chronically misses Sev 2 resolution targets (10 Business Days is already generous for a claim-submission failure), Vapax's only meaningful remedy is to wait for a pattern of material breach.

**Recommended fix.** Add a provision to the Quality Agreement (or the License Agreement) providing that if Licensor misses the Resolution target for a Severity 1 Error, Customer is entitled to a service credit of [X]% of the monthly subscription fee for each day beyond the target, up to a maximum of [Y]%. Alternatively, provide that three missed Sev 1 Resolution targets in any rolling six-month period constitute a material breach terminable without cure period.

---

## Issue 7 — Cyber Insurance: Claims-Made Structure, 8-Hour BI Waiting Period, and No Additional-Insured Status

**Where:** Certificate of Insurance §§ 5.2, 5.7, 5.8, 8.1; Schedule A.

**Observations.**
- Both the Technology E&O and Cyber Liability policies are claims-made. The Cyber retroactive date is February 1, 2018 (Cert. § 5.8(i)); the Tech E&O retroactive date is February 1, 2016 (Cert. § 5.7(a)). Claims must be made and reported during the policy period (or an extended reporting period) to be covered.
- The Cyber policy has an 8-hour waiting period for business-intentional losses (Cert. § 5.8(ii)). For a multi-site operator, 8 hours of lost billing and scheduling capability across 41 clinics is a significant revenue loss that falls outside coverage.
- Vapax is an additional insured under the CGL, Auto, and Umbrella policies but **not** under the Tech E&O or Cyber policies (Cert. § 5.2, "Addl Insd" column shows "N" for both). This is typical for claims-made professional-liability forms, but it means Vapax cannot look directly to the cyber policy for its own first-party losses (e.g., its own notification costs, lost revenue). Its recovery depends on Kamer's contractual indemnification and the Parent Guaranty.
- The $250,000 self-insured retention on both the Tech E&O and Cyber policies (Cert. §§ 5.7(b), 5.8(ii)) means the first $250,000 of any claim is Kamer's, not the insurer's.

**Why it matters.** If a major breach occurs, Vapax's practical recovery path is: (1) Kamer's indemnification under the License Agreement (uncapped for Security Incidents under § 11.4(b), *if* the Side Letter issue in Issue 2 is fixed); (2) the Parent Guaranty (subject to the cap issue in Issue 5); and (3) Kamer's insurance (subject to retentions, waiting periods, and claims-made timing). Vapax has no direct right under the insurance policies.

**Recommended fix.** (a) Confirm that the extended reporting period option (36 months, Cert. §§ 5.7(e), 5.8(v)) will be exercised if the policies are non-renewed at the end of the Term. (b) Consider requesting that Kamer maintain the cyber policy with a retroactive date no later than the Effective Date (already satisfied) and that the policy not be cancelled during the Term without 30 days' notice (already provided by the 30-day cancellation notice endorsement, Cert. § 9.1). (c) The 8-hour BI waiting period is a Kamer-side issue; Vapax's exposure is addressed through the service-credit and availability provisions, but the gap between 8 hours of BI (uninsured) and the 99.9% monthly availability commitment (which permits up to ~43 minutes of downtime per month) should be noted in the client's risk register.

---

## Issue 8 — Annual License Verification Creates a Recurring Compliance Trap

**Where:** License Agreement § 15.6; Order Form § 2.1 (narrow "Authorized User" definition); Order Form § 2.5.

**The issue.** Section 15.6 entitles Licensor to request, once per contract year, a written certification from a Customer officer confirming "the number of Licensed Sites and Authorized Users then using the Software." If the certification "shows usage beyond the quantities set out in the Order Form," Customer must execute an amendment "at the unit rates set out in the Order Form, prorated from the date the additional usage began." Order Form § 2.5 confirms that the verification "will be measured against the Licensed Sites listed in Order Form Annex A and the Authorized Users described in this Section 2."

**Why it matters.** If Issue 1 is not fixed, the annual certification will show that all non-clinical users (receptionists, schedulers, billers, the revenue-cycle contractor) are "using the Software" but are not "Authorized Users" under the Order Form. Licensor could treat this as usage beyond the Order Form quantities and demand a paid amendment retroactive to the date the additional usage "began" (potentially the Effective Date). Even if the parties informally accept that these users are covered, the contractual language gives Licensor leverage in any future fee negotiation.

**Recommended fix.** Resolve Issue 1 first. Additionally, consider adding to § 15.6 a sentence stating that the verification is limited to Licensed Sites and that the per-site enterprise fee covers all Authorized Users at each Licensed Site without per-user metering, consistent with Order Form § 2.2.

---

## Issue 9 — DPA Deletion Timing for Backup Data (Up to 90 Days Post-Confirmation)

**Where:** DPA § 9.2; Subprocessor Notice Letter, Attachment 1 (backup retention cycle).

**The provision.** After Customer confirms receipt of a complete export, Licensor must destroy Customer Data "within sixty (60) days." For backup media, destruction is permitted "no later than the expiry of the applicable backup rotation cycle, which shall not exceed ninety (90) days." Granitefield's backup rotation cycle is stated as "not exceeding ninety (90) days" (Attachment 1).

**Why it matters.** In a contested termination or a security-sensitive transition (e.g., Kamer is being acquired by a competitor, or there is a dispute over fees), Vapax's patient data could remain in a third-party backup vault for up to 90 days after Vapax confirms it has its own copy. During that window, the data is subject to the DPA's protections, but Vapax has limited practical ability to monitor compliance at Granitefield.

**Recommended fix.** This is a standard provision and the 90-day outer limit is reasonable for backup rotation. However, if Vapax is terminating for cause (e.g., a Security Incident), consider negotiating a shorter backup-deletion window (e.g., 30 days) or requiring that backup copies be encrypted with Vapax-held keys so that Kamer/Granitefield cannot access the data even during the rotation period. The Subprocessor Notice Letter confirms that "keys held in Licensor's key management service, not by Granitefield" (Attachment 1), so this is partially addressed: Granitefield cannot decrypt without Licensor's keys. The residual risk is that Licensor itself retains key access during the 90-day window.

---

## Issue 10 — Subprocessor Notification Chain Compresses Licensor's Response Time

**Where:** DPA § 5.1; Subprocessor Notice Letter § 5.1(e).

**The mechanics.** DPA § 5.1 requires Licensor to notify Customer "within forty-eight (48) hours after becoming aware" of a Security Incident and states that "Licensor shall be treated as aware of an event at a Subprocessor when that Subprocessor becomes aware of it." The Granitefield BAA requires Granitefield to notify Licensor "within twenty-four (24) hours after becoming aware" (Subprocessor Notice Letter § 5.1(e)).

**Why it matters.** Because the 48-hour clock starts when Granitefield becomes aware (not when Licensor receives notice), if Granitefield uses the full 24 hours to notify Licensor, Licensor has only 24 hours to assess the event, prepare the content required by DPA § 5.2 (nature, categories, approximate number of individuals, systems involved, measures taken, point of contact), and deliver notice to Vapax. For a complex incident involving all categories of PHI across 41 clinics, 24 hours to prepare a meaningful notification is tight. This is not a drafting error per se, but it is a practical risk that Vapax should understand: the quality of the initial 48-hour notice may be limited, with supplementation to follow (DPA § 5.2 permits supplementation "as further information becomes available").

**Recommended fix.** No contractual change needed, but Vapax's incident-response plan should assume that the initial notice from Kamer may be incomplete and that the root-cause analysis will arrive 30 days after containment (DPA § 5.3). Vapax should also confirm that its Privacy Officer (privacy@vapaxdental.com) is reachable 24/7, since DPA § 12.3 requires telephone notice for Security Incidents.

---

## Issue 11 — Implementation Timeline Is Aggressive for 41 Sites

**Where:** Order Form § 4.2 (max 6 sites per week), § 4.3 (12-month target); Order Form Annex B (pilot go-live within 105 days); Side Letter § 3.1 (Implementation Lead at 75% capacity); Side Letter § 3.5 (regional waves).

**The math.** 41 sites at a maximum of 6 per week = minimum 7 weeks of go-live activity. But each site requires: data migration, reconciliation, 15 Business Days of acceptance testing (License Agreement § 5.4), and go-live support. The pilot (Site 001) is targeted for 105 days after the Effective Date (Annex B). The final site is targeted for 12 months after implementation-plan approval (Order Form § 4.3; Annex B). The implementation plan itself is due within 30 days of the Effective Date (License Agreement § 5.2).

**Why it matters.** If any wave slips, the 12-month target compresses. The Side Letter commits Rachel Amundsen at 75% capacity "until go-live has occurred at all Licensed Sites" (Side Letter § 3.1), but does not commit additional implementation specialists beyond the one on-site per go-live week (Side Letter § 3.5; Order Form § 4.5). If two waves overlap or a site fails acceptance and requires rework, staffing could become a bottleneck. The Order Form's per-site implementation fee is invoiced on acceptance (§ 3.6(b)), so Vapax does not pay for a site until it passes—this is protective—but it also means Kamer has less financial incentive to rush a troubled site.

**Recommended fix.** No contractual change required, but Vapax should: (a) ensure the implementation plan (due within 30 days) includes explicit staffing commitments per wave; (b) track acceptance-test results weekly through the steering committee (Side Letter § 6.2); and (c) be prepared to invoke the three-strike termination right (License Agreement § 5.4) for any site that repeatedly fails, to avoid an open-ended implementation tail.

---

## Issue 12 — Side Letter Confidentiality May Limit Vapax's Ability to Share Terms with Its Own Board or Lenders

**Where:** Side Letter § 8.1; License Agreement § 8.1 (Confidential Information includes "the terms of this Agreement").

**The issue.** Side Letter § 8.1 provides that "The existence and terms of this Side Letter are Confidential Information of each Party under Section 8 of the License Agreement." Section 8.3(b) of the License Agreement permits disclosure to "employees, contractors, auditors and professional advisors who need to know the information for those purposes and who are bound by confidentiality obligations at least as protective as those in this Section 8." Side Letter § 8.2 adds permitted disclosures to Affiliates, Kamer Holdings (as guarantor), and assignees.

**Why it matters.** The Side Letter contains commercially significant terms (additional training at no charge, named implementation personnel, executive sponsorship, product advisory council access). If Vapax's board of managers, its lenders (if it has debt covenants requiring disclosure of material contracts), or its prospective acquirors need to see the full economic terms of the Kamer relationship, the confidentiality restriction could be an obstacle. The "professional advisors" carve-out in § 8.3(b) should cover outside counsel and auditors, but may not comfortably extend to board members or lenders.

**Recommended fix.** Add to Side Letter § 8.2 a permitted disclosure to "Customer's board of managers, lenders and prospective acquirors who are bound by confidentiality obligations." Alternatively, confirm that the existing "professional advisors" language in License Agreement § 8.3(b) is broad enough to cover these recipients under Vapax's interpretation.

---

## Additional Observations (Lower Priority)

| # | Item | Where | Comment |
|---|---|---|---|
| A | DPA § 5.5 (Unsuccessful Attempts) | DPA p. 3 | Standard provision; Vapax will not receive individual alerts for port scans or failed logins. No action needed, but Vapax's security team should be aware. |
| B | Quality Agreement § 16.2 (Survival) | Quality Agreement p. 6 | Only §§ 11 and 17 and open root-cause analyses survive. If Vapax discovers a quality defect during the Transition Period that was not reported before termination, the Quality Agreement's remedies may not be available. Consider adding § 9 (Error Classification) to the survival list. |
| C | License Agreement § 14.6 (Survival) | License Agreement p. 7 | Surviving sections include § 12.1 "for the post-termination period stated there" (2 years). Insurance obligations thus survive 2 years post-termination. This is consistent with the Certificate of Insurance § 6.4. No issue. |
| D | NDA § 5.4 | NDA p. 2 | Confirms that PHI processing post-signing is governed by the DPA. Now satisfied. The NDA's confidentiality obligations continue independently for information disclosed during diligence. |
| E | Parent Guaranty § 7.1 (Financial Reporting) | Guaranty p. 3 | Kamer Holdings must deliver annual audited and quarterly unaudited financials. If Kamer Holdings files publicly with the SEC, filing satisfies the obligation. Vapax should calendar the first annual delivery (within 120 days after FYE, i.e., by ~April 30, 2027 for FY2026). |

---

## Recommended Next Steps

1. **Before Vapax countersigns the Side Letter:** Require deletion or amendment of Side Letter § 2.1 (Issue 2). Do not accept the narrowed "Security Incident" definition.
2. **Before go-live at the first site:** Amend Order Form § 2.1 to fix the "Authorized User" definition (Issue 1). This is a condition to avoiding a day-one material breach.
3. **In the next amendment cycle (or via a side letter):** Address the Customer indemnity scope (Issue 3), the Guaranty cap interaction (Issue 5), and the support-target remedy gap (Issue 6).
4. **Operationally:** Calendar the annual license verification (Issue 8), the Subprocessor objection deadline (December 20, 2026, if the November 20 notice was received on time), the first quarterly governance meeting, and the implementation-plan deadline (30 days from Effective Date = April 1, 2026).
5. **Insurance:** Confirm with Kamer that the extended reporting period will be elected if the claims-made policies are not renewed at the end of the Term (Issue 7).

---

*Prepared from the ten documents listed in the matter folder. All section references are to the executed or near-executed versions in the folder.*