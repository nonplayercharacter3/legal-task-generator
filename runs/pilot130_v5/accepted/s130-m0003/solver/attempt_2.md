# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Gubaisk Industrial Group, Inc. – Post-Closing Issues Under the Frostline Stock Sale Documents

---

## I. CRITICAL: Probable Missed Deadline to Object to the Closing Statement

**Where:** Stock Purchase Agreement § 2.4(b); Seller Board Consent §§ 1.5, 1.6, 2.1–2.3.

**Facts.** Under SPA § 2.4(a), Buyer was required to deliver the Closing Statement within 90 days after the Closing Date (August 14, 2026). The Board Consent recites that Gubaisk received the Closing Statement on **October 2, 2026** (Board Consent § 1.5). SPA § 2.4(b) then gives Seller **forty-five (45) days** after delivery to serve a Notice of Objection. Forty-five days from October 2, 2026 is **November 16, 2026**.

The Unanimous Written Consent of the Board authorizing the Notice of Objection is dated **November 24, 2026**—eight days after the deadline expired. The Consent directs the Authorized Officers to "prepare, execute and deliver" the Notice (Board Consent § 2.2), but it does not recite that the Notice was in fact delivered before November 16. The Management Memorandum on which the Board relied is dated November 20, 2026 (Board Consent § 1.7), also after the deadline.

**Why it matters.** SPA § 2.4(b) provides that "[i]f Seller does not deliver a Notice of Objection within that period, the Closing Statement and each calculation in it, including the calculation of Net Working Capital, shall be **final and binding** on the parties." Buyer's Closing Statement reflects a Net Working Capital figure that, if accepted, reduces the Purchase Price by **$3,450,000** (Board Consent § 1.6) and requires Gubaisk to wire that amount to Buyer under SPA § 2.4(e). If the deadline was missed, Gubaisk has lost its contractual right to contest the calculation and is obligated to pay the shortfall within five Business Days of the Final Purchase Price being "determined"—which, under the plain language, occurred by operation of the missed deadline.

**Recommendation.**

