# MEMORANDUM

**TO:** Partner
**FROM:** Associate
**DATE:** [Current]
**RE:** Soureth Live Entertainment, LLC – KogoulGate Platform: Contract Review and Issue Identification

---

## Overview

I have reviewed all seven documents in the matter folder. Below are the issues I identified, organized by topic. For each, I cite the document and section, explain why it matters for Soureth, and recommend a fix.

---

## 1. Conflicting "Show Period" Definitions Undermine Service Credit Recovery

**Where:** Service Level Schedule §1.2 vs. Agreement §1.1; Schedule §4.2.

The Agreement defines "Show Period" as "the period beginning four (4) hours before doors open for any Event and ending two (2) hours after its scheduled end" (Agreement §1.1). The Schedule redefines it as "the hours of 6:00 p.m. to 11:59 p.m. Eastern Time on each Friday and Saturday on which an Event is scheduled at a Licensed Venue" and states that this definition "applies wherever the term is used in the Agreement and this Schedule" (Schedule §1.2). Under the order of precedence in Agreement §2.3, the Schedule controls for "support, service availability or Service Credits."

**Why it matters:** The Show Period definition triggers the 2× Service Credit multiplier in Schedule §4.2. For the July 11, 2026 Festival outage (2:47 p.m.–7:58 p.m., doors at 1:00 p.m., curfew 11:00 p.m.), the Agreement definition would capture all 311 minutes of Downtime as occurring within the Show Period. The Schedule definition captures only 118 minutes (6:00–7:58 p.m.). Although the multiplier is a binary trigger (any Downtime during a Show Period doubles the credit), the narrower definition creates problems in other scenarios:

- Events on **Sundays, Mondays, or midweek days** have **no Show Period at all** under the Schedule definition. The Festival ran Friday through Sunday; the Sunday portion receives no multiplier protection.
- **Daytime events** (e.g., matinee shows, community events ending before 6:00 p.m.) fall entirely outside the Schedule's Show Period.
- The fixed 6:00 p.m. start ignores venues with earlier doors (the Festival opened at 1:00 p.m.).

**Recommended fix:** Amend Schedule §1.2 to adopt the Agreement's event-based definition (4 hours before doors to 2 hours after scheduled end) rather than the fixed Friday/Saturday 6:00 p.m.–11:59 p.m. window. If Kogoul resists, at minimum extend the Schedule definition to include all days on which an Event is scheduled and tie the start time to the doors-open time entered in the Platform's event management module (which Soureth already populates under Agreement §5.5).

---

## 2. Service Credits Are the Exclusive Remedy for SLA Failures

**Where:** Schedule §4.5.

"Service Credits are Licensee's sole and exclusive remedy for any Service Level Failure."

**Why it matters:** For the July 11 outage, Soureth's documented impacts include a 40-minute main-stage delay, adjusted artist set times, 1,100+ ticket-holder complaints, goodwill credits and refunds, additional staffing costs, and materially below-projection F&B and merchandise revenue (Service Credit Notice Letter ¶10.1). None of these are recoverable. Soureth's total recovery is $7,000 (20% of the $35,000 Monthly Fee). Even in a worst-case month (platform down >2% of the time), the maximum credit is 50% of the Monthly Fee = $17,500 (Schedule §4.6). For a platform supporting four amphitheaters with combined capacity exceeding 62,000, this is de minimis relative to the business risk.

**Recommended fix:** Negotiate to remove or narrow the exclusive remedy clause. At minimum, carve out from the exclusive remedy any Service Level Failure that (a) causes Downtime exceeding a threshold (e.g., 4 hours in a single incident or 99.0% monthly Availability), (b) occurs during a designated major event, or (c) results from Kogoul's gross negligence or willful misconduct. Alternatively, add a termination right for repeated SLA failures (e.g., three or more Service Level Failures in any 12-month period) without penalty.

---

## 3. Consequential Damages Exclusion Bars Recovery for Real Business Impact

**Where:** Agreement §12.2, read with §12.3.

Neither party is liable for "indirect, incidental, special, consequential, exemplary or punitive damages, or for any loss of profits, revenue, business, goodwill or anticipated savings." The exceptions in §12.3 are: (a) Licensee's payment obligations; (b) indemnification; (c) "any liability of Licensor arising from a Security Incident"; and (d) fraud, gross negligence, or willful misconduct.

