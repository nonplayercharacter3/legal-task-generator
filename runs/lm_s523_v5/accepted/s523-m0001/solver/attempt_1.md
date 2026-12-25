# MEMORANDUM

**To:** Partner of Record
**From:** Associate
**Re:** Trasur Thermal Operations, LLC – Mabind Controls, Inc. Software License: Issue Identification and Recommended Fixes
**Date:** [Current]

---

## Summary

I have reviewed all six documents in the matter folder: the Software License Agreement ("**SLA**"), the Service Level Schedule ("**SLS**"), the Data Processing Addendum ("**DPA**"), the non-binding Term Sheet ("**Term Sheet**"), the insurance certificate cover letter ("**Cover Letter**"), and the Ashburn Campus site access and EHS letter ("**EHS Letter**"). I have identified ten issues that require attention, ranging from a material risk-allocation problem in the indemnity clause to an active sub-processor dispute. Issues 1–4 are the most significant and should be raised with the client promptly.

---

## Issue 1: Exclusivity Clause Is Materially Broader Than the Agreed Term Sheet

**Where:**
- Term Sheet § 5.1–5.2 (January 16, 2026): "FlowMind exclusive for **CDU control only** at **the Ashburn Campus** during the Initial Term."
- SLA § 2.5 (March 2, 2026): "Licensee shall not, and shall cause its Affiliates not to, license, **develop** or deploy **any cooling-control or thermal-management software** from or with any person other than Licensor at **any Covered Facility**."
- SLS § 1.2: "Covered Facility" means "each data center, cooling plant or other facility, **wherever located**, that is owned, leased or operated by Licensee or any of its Affiliates and at which the Software, or any component of it, is installed, accessed or used."

**Why it matters:**
The final SLA expands the exclusivity obligation in four dimensions relative to the Term Sheet:

| Dimension | Term Sheet | SLA |
|---|---|---|
| Software scope | CDU supervisory control only | Any cooling-control or thermal-management software |
| Geographic scope | Ashburn Campus | Any Covered Facility (wherever located) |
| Prohibited acts | License or deploy | License, **develop** or deploy |
| Entities bound | Trasur | Trasur **and its Affiliates** |

The "develop" restriction could prevent Trasur or its Affiliates from building in-house thermal-management tools even for sites where FlowMind is not deployed. The "any Covered Facility" language, read with the SLS definition, could capture any facility where a FlowMind component is "accessed" (e.g., an engineer opening the Analytics Portal from a corporate office). This is a significant competitive restriction that goes well beyond what the Term Sheet contemplated.

**Recommended fix:**
Amend SLA § 2.5 to track the Term Sheet: limit the restriction to CDU supervisory control software, limit the geographic scope to Licensed Sites (as defined in Exhibit A), and delete "develop" or narrow it to "develop for deployment at a Licensed Site." If Mabind insists on broader language, require a corresponding fee reduction or a carve-out for Trasur's internal R&D.

---

## Issue 2: Licensee Indemnity for Thermal Events Allocates Software-Failure Risk to Trasur

**Where:**
- SLA § 1.1: "Thermal Event" includes "any other failure or interruption of cooling."
- SLA § 10.3: "Licensee shall defend Licensor… against any Third-Party Claim… arising out of or relating to any Thermal Event at a Licensed Site. Licensee shall indemnify them against all Losses arising from any such Third-Party Claim, **except to the extent caused by Licensor's gross negligence or wilful misconduct**."
- SLA § 11.1: Liability cap of 12 months' fees ($1,840,000).
- SLA § 11.2: Exclusion of indirect/consequential damages.

**Why it matters:**
The Software controls the cooling plant. If a FlowMind bug, failed interlock, or erroneous setpoint causes a Thermal Event that damages IT equipment or breaches a colocation tenant's SLA, the tenant will sue Trasur (the operator). Under § 10.3, Trasur must then defend and indemnify Mabind against that tenant's claim—unless Mabind's conduct rises to *gross negligence or willful misconduct*, a very high bar. Ordinary negligence (e.g., a coding error, a missed patch, a misconfigured failover) does not trigger the exception.

