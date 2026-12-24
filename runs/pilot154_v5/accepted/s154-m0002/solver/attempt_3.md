# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Fodoux Water Chemistry, Inc. – Gekus Process Software, LLC: Review of Software License Agreement Package

---

## Scope

I have reviewed all six documents in the matter folder:

| # | Document | Abbreviation |
|---|----------|--------------|
| 1 | Software License Agreement (8 pp.) | "Agreement" |
| 2 | Side Letter (4 pp.) | "Side Letter" |
| 3 | Statement of Work No. 1 – Implementation (4 pp. + 2 attachments) | "SOW" |
| 4 | Order Form No. 1 (4 pp. + Schedule 1) | "Order Form" |
| 5 | Kickoff Meeting Notes – March 12, 2026 (5 pp.) | "Kickoff Notes" |
| 6 | Certificate of Insurance – issued March 20, 2026 (5 pp.) | "COI" |

The order of precedence is set out in Agreement § 16.4: **Side Letter → Agreement → Order Form → SOW.** Where documents conflict, the higher-priority document controls.

---

## Issues – Prioritized

### ISSUE 1 (HIGH): Fodoux's Environmental Indemnity to Gekus Is Overly Broad

**Where:** SOW § 8.1.

**What it says:** Fodoux indemnifies Gekus against "all claims, suits, proceedings, losses, damages, fines, penalties, costs and expenses" arising from "the operation of chemical feed equipment at any Site during the Project, including any actual or alleged exceedance or violation of any discharge permit, pretreatment permit or other environmental authorization applicable to a Site, any release or spill of water treatment chemicals, and any claim under environmental laws relating to a Site."

**Why it matters:** This is not limited to claims caused by Fodoux. The phrase "any claim under environmental laws relating to a Site" could capture a claim arising from Gekus's own negligent configuration of the Dosing Optimizer (e.g., a miscalibrated model that drives a setpoint causing a permit exceedance). Fodoux would indemnify Gekus for Gekus's own fault. Meanwhile, Gekus's indemnity to Fodoux (SOW § 8.2) covers only third-party claims for bodily injury, death, or tangible property damage caused by Gekus personnel's negligence *while present at a Site*—it does not extend to environmental claims or to negligent software configuration.

The Agreement itself (Agreement § 3.3) states that Fodoux "retains responsibility for… compliance with permits and laws," but that is an operational-responsibility allocation, not an indemnity. The SOW indemnity goes well beyond it.

**Recommended fix:** Amend SOW § 8.1 to limit Fodoux's environmental indemnity to claims "to the extent arising from Fodoux's operation of the Site or Fodoux's breach of this SOW." Add a carve-out: Fodoux does not indemnify Gekus for claims arising from Gekus's negligence, willful misconduct, or breach of the SOW or the Agreement. Alternatively, make the indemnities mutual and fault-based.

---

### ISSUE 2 (HIGH): Perpetual, Irrevocable License to Fodoux's Operational Data with Benchmarking Rights

**Where:** Agreement § 7.3.

**What it says:** Fodoux grants Gekus a "non-exclusive, worldwide, royalty-free, perpetual and irrevocable license to collect, copy, store, analyze, aggregate and otherwise use Operational Data to provide, maintain, support and improve the Software and Licensor's products and services, to train and calibrate dosing models, and to develop benchmarking and analytics." The only restriction is that Gekus "shall not disclose Operational Data to any third party in a form that identifies Licensee or any Facility."

**Why it matters:** Operational Data is defined (Agreement § 1.1) to include "dosing rates, chemical feed records, sensor readings, flow, turbidity, pH, oxidation-reduction potential and other water quality measurements, alarm and event logs, equipment status data and other plant operating data." For a water-treatment chemical manufacturer, this is effectively Fodoux's process know-how. The license:

