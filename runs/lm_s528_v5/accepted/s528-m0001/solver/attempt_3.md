# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Project Lantern – Review of Transaction Documents; Issues and Recommended Fixes

---

## I. CRITICAL ISSUES

### 1. "Specified Matters" Carve-Out Is Narrower Than the LOI Contemplated

**Where it appears:**
- LOI § 5.4 (letter_of_intent.md, p. 2): "the Definitive Agreement will provide for an **uncapped** Seller indemnity for **all** Losses from the Pinecrest Festival Incident, including attendee claims not yet asserted."
- SPA § 9.5(a) (stock_purchase_agreement_execution_draft.md, p. 13): the Cap does not apply to "Losses arising from the Specified Matters."
- Disclosure Schedule, Schedule 1.1(c) (seller_disclosure_schedule.md, p. 1): "Specified Matters" is defined as *Okafor et al. v. Lanthorn Stage Productions, Inc.* "solely with respect to the claims asserted by the named plaintiffs therein as of the date of the Agreement."

**Why it matters:**
The LOI committed to an uncapped indemnity for the entire Pinecrest Festival Incident. The SPA as drafted carves only the eleven named Okafor plaintiffs out of the $6,250,000 Cap. Everything else—(a) the four additional claimants who sent demand letters (Disclosure Schedule, Schedule 4.11, Item 2); (b) any future attendee, performer, vendor, contractor, or governmental-authority claim; and (c) the Ulster County Department of Health inquiry (Schedule 4.11, Item 3)—falls inside the Cap. Because the Cap equals the entire Escrow Amount ($6,250,000 = 10% of $62.5M), and the Escrow is the first source of recovery (SPA § 9.6(b)), a single large Okafor verdict plus any additional Pinecrest claims could exhaust the Cap, leaving Buyer with no further recovery from Seller for the remaining Pinecrest exposure.

**Recommended fix:**
Amend Schedule 1.1(c) to define "Specified Matters" as "the Pinecrest Festival Incident" (as defined in SPA § 1.1), without the "named plaintiffs only" limitation. Alternatively, add a separate sentence to SPA § 9.5(a) stating that the Cap does not apply to any Losses arising under Section 9.2(d). This restores the LOI bargain.

---

### 2. Set-Off Right Is Effectively Eliminated by the Seller Note's Definition

**Where it appears:**
- SPA § 1.1 (p. 2): "Indemnifiable Losses" means "Losses **claimed in good faith** by a Buyer Indemnified Party in a Claim Notice delivered in accordance with Section 9.4, **whether or not finally resolved**."
- SPA § 2.4 (p. 3): "Buyer shall be entitled to withhold and set off the amount of any Indemnifiable Losses against any payment of principal or interest otherwise due under the Seller Note."
- Seller Note § 1.1 (seller_promissory_note.md, p. 1): "Indemnifiable Losses" means "Losses that have been **finally determined by a non-appealable judgment** of a court of competent jurisdiction to be owed to Maker by Holder under Article IX of the Purchase Agreement."
- Seller Note § 4.2 (p. 2): to exercise set-off, Maker must deliver notice stating "the court, caption and date of the judgment determining the Indemnifiable Losses, **together with a copy of that judgment**."
- SPA § 11.6 (p. 15): "the Seller Note shall control with respect to payment under, and set-off against, the Seller Note."

**Why it matters:**
The SPA grants Buyer a broad set-off right for any good-faith claim, whether or not resolved. The Note narrows this to losses confirmed by a final, non-appealable judgment. Because the SPA's order-of-precedence clause (§ 11.6) gives the Note control over set-off, the Note's definition governs. In practice, this means Buyer cannot set off against the $12M Note until a New York court (or federal court sitting in New York, per SPA § 11.10) has issued a final, non-appealable judgment. Given that the Okafor case is still in discovery (Disclosure Schedule, Schedule 4.11, Item 1), that could be two or more years away—potentially after the Note matures (36 months post-Closing, i.e., September 2029). The set-off, which the LOI (p. 1, § 4.3) contemplated as a key intermediate remedy, is rendered practically useless.

