# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Dratouv Imaging Partners, LLC – Review of Fagen Medical Systems Supply Arrangement: Issues and Recommended Fixes

---

## 1. Conflict in the Definition of "Scheduled Maintenance" (Affects Downtime Calculations)

**Where:** Supply Agreement § 1.18 vs. Schedule 2, Service Levels § 1.3; governed by Supply Agreement § 2.3 (Order of Precedence).

**Issue:** The Agreement defines "Scheduled Maintenance" as any preventive maintenance, inspection, calibration, software update, upgrade, field modification or other service activity for which Supplier gives at least **24 hours' notice**. Schedule 2 § 1.3 defines it more restrictively as activity scheduled at least **10 Business Days** in advance, performed only **between 10:00 p.m. and 5:00 a.m. on a Sunday**, and not exceeding **8 hours per Covered System per calendar month**. Under § 2.3, the Agreement body (including Section 1 definitions) controls over the Schedules. The broader Agreement definition therefore governs.

**Why It Matters:** Scheduled Maintenance is excluded from Downtime (Schedule 2 § 2.2(b)). If the Agreement's 24-hour-notice definition controls, Supplier can take a system offline during business hours on any day with only 24 hours' notice, and that time will not count against the 97% uptime commitment or trigger service credits. For an outpatient imaging center that operates Monday through Saturday (Schedule 2 § 1.11), this could mean significant unremedied downtime.

**Recommended Fix:** Amend Schedule 2 § 1.3 to state that, for purposes of the Downtime calculation and the uptime commitment in Schedule 2, "Scheduled Maintenance" means only maintenance meeting the 10-Business-Day-notice, Sunday-window, and 8-hour-per-month limitations set out in that section. Alternatively, add a proviso to Agreement § 1.18 that the Schedule 2 definition applies for all service-level and downtime purposes.

---

## 2. Asymmetric Assignment Rights

**Where:** Supply Agreement § 18.1 (Customer) vs. § 18.2 (Supplier).

**Issue:** Customer may not assign without Supplier's prior written consent (§ 18.1), and any purported assignment is void. Supplier, by contrast, may assign "in whole or in part, to any person without Customer's consent" (§ 18.2), with only a 30-day-after-the-fact notice obligation.

**Why It Matters:** If Supplier sells its business, merges, or transfers the contract to a less-resourced affiliate or acquirer, Dratouv is bound to the new counterparty with no consent right and no termination trigger. Given that Dratouv's exclusivity obligation (Side Letter § 2.1) runs for the full 7-year Term, being locked into an unknown or less capable supplier is a material risk.

**Recommended Fix:** Amend § 18.2 to require Customer's prior written consent (not to be unreasonably withheld) for any assignment by Supplier, or at minimum give Customer a termination right (with pro-rata refund of prepaid amounts) if Supplier assigns to an entity that is not an Affiliate of Fagen Medizintechnik Holding GmbH or that does not assume the Parent Guaranty.

---

## 3. Parent Guaranty Governed by German Law with Exclusive Munich Jurisdiction

**Where:** Parent Guaranty § 9.1 (Governing Law) and § 9.2 (Jurisdiction).

**Issue:** The Guaranty is governed by German law and subject to the exclusive jurisdiction of the courts of Munich. The Supply Agreement itself is governed by New York law with exclusive New York County jurisdiction (Agreement § 20.1–20.2).

