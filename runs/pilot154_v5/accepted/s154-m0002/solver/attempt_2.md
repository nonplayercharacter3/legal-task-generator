# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Fodoux Water Chemistry, Inc. – Gekus Process Software, LLC: Contract Review and Issue Identification

---

## EXECUTIVE SUMMARY

I have reviewed all six documents in the matter folder. The arrangement consists of a Software License Agreement (the "Agreement"), a Side Letter, Order Form No. 1, Statement of Work No. 1, kickoff meeting notes, and Gekus's certificate of insurance. The Agreement's order of precedence (Section 16.4) places the Side Letter first, meaning its terms override the Agreement where they conflict.

I have identified **fifteen issues** that warrant Fodoux's attention, prioritized as follows: five high-priority items that create material commercial or legal exposure, five medium-priority items that should be addressed before or during the implementation, and five lower-priority items that are manageable with routine attention. The most pressing concerns are (1) the broad exclusivity covenant in the Side Letter, (2) the one-sided environmental indemnity in the SOW, (3) the perpetual data license in the Agreement, and (4) the subscription fee starting six months before the first site goes live.

---

## HIGH-PRIORITY ISSUES

### Issue 1: Exclusivity Covenant – Side Letter, Section 2.1

**Where:** Side Letter, Section 2.1 (Platform Commitment), read with the definition of "Competing Product" in Agreement Section 1.1 and the definition of "Facility" in Agreement Section 1.1.

**What it says:** "During the Term, Licensee shall not license, procure or use any Competing Product at any Facility." A "Competing Product" is "any software, software-as-a-service offering or other computer program, whether developed internally or obtained from a third party, that has functionality substantially similar to any module listed in the Gekus Product Catalog." The Gekus Product Catalog currently includes the Dosing Optimizer, the Laboratory Information Management module, and the SCADA Historian module. "Facility" means any plant, warehouse or laboratory owned or operated by Fodoux or any Affiliate "anywhere in the world."

**Why it matters:** This is the single most restrictive term in the arrangement. Fodoux is barred from using *any* software with functionality "substantially similar" to *any* Gekus module at *any* Fodoux facility worldwide for the entire Term. The Term is at least 60 months (Order Form Section 3.1) and auto-renews for successive 60-month periods (Agreement Section 12.2). In practice, this means Fodoux cannot:
- Deploy a different LIMS at any plant (even one not a Licensed Site);
- Use a different SCADA historian (even for non-dosing applications);
- Develop or license an in-house dosing tool for a plant not covered by the Order Form;
- Use a competitor's dosing optimization product at a future plant.

The "substantially similar" standard is ambiguous and could be argued to cover a wide range of process software. The covenant runs for the full Term, which could extend to 10, 15 years or more with auto-renewals, yet the consideration (roadmap enhancements, training, expansion pricing) is front-loaded and time-limited (e.g., Enablement Hours lapse at 24 months; expansion pricing expires at 36 months).

**Recommended fix:** Negotiate a narrowing amendment to Side Letter Section 2.1 before or shortly after the first Go-Live. Specifically:
- Limit the covenant to the Dosing Optimizer module only (not the LIMS or SCADA Historian modules);
- Limit the geographic scope to the Licensed Sites (not "any Facility");
- Add a carve-out for software that Fodoux has already deployed or under a binding contract as of the Effective Date;
- Add a sunset: the covenant should expire no later than 36 months after the last Roadmap Enhancement is delivered, or upon expiration of the Initial Term (whichever is earlier), rather than running through all renewal terms.

If Gekus resists, at minimum secure a written acknowledgment that the covenant does not prevent Fodoux from using non-dosing process software (e.g., a standalone LIMS or historian) at plants that are not Licensed Sites.

---

### Issue 2: One-Sided Environmental Indemnity – SOW, Section 8.1

**Where:** SOW Section 8.1 (Indemnification by Fodoux), read with SOW Section 8.2 (Indemnification by Gekus).