1. **Immediately confirm** whether a Notice of Objection was in fact delivered to Buyer on or before November 16, 2026. Check the General Counsel's sending records, email logs and courier receipts. The Board Consent § 2.3 requires the officers to "retain evidence of delivery in the Corporation's records."
2. If no Notice was delivered, assess whether there is a basis to argue the deadline should be tolled or excused (e.g., Buyer's failure to provide adequate access to working papers under § 2.4(b), which obligates Buyer to give "reasonable access during normal business hours to the books, records, working papers and personnel of the Company used in preparing the Closing Statement" *during the objection period*). If Buyer did not provide timely or adequate access, Gubaisk may have an argument that the 45-day period should be equitably extended or that Buyer waived strict compliance.
3. If no viable equitable argument exists, evaluate the cost-benefit of paying the $3,450,000 versus litigating the deadline issue. Note that SPA § 11.6(b) commits the parties to exclusive jurisdiction in New York County courts, and § 11.6(c) waives jury trial.
4. In any event, the Board Consent § 2.4 reserves the right to "supplement the supporting documentation," which suggests the officers may have already delivered a Notice before the Board formally authorized it. Confirm the actual sequence of events.

---

## II. Unlimited IP Indemnification in the IP Assignment Agreement

**Where:** IP Assignment Agreement § 5.2; compare SPA § 9.5(a)–(b).

**Issue.** Section 5.2 of the IP Assignment Agreement requires Gubaisk (as Assignor) to indemnify the Company, Buyer and their Affiliates against all Losses from third-party claims that the Assigned IP (the FrostCore firmware, the four issued/pending U.S. patents, the EPO patent and the PCT application) infringes or misappropriates another party's intellectual property. The section expressly states: **"Assignor's obligations under this Section 5.2 are not subject to any deductible, cap or time limitation."**

This stands in stark contrast to the SPA's indemnification framework, which caps Seller's liability at $18,600,000 (10% of the Purchase Price) for non-fundamental representations, imposes a $1,860,000 deductible, and limits survival to 18 months (SPA §§ 9.1(a), 9.5(a)–(b)). The IP indemnity has none of those protections.

**Why it matters.** Gubaisk has assigned the core technology of the Business (CDU controller firmware, RDX fan array control, FrostLink communications stack, and the rear-door heat exchanger patent family) and now carries **unlimited, perpetual** exposure for any IP infringement claim arising from that technology. A single successful patent infringement claim by a third party against the Company could expose Gubaisk to uncapped damages, including lost profits of the Company and its customers. The open-source components listed in IP Assignment Schedule 1, Part A (FreeRTOS, lwIP, Mbed TLS, libmodbus) introduce additional risk if any license compliance issue arises.

**Recommendation.**

1. Conduct an immediate open-source license compliance audit of the Assigned Firmware, with particular attention to the LGPL 2.1 component (libmodbus). Although the schedule states it is "used only in internal test tools, not distributed," confirm this is accurate as of the Effective Date.
2. Assess whether the SPA § 11.9 order of precedence (SPA terms prevail over Ancillary Agreements, except the Escrow Agreement governs escrow matters) provides any argument that the SPA's indemnity cap should apply to the IP indemnity. The argument is weak because § 5.2 is a freestanding indemnity in a separate agreement, not a representation under SPA Article IV, but it is worth preserving.
3. Evaluate whether Gubaisk's D&O or technology E&O insurance policies cover this exposure. The SPA § 9.5(f) insurance offset applies only to SPA indemnification claims, not to the IP Assignment Agreement indemnity.
4. If the NWC dispute is resolved favorably or settled, consider whether Gubaisk has leverage to negotiate a cap or survival period on the IP indemnity as part of a global post-closing settlement with Buyer.

---

## III. Retained Guaranty – Kelderan Parent Guaranty (€9.5 Million)

**Where:** Disclosure Schedule §§ 11.1–11.2; SPA §§ 6.6, 9.3(c); Bill of Sale (not applicable – this is not an Excluded Asset).

**Issue.** Gubaisk provided a parent guaranty in favor of Kelderan Fluid Systems GmbH for all of the Company's payment obligations under the Master Supply Agreement, capped at **€9,500,000**, running through **December 31, 2030**. The guaranty is a guaranty of payment (not collection), is governed by **German law**, permits Kelderan to demand payment from Gubaisk directly without first proceeding against the Company, and cannot be revoked before expiry without Kelderan's written consent (Disclosure Schedule § 11.2).

**Why it matters.** This is a significant contingent liability that survives the Closing. If the Company (now owned by Pimoul) fails to meet its minimum annual purchase commitments under the Kelderan Master Supply Agreement, Kelderan can demand up to €9.5 million directly from Gubaisk. While SPA § 9.3(c) provides that Buyer indemnifies Seller for Retained Guaranties, and SPA § 6.6 requires Buyer to cause the Company to perform and not to increase the scope of the guaranty without Gubaisk's consent, Gubaisk's practical recourse is an indemnification claim against Pimoul—an entity whose creditworthiness may be impaired if the Company is struggling enough to default on its supply obligations.

**Recommendation.**

1. Confirm that the Kelderan guaranty is properly listed on Schedule 4.12 of the Disclosure Schedule and that Buyer's acknowledgment of it as a Retained Guaranty is documented.
2. Monitor the Company's compliance with the Kelderan Master Supply Agreement minimum purchase commitments. SPA § 6.6 gives Gubaisk the right to consent to any amendment that increases the amount or extends the duration of the guaranty—ensure this right is asserted if Buyer proposes any such amendment.
3. Evaluate whether Gubaisk can negotiate a release or reduction of the guaranty in connection with the Company's refinancing or capital structure changes. The guaranty runs to 2030, well beyond the 18-month escrow release and the 5-year Note maturity.
4. Confirm that Gubaisk's credit facility or any other indebtedness does not contain a restriction on providing guaranties that could be implicated.

---

## IV. Seller Note – Subordination, Standstill and Credit Risk

**Where:** Seller Note §§ 6.1–6.6, 6.8; SPA § 2.6.

**Issue.** Gubaisk holds a $24,000,000 subordinated promissory note from Pimoul, bearing 7.5% fixed interest, maturing August 14, 2031. The Note is subordinated in right of payment to up to $95,000,000 of Senior Debt (the Senior Credit Agreement). Key risk features:

- **Payment blockage** (Note § 6.3): If a Senior Payment Default occurs, no payments on the Note can be made until the default is cured or the Senior Debt is discharged. If a Senior Covenant Default occurs, a Blockage Period of up to 179 days can be triggered.
- **Standstill** (Note § 6.6): Gubaisk cannot accelerate the Note or commence collection for **180 days** after giving notice of an Event of Default, unless the Senior Debt has been accelerated or a Bankruptcy Event has occurred.
- **No set-off** (Note § 10.1; SPA § 2.6): Pimoul cannot set off indemnification claims or NWC adjustments against the Note. This protects Gubaisk, but it also means Gubaisk cannot net its $3,450,000 NWC payment obligation (if it becomes final) against Note payments.
- **Unsecured**: The Note is not secured by any collateral. Gubaisk's recovery in a Pimoul bankruptcy would be as a general unsecured creditor, subordinate to the Senior Debt.

**Why it matters.** Gubaisk has effectively extended $24 million in unsecured, subordinated financing to Pimoul for five years. If Pimoul's investment in the Company underperforms and the Senior Lenders declare a default, Gubaisk's interest payments could be blocked and its ability to enforce the Note delayed by up to 180 days. Given that the Senior Debt is up to $95 million (nearly 4x the Note), the Senior Lenders have substantial leverage over the capital structure.

**Recommendation.**

1. Monitor Pimoul's compliance with the covenants in Note § 7 (financial reporting, notice of defaults, restricted payments, no senior or pari passu debt without consent).
2. Ensure the financial information delivery obligations (Note § 7.1: annual audited financials within 120 days, quarterly unaudited within 45 days) are being met. A failure to deliver is an Event of Default under Note § 8.1(c) (after 30-day cure period).
3. Be aware that Note § 8.1(e) makes a Bankruptcy Event of the **Company** (not just the Maker) an Event of Default. If the Company encounters financial distress, Gubaisk's Note accelerates—but the standstill in § 6.6 may still apply if the Senior Debt has not been accelerated.
4. Confirm that the Board's restriction on enforcement (Board Consent § 6.3: no acceleration or collection without Board approval) is consistent with the need to protect Gubaisk's position. The 180-day standstill means that even if the Board approves acceleration promptly, Gubaisk may be contractually barred from acting for six months.

---

## V. Transition Services – Software License Continuity Risk

**Where:** Transition Services Agreement §§ 2.1(b), 2.5; Bill of Sale §§ 4.2–4.3, Annex A Part C.

**Issue.** The Seller-branded enterprise software licenses are **Excluded Assets** transferred back to Gubaisk at Closing under the Bill of Sale (Annex A, Part C). However, the Company needs continued access to that software during the transition period, which is provided as Service A-3 under the TSA at $22,000/month for six months (TSA Schedule A). The TSA § 2.1(b) qualifies this access as being provided only "to the extent permitted under the applicable license terms," and § 2.5 requires Gubaisk to use "commercially reasonable efforts" to obtain Third-Party Consents from the software vendors.

Bill of Sale § 4.3 confirms: "this Bill of Sale does not grant the Company any right to use the Software Licenses after the Effective Time." The Company's right to use the software post-Closing derives solely from the TSA.

**Why it matters.** If a third-party software vendor's license agreement prohibits use by an entity not under Gubaisk's corporate control (or requires a new license for the Company as a separate entity under Pimoul), the Company may lose access to critical enterprise software (ERP, email, collaboration tools) before the six-month transition period ends. This could disrupt the Business and create friction between Gubaisk (as Provider) and the Company (as Recipient). While TSA § 2.5 shields Gubaisk from liability if a consent cannot be obtained despite commercially reasonable efforts, the practical consequence is a service failure that could trigger the Company's termination rights (TSA § 6.2) and damage the commercial relationship during an already contentious period (given the NWC dispute).

**Recommendation.**

1. Identify all third-party software vendors whose licenses are included in the Software Licenses (Bill of Sale Annex A, Part C) and review the change-of-control and assignment provisions in each agreement.
2. Obtain written Third-Party Consents before the end of the 60-day Additional Service window (TSA § 2.4) or as soon as practicable. Document all efforts to satisfy the "commercially reasonable efforts" standard.
3. If any consent is denied, work with the Company to identify alternative software and document the transition in a supplement to TSA Schedule A (TSA § 2.4).
4. Ensure the Service Coordinator meetings (TSA § 4.2, biweekly for the first three months) specifically track the status of each Third-Party Consent.

---

## VI. Akron Inventory Removal – Confirm Compliance

**Where:** Bill of Sale § 5.1–5.5.

**Issue.** Gubaisk was required to remove the industrial fan product line inventory from the Company's Akron, Ohio warehouse within **60 days after the Closing Date** (i.e., by **October 13, 2026**). If Gubaisk failed to do so, the Company could (after 10 Business Days' notice) remove and store the inventory at a third-party warehouse at Gubaisk's expense (Bill of Sale § 5.5). Gubaisk also bears all storage charges during the Removal Period at the Company's standard internal rate (Bill of Sale § 5.2).