**Why it matters:** A platform outage during a live event is the paradigmatic consequential-damages scenario for a venue operator. Lost ticket revenue, lost F&B and merchandise sales, artist penalty or rescheduling costs, sponsor goodwill, and brand damage are all consequential. The only carve-out that might apply is §12.3(c) for "Security Incident," but as discussed in Issue 4 below, that term is defined so narrowly that a database failover failure is not a Security Incident. A failed failover is unlikely to constitute gross negligence or willful misconduct.

**Recommended fix:** Add a carve-out from the consequential damages exclusion for Downtime occurring during a Show Period (as defined in the amended Schedule) at a Licensed Venue. Alternatively, negotiate a super-cap (e.g., 3× the 12-month fee cap) that applies to claims arising from Downtime during Events, with the consequential damages exclusion applying only above that super-cap.

---

## 4. "Security Incident" Is Defined Too Narrowly to Trigger the Liability Carve-Out

**Where:** Quality Agreement §4.1; Agreement §12.3(c).

"Security Incident" means "any unauthorized acquisition of Cardholder Data from the production environment of the Platform" (Quality Agreement §4.1). The Agreement carves out "any liability of Licensor arising from a Security Incident" from both the liability cap (§12.1) and the consequential damages exclusion (§12.2) via §12.3(c).

**Why it matters:** This definition excludes:
- Breaches involving Licensee Data that is not Cardholder Data (fan contact details, purchase histories, gate scan records) — all of which are defined as Licensee Data in Agreement §1.1.
- Denial-of-service attacks.
- Ransomware that encrypts (rather than exfiltrates) data.
- Any availability failure, including the July 11 database failover.

The practical effect is that the unlimited-liability carve-out in §12.3(c) is available only for the narrowest category of data breach. For all other security or availability events, Soureth is subject to the $420,000 cap and the consequential damages exclusion.

**Recommended fix:** Broaden the definition in Quality Agreement §4.1 to include (a) any unauthorized access to, acquisition of, or disclosure of Licensee Data (not just Cardholder Data); (b) any ransomware or destructive attack on the Platform; and (c) any failure of the Platform's security controls that results in a material degradation of availability. Alternatively, add a separate carve-out in Agreement §12.3 for "any liability of Licensor arising from a material breach of the Quality Agreement."

---

## 5. Worldwide Exclusivity Clause Locks Soureth In

**Where:** Agreement §3.4.

"During the Term Licensee shall not, and shall cause its Affiliates not to, use, license or procure any Competing Service anywhere in the world."

"Competing Service" is defined broadly to include "any software or service providing ticketing, access control, fan relationship management or marketing automation functionality" (Agreement §1.1).

**Why it matters:** The Term runs for so long as any SOW remains in effect (Agreement §14.1). The initial SOW term is 36 months from the Go-Live Date (April 6, 2026 to April 5, 2029) (SOW §5.1) and auto-renews for successive 36-month terms (SOW §5.2). If the July 11 outage is indicative of Kogoul's reliability, Soureth is contractually barred from using any alternative ticketing or access-control system — even for a single event at a single venue — for at least three years, and potentially much longer if it misses the non-renewal window. The "anywhere in the world" scope also prevents Soureth's Affiliates from using a different platform at venues outside the Licensed Venues.

**Recommended fix:** Negotiate a material-breach or repeated-SLA-failure exception to the exclusivity clause. For example: if Kogoul fails to meet the Monthly Availability commitment in three or more months in any 12-month period, or if a single Downtime event exceeds 4 hours during a Show Period, the exclusivity obligation is suspended for 90 days to permit Soureth to evaluate alternatives. At minimum, narrow "Competing Service" to exclude platforms used at venues that are not Licensed Venues.

---

## 6. Automatic Renewal for 36-Month Terms with No Price Protection

**Where:** SOW §5.2; SOW §1.2 (definition of "Non-Renewal Window").