**What it says:** Fodoux indemnifies Gekus against "all claims, suits, proceedings, losses, damages, fines, penalties, costs and expenses...arising from the operation of chemical feed equipment at any Site during the Project, including any actual or alleged exceedance or violation of any discharge permit, pretreatment permit or other environmental authorization applicable to a Site, any release or spill of water treatment chemicals, and any claim under environmental laws relating to a Site."

By contrast, Gekus's indemnity (Section 8.2) covers only "third-party claims for bodily injury, death or damage to tangible property to the extent caused by the negligent acts or omissions of Gekus personnel while present at a Site."

**Why it matters:** The Fodoux indemnity is not fault-based. It covers *all* environmental claims "arising from the operation of chemical feed equipment" during the Project, regardless of whether Gekus's software, configuration or actions contributed. The Project runs from March 2026 through at least March 2027 (SOW Section 11.1). During that period, the Licensed Module is writing setpoints to Fodoux's DCS in closed-loop mode. If a software misconfiguration causes over-dosing that triggers a permit exceedance or chemical release, Fodoux would still owe Gekus an indemnity under Section 8.1. Meanwhile, Gekus's indemnity to Fodoux (Section 8.2) would not cover environmental claims at all—it covers only third-party bodily injury and property damage from Gekus personnel's negligence *while present at a Site*.

This creates an asymmetric risk allocation: Fodoux bears the environmental risk even where Gekus's software contributed to the event, and Gekus bears essentially no environmental risk.

**Recommended fix:** Amend SOW Section 8.1 to add a fault qualifier: Fodoux's indemnity should apply only to claims "to the extent caused by the negligent acts or omissions of Fodoux or its personnel, or by Fodoux's equipment, infrastructure or operational decisions, and not to the extent caused by the Software, the dosing models, or the acts or omissions of Gekus personnel or its subcontractors." Alternatively, add a carve-out: "Fodoux shall have no obligation under this Section 8.1 to the extent the claim arises from or is contributed to by a defect in the Software, a misconfiguration performed by Gekus, or Gekus's breach of the Agreement or this SOW."

---

### Issue 3: Perpetual, Irrevocable License to Operational Data – Agreement, Section 7.3

**Where:** Agreement Section 7.3 (License to Operational Data).

**What it says:** Fodoux grants Gekus "a non-exclusive, worldwide, royalty-free, perpetual and irrevocable license to collect, copy, store, analyze, aggregate and otherwise use Operational Data to provide, maintain, support and improve the Software and Licensor's products and services, to train and calibrate dosing models, and to develop benchmarking and analytics." The sole restriction: Gekus "shall not disclose Operational Data to any third party in a form that identifies Licensee or any Facility."

**Why it matters:** Operational Data includes dosing rates, chemical feed records, sensor readings, flow, turbidity, pH, ORP, alarm logs, equipment status and "other plant operating data" (Agreement Section 1.1). For a water treatment chemical manufacturer, this data reflects Fodoux's process conditions, chemical consumption patterns and operational parameters—information that is commercially sensitive. The license is:
- **Perpetual and irrevocable:** It survives termination of the Agreement (Section 12.7 lists Section 7 as surviving). Even if Fodoux leaves Gekus, Gekus keeps the data forever.
- **Broad in purpose:** Gekus can use the data to "improve...Licensor's products and services" and "develop benchmarking and analytics." This could mean Gekus uses Fodoux's dosing data to build a product it sells to Fodoux's competitors.
- **Weak in protection:** The only restriction is non-identification. Gekus can aggregate Fodoux's data with other customers' data and sell the resulting analytics product to Fodoux's competitors, who could infer Fodoux's processes.

**Recommended fix:** Negotiate the following changes to Section 7.3:
- Limit the purpose to "provide, maintain and support the Software to Licensee" and "calibrate dosing models for Licensee's Licensed Sites." Delete "improve...Licensor's products and services" and "develop benchmarking and analytics," or limit benchmarking to de-identified, aggregated data with a minimum of ten (10) participating customers and no individual data point attributable to Fodoux.
- Change "perpetual and irrevocable" to "for the Term and for [90] days thereafter for data migration purposes." Upon termination, Gekus should delete Fodoux's Operational Data (consistent with Section 7.6, which already contemplates deletion after 60 days post-termination).
- Add a prohibition on using Fodoux's Operational Data to develop, market or sell products or services to Fodoux's identified competitors (a short list could be agreed).