**Why it matters.** This deadline has likely already passed. If the inventory has not been removed, Gubaisk is accruing ongoing storage costs and is exposed to the Company's right to incur third-party warehousing charges. Additionally, the Board Consent § 1.8(e) identifies an accrued storage charge for the Akron Inventory as one of the disputed NWC items—Buyer included it as a current liability in the Company's NWC calculation even though the inventory is an Excluded Asset belonging to Gubaisk. This reinforces the argument that the storage charge should not reduce the Company's NWC (and therefore should not reduce the Purchase Price), but if the NWC deadline has been missed, the point is moot.

**Recommendation.**

1. Confirm immediately whether the Akron Inventory has been removed. If not, contact the Company's warehouse manager and arrange removal promptly to stop accruing storage charges.
2. If the Company has already exercised its rights under § 5.5, review the invoices for reasonableness and ensure they are supported by documentation.
3. Preserve the argument (in the NWC dispute, if still viable) that the storage charge is a liability of Gubaisk as owner of the Excluded Asset, not a current liability of the Company for NWC purposes. The definition of Net Working Capital (SPA § 1.1) excludes "Excluded Assets" from current assets, and the related storage liability should be excluded from current liabilities on the same basis.

---

## VII. Non-Compete and Non-Solicitation Covenants

**Where:** SPA § 6.8.

