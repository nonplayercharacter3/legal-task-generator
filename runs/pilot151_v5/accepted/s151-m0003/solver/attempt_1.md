# MEMORANDUM

**TO:** Eleanor Vasquez, Partner
**FROM:** Associate, Corporate / M&A Group
**DATE:** [Current]
**RE:** Zupal Interactive / Peivort Games – Buyer-Side Exposure Analysis of Deal Documents

---

## Summary

I have reviewed all six documents in the matter folder: the Asset Purchase Agreement (APA), the Letter of Intent (LOI), the form of Bill of Sale, the Seller Disclosure Schedule, the kickoff meeting notes, and the Seller's board and member consent. The following issues leave Zupal exposed. I have ordered them by severity.

---

## 1. Ostrevik Engine License Consent Omitted from Required Consents

**Where:** APA § 4.4 (Consents representation); Disclosure Schedule § 4.4 (Required Consents); LOI § 6.1; Kickoff Notes § 7.2.3–7.2.4

**Issue.** LOI § 6.1 expressly states that § 14.2 of the Ostrevik Engine License Agreement "prohibits Seller from assigning or transferring the Ostrevik License, or any of its rights under it, without the prior written consent of Ostrevik Middleware AB." The LOI further states that "the Transaction will require the consent of Ostrevik to the assignment of the Ostrevik License to Buyer." The kickoff notes confirm the engine is fundamental to the Title's architecture (§ 7.2.3) and that Halloway Brandt is reviewing the license as part of contract diligence (§ 7.2.4).

Despite this, Disclosure Schedule § 4.4 lists only one Required Consent: PlayVault Digital's consent under § 18.3 of the PlayVault Agreement. The Ostrevik consent is absent. APA § 4.4 represents that no consent is required for the assignment of any Assigned Contract "except for the Required Consents set forth in Section 4.4 of the Disclosure Schedule." Because the Ostrevik License is an Assigned Contract (Disclosure Schedule § 2.1(c), item 3), Seller is effectively representing that no consent is needed to assign it.

**Why it matters.** APA § 7.2(c) makes it a condition to Buyer's closing obligation that "each of the Required Consents listed in Section 4.4 of the Disclosure Schedule shall have been obtained." If Ostrevik's consent is not listed, it is not a closing condition. Zupal could be compelled to close (or could close voluntarily) without the engine license being validly assigned. The Ostrevik License is the foundation of the game engine; without it, the Acquired Title cannot be built, updated, or potentially even operated. The annual engine fees are material (approximately $1.1–$1.4M per year per Annex 4.5). A post-closing discovery that the assignment was ineffective would be catastrophic.

If Seller's § 4.4 representation is in fact inaccurate, Zupal's remedy is an indemnification claim under APA § 9.2(a). But that claim is a General Representation claim, subject to the $7.2M cap (§ 9.5(a)) and the short survival period (see Issue 3 below). It is not a Fundamental Representation.

**Recommendation.** Before going back to the other side:
- Add the Ostrevik consent to Disclosure Schedule § 4.4 as a Required Consent.
- Confirm that APA § 7.2(c) will then operate as a closing condition.
- Verify from the actual Ostrevik License text (Data Room 3.2.1) whether the consent requirement in § 14.2 has been amended, waived, or is subject to any conditions (e.g., a consent fee, financial covenants on the assignee).
- If the consent is not obtainable, assess whether the deal is viable at all.

**Cannot resolve from documents alone.** We do not have the Ostrevik License in the folder. We cannot confirm whether § 14.2 has been amended or whether any consent has already been informally obtained.

---

## 2. General Representation Survival Period May Expire Before or Immediately After Closing

**Where:** APA § 9.1(b); Disclosure Schedule § 4.11; APA § 3.1; APA § 10.1(b)

**Issue.** APA § 9.1(b) provides that General Representations survive Closing "until the date that is twelve (12) months after the release of the last Scheduled Content Update." Disclosure Schedule § 4.11 lists five Scheduled Content Updates, all already released. The last is Season Four ("The Long Dark"), released February 9, 2026. Therefore, the survival period for all General Representations expires on **February 9, 2027**.

The APA is dated December 15, 2026. The Outside Date is March 31, 2027 (§ 10.1(b)). Closing occurs on the third Business Day after satisfaction of conditions (§ 3.1). If the PlayVault consent (the only listed Required Consent) and other conditions take time to satisfy, Closing could occur in January or February 2027. If Closing occurs on or after February 9, 2027, the General Representations will have **already expired** at the time of Closing, leaving Zupal with no indemnification protection for any General Representation breach whatsoever.