---

### Issue 4: Subscription Fee Accrues Before Go-Live – Order Form, Section 3.2

**Where:** Order Form Section 3.2 (Subscription Start), read with SOW Section 3.1 (Deliverables schedule) and Order Form Section 5.1 (Invoicing).

**What it says:** "The subscription to the Licensed Module begins on the first day of the Initial Term. It begins on that date whether or not Go-Live has occurred at any Licensed Site." The first invoice for $412,000 was issued March 2, 2026 (kickoff notes, Section 7.2). The first site (Cuyahoga Falls) is not scheduled to go live until September 11, 2026 (SOW Section 3.1, Deliverable D-5).

**Why it matters:** Fodoux is paying $412,000 for a product that will not be operational at any site for approximately six and a half months. During that period, Fodoux is also paying the $186,500 implementation fee (15% upfront, the rest milestone-based). Total cash outlay in the first year is approximately $598,500, of which the subscription fee buys no operational value until September 2026. If the implementation is delayed (a realistic risk given the identified issues with Sarnia's historian data and OPC UA status), Fodoux continues to pay the full subscription with no corresponding benefit.

**Recommended fix:** Amend Order Form Section 3.2 to provide that the subscription fee for the first Subscription Year is prorated from the date of Go-Live at the first Licensed Site. Alternatively, add a "free implementation period": no subscription fee is payable until 30 days after Go-Live at Site 1. If Gekus resists, seek a credit equal to the daily subscription rate ($1,128.77 = $412,000 / 365) for each day between March 2, 2026 and the actual Go-Live date at Site 1, to be applied against the Year 2 invoice.

---

### Issue 5: Auto-Renewal for 60-Month Terms – Agreement, Section 12.2

**Where:** Agreement Section 12.2 (Renewal), read with Order Form Section 3.1 (Initial Term = 60 months) and Side Letter Section 2.1 (exclusivity runs for "the Term").

**What it says:** "Upon expiration of the Initial Term, this Agreement and each Order Form then in effect shall renew automatically for successive renewal terms, each equal in length to the Initial Term, unless either party gives the other written notice of non-renewal at least sixty (60) days before the end of the then-current term."

**Why it matters:** The Initial Term is 60 months. Each renewal term is also 60 months. The non-renewal notice must be given 60 days before the end of the then-current term. If Fodoux's legal team misses that window (a single date), Fodoux is locked in for another five years. Because the Term includes renewal terms (Agreement Section 12.1), the exclusivity covenant in Side Letter Section 2.1 also extends through each renewal. The combination of auto-renewal + long renewal terms + exclusivity creates a "lock-in" effect that is very difficult to exit.

Additionally, Agreement Section 5.8 provides that renewal fees default to the fees in effect at the end of the preceding term if the Order Form doesn't specify renewal fees. The Order Form doesn't specify renewal fees, so they'd be flat. That's neutral, but it means Fodoux gets no price leverage at renewal.

**Recommended fix:**
- Calendar the non-renewal notice deadline (January 30, 2031 for the first renewal cycle) and set internal reminders at 120 days and 90 days before.
- Negotiate an amendment to reduce the renewal term from 60 months to 12 months, or to require affirmative renewal (opt-in rather than opt-out).
- Add a provision that the exclusivity covenant in Side Letter Section 2.1 does not extend beyond the Initial Term unless Fodoux affirmatively renews it in writing at each renewal.

---

## MEDIUM-PRIORITY ISSUES

### Issue 6: Technology E&O Policy Expiration vs. Project Completion – Certificate of Insurance, Part 1 Section 5.5 and SOW Section 3.1

**Where:** Certificate of Insurance, Part 1, Section 5.5 (TEO policy expires February 1, 2027); SOW Section 3.1 (project close-out report D-10 due March 12, 2027).

**What it says:** The Technology E&O policy (Northgate Specialty Assurance, Policy No. NSA-TEO-6619043-26) is a claims-made and reported policy with a policy period of February 1, 2026 to February 1, 2027. The SOW project is not complete until acceptance of the close-out report, targeted for March 12, 2027.

**Why it matters:** Because the TEO policy is claims-made, coverage applies only to claims first made *and* reported during the policy period (or during an extended reporting period, if purchased). If a defect in the implementation is discovered in March or April 2027 (after the policy expires on February 1, 2027) and a third-party claim results, coverage depends on:
- Whether Gekus renews the policy on February 1, 2027 (the certificate indicates renewal is scheduled, per Part 7 Section 25.1);
- Whether the renewal policy has a retroactive date that covers acts from the current policy period (the current policy has "full prior acts," but the renewal policy's terms are unknown); or
- Whether Gekus purchases the optional 36-month extended reporting period (Certificate, Part 6, Section 24.3).

If Gekus lets the policy lapse without an ERP and the renewal policy has a later retroactive date, there is a coverage gap for claims arising from work done in the final weeks of the project.

**Recommended fix:** Before the first discovery visit, request written confirmation from Gekus that:
- The TEO policy will be renewed on February 1, 2027 with a retroactive date no later than February 1, 2026; or
- Gekus will purchase an extended reporting period covering at least the remainder of the SOW term.
Add this as a condition in the SOW or a side letter commitment. Also, given the $50,000 retention on the TEO policy (Certificate, Part 1, Section 5.5), Fodoux should understand that for any claim under $50,000, Gekus's insurer will not respond at all.

---

### Issue 7: Liability Cap May Be Inadequate – Agreement, Section 10.1

**Where:** Agreement Section 10.1 (Cap), read with Section 10.3 (Exceptions).

**What it says:** Each party's total aggregate liability is capped at "the fees paid or payable in the 12 months preceding the event giving rise to the claim." For Fodoux, that is $412,000 (the Annual Subscription Fee). Exceptions from the cap: Section 9 (IP indemnity), breach of Section 8 (confidentiality), Fodoux's breach of Section 3.1 or payment obligations, and gross negligence/willful misconduct/fraud.

**Why it matters:** The cap does *not* exclude Gekus's breach of its data security obligations (Section 14), its support service obligations (Section 6), or its warranty obligations (Section 11). If Gekus suffers a data breach exposing Fodoux's Operational Data, or if a software defect causes a chemical over-dosing event that results in environmental damage, Fodoux's recovery is capped at $412,000 unless Gekus's conduct rises to gross negligence or willful misconduct—a high bar. Given that the Software controls chemical feed at four industrial plants, the potential for harm significantly exceeds the cap.

**Recommended fix:** Negotiate to add the following to Section 10.3 as exceptions to the cap:
- Gekus's breach of Section 14 (Data Security);
- Gekus's breach of Section 6.3 (Hosted Availability) or Section 6.1 (Support Services) where the breach results in a Severity 1 condition lasting more than 24 hours;
- Gekus's breach of Section 11.2 (Software Warranty) where the non-conformity results in a chemical release or permit violation.
Alternatively, seek a "super-cap" of 2–3x the annual fees for data security and support breaches.

---

### Issue 8: Weak Remedy for Roadmap Delays – Side Letter, Section 3.5

**Where:** Side Letter Section 3.5 (Delay Credits).

**What it says:** If Gekus misses a Target Date by more than 90 days (and the delay isn't caused by Fodoux), Fodoux's remedy is "five (5) days of Professional Services" as a credit. The credit has no cash value, cannot be refunded, and lapses at the end of the Term.

**Why it matters:** Five days of professional services at the SOW rate card rates (SOW Attachment A: $210–$315/hour, or $1,600–$2,400/day) is worth approximately $8,000–$12,000. That is the *entire* remedy for Gekus failing to deliver a committed product enhancement more than 90 days late. For context, the OPC UA connector (Roadmap Enhancement #1) has a Target Date of September 30, 2026. If it's not delivered until, say, January 2027, Fodoux's only recourse is a ~$10,000 credit. There is no right to terminate, no fee reduction, no service credit against the subscription.

Moreover, the 90-day grace period is generous: Gekus can miss any Target Date by up to 90 days with *no* consequence at all.

**Recommended fix:** Amend Side Letter Section 3.5 to provide a tiered remedy:
- 0–30 days late: no credit (reasonable grace);
- 31–90 days late: 10 Professional Services days per month of delay;
- More than 90 days late: Fodoux may elect either (a) a credit of 20 Professional Services days plus a 5% reduction in the Annual Subscription Fee for the remainder of the then-current Subscription Year, or (b) termination of the affected Order Form with a pro-rata refund of prepaid fees.
Also reduce the initial grace period from 90 days to 30 days.

---

### Issue 9: Suspension Rights for Non-Payment – Agreement, Section 5.5

**Where:** Agreement Section 5.5 (Late Payment).

**What it says:** If an undisputed amount remains unpaid more than 30 days after Gekus gives written notice of non-payment, Gekus may suspend Support Services. With a further 15 days' written notice, Gekus may suspend Fodoux's access to the Software entirely.

**Why it matters:** In the worst case, 45 days of non-payment (30 + 15) could result in loss of access to the Software. If the Software is in closed-loop mode controlling chemical feed, a sudden loss of access could force operators to switch to manual control with no dosing recommendations, potentially causing over-dosing, under-dosing or process upsets. The Agreement does not require Gekus to give advance warning of the operational impact or to coordinate a safe transition to manual control before suspending.

**Recommended fix:** Amend Section 5.5 to add:
- A requirement that before suspending Software access, Gekus give Fodoux at least 10 additional Business Days' notice and cooperate in good faith to transition affected treatment trains to advisory mode or manual control;
- A prohibition on suspending Software access during a Severity 1 incident;
- A requirement that suspension of Software access (as distinct from Support Services) requires a written certification by Gekus's CFO that the amount is in dispute or unpaid after the applicable notice periods.

---

### Issue 10: Deemed Acceptance – SOW, Section 6.3

**Where:** SOW Section 6.3 (Deemed Acceptance).

**What it says:** A Deliverable is deemed accepted if Fodoux does not respond within the review period, *or* "if Fodoux uses the Deliverable in production at a Site for more than fifteen (15) consecutive days other than for testing or stabilization."

**Why it matters:** The second prong creates ambiguity. Under SOW Section 2.4(d), each treatment train runs in "advisory mode" for up to 10 days before switching to closed-loop. Is advisory mode "production" or "testing"? If it is production, then 15 consecutive days of advisory mode (which could occur if the 10-day advisory period overlaps with the start of the 30-day stabilization period) could trigger deemed acceptance of the site acceptance test report before Fodoux has formally reviewed it. Once deemed accepted, Fodoux loses the ability to withhold payment of the corresponding milestone (M-3 through M-6 are tied to Go-Live, which requires acceptance under SOW Section 3.3).

**Recommended fix:** Amend SOW Section 6.3 to clarify that "production" means closed-loop operation only, and that the advisory mode period under SOW Section 2.4(d) is deemed "testing" for purposes of this section. Alternatively, delete the second prong entirely and rely solely on the failure-to-respond mechanism.

---

## LOWER-PRIORITY ISSUES

### Issue 11: Publicity – Passive Opt-Out – Agreement, Section 16.11

**Where:** Agreement Section 16.11 (Publicity).

**What it says:** Gekus "may identify Licensee by name in a list of customers if Licensee has not objected in writing."

**Why it matters:** This is a passive opt-out. If Fodoux simply fails to send an objection letter, Gekus can list Fodoux as a customer. For a company that may prefer to keep its technology partnerships confidential (especially given the exclusivity covenant, which itself is confidential under Side Letter Section 9.1), this is a low-stakes but easy-to-fix issue.

**Recommended fix:** Send a written objection to Gekus under Section 16.5 within 30 days, stating that Fodoux objects to being identified by name in any customer list without prior written consent. Alternatively, negotiate to change the clause to an affirmative opt-in.

---

### Issue 12: Sarnia Historian Data Gap – Kickoff Notes, Section 6.5; SOW, Section 9.1(c)

**Where:** Kickoff meeting notes, Section 6.5; SOW Section 9.1(c) (assumption of 5-minute interval data); SOW Section 9.1 (change order trigger).

**What it says:** Sarnia's historian was migrated in mid-2024. Pre-migration data may be at 10-minute intervals on an archive server, which does not meet the SOW assumption of "time-stamped readings at intervals of no more than five (5) minutes." Gekus's data scientist (Mr. Sandoval) will review a sample extract before the Sarnia discovery visit (Action Item 8, due April 10, 2026).

**Why it matters:** If the Sarnia data is insufficient, the dosing model calibration for Site 3 may be degraded or delayed. Under SOW Section 9.1, either party may request a change order if an assumption proves incorrect. Gekus could use this to justify additional fees or schedule extension for Site 3. The Site 3 go-live is targeted for December 4, 2026 (SOW Section 3.1, D-7), and any delay cascades to Site 4 (January 29, 2027) and the project close-out (March 12, 2027).

**Recommended fix:** Track Action Item 8 closely. If the Sarnia data is insufficient, negotiate the change order before it is submitted to ensure:
- Any additional cost for data remediation or extended calibration is shared or capped;
- The schedule impact is addressed by compressing later phases rather than extending the overall timeline;
- The assumption failure does not trigger a reduction in the warranty or support obligations for Site 3.

---

### Issue 13: User Count May Be Insufficient – Order Form, Section 7.1; Kickoff Notes, Section 11.2

**Where:** Order Form Section 7.1 (150 named Authorized Users); Kickoff notes Section 11.2 (Cuyahoga Falls has ~30 operators across four shifts).

**What it says:** Fodoux is entitled to 150 named Authorized Users across all four Licensed Sites. Cuyahoga Falls alone has approximately 30 operators. If each site has a similar headcount, plus process engineers, supervisors, administrators and read-only viewers, 150 users may be tight. Additional users can be added in blocks of 25 (Order Form Section 7.5), but at a prorated fee.

**Why it matters:** If Fodoux exceeds the 150-user limit, it is in breach of the license (Agreement Section 3.1(f) – circumventing usage limitations). The audit right in Agreement Section 3.5 could detect the overage, and Fodoux would owe fees at Gekus's "then-current list rates" (not the negotiated rate).

**Recommended fix:** Before the first Go-Live, have each site coordinator provide a final count of expected Authorized Users by role (this is already Action Item 17). If the total approaches or exceeds 150, request additional blocks under Order Form Section 7.5 now, while the relationship is new and Gekus is motivated to accommodate. Document the user count in the project management plan.

---

### Issue 14: Termination Requires Destruction of All Copies – Agreement, Section 12.5(a)

**Where:** Agreement Section 12.5(a) (Effect of Termination).

**What it says:** Upon termination, Fodoux must "cease all use of the Software and, within thirty (30) days, uninstall and destroy all copies of the Software in its possession or control and certify such destruction to Licensor in writing."

**Why it matters:** Section 2.4 of the Agreement permits Fodoux to maintain backup and disaster recovery copies. Section 12.5(a) appears to require destruction of *all* copies, including DR copies, within 30 days. This creates a tension: Fodoux needs DR copies for business continuity, but the termination clause requires their destruction. Additionally, the 30-day window is short for a four-site deployment with multiple servers.

**Recommended fix:** Amend Section 12.5(a) to provide that Fodoux may retain one (1) archival copy of the Software in a secure, access-restricted environment for up to one (1) year post-termination for legal compliance and records retention purposes, provided that copy is not used operationally. Extend the uninstall/destruction deadline from 30 days to 60 days.

---

### Issue 15: French-Language Training and Interface – Kickoff Notes, Section 11.4; Side Letter, Section 3.1 (Roadmap Enhancement #3)

**Where:** Kickoff notes Section 11.4 (Sarnia requests French training materials); Side Letter Section 3.1, Roadmap Enhancement #3 (Canadian French operator interface, Target Date December 31, 2026); SOW Section 2.5 (training in English).

**What it says:** The SOW training materials are in English only (kickoff notes, Section 11.4). The Side Letter commits Gekus to deliver a Canadian French operator interface by December 31, 2026, but that is a software feature, not a training deliverable. Mr. Arrighi will confirm what French-language material Gekus can provide (Action Item 18, due April 7, 2026).

**Why it matters:** Site 3 is in Sarnia, Ontario, where French-language capability is a legitimate operational need (and may be required under Ontario's language legislation for certain public-facing or workforce communications). If training is delivered in English only, Fodoux's French-speaking operators at Sarnia may not fully absorb the material, increasing the risk of operational errors during the advisory-to-closed-loop transition.

**Recommended fix:** Track Action Item 18. If Gekus cannot provide French training materials, negotiate:
- A French-language translation of the operator training deck as part of the SOW (at no additional cost, given that the Side Letter already commits to a French interface);
- Or, an allocation of Enablement Hours (Side Letter Section 5.1) for a French-language refresher session at Sarnia after the French interface is delivered.

---

## SUMMARY TABLE

| # | Issue | Document / Section | Priority |
|---|---|---|---|
| 1 | Exclusivity covenant (any Competing Product, any Facility, full Term) | Side Letter § 2.1 | **High** |
| 2 | One-sided environmental indemnity (no fault qualifier) | SOW § 8.1 | **High** |
| 3 | Perpetual, irrevocable data license (broad purpose) | Agreement § 7.3 | **High** |
| 4 | Subscription fee starts 6.5 months before first Go-Live | Order Form § 3.2 | **High** |
| 5 | Auto-renewal for 60-month terms (opt-out) | Agreement § 12.2 | **High** |
| 6 | TEO policy expires before project completion (claims-made gap) | Cert. of Ins. Pt. 1 § 5.5; SOW § 3.1 | Medium |
| 7 | Liability cap ($412K) does not exclude data security or support breaches | Agreement § 10.1, 10.3 | Medium |
| 8 | Roadmap delay remedy is only 5 days of services (worth ~$10K) | Side Letter § 3.5 | Medium |
| 9 | Gekus can suspend Software access in 45 days for non-payment | Agreement § 5.5 | Medium |
| 10 | Deemed acceptance triggered by 15 days of "production" use (ambiguity re: advisory mode) | SOW § 6.3 | Medium |
| 11 | Publicity is passive opt-out | Agreement § 16.11 | Lower |
| 12 | Sarnia historian data may not meet 5-minute assumption | Kickoff § 6.5; SOW § 9.1(c) | Lower |
| 13 | 150-user limit may be insufficient | Order Form § 7.1; Kickoff § 11.2 | Lower |
| 14 | Termination requires destruction of all copies (incl. DR) in 30 days | Agreement § 12.5(a) | Lower |
| 15 | French-language training not provided; interface not due until Dec 2026 | Kickoff § 11.4; Side Letter § 3.1(#3) | Lower |

---

## SUGGESTED NEXT STEPS

1. **Before the Sarnia discovery visit (April 14–16, 2026):** Confirm the status of Action Items 8 (Sarnia data sample), 11 (OPC UA status) and 18 (French training materials). These are the most likely triggers for change orders or scope disputes.

2. **Within 30 days:** Send the publicity objection letter (Issue 11) and calendar the auto-renewal notice deadline (Issue 5). Both are low-effort, high-value administrative steps.

3. **Before the first Go-Live (target: September 11, 2026):** Raise Issues 1–5 with Gekus as a package. The implementation is still in progress, Fodoux has not yet paid milestones M-3 through M-7, and the relationship is new—this is the point of maximum leverage. Frame the request as "clarifications and conforming amendments" rather than a renegotiation.

4. **Ongoing:** Track the Roadmap Enhancement target dates (Side Letter Section 3.1) at each quarterly business review (Side Letter Section 6.3). If any enhancement is trending more than 30 days late, invoke the progress reporting obligation (Section 3.3) and document the delay for potential use under Section 3.5.