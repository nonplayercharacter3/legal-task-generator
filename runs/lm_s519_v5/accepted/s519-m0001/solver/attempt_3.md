# MEMORANDUM

**TO:** [Partner]
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Stonur Interactive Holdings, Inc. – Acquisition of Lanterncrow Games, Inc.: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all eight documents in the matter folder. Below are the issues I identified, organized by severity. For each issue I cite the relevant document and section, explain why it matters to Stonur, and recommend a fix.

---

## Issue 1 — Engine License Change-of-Control Consent Omitted from Required Consents

**Documents:** SPA, Annex B (Required Consents); Disclosure Schedule, § 6.1; Engine License Agreement § 14.2–14.3 (as described in Disclosure Schedule § 6.1)

**Description.** Annex B to the SPA lists only one Required Consent: the landlord's consent under the Office Lease. The Engine License Agreement with Pyrewind Engine Technologies Ltd. is not included. Disclosure Schedule § 6.1 expressly states that § 14.2 of the Engine License Agreement deems a change of control to be an assignment requiring the licensor's prior written consent, that § 14.3 provides any purported assignment without consent is *void*, and that the licensor may terminate on 60 days' notice. It further states that "the sale of the Shares to Buyer under the Agreement will constitute a change of control of the Company for purposes of Section 14.2."

**Why it matters to Stonur.** The Engine License is the license to the game engine used in *Ashfall Requiem* and *Project Emberlight* (Disclosure Schedule § 6.1; § 10.2(a)). Without the licensor's consent, the license is void ab initio under § 14.3, and the licensor may terminate on 60 days' notice. Because the consent is not a Required Consent:

- It is not a condition to Stonur's closing obligation (SPA § 6.2(c));
- Seller has no affirmative covenant to obtain it (SPA § 5.4 applies only to Required Consents); and
- Under SPA § 11.4, the Disclosure Schedule § 6.1 disclosure is deemed made for purposes of § 3.9 (Material Contracts) as well, because the relevance is "reasonably apparent on the face of such disclosure." This likely carves out the § 3.9(b) representation that each Material Contract is "valid and binding" and "in full force and effect," leaving Stonur with no indemnification claim if the engine license is void or terminated post-closing.

In short, Stonur may have closed without a valid engine license and with no contractual remedy.

**Recommended fix.** If the consent has not yet been obtained, request it immediately and document it. If the consent was obtained but simply omitted from Annex B, execute a confirmatory amendment or side letter. If the consent was never sought, assess whether the licensor has affirmatively confirmed the license remains in effect; if not, evaluate the indemnification position under § 3.9(b) (arguing the § 11.4 cross-disclosure should not apply because the § 6.1 disclosure is specifically tied to § 3.5, not § 3.9). In any future amendment or restatement, add the Engine License consent to Annex B.

---

## Issue 2 — TSA Extension Notice Delivered After the Contractual Deadline

**Documents:** TSA § 3.2; TSA Extension Notice Letter, dated December 18, 2026

**Description.** TSA § 3.2 provides that the Company may extend the Initial Service Term by delivering written notice "no later than forty-five (45) days prior to the expiration of the Initial Service Term." The Initial Service Term is 120 days after the Closing Date of September 30, 2026, expiring on **January 28, 2027**. Forty-five days before January 28, 2027 is **December 14, 2026**. The extension notice letter is dated **December 18, 2026** — four days after the deadline.

**Why it matters to Stonur.** The extension was necessary to avoid cutover of production game servers during the year-end holiday period and the first-quarter 2027 live events (Extension Notice Letter §§ 3.1, 3.3, 5.3). If the notice is untimely, the Company may not have validly exercised the extension right, and the Backend Hosting Services and Platform Certification Services would expire on January 28, 2027. The Company would then be operating a live game with a global player base without a contractual right to backend hosting or certification support during peak traffic periods.

