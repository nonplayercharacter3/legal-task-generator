# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Steiton Hospitality Group, LLC – Kaidurt Systems, Inc. Software License Agreement: Issue Identification

---

## 1. Change of Control – Consent Not Sought (Urgent)

**Where:** Agreement § 17.2; Notice Letter § 1.1–1.2

**Issue.** Section 17.2 provides that any "sale or other transfer (in one transaction or a series of related transactions) of a majority of the equity or voting interests of Licensee **or of any direct or indirect parent of Licensee**" is "deemed an assignment requiring Licensor's prior written consent." The Notice Letter confirms that Aldermoor Lodging Partners, L.P. will acquire all equity of Steiton Holdings Corp., Steiton's direct parent, at a closing expected in January 2027. This squarely triggers § 17.2.

However, the Notice Letter does not request consent. It states, "The Agreement will continue unaffected, and Steiton will continue to perform its obligations under it in the ordinary course" (Notice Letter § 1.2). It provides information and makes operational requests but never asks Kaidurt to consent to the deemed assignment. Section 17.2 further provides that "[a]ny assignment or deemed assignment made without such consent is void, and Licensor may terminate this Agreement by written notice to Licensee given within ninety (90) days after Licensor becomes aware of the assignment or deemed assignment."

**Why it matters.** Kaidurt now has actual knowledge of the transaction (the Notice Letter was sent by overnight courier and email on October 14, 2026). If Kaidurt determines it does not consent, it has a 90-day window from awareness to terminate. Even though § 17.1 states consent "shall not be unreasonably withheld," the procedural defect leaves Steiton exposed to an argument that the agreement is void or terminable. Given that the PMS runs all 12 properties, a termination right in Kaidurt's hands is a significant leverage point.

**Recommendation.** Send a supplemental letter to Kaidurt's General Counsel formally requesting consent under § 17.2, citing the facts that (a) Steiton's corporate identity, EIN, bank accounts, and management are unchanged; (b) no Licensed Property is being transferred; and (c) the transaction does not alter the credit profile (Steiton Holdings remains the guarantor under the Parent Guaranty, and Aldermoor is a lodging investment partnership). Request written confirmation of consent before the expected January 2027 closing. If Kaidurt raises conditions, negotiate them now rather than at closing.

---

## 2. Exclusivity Clause – Overly Broad and Long-Duration

**Where:** Agreement § 3.4; Agreement § 1.1 (definition of "Competing Product"); SOW § 6.1–6.2

**Issue.** Section 3.4 prohibits Steiton and all of its Affiliates from licensing, subscribing to, using, deploying, developing, or procuring any "Competing Product" at any lodging property "owned, operated, managed or franchised by Licensee or any of its Affiliates, whether such property is owned, operated, managed or franchised as of the Effective Date or at any time thereafter, located anywhere in the world."

The definition of "Competing Product" (Agreement § 1.1) covers "property management, reservation, central reservation or booking-engine, revenue management, point-of-sale, spa or guest messaging functionality for lodging properties." This is extraordinarily broad. It means Steiton cannot:

- Use a third-party revenue management system (e.g., IDeaS, Duetto, or even an in-house tool) at any property;
- Deploy a different POS system for hotel restaurants, bars, or spas;
- Use any spa management software;
- Use any guest messaging platform other than Kaidurt's Messaging Module;
- Do any of the above at properties acquired, franchised, or managed during the Term.

The Initial Term is 36 months from the Go-Live Date (June 16, 2025 through June 16, 2028) (SOW § 6.1). The Renewal Period is 60 months (SOW § 6.2), with auto-renewal unless 90 days' notice is given (Agreement § 14.2). If Steiton does not give non-renewal notice by March 18, 2028, it is locked in until at least June 2033, and the exclusivity runs for the entire Term.

**Why it matters.** For a boutique hotel group that may acquire or franchise new properties, this clause restricts technology choices across the entire portfolio for a decade or more. It also captures properties that do not use Kaidurt's PMS at all (e.g., a newly acquired property still running its legacy system during transition). The "Affiliates" language means even sister companies under the same parent are bound.

