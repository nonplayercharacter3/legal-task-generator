# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Gubaisk Industrial Group, Inc. – Post-Closing Review of Frostline Transaction Documents; Identification of Issues and Recommended Actions

---

## I. CRITICAL: Net Working Capital Objection Deadline

**Where:** Stock Purchase Agreement (SPA) § 2.4(b); Seller Board Consent §§ 1.5–1.9, 2.2, 9.2.

**Facts.** Buyer delivered the Closing Statement on October 2, 2026 (Board Consent § 1.5). Section 2.4(b) of the SPA requires Seller to deliver a Notice of Objection within **forty-five (45) days** after delivery of the Closing Statement, or the Closing Statement "shall be final and binding on the parties." Forty-five days from October 2, 2026 is **November 16, 2026**. The Management Memorandum on which the Board relies is dated **November 20, 2026** (Board Consent § 1.7), and the Board Consent itself is dated **November 24, 2026** (Board Consent, caption). The Board Consent authorizes the officers to "prepare, execute and deliver" the Notice of Objection (Board Consent § 2.2) and ratifies "all actions previously taken" (Board Consent § 9.2), but it does not state that a Notice was in fact delivered before November 16.

**Why it matters.** If no conforming Notice of Objection was delivered by November 16, 2026, the $3,450,000 reduction in the Purchase Price (Board Consent § 1.6) is final and binding. Gubaisk would be obligated to pay Buyer $3,450,000 under SPA § 2.4(e) within five Business Days. The disputed items identified in the Management Memorandum (Board Consent § 1.8) include inventory reserves using a non-conforming aging methodology, forward-looking warranty accruals, overstatement of customer deposit liabilities, post-Closing rebate accruals, and inclusion of an Excluded-Asset-related storage charge—each of which, if valid, would support a materially higher Net Working Capital figure.

**Recommendation.**

1. **Immediately confirm** whether a Notice of Objection (or any written communication specifying disputed items, amounts, and basis) was delivered to Buyer on or before November 16, 2026. Check email logs, courier records, and the General Counsel's files. The SPA's notice provision (§ 11.2) permits email delivery before 5:00 p.m. Eastern Time on a Business Day.
2. If a timely notice was delivered, document the delivery date and content. Ensure it meets the § 2.4(b) standard: "reasonable detail," "amount in dispute," "basis for Seller's position," and "reasonable supporting documentation."
3. If no timely notice was delivered, assess whether Buyer has waived or estopped itself from relying on the deadline (e.g., by continuing to negotiate, by providing access to books and records under § 2.4(b), or by course of dealing). Send a prompt letter to Buyer asserting the dispute and requesting that the parties treat the objection period as extended by mutual agreement.
4. In any event, deliver a formal, fully documented Notice of Objection immediately if one has not already been sent, citing the Board Consent as authorization. Even if the deadline has passed, a well-documented objection preserves arguments about waiver, estoppel, and the reasonableness of Buyer's calculation for potential litigation.

---

## II. CRITICAL: Uncapped IP Indemnity in the IP Assignment Agreement

**Where:** IP Assignment Agreement § 5.2; SPA § 9.8(d), § 9.5(a)–(c).

**Facts.** Section 5.2 of the IP Assignment Agreement requires Gubaisk (as Assignor) to indemnify the Company, Buyer, and their Affiliates (the "Assignee Indemnitees") against all Losses from any third-party claim that the Assigned IP infringes or misappropriates any Person's Intellectual Property. The section expressly states: **"Assignor's obligations under this Section 5.2 are not subject to any deductible, cap or time limitation."**

The Assigned IP is substantial: four firmware products (FrostCore CDU Controller Firmware, FrostCore Bootloader, FrostLink Communications Stack, RDX Fan Array Control Module), three issued U.S. patents, one pending U.S. application, one granted European patent (validated in four countries), and one PCT application (IP Assignment Agreement, Schedule 1, Parts A and B).

Under SPA § 9.8(d), the exclusive-remedy provision of Article IX does not apply to "claims under any Ancillary Agreement, which shall be governed by the terms of that Ancillary Agreement." The IP Assignment Agreement is an Ancillary Agreement (SPA § 1.1). Therefore, the uncapped indemnity in IP Assignment Agreement § 5.2 operates **outside** the SPA's $18.6 million Indemnity Cap (§ 9.5(a)), $1.86 million Deductible (§ 9.5(b)), and 18-month survival period (§ 9.1(a)).

