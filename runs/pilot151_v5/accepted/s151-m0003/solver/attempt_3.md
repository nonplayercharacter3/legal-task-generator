# MEMORANDUM

**TO:** Eleanor Vasquez, Partner
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Zupal Interactive / Peivort Games – Asset Purchase: Buyer-Side Exposure Review

---

## I. CRITICAL ISSUES

### 1. Ostrevik Engine License Consent Missing from Required Consents

**Where:** Disclosure Schedule § 4.4 (Consents); APA § 4.4, § 7.2(c); LOI § 6.1

**Issue:** The Disclosure Schedule lists only one Required Consent: PlayVault Digital, Inc.'s consent under § 18.3 of the PlayVault Agreement. The Ostrevik Engine License Agreement (listed as Assigned Contract item 3 in Disclosure Schedule § 2.1(c)) is not accompanied by a Required Consent entry, even though LOI § 6.1 expressly acknowledges that § 14.2 of the Ostrevik License prohibits assignment without Ostrevik Middleware AB's prior written consent.

**Why it matters:** APA § 7.2(c) makes closing conditional on obtaining "each of the Required Consents listed in Section 4.4 of the Disclosure Schedule." Because the Ostrevik consent is not listed there, it is not a closing condition. Zupal could be obligated to close without Ostrevik's consent, leaving the engine license unassigned. The game cannot be built, updated, or operated without the engine. If Ostrevik later asserts the assignment is void, Zupal's only remedy would be an indemnification claim for breach of Seller's § 4.4 representation ("No consent... is required... except for the Required Consents set forth in Section 4.4 of the Disclosure Schedule")—but that claim would be a General Representation claim, subject to the $7.2M cap (§ 9.5(a)), the $360K basket (§ 9.5(c)), and the (problematic) survival period discussed in Issue 2 below.

**Recommendation:** Add the Ostrevik consent to Disclosure Schedule § 4.4 as a Required Consent before signing. Alternatively, if the parties intend for it to be a post-closing item (which would be inadvisable), add a specific closing condition in § 7.2 requiring Ostrevik's written consent. At minimum, add a specific representation in Article IV that the Ostrevik License is assignable to Buyer with consent, and that such consent will be obtained as a condition to closing.

---

### 2. General Representation Survival Period May Expire Before or Immediately After Closing

**Where:** APA § 9.1(b); Disclosure Schedule § 4.11; APA § 1.1 (definition of "Scheduled Content Update")

**Issue:** Section 9.1(b) provides that General Representations survive "until the date that is twelve (12) months after the release of the last Scheduled Content Update." The defined term "Scheduled Content Update" means "each content update... listed in Section 4.11 of the Disclosure Schedule" (APA § 1.1). The last listed update is Season Four ("The Long Dark"), released February 9, 2026 (Disclosure Schedule § 4.11, item 5). Twelve months after that date is **February 9, 2027**.

The Outside Date is March 31, 2027 (APA § 10.1(b)). If closing occurs on or after February 9, 2027, the General Representations will have **already expired** before or at closing, leaving Zupal with no indemnification protection for any General Representation breach (IP, Assigned Contracts, compliance with laws, platform relationships, content updates, taxes, employees, sufficiency of assets, etc.).

**Why it matters:** This is potentially the single most dangerous drafting error in the agreement. The General Representations cover virtually all of the substantive diligence findings. If they expire before closing, the indemnification article is effectively gutted for everything other than Fundamental Representations (organization, authority, title, brokers) and covenant breaches.

**Recommendation:** Amend § 9.1(b) to provide a fixed survival period measured from the Closing Date (e.g., "eighteen (18) months after the Closing Date" or "twelve (12) months after the Closing Date"). If the parties want to tie survival to content updates, the provision should read "twelve (12) months after the release of the last Scheduled Content Update **following the Closing Date**" or should have a floor (e.g., "in no event earlier than eighteen (18) months after the Closing Date").

---

