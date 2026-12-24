# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Ropeind Vertical Services, Inc. / Brovex Lift Group LLC – Acquisition of Kestrune Elevator Maintenance, Inc.: Issue Identification and Recommended Fixes

---

## I. CRITICAL ISSUES

### 1. CabinPulse IP Assignment – Automatic Reversion on Change of Control

**Where:** `ip_assignment_agreement_cabinpulse.md`, §8.2 (Certain Transactions) and §1.4 (definition of "Change of Control"); cross-referenced in `letter_of_intent.md` §10.1(d) and `stock_purchase_agreement.md` §4.13.

**Issue:** The IP Assignment Agreement between Penwarden Controls LLC ("Assignor") and Kestrune ("Assignee"), dated March 18, 2022, provides in §8.2 that if Assignee undergoes a Change of Control without Assignor's prior written consent, **all right, title and interest in the CabinPulse Platform and other Assigned IP automatically reverts to Assignor**, without any obligation to refund consideration already paid. "Change of Control" is defined in §1.4(a) to include the acquisition of more than 50% of Assignee's outstanding equity. The SPA transaction—Buyer's acquisition of 100% of Kestrune's shares—is squarely within this definition.

Section 8.3 requires Assignee to give Assignor written notice of any proposed Change of Control at least 30 days before completion. **No document in the folder evidences that notice was given or that Penwarden's consent was obtained.** The SPA's closing conditions (§7.2) include the Brooklyn Depot Lease landlord consent (§7.2(e)) but contain no condition or covenant addressing Penwarden's consent. The SPA's "No Conflicts" representation (§4.3) carves out matters "set forth in Section 4.3 of the Disclosure Schedule," but we do not have the Disclosure Schedule in the folder, and no other document addresses this point.

**Why it matters:** The CabinPulse platform is the Company's remote-monitoring system deployed across its entire maintenance portfolio (LOI §10.1(d); IP Assignment Recital A). If the reversion is triggered at closing, Buyer loses the platform it is paying $48.5M to acquire, and the $2,750,000 already paid to Penwarden ($1,850,000 closing payment + three $300,000 deferred installments, all due by March 18, 2025) is forfeited. The reversion is automatic—no court order or Penwarden action is required. This could gut the value of the transaction.

**Recommended fix:**
- Immediately confirm whether Penwarden's consent has been obtained or whether the Disclosure Schedule addresses the Change of Control provision.
- If not, add a closing condition to SPA §7.2 requiring delivery of Penwarden's written consent (or a waiver of the reversion right) before Closing.
- Add a covenant in SPA Article VI requiring Seller to use commercially reasonable efforts to obtain such consent, analogous to §6.3(a) (which addresses only the Brooklyn Depot Lease).
- As a fallback, negotiate a specific indemnity in the SPA for losses arising from the IP reversion, carved out from the cap (similar to the Specified Litigation carve-out in §9.5(f)).
- Confirm that all three deferred installments have in fact been paid; if any remain unpaid, §8.5 (maintenance of trademark and domain) is still in effect and the reversion risk is compounded.

---

### 2. Escrow Release Date Shortened from 18 Months to 6 Months

**Where:** `letter_of_intent.md` §4.3 (18 months); `escrow_agreement.md` §4.1 (6 months); `stock_purchase_agreement.md` §9.1 (references "Escrow Release Date" as defined in the Escrow Agreement).

**Issue:** The LOI provided that the Indemnity Escrow Amount "will be released to Seller on the date that is 18 months after the Closing." The Escrow Agreement §4.1 defines the "Escrow Release Date" as "the date that is six (6) months after the Closing Date." Because SPA §9.1 ties the survival of all representations and warranties to the Escrow Release Date, the effective survival period for Seller's reps has been cut from 18 months to 6 months.

**Why it matters:** Buyer's primary security for post-closing indemnification claims is the $4.85M escrow. Releasing it at 6 months means:
- Buyer has only 6 months to discover and assert claims based on Seller's representations (e.g., undisclosed liabilities, tax issues, elevator code compliance problems, material contract breaches).
- After 6 months, any unreleased escrow funds belong to Seller, and Buyer must pursue Seller directly for any remaining claims—against a seller that will have already received $37.65M in cash plus the return of the escrow.
- The Whitcombe Tower litigation is ongoing; 6 months may be insufficient to assess the full scope of pre-closing maintenance deficiencies that could give rise to additional claims under §9.2(e).

