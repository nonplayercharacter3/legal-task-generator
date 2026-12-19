# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Pelind Data Centers, LLC – Review of Reigaith Thermal Services Agreement Documents: Issues and Recommendations

---

## I. CRITICAL ISSUES

### 1. Conflicting "Coverage Hours" Definitions Create a Gap in Priority 1 Response Obligations Outside Business Hours

**Documents and Sections:** Order Form No. 1, § 2.1; SOW ASH-2-01, § 2.1; SOW § 4.2; MSA § 2.3.

**Issue.** The Order Form defines "Coverage Hours" as 7:00 a.m. to 7:00 p.m., Monday through Friday (Order Form § 2.1). The SOW defines "Coverage Hours" as 24 hours a day, 7 days a week, 365 days a year (SOW § 2.1). These definitions are irreconcilable. Under the MSA's order of precedence, the Order Form controls (MSA § 2.3(a)), so "Coverage Hours" means business days and hours only.

SOW § 4.2 states: "For any Priority 1 Event **occurring during Coverage Hours**, Provider shall: (a) provide Acknowledgment within 15 minutes… (c) achieve On-Site Arrival within four hours…" The SOW contains no separate response-time requirement for Priority 1 Events occurring outside Coverage Hours. The Resident Technician is only required to be present during Coverage Hours (Order Form § 3.4(a)).