**Why it matters.** Gubaisk has unlimited, indefinite financial exposure for any IP infringement claim relating to the Assigned IP. In the data center thermal management sector, patent litigation is common and damages can be substantial (including enhanced damages for willful infringement under 35 U.S.C. § 284). The open-source components listed in Schedule 1, Part A (FreeRTOS, lwIP, Mbed TLS, libmodbus) introduce additional compliance risk: if any license condition was breached, a third party could assert a claim that the firmware is subject to copyleft obligations, and Gubaisk would be indemnifying the Company for that exposure with no cap.

**Recommendation.**

1. **Before signing off**, seek to amend IP Assignment Agreement § 5.2 to subject the indemnity to (a) a cap (ideally tied to the Purchase Price or the Indemnity Cap), (b) a deductible or threshold, and (c) a survival period consistent with the SPA (e.g., 18 months, or the patent term for patent-specific claims).
2. If Buyer will not agree to a cap, negotiate at minimum: (a) a carve-in for open-source compliance claims only to the extent the breach was known to Gubaisk before Closing; (b) a requirement that the Company give Gubaisk the right to control or co-control the defense (currently § 5.3 tracks SPA § 9.4(a), which is acceptable); and (c) an express exclusion for claims arising from the Company's post-Closing modification of the Assigned Firmware (which is already partially addressed by § 5.1, but the boundary between "exploitation" and "modification" should be sharpened).
3. Conduct an immediate open-source license compliance audit of the four firmware products to identify any potential copyleft exposure before a third party does.
4. Confirm that Gubaisk's intellectual property liability insurance (if any) covers post-assignment IP indemnification obligations. If not, procure a tail policy or negotiate a specific insurance requirement with Buyer.

---

## III. SIGNIFICANT: Seller Note Subordination and Payment Blockage

**Where:** Seller Note §§ 6.2–6.6, 8.1(a)–(b), 8.2; SPA § 2.6.

**Facts.** The $24 million Seller Note is subordinated to Senior Debt of up to $95 million (Seller Note § 2.1, definition of "Senior Debt"). The subordination structure provides:

- **Permitted Payments (§ 6.2):** Regular interest payments and voluntary prepayments are permitted unless a payment blockage is in effect. Principal at Maturity may be paid only if permitted under the Senior Credit Agreement or after Senior Debt Discharge.
- **Payment Blockage (§ 6.3):** If a Senior Payment Default occurs, all payments on the Note are blocked until cured or waived. If a Senior Covenant Default occurs and the Senior Agent delivers a Blockage Notice, payments are blocked for up to 179 days (with a 360-day limit on the frequency of Blockage Periods).
- **Standstill (§ 6.6):** Gubaisk cannot accelerate or collect on the Note until (a) the Senior Debt is accelerated, (b) a Bankruptcy Event of the Maker occurs, or (c) 180 days have passed since Gubaisk gave the Senior Agent written notice of a continuing Event of Default.
- **Technical Default (§§ 8.1(a)–(b), 6.8):** Failure to pay when due "including where the payment is prohibited by Section 6" is an Event of Default. Section 6.8 confirms that the payment blockage "shall not prevent the occurrence of an Event of Default."