### 3. Bill of Sale Caps Title Claims at the Cap Amount, Overriding the APA's Uncapped Fundamental Representation Treatment

**Where:** Bill of Sale § 3.4; APA § 1.1 ("Fundamental Representations" includes § 4.8); APA § 9.5(b)(i); APA § 11.10 (Order of Precedence)

**Issue:** The APA defines "Fundamental Representations" to include § 4.8 (Title to Purchased Assets) and provides in § 9.5(b)(i) that the Cap does not apply to breaches of Fundamental Representations. However, Bill of Sale § 3.4 states: "Seller's aggregate liability for any claim relating to title to the Purchased Assets shall not exceed the Cap Amount" ($7,200,000).

APA § 11.10 (Order of Precedence) provides that "as to matters of title to and conveyance of the Purchased Assets, the Bill of Sale shall control."

**Why it matters:** The result is that a title defect—precisely the type of claim the parties classified as "Fundamental" and intended to be uncapped—is actually capped at $7.2M. If a third party successfully claims an interest in the Game Assets or IP (e.g., a former contractor asserting ownership of certain art or code), Zupal's recovery is limited to $7.2M regardless of the actual loss.

**Recommendation:** Delete Bill of Sale § 3.4, or amend it to provide that Seller's liability for title claims shall be governed by Article IX of the Purchase Agreement (which would leave Fundamental Representation breaches uncapped). If the parties insist on a separate title cap in the Bill of Sale, it should be at least equal to the Base Purchase Price.

---

### 4. Asymmetric Assignment Clause Allows Seller to Delegate Indemnification Obligations and Be Released

**Where:** APA § 11.4

**Issue:** Section 11.4 provides: "Seller may assign this Agreement, or any of its rights or obligations under this Agreement, in whole or in part, to any Person without the consent of Buyer, and upon any such assignment Seller shall be released from the obligations so assigned." Buyer, by contrast, "may not assign any of its rights or delegate any of its obligations... without the prior written consent of Seller."

**Why it matters:** Seller could assign its indemnification obligations (Article IX), its post-closing covenants (platform transfers, revenue remittance, transition services), or its non-compete obligations to an affiliate or shell entity with no assets, and be fully released. Combined with § 11.14 (Non-Recourse), which limits claims to "the entities that are expressly named as Parties," Zupal's recourse would shift to an unknown, potentially judgment-proof assignee. The Seller Board Consent (§ 10.1–10.2) contemplates that Seller will establish reserves and then distribute remaining proceeds to its members—further reducing Seller's balance sheet available to satisfy indemnification claims.

**Recommendation:** Delete the sentence permitting Seller to assign without Buyer's consent, or at minimum: (a) require Buyer's prior written consent for any assignment of Seller's indemnification or post-closing covenant obligations; (b) provide that an assignment does not release Seller unless the assignee has net worth of at least [specified amount]; or (c) require that any assignee of Seller's obligations provide a guaranty or other security acceptable to Buyer.

---

### 5. No Escrow, Holdback, or Security for Seller's Indemnification Obligations

**Where:** APA § 2.5 (payment at Closing); APA § 9.7 (set-off against Earn-Outs); Seller Board Consent § 10.1–10.2

**Issue:** The full $48M Base Purchase Price is wired at closing. There is no escrow, holdback, letter of credit, or other security to backstop Seller's indemnification obligations. Zupal's only pre-recourse mechanism is the right of set-off against Earn-Out Payments (§ 9.7), which is limited to the $12M aggregate earn-out ceiling and only available if earn-outs are actually triggered.

The Seller Board Consent confirms that Seller will distribute proceeds to its members after establishing reserves for "Excluded Liabilities, the Company's share of Transfer Taxes, the fees and expenses of Company Counsel... pre-Closing compensation and the Company's other known obligations" (§ 10.1). The reserves are for *known* obligations; they do not specifically reserve for indemnification exposure.