**Recommended fix:**
- Amend Escrow Agreement §4.1 to restore the 18-month release date contemplated in the LOI.
- If Seller resists a full 18 months, consider a staggered release (e.g., 50% at 6 months, 50% at 18 months), with the second tranche held for Specified Litigation and §9.2(e) claims.
- Ensure SPA §9.1 is conformed to whatever release schedule is agreed.

---

### 3. Survival of Fundamental Representations and Tax Representations Reduced to 6 Months

**Where:** `letter_of_intent.md` §5.3 (Fundamental Reps and Tax Reps survive until 60 days after applicable statute of limitations); `stock_purchase_agreement.md` §9.1 (all reps, including Fundamental and Tax, survive only until the Escrow Release Date).

**Issue:** SPA §9.1 provides that "all of the representations and warranties of Seller contained in this Agreement, **including the Fundamental Representations** and the representations and warranties set forth in Section 4.10 (Compliance with Laws; Permits; Licensing), Section 4.11 (Elevator Code Compliance) and **Section 4.17 (Taxes)**... shall survive the Closing until 11:59 p.m. Eastern Time on the Escrow Release Date." The LOI §5.3 provided that Fundamental Representations and Tax representations would survive until 60 days after the expiration of the applicable statute of limitations (potentially 6+ years for tax, indefinite for Fundamental Reps).

**Why it matters:**
- **Tax:** New York State and City tax audits can occur years after the close. If a pre-closing tax issue (e.g., uncollected sales and use tax on maintenance services, which is specifically addressed in §4.17(f)) surfaces after 6 months, Buyer has no indemnification recourse against Seller.
- **Fundamental Reps:** If there is a defect in title to the Shares or a capitalization issue that is not discovered until after 6 months, Buyer's claim is time-barred.
- **Elevator Code Compliance (§4.11):** DOB violations or missed inspection filings that surface after 6 months cannot be the basis of an indemnification claim.

**Recommended fix:**
- Amend SPA §9.1 to restore the LOI's survival structure: Fundamental Representations and Tax Representations survive until 60 days after the applicable statute of limitations; general reps survive for 18 months (or whatever period is agreed for the escrow release).
- At minimum, carve Tax Representations (§4.17) and Fundamental Representations out of the 6-month cap and give them the longer survival period from the LOI.

---

### 4. Side Letter Narrows "Specified Litigation" – Whitcombe Tower Owner Action Brought Back Inside the Cap

**Where:** `stock_purchase_agreement.md` §1.1 ("Specified Litigation" = "all Actions arising out of or relating to the Whitcombe Tower Incident"); `side_letter.md` §2 (redefines "Specified Litigation" for all purposes of the Purchase Agreement to mean only *Dellacroix v. Kestrune*, Index No. 152847/2026); `stock_purchase_agreement.md` §9.5(f) (cap and deductible do not apply to "the Specified Litigation"); `letter_of_intent.md` §7.3 (cap and deductible do not apply to "the Whitcombe Tower Incident").

**Issue:** The SPA defines "Specified Litigation" broadly to cover all actions arising from the Whitcombe Tower Incident. This includes both (i) the *Dellacroix* personal injury action and (ii) the *Whitcombe Tower Owner LLC* action (breach of maintenance contract, contractual indemnification, property damage, and loss of rental income—Index No. 158113/2026, per SPA §4.9(ii)). Section 9.5(f) carves out "the Specified Litigation" from the $242,500 deductible and the $4,850,000 cap.

However, Side Letter §2 redefines "Specified Litigation" to mean **only** the *Dellacroix* action. Because SPA §11.12 gives the Side Letter first priority over the SPA, the narrower definition controls. The practical effect is:

- The *Dellacroix* action (personal injury): outside the cap and deductible. ✓
- The *Whitcombe Tower Owner LLC* action (property damage, loss of rental income, contractual indemnification): **inside** the $242,500 deductible and the $4,850,000 cap. ✗

