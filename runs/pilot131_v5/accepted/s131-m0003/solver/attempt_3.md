# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Tupos Aerial Systems / Banos AgriDrone Technologies – Asset Purchase: Issue Identification and Recommended Fixes

---

## Executive Summary

Review of all nine documents in the matter folder reveals two critical issues that should be resolved before Tupos proceeds to Closing, several medium-priority items that warrant negotiation or operational planning, and a number of lower-priority observations. The two critical issues are: (1) the Pellworth exclusive dealer consent is missing from Schedule 4.6 despite the contract's automatic-termination provision, and (2) the Side Letter silently removed Intellectual Property from the Fundamental Representations, substantially reducing Tupos's post-Closing protection for the core asset of the deal.

---

## Priority 1 – Critical Issues

### Issue 1: Pellworth Dealer Agreement Consent Missing from Schedule 4.6

**Where it appears:**

- **APA, Schedule 4.6** (p. 11): Lists only two required third-party consents – Meridian Capital Equipment Finance (Equipment Lease No. 4471) and Coldwater Industrial Leasing Co. (Master Equipment Lease). The Pellworth Dealer Agreement is absent.
- **APA, Section 4.6(c)** (p. 5): Represents that "Except for the consents listed on Schedule 4.6, no consent of any third party is required for the sale, assignment and transfer of the Assigned Contracts to Buyer."
- **APA, Section 7.2(c)** (p. 8): Makes it a condition to Buyer's Closing obligation that "each of the third-party consents listed on Schedule 4.6 shall have been obtained."
- **Banos Board Consent, Section 1.4** (p. 1): Explicitly states that "Section 14.2 of the Pellworth Dealer Agreement provides that the Company may not assign the Pellworth Dealer Agreement, or any of its rights or obligations under it, without the prior written consent of Pellworth" and that the agreement "terminates automatically upon any sale of all or substantially all of the Company's assets unless Pellworth has consented in writing to that sale."
- **APA, Schedule 2.1(c), item 1** (p. 11): The Pellworth Dealer Agreement is listed as an Assigned Contract.
- **Banos Board Consent, Section 6.1** (p. 3): Authorizes officers to "request from Pellworth its written consent to the assignment of the Pellworth Dealer Agreement to Buyer."

**Why it matters for Tupos:**

The Pellworth Dealer Agreement is the *exclusive* dealer for the Central Valley, California – almost certainly the single most important agricultural drone market in the country. The Board Consent confirms the contract contains both an anti-assignment clause requiring Pellworth's written consent and an automatic-termination trigger upon a sale of substantially all assets. Because Pellworth is not in Schedule 4.6:

1. The APA's representation in Section 4.6(c) is inaccurate as drafted. Tupos is relying on a representation that no consent is needed beyond what's listed, when in fact a consent is needed for the most valuable dealer relationship in the deal.
2. The closing condition in Section 7.2(c) does not protect Tupos. Tupos can be forced to close (or waive the condition) without ever having obtained Pellworth's consent, because the condition only covers consents "listed on Schedule 4.6."
3. If Tupos closes without Pellworth's consent, the exclusive Central Valley dealer agreement terminates automatically by its own terms. Tupos would lose its largest revenue channel on day one of ownership, with no indemnification remedy because the Section 4.6(c) representation was technically "true" (no consent is required *except those listed*, and Pellworth isn't listed).

**Recommended fix:**

- Add the Pellworth consent to Schedule 4.6 as a required third-party consent. This makes it a closing condition under Section 7.2(c) and brings it within the Section 4.6(c) representation.
- Confirm with Seller's counsel (Fairmont & Oduya) that they are aware of the automatic-termination provision and that Pellworth's consent is being actively pursued. The Board Consent (Section 6.1) authorizes the request, but there is no evidence in the folder that it has been made or that a response has been received.
- If Pellworth's consent is not obtained before the anticipated Closing Date, Tupos should not close. The Outside Date (January 29, 2027) provides time, but the seasonal nature of agricultural spraying means a delayed closing could push Tupos into the next spray season without its primary dealer.
- Consider adding a specific representation that the Pellworth Dealer Agreement does not contain any automatic-termination provision triggered by a change of control or asset sale, or if it does, that consent has been obtained.

---

### Issue 2: Side Letter Removes IP from Fundamental Representations

**Where it appears:**

