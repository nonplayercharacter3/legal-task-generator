# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Leikoth Trailworks, Inc. / Baivin Systems, LLC — Review of Transaction Documents: Identified Issues

---

## Summary

Review of the nine documents in the matter folder reveals several significant issues, the most critical of which are (1) the Side Letter's exclusivity provision, which is dramatically broader than what the Term Sheet contemplated; (2) Amendment No. 1's narrowing of the defined term "Data Protection Obligations," which removes security and breach-notification obligations from the uncapped-liability carve-out; and (3) a conflict between the Agreement and the Quality Agreement on the definition of "Severity 1 Defect" that materially weakens Leikoth's termination rights. Additional issues include the renewal term length and non-renewal window, both of which deviate from the Term Sheet to Leikoth's detriment, and the apparent lapse of Side Letter roadmap deadlines without a specified remedy.

Issues are organized below by priority.

---

## PRIORITY 1 — Critical

### Issue 1: Side Letter Exclusivity Is Far Broader Than the Term Sheet

**Where:**
- Side Letter, Sections 2.1–2.5 (Exclusivity)
- Term Sheet, Section 7 (Exclusivity)

**The problem:**

The Term Sheet contemplated a narrow, time-limited exclusivity: PLM software only, limited to Leikoth's North American design operations, for 24 months, with four express carve-outs (Section 7.3) and automatic release on termination for cause (Section 7.4).

The Side Letter replaces all of that with a far more restrictive regime:

| Dimension | Term Sheet (§7) | Side Letter (§2) |
|---|---|---|
| Software covered | PLM software only | PLM + merchandise planning + supply-chain + retail analytics (§2.1) |
| Geographic scope | North American design operations | "Anywhere in the world" (§2.1) |
| Business functions covered | Design (implied) | "Any business function… including design, product development, line planning, assortment planning, sourcing, production, logistics, inventory, wholesale, retail and e-commerce operations" (§2.2) |
| Duration | 24 months from Effective Date | Term (3 years) + 2 years post-termination = minimum 5 years (§2.1, §9.2) |
| Internal development | Carve-out for evaluation of replacements (§7.3(d)) | Expressly covered: "develop" includes building software by Leikoth's own personnel or contractors (§2.3) |
| Affiliates | Not expressly addressed | Expressly bound, including future Affiliates (§2.2) |
| Termination for cause | Exclusivity ends automatically (§7.4) | Exclusivity continues "for any reason" the Agreement terminates (§2.1) |
| Carve-outs | Four specific carve-outs (§7.3) | None |

**Why it matters for Leikoth:**

This is the single most consequential issue in the file. As drafted, the Side Letter would prohibit Leikoth from:
- Using any merchandise planning tool other than Baivin's (e.g., a dedicated demand-planning or open-to-buy system), worldwide;
- Using any supply-chain or retail analytics software from another vendor;
- Developing in-house any software that performs a covered function; and
- Even evaluating or piloting a replacement PLM system after the Agreement ends (the 2-year tail runs from termination "for any reason").

For an outdoor apparel company with global operations, this is an extraordinary restriction. The Term Sheet's carve-outs for non-North-American operations, non-PLM systems, legacy systems, and replacement evaluations have all been eliminated.

The annual officer certification requirement (Side Letter §2.4) compounds the risk: a Leikoth officer must certify worldwide compliance across all Affiliates and all covered software categories, creating personal and corporate exposure if any subsidiary is using a non-Baivin tool in a covered category.

**Recommended fix:**

Before Leikoth takes any further action (including acknowledging the indexation notice or proceeding with the Sustainability Module configuration), we should raise this with Baivin and seek to conform the Side Letter to the Term Sheet. Specifically:
- Limit the exclusivity to PLM software for North American design operations;
- Restore the four carve-outs from Term Sheet §7.3;
- Limit the duration to 24 months from the Effective Date (or at most the Initial Term);
- Provide that the exclusivity ends on termination by Leikoth for cause;
- Delete or narrow §2.3 (internal development) and §2.2 (Affiliate coverage);
- If Baivin resists, consider whether the exclusivity is a material term that Leikoth's COO and technology governance committee actually approved (the Term Sheet §15.3(b) made execution conditional on that approval).

---

### Issue 2: Amendment No. 1 Narrows "Data Protection Obligations," Reducing Uncapped Liability for Data Breaches

**Where:**
- Amendment No. 1, Section 2.1 (replacing the definition in Agreement §1.1)
- Agreement, Section 11.3(c) (exclusion from liability cap)
- DPA, Sections 4, 5, 6, 7, 8 (various Licensor obligations)

