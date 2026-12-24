# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Nailus Technical Fabrics, Inc. – Vosand Systems LLC Software License Agreement: Issue Identification and Risk Assessment

---

## SCOPE

I have reviewed all ten documents in the matter folder: (1) Software License Agreement (the "Agreement"), (2) Order Form No. 1 (the "Order Form"), (3) Service Level Schedule (the "SLS"), (4) Data Processing Addendum (the "DPA"), (5) Quality Agreement, (6) Amendment No. 1, (7) Vosand Fee Adjustment Notice (VS-NTF-FAN-2027-01), (8) Parent Guaranty, (9) License Agreement Prior Draft v2 (February 9, 2026), and (10) Implementation Kickoff Minutes (March 10, 2026).

Below are the issues I have identified, organized by priority. For each I note the source, why it matters for Nailus, and a recommended fix. Items I cannot resolve from the documents alone are flagged at the end.

---

## HIGH-PRIORITY ISSUES

### 1. Platform Commitment (Exclusivity) Is Extraordinarily Broad

**Source:** Order Form, Part B, Special Term S-3.

**The issue.** During the 60-month Initial Term *and* for 24 months after expiration or termination for any reason, Nailus is prohibited from using, licensing, developing in-house, or procuring from anyone else "any manufacturing execution, production analytics or quality inspection software, for use at any facility owned or operated by Licensee or its Affiliates anywhere in the world." Nailus must procure all such software exclusively from Vosand.

**Why it matters.** This is not limited to the two Licensed Sites. It covers every facility Nailus or any Affiliate owns or operates, globally. It covers software Nailus might develop in-house. It survives termination for *any* reason, including termination for Vosand's breach. The 24-month tail means that even if Nailus terminates because Vosand chronically fails to meet service levels, Nailus cannot switch to a competitor or build its own solution for two years. For a company whose core business is manufacturing, this effectively locks Nailus into a single vendor for its entire digital manufacturing stack for up to 84 months (60 + 24).

**Recommended fix.** Negotiate an amendment to S-3 that: (a) limits the restriction to the Licensed Sites (or sites where the Licensed Software is actually deployed); (b) carves out software developed in-house by Nailus before the Effective Date or that does not compete with the specific modules licensed; (c) shortens the post-termination tail to 12 months; and (d) provides that the restriction does not apply if the Agreement is terminated for Vosand's material breach or Chronic Failure.

---

### 2. Automatic Renewal for Successive 60-Month Terms

**Source:** Agreement, Section 12.2.

**The issue.** Upon expiry of the Initial Term, the Agreement automatically renews for successive terms "each equal in length to the Initial Term" (i.e., 60 months) unless either party gives written notice of non-renewal at least 90 days before the end of the then-current term.

**Why it matters.** Combined with the Platform Commitment (Issue 1), if Nailus misses the 90-day non-renewal window at the end of the Initial Term (March 2, 2031), it is locked in for another five years. The Annual License Fee can increase by up to 5% per year under Section 5.6 during each renewal. Over two renewal cycles (10 years), compounding 5% annual increases would raise the fee from $412,000 to approximately $669,000. There is no right to exit for convenience.

**Recommended fix.** (a) Calendar the non-renewal notice deadline (no later than December 1, 2030 for the Initial Term) and set internal reminders at 120 and 90 days before. (b) Negotiate a provision that shortens renewal terms to 12 or 24 months rather than repeating the full 60-month Initial Term. (c) Add a right for Nailus to non-renew on 12 months' notice rather than 90 days, to allow adequate planning for transition.

---

### 3. Liability Cap May Be Inadequate for a Production-Critical System

**Source:** Agreement, Section 11.3.

**The issue.** Each party's aggregate liability is capped at "the fees paid or payable in the 12 months preceding the event giving rise to the claim." At current fees, this is approximately $412,000–$430,540.

**Why it matters.** The Licensed Software is production-critical: it monitors lines, authenticates operators, and inspects fabric defects. A prolonged failure could force line stoppages. At a large nonwoven/geotextile plant, a single day of unplanned downtime across multiple lines can easily cost hundreds of thousands of dollars in lost production, plus potential customer penalties for late delivery. The cap does not apply to the IP indemnity (Section 11.4(b)), DPA liability (Section 11.4(c)), or Nailus's payment obligations (Section 11.4(d)), but it does apply to most operational failures, data loss (subject to Section 11.2(b)), and service level shortfalls that don't rise to Chronic Failure.