**Why it matters.** The practical effect is that if the Senior lenders declare a covenant default (which could happen for reasons unrelated to the Company's performance—e.g., a technical reporting failure by Buyer), Gubaisk's interest payments could be blocked for up to 179 days, and Gubaisk would be in a standstill that prevents it from enforcing the Note for up to 180 days after notice. During that period, Gubaisk is a creditor with a defaulted note but no ability to collect. If Buyer's financial condition deteriorates during the blockage, Gubaisk's recovery on the $24 million Note could be significantly impaired. The $95 million Senior Debt cap is a meaningful protection, but it permits Buyer to incur substantial senior leverage that ranks ahead of Gubaisk.

**Recommendation.**

1. **Monitor the Senior Credit Agreement.** Under Seller Note § 7.2, Buyer must notify Gubaisk of any Senior Payment Default or Senior Covenant Default within five Business Days. Confirm that Buyer is complying and that Gubaisk's Treasurer/CFO (per Board Consent § 6.1(c)) is reviewing these notices promptly.
2. **Track the $95 million cap.** If Buyer seeks to refinance or amend the Senior Credit Agreement under § 6.7, the aggregate principal must not exceed $95 million. Gubaisk should require notice of any refinancing and confirm the cap is not exceeded.
3. **Assess Buyer's credit.** The Note is unsecured and subordinated. If Buyer is a single-purpose vehicle funded primarily by the transaction proceeds, Gubaisk's recovery in a Buyer insolvency would be limited to whatever assets remain after the $95 million Senior Debt is paid in full. Consider whether Gubaisk should have required a guarantee from a Pimoul fund entity or a collateral package. If the deal is not yet closed, this is a point to raise; if closed, document the risk for the Board.
4. **Calendar the standstill trigger.** If an Event of Default occurs, Gubaisk should immediately give written notice to the Senior Agent (as required by § 6.6(c)) to start the 180-day clock. Delay in giving notice delays the ability to enforce.

---

## IV. SIGNIFICANT: Escrow Tax Distributions Reduce Seller's Recovery

**Where:** Escrow Agreement §§ 3.3, 8.3, 8.5; SPA § 2.5.

**Facts.** The Escrow Agreement provides that for U.S. federal and state income tax purposes, **Buyer** is treated as the owner of the Escrow Funds, and all interest and earnings are reported as Buyer's income (§ 8.3). However, § 8.5 permits Buyer to request, within ten Business Days after each calendar quarter-end, a disbursement of **40% of the quarterly earnings** from the Escrow Funds to fund Buyer's taxes on those earnings. This disbursement "shall reduce the Escrow Funds" and "shall not be treated as a payment in respect of any claim."

**Why it matters.** The $18.6 million Escrow Amount is part of the Purchase Price that belongs to Gubaisk if no indemnification claims are made (released on the Release Date, February 14, 2028, per Escrow Agreement § 1.2 and SPA § 9.7). The earnings on the escrow also inure to Gubaisk upon release. But because Buyer is taxed on 100% of the earnings and extracts 40% of each quarter's earnings to pay that tax, the total Escrow Funds available for release to Gubaisk are reduced by the cumulative tax distributions. Over the 18-month escrow period (six quarters), if the escrow earns, say, 4% annually (~$744,000 total earnings), Buyer would extract approximately $297,600 in tax distributions, reducing Gubaisk's recovery. More importantly, if the actual effective tax rate on the earnings is less than 40% (e.g., if the earnings are municipal bond interest or if Buyer has tax attributes that reduce its liability), Gubaisk is subsidizing Buyer's tax position.

**Recommendation.**

1. **Confirm the 40% rate is appropriate.** Ask Buyer to provide its tax rate assumption. If Buyer's actual marginal rate on the earnings is lower (e.g., 21% federal), the distribution should be reduced accordingly. Negotiate an amendment to § 8.5 to tie the distribution to Buyer's actual effective tax rate on the earnings, with a true-up at the end of each tax year.
2. **Track quarterly distributions.** The CFO should monitor the Escrow Agent's monthly statements (required by § 3.4) and confirm that tax distributions do not exceed 40% of actual quarterly earnings.
3. **Note the interaction with the NWC dispute.** If Gubaisk prevails on the $3.45 million NWC adjustment, the payment from Buyer under SPA § 2.4(e) is separate from the escrow. The escrow remains available for indemnification claims. Ensure the NWC recovery is not netted against the escrow.

---

## V. SIGNIFICANT: Akron Inventory Removal Deadline and NWC Interaction

**Where:** Bill of Sale §§ 5.1–5.5; SPA § 1.1 (definition of "Net Working Capital"); Board Consent § 1.8(e).

**Facts.** The Akron Inventory (industrial fan product line) is an Excluded Asset conveyed to Gubaisk under the Bill of Sale. Section 5.1 requires Gubaisk to remove the inventory from the Company's Akron warehouse within **sixty (60) days after the Closing Date** (i.e., by **October 13, 2026**). Section 5.2 requires Gubaisk to bear all storage charges during the Removal Period at the Company's "standard internal storage rate per pallet position." Section 5.5 provides that if Gubaisk fails to remove the inventory by the end of the Removal Period, the Company may store it at a third-party warehouse at Gubaisk's expense.

Separately, the Board Consent (§ 1.8(e)) identifies that Buyer included "an accrued storage charge relating to the industrial fan product line inventory at the Akron, Ohio warehouse" as a current liability in the NWC calculation. The NWC definition (SPA § 1.1) excludes "Excluded Assets" from current assets but does not expressly exclude related liabilities from current liabilities.

**Why it matters.** Two issues arise:

1. **Removal deadline.** If Gubaisk has not yet removed the Akron Inventory (the deadline was October 13, 2026), the Company is entitled to charge third-party storage rates, which will likely exceed the "standard internal storage rate" in § 5.2. This creates an ongoing cost for Gubaisk and a potential dispute with the Company about the applicable rate.

2. **NWC calculation.** The accrued storage charge for the Akron Inventory relates to an Excluded Asset. Under the Bill of Sale § 3.1(b), Gubaisk assumed "all storage, handling, freight, insurance and removal charges relating to the Akron Inventory, including any such charges accrued with respect to the Akron Inventory before the Effective Time." Therefore, the pre-Closing storage charge is a liability of Gubaisk (as the party who assumed it), not a liability of the Company. Including it as a current liability of the Company in the NWC calculation double-counts the exclusion: the asset is excluded from NWC current assets, and the related liability should also be excluded from NWC current liabilities. This is a valid point in the NWC dispute.

**Recommendation.**

1. **Confirm the status of the Akron Inventory removal.** If not yet removed, arrange immediate removal or negotiate an extension with the Company under § 5.1 ("or within such longer period as the Company may agree in writing"). Document any agreement.
2. **In the NWC objection (or negotiation), assert** that the accrued storage charge for the Akron Inventory is an Assumed Liability under Bill of Sale § 3.1(b) and should be excluded from the Company's current liabilities in the NWC calculation. Cite the definition of Net Working Capital in SPA § 1.1 and the assumption in Bill of Sale § 3.1.
3. **Preserve records** of all storage invoices, removal costs, and communications with the Company's warehouse manager.

---

## VI. MODERATE: Kelderan Parent Guaranty – Ongoing Exposure

**Where:** Disclosure Schedule §§ 11.1–11.2; SPA § 6.6, § 9.3(c); Bill of Sale § 3.3.

**Facts.** Gubaisk provided a parent guaranty to Kelderan Fluid Systems GmbH (a German supplier) for all of the Company's payment obligations under their Master Supply Agreement, up to **€9,500,000**, continuing through **December 31, 2030**. The guaranty is:

- A **guaranty of payment** (not collection): Kelderan may demand payment directly from Gubaisk without first proceeding against the Company (Disclosure Schedule § 11.2).
- Governed by **German law** (Disclosure Schedule § 11.2).
- **Irrevocable** without Kelderan's written consent (Disclosure Schedule § 11.2).
- **Not terminated** by a change in ownership of the Company (Disclosure Schedule § 11.2).

SPA § 6.6 provides that the Retained Guaranties remain in effect after Closing, that Buyer shall cause the Company to perform its obligations, and that neither Buyer nor the Company may amend the underlying contract in a manner that increases Gubaisk's obligations without Gubaisk's prior written consent. SPA § 9.3(c) provides that Buyer indemnifies Gubaisk for any demand, payment, or performance under a Retained Guaranty.

**Why it matters.** Gubaisk has a direct, unsecured, €9.5 million exposure to a German supplier for up to four and a half years post-Closing. If the Company (now owned by Buyer) fails to make payments to Kelderan, Kelderan can demand payment directly from Gubaisk under German law. While SPA § 9.3(c) gives Gubaisk an indemnity claim against Buyer, that claim is subject to the SPA's indemnification procedures and the 12-month survival period for Buyer's representations (SPA § 9.1(b))—though § 9.3(c) is a covenant indemnity, which survives until "fully performed" (SPA § 9.1(a)). The practical risk is that Gubaisk may have to pay Kelderan first and then pursue Buyer for reimbursement, creating a cash-flow timing mismatch and a cross-border collection risk.

**Recommendation.**

1. **Monitor the Company's payments to Kelderan.** Request that Buyer provide Gubaisk with quarterly confirmation that the Company is current on its payment obligations under the Master Supply Agreement. This is not expressly required by the SPA but is a reasonable request under § 6.6.
2. **Confirm the § 6.6 consent right.** Ensure that any amendment to the Master Supply Agreement that would increase the Company's payment obligations (e.g., increased minimum purchase commitments, extended term) requires Gubaisk's prior written consent. Calendar this for the Board's annual post-Closing review (Board Consent § 8.3).
3. **Assess the indemnity under § 9.3(c).** Confirm that the Buyer Indemnitee/Seller Indemnitee structure works correctly: Gubaisk, as a Seller Indemnitee, can claim under § 9.3(c) for any payment made under the Kelderan Guaranty. The claim would be subject to the indemnification procedures in § 9.4. Note that § 9.6 provides that amounts under § 9.2(b)–(e) "may, at Buyer's election, be recovered from the Escrow Funds or directly from Seller"—but § 9.3(c) is Buyer's indemnity to Seller, so the order of recovery in § 9.6 (which addresses Seller's indemnity to Buyer) does not apply. Gubaisk would need to collect directly from Buyer.
4. **Evaluate early termination.** Inquire whether Kelderan would agree to terminate or reduce the guaranty in exchange for a replacement guaranty from Buyer or a letter of credit. This would require Kelderan's consent and may not be commercially feasible, but it is worth exploring given the €9.5 million exposure.