**The problem:**

The original Agreement defined "Data Protection Obligations" as "all of Licensor's obligations under the DPA, including the security and breach-notification obligations set out in Section 6 of the DPA."

Amendment No. 1 §2.1 replaces this with: "Licensor's obligations under Section 4 (Processing on Instructions) of the DPA."

Section 11.3(c) of the Agreement provides that the liability cap (12 months' fees, ~$702,000) and the consequential damages waiver do **not** apply to "Licensor's breach of its Data Protection Obligations."

By narrowing the definition to DPA Section 4 only, the following DPA obligations are no longer carved out from the cap:
- **Section 5** (Licensor personnel confidentiality, access controls, training, screening)
- **Section 6** (Security Measures, Security Incident notification within 48 hours, containment, post-incident reporting)
- **Section 7** (Subprocessor approval, flow-down obligations)
- **Section 8** (Data location, international transfer safeguards, government access requests)
- **Section 9** (Assistance with data subject requests, impact assessments)
- **Section 10** (Audit rights, records of processing)
- **Section 11** (Return and deletion)

**Why it matters for Leikoth:**

If Baivin suffers a major data breach caused by, for example, a failure to implement the Security Measures in DPA Annex 2, a failure to notify within 48 hours, or an unauthorized subprocessor transfer, Leikoth's recovery for resulting damages (regulatory fines, notification costs, customer claims, lost business) would be capped at approximately $702,000 (12 months of fees) rather than being uncapped. Given that the DPA contemplates personal data of employees, suppliers, fit models, and retail customers (DPA Annex 1, §A1.5–A1.6), a breach could generate liabilities far exceeding the cap.

The Term Sheet §10.3(c) expressly contemplated that "Baivin's breach of its obligations under the DPA, including its security and breach-notification obligations" would be uncapped. The Amendment is inconsistent with that deal.

**Recommended fix:**

We should seek to revert the definition to its original form, or at minimum expand it to include DPA Section 6 (Security and Security Incidents). If Baivin resists a full revert, a compromise would be: "Data Protection Obligations" means Licensor's obligations under Sections 4, 5, 6 and 7 of the DPA. Leikoth should not agree to any further amendments or course of dealing that might be construed as ratifying the narrowed definition until this is resolved.

---

### Issue 3: Conflicting Definitions of "Severity 1 Defect" Between the Agreement and the Quality Agreement

**Where:**
- Agreement, Section 1.1: "Severity 1 Defect" means "any Defect that renders any Core Module inoperable."
- Quality Agreement, Section 1.1: "Severity 1 Defect" means "a Defect where the entire Platform is unavailable to all Authorized Users."
- Agreement, Section 1.4 (Order of Precedence): "Quality Agreement prevails on defect classification and service levels."

**The problem:**

These definitions are materially different. Under the Agreement, if the Product Lifecycle Management module goes down (but the rest of the Platform works), that is a Severity 1. Under the Quality Agreement (which prevails per §1.4), the same event is only a Severity 2, because the entire Platform is still available.

**Why it matters for Leikoth:**

The Severity 1 classification drives:
- **Response time:** 30 minutes (Severity 1) vs. 2 hours (Severity 2) — Quality Agreement §4.1;
- **Resolution time (workaround):** 4 hours (Severity 1) vs. 1 Business Day (Severity 2) — Quality Agreement §4.1;
- **Resolution time (permanent fix):** 3 days (Severity 1) vs. 10 Business Days (Severity 2) — Quality Agreement §4.1;
- **Service credits:** 5% of Monthly Fee per missed workaround (Severity 1) vs. 3% (Severity 2) — Quality Agreement Schedule 1, Part B;
- **Termination right:** Agreement §13.3 allows Leikoth to terminate immediately (no cure period) if three or more Severity 1 Defects occur in any rolling 90-day period. Under the Quality Agreement's narrower definition, a single Core Module outage counts as Severity 2, making it much harder to accumulate three Severity 1 events. Leikoth would need the *entire Platform* to be down to all users three times in 90 days to trigger this right.

For a company whose operations depend on individual modules (e.g., the Costing module during a critical supplier negotiation, or the Merchandise Planning module during line-build), a module-level outage is operationally severe even if the rest of the Platform is up. The prevailing definition understates that severity.

**Recommended fix:**

We should seek to amend either the Agreement's definition or the Quality Agreement's definition to align them. The commercially appropriate definition for Leikoth is the Agreement's: a Severity 1 should be any Defect that renders any Core Module inoperable. Alternatively, if Baivin insists on the "entire Platform" definition for Severity 1, we should ensure that a Core Module outage is classified as Severity 2 with enhanced response and resolution times (e.g., 1 hour response, 4-hour workaround) and that the §13.3 termination right is triggered by three or more Severity 2 Defects affecting the same Core Module in a rolling 90-day period.

---

## PRIORITY 2 — High

### Issue 4: Renewal Term Is 36 Months (Agreement) vs. 12 Months (Term Sheet)

**Where:**
- Agreement, Section 1.1: "Renewal Term" means thirty-six (36) months.
- Term Sheet, Section 5.3: "the license will renew automatically for successive renewal terms of 12 months each."
- Term Sheet, Annex A: "Automatic 12-month renewal terms."

**Why it matters for Leikoth:**

If Leikoth misses the Non-Renewal Window (see Issue 5), it is locked in for three years rather than one. Combined with the indexation mechanism (up to 5% per year), this could mean paying significantly increased fees for a product that may no longer meet Leikoth's needs, with no exit point for up to 36 months.

**Recommended fix:**

Amend the definition of "Renewal Term" to 12 months, consistent with the Term Sheet. If Baivin resists, negotiate a shorter renewal term (e.g., 18 months) or a right to convert to month-to-month after the Initial Term.

---

### Issue 5: Non-Renewal Window Is 15 Days (Agreement) vs. 90 Days (Term Sheet)

**Where:**
- Agreement, Section 1.1: "Non-Renewal Window" means "the fifteen (15) day period ending ninety (90) days before the end of the then-current Term."
- Term Sheet, Section 5.4: "Either party may prevent renewal by written notice to the other given at any time up to 90 days before the end of the Initial Term or the then-current renewal term."

**Why it matters for Leikoth:**

The Term Sheet gave Leikoth a 90-day window to decide whether to renew. The Agreement compresses this to 15 days. If Leikoth misses that 15-day window, it is automatically locked into another Renewal Term (36 months under the Agreement, per Issue 4). The practical effect is that Leikoth must make a multi-million-dollar commitment decision in a two-week period, with no flexibility.

This is particularly acute given the 36-month renewal term: missing a 15-day window results in a 3-year lock-in.

**Recommended fix:**

Amend the Non-Renewal Window to the 90-day period contemplated by the Term Sheet (i.e., notice may be given at any time up to 90 days before the end of the then-current Term). At minimum, extend the window to 30 days.

---

### Issue 6: Side Letter Roadmap Item Deadlines Have Passed Without Apparent Delivery or Remedy

**Where:**
- Side Letter, Section 3.1:
  - (a) Footwear Last and Size-Run Management — due December 31, 2025
  - (b) Seasonal Carry-Over Workflow — due March 31, 2026
  - (c) Supplier Portal Localization — due September 30, 2025
- Side Letter, Section 3.3 (Delay notice procedure)
- No document in the file evidences delivery, delay notice, or acceptance of any Roadmap Item.

**Why it matters for Leikoth:**

As of the Amendment date (March 15, 2026), items (a) and (c) are overdue by 3+ months and 6+ months respectively, and item (b) is due within two weeks. The Side Letter provides a delay-notice mechanism (§3.3) but no specific remedy for missed deadlines — no service credits, no fee reduction, no termination right, and no liquidated damages. The only potential recourse is:
- A claim that the Platform fails to perform in accordance with the Documentation (Agreement §10.2(a)), but the Roadmap Items are not in the Documentation or Exhibit A until delivered (Side Letter §3.2); or
- A general material breach claim (Agreement §13.1), but it is arguable that a delayed feature enhancement is not a "material breach" of the Agreement as a whole.

Side Letter §3.5 states that the Roadmap Items are "commitments additional to Licensor's obligations under the Agreement," which could be read to confirm that missing them is not a breach of the Agreement itself.

**Recommended fix:**

- Immediately confirm with the Leikoth relationship manager (Senior Director, Product Systems) whether each Roadmap Item has been delivered, is in the test environment, or is overdue.
- If overdue, send a formal notice under Side Letter §3.3 requesting the delay explanation and revised date.
- Seek to amend the Side Letter to add a specific remedy for missed Roadmap Item deadlines (e.g., a service credit of X% of Monthly Fee per month of delay, or a right to terminate the affected module license with a pro-rata refund if the delay exceeds 90 days).
- Note that the footwear last and size-run functionality is particularly important for Leikoth as a footwear company; its absence may affect the Fall/Winter 2026 line development timeline referenced in Term Sheet §11.4.

---

## PRIORITY 3 — Moderate

### Issue 7: Side Letter Exclusivity Survives Termination "For Any Reason" — Conflicts with Term Sheet

**Where:**
- Side Letter, Section 2.1: exclusivity applies "during the Term and for a period of two (2) years after the expiration or termination of the Agreement **for any reason**."
- Term Sheet, Section 7.4: "The exclusivity commitment will end automatically on any termination of the license by Licensee for cause."

**Why it matters for Leikoth:**

If Baivin materially breaches the Agreement and Leikoth terminates for cause under §13.1, the Term Sheet would have released Leikoth from the exclusivity immediately. The Side Letter instead binds Leikoth for two additional years — during which it cannot use or develop any competing PLM, merchandise planning, supply-chain, or retail analytics software worldwide. This effectively penalizes Leikoth for Baivin's breach by preventing it from migrating to an alternative solution for two years.

**Recommended fix:**

Amend Side Letter §2.1 to provide that the post-termination exclusivity period does not apply (or is reduced to 6 months) where the Agreement is terminated by Leikoth for cause under §§10.3, 13.1, 13.3 or 13.6.

---

### Issue 8: License Grant in Agreement §2.6 Does Not Extend Through the Transition Period

**Where:**
- Agreement, Section 2.6: "Licensee grants Licensor a non-exclusive, royalty-free license **during the Term** to host, copy, process and display Licensee Data…"
- Agreement, Section 14.2: Transition Period of up to 6 months post-termination.
- DPA, Section 2.1: DPA applies "including during any Transition Period."

**Why it matters for Leikoth:**

During the Transition Period, Baivin must continue to host and provide access to Licensee Data so Leikoth can migrate. The DPA contemplates this, but the underlying license in §2.6 expires with the Term. While this is unlikely to be litigated (Baivin would be estopped from refusing access it is contractually obligated to provide under §14.2), the drafting gap could create ambiguity in a disputed scenario.

**Recommended fix:**

Amend §2.6 to read "during the Term and any Transition Period under Section 14.2."

---

### Issue 9: No Additional Insured Status Under the Technology E&O / Cyber Policy

**Where:**
- Certificate of Insurance, Section 6.4: "The Technology Errors and Omissions policy… does not extend additional insured status. The Contract does not require it to do so."
- Agreement, Section 15.2: Additional insured required under §§15.1(a) [CGL], 15.1(c) [Umbrella], and 15.1(e) [Auto] only.

**Why it matters for Leikoth:**

The $10 million Technology E&O / cyber policy is the most relevant coverage for a software provider. If Baivin's data breach or service failure causes Leikoth to suffer a third-party claim (e.g., from Leikoth's customers or regulators), Leikoth cannot look directly to Baivin's cyber insurer as an additional insured. Leikoth must first recover from Baivin, and Baivin's insurer then indemnifies Baivin. This adds a layer of collection risk, particularly if Baivin becomes insolvent.