Simultaneously, Trasur's own recovery from Mabind for the same event is constrained by:
- The § 11.1 cap ($1,840,000);
- The § 11.2 exclusion of consequential damages (which would cover the tenant's lost revenue and Trasur's SLA penalties to the tenant); and
- The absence of any "Thermal Event" or "Software failure" exception in § 11.3.

The net effect: Trasur bears the full brunt of a Software-caused cooling failure (paying the tenant, then indemnifying Mabind), while its recovery from Mabind is capped at roughly one year of fees and excludes the most significant losses (consequential damages). This inverts the expected risk allocation for a product whose entire purpose is to prevent Thermal Events.

**Recommended fix:**
1. Narrow § 10.3 to exclude Thermal Events "caused by or resulting from a failure of the Software to perform in accordance with the Documentation" or "caused by Licensor's negligence." At minimum, lower the threshold from "gross negligence or wilful misconduct" to "negligence."
2. Add a carve-out in § 11.3 for liability arising from a Thermal Event caused by the Software, so the cap and consequential-damages exclusion do not apply in that scenario. Alternatively, negotiate a super-cap (e.g., 3× or 5× the Annual License Fee) for Software-caused Thermal Events.
3. Confirm that the TEO insurance (Issue 5 below) is adequate to backstop the residual risk.

---

## Issue 3: DPA Re-Imposes the Liability Cap on Data Protection Breaches, Contradicting the SLA

**Where:**
- SLA § 1.1: "Data Protection Obligations" means "the obligations of a party under the DPA."
- SLA § 11.3(b): The cap and consequential-damages exclusion "do not apply to… a party's breach of its Data Protection Obligations."
- DPA § 10.1: "Each party's total aggregate liability arising out of or in connection with this Addendum… shall not exceed the amount set out in Section 11.1 of the Agreement."
- SLA § 16.2(a): "With respect to the processing of Personal Data or liability therefor, the DPA shall prevail."

**Why it matters:**
The SLA was drafted to provide uncapped liability for data protection breaches (a market-standard position, given the potentially unlimited regulatory exposure). But the DPA, which prevails over the SLA on data-protection matters per § 16.2(a), re-imposes the § 11.1 cap ($1,840,000) on all liability "arising out of or in connection with" the DPA. The practical result is that if Mabind suffers a data breach exposing Trasur's technicians' badge-access records, credentials, and shift data, Trasur's recovery from Mabind is capped at $1,840,000—despite the SLA's apparent intent to leave such claims uncapped.

Regulatory fines under the Virginia CDPA, notification costs, and third-party claims from affected individuals could easily exceed that amount.

**Recommended fix:**
Amend DPA § 10.1 to add an exception: "Notwithstanding the foregoing, the limitation in this Section 10.1 does not apply to Licensor's breach of its obligations under Sections 3, 6, or 7 of this Addendum" (i.e., processing restrictions, security, and incident notification). Alternatively, conform DPA § 10.1 to SLA § 11.3(b) by stating that the cap does not apply to a party's breach of its Data Protection Obligations. The SLA's § 16.2(a) precedence rule should be read to give effect to the SLA's broader exception, not to override it.

---

## Issue 4: Kestrune Sub-Processor Dispute Remains Unresolved; DPA Execution Creates Ambiguity

**Where:**
- DPA Recital C: Mabind notified Trasur on April 1, 2026 of its intention to engage Kestrune Cloud Services, Inc. Trasur objected by letter dated May 4, 2026. The DPA is entered "without prejudice to that objection."
- DPA Annex 3: Kestrune is listed with status "Disputed; not approved by Licensee."
- DPA § 5.1: "Licensee authorizes Licensor to engage the Sub-processors listed in Annex 3 **as authorized**, subject to Section 9.3 of the Agreement."
- SLA § 9.4: After a valid objection, the parties have 30 days to discuss in good faith. If unresolved and Licensor does not withdraw the Sub-processor, Licensee may terminate.

**Why it matters:**
The 30-day discussion period under SLA § 9.4 began no later than May 4, 2026 (the objection date) and would have ended around June 3, 2026. The DPA was signed on May 18, 2026—mid-discussion. Two risks arise:

1. **Ambiguity of authorization.** DPA § 5.1 authorizes sub-processors "listed in Annex 3 *as authorized*." Kestrune is listed but marked "Disputed; not approved." A reasonable reading is that only Corvanta and Pelliston are authorized. However, Mabind could argue that by executing the DPA with Kestrune in Annex 3, Trasur has at least acknowledged the sub-processor relationship and waived its objection. The "without prejudice" language in Recital C mitigates this but does not eliminate it.

2. **Termination right may be time-barred or compromised.** If the 30-day discussion period expired (≈ June 3) without resolution and Mabind did not withdraw Kestrune, Trasur's termination right under SLA § 9.4 crystallized. If Trasur did not exercise it within a reasonable time, Mabind could argue the right lapsed. The DPA's execution during the discussion period muddies the timeline.

**Recommended fix:**
1. Send a written notice to Mabind (a) confirming that the Kestrune objection remains unresolved, (b) stating that the 30-day discussion period under SLA § 9.4 has either expired or is about to expire, and (c) reserving Trasur's right to terminate under § 9.4 if Kestrune is not withdrawn.
2. If Trasur is willing to accept Kestrune (e.g., after receiving security assurances), execute a side letter or amendment to Annex 3 changing Kestrune's status to "Authorized" with specific conditions (e.g., flow-down of security requirements, right to audit).
3. If Trasur is not willing to accept Kestrune, either (a) terminate under § 9.4 (with the refund and transition protections in §§ 13.4 and 14.2), or (b) negotiate a transition plan where Kestrune is replaced before it goes live.
4. In any event, clarify in writing that DPA § 5.1 authorizes only sub-processors marked "Authorized" in Annex 3, and that a "Disputed" entry does not constitute authorization.

---

## Issue 5: Claims-Made TEO Insurance Creates Continuity Risk Over a Multi-Year Term

**Where:**
- SLA § 12.1: Insurance required "during the Term and for two (2) years afterward."
- SLA § 5.1: Initial Term is 3 years; § 5.2 provides for automatic 1-year renewals.
- Cover Letter § 6.1: TEO policy is "claims-made and reported."
- Cover Letter § 6.2: Retroactive date is January 1, 2019.
- Cover Letter § 6.5: "Mabind has told us that it **intends** to renew the policy each year, keeping the January 1, 2019 retroactive date. If the policy is not renewed or is replaced, Mabind has asked us to arrange either replacement coverage with a retroactive date no later than January 1, 2019, or an extended reporting period of at least two (2) years."
- Cover Letter § 8.1: $100,000 per-claim retention on the TEO policy.

**Why it matters:**
The Term (3-year Initial Term + potential renewals + 2-year tail) could extend to 6 or more years. A claims-made policy only covers claims *made and reported* during the policy period (or an extended reporting period). If Mabind:
- lets the policy lapse between renewals (even by a day),
- switches insurers without maintaining the January 1, 2019 retroactive date, or
- reduces limits at renewal,

there is a gap in coverage for claims arising from acts that occurred before the gap but are reported after it. The Cover Letter addresses this only by reference to Mabind's "intention"—which is not a contractual obligation enforceable by Trasur. The SLA requires the *coverage* to be maintained but does not explicitly require continuity of the retroactive date or prohibition of gaps.

Additionally, the $100,000 retention means the first $100K of any TEO claim is uninsured. For a data breach or cyber event, this is modest, but it is worth noting.

**Recommended fix:**
1. Add a specific requirement in SLA § 12 (or by amendment) that the TEO policy shall be maintained on a claims-made basis with a retroactive date no later than January 1, 2019, with no gap in coverage, for the full period required by § 12.1.
2. Require Mabind to provide evidence of continuous coverage (e.g., a binder or certificate confirming no lapse) at each renewal, not just a new certificate.
3. Consider requiring an extended reporting period (tail coverage) of at least 2 years to attach automatically upon non-renewal or cancellation, at Mabind's expense.
4. Confirm that the $10M TEO limit is adequate for the risk profile (a single major cyber event affecting multiple data center tenants could exceed this). If not, negotiate a higher limit or require a separate cyber policy with higher limits.

