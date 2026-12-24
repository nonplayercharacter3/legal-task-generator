# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** December 14, 2026
**RE:** Bainaind Interactive, Inc. / Keirus Studios LLC – Asset Purchase: Identification of Buyer Exposure

---

## ISSUES REQUIRING IMMEDIATE ATTENTION

### 1. Ostrava Engine Works Consent Omitted from Schedule 4.4

**Documents:** Letter of Intent § 5.1(b); Disclosure Schedules, Schedule 4.4 (Item 9); APA § 4.4; APA § 2.1(c) (Schedule 2.1(c), Item 5)

The LOI expressly identifies that both Franchises run on the proprietary engine licensed by Ostrava Engine Works s.r.o. under the Engine Software License Agreement dated February 10, 2021 (Order Form No. 3 dated June 1, 2023). LOI § 5.1(b) states: "Under Section 14.1 of the Engine License, the licensee must obtain the licensor's prior written consent to any assignment of the Engine License, in whole or in part, and to any change of control of the licensee. Under Section 14.3 of the Engine License, any purported assignment made without that consent is void, and the Engine License terminates automatically upon it."

Yet Schedule 4.4 lists only two consents (Northpoint and Harrowgate) and affirmatively states: "No other consent of any third party is required for the assignment of the Assigned Contracts to Buyer." The Engine License is listed as an Assigned Contract (Schedule 2.1(c), Item 5), but no consent from Ostrava is identified.

**Why it matters:** If the Engine License truly requires Ostrava's consent and the assignment is void without it, Bainaind would close the transaction without a valid license to the engine on which both Franchises are built. This would render the Purchased Assets insufficient to conduct the Business (contradicting APA § 4.16) and could constitute a fundamental defect in the core technology. Because the APA is dated December 14, 2026 and the Outside Date is March 15, 2027 (APA § 8.1(b)(ii)), there is limited time to resolve this before the deal deadline.

**Recommended fix:** Before Closing, (a) confirm with Seller whether Ostrava's consent has been obtained or whether the Engine License has been amended to eliminate the consent requirement; (b) if not, add Ostrava to Schedule 4.4 and make receipt of its consent a condition to Closing under § 7.2(c); (c) consider adding a specific representation that the Engine License is assignable and that no consent is required, or that all required consents have been obtained. If Ostrava's consent cannot be obtained, this should be treated as a walk-away issue given that the engine is foundational to both Franchises.

**Flag for partner:** This is the single most urgent issue. The LOI identified it; the Disclosure Schedules contradict the LOI. We need to raise this with Seller immediately.

---

### 2. IP Assignment Agreement § 5 Caps IP Title Liability at $4.2M, Overriding the Fundamental Representation Exclusion

**Documents:** IP Assignment Agreement § 5; APA § 11.12; APA § 1.1 ("Fundamental Representations"); APA § 9.5(a)–(b)

APA § 11.12 provides that "with respect to the conveyance of, and title to, the Assigned IP, the IP Assignment Agreement shall control." IP Assignment Agreement § 5 then states: "The aggregate liability of Assignor for any defect in, failure of, or Encumbrance on title to the Assigned IP, and for any breach of any representation, warranty or covenant relating to the ownership of or title to the Assigned IP, **whether under this Agreement, the Purchase Agreement or otherwise**, shall not exceed the Cap."

The Cap is $4,200,000 (APA § 9.5(a)). Under the APA, breaches of Fundamental Representations (which include § 4.10(a), Title to Purchased IP) are excluded from both the Basket and the Cap (APA § 9.5(b)). However, the IP Assignment Agreement's language—"whether under this Agreement, the Purchase Agreement or otherwise"—appears to override that exclusion for all IP title matters, capping recovery at $4.2M even for a Fundamental Rep breach.

**Why it matters:** If there is a defect in title to the Purchased IP—for example, a missing contractor assignment, a clouded trademark registration, or (critically) the loss of the Ostrava engine license—the buyer's maximum recovery would be $4.2M regardless of the severity of the title failure. For a $42M acquisition whose core value is the IP, this is an unacceptable limitation.

**Recommended fix:** Amend IP Assignment Agreement § 5 to carve out breaches of Fundamental Representations (specifically § 4.10(a) of the APA) from the cap, consistent with APA § 9.5(b). Alternatively, delete the phrase "whether under this Agreement, the Purchase Agreement or otherwise" so that the APA's indemnification framework (including the Fundamental Rep exclusion from the Cap) applies.