That said, this is consistent with the Agreement as drafted and with market practice for technology E&O policies. The Agreement's uncapped liability for Data Protection Obligations breaches (which, per Issue 2, is now narrower than it should be) is Leikoth's primary protection.

**Recommended fix:**

No immediate action required, but this reinforces the urgency of fixing Issue 2. If the "Data Protection Obligations" definition is restored to cover all DPA obligations, Leikoth's uncapped contractual claim against Baivin becomes the primary recovery mechanism for a cyber event, and the absence of additional insured status under the E&O policy is less concerning.

---

### Issue 10: Side Letter Training Credits Apply Only to the Initial Term

**Where:**
- Side Letter, Section 5.1: "eighty (80) hours of instructor-led training in each contract year of the **Initial Term**."
- Agreement, Section 12.1: Initial Term is three years.

**Why it matters for Leikoth:**

If the Agreement renews (for 36 months under the current Agreement, per Issue 4), Leikoth loses its 80 hours per year of free training. For a platform with 525+ users (after Amendment No. 1) and a new Sustainability Module, ongoing training needs are likely to continue. This is a modest economic issue but worth flagging in any renewal negotiation.

**Recommended fix:**

If the renewal term is being negotiated (see Issue 4), seek to extend the Training Credits through any Renewal Term, or at minimum through the first Renewal Term.

