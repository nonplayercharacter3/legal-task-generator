# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Prakond Live Holdings, Inc. / Kadin Entertainment Group, LLC – Stock Purchase of Sablecrest Touring, Inc.: Issue Identification and Recommended Fixes

---

## I. ISSUES REQUIRING IMMEDIATE ATTENTION BEFORE RETURNING TO SELLER'S COUNSEL

### Issue 1: Missing Uncapped Indemnity for All Pre-Closing Cancelled/Postponed Events

**Where it appears:** Letter of Intent ¶¶ 4.1–4.3; Stock Purchase Agreement § 1.1 (definition of "Specified Refund Liabilities"), § 9.2(c), § 9.5(b); Escrow Agreement, Exhibit B (Refund Schedule) ¶ 3.

**The problem:** LOI ¶ 4.1 states: "The Parties intend that Seller bears, without cap, ticket refunds for all events cancelled or postponed before Closing." LOI ¶ 4.2 confirms this "will be separate from Seller's indemnity for breaches of representations and warranties" and "will not be subject to the Cap or the Basket… or to any other monetary limitation." LOI ¶ 4.3 further provides that the Refund Holdback "will not limit Seller's responsibility under Paragraph 4.1, either for that festival or for any other event cancelled or postponed before Closing."

The SPA does not implement this. The only specific, uncapped refund indemnity in the SPA is for "Specified Refund Liabilities" (§ 9.2(c)), which is defined by reference to the Refund Schedule in Exhibit B to the Escrow Agreement. That schedule (¶ 3) limits Specified Refund Liabilities to obligations "in connection with tickets sold for the Ridgeline Music Festival **only**."

If the Disclosure Schedules list other cancelled or postponed events under § 4.9 (as the SPA requires), Prakond's only recourse for refund liabilities on those events is a claim for breach of the § 4.9 representation—which is a general rep, subject to the $4,800,000 Cap and the $360,000 Basket (§ 9.5(a)). For events cancelled before signing and disclosed in the Schedules, the § 4.9 rep is qualified by the disclosure (§ 11.7), potentially leaving Prakond with no claim at all.

**Why it matters:** This is the single largest economic gap between the LOI and the definitive agreement. The entire point of LOI ¶ 4 was to allocate pre-Closing cancellation risk to Seller without limitation. As drafted, Prakond bears uncapped refund exposure for any cancelled event other than Ridgeline, up to the Cap, and potentially beyond the Cap if the losses are material enough to exceed $4.8M.

**Recommended fix:** Add a new § 9.2(f) (or amend § 9.2(c)) to provide a specific indemnity for "all refund, chargeback, and related processing fee liabilities of the Company in respect of any event cancelled or postponed before the Closing Date," and add that category to the carve-outs from the Cap and Basket in § 9.5(b). Alternatively, expand the definition of "Specified Refund Liabilities" in the Refund Schedule to cover all events listed in § 4.9 of the Disclosure Schedules, not just Ridgeline.

---

### Issue 2: Transition Services Agreement – Unrestricted Assignment and Delegation by Provider

**Where it appears:** Transition Services Agreement § 12.3.

**The problem:** TSA § 12.3 provides: "Provider may assign this Agreement or any of its rights or obligations under it, and may delegate or subcontract the performance of any Service, in whole or in part, to any Person without the consent of Recipient."

This permits Kadin to hand off the entire ticketing, settlement, and customer-data operation to any third party—potentially a direct competitor of Prakond—without Prakond's approval. The services involve:
- Operation of the ticketing platform and access to ticket-buyer personal data and payment card data (TSA § 5.2, Schedule A Services 1–3);
- Processing and remittance of ticket proceeds (TSA § 4.5);
- Artist and event settlement (TSA § Schedule A, Service 4).

The SPA's non-compete (§ 6.7) restricts Seller and its Affiliates, but a third-party delegate is neither. The TSA's data-security covenant (§ 5.2) and confidentiality provisions (§ 9) would need to flow down to any delegate, but § 12.3 contains no such requirement.

