# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Bratoul Aquachem, Inc. – DoseIQ Software License with Nalous Process Systems, LLC: Issue Identification and Recommended Fixes

---

## I. SCOPE

This memo identifies issues arising from the ten documents in the matter folder relating to the DoseIQ software license between Nalous Process Systems, LLC ("Nalous" or "Licensor") and Bratoul Aquachem, Inc. ("Bratoul" or "Licensee"), as amended by Amendment No. 1 and in light of Nalous's November 16, 2026 notice of its sale to Ferrovane Water Chemistries Inc. ("Ferrovane"). For each issue I cite the document and section, explain why it matters for Bratoul, and recommend a fix.

---

## II. ISSUES

### 1. Exclusivity Covenant Is Far Broader Than Negotiated in the Term Sheet

**Where:**
- Term Sheet §6.2: "The exclusivity covenant will apply to Licensee's Licensed Sites in the United States only."
- SLA §2.4: "Licensee shall not, and shall cause its Affiliates not to, license, procure, develop or use any Competing Product **anywhere in the Territory**."
- Order Form §3.1: Territory is defined as "**Worldwide**."

**Why it matters:** The Term Sheet limited the sole-platform covenant to Bratoul's U.S. Licensed Sites. The executed SLA, read with the Order Form, prohibits Bratoul and all its Affiliates from using *any* competing dosing-control or residual-monitoring product *anywhere in the world* for the entire Term (five years plus renewals). This is a materially broader restriction than what the parties agreed in principle. It could impede Bratoul's operations at any future international facilities or its Affiliates' independent activities outside the U.S.

**Recommended fix:** Negotiate a side letter or amendment to §2.4 limiting the exclusivity covenant to (a) the Licensed Sites identified in the SOW (or any future Licensed Sites added by order document) and (b) the United States, consistent with Term Sheet §6.2. Alternatively, if the worldwide scope was intentional, confirm that the "Competing Product" definition in §1.1 is narrow enough to avoid capturing unrelated control software used in non-water-treatment contexts.

---

### 2. Renewal Term Is Five Years Instead of Twelve Months

**Where:**
- Term Sheet §5.2: "the Definitive Agreement will renew automatically for successive **12-month renewal periods** unless either Party gives written notice of non-renewal at least **90 days** before expiry."
- SLA §3.2: "this Agreement shall renew automatically for successive renewal terms, **each equal in length to the Initial Term** (each, a 'Renewal Term'), unless either Party gives the other Party written notice of non-renewal at least **sixty (60) days** before the end of the then-current term."
- SLA §3.1: Initial Term is five years.

**Why it matters:** The Term Sheet contemplated one-year renewal periods with 90 days' notice to exit. The executed SLA creates five-year renewal terms with only 60 days' notice. If Bratoul misses the 60-day window, it is locked in for another five years at the then-current fees. This is a significant loss of flexibility, particularly given that the licensor is now being sold to a direct competitor (see Issue 3).

**Recommended fix:** Amend §3.2 to provide for 12-month renewal terms (or, at minimum, 12-month renewal terms after the first renewal), with 90 days' non-renewal notice, consistent with the Term Sheet. If Nalous/Ferrovane resists, Bratoul should calendar the 60-day notice deadline (approximately January 31, 2031 for the first renewal) and treat it as a hard internal deadline.

---

### 3. Assignment to a Direct Competitor Without Bratoul's Consent

**Where:**
- SLA §16.2: "Licensor may assign or transfer this Agreement, in whole or in part, **without the consent of Licensee** to any of its Affiliates or to any successor or acquirer of all or any part of its business or assets to which this Agreement relates, whether by merger, sale of equity, sale of assets, reorganization or otherwise, by giving written notice to Licensee."
- SLA §16.1: "Licensee shall not assign or transfer this Agreement… **without the prior written consent of Licensor**."
- Notice Letter §2.2: Ferrovane "develops, manufactures and supplies **water treatment chemistries and related programs** for municipal and industrial customers in North America and internationally."
- SLA Recital B: Bratoul "manufactures and supplies coagulants, corrosion inhibitors and biocides for municipal and industrial water treatment."

