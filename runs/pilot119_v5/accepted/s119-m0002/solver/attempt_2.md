# MEMORANDUM

**TO:** [Partner]
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Pelind Data Centers, LLC – Reigaith Thermal Services, Inc. MSA: Issue Identification

---

## 1. Change of Control Consent Not Obtained (Critical)

**Documents:** MSA §§ 1.1 (definition of "Change of Control"), 16.3; Notice Letter § 2

**Issue.** The Notice Letter dated October 5, 2026 discloses that Pelind's parent, Pelind Holdings, Inc., is being acquired by Ostrevak Digital Infrastructure Fund III, L.P., with an expected closing on or about January 15, 2027. Under MSA § 1.1, a "Change of Control" includes the acquisition of more than 50% of the voting equity of "any entity that directly or indirectly controls that party." If Ostrevak acquires a controlling interest in Pelind Holdings, which in turn controls Pelind Data Centers, LLC, this constitutes a Change of Control of Customer.

MSA § 16.3 requires the party undergoing a Change of Control to obtain the other party's **prior written consent** before the Change of Control takes effect. If consent is not obtained, the non-terminating party (here, Reigaith) may terminate the Agreement and **all Order Forms** on 30 days' written notice, deliverable at any time within 180 days after it becomes aware of the Change of Control.

The Notice Letter requests that Reigaith treat the transaction as Confidential Information but **does not request consent under § 16.3**. By disclosing the pending acquisition, Pelind has put Reigaith on notice, which likely starts the 180-day awareness clock upon closing.

**Why it matters.** If Reigaith terminates, Pelind loses its cooling provider for ASH-2 mid-contract. Given the 60-month Initial Term (through March 31, 2031) and the exclusivity obligation in MSA § 5.3 (which would release upon termination), Pelind would need to qualify and onboard a replacement provider for mission-critical cooling infrastructure on as little as 30 days' notice. The transition assistance in MSA § 15.7 (up to 90 days) would apply, but the operational risk of a cooling provider transition at a live multi-tenant data center is severe.

**Recommendation.** Before the Ostrevak transaction closes, Pelind should deliver a formal written request for consent under MSA § 16.3 to Reigaith, with sufficient lead time for Reigaith to respond. If Reigaith withholds consent, Pelind should negotiate a waiver or a side letter acknowledging the transaction. If the deal closes without consent, Pelind should be prepared for a potential termination notice within 180 days of closing.

**Flag.** I cannot determine from the documents whether Pelind Holdings, Inc. actually "controls" Pelind Data Centers, LLC within the meaning of MSA § 1.1 (possession of the power to direct management and policies). The organizational chart is not in the folder. If Pelind Holdings holds less than a controlling interest, § 16.3 may not be triggered. **This needs confirmation from Pelind's corporate records.**

---

## 2. "Coverage Hours" Defined Inconsistently Between Order Form and SOW (Major)

**Documents:** Order Form § 2.1; SOW § 2.1; SOW § 4.2; MSA § 2.3 (order of precedence)

**Issue.** The Order Form defines "Coverage Hours" as **7:00 a.m. to 7:00 p.m. local time, Monday through Friday**. The SOW defines "Coverage Hours" as **24 hours a day, 7 days a week, 365 days a year, including Holidays**. These are irreconcilably different.

Under MSA § 2.3, the Order Form has precedence over the SOW. Therefore, the Order Form's definition (business hours only) governs throughout the Agreement.

SOW § 4.2 ties its Priority 1 response requirements (15-minute Acknowledgment, immediate remote diagnosis, 4-hour On-Site Arrival, continuous work until Resolution, 30-minute status updates) to Events "occurring during Coverage Hours." If Coverage Hours means 7 a.m.–7 p.m. Monday through Friday, then **the SOW specifies no response times for a Priority 1 Event occurring at 3:00 a.m. on a Saturday**.