The LOI §7.3 contemplated that **all** Whitcombe Tower Incident losses would be outside the cap. The *Whitcombe Tower Owner LLC* action involves claims for property damage and loss of rental income that could easily exceed $4.85M for a major Manhattan building.

**Why it matters:** If the *Whitcombe Tower Owner LLC* action results in a judgment or settlement of, say, $8M, Buyer's recovery from Seller would be limited to $4,850,000 (the cap), less the $242,500 deductible. Buyer would bear over $3M of the loss. Under the LOI, the full $8M would have been recoverable from Seller.

**Recommended fix:**
- Amend Side Letter §2 to restore the SPA's broader definition of "Specified Litigation" (all Actions arising out of or relating to the Whitcombe Tower Incident), or alternatively add the *Whitcombe Tower Owner LLC* action to the Side Letter's definition.
- Confirm that SPA §9.5(f) then properly carves both actions out of the cap and deductible.
- If Seller insists on the narrow definition for other reasons (e.g., to limit its defense obligations under §9.4(b)), negotiate a separate carve-out in §9.5(f) that references the Whitcombe Tower Incident directly rather than relying on the "Specified Litigation" defined term.

---

## II. SIGNIFICANT ISSUES

### 5. Uncapped Buyer Indemnity for Guaranteed Contracts

**Where:** `side_letter.md` §3.2–3.4 and Annex A (six Guaranteed Contracts); `stock_purchase_agreement.md` §11.12 (Side Letter has priority).

**Issue:** Side Letter §3.2 requires Buyer (and the Company) to indemnify Seller against **all** Losses arising from any Guaranteed Contract, any Seller Guaranty, or any demand under any Seller Guaranty. Section 3.4(a) expressly provides that this obligation "shall not be subject to any cap, deductible or other limitation, including those set forth in Section 9.5 of the Purchase Agreement." Section 3.4(b) provides that it survives until all Guaranty Releases are obtained and all claims are resolved.

The six Guaranteed Contracts (Annex A) are major building maintenance agreements at 410 Lexington Avenue, 88 Pine Street, 1 Fulton Ridge Plaza, 2350 Grand Concourse, 37-18 Northern Boulevard, and 600 West 34th Street. If any of these buildings experiences an elevator incident or the Company's performance is challenged, and the Guaranty Beneficiary calls the Seller Guaranty, Buyer must indemnify Seller for the full amount—uncapped.

**Why it matters:** This is a potentially unlimited liability for Buyer. A single major elevator failure at one of these buildings (particularly the high-profile Manhattan addresses) could result in a guaranty call of several million dollars. The LOI §8.4 contemplated that guaranty treatment "will be addressed in the Definitive Agreements" but did not signal an uncapped Buyer indemnity.

**Recommended fix:**
- Negotiate a cap on Buyer's indemnity under Side Letter §3, tied to the face amount of the applicable Seller Guaranty or a multiple thereof.
- At minimum, require that Buyer's indemnity be subject to the same insurance offset provision as SPA §9.5(d) (i.e., reduced by insurance proceeds actually received).
- Clarify that Buyer's indemnity is limited to losses that Seller would not otherwise bear (i.e., if the Company's own insurance covers the loss, Buyer should not also be liable).
- Consider whether the 90-day release deadline in §4.1 should be extended, given the number of Guaranty Beneficiaries (six) and the complexity of obtaining releases.

---

### 6. Seller Note – Judgment Event of Default Could Be Triggered by Whitcombe Tower Litigation

**Where:** `seller_note.md` §7.1(f) (Judgments); `stock_purchase_agreement.md` §4.9 (pending Whitcombe Tower actions).

**Issue:** Seller Note §7.1(f) provides that an Event of Default occurs if "one or more final judgments for the payment of money in an aggregate amount exceeding $5,000,000... are entered against Maker or the Company and remain unsatisfied, unvacated and unstayed for sixty (60) consecutive days." The *Whitcombe Tower Owner LLC* action involves claims for property damage and loss of rental income at a major Manhattan building. A judgment in excess of $5M is a realistic possibility.