**Flag for partner:** This interacts directly with Issue 1. If the Ostrava engine license is lost, Bainaind's recovery for that IP title failure would be capped at $4.2M under the current drafting, even though it is arguably a Fundamental Rep breach.

---

## SIGNIFICANT ISSUES

### 3. Six-Month Survival Period for Non-Fundamental Representations

**Documents:** APA § 9.1; Escrow Agreement § 4.1

APA § 9.1 provides that representations and warranties other than Fundamental Representations "shall survive the Closing until the Escrow Release Date." The Escrow Agreement § 4.1 defines the Escrow Release Date as six months after the Closing Date. This means non-Fundamental reps—including § 4.6 (Financial Statements), § 4.7 (Platform Revenues), § 4.10(c)–(e) (IP non-infringement, employee assignments, open source), § 4.12 (Compliance with Laws), § 4.13 (Data Privacy), § 4.15 (Taxes), and § 4.16 (Sufficiency of Assets)—survive for only six months.

**Why it matters:** For a video game business, six months is an unusually short period to surface:
- Platform Holder audits and reconciliation claims (which can be initiated months after the relevant sales period);
- Open-source contamination in source code (which may not be detected until a code review or a third-party claim);
- Data privacy breaches (which can remain latent);
- Tax issues relating to pre-Closing periods;
- Gaps in employee/contractor IP assignments (which may only become apparent when a former employee asserts rights).

The Fundamental Representations (organization, authority, title to assets, title to IP, brokers) survive until 60 days after the applicable statute of limitations, but the operational reps that protect Bainaind against the most likely post-Closing problems do not.

**Recommended fix:** Extend the survival period for non-Fundamental Representations to at least 18 months (to cover at least one full platform audit cycle and one annual tax filing period), or tie survival to the applicable statute of limitations for the underlying claim. At minimum, extend survival for § 4.10(c)–(e) (IP-related) and § 4.13 (data privacy) to 18–24 months. Correspondingly, extend the Escrow Release Date in the Escrow Agreement.

---

### 4. Seller Note Reporting Covenants Create Ongoing Default Risk and Information Exposure

**Documents:** Seller Note §§ 5.1–5.3, 6.1(b)

The Seller Note requires Bainaind (as Maker) to deliver to Keirus (as Holder):
- **Monthly** (within 20 days): unit sales by platform and region, gross and net revenue by platform, in-game purchase revenue and MAU for Lanternfall, and a release-pipeline report describing "each patch, seasonal event, expansion, port and new title in the Franchises then under development or scheduled, with its target platforms, current development milestone and planned release window" (§ 5.1);
- **Quarterly** (within 45 days): unaudited consolidated balance sheet and income/cash flow statements, CFO-certified (§ 5.2);
- **Annually** (within 120 days): audited consolidated financial statements (§ 5.3).

Failure to perform any § 5 covenant is an Event of Default after a 30-day cure period (§ 6.1(b)), which permits Keirus to accelerate the $8.4M note (§ 6.2).

**Why it matters:**
- *Default risk:* The monthly reporting requirements are granular and operationally burdensome. A missed deadline (e.g., due to a systems migration post-integration) could trigger a default after only 30 days' notice. Given that the note is the primary remaining source of Bainaind's set-off rights (APA § 9.8), an accelerated note would complicate Bainaind's indemnification posture.
- *Information exposure:* The release-pipeline report gives Keirus detailed visibility into Bainaind's development roadmap, milestones, and planned release windows for 36 months. While the APA non-compete (§ 6.8) restricts Keirus from competing in the Franchise space, Keirus is a going concern that may develop other products. The pipeline information could be competitively useful.

**Recommended fix:** (a) Extend the cure period for reporting defaults from 30 days to 60 days; (b) narrow the monthly release-pipeline report to include only releases within the next 90 days and remove "new title" information that is not Franchise-specific; (c) add a materiality qualifier so that immaterial reporting errors do not constitute a default.

---

### 5. Key Employee Agreement: Good Reason Trigger Is Overly Broad

**Documents:** Key Employee Agreement, definition of "Good Reason" § 1; § 3.2 (Duties); Prior Draft § 3.2 (Bainaind Note)

Good Reason includes "a material diminution in Executive's title, authority or duties, **including the removal of principal creative responsibility for the Franchises**" (Key Employee Agreement § 1, definition of "Good Reason," clause (b)). Her duties under § 3.2 expressly include "creative direction of the *Ashen Tides* and *Lanternfall* titles, the *Ashen Tides: Undertow* expansion and the *Lanternfall* seasonal content roadmap."