Section 11.2 does carve out as "direct damages" the reasonable costs of replacement software and the costs of restoring lost Licensee Data, which helps, but the overall cap still limits recovery.

**Recommended fix.** Negotiate a super-cap for specific high-impact scenarios (e.g., data loss, security breach, prolonged Severity 1 failure exceeding 72 hours) at 2x or 3x the standard cap. Alternatively, seek to raise the standard cap to fees paid or payable in the 24 months preceding the claim. At minimum, ensure the insurance requirements in Section 14.1 (which call for $5M in technology E&O/cyber coverage) are maintained and that certificates are requested annually.

---

### 4. DPA Controller Indemnity for Biometric Privacy Compliance

**Source:** DPA, Section 9.2.

**The issue.** Nailus (as Controller) must indemnify Vosand against all claims "arising out of or relating to... (b) the collection of Operator Biometric Data and the lawfulness of the processing of Operator Biometric Data, including any claim by an Authorized User, a class of Authorized Users or a governmental authority alleging a failure to provide notice, obtain consent or release, publish a retention policy or otherwise comply with Biometric Privacy Laws."

**Why it matters.** The operator log-in module captures fingerprints. Biometric privacy laws (e.g., Illinois BIPA, Texas CUBI, Washington's My Health My Data Act) impose strict consent, notice, and retention requirements, and some (like BIPA) provide for statutory damages of $1,000–$5,000 per violation with no requirement to show actual harm. If Nailus fails to obtain proper written releases from its operators before enrolling fingerprints, or fails to publish a retention policy, it faces both direct liability to operators *and* an indemnity obligation to Vosand. The DPA places all lawfulness-of-collection risk on Nailus (Section 5.2), which is appropriate in principle, but the indemnity in Section 9.2 means that even if a court finds the processing itself (performed by Vosand's software) contributed to the violation, Nailus still indemnifies Vosand.

**Recommended fix.** (a) Before Go-Live of the operator log-in module, ensure Nailus HR and Legal have completed all biometric consent and notice requirements for each jurisdiction where a Licensed Site operates. (b) Negotiate a carve-out from Section 9.2 for claims to the extent caused by Vosand's failure to implement the technical safeguards in DPA Section 6.2 (e.g., if raw fingerprint images are stored contrary to the DPA, that is Vosand's breach, not Nailus's failure of consent). (c) Confirm that South Carolina and Georgia do not currently have biometric-specific statutes that would impose additional obligations beyond general data protection laws.

---

### 5. Asymmetric Assignment Rights

**Source:** Agreement, Section 15.2.

**The issue.** Nailus cannot assign without Vosand's consent (not to be unreasonably withheld). Vosand may assign freely to any "Permitted Assignee" — defined as any Affiliate of Licensor, any successor to all or substantially all of Licensor's business, or any person that assumes Licensor's obligations in writing.

**Why it matters.** Vosand could assign the Agreement to its parent (Vosand Group Holdings, Inc.) or to a newly created Affiliate without Nailus's consent. While the Parent Guaranty would presumably follow (see Guaranty Section 5.1(e), which provides the guaranty is not affected by a change in the Licensor's ownership or legal form), the practical counterparty changes. If Vosand is acquired by a third party, the "successor to all or substantially all of the business" language could permit assignment to the acquirer without consent.

**Recommended fix.** Negotiate a requirement that any assignment by Vosand to a Permitted Assignee be subject to the assignee having sufficient financial capacity to perform (e.g., maintaining the Parent Guaranty or providing an equivalent credit support). At minimum, require 30 days' prior written notice of any assignment by Vosand.

---

### 6. Annual License Fee Covers Both Sites from Inception

**Source:** Order Form, Commercial Terms, Items 3, 5, and 11.

**The issue.** The Annual License Fee of $412,000 covers the Licensed Software at *both* the Greenville and Dalton plants from the Effective Date (March 2, 2026). However, Phase 2 (Dalton) is not targeted to complete until March 31, 2027, and Phase 2 does not begin until Nailus gives written approval after Greenville acceptance.

