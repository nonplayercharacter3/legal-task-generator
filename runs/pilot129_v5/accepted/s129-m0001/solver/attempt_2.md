# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Soureth Live Entertainment, LLC – KogoulGate Software License: Issue Identification and Recommended Fixes

---

## 1. Service Credit Request Appears Untimely

**Where:** Service Level Schedule § 4.3; Soureth Service Credit Notice Letter (dated August 28, 2026), § 1.2.

**Why it matters:** Schedule § 4.3 requires Licensee to request a Service Credit "within ten (10) Business Days after the end of the calendar month in which the Service Level Failure occurred" and states that "[s]ervice Credits not requested in accordance with this Section 4.3 are waived." The July 2026 Service Level Failure occurred in the calendar month ending July 31, 2026 (a Friday). Counting forward, the tenth Business Day falls on **Friday, August 14, 2026**. The notice letter is dated **August 28, 2026** — ten Business Days after the deadline. If Kogoul raises the timeliness defense, Soureth risks losing the entire $7,000 Service Credit.

**Recommended fix:**
- Immediately assess whether the letter was transmitted by email before August 14 (the letter states it was delivered "by email and by nationally recognized overnight courier" and "a copy is also being submitted through the Support Portal"). If any transmission occurred on or before August 14, document that timestamp as the effective date of the request.
- If no pre-deadline transmission can be evidenced, prepare a waiver/estoppel argument: Kogoul's own support team told Soureth "a full RCA will follow" (Notice Letter ¶ 6.1), which may have reasonably led Soureth to believe the Service Credit calculation was premature pending the RCA. Kogoul's confirmation of the change freeze and its participation in the July 8 walk-through (Notice Letter ¶¶ 2.2–2.3) further support an argument that Kogoul's conduct induced the delay.
- Going forward, calendar all Service Credit deadlines the day after month-end and assign ownership to a specific individual.

---

## 2. Conflicting "Show Period" Definitions

**Where:** Agreement § 1.1 (defines Show Period as "four (4) hours before doors open…ending two (2) hours after its scheduled end"); Service Level Schedule § 1.2 (defines Show Period as "6:00 p.m. to 11:59 p.m. Eastern Time on each Friday and Saturday on which an Event is scheduled" and states "This definition applies wherever the term is used in the Agreement and this Schedule").

**Why it matters:** For the Summer Ridge Music Festival (doors 1:00 p.m., curfew 11:00 p.m.), the Agreement definition yields a Show Period of **9:00 a.m. to 1:00 a.m.** (16 hours), while the Schedule definition yields only **6:00 p.m. to 11:59 p.m.** (6 hours). The Show Period definition drives:

- The **Service Credit multiplier** (Schedule § 4.2): Under the Schedule definition, only 118 of the 311 minutes of Downtime fall within the Show Period, producing a 20% credit ($7,000). Under the Agreement definition, the entire 311 minutes would fall within the Show Period (doors opened at 1:00 p.m., so the Show Period began at 9:00 a.m.), but the multiplier is all-or-nothing per § 4.2 ("Where any Downtime in a calendar month occurs during a Show Period, the Service Credit…shall be doubled"), so the credit amount would be the same. However, the narrower Schedule definition reduces the window during which Emergency Maintenance is excluded from Excluded Downtime (Schedule § 2.3(b)) and during which planned maintenance is prohibited (Schedule § 5.1).
- **On-call engineering support** (Agreement § 6.3): The 15-minute response and "remains engaged until resolved" obligation applies only "during each Show Period." Under the Schedule definition, Kogoul's enhanced on-call obligation does not begin until 6:00 p.m. on a Saturday — meaning the July 11 incident, reported at 2:52 p.m., fell outside the on-call window. Soureth would have been limited to standard 24/7 support (Schedule § 3.1) rather than the dedicated on-call engineer with "authority and system access to diagnose and remediate failures" (Agreement § 6.3).
- **Change freeze scope** (Schedule § 5.4): The 72-hour change freeze is tied to "any Event designated by Licensee as a major event." The Kogoul-confirmed freeze for the Festival ran from 12:00 p.m. Thursday, July 9 through 12:00 p.m. Sunday, July 12 (Notice Letter ¶ 2.2), which appears adequate, but the Show Period definition still affects which hours are most protected.