**Recommended fix.** Immediately write to Seller (Provider) confirming that the extension is effective, citing (a) the de minimis nature of the four-day delay, (b) Provider's apparent assent if it has acknowledged the letter or continued performing, and (c) the equitable principle that a party who accepts the benefit of a late notice with knowledge of the lateness may be estopped from asserting the technical default. If Provider objects, negotiate a ratification or amendment. Going forward, calendar all TSA notice deadlines with internal leads of at least 10 days.

---

## Issue 3 — Intellectual Property Representations Not Designated as Fundamental Representations

**Documents:** LOI ¶ 4.2; SPA § 1.1 (definition of "Fundamental Representations"); Disclosure Schedule, Part F (§ 24.1)

**Description.** LOI ¶ 4.2 states: "The organization, authority, capitalization **and intellectual property** representations would be designated as 'fundamental representations' in the Purchase Agreement." It further states: "Buyer regards the intellectual property representations as central to its valuation of the Company." However, Disclosure Schedule Part F (§ 24.1) designates only SPA §§ 3.1, 3.2, and 3.3 as Fundamental Representations. Section 3.14 (Intellectual Property) is omitted.

**Why it matters to Stonur.** The consequences of the omission are significant:

| | Fundamental Reps | General Reps (incl. § 3.14 as drafted) |
|---|---|---|
| **Cap** | Purchase Price ($84M) (SPA § 9.5(c)) | 10% of Purchase Price ($8.4M) (SPA § 9.5(b)) |
| **Deductible** | None (SPA § 9.5(a)) | $420,000 (SPA § 9.5(a)) |
| **Survival** | 60 days after statute of limitations (SPA § 9.1) | Earlier of 12 months post-closing or Final Payment Date (~Feb. 27, 2027) (SPA § 9.1) |

Because the Company's value is substantially derived from its IP (*Ashfall Requiem*, *Project Emberlight*, trademarks, copyrights), Stonur is exposed to IP claims with a $8.4M cap, a $420K deductible, and a survival period of only ~5 months (see Issue 4).

**Recommended fix.** Negotiate an amendment to Disclosure Schedule Part F to add Section 3.14 (or at minimum §§ 3.14(a), (b), and (e) — title, ownership, and contributor assignments) to the Fundamental Representations. If Seller resists, consider whether the purchase price or indemnity escrow should be adjusted to compensate for the reduced protection.

---

## Issue 4 — General Representation Survival Effectively Limited to Approximately Five Months

**Documents:** SPA § 9.1 (Survival); SPA § 1.1 (definition of "Final Payment Date"); Seller Note § 2.1 (Maturity Date)

**Description.** SPA § 9.1 provides that general representations and warranties survive "until the earlier of (i) the date that is twelve (12) months after the Closing Date and (ii) the Final Payment Date." "Final Payment Date" is defined in § 1.1 as "the stated maturity date of the Seller Note or, if earlier, the date on which the Seller Note is paid in full." The Seller Note (§ 2.1) matures **150 days after the Issue Date** (September 30, 2026), i.e., approximately **February 27, 2027**.

The earlier of 12 months (September 30, 2027) and the Final Payment Date (February 27, 2027) is **February 27, 2027** — only about five months after closing.

**Why it matters to Stonur.** All non-fundamental, non-tax representations — including Material Contracts (§ 3.9), Litigation (§ 3.12), Compliance with Laws (§ 3.13), Data Privacy (§ 3.15), Employee Benefits (§ 3.17), Employment Matters (§ 3.18), Insurance (§ 3.19), and Undisclosed Liabilities (§ 3.7) — expire in approximately five months. Issues that are latent at closing (e.g., a platform holder dispute, a data privacy violation, an employment claim, an insurance coverage gap) may not manifest within that window. Stonur would have no indemnification recourse after February 27, 2027 for these matters.

The LOI (¶ 4.4) stated survival periods would be "to be agreed in the Purchase Agreement" and did not flag the interaction between the Note maturity and the survival clause.

