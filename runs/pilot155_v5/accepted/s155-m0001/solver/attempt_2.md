# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Roupan Veterinary Supply, LLC / Troubil Diagnostics, Inc. – Distribution Agreement Document Review

---

## I. CHANGE OF CONTROL: FENNICK TRANSACTION REQUIRES EXPLICIT CONSENT BEFORE CLOSING

**Where:** Distribution Agreement § 1.1 (definition of "Change of Control"), § 15.2(c), § 16.3; Roupan Letter to Troubil (Nov. 16, 2026) §§ 2, 4, 15.

**Issue.** Section 16.3 provides that "[a]ny Change of Control of Distributor shall require the prior written consent of Supplier." The defined term "Change of Control" (§ 1.1) includes "the acquisition by any person or group of persons acting in concert, directly or indirectly, of beneficial ownership of more than fifty percent (50%) of the equity or voting interests of that party." Fennick's acquisition of 100% of Roupan's membership interests (Letter § 2.1) is unambiguously a Change of Control under this definition.

Section 15.2(c) provides that a Change of Control occurring without the consent required by § 16.3 "constitutes a material breach of this Agreement that is not capable of cure," giving Troubil the right to terminate immediately.

The November 16, 2026 letter provides detailed notice of the transaction and argues that Roupan remains the same legal entity (Letter § 4.1–4.4), but it does **not** request Troubil's written consent. Section 15.2 of the letter states that "Nothing in this letter amends, modifies or waives any provision of the Agreement," which is appropriate, but the letter stops short of asking Troubil to consent.

**Why it matters.** If the transaction closes on or about January 29, 2027 (Letter § 12.1) without Troubil having granted written consent, Troubil will have an immediate, incurable termination right under § 15.2(c). Troubil could terminate the Agreement, which would: (a) end Roupan's exclusive appointment; (b) trigger the 90-day sell-off period under § 15.4(a); and (c) potentially activate the repurchase right under § 15.5 (though see Issue 7 below regarding Consumables). The loss of exclusivity and the disruption to Customer relationships would be severe.

**Recommendation.** Before closing, Roupan should send a supplemental letter to Troubil that (1) expressly requests Troubil's prior written consent to the Change of Control under § 16.3, (2) reiterates the continuity commitments in the November 16 letter, and (3) offers to enter into a consent letter or side agreement addressing any conditions Troubil may wish to impose (e.g., a covenant that Fennick will not direct Roupan to compete with Troubil's other distributors, or that key personnel will remain in place for a defined period). If Troubil withholds consent, Roupan should negotiate the terms of consent before the HSR waiting period expires to avoid a gap between closing and consent.

**Flag.** There is no document in the folder reflecting any response from Troubil to the November 16 letter. We cannot confirm whether Troubil has informally signaled consent or objection. We should request that the client confirm the status of any discussions with Troubil regarding the consent request.

---

## II. SPLIT GOVERNING LAW AND JURISDICTION: SIDE LETTER (NEW YORK) VS. DISTRIBUTION AGREEMENT (DELAWARE)

**Where:** Distribution Agreement § 20.1–20.2 (Delaware law; Delaware courts); Side Letter § 6.1–6.2 (New York law; New York County courts); Distribution Agreement § 2.4 (order of precedence: Side Letter controls over the Agreement).