Even if Closing occurs before February 9, 2027, the survival window is extremely short—potentially only weeks. For a live-service game, issues such as data privacy breaches, consumer protection violations, undisclosed contract defaults, or IP defects may not manifest immediately.

**Why it matters.** The General Representations include: financial information (§ 4.5), assigned contracts (§ 4.6), intellectual property (§ 4.7), litigation (§ 4.9), compliance with laws and data privacy (§ 4.10), content updates (§ 4.11), platform relationships (§ 4.12), taxes (§ 4.13), employees (§ 4.15), and sufficiency of assets (§ 4.16). Loss of indemnification for these representations would leave Zupal bearing the risk of any pre-Closing problem in these areas with no recourse against Seller.

**Recommendation.**
- Amend APA § 9.1(b) to provide a fixed survival period measured from the Closing Date (e.g., 18 or 24 months), rather than tying it to the content update schedule.
- Alternatively, if the content-update tie is commercially agreed, add a floor: "in no event earlier than [X] months after the Closing Date."
- Confirm the expected Closing timeline and assess whether the current formulation creates a gap.

---

## 3. Bill of Sale Caps Title Claims at the Cap Amount, Overriding the APA's Uncapped Treatment of Fundamental Representations

**Where:** Bill of Sale § 3.4; APA § 9.5(a)–(b)(i); APA § 1.1 ("Fundamental Representations" includes § 4.8); APA § 11.10 (Order of Precedence)

**Issue.** APA § 1.1 defines "Fundamental Representations" to include § 4.8 (Title to Purchased Assets). APA § 9.5(b)(i) provides that the $7.2M Cap Amount does **not** apply to "any inaccuracy in or breach of any Fundamental Representation." Under the APA alone, a title failure would be uncapped.

However, Bill of Sale § 3.4 states: "Seller's aggregate liability for any claim relating to title to the Purchased Assets shall not exceed the Cap Amount."

APA § 11.10 (Order of Precedence) resolves the conflict: "the statements in the body of this Agreement shall control, **except as to matters of title to and conveyance of the Purchased Assets, as to which the Bill of Sale shall control**." Therefore, for title claims, the Bill of Sale's $7.2M cap prevails over the APA's uncapped treatment.

**Why it matters.** The Purchased Assets are overwhelmingly intellectual property. If there is a defect in title to the core IP (e.g., a missing chain-of-title assignment from a contractor, a prior security interest, or a co-ownership claim), Zupal's maximum recovery is $7.2M against a $48M asset purchase. This is a 15% recovery at best.

**Recommendation.**
- Amend Bill of Sale § 3.4 to conform to APA § 9.5(b)(i), so that title claims based on a breach of the § 4.8 Fundamental Representation are not subject to the Cap Amount.
- Alternatively, amend APA § 11.10 to remove the exception for title matters, so the APA controls throughout.
- If Seller resists, consider a higher sub-cap for title claims (e.g., 50% of the Base Purchase Price) as a fallback.

---

## 4. Asymmetric Assignment Clause Combined with Non-Recourse and Absence of Escrow

**Where:** APA § 11.4 (Assignment); APA § 11.14 (Non-Recourse); APA § 2.5 (Payment at Closing); Board Consent § 10.1–10.2 (Reserves and Distributions)

**Issue.** APA § 11.4 provides:
- Buyer may not assign without Seller's consent.
- **Seller may assign the Agreement, or any of its rights or obligations, to any Person without Buyer's consent, and upon such assignment Seller shall be released from the obligations so assigned.**

APA § 11.14 (Non-Recourse) limits enforcement to the named Parties "with respect to the specific obligations set forth in this Agreement with respect to that Party."

The Base Purchase Price is paid in full at Closing by wire transfer (§ 2.5). There is no escrow, holdback, or letter of credit securing Seller's post-Closing indemnification obligations.

Board Consent § 10.2 contemplates that the Members may distribute the proceeds (after reserves for "known obligations"), and § 10.1 gives the CFO discretion over the size of those reserves.

**Why it matters.** After Closing, Seller will have received $48M in cash. Seller can:
1. Assign its indemnification obligations to an empty affiliate or a third party (§ 11.4).
2. Be released from those obligations upon assignment (§ 11.4).
3. Distribute the $48M to its Members (Board Consent § 10.2).

If any of these steps occur, Zupal's indemnification rights may be uncollectable. The non-recourse provision (§ 11.14) prevents Zupal from reaching Seller's Members or affiliates directly. There is no security for the indemnification obligation.