**Recommended fix:**
Amend Seller Note § 1.1 to conform the definition of "Indemnifiable Losses" to the SPA: "Losses claimed in good faith by a Buyer Indemnified Party in a Claim Notice delivered in accordance with Section 9.4 of the Purchase Agreement, whether or not finally resolved, or finally determined by a non-appealable judgment." Amend Note § 4.2 to require delivery of the Claim Notice (or the judgment, if applicable) rather than only a judgment. This preserves the SPA's intended three-tier recovery structure (Escrow → set-off → direct claim).

---

### 3. Buyer's Indemnity for Seller Guarantees Is Uncapped and Overly Broad

**Where it appears:**
- SPA § 6.9(c) (p. 9): "Buyer shall indemnify, defend and hold harmless Seller and its Affiliates from and against all Losses incurred or sustained by Seller or any of its Affiliates under or in connection with the Seller Guarantees, **whether arising before or after the Closing**."
- Disclosure Schedule, Schedule 6.9 (seller_disclosure_schedule.md, pp. 4–5): six guarantees totaling approximately $5.7M in potential exposure (Calder Ridge $2.5M; Pinecrest Valley Farms LOC $750K; 145 Hudson Street lease guaranty (12 months' rent); Northbound/Ashgrove Lanterns $875K; Silverline/Mara Quell $1.24M; Meadowmere deposit $150K).
- SPA § 9.5 (p. 13): the Cap and Basket apply only to "the indemnification provided for in Section 9.2 and Section 9.3." Section 6.9(c) is a standalone covenant-based indemnity outside Article IX.

**Why it matters:**
This provision is uncapped and covers pre-Closing as well as post-Closing losses. If, for example, the Company misses a minimum guarantee at Calder Ridge in the 2027 season and the Authority calls Seller's $2.5M guaranty before Buyer has substituted its own credit support (SPA § 6.9(b) requires only "commercially reasonable efforts" and "as promptly as practicable"), Buyer must indemnify Seller for the full amount. The "before or after the Closing" language means even a pre-Closing default that is only discovered or called post-Closing triggers Buyer's obligation. The LOI does not appear to have addressed this specific indemnity; it looks like an insertion by Seller's counsel.

**Recommended fix:**
At minimum, (a) delete "whether arising before or after the Closing" and limit the indemnity to Losses arising from post-Closing defaults; (b) add a requirement that Buyer's obligation is triggered only after Buyer has had a reasonable period (e.g., 60 days) to substitute credit support following written notice from the beneficiary; and (c) cap Buyer's aggregate exposure under § 6.9(c) at the face amount of the applicable guarantee. Ideally, negotiate to delete the indemnity entirely and replace it with a covenant that Buyer will use commercially reasonable efforts to obtain releases, with Seller bearing the risk if a release is not obtained within 12 months post-Closing.

---

## II. SIGNIFICANT ISSUES

### 4. Timing Mismatch: Escrow Release, Note Maturity, and Litigation Timeline

**Where it appears:**
- SPA § 2.3 (p. 3): Escrow released 18 months after Closing (≈ March 2028).
- Seller Note § 2.1 (p. 1): Note matures 36 months after Closing (≈ September 2029).
- Disclosure Schedule, Schedule 4.11, Item 1 (p. 2): Okafor action "is in discovery" as of September 14, 2026.
- SPA § 9.1 (p. 11): Section 9.2(d) (Pinecrest indemnity) survives until 60 days after the applicable statute of limitations (≈ October 2028 for NY personal injury, 3 years from August 16, 2025).

**Why it matters:**
The Pinecrest litigation is unlikely to reach a final, non-appealable judgment before the Escrow is released in March 2028. After that date, Buyer's recovery depends on set-off against the Note (which, as noted in Issue 2, requires a final judgment) or direct collection from Seller. If the case is still on appeal when the Note matures in September 2029, Buyer loses the set-off remedy entirely and must pursue Seller as an unsecured creditor. The four additional demand-letter claimants (Schedule 4.11, Item 2) have not yet filed suit; their claims could arise after the Escrow release.

**Recommended fix:**
- Extend the Escrow release date for Pinecrest-related claims to the later of (a) 18 months post-Closing or (b) 60 days after final resolution of all Pinecrest-related claims. This can be done by amending SPA § 2.3 and Escrow Agreement § 1.1 ("Release Date") and § 6.1.
- Alternatively, add a specific provision in the Escrow Agreement that the Pending Claim Amount includes all claims related to the Pinecrest Festival Incident until finally resolved, regardless of the Release Date.

---

### 5. Insurance Reservations of Rights Create Coverage Uncertainty

**Where it appears:**
- Disclosure Schedule, Schedule 4.16 (p. 4): Keystone Atlantic (CGL) reserved rights "including as to punitive damages and the policy's crowd-control endorsement." Granite Shore (Umbrella) reserved rights "pending exhaustion of underlying limits."
- SPA § 9.5(e) (p. 13): indemnification payments are reduced by "insurance proceeds actually received."
- SPA § 6.14 (p. 10): Seller must cooperate in pursuing recovery under occurrence-based policies and remit proceeds to the Company.

**Why it matters:**
The CGL policy has only $1M per occurrence / $2M aggregate. The Okafor plaintiffs seek compensatory and punitive damages from eleven attendees; a verdict could easily exceed the CGL limits. The Keystone reservation as to the "crowd-control endorsement" suggests the insurer may deny coverage for the core negligence theory (failure to manage crowd flow). If coverage is denied, the full loss falls on the indemnity, making Issues 1 and 2 even more critical. The Umbrella ($25M) is excess over the CGL and also has a reservation.

**Recommended fix:**
This is not a drafting fix but a diligence item. Before Closing, we should:
- Obtain and review the full reservation-of-rights letters and the crowd-control endorsement.
- Confirm whether the CGL policy's $2M aggregate limit has been eroded by any other claims.
- Assess the likelihood of coverage for the Okafor claims and the four demand-letter claimants.
- If coverage is uncertain, this strengthens the case for fixing Issues 1 and 2 (uncapped Pinecrest indemnity and functional set-off).

---

### 6. Draft Press Release Draws Attention to Safety Practices

**Where it appears:**
- Draft Press Release § 7.2 (draft_press_release.md, p. 3): Q&A on the 2025 festival and on safety/crowd-management practices.
- Draft Press Release § 7.3 (p. 3): "Topics Not to Be Addressed" includes "pending or threatened litigation or regulatory matters."

**Why it matters:**
The approved response to "Will Doumus Live change Lanthorn's safety and crowd-management practices?" states: "Doumus Live will work with Lanthorn's operations team to share practices across its events, as it does with all of its businesses." While this is framed neutrally, in the context of a known crowd-surge incident and active litigation, it:
- Implies that Lanthorn's prior practices may have been deficient (otherwise why "share practices"?);
- Creates a contemporaneous public statement that opposing counsel could introduce in the Okafor litigation or in the four pending demand-letter claims to show that the buyer identified safety as an area for improvement; and
- Is in tension with § 7.3's instruction not to comment on "regulatory matters" (the Ulster County DOH inquiry, Schedule 4.11, Item 3).

**Recommended fix:**
Revise the safety Q&A to: "Fan safety is Lanthorn's highest priority. The company maintains written crowd-management and emergency-response plans for each event, consistent with applicable law and permit conditions." Delete the reference to "sharing practices." Ensure the holding statement and all approved responses are consistent with § 7.3.

---

## III. MODERATE / HOUSEKEEPING ISSUES

### 7. Governing Law Mismatch: SPA vs. Escrow Agreement

**Where it appears:**
- SPA § 11.10 (p. 15): New York law; exclusive jurisdiction in Manhattan.
- Escrow Agreement § 12 (indemnity_escrow_agreement.md, p. 4): Delaware law; exclusive jurisdiction in Delaware (Court of Chancery / Superior Court / D. Del.).

**Why it matters:**
SPA § 11.6 provides that the Escrow Agreement "shall control with respect to the Escrow Funds." If a dispute arises over whether a particular claim is a valid "Pending Claim Amount" or over the timing of release, it would be litigated in Delaware under Delaware law, while the underlying indemnity dispute would be in New York. This creates the risk of inconsistent rulings and increased cost.

**Recommended fix:**
This is a common and generally acceptable structure (escrow agents prefer their home-state law). If the client is comfortable, no change is needed. If desired, we could negotiate to conform the Escrow Agreement to New York law, but Ostrander Trust may resist given its Wilmington, Delaware office (Escrow Agreement § 13, p. 5).

---

### 8. Calder Ridge Non-Compete Constrains Post-Closing Strategy

**Where it appears:**
- Disclosure Schedule, Schedule 4.10(a), Item 13 (p. 2): The Calder Ridge agreement prohibits the Company from "promoting any concert at an outdoor venue with capacity greater than 10,000 within 60 miles of the Calder Ridge Amphitheater during the term of the agreement, other than the Pinecrest Valley Music Festival."
- Term runs through December 31, 2030 (Schedule 4.10(a), Item 3).

**Why it matters:**
If Doumus Live intends to promote events at other large outdoor venues in the Hudson Valley / lower New England corridor (e.g., a new amphitheater project or an existing venue within 60 miles of Calder Ridge), the Company is contractually barred from doing so through 2030. This is a business constraint that should be factored into post-Closing integration planning.

**Recommended fix:**
No contractual fix available pre-Closing (the restriction is in the Company's existing contract). Flag to the client's business team for integration planning. Consider whether the Calder Ridge consent (Annex C lists only Pivotline; the Calder Ridge consent is referenced in Schedule 4.10(a), Item 3, and would presumably be a Required Consent under SPA § 4.10(a)(x)) provides an opportunity to negotiate a modification of the non-compete as a condition of consent.

*Note:* Annex C lists only the Pivotline Ticketing consent. The Calder Ridge agreement (Schedule 4.10(a), Item 3) requires "the Authority's prior written consent" for any >50% equity transfer. It is not listed on Annex C. This appears to be an omission.

**Additional fix:** Add the Calder Ridge Amphitheater Authority consent to Annex C.

---

### 9. Key Employee Retention Is a Closing Condition but Not a Post-Closing Guarantee

**Where it appears:**
- SPA § 7.2(f) (p. 11): Closing is conditioned on the Key Employee Agreement being "in full force and effect" and Szabo not having "repudiated it or given notice of her intention to terminate."
- Key Employee Agreement § 1.2 (key_employee_agreement_szabo.md, p. 1): Initial Term is 3 years from Closing; auto-renews for 1-year periods.
- Key Employee Agreement § 6.6 (p. 3): Szabo may resign without Good Reason on 90 days' notice.
- Key Employee Agreement § 10.9 (p. 5): Buyer is a third-party beneficiary only of Section 8 (restrictive covenants).

**Why it matters:**
Buyer's protection is limited to the pre-Closing condition. After Closing, Szabo can resign without Good Reason on 90 days' notice and owe no payment to Buyer or the Company (Key Employee Agreement § 7.5). Her retention incentives are the LTI Award ($900K target, vesting over 3 years) and the Closing Payment ($150K, repayable only for Cause termination or resignation without Good Reason within the first year). If she leaves in year two, she keeps the Closing Payment and any vested LTI tranches, and Buyer's only remedy is the 12-month non-compete and 18-month non-solicitation.

**Recommended fix:**
This is a business risk, not a drafting defect. The client should be aware that the LOI (p. 3, § 7.1) described Szabo's continued service as "essential to the value of the Business." If the client wants stronger protection, consider negotiating a longer non-compete (e.g., 24 months) or a stay bonus that claws back if she departs before year three. However, these would need to be raised with Szabo directly and may affect her willingness to sign.

---

### 10. Cash at Closing – Confirm Liquidity

**Where it appears:**
- SPA § 2.2(a) (p. 3): Cash at Closing = $62.5M − $12M (Note) − $6.25M (Escrow) − Indebtedness − Transaction Expenses ± working capital adjustment.
- Disclosure Schedule, Schedule 4.10(a), Item 9 (p. 2): Hudson Crest Bank revolving credit facility of $5M to be paid off at Closing.
- Disclosure Schedule, Schedule 4.13(b), Item 2 (p. 3): Transaction Retention Bonus Plan – $590K (50% of $1.18M) payable at Closing, plus employer payroll taxes, constitutes Transaction Expenses.
- SPA § 5.5 (p. 7): Buyer represents it has sufficient funds. LOI § 8: no financing condition.

**Why it matters:**
Estimated cash outlay at Closing: $62.5M − $12M − $6.25M − $5M − ~$650K ≈ **$38.6M** (before working capital adjustment, which could be positive or negative given the −$1.85M target). The client has represented (SPA § 5.5) that it has sufficient cash. We should confirm with the client's treasury that this liquidity is available and that no financing arrangement (which would create Senior Indebtedness and trigger the Note's subordination provisions) is contemplated.

**Recommended fix:**
Confirm with client. If any portion is financed, the lender's documentation must be reviewed for consistency with the Note's subordination provisions (Note § 7) and the SPA's "Senior Indebtedness" definition.

---

## IV. ITEMS I CANNOT RESOLVE FROM THE DOCUMENTS

| # | Item | Why I Cannot Resolve It |
|---|------|------------------------|
| A | Whether the Calder Ridge Amphitheater Authority consent is truly required and, if so, why it is omitted from Annex C. | Annex C lists only Pivotline. Schedule 4.10(a), Item 3 states the Calder Ridge agreement "requires the Authority's prior written consent" for >50% transfers. It is possible the consent was obtained before the SPA was drafted, or that the parties determined it was not a "Required Consent" under the defined term. I need to confirm with the client whether this consent has been obtained or is in progress. |
| B | The status of the four demand-letter claimants (Schedule 4.11, Item 2). | The Disclosure Schedule states "No action has been filed on behalf of those individuals as of the date of the Agreement." I do not have the letters themselves (they are in Data Room folder 7.2, which is not in this folder). I cannot assess the severity of the claims or whether they are likely to be filed before the Escrow release. |
| C | The terms of the crowd-control endorsement in the Keystone Atlantic CGL policy. | Schedule 4.16 references the reservation "including as to… the policy's crowd-control endorsement," but the policy and endorsement are not in this folder (they are in the Data Room). I cannot assess whether the endorsement would exclude or limit coverage for the Okafor claims. |
| D | The identity of the Lanthorn CEO and other spokespersons for the press release. | The draft press release has [Name] placeholders in § 8. This is a practical item for the client to confirm before Closing. |
| E | Whether the Okafor case will be resolved before the Note matures (September 2029). | The case is in discovery as of September 2026. I have no information about the court's scheduling orders or the parties' litigation posture. This bears directly on the adequacy of the Escrow period and the set-off remedy. |
| F | The client's actual cash position and whether any financing is contemplated. | SPA § 5.5 is a representation, but I have no independent confirmation of the client's liquidity. |

---

## V. SUMMARY OF RECOMMENDED ACTIONS (IN PRIORITY ORDER)

1. **Amend Schedule 1.1(c)** to define Specified Matters as the entire Pinecrest Festival Incident (restore LOI § 5.4).
2. **Amend Seller Note § 1.1 and § 4.2** to conform the set-off definition to SPA § 2.4 (good-faith claims, not only final judgments).
3. **Negotiate SPA § 6.9(c)** to limit Buyer's Seller-Guarantee indemnity (delete "before or after the Closing"; add cure period; cap at face amount).
4. **Add Calder Ridge consent to Annex C** and confirm status.
5. **Extend Escrow release** for Pinecrest-related claims beyond 18 months.
6. **Revise press release safety Q&A** to avoid implying prior deficiencies.
7. **Confirm client liquidity** for ~$38.6M cash at Closing.
8. **Request from Data Room**: crowd-control endorsement, reservation-of-rights letters in full, demand letters from the four unfiled claimants, and the Calder Ridge consent correspondence.