**Why it matters:** If a material indemnification claim arises (e.g., an IP infringement claim, a platform contract breach, or a tax liability), Zupal must pursue Seller as a judgment creditor. Given Seller's small-studio profile, the anticipated distribution of proceeds to members, and the assignment clause (Issue 4), collection risk is significant.

**Recommendation:** Negotiate an escrow of a portion of the Base Purchase Price (e.g., 10–15%, or $4.8M–$7.2M) for a period matching the longest survival period, to be released pro rata as the survival period expires. Alternatively, require a parent or member guaranty of Seller's indemnification obligations. At minimum, the set-off right in § 9.7 should be clarified to apply to any amount "payable or becoming payable" to Seller, not just Earn-Out Payments.

---

## II. SIGNIFICANT ISSUES

### 6. "Material Adverse Effect" Not Defined

**Where:** APA § 7.2(e)

**Issue:** The MAC closing condition uses the term "material adverse effect" without a defined term in § 1.1. There are no exclusions (e.g., for general economic conditions, changes in law, or the announcement of the transaction itself).

**Why it matters:** While the condition is for Zupal's benefit (Zupal can walk if a MAC occurs), the absence of a definition creates uncertainty. Delaware courts construe MAC clauses narrowly. Without a definition, Zupal may find it difficult to invoke the condition for a decline that is significant but not catastrophic. Conversely, the lack of exclusions could theoretically allow Seller to argue that any negative development (including those caused by the pendency of the transaction) constitutes a MAC—though this would cut against Seller's interest in closing.

The phrase "including any delisting or suspension of the Acquired Title from any Platform" provides useful specificity for the most likely MAC scenario, but other material declines (e.g., a 30% drop in active users, a key engineer departure, a server outage) are not expressly covered.

**Recommendation:** Add a defined term "Material Adverse Effect" in § 1.1 with appropriate exclusions (general economic/market conditions, changes in Law, the announcement or pendency of the transaction) and include a non-exhaustive list of covered events (material decline in revenue or active users, loss of a Platform, material security breach, departure of a critical personnel group).

---

### 7. Source Code Delivery Protocol Not Documented in the Transaction Documents

**Where:** APA § 3.2(i); Bill of Sale § 5.2; Kickoff Notes § 7.3.3, Action Item 9

**Issue:** The APA requires source code delivery "in accordance with the delivery protocol agreed by the Parties' technical leads" (§ 3.2(i)). The Kickoff Notes record that this protocol was to be "finalized before signing" (Action Item 9, due December 9, 2026). However, no delivery protocol is attached to or referenced in the APA, the Bill of Sale, or any other document in the folder.

**Why it matters:** Without a documented protocol, there is no objective standard against which to measure whether Seller's delivery was complete and adequate. Disputes could arise over whether all branches, build configurations, CI/CD pipelines, environment variables, third-party API keys, and database schemas were properly transferred. Given that the game is a live-service title with complex back-end infrastructure (per Kickoff Notes § 7.2.3), the risk of incomplete delivery is real.

**Recommendation:** Require that the delivery protocol be attached as an exhibit to the APA or the Bill of Sale before signing. At minimum, the protocol should specify: (a) the repositories and branches to be transferred; (b) the format and method of transfer; (c) the credentials and keys to be delivered; (d) the build environment specifications; (e) a verification/acceptance step; and (f) a timeline for completion.

---

### 8. Ancillary Documents (TSA, Assignment and Assumption Agreement, IP Assignment) Not in the Folder

**Where:** APA Exhibits B, C, D; APA § 3.2

**Issue:** The folder contains only the form of Bill of Sale (Exhibit A). The Assignment and Assumption Agreement (Exhibit B), IP Assignment (Exhibit C), and Transition Services Agreement (Exhibit D) are referenced throughout the APA but are not provided for review.