**Recommendation.** In connection with the consent request (Issue 1), raise the exclusivity scope as a negotiating point. Seek to narrow "Competing Product" to exclude (a) revenue management tools, (b) POS systems, and (c) spa software, or at minimum limit the exclusivity to properties actually running the Kaidurt PMS. Alternatively, negotiate a carve-out for properties acquired after a specified date that are not yet converted to Kaidurt. If Kaidurt will not agree, calendar the non-renewal notice deadline (90 days before the end of each term) so Steiton is not inadvertently locked into another 60-month cycle.

---

## 3. Data Protection Losses – Narrowly Defined, Limiting Uncapped Recovery

**Where:** DPA § 1.1 (definition of "Data Protection Losses"); Agreement § 12.4(c); Agreement § 12.3

**Issue.** The Agreement excludes "Data Protection Losses arising from Licensor's breach of its data security obligations" from both the consequential damages waiver (§ 12.1) and the liability cap (§ 12.3). This is the one category of data-breach-related loss that is uncapped. However, "Data Protection Losses" is defined in DPA § 1.1 as only "fines and penalties imposed on Controller by a Supervisory Authority."

This means the following costs of a Kaidurt data breach are **capped** at 12 months of Fees (approximately $540,000: $486,000 subscription + $54,000 messaging):

- Costs of notifying affected guests and regulators (state breach notification, FTC, etc.);
- Credit monitoring services for affected individuals;
- Defense and settlement of class-action lawsuits by guests;
- Forensic investigation costs;
- Business interruption costs from a breach;
- Reputational harm / lost bookings.

Only the regulatory fine itself is uncapped.

**Why it matters.** A breach affecting 1,025 rooms across 12 properties could involve tens of thousands of guest records. Notification, credit monitoring, and class-action defense costs could easily exceed $5 million. Steiton's recovery from Kaidurt for those costs would be capped at roughly $540,000. The DPA § 12.1 reimbursement obligation is co-extensive with the definition, so it too is limited to regulatory fines.

**Recommendation.** This is difficult to fix retroactively without Kaidurt's agreement, but it should be raised in any renegotiation (e.g., in connection with the consent request or a renewal). The definition should be expanded to include, at minimum: (a) reasonable costs of breach notification to Data Subjects and regulators; (b) reasonable costs of credit monitoring; (c) reasonable forensic investigation costs; and (d) amounts paid in settlement of third-party claims arising from the breach. If Kaidurt resists, seek to raise the general liability cap for data security claims specifically (e.g., 3× or 5× annual Fees).

---

## 4. Liability Cap – Low Relative to Operational Risk

**Where:** Agreement § 12.3; Agreement § 12.1

**Issue.** The aggregate liability cap is "the Fees paid or payable by Licensee under this Agreement in the 12 months preceding the event giving rise to the claim" (approximately $540,000). Combined with the exclusion of all indirect, consequential, and lost-profit damages (§ 12.1), Steiton's maximum recovery for a prolonged PMS outage, a failed implementation, or a security breach (other than regulatory fines) is limited to this amount.

For context: 12 properties × ~85 average rooms × ~$250 ADR = roughly $255,000 in potential room revenue per day. A multi-day outage could result in lost revenue far exceeding the cap, but that revenue loss is expressly excluded as consequential damages.

**Why it matters.** The cap is the ceiling on Steiton's contractual recovery for virtually all scenarios short of gross negligence, willful misconduct, or fraud (§ 12.4(d)). For a hosted PMS that is the operational backbone of 12 hotels, this is a thin protection.

**Recommendation.** The cap is a standard market term and difficult to change post-signing. However, the service credits (Quality Agreement § 6) and the chronic failure termination right (Quality Agreement § 6.6) provide some additional protection. Steiton should: (a) ensure its own cyber/technology E&O insurance (if any) accounts for the gap; (b) maintain the property-level contingency reports required by Quality Agreement § 7.5 to minimize operational impact of outages; and (c) in any future negotiation, seek a super-cap for data security breaches (e.g., 3× annual Fees) or alignment with Kaidurt's own technology E&O insurance limits ($5,000,000 under Agreement § 8.6(b)).

---

## 5. Auto-Renewal – 60-Month Renewal Periods with 90-Day Notice

**Where:** SOW § 6.1–6.2; Agreement § 14.2–14.3