**Recommendation.**
- Amend APA § 11.4 to require Buyer's prior written consent for any assignment by Seller of its indemnification obligations under Article IX, or to provide that Seller is not released from such obligations upon assignment.
- Add an escrow or holdback: e.g., 10–15% of the Base Purchase Price ($4.8M–$7.2M) held in escrow for 18–24 months to secure Seller's indemnification obligations.
- Alternatively, add a covenant restricting Seller from distributing the purchase proceeds to its Members for a period following Closing (e.g., until the expiration of the longest survival period), or requiring Seller to maintain a minimum net worth.
- If an escrow is not commercially acceptable, at minimum add a provision that Seller's indemnification obligations are not assignable without Buyer's consent.

---

## 5. Assumed Liabilities Include All Pre-Closing Obligations Under Assigned Contracts Without a Schedule of Accrued Amounts

**Where:** APA § 2.3(b); Disclosure Schedule § 4.6 ("None"); Annex 4.5

**Issue.** APA § 2.3(b) provides that Buyer assumes "all Liabilities under the Assigned Contracts, **whether arising before or after the Closing**, including all royalty, revenue share, development fee, milestone and other payment obligations thereunder."

Disclosure Schedule § 4.6 states "None" in response to the Assigned Contracts representation (§ 4.6), meaning Seller represents that no party is in material breach and no default event has occurred. However, "no breach" is not the same as "no accrued but unpaid obligations." The financial statements (Annex 4.5) show significant ongoing payments: engine royalties (~$1.4M/year), server hosting (~$2.2M/year), outsourcing (~$2.4M/year), music/voice residuals, etc. Some of these may be accrued but unpaid as of the Agreement Date.

**Why it matters.** Zupal assumes all pre-Closing payment obligations under the 13 Assigned Contracts without knowing the exact amount. If, for example, the Ostrevik License has quarterly royalty true-ups or the Cirrowave agreement has usage-based charges that are in arrears, Zupal inherits those debts. The "None" disclosure in § 4.6 does not quantify accrued liabilities.

**Recommendation.**
- Request a schedule of all accrued but unpaid amounts under each Assigned Contract as of the Agreement Date (or as of a date close to Closing).
- Add a provision in the APA or the Assignment and Assumption Agreement that Seller is responsible for any amounts under Assigned Contracts that accrued before the Closing Date but were not disclosed in that schedule (i.e., treat undisclosed pre-Closing accruals as Excluded Liabilities).
- Alternatively, add a purchase price adjustment mechanism for working capital / accrued liabilities under the Assigned Contracts.

---

## 6. Other Assigned Contracts Not Addressed in the Consent/Notice Section

**Where:** Disclosure Schedule § 2.1(c) (items 4–13); Disclosure Schedule § 4.4

**Issue.** The Disclosure Schedule identifies 13 Assigned Contracts. Section 4.4 addresses only:
- PlayVault (consent required);
- Northgate (post-Closing notice);
- Cirrowave (post-Closing notice);
- Age rating bodies (post-Closing notice).

The following Assigned Contracts are not mentioned in § 4.4 at all:
- Lumenpath Anti-Cheat Software License (item 5)
- Telescribe Analytics Subscription Agreement (item 6)
- Music License Agreement with Harrow & Finch (item 7)
- Voice Performance Agreements with Brennecke and Oyelaran (items 8–9)
- Art Outsourcing MSA with Greyfen (item 10)
- Localization Services Agreement with Polyglot Bridge (item 11)
- Community Moderation Services Agreement with Watchlight (item 12)
- QA Services Agreement with Tessellate (item 13)

**Why it matters.** APA § 4.4 represents that no consent is required for the assignment of any Assigned Contract except those listed in Disclosure Schedule § 4.4. If any of the unlisted contracts contain anti-assignment or change-of-control provisions, Seller's representation is inaccurate. While this would be a General Representation breach (indemnifiable, but subject to the cap and survival limitations), it could also create practical problems: a counterparty could argue the assignment is ineffective and refuse to deal with Zupal.

For the music and voice agreements in particular, if the assignment is ineffective, Zupal could lose the right to use licensed content in the game, creating both a financial and a legal exposure (potential takedown or infringement claim).

**Recommendation.**
- Review each of the unlisted Assigned Contracts for assignment, change-of-control, and consent provisions (this should be part of the ongoing contract diligence per Kickoff Notes § 7.1).
- Update Disclosure Schedule § 4.4 to list any additional consents or notices required.
- If any contract prohibits assignment without consent, add the consent to the Required Consents and make it a closing condition.

---

## 7. No Security for Platform Transfer Revenue Gap

**Where:** APA § 6.10; Kickoff Notes § 7.6.4; Bill of Sale § 8.1

