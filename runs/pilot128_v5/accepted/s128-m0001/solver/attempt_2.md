# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Stoulouth Agronautics Corp. / Vaiveind Holdings LLC – Stock Purchase of Skyfurrow Aerial Systems, Inc.: Issue Identification

---

## ISSUE 1 – CRITICAL: Deemed Waiver of Indemnification Rights Re: FAA Investigation (SPA § 6.8; Disclosure Schedule, Supp. No. 1)

**Where:** Stock Purchase Agreement § 6.8 (Schedule Supplements); Disclosure Schedule, Schedule Supplement No. 1 (delivered October 20, 2026); Buyer Acknowledgment dated November 12, 2026.

**Why it matters:** Section 6.8 provides that if Buyer does not deliver a termination notice within ten (10) Business Days after delivery of a Schedule Supplement, Buyer "shall be deemed to have waived its right to terminate this Agreement with respect to the matters disclosed in such Schedule Supplement **and its right to indemnification under Section 9.2(a) with respect to such matters**," and the Supplement is deemed to have "cured any inaccuracy in or breach of any representation or warranty that otherwise would have existed by reason of such matters."

The Supplement was delivered by email on October 20, 2026. Counting forward, the tenth Business Day falls on or about **November 3, 2026**. Buyer's acknowledgment is dated **November 12, 2026**—approximately nine Business Days after the deadline. The acknowledgment is not a termination notice; it states that Buyer "reserves all rights" and "does not accept Schedule Supplement No. 1 as curing any inaccuracy." However, the contractual waiver in § 6.8 is automatic and does not require Buyer's affirmative acceptance. The "reservation of rights" language in the acknowledgment is unlikely to override the express deemed-waiver mechanism.

The practical effect: if the FAA investigation results in a civil penalty, permit suspension, or revocation after Closing, **Buyer has no indemnification claim under § 9.2(a)** for those losses. The $3.2M escrow and the $6.4M General Cap are unavailable for this exposure.

**Mitigating factor:** The first sentence of § 6.8 states that the Supplement "shall not be deemed to have cured any inaccuracy in or breach of any representation or warranty **for purposes of determining whether the condition set forth in Section 7.2(a) has been satisfied**." Section 3.11(c) (no pending FAA Action) is not a Fundamental Representation, so the bring-down standard is "true and correct in all material respects." A pending FAA investigation into the Company's core Part 137 certificate and Exemption No. 21477A is almost certainly material. Buyer therefore **retains the right to refuse to close** under § 7.2(a) if the investigation is still pending at Closing. But if Buyer closes (or waives the condition), it has no post-closing indemnification for the FAA matters.

**Recommended fix:**
1. Immediately confirm with the deal team whether a termination notice was sent before November 3. If not, the waiver has likely occurred.
2. If the waiver has occurred, negotiate with Seller a **specific indemnity** (outside the § 9.2(a) cap and basket) for losses arising from the FAA investigation, or a **purchase price reduction** reflecting the risk.
3. As an alternative, make the resolution or non-escalation of the FAA investigation a **condition to Closing** (amend § 7.2 to add a new condition, or treat the ongoing investigation as a failure of the § 7.2(a) bring-down).
4. In any event, do not waive the § 7.2(a) closing condition. Buyer should be prepared to walk if the investigation has not been resolved or if the FAA has indicated potential sanction.

---

## ISSUE 2 – CRITICAL: Orrinth Firmware License Not a Closing Condition (SPA §§ 1.1, 6.4, 7.2(d); Disclosure Schedule § 5.2)

**Where:** Disclosure Schedule § 5.2 (Orrinth License); SPA § 1.1 (definition of "Required Consents"); SPA § 7.2(d) (sole third-party consent condition); SPA § 6.4 (covenant to obtain Required Consents).

**Why it matters:** The Orrinth License is the Company's sole source for flight-controller firmware, which is "installed in each unmanned aerial vehicle model that the Company currently manufactures, sells and services" (Disclosure Schedule § 5.2). Section 14.2 of the Orrinth License permits Orrinth to **terminate the license on written notice** upon a change of control effected without Orrinth's prior written consent. The acquisition of 100% of the Shares is a change of control under Section 1.1 of the Orrinth License.

However, "Required Consents" is defined as "the consents listed in Section 7.2(d)" (SPA § 1.1), and § 7.2(d) lists **only** the Prairieline Growers Cooperative consent. The Orrinth consent is not a Required Consent, not a closing condition, and not subject to the § 6.4 covenant to use commercially reasonable efforts to obtain it. If Orrinth terminates the license post-closing, the Company's entire product line would be affected—every drone in the fleet and every new unit manufactured would lack a valid firmware license.