- Is **perpetual and irrevocable**—it survives termination of the Agreement (Agreement § 12.7 lists § 7 as surviving).
- Permits Gekus to use the data to "improve… Licensor's products and services" and "develop benchmarking and analytics"—meaning Gekus can build products or reports that incorporate Fodoux's data and sell them to Fodoux's competitors.
- The non-identification restriction is weak: in a niche industry (water-treatment chemical manufacturers in North America), aggregated or anonymized data can still be de-anonymized, and a "benchmarking" product that shows "top-quartile coagulant dosing rates for municipal pretreatment" could reveal Fodoux's positions.

**Recommended fix:** Negotiate a narrower data license: (a) limit the purpose to "provide, maintain and support the Software to Licensee" (delete "improve… products and services" and "develop benchmarking and analytics"); (b) make the license coterminous with the Term rather than perpetual; (c) add a requirement that any benchmarking or analytics product exclude data from fewer than five (5) licensees to prevent de-anonymization; (d) add a right for Fodoux to audit Gekus's compliance with the data-use restrictions.

---

### ISSUE 3 (HIGH): Competing Product Covenant Covers All Facilities Worldwide, Not Just Licensed Sites

**Where:** Side Letter § 2.1; Agreement § 1.1 (definition of "Facility"); Agreement § 2.1 (license grant).

**What it says:** Side Letter § 2.1: "During the Term, Licensee shall not license, procure or use any Competing Product at any Facility." The Agreement defines "Facility" as "any plant, warehouse or laboratory owned or operated by Licensee or any of its Affiliates anywhere in the world." "Competing Product" means "any software… that has functionality substantially similar to any module listed in the Gekus Product Catalog."

**Why it matters:** Fodoux's license is limited to four specific plants (the Licensed Sites). But the non-compete covenant extends to **every** plant, warehouse, and laboratory Fodoux or its Affiliates own or operate, **worldwide**, for the entire 60-month Term (plus any renewal). If Fodoux has a plant in, say, Spain or a R&D lab that uses a different dosing-optimization tool, that use would breach the Side Letter. The Gekus Product Catalog includes the Dosing Optimizer, the Laboratory Information Management module, and the SCADA Historian module (Agreement § 1.1)—so "substantially similar" functionality is broad.

There is no exception for facilities not included as Licensed Sites, no carve-out for existing contracts, and no sunset tied to the Licensed Sites.

**Recommended fix:** Amend Side Letter § 2.1 to limit the covenant to the Licensed Sites identified in the Order Form (or to facilities where the Dosing Optimizer module is actually deployed). Add a carve-out for Competing Products under existing contracts in place before the Effective Date. Clarify that the covenant does not apply to Affiliates' facilities unless those facilities are added as Licensed Sites.

---

### ISSUE 4 (HIGH): Subscription Fees Accrue Before Any Site Is Operational

**Where:** Order Form § 3.2; SOW § 3.1 (deliverable schedule).

**What it says:** Order Form § 3.2: "The subscription to the Licensed Module begins on the first day of the Initial Term. It begins on that date whether or not Go-Live… has occurred at any Licensed Site." The first Subscription Year runs March 2, 2026 – March 1, 2027. The first Site Go-Live (Cuyahoga Falls) is targeted for September 11, 2026 (SOW § 3.1, D-5). The last Site (Geismar) is targeted for January 29, 2027 (D-8).

**Why it matters:** Fodoux pays $412,000 on March 2, 2026 for a full year of subscription, but the software will not be in production at any site for approximately 6.5 months (Site 1) to 11 months (Site 4). Fodoux is paying for a product it cannot use. There is no pro-ration, no deferred start, and no credit for the pre-Go-Live period.

**Recommended fix:** Negotiate a "subscription start date" that is the later of (a) the first day of the Initial Term or (b) the Go-Live date at the first Licensed Site. Alternatively, seek a pro-rata credit for the period before first Go-Live. At minimum, document the commercial rationale so Fodoux is aware of the cost of delay if the implementation slips.

---

### ISSUE 5 (HIGH): Immediate Cessation of Use Upon Termination Creates Operational Safety Risk

**Where:** Agreement § 12.5(a); SOW § 4.2; Agreement § 3.3.