**Recommended fix.** Amend SPA § 9.1 to decouple general rep survival from the Final Payment Date. A market-standard approach for a deal of this size is 18 months for general reps (or 12 months for non-fundamental reps with the Final Payment Date as a floor, not a ceiling). Alternatively, extend the Seller Note maturity to at least 12 months post-closing so that the "earlier of" formulation produces a 12-month survival period. If the Note maturity cannot be changed (Seller may resist), the survival clause must be amended independently.

---

## Issue 5 — Seller Note Governed by California Law with Los Angeles Jurisdiction

**Documents:** Seller Note §§ 9.1–9.2; SPA § 11.9; LOI ¶ 16

**Description.** Seller Note § 9.1 selects **California** law. § 9.2 provides for exclusive jurisdiction in **state or federal courts in Los Angeles County, California**. The SPA (§ 11.9), the TSA (§ 12.5), the Key Employee Agreement (§ 15.1), the NDA (§ 15.1), and the LOI (¶ 16) all select **Delaware** law and Delaware courts.

SPA § 11.12 (Order of Precedence) provides that in the event of a conflict between the SPA and an Ancillary Agreement, "the Ancillary Agreement shall control as to matters arising under it." A dispute over setoff under SPA § 9.8 / Note § 5, or over the Note's payment obligations, would likely be governed by California law and litigated in Los Angeles.