**Why it matters.** For approximately the first 12–14 months, Nailus is paying the full Annual License Fee for a second site that is not yet installed or operational. There is no pro-ration mechanism tied to Go-Live at each site. The fee adjustment notice (paragraph 4.4) confirms this: "The adjusted Annual License Fee applies from the Adjustment Date regardless of the status of Phase 2 or Phase 3."

**Recommended fix.** This is likely a commercial point that was already negotiated and accepted. However, if Nailus is still in a position to raise it (e.g., in connection with the next Order Form or amendment), seek a provision that the Annual License Fee for a site is payable only from the Go-Live date at that site, or that a credit is applied for the period before Go-Live. If this is not negotiable, ensure the business case for the investment accounts for this front-loaded cost.

---

### 7. Operator Biometric Data Cannot Be Migrated on Exit

**Source:** DPA, Section 11.1.

**The issue.** On termination, "Operator Biometric Data shall not be returned in any form that would allow it to be reconstructed outside the operator log-in module, unless Controller instructs otherwise in writing. It shall instead be securely deleted."

**Why it matters.** If Nailus terminates the Agreement (for any reason) and transitions to a different operator log-in system, all enrolled operators must be re-enrolled from scratch. For a workforce of 200+ operators across two plants (120 + 80 terminals), this is a significant operational disruption during an already stressful transition period. The 6-month transition assistance under Agreement Section 13.2 helps, but re-enrollment requires physical presence at terminals.

**Recommended fix.** Negotiate an exception that allows export of fingerprint templates in a portable, encrypted format (e.g., ANSI/INCITS 3780 standard) so they can be imported into a replacement system, subject to the receiving system meeting equivalent security standards. Alternatively, extend the transition assistance period specifically for biometric re-enrollment.

---

## MEDIUM-PRIORITY ISSUES

### 8. Fee Adjustment Notice Contains a Deemed-Acceptance Mechanism

**Source:** Vosand Fee Adjustment Notice, paragraph 5.3.

**The issue.** Vosand proposes that the Monthly Fee for the entire March 2027 Measurement Period be calculated at the adjusted rate ($35,878.33 rather than a daily proration). The notice states: "Unless Nailus's service manager objects through the Support Portal or by email before March 31, 2027, Vosand will apply that approach."

**Why it matters.** This is a deemed-acceptance by silence mechanism. If Nailus's service manager does not actively object by the deadline, the approach is locked in. While the notice states this "slightly favors Nailus" (a higher Monthly Fee means higher Service Credits), it sets a precedent for Vosand to propose administrative changes that take effect unless affirmatively rejected. The adjustment itself (4.5%, within the 5% cap, with 70+ days' notice) appears compliant with Section 5.6.

**Recommended fix.** Nailus should decide whether to accept or object to the proposed Monthly Fee calculation before March 31, 2027. If accepting, document the acceptance. If objecting, do so in writing through the Support Portal and by email, citing the need for daily proration as described in paragraph 5.2(a). Going forward, resist any mechanism that deems Nailus to have accepted a change by silence.

---

### 9. Supported Versions Window May Conflict with Revalidation Timelines

**Source:** Agreement, Section 4.3; Quality Agreement, Sections 7.4–7.5; SLS, Section 8.4.

**The issue.** Licensor supports the current release and the immediately preceding major release for 18 months after the next major release is generally available. Under the Quality Agreement, no Change requiring Revalidation can be used in Live Production until Revalidation is completed and approved. Nailus may defer installation of a non-security Update for up to 90 days (SLS Section 8.4) to complete testing and revalidation.

**Why it matters.** If a major release is generally available and Nailus needs more than 90 days to complete revalidation (which is possible for complex Defect Model changes across multiple Product Families at multiple inspection stations), and then the *next* major release comes out within the 18-month window, Nailus could be forced to either (a) install an unvalidated version to stay within the supported window, or (b) fall out of supported versions and lose the right to Updates and potentially to Support Services. The 90-day deferral in SLS Section 8.4 does not account for the full revalidation cycle, which for a new Product Family could take months.