The Subscription Term renews automatically for successive 36-month Renewal Terms unless Soureth gives written notice of non-renewal during the Non-Renewal Window (the 30-day period ending 120 days before expiry). The Annual Subscription Fee "shall apply during each Renewal Term unless the Parties agree otherwise" — no cap on increases.

**Why it matters:** The initial term expires April 5, 2029. The Non-Renewal Window closes January 5, 2029. If Soureth's legal or operations team misses that 30-day window, it is locked in for another 36 months (to April 2032) with no price protection. Combined with the exclusivity clause (Issue 5), a missed renewal notice means Soureth cannot even evaluate competitors for three more years.

**Recommended fix:** (a) Shorten the Renewal Term to 12 months. (b) Add a fee cap on renewal (e.g., no increase greater than the lesser of 3% or CPI). (c) Extend the Non-Renewal Window to 180 days before expiry. (d) Add a provision that a material breach by Kogoul (including repeated SLA failures) resets the renewal and permits non-renewal without penalty at the end of the then-current term.

---

## 7. Asymmetric Assignment Rights

**Where:** Agreement §16.1 (Licensee) vs. §16.2 (Licensor).

Soureth may not assign without Kogoul's prior written consent (§16.1). Kogoul may assign "without Licensee's consent to any person" (§16.2).