The prior draft contained a note: "Executive's counsel has asked that the expansion and seasonal roadmap be referenced expressly. Under consideration." The final agreement incorporates that request.

**Why it matters:** If Bainaind deprioritizes the Undertow expansion, cancels a planned seasonal event, or reassigns creative direction of one Franchise to another executive, Antosz could argue a "material diminution in duties" and resign for Good Reason, triggering:
- Six months' continued base salary (§ 6.2(a));
- The next Retention Bonus installment ($200,000) (§ 6.2(c));
- COBRA premium subsidies (§ 6.2(d));
- Any earned but unpaid Annual Bonus (§ 6.2(b)).

Total contingent exposure: approximately $550,000–$650,000, plus the loss of the creative director for both Franchises.

**Recommended fix:** (a) Add a materiality threshold to the "diminution in duties" prong (e.g., "a material diminution that is not the result of a good-faith business decision regarding the scope or timing of Franchise projects"); (b) clarify that the reassignment of one Franchise's creative direction to a senior vice president while Antosz retains overall creative leadership does not constitute Good Reason; (c) consider requiring that the diminution be both material and not part of a bona fide reorganization.

---

### 6. Assigned Contracts Identify Unnamed Counterparties

**Documents:** Disclosure Schedules, Schedule 2.1(c), Items 3, 4, and 14

Three Assigned Contracts do not name their counterparties:
- Item 3: "Xbox Publisher License Agreement, dated April 20, 2022, between Seller and **the applicable Platform Holder**";
- Item 4: "Nintendo Content License and Distribution Agreement, dated November 8, 2022, between Seller and **the applicable Platform Holder**, solely as it relates to *Ashen Tides*";
- Item 14: "Cloud Services Enterprise Agreement, dated July 1, 2024, between Seller and **its cloud hosting provider**."

**Why it matters:** For the Xbox and Nintendo agreements, the identity of the counterparty is presumably known (Microsoft and Nintendo, or their publishing subsidiaries), but the failure to name them creates ambiguity about which entity holds the agreement and whether the correct entity must consent to assignment. For the cloud hosting agreement, the identity of the provider is critical because Lanternfall is a live-service game whose back-end infrastructure (matchmaking, inventory, seasonal events, telemetry, player accounts per Schedule 2.1(b), Item 4) depends on it. If the cloud provider has termination-for-convenience rights, data localization requirements, or auto-renewal terms, Bainaind needs to know before Closing.

**Recommended fix:** Require Seller to identify the full legal name of each counterparty in an amended Schedule 2.1(c) before Closing. For the cloud hosting agreement, obtain and review the full contract (it is in the Data Room per the Disclosure Schedules § 1.5) and confirm that it is assignable or that a novation/consent is not required. If consent is required, add it to Schedule 4.4.

---

### 7. Escrow Agreement: Buyer Bears Tax on Escrow Earnings

**Documents:** Escrow Agreement § 5.1–5.2

Escrow Agreement § 5.1 provides that "Buyer is treated as the owner of the Escrow Funds, and all interest and earnings on the Escrow Funds will be reported as income of Buyer, until the Escrow Funds are disbursed." Section 5.2 allows Buyer to request a distribution of 40% of the attributed income to cover taxes, but only from the earnings, not the principal.

**Why it matters:** Bainaind will receive a 1099 for interest earned on the $4.2M escrow and must include it in taxable income, even though the funds are security for potential indemnification claims and are "deemed to be property of Seller" under § 2.2. If the escrow earns, say, 4% annually, that is approximately $168,000 of taxable income to Bainaind for the six-month escrow period, with only a partial offset through the § 5.2 distribution mechanism.

**Recommended fix:** This is a standard (if unfavorable) tax allocation. The practical fix is to ensure that the § 5.2 tax distribution request is made timely (no later than 10 Business Days before the tax due date). Alternatively, negotiate to split the tax burden or to treat the escrow as a grantor trust for tax purposes. At minimum, calendar the tax distribution deadline.

---

## MODERATE ISSUES

### 8. NDA Restricts Sharing Confidential Information with Debt Financing Sources

**Documents:** Mutual NDA § 1.1 (definition of "Representatives")

The NDA defines Bainaind's Representatives to include "its potential debt financing sources (but only with Keirus's prior written consent as to any such financing source)."

**Why it matters:** If Bainaind's original financing falls through or if it needs to tap additional credit facilities to fund the $29.4M cash portion plus the $4.2M escrow, it would need Keirus's consent to share deal information (including the APA, Disclosure Schedules, and financial data) with new or additional lenders. Keirus could withhold consent or use it as leverage.