---

## Issue 6: Assignment Rights Are One-Sided

**Where:**
- SLA § 15.1: "Licensee shall not assign or otherwise transfer this Agreement… whether voluntarily, by operation of law, merger, change of control or otherwise, without the prior written consent of Licensor."
- SLA § 15.2: "Licensor may assign or transfer this Agreement, in whole or in part, **without the consent of Licensee**, to any Affiliate or to any successor to all or any part of its business."
- Term Sheet § 18.1: "The Parties would address assignment and change of control in the Definitive Agreement."

**Why it matters:**
The Term Sheet left assignment open for negotiation. The final SLA gives Mabind a unilateral right to assign to any Affiliate or successor (including in a sale of business or merger) without Trasur's consent, while Trasur needs Mabind's consent for any assignment, including by operation of law (e.g., if Trasur is acquired). This is asymmetric and creates two risks:

1. If Mabind is acquired by a competitor of Trasur or by a financially weaker entity, Trasur is locked into the relationship with no exit right.
2. If Trasur undergoes a change of control (e.g., is acquired by a private equity firm), it needs Mabind's consent to assign, giving Mabind leverage to extract concessions.

**Recommended fix:**
1. Amend § 15.2 to require Mabind to give Trasur at least 30 days' prior written notice of any assignment, and to grant Trasur a termination right (with pro-rata refund) if the assignee is a direct competitor of Trasur or if the assignment materially reduces Mabind's financial capacity to perform.
2. Amend § 15.1 to permit assignment by Trasur to an Affiliate or to a successor in a merger or sale of all/substantially all assets without consent (with notice), consistent with the freedom given to Mabind.
3. At minimum, make consent "not to be unreasonably withheld, conditioned or delayed" for Trasur's assignments.

---

## Issue 7: No Ongoing Verification Requirement for Local Autonomy (Failover)

**Where:**
- SLS § 2.4: "Licensor shall maintain the On-Premises Components so that the Critical Control Functions continue to operate at each Covered Facility **without connectivity to the Hosted Platform**. Any outage of the Hosted Platform, of the public internet or of Licensee's wide-area network shall not cause any Critical Control Function to stop, revert to an unsafe state or release control of cooling equipment."
- Term Sheet § 19(a): Signing was conditioned on "a demonstration of the CDU Control module's failover behavior on loss of hosted connectivity."
- SLS § 10.4: Requires annual BCDR testing of the *Hosted Platform*, but does not require testing of the local autonomy / on-premises failover.
- SLA § 3.5: Licensor shall not deploy Updates that "remove or materially degrade functionality on which Licensee relies."

**Why it matters:**
Local autonomy is the single most important safety feature for Trasur: it ensures that cooling continues even if the hosted platform, internet, or WAN fails. The Term Sheet required a one-time demonstration before signing. But there is no contractual obligation to *re-verify* this capability after Updates, configuration changes, or over time. An Update that subtly degrades the failover logic (e.g., changes a timeout parameter) could compromise local autonomy without triggering any service level miss (because the Hosted Platform is still "available"—the on-premises components just silently lose their independence).

**Recommended fix:**
Add a requirement (in the SLS or by amendment) that:
1. Licensor shall test and document the local autonomy / failover behavior at least once per Contract Year (or after any major version Update), and provide the results to Trasur.
2. No Update shall be deployed to on-premises components without a pre-deployment verification that Critical Control Functions continue to operate independently of the Hosted Platform.
3. Trasur shall have the right to witness or receive results of such testing.

---

## Issue 8: Emergency On-Site Access Is Conditioned on Prior Induction—Creating a Practical Gap

**Where:**
- SLS § 5.5: For D.C. metro area facilities, Licensor personnel shall arrive on site within 4 hours of request for a Severity 1 Incident.
- EHS Letter § 3.4: For emergency access, "each attending individual **must already have completed the site induction** described in Section 5. Mabind should therefore ensure that a sufficient pool of its field personnel completes the induction during the implementation period."
- EHS Letter § 5.1: Induction comprises a 90-minute online module and a 1-hour in-person walk-through.
- EHS Letter § 4.1: "Contractor badges are issued only to individuals who have completed the site induction."