**What it says:** Agreement § 12.5(a): upon expiration or termination, "all licenses granted to Licensee… terminate, and Licensee shall cease all use of the Software and, within thirty (30) days, uninstall and destroy all copies." There is no grace period for continued use.

**Why it matters:** The Dosing Optimizer may be in closed-loop mode, writing setpoints to Fodoux's DCS for chemical feed. An immediate cessation of use (e.g., upon a termination for breach under § 12.3 that takes effect on the date of notice) could leave Fodoux's dosing systems without the optimization layer, potentially causing over- or under-dosing. While Agreement § 12.6 provides 90 days of transition assistance "at Licensor's then-current professional services rates," it requires Fodoux to request it "before expiration or termination"—meaning Fodoux must anticipate the termination and request assistance in advance. If termination is sudden (e.g., Gekus terminates for Fodoux's alleged breach), Fodoux may not have had the opportunity to make that request.

**Recommended fix:** Add a post-termination use period of not less than 90 days (or the duration of the transition assistance under § 12.6) during which Fodoux may continue to use the Software in advisory mode (no closed-loop setpoint outputs) while it transitions to manual or alternative control. Make the transition assistance available regardless of whether Fodoux requested it before termination.

---

### ISSUE 6 (HIGH): Weak Remedy for Missed Roadmap Enhancements

**Where:** Side Letter § 3.1 (Target Dates); Side Letter § 3.5 (Delay Credits).

**What it says:** Side Letter § 3.5: "Licensor may fail to make a Roadmap Enhancement generally available within ninety (90) days after its Target Date, except where the delay is caused by Licensee's failure to provide information or test access." If Gekus is more than 90 days late, the sole remedy is "five (5) days of Professional Services" per enhancement. Credits have "no cash value," are "not refundable," and "lapse" at the end of the Term.

**Why it matters:** Fodoux is paying $2.06M over the Initial Term and has given Gekus a worldwide non-compete (Issue 3) in reliance on these roadmap commitments (Side Letter § 2.2). The five roadmap items include a native OPC UA connector (due Sept. 30, 2026), multi-chemical optimization (due Dec. 31, 2026), and a French-language interface (due Dec. 31, 2026)—features that go to the heart of Fodoux's operational needs. If Gekus misses all five Target Dates by 91 days, Fodoux's total remedy is 25 days of Professional Services (worth roughly $5,000–$6,000 at the SOW rate card). There is no right to terminate, no fee reduction, no cash credit, and no specific performance mechanism.

The 90-day "free pass" before any remedy attaches is also generous to Gekus.

**Recommended fix:** (a) Reduce the free-pass period from 90 days to 30 days; (b) increase the credit to 15 days of Professional Services per enhancement, with a cumulative cap of 60 days; (c) add a right for Fodoux to terminate the affected Order Form (or the Agreement) if two or more Roadmap Enhancements are more than 120 days late; (d) make credits assignable to any SOW or change order, not just those "executed during the Term" (to avoid lapse if the Term ends before Fodoux can use them).

---

### ISSUE 7 (HIGH): Technology E&O Policy Does Not Name Fodoux as Additional Insured

**Where:** COI Part 3 (Additional Insured Endorsement – CGL only); COI § 5.5 (TEO policy); Agreement § 13.2.

**What it says:** Agreement § 13.2 requires Gekus to name Fodoux as an additional insured "on the commercial general liability policy." The COI confirms this for the CGL policy (Part 3, § 13.1). However, the Technology Errors and Omissions policy (COI § 5.5, Insurer B – Northgate Specialty Assurance) does **not** name Fodoux as an additional insured. There is no endorsement summary for the TEO policy in Part 3 or elsewhere in the COI.

**Why it matters:** For a software licensor, the TEO policy is the most relevant coverage—it responds to claims arising from "negligent acts, errors or omissions in the named insured's technology products and services, including software licensing, implementation, configuration, integration and support services" (COI § 24.1(a)). If Gekus becomes insolvent or otherwise unable to satisfy a judgment, Fodoux has no direct right to make a claim on the TEO policy because it is not an additional insured or loss payee under that policy. Fodoux's only route to the TEO insurance would be subrogation after recovering from Gekus—impossible if Gekus is insolvent.

The CGL additional-insured status helps for bodily injury and property damage at the sites, but not for the core risk: a software defect or negligent integration that causes financial loss.

**Recommended fix:** Require Gekus to add Fodoux as an additional insured (or at minimum as a "named insured" for purposes of direct claim) under the TEO policy, or to provide a direct-pay endorsement in favor of Fodoux. If Gekus resists, require a higher TEO limit or a letter of credit as alternative security.

---

### ISSUE 8 (HIGH): Liability Cap Is Low Relative to Operational Risk

**Where:** Agreement § 10.1; Agreement § 10.2; Agreement § 11.6.

**What it says:** Agreement § 10.1 caps each party's aggregate liability at "the fees paid or payable in the 12 months preceding the event giving rise to the claim"—i.e., $412,000. Section 10.2 excludes all indirect, consequential, and special damages, including "loss of profits, revenue, business or goodwill, or cost of procurement of substitute goods or services." Section 11.6 disclaims any warranty that "dosing recommendations generated by the Software will achieve any particular treatment outcome, permit limit or chemical consumption level."

**Why it matters:** Fodoux is using this software to control chemical dosing at four industrial plants. A software failure or bad recommendation could result in: a permit exceedance (fines, enforcement action, consent decree), a chemical release (cleanup costs, third-party claims), or a production shutdown (lost revenue). None of these are recoverable from Gekus under the current cap and exclusions. Fodoux's maximum recovery for any claim (other than IP indemnity, confidentiality breach, or Fodoux's own payment breach) is $412,000.

