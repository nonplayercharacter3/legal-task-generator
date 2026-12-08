# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Gleikas Event Rentals, LLC – Brureil Software Corp. License: Issue Identification

---

## CRITICAL / TIME-SENSITIVE

### 1. Milestone 3 Rejection Notice Appears Untimely – Deemed Acceptance Risk

**Where:** SOW §5.2 (15-day rejection window); Gleikas rejection letter dated September 29, 2026 (Delivery Notice received September 8, 2026).

**Issue:** SOW §5.2 provides that if Licensee does not deliver a written rejection notice within fifteen (15) days after receipt of the Delivery Notice, the Milestone is "deemed accepted" and the fee "becomes due and is non-refundable." Under Agreement §1.4(f), unqualified "days" means calendar days. Fifteen calendar days from September 8 expires September 23. The rejection letter is dated September 29 – six days late.

**Why it matters:** Brureil has a strong argument that Milestone 3 was deemed accepted on September 23, making the $84,000 Milestone Fee due and non-refundable (SOW §4.3, §5.2). This would eliminate Gleikas's primary leverage over the documented Nonconformities (dispatch order generation failures, load-planning errors, mobile app defects, status-update latency) and could trigger late-payment interest under Agreement §3.6 if the invoice is not paid.

**Recommended fix:** Immediately raise the issue with Brureil's counsel. Argue that (a) Gleikas's Project Manager raised the principal findings at the September 15 and 22 weekly status meetings, and Brureil's own status reports reference them (rejection letter §4.3), constituting at least partial written rejection within the window; and (b) equitable estoppel or waiver may apply given Brureil's actual knowledge. If the argument fails, negotiate a commercial resolution (e.g., agree the fee is held in escrow pending re-delivery, or treat the late notice as a technicality given Brureil's knowledge). In any event, do not pay the $84,000 invoice without a written agreement preserving the rejection.

---

### 2. Change of Control – "Not Unreasonably Withheld" Standard Dropped; Ostrander Peak Closing Imminent

**Where:** Agreement §14.2 (final); compare Prior Draft §14.2 and Term Sheet §11.2. Parent Guaranty Recital C (Equity Purchase Agreement with Ostrander Peak Partners, closing expected ~January 29, 2027).

**Issue:** The Prior Draft provided that Licensee could not assign "without Licensor's prior written consent, **which may not be unreasonably withheld**." The final Agreement §14.2 omits this qualifier. Brureil may therefore refuse consent to a Change of Control for any reason or no reason. Under §14.2, if a Change of Control occurs without consent, Brureil may terminate at any time within 180 days after it first becomes aware.

The Ostrander Peak acquisition of all equity in Gleikas Holdings, Inc. (the sole member of Licensee) is squarely a "Change of Control" under Agreement §1.2 (acquisition of >50% of "any entity that directly or indirectly controls Licensee").

**Why it matters:** If Brureil withholds consent, it can terminate the entire agreement – including the Software license, support, and data hosting – up to six months after the Ostrander Peak closing. This would strand Gleikas without its operational system during a ownership transition, and the Parent Guaranty (Gleikas Holdings) would remain liable for all accrued fees. Brureil also has significant negotiating leverage to extract concessions (fee increases, shortened term, etc.) as the price of consent.

**Recommended fix:** Before the Ostrander Peak closing, request Brureil's written consent to the Change of Control under §14.2, or negotiate a side letter providing that the Ostrander Peak transaction will not constitute a breach and that Brureil waives its termination right. If Brureil resists, consider whether the Equity Purchase Agreement contains a condition or covenant requiring Gleikas to obtain vendor consents, and whether the 180-day termination window can be shortened or the consent standard restored by amendment.

---

### 3. Liability Cap No Longer Covers Data Security Breaches – Renumbering Error in Amendment No. 1

**Where:** Agreement §10.3(b) ("shall not apply to any Losses arising from Licensor's breach of Section 7.3"); Amendment No. 1 §2.1 (inserts new §7.3 "Data Backup and Restoration" and renumbers old §7.3 "Data Security" to §7.4). Compare Prior Draft §10.3(b) (covered "Section 7.3 (Data Security) or Section 7.4 (Security Incident Notification)") and Term Sheet §10.6(a) ("losses arising from Licensor's breach of its data-security obligations").

**Issue:** At the time the Agreement was signed (March 2, 2026), §7.3 was the Data Security provision (encryption, PCI DSS, MFA, vulnerability scanning, etc.). Amendment No. 1 (May 14, 2026) inserted a new §7.3 (Data Backup and Restoration) and renumbered the Data Security provision to §7.4. Under Agreement §1.4(e), references to sections are read "as amended." Therefore, §10.3(b)'s carve-out from the liability cap now points to the Backup and Restoration section, not the Data Security section.

Breaches of the Data Security obligations (e.g., failure to encrypt, loss of PCI DSS compliance, failure to maintain MFA) and the Security Incident Notification obligation (now §7.5) are no longer excluded from the cap. Gleikas's recovery for a data security breach is limited to fees paid in the preceding 12 months ($312,000).

**Why it matters:** Customer Data includes names, contact details, event addresses, and payment/billing information for Gleikas's end customers. A data breach exposing that information could generate regulatory fines, customer notification costs, credit monitoring, and third-party claims far exceeding $312,000. The Term Sheet and Prior Draft both contemplated uncapped liability for data security breaches; the renumbering silently removed that protection.

**Recommended fix:** Execute Amendment No. 2 correcting §10.3(b) to read "Section 7.4" (Data Security) and "Section 7.5" (Security Incident Notification), or to use descriptive language ("Licensor's breach of its data security or security incident notification obligations under Section 7") that is immune to future renumbering. Raise this as a condition of granting Change of Control consent (Issue 2 above) – it gives Gleikas a concrete ask.

---

## HIGH PRIORITY

### 4. Exclusivity Clause – Dramatically Expanded Scope and Duration

**Where:** Agreement §4.4; compare Term Sheet §5.1–5.3 and Prior Draft §4.4.

**Issue:** Three material expansions from the Term Sheet:

| Element | Term Sheet | Final Agreement |
|---|---|---|
| Duration | Initial Term only (3 years) | Term + 12 months (3 years + all renewals + 12-month tail) |
| Functional scope | "rental inventory management or rental reservations" | "inventory, reservation, scheduling, dispatch, customer relationship management, invoicing or accounting functions" |
| Capturing language | "whose primary function is" | "that provides **or is capable of providing**" |
| Explicit carve-outs | Accounting, payroll, HR, email marketing, CRM, office productivity | None |

The "capable of providing" standard is extremely broad. QuickBooks is "capable of providing" invoicing and accounting functions. Salesforce is "capable of providing" CRM and scheduling. A GPS navigation app is arguably "capable of providing" dispatch functions. The 12-month post-Term tail means Gleikas remains locked in even after it has paid to migrate to a new system.

**Why it matters:** Gleikas cannot upgrade or replace its accounting, CRM, or scheduling tools without risking a breach that gives Brureil termination rights under §12.3 and damages claims. In the context of the Ostrander Peak acquisition, a new owner may wish to rationalize the software stack and would be constrained.

**Recommended fix:** Negotiate a restatement of §4.4 to conform to the Term Sheet: limit to "rental inventory management or rental reservations" as the primary function, delete "scheduling, dispatch, customer relationship management, invoicing or accounting," replace "capable of providing" with "primary function is," add back the Term Sheet's express carve-outs, and reduce the tail to zero (or 3 months for transition). If Brureil resists, at minimum add a carve-out for software used for general business administration (accounting, payroll, HR) and for CRM tools not used for rental reservations.

---

### 5. Licensee Indemnity – Massively Expanded Beyond Term Sheet and Prior Draft

**Where:** Agreement §9.2; compare Term Sheet §10.2 ("scope...will be negotiated") and Prior Draft §9.2.

**Issue:** The Prior Draft limited Licensee's indemnity to two narrow triggers: (a) Customer Data that infringes third-party IP or was collected in violation of law, and (b) use of the Software in breach of §4.1 (use restrictions).

The final Agreement §9.2 expands this to: "any and all Losses arising out of any Third-Party Claim **arising out of or relating to Licensee's rental operations, events or use of the Software**, including any Third-Party Claim for **bodily injury, death, or damage to real or tangible personal property**."

**Why it matters:** Gleikas rents equipment for weddings and corporate events with hundreds of guests. If a guest is injured at an event and the plaintiff alleges (however tenuously) that the injury relates to "use of the Software" – e.g., the dispatch system assigned the wrong crew, the inventory system recorded an incorrect quantity, or a reservation was double-booked due to a software error – Brureil can demand that Gleikas indemnify it for the full bodily injury judgment. The "arising out of or relating to" standard is the broadest possible causal connection. This effectively makes Gleikas Brureil's insurer for its event operations.

**Recommended fix:** Restate §9.2 to track the Prior Draft: limit to (a) Third-Party Claims that Customer Data supplied by Licensee infringes IP or violates law, and (b) Third-Party Claims arising from Licensee's breach of §4.1 use restrictions. Delete "arising out of or relating to Licensee's rental operations, events" and the express inclusion of bodily injury, death, and property damage. If Brureil insists on some operational indemnity, limit it to claims "directly caused by Licensee's gross negligence or willful misconduct" and cap it at the insurance limits Gleikas carries.

---

### 6. SOW §5.5 – Production Use Constitutes Acceptance (Operational Trap)

**Where:** SOW §5.5.

**Issue:** "Licensee's use of any Deliverable in production to process live customer reservations or dispatch live deliveries, other than during a pilot agreed by the Project Managers in writing, constitutes acceptance of the Milestone to which that Deliverable relates."

**Why it matters:** If any single deliverable from a Milestone is used in production – even partially, even for a single event – the entire Milestone is deemed accepted and the full Milestone Fee becomes due. For Milestone 4 (Go-Live), this is the intended mechanism. But for earlier milestones, it creates a risk that a dispatcher who uses a newly configured route in the production environment to handle one delivery could trigger acceptance of the entire Milestone 3, waiving all rejection rights.

**Recommended fix:** Ensure Gleikas's operations team is briefed that no Milestone 3 (or any unaccepted Milestone) deliverable may be used in production until formal acceptance is given. If business needs require limited production use, obtain a written "pilot" agreement from Brureil's Project Manager under §5.5's exception. Consider amending §5.5 to require that production use must be "sustained and for the primary purpose of operating Licensee's business" to constitute acceptance, rather than any incidental use.

---

## MODERATE PRIORITY

### 7. Payment Terms – Shortened from Agreed 30 Days

**Where:** Agreement §3.4 (20 Business Days); Side Letter §2 (redefines Business Day); compare Term Sheet §4.4 and Prior Draft §3.4 (30 calendar days).

**Issue:** The Term Sheet contemplated payment terms reflecting "Licensee's monthly payables cycle" (~30 days). The Prior Draft specified 30 calendar days. The final Agreement specifies 20 Business Days. With the Side Letter's redefinition of Business Day (excluding weekends and NY bank holidays), 20 Business Days ≈ 28 calendar days. This is 2 days shorter than the Prior Draft and the Term Sheet's intent.

**Why it matters:** Minor in isolation, but combined with the quarterly-in-advance invoicing of the $312,000 Annual License Fee (Agreement §3.2), it accelerates cash outflow. More importantly, the shorter window reduces Gleikas's time to detect and dispute billing errors before the payment deadline.

**Recommended fix:** Low priority. If raising other amendment points (Issues 2, 3, 4, 5), include a conforming edit to restore 30 calendar days or 22 Business Days.

---

### 8. Service Level Schedule – Severity 1 Restoration Measured in Business Days

**Where:** SLS §3.2 (Severity 1 Restoration Time: "Within one (1) Business Day"); Side Letter §2 (Business Day excludes weekends).

**Issue:** A Severity 1 incident (complete system outage, data corruption, Security Incident) that occurs on a Saturday – Gleikas's peak operating day – need not be contractually restored until the following Monday (or later if a bank holiday intervenes). While SLS §3.2 requires Brureil to "work on each Severity 1 Incident continuously, on a twenty-four (24) hours a day, seven (7) days a week basis," the contractual deadline for Restoration is one Business Day, not one calendar day.

**Why it matters:** If a Saturday wedding-day outage is not resolved until Monday, Gleikas cannot serve its customers for the entire weekend. The service credit for a missed Severity 1 Restoration is only 5% of the Monthly Fee ($1,300) per Business Day of delay (SLS §6.2) – negligible compared to the revenue and reputational harm of a weekend outage.

**Recommended fix:** Amend SLS §3.2 to specify that Severity 1 Restoration Time is "within one (1) calendar day" or "within twelve (12) hours," regardless of the day of the week. Alternatively, define a separate "Peak Day" concept (Fridays, Saturdays, Sundays, and the day before major holidays) on which all Restoration Times are measured in hours rather than Business Days.

---

### 9. Parent Guaranty – Continues Through Change of Control; No Release Mechanism for Acquirer

**Where:** Parent Guaranty §§2.1, 3.2(a), 10.1; Agreement §14.2.

**Issue:** The Guaranty is a continuing guaranty covering all payment obligations under the Agreement and all SOWs, including future ones (§3.2(a)). It is not released by amendments, renewals, or change orders (§3.2(a)). It continues until the later of agreement termination or full payment of accrued obligations (§10.1). If Brureil terminates after the Ostrander Peak Change of Control, Gleikas Holdings remains liable for all fees accrued through termination, plus any transition assistance fees under Agreement §12.7.

The Guaranty does not address what happens if Guarantor undergoes a Change of Control (i.e., Ostrander Peak acquires Gleikas Holdings). Section 7.3 (Maintenance of Existence) only covers mergers and consolidations, not equity acquisitions. Ostrander Peak's acquisition of all shares of Gleikas Holdings is not a merger, so §7.3 is not triggered, and the Guaranty continues with Ostrander Peak-owned Gleikas Holdings as Guarantor.

**Why it matters:** Ostrander Peak, as the new parent, inherits exposure under the Guaranty for up to $312,000/year in license fees plus $310,000 in implementation fees (to the extent unaccepted milestones are deemed accepted per Issue 1), plus any future SOW fees. This should be disclosed in the Ostrander Peak deal documents and factored into the purchase price or escrow.

**Recommended fix:** In connection with the Change of Control consent request (Issue 2), negotiate that upon closing, the Guaranty will be released or replaced by a guaranty from Ostrander Peak (or the post-closing parent) with a cap. At minimum, ensure the Equity Purchase Agreement allocates this contingent liability.

---

### 10. Service Level Schedule – Support Hours Gap (9 p.m. to 7 a.m.)

**Where:** SLS §1.3 ("Standard Support Hours" = 7:00 a.m. to 9:00 p.m. ET, every day except 3 holidays); SLS §3.2 (Severity 2 response "Within two (2) hours during Standard Support Hours").

**Issue:** A Severity 2 incident reported at 10:00 p.m. (e.g., a dispatch system degradation affecting next-morning deliveries) will not have its response clock start until 7:00 a.m. – a 9-hour gap. Only Severity 1 incidents receive 24/7 response.

**Why it matters:** Gleikas's operations include evening event tear-downs and early-morning set-ups. A "materially degraded" dispatch or reservation function (Severity 2) discovered in the evening could go unaddressed for 9+ hours.

**Recommended fix:** Expand Standard Support Hours to 6:00 a.m. to midnight, or add a provision that Severity 2 incidents affecting Core Functions used for next-day operations receive response within 4 hours regardless of time of day.

---

## LOWER PRIORITY / NOTES

### 11. Agreement Terms Designated as Mutual Confidential Information

**Where:** Agreement §11.1 (last sentence).

**Issue:** Not present in the Prior Draft. The terms of the Agreement (including fee amounts, service levels, and liability caps) are Confidential Information of both parties.

**Why it matters:** Gleikas will need to disclose the Agreement to Ostrander Peak during due diligence and potentially to its lenders. Section 11.3(b) permits disclosure to "prospective acquirers or investors" bound by equivalent confidentiality, so this is manageable, but Gleikas should ensure Ostrander Peak signs a confidentiality undertaking before the Agreement is shared.

**Recommended fix:** No amendment needed. Operational: include the Agreement in the data room under a NDA.

---

### 12. SOW Data Volume Assumptions

**Where:** SOW §8(b) (25,000 customer records; 180,000 historical reservation records; 12,000 inventory/kit records).

**Issue:** If Gleikas's legacy data exceeds these volumes, either Party may request a change order under SOW §9, which could increase fees or extend timelines.

**Why it matters:** Milestone 2 (data migration) has already been accepted, so this is likely moot for the current SOW. But if a future SOW or re-migration is needed, the assumptions could be used to justify additional charges.

**Recommended fix:** Confirm with Gleikas's IT team that actual data volumes were within the assumed ranges. If not, document the discrepancy now to prevent a future change-order dispute.

---

### 13. Service Credit Cap – Inadequate Remedy for Sustained Poor Performance

**Where:** SLS §6.4 (aggregate credits capped at 50% of Monthly Fee per Measurement Period); SLS §6.1 (maximum availability credit = 30% of Monthly Fee).

**Issue:** Maximum monthly service credit = 50% × $26,000 = $13,000. Even a month of complete unavailability yields only $13,000 in credits against a $312,000 annual fee. The meaningful remedy is the termination right in Agreement §12.4(a) (failure to meet availability in 3 of any rolling 6 months), but that is a nuclear option.

**Why it matters:** If the Software performs poorly but not catastrophically (e.g., 98.5% availability monthly), Gleikas receives only 10% of Monthly Fee ($2,600/month) in credits – $31,200/year – while continuing to pay $312,000/year for a degraded service.

**Recommended fix:** Consider negotiating an increased service credit schedule (e.g., 50% of Monthly Fee for availability below 99.0%, 100% for below 97.0%) or a right to a partial fee refund (not just a credit) if availability falls below 98.0% for two consecutive months.

---

## SUMMARY TABLE

| # | Issue | Document / Section | Severity |
|---|---|---|---|
| 1 | Milestone 3 rejection 6 days late – deemed acceptance | SOW §5.2; Rejection Letter | **Critical** |
| 2 | CoC consent standard dropped; Ostrander Peak closing Jan 2027 | Agreement §14.2; Guaranty Recital C | **Critical** |
| 3 | Liability cap no longer covers data security breaches | Agreement §10.3(b); Amendment §2.1 | **Critical** |
| 4 | Exclusivity scope and duration expanded | Agreement §4.4; Term Sheet §5 | High |
| 5 | Licensee indemnity covers all operational TPCs | Agreement §9.2; Prior Draft §9.2 | High |
| 6 | Production use = acceptance trap | SOW §5.5 | High |
| 7 | Payment terms shortened (30 → ~28 days) | Agreement §3.4; Side Letter §2 | Moderate |
| 8 | Sev 1 restoration in Business Days (weekend gap) | SLS §3.2; Side Letter §2 | Moderate |
| 9 | Guaranty survives CoC; no release for acquirer | Guaranty §§3.2, 7.3, 10.1 | Moderate |
| 10 | Support hours gap 9 p.m.–7 a.m. | SLS §1.3, §3.2 | Moderate |
| 11 | Agreement terms = Confidential Information | Agreement §11.1 | Low |
| 12 | SOW data volume assumptions | SOW §8(b) | Low |
| 13 | Service credit cap inadequate | SLS §6.4 | Low |

---

*All references are to the executed documents in the matter folder. The Prior Draft (February 16, 2026) and Term Sheet (January 23, 2026) are used for comparison only and are not binding.*