The 24-hour dispatch line exists (SOW § 4.5; Site Contact Sheet § 5.1), and the Resident Technician is on-site during Coverage Hours (Order Form § 3.4(a)), but there is no contractual response standard for after-hours Priority 1 Events.

**Why it matters.** ASH-2 is a mission-critical, multi-tenant colocation facility. Cooling failures do not respect business hours. A chiller failure at 2 a.m. on a Sunday could result in data hall temperature excursions, tenant SLA breaches, and potential equipment damage. Without a contractual response standard, Pelind's ability to enforce timely remediation is significantly weakened, and the service level credits in SOW § 6.1 (which are measured against the § 4 response times) may not apply to after-hours Events.

**Recommendation.** Amend either the Order Form or the SOW (by written change order under MSA § 7.1) to conform the definitions. The SOW's 24/7/365 definition is almost certainly the commercially intended standard for a mission-critical facility. Alternatively, add a separate section to the SOW specifying response requirements for Priority 1 and Priority 2 Events occurring outside the Order Form's Coverage Hours.

**Flag.** It is unclear which definition the parties intended to govern the service levels. The Order Form's definition was likely drafted for the Resident Technician pricing model (Section 3.4 and 5.3), while the SOW's definition was drafted for the Event response framework. The drafter of the SOW may not have been aware of the Order Form's definition, or vice versa. **I recommend confirming with the deal team which standard was commercially agreed.**

---

## 3. DPA Not in Effect During Initial Service Period (Significant)

**Documents:** MSA § 9.5; DPA preamble and § 12.1; Order Form § 4.1

**Issue.** The Service Commencement Date is April 1, 2026 (Order Form § 4.1). The DPA Effective Date is June 15, 2026 (DPA preamble). For approximately **11 weeks**, Provider was performing Services and processing Customer Personal Data (Site access records, visitor logs, work order records, personnel names in the maintenance portal — see DPA Annex 1) without the DPA in force.

MSA § 9.5 states: "To the extent Provider processes any Customer Personal Data in performing the Services, the parties shall comply with the DPA." But the DPA did not exist during that period. MSA § 1.1 defines "Agreement" to include "the DPA," and the DPA is part of the contractual framework, but its obligations (security measures, subprocessor controls, incident notification, data subject request handling) were not contractually binding from April 1 to June 15.

**Why it matters.** If a Security Incident occurred during that gap period, or if Provider's subprocessors (listed in DPA Annex 3) accessed Customer Personal Data, there is no contractual basis to enforce the DPA's security, notification, or remediation obligations for that period. Applicable Data Protection Laws (Virginia CDPA, NY SHIELD Act) may still impose statutory obligations, but the contractual remedies (e.g., DPA § 7.5 cost-shifting, § 9.2 audit rights) were not available.

**Recommendation.** Obtain a written acknowledgment from Reigaith that (a) no Security Incident occurred during the gap period, (b) it complied with the security standards in DPA Annex 2 on a voluntary basis during that period, and (c) it will extend the DPA's protections retroactively to April 1, 2026, or confirm that no Customer Personal Data was processed before June 15. If data was processed, assess whether any Applicable Data Protection Law obligations were triggered and whether notification is required.

**Flag.** I cannot determine from the documents whether Provider actually processed Customer Personal Data before June 15. The Resident Technician was on-site from April 1 and would have been badged, attended operations meetings, and logged work orders — all of which involve Personal Data under DPA Annex 1. **It is almost certain that some processing occurred. Confirm with the Site Operations Center whether any visitor logs, badge records, or portal entries were created between April 1 and June 15, 2026.**

---

## 4. Provider May Assign Without Customer Consent (Major Structural Risk)

**Documents:** MSA §§ 16.1, 16.2

**Issue.** MSA § 16.1 prohibits Customer from assigning without Provider's consent. MSA § 16.2 permits Provider to assign "in whole or in part, to any person without Customer's consent upon written notice to Customer." The only condition is that the assignee "assume[] in writing the obligations of Provider under this Agreement that are assigned to it."

