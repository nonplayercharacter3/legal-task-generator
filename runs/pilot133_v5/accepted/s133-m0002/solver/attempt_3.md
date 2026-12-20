# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Prakond Live Holdings, Inc. – Acquisition of Sablecrest Touring, Inc.: Issue Identification and Recommended Fixes

---

## ISSUES REQUIRING IMMEDIATE ATTENTION BEFORE RE-ENGAGING THE OTHER SIDE

### 1. Refund Indemnity Scope: LOI Contemplated All Pre-Closing Cancellations; SPA Covers Only Ridgeline Music Festival

**Where:** LOI ¶¶ 4.1–4.3; SPA § 9.2(c); Escrow Agreement, Exhibit B (Refund Schedule) § 3

**Issue:** LOI ¶ 4.1 states: "The Parties intend that Seller bears, **without cap**, ticket refunds for **all events cancelled or postponed before Closing**." LOI ¶ 4.2 confirms this was to be "set out in the Purchase Agreement as a specific indemnity" that "will not be subject to the Cap or the Basket." However, SPA § 9.2(c) indemnifies only for "Specified Refund Liabilities," which the Refund Schedule (Escrow Agreement, Exhibit B, § 3) defines as obligations "in connection with tickets sold for the **Ridgeline Music Festival only**." SPA § 4.9 and its Disclosure Schedule acknowledge that other events were cancelled or postponed since January 1, 2026, but those events have no specific indemnity. Refund liabilities for those other cancelled events would fall under the general rep-breach indemnity in SPA § 9.2(a), subject to the $4.8M Cap and $360K Basket.

**Why it matters:** If the Company has refund obligations for other pre-Closing cancellations (which the Disclosure Schedule to § 4.9 presumably lists), Prakond's recovery is capped at $4.8M in the aggregate for all general rep breaches, rather than being uncapped as the LOI contemplated. Given that the Ridgeline holdback alone is $1.8M, a single other cancelled event with significant ticket sales could exhaust the Cap and leave Prakond bearing the remainder.

**Recommended fix:** Amend SPA § 9.2(c) to expand "Specified Refund Liabilities" to cover all events cancelled or postponed before the Closing Date (as listed in the Disclosure Schedule to § 4.9), or add a new § 9.2(f) creating a specific, uncapped indemnity for refund and chargeback liabilities of all pre-Closing cancelled/postponed events. Correspondingly, expand the Refund Schedule in the Escrow Agreement. If the parties determined that only Ridgeline was material, document that determination and confirm the other cancelled events' refund exposure is de minimis or already resolved.

---

### 2. Transition Services Agreement: Overly Broad Recipient Indemnity for Data Breaches

**Where:** TSA § 7.2

**Issue:** TSA § 7.2 requires Prakond (as Recipient) to indemnify Kadin (as Provider) for Losses arising from "any unauthorized access to or disclosure of Recipient Data, **whether or not caused or contributed to by the negligence of Provider**," with the only carve-out being Provider's indemnity obligation under § 7.1 (which covers gross negligence, willful misconduct, fraud, or material breach of the data security or confidentiality provisions). Ordinary negligence by Provider in causing a data breach does not trigger Provider's indemnity under § 7.1, meaning Prakond would still owe an indemnity to Kadin for a breach that Kadin's own negligence caused.

**Why it matters:** The ticketing platform holds ticket-buyer personal information, payment card data, and artist deal terms. A data breach during the 12-month transition period is a realistic risk. As drafted, Prakond bears the cost of a breach caused by Kadin's ordinary negligence, and then Prakond (through the Company) faces the downstream regulatory, class-action, and customer-notification costs. The indemnity runs in the wrong direction for this risk.

**Recommended fix:** Amend TSA § 7.2 to exclude from Recipient's indemnity any Losses "to the extent caused or contributed to by the negligence, breach of Section 5.2, or breach of Section 9 of Provider." Alternatively, lower the threshold in § 7.1 from "gross negligence" to "negligence" for data security breaches. At minimum, add language clarifying that if Provider's ordinary negligence contributes to a data breach, Provider bears a proportionate share.

---

### 3. Transition Services Agreement: One-Sided Assignment and Subcontracting Rights

**Where:** TSA § 12.3

