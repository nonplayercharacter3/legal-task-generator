# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Trasur Thermal Operations, LLC – Review of FlowMind Software License Agreement Package

---

## Summary

I have reviewed all six documents in the matter folder: the Software License Agreement (including Exhibits A and B), the Service Level Schedule, the Data Processing Addendum (including Annexes 1–3), the non-binding Term Sheet, Mabind's insurance certificate and broker cover letter, and Trasur's site access and EHS letter. I identify twelve issues below, ordered by significance. The three most urgent are: (1) the exclusivity clause in the Agreement is materially broader than what the Term Sheet negotiated; (2) the DPA caps data-protection liability, overriding the Agreement's carve-out, which could leave Trasur significantly under-recovered in a breach scenario; and (3) the Kestrune sub-processor dispute is unresolved and carries a termination trigger that is approaching its deadline.

---

## Issue 1: Exclusivity Scope Is Materially Broader Than the Term Sheet

**Where:**
- Term Sheet §5.1–5.2 (January 16, 2026): Exclusivity limited to "CDU control only" and "at the Ashburn Campus."
- Agreement §2.5 (March 2, 2026): "Licensee shall not, and shall cause its Affiliates not to, license, develop or deploy any cooling-control or thermal-management software from or with any person other than Licensor at any Covered Facility."
- SLA §1.2: "Covered Facility" means "each data center, cooling plant or other facility, wherever located, that is owned, leased or operated by Licensee or any of its Affiliates and at which the Software, or any component of it, is installed, accessed or used."

**Why it matters:**
The Term Sheet scoped exclusivity to CDU supervisory control at a single site. The executed Agreement expands it in three dimensions: (a) the software category widens from "CDU control" to "any cooling-control or thermal-management software" (which could encompass chiller plant optimization, BMS integration tools, or even predictive maintenance platforms); (b) the geographic scope widens from "the Ashburn Campus" to "any Covered Facility" (potentially every data center, cooling plant, or facility owned, leased, or operated by Trasur or any Affiliate, anywhere); and (c) the prohibited activity widens from "license or deploy" to "license, develop or deploy." During the three-year Initial Term, Trasur and its Affiliates could be locked out of using or even developing competing thermal-management tools at any of their facilities, not just Ashburn.

**Recommended fix:**
Negotiate an amendment to §2.5 to conform to the Term Sheet: limit exclusivity to "CDU supervisory control software" and to "the Licensed Sites" (as defined in Exhibit A), and delete "develop" and the Affiliate restriction unless Mabind provides a corresponding concession. If Mabind resists, at minimum narrow "Covered Facility" in this context to "Licensed Site" and limit the software category to "CDU control software of the type provided by the FlowMind CDU Control module."

---

## Issue 2: DPA Caps Data-Protection Liability, Overriding the Agreement's Carve-Out

**Where:**
- Agreement §11.1: Liability cap = fees paid or payable in the 12 months preceding the claim (approximately $1,840,000).
- Agreement §11.3(b): The cap does **not** apply to "a party's breach of its Data Protection Obligations."
- DPA §10.1: "Each party's total aggregate liability arising out of or in connection with this Addendum... shall not exceed the amount set out in Section 11.1 of the Agreement."
- Agreement §16.2(a): "With respect to the processing of Personal Data or liability therefor, the DPA shall prevail."

**Why it matters:**
The order-of-precedence clause in §16.2(a) gives the DPA control over data-protection liability. DPA §10.1 expressly caps that liability at the §11.1 amount (~$1.84M). This overrides the Agreement's §11.3(b) carve-out, which was presumably negotiated to leave data-protection breaches uncapped. The practical effect: if a Security Incident exposes the badge-access records, credentials, shift data, and employee identifiers of Trasur's technicians, contractors, and visitors (all categories listed in DPA Annex 1, §5–6), Trasur's recovery from Mabind is capped at roughly $1.84M. Regulatory fines under the Virginia CDPA, individual employee claims, notification costs, and forensic investigation could easily exceed that amount.

**Recommended fix:**
Amend DPA §10.1 to add an exception: "Notwithstanding the foregoing, the limitation in this Section 10.1 does not apply to Licensor's breach of its obligations under Sections 6 (Security), 7 (Security Incidents), or 9.3–9.4 (Sub-processor contracts and responsibility), or to Licensor's gross negligence or wilful misconduct." Alternatively, raise the DPA cap to a multiple of the Agreement cap (e.g., 3× or 5×) for data-protection breaches specifically.

---