**Issue.** APA § 6.10 requires Seller, after Closing, to hold all revenue received in respect of the Acquired Title for Buyer's account and remit it within 10 Business Days after receipt, pending completion of each platform transfer. The kickoff notes confirm that "each platform has its own publisher transfer procedure and that timelines vary" (§ 7.6.4).

There is no escrow, guarantee, or other security for this obligation. If Seller becomes insolvent, refrains from remitting, or simply delays, Zupal has only an unsecured contractual claim (subject to the indemnification procedures and the cap).

**Why it matters.** The game generates approximately $2M per month in net revenue (based on Annex 4.5: ~$19.3M over 10 months). If the platform transfers take 60–90 days (not unusual for publisher-of-record changes), Seller could hold $4M–$6M of Zupal's revenue. If Seller has distributed the purchase price to its Members in the interim, recovery may be impossible.

**Recommendation.**
- Add a provision requiring Seller to remit platform revenue to Zupal on a weekly (rather than 10-Business-Day) cycle during the transition period.
- Require Seller to maintain a trust or segregated account for such revenue.
- Alternatively, add a specific indemnity (outside the cap) for any failure to remit revenue under § 6.10.
- Set a long-stop date for completion of all platform transfers, with daily liquidated damages for delay.

---

## 8. "Material Adverse Effect" Undefined

**Where:** APA § 7.2(e); APA § 1.1 (no definition)

**Issue.** APA § 7.2(e) conditions Buyer's closing obligation on the absence of any event that "has had or would reasonably be expected to have a material adverse effect on the Business, the Acquired Title or the Purchased Assets, taken as a whole, including any delisting or suspension of the Acquired Title from any Platform." The term "material adverse effect" is not defined in § 1.1 or elsewhere in the APA.

**Why it matters.** Under Delaware law, a MAC is a high bar—it must be significant in relation to the target's business and not merely a temporary fluctuation. Without a definition that (a) clarifies the look-back period, (b) specifies whether general market, industry, or economic conditions are excluded, and (c) addresses whether the pendency of a lawsuit or regulatory inquiry constitutes a MAC, the condition is ambiguous. For Zupal as Buyer, a broader MAC (fewer exclusions) is preferable because it gives Zupal more grounds to walk away. The current silence creates uncertainty that Seller could exploit by arguing that ordinary adverse developments (e.g., a seasonal revenue dip, a minor platform policy change) do not constitute a MAC.

**Recommendation.**
- Add a definition of "Material Adverse Effect" in § 1.1 that:
  - Uses a "material adverse effect on the Business, the Acquired Title or the Purchased Assets, taken as a whole" formulation (already in § 7.2(e));
  - Excludes only (i) changes in general economic or market conditions affecting the video game industry broadly, and (ii) changes in applicable law (to the extent they affect the industry generally);
  - Does NOT exclude the consequences of failure to meet earnings forecasts or the pendency of litigation;
  - Specifies that the assessment is made without regard to any anticipated effect of the Transaction itself.
- Alternatively, if the parties prefer not to define it, add express examples of what constitutes a MAC (e.g., loss of a Platform, material data breach, loss of the Ostrevik License).

---

## 9. Missing Documents and Open Items

The following items are referenced in the deal documents but are **not in the folder** and cannot be assessed:

| Item | Referenced In | Why It Matters |
|---|---|---|
| **Exhibit B – Assignment and Assumption Agreement** | APA § 1.1, § 3.2(b) | Governs the mechanics of assuming the Assumed Liabilities and assigning the Assigned Contracts. We cannot verify whether it contains its own limitations, conditions, or indemnities. |
| **Exhibit C – IP Assignment** | APA § 1.1, § 3.2(c) | The primary document conveying the Intellectual Property. We cannot verify the scope of the assignment, any reservations, or whether it covers all Game Assets. |
| **Exhibit D – Transition Services Agreement** | APA § 1.1, § 3.2(d), § 6.9 | APA § 4.16 (Sufficiency of Assets) represents that the Purchased Assets are sufficient only "together with the services to be provided under the Transition Services Agreement." Without the TSA, we cannot assess whether the transition is adequate or what happens if Seller fails to perform. |
| **Source Code Delivery Protocol** | APA § 3.2(i); Kickoff Notes § 7.3.3, Action Item 9 | The APA requires delivery "in accordance with the delivery protocol agreed by the Parties' technical leads." The protocol was to be finalized before signing (due December 9 per Action Item 9). It is not in the folder. |
| **Ostrevik Engine License Agreement** | Disclosure Schedule § 2.1(c) item 3; LOI § 6.1; Data Room 3.2.1 | Critical to the entire deal. We cannot verify the consent requirement, royalty structure, termination rights, or any other terms. |
| **PlayVault Agreement (as amended)** | Disclosure Schedule § 2.1(c) item 1; Data Room 3.1.1 | The only Required Consent depends on this agreement. We cannot verify the scope of the consent right, any conditions to it, or the amendment's terms. |
| **R&W Insurance Decision** | LOI § 4.3; Kickoff Notes § 10.1 | Zupal was to decide by November 25, 2026. The APA contains no reference to R&W insurance. If a policy was obtained, the indemnification structure may need adjustment. If not obtained, Zupal is relying solely on the (limited) contractual indemnity. |