---

## PRIORITY 4 — Observations and Lower-Risk Items

### Observation 11: "Monthly Fee" Definition May Understate Service Credit Value

**Where:**
- Quality Agreement, Section 1.1: "Monthly Fee" means one-twelfth (1/12) of the "License Fees in effect for the contract year."
- Agreement, Section 1.1: "License Fees" means "the annual license fees for the Platform set out in Section 4.1 and Exhibit B, as adjusted in accordance with Section 4.3."

**The question:**

Whether "License Fees" for purposes of the Monthly Fee (and thus service credits) includes only the base annual fee ($702,262.80 for CY2) or also the additional per-user charges ($128,593 under Amendment No. 1) and the Sustainability Module Fee ($46,500). If the broader reading applies, the Monthly Fee is ~$71,448 rather than ~$58,522, increasing the value of service credits by roughly 22%.

**Recommendation:**

Clarify in the next amendment or at the next quarterly service review that "License Fees" for service credit purposes includes all recurring annual charges (base fee + additional users + Sustainability Module Fee). This is a modest dollar amount but worth pinning down.

---

### Observation 12: Module Configuration Services Are Time-and-Materials, Not Fixed Fee

**Where:**
- Amendment No. 1, Section 4.4: "charged on a time-and-materials basis at the rates in Exhibit B, Section B.5… subject to an estimate of three hundred twenty (320) hours. Licensor shall not exceed the estimate without Licensee's prior written approval."