**Why it matters:** Prakond is paying for a transition service that preserves operational continuity and data security. If Kadin delegates to a competitor or an unvetted third party, Prakond faces (a) competitive harm (the delegate gains intimate knowledge of Prakond's event calendar, pricing, artist deals, and customer base), (b) data-security risk, and (c) potential PCI-DSS compliance exposure.

**Recommended fix:** Amend TSA § 12.3 to require Recipient's prior written consent (not to be unreasonably withheld) for any assignment or delegation. At minimum, require that any delegate (a) is not a competitor of the Company within the Territory defined in SPA § 6.7, (b) is bound by confidentiality and data-security obligations no less protective than TSA §§ 5.2 and 9, and (c) assumes Provider's obligations under the TSA. Add a flow-down requirement.

---

### Issue 3: Transition Services Agreement – Grossly One-Sided Indemnification

**Where it appears:** Transition Services Agreement §§ 7.1 and 7.2.

**The problem:** The indemnification is severely asymmetric:

- **Provider's indemnity (§ 7.1):** Kadin indemnifies Prakond only for (a) Kadin's *gross negligence, willful misconduct or fraud*, or (b) Kadin's *material breach* of the data-security (§ 5.2) or confidentiality (§ 9) provisions. Ordinary negligence in performing the services is not indemnifiable.

- **Recipient's indemnity (§ 7.2):** Prakond indemnifies Kadin for "all Losses arising out of or relating to the Services, the events of the Company, or the receipt or use of the Services," expressly including "any unauthorized access to or disclosure of Recipient Data, **whether or not caused or contributed to by the negligence of Provider**."

This means if Kadin's own negligent handling of the ticketing platform causes a data breach, Prakond must indemnify Kadin for the resulting losses (because the breach is "arising out of… the Services"), while Kadin's own indemnity to Prakond does not trigger (because it was only ordinary negligence, not gross negligence). Prakond would bear the loss of a data breach caused by Kadin's own carelessness.

**Why it matters:** The TSA involves processing payment card data and ticket-buyer personal information for up to 12 months. A data breach during that period could result in significant regulatory fines, class-action exposure, and remediation costs. As drafted, Prakond bears that risk even when Kadin is at fault (short of gross negligence).

**Recommended fix:** (a) Delete the phrase "whether or not caused or contributed to by the negligence of Provider" from TSA § 7.2. (b) Expand TSA § 7.1 to cover Provider's negligence (not just gross negligence) in performing the Services. (c) Add a carve-out from § 7.2 for Losses to the extent caused by Provider's breach of any obligation under the TSA.

---

## II. OTHER ISSUES

### Issue 4: Fixed Escrow Release Date May Precede Resolution of All Chargebacks

**Where it appears:** Escrow Agreement § 1.1 (definition of "Release Date"), § 4.1, § 6.1; Letter of Intent ¶ 5.3.

**The problem:** LOI ¶ 5.3 provides that the Refund Holdback "will be released to Seller" after "the refund and chargeback window for the Ridgeline Music Festival has closed," with "appropriate reserves for claims then pending." The Escrow Agreement instead sets a fixed Release Date of April 30, 2027—six months after Closing (§ 1.1). After that date, Buyer can no longer file a Claim Notice against the escrow (§ 4.1: "At any time **before the Release Date**").

Credit card chargebacks can be initiated up to 120 days after the original transaction (and longer for some international networks and for certain types of disputes). If the Ridgeline Music Festival was cancelled in early-to-mid 2026, some chargebacks may not surface until after April 30, 2027. Those late-arriving claims would have no escrow security; Prakond would have to pursue Kadin directly under SPA § 9.2(c), relying on Kadin's creditworthiness.

**Why it matters:** The $1.8M escrow is Prakond's primary security for the Ridgeline refund liabilities. Releasing it on a fixed date that may precede the actual close of the chargeback window undermines that security.

**Recommended fix:** Replace the fixed Release Date with a formula: the later of (a) April 30, 2027, or (b) 180 days after the last refund or chargeback related to the Ridgeline Music Festival is processed. Alternatively, extend the Release Date to October 30, 2027 (12 months post-Closing) to align with the end of the TSA refund-processing service period (Schedule A, Service 3).

---

### Issue 5: Seller Note Governed by New York Law – Inconsistent with SPA

**Where it appears:** Seller Note § 10.1 (New York law); § 10.2 (New York courts); Stock Purchase Agreement § 11.9 (Delaware law); § 11.10 (Delaware courts); § 11.12 (order of precedence).

**The problem:** The Seller Note is governed by New York law and exclusive New York jurisdiction, while the SPA is governed by Delaware law and exclusive Delaware jurisdiction. SPA § 11.12 acknowledges this: "the governing law and forum provisions of each Ancillary Agreement shall govern disputes arising under that Ancillary Agreement."

The practical issue arises with set-off disputes. SPA § 9.7 and Seller Note § 6.1 give Prakond the right to set off indemnifiable losses against Note payments. If Kadin challenges a set-off, the dispute could implicate both the SPA (Delaware) and the Note (New York). Kadin could argue the set-off is governed by New York law (as a term of the Note), while Prakond argues it is governed by Delaware law (as a term of the SPA). This creates forum-shopping risk and potential for inconsistent rulings.

**Why it matters:** The set-off right is Prakond's primary self-help remedy for post-Closing indemnification claims. Jurisdictional uncertainty could delay or complicate its exercise.

**Recommended fix:** Conform the Seller Note's governing law and jurisdiction to Delaware (matching the SPA), or add a provision to Seller Note § 10 clarifying that disputes arising from the interaction of the Note with the SPA (including set-off) are governed by the SPA's Delaware choice-of-law and forum provisions.

---

### Issue 6: Press Release Misstates Payment Structure

**Where it appears:** Press Release § 1.3.

**The problem:** The press release states: "The aggregate purchase price is $48,000,000. Of that amount, $12,000,000 has been paid by a subordinated promissory note… The rest has been paid in cash."

This is inaccurate. The "rest" ($36M) was not all "paid in cash" to Seller. Per SPA § 2.2, the $36M is further allocated as:
- $1,800,000 deposited with the Escrow Agent (not paid to Seller);
- Indebtedness of the Company paid by Buyer on the Company's behalf (§ 2.2(d));
- Transaction Expenses paid by Buyer on Seller's/Company's behalf (§ 2.2(e));
- The balance (the "Closing Cash Payment") paid to Seller (§ 2.2(a)).

The actual cash paid to Seller is materially less than $36M.

**Why it matters:** If Prakond is a public reporting company, a materially misleading press release about the transaction structure could raise securities-disclosure issues. Even for a private company, the public record should accurately reflect the deal terms. Additionally, Kadin may object to a press release that overstates the cash it received.

**Recommended fix:** Revise § 1.3 to state: "Of that amount, $12,000,000 was paid by a subordinated promissory note, $1,800,000 was deposited in escrow to secure certain refund obligations, and the balance was paid in cash, less Company indebtedness and transaction expenses paid at closing." Coordinate with Kadin before reissuing.

---

### Issue 7: No Working Capital Adjustment Mechanism

**Where it appears:** Letter of Intent ¶ 2.4; Stock Purchase Agreement (absent).

**The problem:** LOI ¶ 2.4 states: "The Definitive Agreements will include a customary working capital adjustment mechanism **only if Buyer's confirmatory diligence indicates that one is warranted**." The SPA contains no working capital adjustment.

**Why it matters:** If confirmatory diligence identified a need for a working capital protection (e.g., the Company's working capital at Closing is expected to differ materially from the level assumed in the $48M valuation), the absence of an adjustment mechanism means Prakond pays a fixed price regardless of the actual working capital delivered. Given that the Business involves significant deferred revenue from advance ticket sales and cash held for future events (LOI ¶ 2.1), working capital fluctuations could be material.

**Recommended fix:** Confirm with the deal team whether diligence identified a need for a working capital adjustment. If yes, add a standard mechanism to the SPA (target working capital, true-up within 90–120 days post-Closing, with the specific treatment of deferred ticket revenue and artist deposits contemplated by LOI ¶ 2.4). If diligence did not warrant one, document that determination for the file.

---

### Issue 8: TSA Volume Limitation May Constrain Post-Closing Growth

**Where it appears:** Transition Services Agreement § 2.2.

**The problem:** TSA § 2.2 provides: "Provider is not required to provide any Service in a manner that would require it to hire additional personnel, acquire additional systems or materially increase the volume of a Service beyond that historical level, except as agreed under Section 2.3."

If Prakond's integration plan includes growing the Sablecrest brand (adding events, increasing ticket volumes), Kadin can refuse to scale the ticketing and settlement services beyond historical levels without a separate negotiation.

**Why it matters:** The TSA is the bridge to Prakond's own systems. If growth during the 12-month transition period triggers the volume limitation, Prakond could face a service gap or be forced into an unfavorable side negotiation with Kadin (which has leverage as the sole provider during the transition).

**Recommended fix:** Add a provision to TSA § 2.2 or § 2.3 stating that Provider shall accommodate reasonable volume increases (e.g., up to 25% above historical levels) at the existing Service Fees, with additional fees for growth beyond that threshold to be negotiated in good faith on a cost-plus basis.

---

## III. SUMMARY TABLE

| # | Issue | Document / Section | Severity | Immediate Action? |
|---|-------|-------------------|----------|-------------------|
| 1 | No uncapped indemnity for non-Ridgeline cancelled events | LOI ¶¶ 4.1–4.3 vs. SPA § 9.2(c); Escrow Ex. B ¶ 3 | **Critical** | **Yes** |
| 2 | TSA allows unlimited delegation without consent | TSA § 12.3 | **High** | **Yes** |
| 3 | TSA indemnification is one-sided (negligence gap) | TSA §§ 7.1, 7.2 | **High** | **Yes** |
| 4 | Fixed escrow release date may precede chargeback window close | Escrow Agmt § 1.1, § 4.1, § 6.1 vs. LOI ¶ 5.3 | Medium | Yes |
| 5 | Seller Note under NY law; SPA under DE law | Note § 10.1; SPA §§ 11.9, 11.12 | Medium | No (can address in cleanup) |
| 6 | Press release misstates cash paid | Press Release § 1.3 | Medium | Yes (before distribution) |
| 7 | No working capital adjustment | LOI ¶ 2.4; SPA (absent) | Low–Medium | Confirm with deal team |
| 8 | TSA volume cap may constrain growth | TSA § 2.2 | Low | No (can address in cleanup) |

---

## IV. ITEMS CONFIRMED AS CONSISTENT (NO ACTION NEEDED)

For completeness, the following LOI terms were verified as correctly implemented in the definitive agreements:

- Purchase Price of $48M (LOI ¶ 2.1 = SPA § 2.1)
- Seller Note at $12M, 6% fixed, 3-year term, quarterly amortization (LOI ¶ 3.1–3.2 = Note §§ 1.1, 3.1, 4.1)
- Refund Holdback of $1.8M with Northfold Trust (LOI ¶ 5.1 = SPA § 1.1; Escrow Agmt § 2.1)
- Cap of $4.8M / Basket of $360K, first-dollar (LOI ¶ 9.3 = SPA § 9.5(a))
- 18-month general survival; Fundamental Reps until 60 days post-SOL (LOI ¶ 9.1 = SPA § 9.1)
- Set-off right against Seller Note (LOI ¶ 3.4 = SPA § 9.7; Note § 6)
- 3-year non-compete with TSA carve-out (LOI ¶ 11.1–11.2 = SPA § 6.7)
- Board approval as condition to signing, not Closing (LOI ¶ 10.2 = Board Consent § 1.2)
- HSR condition (LOI ¶ 10.1(d) = SPA § 7.1(a))
- MAE closing condition (LOI ¶ 10.1(c) = SPA § 7.2(c))
- Transfer taxes split equally (LOI ¶ 14.1 = SPA § 10.2)
- Straddle period tax allocation (LOI ¶ 14.1 = SPA § 10.4)