Agreement § 2.3 (Order of Precedence) provides that the Schedule "shall prevail over this Agreement in any conflict or inconsistency concerning support, service availability or Service Credits." The Schedule's Show Period definition explicitly states it applies "wherever the term is used in the Agreement." This likely means the narrower Schedule definition controls for all purposes, including on-call support.

**Recommended fix:**
- Negotiate a revised Show Period definition that ties to the actual Event schedule (e.g., "the period beginning two (2) hours before the earliest doors-open time for any Event at a Licensed Venue and ending two (2) hours after the latest scheduled curfew"), rather than a fixed clock-time window.
- In the interim, ensure Soureth's venue operations contacts understand that the enhanced on-call obligation does not apply before 6:00 p.m. on Fridays/Saturdays, and build internal contingency staffing for the ingress period.

---

## 3. Service Credits Are the Exclusive Remedy for Availability Failures

**Where:** Schedule § 4.5 ("Service Credits are Licensee's sole and exclusive remedy for any Service Level Failure"); Agreement § 12.2 (exclusion of consequential damages); Agreement § 12.1 (liability cap at 12 months' fees).

**Why it matters:** The July 11 outage caused, among other things: a 40-minute main-stage delay requiring set-time changes for three artists; over 1,100 ticket-holder complaints; discretionary goodwill credits and refunds; additional gate, guest-services and security staffing; and materially below-projection food, beverage and merchandise revenue (Notice Letter § 10.1). The total actual damages are almost certainly well in excess of the $7,000 Service Credit. Because Schedule § 4.5 makes Service Credits the "sole and exclusive remedy" for a Service Level Failure, and Agreement § 12.2 bars consequential damages, Soureth has no contractual path to recover its actual losses from an availability failure that is not also a Security Incident.

The Agreement § 12.3 carve-outs do not help here: § 12.3(c) excludes only "liability of Licensor arising from a Security Incident" (defined in Quality Agreement § 4.1 as "any unauthorized acquisition of Cardholder Data"), and a database failover is not a Security Incident.

**Recommended fix:**
- Negotiate a carve-out from the exclusive-remedy provision for Downtime exceeding a material threshold (e.g., more than 120 minutes in a single incident, or more than 4 hours in a calendar month), restoring Soureth's right to claim direct damages (excluding purely consequential losses such as lost profits on unsold inventory) above the Service Credit.
- Alternatively, negotiate a super-cap: for Downtime during a Show Period exceeding 4 hours, the liability cap in Agreement § 12.1 increases to 24 months' fees.
- At minimum, ensure the "Service Level Failure" definition in Schedule § 1.2 is not read to encompass the offline-validation manifest staleness issue (Notice Letter § 7), which is arguably a defect in the Platform's performance of its warranted functionality (Agreement § 10.5(a)) rather than an availability failure.

---

## 4. Worldwide Exclusivity Restriction

**Where:** Agreement § 3.4 ("during the Term Licensee shall not, and shall cause its Affiliates not to, use, license or procure any Competing Service anywhere in the world"); Agreement § 1.1 (definition of "Competing Service" as "any software or service providing ticketing, access control, fan relationship management or marketing automation functionality, whether provided by a third party, by Licensee or an Affiliate of Licensee, or on a hosted, on-premises or other basis").

**Why it matters:** The SOW covers only four amphitheaters in the Southeast. But the exclusivity is **worldwide** and covers **all** of Soureth's and its Affiliates' operations. If Soureth acquires a venue in another market, launches a festival series, or develops an in-house ticketing tool for a new business line, it would breach § 3.4. The Term runs for 36 months initially and renews automatically for successive 36-month periods (SOW § 5.2), potentially locking Soureth in for years. The restriction also covers "fan relationship management or marketing automation functionality" — a broad sweep that could encompass CRM tools Soureth uses for artist relations or sponsor communications.

**Recommended fix:**
- Amend § 3.4 to limit the exclusivity to the Licensed Venues identified in the applicable SOW (or to venues within a defined geographic radius of the Licensed Venues).
- Carve out from "Competing Service" any system used for events at venues that are not Licensed Venues, and any in-house tool that does not provide ticketing or access-control functionality.
- If Kogoul resists, at minimum add a most-favored-customer pricing provision so that if Soureth is ever permitted to use a second system, the pricing reflects the reduced scope.

---

## 5. Assignment Asymmetry

**Where:** Agreement § 16.1 (Licensee may not assign without Licensor's prior written consent); Agreement § 16.2 (Licensor may assign "without Licensee's consent to any person").

**Why it matters:** Kogoul can sell or assign the agreement to any entity — including a direct competitor of Soureth, a financially weaker company, or a private-equity buyer that may strip support resources — and Soureth has no veto. Given the worldwide exclusivity (§ 3.4) and the absence of a termination-for-convenience right, Soureth would be locked into a relationship with an unknown entity. The SOW's implementation investments ($96,000 in professional services, $238,000 in scanning hardware configured for KogoulGate) would be stranded if the assignee is incompatible.

**Recommended fix:**
- Amend § 16.2 to require that any assignee: (a) assumes all of Licensor's obligations in writing; (b) is not a direct competitor of Licensee; and (c) has a net worth or credit rating no less than Licensor's at the time of assignment.
- Add a provision giving Licensee the right to terminate the affected SOW (with a pro-rata refund of prepaid Subscription Fees) if Licensor assigns to a competitor or to an entity that fails to meet the financial threshold.

---

## 6. No Termination for Convenience; Automatic Renewal

**Where:** Agreement § 14 (termination only for material breach, insolvency, or extended force majeure); SOW § 5.2 (automatic renewal for successive 36-month terms); SOW § 1.2 (Non-Renewal Window is 30 days ending 120 days before expiry).

**Why it matters:** Soureth has no right to walk away from the agreement for commercial reasons. The initial 36-month term (April 6, 2026 – April 5, 2029) renews automatically for another 36 months unless Soureth gives notice during the Non-Renewal Window. For the first renewal, that window is approximately **December 6, 2028 – January 4, 2029** (30 days ending 120 days before April 5, 2029). If Soureth misses this window, it is committed through at least April 2032, with worldwide exclusivity. There is no penalty for non-renewal, but the consequence of missing the window is a three-year extension.

**Recommended fix:**
- **Immediately** calendar the Non-Renewal Window (target: set a reminder for September 1, 2028 to begin internal evaluation).
- Negotiate a termination-for-convenience right exercisable at the end of any Contract Year upon 180 days' written notice, with a pro-rata refund of prepaid Subscription Fees.
- If Kogoul resists, negotiate to extend the Non-Renewal Window to 180 days before expiry (giving Soureth a six-month decision window rather than three).

---

## 7. "Security Incident" Definition Is Unusually Narrow

**Where:** Quality Agreement § 4.1 ("Security Incident" means "any unauthorized acquisition of Cardholder Data from the production environment of the Platform"); Agreement § 12.3(c) (excludes "any liability of Licensor arising from a Security Incident" from the liability cap and consequential damages bar).

**Why it matters:** The uncapped-liability carve-out in Agreement § 12.3(c) applies only to the narrowest possible security event: unauthorized *acquisition* of *Cardholder Data*. It does not cover:
- Unauthorized access to (but not exfiltration of) Licensee Data (fan contact details, purchase histories, scan records);
- Ransomware or destructive attacks that corrupt or encrypt Licensee Data without exfiltrating Cardholder Data;
- Denial-of-service attacks;
- Loss of data integrity (e.g., the manifest staleness issue in the July 11 incident, if caused by a security failure);
- Any security event involving data other than Cardholder Data.

If a ransomware attack encrypts the Platform and takes it offline for 48 hours during a major event, Soureth's recovery is limited to Service Credits (Schedule § 4.5) and the capped liability (Agreement § 12.1), because the event is not a "Security Incident" as defined.

**Recommended fix:**
- Broaden the definition in Quality Agreement § 4.1 to: "any unauthorized access to, acquisition of, disclosure of, corruption of, or destruction of Licensee Data or Cardholder Data, or any failure of the Information Security Program that results in a material compromise of the confidentiality, integrity or availability of the Platform."
- Correspondingly, ensure Agreement § 12.3(c) captures the broadened definition.

---

## 8. Insurance Gaps: No Additional Insured on Tech E&O or Cyber; Surplus Lines Placement

**Where:** Certificate of Insurance § 4.1 (tech E&O and cyber policies show "Addl Insd: N"); Agreement § 13.2 (requires additional insured status only on CGL); Certificate of Insurance, Attachment C § C.2 (tech E&O and cyber policies placed with surplus lines insurers, not protected by the NY Property/Casualty Insurance Security Fund).

**Why it matters:**
- **No additional insured status on tech E&O/cyber:** If a Platform failure or data breach triggers a third-party claim against Soureth (e.g., a ticket holder sues Soureth for a data breach, or an artist sues for breach of contract due to a show delay caused by a Platform failure), Soureth must rely on Kogoul's contractual indemnity (Agreement § 11) rather than having direct coverage under Kogoul's insurance. The tech E&O policy carries a $100,000 self-insured retention and the cyber policy a $150,000 SIR (Certificate §§ 4.4(c), 4.5(d)). If Kogoul is slow to tender or disputes the claim, Soureth bears the SIR and the delay.
- **Surplus lines risk:** Meridian Specialty (tech E&O, rated A) and Bastion Cyber (cyber, rated A-) are non-admitted surplus lines carriers. If either becomes insolvent, Soureth has no access to the New York guaranty fund. The A- rating for Bastion is the lowest in the portfolio and sits at the absolute minimum required by Agreement § 13.1.
- **Claims-made structure:** Both the tech E&O and cyber policies are claims-made (Certificate §§ 4.4(a), 4.5(a)). If Kogoul lets the policies lapse or fails to renew, claims first made after the policy period (and after any extended reporting period) would be uncovered. The 36-month extended reporting period (Certificate § 5.2) is available only to Kogoul, not to Soureth as a certificate holder.

**Recommended fix:**
- Negotiate to be named as additional insured on the tech E&O and cyber policies (or at minimum, require Kogoul to name Soureth as a "loss payee" or "interested party" with direct notice of claim).
- Require that the cyber and tech E&O carriers maintain A.M. Best ratings of A (not A-) and size category VII or better, and that coverage be placed in the admitted market where available.
- Add a requirement that Kogoul maintain the policies continuously without gap and provide 60 days' (not 30) notice of non-renewal.
- Require Kogoul to purchase the extended reporting period automatically upon non-renewal or cancellation, at its own cost.

---

## 9. Press Release Representation on Offline Validation Contradicted by Actual Performance

**Where:** Joint Press Release § 2.4 ("If a venue's network connection is interrupted, scanners can keep validating tickets against a list stored on the device. Scan records captured offline are reconciled with the platform once the connection returns."); Notice Letter § 7 (cached manifests were stale, causing rejection of valid tickets issued or transferred after the last synchronization).

**Why it matters:** The press release was publicly distributed on April 14, 2026 and makes a specific operational representation about the reliability of offline validation. The July 11 incident demonstrated that this representation was materially misleading: offline validation did not work as described because manifests were not synchronized frequently enough to capture last-minute ticket releases and transfers. Ticket holders who read the press release (or the FAQ in § 9.4: "Venue scanners can validate tickets even when the network connection is interrupted") and relied on it may have claims against Soureth as the venue operator. Additionally, the press release undercuts Soureth's ability to argue that the offline validation failure was a minor issue — Kogoul publicly represented it as a reliable backup.

**Recommended fix:**
- Preserve the press release and the July 11 incident records as evidence of Kogoul's breach of the warranty in Agreement § 10.5(a) (Platform performs "materially in accordance with the Documentation") and § 10.5(d) (no material decrease in security).
- Require Kogoul to issue a corrected public statement or FAQ update acknowledging the manifest synchronization issue and describing the fix, at Kogoul's cost.
- In the root cause analysis and CAPA (Quality Agreement §§ 3.7, 9), require Kogoul to address manifest synchronization frequency as a specific corrective action with a target date before Soureth's next major event.
- Assess potential exposure from ticket-holder complaints (1,100+ per Notice Letter ¶ 10.1(b)) and document the causal link to the Platform failure for any insurance or indemnity claim.

---

## 10. Kogoul Controls the Availability Calculation

**Where:** Schedule § 2.4 ("Licensor's monitoring records shall be the basis on which Availability is calculated, provided that Licensee may submit its own records of Downtime observed at a Licensed Venue…and Licensor shall consider those records in good faith").

**Why it matters:** In the July 11 incident, Soureth's gate-scanning and box-office logs show Downtime from 2:47 p.m. to 7:58 p.m. (311 minutes). Kogoul's status page marked the incident "resolved" at 8:40 p.m. (Annex A to the Notice Letter). If Kogoul's automated monitoring (which tests at 1-minute intervals from two locations, per Schedule § 2.4) shows a shorter Downtime period — for example, if the monitoring nodes detected restoration at 7:30 p.m. even though venue-level scanning was still degraded until 8:06 p.m. — the calculated Availability could be higher, potentially moving the Service Credit from the 10% tier to the 5% tier. The "consider in good faith" standard is weaker than "accept" or "reconcile in favor of the longer period."

**Recommended fix:**
- Negotiate a provision that, where Licensee's venue-level records (gate-scanning logs, box-office system logs) show a longer Downtime period than Licensor's monitoring records, the longer period shall be used for the Availability calculation.
- In the interim, ensure Soureth's venue operations team preserves all raw logs (scanning, box-office, network) for a minimum of 12 months and designates a specific individual responsible for log preservation after any incident.

---

## 11. Data Return Window Is Short and Action-Required

**Where:** Agreement § 8.8 (export available only "upon Licensee's written request made within sixty (60) days" after expiry or termination; deletion follows "in accordance with its standard data retention procedures").

**Why it matters:** If the agreement terminates (for any reason), Soureth has only 60 days to request export of all Licensee Data — including years of ticket purchase history, fan contact details, scan records, pricing data and seating configurations. After 60 days, Kogoul deletes the data per its "standard data retention procedures" (which are not specified in the contract). For a company that has invested in building fan relationships through the Platform, loss of this data would be operationally devastating and could impair compliance with data protection laws (if Soureth is the controller and needs to respond to data subject requests).

**Recommended fix:**
- Negotiate to extend the export window to 180 days and to require Kogoul to retain data in a frozen, non-deleted state during that period.
- Add a requirement that Kogoul provide a data export in a commonly used format (e.g., CSV, JSON) on a quarterly basis during the Term, so Soureth maintains a current backup independent of Kogoul.
- If the relationship ends, make the export request immediately and in writing, with a copy to Kogoul's Quality Representative.

---

## 12. Transition Assistance Is Uncapped and at Kogoul's Discretion on Scope

**Where:** Agreement § 14.6 (transition assistance "at Licensor's then-current professional services rates" for "up to ninety (90) days"); SOW § 4.5 (rates of $165–$275/hour by role).

**Why it matters:** If Soureth exits the relationship (via non-renewal, termination for Kogoul's breach, or assignment by Kogoul to an unacceptable entity), it will need transition assistance to migrate ticketing for events already on sale. At $275/hour for a Solutions Architect and $225/hour for an Implementation Engineer, a 90-day transition involving four venues, data migration, reconfiguration of a successor system and staff retraining could easily exceed $100,000–$200,000. The agreement does not cap transition fees or define the scope of "reasonable transition assistance."

**Recommended fix:**
- Negotiate a fixed-fee transition assistance package (e.g., not to exceed $50,000) or a cap on hours (e.g., 200 hours at the then-current rates).
- Define "reasonable transition assistance" to include: data export in machine-readable format, reconfiguration of scanning equipment for use with a successor platform (or at minimum, provision of configuration files), and knowledge transfer sessions for Soureth's technical staff.
- Require Kogoul to make the Platform available during the transition period at no additional Subscription Fee (the current language says "on the terms of this Agreement," which could be read to include continued fee obligations).

---

## 13. Quality Agreement CAPA Process Provides a Useful Lever (Confirm Compliance)

**Where:** Quality Agreement § 9.1(b) (CAPA required following any Severity Level 1 Incident for which an RCA is delivered); § 9.3 (CAPA due within 15 Business Days after RCA delivery); Schedule § 3.7 (RCA due within 5 Business Days after Resolution of a Sev 1 Incident).

**Why it matters:** The July 11 incident was a Severity Level 1. Per the Notice Letter (¶ 6.1), Kogoul has not yet delivered a compliant RCA (it provided only a status-page summary and a short email). Once the RCA is delivered, a CAPA is triggered, and Kogoul must deliver it within 15 Business Days. The CAPA must include root cause, corrective actions, preventive actions, responsible persons and target completion dates (Quality Agreement § 9.2). This is a contractual mechanism to force Kogoul to fix the database failover issue and the manifest synchronization issue before Soureth's next major event.

**Recommended fix:**
- Track the RCA deadline: the incident was Resolved at approximately 7:58 p.m. on July 11, 2026. Five Business Days after July 11 (a Saturday) would be July 18, 2026 (a Saturday — so July 20, 2026, the following Monday, if we count from the next Business Day). The RCA was already overdue as of the Notice Letter date (August 28). Escalate via the Quality Representatives (Quality Agreement Annex 1) and, if necessary, through the Agreement § 17.2 escalation process.
- Upon receipt of the RCA, review it within 10 Business Days and provide comments under Quality Agreement § 9.4, specifically addressing: (a) why automated failover did not restore service within the 4-hour RTO (Schedule § 6.2); (b) the manifest synchronization frequency and the fix; and (c) the target date for remediation, which must precede Soureth's next designated major event.

---

## 14. Insurance Certificate Compliance – Tracking Item

**Where:** Agreement § 13.3 (certificate due within 30 days after Effective Date and upon each renewal); Certificate of Insurance (policy period January 15, 2026 – January 15, 2027; issued February 20, 2026).

**Why it matters:** The initial certificate was delivered within the 30-day window (Effective Date February 2, 2026; certificate issued February 20, 2026). The policies expire January 15, 2027. Kogoul must deliver a renewal certificate by that date. If the policies are not renewed or are reduced, Kogoul must give 30 days' prior notice (Agreement § 13.3; Certificate § 6.5). The Term runs well beyond January 2027 (at least through April 2029), so multiple renewal cycles will occur.

**Recommended fix:**
- Calendar January 15, 2027 (and each subsequent renewal date) to verify receipt of the updated certificate.
- Upon receipt of each renewal, verify that: (a) limits have not been reduced; (b) A.M. Best ratings still meet the § 13.1 threshold; (c) additional insured status on the CGL is maintained; and (d) the notice-of-cancellation endorsements are updated to reflect the new policy numbers.

---

## Summary of Priority Actions

| Priority | Issue | Action | Deadline |
|---|---|---|---|
| **Critical** | Late Service Credit request (§ 1) | Document any pre-August 14 transmission; prepare waiver/estoppel argument | Immediately |
| **Critical** | Overdue RCA from Kogoul (§ 13) | Escalate via Quality Representatives; invoke Agreement § 17.2 if no response in 10 Business Days | Now (RCA was due ~July 20) |
| **High** | Show Period definition conflict (§ 2) | Raise at next monthly project meeting; propose amendment | Next monthly meeting |
| **High** | Exclusive remedy / consequential damages bar (§ 3) | Include in renewal negotiation or side letter | Before Non-Renewal Window (Sept 2028) |
| **High** | Worldwide exclusivity (§ 4) | Negotiate geographic/venue limitation | Before Non-Renewal Window |
| **Medium** | Assignment asymmetry (§ 5) | Negotiate consent right or termination trigger | Before Non-Renewal Window |
| **Medium** | Security Incident definition (§ 7) | Broaden in Quality Agreement amendment | Next annual review (Schedule § 7.4) |
| **Medium** | Insurance gaps (§ 8) | Request additional insured on tech E&O/cyber; monitor surplus lines status | At next policy renewal (Jan 2027) |
| **Medium** | Press release / offline validation (§ 9) | Require corrected public statement; tie to CAPA | Within 30 days of CAPA delivery |
| **Low** | Data return window (§ 11) | Negotiate extension; implement quarterly data exports | Before Non-Renewal Window |
| **Low** | Transition assistance costs (§ 12) | Negotiate fixed fee or cap | Before Non-Renewal Window |
| **Administrative** | Non-Renewal Window calendar (§ 6) | Set internal reminder | **September 1, 2028** |
| **Administrative** | Insurance renewal tracking (§ 14) | Calendar renewal dates | **January 15, 2027** |