**Why it matters:**
- **IP Assignment (Exhibit C):** This is the primary document effecting the transfer of Intellectual Property. Without reviewing it, we cannot confirm that it properly assigns all categories of IP (patents, trademarks, copyrights, trade secrets, domain names, social media handles), includes a present-tense grant ("hereby assigns"), covers both owned and licensed IP, and includes appropriate further-assurances and recordation provisions.
- **Assignment and Assumption Agreement (Exhibit B):** This effects the transfer of Assigned Contracts and assumption of Assumed Liabilities. We cannot confirm that it properly addresses the mechanics of contract assignment, notice to counterparties, or the scope of assumed liabilities.
- **Transition Services Agreement (Exhibit D):** APA § 6.9 and § 4.16 (Sufficiency of Assets) both depend on the TSA. Without it, we cannot assess whether the services are adequate to maintain the live game during the transition, what the service levels are, what happens if Seller fails to perform, or whether the six-month period is sufficient.

**Recommendation:** Obtain and review all three documents before signing. Flag any inconsistencies with the APA.

---

### 9. R&W Insurance Decision Status Unknown

**Where:** LOI § 4.3; Kickoff Notes § 10.1, Action Item 18

**Issue:** The LOI contemplated that Zupal was "evaluating whether to obtain a buyer-side representations and warranties insurance policy," with a decision expected by November 25, 2026. The APA contains no reference to R&W insurance, no cooperation covenant for underwriting, and no adjustment to the indemnification structure.

**Why it matters:** If Zupal intended to obtain R&W insurance as a backstop to the indemnification (particularly given the cap, basket, and survival issues identified above), the absence of any insurance-related provision in the APA suggests either (a) Zupal decided not to proceed, in which case the indemnification structure is the sole post-closing protection; or (b) the provision was inadvertently omitted. If (b), the underwriter may require specific representations, a cooperation covenant, or an exclusion for known matters that should be addressed in the APA.

**Recommendation:** Confirm with the client whether R&W insurance was obtained. If yes, ensure the APA includes the customary insurance cooperation provisions and that the policy's exclusions are consistent with the Disclosure Schedule. If no, consider whether the indemnification structure (with its cap, basket, and survival issues) provides adequate protection without it.

---

### 10. Zupal Assumes All Pre-Closing Liabilities Under Assigned Contracts

**Where:** APA § 2.3(b)

**Issue:** Section 2.3(b) provides that Buyer assumes "all Liabilities under the Assigned Contracts, whether arising before or after the Closing, including all royalty, revenue share, development fee, milestone and other payment obligations thereunder."

**Why it matters:** This means Zupal inherits any unpaid obligations Seller has under the 13 Assigned Contracts. The financials (Annex 4.5) show significant recurring payments: engine license fees (~$1.1–$1.4M/year), server hosting (~$1.8–$2.2M/year), outsourcing (~$2.4–$3.0M/year), music and voice residuals, and others. If any of these are in arrears at closing, Zupal assumes the debt. The Disclosure Schedule does not disclose any unpaid amounts (Section 4.6 is "None"), but the representation in § 4.6 is that no party "is in material breach or default"—which is a different standard from "all invoices are paid."

**Recommendation:** Add a specific representation that all invoices and payment obligations under the Assigned Contracts have been paid in full through the Agreement Date, or that no amounts are in arrears. Alternatively, add a closing deliverable requiring Seller to provide a payoff statement or certification of no-arrears for each Assigned Contract. Consider a purchase price adjustment mechanism for any pre-closing amounts found to be owed.

---

## III. MODERATE ISSUES

### 11. Post-Closing Revenue Held by Seller Without Security

**Where:** APA § 6.10; Bill of Sale § 8.1

**Issue:** Until platform transfers are complete (which the Kickoff Notes § 7.6.4 indicate may take varying timelines by platform), Seller holds all revenue received for the Acquired Title and must remit it to Buyer within 10 Business Days. There is no escrow, no interest obligation on delayed remittances, and no security for these amounts.

