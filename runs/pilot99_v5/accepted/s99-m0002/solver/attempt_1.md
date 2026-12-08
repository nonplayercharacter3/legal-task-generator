# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Gleikas Event Rentals, LLC – Brureil Software Corp. License: Issue Identification

---

## Priority 1 – Material Deviations from Agreed Commercial Terms

### 1. Exclusivity Clause Is Dramatically Broader Than the Term Sheet

**Where:** Software License Agreement §4.4; compare Term Sheet §§5.1–5.3.

**Issue.** The Term Sheet limited exclusivity to software "whose primary function is rental inventory management or rental reservations," during the Initial Term only, and expressly carved out accounting, CRM, email marketing, payroll, and office productivity tools (Term Sheet §5.3). The final Agreement §4.4 prohibits use of any software that "provides or is capable of providing inventory, reservation, scheduling, dispatch, customer relationship management, invoicing or accounting functions, whether as a standalone product or as part of a broader suite." The restriction runs for the full Term (3 years + renewals) **plus 12 months**, applies "anywhere in the world," and covers not only licensing but also "develop[ing]" and "hav[ing] developed" competing tools.

**Why it matters.** Gleikas cannot use, or even build internally, a scheduling tool, a lightweight CRM, or an invoicing add-on without breaching the Agreement. The "capable of providing" standard is extremely broad—virtually any business software with even a minor scheduling or contact-management feature could be captured. The 12-month tail means Gleikas remains locked in even after the relationship ends.

**Recommended fix.** Negotiate a restatement of §4.4 to track the Term Sheet: limit the prohibition to software whose *primary function* is rental inventory management or rental reservations; delete "scheduling, dispatch, customer relationship management, invoicing or accounting" from the definition; delete "develop, have developed"; and reduce the post-term tail to zero (or at most 6 months for a transition period). Add back the express carve-out from Term Sheet §5.3.

---

### 2. Licensee Indemnity Sweeps in Bodily Injury and Property Damage from Rental Operations

**Where:** Software License Agreement §9.2; compare Prior Draft §9.2.

**Issue.** The Prior Draft limited Licensee's indemnity to (a) Customer Data that infringes third-party rights or was collected unlawfully, and (b) use of the Software in breach of the use restrictions. The final §9.2 requires Gleikas to indemnify Brureil against "any and all Losses arising out of any Third-Party Claim arising out of or relating to Licensee's rental operations, events or use of the Software, including any Third-Party Claim for bodily injury, death, or damage to real or tangible personal property."

**Why it matters.** This effectively makes Gleikas the insurer of Brureil for any injury or property damage claim connected to Gleikas's events. If a guest is injured at a wedding and the plaintiff names Brureil (e.g., alleging the dispatch software sent a crew late, or a checklist failure led to an unsafe set-up), Gleikas must defend and indemnify Brureil. The Term Sheet §10.2 left this "to be negotiated," but the final language is far broader than a software licensee should accept.

**Recommended fix.** Restore the Prior Draft's narrower scope: limit Licensee's indemnity to (a) Customer Data supplied by Gleikas that infringes third-party IP or violates law, and (b) Gleikas's use of the Software in breach of §4.1. Delete the bodily injury / property damage language. If Brureil insists on some operational coverage, cap it and require that the claim arise from Brureil's *negligence* in providing the Software, not from Gleikas's own rental operations.

---

### 3. Change of Control – Ostrander Peak Transaction Will Trigger Brureil's Termination Right

**Where:** Software License Agreement §14.2; Parent Guaranty Recital C; §1.1 (definition of "Change of Control" in Agreement §1.2).

**Issue.** The Agreement defines "Change of Control" to include acquisition of >50% of "any entity that directly or indirectly controls Licensee" (Agreement §1.2). Gleikas Holdings, Inc. is the sole member of Gleikas Event Rentals (Parent Guaranty Recital B). The Parent Guaranty Recital C discloses that Ostrander Peak Partners, L.P. will acquire all equity of Gleikas Holdings, with closing expected on or about January 29, 2027. That closing is a Change of Control under §1.2.