**Issue.** The Initial Term is 36 months from the Go-Live Date (June 16, 2025 – June 16, 2028). Upon expiration, the Agreement renews automatically for successive 60-month (5-year) periods unless either party gives written notice of non-renewal at least 90 days before the end of the then-current term. The first non-renewal notice deadline is therefore **March 18, 2028**.

Renewal fees are fixed at the rate in effect at the end of the preceding contract year (SOW § 5.6), which is favorable (no unilateral price increases). But the 60-month renewal period means that if Steiton misses the 90-day window, it is committed for five more years.

**Why it matters.** Combined with the exclusivity clause (Issue 2), missing the non-renewal deadline locks Steiton into Kaidurt's platform—and prohibits use of competing technology—across its entire portfolio for another five years. For a growing hotel group, this is a significant strategic constraint.

**Recommendation.** Calendar the non-renewal notice deadline (March 18, 2028, and 90 days before the end of each subsequent renewal term) with a reminder at the 120-day mark (to align with Kaidurt's obligation to provide the renewal fee statement under Agreement § 14.3). Build the decision into Steiton's annual technology budget cycle so it is not an afterthought.

---

## 6. Parent Guaranty – Broad Scope, Washington Governing Law, and Absolute Obligations

**Where:** Parent Guaranty §§ 2.1–2.2, 3.1–3.4, 4.1–4.2, 5.1–5.2, 14.1–14.2

**Issue.** Several features of the Parent Guaranty warrant attention:

- **Scope.** It covers all Fees under all License Documents (including the Messaging Module Fee and any future SOWs) **and** all of Licensee's non-payment obligations under the License Documents (Guaranty § 2.2), including Licensee's indemnification obligations under Agreement § 11.4. It is a continuing guaranty (Guaranty § 3.2) that survives amendments without Guarantor's consent (Guaranty § 4.1(a), 4.2).

- **Absolute and unconditional.** Guarantor has waived virtually all suretyship defenses (Guaranty § 5.2). Its only meaningful defenses are those Licensee itself could assert (Guaranty § 2.4), excluding bankruptcy-related defenses.

- **Governing law and forum.** The Guaranty is governed by **Washington** law with exclusive jurisdiction in **King County, Washington** (Guaranty §§ 14.1–14.2), while the Agreement is governed by **New York** law with exclusive jurisdiction in **New York County** (Agreement §§ 19.1–19.2). This mismatch means Steiton Holdings Corp. could be sued in Washington on the Guaranty while the underlying Agreement dispute is in New York.

- **Subordination.** Any indebtedness of Licensee owed to Guarantor is subordinated to the Guaranteed Obligations (Guaranty § 6.2). This means if Steiton owes money to Holdings (e.g., intercompany loans), Holdings cannot collect until Kaidurt is paid in full.

- **Enforcement costs.** Guarantor pays Kaidurt's attorneys' fees if Kaidurt successfully enforces the Guaranty (Guaranty § 10.5).

**Why it matters.** Steiton Holdings Corp. (the public or near-public parent) has an uncapped, unconditional exposure to Kaidurt for all of Steiton's contractual obligations, including indemnity payments. The Washington forum clause adds litigation cost and inconvenience. The subordination clause could restrict Holdings' ability to manage intercompany cash flows.

**Recommendation.** The Guaranty is already signed and in effect. The practical steps are: (a) ensure Holdings' finance team models the worst-case exposure (all Fees + indemnity obligations) in its credit facilities and covenant calculations; (b) if Holdings enters into any new credit agreement, confirm the lenders are aware of the Guaranty and that it does not trigger a change-of-control or restricted-payment provision; (c) note that the Guaranty is released for future obligations if the Agreement is assigned to a non-Affiliate with a replacement guaranty (Guaranty § 11.2), which could be relevant in a future sale of Steiton.

---

## 7. Press Release – Section 19.9 Consent Documentation Gap

**Where:** Agreement § 19.9; Press Release (June 24, 2025)

**Issue.** Section 19.9 provides: "Neither Party shall use the other Party's name, logos or trademarks in any press release, marketing material or public announcement without the other Party's prior written consent, except that Licensor may identify Licensee as a customer in a customer list once the Go-Live Date has occurred, unless Licensee objects in writing."

The June 24, 2025 press release goes well beyond identifying Steiton as "a customer in a customer list." It uses Steiton's name and hotel names throughout, quotes Steiton executives (Desmond Arkwright, Priya Lindqvist), describes Steiton's portfolio in detail, and characterizes the operational benefits to Steiton. The "customer list" exception does not cover this.

There is no document in the folder evidencing Steiton's prior **written** consent to the press release. The inclusion of executive quotes suggests verbal or email approval, but § 19.9 requires written consent.

**Why it matters.** If Kaidurt issues future marketing materials referencing Steiton (e.g., case studies, website testimonials, RFP responses), the same consent requirement applies. The Notice Letter (Section 7.3) already asks Kaidurt not to refer to Steiton, Holdings, Aldermoor, or the Transaction without written consent, which is appropriate going forward. But the lack of documented consent for the June 2025 release is a minor precedent issue.

**Recommendation.** Low urgency. If Steiton is comfortable with the June 2025 release, no action is needed. For future Kaidurt marketing use of Steiton's name, ensure consent is documented in writing (email suffices under § 18.1, but a signed approval is cleaner). The Notice Letter's § 7.3 instruction is appropriate and should be maintained.

---

## 8. Suspension Right – 60-Day Path to PMS Shutdown

**Where:** Agreement § 6.4

**Issue.** If an undisputed invoice is not paid within 30 days of receipt (§ 6.2), it becomes overdue. If it remains unpaid 45 days after the due date, Kaidurt may suspend access to the Licensed Software upon 15 days' prior written notice. The total path from invoice receipt to suspension is therefore: 30 days (payment term) + 45 days (grace period) + 15 days (notice) = **90 days from invoice receipt**, or **60 days from the payment due date**.

**Why it matters.** A PMS suspension across 12 operating hotels would be catastrophic—front desk, reservations, and finance operations would halt. Even the 15-day notice period may be insufficient to remediate a payment processing error. The risk is low if Steiton's AP process is robust, but the consequence is extreme.

**Recommendation.** Ensure the AP team has a dedicated process for Kaidurt invoices with a reminder at day 20 (10 days before the payment due date). Confirm that the "disputed amounts" procedure (§ 6.3) is understood: Steiton may withhold only amounts disputed in good faith, and must notify Kaidurt in writing before the due date. Any payment dispute should be escalated to legal immediately to avoid the suspension trigger.

---

## 9. DPA – Subprocessor Remote Access from Canada

**Where:** DPA Annex 3 (Kaidurt Systems Canada ULC); DPA § 7.1

**Issue.** Kaidurt Systems Canada ULC is listed as an approved subprocessor for "Engineering support and incident resolution (remote access only)" located in British Columbia, Canada. DPA § 7.1 permits Processor's support personnel to "access Personal Data remotely from the locations identified in Annex 3." This means Canadian-based Kaidurt engineers can remotely view and process US guest Personal Data (names, contact information, stay history, government ID numbers, tokenized payment data) during incident resolution.

**Why it matters.** While this is contractually permitted and the data remains in US data centers (not transferred to Canada), remote access from Canada could raise concerns under certain state privacy laws or in the context of a data breach investigation. It also means that in a security incident, Kaidurt personnel in Canada could be accessing Steiton's guest data in real time.

**Recommendation.** Low risk given the "remote access only" limitation and the fact that the data is not stored in Canada. However, Steiton should be aware of this arrangement for its own data protection impact assessments. If Steiton ever processes data of EU/UK/Swiss individuals (e.g., international guests), the GDPR implications of Canadian remote access should be assessed (though the DPA § 7.2 SCC mechanism would apply to restricted transfers).

---

## 10. Service Credits – Capped and Not a Meaningful Remedy for Extended Outages

**Where:** Quality Agreement §§ 6.1–6.3, 6.6

**Issue.** Service credits for availability failures are capped at 30% of the Monthly Subscription Fee per month (Quality Agreement § 6.3). The Monthly Subscription Fee is $40,500 ($486,000 ÷ 12). Maximum monthly credits: $12,150. Even for a complete 30-day outage (0% availability), the credit is $12,150—less than one day's estimated room revenue across the portfolio.

The chronic failure termination right (§ 6.6) requires either (a) availability below 99.0% in 3 of any 6 consecutive months, or (b) availability below 98.0% in a single month. A single severe outage (e.g., 4 hours = ~0.55% unavailability in a 30-day month) would not trigger this. Steiton would need multiple significant outages over half a year to build a termination case.

**Why it matters.** Service credits are the primary financial remedy for poor availability. They are intentionally modest (the Agreement calls them "a price adjustment reflecting the reduced value of the service," not a penalty, per § 6.5). For a hotel group whose revenue depends on the PMS being available 24/7, the credits provide minimal compensation.

**Recommendation.** Accept that service credits are a floor, not a ceiling. The more important protections are: (a) the RTO of 4 hours and RPO of 1 hour (Quality Agreement § 7.1); (b) the property-level contingency reports (Quality Agreement § 7.5) that allow manual operations during outages; (c) the escalation procedure for unresolved Priority 1 incidents (Agreement § 7.5); and (d) the chronic failure termination right. Ensure property managers are trained on the contingency reports and know how to access them.

---

## 11. Messaging Module – Pooled Volume Allowance and Overage Risk

**Where:** Amendment No. 1 §§ 5.2–5.3

**Issue.** The Message Volume Allowance is 7,500 outbound Guest Messages per Licensed Property per calendar month, **pooled** across all 12 enabled properties (total: 90,000 per month). Inbound messages and email messages do not count. If the pool is exceeded, overage is billed at $0.012 per SMS segment and $0.025 per MMS message.

Kaidurt will notify Steiton when pooled usage reaches 80% of the allowance (72,000 messages) and will provide monthly volume reports.

**Why it matters.** If one property (e.g., a 126-room hotel in peak season) consumes a disproportionate share of the pool, other properties could hit overage. At 90,000 messages per month across 12 properties, that's 7,500 per property. A busy property sending pre-arrival, check-in, in-stay, and post-departure messages to every guest could exceed its share. Overage at $0.012/SMS is not expensive in absolute terms, but it creates an unbounded (albeit small) cost exposure that is not in the base fee.

**Recommendation.** Monitor the monthly volume reports (which the Notice Letter § 5.3 requests be sent to both Lindqvist and AP). If a particular property consistently exceeds its proportional share, consider whether the pooling structure is working or whether a per-property cap would be more appropriate in a future amendment. The 80% threshold alert should be configured in the administrator console and routed to the right person.

---

## 12. Notice Letter – Blackout Period Designation Timing

**Where:** Notice Letter § 8; Quality Agreement § 5.1

**Issue.** Steiton intends to designate a 5-day blackout period in January 2027 covering the Aldermoor closing date. The Quality Agreement requires at least 30 days' prior written notice. The Notice Letter (sent October 14, 2026) says the formal designation will be sent "once the expected closing date is known with reasonable certainty." The letter also asks Kaidurt to "avoid scheduling any major version release in January 2027 where it reasonably can do so"—but this is a request, not a contractual obligation.

**Why it matters.** If the closing date is, say, January 15, 2027, the blackout designation must be sent by approximately December 16, 2026. If Steiton delays sending the formal notice (because the closing date keeps shifting), it loses the contractual protection. The interim "request" to avoid major releases has no contractual force.

**Recommendation.** Set an internal deadline to send the formal blackout designation no later than **December 1, 2026**, covering January 11–15, 2027 (or adjust if the closing date shifts). If the closing date is not confirmed by that point, designate the full week of January 11–15 as the blackout (5 Business Days) to provide maximum coverage. The holiday restriction (December 20 – January 2) already provides some protection for early January.

---

## 13. Go-Live Acceptance – Four Open Priority 3 Defects at Acceptance

**Where:** Go-Live Acceptance Certificate, Schedule 2; SOW § 7.1(h)

**Issue.** The Go-Live Acceptance Certificate records four open Priority 3 defects at the time of acceptance (June 16, 2025): a room-move note issue at Steiton Wynwood, a split-folio print issue at Hotel Ardency, a tax report labeling issue at The Corliss, and a door lock encode timeout at The Velloran. Each had an agreed remediation date between June 27 and July 9, 2025. The Certificate provides that each defect "shall be tracked as an Incident under the Quality Agreement at its stated Priority Level" (Certificate § 8.5).

**Why it matters.** These defects are now over a year old (as of the Notice Letter date of October 14, 2026). If any were not remediated by their agreed dates, they would have become overdue Priority 3 Incidents, potentially affecting service level reporting. More importantly, the acceptance certificate means Steiton waived the right to reject the software on the basis of these defects. If any of the underlying issues persist (e.g., the door lock timeout at The Velloran), Steiton is operating with a known defect and its remedy is limited to service credits and the permanent correction obligation (Quality Agreement § 4.5: Priority 3 resolved by workaround must be permanently corrected "no later than the second scheduled maintenance release after Resolution").

**Recommendation.** Confirm with the project team whether all four defects were remediated by their agreed dates. If any remain open, raise them at the Q4 2026 service review meeting (which the Notice Letter proposes for the week of November 16, 2026). The door lock issue at The Velloran (SHG-D-0425) is the most operationally significant—if it still causes 5% of key encodes to time out, front desk efficiency is affected.

---

## 14. Agreement – Termination for Data Security Failure Is Narrow

**Where:** Agreement § 15.4

**Issue.** Steiton may terminate for a data security failure only if: (a) Kaidurt suffers a Security Incident; (b) the incident "results from Licensor's material breach of Section 8.2" (the information security program); and (c) the incident "affects Personal Data relating to guests at the Licensed Properties."

This is a narrow right. It does not apply if: the breach affects employee data but not guest data; the incident results from a breach of the DPA but not § 8.2 specifically; or the incident is caused by a subprocessor's failure (though § 8.2 obligations extend to subprocessors via the DPA). It also requires the breach to be "material"—a single misconfigured access control might not meet that threshold.

**Why it matters.** If Kaidurt suffers a serious security incident that is not clearly traceable to a material breach of § 8.2, Steiton's termination right under § 15.4 is unavailable. Steiton would need to rely on the general material breach termination (§ 15.1), which requires a 30-day cure period—potentially leaving Steiton exposed to an ongoing security risk.

**Recommendation.** In the event of a Security Incident, document carefully whether it resulted from a breach of § 8.2 (e.g., failure to encrypt, failure to implement MFA, failure to perform penetration testing). If the incident is severe but the § 15.4 test is not clearly met, consider whether it constitutes a material breach under § 15.1 (which does not require the 30-day cure period if the breach is incurable). Also note that § 12.4(c) excludes Data Protection Losses from the liability cap, so financial recovery for regulatory fines is available regardless of termination.

---

## 15. SOW – Professional Services Rate Escalation

**Where:** SOW § 5.7

**Issue.** The professional services rates (used for transition assistance under Agreement § 16.2 and any out-of-scope work) are fixed for 18 months from the SOW Effective Date (i.e., through September 2, 2026). After that, Kaidurt may revise rates on 60 days' notice, by no more than 5% in any 12-month period.

**Why it matters.** As of the Notice Letter date (October 14, 2026), the 18-month rate-lock has expired. If Steiton ever needs transition assistance (e.g., if it decides to leave Kaidurt at the end of a term), the rates could be up to 5% higher than the original schedule. The rates are already significant: Solution Architect at $245/hour, Senior Implementation Consultant at $210/hour. A 12-property transition could involve thousands of hours.

**Recommendation.** Low urgency unless Steiton is planning to exit. If a transition scenario becomes likely, request the current rate card from Kaidurt and budget accordingly. The 5% annual cap provides some predictability.

---

## Summary of Recommended Actions (Priority Order)

| # | Action | Deadline |
|---|--------|----------|
| 1 | Send supplemental letter to Kaidurt formally requesting § 17.2 consent for the Aldermoor transaction | Before January 2027 closing |
| 2 | Calendar non-renewal notice deadline (90 days before end of each term) | March 18, 2028 (first deadline) |
| 3 | Send formal blackout period designation for January 2027 | By December 1, 2026 |
| 4 | Confirm remediation status of 4 open Priority 3 defects from Go-Live | Q4 2026 service review (week of Nov 16, 2026) |
| 5 | Review and document consent for any future Kaidurt marketing use of Steiton's name | Ongoing |
| 6 | Monitor monthly message volume reports; configure 80% alert routing | Ongoing |
| 7 | Ensure AP process has Kaidurt invoice reminders at day 20 | Ongoing |
| 8 | In any future negotiation, seek to expand "Data Protection Losses" definition and/or raise cap for data security claims | Next renewal or amendment |