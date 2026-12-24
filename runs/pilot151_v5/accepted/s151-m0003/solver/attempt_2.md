# MEMORANDUM

**TO:** Eleanor Vasquez, Partner
**FROM:** Associate, Corporate / M&A Group
**DATE:** December 16, 2026
**RE:** Zupal Interactive / Peivort Games – Buyer-Side Exposure Analysis of Deal Documents

---

## Purpose

You asked for a review of all six documents in the matter folder to identify where the deal documents leave Zupal Interactive, Inc. ("Zupal" or "Buyer") exposed in its proposed asset purchase from Peivort Games LLC ("Peivort" or "Seller"). This memo lists each issue, cites the relevant document and section, explains why it matters, and recommends a fix. Items that cannot be resolved from the documents alone are flagged at the end.

---

## Critical Issues

### 1. Ostrevik Engine License Consent Omitted from Required Consents

**Where:** Disclosure Schedule, Section 4.4 (Consents); compare LOI, Section 6.1; APA, Sections 4.4, 6.3, and 7.2(c).

**Issue.** The LOI expressly identifies that Section 14.2 of the Ostrevik Engine License Agreement prohibits assignment without Ostrevik Middleware AB's prior written consent, and states that "the Transaction will require the consent of Ostrevik to the assignment of the Ostrevik License to Buyer" (LOI § 6.1). The Ostrevik License is an Assigned Contract (Disclosure Schedule § 2.1(c), item 3). Yet the Disclosure Schedule's Section 4.4 lists only one Required Consent: PlayVault's. The Ostrevik consent does not appear anywhere in the consent section.

**Why it matters.** Three provisions of the APA key off the "Required Consents" definition (APA § 1.1): the Section 4.4 representation (no consent needed other than those listed), the Section 6.3 efforts covenant (Seller must use commercially reasonable efforts to obtain each Required Consent), and the Section 7.2(c) closing condition (each Required Consent must be obtained). Because the Ostrevik consent is not a Required Consent, none of these protections apply to it. If Ostrevik withholds or delays consent, Zupal has no contractual lever to compel it, no closing condition to walk away, and no indemnification trigger tied to a failed consent effort. Worse, if the deal closes without Ostrevik's consent, Zupal would be operating the game on an unlicensed engine—a catastrophic IP and contractual exposure.

**Recommended fix.** Add the Ostrevik consent to Section 4.4 of the Disclosure Schedule as a Required Consent. Confirm that the Ostrevik License's anti-assignment clause is accurately summarized (we have not seen the license itself in the folder—see Open Items). If Seller resists making it a closing condition, at minimum add a specific representation in Section 4.6 that the Ostrevik License contains no anti-assignment restriction, or that consent has been obtained, and a covenant that Seller will use best efforts (not merely commercially reasonable efforts) to obtain it before a date certain.

---

### 2. Asymmetric Assignment Clause Allows Seller to Delegate Indemnity and Walk Away

**Where:** APA, Section 11.4.

**Issue.** Section 11.4 provides: "Seller may assign this Agreement, or any of its rights or obligations under this Agreement, in whole or in part, to any Person without the consent of Buyer, and upon any such assignment Seller shall be released from the obligations so assigned." By contrast, Buyer may not assign without Seller's consent.

**Why it matters.** Seller's post-closing obligations include the indemnification covenant (Article IX), the non-competition and non-solicitation covenants (Section 6.6), the confidentiality covenant (Section 6.7), the platform transfer cooperation covenant (Section 6.10), and the further assurances covenant (Section 6.13). If Seller assigns its indemnification obligation to an affiliate, a newly formed entity, or any other person with no assets, Zupal's right to recover is rendered illusory. The release language makes this worse: once assigned, Seller is out entirely. The LOI contained a mutual no-assignment-without-consent provision (LOI § 18.3), so this is a material departure from the agreed commercial terms.

**Recommended fix.** Delete the second and third sentences of Section 11.4. Replace with a mutual no-assignment clause: neither Party may assign without the other's prior written consent, except that either Party may assign to a successor in connection with a merger, acquisition of all or substantially all of its assets, or similar transaction, provided the assignee assumes all obligations in writing. If Seller insists on assignment flexibility, limit it to assignments of rights (not obligations) and require that any assignee of obligations be an entity with net worth no less than Seller's and that Seller remain jointly liable.