**Recommended fix:**
1. Add the Orrinth consent (or a written confirmation from Orrinth that it will not terminate the license) as an additional condition in § 7.2, or add it to the definition of "Required Consents" so it is covered by § 6.4 and § 7.1(b).
2. In the alternative, require Seller to obtain the Orrinth consent as a **covenant** (add to § 6.4 or create a new section) and make delivery of the consent a **Closing deliverable** under § 2.4(a).
3. If Seller resists, at minimum require a representation that Seller has notified Orrinth and received no objection, and add the Orrinth license to the list of contracts for which Seller covenants to use commercially reasonable efforts to obtain consent.

---

## ISSUE 3 – HIGH: TSA Section 8.1 – Uncapped Indemnity by Recipient for Provider's Negligence (TSA § 8.1)

**Where:** Transition Services Agreement § 8.1 (Indemnification by Recipient).

**Why it matters:** Section 8.1 requires Recipient (the Company, i.e., Buyer's wholly owned subsidiary) to indemnify Provider (Seller) for "all Losses arising out of or relating to Recipient's use of the Services, **including any claim alleging Provider's negligence**, and including third-party claims for crop damage, property damage, personal injury or loss of or damage to aircraft that relate to mapping, field-boundary, flight or application data hosted or processed by Provider."

The last sentence of § 8.1 states: "Recipient's obligations under this Section 8.1 **shall not be subject to the limitations of Section 9.2**"—i.e., this indemnity is **uncapped**.

The asymmetry is extreme:
- Recipient indemnifies Provider for Provider's own negligence (uncapped).
- Provider indemnifies Recipient only for gross negligence, willful misconduct, or material breach (capped at 12 months of Service Fees, ~$1.38M given the 9-month term).

If Seller's negligent data hosting causes a crop-damage claim (e.g., corrupted spray-application records leading to over-application of pesticide), the Company would have to indemnify Seller for the third-party claim. This inverts the normal allocation of risk.

**Recommended fix:**
1. Delete "including any claim alleging Provider's negligence" from § 8.1. Recipient should indemnify Provider only for claims arising from Recipient's own use of the Services, not Provider's negligence in providing them.
2. If Seller insists on retaining some breadth, limit the Recipient indemnity to claims arising from Recipient's instructions or data inputs, and make it subject to the § 9.2 cap.
3. At minimum, add Provider's ordinary negligence to the exclusions from the cap in § 9.3 (currently only gross negligence, willful misconduct, fraud, and § 7 breach are excluded).

---

## ISSUE 4 – HIGH: "Business" Definition Too Narrow for Key Employee Non-Compete (SPA § 1.1; KEA § 5.1; LOI § 6.3)

**Where:** SPA § 1.1 (definition of "Business"); Key Employee Agreement § 5.1 (Non-Competition); Letter of Intent § 6.3.

**Why it matters:** The SPA defines "Business" as "the design, manufacture, sale and servicing of unmanned aerial vehicles for agricultural spraying and seeding **and related hardware**." The KEA non-compete (§ 5.1) prohibits Dr. Okonkwo-Lisle from competing with "the Business (as defined in the Purchase Agreement)."

However, the LOI (§ 6.3) expressly states the agreed non-compete scope is "agricultural drone hardware **and crop-analytics software, including the Insight platform**." The Insight platform is a software/analytics product, not hardware. As drafted, the KEA non-compete may not cover a scenario in which Dr. Okonkwo-Lisle joins or starts a crop-analytics software company that does not manufacture drones. Given that the Insight platform is identified in the KEA Recitals as a core component of her role and a key value driver of the transaction, this is a significant gap.

**Recommended fix:**
1. Amend the SPA definition of "Business" to include "the development, licensing, and sale of crop-analytics software and data services, including the Insight crop-analytics platform," or
2. Amend KEA § 5.1 to define the competitive scope independently of the SPA "Business" definition, using the broader LOI language: "agricultural drone hardware, firmware, and crop-analytics software, including the Insight platform and any successor or derivative product."
3. Option 2 is preferable because it avoids altering the SPA definition, which is used elsewhere (e.g., § 3.16 sufficiency of assets).

---

## ISSUE 5 – HIGH: Post-Closing Cyber Insurance Gap (Disclosure Schedule § 18; Insurance Letter §§ 5.1, 9.3; SPA § 6.12)

**Where:** Disclosure Schedule § 18 (Insurance); Insurance Certificate Cover Letter §§ 5.1, 9.3; SPA § 6.12.

**Why it matters:** The Company's cyber liability and data breach response policy (CCU-ENT-90331, $5M aggregate) is a **Seller enterprise policy** on a **claims-made** basis. It will cease to cover the Company for claims made after the Closing (Disclosure Schedule § 18; Insurance Letter § 5.1). The Company has no stand-alone cyber policy of its own.

During the 9-month TSA period, Seller will continue to host all Customer Flight Data. A Security Incident during that period would trigger the Company's obligation to notify affected customers and potentially regulators. Without cyber insurance, the Company would bear the full cost of breach response (forensics, notification, credit monitoring, regulatory fines, third-party claims) out of pocket.

SPA § 6.12 (second sentence) requires Seller to use commercially reasonable efforts to give the Company "access to occurrence-based policies maintained by Seller for the benefit of the Company with respect to occurrences prior to the Closing." The Insurance Letter (§ 7.3) confirms that **none** of Seller's policies are occurrence-based, rendering this covenant inapplicable.

**Recommended fix:**
1. Require Buyer (or the Company) to bind a stand-alone cyber liability policy effective as of the Closing Date, before Closing occurs. The Insurance Letter (§ 9.3) notes that underwriting submissions have been prepared—request them immediately.
2. Alternatively, add a condition to Closing that the Company has bound replacement cyber coverage with limits no less favorable than the enterprise policy ($5M aggregate).
3. Confirm that the TSA § 7.4 Security Incident reimbursement obligation (Provider reimburses Recipient for investigation, remediation, and notification costs) is enforceable and adequate as a backstop, but do not rely on it as the primary protection given the TSA liability cap issues (see Issue 3).

---

## ISSUE 6 – MODERATE: D&O Tail Policy Quotation Expiration vs. Outside Date (Insurance Letter § 6; SPA § 1.1 "Outside Date")

**Where:** Insurance Certificate Cover Letter § 6.1–6.3; SPA § 1.1 (Outside Date = January 29, 2027); SPA § 6.11.

**Why it matters:** The binding quotation for the 6-year D&O tail policy (Ironbridge Specialty) expires **January 31, 2027**. The Outside Date is **January 29, 2027**. If Closing occurs on or near the Outside Date, the margin is only two days. If the Closing is delayed even slightly beyond January 31 (e.g., due to a last-minute condition failure and a short extension), the quotation lapses and a new quotation would be needed—potentially at a higher premium or with different terms.

Section 6.3 of the Insurance Letter states that if Closing has not occurred by January 22, 2027, Harrowgate will ask Ironbridge to extend, but Ironbridge has only "informally indicated" agreement, conditioned on no material change in claims history. The FAA investigation (Issue 1) could be argued to constitute a change in claims history.

**Recommended fix:**
1. Request that Seller cause the tail to be **bound now** (the premium is a Transaction Expense and is deducted from the Purchase Price, so there is no economic reason to delay). The Insurance Letter (§ 6.2) states the premium is "payable in full at binding and is not refundable once bound."
2. If Seller resists early binding, obtain a **firm written extension** of the quotation through at least March 31, 2027, rather than relying on an informal indication.
3. Track the January 22, 2027 trigger date and ensure Harrowgate makes the extension request promptly if Closing has not occurred by then.

---

## ISSUE 7 – MODERATE: TSA Service Level Gaps for Security Operations and Identity Management (TSA Schedule A, Part 2)

**Where:** Transition Services Agreement, Schedule A, Part 2 (Service Levels).

**Why it matters:** Schedule A sets a 99.5% monthly availability target only for Services A-1 (Customer Flight Data Hosting) and A-2 (Application Hosting). No availability or performance targets are specified for:
- A-3: Identity and Access Management ($9,200/month)
- A-4: Security Operations ($22,800/month)
- A-5: IT Service Desk ($11,400/month)

The help desk has response-time targets (Part 2(c)), but there is no availability percentage and no service credit mechanism for A-3 or A-4. Given that A-4 includes "24x7 security monitoring, log management, vulnerability scanning and incident response" for the systems hosting sensitive Customer Flight Data, the absence of a service level is a gap. If the security monitoring system is down for a week, there is no contractual remedy beyond the general § 2.2 standard of care.

**Recommended fix:**
1. Add a 99.5% (or higher) monthly availability target for Service A-4, with service credits calculated the same way as for A-1 and A-2.
2. Add a response-time or availability target for A-3 (Identity and Access Management), given that a failure here could lock out all users or, worse, leave authentication controls inactive.
3. Clarify that the § 9.3 exclusion from the liability cap (for breach of § 7, including Security Incidents) applies regardless of whether a service level was met.

---

## ISSUE 8 – MODERATE: Interim Financial Statements Omit Statement of Stockholder's Equity (Disclosure Schedule § 6; SPA § 3.6)

**Where:** Disclosure Schedule § 6 (Section 3.6: Financial Statements); SPA § 3.6.

**Why it matters:** The Disclosure Schedule states: "The Interim Financial Statements do not include a statement of stockholder's equity." The Interim Financial Statements are as of June 30, 2026. Without a statement of stockholder's equity, it is difficult to:
- Verify the capitalization representation (§ 3.4) as of the Balance Sheet Date;
- Confirm the accounting treatment of the $1,750,000 dividend paid July 31, 2026 (Disclosure Schedule § 8);
- Assess whether any other equity transactions occurred between the Balance Sheet Date and signing.

The dividend is disclosed, so it is not a hidden liability. But the absence of the equity statement limits Buyer's ability to independently verify the financial position.

**Recommended fix:**
1. Request that Seller provide a statement of stockholder's equity as of June 30, 2026, or a supplemental schedule showing the components of equity and the effect of the July 31 dividend.
2. If Seller refuses, consider adding a specific representation that no equity transactions occurred between the Balance Sheet Date and the signing date other than the disclosed dividend.

---

## ISSUE 9 – MODERATE: Escrow Account FDIC Insurance Gap (Escrow Fee Letter § 4.1; SPA § 2.2(b))

**Where:** Escrow Agent Fee Letter § 4.1 (Permitted Investment); SPA § 2.2(b) (Indemnity Escrow Amount = $3,200,000).

**Why it matters:** The default investment for the Escrow Funds is "a non-interest-bearing demand deposit account at Halvorsen." FDIC insurance is limited to $250,000 per depositor capacity (or $500,000 with certain pass-through arrangements for pooled funds). The $3,200,000 escrow significantly exceeds this limit. If Halvorsen were to fail, up to ~$2.95M of the escrow would be unsecured.

The alternative is the Halvorsen Government Obligations Money Market Fund, which is not FDIC-insured but is invested in short-term government obligations. It carries minimal credit risk but is technically subject to investment risk (including possible loss of principal, per § 4.2).

**Recommended fix:**
1. Elect the **Government Obligations Money Market Fund** option (via the Investment Election form) rather than the demand deposit account. The marginal yield difference is negligible for a 9-month hold, and the government-obligations backing is stronger than an unsecured bank deposit above FDIC limits.
2. Alternatively, confirm whether Halvorsen participates in a 337(c) pass-through insurance arrangement or the Deposit Insurance Fund's special purpose vehicle program that would extend coverage to the full $3.2M.
3. This election should be made at account opening (Escrow Fee Letter § 6.5 requires materials 5 Business Days before Closing).

---

## ISSUE 10 – MODERATE: Cloud Infrastructure Provider Consent Not a Closing Condition (Disclosure Schedule § 5.3; TSA § 2.5)

**Where:** Disclosure Schedule § 5.3 (Cloud Services Arrangements); TSA § 2.5 (Third-Party Consents).

**Why it matters:** The Disclosure Schedule states that the cloud infrastructure and managed security service accounts are "contracted in the name of Seller" and that "the cloud infrastructure provider must be notified of the Company's change in ownership in accordance with its standard enterprise terms." This notification/consent is not a "Required Consent" under the SPA (only Prairieline is listed in § 7.2(d)), and it is not a Closing condition.

TSA § 2.5 requires Provider to use "commercially reasonable efforts" to obtain the consent, and if it cannot, the Parties will "cooperate in good faith to implement a reasonable alternative arrangement." But this is a post-closing covenant, not a pre-closing condition. If the cloud provider refuses to extend service to the Company post-closing, the TSA cannot be performed, and the Company would lose access to all Customer Flight Data and its customer portal on day one.

**Recommended fix:**
1. Require Seller to obtain the cloud provider's written consent (or confirmation of no objection) **before Closing** and deliver it as a Closing deliverable under § 2.4(a).
2. Alternatively, add it as a condition to Closing in § 7.2.
3. If Seller resists, at minimum require a representation that the cloud provider has been notified and has not objected, and confirm the status of the notification during the week before Closing.

---

## ISSUE 11 – MODERATE: Permits Expiring Before Outside Date (Disclosure Schedule § 12; SPA § 1.1 "Outside Date")

**Where:** Disclosure Schedule § 12 (Section 3.11(b): Permits); SPA § 1.1 (Outside Date = January 29, 2027).

**Why it matters:** Two permits expire **December 31, 2026**:
- Illinois Pesticide Business License (IL-PB-118402)
- Kansas Commercial Applicator Business License (KS-AB-2240)

The Disclosure Schedule states that renewal applications have been filed and "each license continues in effect while its renewal application is pending." If Closing occurs after December 31, 2026 (which is possible given the Outside Date of January 29, 2027), the Company would be operating on the strength of the pending-renewal continuation provision. If a renewal is denied or delayed past the Closing, the Company could lose the ability to conduct pesticide application operations in Illinois or Kansas.

**Recommended fix:**
1. Confirm the status of both renewal applications before Closing. If either has been approved, request updated permit documentation as a Closing deliverable.
2. If either is still pending at Closing, add a specific representation (or closing certificate) that the licenses remain in effect under the pending-renewal provision and that no adverse action has been taken.
3. Consider whether the loss of either permit would constitute a Material Adverse Effect (it likely would, given that the Company is qualified to do business in both states per Disclosure Schedule § 3).

---

## ISSUE 12 – LOW: SPA § 6.12 Second Sentence Is Inapplicable (SPA § 6.12; Insurance Letter § 7.3)

**Where:** SPA § 6.12 (Insurance Matters, second sentence); Insurance Certificate Cover Letter § 7.3.

**Why it matters:** SPA § 6.12 provides: "From and after the Closing, Seller shall use commercially reasonable efforts to cause the Company to have access to occurrence-based policies maintained by Seller for the benefit of the Company with respect to occurrences prior to the Closing." The Insurance Letter (§ 7.3) confirms that **none** of Seller's policies are occurrence-based. This covenant is therefore inapplicable and provides no protection.

This is not harmful to Buyer (the Company's own occurrence-based policies—CGL, Products, Aviation, Umbrella, Workers' Comp—remain in force), but it creates a false sense of security. The only Seller-maintained policies that covered the Company (cyber and D&O) are claims-made, and the Company loses access to both at Closing (mitigated by the D&O tail, but not the cyber policy—see Issue 5).

**Recommended fix:** No action required, but be aware that this covenant provides no substantive protection. Do not rely on it in discussions with Seller regarding pre-closing occurrences.

---

## ISSUE 13 – LOW: KEA "Good Reason" Trigger Tied to Insight Platform Leadership (KEA § 4.4(b))

**Where:** Key Employee Agreement § 4.4 (Good Reason definition, clause (b)).

**Why it matters:** Good Reason includes "a material diminution in Executive's title, authority, duties or responsibilities, **including removal of her leadership of the Insight crop-analytics platform**." This is a specific, objectively verifiable trigger. If Buyer's post-closing integration involves reassigning the Insight platform to a different reporting line (e.g., under Buyer's own technology organization), Dr. Okonkwo-Lisle could resign for Good Reason and trigger:
- 12 months' Base Salary ($345,000)
- Unpaid Retention Bonus installments (up to $600,000)
- COBRA premiums for 12 months
- Accrued Obligations