- **APA, Section 1.1** (p. 1): Original definition of "Fundamental Representations" includes "Section 4.11 (Intellectual Property)."
- **Side Letter, Section 3.2** (p. 1): Deletes and replaces the definition with: "Fundamental Representations means the representations and warranties of Seller in Sections 4.1, 4.2, 4.5 and 4.17." Section 4.11 is omitted.
- **APA, Section 9.1** (p. 8): Non-Fundamental Representations survive only until the Escrow Release Date.
- **APA, Section 9.4** (p. 9): The $240,000 Deductible applies to Section 9.2(a) claims but "does not apply to Losses arising from any breach of a Fundamental Representation."
- **APA, Section 9.5** (p. 9): The $2,400,000 Cap applies to Section 9.2(a) claims but "shall not apply to Losses arising from any breach of a Fundamental Representation." Fundamental Rep claims are capped at the Purchase Price ($24,000,000).
- **Escrow Agreement, Section 1.1** (p. 1): "Escrow Release Date" means 90 days after the Closing Date.

**Why it matters for Tupos:**

The Flight-Control Firmware and Spray-Nozzle Patents are the core intellectual property of the business and a primary driver of the $24 million Purchase Price. By removing Section 4.11 from the Fundamental Representations, the Side Letter subjects all IP-related breaches to:

| Protection | As Fundamental Rep (original) | As Non-Fundamental Rep (after Side Letter) |
|---|---|---|
| Survival | 60 days after statute of limitations expires (potentially 6–10+ years) | 90 days after Closing |
| Deductible | None | $240,000 |
| Cap | Purchase Price ($24M) | $2,400,000 |

The 90-day survival period is particularly dangerous for IP because:
- **Open-source contamination** (Section 4.11(e)): A copyleft license discovered in the firmware after 90 days would be undetectable in that window and would give Tupos no recourse. The firmware is the product's brain; a GPL or similar license could force Tupos to open-source its entire flight-control stack.
- **Patent validity and freedom-to-operate** (Sections 4.11(a)–(b)): A third-party patent challenge or a discovery that the Spray-Nozzle Patents are invalid or unenforceable may not surface within 90 days.
- **Employee IP assignment gaps** (Section 4.11(d)): If a contributor's assignment is defective, the issue may not be discovered until Tupos tries to enforce or license the IP.

The $2.4 million cap is also inadequate relative to the value of the IP. If the firmware is compromised by an open-source license, the loss could easily exceed $2.4 million in remediation, re-engineering, and lost exclusivity.

**Recommended fix:**

- Restore Section 4.11 (Intellectual Property) to the Fundamental Representations definition. This is the cleanest fix and returns the survival, deductible, and cap protections to their original (and appropriate) level.
- If Seller resists, a fallback position would be to create a separate "IP Representations" category with intermediate protections: survival of 18 months (to cover at least one full spray season and product cycle), no deductible, and a cap of $6,000,000 (25% of Purchase Price).
- At a minimum, extend the survival period for Section 4.11 representations to 18 months post-Closing and exclude them from the Deductible.
- This issue should be raised with Seller's counsel immediately. The Side Letter was signed October 2, 2026 – only about three weeks after the APA – and the change appears to have been made without flagging its significance. Tupos should confirm that its own authorization process (board approval, etc.) considered this change.

---

## Priority 2 – Medium-Priority Issues

### Issue 3: 90-Day Escrow Release May Be Insufficient for Product and Operational Issues

**Where it appears:**

- **Escrow Agreement, Section 1.1** (p. 1): Escrow Release Date = 90 days after Closing.
- **APA, Section 9.1** (p. 8): Non-Fundamental Representations survive until the Escrow Release Date.
- **APA, Section 4.10** (p. 5): Warranty claims representation covers the three years before the APA date.
- **APA, Section 2.3(b)** (p. 3): Tupos assumes warranty obligations for Products sold in the 12 months before Closing.

**Why it matters for Tupos:**

The agricultural drone business is highly seasonal. The primary spray windows are in the spring and early summer (the TSA Schedule A identifies "Central Valley, California" and "Upper Midwest" daylight hours as critical periods). If Closing occurs in, say, February or March 2027, the next full spray season may not conclude until July or August – potentially after the 90-day Escrow Release Date. Product issues (nozzle failures, firmware bugs, battery problems) that manifest during the spray season would fall outside the survival period for non-Fundamental Representations.

Additionally, the warranty assumption in Section 2.3(b) is capped at "the aggregate amount of the warranty reserve reflected in the Financial Statements as of the Closing Date." If the reserve is inadequate (the representation in Section 4.10 says it hasn't exceeded 3% of net Product revenue, but that's a historical measure, not a guarantee of future adequacy), Tupos bears the excess.