**Why It Matters:** If Dratouv needs to enforce the Guaranty (e.g., after Supplier's insolvency), it must litigate in Munich under German law, retain German counsel, and then enforce a German judgment in the jurisdiction where the Guarantor's assets are located. This adds significant cost, delay, and uncertainty compared to the New York forum available for claims against Supplier directly. The practical value of the Guaranty is diminished.

**Recommended Fix:** Negotiate a change to New York governing law and New York (or at least non-exclusive) jurisdiction for the Guaranty. If Fagen resists, at minimum seek: (a) a provision permitting Dratouv to bring an action in any jurisdiction where the Guarantor has assets or is subject to personal jurisdiction; and (b) an arbitration clause (e.g., ICC or AAA International) as a neutral forum.

---

## 4. Umbrella/Excess Insurance Does Not Layer Over Products, Professional, or Cyber Liability

**Where:** Supply Agreement § 15.1(g); Certificate of Insurance § 5.7 (Scheduled Underlying Insurance) and § 14.1 (Compliance Summary).

**Issue:** The Agreement requires umbrella/excess coverage "following form over the coverages in clauses (a), (e) and (f)" — i.e., Commercial General Liability, Commercial Automobile, and Workers' Compensation/Employer's Liability. It does **not** require the umbrella to follow Products Liability (§ 15.1(b)), Professional Liability (§ 15.1(c)), or Cyber Liability (§ 15.1(d)). The Certificate confirms the umbrella's scheduled underlying is only CGL, Auto, and Employer's Liability.

**Why It Matters:** A single product liability claim involving a defective MRI (e.g., patient injury from a magnet failure) or a professional liability claim (e.g., negligent installation causing system malfunction) could easily exceed the $5M primary limit. Without excess coverage, Dratouv's additional-insured protection stops at $5M. For a $14.28M equipment purchase serving patient populations in two states, this is a meaningful gap.

**Recommended Fix:** Amend § 15.1(g) to require the umbrella to follow form over all coverages in § 15.1(a) through (f), or at minimum add excess products liability and excess professional liability coverage of $10M or more. Request an updated certificate upon renewal.

---

## 5. Customer Indemnity in Order Form Lacks Carve-Out for Equipment Defects

**Where:** Order Form No. 1 § 7.1.

**Issue:** Customer indemnifies Supplier for all Losses from third-party claims "to the extent arising out of or relating to the operation of the Equipment by Customer Personnel." There is no carve-out for claims to the extent caused by a defect in the Equipment, Supplier's negligence, or a breach of Supplier's warranties.

**Why It Matters:** If a patient is injured by a malfunctioning CT scanner and the claim alleges both the equipment defect and that the technologist was operating the machine (which is inherent to its use), Supplier could invoke this indemnity to shift the entire claim to Dratouv. The indemnity is triggered by "operation," which is unavoidable — the equipment is only useful when operated.

**Recommended Fix:** Add a carve-out: "provided that Customer shall not be liable under this Section 7.1 to the extent the Losses arise from (a) any defect in the design, manufacture or labeling of the Equipment; (b) the negligence or willful misconduct of Supplier or its subcontractors; or (c) any breach of Supplier's warranties under Section 8 of the Agreement."

---

## 6. Exclusive Purchasing Obligation Is Broad and the Remedy Is Severe

**Where:** Pricing Side Letter § 2.1 (obligation) and § 2.5 (remedy); Supply Agreement § 1.12 (definition of "Imaging Equipment").

**Issue:** Dratouv must purchase **all** Imaging Equipment for each Customer Facility exclusively from Supplier during the 7-year Term. "Imaging Equipment" is defined broadly to include "ultrasound, digital radiography, mammography, nuclear medicine and PET, as well as MRI and CT, together with related consumables, coils, contrast injectors, workstations, Software and service" — but only as "designed, manufactured, distributed or serviced by Supplier or its Affiliates from time to time." If Supplier enters a new modality during the Term (e.g., launches a mammography line), Dratouv would be locked into buying it exclusively. If Dratouv breaches, Supplier may withdraw the 12–15% discount on all future Order Forms after a 60-day cure period (§ 2.5).

**Why It Matters:** The exclusivity could force Dratouv to purchase inferior or more expensive equipment in modalities where Supplier has no established track record, simply because Supplier entered the market. The remedy (loss of discount on all future orders) is a significant financial penalty for what may be a good-faith clinical decision to use a different vendor's equipment.

**Recommended Fix:** (a) Limit the exclusivity to MRI and CT systems and directly related consumables, coils and workstations, excluding other modalities unless Supplier has a commercially available product in that modality as of the date of the relevant Order Form; (b) add a materiality qualifier so that a single purchase from another vendor for a legitimate clinical reason (e.g., Supplier cannot meet the required specification) does not trigger the remedy; and (c) limit the remedy to the specific Order Form affected rather than all future orders.

---

## 7. Deemed Acceptance After Only 10 Business Days

**Where:** Supply Agreement § 7.4.

**Issue:** If Customer neither signs the acceptance certificate nor delivers a written notice identifying specific failures within **10 Business Days** after Supplier notifies that acceptance testing is complete, the unit is **deemed Accepted**. The Warranty Period then begins.

**Why It Matters:** Dratouv's acceptance criteria include ACR accreditation phantom testing, a radiation protection survey by its medical physicist, PACS/RIS connectivity, and evidence of operator training (Order Form § 6.2(a)–(d)). Any one of these may require scheduling with an external party (the medical physicist, the ACR). If Dratouv misses the 10-Business-Day window for a logistical reason, it loses the right to reject the unit and the warranty clock starts.

**Recommended Fix:** Extend the deemed-acceptance period to 20 Business Days, or provide that the period does not run while Dratouv is awaiting the availability of its medical physicist or an ACR-accredited testing resource, provided Dratouv has made a good-faith request.

---

## 8. 80% of Price Paid Before Acceptance; Security Interest Persists

**Where:** Supply Agreement § 5.2 (Payment Schedule); Order Form No. 1 § 4.1 (Milestones); Supply Agreement § 6.6 (Security Interest).

**Issue:** Dratouv pays 10% on execution and 70% on delivery — 80% total — before the unit is Accepted. Until the remaining 20% is paid (i.e., until Acceptance), Supplier holds a purchase-money security interest in the unit. If Acceptance is delayed or disputed, Dratouv has paid most of the price but does not yet have clear title.

**Why It Matters:** In a worst-case scenario (e.g., the unit fails acceptance three times and Dratouv rejects it under § 7.5(b)), Dratouv has already wired 80% of the price and must rely on a refund claim. If Supplier becomes insolvent in the interim, Dratouv's recovery is unsecured (the Parent Guaranty helps, but see Issue 3). The security interest also means Supplier could theoretically repossess the unit if a payment dispute arises over the 20% balance.

**Recommended Fix:** Reduce the delivery milestone to 50% and the Acceptance milestone to 40%, so that only 60% is paid before Acceptance. Alternatively, require Supplier to release the security interest upon delivery (title passes on delivery per § 6.4) and limit the security interest to the unpaid balance only.

---

## 9. Ambiguity in the Liability Cap for Order-Form Claims

**Where:** Supply Agreement § 14.1 (general cap) and § 14.3 (Order Forms).

**Issue:** Section 14.3 states: "Liability of either Party arising under or in connection with an Order Form shall be subject only to the limitation of liability, if any, as that Order Form states, and Section 14.1 shall not apply to such liability." Order Form No. 1 does not state any limitation of liability. The result is ambiguous: does § 14.3 mean (a) there is **no cap** on Order-Form-related claims (because the Order Form states none and § 14.1 is excluded), or (b) the cap is **zero** (because the Order Form states no limitation)?

**Why It Matters:** If interpretation (a) is correct, Dratouv has uncapped recovery for claims arising under Order Form No. 1 (e.g., failure to deliver, defective equipment, service failures) — which is favorable. If interpretation (b) is correct, Dratouv has no contractual recovery for Order-Form claims at all (outside the § 14.4 carve-outs) — which is catastrophic. The ambiguity cuts both ways but creates litigation risk.

**Recommended Fix:** Clarify § 14.3 to state: "If an Order Form does not specify a limitation of liability, the cap in Section 14.1 shall apply to claims arising under or in connection with that Order Form." This preserves the general 12-month-fees cap while eliminating the zero-cap reading.

---

## 10. Claims-Made Insurance and Extended Reporting Risk

**Where:** Certificate of Insurance § 5.3 (Professional Liability), § 5.4 (Cyber Liability), and § 11.2 (Extended Reporting).

**Issue:** The Professional Liability and Cyber Liability policies are claims-made. The current policy period is July 1, 2025 to July 1, 2026. The Agreement requires coverage for the Term (7 years from March 2026) plus 3 years thereafter (through approximately March 2036). Upon cancellation or non-renewal, the automatic extended reporting period is only **60 days**. An optional extended reporting period of up to 6 years is available but must be purchased by the Named Insured within 60 days after the policy period ends.

**Why It Matters:** If Supplier cancels, lets lapse, or is acquired and the new owner changes insurance, Dratouv's additional-insured protection for professional liability or cyber claims arising from acts before the cancellation could expire in 60 days. A claim made in year 5 of the Term for a service error in year 1 would be uncovered if the policy was not continuously renewed or if tail coverage was not purchased.

**Recommended Fix:** Add a covenant in the Agreement (or require as a condition of the insurance certificate) that Supplier shall maintain claims-made policies with a retroactive date no later than the original retroactive date for the full required period, and that upon any cancellation or non-renewal, Supplier shall purchase and maintain extended reporting (tail) coverage for at least 3 years at its own expense. Require evidence of tail coverage upon notice of cancellation.

---

## 11. Property-in-Transit Insurance Limit May Be Inadequate for Simultaneous Shipments

**Where:** Certificate of Insurance § 5.8; Supply Agreement § 6.5.

**Issue:** The inland marine transit and installation floater covers "full replacement value of the Named Insured's equipment, up to **$8,000,000**" per conveyance or location. The total equipment value under Order Form No. 1 is $14,280,000. While the staggered delivery schedule (Order Form § 5.2) means units are not all in transit simultaneously, if Supplier were to accelerate deliveries (e.g., after a delay), two or more high-value units could be in transit at the same time.

**Why It Matters:** A single MRI system costs $3,060,000 and a CT system $1,700,000. If two MRIs and a CT were in transit simultaneously (totaling $7,820,000), they would fit within the $8M limit. But if three MRIs were in transit ($9,180,000), the limit would be exceeded. Risk of loss remains with Supplier until Acceptance (§ 6.5), so any shortfall is Supplier's problem — but Dratouv's practical concern is delay and lack of a conforming replacement.

**Recommended Fix:** Request that the transit and installation floater limit be increased to at least $15,000,000 per conveyance or location, or that Supplier confirm in writing that no more than two units will ever be in transit simultaneously.

---

## 12. Downtime Exclusion for Customer's Own Network Failures

**Where:** Schedule 2, Service Levels § 7.1(f).

**Issue:** Downtime does not include periods during which a Covered System is Inoperable as a result of "a failure of Customer's network, picture archiving and communication system or other information systems not supplied by Supplier."

**Why It Matters:** Modern imaging systems are dependent on network connectivity to PACS, RIS, and modality worklists for clinical operation. If Dratouv's core switch fails, its PACS goes down, or a firewall rule blocks DICOM traffic, the imaging system may be technically "Inoperable" (it cannot send images to PACS, cannot receive worklists) even though the scanner hardware is fine. Under § 7.1(f), this would be excluded from Downtime, and no service credits would accrue.

**Recommended Fix:** Narrow § 7.1(f) to exclude only failures of Customer's network that are (a) not caused by Supplier's configuration of the Equipment's network interfaces, and (b) would not have been avoidable through the Remote Service Platform or Supplier's diagnostic tools. Alternatively, provide that if the Equipment can continue to acquire and store images locally (even if it cannot transmit to PACS), it is not "Inoperable" for uptime purposes, but if it cannot acquire images at all due to a network dependency, the exclusion does not apply.

---

## 13. Supplier May Use Non-PHI Equipment Performance Data to Improve Its Products

**Where:** Data Processing Addendum § 3.5.

**Issue:** Supplier may "collect and use machine-generated technical data from the Covered Systems, such as error codes, system logs, helium levels, magnet pressure, tube usage and component performance data, to perform the Services **and to improve the reliability and safety of its products**," provided the data does not include PHI.

**Why It Matters:** Dratouv's usage patterns, failure frequencies, and performance data could be used by Supplier to develop product improvements that it then sells to Dratouv's competitors. In a competitive outpatient imaging market, this could give competitors insight into Dratouv's operational profile (e.g., which sequences are most used, what failure rates Dratouv experiences, how heavily the equipment is used).

**Recommended Fix:** Add a restriction that Supplier shall not use Customer-specific performance data (even if de-identified) in a manner that would reveal Customer's identity, usage patterns, or operational profile to third parties, and shall aggregate such data with data from a minimum number of other customers before using it for product development.

---

## 14. Narrow Automatic-Renewal Opt-Out Window

**Where:** Supply Agreement § 3.2.

**Issue:** The Agreement renews automatically for successive terms equal to the Initial Term (7 years) unless either Party gives notice of non-renewal "no earlier than **210 days** and no later than **180 days** before the end of the then-current term." This creates a 30-day window during which notice must be given.

**Why It Matters:** If Dratouv's legal team misses the 180-to-210-day window (a 30-day period that falls roughly 6–7 months before the end of a 7-year term), it is locked into another 7-year term. Given the exclusivity obligation and the service fee commitments, an inadvertent renewal would be very costly.

**Recommended Fix:** Extend the window to "no earlier than 270 days and no later than 120 days before the end of the then-current term" (a 6-month window). Additionally, require Supplier to send Dratouv a written reminder of the upcoming renewal and the opt-out deadline at least 300 days before the end of the term.

---

## 15. Scheduled Maintenance Window Is Extremely Restrictive (If Schedule 2 Definition Applied)

**Where:** Schedule 2, Service Levels § 1.3(b)–(c).

**Issue:** If the Schedule 2 definition were to apply (see Issue 1), Scheduled Maintenance could only be performed between 10:00 p.m. and 5:00 a.m. on a Sunday (7 hours) and could not exceed 8 hours per Covered System per calendar month. Some MRI maintenance tasks (e.g., cold head replacement, major software upgrades, gradient coil service) can take longer than 7 hours.

**Why It Matters:** If a maintenance task cannot be completed within the Sunday window, it either overruns into Monday (counting as Downtime under § 2.4) or must be rescheduled, potentially leaving a known issue unaddressed. The 8-hour-per-month cap is also tight for systems that require frequent calibration or software updates.

**Recommended Fix:** If the Schedule 2 definition is preserved (per the fix in Issue 1), increase the permitted window to 8:00 p.m. to 6:00 a.m. (10 hours) and increase the monthly cap to 16 hours per Covered System. Add a provision that Supplier may perform longer maintenance outside the Sunday window with Customer's prior written consent, and that such consent-based maintenance is still excluded from Downtime.

---

## 16. No Customer Termination Right for Chronic Service Failure

**Where:** Schedule 2, Service Levels § 6 (Chronic Failure); Supply Agreement § 16 (Termination).

**Issue:** The Chronic Failure provisions (§ 6.1–6.3) give Dratouv the right to require a remediation plan and, upon a second Chronic Failure within 12 months, to require replacement of the system or subsystem. However, there is no express right to **terminate** the paid service period or the Agreement based on chronic service failure short of a "material breach" under § 16.1 (which requires a 30-day cure period).

**Why It Matters:** If a system is chronically unreliable but Supplier keeps delivering remediation plans and eventually replaces the subsystem, Dratouv may be stuck in a cycle of paid service for a system that never performs adequately. The replacement right in § 6.3 helps, but if the replacement also underperforms, Dratouv's only recourse is to argue material breach — a higher bar.

**Recommended Fix:** Add a provision in Schedule 2 § 6 that if a Covered System suffers three (3) Chronic Failures within any rolling 18-month period, Customer may terminate the paid service period for that Covered System (or the affected Order Form) by written notice, with a pro-rata refund of prepaid service fees, without constituting a breach by Customer.

---

## 17. Supplier's Remote Access Authorization Is Broad and Revocable Only With Consequences

**Where:** Order Form No. 1 § 8.7; Supply Agreement § 9.3; Schedule 2 § 7.1(e).

**Issue:** Dratouv has authorized Supplier to connect remotely to each Covered System via a site-to-site VPN. Dratouv may "suspend or revoke that authorization for any Covered System by written notice to Supplier, subject to Section 7.1(e) of Schedule 2." Section 7.1(e) provides that Downtime is excluded if it results from "Customer's suspension of that access without reasonable cause."

**Why It Matters:** If Dratouv revokes remote access for a legitimate security concern (e.g., after a cyber incident or a change in IT policy), and the system subsequently goes down, Supplier could argue the downtime is excluded under § 7.1(e) because Dratouv suspended access "without reasonable cause." This creates a chilling effect on Dratouv's ability to protect its own network.

**Recommended Fix:** Amend Schedule 2 § 7.1(e) to provide that Customer's suspension of remote access in response to a bona fide security concern, a direction from its CISO or IT department, or a regulatory requirement shall not be deemed "without reasonable cause." Alternatively, provide that if Customer suspends remote access, Supplier's On-Site Response Time obligations are unchanged (i.e., Supplier must still dispatch a field engineer within the applicable time).

---

## 18. Insurance Certificate Expiration and Renewal Obligations

**Where:** Certificate of Insurance § 5 (all policy periods end July 1, 2026); Supply Agreement § 15.3.

**Issue:** All policies evidenced by the current certificate expire on **July 1, 2026** — only about 4 months after the Effective Date (March 2, 2026). The Agreement requires Supplier to deliver a certificate "upon each renewal of the relevant policies" (§ 15.3). The Term runs for 7 years plus 3 years of post-Term coverage.

**Why It Matters:** Dratouv will need to track and verify renewal certificates annually (and for the 3-year tail period). If a renewal certificate is not delivered, or if coverage is reduced at renewal, Dratouv may not discover the gap until a claim is made. The 30-day cancellation notice requirement (§ 15.2) helps but is not a substitute for proactive monitoring.

**Recommended Fix:** Implement an internal compliance calendar to request and verify renewal certificates at least 30 days before each policy anniversary. Add a provision (or side letter commitment) that Supplier shall provide Dratouv with a draft of the renewal certificate 45 days before the renewal date so Dratouv can confirm continuity of coverage, retroactive dates, and limits before the renewal becomes effective.

---

## 19. No Express Right to Audit Service Credits or Uptime Data

**Where:** Schedule 2, Service Levels § 8.4 (Access to Data); Supply Agreement § 5.8 (Records and Audit).

**Issue:** Schedule 2 § 8.4 provides that "upon Customer's reasonable request, Supplier shall provide Customer with access to the underlying service logs, remote monitoring data and Service Request records." This is a right of access, not a right to audit with an independent party. The Agreement's audit right (§ 5.8) covers "prices invoiced, Services performed and service credits accrued" but requires 15 Business Days' notice and is limited to once per 12-month period.

**Why It Matters:** If Dratouv suspects Supplier is miscalculating uptime or inappropriately claiming downtime exclusions, it can request the raw data (§ 8.4) but cannot bring in an independent auditor to verify it without invoking the § 5.8 audit right (which is limited in frequency and scope). In a dispute over service credits, the burden is on Supplier to identify excluded periods (§ 7.3), but Dratouv still needs a practical mechanism to verify.

**Recommended Fix:** Expand § 8.4 to provide that Customer may, upon reasonable notice and no more than once per 12-month period (in addition to the § 5.8 audit right), engage an independent technical auditor (bound by confidentiality) to review the underlying service logs and remote monitoring data to verify the accuracy of the Monthly Service Reports.

---

## 20. Side Letter Survival Does Not Cover the Exclusivity Obligation

**Where:** Pricing Side Letter § 10.2 (Survival).

**Issue:** The survival clause lists Sections 1, 3.1, 3.3, 5, 8, 9, and 11 as surviving expiration or termination. Section 2 (Exclusive Purchasing) is **not** listed. This means the exclusivity obligation terminates with the Agreement.

**Why It Matters:** This is actually favorable to Dratouv — if the Agreement is terminated (for whatever reason), Dratouv is released from the exclusivity obligation. However, the omission may be inadvertent, and Supplier could argue that Section 2 survives "by its nature" or that the Term (which includes renewal terms) keeps Section 2 alive. The ambiguity creates risk in a termination scenario.

**Recommended Fix:** Confirm in a side letter or amendment that the Parties' intent is that Section 2 (Exclusive Purchasing) does **not** survive expiration or termination of the Agreement, and that upon termination Dratouv is free to purchase Imaging Equipment from any vendor. If Supplier insists on survival, limit it to the then-current term only (not renewal terms).

---

## Summary Table

| # | Issue | Document / Section | Severity |
|---|---|---|---|
| 1 | Scheduled Maintenance definition conflict | Agreement § 1.18; Schedule 2 § 1.3; § 2.3 | High |
| 2 | Asymmetric assignment rights | Agreement § 18.1–18.2 | High |
| 3 | Guaranty – German law / Munich jurisdiction | Parent Guaranty § 9.1–9.2 | High |
| 4 | No excess over Products / Professional / Cyber | Agreement § 15.1(g); Cert. § 5.7 | High |
| 5 | Customer indemnity – no defect carve-out | Order Form § 7.1 | High |
| 6 | Exclusivity – broad scope, severe remedy | Side Letter § 2.1, 2.5; Agreement § 1.12 | Medium-High |
| 7 | Deemed acceptance – 10 Business Days | Agreement § 7.4 | Medium |
| 8 | 80% paid before Acceptance; security interest | Agreement § 5.2, 6.6; Order Form § 4.1 | Medium |
| 9 | Liability cap ambiguity for Order Forms | Agreement § 14.3 | Medium-High |
| 10 | Claims-made insurance / tail coverage risk | Cert. § 5.3, 5.4, 11.2 | Medium |
| 11 | Transit insurance $8M cap | Cert. § 5.8 | Low-Medium |
| 12 | Downtime exclusion – Customer's network | Schedule 2 § 7.1(f) | Medium |
| 13 | Supplier use of performance data | DPA § 3.5 | Low-Medium |
| 14 | 30-day renewal opt-out window | Agreement § 3.2 | Medium |
| 15 | Sunday-only maintenance window (if applicable) | Schedule 2 § 1.3 | Medium |
| 16 | No termination right for chronic failure | Schedule 2 § 6; Agreement § 16 | Medium |
| 17 | Remote access revocation – "reasonable cause" | Order Form § 8.7; Schedule 2 § 7.1(e) | Medium |
| 18 | Insurance renewal tracking | Cert. § 5; Agreement § 15.3 | Low (process) |
| 19 | Limited audit right for service data | Schedule 2 § 8.4; Agreement § 5.8 | Low-Medium |
| 20 | Exclusivity survival ambiguity | Side Letter § 10.2 | Low (favorable if confirmed) |