**Why it matters:** The assignment clause is asymmetric: Bratoul cannot assign without consent, but Nalous can assign freely to any acquirer. Ferrovane is a direct competitor of Bratoul in the water treatment chemicals space. Post-closing, Ferrovane will control the DoseIQ platform, have access to Bratoul's Licensee Data (dosing data, chemical formulation feed rates, residual readings, process set-points, alarm histories – SLA §1.1), and be the counterparty to a five-year (or longer) exclusive arrangement. Although SLA §7.2 restricts Licensor's use of Licensee Data to providing the software and services to Bratoul, and §9 imposes confidentiality obligations, the structural competitive risk is significant:

- Ferrovane will have visibility into Bratoul's operational data through the support relationship, service reports, and incident management.
- The exclusivity covenant (§2.4) prevents Bratoul from switching to an alternative platform for the remainder of the Term.
- If the relationship sours, Ferrovane controls the hosted infrastructure and, until transition is complete, Bratoul's dosing data.

**Recommended fix:**
- (a) Send a written response to the Notice Letter acknowledging receipt and reserving all rights under the Agreement.
- (b) Request that Ferrovane execute a joinder or assumption agreement that expressly confirms (i) all data-use restrictions in §7, (ii) confidentiality in §9, and (iii) the service levels in the SLS, and that provides Bratoul with a right to terminate without penalty if Ferrovane materially breaches §7 or §9.
- (c) Negotiate a most-favored-customer or non-circumvention side letter with Ferrovane, given the competitive overlap.
- (d) Verify that the Parent Guaranty remains enforceable post-assignment (see Issue 7).
- (e) Begin internal contingency planning for a potential platform migration at the end of the current Term, including evaluating alternative dosing-control vendors, so that Bratoul is not forced to renew into a five-year term with a competitor.

---

### 4. Conflicting Governing Law and Jurisdiction Clauses (SOW vs. SLA)

**Where:**
- SLA §18.1: Delaware law; exclusive jurisdiction in Wilmington, Delaware.
- SOW §9.1: "**New York** law."
- SOW §9.2: Exclusive jurisdiction in "**New York County, New York**."

**Why it matters:** The SOW contains its own governing law and forum selection clause that directly contradicts the SLA. Under the SLA's order of precedence (§1.4), the SOW ranks above the SLA, so for disputes about the deployment Services, New York law and forum would arguably apply. This creates uncertainty: a single dispute involving both the license (e.g., a data breach) and the Services (e.g., a deployment error that caused the breach) could implicate both regimes. It also complicates enforcement of judgments and increases litigation costs.

**Recommended fix:** Amend SOW §9 to delete the New York governing law and jurisdiction provisions and replace them with a reference to SLA §18. If Nalous/Ferrovane resists (perhaps because the SOW was drafted by a New York-based counsel), at minimum add a clarifying sentence: "To the extent of any conflict between this Section 9 and Section 18 of the Agreement, Section 18 of the Agreement shall prevail."

---

### 5. Service Level Schedule is Lowest in the Order of Precedence

**Where:**
- SLA §1.4: "the Order Form, then the Statement of Work, then the Agreement, then the **Service Level Schedule**."

**Why it matters:** The SLS contains the most operationally specific commitments (availability percentages, response times, resolution targets, service credits, maintenance windows, recovery objectives). By placing it at the bottom of the precedence order, any ambiguity or apparent conflict between the SLS and the SLA is resolved in favor of the SLA's more general language. For example, if the SLA's general support description (§5.1) could be read more narrowly than the SLS's detailed incident management provisions (§5 of the SLS), the SLA would prevail. This undercuts the protection Bratoul negotiated in the SLS.

**Recommended fix:** Amend §1.4 to place the SLS above the SLA in the order of precedence (i.e., Order Form > SOW > SLS > SLA), or add a proviso: "Notwithstanding the foregoing order, where the Service Level Schedule sets out a more specific commitment than a general provision of the Agreement, the Service Level Schedule shall prevail to the extent of the specificity."

---

### 6. Consequential Damages Exclusion and Liability Cap May Leave Bratoul Under-Protected for Operational Failures