**Why it matters to Stonur.** Stonur is a Delaware corporation headquartered in Seattle. California governing law and Los Angeles forum selection are inconsistent with the rest of the deal, increase litigation cost and complexity, and may produce different substantive outcomes (e.g., California's more debtor-friendly interpretation of subordination and setoff provisions). This appears to be a drafting error — likely the Note was prepared from a California-based template.

**Recommended fix.** Amend Seller Note §§ 9.1 and 9.2 to conform to Delaware law and the Delaware forum selection used in the SPA and other Ancillary Agreements. If Seller resists on the ground that the Note has already been issued, document the amendment by written instrument signed by both parties (Note § 10.6).

---

## Issue 6 — No Working Capital Adjustment Mechanism

**Documents:** LOI ¶ 2.3; SPA Article II (no working capital provision)

**Description.** LOI ¶ 2.3 states: "The Purchase Price is based on Buyer's review of the information Seller and the Company have provided to date... It assumes that the Company will deliver a normalized level of working capital at the Closing, sufficient to operate the business in the ordinary course. **Buyer reserves the right to propose a customary working capital mechanism** if confirmatory diligence shows that the Company's working capital fluctuates materially from period to period."

The executed SPA contains no working capital adjustment, no target working capital definition, and no post-closing true-up mechanism. The purchase price is a fixed $84 million.

**Why it matters to Stonur.** If the Company's working capital at closing is materially below the level assumed in valuation (e.g., due to unusual payables timing, inventory of development hardware, or prepaid platform fees), Stonur overpays with no contractual adjustment. For a game studio with seasonal revenue patterns (holiday spikes, content release cycles), working capital can fluctuate significantly.

**Recommended fix.** If the closing has already occurred (as the dated ancillary agreements suggest), assess whether working capital at closing was in line with the assumption. If it was materially deficient, raise the issue with Seller informally and evaluate whether a claim exists under the § 3.7 (Undisclosed Liabilities) or § 3.6 (Financial Statements) representations. For any future transaction or amendment, include a working capital peg with a post-closing adjustment period of 60–90 days.

---

## Issue 7 — TSA Lacks Service Credits or Financial Remedies for SLA Misses

**Documents:** TSA § 5.2, Schedule A Part 1 § 6 (Service Levels); TSA § 9.2 (Exclusion of Consequential Damages); TSA § 9.3 (Cap)

**Description.** The TSA specifies service level targets (99.5% monthly availability; 15-minute response for severity 1 incidents) but provides no service credits, liquidated damages, or fee reductions for failure to meet them. The sole remedy in § 5.2 for an availability miss is: "Provider will promptly investigate the root cause, deliver a written incident report to the Company within five (5) Business Days, and implement a corrective action plan."

Furthermore, § 9.2 excludes consequential damages (including lost profits) except for data security, confidentiality, and gross negligence/willful misconduct/fraud breaches. § 9.3 caps aggregate liability at total Service Fees paid and payable.

The Extension Notice Letter (§ 8.3) references a "matchmaking degradation in November 2026" for which Provider delivered an incident report — confirming that SLA misses are already occurring in practice.

**Why it matters to Stonur.** *Ashfall Requiem* has an active global player base. An outage or degradation during a live event or holiday period can cause player churn, negative press, and revenue loss that far exceeds the Service Fees cap. Stonur/Company has no financial remedy for SLA misses short of proving gross negligence or willful misconduct, and even then recovery is capped at total Service Fees (which, on a cost basis without markup, are likely modest).

**Recommended fix.** Negotiate a service credit schedule (e.g., 5% of monthly Service Fees for each 0.1% below the 99.5% availability target, up to 100% of monthly fees for availability below 95%). Alternatively, add a liquidated damages provision for severity 1 incidents exceeding a specified duration. At minimum, carve out "lost revenue directly attributable to a Provider-caused outage" from the consequential damages exclusion in § 9.2.

---

## Issue 8 — Pre-Closing Services (Email, HR, Payroll) Not Covered by TSA; Migration Must Be Complete at Closing

**Documents:** Disclosure Schedule §§ 12.2, 21.1(c); TSA Schedule A (scope limited to Backend Hosting and Platform Certification); SPA § 5.11

**Description.** The Intercompany Services Arrangement (Disclosure Schedule § 21.1) included, in addition to the hosting and certification services covered by the TSA: (c) "enterprise e-mail, human resources information system and payroll processing," and (d) "participation in Seller's group insurance and benefits arrangements." Disclosure Schedule § 12.2 states: "Before the Closing, the Company will migrate those functions to standalone accounts held in the Company's name."

The TSA covers only Backend Hosting Services and Platform Certification Services. It does not provide email, HR, or payroll services post-closing. SPA § 5.11 requires all intercompany arrangements (other than Ancillary Agreements) to be terminated before the Closing.

**Why it matters to Stonur.** If the migration of email, HR, and payroll to standalone Company accounts was not completed before the September 30, 2026 Closing, the Company may have lost access to those functions on day one with no contractual right to continue receiving them from Seller. This is an operational risk that could disrupt payroll, benefits administration, and day-to-day communications.

Additionally, Disclosure Schedule § 18.2 states that Company employees participate in Seller's master insurance policies "through December 31, 2026, after which coverage will be provided under plans maintained by Buyer or the Company." Stonur must ensure replacement coverage is in place by January 1, 2027.

**Recommended fix.** Confirm that the email/HR/payroll migration was completed before the Closing. If not, negotiate a short-term extension of those services with Seller (outside the TSA) or expedite standalone setup. Confirm that Buyer/Company group insurance policies are bound effective January 1, 2027.

---

## Issue 9 — Seller Non-Compete Does Not Cover Titles in Development

**Documents:** SPA § 5.8(a)(i); Key Employee Agreement § 1 (definition of "Competing Business"); Disclosure Schedule § 10.3(c) (*Project Emberlight*)

**Description.** SPA § 5.8(a)(i) restricts Seller from developing "any video game that is a dark-fantasy action role-playing game substantially similar in genre, setting and gameplay to '**Ashfall Requiem**.'" The restriction is limited to *Ashfall Requiem* and does not extend to *Project Emberlight* or any other title in development.

By contrast, the Key Employee Agreement's definition of "Competing Business" (§ 1) covers games similar to *Ashfall Requiem* "**or to any title that the Company has in development and in which Executive materially participated during the last twenty-four (24) months of the Employment Period**."

**Why it matters to Stonur.** Seller (Zudeil) is free to develop and publish a dark-fantasy ARPG substantially similar to *Project Emberlight* — a title Stonur is acquiring as part of the Company. Stonur has paid $84 million for the Company's IP including *Project Emberlight*, but Seller can compete directly against that title using knowledge gained from its three-year ownership. Only Brenhaven (via the Key Employee Agreement) is restricted from working on a similar game; Seller as an entity is not.

**Recommended fix.** Amend SPA § 5.8(a)(i) to extend the non-compete to cover "any video game substantially similar in genre, setting and gameplay to *Ashfall Requiem* or to any Company Product that is in development as of the Closing Date." If Seller resists, consider whether the non-compete should at minimum cover games similar to any title in which Seller's personnel materially participated during the two years pre-closing.

---

## Issue 10 — Key Employee Agreement Equity Award Is Conditional on Compensation Committee Approval

**Documents:** Key Employee Agreement § 4.4; SPA § 6.2(f)

**Description.** § 4.4 provides: "**Subject to approval by the compensation committee of Parent's board of directors**, which Parent will seek at the committee's first regularly scheduled meeting after the Effective Date, Parent will grant Executive restricted stock units... with an aggregate grant-date value of $1,800,000."

The SPA (§ 6.2(f)) makes the Key Employee Agreement a condition to Stonur's closing obligation. The agreement as executed includes the conditional equity provision.

**Why it matters to Stonur.** If the compensation committee declines or delays the award, Brenhaven's total compensation package is reduced by $1.8 million in equity value. While this is not explicitly a "Good Reason" trigger under § 6.4, it could: (a) undermine the retention purpose of the agreement; (b) give Brenhaven leverage to negotiate a side letter or claim constructive Good Reason based on § 6.4(d) (Company's material breach); and (c) create a morale issue within the studio. Conversely, if the committee approves, Stonur has a binding obligation to grant the award.