---

### 3. Bill of Sale Caps Title Claims at the Cap Amount, Overriding the Fundamental Reps Carve-Out

**Where:** Bill of Sale, Section 3.4; APA, Sections 9.5(b)(i), 11.10, and 1.1 (definition of "Fundamental Representations").

**Issue.** Section 9.5(b)(i) of the APA excludes breaches of Fundamental Representations from the $7,200,000 Cap Amount. Section 4.8 (Title to Purchased Assets) is a Fundamental Representation. However, Bill of Sale Section 3.4 states: "Seller's aggregate liability for any claim relating to title to the Purchased Assets shall not exceed the Cap Amount." APA Section 11.10 (Order of Precedence) provides that for "matters of title to and conveyance of the Purchased Assets," the Bill of Sale controls over the body of the Agreement.

**Why it matters.** A title defect in the Purchased Assets—for example, a cloud on the IP chain of title, an undisclosed security interest, or a third-party ownership claim—would be capped at $7.2 million instead of being uncapped. Given that the entire deal is predicated on clean title to the game's IP, this is a significant reduction in protection. The practical effect is that the "Fundamental Representation" label on Section 4.8 is hollow for title claims because the Bill of Sale overrides the uncapped treatment.

**Recommended fix.** Delete Bill of Sale Section 3.4, or amend it to provide that Seller's liability for title claims is not subject to the Cap Amount to the extent the claim arises from a breach of Section 4.8 of the APA. Alternatively, amend APA Section 11.10 to carve out indemnification limitations from the "title" precedence rule, so that the Bill of Sale controls only the mechanics of conveyance, not the scope of remedies.

---

### 4. General Representation Survival Period Expires Approximately Two Months After Signing

**Where:** APA, Section 9.1(b); Disclosure Schedule, Section 4.11.

**Issue.** Section 9.1(b) provides that General Representations survive "until the date that is twelve (12) months after the release of the last Scheduled Content Update." The defined term "Scheduled Content Update" (APA § 1.1) means each update "listed in Section 4.11 of the Disclosure Schedule." The last entry in that section is Season Four ("The Long Dark"), released February 9, 2026. The survival date is therefore February 9, 2027—approximately 56 days after the Agreement Date of December 15, 2026.

**Why it matters.** All General Representations—including financial information (§ 4.5), assigned contracts (§ 4.6), intellectual property (§ 4.7), litigation (§ 4.9), compliance with laws and data privacy (§ 4.10), content updates (§ 4.11), platform relationships (§ 4.12), taxes (§ 4.13), employees (§ 4.15), and sufficiency of assets (§ 4.16)—cease to provide an indemnification basis after February 9, 2027. If Zupal discovers, for example, that a contractor's IP assignment is defective, that a platform agreement was in breach, or that a data privacy violation occurred, it will have no indemnification remedy (other than for Fundamental Reps or fraud) once that date passes. For a live-service game where issues often surface gradually, a ~2-month survival window is far too short.

**Recommended fix.** Amend Section 9.1(b) to provide a fixed survival period of eighteen (18) or twenty-four (24) months after the Closing Date for General Representations. If Seller insists on tying survival to content updates, the provision should reference the last Scheduled Content Update released before the Closing Date plus a fixed tail (e.g., 12 months after the later of the Closing Date or the release of the last pre-Closing Scheduled Content Update). At minimum, survival should not expire before the end of the first Earn-Out Period.

---

## Significant Issues

### 5. Source Code Delivery Protocol Referenced but Not Finalized or Attached

**Where:** APA, Section 3.2(i); Kickoff Meeting Notes, Section 7.3.3 and Action Item 9.

**Issue.** Section 3.2(i) requires delivery of source code, build environments, credentials and access keys "in accordance with the delivery protocol agreed by the Parties' technical leads." The kickoff notes confirm that this protocol was to be "finalized before signing so that it can be referenced in the definitive agreement" (Notes § 7.3.3), with a target date of December 9, 2026 (Action Item 9). The APA is dated December 15, 2026, but no protocol is attached as an exhibit or incorporated by reference to a dated document.