**Issue:** TSA § 12.3 provides: "Provider may assign this Agreement or any of its rights or obligations under it, and may **delegate or subcontract the performance of any Service, in whole or in part, to any Person without the consent of Recipient**." Conversely, "Recipient may not assign this Agreement or any of its rights or obligations under it without the prior written consent of Provider."

**Why it matters:** The ticketing, settlement, and payment-processing services are operationally critical during the transition. Kadin could subcontract these functions to a third party (a competitor, a financially unstable vendor, or an entity with weaker security) without Prakond's approval, potentially compromising service quality, data security, and the Company's relationships with ticketing platforms and payment processors. Meanwhile, Prakond cannot reassign the TSA (e.g., to an affiliate or in connection with a future reorganization) without Kadin's consent.

**Recommended fix:** Amend TSA § 12.3 to require Recipient's prior written consent (not to be unreasonably withheld) for any assignment or subcontracting by Provider, or at minimum require that any subcontractor be a creditworthy entity that agrees to be bound by the data security, confidentiality, and service-level provisions of the TSA. Make the assignment restriction mutual.

---

## OTHER SIGNIFICANT ISSUES

### 4. Seller Note Governed by New York Law; SPA Governed by Delaware Law

**Where:** Seller Note § 10.1–10.2; SPA § 11.9–11.10; SPA § 11.12

**Issue:** The Seller Note selects New York law and exclusive New York jurisdiction (Seller Note § 10.1–10.2), while the SPA selects Delaware law and exclusive Delaware jurisdiction (SPA § 11.9–11.10). SPA § 11.12 provides that the SPA controls in case of conflict "between the provisions of this Agreement and the provisions of any Ancillary Agreement," but then carves out: "the governing law and forum provisions of each Ancillary Agreement shall govern disputes arising under that Ancillary Agreement."

**Why it matters:** A dispute over the validity or scope of a set-off under SPA § 9.7 / Seller Note § 6 could implicate both instruments. It is unclear whether the set-off is a "dispute arising under" the Seller Note (New York) or under the SPA (Delaware). Split governing law and forum provisions create litigation risk, increase costs, and could produce inconsistent outcomes.

**Recommended fix:** Conform the Seller Note's governing law and forum provisions to Delaware, consistent with the SPA. If Kadin insists on New York law for the Note (perhaps for its own internal reasons), add a clarifying provision to SPA § 11.12 stating that disputes concerning the right of set-off under § 9.7 are governed by the SPA and shall be brought in the Delaware forum.

---

### 5. TSA Limitation of Liability: Unclear Incorporation of SPA Cap and Basket

**Where:** TSA § 8.1; SPA § 9.5(a)

**Issue:** TSA § 8.1 states: "Each Party's liability under this Agreement is subject to the limitations set forth in Section 9.5 of the Purchase Agreement, which are incorporated into this Agreement *mutatis mutandis*." However, SPA § 9.5(a) defines the Cap as applying to "Losses for which an Indemnifying Party is liable under Section 9.2(a) or Section 9.3(a)." The TSA indemnities in § 7.1 and § 7.2 are not under SPA § 9.2(a) or § 9.3(a)—they are standalone contractual indemnities in the TSA. The *mutatis mutandis* language is ambiguous: does the $4.8M Cap apply to TSA claims, or only to SPA indemnity claims?

**Why it matters:** If the Cap does not apply to TSA claims, Prakond's exposure under the broad § 7.2 indemnity (see Issue 2 above) is theoretically unlimited. If the Cap does apply, it still provides some comfort, but the $4.8M limit may be insufficient for a major ticketing-system outage or data breach affecting the Company's business.

**Recommended fix:** Clarify TSA § 8.1 to state expressly whether the Cap and Basket apply to claims under TSA § 7, and if so, whether a separate, higher cap (or no cap) applies to Provider's indemnity under § 7.1 for data security failures. If the intent is that the SPA Cap applies, state so unambiguously.

---

### 6. Escrow Release Date: April 30, 2027

**Where:** Escrow Agreement § 1.1 ("Release Date"); § 6.1