**Recommended fix:** (a) Raise the cap to at least 24 months of fees ($824,000) or a fixed dollar amount (e.g., $1M); (b) add a super-cap (e.g., 3× the general cap) for Gekus's breach of data security obligations (Agreement § 14) or its indemnity under SOW § 8.2; (c) carve out of the indirect-damages exclusion any fines or penalties imposed by a regulatory authority as a result of Gekus's breach; (d) negotiate a service-level credit or fee-abatement mechanism for repeated Severity 1 failures (currently there is none).

---

### ISSUE 9 (MEDIUM): No Availability SLA for Licensee-Controlled Deployment

**Where:** Agreement § 6.3; Order Form § 6.1.

**What it says:** Agreement § 6.3 provides a 99.5% monthly availability commitment, but only "where Licensor hosts the Software." Order Form § 6.1 specifies "Licensee-controlled deployment" and states "Licensor shall not host the Licensed Module under this Order Form."

**Why it matters:** Because Gekus does not host, the 99.5% SLA is inapplicable. Fodoux has no contractual availability commitment from Gekus at all. If Gekus's support team fails to respond to a Severity 1 issue within the 1-hour initial response target (Agreement § 6.2), there is no service credit, no fee abatement, and no termination right triggered by the miss. The only remedy is the executive escalation in Agreement § 6.6.

**Recommended fix:** Add a service-level credit mechanism: for each month in which Gekus fails to meet the Severity 1 initial response target (1 hour) on more than two occasions, Fodoux receives a credit of 5% of the monthly subscription fee (i.e., ~$1,717) per missed target, capped at 25% of the monthly fee. If Gekus misses the Severity 1 target in four or more consecutive months, Fodoux may terminate the Order Form with a pro-rata refund.

---

### ISSUE 10 (MEDIUM): Conflict Between SOW and Agreement on Post-Term Use of Deliverables

**Where:** SOW § 12.1; Agreement § 7.5; Agreement § 16.4 (order of precedence).

**What it says:** SOW § 12.1: "Fodoux may reproduce the Solution Design, test reports and close-out report for its internal purposes, including regulatory recordkeeping, during and after the Term." Agreement § 7.5: "All deliverables produced under a Statement of Work… are owned by Licensor and are included in the Software licensed to Licensee under Section 2.1."