**Where:**
- SLA §12.1: Excludes "indirect, incidental, special, consequential, exemplary or punitive damages, or… loss of profits, revenue or goodwill."
- SLA §12.2: Caps aggregate liability at "total fees paid and payable by Licensee… during the twelve (12) months immediately preceding the event."
- SLA §12.3: Exceptions include indemnification, breach of §7/§9, gross negligence/fraud/willful misconduct, and payment obligations.
- SLS §8.4: Monthly service credits capped at 35% of Monthly Recurring Fees (~$42,677/month).

**Why it matters:** Bratoul operates chemical feed systems at water treatment facilities. A software failure that causes over-dosing or under-dosing could result in: (a) regulatory violations (EPA/state primacy agency enforcement, fines, consent decrees); (b) environmental damage; (c) breach of Bratoul's own customer contracts; and (d) production losses. These are almost certainly "consequential" or "indirect" damages and would be excluded under §12.1. The cap in §12.2 (roughly $1.46M in recurring fees, plus any services fees) may be insufficient to cover a single significant regulatory event. The service credit regime (max ~$42,677/month) is a price adjustment, not a true remedy for operational harm.

The §12.3 exceptions do not clearly cover a scenario where a software defect (short of gross negligence) causes a regulatory violation. A "material non-conformity" under §10.2 gives Bratoul a termination right but not a damages remedy for downstream regulatory harm.

**Recommended fix:**
- (a) Negotiate a carve-out from §12.1 for damages arising from regulatory fines, penalties or remediation costs directly caused by a failure of the Licensed Software to perform in accordance with the Documentation or SOW specifications, subject to a separate super-cap (e.g., 5x the general cap).
- (b) Alternatively, require Licensor to maintain regulatory liability insurance (or confirm that the existing tech E&O policy covers regulatory defense costs – see Issue 8).
- (c) At minimum, confirm that the §10.2 software warranty and the §14.2(b) chronic-failure termination right are sufficient to protect Bratoul's position, and ensure the 12-month transition assistance in §15.2 is robust.

---

### 7. Parent Guaranty – Enforceability Against an English Company and Interaction with the Assignment

**Where:**
- Guaranty §11.1–11.2: Delaware law; exclusive jurisdiction in Wilmington, Delaware; enforcement in England and Wales expressly preserved.
- Guaranty §11.3: Agent for service of process in Delaware (Brandywine Corporate Agents, Inc.).
- Guaranty §7.4: "The Guarantor shall not… sell or transfer all or substantially all of its assets, unless the surviving or acquiring entity expressly assumes all of the Guarantor's obligations under this Guaranty."
- Notice Letter §7.2: "The Parent Guaranty… remains in full force and effect in accordance with its terms."
- Notice Letter §2.1: Ferrovane acquires "substantially all of the business and assets of **Nalous**" (the subsidiary, not the parent).

**Why it matters:**
- (a) *Enforcement risk:* The Guarantor (Nalous Holdings Ltd) is an English private limited company. While the Guaranty includes Delaware jurisdiction, an agent for service, and a waiver of immunity, Bratoul would ultimately need to enforce a Delaware (or U.S.) judgment in England. This is procedurally straightforward under the UK's common law enforcement regime but adds cost and time.
- (b) *§7.4 trigger:* The sale is of Nalous (the subsidiary), not of Nalous Holdings' assets directly. However, if Nalous is the parent's principal operating asset, one could argue the sale constitutes a transfer of "all or substantially all" of the Guarantor's assets. The Notice Letter does not address this. If §7.4 is triggered, the Guarantor would need to obtain an express assumption from Ferrovane (or the surviving entity), which has not been provided.
- (c) *Post-assignment security:* After the assignment, Bratoul's counterparty is Ferrovane (a Delaware corporation). The Guaranty remains with Nalous Holdings. If Ferrovane later sells DoseIQ or becomes insolvent, Bratoul's recourse is against Nalous Holdings under the Guaranty – but Nalous Holdings will no longer have Nalous as a subsidiary and may have diminished assets.