**Recommended fix.** Negotiate an extension of the deferral period in SLS Section 8.4 to align with realistic revalidation timelines (e.g., 180 days for major releases affecting the vision defect inspection module). Alternatively, add a provision that the supported-versions clock does not start running against Nailus while a revalidation required by the Quality Agreement is in progress.

---

### 10. Legacy PLC Protocol Gateway: Responsibility Unresolved

**Source:** Kickoff Minutes, Risk R2 and Section 7.2.

**The issue.** Two older carding lines at Greenville use a legacy PLC controller that may require a protocol gateway. Ms. Ramanathan (Vosand Technical Lead) stated she "will confirm in the hardware specification whether the gateway is a Nailus or Vosand item." As of the documents in the folder, this has not been confirmed.

**Why it matters.** If the gateway is a Nailus item, it is an additional procurement cost and lead-time risk not reflected in the fixed Implementation Fees of $286,500. If it is a Vosand item, it should be within scope. The S-1 specification (due March 30, 2026 per Action Item A9) should resolve this, but I do not have the specification in the folder to confirm.

**Recommended fix.** Verify that the S-1 hardware specification (when delivered) explicitly assigns the protocol gateway responsibility. If it is a Nailus item, confirm the cost is within the $38,000 expense cap (Item 12) or that a change request is not needed (since the Implementation Fees are fixed and cover all Implementation Services per Item 6). If the gateway is a third-party product that Vosand must integrate, confirm it falls within the Implementation Services scope.

---

### 11. Site Conditions May Affect Vision Inspection Performance

**Source:** Kickoff Minutes, Section 14.2(a) and (b).

**The issue.** The site walk identified: (a) ambient light from skylights above Lines G-05 and G-06 may affect image capture; and (b) winder vibration at Line G-07 should be measured before camera mounts are specified.

**Why it matters.** If shrouding or vibration damping is required to bring these inspection stations within Calibration tolerances, the cost and responsibility need to be clear. Under Special Term S-1, Licensor specifies the hardware and Licensee procures it. If the specification includes shrouding or vibration isolation as part of the inspection station hardware, it is a Licensee procurement cost. If it is a modification to the production line structure (e.g., installing a light-tight enclosure around a winder), it could be a capital project for Nailus that is not covered by the Implementation Fees.

**Recommended fix.** Ensure the S-1 specification and the Validation Plan clearly identify any site modifications (shrouding, vibration damping, lighting control) as either Licensee responsibilities (with cost) or Licensor responsibilities (within Implementation Fees). If they are Licensee responsibilities, confirm the cost is budgeted and that lead times are reflected in the Implementation Plan.

---

### 12. Component Register and Security Audit Report: Delivery Unverified

**Source:** Amendment No. 1, Section 3.2(b) (Component Register due 20 Business Days after September 14, 2026, i.e., by approximately October 12, 2026); Agreement, Section 6.6 and Kickoff Minutes, Action Item A15 (security audit report requested, due March 20, 2026).

**The issue.** I do not have the Component Register or the security audit report in the folder. I cannot confirm whether either was delivered on time.

**Why it matters.** The Component Register is Nailus's primary visibility into Third-Party Components (including open-source licenses and known vulnerabilities). Without it, Nailus cannot assess IP risk or security risk in the software running on its production lines. The security audit report is Nailus's due-diligence tool under Section 6.6.

**Recommended fix.** Request confirmation of delivery of both documents. If the Component Register was not delivered by the deadline, send a written notice of breach under Section 12.3 (30-day cure period). If the security audit report was not provided, exercise the right under Section 6.6 to request it again.

---

### 13. Transition Assistance Beyond Data Return Is at Uncapped Professional Services Rates

**Source:** Agreement, Section 13.2.

**The issue.** During the 6-month transition assistance period, "Transition services beyond the provision of Licensee Data under Section 6.5 shall be charged at Licensor's then-current professional services rates." These rates are not specified anywhere in the Agreement or Order Form.