**Issue:** The Release Date is April 30, 2027—six months after Closing. Under § 6.1, within five Business Days after the Release Date, the parties must deliver Joint Written Instructions releasing to Seller any Escrow Funds exceeding the Pending Claim Amount. Claims may only be made "at any time before the Release Date" (§ 4.1). After April 30, 2027, Prakond can no longer make claims against the escrow; it must pursue Seller directly under SPA § 9.2(c).

**Why it matters:** While SPA § 9.5(b) confirms that Specified Refund Liabilities are not subject to the Cap, after the escrow is released Prakond's recovery depends entirely on Kadin's ability and willingness to pay. If Kadin distributes its remaining proceeds or becomes financially distressed, Prakond's unsecured claim for post-Release-Date refund liabilities could go uncollected. Six months may be insufficient for all Ridgeline refund and chargeback processing to complete, particularly if there are consumer protection agency inquiries or class actions.

**Recommended fix:** Extend the Release Date to September 30, 2027 (12 months post-Closing) or tie it to the later of (a) 12 months post-Closing or (b) 30 days after the final resolution of any Governmental Authority inquiry into the Ridgeline refunds. If Kadin resists, at minimum add a provision that the Release Date is automatically extended by 90 days if a Governmental Authority has opened a formal inquiry into the Ridgeline refunds before the Release Date.

---

### 7. Summit Stage Series: Pending Intent-to-Use Application

**Where:** IP Assignment Agreement, Schedule A, Part 1 (Serial No. 99/120,884); § 2.3

**Issue:** The SUMMIT STAGE SERIES mark is a pending intent-to-use application under § 1(b) of the Lanham Act. IP Assignment Agreement § 2.3 provides that the assignment is made "as successor to the portion of the Business to which the mark pertains, which business is ongoing and existing, in compliance with 15 U.S.C. § 1060(a)(1)." However, an intent-to-use application requires a statement of use to be filed (typically within 6 months of the Notice of Allowance, extendable in 6-month increments for up to 3 years total). If the Company fails to file a timely statement of use, the application will lapse and the mark will be lost.

**Why it matters:** The press release identifies Summit Stage Series as part of the acquired portfolio. If the application lapses, Prakond loses the mark and any investment in building it out. The obligation to file the statement of use falls on the Company (now Prakond's subsidiary) post-Closing, but the Company may not have the historical use evidence that Kadin possessed.

**Recommended fix:** (a) Confirm the current status and deadline for the statement of use with the USPTO; (b) require Kadin to deliver all evidence of use (specimens, dates, commercial use documentation) as part of the IP Assignment Agreement § 4.4 tangible delivery or § 6.2 prosecution cooperation; (c) add a specific post-Closing covenant in the IP Assignment Agreement requiring Kadin to cooperate in good faith with the statement of use filing, including executing any declarations needed; (d) consider whether to add the SUMMIT STAGE SERIES application to the list of items for which Kadin's failure to cooperate would constitute a breach of the Purchase Agreement.

---

## MODERATE ISSUES

### 8. Bill of Sale: 90-Day Equipment Removal Period – Consequences of Non-Removal Unclear

**Where:** Bill of Sale § 4.2

**Issue:** Section 4.2 requires Transferee (the Company) to remove all Equipment from Transferor's (Kadin's) Storage Locations within 90 days after the Effective Date. The section is silent on what happens if the Company fails to remove the Equipment by that deadline. Kadin is not expressly obligated to continue storing it, and the Company is not expressly granted a right to continued access after 90 days.

**Why it matters:** The Company will bear the cost and logistics of moving large production equipment (staging, sound, lighting, generators, trailers) from Kadin's warehouses. If the move is delayed (e.g., due to venue scheduling, weather, or resource constraints), the Company could lose access to its own equipment.

**Recommended fix:** Add language to Bill of Sale § 4.2 providing that if Transferee has not removed the Equipment within the 90-day period, Transferor shall continue to store it for an additional 30 days at no charge, and shall give Transferee 15 days' written notice before taking any action with respect to unremoved Equipment. Alternatively, extend the initial removal period to 120 days.

---

### 9. TSA: Weekly Remittance of Ticket Proceeds Creates Cash Flow Delay

**Where:** TSA § 4.5