**Recommended fix:**
- (a) Request written confirmation from Nalous Holdings that the Transaction does not trigger §7.4 of the Guaranty, or, if it does, require Ferrovane to execute an assumption of the Guaranty or provide a replacement guaranty.
- (b) Request that Ferrovane provide a corporate guaranty or letter of credit as additional security for its obligations post-assignment, given that the original guarantor's credit support is now structurally weaker.
- (c) Verify that the Guarantor's annual financial information covenant (§7.1) is being met and monitor Nalous Holdings' financial condition.

---

### 8. Insurance – No Additional Insured Status on Technology E&O / Cyber Policy

**Where:**
- Certificate of Insurance, Section 5 (table): For the Technology E&O and Cyber Liability policy (Insurer C, MTS-TEO-0937142), the "Addl. Insd." column shows "**No**."
- SLA §13.2: "Licensor shall name Licensee as an additional insured on its **commercial general liability and automobile liability** policies."
- Certificate §9.3: The tech E&O/cyber policy has a $10M per claim / $10M aggregate limit, with a $250,000 retention (§9.5).
- Certificate §9.2: The policy is **claims-made** with a retroactive date of March 1, 2019, and expires March 1, 2027.

**Why it matters:**
- (a) The SLA only requires additional insured status on the CGL and auto policies, so the certificate is technically compliant. However, the most likely significant claims against Bratoul in this context – data breach, software failure causing operational harm, regulatory defense costs – would fall under the tech E&O/cyber policy, on which Bratoul is *not* an additional insured. Bratoul would need to sue Nalous/Ferrovane and rely on their insurance indirectly.
- (b) The claims-made structure means that a claim must be *made and reported* during the policy period (or the extended reporting period). The current policy expires March 1, 2027. The Transaction closing is expected in Q1 2027. If there is any gap between the expiration of Nalous's policy and the inception of Ferrovane's replacement policy, claims arising from pre-closing events might fall into a coverage gap.
- (c) The $250,000 retention (§9.5) means the first $250,000 of any claim is borne by the named insured (Nalous/Ferrovane), not the insurer. This is not directly Bratoul's problem, but it affects the named insured's incentive to settle.

**Recommended fix:**
- (a) Request that Ferrovane, as a condition of the assignment, name Bratoul as an additional insured (or at minimum a "scheduled party" with direct claim rights) on its replacement tech E&O/cyber policy.
- (b) Require delivery of Ferrovane's certificate of insurance *before* the Closing (not "at or promptly after" as stated in Notice Letter Annex A), to confirm continuity of coverage.
- (c) Confirm that the extended reporting period (§9.6) will be triggered if Nalous's policy is non-renewed at Closing, or that Ferrovane's replacement policy has a retroactive date no later than March 1, 2019.

---

### 9. Amendment No. 1 Initial Deliverables – Compliance Verification Needed

**Where:**
- Amendment No. 1 §8.1: "Within thirty (30) days after the Amendment Effective Date [June 15, 2026], Licensor shall deliver to Licensee: (a) the first Software Bill of Materials…; (b) a written summary of Licensor's vulnerability management program…; and (c) a written description of the extent to which the current version of the Licensed Software conforms to the OT Security Standard…"
- Deadline: July 15, 2026.

**Why it matters:** It is now November 2026. If these deliverables were not provided by July 15, 2026, Nalous is in breach of Amendment No. 1 §8.1. The SBOM and OT Security Standard conformity description are particularly important given (a) the heightened security requirements for industrial control systems in water treatment, and (b) the impending transfer to Ferrovane, which will inherit these obligations. Bratoul needs current security documentation to assess whether Ferrovane's inherited security posture meets the contractual standards.

**Recommended fix:**
- (a) Immediately request confirmation from Nalous (and then Ferrovane post-closing) that the §8.1 deliverables were provided by July 15, 2026. If not, send a written notice of breach under SLA §14.1 (with 30-day cure period).
- (b) In the transition briefing proposed in Notice Letter §8.1, request that Ferrovane present the current SBOM, vulnerability management program summary, and OT Security Standard conformity assessment as part of the briefing materials.
- (c) Confirm that the security contacts designated under Amendment §8.2 remain current and that Ferrovane will maintain them post-closing.