**Why it matters:**
The 4-hour on-site arrival requirement in the SLS is only as good as the ability to actually badge in and enter the site. If the Mabind engineer who arrives has not completed the Trasur site induction, they cannot receive a contractor badge and cannot enter Zones 3 or 4. The EHS Letter places the burden on Mabind to maintain an "induced pool," but there is no contractual mechanism to verify this, no penalty if it fails, and no fallback (e.g., expedited induction for emergency visitors).

In a Severity 1 event (loss of Critical Control Functions), every minute counts. A 4-hour arrival that becomes a 4-hour arrival *plus* an inability to enter the site is a serious operational risk.

**Recommended fix:**
1. Require Mabind to maintain a minimum number of inducted personnel (e.g., 3–5) at all times during the Term, and to provide Trasur with a current list of inducted individuals (names, induction dates, expiry).
2. Add a provision to the EHS Letter (or a side agreement) for expedited induction in a Severity 1 emergency: e.g., the online module may be completed en route, and the in-person walk-through may be abbreviated to 15 minutes with the escort, sufficient to issue a temporary badge.
3. Include in the SLS a service credit or escalation trigger if on-site personnel arrive within the 4-hour window but cannot access the site due to lack of induction.

---

## Issue 9: "Develop" Restriction in Exclusivity Could Impair Trasur's R&D

**Where:**
- SLA § 2.5: "Licensee shall not… **develop**… any cooling-control or thermal-management software from or with any person other than Licensor at any Covered Facility."
- Term Sheet § 5.2: "Trasur would not **license or deploy** CDU supervisory control software from a provider other than Mabind at the Ashburn Campus." (No "develop" restriction.)

**Why it matters:**
The word "develop" was not in the Term Sheet. Read literally, it could prohibit Trasur from:
- commissioning an academic partner or internal team to research thermal-optimization algorithms;
- developing a proof-of-concept for a new cooling strategy; or
- building internal tools that interface with thermal-management systems,

even if none of that work is ever deployed at a Covered Facility or competes with FlowMind. For an operations company that invests in engineering innovation, this is an overreach.

**Recommended fix:**
Delete "develop" from § 2.5, or limit it to "develop for the purpose of deployment at a Covered Facility as a substitute for the Software." If Mabind insists on retaining some R&D restriction, narrow it to "develop a product that is substantially similar to the Software and intended for commercial sale or licensing to third parties."

---

## Issue 10: Definitional Mismatch Between "Licensed Site" and "Covered Facility" Creates Scope Ambiguity

**Where:**
- SLA § 1.1: "Licensed Sites" means "the Ashburn Campus and any other site that the parties add to Exhibit A by written amendment."
- SLS § 1.2: "Covered Facility" means "each data center, cooling plant or other facility, wherever located, that is owned, leased or operated by Licensee or any of its Affiliates and at which the Software, or any component of it, is installed, accessed or used."
- SLA § 2.5 (Exclusivity): applies at "any Covered Facility."
- SLS § 3.1 (Availability): applies to "each Service Component" at "each Covered Facility."
- SLS § 8.3 (Service Credits): for "any other Covered Facility," the fee share is "the share the parties agree in writing when the Software is first deployed there."
- SLA Exhibit A: Only the Ashburn Campus is listed, at 100% of the Annual License Fee.

**Why it matters:**
A "Covered Facility" can exist without being a "Licensed Site." For example, if a Trasur Affiliate's engineer accesses the FlowMind Analytics Portal from a different data center to review telemetry, that location could arguably be a "Covered Facility" (the Software is "accessed" there). Consequences:
- Exclusivity (§ 2.5) would apply there.
- Service levels would theoretically apply there.
- But no fee allocation exists there (Exhibit A only covers the Ashburn Campus).
- SLS § 8.3 requires the parties to "agree in writing" on a fee share for non-Licensed-Site Covered Facilities—creating an open negotiation every time the Software is "accessed" from a new location.