**Issue:** Provider must remit ticket proceeds "within five Business Days after the end of each week." For a concert and festival business with large ticket sales, this means the Company's cash from ticket sales sits with Kadin for up to 12 days (7 calendar days in the week + 5 Business Days for remittance). During peak on-sale periods or before major events, this could represent significant working capital.

**Why it matters:** Prakond's valuation and funding plan (SPA § 5.4; Board Consent § 6.1) assumed the Company would have access to its ticket proceeds in the ordinary course. A 12-day delay in receiving cash that belongs to the Company could strain working capital, particularly in the months before and after major festival dates.

**Recommended fix:** Amend TSA § 4.5 to require remittance within three Business Days after the end of each week, or (better) daily remittance for events with ticket sales exceeding a threshold (e.g., $500,000). If Kadin resists, at minimum require that the segregated account earn interest for the Company's benefit and that the remittance clock start at the end of the calendar week (Sunday midnight) rather than the end of the business week.

---

### 10. Non-Compete Territory: Confirm Disclosure Schedule

**Where:** SPA § 6.7

**Issue:** The non-compete Territory is defined as "the states listed in Section 6.7 of the Disclosure Schedules." The Disclosure Schedules are not in the review folder. Without confirming the listed states, we cannot assess whether the Territory is adequate to protect Prakond's investment.

**Why it matters:** If the Territory is too narrow (e.g., only the states where the Company currently has active events), Kadin could promote competing festivals in adjacent states where the Company has historically operated or where Prakond plans to expand.

**Recommended fix:** Review Section 6.7 of the Disclosure Schedules to confirm the Territory covers all states in which the Company has operated in the past three years and all states in which Prakond reasonably expects to operate the Business in the next three years. If the Territory is inadequate, negotiate an expansion before Closing (or as a condition to waiving any closing condition).

---

### 11. Press Release Discloses Purchase Price and Financing Structure

**Where:** Press Release § 1.3

**Issue:** The press release states: "The aggregate purchase price is $48,000,000. Of that amount, $12,000,000 has been paid by a subordinated promissory note... The rest has been paid in cash. Prakond Live funded the cash portion from cash on hand and borrowings under its existing credit facilities."

**Why it matters:** While SPA § 6.9 requires mutual consent for public announcements (and the Board Consent § 7.4 authorized the CEO to approve the form), disclosing the specific purchase price, the Seller Note amount, and the funding source (existing credit facilities) provides competitors and the Company's artists, venues, and sponsors with information about Prakond's balance sheet and leverage. This could affect negotiating leverage in future artist and venue agreements. Additionally, the statement that "the rest has been paid in cash" is imprecise—$1.8M is in escrow, not paid to Seller.

**Recommended fix:** The press release has already been issued (dated October 30, 2026), so this is not actionable prospectively. However, (a) confirm that Kadin consented to the specific language disclosing the purchase price and financing structure; (b) going forward, ensure any future public communications about the transaction or the Company's financial condition are reviewed for competitive sensitivity; (c) note the imprecision regarding the escrow for the file.

---

## ADDITIONAL OBSERVATIONS

### 12. SPA § 4.18 (Taxes) Designated as Fundamental Representation

**Where:** SPA § 1.1 ("Fundamental Representations"); Officers' Closing Certificate § 3.1(e)

**Issue:** Including the tax representation among the Fundamental Representations means it survives until 60 days after the applicable statute of limitations expires (potentially 6+ years for federal income tax) and is subject to a cap of the full Purchase Price ($48M) rather than the general $4.8M Cap. This is unusual—tax reps are typically general reps.

**Why it matters:** This is favorable to Prakond. It provides a longer survival period and a higher cap for tax-related claims. However, it also means that any minor inaccuracy in the tax rep (e.g., a small unfiled return or a disputed tax position) could theoretically expose Kadin to a claim up to $48M. This may create friction in post-Closing tax cooperation (SPA Art. X) and could make Kadin reluctant to agree to reasonable tax positions on straddle-period returns.

**Recommended fix:** No change needed—this is favorable to Prakond. Be aware of the dynamic in post-Closing tax matters.

---

### 13. TSA Scope Limitation: No Obligation to Increase Service Volume

**Where:** TSA § 2.2