---

### 10. SOW Deployment Milestones Overlap with Transaction Closing

**Where:**
- SOW §4.1: M7 (Baton Rouge commissioning) – January 29, 2027; M8 (Houston commissioning) – March 26, 2027; M9 (Legacy System retirement complete) – May 28, 2027.
- Notice Letter §2.3 / Annex A: Closing expected "in the first quarter of 2027."
- Notice Letter §4.4: "The Nalous project manager and field engineering team assigned to your deployment are **expected** to transfer to Ferrovane at the Closing."

**Why it matters:** The Transaction will close while two of the five Licensed Sites (LS-02 and LS-04) are not yet commissioned and the legacy systems have not been retired. Bratoul will be in the middle of a complex industrial deployment with a new counterparty. The word "expected" in the Notice Letter is not a contractual commitment – personnel could be reassigned post-closing. The SOW requires Licensor to "assign qualified personnel" (SLA §4.3) and not replace the project manager or solutions architect except per §4.3, but the transition to a new corporate entity creates execution risk.

**Recommended fix:**
- (a) In the transition briefing, obtain written confirmation from Ferrovane that (i) the named project team (Owen K. Pratley, Marcus T. Ellery, and the engineering team identified in SOW §8.1) will continue through M9, and (ii) any personnel changes will comply with SLA §4.3 (equivalent qualifications, reasonable prior notice).
- (b) Request that Ferrovane confirm in writing that it accepts the SOW milestone dates and will use "all reasonable efforts" to meet them (SOW §4.1), and that the not-to-exceed amount and holdback provisions (SOW §§7.3, 7.5) remain in effect.
- (c) Consider requiring a transition period commitment (e.g., 90 days post-closing) during which Ferrovane will not reduce support staffing for Bratoul's deployment.

---

### 11. IP Infringement Remedy Allows Component-Level Termination

**Where:**
- SLA §11.2(c): If neither procuring rights nor modifying is "commercially reasonable," Licensor may "terminate the license **for the affected component** and refund all prepaid Fees for the period after termination and the unamortized portion of any one-time Fees, amortized on a straight-line basis over five (5) years."

**Why it matters:** The DoseIQ platform is an integrated system (core dosing control server, residual monitoring module, operator interface, regulatory reporting module, edge controller firmware, integration APIs – Order Form §2.1). If, for example, the residual monitoring module is found to infringe a third-party patent, Licensor could terminate the license for that module only. Bratoul would lose residual monitoring at all five sites, potentially triggering a Severity 1 Incident (SLS §5.1) and regulatory non-compliance. The refund of one-time fees amortized over five years means Bratoul would not recover the full $186,200 hardware cost immediately.

**Recommended fix:** Negotiate a clarification that if the "affected component" is material to the integrated operation of the Licensed Software (i.e., its removal would cause a Severity 1 condition at any Licensed Site), Bratoul may elect to terminate the entire Agreement under §14.1 and receive a full pro rata refund under §15.3, rather than being forced to accept a degraded platform.

---

### 12. Service Credits Are the Primary Financial Remedy for Performance Failures

**Where:**
- SLS §8.1: Availability credits range from 5% to 25% of Monthly Recurring Fees.
- SLS §8.2: Resolution credits of 5% (Sev 1) or 2% (Sev 2) per incident.
- SLS §8.4: Monthly cap of 35% of Monthly Recurring Fees.
- SLA §12.4: "Service credits are a price adjustment… any damages recovered for a service level failure shall be reduced by the service credits paid for the same failure."
- Order Form §8.3: Monthly Recurring Fees = $121,933.33.

**Why it matters:** The maximum monthly service credit is ~$42,677 (35% of $121,933). Even in a catastrophic month (0% availability, multiple Severity 1 incidents), Bratoul's financial recovery is capped at this amount. Combined with the consequential damages exclusion (§12.1) and the general cap (§12.2), the service credit regime is the *only* meaningful financial remedy for most performance failures. For a company operating chemical feed systems at five industrial sites, this is a thin remedy.