**Recommended fix:** The NDA is likely still in effect (it was entered into September 8, 2026, and the APA does not expressly terminate it). Confirm whether the NDA survives the signing of the APA or is superseded by APA § 6.7 (post-Closing confidentiality). If the NDA remains in force pre-Closing, negotiate a waiver of the consent requirement for Bainaind's existing and committed lenders, or add a provision that consent shall not be unreasonably withheld.

---

### 9. Seller Note Is Freely Transferable by Keirus Without Bainaind's Consent

**Documents:** Seller Note § 8.1

"The Holder may assign or transfer this Note, in whole or in part, to any Person without the consent of Maker, subject only to compliance with the Securities Act and applicable state securities laws."

**Why it matters:** Keirus could sell the $8.4M note to a fund, an individual investor, or a competitor of Bainaind. While the set-off right (APA § 9.8) should follow the note, Bainaind would be making payments and providing detailed monthly operating reports (see Issue 4) to an unknown third party for 36 months.

**Recommended fix:** Add a provision requiring Bainaind's consent (not to be unreasonably withheld) to any transfer, or at minimum require that any transferee (a) execute a confidentiality agreement no less protective than the NDA, and (b) agree to be bound by the subordination provisions in § 7.

---

### 10. APA § 4.10(d) (Employee/Contractor IP Assignments) Is Not a Fundamental Representation

**Documents:** APA § 1.1 ("Fundamental Representations"); APA § 4.10(d); Disclosure Schedules, Schedule 4.14

APA § 4.10(d) represents that every current and former employee, contractor, and consultant who contributed to the Purchased IP has executed a valid written assignment. Only § 4.10(a) (title to Purchased IP) is a Fundamental Representation. The employee/contractor assignment representation in § 4.10(d) is therefore subject to the $210,000 Basket, the $4.2M Cap, and the six-month survival period.

Schedule 4.14 confirms that the three individual contractors have signed IP assignment agreements, but does not affirmatively confirm that all 14 employees have done so.

**Why it matters:** In a software business, a single missing assignment from a key programmer or artist could create a cloud on title to source code or art assets. If discovered after six months, Bainaind would have no indemnification recourse (subject to the IP Assignment Agreement § 5 cap discussed in Issue 2).

**Recommended fix:** (a) Add § 4.10(d) to the definition of Fundamental Representations; or (b) require Seller to deliver, as a Closing condition, a schedule confirming that each of the 14 employees and 3 contractors has executed a valid IP assignment, with copies in the Data Room; or (c) at minimum, extend survival for § 4.10(d) to 18 months.

---

### 11. APA § 4.16 (Sufficiency of Assets) Is Not a Fundamental Representation

**Documents:** APA § 1.1 ("Fundamental Representations"); APA § 4.16

The representation that "The Purchased Assets constitute all of the rights, property and assets necessary to conduct the Business as currently conducted, including the continued development, distribution and live operation of each Franchise title" is not included in the Fundamental Representations. It is therefore subject to the Basket, Cap, and six-month survival.

**Why it matters:** If the Business cannot be conducted as currently conducted—for example, because the Ostrava engine license is lost (Issue 1), or because a critical cloud infrastructure contract is not assignable—Bainaind's remedy is indemnification subject to the $4.2M Cap and the six-month survival window. For a representation that goes to the heart of what Bainaind is buying, this is inadequate protection.

**Recommended fix:** Add § 4.16 to the definition of Fundamental Representations, or at minimum extend its survival to 18 months and exclude it from the Cap.

---

### 12. Board Consent Authorizes Officers to Make Changes Without Further Board Approval

**Documents:** Bainaind Board Consent § 3

The Board authorizes the CEO, CFO, and GC to execute the APA "with such changes, additions and modifications as the Authorized Officer executing it approves," subject only to the limitation that no change may "increase the Purchase Price, the principal amount of the Seller Note or the Escrow Amount, or change the governing law."

**Why it matters:** An Authorized Officer could, for example, accept a shorter survival period, a higher Basket, a lower Cap, or the deletion of a Buyer-favorable condition, without further Board approval, so long as the headline price doesn't increase. The Board reviewed the form attached as Exhibit A, but the executed agreement could differ materially in its risk allocation.

**Recommended fix:** This is a governance issue rather than a transaction-document issue. Recommend that the client's GC confirm with the Board whether the broad delegation in § 3 was intentional, and if so, whether any additional guardrails (e.g., no changes to indemnification terms, survival periods, or conditions to Closing) should be added before signing.

---

## LOWER-PRIORITY OBSERVATIONS