**Why it matters:**

Unlike the original Implementation Services (fixed fee of $215,000), the Sustainability Module configuration is open-ended. At the blended rates, 320 hours could cost between ~$62,400 (all consultant) and ~$91,200 (all solution architect). The "shall not exceed without approval" language is protective, but Leikoth should ensure its project manager tracks hours against the estimate and that any request to exceed is made in writing with a clear justification.

**Recommendation:**

No contractual change needed, but flag to the Leikoth project team (Manager, PLM Program Office) to monitor hours closely and require written approval before any overrun.

---

### Observation 13: Insurance Certificate Confirms Coverage Is Compliant

**Where:**
- Certificate of Insurance, Section 8.3 (compliance table)

The certificate evidences all required coverages at or above the minimums in Agreement §15.1, all insurers are rated A- VII or better (actually A VIII or better), additional insured status is in place for CGL, Auto, and Umbrella, and waiver of subrogation is endorsed. The Technology E&O policy has a full prior-acts retroactive date and a 36-month extended reporting period. No action required.

---

### Observation 14: Indexation Notice Appears Compliant

**Where:**
- Baivin Fee Indexation Notice Letter (January 22, 2026)

The notice was delivered 9 days before the 60-day deadline (January 31, 2026). The CPI-U figures are from the correct series (CUUR0000SA0, not seasonally adjusted, U.S. City Average, All Items). The calculation (2.67%) is below the 5% cap. Per-unit rates are rounded down. The notice correctly identifies items not affected (storage, implementation fee, professional services rates). No apparent error.

Leikoth should verify the CPI-U figures against the BLS database (the notice offers to provide supporting material under §9.1) and confirm that the additional user counts carried forward in the invoice match actual usage.

---

## Recommended Next Steps (in order)

1. **Immediately** confirm with the Leikoth business team the status of the three Side Letter Roadmap Items (Issue 6). If any are undelivered, send a formal delay inquiry under Side Letter §3.3.

2. **Before the Second Contract Year invoice is paid** (due ~May 16, 2026, being 45 days after an April 1 invoice), raise Issues 1, 2, 3, 4, and 5 with Baivin in a single letter. Frame as: "These terms deviate from the commercial agreement reflected in the Term Sheet and require correction before Leikoth can confirm the Second Contract Year fees." Leikoth has the right to dispute the invoice in good faith under Agreement §4.5, and Baivin cannot suspend service for a good-faith dispute.

3. **Do not sign the Annex E acknowledgement** of the indexation notice until the above issues are at least raised. The acknowledgement states it "does not affect Leikoth's rights," but signing it could be used as evidence of acceptance of the fee structure.

4. **Prepare a proposed Amendment No. 2** addressing Issues 1–5 and 7–8. Use the Term Sheet as the benchmark for what was commercially agreed.

5. **Brief Leikoth's COO and technology governance committee** on the exclusivity issue (Issue 1) specifically, as Term Sheet §15.3(b) made the deal conditional on their approval. If they approved the narrower Term Sheet exclusivity, the Side Letter's expansion may not have been properly authorized.

---

*This memorandum is based solely on the nine documents in the matter folder. It does not address issues that may arise from facts outside those documents (e.g., whether Roadmap Items were actually delivered, whether service credits have accrued, or whether Baivin has given any oral assurances).*