**Recommended fix:**
- (a) Negotiate an increase in the monthly service credit cap (e.g., to 50% or 75% of Monthly Recurring Fees) for months in which a Severity 1 Incident occurs.
- (b) Add a provision that if the Availability Service Level is missed in two consecutive months, the service credit for the second month is doubled (a "chronic failure multiplier").
- (c) Confirm that the §14.2(b) termination right (3 months of missed availability in a rolling 6-month period) remains available as a backstop, and that the 12-month transition assistance in §15.2 is sufficient to protect Bratoul's operations during a migration.

---

### 13. SLS §1.4 – Reduced Service Levels Before Site Go-Live

**Where:**
- SLS §1.4: "Before the Site Go-Live Date, Licensor shall use **commercially reasonable efforts** to meet the response times in Section 5 for any incident affecting a Licensed Site that is in test or parallel operation."

**Why it matters:** The full service level commitments (30-minute response for Severity 1, 24x7 coverage, etc.) do not apply until Bratoul confirms acceptance at each site. Given the SOW timetable, sites will be in test/parallel operation for weeks or months before go-live. During this period, Bratoul only has a "commercially reasonable efforts" standard, which is significantly weaker. If a critical software defect is discovered during parallel operation at, say, the Pittsburgh plant (the largest site with 14 feed points), Bratoul's remedy is limited.

**Recommended fix:** Negotiate that the Severity 1 and Severity 2 response and resolution targets in SLS §5.2 apply from the date of installation (not acceptance), with the availability commitment (§3.1) applying from the Site Go-Live Date. Alternatively, add a specific commitment that during parallel operation, any Severity 1 defect identified will be treated as a failure of acceptance testing under SLA §4.5 (counting toward the three-strike termination right).

---

### 14. Asymmetric Assignment Rights (SLA §§16.1–16.2)

**Where:**
- SLA §16.1: Licensee cannot assign without Licensor's prior written consent.
- SLA §16.2: Licensor can assign without Licensee's consent to affiliates or successors.

**Why it matters:** This asymmetry means Bratoul is contractually locked to Nalous/Ferrovane (and any future successor) for the duration of the Term, while Nalous was free to transfer the agreement at will. In the context of the Ferrovane acquisition, Bratoul had no right to approve the new counterparty, request enhanced protections, or condition the assignment on certain undertakings. The only notice Bratoul received was the November 16 letter, which is informational, not a consent request.

**Recommended fix:** For future amendments or renewals, negotiate a provision requiring Licensor to obtain Licensee's consent (not to be unreasonably withheld) for any assignment to a direct competitor of Licensee, or at minimum a right to terminate without penalty within 90 days of notice of such an assignment. Given that the assignment is now in progress, the practical remedy is to use the upcoming renewal or any amendment as the opportunity to rebalance this provision.

---

### 15. Insurance Policy Period Does Not Align with the Contract Term

**Where:**
- SLA §13.1: Insurance required "During the Term and for two (2) years thereafter."
- Term: 5 years from March 2, 2026 → March 2, 2031, plus 2 years → March 2, 2033.
- Certificate of Insurance §5: All policies expire **March 1, 2027**.
- Certificate §11.4: "The Producer will issue a renewal certificate to the certificate holder upon each renewal of the policies."

**Why it matters:** The current insurance certificates cover only the first year of the Term. Bratoul will need to receive and verify renewal certificates annually for at least seven more years. If Nalous/Ferrovane fails to renew or materially reduces coverage, Bratoul may not discover the gap until a claim is made. The claims-made nature of the tech E&O policy (§9.2) makes this particularly acute – a lapse in coverage could leave prior acts uninsured.

**Recommended fix:**
- (a) Implement an internal tracking calendar to request and verify the insurance certificate at each annual renewal (March 1 of each year).
- (b) In the transition briefing, request that Ferrovane confirm its insurance program will be in place *before* the Closing and provide the initial certificate on Ferrovane's paper at or before the Closing date.
- (c) Consider requiring 60 days' (rather than 30 days') notice of cancellation or material reduction, given the claims-made structure of the tech E&O policy.

---