## Issue 3: Kestrune Sub-Processor Dispute Is Unresolved and a Termination Trigger Is Approaching

**Where:**
- Agreement §9.4: If Licensee objects to a new Sub-processor within 15 days, the parties discuss in good faith for 30 days. If unresolved and Licensor does not withdraw the Sub-processor, Licensee may terminate as to affected Licensed Sites.
- DPA Recital C: Mabind notified Trasur on April 1, 2026 of its intention to engage Kestrune. Trasur objected by letter dated May 4, 2026. The DPA was executed May 18, 2026 "without prejudice to that objection."
- DPA Annex 3: Kestrune listed with status "Disputed; not approved by Licensee."

**Why it matters:**
The 30-day good-faith discussion period ran from May 4 and would have expired around June 3, 2026. If the parties have not resolved the objection and Mabind has not withdrawn Kestrune, Trasur now holds a termination right under §9.4. However, exercising it would terminate the Agreement as to the Ashburn Campus (the only Licensed Site), which is likely not desirable mid-implementation. Conversely, if Trasur does nothing, Kestrune may be treated as "deemed approved" under the first sentence of §9.4 ("Any new Sub-processor to which Licensee does not object in writing within that period shall be deemed approved")—though Trasur did object within the period, so deemed approval should not apply. The ambiguity is whether the objection remains effective after the 30-day discussion lapsed without resolution.

**Recommended fix:**
Immediately confirm in writing to Mabind that Trasur's objection to Kestrune remains in effect and that the parties are still within the good-faith discussion contemplated by §9.4. Request a call within 10 business days to resolve the dispute. If Mabind insists on using Kestrune and the parties cannot agree, evaluate whether the termination right is viable or whether a negotiated compromise (e.g., Kestrune handles only non-critical workloads, with Corvanta remaining primary) is preferable. Document the resolution in an amendment to DPA Annex 3.

---

## Issue 4: Licensee Indemnity for Thermal Events Is Overly Broad

**Where:**
- Agreement §10.3: "Licensee shall defend Licensor... against any Third-Party Claim, including any claim by a colocation tenant or customer of Licensee, arising out of or relating to any Thermal Event at a Licensed Site. Licensee shall indemnify them against all Losses arising from any such Third-Party Claim, except to the extent caused by Licensor's gross negligence or wilful misconduct."

**Why it matters:**
A "Thermal Event" is defined broadly in §1.1 to include any temperature excursion, loss of cooling capacity, coolant leak, or "any other failure or interruption of cooling." Because the Software controls the cooling plant, many Thermal Events will be at least partially software-related. Yet Trasur must indemnify Mabind against tenant claims unless Mabind's conduct rises to gross negligence or wilful misconduct—an extremely high bar. Ordinary negligence (a software bug, a misconfigured setpoint, a failed update) would not trigger the exception. In a colocation environment where tenants have strict SLAs with liquidated damages, a single Thermal Event could generate tenant claims well into the millions, and Trasur would bear the cost of defending and indemnifying Mabind.

**Recommended fix:**
Amend §10.3 to expand the exception from "gross negligence or wilful misconduct" to "negligence, gross negligence or wilful misconduct." Alternatively, add a carve-out: "This Section 10.3 does not apply to the extent the Thermal Event was caused by or contributed to by a failure of the Software to perform in accordance with the Documentation, an Error, or a Security Incident." At minimum, cap Trasur's indemnification obligation under §10.3 at a stated dollar amount or tie it to the liability cap in §11.1.

---

## Issue 5: Service Credits Count Toward the Liability Cap

**Where:**
- Agreement §11.4: "Service credits issued under the Service Level Schedule count toward the cap in Section 11.1."
- SLA §8.4: Monthly maximum service credits = 35% of Monthly Fee.
- Agreement §11.1: Cap = fees paid or payable in the 12 months preceding the claim (~$1,840,000).

**Why it matters:**
If the Software experiences chronic performance issues and Trasur collects the maximum service credits each month (35% × $153,333 ≈ $53,667/month ≈ $644,000/year), those credits reduce the available cap for any subsequent damages claim. In a scenario where the Software fails repeatedly and then causes a major Thermal Event, Trasur's recovery for the Thermal Event damages would be reduced by the credits already received. The combined effect could leave Trasur with less than $1.2M of headroom under the cap for a serious incident.

**Recommended fix:**
Amend §11.4 to provide that service credits do **not** count toward the cap in §11.1. Service credits are a price adjustment for reduced service quality (as SLA §8.7 acknowledges); they should not erode the cap available for consequential losses from the same or related failures. If Mabind resists, at minimum provide that service credits issued for the same Measurement Period in which the cap-triggering event occurs do not count toward the cap.