If such a judgment is entered against the Company and remains unsatisfied for 60 days (e.g., while insurance coverage is being litigated or while the Company appeals), it triggers an Event of Default on the Seller Note. The consequences include:
- Default interest at 10% (8% + 2%) on the full $6M principal (Seller Note §3.3);
- Seller's right to accelerate the Note (Seller Note §8.1(b));
- Seller's right to collect costs and attorneys' fees (Seller Note §8.3).

**Why it matters:** Buyer could be forced to pay the entire $6M Seller Note (plus default interest and fees) as a direct consequence of a pre-closing incident that Seller has already indemnified Buyer for under SPA §9.2(c). This creates a circular exposure: Seller indemnifies Buyer for the Whitcombe Tower loss, but the same loss triggers a default that accelerates Buyer's payment obligation to Seller.

**Recommended fix:**
- Amend Seller Note §7.1(f) to exclude from the judgment default threshold any judgment that is the subject of an indemnification claim under the Purchase Agreement (i.e., if Seller is obligated to indemnify Buyer for the judgment, it should not simultaneously be able to accelerate the Note).
- Alternatively, increase the judgment threshold from $5M to an amount that makes a Whitcombe Tower judgment unlikely to trigger it (e.g., $10M or $15M).
- Add a provision that the 60-day unsatisfied period is tolled while an indemnification claim related to the judgment is pending under the Purchase Agreement.

---

### 7. Seller Note – Cross-Acceleration Threshold

**Where:** `seller_note.md` §7.1(c).

**Issue:** An Event of Default occurs if the Senior Debt "or any other Indebtedness of Maker or any of its Subsidiaries for borrowed money in an aggregate principal amount exceeding $5,000,000" is accelerated and not rescinded within 30 days. If Buyer has other significant debt facilities (which is likely, given the size of the transaction), an acceleration of any such facility over $5M triggers cross-default on the Seller Note.

**Why it matters:** This could create a cascade: a technical default on an unrelated Buyer facility → cross-acceleration → Seller Note default → Seller accelerates the $6M Note → Buyer must pay $6M on short notice. The $5M threshold is relatively low for a company making a $48.5M acquisition.