Total potential exposure: ~$1M+ in severance plus the loss of the key employee.

**Recommended fix:**
1. This is a negotiated term and likely cannot be changed at this stage. However, flag it to the integration team: any reorganization that removes Dr. Okonkwo-Lisle from direct leadership of the Insight platform will trigger Good Reason.
2. If a reorganization is planned, consider whether it can be structured so that she retains "leadership" (e.g., as head of the combined platform including Buyer's existing analytics products) to avoid the trigger.
3. Document the scope of her "leadership" responsibilities at Closing to create a baseline for any future Good Reason claim.

---

## ISSUE 14 – LOW: Shared Services Arrangement Is Unwritten (Disclosure Schedule § 21.1; SPA § 6.7)

**Where:** Disclosure Schedule § 21.1 (Related Party Transactions); SPA § 6.7 (Resignations; Intercompany Arrangements).

**Why it matters:** The Shared Services Arrangement under which Seller provided IT, data hosting, and administrative services to the Company pre-closing is described as "unwritten." SPA § 6.7 provides that "all Contracts between the Company, on the one hand, and Seller or any of its Affiliates, on the other hand, shall be terminated as of the Closing." An unwritten arrangement may not qualify as a "Contract" under the SPA definition (which includes "all other agreements, commitments and legally binding arrangements, whether written or oral"). In practice, the TSA replaces the arrangement, so the operational risk is low. But if there are any disputed intercompany balances or obligations under the unwritten arrangement, the termination language in § 6.7 may not cleanly resolve them.

**Recommended fix:**
1. Confirm that all intercompany receivables and payables under the Shared Services Arrangement are settled or cancelled before the Measurement Time (as required by § 6.7).
2. Request a written confirmation from Seller that no obligations survive the Closing under the Shared Services Arrangement other than those assumed by the TSA.

---

## ISSUE 15 – LOW: Bill of Sale Joint Physical Count Timing (Bill of Sale, Schedule 1, preamble)

**Where:** Bill of Sale, Schedule 1 (preamble to Parts A–E).

**Why it matters:** Schedule 1 states that quantities "will be confirmed by a joint physical count by Seller and the Company within five (5) Business Days before the Closing Date." If the count reveals discrepancies (missing drones, parts, or tooling), there is no specified mechanism for resolving them before Closing. The SPA does not address what happens if the physical count fails to confirm the scheduled quantities.

**Recommended fix:**
1. Ensure the joint physical count is completed well before the anticipated Closing Date (not at the last minute) to allow time to resolve any discrepancies.
2. Add a provision (or side letter) stating that if the count reveals missing items, Seller shall (a) replace them at Seller's cost before Closing, or (b) the Purchase Price shall be reduced by the fair market value of the missing items.
3. Confirm that the count includes verification of the Onboard Data (memory cards, SSDs) in each test drone, not just the physical hardware.

---

## ITEMS I CANNOT RESOLVE FROM THE DOCUMENTS

| # | Item | Reason |
|---|---|---|
| A | **Status of Prairieline consent** | SPA § 7.2(d) makes this a closing condition, but no document in the folder confirms whether the consent has been obtained, is in negotiation, or what terms Prairieline is requesting. The Disclosure Schedule (§ 5.1) identifies the need but not the status. |
| B | **Status of FAA investigation** | Supplement No. 1 states the Company submitted its response on October 16, 2026, and that no proposed penalty or enforcement action had been issued "as of the date of this Supplement" (October 20, 2026). No document reflects any subsequent development. We need to confirm the current status before Closing. |
| C | **Status of Orrinth notification/consent** | No document in the folder indicates whether Seller has notified Orrinth of the change of control or whether Orrinth has responded. |
| D | **Status of cloud provider notification** | Disclosure Schedule § 5.3 identifies the need, but no document confirms whether the notification has been made or the provider's response. |
| E | **Status of Illinois and Kansas permit renewals** | Disclosure Schedule § 12 states applications are "pending" as of the original Disclosure Schedule date (September 15, 2026). No document confirms whether they have been approved. |
| F | **Form of Escrow Agreement (Exhibit A to SPA)** | Referenced throughout but not included in the folder. I have not been able to review the escrow release mechanics, dispute procedures, or the Escrow Agent's rights regarding unpaid fees. |
| G | **Full text of the Orrinth License and Prairieline Agreement** | Only summarized in the Disclosure Schedule. The actual change-of-control and anti-assignment provisions, termination rights, and consent standards have not been reviewed. |
| H | **Confidentiality Agreement dated March 18, 2026** | Referenced in LOI § 10 but not in the folder. May contain obligations relevant to post-closing information handling. |

---

## SUMMARY OF RECOMMENDED ACTIONS BEFORE NEXT CALL WITH SELLER'S COUNSEL

| Priority | Action |
|----------|--------|
| 1 | Address the § 6.8 deemed waiver: negotiate a specific indemnity for the FAA investigation or add a closing condition requiring its resolution. |
| 2 | Add Orrinth consent (or no-termination confirmation) as a closing condition or Required Consent. |
| 3 | Revise TSA § 8.1 to delete the uncapped indemnity for Provider's negligence. |
| 4 | Broaden the non-compete scope in the KEA to expressly include the Insight platform and crop-analytics software. |
| 5 | Bind replacement cyber insurance effective at Closing. |
| 6 | Confirm status of: Prairieline consent, FAA investigation, Orrinth notification, cloud provider notification, IL/KS permit renewals. |
| 7 | Bind the D&O tail now or obtain a firm quotation extension. |
| 8 | Elect the money market fund for the escrow account. |
| 9 | Add service levels for TSA Services A-3 and A-4. |
| 10 | Schedule the joint physical count of Seller-Held Assets with adequate lead time. |