**Recommended fix.** Confirm that the compensation committee has scheduled the award for its next meeting and that the grant is on track. If there is any doubt, consider whether a side letter or board resolution should commit to the award to avoid retention risk. Document the committee's approval promptly.

---

## Issue 11 — "Knowledge of Seller" Limited to Three Individuals

**Documents:** SPA § 1.1 (definition of "Knowledge of Seller")

**Description.** "Knowledge of Seller" means "the actual knowledge of **Odalys Brenhaven and the Company's Head of Finance and Head of Technology**, after reasonable inquiry of their direct reports."

**Why it matters to Stonur.** All knowledge-qualified representations (e.g., § 3.9(b) no breach of Material Contracts, § 3.12 no threatened litigation, § 3.14(d) no third-party IP infringement, § 3.18 no union activity) are limited to what these three individuals know. If another officer, manager, or director of the Company knew of an issue, it is not imputed to Seller. This narrows the scope of knowledge-qualified reps and makes them easier for Seller to defend.

Additionally, post-closing, the Head of Finance and Head of Technology may depart. If a knowledge-qualified rep is tested at closing and those individuals have already left (or are in the process of leaving), the scope of "Seller's Knowledge" becomes contested.

**Recommended fix.** This is a negotiated term and difficult to change post-signing. However, Stonur should: (a) confirm the identities of the Head of Finance and Head of Technology as of the Closing Date; (b) in any indemnification claim, specifically identify what those individuals knew or should have known after reasonable inquiry; and (c) consider whether the definition should be broadened in any amendment to include the Company's General Counsel or other senior personnel.

---

## Issue 12 — Seller Note Has No Periodic Payments, Limiting Setoff Leverage

**Documents:** Seller Note § 3.2 (Payment of Interest); SPA § 9.8 (Right of Setoff)

**Description.** The Note provides that "All accrued interest is payable in arrears on the Maturity Date" (§ 3.2). There are no periodic principal or interest installments. The entire $12 million principal plus ~$162,000 in interest (6% for 150 days) is due in a single payment at maturity (~February 27, 2027).

SPA § 9.8 permits setoff against "any amount of principal or interest then due or thereafter to become due under the Seller Note" and allows withholding "as of the date on which a payment under the Seller Note is due."

**Why it matters to Stonur.** Because there is only one payment date (maturity), Stonur's setoff and withholding rights are practically exercisable only at ~month 5. If Stonur discovers a rep breach at month 2, it cannot withhold against a periodic payment; it must either (a) wait until maturity to set off, or (b) pursue a direct claim against Seller (subject to the non-recourse limitation in SPA § 11.13 and Seller's creditworthiness after distributing the $72 million cash proceeds).