**Recommended fix:**

- Negotiate to extend the Escrow Release Date to 180 days after Closing, or to the end of the first full spray season after Closing (whichever is later). This aligns the survival period with the business's operational cycle.
- Alternatively, add a specific "Product Quality" survival period of 12 months for representations in Sections 4.7, 4.8, 4.9, and 4.10.
- Request that Seller confirm in writing the exact dollar amount of the warranty reserve as of the most recent interim Financial Statements (June 30, 2026) so Tupos can assess whether the assumed warranty liability is adequately reserved.

---

### Issue 4: TSA 120-Day Term May Be Insufficient for Firmware Build Pipeline Migration

**Where it appears:**

- **TSA, Section 2.1** (p. 1): Term is 120 days after Closing.
- **TSA, Schedule A, Part A, Service 3** (p. 5): "Firmware build pipeline" – operation of source code repositories, CI servers, code-signing service, and OTA release servers – runs for the "Full Term" with a monthly fee of $22,000.
- **TSA, Section 6.4** (p. 3): Migration Plan to be agreed within 20 days after Closing.
- **TSA, Section 2.3** (p. 1): Recipient may terminate individual Services early, but there is no provision for extending the Term.
- **APA, Section 3.2(m)** (p. 4): Source code delivered at Closing to a repository designated by Buyer.

**Why it matters for Tupos:**

The firmware build pipeline includes code repositories, continuous-integration servers, a code-signing hardware security module (HSM), and over-the-air (OTA) release servers (TSA Schedule A, Part B, items 2–3). Migrating this infrastructure – particularly the code-signing HSM, which is a physical security device – within 120 days is aggressive. The HSM cannot simply be "copied"; it must be provisioned, keys must be transferred or re-generated, and the signing chain must be re-established. If the migration is not complete by day 120:

- Tupos loses the ability to build, sign, and release firmware updates.
- The OTA release servers go offline, meaning fielded drones cannot receive safety-critical updates.
- There is no contractual mechanism to extend the TSA or to compel Seller to continue providing the service.

**Recommended fix:**

- Add a provision to the TSA (or a side agreement) allowing Tupos to extend the Term for up to 60 additional days if the Migration Plan milestones have not been met through no fault of Tupos, with Service Fees continuing to accrue.
- Alternatively, negotiate a "tail" period of 30 days after the Term during which Seller must continue to operate the build pipeline on a wind-down basis if Tupos has not completed migration.
- Confirm that the code-signing HSM and its keys are included in the source code delivery under APA Section 3.2(m) and IP Assignment Section 3.2. The IP Assignment defines "Assigned Software" to include "signing keys and certificates (to the extent owned by Assignor)" (Section 1.1, p. 1), but the physical HSM is listed as a Hosted System in TSA Schedule A, Part B, item 3 – meaning it stays at Seller's premises during the TSA term. Clarify who owns the HSM and when it transfers.
- Begin planning the migration immediately (pre-Closing) so the 20-day post-Closing window for the Migration Plan is realistic.

---

### Issue 5: Fennick Freight Agreement Not Assigned – Logistics Gap After 60 Days

**Where it appears:**

- **APA, Schedule 2.1(c)** (p. 11): Lists eight Assigned Contracts. The Fennick Freight Lines agreement (dated May 19, 2025) is not among them.
- **Fennick Freight Agreement, Section 13.5** (p. 5): Allows assignment without consent to "a successor to all or substantially all of its business or assets to which this Agreement relates."
- **TSA, Schedule A, Part A, Service 8** (p. 5): "Shipping and logistics coordination" for 60 days after Closing, using "Provider's existing carrier accounts."
- **APA, Section 2.1(c)** (p. 2): Purchased Assets include "all rights under the contracts listed on Schedule 2.1(c)."

**Why it matters for Tupos:**

Because the Fennick agreement is not in Schedule 2.1(c), it is not a Purchased Asset and Tupos does not acquire it. The TSA provides shipping coordination for only 60 days. After that, Tupos must have its own freight arrangement in place to ship drones and parts to dealers and customers nationwide. While Section 13.5 of the Fennick agreement would permit Tupos to step in as a successor, Tupos would still need to give notice and Fennick would need to accept the relationship operationally (rates, service levels, dangerous goods handling for lithium-ion batteries).