**Why it matters.** Without an agreed protocol, "delivery" is undefined. Disputes could arise over what constitutes complete delivery (e.g., which repositories, which environments, whether CI/CD pipelines must be migrated, whether secrets must be rotated). Seller could argue it has met its obligation by providing read access to a repository while Zupal argues it needs full build-environment parity. Because this is a closing deliverable, a dispute could delay or jeopardize the Closing.

**Recommended fix.** Finalize the source code delivery protocol and attach it as an exhibit to the APA (or the Bill of Sale) before the Closing. The protocol should specify: (a) the list of repositories and environments to be transferred; (b) the format and method of transfer; (c) credential rotation requirements; (d) acceptance testing criteria; and (e) a timeline for completion relative to the Closing Date.

---

### 6. Zupal Assumes Pre-Closing Liabilities Under Assigned Contracts Without a Representation That They Are Paid

**Where:** APA, Section 2.3(b); Disclosure Schedule, Section 4.6.

**Issue.** Section 2.3(b) provides that Buyer assumes "all Liabilities under the Assigned Contracts, whether arising before or after the Closing, including all royalty, revenue share, development fee, milestone and other payment obligations thereunder." The Disclosure Schedule's Section 4.6 entry is "None," meaning Seller discloses no exception to its representation that the Assigned Contracts are in full force and effect and that neither party is in material breach. However, "no material breach" is not the same as "all amounts due have been paid." A contract can be in force with no material breach while still having unpaid invoices (e.g., a royalty that is 30 days past due but not yet in "material" breach under the contract's cure period).

**Why it matters.** The Financial Information (Annex 4.5) shows significant recurring direct expenses: engine license fees (~$1.2–$1.4M/year), server hosting (~$1.8–$2.2M/year), outsourcing (~$2.4–$3.0M/year), and music/voice residuals. If any of these are accrued but unpaid at Closing, Zupal inherits them by operation of Section 2.3(b). There is no specific representation that all amounts due under Assigned Contracts through the Agreement Date have been paid.

**Recommended fix.** Add to Section 4.6 (or as a new sub-section) a representation that, as of the Agreement Date, all amounts due and payable by Seller under the Assigned Contracts have been paid in full, or disclose any amounts that are accrued but unpaid in the Disclosure Schedule. Alternatively, add a provision in Section 2.3(b) carving out pre-Closing amounts that were due and payable before the Closing but not yet paid, and requiring Seller to pay them or credit them against the purchase price.

---

### 7. Player Data Transfer Is Qualified by Transferability With No Fallback or Representation

**Where:** APA, Section 2.1(d); Bill of Sale, Section 2.3; APA, Section 4.10.

**Issue.** Section 2.1(d) includes "all Player Data, community and customer lists, and accounts and storefront listings on each Platform, to the extent transferable." The Bill of Sale repeats the qualifier (Section 2.3). The data privacy representation in Section 4.10 covers Seller's compliance with law and its privacy policies, but does not represent that all Player Data is in fact transferable to a new controller/processor.

**Why it matters.** If platform terms (e.g., PlayVault's or Northgate's developer agreement) or data protection laws (e.g., GDPR, if EU player data is implicated) prevent transfer of certain categories of Player Data, Zupal simply does not receive them. There is no breach of any representation, no indemnification trigger, and no specific remedy. For a live-service game, player data (account data, purchase history, progression) is operationally critical. A gap in data transfer could disrupt the player experience at Closing.

**Recommended fix.** Add a specific representation in Section 4.10 (or a new section) that, to Seller's Knowledge, all Player Data is transferable to Buyer under applicable Law and the terms of each Platform agreement, and identify in the Disclosure Schedule any categories of Player Data that are not transferable and the legal basis for the restriction. Add a covenant requiring Seller to use commercially reasonable efforts to obtain any consents or authorizations needed to effect the transfer of Player Data.

---

### 8. R&W Insurance Decision Not Reflected in the APA

**Where:** LOI, Section 4.3; Kickoff Meeting Notes, Section 10.1 and Action Item 18.