**Issue.** The Side Letter selects New York law and New York County as the exclusive forum, while the Distribution Agreement selects Delaware law and Delaware courts. Under § 2.4, the Side Letter prevails in the event of a conflict. This creates a split: a claim arising under the Side Letter (e.g., a dispute over the Launch Fund, Open Opportunity handover, or Supplier's event participation obligations) is governed by New York law and must be brought in New York, while a claim arising under the Distribution Agreement (e.g., a dispute over the Minimum Purchase Commitment, warranty, or termination) is governed by Delaware law and must be brought in Delaware.

**Why it matters.** If a dispute implicates both documents—for example, if Troubil terminates the Agreement under § 15.2(c) (a Change of Control issue under the Agreement) and Roupan countersues for loss of the Launch Fund (a Side Letter claim)—the parties could end up litigating in two forums under two different substantive laws. New York and Delaware differ on issues such as the enforceability of forum-selection clauses, the scope of consequential damages waivers, and the interpretation of "material breach." This increases cost, creates procedural complexity, and introduces the risk of inconsistent outcomes.

**Recommendation.** Negotiate an amendment to Side Letter § 6 to conform the governing law and jurisdiction to Delaware, consistent with the Distribution Agreement. If Troubil resists (it is a New York corporation and may prefer home-court advantage), at minimum the Side Letter should include a provision stating that, in the event of a conflict between the Side Letter's forum clause and the Agreement's forum clause, the Agreement's forum clause controls, or that the parties may consolidate related actions in a single forum by agreement.

**Flag.** This is a pre-existing drafting issue, not one created by the Fennick transaction. However, the transaction increases the likelihood of a dispute (see Issue 1), making the split forum more practically significant now than at the time the Side Letter was signed.

---

## III. ONE-WAY, STRICT LIABILITY DATA BREACH INDEMNITY (UNCAPPED)

**Where:** Data Processing Addendum § 9.2; Distribution Agreement § 12 (incorporation), § 13.3 (carve-out from liability cap).

**Issue.** DPA § 9.2 provides:

> "Distributor shall defend, indemnify and hold harmless Supplier and its officers, directors, employees and agents from and against all Losses arising from any Personal Data Breach affecting Supplier Personal Data in Distributor's possession or control, including Supplier Personal Data in the possession or control of any Subprocessor of Distributor, **whether or not the Personal Data Breach was caused by any act or omission of Distributor or Distributor Personnel**."

The final sentence of § 9.2 states: "Distributor's obligations under this Section 9.2 shall form part of Section 12 of the Agreement." Because § 13.3 carves indemnification obligations under § 12 out of both the consequential damages exclusion (§ 13.1) and the liability cap (§ 13.2), Roupan's exposure under this indemnity is **uncapped** and extends to **consequential** losses, including regulatory fines, notification costs, forensic investigation, credit monitoring, and third-party settlements.

There is no reciprocal indemnity from Troubil to Roupan for breaches of Distributor Personal Data.

**Why it matters.** This is a strict liability standard. If a breach occurs in a Subprocessor's systems, or if Troubil's own portal or remote connectivity functions introduce a vulnerability that results in a breach of Supplier Personal Data sitting in Roupan's environment, Roupan would still be indemnifying Troubil. The scope of "Supplier Personal Data" (DPA § 2) is broad: it includes product registration data, warranty data, Complaint and Adverse Event data, Field Action data, and Instrument Data containing client, patient or operator identifiers that Roupan accesses during installation or service. Given that Roupan's field technicians connect to Products at Customer sites and may export Instrument Data (DPA § 4.3), the volume of Supplier Personal Data in Roupan's possession or control is substantial.

The Fennick transaction increases this risk: Letter § 9.3 states that any later system integration with Fennick's platforms will be planned to maintain DPA compliance, but the integration itself creates new attack vectors. If a Fennick-related system change causes a breach of Supplier Personal Data in Roupan's environment, the strict liability standard means Roupan is still on the hook.

**Recommendation.** Negotiate an amendment to DPA § 9.2 to: (1) limit the indemnity to breaches caused by the negligence, willful misconduct, or failure to implement the Security Measures in Annex B of Roupan or its Subprocessors (i.e., move from strict liability to a fault-based standard); (2) add a reciprocal indemnity from Troubil for breaches of Distributor Personal Data caused by Troubil or its Subprocessors; and (3) clarify that the indemnity does not apply to the extent the breach is caused by Troubil's systems, instructions, or failure to maintain its own Security Measures under DPA § 5.2. If Troubil will not agree to a fault-based standard, at minimum seek to cap the indemnity at a multiple of the annual contract value or to exclude regulatory fines that are not attributable to Roupan's conduct.

---

## IV. 24/7/365 SEVERITY 1 RESPONSE OBLIGATION

**Where:** Service Level Schedule § 5.3 (response periods table), § 5.1(c) (after-hours voicemail and on-call paging), § 11.3 (95% performance target for Severity 1), § 11.5 (consequences of missed targets).

**Issue.** For Severity 1 Support Requests (Product inoperable, erroneous results, or possible safety risk), Roupan must:
- Acknowledge within **30 minutes**;
- Provide First Response within **1 hour**, "including outside Distributor Support Hours" (i.e., 24/7/365);
- Make an on-site visit the **next Business Day**; and
- Escalate to Troubil if not resolved within **4 hours** after First Response.

Distributor Support Hours are 7:30 a.m.–7:00 p.m. ET on Business Days and 8:00 a.m.–12:00 p.m. ET on Saturdays (SLS § 2). The Severity 1 obligation expressly extends beyond these hours. Roupan must maintain an on-call technician who is paged for Severity 1 events outside Support Hours (§ 5.1(c)).

The performance target is 95% compliance over each calendar quarter (§ 11.3). Missing the target in two consecutive quarters permits either party to refer the matter to senior executives under § 20.3 of the Agreement (§ 11.5).

**Why it matters.** This is a significant operational burden for a five-state territory distributor. The 30-minute acknowledgment and 1-hour First Response requirements for Severity 1 events that occur at 3:00 a.m. on a Sunday demand a true on-call rotation with immediate availability. The 95% target means Roupan can miss approximately 5% of Severity 1 events per quarter without triggering the § 11.5 escalation, but in a growing installed base, even a small percentage represents multiple missed events. Chronic failure could be characterized as a material breach under § 15.1(a) of the Agreement, giving Troubil a termination right (subject to the 30-day cure period).

The Fennick transaction is relevant here: Letter § 7.4 states that Fennick "may make additional technical service resources from its broader portfolio available to support Roupan" as subcontractors under § 16.4 of the Agreement. If Roupan relies on Fennick-affiliated personnel to meet the 24/7 Severity 1 obligation, those personnel must be Certified Installers (SLS § 3.3; SOW § 7.6) and bound by the DPA's confidentiality and security requirements.

**Recommendation.** (1) Confirm that Roupan's current on-call rotation can realistically meet the 30-minute/1-hour Severity 1 standard 24/7/365 across five states. If not, document the gap and either (a) add headcount before the Fennick closing (when Fennick resources become available) or (b) negotiate a revised Severity 1 response period for after-hours events (e.g., 2 hours instead of 1 hour) in the next periodic review under SLS § 13.2. (2) If Fennick-affiliated subcontractors will be used, ensure they complete the Installer Certification Program (SOW § 7.6) and are bound by written data protection obligations consistent with the DPA (DPA § 6.1). (3) Track Severity 1 performance monthly (not just quarterly) to identify trends before they become a two-consecutive-quarter problem.

---

## V. FIVE-YEAR RENEWAL TERMS WITH A 15-DAY EXIT WINDOW

**Where:** Distribution Agreement § 3.1 (Initial Term: 3 years), § 3.2 (Renewal: successive 5-year terms), § 3.3 (terms during renewal).

**Issue.** The Initial Term runs from April 1, 2025 to March 31, 2028. Upon expiration, the Agreement automatically renews for successive **five (5) year** terms unless either party gives written notice of non-renewal during the **fifteen (15) day period ending one hundred twenty (120) days** before the expiration of the then-current term.

For the Initial Term, 120 days before March 31, 2028 is approximately December 1, 2027. The 15-day notice window is therefore approximately **November 17, 2027 to December 1, 2027**. If Roupan misses that window, it is locked in for five years until March 31, 2033, and the next exit window would be approximately November 17 to December 1, 2032.

**Why it matters.** A five-year auto-renewal with a two-week exit window is a significant commitment. In the veterinary diagnostics market, product lines evolve rapidly (new analyzers, new test menus, regulatory changes). If Troubil's product portfolio stagnates or if Roupan's business needs change (e.g., Fennick decides to consolidate distribution functions), Roupan would be locked in for five years with no exit right short of proving material breach. The MPC escalates during the Initial Term (60 → 85 → 110 units) and, under § 8.3, carries into each Renewal Term at the final Contract Year level unless the parties agree otherwise. So a 2028–2033 Renewal Term would start with a 110-unit MPC.

**Recommendation.** (1) Calendar the non-renewal notice window (November 17 – December 1, 2027) now and assign internal ownership. Set a reminder for no later than October 2027 to begin the decision process. (2) In the context of negotiating the Change of Control consent (Issue 1), consider whether to request, as a condition of consent, that Troubil agree to a mutual right to terminate for convenience on 12 months' notice at the end of the Initial Term, in lieu of the 5-year auto-renewal. (3) At minimum, negotiate a provision that the MPC for any Renewal Term shall not exceed the final Contract Year MPC of the preceding term by more than a stated percentage (e.g., 10%) without Roupan's written agreement.

---

## VI. MINIMUM PURCHASE COMMITMENT: STEEP ESCALATION AND LOSS OF EXCLUSIVITY

**Where:** Order Form § 4.1 (MPC schedule); Distribution Agreement § 8.1–8.4 (MPC mechanics and consequences).

**Issue.** The MPC escalates from 60 units (Contract Year 1: April 2025–March 2026) to 85 units (Contract Year 2) to 110 units (Contract Year 3). That is a 42% increase from Year 1 to Year 2 and a further 29% increase from Year 2 to Year 3.

Under § 8.2, if Roupan fails to meet the MPC in **two consecutive** Contract Years, Troubil may, "as its sole remedy," convert Roupan's appointment from exclusive to non-exclusive for the remainder of the Term. Loss of exclusivity would permit Troubil to sell directly to veterinary practices in the Territory or to appoint competing distributors, undermining Roupan's investment in territory-specific infrastructure, Customer relationships, and trained personnel.

Section 8.4 provides pro rata relief for Supplier supply failures, recalls, and force majeure suspensions, but not for general market softness, Customer loss, or competitive displacement.

**Why it matters.** The 60-unit Year 1 commitment is approximately 20 units per month across five states. If the ClinaVet line underperforms relative to Troubil's projections (the launch meeting notes reference a "stretch goal" tracked separately, suggesting internal uncertainty about demand), Roupan could miss the MPC in Year 1 and Year 2, triggering the non-exclusivity remedy. The consequence is disproportionate: a commercial underperformance results in the loss of the exclusive territory, which is the core economic value of the distribution arrangement.

The Fennick transaction could cut both ways: Fennick's stated intention to "invest in Roupan's sales, technical service and logistics capabilities" (Letter § 3.3) and its expectation of "additional headcount for Roupan's diagnostics team during 2027" (Letter § 5.3) should help Roupan meet or exceed the MPC. But if the integration takes time, there is a risk of a near-term dip in sales velocity.

**Recommendation.** (1) Track monthly cumulative purchases against the MPC threshold (the electronic ordering portal shows cumulative counts under Order Form § 10.2). If Roupan is on pace to miss the MPC by more than 10 units at the 9-month mark of a Contract Year, engage Troubil early to discuss the § 8.2 meeting and a "plan to address" the shortfall. (2) In the consent negotiation (Issue 1), consider requesting that Troubil agree the MPC for Contract Years 2 and 3 shall be subject to a mutual adjustment mechanism tied to actual market penetration data, rather than fixed units. (3) Ensure that the § 8.4 relief is properly documented: if Troubil has any supply delays, recalls, or force majeure events, Roupan should promptly request written confirmation of the pro rata reduction (Order Form § 4.3 requires Troubil to confirm any reduction in writing within 30 days after the end of the Contract Year).

---

## VII. REPURCHASE RIGHT DOES NOT COVER CONSUMABLES

**Where:** Distribution Agreement § 15.5 (repurchase of "Products"); § 1.1 (definition of "Products" = items listed under "Products" in the Order Form, i.e., CV7-100 and CVHX-200 only); Order Form § 3.1 (Consumables defined separately); Order Form § 6.4 ("Consumables are not returnable except under Section 9.2 of the Agreement or the Quality Agreement").

**Issue.** Upon expiration or termination (other than for Roupan's material breach or non-payment), § 15.5 gives Roupan the right to elect that Troubil repurchase "all saleable Products in Distributor's inventory, in their original unopened packaging and within their remaining shelf life or warranty period, at the price paid by Distributor, plus return freight." The defined term "Products" covers only the CV7-100 and CVHX-200 analyzers. **Consumables** (reagent rotors) are a separately defined category in the Order Form and are expressly non-returnable under § 6.4.

**Why it matters.** Consumables are a significant portion of Roupan's inventory value. The Order Form lists six Consumables part numbers at prices ranging from $119 to $174 per box, with a minimum order quantity of 10 boxes per line (§ 3.5). The insurance certificate shows a stock limit of $18.5 million at the New Castle warehouse (Certificate § 7.1), which includes both Products and Consumables. If the Agreement is terminated (whether by Troubil under § 15.2(c) for the Change of Control issue, or by mutual expiration), Roupan would be left holding a potentially large inventory of temperature-sensitive Consumables with limited shelf life (Supplier delivers with at least 9 months' remaining shelf life under Order Form § 3.3) and no contractual right to return them to Troubil.

**Recommendation.** (1) In the consent negotiation (Issue 1), request that Troubil agree to a Consumables buy-back provision: upon any termination, Troubil shall repurchase saleable Consumables in Roupan's inventory (in unopened, undamaged condition with at least 6 months' remaining shelf life) at 50% of the price paid, to be exercised within 90 days after termination. (2) As a risk-mitigation measure in the ordinary course, avoid over-ordering Consumables in the 90 days before any anticipated termination date. (3) Confirm that the spoilage insurance coverage ($750,000 per the Certificate, § 7.2.3) is adequate for the current Consumables inventory value.