**Issue.** For **three years** after the Closing Date (through August 14, 2029), Gubaisk and its controlled Affiliates are prohibited from:
- (a) designing, manufacturing or selling coolant distribution units or rear-door heat exchangers for data center applications anywhere in **North America or Europe**; or
- (b) soliciting for employment any Company employee at the **manager level or above**.

Carve-outs exist for passive ownership up to 5% of public companies, general (non-targeted) solicitations, and performance of the TSA.

**Why it matters.** The geographic scope (all of North America and Europe) and product scope (CDUs and rear-door heat exchangers for data center applications) are broad. If Gubaisk has other business units or portfolio companies that touch thermal management or data center infrastructure, they could be implicated. The non-solicitation of manager-level employees is particularly relevant given that the Company has a senior engineering team (the VP of Engineering offer letter, dated September 28, 2026, confirms active recruitment of senior talent post-Closing). Gubaisk cannot poach any of these individuals for three years.

**Recommendation.**

1. Conduct an internal review of Gubaisk's other business lines and portfolio companies to identify any potential overlap with the restricted product categories (CDUs, rear-door heat exchangers for data center applications).
2. Brief Gubaisk's HR and recruiting teams on the non-solicitation restriction. Ensure that any general job postings or career-site content is not targeted at Company employees.
3. Calendar the expiration date (August 14, 2029) and the TSA expiration (May 14, 2027) to ensure the carve-out for TSA performance is properly scoped.
4. Note that the covenant runs only against Gubaisk and its "controlled Affiliates"—confirm the definition of "control" under SPA § 1.1 (direct or indirect control) and identify all entities within scope.

---

## VIII. Escrow – Tax Treatment Reduces Net Release to Gubaisk

**Where:** Escrow Agreement §§ 8.3, 8.5.

**Issue.** Under Escrow Agreement § 8.3, **Buyer** is treated as the owner of the Escrow Funds for U.S. federal and state income tax purposes until disbursement. All interest and earnings are reported to Buyer on Form 1099. Under § 8.5, within 10 Business Days after each calendar quarter-end, upon Buyer's request, the Escrow Agent must disburse to Buyer **40% of the quarterly earnings** on the Escrow Funds to fund Buyer's tax liability on those earnings.

**Why it matters.** The Escrow Amount is $18,600,000. If invested in a government money market fund yielding approximately 4–5% annualized (a reasonable estimate for 2026–2027), the quarterly earnings would be roughly $186,000–$233,000. The 40% tax distribution to Buyer would be approximately $74,000–$93,000 per quarter, or roughly $300,000–$370,000 over the 18-month escrow period. These amounts reduce the Escrow Funds available for release to Gubaisk on the Release Date (February 14, 2028). While the dollar amount is modest relative to the $18.6 million, it is a structural reduction that Gubaisk should account for in its expected recovery.

Additionally, because Buyer is the tax owner, Gubaisk receives no tax benefit (no interest income) on the escrowed funds during the holding period.

**Recommendation.**

1. Model the expected net release to Gubaisk on February 14, 2028, accounting for (a) any Reserved Amounts for pending indemnification claims, (b) the cumulative tax distributions to Buyer under § 8.5, and (c) Escrow Agent fees (Schedule 3: $5,000 acceptance + $7,500/year administration + per-wire disbursement fees).
2. Confirm that Gubaisk's tax advisors are treating the escrow arrangement consistently with § 8.3 (i.e., not reporting the earnings as Gubaisk income).
3. Monitor whether Buyer makes timely requests for tax distributions under § 8.5. If Buyer fails to request them, the earnings accumulate in the Escrow Account and are released to Gubaisk on the Release Date—potentially creating an unexpected tax event for Buyer and a source of dispute.

