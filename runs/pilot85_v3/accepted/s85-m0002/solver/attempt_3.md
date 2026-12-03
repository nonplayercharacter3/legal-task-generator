# MEMORANDUM

**To:** Partner of Record
**From:** Associate
**Re:** Lameith Flight Kitchens, Inc. – GalleyOps Software License: Issue Identification and Recommended Actions
**Date:** [Current]

---

## 1. Exclusivity Clause Dramatically Expanded Beyond the Term Sheet

**Where:** Agreement §3.4; Term Sheet §§6.1–6.2.

**The issue.** The Term Sheet limited Lameith's exclusivity undertaking to *galley inventory forecasting software only*, at *JFK, BOS and PHL only*, and *during the Initial Term only* (Term Sheet §6.1). It expressly stated that exclusivity "will not extend to any other category of software or to any other location, and will not continue after the initial term" (Term Sheet §6.2).

The executed Agreement §3.4 instead provides:

> "During the Term and for a period of twenty-four (24) months after the expiration or termination of this Agreement for any reason, Licensee shall not, and shall cause its Affiliates not to, directly or indirectly license, subscribe to, procure, develop (whether internally or through any third party) or use any software, platform or application for **catering production, inventory, menu planning or flight provisioning** from or with any person other than Prigil, **at any location worldwide**."

This is broader in four dimensions:

| Dimension | Term Sheet | Agreement §3.4 |
|---|---|---|
| Software category | Galley inventory forecasting only | Catering production, inventory, menu planning *and* flight provisioning |
| Geography | JFK, BOS, PHL | Any location worldwide |
| Duration | Initial Term only (60 months) | Term + 24 months post-termination |
| Affiliates | Silent | Expressly bound |

**Why it matters.** Lameith is locked into Prigil for *all* catering-operations software globally for up to 84 months (60-month Term + 24-month tail), even if the relationship ends in Prigil's breach. Post-Sorvant Transaction, this could restrict the entire Sorvant Aviation Group's technology choices at any facility worldwide. The clause also prohibits Lameith from *developing* such software internally, which could stifle innovation.

**Recommended fix.** Negotiate an amendment restoring the Term Sheet's scope: limit to galley inventory forecasting, limit to the three named airports, and eliminate the 24-month post-termination tail (or reduce to 6 months). At minimum, add a carve-out for the case where the Term ends due to Prigil's material breach.

---

## 2. Availability Commitment Measured Only During 8 a.m.–6 p.m. Eastern, Monday–Friday

**Where:** Agreement §1.1 (definition of "Operating Hours"); SOW §1.2 (local definition); SLS §§2.1, 2.2.

**The issue.** The Agreement defines "Operating Hours" as "8:00 a.m. to 6:00 p.m. Eastern Time, Monday through Friday, excluding New York bank holidays" (Agreement §1.1). The SLS calculates Availability as a percentage of "Scheduled Minutes," which are "the total number of minutes of Operating Hours in the Measurement Period" (SLS §2.2(a)). The 99.5% Availability Commitment therefore applies *only* during those hours (SLS §2.1).

The SOW defines "Operating Hours" differently—"03:00 to 23:00 local time at the relevant kitchen, seven days a week"—but expressly limits that definition to "for purposes of this Statement of Work only" (SOW §1.2). Under the order of precedence (Agreement §19.4: Agreement controls over SOW), the Agreement's narrower definition governs the SLS.

**Why it matters.** Lameith's flight kitchens operate from approximately 03:00 to 23:00, seven days a week. The platform is used to generate production plans, galley load lists, and process flight feeds during early-morning and late-evening shifts and on weekends—precisely when flights are being catered. During all of that time (roughly 14 hours per day plus all of Saturday and Sunday), there is **no availability commitment, no service credit, and no termination right** for downtime. A complete platform outage at 4 a.m. on a Saturday would not count as Downtime under the SLS.

This is the single most operationally significant gap in the arrangement.

**Recommended fix.** Amend the Agreement's definition of "Operating Hours" (or add a SLS-specific definition) to cover the actual production hours of the kitchens: 03:00 to 23:00 local time at each kitchen, seven days a week. Alternatively, add a separate "Production Hours" definition in the SLS and tie the Availability Commitment to it. At minimum, extend the commitment to include weekends.

---

## 3. Support Desk Unavailable Outside 8 a.m.–6 p.m. for All but Severity 1 Incidents

**Where:** Agreement §6.2; SLS §5.4 (Coverage column).