**Why it matters:** If Seller experiences financial difficulty post-closing (plausible given the distribution of proceeds contemplated in the Board Consent), platform revenue in Seller's hands is at risk. The 10-business-day remittance period also creates a working capital float for Seller's benefit.

**Recommendation:** Add a requirement that post-closing platform revenue be deposited into a segregated or escrow account. Add an interest obligation for late remittances. Consider shortening the remittance period to 5 Business Days.

---

### 12. Non-Compete Does Not Cover Non-Action-RPG Uses of Hollow Lantern IP

**Where:** APA § 6.6(a)(i)

**Issue:** The non-compete restricts Seller from developing "any **action role-playing video game** that is marketed as a sequel, prequel, spin-off or spiritual successor to the Acquired Title, or that uses any characters, settings or lore of the Acquired Title." The genre qualifier ("action role-playing video game") means the restriction does not cover other game types (e.g., a mobile puzzle game, a card game, or an anime) that use Hollow Lantern characters or lore.

**Why it matters:** While the IP Assignment should transfer all Hollow Lantern IP to Zupal (making any unauthorized use by Seller an infringement claim rather than a covenant breach), an infringement claim would be subject to the indemnification cap and survival period. The non-compete provides a cleaner, faster remedy (injunctive relief under § 11.11) but only for action RPGs.

**Recommendation:** Broaden § 6.6(a)(i) to cover "any video game, interactive entertainment product, or media property" that uses the Acquired Title's characters, settings, or lore, regardless of genre. Retain the action-RPG-specific restriction for sequel/spin-off marketing as a separate prong.

---

### 13. Earn-Out Period Gap

**Where:** APA § 2.6(a)

**Issue:** The First Earn-Out Period begins "on the first day of the first full calendar month after the Closing Date." If closing occurs mid-month, the revenue generated between the Closing Date and the start of the First Earn-Out Period is excluded from the earn-out calculation.

**Why it matters:** This is a minor point favorable to Zupal (less revenue counted toward the earn-out threshold), but it could create a dispute if Seller argues the period should run from closing. The provision is clear as drafted, so this is more of a negotiation awareness item than a risk.

**Recommendation:** No change needed; the provision is clear and favors Zupal. Be prepared for Seller to raise this in negotiations.

---

### 14. LOI Subsidiary Designation Right Not Carried into APA

**Where:** LOI § 1.3; APA (no corresponding provision)

**Issue:** LOI § 1.3 permitted Buyer to "designate one or more wholly owned subsidiaries to take title to particular Purchased Assets." The APA contains no such provision; all Purchased Assets are to be transferred to Zupal Interactive, Inc. directly.

**Why it matters:** If Zupal's corporate or tax strategy requires holding certain assets (e.g., IP in a separate entity, or platform accounts in a subsidiary) in a subsidiary, the APA as drafted does not permit this without an amendment. This could create post-closing restructuring costs or tax inefficiencies.

**Recommendation:** Confirm with the client whether subsidiary designation is needed. If so, add a provision to the APA (or the IP Assignment) permitting Buyer to designate wholly owned subsidiaries to receive specific categories of Purchased Assets, with no additional consideration or consent required from Seller.

---

### 15. Financial Information Representation Limited to Revenue and Direct Expenses

**Where:** APA § 4.5; Disclosure Schedule § 4.5 and Annex 4.5, Note 1

**Issue:** The Financial Information consists only of "unaudited statements of revenue and direct expenses." Annex 4.5, Note 1 expressly states the statements "are not complete financial statements prepared in accordance with U.S. generally accepted accounting principles, because they omit the balance sheet, the statement of cash flows, general and administrative overhead, income Taxes, interest, and depreciation and amortization."

The representation in § 4.5 is limited to the Financial Information "fairly present[ing] in all material respects the revenue and direct expenses of the Business."