---

## VII. MODERATE: "Knowledge of Seller" Definition – Vacant VP Engineering Position

**Where:** SPA § 1.1 (definition of "Knowledge of Seller"); VP Engineering Offer Letter (entire document).

**Facts.** The SPA defines "Knowledge of Seller" as "the actual knowledge, after reasonable inquiry of direct reports, of the Company's President, Chief Financial Officer and **Vice President of Engineering**, and Seller's General Counsel" (SPA § 1.1). The VP Engineering Offer Letter, dated September 28, 2026, offers the position to Dr. Anneliese M. Korvath with a start date of **October 19, 2026**—after the Closing Date of August 14, 2026 and after the SPA signing date of June 30, 2026. There is no indication in the file that a VP of Engineering was in place at signing or at Closing.

**Why it matters.** Several of Seller's representations are qualified by "to the Knowledge of Seller" (e.g., § 4.7 on Material Contracts, § 4.8 on IP, § 4.10 on employees, § 4.13 on litigation, § 4.15 on environmental). If the VP of Engineering position was vacant, the knowledge qualifier is effectively narrower than its text suggests—fewer individuals' knowledge is imputed to Seller. This **favors Gubaisk** in defending against indemnification claims: Buyer cannot assert that Seller "knew" of an issue that only a VP of Engineering would have known, because no such person existed. However, the ambiguity could also create a dispute about whether the definition is inoperative (and thus the knowledge qualifier fails, making the reps absolute) or whether it should be read to exclude the vacant position.