The 60-day window is tight if Tupos does not already have freight relationships in place. The Fennick agreement handles Dangerous Goods (lithium-ion batteries) under 49 C.F.R. Parts 171–180 (Section 7.2, p. 2), which requires specialized carrier qualifications.

**Recommended fix:**

- Before Closing, Tupos should either (a) add the Fennick agreement to Schedule 2.1(c) as an Assigned Contract (noting that Section 13.5 permits assignment to a successor without consent, so no third-party consent is needed), or (b) begin negotiations with Fennick (or alternative carriers) to establish a post-Closing freight relationship.
- If option (a) is chosen, confirm that no consent is required under Section 13.5 (the successor-assignment carve-out should apply, but get written confirmation from Fennick to avoid disputes).
- Extend TSA Service 8 from 60 days to 90 days to provide a buffer.

---

### Issue 6: Seller's Post-Closing Ability to Pay Indemnification Claims Beyond the Escrow

**Where it appears:**

- **Banos Board Consent, Section 10.2** (p. 4): "Following the Closing, the Company shall retain from the proceeds of the Transaction, before any distribution to the Members, such reserves as the Board determines in good faith to be reasonably necessary to pay or provide for the liabilities retained by the Company under the Purchase Agreement, the Company's obligations under the Transition Services Agreement, its share of the escrow agent's fees, and its expenses of the Transaction."
- **Banos Board Consent, Section 10.3** (p. 4): Distributions to Members only upon further Board action.
- **APA, Section 9.8** (p. 9): Amounts not satisfied from the Escrow Fund are paid by Seller directly within 10 Business Days after final determination.
- **APA, Section 9.5** (p. 9): The Cap does not apply to Section 9.2(b) (covenant breaches), 9.2(c) (Excluded Liabilities), or 9.2(d) (Excluded Assets).

**Why it matters for Tupos:**

The Escrow Amount ($2,880,000) is the primary source of recovery for Tupos. For claims exceeding the escrow (covenant breaches, Excluded Liabilities, or Fundamental Rep claims up to the Purchase Price), Tupos must look to Seller directly. But after Closing, Seller will have distributed most of the $24 million to its members (subject to reserves the Board "determines in good faith"). The Board Consent does not specify the amount of reserves to be retained, leaving it to the Board's discretion. If the Board retains minimal reserves, Seller may lack the liquidity to satisfy a significant indemnification claim.

**Recommended fix:**

- Request that the Board Consent (or a side agreement) specify a minimum reserve amount to be retained by Seller post-Closing, sufficient to cover at least the maximum Excluded Liability exposure. A reasonable floor might be $3,000,000–$5,000,000.
- Alternatively, negotiate a larger Escrow Amount or a longer escrow hold period to reduce reliance on Seller's post-Closing solvency.
- Consider requiring Seller to maintain a minimum net worth or to provide a parent guarantee (from Banos Family Holdings, LLC, which holds 27% and is controlled by Rafael Banos) for indemnification obligations exceeding the escrow.

---

## Priority 3 – Lower-Priority and Practical Items

### Issue 7: Governing Law and Jurisdiction Inconsistency in Key Employee Agreement

**Where it appears:**

- **Key Employee Agreement, Section 11.8** (p. 6): Governing law is New York; jurisdiction is "the state and federal courts located in Monroe County, New York."
- **APA, Section 11.11** (p. 10): Jurisdiction is "the Borough of Manhattan, New York."
- **TSA, Section 11.9** (p. 5): Jurisdiction is Manhattan.
- **IP Assignment, Section 9.7** (p. 4): Jurisdiction is Manhattan.
- **Escrow Agreement, Section 11.1** (p. 4): Jurisdiction is Manhattan.

**Why it matters for Tupos:**

The Key Employee Agreement places disputes in Monroe County (Rochester), while all other transaction documents place them in Manhattan. If Tupos needs to enforce the Key Employee's restrictive covenants (non-compete, confidentiality, IP assignment) simultaneously with other claims under the APA, it would face litigation in two different venues. This is not a deal-breaker but creates practical complexity.

**Recommended fix:**

- Conform the Key Employee Agreement's jurisdiction to Manhattan (or at minimum, permit Tupos to bring injunctive relief in any court of competent jurisdiction, which Section 11.8 already allows for Section 10.1 claims). The existing carve-out for injunctive relief ("the Company may seek injunctive relief under Section 10.1 in any court of competent jurisdiction") largely mitigates this, but conforming the general jurisdiction clause would be cleaner.

---

### Issue 8: Escrow Tax Treatment – Buyer Reports Earnings