Section 14.2 provides that if a Change of Control occurs without Brureil's prior written consent, Brureil may terminate the Agreement at any time within 180 days after it first becomes aware. Brureil already knows of the transaction (it is in the Guaranty it accepted on November 2, 2026).

**Why it matters.** If Gleikas does not obtain Brureil's consent before the Ostrander Peak closing, Brureil holds a termination right exercisable for 180 days post-closing. Given that Milestone 3 is still in correction and Go-Live has not occurred, a termination at that point would leave Gleikas without the system it needs for the 2027 wedding season, while still owing the Parent Guaranty for accrued fees.

**Recommended fix.** Before the Ostrander Peak closing, deliver a written request to Brureil for consent to the Change of Control under §14.2. Leverage the fact that Brureil already knows of the transaction and has accepted a guaranty from the entity being sold. If Brureil withholds consent unreasonably, consider whether the 180-day window gives Gleikas practical protection (it does not, because Brureil could terminate the day after closing). Ideally, obtain consent as a condition to closing in the Equity Purchase Agreement.

---

## Priority 2 – Operational and Financial Risks

### 4. Severity 1 Restoration Deadline Excludes Weekends Due to "Business Day" Redefinition

**Where:** Side Letter §2 (redefining "Business Day" in Agreement §1.3); Service Level Schedule §3.2 (Severity 1 Restoration Time = "Within one (1) Business Day"); SLS §1.3 (definition of "Business Day" inherited from Agreement).

**Issue.** The Side Letter redefined "Business Day" to exclude Saturdays, Sundays, and New York bank holidays. The SLS sets the Severity 1 Restoration Time at "one (1) Business Day." If a Severity 1 incident (e.g., total platform outage) occurs on Saturday at 6 a.m.—the start of a peak wedding day—the contractual restoration deadline is not Monday morning. Brureil must work 24/7 (SLS §3.2, second paragraph), but the *deadline* for restoration slips to the next Business Day.

**Why it matters.** Gleikas's revenue is concentrated on weekends. A Saturday-morning outage with no contractual restoration deadline until Monday means Gleikas could lose an entire weekend of events with no service credit trigger until the following week.

**Recommended fix.** Add a carve-out in the SLS: for Severity 1 Incidents, the Restoration Time shall be measured in calendar hours (e.g., "within 24 hours") rather than Business Days. Alternatively, define a separate "Support Day" for SLS purposes that includes weekends. At minimum, ensure the service credit table in SLS §6.2 applies per calendar day of delay, not per Business Day.

---

### 5. Service Credits Capped at 50% of Monthly Fee

**Where:** Service Level Schedule §6.4.

**Issue.** Total Service Credits for any month cannot exceed 50% of the Monthly Fee ($26,000 × 50% = $13,000). Even a total platform failure for an entire month (0% availability) yields only $13,000 in credits against a $26,000 monthly charge.

**Why it matters.** The cap significantly under-compensates Gleikas for severe or prolonged outages. The 99.9% availability commitment allows up to ~43 minutes of downtime per month before credits trigger; the credit structure then tapers to a maximum of 30% of the Monthly Fee for availability below 98% (SLS §6.1), and the aggregate cap is 50%.

**Recommended fix.** Raise the aggregate cap to 100% of the Monthly Fee, or add a provision that if availability falls below 95% in any Measurement Period, the cap does not apply and Gleikas may terminate under §12.4(a) of the Agreement without further penalty.

---

### 6. Production Use Triggers Deemed Acceptance of Milestones

**Where:** Statement of Work §5.5.

**Issue.** "Licensee's use of any Deliverable in production to process live customer reservations or dispatch live deliveries, other than during a pilot agreed by the Project Managers in writing, constitutes acceptance of the Milestone to which that Deliverable relates."

**Why it matters.** If any dispatcher or driver begins using the mobile app or dispatch module in live operations before formal acceptance, Gleikas loses its right to reject the milestone and owes the Milestone Fee. Given that Milestone 3 has been rejected and is in correction, Gleikas must ensure no one touches the dispatch or mobile deliverables in production until re-acceptance.

**Recommended fix.** No contractual fix needed (the provision is standard), but implement an internal control: confirm in writing with all dispatchers, drivers, and crew leads that the Milestone 3 deliverables remain in the Test Environment only until a formal Acceptance Notice is issued. Document this in the project log.