**Why It Matters.** ASH-2 is a 24/7 mission-critical data center. A chiller failure at 3:00 a.m. on a Saturday would not trigger the 15-minute acknowledgment or 4-hour on-site arrival obligations. Provider would still have general duties under MSA §§ 3.1–3.2 and could not suspend emergency repair (MSA § 15.5), but there would be no contractual response time, no service credit for a late response (SL-1 and SL-2 in SOW § 6.1 are measured against the § 4.2 times, which don't apply), and no basis for the termination right in MSA § 15.4 (which requires failure of a "critical service level" as measured in the SOW).

**Recommendation.** Amend SOW § 2.1 to conform the "Coverage Hours" definition to 24/7/365, or add a separate SOW provision specifying response times for Priority 1 Events outside the Order Form's Coverage Hours. At minimum, add language to SOW § 4.2 making the Priority 1 response obligations apply regardless of time of day. Given the data center operates continuously, the parties almost certainly intended 24/7 coverage for emergency response; the definitional conflict is likely a drafting error.

---

### 2. Pending Change of Control – No Consent Sought Under MSA § 16.3

**Documents and Sections:** MSA §§ 1.1 ("Change of Control"), 16.3; Notice Letter dated October 5, 2026, § 2.

**Issue.** The Notice Letter discloses that Pelind's parent, Pelind Holdings, Inc., is being acquired by Ostrevak Digital Infrastructure Fund III, L.P., expected to close on or about January 15, 2027. MSA § 16.3 provides: "A party that will undergo a Change of Control, whether such Change of Control occurs directly or indirectly, shall obtain the prior written consent of the other party before the Change of Control takes effect." The defined term "Change of Control" (MSA § 1.1) captures acquisition of more than 50% of voting equity "of that party **or of any entity that directly or indirectly controls that party**." An acquisition of Pelind Holdings by Ostrevak would constitute a Change of Control of Pelind Data Centers, LLC.

The Notice Letter does not request Reigaith's consent. It only asks Reigaith to treat the transaction as Confidential Information.

**Why It Matters.** If the acquisition closes without Reigaith's prior written consent, Reigaith may terminate the MSA and all Order Forms by 30 days' notice, deliverable at any time within 180 days after Reigaith "becomes aware" of the Change of Control (MSA § 16.3). Reigaith received the Notice Letter on or about October 5, 2026, so it could arguably be deemed "aware" now. The 180-day window from October 5, 2026 would expire approximately April 3, 2027. Even if awareness is measured from the closing date (January 15, 2027), Reigaith could terminate by approximately July 14, 2027. Termination would end the exclusive maintenance arrangement for ASH-2 at the worst possible time – during an ownership transition.

**Recommendation.** Pelind should request Reigaith's written consent under § 16.3 before the Ostrevak transaction closes. This can be done by a short letter referencing § 16.3, confirming that the Change of Control will not affect Pelind's ability to perform its obligations, and asking Reigaith to confirm consent. If Reigaith withholds consent, Pelind should negotiate the terms (e.g., a most-favored-customer provision or a transition period) before closing. This should be treated as a condition to closing.

---

### 3. Asymmetric Assignment Rights – Provider May Assign Without Consent

**Documents and Sections:** MSA §§ 16.1, 16.2.

**Issue.** MSA § 16.1 prohibits Customer from assigning without Provider's prior written consent. MSA § 16.2 provides: "Provider may assign or transfer this Agreement, in whole or in part, to any person **without Customer's consent** upon written notice to Customer." The only protection is that the assignee must assume Provider's obligations in writing.

**Why It Matters.** Pelind has committed to a 60-month exclusive relationship (MSA § 5.3) involving physical access to a secure data center, remote access to BMS/DCIM systems, and handling of Customer Personal Data. Reigaith could assign the entire contract – or just the ASH-2 engagement – to an unknown third party (e.g., a larger HVAC firm, a private-equity-backed competitor, or even a Pelind tenant's other vendor) with mere notice. Pelind would have no right to vet the assignee's qualifications, security posture, financial stability, or compatibility with its own clients. The background check requirement (MSA § 4.2) and security obligations (MSA § 9.3) would bind the assignee, but Pelind had no role in selecting it.

**Recommendation.** Negotiate an amendment to § 16.2 requiring Customer's prior written consent (not to be unreasonably withheld) for any assignment by Provider, or at minimum a right to terminate the affected Order Form within 90 days after notice of assignment if Customer reasonably objects to the assignee. If Reigaith resists, seek a compromise: consent required for assignment of the entire Agreement, but notice-only for assignment of a single Order Form, with a termination right.

---

### 4. DPA Gap – 75 Days of Personal Data Processing Without a DPA

**Documents and Sections:** MSA § 9.5; Order Form § 4.1 (Service Commencement Date: April 1, 2026); DPA § 12.1 (DPA Effective Date: June 15, 2026); DPA Recital B.

**Issue.** Services commenced April 1, 2026. The DPA was not executed until June 15, 2026. During that 75-day period, Provider was performing Services that necessarily involved processing Customer Personal Data – Site access records, visitor logs, work order records identifying Customer personnel, badge numbers, escort records (DPA Annex 1, items 2(a)–(f)). MSA § 9.5 provides that the parties "shall comply with the DPA," but the DPA did not yet exist. DPA § 12.1 states it "takes effect on the DPA Effective Date" with no retroactive application.

**Why It Matters.** Under the Virginia Consumer Data Protection Act and the New York SHIELD Act (both listed in DPA § 1.1 as Applicable Data Protection Laws), a controller that shares personal data with a service provider must have a contract in place imposing specific obligations. The absence of a DPA from April 1 to June 15, 2026 could constitute a compliance gap. If a Security Incident occurred during that period involving personal data processed without a DPA, Pelind could face regulatory exposure and would lack the contractual remedies (indemnification, cost-shifting under DPA § 7.5, audit rights) that the DPA provides.

**Recommendation.** Confirm with Pelind's privacy team whether any personal data was actually processed during the gap period (it almost certainly was, given Site access). If so, document the remediation: the DPA's execution on June 15, 2026 cured the going-forward gap. Consider whether a retroactive acknowledgment or amendment is warranted. For future Order Forms or Sites, ensure the DPA (or an amendment extending its scope) is executed before services commence.

---

### 5. "Security Incident" Definition Excludes Non-Personal-Data Cyber Events from Liability Cap Carve-Out

**Documents and Sections:** MSA § 11.3(c); DPA § 1.1 ("Security Incident"); MSA § 1.2.

**Issue.** MSA § 11.3(c) excludes "Losses arising from a Security Incident" from the liability cap (§ 11.1) and the consequential damages waiver (§ 11.2). The term "Security Incident" is not defined in the MSA itself. Under MSA § 1.2, undefined capitalized terms take their meaning from "the applicable Order Form, Statement of Work or DPA, as the case may be." The only definition in the document set is in DPA § 1.1: "any breach of security leading to the accidental, unauthorized or unlawful destruction, loss, alteration, disclosure of, or access to, **Customer Personal Data** processed by Provider or any Subprocessor."

**Why It Matters.** A ransomware attack on the BMS or DCIM platform that disrupts cooling operations but does not expose personal data would not be a "Security Incident" under the DPA definition. Losses from such an event – including tenant damages, lost revenue, and emergency repair costs – would be subject to the $2.2M cap (12 months of fees) and the consequential damages exclusion. For a data center, the most damaging cyber events are often those that disrupt operations (e.g., manipulating chiller setpoints, disabling alarms) without necessarily exfiltrating personal data.

**Recommendation.** Add a standalone definition of "Security Incident" in the MSA (or in a new section) that covers any unauthorized access to, or disruption of, Customer Systems, regardless of whether Customer Personal Data is affected. Alternatively, amend MSA § 11.3(c) to read "Losses arising from a Security Incident or from Provider's breach of its obligations under Section 9.3." This would capture BMS/DCIM compromises within the cap carve-out.

---

### 6. No Provider Indemnity for Third-Party Property Damage Claims

**Documents and Sections:** MSA § 12.1.

**Issue.** MSA § 12.1 requires Provider to indemnify Customer against third-party Claims "to the extent arising from: (a) [IP infringement] or (b) bodily injury, including death, of any person to the extent caused by the negligent acts or omissions or willful misconduct of Provider or any Provider Personnel." There is no indemnity for third-party claims arising from property damage.

**Why It Matters.** ASH-2 is a multi-tenant colocation facility. If Reigaith's negligent maintenance (e.g., a refrigerant leak, a water treatment chemical spill, or a failed chiller causing overheating) damages a tenant's IT equipment, the tenant will sue Pelind as the facility operator. Pelind has no contractual indemnity from Reigaith for that third-party property damage claim. Pelind's only recourse is a direct breach-of-contract claim against Reigaith under MSA §§ 8.2(a) and 3.1, subject to the $2.2M cap (§ 11.1) and the consequential damages exclusion (§ 11.2). The tenant's claim against Pelind is not capped by the MSA (it's a third-party claim, not a claim between the MSA parties), so Pelind could owe the tenant far more than it can recover from Reigaith.

**Recommendation.** Add a property damage limb to MSA § 12.1: "or (c) damage to property of any person to the extent caused by the negligent acts or omissions or willful misconduct of Provider or any Provider Personnel." This is a standard provision in data center maintenance agreements and is likely already covered by Reigaith's CGL insurance (which includes property damage), so the insurance cost to Reigaith should be minimal.

---

### 7. Auto-Renewal with a 15-Day Non-Renewal Notice Window

**Documents and Sections:** Order Form § 4.2; MSA § 17.1.

**Issue.** Order Form § 4.2 provides for automatic renewal for successive 60-month periods "unless either party delivers written notice of non-renewal… during the **15-day period ending 120 days before** the expiration of the then-current term." For the Initial Term (ending March 31, 2031), the non-renewal window is approximately November 16 – December 1, 2030. Missing this 15-day window locks Pelind in for another 60 months (to March 31, 2036).

**Why It Matters.** A 15-day window to make a decision with a 5-year consequence is operationally risky. If the person responsible is on leave, if the matter is in a committee queue, or if the notice is prepared but not sent within the window, Pelind is bound for another decade. The notice must also comply with MSA § 17.1 (written, delivered by hand/courier/certified mail, with email requiring a hard-copy backup within 2 Business Days), adding logistical complexity.

**Recommendation.** (a) Calendar the non-renewal deadline immediately (November 16, 2030) with multiple internal reminders starting 6 months prior. (b) Negotiate an amendment extending the window to 60 days (i.e., notice must be given during the 60-day period ending 180 days before term expiration). (c) Alternatively, add a provision that either party may non-renew on 12 months' notice at any time, eliminating the fixed window.

---

### 8. Exclusivity Extends to All Customer Facilities, Not Just ASH-2

**Documents and Sections:** MSA § 5.3; Order Form § 1.1 (Site = ASH-2 only).

**Issue.** MSA § 5.3 provides: "During the Term, Customer shall not, and shall cause its Affiliates not to, engage, retain or permit any person other than Provider to perform Cooling Services **at any Customer Facility**." "Customer Facility" is defined in MSA § 1.1 as "any data center or other facility owned, leased, operated or managed by Customer or any of its Affiliates, **wherever located**." The Term runs until the last Order Form expires (MSA § 15.1), and with auto-renewals, could extend for decades.

**Why It Matters.** Pelind is prohibited from using any other cooling service provider at any of its data centers – present or future – for the duration of the Term. If Pelind opens a new facility in another state or acquires another data center operator, it must use Reigaith for cooling services there, even though the Order Form and SOW are scoped to ASH-2. The Fees, service levels, and technical specifications in the Order Form/SOW are tailored to ASH-2's equipment; applying them to a different facility with different equipment would require new Order Forms and SOWs, but the exclusivity obligation attaches regardless.

**Recommendation.** Amend § 5.3 to limit exclusivity to the Site identified in the applicable Order Form (i.e., ASH-2). If Pelind wants the option to use Reigaith at other facilities, that should be addressed in separate Order Forms with their own commercial terms. As drafted, the exclusivity is a company-wide, indefinite lock-in that goes well beyond the scope of the services actually ordered.

---

## II. SIGNIFICANT ISSUES

### 9. Order of Precedence Places MSA Above SOW

**Documents and Sections:** MSA § 2.3.

**Issue.** The order of precedence is: (a) Order Form; (b) MSA; (c) SOW; (d) DPA. The SOW – which contains the detailed technical specifications, response times, maintenance frequencies, and service levels – has lower priority than the MSA's general provisions.

**Why It Matters.** If the SOW imposes a more stringent requirement than the MSA, the MSA's less stringent requirement controls. For example, MSA § 3.2 sets a general "standard of care" for "Tier III or higher" facilities. If the SOW specifies a more rigorous standard for ASH-2 (a facility with liquid cooling and high-density deployments), the MSA's general standard would override it. Similarly, MSA § 3.3 requires maintenance records to be made available "within five Business Days after Customer's request," while SOW § 3.6 requires recording in the portal "within two Business Days after completion." These aren't directly in conflict (one is about recording, the other about production on request), but the hierarchy creates uncertainty in close cases.

**Recommendation.** Amend MSA § 2.3 to place the SOW above the MSA in the order of precedence (i.e., (a) Order Form; (b) SOW; (c) MSA; (d) DPA). The SOW is the more specific document and should control technical and operational matters. The MSA should govern general legal terms (liability, indemnity, confidentiality, termination).

---

### 10. Liability Cap Likely Inadequate for Data Center Operations

**Documents and Sections:** MSA § 11.1; Order Form § 5.1.

**Issue.** The aggregate liability cap is "the total fees paid or payable in the 12 months preceding the event giving rise to the claim." With a Monthly Service Fee of $186,500, the base cap is approximately $2,238,000 per year (plus any T&M charges). The cap applies per Order Form.

**Why It Matters.** A single cooling failure in a data hall can cause: (a) damage to tenant IT equipment from overheating (six to seven figures per rack); (b) tenant SLA credits and termination rights; (c) business interruption for Pelind's clients; and (d) regulatory notification costs. Total losses from a single event could easily exceed $10M–$50M. The $2.2M cap, combined with the consequential damages exclusion (§ 11.2), means Pelind's recovery for ordinary negligence is a small fraction of potential losses. The cap carve-outs (§ 11.3) cover gross negligence, fraud, willful misconduct, Security Incidents (narrowly defined – see Issue 5), and indemnification obligations – but not ordinary negligence causing property damage or business interruption.

**Recommendation.** (a) Seek to increase the cap to at least 24 months of fees or a fixed dollar amount (e.g., $5M–$10M) for claims arising from Provider's negligence in performing the Services. (b) Add a super-cap (e.g., 2x the general cap) for claims arising from Provider's failure to meet critical service levels or from a Priority 1 Event caused by Provider's breach. (c) Ensure the insurance program (which provides $10M umbrella, $5M professional liability, $5M cyber) backs the increased cap. The insurance is in place; the contractual cap just needs to align with it.

---

### 11. Consequential Damages Exclusion May Bar Pelind's Most Significant Losses

**Documents and Sections:** MSA § 11.2.

**Issue.** Neither party is liable for "indirect, incidental, consequential, special, exemplary or punitive damages, or for any loss of profits, revenue or business opportunity."

**Why It Matters.** For a colocation operator, the primary financial impact of a cooling failure is consequential: tenant SLA credits, lost revenue from downtime, costs of emergency workarounds (portable cooling, generator fuel), and reputational harm leading to tenant attrition. Direct damages (cost to repair the chiller) are relatively modest. The exclusion, combined with the cap, means Pelind bears most of the economic risk of Provider's ordinary negligence.

**Recommendation.** This is a standard provision and difficult to eliminate entirely. However, consider: (a) carving out "loss of revenue" from the exclusion where the loss is directly caused by a Priority 1 Event resulting from Provider's breach; (b) clarifying that tenant SLA credits paid by Customer to its clients are "direct damages" (not consequential) for purposes of § 11.2; or (c) increasing the insurance limits to backstop the excluded losses (the $10M umbrella and $5M professional liability policies should respond to third-party tenant claims, which would reduce Pelind's net exposure).

---

### 12. No Service Credit for Priority 1 Resolution Time

**Documents and Sections:** SOW §§ 4.2, 6.1.

**Issue.** SOW § 4.2 requires Provider to "use all commercially reasonable efforts to achieve Resolution of any Priority 1 Event within eight hours after On-Site Arrival." This is an efforts standard, not a hard target. The service level table (SOW § 6.1) includes credits for Priority 1 Acknowledgment (SL-1, 2% of Monthly Fee) and On-Site Arrival (SL-2, 5% of Monthly Fee), but no credit for Resolution. Compare with Priority 2, where Resolution within 24 hours is SL-4 (1% credit, though not "Critical").

**Why It Matters.** Provider can arrive on site within 4 hours (meeting SL-2) and then take 48 hours to resolve the event without any financial penalty. For a data hall operating at reduced cooling capacity, every hour of unresolved failure increases the risk of equipment damage and tenant impact. The "commercially reasonable efforts" language provides no objective measure and no remedy.

**Recommendation.** Add a service level for Priority 1 Resolution (e.g., "Resolution within 8 hours of On-Site Arrival," target 95%, Critical: Yes, credit: 5% of Monthly Service Fee per failure). If Provider resists a hard target, at minimum make the 8-hour resolution a contractual obligation (not an efforts standard) with a right to terminate under MSA § 15.4 if missed repeatedly.

---

### 13. Claims-Made Insurance Policies – No Contractual Obligation to Maintain Retroactive Date

**Documents and Sections:** MSA § 13.1; Insurance Certificate Cover Letter, §§ 4.5, 4.6, 8.2.

**Issue.** The professional liability and technology E&O/cyber policies are claims-made. The cover letter states that Reigaith "has instructed" the broker to maintain retroactive dates and continuity of coverage at each renewal, and to place an extended reporting period if continuous renewal is unavailable. However, this is the broker's description of Reigaith's instructions – it is not a contractual obligation in the MSA. MSA § 13.1 requires Reigaith to "maintain" the specified insurance "throughout the Term and for at least two years thereafter," but does not specifically address the mechanics of claims-made policies (retroactive dates, extended reporting periods, prior-acts coverage on renewal).

**Why It Matters.** If Reigaith switches insurers at a renewal and the new policy has a later retroactive date, claims arising from work performed before the new retroactive date would not be covered. If Reigaith lets the policy lapse even briefly, the same gap arises. The "two years thereafter" tail in § 13.1 is meaningless for a claims-made policy if the retroactive date isn't preserved. Pelind could be left without insurance coverage for a claim arising from, say, a design error in a root cause analysis performed in year 3 that isn't discovered until year 6.

**Recommendation.** Add a specific provision to MSA § 13 (or the Order Form) requiring Provider to: (a) maintain the same or earlier retroactive date on any claims-made policy throughout the Term and the two-year tail; (b) if replacing a claims-made policy, obtain full prior-acts coverage or an extended reporting period of not less than two years; and (c) provide evidence of compliance at each renewal. Make failure to maintain continuous claims-made coverage a material breach.

---

### 14. Broad OEM Subcontractor Exception

**Documents and Sections:** MSA § 4.5.

**Issue.** Provider may "engage original equipment manufacturers and their authorized service agents for specialized repair work on their equipment **without** [Customer's] prior written consent." The exception is not limited to specific OEMs, specific equipment, or specific types of repair. "Specialized repair work" is not defined.

**Why It Matters.** Reigaith could engage any OEM (Trane, Carrier, York, etc.) or their agents for work it characterizes as "specialized," without Pelind's consent. These individuals would access the Site, potentially connect to Customer Systems, and handle Customer Personal Data – all without Pelind having vetted them. While MSA § 4.5 requires flow-down of confidentiality, security, and site compliance obligations, and § 4.2 requires background checks, Pelind has no approval right over who the OEM sends.

**Recommendation.** Narrow the exception: (a) limit it to "emergency repair work" or "work requiring OEM-specific diagnostic tools or proprietary software"; (b) require Provider to give Customer at least 5 Business Days' prior notice (or immediate notice in an emergency) identifying the OEM personnel, their scope of work, and confirmation that background checks are complete; (c) require the OEM personnel to comply with all Site access procedures in the contact sheet.

---

### 15. Service Credit Monthly Cap of 20%

**Documents and Sections:** SOW § 6.3; Order Form § 5.1.

**Issue.** Total Service Credits for any month are capped at 20% of the Monthly Service Fee, i.e., $37,300.

**Why It Matters.** In a month with multiple Priority 1 Events (each triggering SL-1 and SL-2 failures at 2% and 5% respectively = 7% per event), three Priority 1 Events would generate 21% in credits – exceeding the cap. The cap limits Pelind's recovery even in a month of repeated serious failures. More importantly, service credits are characterized as "a price adjustment reflecting the reduced value of the Services" and "not an exclusive remedy" (MSA § 11.4), so they don't preclude a damages claim. But in practice, $37,300 in credits against a potential $5M+ loss from a cooling failure is a modest deterrent.

**Recommendation.** Increase the monthly cap to 30% or 40%, or remove the cap for Critical service levels (SL-1, SL-2, SL-3). Alternatively, add a provision that if the monthly cap is reached in three or more months in a rolling six-month period, Customer may terminate under MSA § 15.4 regardless of whether the same specific SL was failed each month.

---

### 16. Spare Parts Replenishment – Open-Ended Manufacturer Lead Time Exception

**Documents and Sections:** SOW § 8.2; MSA § 7.4.

**Issue.** SOW § 8.2 requires replenishment "within ten Business Days after use, **or within such longer period as the manufacturer's lead time requires**." There is no maximum lead time, no requirement to maintain buffer stock for long-lead items, and no service level consequence for failure to replenish.

**Why It Matters.** If a critical chiller control board is used in a repair and the OEM lead time is 16 weeks, the Site operates without that spare part for 16 weeks. If the same chiller model fails again in the interim, there is no spare, potentially extending a Priority 1 Event resolution well beyond the 8-hour target. The SOW requires Provider to "use commercially reasonable efforts to source an equivalent part in the interim," but an "equivalent" non-OEM part could violate the warranty preservation obligation in MSA § 7.5.

**Recommendation.** (a) Cap the manufacturer lead time exception at 30 days, with Provider required to source an interim solution (loaner part, OEM expedited shipping, or equivalent part with Customer's written approval). (b) Require Provider to notify Customer in writing when a long-lead part is drawn, with the expected replenishment date. (c) Add a service credit or fee reduction for periods when the spare parts inventory is below the minimum levels in SOW Exhibit B.

---

## III. MODERATE AND PRACTICAL ISSUES

### 17. DPA Security Incident Notification Goes to Site Representative, Not Privacy Office

**Documents and Sections:** DPA § 7.1; Contact Sheet § 10.4.

**Issue.** DPA § 7.1 requires Provider to notify "Customer's Site representative and to Customer's notice address under Section 17.1 of the MSA" of a Security Incident. The Contact Sheet (§ 10.4) confirms this and adds that Reigaith "may also send a courtesy copy to privacy@pelinddc.com." The Privacy Office is not a required notification recipient.

**Why It Matters.** A data breach involving Customer Personal Data triggers Pelind's own obligations under state breach notification laws (Va. Code § 18.2-186.6; N.Y. Gen. Bus. Law § 899-aa) with strict deadlines. The Privacy Office needs to be in the loop immediately to assess notification obligations, engage counsel, and coordinate with regulators. Receiving only a "courtesy copy" creates a risk that the Privacy Office learns of a breach later than the Site representative, delaying Pelind's own compliance response.

**Recommendation.** Amend DPA § 7.1 to require notification to the Privacy Office (privacy@pelinddc.com) as a primary recipient, not a courtesy copy. Alternatively, add a provision that the Site representative must immediately notify the Privacy Office upon receiving a Security Incident notification, with a defined time (e.g., within 1 hour).

---

### 18. Delegated After-Hours Approvals – Broad Authority to Shift Supervisors

**Documents and Sections:** Contact Sheet § 4.3; MSA § 7.2; Order Form § 3.4(c).

**Issue.** Contact Sheet § 4.3 states that the Site representative "has delegated those approvals to the Critical Facilities Manager, Mechanical and to **each Critical Facilities Supervisor while on shift**," including approval of methods of procedure, confirmation of Resolution, authorization of Additional Work, and approval of after-hours Resident Technician coverage.

**Why It Matters.** A Critical Facilities Supervisor on night shift has authority to authorize Additional Work (billed at T&M rates up to $450/hour for a mechanical engineer on Holidays, per Order Form § 5.3) and to approve after-hours Resident Technician presence. If a supervisor approves work that is later determined to be unnecessary or outside scope, Pelind is contractually bound to pay. The delegation is broad and not limited by dollar threshold or type of work.

**Recommendation.** Add limitations to the delegation: (a) cap after-hours Additional Work authorizations at a dollar threshold (e.g., $5,000) without escalation to the Critical Facilities Manager; (b) require after-the-fact written confirmation by the Site representative or Critical Facilities Manager within 24 hours for any Additional Work authorization exceeding the threshold; (c) log all after-hours authorizations in the maintenance portal with the authorizing individual's name and the authorization number.

---

### 19. Force Majeure – 15-Day Wait Before Substitute Services

**Documents and Sections:** MSA § 19.1.

**Issue.** If a Force Majeure Event prevents Provider from performing "any material part of the Services for more than 15 consecutive days," Customer may procure substitute services. For the first 15 days, Customer is stuck paying full Fees with reduced or no service, and has no right to engage a third party.

**Why It Matters.** In a data center, 15 days without preventive maintenance or remote monitoring could allow a developing fault to escalate into a catastrophic failure. The "equitable reduction" in Fees for the substitute-services period is undefined – it doesn't specify whether the reduction is proportional to the services not performed or a fixed percentage.

**Recommendation.** (a) Reduce the 15-day threshold to 5 consecutive days for monitoring and alarm response services (the most time-sensitive). (b) Define "equitably reduced" – e.g., Fees reduced by the percentage of services not performed, as measured against the SOW scope. (c) Clarify that Customer's right to procure substitute services does not constitute a breach of the exclusivity obligation in § 5.3.

---

### 20. Single Point of Failure for Remote Access Administration

**Documents and Sections:** Contact Sheet § 10.2; MSA § 9.3(a), (e).

**Issue.** All requests for new remote access accounts and notices of personnel changes (triggering credential revocation under MSA § 9.3(e)) must be sent to a single individual: Mireille A. Contreras, OT Security Lead (mcontreras@pelinddc.com).

**Why It Matters.** If Ms. Contreras is unavailable (illness, vacation, departure), Reigaith cannot obtain new accounts or notify Pelind of personnel changes. This could delay onboarding of new Reigaith technicians or, more critically, delay revocation of credentials for departed Reigaith personnel – a security risk. MSA § 9.3(e) requires Provider to "promptly notify Customer of any change in the Provider Personnel holding remote-access credentials so that Customer may revoke credentials no longer required." If the notification goes to an unavailable person, revocation is delayed.

**Recommendation.** Add a backup contact for remote access administration in the Contact Sheet. Alternatively, designate the Pelind Security Operations team (secops@pelinddc.com, staffed 24 hours) as an alternate recipient for credential change notices, with the OT Security Lead as the primary.

---

### 21. Chiller Tube Testing – Two-Year Interval Per Unit

**Documents and Sections:** SOW § 3.3(a).

**Issue.** Eddy-current testing of chiller condenser and evaporator tubes is performed "on a rotating basis so that each chiller is tested at least once every two years." With 6 chillers, approximately 3 are tested per year.

**Why It Matters.** A tube failure in a water-cooled chiller can cause cross-contamination between the condenser water loop (potentially containing treatment chemicals, biological growth) and the chilled water loop (supplying cooling to data halls). This can lead to fouling, corrosion, and secondary failures across the chilled water distribution system. A two-year detection interval means a developing tube crack could go unnoticed for up to 24 months. Quarterly "refrigerant leak inspection" (SOW § 3.3(a)) addresses the refrigerant side, not the water-side tubes.

**Recommendation.** If the OEM recommends annual tube testing, amend SOW § 3.3(a) to require annual testing for all chillers (or at minimum, testing of any chiller that has had a water-side incident). If the OEM recommendation supports a two-year rotating schedule, document that recommendation in the Maintenance Calendar and confirm with the OEM that it is adequate for the specific chiller models at ASH-2.

---

### 22. Notice Letter – Unilateral Change to Invoice Receipt Rules

**Documents and Sections:** Notice Letter § 4.3; MSA § 6.3.

**Issue.** The Notice Letter provides that invoices sent only to the retired mailbox (ap@pelinddc.com) after January 31, 2027 "will not be treated as received for purposes of the payment period in Section 6.3 of the MSA until they are resubmitted to payables@pelinddc.com." This effectively resets the 45-day payment clock if Reigaith uses the wrong address.

**Why It Matters.** While this is Pelind's own letter (so it binds Pelind, not Reigaith), it creates a potential dispute mechanism: if Reigaith sends an invoice to the old address in February 2027 and Pelind's shared-services team doesn't process it for 30 days (because it was "not received" until resubmission), Reigaith could argue the payment was late and assert interest under MSA § 6.5. More practically, it gives Pelind leverage to delay payment by claiming non-receipt – but also exposes Pelind to a good-faith dispute if Reigaith can show it followed the address in the MSA.

**Recommendation.** This is low-risk given the transition period (forwarding in place until January 31, 2027). Ensure the shared-services team is operational and monitoring payables@pelinddc.com well before November 1, 2026. Confirm that Reigaith has acknowledged the letter (the acknowledgment copy is enclosed but unsigned in the file). If Reigaith has not returned the signed acknowledgment, follow up.

---

## IV. ITEMS THAT CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE

### 23. Whether Reigaith Has Acknowledged the Notice Letter

The Notice Letter includes an acknowledgment copy for Reigaith to countersign and return by October 23, 2026. The document in the file shows the acknowledgment block is **unsigned**. It is unclear whether Reigaith returned a signed acknowledgment separately or whether the deadline has passed without response. If Reigaith has not acknowledged, the updated contacts (particularly the new billing address effective November 1, 2026) may not be operationally confirmed, creating risk of misdirected invoices during the transition.

**Action:** Confirm whether a signed acknowledgment was received. If not, send a follow-up.

### 24. Whether Pelind Has Delivered a Sales Tax Exemption Certificate

Notice Letter § 7.3 states: "To the extent Pelind has previously delivered a valid exemption or resale certificate for purposes of Section 6.6 of the MSA, that certificate remains in effect." It is unclear from the documents whether such a certificate was ever delivered. If not, Reigaith may be adding sales/use tax to invoices, increasing Pelind's costs.

**Action:** Confirm with Pelind's tax team whether an exemption certificate is on file with Reigaith. If not, deliver one before the first invoice under the new billing process (November 1, 2026).

### 25. Baseline Condition Survey Report

Order Form § 4.3 requires Provider to deliver a baseline condition survey report "within 15 Business Days after the Service Commencement Date" (i.e., by approximately April 22, 2026). SOW Exhibit A requires a "detailed asset register identifying each item by manufacturer, model, serial number and Customer asset tag" delivered within the same period. The documents in the file do not include this report.

**Action:** Confirm the report was delivered. If not, it is an outstanding Provider obligation. The report is important because it establishes the pre-existing condition of the equipment – critical for any future dispute about whether damage or degradation was caused by Provider's work or was pre-existing.

### 26. First Annual Condition Assessment

Order Form § 6.4 requires a written condition assessment "within 60 days after each anniversary of the Service Commencement Date." The first anniversary is April 1, 2027. This is not yet due, but it should be calendared.

### 27. Whether the Maintenance Calendar Has Been Delivered and Approved

SOW § 3.2 requires Provider to deliver a Maintenance Calendar "within 15 Business Days after the Service Commencement Date" for Customer's approval. The documents do not include this calendar. Without it, it is difficult to verify that Provider is meeting the PM Completion Rate (SL-6) or that the Maintenance Calendar properly avoids change-freeze periods (SOW § 3.2; Contact Sheet § 11.2).

**Action:** Confirm the Maintenance Calendar was delivered and approved. Obtain a copy for the file.

### 28. Reigaith's Business Continuity Plan Summary

MSA § 19.2 requires Provider to "maintain and test at least annually a business continuity and disaster recovery plan" and to "provide a summary of the plan to Customer on request." There is no indication in the documents that a summary has been provided or requested.

**Action.** Request the BCP summary from Reigaith, particularly given the 24/7 nature of the Services. Verify that the plan addresses continuity of remote monitoring and dispatch if Reigaith's own facilities or systems are disrupted.

### 29. Insurance – Whether the Initial Certificate Was Delivered Before Service Commencement

MSA § 13.3 requires Provider to deliver certificates "before commencing any Services." The cover letter (Section 1.2) states: "We delivered the certificate for the expiring program period before the Service Commencement Date under the Order Form." However, the initial certificate is not in the file.

**Action.** Obtain and file the initial certificate (pre-November 1, 2026 policy period) to confirm compliance with § 13.3. Verify that it met all requirements in § 13.1.

### 30. Whether Reigaith's Account Manager (Celestine A. Marrow) Is Still in Role

The Order Form (§ 3.6) and multiple other documents identify Celestine A. Marrow as the Account Manager and Regional Service Director. The Notice Letter (§ 12) assumes her role is unchanged. The Contact Sheet (Revision 4, November 2, 2026) still lists her. However, if she has departed or been reassigned since November 2, 2026, the escalation path (Contact Sheet § 7.1, Level 3) and the quarterly business review process (Order Form § 6.3) would be affected. MSA § 4.3 requires 30 days' notice for reassignment of key personnel.

**Action.** Confirm Ms. Marrow's continued role. If she has been reassigned, verify that proper notice was given and that a qualified replacement has been identified.

---

## V. SUMMARY TABLE

| # | Issue | Severity | Document(s) |
|---|---|---|---|
| 1 | Coverage Hours conflict – no Priority 1 SLAs outside business hours | **Critical** | Order Form § 2.1; SOW §§ 2.1, 4.2 |
| 2 | Change of Control consent not sought | **Critical** | MSA § 16.3; Notice Letter § 2 |
| 3 | Provider may assign without Customer consent | **Critical** | MSA § 16.2 |
| 4 | 75-day DPA gap (Apr 1 – Jun 15, 2026) | **Critical** | DPA § 12.1; Order Form § 4.1 |
| 5 | "Security Incident" limited to Personal Data – BMS cyber events capped | **Critical** | MSA § 11.3(c); DPA § 1.1 |
| 6 | No indemnity for third-party property damage | **High** | MSA § 12.1 |
| 7 | 15-day non-renewal window for 60-month auto-renewal | **High** | Order Form § 4.2 |
| 8 | Exclusivity extends to all Customer Facilities | **High** | MSA §§ 5.3, 1.1 |
| 9 | MSA precedence over SOW | **Moderate** | MSA § 2.3 |
| 10 | Liability cap (~$2.2M) likely inadequate | **High** | MSA § 11.1 |
| 11 | Consequential damages exclusion | **Moderate** | MSA § 11.2 |
| 12 | No service credit for Priority 1 Resolution | **Moderate** | SOW §§ 4.2, 6.1 |
| 13 | Claims-made policies – no contractual retroactive date obligation | **Moderate** | MSA § 13.1; Cover Letter § 8.2 |
| 14 | Broad OEM subcontractor exception | **Moderate** | MSA § 4.5 |
| 15 | 20% monthly service credit cap | **Moderate** | SOW § 6.3 |
| 16 | Open-ended spare parts replenishment lead time | **Moderate** | SOW § 8.2 |
| 17 | DPA breach notification – Privacy Office only courtesy copy | **Moderate** | DPA § 7.1; Contact Sheet § 10.4 |
| 18 | Broad after-hours delegation to shift supervisors | **Low-Moderate** | Contact Sheet § 4.3 |
| 19 | 15-day Force Majeure wait before substitute services | **Low-Moderate** | MSA § 19.1 |
| 20 | Single point of failure – remote access admin | **Low** | Contact Sheet § 10.2 |
| 21 | Two-year chiller tube testing interval | **Low** | SOW § 3.3(a) |
| 22 | Invoice receipt rule change (post-Jan 31, 2027) | **Low** | Notice Letter § 4.3 |
| 23–30 | Unresolved items requiring confirmation | **Various** | See above |

---

## VI. RECOMMENDED NEXT STEPS (PRIORITY ORDER)

1. **Immediately:** Seek Reigaith's written consent to the Ostrevak Change of Control under MSA § 16.3 before the January 15, 2027 closing. (Issue 2)
2. **Immediately:** Calendar the Order Form non-renewal notice deadline (approximately November 16, 2030) with internal reminders starting Q3 2030. (Issue 7)
3. **Before next QBR:** Raise the Coverage Hours definitional conflict with Reigaith and propose a SOW amendment. (Issue 1)
4. **Before next QBR:** Request the baseline condition survey report, Maintenance Calendar, and BCP summary if not already in hand. (Issues 25, 27, 28)
5. **At next renewal or amendment opportunity:** Negotiate package of MSA amendments addressing Issues 3, 5, 6, 8, 9, 10, 12, 13, and 14.
6. **Confirm** Reigaith's acknowledgment of the Notice Letter and the status of the sales tax exemption certificate. (Issues 23, 24)