---

## Issue 6: Assignment Clause Is Asymmetric

**Where:**
- Agreement §15.1: Licensee may not assign "whether voluntarily, by operation of law, merger, change of control or otherwise" without Licensor's prior written consent.
- Agreement §15.2: Licensor may assign "without the consent of Licensee, to any Affiliate or to any successor to all or any part of its business."
- Term Sheet §18.1: "The Parties would address assignment and change of control in the Definitive Agreement." (No specific terms agreed.)

**Why it matters:**
If Trasur is acquired by a data center operator or infrastructure fund (a realistic scenario), the acquisition would constitute a change of control requiring Mabind's consent to assign the Agreement. Mabind could withhold consent or demand a fee. Conversely, if Mabind is acquired by a competitor or a financially weaker entity, it can assign the Agreement freely, and Trasur would be locked into a three-year term (plus renewals) with a new vendor it did not choose, controlling its critical cooling infrastructure.

**Recommended fix:**
Amend §15.1 to permit assignment by Licensee to an Affiliate or to a successor in a merger or sale of all or substantially all of its assets, without Licensor's consent (notice only). Amend §15.2 to require Licensee's prior written consent (not to be unreasonably withheld) for any assignment by Licensor to a successor that is not an Affiliate, or that is a direct competitor of Licensee. Add a termination right for Licensee if Licensor assigns to a successor without consent.

---

## Issue 7: Aggregated Data Third-Party Disclosure Right Was Not in the Term Sheet

**Where:**
- Term Sheet §10.3: "Mabind may use aggregated and de-identified telemetry to improve FlowMind, provided that the data contains no personal data and cannot identify Trasur, any Trasur site or any Trasur tenant." (Use only; no disclosure right stated.)
- Agreement §6.4: Licensor may create Aggregated Data and "use it to improve the Software." Additionally: "Licensor shall not sell Aggregated Data or disclose it to any third party, other than in a form combined with data from at least five (5) other unrelated licensees."

**Why it matters:**
The Agreement grants Mabind a right to disclose Aggregated Data to third parties once it has combined data from five other licensees. While the data must be de-identified and not name Trasur, thermal and operational data from a data center cooling plant in the Ashburn/Loudoun County market is commercially sensitive: it reveals capacity, efficiency curves, peak loads, and operational patterns. A competitor or potential acquirer of Trasur could infer sensitive information from "de-identified" data if the geographic market is small (there are limited large colocation campuses in that corridor). The five-licensee threshold is low.

**Recommended fix:**
Amend §6.4 to delete the third-party disclosure right entirely, or raise the threshold to a number of licensees that would make re-identification by geographic inference impractical (e.g., 25 or more, spanning multiple metropolitan areas). Add a requirement that any third-party disclosure be subject to a confidentiality agreement and that the recipient use the data solely for benchmarking purposes.

---

## Issue 8: "Covered Facility" Definition Is Overbroad for Service Level Purposes

**Where:**
- SLA §1.2: "Covered Facility" means "each data center, cooling plant or other facility, wherever located, that is owned, leased or operated by Licensee or any of its Affiliates and at which the Software, or any component of it, is installed, accessed or used."
- SLA §2.1: Service Levels apply to "each Covered Facility."
- SLA §3.3: Availability is calculated "separately for each Covered Facility."

**Why it matters:**
The phrase "accessed or used" is doing significant work. The FlowMind Analytics Portal is a hosted web application accessible "from any location" (Agreement §2.1(b)). If a Trasur engineer opens the portal from a laptop at a different Trasur data center, or from home, one could argue that location is a "Covered Facility" where the Software is "accessed." This would subject that location to the 99.9% Hosted Platform availability target and generate service credits calculated on a per-facility fee allocation (SLA §8.3) that has not been agreed. More practically, the broad definition creates uncertainty about where the Service Levels apply and could lead to disputes about whether a particular outage affects a "Covered Facility."

**Recommended fix:**
Amend SLA §1.2 to limit "Covered Facility" to "Licensed Sites" (as defined in the Agreement and Exhibit A) or to facilities where the On-Premises Components are physically installed. Delete "accessed or used" or replace with "at which the On-Premises Components are installed." This aligns the SLA with the license grant in Agreement §2.1(a), which is limited to Licensed Sites.

---

## Issue 9: Claims-Made Cyber Insurance Creates Long-Term Continuity Risk

