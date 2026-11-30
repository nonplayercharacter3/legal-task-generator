# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Lagev Aerial Systems / Trasir AgroRobotics – Asset Purchase: Issue Identification and Recommended Fixes

---

## Executive Summary

I have reviewed all nine documents in the matter folder. The transaction is a sign-and-close asset purchase ($27M: $18.3M cash, $2.7M escrow, $6M Seller Note) with simultaneous closing on 15 January 2027. The most significant issue is that the Side Letter regarding the Ostrel patent litigation effectively caps Lagev's recovery for that litigation at approximately $2.97M net, despite estimated damages alone of $4.85M, by channeling all Ostrel Losses through the capped representation-breach indemnity (APA § 9.2(a)) and designating it the "sole and exclusive remedy." This overrides what would otherwise be an uncapped claim under APA § 9.2(c) for Excluded Liabilities. Several operational and regulatory timing issues also require attention before or shortly after Closing.

Issues are prioritized below: **Critical**, **High**, **Moderate**, and **Lower**.

---

## CRITICAL

### 1. Side Letter Caps Ostrel Recovery at ~$2.97M Net Despite $4.85M+ Exposure

**Where:**
- Side Letter § 2.1 (deemed breach of APA § 4.9) and § 2.2 ("Indemnification under Section 9.2(a) of the Purchase Agreement is Buyer's sole and exclusive remedy for Ostrel Losses")
- APA § 9.5(a) (Cap = $3,240,000, i.e., 12% of Purchase Price)
- APA § 9.5(b) (Deductible = $270,000, true deductible — Seller pays only losses *in excess of* $270K)
- APA § 11.9 (Order of precedence: side letters prevail over the APA)
- Disclosure Schedule, Schedule 4.9, item 1(d) (Ostrel's initial disclosures estimate reasonable royalty at $4,850,000, before enhanced damages, attorneys' fees, or injunction)

**Why it matters for Lagev:**
APA § 2.4(e) classifies all Ostrel Litigation liabilities as Excluded Liabilities. Under APA § 9.2(c), Losses arising from Excluded Liabilities are indemnifiable, and under § 9.5(c), such claims are "recoverable in full without regard to any of those limitations" — i.e., uncapped and no deductible. Absent the Side Letter, Lagev could bring an Ostrel claim under § 9.2(c) and recover the full $4.85M+ (plus enhanced damages, fees, injunction costs, Design-Around costs, customer credits).

However, Side Letter § 2.2 expressly channels all Ostrel Losses through § 9.2(a) (representation breach) and declares that route the "sole and exclusive remedy." Because side letters prevail over the APA under § 11.9, this language overrides the uncapped § 9.2(c) route. The net effect:

| Item | Amount |
|---|---|
| Cap (§ 9.5(a)) | $3,240,000 |
| Less Deductible (§ 9.5(b)) | ($270,000) |
| **Maximum net recovery** | **$2,970,000** |
| Estimated royalty alone (Sch. 4.9(1)(d)) | $4,850,000 |
| **Shortfall on royalty alone** | **($1,880,000)** |

This does not account for enhanced damages (up to 3× under 35 U.S.C. § 284), attorneys' fees (§ 285), injunction compliance costs, Design-Around engineering costs, or customer/dealer indemnification — all of which are expressly included in the "Ostrel Losses" definition (Side Letter § 1.3). The realistic total exposure could be $8M–$15M+, of which Lagev can recover at most $2.97M.

**Recommended fix:**
Before Closing (or as a condition to Closing if documents are still being finalized), negotiate an amendment to Side Letter § 2.2 to either:
- (a) delete the "sole and exclusive remedy" language and permit Lagev to elect between § 9.2(a) (capped) and § 9.2(c) (uncapped, as an Excluded Liability claim); or
- (b) provide that Ostrel Losses are excluded from the Cap and Deductible in § 9.5(a)–(b) by express reference (similar to how § 9.5(c) already excludes § 9.2(b), (c), and (d) claims); or
- (c) increase the Cap specifically for Ostrel Losses to a level that covers the realistic exposure (e.g., the full $6M Seller Note balance, which Lagev can set off under § 9.8).