**Recommendation.**

1. **Confirm whether a VP of Engineering (or equivalent) was in place at signing and Closing.** If there was an incumbent who left before Closing, document the timeline. If the position was truly vacant, the knowledge qualifier is narrower, which protects Gubaisk.
2. **In any indemnification dispute**, assert that the "Knowledge of Seller" definition should be given effect as written: if no VP of Engineering existed, that individual's knowledge is not imputed, and Seller's knowledge is limited to the President, CFO, and General Counsel.
3. **Do not volunteer** the vacancy to Buyer. If Buyer raises it, the response is that the definition is clear and the absence of a person in the role simply means that person's knowledge is not part of the defined term.

---

## VIII. MODERATE: Transition Services Agreement – Software License Risk

**Where:** TSA §§ 2.1(b), 2.5, Schedule A (Services A-2, A-3); Bill of Sale § 4.3; SPA § 1.1 (definition of "Excluded Assets").

**Facts.** The Seller-branded enterprise software licenses are Excluded Assets conveyed to Gubaisk under the Bill of Sale (SPA § 1.1; Bill of Sale, Annex A, Part C). After Closing, the Company has no independent right to use the software (Bill of Sale § 4.3). The Company's continued access is provided solely as a Service under the TSA (Schedule A, Service A-3: "Enterprise Software Access"), which is:

- **Dependent on Service A-2** (Network and Email) (TSA, Schedule A).
- Limited to **six (6) months after the Closing Date** (i.e., through February 14, 2027) (TSA, Schedule A).
- Subject to **Third-Party Consents** under TSA § 2.5: Gubaisk must use "commercially reasonable efforts" to obtain consent from the software vendors, and if consent "cannot be obtained on commercially reasonable terms," Gubaisk has no liability for the failure to provide the service.

**Why it matters.** If the third-party software vendors do not consent to the Company's continued use (or if the enterprise agreements do not permit the arrangement), the Company loses access to the software after six months. This could disrupt the Company's operations and create a claim against Gubaisk for breach of the TSA. However, TSA § 2.5 provides that Gubaisk "shall have no liability for failure to provide a Service to the extent the failure results from the absence of a Third-Party Consent that Provider has used commercially reasonable efforts to obtain." The risk is in proving that "commercially reasonable efforts" were used. Additionally, if the Company terminates Service A-2 (Network and Email) for convenience under TSA § 6.2, it cannot terminate A-3 without also terminating A-2 (dependency), but if A-2 ends naturally at six months, A-3 ends with it.

**Recommendation.**

1. **Confirm the status of Third-Party Consents.** The Board Consent (§ 5.4) authorizes the officers to approve and pay for Third-Party Consent fees. Determine whether consents have been obtained from all relevant software vendors. If not, document the efforts made to obtain them (correspondence, requests, vendor responses) to establish the "commercially reasonable efforts" standard.
2. **Notify the Company in writing** of any vendor that has not consented, as required by TSA § 2.5 ("Provider shall promptly notify the Company"). This preserves Gubaisk's no-liability defense.
3. **Coordinate the migration timeline.** The Migration Plan (TSA § 5.1) should address the Company's transition to alternative software before the six-month deadline. The Service Coordinators should meet bi-weekly during the first three months (TSA § 4.2) to track this.

---

## IX. MODERATE: TSA No Set-Off Provision Protects Gubaisk

**Where:** TSA § 7.6.

**Facts.** Section 7.6 of the TSA provides: "The Company shall pay all undisputed Fees without set-off, deduction or counterclaim. In particular, it may not set off any amount it claims under the Purchase Agreement or any other Ancillary Agreement."

**Why it matters.** This provision **protects Gubaisk** as the service provider. Even if the NWC dispute results in Buyer claiming that Gubaisk owes $3.45 million under the SPA, the Company cannot refuse to pay TSA fees on that basis. This ensures Gubaisk receives its transition services revenue (totaling approximately $357,750 per month across all services, per Schedule A) without interruption during the dispute.

**Recommendation.** No action required. This is a favorable provision. Ensure the CFO's invoicing process (Board Consent § 5.3) does not inadvertently accept set-offs or short payments. If the Company attempts to withhold fees citing the NWC dispute, respond in writing citing TSA § 7.6 and reserve all rights.

---

## X. LOWER PRIORITY: Additional Observations

### A. Governing Law Split