---

### 7. Milestone 3 Delay and Risk to 2027 Wedding Season Go-Live

**Where:** SOW §4.1 (Milestone 3 Target: August 28, 2026; Milestone 4 Target: November 13, 2026); Gleikas Letter §§6.1–6.2, 7.

**Issue.** Brureil delivered Milestone 3 on September 8, 2026—11 days after the Target Completion Date—without invoking the Licensee Delay provision (Agreement §5.7). Gleikas rejected it on September 29, 2026, identifying 14 distinct nonconformities across dispatch order generation, load planning, route optimization, mobile app functions, and status update latency. Brureil has 20 days from receipt to re-deliver (SOW §5.3). Milestone 4 (cutover and Go-Live) is targeted for November 13, 2026, and depends on a working Milestone 3.

**Why it matters.** If the re-delivery and re-test cycle consumes the remaining time before November 13, Go-Live slips. The SOW requires cutover to avoid peak event weekends (SOW §3.4(c)). A slip into January or February 2027 would compress the window before the 2027 wedding season. Gleikas's letter (§8.3) states its objective is a working system "during the 2027 wedding season."

**Recommended fix.** At the steering committee meeting Gleikas has requested (Letter §8.2), require Brureil to present a revised schedule with a firm Go-Live date. If Brureil cannot meet November 13, negotiate a phased go-live (e.g., Reservations and Inventory first, Dispatch and Mobile second) so that at least the core booking functions are live before peak season. Reserve the right under SOW §5.4 to treat a third rejection of the same nonconformity as a material breach.

---

### 8. SOW Assumptions on Data Volume and Driver Count May Be Exceeded

**Where:** SOW §8(b) (≤25,000 customer records; ≤180,000 reservation records; ≤12,000 inventory records); SOW §8(d) (≤40 vehicles; ≤60 drivers/crew leads).

**Issue.** If Gleikas's actual legacy data or fleet exceeds these thresholds, Brureil may request a change order under SOW §9, potentially increasing fees or extending timelines. The data inventory was due within 10 days of the SOW Effective Date (SOW §7.1(b)), so this should have been identified early.

**Why it matters.** A change order at this stage (with Milestone 3 already in correction) could further delay Go-Live or increase the fixed fee of $310,000.

**Recommended fix.** Confirm with Gleikas's operations team whether the actual data volumes and driver/vehicle counts are within the stated assumptions. If they exceed, raise the issue proactively at the steering committee and negotiate any adjustment as part of the Milestone 3 correction plan rather than as a separate change order.

---

## Priority 3 – Secondary Issues

### 9. Parent Guaranty Creates Ongoing Exposure for the Buyer

**Where:** Parent Guaranty §§2.1, 3.4, 10.1.

**Issue.** The Guaranty is continuing (§3.4) and remains in effect until the later of Agreement expiration/termination and full payment of all accrued obligations (§10.1). It covers the Annual License Fee, all Professional Services Fees, expenses, taxes, interest, and "any amount payable by Licensee as damages or otherwise for breach of its payment obligations" (§2.1(f)). The Ostrander Peak buyer will inherit this obligation through Gleikas Holdings.

**Why it matters.** In the context of the sale, the buyer's due diligence will identify this uncapped, continuing payment guarantee. It could affect purchase price or require a specific indemnity in the Equity Purchase Agreement. Gleikas (as seller) should be aware that the Guaranty runs until the Agreement ends (potentially 2029 or later with renewals).

**Recommended fix.** No fix to the Guaranty itself (it is already signed), but ensure the Equity Purchase Agreement addresses the Guaranty: either (a) require Brureil to release or amend the Guaranty as a condition to closing, or (b) allocate the risk in the purchase agreement so Gleikas (or its members) is not exposed post-closing.

---

### 10. Payment Terms Tightened Slightly vs. Prior Draft

**Where:** Final Agreement §3.4 (20 Business Days); Prior Draft §3.4 (30 calendar days); Side Letter §2 (Business Day redefinition).

**Issue.** Under the Side Letter's redefinition, 20 Business Days ≈ 28 calendar days (excluding weekends and three NY bank holidays). The Prior Draft allowed 30 calendar days. The net effect is roughly 2 days less time to pay.