**The issue.** The support desk is staffed only during "Operating Hours" (i.e., 8 a.m.–6 p.m. ET, Mon–Fri) (Agreement §6.2). The SLS response/resolution table shows that Severity 2, 3, and 4 incidents have "Operating Hours" coverage only (SLS §5.4). The 24/7 emergency hotline is available solely for Severity 1 incidents.

**Why it matters.** A Severity 2 incident (e.g., a material defect in data passed through the airline flight-schedule interface, or a degraded Critical Function with a workaround) that occurs at 2 a.m. during a production shift will not receive a Prigil response until 8 a.m.—a six-hour gap during which Lameith's kitchen is operating on a degraded system. Given that flight catering is time-critical (meals must be loaded before departure), even a "degraded" function during early-morning production can have serious operational consequences.

**Recommended fix.** Extend the support desk (or at minimum the emergency hotline) to cover Severity 2 incidents 24/7, or redefine the coverage column in SLS §5.4 to use the kitchen production hours rather than the Agreement's "Operating Hours."

---

## 4. Rejection Notice Appears to Have Been Delivered Late, Triggering Deemed Acceptance

**Where:** SOW §§5.1, 5.3; Amendment No. 1, Recitals E–F and §6.

**The issue.** Prigil delivered a Readiness Notice on **Monday, March 2, 2026** (Amendment Recital E). Under SOW §5.3, Lameith had **ten (10) Business Days** from receipt to deliver a Rejection Notice. Counting from March 3 (the day after receipt), the tenth Business Day falls on **Monday, March 16, 2026** (no intervening U.S. holidays). Lameith delivered its Rejection Notice on **March 24, 2026**—four Business Days after the deadline.

SOW §5.3 provides: "If Licensee does not deliver a Rejection Notice within that period, the Core Platform shall be **deemed accepted** on the last day of that period."

**Why it matters.** If deemed acceptance occurred on March 16, 2026:

- Milestone 3 was achieved and the $310,000 Milestone 3 Fee is payable (SOW §§5.5(a), 4.3).
- The Warranty Period began and ended 90 days later, on June 14, 2026 (Agreement §1.1, §10.2).
- Prigil was obligated to proceed with Phase 2 (BOS) and Phase 3 (PHL) deployments (SOW §5.5(c)).
- Lameith's right to terminate under SOW §5.4 (repeated failure) is lost, because that section "apply[s] only before Acceptance of the Core Platform" (SOW §5.4, last sentence).
- Lameith has been paying full Subscription Fees ($684,000/year) since November 3, 2025 (SOW §§2.1, 4.1) for a platform that, on its own position, has not met the Acceptance Criteria.

The Amendment preserves the dispute: Recital F states "Licensee maintains that the Core Platform has not been Accepted. The parties have not reached agreement on that matter," and §6.1 provides that the Amendment "does not affect either party's position on whether, or when, the Core Platform has been Accepted."

**Can this be resolved from the documents alone?** No. The documents confirm the dates but do not explain *why* Lameith's Rejection Notice was four days late. If there was a delivery issue, a holiday observed in a different jurisdiction, or a good-faith dispute about when the Readiness Notice was "received" (SOW §5.3 says "after receipt"), the analysis could differ. The notice provision (Agreement §19.5) requires delivery by hand, overnight courier, or certified mail for formal notices; the SOW §10.2 adds that a copy should be sent by email to the project manager. If the Readiness Notice was sent by email only, there may be an argument that it was not validly "received" for purposes of triggering the 10-Business-Day clock.