**Why it matters:** Under the order of precedence (Agreement § 16.4), the Agreement controls over the SOW. Agreement § 7.5 makes the deliverables part of the "Software," and the license to the Software terminates upon expiration or termination (Agreement § 12.5(a)). So Fodoux's SOW-based right to use the Solution Design "after the Term" for regulatory recordkeeping is arguably overridden. In a regulated industry, Fodoux may need to retain and reference implementation documentation for years after the agreement ends (e.g., for EPA or state agency inspections).

**Recommended fix:** Add a specific carve-out in Agreement § 7.5 (or in the Side Letter, which has the highest precedence): "Notwithstanding the foregoing, Licensee may retain and use the Solution Design, site acceptance test reports, and project close-out report for regulatory recordkeeping and compliance purposes after expiration or termination of this Agreement, subject to Section 8 (Confidentiality)."

---

### ISSUE 11 (MEDIUM): Auto-Renewal for 60 Months with 60-Day Notice Window

**Where:** Agreement § 12.2; Order Form § 3.1.

**What it says:** Agreement § 12.2: the Agreement "renews automatically for successive renewal terms, each equal in length to the Initial Term" (i.e., 60 months), unless either party gives written notice of non-renewal "at least sixty (60) days before the end of the then-current term."

**Why it matters:** The Initial Term ends March 1, 2031. Fodoux must give notice of non-renewal by approximately December 31, 2030. If Fodoux misses that window, it is locked in for another 60 months (through March 2036) at the then-current fees. Given the broad non-compete (Issue 3) and the data license (Issue 2), an inadvertent auto-renewal would extend those obligations as well.

**Recommended fix:** (a) Calendar the non-renewal notice deadline immediately (December 31, 2030) and set internal reminders at 120 and 90 days before; (b) negotiate to shorten the renewal term from 60 months to 12 months; (c) add a requirement that Gekus send a written renewal reminder to Fodoux at least 120 days before the end of the then-current term.

---

### ISSUE 12 (MEDIUM): Suspension of Software Access for Non-Payment

**Where:** Agreement § 5.5.

**What it says:** If an undisputed amount remains unpaid more than 30 days after Gekus gives written notice of non-payment, Gekus may suspend Support Services. If the amount remains unpaid for a further 15 days (45 days total after notice), Gekus may "suspend Licensee's access to the Software."

**Why it matters:** A suspension of access to the Dosing Optimizer while it is in closed-loop mode controlling chemical feed could create an immediate operational and safety issue. Fodoux's operators would lose dosing recommendations and setpoint outputs. The 45-day window (30 + 15) may not be enough time to resolve a billing dispute or process a payment through Fodoux's AP system, particularly if the dispute involves a tax allocation question (Order Form § 4.7–4.8) or a milestone acceptance disagreement.

**Recommended fix:** (a) Extend the suspension notice period from 15 days to 30 days; (b) prohibit suspension of access to the Software while a good-faith dispute under Agreement § 5.4 is pending; (c) require Gekus to provide Fodoux with a transition plan (e.g., export of current setpoints, documentation of manual override procedures) at least 10 days before any suspension takes effect.

---

### ISSUE 13 (MEDIUM): Sarnia Data and OPC UA Risks Could Trigger Change Orders

**Where:** SOW § 9.1(a) and (c); Kickoff Notes §§ 6.5, 8.3; SOW § 10.

**What it says:** SOW § 9.1(a) assumes DCS platforms "support OPC UA or OPC DA communication without additional licensing from the control system vendor." SOW § 9.1(c) assumes historical data is "available in electronic form with time-stamped readings at intervals of no more than five (5) minutes." The Kickoff Notes reveal: (i) Sarnia's OPC UA server is "licensed but not yet enabled" (Kickoff Notes § 8.3); (ii) Sarnia's pre-migration historian data may be at 10-minute intervals (Kickoff Notes § 6.5).