**Why it matters:** If Kogoul is acquired by a competitor of Soureth, a financially distressed entity, or a company with a poor security track record, Soureth has no right to object or terminate. The assignment could also interfere with the exclusivity clause (Soureth's new counterparty might have different commercial priorities). Conversely, if Soureth undergoes a merger, reorganization, or sale of its amphitheater assets, it cannot assign the agreement without Kogoul's consent — giving Kogoul leverage to extract concessions.

**Recommended fix:** (a) Require Kogoul to obtain Soureth's consent (not to be unreasonably withheld) for any assignment, or at minimum provide Soureth a termination right (with pro-rata refund) if Kogoul assigns to a direct competitor of Soureth or to an entity that does not assume all of Kogoul's obligations. (b) Permit Soureth to assign to an Affiliate or in connection with a sale of substantially all of its assets without consent.

---

## 8. Liability Cap Is Inadequate for the Risk Profile

**Where:** Agreement §12.1.

Each party's aggregate liability is capped at "the total fees paid or payable in the 12 months preceding the event giving rise to the claim" — currently $420,000.

**Why it matters:** A single major festival at Calderwood Ridge (20,000 capacity, 3 days) can generate revenue well in excess of $420,000. A platform failure that disrupts a headliner concert could result in artist penalty claims, sponsor termination, regulatory scrutiny, and class-action exposure from ticket holders that far exceeds the cap. The cap also applies to Kogoul's indemnification obligations only as stated in §12.3(b) — but the indemnity in §11.1 is for IP infringement, not for operational failure.

**Recommended fix:** Negotiate a higher cap for claims arising from (a) Downtime during a Show Period, (b) breach of the Quality Agreement's security obligations, or (c) Kogoul's indemnification obligations. A reasonable target is 3× annual fees ($1.26 million) or a fixed amount tied to the gross revenue of the affected Event. At minimum, ensure the cap does not apply to Kogoul's obligations under the Quality Agreement (which currently are not expressly carved out).

---

## 9. Insurance Gaps: No Additional Insured Status on Tech E&O or Cyber Policies; Surplus Lines Placement

**Where:** Certificate of Insurance §4.1 (summary table); §6.2; Attachment C.2.

- Soureth is named as additional insured **only** under the Commercial General Liability policy (Insurer A). The Technology E&O (Insurer C) and Cyber Liability (Insurer D) policies show "N" for additional insured.
- Insurers C (Meridian Specialty) and D (Bastion Cyber) are **surplus lines** (non-admitted) insurers, placed under NY Article 21. They are not protected by the NY Property/Casualty Insurance Security Fund.
- Both the Tech E&O and Cyber policies are **claims-made** with a policy period of January 15, 2026 to January 15, 2027. The extended reporting period (up to 36 months) is available to Kogoul (the Named Insured), not to Soureth.

**Why it matters:** The most likely claims against Kogoul in this relationship — platform failure causing business loss, data breach, security incident — would fall under the Tech E&O or Cyber policies, not the CGL policy. Soureth has no direct right to tender a claim under those policies as an additional insured. If Kogoul becomes insolvent or disputes coverage, Soureth's only recourse is a contract claim against Kogoul (subject to the $420,000 cap). The surplus lines placement means there is no state guarantee fund if the insurer fails. The claims-made structure means that if a latent defect or data breach is discovered after January 15, 2027 (and after any extended reporting period Kogoul elects), coverage may be unavailable.

**Recommended fix:** (a) Require Kogoul to add Soureth as an additional insured (or at minimum a loss payee with direct claim rights) under the Tech E&O and Cyber policies. (b) Require Kogoul to maintain admitted (in-state) insurers for the Tech E&O and Cyber policies, or to provide a guaranty of payment if surplus lines are used. (c) Require Kogoul to purchase a tail/extended reporting period covering at least the Term plus two years, at Kogoul's expense, and to evidence it to Soureth. (d) Require Kogoul to maintain the required coverage continuously and to provide renewal certificates at least 30 days before each policy expiry (Agreement §13.3 already requires this, but Soureth should calendar the January 15, 2027 renewal and follow up).

---

## 10. Offline Validation Mode Failed in Practice; Public Representations Create Additional Exposure

**Where:** Schedule §2.5; Quality Agreement §3.3(c), §5.10; SOW §6.2(e); Joint Press Release §2.4, §9.4.

The contract documents require Kogoul to maintain an offline validation mode that "permits Scanning Equipment to validate tickets against a locally cached manifest during a loss of connectivity" (Schedule §2.5). The Quality Agreement requires Kogoul to verify in testing that this mode "continues to operate in accordance with the Documentation" (Quality Agreement §3.3(c)) and to ensure "locally cached manifests used in offline validation mode are encrypted at rest" (Quality Agreement §5.10). The SOW acceptance criteria required offline validation to work and to reconcile on reconnection (SOW §6.2(e)).

The Joint Press Release publicly states: "If a venue's network connection is interrupted, scanners can keep validating tickets against a list stored on the device. Scan records captured offline are reconciled with the platform once the connection returns" (Press Release §2.4), and in the FAQ: "Venue scanners can validate tickets even when the network connection is interrupted" (Press Release §9.4).

On July 11, 2026, the offline mode failed effectively because cached manifests were stale — valid tickets issued or transferred after the last synchronization were rejected (Service Credit Notice Letter ¶3.4).

**Why it matters:** (a) The stale-manifest issue suggests the synchronization frequency is inadequate for day-of-show activity (transfers, will-call releases, last-minute ticket issuance). (b) The public representations in the joint press release create a marketing claim that the platform delivers reliable offline backup. If ticket holders or the media reference these statements after an incident, Soureth — as co-author of the press release — shares reputational risk. (c) The failure may constitute a breach of the Quality Agreement's testing and configuration obligations, but Soureth's remedy is limited by the exclusive-remedy and consequential-damages provisions discussed above.

**Recommended fix:** (a) Require Kogoul to implement and document a manifest synchronization protocol that refreshes cached data at a minimum frequency (e.g., every 15 minutes during a Show Period, and immediately upon any ticket transfer or will-call release). (b) Require Kogoul to provide a written CAPA (Quality Agreement §9) addressing the root cause of the stale manifests, with a target completion date before Soureth's next major event. (c) If any future public communications describe platform capabilities, include language that makes clear the description is subject to the contractual service levels. (d) Reserve the right to argue that the offline validation failure constitutes a failure of the Platform to perform "materially in accordance with the Documentation" (Agreement §10.5(a)), triggering the warranty remedy in §10.6.

---

## 11. Change Freeze Duration Inadequate for Multi-Day Events

**Where:** Schedule §5.4; Service Credit Notice Letter ¶2.2.

Schedule §5.4 permits a change freeze of "up to seventy-two (72) hours around any Event designated by Licensee as a major event," limited to 12 major events per calendar year. For the 3-day Festival (July 10–12), Soureth requested and Kogoul confirmed a 96-hour freeze (Thursday 12:00 p.m. to Sunday 12:00 p.m.).

**Why it matters:** The contractual maximum is 72 hours. The 96-hour freeze that was actually implemented exceeds the contractual entitlement. If Kogoul later argues that a change deployed in hours 73–96 was outside the freeze (and therefore not a breach), Soureth has no contractual basis to disagree. The 72-hour window also does not align with the actual operational risk period for a multi-day festival, which includes pre-event setup, all event days, and post-event teardown.

**Recommended fix:** (a) Amend Schedule §5.4 to permit change freezes of up to 120 hours (5 days) for multi-day Events, calculated from 24 hours before the first day's doors-open to 24 hours after the last day's scheduled end. (b) Increase the annual allocation from 12 to 20 major events to accommodate the full season across four venues. (c) Document any agreed extension of a change freeze in a written change order or email confirmation to avoid the "was it within 72 hours?" dispute.

---

## 12. Resolution Targets Are "Commercially Reasonable Efforts," Not Absolute Obligations

**Where:** Schedule §3.3.

"Licensor shall use commercially reasonable efforts to meet the following targets" (15-minute response / 4-hour resolution for Severity 1).

**Why it matters:** The July 11 Incident was reported at 2:52 p.m. and resolved at 7:58 p.m. — a 5-hour, 6-minute resolution time, exceeding the 4-hour target. Because the target is subject to a "commercially reasonable efforts" qualifier, Kogoul can argue it met its obligation even though it missed the target, so long as it can show it tried hard enough. This further weakens an already weak remedy structure (exclusive service credits, no consequential damages).

**Recommended fix:** Convert the Severity 1 response and resolution targets from "commercially reasonable efforts" to absolute obligations ("Licensor shall respond within 15 minutes and Resolve within 4 hours"). If Kogoul resists, at minimum make a missed Severity 1 resolution target during a Show Period a trigger for (a) the Show Period multiplier to apply even if monthly Availability is above 99.9%, and (b) a mandatory escalation to Kogoul's CTO with a 2-hour resolution deadline.

---

## 13. Two-Year Limitations Period Is Shorter Than the Subscription Term

**Where:** Agreement §12.5.

"No action arising out of this Agreement may be brought by either Party more than two (2) years after the cause of action has accrued."

**Why it matters:** The initial Subscription Term is 36 months. A breach that occurs in month 30 (e.g., a slow data degradation, a security vulnerability left unremediated, or a pattern of SLA failures) may not be discovered or fully quantified until after month 36, by which time the 2-year clock may be running or nearly expired. For latent defects in data migration or security configuration, the "accrual" date is ambiguous and Kogoul will argue it ran from the Go-Live Date.

**Recommended fix:** Extend the limitations period to 3 years, or provide that the period does not begin to run until Soureth discovers (or reasonably should have discovered) the breach. Add a carve-out for claims arising from Kogoul's confidentiality or data-protection obligations, which should run from the date of discovery.

---

## 14. Transition Assistance Is Limited and Priced at Kogoul's Discretion

**Where:** Agreement §14.6; SOW §5.4.

Upon expiry or termination (other than for Soureth's payment breach), Kogoul shall provide "reasonable transition assistance for up to ninety (90) days" at "Licensor's then-current professional services rates."

**Why it matters:** Ninety days may be insufficient to migrate ticketing for a full outdoor season across four venues, reconfigure scanning hardware, and retrain staff. The "then-current professional services rates" are not capped — SOW §4.5 lists rates up to $275/hour for a Solutions Architect. If Kogoul is uncooperative or has raised its rates, the transition could become prohibitively expensive. Additionally, the clause does not require Kogoul to provide data in a specific format or to cooperate with a successor vendor's technical team.

**Recommended fix:** (a) Extend the transition period to 180 days. (b) Cap transition assistance rates at the rates set out in SOW §4.5 (or a fixed hourly rate agreed now). (c) Add an obligation for Kogoul to provide reasonable technical cooperation to a successor vendor, including API documentation and data mapping support. (d) Clarify that the 90-day (or extended) period runs from the effective date of termination and that Kogoul must keep the Platform fully operational during it.

---

## 15. Data Export Window Is Only 60 Days

**Where:** Agreement §8.8.

Upon expiry or termination, Soureth has 60 days to request export of Licensee Data in a "commonly used, machine-readable format." After that, Kogoul deletes the data per its "standard data retention procedures."

**Why it matters:** Licensee Data includes 36 months of purchaser account records (migrated per SOW §3.3(d)(iii)), fan contact details, purchase histories, and gate scan records. If Soureth terminates mid-season (e.g., after a catastrophic failure), it needs this data immediately to migrate to a successor platform and to fulfill its obligations to ticket holders (e.g., honoring migrated tickets, processing refunds). A 60-day window is tight if Soureth is in crisis mode, and "standard data retention procedures" is undefined — Kogoul could argue it retains data longer for its own purposes while claiming it has "deleted" it from the production environment.

**Recommended fix:** (a) Extend the export window to 120 days. (b) Define the export format specifically (e.g., CSV or JSON for tabular data, PDF for reports). (c) Require Kogoul to provide the export within 15 Business Days of Soureth's request, not merely to "make available." (d) Clarify that "deletion" means deletion from all production and backup systems, with a written certificate of destruction.

---

## 16. Excluded Downtime for Third-Party Payment Gateway Could Capture Soureth's Own Infrastructure Failures

**Where:** Schedule §2.3(e).

Excluded Downtime includes "unavailability caused by any third-party payment gateway, card network or acquiring bank that is not a subcontractor or sub-processor of Licensor, to the extent the Platform is otherwise operating."

**Why it matters:** Under SOW §10.2, ticket sales are processed through Soureth's own payment gateway and merchant accounts. If Soureth's payment gateway experiences an outage, Kogoul could argue the resulting unavailability is Excluded Downtime under §2.3(e), because Soureth's gateway is a "third-party payment gateway" from Kogoul's perspective (it is not Kogoul's subcontractor). This would mean Soureth bears the risk of its own payment processor's failures without any SLA credit, even though the Platform's box-office and storefront functions are inoperable as a result.

**Recommended fix:** Clarify in Schedule §2.3(e) that the exclusion applies only to payment gateways, card networks, or acquiring banks that are in the payment processing chain for a specific transaction, and not to the broader Platform functionality. Alternatively, provide that if the payment gateway failure is caused by Kogoul's integration or configuration error, it is not Excluded Downtime.

---

## 17. Kogoul's Right to Identify Soureth as a Customer

**Where:** Agreement §18.2.

"…Licensor may identify Licensee by name as a customer in customer lists following the Go-Live Date of the first Statement of Work."

**Why it matters:** This is a one-way right. Kogoul can publicly list Soureth as a customer (and likely showcase the deployment, as it did in the joint press release) without further consent. If the relationship sours (e.g., after the July 11 incident), Kogoul may continue to reference Soureth in marketing materials, potentially in a context that implies a successful partnership. Soureth has no corresponding right to require Kogoul to remove its name.

**Recommended fix:** Add a proviso that Kogoul's right to identify Soureth terminates upon expiry or termination of the Agreement, and that Kogoul shall remove Soureth's name from customer lists within 30 days of such expiry or termination. Also add that Kogoul shall not use Soureth's name in any case study or marketing material that makes specific performance claims without Soureth's prior written approval.

---

## 18. No Right to Terminate for Repeated SLA Failures

**Where:** Agreement §14.2 (termination for material breach); Schedule §4.5 (exclusive remedy).

The only termination rights are for material breach (with 30-day cure) (§14.2), insolvency (§14.3), and extended force majeure (§15.4). A pattern of SLA failures that individually are not "material breaches" (because the Schedule makes service credits the exclusive remedy) does not give Soureth a termination right.

**Why it matters:** If Kogoul's platform is chronically unreliable — missing Availability targets every month, generating small service credits, but never rising to the level of a "material breach" — Soureth is locked in for the full 36-month term (plus renewals) with no exit. The exclusivity clause (Issue 5) makes this worse: Soureth cannot even run a parallel system to test an alternative.

**Recommended fix:** Add a termination right if (a) the Monthly Availability commitment is missed in four or more months in any consecutive 12-month period, or (b) the total Service Credits claimed in any 12-month period exceed 20% of the annual Subscription Fees. Upon such termination, Soureth should receive a pro-rata refund of prepaid fees and be released from the exclusivity obligation.

---

## 19. Quality Agreement Effective Date Is Later Than the Agreement; Gap in Coverage

**Where:** Quality Agreement, preamble (effective March 16, 2026); Agreement (effective February 2, 2026); SOW (effective February 9, 2026).

The Quality Agreement was not executed until March 16, 2026 — six weeks after the main Agreement and five weeks after the SOW. The Go-Live Date was April 6, 2026.

**Why it matters:** During the period from February 2 to March 16, 2026, the Agreement referenced a "Quality Agreement" as a Contract Document (Agreement §1.1, §2.1) and incorporated its standards by reference (e.g., Agreement §8.3 requires security "in accordance with the Quality Agreement"; §8.4 requires incident notification "in the manner set out in the Quality Agreement"). If a security issue or quality failure had occurred in that window, the referenced standards would not yet have been in force. While this is now moot (the Quality Agreement is in effect), it highlights a drafting gap and could become relevant if the Quality Agreement is ever terminated or allowed to lapse while the main Agreement continues.

**Recommended fix:** Add a provision to the Quality Agreement (or by amendment to the Agreement) stating that the Quality Agreement is a condition precedent to the Subscription Term and that if it is terminated or allowed to expire, the main Agreement is automatically suspended (with a corresponding pause in the Subscription Term and Fees) until a replacement Quality Agreement is executed.

---

## 20. Press Release Creates Public Commitments That Exceed Contractual Obligations

**Where:** Joint Press Release §2.3 ("validation times for online scans were measured at well under one second per ticket"), §2.4 (offline backup), §5.2 (load-tested "well above what these venues typically see"), §6.4 (security program description).

**Why it matters:** The press release makes specific performance and security claims that go beyond what the contract documents guarantee. For example:
- "Well under one second" validation (Press Release §2.3) vs. the SOW acceptance criterion of "not exceeding one (1) second" (SOW §6.2(d)) — the press release implies a stricter standard.
- "Load-tested at on-sale volumes well above what these venues typically see" (Press Release §5.2) vs. the SOW requirement of 25,000 concurrent purchasers (SOW §6.2(g)) — "well above" is undefined and could be read as a representation.
- The offline backup description (Press Release §2.4) implies a level of reliability that the July 11 incident disproved.

If a future incident causes ticket holders or the media to reference the press release, Soureth — as co-publisher — may face consumer protection or unfair trade practices exposure for the joint representation, independent of its contractual claims against Kogoul.

**Recommended fix:** (a) In any future joint communications, add a disclaimer that the descriptions are general and that service levels are governed by the contractual SLAs. (b) Require Kogoul to indemnify Soureth for any third-party claim arising from Kogoul's representations in the press release that are inaccurate (the current indemnity in Agreement §11.4 covers only IP infringement of Licensee Materials). (c) Consider whether the press release's offline backup description, now contradicted by the July 11 incident, requires a correction or updated communication.

---

## Summary of Priority Actions

| Priority | Issue | Action |
|---|---|---|
| **Critical** | #2, #3, #4 | Renegotiate exclusive remedy, consequential damages exclusion, and Security Incident definition — these three provisions together mean Soureth's maximum recovery for a catastrophic outage is ~$17,500/month |
| **Critical** | #9 | Obtain additional insured status on Tech E&O and Cyber policies; address surplus lines risk before the January 15, 2027 renewal |
| **High** | #1, #5, #6 | Fix Show Period definition; add exclusivity carve-out for repeated failures; shorten renewal term and add price cap |
| **High** | #10, #11 | Force CAPA on offline validation; extend change freeze for multi-day events |
| **Medium** | #7, #8, #14, #15, #18 | Fix assignment asymmetry; raise liability cap; extend transition assistance; extend data export window; add termination right for chronic SLA failure |
| **Medium** | #12, #13, #16, #17, #19, #20 | Convert SLA targets to absolute; extend limitations period; clarify payment gateway exclusion; add customer-list termination; close Quality Agreement gap; manage press release exposure |

---

*Prepared based solely on the seven documents in the matter folder. I have not independently verified the factual assertions in the Service Credit Notice Letter (e.g., timestamps, complaint counts) against source systems.*