**Why it matters:** Zupal has no representation regarding the Business's balance sheet, cash position, off-balance-sheet obligations, or overall financial condition. In an asset purchase this is somewhat expected (Zupal is buying specific assets, not the entity), but it means that if the Business has hidden liabilities not captured in the "direct expenses" line (e.g., a contingent obligation, a disputed invoice, a regulatory fine), Zupal's protection depends on the general "Excluded Liabilities" framework (§ 2.4) and the indemnification for Excluded Liabilities (§ 9.2(c))—which is excluded from the cap per § 9.5(b)(ii). This is actually favorable: Excluded Liability claims are uncapped. But the practical challenge is identifying and proving that a liability was "excluded" versus an "assumed" liability under an Assigned Contract.

**Recommendation:** Ensure that the boundary between Assumed Liabilities (§ 2.3) and Excluded Liabilities (§ 2.4) is clear in the Assignment and Assumption Agreement. Consider adding a specific representation that, except as disclosed, the Business has no liabilities other than those reflected in the direct expenses of the Financial Information and the Assumed Liabilities.

---

## IV. ITEMS THAT CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE

| # | Item | What's Needed |
|---|------|---------------|
| A | **Ostrevik License full text** | The actual license agreement (Data Room 3.2.1) to confirm the scope of § 14.2's assignment restriction, whether there are change-of-control provisions, royalty escalation clauses, or termination rights triggered by assignment. |
| B | **PlayVault Agreement full text** | To confirm the scope of the consent required under § 18.3, whether PlayVault can impose conditions (e.g., a consent fee, MFN terms, or operational requirements), and the consequences of operating without consent. |
| C | **Northgate Agreement § 12.1** | The Disclosure Schedule characterizes the Northgate transfer as requiring only "notice" (not consent). Confirm that § 12.1 does not in fact require consent or provide Northgate a right to object. |
| D | **Transition Services Agreement (Exhibit D)** | Full form to assess scope, service levels, fees, termination rights, and whether it adequately supports the live game during transition. |
| E | **IP Assignment (Exhibit C)** | Full form to confirm present-tense assignment language, scope of IP covered, further assurances, and recordation mechanics. |
| F | **Assignment and Assumption Agreement (Exhibit B)** | Full form to confirm mechanics of contract assignment, scope of assumed liabilities, and counterparty notice provisions. |
| G | **Source Code Delivery Protocol** | The agreed protocol referenced in APA § 3.2(i) and Bill of Sale § 5.2. |
| H | **R&W Insurance status** | Confirmation from client whether a policy was bound, and if so, the policy terms and any required APA provisions. |
| I | **UCC Lien Search Results** | Action Item 6 (due November 16, 2026) called for lien searches against Peivort. Results not in the folder. Need to confirm no liens exist. |
| J | **Platform Transfer Timelines** | Kickoff Notes Action Item 13 called for mapping platform publisher transfer procedures. Results not in the folder. Need to understand how long transfers will take post-closing to assess the revenue-hold risk (Issue 11). |

---

## V. SUMMARY OF RECOMMENDED ACTIONS BEFORE RETURNING TO SELLER

| Priority | Action |
|----------|--------|
| 1 | Add Ostrevik consent to Disclosure Schedule § 4.4 as a Required Consent and confirm it is a closing condition |
| 2 | Fix § 9.1(b) survival period to run from Closing Date (minimum 12–18 months) |
| 3 | Delete or fix Bill of Sale § 3.4 to avoid capping Fundamental Rep (title) claims |
| 4 | Strike or narrow § 11.4 to prevent Seller from assigning indemnification obligations without Buyer consent |
| 5 | Negotiate escrow or holdback for indemnification (or at minimum, a member/parent guaranty) |
| 6 | Add defined "Material Adverse Effect" term with appropriate scope |
| 7 | Attach source code delivery protocol as an exhibit |
| 8 | Review Exhibits B, C, and D (not in folder) and confirm consistency with APA |
| 9 | Confirm R&W insurance status and add any required provisions |
| 10 | Add representation that all Assigned Contract invoices are paid current |