There is no requirement that the assignee:
- Meet the personnel qualifications in MSA § 4.1;
- Maintain the insurance in MSA § 13;
- Have comparable financial strength;
- Be subject to background checks for its personnel;
- Have experience with mission-critical data center cooling;
- Or be approved by Customer in any way.

**Why it matters.** Reigaith could sell its data center services practice to a smaller, less experienced, or less capitalized entity, and Pelind would be contractually bound to that entity for the remainder of the 60-month term (plus renewals). The exclusivity provision (MSA § 5.3) would continue to prevent Pelind from engaging an alternative provider. For a mission-critical facility, the identity and capability of the cooling provider is essential.

**Recommendation.** Negotiate an amendment to MSA § 16.2 requiring Customer's prior written consent (not to be unreasonably withheld) for any assignment by Provider, or at minimum requiring that any assignee demonstrate equivalent qualifications, financial capacity, and insurance. If Reigaith resists, seek a right to terminate without penalty if Provider assigns to an entity that does not meet objectively specified criteria (e.g., A.M. Best rating, years in business, comparable project experience).

**Flag.** This provision was presumably negotiated as-is. **Confirm with the deal team whether this was a deliberate commercial concession or an oversight.** If it was intentional, assess whether the insurance requirements (which run with the contract via § 13.1's "throughout the Term" language) provide sufficient indirect protection.

---

## 5. Exclusivity Obligation Covers All Customer Facilities (Significant Commercial Constraint)

**Documents:** MSA §§ 5.3, 15.1

**Issue.** MSA § 5.3 provides: "During the Term, Customer shall not, and shall cause its Affiliates not to, engage, retain or permit any person other than Provider to perform Cooling Services at **any Customer Facility**." "Customer Facility" is defined in MSA § 1.1 as "any data center or other facility owned, leased, operated or managed by Customer or any of its Affiliates, **wherever located**."

The "Term" (MSA § 15.1) continues until expiration or termination of the last Order Form in effect. With Order Form No. 1's 60-month Initial Term (through March 31, 2031) and automatic 60-month renewals (Order Form § 4.2), the exclusivity could extend well beyond 2031 if Pelind does not hit the narrow non-renewal window.

**Why it matters.** If Pelind opens or acquires new data center facilities (or if an Affiliate does), it cannot engage a different cooling provider at those facilities for the duration of the Term. This constrains Pelind's growth strategy and its ability to shop for competitive pricing at new sites. The exclusivity is not limited to the ASH-2 Site or even to the Commonwealth of Virginia.

**Recommendation.** Negotiate a carve-out from § 5.3 for (a) Customer Facilities that did not exist as of the Effective Date, (b) facilities outside a defined geographic radius from the Site, or (c) facilities where Provider does not maintain qualified personnel within a reasonable response distance. Alternatively, limit exclusivity to the specific Site identified in the Order Form.

**Flag.** **Confirm with Pelind's business development team whether it has plans to open or acquire additional data center facilities during the Term.** If so, the exclusivity provision is a material constraint that should be addressed before the next renewal or before any new facility is brought online.

---

## 6. Liability Cap and Consequential Damages Exclusion (Significant Risk Allocation)

**Documents:** MSA §§ 11.1, 11.2, 11.3

**Issue.** MSA § 11.1 caps each party's aggregate liability at "the total fees paid or payable in the 12 months preceding the event giving rise to the claim under the Order Form to which the claim relates." For Order Form No. 1, the Monthly Service Fee is $186,500 (Order Form § 5.1), yielding an approximate annual cap of **$2,238,000** (plus any T&M charges actually paid).

MSA § 11.2 excludes all indirect, incidental, consequential, special, exemplary, or punitive damages, including "loss of profits, revenue or business opportunity."

The carve-outs in § 11.3 (gross negligence, fraud, willful misconduct, Security Incidents, indemnification obligations, and undisputed Fees) are narrow. A cooling failure caused by ordinary negligence (e.g., a missed maintenance task, a misdiagnosed fault, a late response) would be subject to both the cap and the consequential damages exclusion.

**Why it matters.** Pelind is a colocation provider. Its revenue depends on meeting SLAs to its tenants. If Reigaith's negligence causes a cooling failure that results in a data hall temperature excursion, Pelind's tenants will claim SLA credits, lost revenue, and potentially termination of their colocation agreements. Those downstream losses are consequential damages as to Pelind and are excluded under § 11.2. Even Pelind's direct losses (e.g., cost of emergency power, equipment damage from thermal stress) would be capped at ~$2.2 million.

For reference, a single hour of cooling loss in a high-density data hall with liquid-cooling deployments could easily result in tenant claims well in excess of $2.2 million.

**Recommendation.** This is a fundamental risk allocation that was presumably negotiated. However, if Pelind has not yet priced this risk into its tenant SLAs (i.e., if Pelind has committed to its tenants for faster restoration than Reigaith is contractually required to provide), there is a gap. **Confirm that Pelind's tenant SLAs do not commit to restoration times shorter than Reigaith's contractual response times.** If they do, Pelind is absorbing the delta. Consider whether the insurance program (particularly the $10M umbrella and $5M professional liability) provides adequate backstop, noting that the professional liability policy has a $100,000 per-claim retention (Insurance Certificate Cover Letter § 7.1).

---

## 7. Auto-Renewal with Narrow Notice Window (Commercial Risk)

**Documents:** Order Form § 4.2

**Issue.** Order Form § 4.2 provides for automatic renewal for successive 60-month terms unless either party delivers written notice of non-renewal "during the **15-day period ending 120 days before** the expiration of the then-current term." For the Initial Term expiring March 31, 2031, the non-renewal notice window is **December 1, 2030 through December 15, 2030** (135 days to 120 days before expiration).

If Pelind misses this 15-day window, it is locked in for another 60 months (through March 31, 2036) on the same terms (as adjusted for CPI under § 5.5).

**Why it matters.** A 15-day window to make a decision that commits Pelind to five more years of service (and exclusivity) at a single facility is extremely narrow. Internal approval processes, budget cycles, or strategic reassessments may not align with that window. The consequence of missing it is severe.

**Recommendation.** (a) Calendar the non-renewal notice deadline immediately (December 1, 2030) with internal reminders starting no later than September 2030. (b) Negotiate an amendment to extend the notice window to at least 90 days before expiration (i.e., notice by December 31, 2030 for a March 31, 2031 expiration), or to require affirmative written notice of renewal rather than relying on silence. (c) Consider whether the auto-renewal should be for a shorter period (e.g., 12 months) rather than a full 60-month term.

---

## 8. Claims-Made Insurance Policies and Tail Coverage (Moderate)

**Documents:** MSA § 13.1; Insurance Certificate Cover Letter §§ 4.5, 4.6, 8.2

**Issue.** The professional liability (E&O) and technology E&O/cyber liability policies are written on a **claims-made** basis (Insurance Certificate Cover Letter §§ 4.5, 4.6). MSA § 13.1 requires Provider to maintain insurance "throughout the Term and for at least two years thereafter." For claims-made policies, coverage is triggered by a claim being made during the policy period (or an extended reporting period), not by the occurrence of the underlying act.

The broker's cover letter (Section 8.2) states that Reigaith has instructed the broker to maintain retroactive dates and continuity of coverage, or to place an extended reporting period (ERP) of not less than two years if the policy is replaced. However, this is a **broker instruction**, not a contractual obligation on Reigaith in the MSA.

**Why it matters.** If Reigaith becomes insolvent during the Term or allows the claims-made policies to lapse after the Term, Pelind could lose coverage for claims arising from Reigaith's acts during the contract period but reported after the lapse. The two-year tail requirement in MSA § 13.1 is only as good as Reigaith's ability and willingness to maintain the policy. If Reigaith is in financial distress, it may cut insurance costs.

**Recommendation.** Add a specific obligation in the MSA (or an amendment) requiring Reigaith to (a) maintain claims-made policies with continuous retroactive dates for the Term plus two years, and (b) if Reigaith ceases to renew a claims-made policy, purchase and maintain an ERP of not less than two years at its own expense, with evidence delivered to Pelind. Consider requiring Reigaith to deliver notice of any non-renewal or material change to claims-made coverage at least 60 days in advance (the MSA currently requires 30 days under § 13.3).

---

## 9. Conflicting Security Incident Notification Timelines (Moderate)

**Documents:** MSA § 9.3(d) (24 hours); DPA § 7.1 (48 hours); MSA § 2.3 (DPA controls as to Customer Personal Data)

**Issue.** MSA § 9.3(d) requires Provider to notify Customer within **24 hours** of becoming aware of any unauthorized access to or compromise of Customer Systems or any Provider system used to connect to Customer Systems. DPA § 7.1 requires notification within **48 hours** of a Security Incident (defined as a breach affecting Customer Personal Data).

Under MSA § 2.3, the DPA controls as to Customer Personal Data. So for a breach that involves both a Customer Systems compromise AND Customer Personal Data, the 48-hour DPA timeline governs the personal data aspect, while the 24-hour MSA timeline governs the systems compromise aspect. In practice, these events are likely to be discovered simultaneously, creating ambiguity about which deadline applies to the initial notification.

**Why it matters.** If Reigaith notifies at hour 30 (complying with the DPA's 48-hour deadline but missing the MSA's 24-hour deadline), Pelind could argue breach of MSA § 9.3(d). Conversely, if Reigaith notifies at hour 24 with only preliminary information (as the MSA requires), it may not have the full scope of the personal data impact that the DPA notification requires (categories of Data Subjects, approximate number of records, etc.).

**Recommendation.** Clarify by amendment that (a) the initial notification under MSA § 9.3(d) (24 hours) satisfies the timing requirement of DPA § 7.1, and (b) Provider shall supplement the initial notification with the full DPA § 7.2 content within 48 hours. Alternatively, conform both provisions to a single 24-hour deadline for the initial notification, with detailed follow-up within 48 hours.

---

## 10. Force Majeure Substitute Services vs. Exclusivity (Moderate)

**Documents:** MSA §§ 5.3, 19.1

**Issue.** MSA § 19.1 provides that if a Force Majeure Event prevents Provider from performing any material part of the Services for more than 15 consecutive days, "Customer may procure substitute services from a third party for the duration of the Force Majeure Event without liability to Provider." However, MSA § 5.3 prohibits Customer from engaging any person other than Provider to perform Cooling Services at any Customer Facility during the Term.

These provisions are in tension. § 19.1 should operate as an implied exception to § 5.3, but this is not stated explicitly.

**Why it matters.** In a prolonged Force Majeure event (e.g., a natural disaster that disrupts Reigaith's operations for weeks), Pelind would need to engage a third party to maintain cooling at ASH-2 to protect its tenants. If Reigaith argues that § 5.3 is violated, Pelind could face a breach claim (though the "without liability to Provider" language in § 19.1 should protect it). The ambiguity creates unnecessary dispute risk during an already critical situation.

**Recommendation.** Add a sentence to MSA § 19.1 (or § 5.3) expressly stating that Customer's procurement of substitute services under § 19.1 does not constitute a breach of § 5.3.

---

## 11. Order of Precedence Favors Less Specific Documents (Structural)

**Documents:** MSA § 2.3

**Issue.** The order of precedence is: (a) Order Form; (b) MSA; (c) SOW; (d) DPA. This means the MSA (a general framework document) overrides the SOW (the document containing the detailed technical specifications, service levels, and response requirements). The Order Form (a commercial document) overrides both.

In a well-drafted services agreement, the more specific document typically controls. Here, the structure is inverted: the least specific document (Order Form) has the highest priority, and the most specific operational document (SOW) has the lowest priority (above only the DPA).

**Why it matters.** This structure contributed directly to the Coverage Hours conflict (Issue 2). Any future conflict between the MSA's general provisions and the SOW's specific technical requirements will be resolved in favor of the MSA, which may not reflect the parties' operational intent. For example, if the MSA's standard of care (§ 3.2) were read to conflict with a more specific performance standard in the SOW, the MSA would govern.

**Recommendation.** If the parties are open to amendment, reverse the order of precedence so that the SOW controls over the MSA for technical and operational matters, with the Order Form controlling for commercial terms (fees, term, site). A typical structure would be: (a) Order Form (commercial terms); (b) SOW (technical/operational terms); (c) MSA (general terms); (d) DPA (data protection, controlling as to Customer Personal Data).

---

## 12. Refrigerant Recharge Cost Exclusion (Commercial)

**Documents:** SOW § 1.5(e)

**Issue.** The SOW excludes "the cost of refrigerant to recharge a system following a leak not attributable to Provider's workmanship." Leak detection, repair labor, and recordkeeping remain in scope, but the actual refrigerant is at Pelind's cost.

**Why it matters.** ASH-2 has six 1,500-ton centrifugal chillers. A significant refrigerant loss (e.g., a tube failure in a condenser or evaporator) could require several thousand pounds of refrigerant. At current market prices for HFC refrigerants (subject to EPA AIM Act phase-down regulations, which are driving prices upward), this could be a six-figure cost. Because the exclusion applies to leaks "not attributable to Provider's workmanship," the burden would be on Pelind to argue that a leak was caused by Reigaith's maintenance (or lack thereof) to recover the refrigerant cost.

**Recommendation.** Assess the historical refrigerant usage at ASH-2 (available from Reigaith's maintenance records under MSA § 3.3) to estimate the potential exposure. Consider negotiating a cap on the refrigerant cost pass-through or including a modest annual refrigerant allowance in the Monthly Service Fee.

---

## 13. Resident Technician Replacement Standard Is Vague (Operational)

**Documents:** Order Form § 3.4(d); MSA § 4.3

**Issue.** The Resident Technician (Bertrand K. Achebe-Lowry, per Site Contact Sheet § 5.3) is key personnel under MSA § 4.3. If the RT resigns or is terminated for cause, Reigaith is not required to give 30 days' notice but must "promptly replace" the individual "with a person of equivalent qualifications." The Order Form specifies that the RT must hold an EPA 608 Universal certification, have at least five years' experience in mission-critical chilled-water plants, and have manufacturer training on the specific chiller and CRAH models at ASH-2 (Order Form § 3.4(a)).

"Promptly" is not defined. "Equivalent qualifications" is not objectively specified beyond the § 3.4(a) criteria.

**Why it matters.** The Resident Technician is the first point of contact at the Site and performs routine rounds and minor PM tasks. A gap in coverage (even a short one) reduces the Site's immediate response capability. If "promptly" means 30 days or 60 days, Pelind could be without a dedicated on-site technician for a significant period.

**Recommendation.** Define "promptly" as a specific number of days (e.g., 10 Business Days) and require that the replacement meet the specific criteria in Order Form § 3.4(a), including OEM training on the exact equipment models at ASH-2. Require Reigaith to identify a qualified backup candidate in advance.

---

## 14. Annual Fee Adjustment Is One-Way (Minor)

**Documents:** Order Form § 5.5

**Issue.** The CPI-based annual adjustment "may be adjusted by Provider" — it is at Provider's option. If CPI is negative (deflation), Provider can simply choose not to reduce the fee. The 3% cap limits upward adjustments but does not create a floor for downward adjustments.

**Why it matters.** In a sustained deflationary period, Pelind would be paying above-market rates. This is a minor issue given current economic conditions, but it is structurally one-sided.

**Recommendation.** If renegotiating, make the adjustment mandatory (i.e., "shall be adjusted") so that negative CPI results in a fee reduction. Alternatively, add a floor (e.g., "no adjustment shall reduce the Monthly Service Fee by more than 2% in any year") to protect Reigaith, in exchange for making the adjustment mandatory in both directions.

---

## 15. Insurance Certificate: Waiver of Subrogation Not Extended to All Required Policies (Minor)

**Documents:** MSA § 13.2; Insurance Certificate Cover Letter § 5.4

**Issue.** MSA § 13.2 requires a waiver of subrogation in favor of Customer under: (a) the workers' compensation and employer's liability policy, (b) the commercial general liability policy, and (c) the umbrella policy. The insurance certificate (Section 5.4) confirms waivers under exactly those three policies.

However, the contractor's pollution liability policy (MSA § 13.1(g)) names Pelind as additional insured and primary/non-contributory (Cover Letter § 5.1(d)), but does **not** include a waiver of subrogation. MSA § 13.2 does not require one for the CPL policy, so this is technically compliant. But if a refrigerant release causes damage to Pelind's property and the CPL insurer pays Reigaith's claim, the insurer could subrogate against Pelind (as the property owner) unless a waiver is in place.

**Why it matters.** In a refrigerant or glycol release scenario, the CPL policy would be the primary coverage. If the insurer has a right of subrogation against Pelind (the property owner), Pelind could face a recovery claim from the insurer after the policy pays out. This is a theoretical risk given that the release would be caused by Reigaith's operations, not Pelind's negligence, but it creates an unnecessary layer of complexity.

**Recommendation.** Request that Reigaith add a waiver of subrogation in favor of Pelind under the contractor's pollution liability policy at the next renewal. This is a low-cost endorsement that eliminates the subrogation risk.

---

## 16. Items I Cannot Resolve From the Documents Alone

| # | Item | What I Need |
|---|---|---|
| A | Whether Pelind Holdings, Inc. "controls" Pelind Data Centers, LLC within the meaning of MSA § 1.1 | Corporate ownership structure / operating agreement of Pelind Data Centers, LLC |
| B | Whether Reigaith has acknowledged the Notice Letter (the acknowledgment page is unsigned in the folder) | Signed acknowledgment or confirmation of receipt |
| C | Whether any Customer Personal Data was actually processed between April 1 and June 15, 2026 (the DPA gap) | Site access logs, badge records, or portal entries from that period |
| D | Whether Pelind's tenant SLAs commit to restoration times shorter than Reigaith's contractual response times | Pelind's form tenant colocation agreement or SLA schedule |
| E | Whether Reigaith has any existing Change of Control or assignment that has already occurred | Reigaith's corporate records or notice of any assignment under MSA § 16.2 |
| F | The current status of the baseline condition survey report required by Order Form § 4.3 (due 15 Business Days after April 1, 2026, i.e., by approximately April 22, 2026) | Confirmation of delivery or the report itself |
| G | Whether the Maintenance Calendar required by SOW § 3.2 (due 15 Business Days after the Service Commencement Date) was delivered and approved | The approved Maintenance Calendar |
| H | Whether any service level failures have occurred to date and whether any Service Credits are owed | Monthly reports from April 2026 through the present |

---

## Summary of Priority Actions

1. **Immediately:** Address the Change of Control consent issue before the Ostrevak transaction closes (Issue 1).
2. **Before next quarterly business review:** Raise the Coverage Hours conflict and seek a written amendment (Issue 2).
3. **Before next quarterly business review:** Request Reigaith's acknowledgment of the DPA gap period and confirmation of no Security Incidents (Issue 3).
4. **At next amendment opportunity:** Negotiate changes to Provider's assignment right (Issue 4), exclusivity scope (Issue 5), and order of precedence (Issue 11).
5. **Calendar:** Mark December 1, 2030 as the start of the non-renewal notice window for Order Form No. 1 (Issue 7).