**Recommended fix.** If the Note has not yet been paid, consider negotiating periodic interest payments (e.g., quarterly) to create more setoff opportunities. Alternatively, add a provision to SPA § 9.8 permitting Stonur to withhold from *any* amount payable to Seller under *any* Ancillary Agreement (including TSA Service Fees, though those flow from Company to Seller, not Buyer to Seller). At minimum, ensure that any indemnification claim is asserted in writing before the Maturity Date to preserve the withholding right.

---

## Issue 13 — DDoS Attack Disclosure Raises Potential Rep Breach

**Documents:** Disclosure Schedule § 15.6; SPA § 3.14(g)

**Description.** Disclosure Schedule § 15.6 (corresponding to SPA § 3.14(g)) discloses that on March 11, 2025, a DDoS attack "caused intermittent connection failures for approximately four (4) hours." SPA § 3.14(g) represents that "in the past three (3) years there has been no failure, breakdown, outage or unauthorized intrusion of or into the IT Systems that has caused a **material disruption** to any Company Product."

**Why it matters to Stonur.** If the four-hour DDoS event constituted a "material disruption" to *Ashfall Requiem* (a live game with a global player base), the § 3.14(g) representation is inaccurate. The Disclosure Schedule § 1.4 "No Admission" clause states that disclosure is not an admission of materiality, but the substance of the event (4 hours of intermittent failures on a live game) suggests materiality. A breach of § 3.14(g) would give Stonur an indemnification claim — but subject to the $420,000 deductible, the $8.4 million cap, and the ~5-month survival period (Issue 4).

**Recommended fix.** Assess the actual player impact of the March 2025 DDoS event (concurrent user drop-off, session abandonment rates, support ticket volume). If the impact was material, assert the claim before the survival period expires (~February 27, 2027). Document the analysis to support a good-faith claim under SPA § 9.4(c) (Direct Claims).

---

## Issue 14 — Key Employee Agreement "Good Reason" Definition Creates Significant Termination Cost Exposure

**Documents:** Key Employee Agreement § 6.4, § 7.2

**Description.** "Good Reason" (§ 6.4) includes: (a) material reduction in Base Salary or target Annual Bonus; (b) "a material diminution in Executive's title, authority, duties or responsibilities as Studio Head, **including removal of Executive's creative leadership of 'Ashfall Requiem'**"; (c) relocation by more than 50 miles; or (d) Company's material breach.

If Brenhaven resigns for Good Reason (or is terminated without Cause), § 7.2 entitles her to: 12 months' Base Salary ($425,000), prorated Annual Bonus (up to ~$212,500), unpaid Retention Bonus installments (up to $300,000), 12 months of COBRA premiums, and accelerated vesting of 12 months of LTIP equity (up to ~$450,000 value). Total exposure: approximately **$1.4–$1.5 million** plus COBRA.

**Why it matters to Stonur.** The Good Reason definition is unusually specific and protective. If Stonur wishes to restructure the studio post-acquisition — for example, integrating *Ashfall Requiem* development into a broader portfolio strategy, appointing a creative director to oversee the title, or relocating teams — it risks triggering a Good Reason resignation and the associated severance. The reference to "creative leadership of *Ashfall Requiem*" means that even a lateral reassignment that removes her hands-on creative role could constitute Good Reason.

**Recommended fix.** Before making any organizational changes affecting Brenhaven's role, consult with employment counsel to assess Good Reason risk. If a restructure is planned, consider negotiating a mutual amendment to § 6.4(b) that specifies what constitutes a "material diminution" (e.g., only a reduction in direct reports below a specified number, or a change in reporting line). At minimum, ensure that any change is structured to preserve her "creative leadership" title and authority over *Ashfall Requiem*.

---

## Issue 15 — TSA Force Majeure May Not Cover Capacity Shortfalls During Peak Periods