---

## VIII. LAUNCH FUND: TIGHT CLAIM WINDOW AND EXPIRATION

**Where:** Side Letter § 2.1 ($75,000 Launch Fund), § 2.2 (approved purposes), § 2.6 (claims procedure), § 2.7 (expiration).

**Issue.** The Launch Fund is a one-time $75,000 contribution available only for expenses incurred during the Launch Period (October 1, 2025 – March 31, 2026). Claims must be submitted within 60 days after the expense is incurred **and** in any event no later than **May 31, 2026** (§ 2.6). Unused funds expire on May 31, 2026 and "are not payable to Distributor in cash or credit" (§ 2.7).

**Why it matters.** For expenses incurred in late March 2026, the 60-day claim window and the May 31, 2026 hard stop are essentially the same date. If Roupan holds a Launch Event on March 25, 2026, it has until approximately May 24 to gather all third-party invoices, prepare the claim, and submit it. Any administrative delay risks losing the funds. Additionally, the Launch Fund is "in addition to" the marketing development funds under Order Form § 8.4 (Side Letter § 2.1), but the two programs have different claim windows (60 days for the Launch Fund vs. 90 days for MDF) and different expiration rules (hard stop May 31, 2026 vs. 12 months after accrual). Confusing the two could result in missed claims.