**Where:**
- Agreement §12.1: Insurance must be maintained "during the Term and for two (2) years afterward."
- Agreement §5.1: Initial Term = 3 years (through March 2, 2029). With the 2-year tail, coverage is needed through March 2, 2031.
- Cover letter §6.1: Technology E&O policy is claims-made and reported.
- Cover letter §6.5: "Mabind has told us that it intends to renew the policy each year, keeping the January 1, 2019 retroactive date. If the policy is not renewed or is replaced, Mabind has asked us to arrange either replacement coverage with a retroactive date no later than January 1, 2019, or an extended reporting period of at least two (2) years."
- Current policy period: January 1, 2026 – January 1, 2027.

**Why it matters:**
A claims-made policy only covers claims first made and reported during the policy period (or an extended reporting period). For the coverage to be meaningful through March 2031, Mabind must renew annually without gap and maintain the January 1, 2019 retroactive date each time. The cover letter reflects Mabind's "intention" and a request to the broker, but these are not contractual commitments to Trasur. If Mabind changes carriers, lets the policy lapse, or the insurer non-renews (Arlenford Specialty is rated A/XIII, which is good but not the strongest), there is a risk that a claim arising from a wrongful act during the Agreement term but first made after a policy gap would not be covered. The $10M cyber limit is the primary financial backstop for a data breach, and its continuity is critical.

**Recommended fix:**
Request that Mabind provide, as a condition of each annual renewal, a certificate showing the renewed policy with the same or earlier retroactive date. Add to the Agreement (or a side letter) a requirement that Mabind maintain a "tail" or extended reporting period of at least two years if it changes carriers or lets the policy lapse, at its own expense. Consider requiring Mabind to provide 60 days' (rather than 30 days') notice of any non-renewal or material change to the Technology E&O policy, given the claims-made structure.

---

## Issue 10: No Additional Insured Status on the Technology E&O / Cyber Policy

**Where:**
- Agreement §12.2: Additional insured status is required only on policies in §12.1(a) (CGL), (d) (Auto), and (e) (Umbrella). The Technology E&O policy (§12.1(b)) is not included.
- Cover letter §6.6: "Section 12.2 of the Agreement does not require additional insured status under the Technology Errors and Omissions policy, and no such endorsement has been issued."

**Why it matters:**
If a data breach occurs and a third party (e.g., a Trasur employee whose credentials were compromised, or a colocation tenant whose data was affected) names both Mabind and Trasur in a lawsuit, Trasur would not be an additional insured on the $10M cyber policy. Trasur would need to rely on its own cyber insurance (if it has any) or on the indemnification provisions of the Agreement. Given that the DPA caps data-protection liability at ~$1.84M (see Issue 2), the absence of additional insured status on the cyber policy compounds Trasur's exposure.