**Issue:** Provider is "not required to provide any Service in a manner that would require it to hire additional personnel, acquire additional systems or materially increase the volume of a Service beyond that historical level." If the Company's business grows during the 12-month transition (e.g., new festival dates, expanded ticketing), Kadin could refuse to scale services without a negotiated Additional Service under § 2.3.

**Why it matters:** Prakond's strategic rationale (Press Release § 2.1) includes growing the Sablecrest brands. If the transition period coincides with a growth initiative, Kadin's refusal to scale could bottleneck operations.

**Recommended fix:** Add a provision to TSA § 2.2 or § 2.3 requiring Provider to accommodate up to a 20% increase in service volume (measured by ticket transactions, settlement events, or similar metric) at the existing Service Fees, with any increase above 20% subject to the Additional Service negotiation process.

---

### 14. Outside Date: December 15, 2026

**Where:** SPA § 8.1(d)

**Issue:** The outside date is December 15, 2026, approximately 6 weeks after the target Closing Date of October 30, 2026. If any third-party consents (SPA § 7.2(f)) or HSR clearance (SPA § 7.1(a)) are delayed, the parties have limited runway before either side can terminate.

**Why it matters:** For a business with active venue, sponsorship, and ticketing contracts containing change-of-control provisions, obtaining all required consents by mid-December could be tight, particularly if any counterparty is unresponsive or demands modifications.

**Recommended fix:** Confirm the status of all third-party consents listed in the Disclosure Schedule to § 4.6. If any are outstanding, consider negotiating a short extension of the outside date (e.g., to January 15, 2027) or a mechanism for the parties to extend by mutual agreement if the delay is attributable to a third party's failure to respond.

---

## SUMMARY TABLE

| # | Issue | Document / Section | Severity | Action Needed |
|---|-------|-------------------|----------|---------------|
| 1 | Refund indemnity covers only Ridgeline, not all pre-Closing cancellations | LOI ¶ 4.1–4.2; SPA § 9.2(c); Escrow Agmt Ex. B § 3 | **Critical** | Amend SPA / Escrow before Closing |
| 2 | TSA indemnity requires Prakond to cover data breaches caused by Kadin's ordinary negligence | TSA § 7.2 | **Critical** | Amend TSA before Closing |
| 3 | TSA allows Kadin to subcontract ticketing services without Prakond's consent | TSA § 12.3 | **Critical** | Amend TSA before Closing |
| 4 | Seller Note governed by NY law; SPA by DE law | Seller Note § 10.1; SPA § 11.9, 11.12 | Significant | Conform to DE or add clarifying provision |
| 5 | TSA liability cap unclear (*mutatis mutandis* incorporation) | TSA § 8.1; SPA § 9.5(a) | Significant | Clarify in writing |
| 6 | Escrow releases to Seller on April 30, 2027; no coverage after | Escrow Agmt § 1.1, § 6.1 | Significant | Extend Release Date or add Governmental Authority trigger |
| 7 | Summit Stage Series intent-to-use application may lapse | IP Assignment Agmt, Sched. A; § 2.3 | Significant | Confirm USPTO deadline; require Kadin cooperation |
| 8 | Bill of Sale silent on consequences if equipment not removed in 90 days | Bill of Sale § 4.2 | Moderate | Add protection for Company |
| 9 | Ticket proceeds held by Kadin up to 12 days | TSA § 4.5 | Moderate | Shorten remittance period |
| 10 | Non-compete Territory unconfirmed | SPA § 6.7; Disclosure Schedules | Moderate | Review Disclosure Schedules |
| 11 | Press release discloses purchase price and financing | Press Release § 1.3 | Moderate | Note for file; confirm Kadin consent |
| 12 | Tax rep is Fundamental (unusual but favorable) | SPA § 1.1; Officers Cert § 3.1(e) | Note | No action; be aware in post-Closing tax matters |
| 13 | TSA no obligation to scale services with business growth | TSA § 2.2 | Moderate | Add volume threshold |
| 14 | Outside date (Dec 15, 2026) may be tight for consents | SPA § 8.1(d) | Moderate | Confirm consent status; consider extension |

---

*All issues are based solely on the documents in the matter folder. The Disclosure Schedules to the SPA were not provided and should be reviewed to confirm Issues 1, 7, 10, and 14.*