**Recommendation.** (1) Confirm with the client whether all Launch Fund claims have been submitted by May 31, 2026. If the Launch Period has already ended (it ended March 31, 2026), this is a retrospective check. (2) If any claims were submitted but not yet resolved, confirm that Troubil has paid or declined them within the 30-day period required by § 2.6. (3) For the marketing development funds under Order Form § 8.4, ensure that the 90-day claim window and 12-month expiration are tracked separately and that no Launch Fund expenses are double-claimed (Side Letter § 2.3(e) expressly excludes expenses reimbursed from MDF).

**Flag.** There is no document in the folder confirming that the Launch Plan was submitted (Side Letter § 2.4 required it within 15 Business Days of September 15, 2025, i.e., by approximately September 30, 2025) or that it was approved. We should confirm with the client.

---

## IX. SUPPLIER SLA: NO DIRECT REMEDY FOR TROUBIL'S MISSED RESPONSE TIMES

**Where:** Service Level Schedule § 7.2 (Supplier second-line response periods), § 11.3 (95% performance target), § 11.5 (consequence: referral to senior executives after two consecutive missed quarters).

**Issue.** The Service Level Schedule imposes detailed response obligations on both parties. For Troubil's second-line support, Severity 1 Escalations require acknowledgment within 30 minutes, First Response within 2 hours (24/7), status updates every 4 hours, and a Target Restoration Period of 2 Business Days (§ 7.2). However, the only consequence for Troubil missing these targets is: (a) a written improvement plan if the same target is missed in two consecutive quarters (§ 11.5), and (b) referral to senior executives under § 20.3 of the Agreement. There are no service credits, no liquidated damages, no termination right, and no price adjustment tied to Supplier SLA performance.