If Seller resists, a fallback is to reduce the purchase price or increase the escrow to compensate for the capped recovery. Given that the deal is sign-and-close (APA § 8.1), this must be resolved **before** execution.

---

### 2. Side Letter "Sole and Exclusive Remedy" May Bar Equitable Relief for Injunction

**Where:**
- Side Letter § 2.2 (last sentence: "Indemnification under Section 9.2(a) of the Purchase Agreement is Buyer's sole and exclusive remedy for Ostrel Losses")
- APA § 9.9 (Exclusive Remedies — carves out Fraud, criminal activity, willful misconduct, and equitable relief under § 6.4(c) and § 11.14)
- Side Letter § 6.4 (Equitable Relief — covers breaches of Side Letter §§ 3, 4, or 5)

**Why it matters for Lagev:**
If Ostrel obtains a permanent injunction enjoining the TA-40S and TA-60S (the core Products), the harm to Lagev is not merely monetary — it is an existential threat to the acquired Business. The "Ostrel Losses" definition (Side Letter § 1.3) includes "costs of complying with any injunction" and "costs of any Design-Around," but the remedy for those is monetary indemnification under § 9.2(a), subject to the Cap. The Side Letter's equitable relief provision (§ 6.4) covers only breaches of the Side Letter's own conduct-of-litigation covenants (§§ 3, 4, 5), not the underlying patent infringement outcome.

If the injunction issues, Lagev's only recourse is to claim monetary Ostrel Losses (capped at $2.97M net) while continuing to operate (or not) the enjoined Products. There is no express right to specific performance, rescission, or a purchase price adjustment tied to an injunction outcome.

**Recommended fix:**
Add a provision to the Side Letter stating that, if a permanent injunction is entered enjoining any Product or any Intellectual Property Asset, (a) the Cap and Deductible do not apply to Ostrel Losses resulting from that injunction, and (b) Lagev has the right to seek a proportional reduction in the Purchase Price (implemented via set-off against the Seller Note under APA § 9.8) equal to the present value of the enjoined Product line's projected cash flows. Alternatively, add a specific termination/reverse-termination right if an injunction covers more than [X]% of Product revenue.

---

## HIGH

### 3. FAA Exemption No. 21407B Expires 30 June 2027 and Is Not Transferable

**Where:**
- Disclosure Schedule, Schedule 4.10(b), item 2 (Exemption No. 21407B, expires 30 June 2027, "Transferable: No")
- Disclosure Schedule, Schedule 4.13, item 2 (Seller filed extension petition 1 December 2026, docket FAA-2025-1290)
- Disclosure Schedule, Schedule 4.3, Part B, item 1 (FAA certificates/exemptions not transferable; Buyer will apply for its own)
- APA § 4.13(a) (representation that Seller holds all required FAA certificates)
- APA § 2.1(f) (Permits are Purchased Assets "to the extent transferable under applicable Law")

**Why it matters for Lagev:**
Exemption No. 21407B authorizes operation of the TA-40S and TA-60S (swarm operations up to 3 aircraft) under 49 U.S.C. § 44807. Without it, Lagev cannot legally operate its core Products for agricultural spraying. The exemption expires 30 June 2027 — only five months after Closing. Seller's extension petition (filed 1 December 2026) is in Seller's name and, if granted, benefits Seller, not Lagev. Lagev must file its own § 44807 exemption application, which the FAA typically processes in 60–120 days. If Lagev's application is not approved before 30 June 2027, there is a gap in legal authority to operate the Products.

Additionally, Exemption No. 19862A (single-aircraft TA-40S operations) expires 31 March 2027 and is being superseded (not renewed) per Schedule 4.13, item 2. This removes even the fallback single-aircraft authorization.