**Where it appears:**

- **Escrow Agreement, Section 7.1** (p. 3): "Buyer will be treated as the owner of the Escrow Fund until it is disbursed, and all earnings on the Escrow Fund will be reported as income of Buyer."

**Why it matters for Tupos:**

Tupos will receive a 1099 for earnings on the $2,880,000 escrow and will owe income tax on those earnings, even though the funds are held as security for Seller's indemnification obligations and may ultimately be returned to Seller. At current money-market rates, this could represent several thousand dollars of taxable income with no offsetting economic benefit to Tupos.

**Recommended fix:**

- This is a standard (if somewhat unfavorable) escrow tax treatment. The economic impact is modest. If Tupos wants to address it, the fix would be to require Seller to reimburse Tupos for taxes paid on escrow earnings that are ultimately disbursed to Seller. However, this is a low-priority item and may not be worth the negotiation capital.

---

### Issue 9: NDA Non-Solicitation May Restrict Post-Closing Hiring

**Where it appears:**

- **Mutual NDA, Section 7.1** (p. 3): For 18 months after the NDA Effective Date (April 6, 2026), neither Party shall solicit or hire any employee of the other Party "who is employed in an engineering, management, sales or dealer-relations role and with whom the soliciting Party first had contact, or of whom it first became aware, in connection with the Proposed Transaction."
- **Mutual NDA, Section 7.2(c)** (p. 3): Exception for "any solicitation, offer or hiring made in accordance with a definitive agreement for the Proposed Transaction."
- **Mutual NDA, Section 10.1** (p. 4): NDA term is 2 years from April 6, 2026 (expires April 6, 2028).

**Why it matters for Tupos:**

The NDA non-solicitation runs until October 6, 2027 (18 months from April 6, 2026). The exception in Section 7.2(c) covers hires "in accordance with a definitive agreement" – which should encompass the APA's Section 6.6 process (offers to employees on Schedule 4.15). However, if Tupos wants to hire a Banos employee who is *not* on Schedule 4.15 (e.g., a junior engineer identified during due diligence but not listed), the NDA restriction could apply. The "first had contact" or "first became aware" language in Section 7.1 is broad – Tupos's due diligence team likely became aware of many Banos employees during the data room process.

**Recommended fix:**

- Confirm that all employees Tupos intends to hire are on Schedule 4.15 (as updated by Side Letter Section 8.1, due October 16, 2026). Hires of listed employees fall within the Section 7.2(c) exception.
- If Tupos identifies additional employees it wants to hire post-Closing who are not on Schedule 4.15, either add them to the schedule or obtain a written waiver from Seller under the NDA.
- Note that the NDA restriction expires October 6, 2027, so any hiring after that date is unrestricted.

---

### Issue 10: Side Letter Section 4.3 – Lakeshore Jigs, Molds, and Fixtures

**Where it appears:**

- **Side Letter, Section 4.1, item 10** (p. 1): Adds "All jigs, molds and fixtures for the AgriDrone X8 spray tank and boom assemblies held at the premises of Seller's contract molder, Lakeshore Precision Plastics, Inc., in Batavia, New York" to Schedule 2.1(b).
- **Side Letter, Section 4.3** (p. 1): Requires Seller to obtain and deliver a written acknowledgment from Lakeshore before Closing confirming it holds the items as bailee for Seller, claims no Encumbrance, and will hold them as bailee for Buyer post-Closing.

**Why it matters for Tupos:**

These are production-critical tooling items for the X8 model. They are located at a third party's facility. If the Lakeshore acknowledgment is not delivered before Closing, Tupos would acquire title to items it cannot physically access, with no contractual right to demand their release. The acknowledgment is a condition under the Side Letter, but it is not listed as a Closing deliverable in APA Section 3.2 or as a closing condition in Article VII.

**Recommended fix:**

- Add the Lakeshore acknowledgment to the list of Seller Closing Deliverables in APA Section 3.2 (via an amendment or by incorporating it into the closing checklist under Side Letter Section 10.3).
- Make delivery of the Lakeshore acknowledgment an express condition to Buyer's Closing obligation under Article VII.
- Confirm that the items are not subject to any lien in favor of Lakeshore (e.g., a possessory lien for unpaid molding fees). The acknowledgment should include a representation that no such lien exists.

---

### Issue 11: Board Consent Authorization for Side Letter Changes

**Where it appears:**