**Why it matters.** Roupan is the Customer-facing party. If Troubil misses a Severity 1 Target Restoration Period, the Customer experiences the downtime, but Roupan bears the reputational risk and the obligation to provide daily Customer updates (SLS § 5.5). Roupan has no contractual lever to compel faster resolution or to be compensated for the additional support burden. In contrast, Roupan's own SLA misses carry the same limited consequence (improvement plan + executive referral), but Roupan also faces the indirect risk that chronic SLA failure could be characterized as a material breach of § 4.10 of the Agreement (Distributor's obligation to provide first-line support "in accordance with the Service Level Schedule"), giving Troubil a termination right under § 15.1(a).

**Recommendation.** (1) Negotiate a service credit mechanism: if Troubil misses the Severity 1 or Severity 2 Target Restoration Period, Troubil shall credit Roupan $X per hour of delay (capped at a stated amount per event) against future invoices. (2) Add a provision that if Troubil misses the same SLA target in three consecutive quarters (rather than two), Roupan may terminate the affected Product line without penalty and without triggering the MPC shortfall remedy. (3) In the interim, document every Troubil SLA miss in the quarterly support reports (SLS § 11.2 requires Troubil to provide its own support report) and raise the pattern at the quarterly business review (Order Form § 10.3) to build a record.

---

## X. CONSUMABLES TEMPERATURE CONTROL: 2-HOUR RELOCATION CONTINGENCY AND SPOILAGE RISK

**Where:** Quality Agreement § 5.3 (storage requirements), § 5.6 (Temperature Excursion procedure); Order Form § 3.4 (shipping/storage conditions); Certificate of Insurance § 7.2.3 (spoilage limits).

**Issue.** Roupan must store Consumables at 2°C to 8°C in a refrigerated area equipped with: (a) continuous temperature monitoring at intervals of no more than 15 minutes; (b) an alarm that alerts responsible personnel of any excursion, "including outside business hours"; and (c) "a backup power source, or by a documented contingency plan to relocate Consumables to qualified storage within two (2) hours after a power failure" (QA § 5.3(c)).