### 16. SOW Not-to-Exceed Amount – Favorable but Verify Tracking

**Where:**
- SOW §7.3: Services Fees capped at $1,085,000. "Licensor shall complete the Services described in this SOW **without charge** for any time in excess of the not-to-exceed amount, unless the excess results from a change order or from a delay for which a milestone extension is available under Section 4.3(a)."
- SOW §7.5: 10% holdback on Services Fees per site until acceptance.

**Why it matters:** These provisions are favorable to Bratoul. However, given the Transaction, there is a risk that Ferrovane post-closing may attempt to characterize deployment delays as caused by "Licensee's failure to perform a responsibility" (SOW §4.3(a)) to justify billing above the not-to-exceed amount. Bratoul should ensure its project team (Hannah Brierley, Victor Lindqvist – SOW §8.2) is responsive to Licensor's requests and documents all Licensee actions to preserve the holdback and not-to-exceed protections.

**Recommended fix:**
- (a) Confirm in writing with Ferrovane post-closing that the not-to-exceed amount and holdback provisions remain unchanged.
- (b) Ensure Bratoul's project team maintains a contemporaneous log of all requests from Licensor and Bratoul's responses, to defend against any later claim that Bratoul caused delays.
- (c) Track Services Fees monthly against the $1,085,000 cap as required by SOW §7.3.

---

### 17. Data Location and Hosting – Confirm No Migration at Closing

**Where:**
- SLA §7.6: "Licensor shall host Licensee Data only in data centers located in the United States, unless Licensee agrees otherwise in writing."
- SLS §7.2: Primary and secondary data centers, both in the United States, with continuous replication.
- Notice Letter §4.2: "No data center migration is planned as part of the Transaction."
- Notice Letter Annex A: "Items that will not change at the Closing: (c) the U.S. data centers hosting the hosted components and Licensee Data."

**Why it matters:** The Notice Letter represents that no data center migration will occur. However, this is a statement in a notice letter, not a contractual commitment in the Agreement. If Ferrovane post-closing decides to migrate hosting to a different provider or location (e.g., to consolidate with its existing infrastructure), it would need Bratoul's written consent under §7.6. Bratoul should be alert to any such proposal.

**Recommended fix:**
- (a) In the transition briefing, request that Ferrovane confirm in writing (as a contractual commitment, not just a notice letter representation) that the data centers will not change for at least 12 months post-closing.
- (b) If any hosting change is proposed, require a 90-day advance notice, a security assessment of the new environment, and Bratoul's written consent under §7.6.

---

### 18. Regulatory Reporting Support – Verify Continuity Post-Closing

**Where:**
- Amendment No. 1 §3.1 (new SLA §5.7): Licensor must provide regulatory reporting support "without additional charge," including generating dosing records within 5 Business Days and making a technically qualified representative available.
- Notice Letter Annex C, §C.5: "The regulatory reporting support… will continue to be provided by the same support personnel before and after the Closing."

**Why it matters:** Bratoul is subject to EPA and state primacy agency regulatory requirements for drinking water and wastewater treatment. The §5.7 regulatory reporting support is critical for Bratoul's compliance. If the support personnel change post-closing, or if Ferrovane deprioritizes this function, Bratoul's regulatory reporting capability could be impaired. The 5-Business-Day turnaround may also be insufficient if a Regulatory Authority imposes a shorter deadline (though §5.7(a) does provide for "such shorter period as a Regulatory Authority may require, where reasonably practicable").

**Recommended fix:**
- (a) In the transition briefing, request named introductions to the Ferrovane personnel who will handle regulatory reporting support post-closing.
- (b) Confirm that the §5.7 obligations are included in the scope of the Support Services fee (i.e., no additional charge will be imposed post-closing).
- (c) Test the regulatory reporting function (request a sample data export under §5.7(a)) in the 30 days before the expected Closing to verify it works as specified.

---

### 19. SLS §5.1 – Licensee Controls Severity Classification

**Where:**
- SLS §5.1: "Each Incident shall be classified by **Licensee**, acting reasonably, at one of the following Severity Levels. Licensor may propose a reclassification, but the Incident shall be treated at the Severity Level assigned by Licensee until the Parties agree otherwise."