**Where:** SPA § 11.6(a) (New York); Escrow Agreement § 10.1 (Delaware); Seller Note § 13.1 (New York); TSA § 12.6 (New York); Bill of Sale § 10.1 (New York); IP Assignment Agreement § 10.1 (New York, with patent/copyright validity under the granting jurisdiction's law).

**Why it matters.** The Escrow Agreement is governed by Delaware law and subject to exclusive jurisdiction of the Delaware Court of Chancery (Escrow Agreement § 10.2), while all other documents are governed by New York law and subject to New York County courts (SPA § 11.6(b)). SPA § 11.9 confirms this is intentional: "the Escrow Agreement shall govern all matters concerning the holding and release of the Escrow Funds." If a dispute involves both the escrow and the underlying indemnification claim, the parties may face parallel proceedings in different jurisdictions.

**Recommendation.** No action required at this time, but be aware of the jurisdictional split in any litigation strategy. The Delaware Chancery Court is experienced in escrow disputes and may be favorable for a straightforward disbursement order.

### B. Non-Compete Scope

**Where:** SPA § 6.8.

**Facts.** For three years post-Closing, Gubaisk and its controlled Affiliates are prohibited from (a) designing, manufacturing, or selling coolant distribution units or rear-door heat exchangers for data center applications in North America or Europe, or (b) soliciting Company employees at manager level or above.

**Why it matters.** This is a broad geographic and product restriction. If Gubaisk has other business units or Affiliates that are adjacent to data center thermal management (e.g., general industrial cooling, HVAC for commercial buildings), the non-compete could be challenged as overbroad, but it could also inadvertently restrict Gubaisk's other operations if they are "controlled Affiliates." The carve-out for "Seller's performance of the Transition Services Agreement" (§ 6.8 proviso (iii)) is helpful but narrow.

**Recommendation.** Confirm that no Gubaisk Affiliate is currently engaged in, or planning to engage in, data center thermal management in North America or Europe. If any Affiliate has a tangential business, obtain a written opinion on whether it falls within the non-compete's scope. Document the analysis for the Board.

### C. D&O Indemnification and Books/Records Access

**Where:** SPA §§ 6.9, 6.10.

**Facts.** Buyer must cause the Company not to amend D&O exculpation/indemnification provisions adversely to current or former directors and officers for six years (§ 6.9). Buyer must retain pre-Closing books and records for seven years and give Gubaisk reasonable access at Gubaisk's expense (§ 6.10).

**Why it matters.** Section 6.10 is critical for the NWC dispute: Gubaisk's right to access the Company's books, records, and working papers "for any reasonable business purpose, including the preparation of Tax returns and the defense of claims" supports Gubaisk's request for access under SPA § 2.4(b) during the objection period. The Board Consent (§ 4.4) already authorizes the officers to request this access.

**Recommendation.** Make a formal written request for access to all books, records, working papers, and personnel used in preparing the Closing Statement, citing both SPA § 2.4(b) and § 6.10. Document any refusal or delay by Buyer, as it could support a claim that Buyer obstructed the objection process.

### D. Export Compliance Self-Disclosure

**Where:** Disclosure Schedule § 13.2.

**Facts.** In October 2024, the Company voluntarily self-disclosed to BIS the export of two replacement controller boards to a UAE customer without a required license determination. BIS closed the matter with a warning letter in March 2025.

**Why it matters.** This is disclosed and closed, so it is unlikely to be the basis for an indemnification claim. However, if the Company's export compliance program is inadequate, future violations could give rise to claims under SPA § 4.14 (Compliance with Laws) or § 4.15 (Environmental, if refrigerant-related). The new VP of Engineering (Dr. Korvath) will have responsibility for regulatory certification (Offer Letter § 1.2(c)), which may include export controls.

**Recommendation.** No immediate action. Note for the Board's annual post-Closing review (Board Consent § 8.3).

---

## XI. SUMMARY OF RECOMMENDED ACTIONS (IN PRIORITY ORDER)

| Priority | Action | Deadline / Timing |
|----------|--------|-------------------|
| 1 | Confirm whether a Notice of Objection was delivered by November 16, 2026; if not, deliver immediately and assert waiver/estoppel | **Immediate** |
| 2 | Seek amendment to IP Assignment Agreement § 5.2 to add cap, deductible, and survival period | Before signing off |
| 3 | Confirm Akron Inventory removal status; if not removed, arrange removal or negotiate extension | Immediate (deadline was October 13, 2026) |
| 4 | Confirm Third-Party Consents for enterprise software; notify Company of any gaps | Before February 14, 2027 (end of Service A-3) |
| 5 | Make formal written request for access to Company books and records under SPA §§ 2.4(b) and 6.10 | Immediate |
| 6 | Set up monitoring of Senior Credit Agreement for defaults; calendar standstill trigger | Ongoing |
| 7 | Track Escrow Agent quarterly tax distributions; confirm 40% rate is appropriate | Each quarter-end |
| 8 | Confirm no Gubaisk Affiliate is restricted by the non-compete | Before Board sign-off |
| 9 | Conduct open-source compliance audit of Assigned Firmware | Within 30 days |
| 10 | Request quarterly confirmation from Buyer that Company is current on Kelderan payments | Each quarter |

---

*This memorandum is based solely on the documents in the matter folder. It does not address matters outside those documents (e.g., the actual content of the Senior Credit Agreement, the full text of the office lease beyond the pages provided, or the full VP Engineering Offer Letter beyond page 1). Additional review may be warranted as those documents become available.*