**Recommendation.** Before going back to the other side, obtain and review all of the above. In particular:
- Confirm the source code delivery protocol was executed and is attached to or incorporated in the APA.
- Confirm whether Zupal obtained R&W insurance and, if so, whether the APA needs to be amended to reflect the policy's terms (e.g., the insurer as a third-party beneficiary, or an adjustment to the cap/basket).
- Review the Ostrevik License and PlayVault Agreement in the data room to verify the consent requirements and any conditions.

---

## 10. Additional Observations

**10.1. Financial Information Standard (APA § 4.5; Annex 4.5, Note 1).** The representation is that the Financial Information "fairly presents in all material respects the revenue and direct expenses." The annex expressly states the financials are "not complete financial statements prepared in accordance with U.S. generally accepted accounting principles." This is a lower standard than GAAP compliance. For Zupal, the practical risk is that the revenue figures used to evaluate the earn-out threshold ($20M) may not be directly comparable to the "Net Revenue" defined in APA § 2.6(a) (which deducts platform fees, refunds, taxes, and processing fees from "gross revenue actually received"). The kickoff notes (§ 7.4.2) acknowledge this basis mismatch and a reconciliation was to be prepared (Action Item 10, due December 1). Confirm the reconciliation was delivered and is satisfactory.

**10.2. Employee Representation Scope (APA § 4.15).** The representation covers only individuals who "devote a majority of his or her working time to the Business." Personnel who split time between the Business and other projects (including Project Wren, which is an Excluded Asset) are not covered. If such personnel contributed to the Game Assets, there is a potential chain-of-title gap. The kickoff notes (§ 7.2.2) indicate that Mr. Achebe confirmed all employees and contractors "who have worked on the Title" signed IP assignments, but this is a management statement, not a contractual representation.

**10.3. Open Source Disclosure (Disclosure Schedule § 4.7(d)).** Six open source components are disclosed, all under permissive licenses. The representation in APA § 4.7(d) is that the Title does not incorporate open source "in a manner that requires the disclosure or licensing of any proprietary source code." This is a General Representation (subject to the survival and cap issues above). The automated open source scan planned for the technical review (Kickoff Notes § 7.3.2) should verify this.

**10.4. Belgium / Loot Box Regulatory Risk (Disclosure Schedule § 4.10(2)).** Ember Caches are disabled in Belgium. The representation covers compliance "in all material respects" with laws relating to "loot boxes and randomized in-game purchases." The regulatory environment in this area is evolving (EU, various national regulators). If new regulations are enacted between signing and Closing that require material changes to the game's monetization, the only protection is the MAC condition (see Issue 8) or the general illegality condition (§ 7.1(a)), which is a very high bar.

**10.5. Seller's Holiday Shutdown (Kickoff Notes § 5.4).** Seller's studio shuts down December 24, 2026 – January 1, 2027. If the PlayVault consent or other closing conditions are not resolved before that date, there will be a gap in Seller's responsiveness. The on-call contact arrangement is informal. Consider whether the Outside Date or the consent timeline needs to account for this.

---

## Items Requiring Client Input or Further Diligence

1. **Was the source code delivery protocol finalized and signed?** (Kickoff Notes Action Item 9, due December 9, 2026.)
2. **Did Zupal obtain R&W insurance?** (Kickoff Notes § 10.1, decision due November 25, 2026.)
3. **Has the net revenue reconciliation (Action Item 10) been delivered and reviewed?**
4. **What is the current status of the PlayVault consent request?** (LOI § 6.2 contemplates Seller contacting PlayVault "promptly after execution of the Definitive Agreement.")
5. **Have the UCC lien searches (Action Item 6) been completed and returned clean?**
6. **What is the expected Closing Date?** This determines whether the survival period issue (Issue 2) is acute.

---

*This memorandum is based solely on the six documents in the matter folder. It does not address the contents of the data room, the Ostrevik License, the PlayVault Agreement, or the missing Exhibits B–D, all of which should be reviewed before finalizing the deal documents.*