**Documents:** TSA § 2.2 (Scope); TSA § 12.3 (Force Majeure); Extension Notice Letter § 3.3

**Description.** TSA § 2.2 requires Provider to maintain services at "substantially the same scope, volume, priority, service levels and quality" as the prior 12 months, with an exception for "increases in player concurrency and traffic reasonably associated with scheduled content updates, seasonal events and holiday periods **of the kind experienced during that period**."

If this year's holiday traffic exceeds last year's (e.g., due to a more successful content release or broader marketing), the excess is not covered by § 2.2. The force majeure provision (§ 12.3) covers events "beyond [Provider's] reasonable control" (natural disasters, war, epidemics, etc.) but would not cover a mere traffic spike that Provider's infrastructure cannot handle.

**Why it matters to Stonur.** The Extension Notice Letter (§ 3.3) specifically flags the year-end holiday period and Q1 2027 live events as high-traffic windows. If traffic exceeds the prior-year baseline and Provider's infrastructure degrades, the Company may have no contractual remedy because the volume was "materially greater" than the § 2.2 baseline.

**Recommended fix.** In the next Service Coordinator meeting, provide Provider with updated concurrency forecasts for the holiday period and Q1 events (as the Extension Notice Letter § 3.3 contemplates). Obtain Provider's written confirmation that its infrastructure is sized to handle the forecast. If Provider cannot confirm, negotiate a temporary capacity commitment or identify a backup provider for overflow.

---

## Issue 16 — SPA Non-Recourse Limitation May Impair Indemnification Recovery

**Documents:** SPA § 11.13 (Non-Recourse); SPA § 9.2 (Indemnification by Seller)

**Description.** SPA § 11.13 provides that the Agreement "may only be enforced against... the entities that are expressly named as parties hereto, and no past, present or future director, officer, employee, incorporator, member, partner, stockholder or Affiliate of any party... shall have any liability for any obligations or liabilities of such party under this Agreement."

**Why it matters to Stonur.** Stonur's indemnification claims under § 9.2 can be made only against Zudeil Entertainment Group, LLC — not against its members, managers, or parent. After receiving $72 million in cash at closing plus a $12 million Note, Zudeil may distribute the cash to its members, leaving the entity with limited assets to satisfy indemnification claims. Stonur's practical recovery depends on (a) the setoff right against the Note (SPA § 9.8) and (b) Zudeil's post-distribution creditworthiness.

**Recommended fix.** Monitor Zudeil's post-closing financial condition. If Zudeil makes large distributions to its members shortly after closing, assess whether such distributions constitute a fraudulent transfer or breach of the implied covenant of good faith. Ensure that any indemnification claims are asserted and set off against the Note before it is paid in full. Consider whether a R&W insurance policy (contemplated but not obtained per LOI ¶ 4.7) could have provided an additional recovery source.

---

## Issue 17 — Insurance Coverage Gap After December 31, 2026

**Documents:** Disclosure Schedule § 18.2; Disclosure Schedule § 20.1–20.2

**Description.** Disclosure Schedule § 18.2 states that Company employees participate in Seller's master medical, dental, vision, life, and disability policies "through December 31, 2026, after which coverage will be provided under plans maintained by Buyer or the Company." Disclosure Schedule § 20.2 states that the Company's D&O coverage under Seller's policy "ends at the Closing, subject to the run-off provisions of the policy."

**Why it matters to Stonur.** If Buyer/Company has not bound replacement group health, life, and disability coverage effective January 1, 2027, there is a gap in employee benefits that could violate SPA § 10.1 (which requires maintaining base salary/wage but does not explicitly address benefits continuity) and the Key Employee Agreement § 5.1 (which entitles Brenhaven to participate in Parent's benefit plans). A benefits gap could also trigger Good Reason under Key Employee Agreement § 6.4(d) (Company's material breach).

The D&O run-off coverage is critical for protecting Brenhaven and other officers from pre-closing claims. Confirm the run-off period and whether a tail policy has been purchased.