**Why it matters:** If either assumption fails, SOW § 9.1 provides that "either party may request a change order." Gekus could use a failed assumption to expand scope, extend schedule, or increase fees. The $186,500 Implementation Fee is fixed, but change orders are billed at the Attachment A rate card (up to $315/hour for an Engagement Director). The Sarnia data issue in particular could require Gekus to develop a workaround for 10-minute-interval data, adding engineering time.

**Recommended fix:** (a) Require Gekus to confirm in writing, before the Sarnia discovery visit (April 14–16, 2026), that the 10-minute-interval archived data is sufficient for model calibration or that Gekus will accommodate it without a change order; (b) require Gekus to confirm that enabling Sarnia's OPC UA server does not require additional vendor licensing that would trigger a change order; (c) if a change order is necessary, negotiate a fixed-fee cap on Sarnia-related change orders (e.g., not to exceed $15,000).

---

### ISSUE 14 (MEDIUM): FX Risk on Canadian Site

**Where:** Order Form § 4.8.

**What it says:** The Annual Subscription Fee for all sites, including Sarnia, Ontario, is "denominated and payable in United States dollars." Canadian GST/HST is treated as a tax under Agreement § 5.6.

**Why it matters:** Fodoux's Sarnia plant operates in Canadian dollars. If the CAD weakens against the USD over the 60-month Term, the effective cost of the subscription (allocated at $103,000/year to Sarnia per Order Form § 4.2) increases in CAD terms. There is no FX collar, adjustment mechanism, or CAD-denominated option.

**Recommended fix:** This is a commercial rather than legal issue, but flag it to Fodoux's treasury function. If the FX exposure is material, consider negotiating a CAD-denominated allocation for the Sarnia site or an FX adjustment cap (e.g., fees adjust only if USD/CAD moves more than 10% from the rate on the Effective Date).

---

### ISSUE 15 (MEDIUM): Support Hours Do Not Cover 24/7 Operations for Severity 2+ Issues

**Where:** Agreement § 6.1; Agreement § 6.2.

**What it says:** Standard support is "7:00 a.m. to 7:00 p.m. U.S. Central Time on Business Days." Only Severity 1 issues (software inoperable, no workaround) receive 24/7 emergency support. Severity 2 issues (material function impaired, burdensome workaround) receive a 4-business-hour initial response—but only during standard support hours.

**Why it matters:** Fodoux's plants operate 24/7/365. If a Severity 2 issue arises at 10 p.m. on a Friday (e.g., a dosing recommendation module crashes but operators can manually enter setpoints), Fodoux will not receive an initial response until 7 a.m. Saturday at the earliest—and Saturday is not a Business Day, so the response is Monday 7 a.m. CT. That is a ~57-hour gap. For a water-treatment operation, manual dosing over a weekend is labor-intensive and increases the risk of human error.

**Recommended fix:** Negotate 24/7 support for Severity 2 issues at the Licensed Sites, or at minimum extend standard support hours to 6:00 a.m. – 10:00 p.m. CT, 7 days a week. If Gekus resists, add a service-level credit for Severity 2 responses that exceed the 4-business-hour target.

---

### ISSUE 16 (MEDIUM): Customer Listing Is Opt-Out, Not Opt-In

**Where:** Agreement § 16.11.

**What it says:** "Neither party shall issue any press release or public announcement regarding this Agreement, or use the other party's name or logo, without the other party's prior written consent, **except that Licensor may identify Licensee by name in a list of customers if Licensee has not objected in writing**."

**Why it matters:** The default is that Gekus *can* list Fodoux as a customer unless Fodoux affirmatively objects. If Fodoux does nothing, Gekus may include Fodoux's name in marketing materials, case studies, or customer lists. In the water-treatment chemicals industry, being identified as a Gekus customer could signal to Fodoux's own customers (municipalities, industrial facilities) that Fodoux is using a particular vendor's technology, which may have competitive implications.

**Recommended fix:** Send a written objection to Gekus under Agreement § 16.5 (notice to General Counsel, legal@gekusprocess.com) within the next 30 days, stating that Fodoux does not consent to being identified by name in any customer list or marketing material. This preserves Fodoux's position without requiring a contract amendment.