**Why it matters:** This is favorable to Bratoul – it gives Bratoul the initial say on how severe an incident is, which directly affects the response/resolution targets and service credits. However, "acting reasonably" is a qualifier. If Bratoul classifies an incident as Severity 1 and Nalous/Ferrovane disputes the classification, there could be a disagreement that delays the response. The provision says the incident is treated at Bratoul's level "until the Parties agree otherwise," which means Licensor cannot unilaterally downgrade.

**Recommended fix:** No change needed – this provision is well-drafted in Bratoul's favor. Ensure Bratoul's operations team (Hannah Brierley, Victor Lindqvist) is trained on the Severity Level definitions and empowered to make classification decisions promptly.

---

### 20. SLA §18.5 – No Suspension During Disputes (Favorable – Confirm Ferrovane Awareness)

**Where:**
- SLA §18.5: "Pending resolution of any dispute, each Party shall continue to perform its obligations under this Agreement, and **Licensor shall not suspend the Licensed Software or the Support Services** at any Licensed Site, except as permitted by Section 14.3."
- Notice Letter §3.4: "The Assignment will not change the terms of the Agreement."

**Why it matters:** This is a critical protection for Bratoul. Even if a dispute arises (e.g., over fees, service levels, or the assignment itself), Ferrovane cannot shut off the dosing control software. The only exception is for uncured non-payment under §14.3 (which requires 30 days' notice after a 45-day payment period, so effectively 75 days of non-payment). Bratoul should ensure this provision is highlighted in any post-closing communications with Ferrovane.

**Recommended fix:** No contractual change needed. Include §18.5 in the list of "key provisions" to be confirmed by Ferrovane in the assumption/joinder document requested under Issue 3.

---

## III. SUMMARY OF PRIORITY ACTIONS

| Priority | Action | Deadline |
|---|---|---|
| **Urgent** | Send written response to Notice Letter acknowledging receipt, reserving rights, and requesting Ferrovane joinder/assumption with enhanced data protection undertakings | Before transition briefing (week of Nov 30, 2026) |
| **Urgent** | Verify Amendment No. 1 §8.1 deliverables were provided by July 15, 2026; if not, issue breach notice | Immediately |
| **High** | Request Ferrovane's insurance certificate *before* Closing; confirm no gap in tech E&O/cyber coverage | Before Q1 2027 Closing |
| **High** | Obtain written confirmation from Nalous Holdings that the Transaction does not trigger Guaranty §7.4, or require assumption by Ferrovane | Before Closing |
| **High** | Attend transition briefing; obtain named personnel commitments for deployment through M9; test §5.7 regulatory reporting function | Week of Nov 30, 2026 |
| **Medium** | Negotiate amendment to §2.4 (exclusivity scope) and §3.2 (renewal term length) at next amendment opportunity | Before first renewal notice period (Jan 2031) |
| **Medium** | Resolve SOW §9 governing law conflict by amendment | Next amendment or change order |
| **Medium** | Implement internal tracking for annual insurance certificates, service level reports, and SOW milestone compliance | Ongoing |
| **Lower** | Evaluate alternative dosing-control vendors as contingency for end-of-Term renewal decision | Begin Q2 2027 |

---

## IV. DOCUMENTS REVIEWED

1. Software License Agreement (March 2, 2026) – 9 pages
2. Term Sheet (January 23, 2026) – 4 pages
3. Amendment No. 1 (June 15, 2026) – 4 pages
4. Service Level Schedule (March 2, 2026) – 5 pages
5. Parent Guaranty – Nalous Holdings Ltd (March 2, 2026) – 5 pages
6. Nalous Notice Letter re: Ferrovane Transaction (November 16, 2026) – 4 pages
7. Statement of Work No. 1 (March 2, 2026) – 5 pages
8. Order Form No. 1 (March 2, 2026) – 4 pages
9. Prior Draft Service Level Schedule v2 (February 13, 2026) – 2 pages reviewed (superseded)
10. Certificate of Insurance – Nalous Process Systems, LLC (March 2, 2026) – 4 pages