**Why it matters.** If the Agreement is terminated (whether for cause or at the end of the Term), Nailus may need significant transition support to migrate production data, reconfigure integrations, and stand up a replacement system. Without a cap or schedule of rates, Vosand could charge premium rates during a period when Nailus has limited leverage (it is dependent on Vosand's cooperation to extract its data and maintain operations).

**Recommended fix.** Negotiate a schedule of transition services rates (or a cap) to be attached to the Agreement or Order Form. At minimum, specify that rates shall not exceed those charged for Implementation Services (which are effectively $286,500 for the full scope). Add a requirement that Vosand provide a written estimate of transition costs before Nailus commits to the 6-month period.

---

### 14. Force Majeure "Industry Practice" Standard Is Vague

**Source:** Agreement, Section 17.2.

**The issue.** The Force Majeure clause provides that it "does not excuse Licensor's obligations to maintain business continuity and disaster recovery arrangements consistent with industry practice."

**Why it matters.** If a Force Majeure Event (e.g., a major cyberattack on Vosand's infrastructure, a natural disaster at Vosand's data center) disrupts support, Vosand could argue it is excused. Nailus's counter is the business continuity carve-out, but "consistent with industry practice" is not defined. What is industry practice for a manufacturer of production-critical software? RPO/RTO targets? Geographic redundancy? These are not specified.

**Recommended fix.** Add specific business continuity requirements to the Agreement or SLS (e.g., RPO of no more than 4 hours, RTO of no more than 24 hours for Severity 1 support, geographically redundant data centers within the United States). This would give Nailus an objective standard to enforce if a Force Majeure Event occurs.

---

### 15. Vosand Group Holdings Is Both Guarantor and Subprocessor

**Source:** Parent Guaranty (Guarantor); DPA, Annex 3 (Subprocessor: "Vosand Group Holdings, Inc. (Affiliate of Processor)" performing "Shared corporate IT services and Level 3 engineering support").

**The issue.** The entity that guarantees Vosand's performance is also a Subprocessor with access to Personal Data.

**Why it matters.** In a dispute, Nailus would be making a Performance Demand on the Guarantor (Vosand Group Holdings) while that same entity is also processing Nailus's data as a Subprocessor. This creates an information asymmetry: the Guarantor has visibility into the very systems and data at issue in the dispute. While confidentiality obligations apply, the structural overlap is uncomfortable.

**Recommended fix.** This is a factual observation rather than a contractual defect. However, if Nailus is sensitive to this, it could request that Level 3 engineering support be performed by a separate entity or that access be restricted to named individuals who are not involved in corporate governance of the Guarantor. This is a low-priority point.

---

## LOWER-PRIORITY OBSERVATIONS

### 16. Non-Solicitation Restriction Is Mutual and Long-Duration

**Source:** Agreement, Section 17.9.

During the Term (60 months) plus 12 months, neither party may solicit employees "materially involved in the Implementation Services or Support Services." For Nailus, this means it cannot poach Vosand's engineers who know its production systems. The restriction is mutual and limited to targeted solicitation (general ads are fine), so the practical risk is low, but it is worth noting for workforce planning.

### 17. Fee Compounding on Renewal Terms

**Source:** Agreement, Sections 5.6 and 12.2.

The 5% annual cap on fee increases applies during Renewal Terms as well. Over a 10-year period (two 5-year renewal terms), the fee could increase by up to ~63% (compounded annually at 5%). This is by design but should be factored into long-term budgeting.

### 18. Purchase Order Timing for Adjusted Fee Invoice

**Source:** Fee Adjustment Notice, paragraph 6.2(c); Order Form, Item 7(d).

Vosand requests Nailus issue a new or amended purchase order by February 15, 2027. If Nailus does not, the invoice will not reference a purchase order number as Item 7(d) requires. The Agreement does not specify whether a non-compliant invoice starts the 45-day payment clock. Best practice is to ensure the PO is issued by the deadline to avoid any dispute about when payment is due.

### 19. DPA Data Location and 24x7 Support

**Source:** DPA, Section 8; SLS, Section 3.2(b).

All Personal Data must be processed and stored only in the United States, and access from outside the US requires prior written consent. The 24x7 Severity 1 support line must be staffed by qualified engineers. If Vosand's support organization is entirely US-based (as the Annex 3 subprocessor list suggests), this is not an issue. However, if Vosand ever uses offshore support for any tier, it would need Nailus's consent. Monitor this through the subprocessor notice mechanism (DPA Section 7.2).

### 20. Quality Agreement Records Retention

**Source:** Quality Agreement, Section 8.2.

Each party must retain quality records for the Term plus at least 5 years, or longer if required by Nailus's customer quality requirements. For a company supplying geotextiles to infrastructure projects, customer requirements may mandate 10+ year retention. Nailus should confirm its customer requirements and notify Vosand in writing if a longer period is needed.

---

## ITEMS I CANNOT RESOLVE FROM THE DOCUMENTS ALONE

| # | Item | What I Need |
|---|---|---|
| A | **Prior Draft comparison.** I have only pages 1–2 of the 5-page prior draft (license_agreement_prior_draft_v2.md). I cannot confirm whether any terms favorable to Nailus in the draft were lost in the final Agreement, or whether the draft contained different fee structures, liability caps, or exclusivity terms. | Full text of pages 3–5 of the prior draft. |
| B | **S-1 Hardware Specification.** The specification due under Special Term S-1 (Action Item A9, due March 30, 2026) is not in the folder. I cannot confirm whether the legacy PLC gateway, shrouding, and vibration damping are assigned to Nailus or Vosand, or what the cost implications are. | The delivered S-1 specification. |
| C | **Component Register.** Due under Amendment No. 1, Section 3.2(b) by approximately October 12, 2026. Not in the folder. I cannot confirm it was delivered or that it meets the Annex A requirements. | The delivered Component Register. |
| D | **Security Audit Report.** Requested under Agreement Section 6.6 (Action Item A15, due March 20, 2026). Not in the folder. | The report or confirmation of delivery. |
| E | **Implementation Plan.** The final Implementation Plan (Milestone M1) is not in the folder. I cannot confirm whether it was agreed, what the acceptance criteria are, or whether the cutover sequencing, training schedule, and risk register were incorporated. | The agreed Implementation Plan. |
| F | **Validation Plan.** The Greenville Validation Plan (due with the Implementation Plan per Quality Agreement Section 4.1) is not in the folder. I cannot confirm the Acceptance Criteria, Challenge Set methodology, or Defect Catalogue. | The approved Validation Plan. |
| G | **Operator Biometric Data retention periods.** DPA Section 5.3 requires Nailus to notify retention periods before Go-Live. Action Item A22 shows this was still pending as of the kickoff. I cannot confirm whether it was completed before Go-Live. | Written notice of retention periods from Nailus to Vosand. |
| H | **Go-Live status.** The Phase 1 target was September 30, 2026. I have no document confirming whether Go-Live at Greenville has occurred. This affects when the SLS Measurement Periods begin, when service credits start accruing, and when the 12-month software warranty period runs. | Confirmation of Go-Live date(s). |
| I | **Vosand Group Holdings financial statements.** The Parent Guaranty (Section 8.1) requires annual audited and quarterly financial statements. I cannot confirm whether these have been delivered or whether Vosand Group Holdings is a public company (in which case SEC filings satisfy the requirement). | Confirmation of delivery or public filing status. |
| J | **Biometric law applicability.** I have not independently researched whether South Carolina or Georgia have enacted biometric-specific privacy statutes. The DPA's broad definition of "Biometric Privacy Laws" would capture any such law, but the practical compliance burden depends on what exists. | Confirmation of current biometric privacy laws in SC and GA. |

---

## SUMMARY OF RECOMMENDED ACTIONS (IN PRIORITY ORDER)

1. **Before March 31, 2027:** Decide whether to accept or object to the Monthly Fee calculation proposal in the Fee Adjustment Notice (Issue 8). Issue the amended purchase order by February 15, 2027 (Issue 18).
2. **Immediately:** Verify delivery of the Component Register, security audit report, S-1 specification, Implementation Plan, and Validation Plan (Items B–F above). If any are overdue, send written notices.
3. **Before next renewal window (December 1, 2030):** Calendar the non-renewal notice deadline (Issue 2).
4. **In next amendment cycle:** Raise the Platform Commitment scope (Issue 1), the liability cap (Issue 3), the biometric data portability issue (Issue 7), the assignment asymmetry (Issue 5), and the supported-versions/revalidation gap (Issue 9).
5. **Ongoing:** Monitor subprocessor changes (DPA Section 7.2), confirm biometric consent compliance before any new site Go-Live (Issue 4), and track service level performance against the Chronic Failure thresholds (SLS Section 11).