- **Banos Board Consent, Section 13.2** (p. 4): Authorizes officers to agree to "any amendment, supplement or waiver under the Purchase Agreement or any Ancillary Agreement that is not materially adverse to the Company and does not reduce the Purchase Price or increase the Escrow Amount; any other amendment, supplement or waiver shall require further approval of the Board."
- **Side Letter, Section 3.2** (p. 1): Removes IP from Fundamental Representations (favorable to Seller, adverse to Buyer).
- **Side Letter, Section 4** (p. 1): Adds four items to tangible personal property (additional assets transferred to Buyer – arguably adverse to Seller as it increases what Seller is conveying).

**Why it matters for Tupos:**

From Seller's perspective, the Side Letter changes are mixed: removing IP from Fundamental Reps is favorable (reduces Seller's exposure), but adding four items to the Purchased Assets is unfavorable (Seller conveys more). The net effect is arguably not "materially adverse" to Seller, so the officer-level authorization in Section 13.2 should suffice. However, if there is any question about whether the officer had authority to agree to the Side Letter, Tupos could face a challenge to the Side Letter's validity. This is a low-probability risk given that Rafael Banos (CEO and 58% member) signed the Side Letter, but it is worth confirming.

**Recommended fix:**

- At Closing, request the Secretary's Certificate (APA Section 3.2(i)) to confirm that the Side Letter was within the scope of the Board Consent authorization, or that the Board subsequently ratified it.
- This is a housekeeping item; no action needed beyond the closing checklist.

---

### Issue 12: Domain Name Management During and After TSA

**Where it appears:**

- **IP Assignment, Schedule A, Part C** (p. 4): "banosagridrone.com" is an Assigned Domain Name.
- **IP Assignment, Section 3.4** (p. 3): "Until the end of the Term of the Transition Services Agreement, Assignee shall maintain the DNS records for banosagridrone.com that Provider reasonably requires to perform the email forwarding included in the Services."
- **TSA, Schedule A, Part A, Service 6** (p. 5): "email forwarding from banosagridrone.com addresses" is part of IT infrastructure support for the Full Term.
- **APA, Section 6.12** (p. 7): Seller must change its name within 60 days after Closing to one that does not include "AgriDrone."

**Why it matters for Tupos:**

Tupos acquires ownership of banosagridrone.com at Closing but must maintain DNS records for Seller's email forwarding during the 120-day TSA term. After the TSA ends, Tupos should redirect or retire the domain. However, if Seller's name change (to "Banos Technologies Holdings, LLC" per Board Consent Section 9.1) is not completed within 60 days, there could be a period where both entities are using the "banosagridrone.com" email domain, creating confusion and potential security risks (phishing, misdirected communications).

**Recommended fix:**

- Coordinate the timeline: Seller's name change (60 days) should precede the end of the TSA email forwarding (120 days). Confirm that Seller has initiated the name change process.
- After the TSA term, Tupos should either (a) redirect banosagridrone.com to Tupos's own domain, or (b) let it expire and register a new domain. Given that the "AgriDrone" trademarks are also assigned to Tupos, retaining the domain makes sense for brand continuity.
- Ensure that the email forwarding is configured to forward to a Tupos-controlled address (not a Seller address) to avoid any gap in communication.

---

## Summary of Recommended Actions (In Priority Order)

| # | Action | Timing |
|---|---|---|
| 1 | Add Pellworth consent to Schedule 4.6; confirm consent is being pursued; make it a closing condition | Before next amendment or side letter |
| 2 | Restore Section 4.11 (IP) to Fundamental Representations, or negotiate intermediate IP survival/cap protections | Before next amendment or side letter |
| 3 | Extend Escrow Release Date to 180 days or add product-quality survival of 12 months | With Item 2 |
| 4 | Add TSA extension mechanism for firmware build pipeline migration (60-day tail) | Before Closing |
| 5 | Add Fennick freight agreement to Schedule 2.1(c) or establish alternative freight relationship; extend TSA Service 8 to 90 days | Before Closing |
| 6 | Negotiate minimum Seller reserve post-Closing or increase escrow | Before Closing |
| 7 | Add Lakeshore acknowledgment to APA Section 3.2 Closing Deliverables and Article VII conditions | Before Closing |
| 8 | Confirm all intended hires are on updated Schedule 4.15 (due October 16, 2026) | By October 16, 2026 |
| 9 | Conform Key Employee Agreement jurisdiction to Manhattan | Next amendment cycle |
| 10 | Coordinate domain name and email forwarding timeline with Seller's name change | Post-Closing planning |