If a Temperature Excursion occurs at Roupan's facilities due to Roupan's failure to comply with § 5, the affected Consumables are Nonconforming Items (QA § 5.6, last sentence) and are subject to Troubil's disposition (release, return, or destroy). Consumables are non-returnable under Order Form § 6.4 except under warranty or the Quality Agreement.

The insurance certificate shows spoilage coverage of $750,000 for refrigeration breakdown and $750,000 for power outage (Certificate § 7.2.3), with a $5,000 deductible. The stock limit at the New Castle warehouse is $18.5 million (Certificate § 7.1).

**Why it matters.** A power failure at the New Castle warehouse during a winter storm (the Mid-Atlantic region is susceptible to ice storms and extended outages) could trigger the 2-hour relocation requirement. If Roupan's backup generator fails or is insufficient, and the 2-hour window is missed, the entire Consumables inventory could be declared Nonconforming. The $750,000 spoilage limit may not cover the full value of the Consumables inventory. Additionally, the alarm must function "outside business hours" (QA § 5.3(b)), which requires a 24/7 monitoring solution (e.g., a cellular-based alarm that pages a responsible person).

**Recommendation.** (1) Confirm that the New Castle warehouse has a tested backup generator with sufficient fuel capacity to maintain 2°C–8°C for at least 2 hours (and preferably longer) during a power failure. The insurance certificate references a "backup generator" in the equipment breakdown extension (Certificate § 7.2.3), which suggests one is in place, but we should confirm its capacity and last test date. (2) Confirm that the temperature monitoring alarm system has a 24/7 notification path (e.g., cellular paging to a designated on-call person). (3) Review the documented contingency plan for relocating Consumables within 2 hours: identify the "qualified storage" destination (e.g., a secondary refrigerated unit at the Wilmington office or a pre-arranged third-party cold storage facility) and confirm that the logistics (vehicle, labor, time) are realistic. (4) Assess whether the $750,000 spoilage limit is adequate for the current Consumables inventory value. If the inventory value exceeds $750,000, consider increasing the spoilage sub-limit.

**Flag.** We do not have Roupan's warehouse SOPs, the temperature monitoring system specifications, or the backup generator maintenance records in the folder. These should be obtained to confirm compliance with QA § 5.3.

---

## XI. DPA: SUPPLIER CONTROLS BREACH NOTIFICATIONS – POTENTIAL CONFLICT WITH STATE LAW

**Where:** Data Processing Addendum § 7.4; Distribution Agreement § 18.1.

**Issue.** DPA § 7.4 provides that "Supplier shall determine whether and how notification of a Personal Data Breach affecting Supplier Personal Data is given to affected individuals, governmental authorities, Customers or other persons, and shall control the content of those notifications. Distributor shall not make any such notification concerning Supplier Personal Data without Supplier's prior written approval, **except where Data Protection Laws require Distributor to notify directly**."

**Why it matters.** Several states in the Territory (and states where data subjects may reside) have data breach notification laws with specific deadlines (e.g., Maryland requires notification "as soon as practicable" and no later than 45 days; Virginia requires notification within 45 days). If a breach occurs and Troubil delays its approval of notification content, Roupan could be in violation of state law if it waits for Troubil's approval. The exception for cases where "Data Protection Laws require Distributor to notify directly" helps, but it creates a difficult judgment call: Roupan must determine unilaterally whether the law "requires" it to notify, or whether it can wait for Troubil's approval. If Roupan notifies without Troubil's approval and Troubil later objects, a dispute arises about whether Roupan acted within the exception.

**Recommendation.** (1) Negotiate a deemed-approval provision: if Troubil does not respond to Roupan's proposed notification content within 5 Business Days, the notification is deemed approved. (2) Clarify that the exception in § 7.4 applies not only where the law requires Roupan to notify, but also where the law imposes a deadline that Troubil's approval process would cause Roupan to miss. (3) Develop an internal protocol: if a Personal Data Breach is discovered, Roupan's Privacy Contact should immediately assess the applicable state notification deadlines and, if the deadline is less than 10 Business Days away, notify Troubil with a proposed notification and a request for urgent approval, documenting the request and any delay.

---

## XII. QUALITY AGREEMENT: MOCK RECALL OBLIGATION AND RECORD RETENTION

**Where:** Quality Agreement § 9.4 (mock recall), § 10.2 (retention periods), § 10.4 (records after termination).

**Issue.** Roupan must conduct a mock recall exercise at least once per Contract Year (QA § 9.4), demonstrating that it can identify all Customers and inventory locations for a selected serial or lot number within **one (1) Business Day**. Results must be reported to Troubil within 10 Business Days.