This is unlikely to be a practical problem if "accessed" is read narrowly (e.g., only where on-premises components are installed), but the definition says "installed, accessed **or used**," which is broad.

**Recommended fix:**
Either (a) conform the definition of "Covered Facility" in the SLS to "Licensed Site" (i.e., only facilities listed in Exhibit A), or (b) clarify that "accessed or used" in the SLS definition refers only to on-premises components being installed and operated at the facility, not remote access to the hosted portal from a laptop. Option (a) is cleaner and avoids the problem entirely.

---

## Additional Observations (Lower Priority)

| # | Observation | Where | Comment |
|---|---|---|---|
| A1 | DPA executed 77 days after SLA Effective Date (March 2 → May 18), within the 90-day window in SLA § 9.1, but Personal Data processing (badge-access integration) was not scheduled until Phase 2 (target June 30, 2026 per Exhibit B). Verify that no Personal Data was processed before the DPA Effective Date. If any was (e.g., during discovery review of existing access logs), it was processed under SLA § 9 only, with thinner protections. | SLA § 9.1; DPA Recital A; Exhibit B Part 2 | Low risk given implementation timeline, but confirm. |
| A2 | SLA § 4.7 requires 120 days' notice of renewal price increase; § 5.2 requires 90 days' notice of non-renewal. This gives Trasur only a 30-day window (between receiving the increase notice and the non-renewal deadline) to decide whether to accept the increase or exit. | SLA §§ 4.7, 5.2 | Consider negotiating the non-renewal notice period to 120 days, or the price-increase notice to 150 days, to give Trasur a more comfortable decision window. |
| A3 | The EHS Letter (§ 17.3) requests Mabind's implementation project manager and site safety lead contacts "before the first site visit." Confirm these have been provided and that the acknowledgment page has been signed and returned. | EHS Letter §§ 17.3, 18 | Administrative, but important for the Phase 1 site survey (target April 15, 2026). |
| A4 | SLA § 16.6 includes a jury trial waiver. This is enforceable in Delaware but worth flagging to the client as a strategic consideration. | SLA § 16.6 | No fix needed; informational. |
| A5 | The Cover Letter (Annex C) confirms all insurance requirements are met for the current policy period. The "Met" column shows "Yes" across the board. The one qualification is the duration row: "Current period: Yes"—acknowledging that multi-year continuity depends on renewals. | Cover Letter, Annex C | See Issue 5 for the continuity fix. |

---

## Recommended Next Steps (Priority Order)

1. **Raise Issues 2 and 3 with the client immediately.** The Thermal Event indemnity (Issue 2) and the DPA liability cap (Issue 3) are the most financially significant problems. Both require negotiation with Mabind and, if unresolved, a risk-acceptance decision by the client.
2. **Send a written notice regarding Kestrune (Issue 4).** The 30-day discussion period under SLA § 9.4 has likely expired or is about to expire. Trasur needs to either resolve the dispute, exercise its termination right, or document a negotiated path forward.
3. **Prepare a redline of SLA § 2.5 (Issues 1 and 9)** and § 15 (Issue 6) for the next negotiation round with Mabind's counsel.
4. **Address the insurance continuity gap (Issue 5)** by requesting a contractual commitment from Mabind to maintain the retroactive date and provide evidence of continuous claims-made coverage.
5. **Operational items (Issues 7, 8, 10):** Coordinate with the client's site operations team (Renata Okafor-Lindqvist) to confirm the induction pool, add local-autonomy testing to the quarterly review agenda (SLS § 7.3), and clarify the Covered Facility definition.

---

*All citations are to the documents in the matter folder as provided. Section references to the "SLA" are to the Software License Agreement; "SLS" to the Service Level Schedule (Schedule 1); "DPA" to the Data Processing Addendum; "Term Sheet" to the Non-Binding Term Sheet; "Cover Letter" to the Harlowe Brennan insurance certificate cover letter; and "EHS Letter" to the Ashburn Campus site access and EHS letter.*