---

### ISSUE 17 (LOWER): Enablement Hours Lapse After 24 Months

**Where:** Side Letter § 5.1, § 5.5.

**What it says:** 120 hours of free training and enablement must be used within 24 months of the Effective Date (by March 2, 2028). Unused hours "lapse" and have "no cash value."

**Why it matters:** The implementation is not expected to be complete at all four sites until January 29, 2027 (SOW § 3.1, D-8). That leaves only ~13 months after the last Go-Live to use the 120 hours. If Fodoux experiences staff turnover, needs refresher training, or wants to train on Roadmap Enhancements (which are due as late as March 31, 2027 per Side Letter § 3.1), the clock may run out before Fodoux can use all the hours.

**Recommended fix:** Extend the lapse period to 36 months (to March 2, 2029), aligned with the expansion pricing window in Side Letter § 4.1–4.2. Alternatively, allow unused hours to be carried into the first renewal term.

---

### ISSUE 18 (LOWER): Pasadena Turnaround May Conflict with Site 2 Commissioning

**Where:** Kickoff Notes § 5.2; SOW § 3.1 (D-6 target: October 23, 2026); SOW § 3.2.

**What it says:** The Kickoff Notes record that Pasadena has "a planned turnaround in the second half of October 2026." Site 2 (Pasadena) Go-Live is targeted for October 23, 2026. The SOW allows Fodoux to change the deployment sequence by written notice at least 30 days before the scheduled start of Phase 4 at the affected site.

**Why it matters:** If the turnaround overlaps with the Site 2 commissioning window, Fodoux may need to swap Sites 2 and 3 (Sarnia) in the sequence. The 30-day notice requirement means Fodoux must decide by approximately mid-September 2026 at the latest. The action item (Kickoff Notes, Item 5) is for Fodoux to confirm turnaround dates by March 23, 2026.

**Recommended fix:** Confirm the Pasadena turnaround dates immediately (Action Item 5 is already assigned to Marcus Oyelaran, due March 23, 2026). If there is a conflict, issue the sequence-change notice under SOW § 3.2 well before the 30-day deadline. Document the decision in the project management plan (D-1).

---

### ISSUE 19 (LOWER): No Stated Price for Additional User Blocks

**Where:** Order Form § 7.5.

**What it says:** Fodoux may add users "in blocks of twenty-five (25) by written request." Gekus "shall confirm the additional Fee for each block, prorated for the remainder of the then-current Subscription Year, in a written amendment." No price is stated.

**Why it matters:** If Fodoux needs to exceed the 150-user limit (e.g., due to growth or a new shift pattern), it has no pricing certainty. Gekus could quote a premium rate. The Side Letter expansion discounts (15% for new sites, 10% for new modules) do not apply to additional users.

**Recommended fix:** Request that Gekus confirm the per-block price in writing now, so Fodoux has budget visibility. If the price is not fixed, negotiate a cap (e.g., not to exceed 1/15th of the Annual Subscription Fee per 25-user block, reflecting the pro-rata share).

---

### ISSUE 20 (LOWER): COI Delivered Late Relative to Kickoff Commitment

**Where:** Kickoff Notes § 9.6 (Action Item 1, due March 24, 2026); COI dated March 20, 2026; SOW § 8.4.

**What it says:** SOW § 8.4 requires Gekus to deliver the COI "before the first discovery visit." The first discovery visit (Cuyahoga Falls) is scheduled for March 31, 2026 (Kickoff Notes § 6.1). The COI is dated March 20, 2026, which is before the visit. The Kickoff Notes action item had a due date of March 24, 2026.

**Why it matters:** This appears to be satisfied. However, I note that the COI was addressed to Rafael Castellanos (Project Lead) with a copy to Samuel Achebe (EHS Manager), rather than to the "Vice President and General Counsel" specified in Agreement § 13.2 and in the COI's own certificate holder block (COI § 6). This is a minor administrative discrepancy but could create a records-management issue if the COI is later needed to evidence compliance.