**Recommended fix:**
Request that Mabind add Trasur and its Affiliates as additional insureds on the Technology E&O policy, at least for "passive" additional insured status (covering liability arising from Mabind's acts or omissions). If the insurer will not issue the endorsement, negotiate a contractual commitment from Mabind that it will not settle any claim against Trasur without Trasur's consent and that the cyber policy limits will be available to satisfy Mabind's indemnification obligations to Trasur.

---

## Issue 11: Emergency On-Site Response Is Constrained by the Induction Requirement

**Where:**
- SLA §5.3(c): For a Severity 1 Incident not resolvable remotely within 2 hours, Licensor dispatches personnel who must arrive within 4 hours (DC metro area, per SLA §5.5).
- EHS Letter §3.4: Emergency access is available, but "each attending individual must already have completed the site induction described in Section 5."
- EHS Letter §5.1: Induction comprises a 90-minute online module plus a 1-hour in-person walk-through.
- EHS Letter §4.1: "Contractor badges are issued only to individuals who have completed the site induction."
- EHS Letter §2.4: Zones 3 (Plant) and 4 (Data Hall) require a contractor badge with specific authorization.

**Why it matters:**
The 4-hour on-site arrival commitment for Severity 1 Incidents is only achievable if Mabind maintains a pool of field engineers who have already completed the Trasur site induction and hold valid contractor badges. The EHS letter acknowledges this ("Mabind should therefore ensure that a sufficient pool of its field personnel completes the induction during the implementation period"), but it is framed as a recommendation, not a contractual obligation. If Mabind's induced personnel are on leave, reassigned, or if the 12-month induction validity lapses (EHS Letter §5.2), a Severity 1 Incident could face a significant delay before qualified personnel can physically access the plant or data halls. In a live cooling environment, every hour of delay increases the risk of a Thermal Event and tenant SLA breaches.

**Recommended fix:**
Add a contractual obligation in the Agreement or SLA requiring Mabind to maintain a minimum number (e.g., three) of field engineers with current Trasur site inductions and valid contractor badges at all times during the Term, specifically for the Ashburn Campus. Require Mabind to notify Trasur at least 30 days before any induced engineer's assignment changes, so Trasur can plan for re-induction. Include this in the quarterly service reviews (SLA §7.3).

---

## Issue 12: DPA Was Executed 77 Days After the Agreement, Creating a Gap in Data-Protection Specifics

**Where:**
- Agreement §9.1: DPA to be executed "within ninety (90) days after the Effective Date." Effective Date = March 2, 2026. Deadline = June 1, 2026.
- DPA Addendum Effective Date: May 18, 2026. (Within the deadline, but 77 days after the Agreement.)
- Exhibit B, Phase 1 (Discovery): Target April 15, 2026. Phase 2 (Integration, including access-control interface): Target June 30, 2026.

**Why it matters:**
The DPA was executed within the contractual deadline, so there is no technical breach. However, during the 77-day gap, the only data-protection terms in force were Agreement §9 (which is general) and Data Protection Laws. The DPA's specific protections—badge-access controls (§6.3), sub-processor contract requirements (§5.3), data subject request procedures (§8), and audit rights (§9)—were not in effect. If any Personal Data was processed during the gap (e.g., if the site survey in Phase 1 involved badge-access data or personnel credentials), it was processed under the less protective §9 terms. The risk is low because the access-control interface integration was not scheduled until Phase 2 (June 30), but it is worth confirming that no Personal Data flowed to the Hosted Platform before May 18.

**Recommended fix:**
Confirm with Mabind in writing that no Personal Data was processed in connection with the Agreement before the DPA Addendum Effective Date of May 18, 2026. If any was processed, request a written assessment of what data was involved and what safeguards applied. Going forward, ensure that any new Licensed Site added to Exhibit A is not commissioned until the DPA (or an amended DPA) covers that site's data flows.

---

## Additional Observations (Lower Priority)

**A. SLA Gap During Implementation.** SLA §2.2 provides that Service Credits do not accrue before the first Measurement Period (which begins at commissioning of the first data hall, targeted September 30, 2026). Trasur pays the full Annual License Fee from March 2, 2026, but has no service-credit protection for roughly seven months. This was presumably agreed, but if implementation is delayed, the gap extends. Consider negotiating that Service Credits begin at the later of (a) the first Measurement Period or (b) 90 days after the original commissioning target date.

**B. CGL "Per Project" Aggregate.** The CGL policy's $4M general aggregate applies "per project" under endorsement CG 25 03 (Cover letter §3.2; Annex A). This is actually favorable for Trasur: it means the $4M aggregate is dedicated to this engagement and will not be eroded by claims from Mabind's other customers. No action needed, but be aware that "project" is not defined in the Agreement. If a dispute arises, the certificate description (Cover letter §10.2) should be sufficient to establish that the Ashburn Campus engagement is the "project."

**C. Insurance Certificate Timing.** The Agreement required certificates within 30 days of the Effective Date (March 2 + 30 = April 1). The certificate is dated March 20, 2026—well within the deadline. Compliant.

**D. EHS Letter Acknowledgment.** The EHS letter (March 23, 2026) requests that Mabind sign and return an acknowledgment before its first site access request. Confirm that Mabind has returned the signed acknowledgment. If Phase 1 (target April 15) has already commenced without it, request it immediately.

---

## Recommended Next Steps

1. **This week:** Send a letter to Mabind reasserting the Kestrune objection and requesting a resolution call (Issue 3). Confirm in writing that no Personal Data was processed before May 18 (Issue 12).
2. **Before the next quarterly review (SLA §7.3):** Prepare a markup of the Agreement addressing Issues 1, 2, 4, 5, 6, and 7. Present to Mabind as a package, prioritizing the exclusivity scope (Issue 1) and the DPA cap (Issue 2) as deal-critical.
3. **Ongoing:** Track the claims-made insurance renewals annually (Issue 9). Request confirmation of induced personnel pool before the first Severity 1 drill or actual incident (Issue 11).
4. **Before adding any new Licensed Site:** Ensure the DPA is amended to cover the new site's data flows and that the exclusivity and SLA definitions are confirmed for the new location (Issues 1, 8).