**Recommended fix:**
- Confirm that Lagev's FAA regulatory team files its own § 44807 exemption application (and Part 137 operator certificate application) **immediately** after Closing, targeting approval well before 30 June 2027.
- Request that Seller, as a post-Closing covenant (or under the TSA's regulatory support in Part 6), provide all supporting technical data, flight test records, and operational histories needed for Lagev's application, and that Seller cooperate with any FAA inquiry.
- Consider whether the TSA should be extended beyond 6 months if FAA approval is not obtained by 15 July 2027 (TSA § 2.5 permits extension by mutual agreement).
- If there is any risk of a gap, evaluate whether a bridge arrangement (e.g., operating under a different exemption or with Seller's continued authorization during the transition) is feasible.

---

### 4. Firmware Code-Signing Dependency Creates Operational Risk After TSA Expiration

**Where:**
- TSA § 6.3 (Firmware and Code-Signing Transition: Provider signs firmware "only at the written direction of Recipient's Service Coordinator"; upon completion of transfer, Provider deletes keys and certifies deletion)
- TSA § 2.1 (Service Term: 6 months after Closing = 15 July 2027)
- Side Letter § 5.4 (Design-Around firmware changes must be signed "only in accordance with Section 6.3 of the Transition Services Agreement while that Section remains in effect")
- Disclosure Schedule, Schedule 4.9, item 1(e) (Markman hearing 22 March 2027; fact discovery closes 30 July 2027; no trial date set)

**Why it matters for Lagev:**
If the Markman hearing (22 March 2027) produces adverse claim constructions, Lagev may need to implement a Design-Around of the SwathGuard nozzles or TerraFlight module. Any firmware component of that Design-Around must be code-signed and released. Under TSA § 6.3, only Seller (as Provider) can sign firmware until the build pipeline and signing keys are transferred to Lagev. The TSA expires 15 July 2027. If the Migration of the code-signing infrastructure is not complete by then, Lagev loses the ability to release any firmware update — including safety-critical patches or Design-Around implementations — because the private signing keys remain with Seller.

The Side Letter (§ 5.4) expressly ties Design-Around firmware signing to TSA § 6.3 "while that Section remains in effect," implying that after the TSA expires, the mechanism simply disappears.

**Recommended fix:**
- Treat the code-signing Migration (TSA Service Schedule Part 2) as the **highest-priority Migration item** in the Migration Plan (due 30 days post-Closing under TSA § 6.1). Target completion by 30 April 2027 (before the Markman hearing) so that if a Design-Around is needed, Lagev can sign and release firmware independently.
- If completion by 15 July 2027 is not achievable, exercise the TSA extension right (§ 2.5) with 30 days' notice (i.e., by 15 June 2027) to extend Part 2 specifically.
- Add a covenant (in the TSA or by side agreement) that Seller will not delete or compromise the signing keys until Lagev confirms in writing that the transfer is complete and operational, and that Seller will provide emergency signing assistance for up to 90 days post-TSA-expiration if the Migration is incomplete through no fault of Lagev.

---

### 5. Escrow Release Date (12 October 2027) Likely Precedes Trial — Buyer Must Lock In Estimate

**Where:**
- Escrow Agreement § 1.1 ("Escrow Release Date" = 270 days after Closing Date = 12 October 2027)
- Escrow Agreement § 4.3 (on Escrow Release Date, Escrow Agent releases to Seller all funds exceeding the Pending Claim Amount)
- Escrow Agreement § 5.1 (Buyer may increase estimated claim amount, but "an increase delivered after the Escrow Release Date shall not increase the Pending Claim Amount")
- APA § 9.6(c) (same mechanic: claims noticed before Escrow Release Date are retained; the rest is released)
- Disclosure Schedule, Schedule 4.9, item 1(e) (no trial date set; fact discovery closes 30 July 2027)

**Why it matters for Lagev:**
The $2.7M escrow is Lagev's first-source recovery for indemnification claims (APA § 9.6(a)(i)). On 12 October 2027, any portion of the escrow not earmarked for a pending claim is released to Seller. Because the Ostrel trial has not been scheduled and likely will not occur before October 2027, the actual damages will be unknown at the Escrow Release Date. If Lagev does not deliver a Claim Notice (or supplement one) with a high good-faith estimate **before 12 October 2027**, the escrow will be released to Seller and Lagev's recovery for Ostrel Losses will depend entirely on set-off against the Seller Note (APA § 9.8) or direct collection from a dissolving LLC.

Given the Cap issue (Critical Item 1 above), the maximum claim Lagev can realistically assert is $3,240,000 (the Cap). If Lagev notices a claim for the full Cap before the Escrow Release Date, the entire $2.7M escrow is retained (since $2.7M < $3.24M Cap). The remaining $540K would be recoverable via set-off against the Seller Note.

**Recommended fix:**
- Deliver a Claim Notice to Seller **and** a copy to the Escrow Agent (per Escrow Agreement § 5.1) no later than 30 September 2027 (allowing buffer before 12 October 2027), asserting Ostrel Losses in the amount of the full Cap ($3,240,000), referencing Side Letter § 2.4 and the categories in Side Letter § 1.3. This preserves the entire $2.7M escrow.
- Supplement the Claim Notice as the IPR institution decision (expected H1 2027) and Markman ruling (22 March 2027) provide better information, but recognize that increases after 12 October 2027 will not increase the escrow hold.
- Calendar the Escrow Release Date and all related deadlines immediately.

---

## MODERATE

### 6. Seller Note Titled "SECURED" but Expressly Unsecured in Body

**Where:**
- Seller Promissory Note, title: "SECURED SELLER PROMISSORY NOTE"
- Seller Promissory Note § 9.3: "This Note is a general unsecured obligation of the Maker. The heading of this Note does not create any security interest, lien or other Encumbrance in any property of the Maker."

**Why it matters for Lagev:**
Lagev is the Maker (debtor). The contradiction between the title and § 9.3 creates ambiguity. While § 9.3 is clear that no security interest exists, the "SECURED" heading could be used by Seller (or a subsequent assignee under Note § 8.1, which permits free assignment) to argue that the parties intended a security interest and that Lagev breached by not delivering a security agreement. In a workout or default scenario, this ambiguity could be exploited to delay or complicate set-off.

**Recommended fix:**
- Amend the title to "SELLER PROMISSORY NOTE" (delete "SECURED") before execution, or add a clarifying sentence in § 9.3: "The parties confirm that this Note is unsecured and no security agreement, UCC-1 financing statement, or other security document has been or will be delivered in connection with this Note."
- Ensure no UCC-1 is filed against Lagev's assets referencing this Note.

---

### 7. Side Letter Governing Law (Delaware) and Forum (Court of Chancery) Conflict with APA

**Where:**
- Side Letter § 6.1 (Delaware law governs, including "any claim for indemnification under the Purchase Agreement arising from the Ostrel Litigation")
- Side Letter § 6.2 (exclusive jurisdiction in "the Court of Chancery of the State of Delaware," with fallback to Superior Court or D. Del. if Chancery lacks subject matter jurisdiction)
- APA § 11.10 (New York law governs the APA)
- APA § 11.11 (exclusive jurisdiction in New York County state or federal courts)
- APA § 11.9 (side letters prevail over the APA in case of inconsistency)

**Why it matters for Lagev:**
Because the Side Letter prevails (APA § 11.9), Ostrel-related indemnification claims are governed by Delaware law and must be filed in Delaware. This is a departure from the New York forum that applies to all other APA claims. Practically:
- The Delaware Court of Chancery is an equity court. It does not have general jurisdiction over contract claims. The fallback to the Superior Court (Complex Commercial Litigation Division) or D. Del. will almost certainly be needed, creating a threshold jurisdictional motion and delay.
- Delaware and New York law may differ on indemnification interpretation, set-off rights, and the effect of the "sole and exclusive remedy" language.
- Lagev is a Delaware corporation, so the forum is not inconvenient, but the split governance (NY for most claims, DE for Ostrel claims) creates complexity in any multi-claim dispute.

**Recommended fix:**
- Amend Side Letter § 6.2 to name the "Superior Court of the State of Delaware (Complex Commercial Litigation Division) or the United States District Court for the District of Delaware" as the primary forum, deleting the Court of Chancery reference. The Chancery Court is inappropriate for contract indemnification claims.
- Alternatively, conform the Side Letter to the APA's New York governing law and forum for consistency, unless there is a specific reason Delaware law is preferable for the Ostrel claims (e.g., Delaware's more permissive approach to set-off or its treatment of deemed breaches).

---

### 8. Product Warranty Gap: Pre-Closing Claims Are Excluded Liabilities but Seller May Be Judgment-Proof

**Where:**
- APA § 2.4(f) (product liability/warranty claims for pre-Closing Products are Excluded Liabilities)
- APA § 2.4(g) (recall/design defect claims for pre-Closing Products are Excluded Liabilities)
- APA § 6.7 (Buyer *may* perform warranty work at Seller's request or in its own discretion; Seller reimburses)
- Disclosure Schedule, Schedule 4.11(c) (23 open warranty claims, estimated $31,450; 8 non-ordinary claims listed)
- Disclosure Schedule, Schedule 4.11(b), item 3 (211 Products under active Extended Protection Plans)

**Why it matters for Lagev:**
After Closing, customers with pre-Closing warranty claims (including the 211 units under Extended Protection Plans) will naturally approach Lagev, which now operates the Business and has the service infrastructure. Lagev has no obligation to service those units (the liability is excluded), but declining to do so damages customer relationships. If Lagev performs the work under § 6.7, it must invoice Seller for reimbursement. But Seller is a Kansas LLC in the process of winding up its affairs after the sale (it retained only cash, the Seller Note, and Excluded Assets). If Seller's cash is insufficient or is consumed by Ostrel defense costs (which have already reached $1,126,400 per Schedule 4.9(1)(g)), Lagev's reimbursement claim may be uncollectible.

Lagev's set-off right (APA § 9.8) provides a backstop: unreimbursed warranty costs could be characterized as Losses under § 9.2(c) (Excluded Liability) and set off against the Seller Note. But this requires a Claim Notice and potentially a dispute.

**Recommended fix:**
- Quantify the expected pre-Closing warranty exposure (23 open claims at ~$31K plus the 211 Extended Protection Plan units) and confirm it fits within the Seller Note balance available for set-off.
- Consider negotiating a specific warranty reserve: a fixed amount (e.g., $100K–$200K) held back from the Closing Cash Payment or escrow specifically for pre-Closing warranty obligations, released to Seller only after the warranty period on the last covered unit expires.
- Alternatively, amend § 6.7 to provide that if Seller fails to reimburse within 60 days, the amount is deemed a Loss under § 9.2(c) (uncapped) and automatically set off against the next Seller Note installment.

---

## LOWER

### 9. APA § 4.13(a) Technically Inaccurate Re: Part 137 Certificate Gap

**Where:**
- APA § 4.13(a) (represents Seller has held Part 137 certificate "at all times since 1 January 2023")
- Disclosure Schedule, Schedule 4.13, item 1 (certificate issued 14 February 2023; no dispensing operations 1 January – 13 February 2023; flights during that period were under Part 107 and a special airworthiness certificate)

**Why it matters for Lagev:**
The representation is literally inaccurate for the 44-day gap (1 January – 13 February 2023). The Disclosure Schedule cures this by explaining no dispensing occurred. Under APA § 9.5(f), the indemnification analysis ignores materiality qualifiers in the representation, but the disclosure in the Schedule still operates as an exception under the Article 4 lead-in ("Except as set out in the correspondingly numbered Section of the Disclosure Schedule"). This is unlikely to be a live issue, but it could be raised by Seller as a defense if Lagev ever needs to rely on § 4.13 for a different purpose.

**Recommended fix:**
No action required. The disclosure is adequate. Note for the file.

---

### 10. Escrow Tax Treatment: Lagev Reports Escrow Earnings as Its Own Income

**Where:**
- Escrow Agreement § 6.1 ("Buyer is treated as the owner of the Escrow Fund until it is disbursed, and Buyer shall report all income, if any, earned on the Escrow Fund as its income")
- Escrow Agreement § 6.2 (quarterly tax distributions of 40% of earnings to Buyer on request)

**Why it matters for Lagev:**
The $2.7M escrow is invested in a Treasury money market fund (Escrow Agreement § 3.1). At current rates (~4–5%), the fund will earn roughly $110K–$135K over the 270-day escrow period. Lagev must report this as taxable income even though the principal is held as security for Seller's indemnification obligations. The 40% distribution mechanism (§ 6.2) provides some cash flow to pay the tax, but it reduces the Escrow Fund (and thus the security for Lagev's claims).

**Recommended fix:**
- Request quarterly tax distributions under § 6.2 to minimize the tax cash-flow burden.
- Note that each distribution reduces the Pending Claim Amount available to secure indemnification claims. If Lagev has asserted a claim for the full Cap ($3.24M) and the escrow is only $2.7M, the reduction from tax distributions further widens the gap that must be covered by Seller Note set-off.
- Confirm with tax counsel that the treatment is consistent with the IRS's position on escrow arrangements (Rev. Rul. 79-38; § 1.446-1(c)).

---

### 11. Missing TSA Page 7 (Service Schedule Parts 5–6)

**Where:**
- Transition Services Agreement, file is 7 pages; I have reviewed pages 1–6. Page 7 (containing the remainder of Schedule A, likely Parts 5 and 6) was not provided in the matter folder extract.
- TSA § 2.7 references "Part 6 of the Service Schedule" for regulatory support.
- Side Letter § 3.7 references access to Transferred Employees for Ostrel defense.

**Why it matters for Lagev:**
Without seeing Parts 5 and 6, I cannot confirm that adequate regulatory transition support (FAA application assistance, state agricultural license transfers) and human-resources transition support (benefits coordination, workers' compensation) are included in the Service Schedule. Given the FAA exemption issue (High Item 3 above), the scope of Part 6 regulatory support is critical.

**Recommended fix:**
- Obtain and review page 7 of the TSA before Closing.
- Confirm that Part 6 includes specific support for Lagev's FAA § 44807 exemption application and Part 137 operator certificate application, including provision of flight logs, operational histories, and technical data.

---

### 12. Seller Note Information Covenants May Be Burdensome

**Where:**
- Seller Note § 6.1 (quarterly financials within 45 days, first three quarters only)
- Seller Note § 6.2 (annual audited financials within 120 days)
- Seller Note § 6.3 (annual operating budget within 30 days of fiscal year start)
- Seller Note § 6.5 (inspection rights: twice per year, or unlimited during Event of Default)

**Why it matters for Lagev:**
As Maker, Lagev must deliver quarterly and annual financial statements, an annual budget, and permit inspection by Seller (or its assignees under Note § 8.1). These are standard for a $6M seller note, but they create ongoing administrative obligations and potential default triggers (Note § 7.1(b): failure to perform § 6 covenants, with 30-day cure period). If Lagev misses a delivery deadline, Seller could declare an Event of Default and accelerate the note.

**Recommended fix:**
- Calendar all delivery deadlines (quarterly: 45 days after Q1, Q2, Q3 end; annual: 120 days after FY end; budget: 30 days after FY start).
- Note that § 6.1 applies only to "the first three Fiscal Quarters of each Fiscal Year" — confirm whether this means the first three quarters of each year during the Note's term (i.e., Q1–Q3 of 2027, 2028, 2029) or only the first three quarters ever (Q1–Q3 of 2027). The language is ambiguous. If the latter, Lagev's reporting obligation ends after Q3 2027, which is favorable.
- Consider whether the inspection right (§ 6.5) should be limited to Lagev's principal office in New York (as drafted) or whether it could be read to include the acquired Business's facilities in Kansas.

---

## Summary of Recommended Actions (Prioritized)

| Priority | Action | Deadline |
|---|---|---|
| 1 | Negotiate fix to Side Letter § 2.2 (Cap/Deductible for Ostrel Losses) | **Before signing** |
| 2 | Add injunction-specific remedy to Side Letter | **Before signing** |
| 3 | Deliver Claim Notice to Escrow Agent re: Ostrel Losses (full Cap amount) | By **30 September 2027** |
| 4 | File Lagev's own FAA § 44807 exemption and Part 137 applications | **Immediately post-Closing** |
| 5 | Prioritize code-signing Migration in Migration Plan; target completion by 30 April 2027 | **By 30 April 2027** |
| 6 | Correct Seller Note title (delete "SECURED") | **Before signing** |
| 7 | Amend Side Letter § 6.2 forum (delete Court of Chancery) | **Before signing** |
| 8 | Obtain and review TSA page 7 (Service Schedule Parts 5–6) | **Before signing** |
| 9 | Calendar Seller Note reporting deadlines | Post-Closing |
| 10 | Request quarterly escrow tax distributions | Each quarter |

---

*This memo is based solely on the documents provided in the matter folder. I have not independently verified FAA docket status, patent prosecution histories, or the financial condition of Seller. Several documents were only partially available (TSA page 7, Bill of Sale pages 3–5, NDA pages 2–6, Seller Officer Certificate pages 3–5); issues in those unreviewed portions may exist.*