Record retention requirements are extensive: for Products, at least 7 years after shipment to the Customer (or the expected service life, if longer); for Consumables, at least 2 years after the lot expiration date (QA § 10.2). These obligations survive termination (QA § 10.4, § 13.1).

**Why it matters.** The 1-Business-Day mock recall requirement is operationally demanding. It requires Roupan's traceability system to be capable of instantly identifying every Customer site that received a specific serial or lot number, across five states, including demonstration placements and evaluation units. If the mock recall reveals gaps (e.g., a Customer site that moved, a demonstration unit that was not properly recorded), Troubil can require corrective action under QA § 12.3, and the failure could be cited as evidence of non-compliance in a real recall or in a dispute.

The 7-year retention obligation for Products means Roupan must maintain records for the entire expected service life of the analyzers plus potentially longer. Given that the Agreement may run for 3 + 5 + 5 = 13 years (or longer), and the records must survive termination, Roupan's records management system must be designed for long-term retention.

**Recommendation.** (1) Schedule the next mock recall (if not already done for the current Contract Year) and document the results. If the exercise reveals any gap in traceability, remediate before Troubil's next audit (QA § 12.1). (2) Confirm that Roupan's electronic records system (referenced in QA § 10.1: "records in an electronic system that allows search by serial number, lot number and Customer") is capable of the 1-Business-Day retrieval and that it has a data preservation plan for the 7-year+ retention period. (3) Ensure that the mock recall includes demonstration units and evaluation placements, as QA § 10.1 expressly requires traceability records for those.

---

## XIII. SIDE LETTER: OPEN OPPORTUNITY DATA AND CONFIDENTIALITY

**Where:** Side Letter § 4.1–4.4; Distribution Agreement § 14.3 (confidentiality obligations), § 18.2 (Customer data ownership).

**Issue.** Side Letter § 4.4 provides that the Open Opportunity report "contains Personal Data" and that "Upon handover, the information in the report concerning each prospective Customer becomes part of Distributor's Customer lists for purposes of Section 18.2 of the Agreement." Section 18.2 provides that "Distributor owns its Customer lists and Customer purchasing data generated in Distributor's business."

However, Side Letter § 7.3 states that "The terms of this Side Letter are Confidential Information of each party under Section 14 of the Agreement."