**Recommended fix.** (1) Immediately investigate the delivery method and timestamp of the March 2 Readiness Notice. If it was sent by email only, there is a colorable argument that the SOW §5.3 clock never started, because SOW §10.2 and Agreement §19.5 require formal delivery for notices. (2) Preserve all evidence of the delivery method. (3) If the deemed-acceptance argument is strong for Prigil, consider whether to assert it or to negotiate a resolution (e.g., a further correction period in exchange for Lameith's agreement that acceptance is pending). (4) Do not allow further Readiness Notices to go unresponded-to; calendar the 10-Business-Day deadline the moment any new Readiness Notice arrives.

---

## 5. Liability Cap Not Conformed to Restated Indemnification Section—Data Security Indemnity May Be Capped

**Where:** Agreement §12.3(a); Amendment No. 1 §2.1 (restated §11).

**The issue.** Agreement §12.3(a) provides that the liability cap in §12.1 does not apply to "a party's obligations under **Section 11.1**." In the original Agreement, §11.1 was Prigil's IP infringement indemnity—so the cap exclusion was intended to protect that indemnity from the 12-month-fees cap.

The Amendment deleted and restated all of Section 11. Under the new numbering:

- New §11.1 = **Indemnity by Licensee** (Lameith's indemnity to Prigil)
- New §11.2(a) = Prigil's IP infringement indemnity
- New §11.2(b) = **Prigil's Data Security indemnity** (the entire purpose of the Amendment per Recital D)

The Amendment did **not** amend §12.3. As a result, §12.3(a) now references "Section 11.1," which is Lameith's indemnity obligation to Prigil. Prigil's indemnities (new §11.2(a) and §11.2(b)) are **not** excluded from the cap.

**Why it matters.** The cap is "the total amount of fees paid or payable in the 12 months preceding the event giving rise to the claim" (Agreement §12.1). With annual Subscription Fees of $684,000, the cap is approximately $684,000. A data breach affecting airline customers, passengers, and regulatory authorities could generate notification costs, credit monitoring, forensic investigation, and third-party claims far in excess of that amount. The Data Security indemnity (new §11.2(b)) was negotiated specifically in connection with the Sorvant Transaction to protect Lameith from exactly this risk (Amendment Recital D), yet it may be effectively capped at $684,000.

Additionally, the new §11.2(b) expressly includes as "Losses" the costs of notification, credit monitoring, call-center operations, and forensic investigation (new §11.2(b), clauses (A)–(D)). If those are subject to the cap, the indemnity is of limited practical value.

**Recommended fix.** Amend Agreement §12.3 to add: "(e) a party's obligations under Section 11.2 (as restated by Amendment No. 1)." This should be a straightforward scrivener's-error correction, but it must be done before a claim arises.

---

## 6. Change of Control: Sorvant Transaction Requires Prigil's Consent or Triggers Termination Right

**Where:** Agreement §18.2; Amendment No. 1, Recital C.

**The issue.** Amendment Recital C confirms that Lameith Holdings LLC (Lameith's sole shareholder) has signed a stock purchase agreement with Sorvant Aviation Group, Inc. to acquire all of Lameith's equity. When that transaction closes, Lameith will undergo a "Change of Control" as defined in Agreement §18.2 (acquisition of >50% of voting equity of an entity that controls Lameith).

Agreement §18.2 deems a Change of Control to be an assignment requiring the other party's prior written consent. If consent is not obtained, "the other party may terminate this Agreement by giving ten (10) days' written notice."

The Amendment, though negotiated "in connection with the Sorvant Transaction" (Recital D), does **not** address the Change of Control consent requirement. It does not obtain Prigil's consent, waive the requirement, or modify §18.2.

**Why it matters.** Prigil holds a unilateral right to terminate the entire software arrangement (license, hosting, support, implementation) within 10 days of the Sorvant closing if it chooses. This gives Prigil significant leverage over the transaction and over Lameith's post-closing operations. If Prigil terminates, Lameith (now a Sorvant subsidiary) would lose access to the GalleyOps platform with only the transition assistance in Agreement §15.2 (up to 6 months at prorated rates).

**Contrast with the office lease.** The lease expressly provides that "a transfer of equity interests in Tenant or in any entity controlling Tenant is not an assignment of this Lease" (Lease §10.3, last sentence). No landlord consent is required. The software agreement is far more restrictive.

**Recommended fix.** Before the Sorvant Transaction closes, obtain Prigil's written consent to the Change of Control under §18.2. The consent must be "in a writing signed by an authorized officer of the consenting party that expressly references this Section 18.2" (Agreement §18.2). If Prigil refuses or demands concessions, consider whether to (a) make consent a condition to closing in the stock purchase agreement, or (b) negotiate a waiver or amendment to §18.2 as part of a broader settlement of the acceptance dispute (see Issue 4).

---

## 7. Auto-Renewal for a Further 60 Months with Only 30 Days' Notice to Opt Out

**Where:** Agreement §14.2; SOW §2.1; SOW §4.5.

**The issue.** The Initial Term is 60 months (SOW §2.1). Upon expiration, the Agreement "shall automatically renew for successive renewal terms, each equal in length to the Initial Term" (Agreement §14.2)—i.e., another 60 months. Either party must give written notice of non-renewal "at least thirty (30) days before expiration of the then-current term."

Renewal pricing is the final-year rate plus up to 4% (SOW §4.5), with 90 days' notice of any increase.

**Why it matters.** If Lameith (or its successor) misses the 30-day window at the end of the 60-month Initial Term (approximately November 2030), it is locked in for another five years. Given the exclusivity clause (Issue 1), the combined effect is a potential 15-year lock-in to Prigil for all catering-operations software worldwide. The 30-day notice period is short and easy to miss, particularly in a large organization undergoing a change of control.

**Recommended fix.** (1) Calendar the non-renewal deadline immediately (30 days before the end of the Initial Term, i.e., approximately October 2030). (2) Negotiate an amendment extending the non-renewal notice period to 90 or 120 days. (3) Consider whether the auto-renewal should be for a shorter period (e.g., 12 months) rather than another full 60-month term, as the Term Sheet contemplated that renewal terms and pricing would be "agreed" (Term Sheet §7.4) rather than automatically set at the same length.

---

## 8. Subscription Fees Running from the Effective Date Despite Unresolved Acceptance

**Where:** SOW §§2.1, 2.2, 4.1; Amendment Recitals E–F.

**The issue.** The Subscription Period began on the Effective Date (November 3, 2025) (SOW §2.1). The first annual Subscription Fee of $684,000 was invoiced on that date (SOW §4.1). Prigil was to provide "production access for each kitchen no later than its scheduled Go-Live date under the Project Plan" (SOW §2.2). Lameith has been using the Core Platform in production at JFK (Amendment Recital E; SOW §5.7).

However, the Core Platform has not been Accepted (or, per Prigil's likely position, was deemed accepted on March 16, 2026—see Issue 4). In either scenario, Lameith is paying full subscription fees for a platform that has failed to meet the Acceptance Criteria (including defects in the flight schedule and passenger load interface, per Amendment Recital E).

**Why it matters.** Lameith has paid (or accrued) approximately $684,000 in Subscription Fees for roughly 10 months (November 2025 – September 2026) for a platform that, on Lameith's position, does not yet conform to the Specifications. If the acceptance dispute is resolved in Prigil's favor (deemed acceptance), Lameith has paid for a platform that was non-conforming at the time of deemed acceptance. If resolved in Lameith's favor, Lameith has been paying for a service that Prigil has not yet successfully delivered.

**Recommended fix.** (1) Reserve the right to claim a credit or abatement of Subscription Fees for the period during which the Core Platform was non-conforming, to be asserted as part of the resolution of the acceptance dispute. (2) Ensure that the SLS service credits are being calculated and applied for the period since production access began (SLS §1.2, "Measurement Period" definition; SLS §6.5). (3) If the acceptance dispute is resolved by settlement, negotiate a fee credit or extension of the Subscription Period.

---

## 9. Exclusivity Binds Affiliates Worldwide—Post-Sorvant, This Could Restrict the Entire Sorvant Group

**Where:** Agreement §3.4; Term Sheet §2.1.

**The issue.** Section 3.4 requires Lameith to "cause its Affiliates not to" use competing software "at any location worldwide." "Affiliate" is defined as any entity that controls, is controlled by, or is under common control with Lameith (Agreement §1.1).

After the Sorvant Transaction closes, Sorvant Aviation Group, Inc. will own Lameith. Any other entity owned by Sorvant (other airlines, catering operations, logistics subsidiaries) will be an "Affiliate" of Lameith. The exclusivity clause would prohibit *all* of those entities from using any catering-production, inventory, menu-planning, or flight-provisioning software from anyone other than Prigil, at any location worldwide, for the duration of the Term plus 24 months.

**Why it matters.** This could prevent Sorvant's other operating companies from using their existing or preferred systems. It gives Prigil a de facto lock-in on the entire Sorvant group's catering technology stack, far beyond what Lameith alone would have agreed to in the Term Sheet.

**Recommended fix.** Negotiate a carve-out from §3.4 for Affiliates that are not engaged in flight catering operations, or limit the Affiliate restriction to Affiliates that operate flight kitchens. At minimum, ensure that the Sorvant Transaction's consent process (Issue 6) is the opportunity to address this.

---

## 10. SOW "Operating Hours" Definition Creates Internal Inconsistency for Hypercare and Training

**Where:** SOW §1.2; SOW §§3.3(g), 8.2.

**The issue.** The SOW defines "Operating Hours" as "03:00 to 23:00 local time at the relevant kitchen, seven days a week" for SOW purposes only. Hypercare requires "at least one consultant on site during the kitchen's Operating Hours" (SOW §3.3(g)), and training must be scheduled "within each kitchen's Operating Hours" (SOW §8.2). These provisions correctly use the SOW's broader definition.

However, the SLS (which governs availability and support) uses the Agreement's narrower definition. This creates a situation where Prigil's consultants are on-site from 03:00 to 23:00 during hypercare, but the platform's availability is not contractually measured during those extended hours. If the platform goes down at 4 a.m. during hypercare, Prigil's on-site consultant is there, but there is no SLS service credit or termination trigger.

**Why it matters.** During the critical go-live and hypercare period, Lameith has the *appearance* of 24/7 support (on-site consultant) but the *contractual protection* of only 8 a.m.–6 p.m. availability. The consultant's presence is an implementation service, not a service level commitment.

**Recommended fix.** This is subsumed by the fix for Issue 2 (redefine Operating Hours in the SLS to match kitchen production hours). If that is not achievable, add a specific hypercare-period provision to the SLS that extends the Availability Commitment to the kitchen's actual production hours during the 14-day hypercare window.

---

## 11. Amendment Does Not Address the Acceptance Dispute—Risk of Further Readiness Notices

**Where:** Amendment §§6.1–6.2; SOW §§5.3, 5.4.

**The issue.** Amendment §6.2 requires Prigil to "continue to correct the failures identified in the Rejection Notice" and to report status in weekly reports. The parties are to "continue to discuss the Acceptance status" through the steering committee. But the Amendment does not set a deadline for Prigil to deliver a corrected platform or a further Readiness Notice.

If Prigil delivers a second Readiness Notice, Lameith has only 10 Business Days to reject it (SOW §5.3). Given that the first Rejection Notice was (apparently) 4 days late, there is a real risk that Lameith's project team, still dealing with the first rejection cycle, could miss the window for a second or third Readiness Notice. Each missed window triggers deemed acceptance.

**Why it matters.** A second deemed acceptance would make the dispute much harder to unwind and would further entrench Prigil's position that Milestone 3 is achieved and the Warranty Period has run.

**Recommended fix.** (1) Implement an internal alert system: the moment a Readiness Notice is received (by any method), the 10-Business-Day clock starts. Assign a single owner to calendar the deadline. (2) In the steering committee discussions (Amendment §6.2), seek a written agreement that no further Readiness Notice will be delivered until the parties have resolved the status of the first one, or that the 10-Business-Day period will be extended by mutual agreement for the next cycle. (3) Consider whether to proactively deliver a "for clarity" letter stating Lameith's position that the first Rejection Notice was timely (e.g., because the Readiness Notice was not validly delivered under Agreement §19.5), to put Prigil on notice of the dispute before any second Readiness Notice.

---

## 12. NDA Disclosure Period and Residual Protection Gap

**Where:** NDA §§2.1, 9.1–9.2; Agreement §13.1.

**The issue.** The NDA covers information disclosed "in connection with the Purpose" (evaluating the transaction) during the Disclosure Period, which runs from July 14, 2025 to the earlier of July 14, 2027 or termination by notice (NDA §9.1). Obligations survive for 3 years after the Disclosure Period ends (NDA §9.2).

The Agreement's confidentiality provision (§13.1) covers information disclosed "in connection with this Agreement." Information shared during the August 2025 scoping workshop (Term Sheet §3.4) and the product demonstrations was shared in connection with the NDA's "Purpose," not the Agreement. Once the NDA's Disclosure Period ends (July 14, 2027), no new information is covered, and the 3-year survival runs to approximately July 14, 2030.

The Agreement's confidentiality obligations run for 5 years post-termination (Agreement §13.6). If the Agreement terminates in, say, 2028, its confidentiality obligations run to 2033. But information that was *only* covered by the NDA (e.g., Prigil's product roadmap shared during the demo, or Lameith's legacy system architecture shared during the scoping workshop) would lose protection in 2030, even though the Agreement's own confidentiality obligations continue to 2033.

**Why it matters.** This is a relatively narrow gap, but it could matter if, for example, Prigil shared competitive pricing information or product roadmaps during the evaluation phase that Lameith received. After 2030, that information would no longer be protected by the NDA, and it may not fall within the Agreement's §13.1 definition (which covers information disclosed "in connection with this Agreement").

**Recommended fix.** Low priority. If the parties amend the Agreement for any of the other issues above, add a sentence to §13.1 clarifying that Confidential Information also includes information disclosed in connection with the NDA or the Term Sheet. Alternatively, confirm that no sensitive information was shared outside the scope of the Agreement's §13.1.

---

## 13. Order of Precedence May Work Against Lameith on the Operating Hours Issue

**Where:** Agreement §19.4.

**The issue.** The order of precedence is: (1) executed amendments, (2) License Agreement, (3) Service Level Schedule, (4) Statement of Work. The SOW's broader definition of "Operating Hours" (03:00–23:00, 7 days) is in the lowest-priority document. Even if it were not expressly limited to "SOW purposes only," the Agreement's definition would control under the precedence clause.

**Why it matters.** This confirms that the fix for Issue 2 must come through an amendment to the Agreement or the SLS (both higher in the precedence order), not through the SOW.

**Recommended fix.** Addressed in Issue 2.

---

## 14. SLS Service Credit Cap May Be Inadequate Given the Current State of the Platform

**Where:** SLS §6.4.

**The issue.** Total Service Credits are capped at 35% of the Monthly Subscription Fee per Measurement Period. Monthly Subscription Fee = $684,000 ÷ 12 = $57,000. Maximum monthly credit = $19,950.

**Why it matters.** If the platform is experiencing significant downtime (as suggested by the failed acceptance testing and the defects in the flight schedule interface), the 35% cap may provide only token compensation. For context, if the platform is down 50% of Operating Hours in a month, the availability would be ~75%, yielding a 25% credit ($14,250) under SLS §6.1, plus potential resolution credits under §6.2, but still capped at $19,950 total. Lameith is paying $57,000 for a service that is half-down and receiving at most $19,950 in credits—a net cost of $37,050 for a non-functional platform.

**Recommended fix.** The chronic-failure termination rights (SLS §9.1; Agreement §14.3) are the more important protection here. Ensure Lameith is tracking monthly availability against the 97% single-month termination threshold (SLS §9.1(a)). If the platform is consistently below 97%, Lameith should consider exercising the termination right rather than relying on service credits.

---

## 15. Items That Cannot Be Resolved from the Documents Alone

| # | Item | What is needed |
|---|---|---|
| A | Whether the March 2, 2026 Readiness Notice was validly delivered under Agreement §19.5 (hand, courier, or certified mail) or sent by email only | Delivery records, email headers, courier receipts |
| B | Whether the Sorvant Transaction has closed or is expected to close, and whether Prigil has been asked for (or has given) Change of Control consent | Stock purchase agreement closing conditions; correspondence with Prigil |
| C | The current status of Prigil's correction work on the defects identified in the March 24, 2026 Rejection Notice | Weekly status reports under SOW §6.4; steering committee minutes |
| D | Whether Prigil has delivered the updated certificate of insurance for the $10M cyber policy required by Amendment §3.2 (due within 30 days of September 14, 2026, i.e., by October 14, 2026) | Certificate of insurance |
| E | The actual availability figures for each Measurement Period since production access began at JFK | SLS §7.1 monthly reports |
| F | Whether Lameith has designated any blackout periods under SLS §4.4 | Written notices to Prigil |
| G | The identity of Lameith's "designated security contact" (Director of Information Security) under Amendment §5.2, and whether that person has been notified of any Security Incidents | Internal records |

---

## Summary of Recommended Actions (Priority Order)

1. **Urgent:** Investigate the delivery method of the March 2, 2026 Readiness Notice and assess the deemed-acceptance risk (Issue 4). Preserve all evidence.
2. **Urgent:** Obtain Prigil's written consent to the Change of Control before the Sorvant Transaction closes (Issue 6).
3. **High:** Negotiate an amendment to §12.3 to exclude the restated §11.2 indemnities from the liability cap (Issue 5).
4. **High:** Negotiate an amendment to the definition of "Operating Hours" as used in the SLS to reflect actual kitchen production hours (Issue 2).
5. **High:** Negotiate a reduction in the scope and duration of the exclusivity clause in §3.4 (Issue 1).
6. **Medium:** Calendar the 30-day non-renewal notice deadline and the 10-Business-Day Rejection Notice deadline for any future Readiness Notices (Issues 7, 11).
7. **Medium:** Confirm receipt of the updated cyber insurance certificate (Issue 15.D).
8. **Medium:** Request and review all SLS monthly reports to date to assess whether chronic-failure termination thresholds are being met (Issues 14, 15.E).
9. **Low:** Address the NDA residual protection gap in any future amendment (Issue 12).