---

## IX. Office Lease – Renewal Option Tracking

**Where:** Frostline Office Lease §§ 2.3, 2.4; Disclosure Schedule § 8.1 (Item 1.1).

**Issue.** The Company leases its Long Island City headquarters (28,400 RSF) through **June 30, 2031**. The lease includes one five-year renewal option at 95% of fair market rent. The renewal notice must be given **not earlier than 18 months and not later than 12 months** before the Expiration Date—i.e., between **December 30, 2029 and June 30, 2030**. The option is conditioned on no Event of Default existing when notice is given or on the original Expiration Date.

Importantly, Lease § 10.3(c) provides that a stock transfer (including the sale to Pimoul) does **not** require Landlord consent and is not deemed an assignment. The transaction did not trigger any lease consent issue.

**Why it matters.** This is not an immediate issue for Gubaisk (the Company is no longer Gubaisk's subsidiary), but it is relevant to two points: (1) the lease is listed as a Material Contract in the Disclosure Schedule, and Gubaisk's representation in SPA § 4.7 that each Material Contract is "valid, binding and in full force and effect" is relevant to the 18-month survival period; and (2) if the Company defaults under the lease during the escrow period, Buyer could assert an indemnification claim against Gubaisk under SPA § 9.2(a) for breach of the Material Contracts representation. The lease runs to 2031, well beyond the 18-month survival period (February 14, 2028), so any default after that date would not be indemnifiable.

**Recommendation.** No action required for Gubaisk at this time. The lease is the Company's obligation. However, if the NWC dispute is resolved and Gubaisk is seeking to release the escrow, confirm that no lease-related claims have been asserted by Buyer before the Release Date.

---

## X. VP of Engineering Offer Letter – Non-Solicitation Interaction

**Where:** VP Engineering Offer Letter (entire document); SPA § 6.8(b).

**Issue.** The Company extended an offer to Dr. Anneliese M. Korvath for the position of Vice President of Engineering, with a start date of October 19, 2026. The offer letter references the Company's firmware products (FrostCore CDU Controller Firmware, FrostLink Communications Stack, RDX Fan Array Control Module)—the same products covered by the Assigned IP and the non-compete.

**Why it matters.** This is not a direct legal issue for Gubaisk, but it is contextually significant: (1) it confirms the Company is actively building out its engineering team post-Closing, which increases the value of the non-solicitation covenant to Buyer and the corresponding restriction on Gubaisk; (2) if Dr. Korvath was previously employed by or affiliated with Gubaisk, her hiring could raise questions under the non-solicitation covenant (though the covenant restricts Gubaisk from *soliciting* Company employees, not from hiring former employees who apply independently); and (3) the offer letter confirms that the Assigned IP is central to the Company's operations and that Gubaisk's unlimited IP indemnity (Issue II above) covers the very products Dr. Korvath will be responsible for.

**Recommendation.** No action required. Note for the file. If Dr. Korvath was previously a Gubaisk employee, document that her application was unsolicited to preserve the defense under SPA § 6.8(b).

---

## Summary of Action Items (Priority Order)

| # | Issue | Urgency | Action |
|---|-------|---------|--------|
| 1 | Missed NWC objection deadline (Nov 16) | **Immediate** | Confirm whether Notice of Objection was delivered before Nov 16; if not, assess equitable arguments or cost of $3.45M payment |
| 2 | Unlimited IP indemnity | High | Open-source audit; assess insurance coverage; preserve SPA precedence argument |
| 3 | Akron Inventory removal (Oct 13 deadline) | High | Confirm removal; if not done, arrange immediately |
| 4 | Kelderan Guaranty (€9.5M to 2030) | Medium | Monitor Company's purchase commitments; assert consent rights under SPA § 6.6 |
| 5 | Seller Note subordination/standstill | Medium | Monitor Pimoul financial reporting; calendar covenant deadlines |
| 6 | TSA software license consents | Medium | Review third-party license agreements; obtain consents |
| 7 | Non-compete scope | Low | Internal review of Gubaisk business lines; brief HR |
| 8 | Escrow tax distributions | Low | Model net release; confirm tax treatment with advisors |
| 9 | Office lease renewal | Low | No action (Company's obligation) |
| 10 | VP Engineering offer | Low | Note for file |