**Recommended fix:**
- Increase the cross-acceleration threshold to $10,000,000 or tie it to a materiality qualifier (e.g., only if the accelerated debt exceeds a stated percentage of Buyer's total assets).
- Add a cure period or grace period specific to cross-acceleration (the current 30-day rescission window may be insufficient if the underlying default is subject to its own cure period).

---

### 8. Seller Note – Sale of Company Triggers Default

**Where:** `seller_note.md` §7.1(g).

**Issue:** An Event of Default occurs if Maker "sells, transfers or otherwise disposes of, directly or indirectly, a majority of the capital stock of the Company or all or substantially all of its assets, to any Person that is not Maker or a Subsidiary of Maker, unless all Obligations are paid in full at or before that disposition."

**Why it matters:** This limits Buyer's strategic flexibility. If Buyer acquires Kestrune and then wishes to sell it to a third party (e.g., as part of a portfolio rationalization or to a strategic buyer) within the 24-month Note term, Buyer must first pay off the entire $6M Note plus accrued interest. This effectively makes the Note non-transferable in a divestiture scenario and could depress the value Buyer could realize in a flip transaction.

**Recommended fix:**
- Amend §7.1(g) to permit a sale of the Company so long as the buyer assumes the Note or the sale proceeds are sufficient to pay it off (i.e., add an exception for sales where the Note is assumed by the transferee or paid from sale proceeds).
- Alternatively, shorten the maturity date or add a provision that the Note is automatically paid off from the proceeds of any sale of the Company.

---

### 9. Escrow Agreement – Split Jurisdiction for Disputed Disbursements

**Where:** `escrow_agreement.md` §5.2 (Final Order must be from a Delaware court) and §10.1 (Delaware governing law); `stock_purchase_agreement.md` §11.8–11.9 (New York governing law and exclusive New York jurisdiction for indemnification claims).

**Issue:** If Buyer and Seller cannot agree on Joint Written Instructions for a disputed escrow disbursement, the only judicial mechanism is a "Final Order" from a Delaware court (Escrow Agreement §5.2). However, the underlying indemnification claim would be litigated in New York under New York law (SPA §11.8–11.9). This creates a split: the merits of the indemnification claim are determined in New York, but the enforcement mechanism against the escrow funds requires a separate Delaware proceeding.

**Why it matters:** Buyer could win its indemnification claim in New York but still face delay and additional cost in obtaining a Delaware order to release the escrow funds. The Delaware court may decline to re-litigate the merits and simply enforce the New York judgment, but this adds time and expense. Conversely, if the escrow is released to Seller at the 6-month mark (see Issue 2) before the New York litigation is resolved, the Final Order mechanism is moot.

**Recommended fix:**
- Amend Escrow Agreement §5.2 to permit a Final Order from any court of competent jurisdiction, including the New York courts specified in SPA §11.9.
- Alternatively, add a provision that a final, non-appealable New York judgment in favor of Buyer constitutes a sufficient basis for the Escrow Agent to disburse, without requiring a separate Delaware order.

---

### 10. Specified Litigation Defense – Counsel Selection Favors Seller

**Where:** `stock_purchase_agreement.md` §9.4(b), last sentence.

**Issue:** The final sentence of §9.4(b) provides: "The Specified Litigation shall be defended by the Company, with counsel reasonably acceptable to **Seller**, at Seller's expense, and Seller shall have the right to participate therein at its own expense."

For general third-party claims under §9.4(b), the Indemnifying Party's counsel must be "reasonably acceptable to the **Indemnified Party**" (i.e., Buyer/Company). But for the Specified Litigation, the standard is flipped: counsel must be acceptable to **Seller** (the Indemnifying Party), not to the Company (the Indemnified Party).

**Why it matters:** The Company (Buyer's subsidiary) is the named defendant in both Whitcombe Tower actions. Having defense counsel selected by the adverse party (Seller) rather than by the company being defended creates a structural conflict. Seller's interests may diverge from the Company's (e.g., Seller may want to settle quickly to limit its indemnification exposure, while the Company may want to litigate to preserve insurance coverage or challenge liability).

**Recommended fix:**
- Amend the last sentence of §9.4(b) to require that counsel be "reasonably acceptable to the Company" (or "reasonably acceptable to Buyer"), consistent with the general rule in the first part of §9.4(b).
- If Seller insists on having input (given it is funding the defense), use a "mutually acceptable" standard or provide that counsel must be acceptable to the Company, with Seller entitled to reasonable consultation.

---

## III. MODERATE ISSUES

### 11. Seller Note – Monthly Reporting Burden

**Where:** `seller_note.md` §6.3.

**Issue:** Buyer must deliver to Seller, within 30 days after each month-end: (a) the Company's unaudited balance sheet, income statement, and cash flow statement (CFO-certified); and (b) a schedule of all maintenance contracts over $50,000, identifying any entered into, renewed, terminated, or not renewed during the month. Additionally, within 120 days after fiscal year-end, Buyer must deliver audited consolidated financial statements.

**Why it matters:** This is a significant ongoing administrative burden. The monthly contract schedule in particular gives Seller detailed visibility into the Company's revenue base and customer relationships for the full 24-month Note term. While the 5-year non-compete (SPA §6.8) mitigates competitive risk, the information could still be used by Seller to monitor the Company's performance or to support a claim that Buyer is not operating the business in good faith.

**Recommended fix:**
- Reduce the contract reporting to quarterly rather than monthly.
- Limit the financial reporting to annual audited statements plus quarterly unaudited statements (rather than monthly).
- Add a confidentiality obligation on Seller with respect to the reported information, consistent with SPA §6.7.

---

### 12. Side Letter – 90-Day Deadline for Guaranty Releases

**Where:** `side_letter.md` §4.1.

**Issue:** Buyer must use commercially reasonable efforts to obtain a Guaranty Release for each of the six Seller Guaranties "within ninety (90) days after the Closing Date." The releases require action by six different Guaranty Beneficiaries (building owners/associates), each of whom may require Replacement Credit Support.

**Why it matters:** Ninety days is aggressive for obtaining six third-party consents, particularly if any Guaranty Beneficiary requires a credit enhancement (letter of credit, performance bond) from Buyer or an Affiliate. If Buyer cannot obtain all releases within 90 days, it is in breach of the Side Letter (which has priority over the SPA under §11.12), and Seller could assert a claim for damages. The Side Letter does not specify the consequence of missing the deadline, but the general indemnification in SPA §9.3(b) (breach of covenants) could be invoked.

**Recommended fix:**
- Extend the deadline to 180 days.
- Clarify that the standard is "commercially reasonable efforts" (which it already is) and that Buyer is not in breach if a Guaranty Beneficiary unreasonably withholds consent despite Buyer's good-faith efforts, including the offer of Replacement Credit Support.
- Add a provision that if a release is not obtained within the deadline, the related Seller Guaranty remains in effect and Seller's cooperation obligations under §4.2 continue, but Buyer's indemnity under §3.2 is the exclusive remedy (i.e., Seller cannot claim separate damages for the delay).

---

### 13. SPA – Consent Fee Cap May Prevent Landlord Consent

**Where:** `stock_purchase_agreement.md` §6.3(a) (consent fee cap of $10,000) and §7.2(e) (landlord consent as closing condition).

**Issue:** Section 6.3(a) provides that "neither Seller nor the Company shall be required to pay any consent fee in excess of $10,000 in the aggregate." Section 7.2(e) makes the landlord's written consent under the Brooklyn Depot Lease a condition to Buyer's closing obligation. If the landlord (Atlantic Yardside Realty LLC) demands a consent fee exceeding $10,000, Seller is not required to pay it, but the consent may not be forthcoming, and the closing condition fails.

**Why it matters:** The Brooklyn Depot at 1180 Flushing Avenue is the Company's service depot and parts warehouse—critical operational infrastructure. If the landlord uses the consent as leverage to extract a higher fee or to renegotiate lease terms, the transaction could be delayed or the condition could fail, giving either party termination rights under §8.1.

**Recommended fix:**
- Increase the consent fee cap to a more realistic amount (e.g., $25,000–$50,000) or remove the cap for the Brooklyn Depot Lease specifically.
- Add a covenant requiring Seller to negotiate in good faith with the landlord and not to refuse a reasonable consent fee.
- Consider whether the condition in §7.2(e) should be subject to a "reasonably satisfactory" standard rather than an absolute requirement (it currently says the consent "shall have been received and shall be in full force and effect"—there is no materiality qualifier).

---

### 14. SPA – Broadened MAE Exclusions

**Where:** `prior_draft_stock_purchase_agreement.md` §1.1 (MAE definition); `stock_purchase_agreement.md` §1.1 (MAE definition).

**Issue:** The final SPA's MAE definition adds three exclusions not present in the prior draft: (i) "political conditions" (added to "general economic conditions"), (ii) "changes in financial or securities markets in general," and (iii) "acts of war, sabotage or terrorism." While each has a disproportionate-effect carve-out, the additions broaden the scope of events that will not constitute an MAE.

**Why it matters:** In the current regulatory environment for NYC elevator maintenance (e.g., potential changes to DOB requirements, new safety mandates, or political pressure following the Whitcombe Tower Incident), the "political conditions" and "changes in applicable Laws" exclusions could shield significant adverse developments from constituting an MAE. This weakens Buyer's ability to walk away under the MAE closing condition (§7.2(c)) or to claim a breach of the "Absence of Certain Changes" representation (§4.8(a)).

**Recommended fix:**
- Narrow the "political conditions" exclusion to exclude political actions specifically targeting the elevator industry or the Company.
- Add a carve-out from the "changes in applicable Laws" exclusion for laws that specifically increase the Company's compliance costs or restrict its operations (e.g., new DOB licensing requirements, mandatory modernization deadlines).
- At minimum, ensure the disproportionate-effect standard is applied relative to the Company's specific circumstances, not just the industry generally.

---

### 15. Key Employee Agreement – Good Reason Triggered by Removal as Elevator Agency Director

**Where:** `key_employee_agreement_teague.md` §7.4 (Good Reason definition, clause (b)).

**Issue:** "Good Reason" includes "a material diminution in her title, duties or authority, including her removal as the Company's designated Elevator Agency Director other than for Cause." If Buyer, post-closing, decides to restructure the Company and appoint a different Elevator Agency Director (for reasons other than Cause—e.g., the new director has broader experience, or Buyer wants to consolidate the role), this constitutes Good Reason.

**Why it matters:** A Good Reason resignation triggers: 12 months of continued Base Salary ($265,000), pro rata Annual Bonus (up to ~$79,500), and 12 months of COBRA premiums. More importantly, if Teague resigns for Good Reason, the Company must find and qualify a replacement Elevator Agency Director to maintain its DOB registration—a process that could take months and during which the Company's ability to perform elevator work could be impaired.

**Recommended fix:**
- This is less of a "fix" and more of a planning consideration. Buyer should be aware that removing Teague as EAD for non-Cause reasons has significant financial and operational consequences.
- If Buyer anticipates a possible restructure, consider negotiating with Teague (or her counsel) to clarify that a good-faith reassignment of the EAD role to another qualified individual within the Company, with no reduction in compensation or status, does not constitute Good Reason.
- Ensure the Company has a succession plan for the EAD role before closing.

---

## IV. SUMMARY TABLE

| # | Issue | Document(s) | Severity |
|---|-------|-------------|----------|
| 1 | CabinPulse IP auto-reversion on Change of Control | IP Assignment §8.2; SPA (no consent condition) | **Critical** |
| 2 | Escrow release shortened to 6 months (from 18) | Escrow Agreement §4.1; LOI §4.3 | **Critical** |
| 3 | Fundamental & Tax rep survival reduced to 6 months | SPA §9.1; LOI §5.3 | **Critical** |
| 4 | Whitcombe Tower Owner action brought inside cap | Side Letter §2; SPA §9.5(f); LOI §7.3 | **Critical** |
| 5 | Uncapped Buyer indemnity for Guaranteed Contracts | Side Letter §3.2–3.4 | Significant |
| 6 | Judgment default ($5M) triggerable by Whitcombe Tower litigation | Seller Note §7.1(f) | Significant |
| 7 | Cross-acceleration threshold ($5M) | Seller Note §7.1(c) | Significant |
| 8 | Sale of Company triggers Note default | Seller Note §7.1(g) | Significant |
| 9 | Split jurisdiction (DE escrow / NY merits) | Escrow Agreement §5.2, §10.1; SPA §11.9 | Significant |
| 10 | Specified Litigation counsel acceptable to Seller, not Company | SPA §9.4(b) | Significant |
| 11 | Monthly reporting to Seller | Seller Note §6.3 | Moderate |
| 12 | 90-day Guaranty Release deadline | Side Letter §4.1 | Moderate |
| 13 | $10K consent fee cap vs. landlord consent condition | SPA §6.3(a), §7.2(e) | Moderate |
| 14 | Broadened MAE exclusions | SPA §1.1 vs. Prior Draft §1.1 | Moderate |
| 15 | Good Reason triggered by EAD removal | Key Employee Agreement §7.4(b) | Moderate |

---

## V. RECOMMENDED NEXT STEPS

1. **Immediately** confirm the status of Penwarden's consent to the Change of Control (Issue 1). If consent has not been obtained, this must be resolved before Closing or the transaction should not proceed.
2. Prepare a mark-up of the Escrow Agreement (Issue 2), SPA §9.1 (Issue 3), and Side Letter §2 (Issue 4) for delivery to Seller's counsel.
3. Review the Seller Note covenants and events of default (Issues 6–8) and propose amendments.
4. Assess the practical feasibility of the Guaranty Release timeline (Issue 12) and the Brooklyn Depot Lease consent process (Issue 13).
5. Confirm with the client whether the 8% interest rate on the Seller Note was affirmatively negotiated or whether it was a placeholder from the form (LOI §6.2 said "to be agreed"). At 8% on $6M, the interest cost is $480,000 over the 24-month term.