**Recommended fix:** File the COI in the contract records under the attention line stated in the Agreement. No action required beyond internal records management.

---

## Summary Table

| Priority | Issue | Document / Section | Recommended Action |
|----------|-------|--------------------|--------------------|
| High | Overly broad environmental indemnity | SOW § 8.1 | Limit to Fodoux-caused claims; add mutual fault-based indemnity |
| High | Perpetual data license with benchmarking rights | Agreement § 7.3 | Narrow purpose; make coterminous; add de-anonymization floor |
| High | Non-compete covers all Facilities worldwide | Side Letter § 2.1 | Limit to Licensed Sites; add existing-contract carve-out |
| High | Fees accrue before Go-Live | Order Form § 3.2 | Defer subscription start to first Go-Live or pro-rate |
| High | Immediate cessation on termination | Agreement § 12.5(a) | Add 90-day post-termination use in advisory mode |
| High | Weak roadmap delay remedy | Side Letter § 3.5 | Increase credits; add termination right for chronic delay |
| High | TEO policy lacks Fodoux as additional insured | COI Part 3; Agreement § 13.2 | Require TEO additional insured endorsement |
| High | Low liability cap / no consequential damages | Agreement §§ 10.1–10.2, 11.6 | Raise cap; add super-cap for data breach; regulatory fine carve-out |
| Medium | No availability SLA (self-hosted) | Agreement § 6.3; Order Form § 6.1 | Add service-level credits for support response failures |
| Medium | Post-term deliverable use conflict | SOW § 12.1 vs. Agreement § 7.5 | Add regulatory recordkeeping carve-out in Side Letter |
| Medium | 60-month auto-renewal | Agreement § 12.2 | Calendar notice deadline; negotiate shorter renewal term |
| Medium | Software suspension for non-payment | Agreement § 5.5 | Extend notice; prohibit suspension during dispute |
| Medium | Sarnia data / OPC UA assumptions | SOW § 9.1; Kickoff Notes §§ 6.5, 8.3 | Confirm in writing before discovery; cap change-order fees |
| Medium | FX risk on Sarnia site | Order Form § 4.8 | Flag to treasury; negotiate CAD option or FX cap |
| Medium | Support hours gap for 24/7 ops | Agreement §§ 6.1–6.2 | Extend to 24/7 for Sev 2 or add credits |
| Medium | Customer listing is opt-out | Agreement § 16.11 | Send written objection now |
| Lower | Training hours lapse at 24 months | Side Letter §§ 5.1, 5.5 | Extend to 36 months |
| Lower | Pasadena turnaround vs. Site 2 schedule | Kickoff Notes § 5.2 | Confirm dates; issue sequence change if needed |
| Lower | No stated price for user blocks | Order Form § 7.5 | Request written price confirmation |
| Lower | COI attention line discrepancy | COI § 6; Agreement § 13.2 | Internal records management only |

---

## Suggested Next Steps

1. **Immediate (this week):** Send written objection to Gekus under Agreement § 16.11 regarding customer listing (Issue 16). Calendar the auto-renewal notice deadline (Issue 11). Confirm Pasadena turnaround dates (Issue 18).

2. **Before Sarnia discovery visit (April 14, 2026):** Obtain Gekus's written confirmation on the Sarnia data and OPC UA items (Issue 13). Request the TEO additional insured endorsement (Issue 7).

3. **At next quarterly business review (Side Letter § 6.3, first QBR due ~June 2026):** Raise Issues 1–8 as a package for renegotiation. Frame as "implementation-phase risk management" rather than a post-signing amendment request. The Side Letter's governance structure (Executive Sponsors, CSM) provides a natural forum.

4. **Before first Go-Live (Cuyahoga Falls, target Sept. 11, 2026):** Ensure Fodoux's internal procedures for closed-loop sign-off (noted in Kickoff Notes § 5.5) are documented and that operators are trained on manual override procedures, given the limited contractual protection if the software fails (Issues 5, 8, 15).