### 13. Financial Statements Are Unaudited Carve-Outs

**Documents:** APA § 4.6; Disclosure Schedules, Schedule 4.6, § 10.2

The Financial Statements are unaudited and prepared on a carve-out basis with G&A allocated by headcount. Revenue for Lanternfall in FY 2024 covers only the period from its October 22, 2024 launch through December 31, 2024 (approximately 10 weeks).

**Why it matters:** The allocation methodology could over- or under-state the Business's true economics. The partial-year Lanternfall data makes year-over-year comparisons difficult. However, the LOI § 2.3(a) acknowledges that the valuation was based on this information, and the QoE review (LOI § 6.1(a)) should have addressed material discrepancies.

**Recommended fix:** No change needed in the transaction documents, but confirm that the QoE review was completed and that no material adjustments were identified. If the QoE flagged issues, consider whether a price adjustment or specific indemnity is warranted.

---

### 14. APA § 6.8 Non-Compete Does Not Expressly Bind Seller's Individual Members

**Documents:** APA § 6.8; APA § 1.1 ("Affiliate")

The non-compete restricts "Seller" and its "Affiliates." It does not expressly restrict the individual managers or members of Keirus Studios LLC in their personal capacity.

**Why it matters:** If the managing member of Keirus forms a new company to develop a competing product, the new company would likely be an "Affiliate" of Keirus (under common control), so the covenant should reach it. However, if the managing member acts as an individual (e.g., as a consultant or investor in a competitor), the covenant may not apply.

**Recommended fix:** Add a provision requiring Seller to cause each of its managers and members to be bound by the non-compete, or add a separate non-compete from the managing member as a Closing deliverable. This is a lower-priority item given the Affiliate definition, but worth addressing for completeness.

---

### 15. APA § 9.4(a) Third-Party Claim Notice: 30-Day Deadline

**Documents:** APA § 9.4(a)

The Indemnified Party must give notice of a Third-Party Claim "not later than 30 calendar days after receipt of notice." However, the section also provides that failure to give notice "shall not relieve the Indemnifying Party of its indemnification obligations, except and only to the extent that the Indemnifying Party forfeits rights or defenses by reason of the failure."

**Why it matters:** This is actually buyer-favorable drafting—the notice requirement is not a condition precedent to recovery. The only consequence of late notice is to the extent Seller actually prejudiced. No change needed, but Bainaind should implement an internal process to ensure claims are noticed within 30 days to preserve the full benefit of this provision.

---

## SUMMARY TABLE

| # | Issue | Severity | Document(s) |
|---|-------|----------|-------------|
| 1 | Ostrava Engine Works consent missing from Schedule 4.4 | **Critical** | LOI § 5.1(b); Disc. Schedules Sch. 4.4; APA § 4.4 |
| 2 | IP Assignment § 5 cap overrides Fundamental Rep exclusion | **Critical** | IP Assignment § 5; APA § 11.12, § 9.5(b) |
| 3 | 6-month survival for non-Fundamental Reps | **High** | APA § 9.1; Escrow Agt § 4.1 |
| 4 | Seller Note reporting covenants / default risk | **Moderate** | Seller Note §§ 5, 6.1(b) |
| 5 | Key Employee Good Reason trigger overly broad | **Moderate** | Key Empl. Agt § 1, § 3.2, § 6.2 |
| 6 | Unnamed counterparties in Assigned Contracts | **Moderate** | Disc. Schedules Sch. 2.1(c) Items 3, 4, 14 |
| 7 | Buyer taxed on escrow earnings | **Low-Mod** | Escrow Agt § 5.1–5.2 |
| 8 | NDA consent requirement for debt financing sources | **Low-Mod** | NDA § 1.1 |
| 9 | Seller Note freely transferable without consent | **Low-Mod** | Seller Note § 8.1 |
| 10 | Employee IP assignment rep not Fundamental | **Moderate** | APA § 1.1, § 4.10(d) |
| 11 | Sufficiency of Assets rep not Fundamental | **Moderate** | APA § 1.1, § 4.16 |
| 12 | Board Consent broad delegation to officers | **Governance** | Board Consent § 3 |
| 13 | Unaudited carve-out financials | **Low** | APA § 4.6; Disc. Schedules Sch. 4.6 |
| 14 | Non-compete may not bind individual members | **Low** | APA § 6.8 |
| 15 | Third-Party Claim notice (buyer-favorable) | **None** | APA § 9.4(a) |

---

*Prepared from review of all ten documents in the matter folder. All section references are to the documents as provided.*