**Issue.** The LOI states that Zupal is "evaluating whether to obtain a buyer-side representations and warranties insurance policy" and that if it does, "the Parties will discuss in good faith any corresponding adjustment to the indemnification structure" (LOI § 4.3). The kickoff notes record that Zupal expected to decide by November 25, 2026 (Notes § 10.1; Action Item 18). The APA as drafted contains no reference to R&W insurance, no adjustment to the cap or basket, and no cooperation covenant for underwriting.

**Why it matters.** If Zupal has obtained (or intends to obtain) R&W insurance, the indemnification structure in Article IX may need to be adjusted to avoid overlap or to reflect the insurance tower (e.g., reducing the cap to the retention, or adding a covenant requiring Seller to cooperate with the insurer's underwriting and claims process). If Zupal has not obtained insurance, the current cap of $7.2M (15% of deal value) is the sole financial protection for General Rep breaches, which is thin for a $48M deal with a live-service game carrying ongoing regulatory and IP risk.

**Recommended fix.** Confirm with the client whether R&W insurance has been placed. If yes, negotiate the corresponding adjustment to Article IX now (before going back to Seller) and add a cooperation covenant. If no, consider whether the cap should be increased or whether additional specific indemnities (e.g., for data privacy or IP infringement) should be carved out of the cap.

---

### 9. "Material Adverse Effect" Used in Closing Condition But Not Defined

**Where:** APA, Section 7.2(e).

**Issue.** Section 7.2(e) conditions Buyer's obligation to close on the absence of "any event, occurrence or development that, individually or in the aggregate, has had or would reasonably be expected to have a material adverse effect on the Business, the Acquired Title or the Purchased Assets, taken as a whole, including any delisting or suspension of the Acquired Title from any Platform." The term "material adverse effect" is not defined in Article I.

**Why it matters.** Without a definition, the standard is uncertain. Seller could argue that a 10% revenue decline, a minor server outage, or a single negative press article does not constitute a "material adverse effect." The phrase "taken as a whole" (a "MAE basket" concept) further raises the bar. For a live-service game, the most likely MAE triggers—player churn, a platform policy change, a content update reception failure—are fact-specific and could be litigated. The explicit inclusion of "delisting or suspension" helps, but other significant adverse events (e.g., a material data breach, a key developer departure, a platform API change that breaks the game) are left to judicial interpretation.

**Recommended fix.** Add a definition of "Material Adverse Effect" in Section 1.1 that (a) excludes general economic or industry conditions, (b) excludes changes in law, (c) specifies that the effect must be material to the Business taken as a whole and not merely to a single component, and (d) carves in (i.e., expressly includes) a material data security breach, the departure of the Game Director or Technical Director, and any material adverse change in the Title's standing with a Platform. Alternatively, if the parties prefer not to define the term, add a non-exhaustive list of examples in Section 7.2(e) itself.

---

### 10. Consent Requirements for Other Assigned Contracts Not Addressed

**Where:** Disclosure Schedule, Section 4.4; APA, Section 4.4.

**Issue.** Section 4.4 of the APA represents that no consent is required except for the Required Consents in Disclosure Schedule Section 4.4. That section lists only PlayVault. The remaining Assigned Contracts—Ostrevik License, Cirrowave Hosting, Lumenpath Anti-Cheat, Telescribe Analytics, Harrow & Finch Music, two Voice Performance Agreements, Greyfen Art Studio MSA, Polyglot Bridge Localization, Watchlight Community Services, and Tessellate QA Labs—are not addressed. If any of them contains an anti-assignment clause requiring consent, the Section 4.4 representation is false as of the Agreement Date.

**Why it matters.** A breach of Section 4.4 would give Zupal an indemnification claim, but (a) it is a General Representation subject to the short survival period in Issue 4, (b) it is subject to the $7.2M cap, and (c) the practical problem—being assigned a contract the counterparty can void—may not be fully remediable by money damages. The contract could be terminated by the counterparty upon discovering the unauthorized assignment.

**Recommended fix.** Before responding to Seller, complete the contract review (Action Item 17 in the kickoff notes: contract summary chart due November 30) and identify every Assigned Contract with an anti-assignment or change-of-control provision. Add each required consent to Disclosure Schedule Section 4.4. For contracts requiring only notice, confirm the notice provision and timeline. If any consent is difficult to obtain, consider whether that contract should be removed from the Assigned Contracts list or whether a specific closing condition should be added.

---

## Moderate Issues

### 11. Non-Compete Is Narrowly Drafted

**Where:** APA, Section 6.6(a)(i).

**Issue.** The non-compete prohibits Seller from developing "any action role-playing video game that is marketed as a sequel, prequel, spin-off or spiritual successor to the Acquired Title, or that uses any characters, settings or lore of the Acquired Title." This is limited to (a) a specific genre (action RPG) and (b) games marketed as related to or using Hollow Lantern's IP. Seller could develop a fantasy action RPG, a different genre entirely, or even an action RPG with similar gameplay mechanics, so long as it is not "marketed as" a spiritual successor and does not use the specific characters, settings or lore.

**Why it matters.** The primary value of the non-compete is to prevent Seller from launching a direct competitor that siphons off the Hollow Lantern player base during the Earn-Out Period (when Zupal's revenue—and thus the earn-out dynamic—matters most). A narrow covenant may not achieve that goal if Seller pivots to a similar-but-distinct title.

**Recommended fix.** Broaden Section 6.6(a)(i) to cover "any video game that is materially similar in genre, gameplay mechanics or target audience to the Acquired Title" during the Restricted Period, or at minimum add "any video game that incorporates substantially similar gameplay systems, character archetypes or world-building elements as the Acquired Title." If Seller resists, the current language is acceptable as a floor, but the client should understand the limitation.

---

### 12. Seller Retains Source Code Access During Transition Services Period

**Where:** Bill of Sale, Section 5.2; APA, Section 6.9.

**Issue.** Bill of Sale Section 5.2 permits Seller to retain a copy of the source code "to the extent necessary to perform services under the Transition Services Agreement" (up to six months post-Closing per APA § 6.9). The scope of "necessary" is not defined.

**Why it matters.** During the TSA period, Seller (a non-compete party with a financial interest in the earn-out) has access to Zupal's most sensitive technical asset. If the TSA scope is broad (e.g., "live-operations support"), Seller could argue it needs source code access for bug fixes, hotfixes, or performance monitoring. This creates a confidentiality and competitive risk.

**Recommended fix.** In the TSA (which we have not yet seen—see Open Items), limit Seller's source code access to specific, enumerated tasks (e.g., production hotfixes only, with Zupal approval). Require that any source code access be through a controlled environment with logging, and that Seller's personnel accessing the code be limited to named individuals. Add a specific confidentiality and non-use covenant in the TSA that is separate from and supplementary to APA Section 6.7.

---

### 13. Financial Information Is Unaudited and Omits the Balance Sheet

**Where:** Disclosure Schedule, Section 4.5 and Annex 4.5, Note 1.

**Issue.** The Financial Information consists of unaudited statements of revenue and direct expenses only. Note 1 to Annex 4.5 expressly states they are "not complete financial statements prepared in accordance with U.S. generally accepted accounting principles, because they omit the balance sheet, the statement of cash flows, general and administrative overhead, income Taxes, interest, and depreciation and amortization."

**Why it matters.** The representation in APA Section 4.5 is correspondingly narrow: it covers only "revenue and direct expenses." Zupal has no representation about Seller's liabilities, cash position, off-balance-sheet obligations, or overall financial condition. In an asset purchase this is less critical than in a stock purchase (Zupal is not inheriting Seller's balance sheet), but it does mean that if Seller is financially distressed, its ability to honor the indemnification obligation is impaired. Combined with Issue 2 (Seller can assign and be released), this amplifies the recovery risk.

**Recommended fix.** Request a balance sheet or statement of net assets as of a recent date, even if unaudited. Add a representation that Seller has no undisclosed liabilities that would materially impair its ability to perform its obligations under the APA (including indemnification). Consider requiring a parent or member guaranty of Seller's indemnification obligations, or an escrow of a portion of the purchase price.

---

### 14. No Requirement for Updated Disclosure Schedule at Closing

**Where:** APA, Sections 3.2, 7.2, and 6.4.

**Issue.** The Disclosure Schedule is delivered at signing (APA § 1.1, definition of "Disclosure Schedule"). There is no requirement for Seller to deliver an updated or supplemental Disclosure Schedule at Closing. Seller's obligation between signing and closing is to give notice of events that would make a representation untrue (Section 6.4), but this is a notice obligation, not a schedule-update obligation.

**Why it matters.** If a new issue arises between signing and closing (e.g., a new litigation threat, a platform policy change, a data incident), Seller must notify Zupal under Section 6.4, but the representation is still measured against the original Disclosure Schedule. Zupal's protection is the bring-down condition in Section 7.2(a) (reps true at closing) and the right to terminate under Section 10.1(c). However, if the issue is below the "material" threshold for a General Rep but still significant, Zupal may be locked into the deal without a clear indemnification path (because the rep was "true" as qualified by materiality, even though the underlying fact changed).

**Recommended fix.** Add to Section 3.2 a requirement that Seller deliver an updated Disclosure Schedule at Closing reflecting all matters that would be disclosed if the representations were made as of the Closing Date. This is a standard "bring-down schedule" and provides a clean record for post-closing indemnification claims.

---

## Open Items (Cannot Be Resolved from the Documents Alone)

| # | Item | Why It's Open |
|---|---|---|
| A | **Ostrevik Engine License terms** | The license itself is not in the folder. We rely on the LOI's summary of Section 14.2. Need to confirm the exact anti-assignment language, whether consent can be conditioned, and what happens if consent is withheld (termination right? fee? most-favored-nations?). |
| B | **Transition Services Agreement (Exhibit D)** | Not in the folder. Need to review scope, service levels, fee, term, termination rights, and source code access provisions. |
| C | **Assignment and Assumption Agreement (Exhibit B)** | Not in the folder. Need to confirm the mechanics of contract assignment, liability assumption, and whether it addresses the pre-closing payment gap (Issue 6). |
| D | **IP Assignment (Exhibit C)** | Not in the folder. Need to confirm it covers all categories of IP, includes past-infringement rights, and is consistent with the Bill of Sale's IP provisions. |
| E | **R&W insurance status** | The client's decision (due November 25 per kickoff notes) is not documented in the folder. Need to confirm whether a policy was bound and, if so, the tower structure. |
| F | **Source code delivery protocol** | Was it finalized by the December 9 target? If so, where is it? If not, it needs to be completed before Closing. |
| G | **Platform agreement anti-assignment / change-of-control clauses** | The PlayVault and Northgate agreements are in the data room but not in the folder. Need to confirm whether the PlayVault consent (the only Required Consent) is the only platform consent needed, and whether Northgate's notice-only requirement is accurate. |
| H | **UCC lien search results** | Action Item 6 (order UCC searches) was due November 16. Results not in the folder. Need to confirm no liens exist before Closing. |
| I | **Seller's financial condition / ability to indemnify** | No balance sheet or credit information provided. Given the assignment clause (Issue 2), Zupal's indemnification recovery depends on Seller's (or its assignee's) solvency. |

---

## Summary of Recommended Actions Before Responding to Seller

1. **Correct the Disclosure Schedule** to add the Ostrevik consent as a Required Consent (Issue 1) and to address consent requirements for all other Assigned Contracts (Issue 10).
2. **Rewrite Section 11.4** to eliminate Seller's unilateral assignment-and-release right (Issue 2).
3. **Fix the Bill of Sale / APA precedence conflict** on title claim caps (Issue 3).
4. **Extend the General Rep survival period** to a commercially reasonable duration (Issue 4).
5. **Finalize and attach the source code delivery protocol** (Issue 5).
6. **Add a pre-closing payments representation** for Assigned Contracts (Issue 6).
7. **Add a Player Data transferability representation** (Issue 7).
8. **Confirm R&W insurance status** and adjust Article IX if necessary (Issue 8).
9. **Define "Material Adverse Effect"** or add illustrative examples to Section 7.2(e) (Issue 9).
10. **Request the missing exhibits** (TSA, Assignment and Assumption Agreement, IP Assignment) for review before the next turn.