**Why it matters.** There is a tension: the Open Opportunity data becomes Roupan's Customer list (owned by Roupan under § 18.2), but the Side Letter's terms (including the fact that the data was handed over and the conditions of the handover) are mutual Confidential Information. If the Fennick transaction closes and Fennick seeks to integrate Roupan's data systems, the Open Opportunity data (now part of Roupan's Customer lists) would be subject to Roupan's data protection obligations under the DPA as Supplier Personal Data (to the extent it was collected by Roupan on Troubil's behalf in connection with the Agreement) and as Distributor Personal Data (to the extent it is now Roupan's own Customer list). The dual characterization could create compliance complexity.

Additionally, Letter § 9.4 states that Roupan "will not share Troubil's Confidential Information with Fennick or its other portfolio companies except as permitted by Section 14.3 of the Agreement." Section 14.3 permits disclosure to "employees, officers, professional advisers and permitted subcontractors who need to know it." Fennick, as Roupan's parent, is not expressly included in this list. If Fennick's integration team needs access to the Open Opportunity data (now part of Roupan's Customer lists) for system migration purposes, the question arises whether Fennick personnel are "permitted subcontractors" or whether the disclosure requires Troubil's consent.

**Recommendation.** (1) In the consent negotiation (Issue 1), address the data question: request that Troubil confirm in the consent letter that, post-closing, Fennick personnel involved in system integration may access Roupan's Customer lists (including the former Open Opportunity data) as "permitted subcontractors" under § 14.3, subject to the DPA's Subprocessor requirements (DPA § 6.1). (2) Ensure that any Fennick personnel who access the data are bound by written confidentiality and data protection obligations no less protective than the DPA. (3) Provide Troubil with at least 30 days' prior notice before engaging Fennick as a Subprocessor (DPA § 6.2).

---

## XIV. CERTIFICATE OF INSURANCE: COMPLIANCE CONFIRMED, BUT NOTE PROPERTY-OF-OTHERS LIMIT

**Where:** Certificate of Insurance §§ 4, 5.3, 7.1, 7.4; Distribution Agreement § 17.2.

**Issue.** The renewal certificate (dated March 27, 2026, for policy periods beginning April 1, 2026) confirms that Roupan's insurance is compliant with § 17.2 of the Agreement:

| Requirement (§ 17.2) | Certificate Coverage | Status |
|---|---|---|
| (a) CGL ≥ $1M per occurrence / $2M aggregate | $1M per occurrence / $2M general aggregate / $2M products-completed ops | ✓ Compliant |
| (b) Auto ≥ $1M CSL | $1M CSL, any auto | ✓ Compliant |
| (c) WC statutory / EL ≥ $1M | Statutory WC (5 states) / $1M EL | ✓ Compliant |
| (d) Property at full replacement value | $18.5M stock + $2.5M property of others, replacement cost | ✓ Compliant |
| Insurer rating ≥ A- VII | All insurers A- or better, FSC IX or larger | ✓ Compliant |

However, the "personal property of others" limit (which covers Troubil's demonstration units in Roupan's care, custody or control) is **$2,500,000** (Certificate § 7.1). The five CV7-100 units ($14,250 each = $71,250) and five CVHX-200 units ($11,800 each = $59,000) have a combined replacement value of approximately **$130,250**. The $2.5 million limit is more than adequate for the demo units.

**Why it matters.** This is a confirmatory item. The insurance is in order. However, the $25,000 property deductible (Certificate § 4.5) means that any loss to the demo units below $25,000 would be Roupan's responsibility. Given that a single CV7-100 costs $14,250, a loss of one unit would fall entirely within the deductible. Roupan should be aware that it bears the first $25,000 of any property loss, including to Troubil's demo units.

**Recommendation.** No action required on the insurance itself. Note for the file that the certificate is current and compliant. The next renewal certificate is expected by approximately April 30, 2027 (Certificate, Addendum B.3). Calendar this for delivery to Troubil under § 17.3.

---

## XV. ITEMS REQUIRING CLIENT CONFIRMATION (CANNOT RESOLVE FROM DOCUMENTS ALONE)

| # | Item | Why Needed |
|---|---|---|
| 1 | Has Troubil responded to the November 16, 2026 letter? Has consent been requested or granted? | Determines urgency of Issue 1 |
| 2 | Was the Launch Plan submitted by September 30, 2025 and approved by Troubil? | Side Letter § 2.4 compliance |
| 3 | Have all Launch Fund claims been submitted by May 31, 2026? Were they paid or declined? | Side Letter § 2.6–2.7; potential loss of $75,000 |
| 4 | What is Roupan's current Consumables inventory value at the New Castle warehouse? | Assess adequacy of $750,000 spoilage limit (Issue 10) |
| 5 | Does the New Castle warehouse have a tested backup generator with sufficient runtime? What is the documented 2-hour relocation contingency plan? | QA § 5.3(c) compliance |
| 6 | Has the mock recall for the current Contract Year been conducted? What were the results? | QA § 9.4 compliance |
| 7 | What is Roupan's current Severity 1 SLA compliance rate for the last two quarters? | SLS § 11.3–11.5; risk of material breach characterization |
| 8 | Are there any open Troubil SLA misses that Roupan has documented? | Issue 9; leverage for negotiation |
| 9 | Has any Fennick personnel been given access to Roupan's systems or data? | DPA § 6.2 (30-day Subprocessor notice); § 14.3 (confidentiality) |
| 10 | What is Roupan's current cumulative purchase count for Contract Year 3 (April 2027–March 2028)? | MPC compliance tracking (Issue 6) |

---

## SUMMARY OF PRIORITY ACTIONS

| Priority | Action | Deadline / Timing |
|---|---|---|
| **1 – Urgent** | Send supplemental letter to Troubil expressly requesting written consent to the Change of Control under § 16.3 | Before January 29, 2027 (expected closing) |
| **2 – Urgent** | Confirm Launch Fund claims were submitted and resolved | Immediate (window closed May 31, 2026) |
| **3 – High** | Negotiate DPA § 9.2 amendment (fault-based standard, reciprocity, or cap) | Before Fennick closing (increased risk profile) |
| **4 – High** | Confirm backup generator capacity and 2-hour relocation plan at New Castle warehouse | Before next winter season |
| **5 – Medium** | Calendar the non-renewal notice window (Nov 17 – Dec 1, 2027) | Now |
| **6 – Medium** | Negotiate Side Letter § 6 governing law / jurisdiction conformity | In connection with consent negotiation |
| **7 – Medium** | Track monthly MPC progress; engage Troubil early if on pace to miss | Ongoing; check at 9-month mark of each Contract Year |
| **8 – Low** | Schedule next mock recall if not yet done for current Contract Year | Per QA § 9.4 (at least once per Contract Year) |
| **9 – Low** | Calendar next insurance certificate renewal for delivery to Troubil | By ~April 30, 2027 |