**Recommended fix.** Confirm that replacement group insurance policies are bound effective January 1, 2027. Confirm the D&O run-off/tail coverage period and that Brenhaven is covered. If any gap exists, remediate immediately.

---

## Issue 18 — Pending Trademark Applications: Representation May Not Cover Rejection Risk

**Documents:** SPA § 3.14(a); Disclosure Schedule § 15.1(a)

**Description.** SPA § 3.14(a) represents that all registered and applied-for Owned Intellectual Property listed in the Disclosure Schedule includes marks that are "subsisting, valid and enforceable." The Disclosure Schedule lists two pending applications: LANTERNCROW (App. No. 98/441,306) and CINDERWAKE (App. No. 99/017,552).

**Why it matters to Stonur.** A pending application is not a "registration." If the USPTO or EUIPO rejects either application, the representation that the IP is "valid and enforceable" may be inaccurate — but Seller could argue that a pending application is "subsisting" (i.e., still pending and not abandoned) even if ultimately rejected. The rep does not explicitly warrant that the applications will register.

This is a lower-severity issue because the LANTERNCROW word mark is already registered (Reg. No. 6,120,874), and CINDERWAKE is a seasonal content brand. But if CINDERWAKE is rejected and a third party registers it, the Company could face trademark issues for its seasonal content.

**Recommended fix.** Monitor the status of both pending applications. If either receives an office action, assess whether it rises to a rep inaccuracy. The practical risk is low given the registered LANTERNCROW mark and the seasonal nature of CINDERWAKE.

---

## Issue 19 — Extension Notice Letter References "Section 11" for Acknowledgment Address

**Documents:** TSA Extension Notice Letter § 9.2

**Description.** § 9.2 of the Extension Notice Letter states: "Please direct the acknowledgment to the addresses for notices set out in **Section 11** of this letter." The letter's notice provisions are indeed in Section 11, so the cross-reference is internally correct. However, the letter does not specify *which* address in Section 11 — the Company's address (§ 11.2) or the Buyer's address (§ 11.3). Provider should acknowledge to the Company's address, but the ambiguity could cause a misdirected response.

**Why it matters to Stonur.** Minor. A misdirected acknowledgment could create a records issue but has no substantive legal impact.

**Recommended fix.** No action required. Ensure the file copy of Provider's acknowledgment (when received) is properly logged.

---

## Issue 20 — SPA § 5.1(j) Protects Only *Ashfall Requiem* Content, Not *Project Emberlight*

**Documents:** SPA § 5.1(j); Disclosure Schedule § 10.3(c)

**Description.** SPA § 5.1(j) prohibits Seller from causing the Company to "cancel, delay or materially change the scope of any announced content update, expansion or release for '**Ashfall Requiem**.'" The protection is specific to *Ashfall Requiem* and does not extend to *Project Emberlight* or other titles in development.

**Why it matters to Stonur.** If the Company had announced a development milestone or soft-launch date for *Project Emberlight*, Seller could delay or cancel it between signing and closing without breaching § 5.1(j). The general ordinary-course covenant in § 5.1's chapeau provides some protection, but it is subject to the "consistent with past practice" standard and is less specific than the *Ashfall Requiem* provision.

**Recommended fix.** This is a pre-closing protection and the deal has closed. Going forward, ensure that any announced *Project Emberlight* milestones are documented and that the Key Employee Agreement's duties provision (§ 2.2 — "creative and production leadership of *Ashfall Requiem* and the Company's titles in development") provides continuity. If *Project Emberlight* had a public announcement, assess whether Seller's pre-closing conduct complied with the ordinary-course covenant.

---

## Conclusion

The most urgent items are **Issues 1 and 2** (Engine License consent and late TSA extension notice), which present immediate operational and legal risks. **Issues 3 and 4** (missing IP fundamental rep designation and short survival period) significantly limit Stonur's indemnification protection and should be addressed in any amendment or through prompt assertion of claims before the survival period expires. **Issue 5** (California governing law in the Note) is a clear drafting error that should be corrected.

I am available to discuss any of these items in further detail or to draft proposed amendment language.