**Why it matters.** Minor, but relevant if Gleikas's AP cycle is calibrated to net-30. The Side Letter §3.3 (time of receipt) and §4.2 (non-conforming invoice return within 5 Business Days) add procedural steps that consume part of the payment window.

**Recommended fix.** Low priority. If Gleikas's AP process cannot reliably pay within 20 Business Days, request an extension to 25 Business Days in a future amendment. Otherwise, ensure the AP team is aware of the invoice receipt rules in Side Letter §3.3.

---

### 11. SLS Performance Targets Are "Commercially Reasonable Efforts" Only

**Where:** Service Level Schedule §2.5.

**Issue.** The 95%-of-transactions-in-3-seconds and 60-second status update targets are stated as "commercially reasonable efforts," not hard commitments. Only the 99.9% availability figure is a binding commitment with service credits.

**Why it matters.** If the software is slow but technically "available," Gleikas has no contractual remedy unless the slowness rises to the level of an "Incident" (defined in SLS §1.3 as a failure to operate "in accordance with the Documentation" or a degradation that "materially affects" use). The status update latency issue identified in the Milestone 3 rejection (38% of updates late or lost) would be an Incident, but in ongoing operations, chronic slowness short of an Incident is unremediable.

**Recommended fix.** Seek to convert the §2.5 targets into binding commitments with a defined remedy (e.g., if 95% of transactions do not complete within 3 seconds for more than 2 consecutive hours, it constitutes a Severity 2 Incident). Alternatively, add a "performance degradation" service credit tier.

---

### 12. SLS Severity 2 Response Clock Pauses Outside Standard Support Hours

**Where:** SLS §3.2 (Severity 2 Response: "Within two (2) hours during Standard Support Hours"); SLS §1.3 (Standard Support Hours: 7 a.m.–9 p.m. ET, every day except Jan 1, Thanksgiving, Dec 25).

**Issue.** If a Severity 2 incident occurs at 10 p.m. on a Saturday (e.g., a module degrades during a late-night event), the response clock does not start until 7 a.m. Sunday. That is an 11-hour gap with no contractual response obligation.

**Why it matters.** Less critical than the Severity 1 weekend issue (Item 4), but still relevant for an event company that operates evenings and weekends.

**Recommended fix.** Extend Standard Support Hours to 24/7 for Severity 2, or at minimum to 5 a.m.–11 p.m. Given that Severity 1 is already 24/7, the gap is only for Severity 2 (partial degradation). If Brureil resists, accept the current terms but ensure the escalation matrix (SLS §4.3) is tested so that a Severity 2 that worsens can be reclassified to Severity 1 (which Gleikas may do under SLS §3.3).

---

## Summary Table

| # | Issue | Document / Section | Priority |
|---|---|---|---|
| 1 | Exclusivity far broader than Term Sheet | Agreement §4.4 vs. Term Sheet §§5.1–5.3 | High |
| 2 | Licensee indemnity covers bodily injury / property damage | Agreement §9.2 | High |
| 3 | Change of Control consent needed before Ostrander Peak closing | Agreement §14.2; Guaranty Recital C | High |
| 4 | Severity 1 restoration deadline excludes weekends | Side Letter §2; SLS §3.2 | High |
| 5 | Service credits capped at 50% of Monthly Fee | SLS §6.4 | Medium |
| 6 | Production use = deemed acceptance | SOW §5.5 | Medium |
| 7 | Milestone 3 delay threatens 2027 go-live | SOW §4.1; Gleikas Letter §§6–7 | Medium |
| 8 | SOW data/fleet assumptions may be exceeded | SOW §8(b), (d) | Medium |
| 9 | Parent Guaranty exposure for buyer | Guaranty §§2.1, 3.4, 10.1 | Medium |
| 10 | Payment terms tightened (20 BD vs. 30 CD) | Agreement §3.4; Side Letter §2 | Low |
| 11 | Performance targets not binding | SLS §2.5 | Low |
| 12 | Severity 2 response gap overnight/weekend | SLS §3.2, §1.3 | Low |

---

*Prepared for internal discussion. All references are to the executed documents in the matter folder unless otherwise noted.*