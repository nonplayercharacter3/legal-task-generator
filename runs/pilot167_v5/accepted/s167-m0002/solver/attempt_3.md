# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Kovound Orthopedics, Inc. – Noutor Systems, LLC Software License Agreement: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **ten issues**, three of which are urgent given the pending Arbelon merger (expected closing ~January 15, 2027). The most critical is that Kovound's November 9, 2026 notice letter to Noutor failed to request the Change of Control consent that Section 15.2 of the Agreement makes a condition of the merger. Without that consent, Noutor holds a termination right exercisable for 180 days after it becomes aware of the Change of Control.

Issues are prioritized below.

---

## ISSUE 1 – Change of Control Consent Not Requested (CRITICAL)

**Where:** Agreement § 15.2; Kovound Notice Letter to Noutor (Nov. 9, 2026), ¶¶ 2.1–2.4, 12.1.

**What:** Section 15.2 defines "Change of Control" of Licensee to include any transaction in which a person acquires more than 50% of Licensee's voting equity, and provides that "[a]ny Change of Control of Licensee shall be deemed an assignment of this Agreement by Licensee and shall require Licensor's prior written consent." The Arbelon reverse triangular merger will result in Arbelon owning 100% of Kovound—unambiguously a Change of Control under § 15.2(a).

The November 9 notice letter discloses the transaction but states only that "[n]o action is required of Noutor in connection with the Merger" (¶ 2.4) and that the letter "does not amend the Agreement or waive any right or remedy" (¶ 12.1). It does **not** request Noutor's consent.

**Why it matters:** If the merger closes on or about January 15, 2027 without Noutor's prior written consent, Noutor may terminate the Agreement at any time within 180 days after it becomes aware of the Change of Control (§ 15.2). Termination would end Kovound's license to the Software that is now in commercial production at the Warsaw facility, with only the transition assistance in § 14.6 (up to 12 months at prorated fees) as a cushion. For a validated MES platform supporting device history records and UDI labeling, this is an existential operational risk.

**Recommended fix:** Immediately send a supplemental letter (or, preferably, a short side agreement) requesting Noutor's written consent to the Change of Control, citing § 15.2. Offer to confirm that Kovound will remain the contracting entity, that the Warsaw facility operations will not change, and that Arbelon will not be a party to the Agreement. If Noutor conditions consent on modifications (e.g., a guarantee from Arbelon, updated insurance certificates naming Arbelon entities), negotiate those promptly. Target: consent in hand before the January 15 closing.

---

## ISSUE 2 – DPA Liability Cap Conflicts with Agreement Carve-Out (CRITICAL)

**Where:** DPA § 9.1; Agreement §§ 11.2, 11.3(b), 2.3.

**What:** DPA § 9.1 states: "Each Party's liability arising out of or relating to this Addendum, **including any Security Incident**… is subject to the limitation set out in Section 11.2 of the Agreement" (the 12-month-fees cap, approximately $1,840,000). Agreement § 11.3(b) provides that the cap in § 11.2 does **not** apply to "Licensor's liability arising out of any Security Incident or any breach of Licensor's data security obligations under Section 13 or the DPA."

These provisions are directly contradictory. Under the order of precedence in § 2.3(a), the DPA prevails "solely with respect to the Processing of Personal Data." Because the Security Incidents most likely to occur in this arrangement will involve Personal Data (patient names, implant dates, health information—see DPA Annex 1, ¶¶ 4–6), the DPA's cap will govern. The practical result: a breach of patient/implant-recipient data is capped at roughly $1.84M, while a breach of non-Personal Data (e.g., production records only) would be uncapped under § 11.3(b).

**Why it matters:** The Personal Data here includes health information about implant recipients. A breach could trigger FDA reporting, state AG enforcement, class-action litigation, and credit-monitoring costs. Capping Noutor's liability at 12 months of fees—when the cyber insurance policy itself carries a $10M limit—leaves Kovound significantly under-protected relative to the risk.

**Recommended fix:** Amend DPA § 9.1 to conform to Agreement § 11.3(b), so that the cap does not apply to Security Incidents or breaches of data security obligations. Alternatively, if Noutor resists uncapping, negotiate a super-cap (e.g., 3× or 5× the 12-month fees) specifically for Security Incidents involving Personal Data. Raise this at the same time as the Change of Control consent request (Issue 1) to package the negotiation.

---

## ISSUE 3 – Governing Law and Forum Conflict (CRITICAL)

**Where:** Agreement § 17.1–17.2 (Delaware); Order Form § 7.1–7.2 (New York); DPA § 12.4 (references Agreement §§ 17.1–17.2); Quality Agreement § 12.2 (references Agreement §§ 17.1–17.2); Term Sheet § 23.3 (expected Delaware).

**What:** The Order Form specifies New York governing law and exclusive venue in New York County courts. The body of the Agreement specifies Delaware. Under § 2.3(b), the Order Form prevails over the Agreement body. However, the DPA (§ 12.4) and Quality Agreement (§ 12.2) each state that "Sections 17.1 and 17.2 of the Agreement apply"—i.e., Delaware. And the DPA has the highest precedence for Personal Data issues (§ 2.3(a)).

The result is a patchwork: general commercial disputes are governed by New York law in New York courts; Personal Data disputes are governed by Delaware law in Delaware courts; quality disputes are governed by Delaware law in Delaware courts. The Term Sheet clearly contemplated a single Delaware regime (§ 23.3).

**Why it matters:** (1) New York and Delaware differ on key contract issues (e.g., interpretation of limitation-of-liability clauses, enforceability of forum-selection clauses, UCC applicability). (2) Litigating in New York is more expensive and less convenient for Kovound (Warsaw, Indiana) than Delaware. (3) The split creates threshold jurisdictional fights in any dispute that touches both commercial and data/quality issues. (4) This appears to be a drafting error rather than a negotiated position.

**Recommended fix:** Amend Order Form § 7 to conform to the Agreement's Delaware governing law and forum, or delete § 7 entirely and let the Agreement's § 17 govern. This is a low-friction fix that Noutor should accept, particularly if bundled with the Change of Control consent.

---

## ISSUE 4 – Exclusivity Scope Dramatically Broader Than Term Sheet (HIGH)

**Where:** Term Sheet §§ 10.1–10.2; Agreement § 4.4.

**What:** The Term Sheet limited exclusivity to: (a) UDI traceability software only; (b) the Warsaw facility only; (c) Kovound only (not Affiliates); and (d) the Initial Term only (no tail). The executed Agreement § 4.4 expands all four dimensions:

| Dimension | Term Sheet | Executed Agreement § 4.4 |
|---|---|---|
| Software category | UDI traceability only | Manufacturing execution, quality management **or** traceability |
| Facilities | Warsaw only | Any facility owned or operated by Licensee **or any Affiliate** |
| Entities | Kovound only | Kovound **and all Affiliates** |
| Duration | Initial Term (5 years) | Term **plus 24 months** |

**Why it matters:** Post-merger, Arbelon will be Kovound's parent. Arbelon's other operating subsidiaries (spinal, trauma, extremity) are "Affiliates" under the Agreement's definition (§ 1.1: common control). If those subsidiaries currently use, or wish to deploy, a different MES, QMS, or traceability platform, they would be in breach of § 4.4 for the Term plus 24 months. This could constrain Arbelon's group-wide digital strategy and create a lever for Noutor to extract concessions (or to terminate under § 15.2 if the Change of Control is not consented to, compounding Issue 1).

**Recommended fix:** Negotiate a narrowing amendment to § 4.4 as part of the Change of Control consent package. At minimum, limit the Affiliate restriction to Kovound's existing facilities (not Arbelon's other subsidiaries), and limit the software category to "UDI traceability software" as in the Term Sheet. If Noutor insists on the broader scope, seek a carve-out for Arbelon entities that do not manufacture orthopedic implants.

---

## ISSUE 5 – Licensee Indemnity for Product Liability Regardless of Software Fault (HIGH)

**Where:** Agreement § 10.2(b); Term Sheet § 15.1.

**What:** Section 10.2(b) requires Kovound to indemnify Noutor for "any Claim for personal injury, death, product liability, recall or regulatory action relating to such device, **regardless of whether such Claim alleges a defect in or failure of the Software**." The Term Sheet (§ 15.1) provided only that "The scope of each Party's indemnity will be negotiated in the Definitive Agreements"—it did not commit Kovound to this broad formulation.

**Why it matters:** If a patient suffers a complication from a knee implant and the claim alleges (even mistakenly) that the MES recorded the wrong lot number or failed to flag a calibration interlock, Kovound must defend and indemnify Noutor. This is a one-way risk transfer: Noutor's IP indemnity (§ 10.1) is limited to infringement claims, while Kovound's product-liability indemnity sweeps in all device-related claims, including those caused by the Software. For a $1.84M/year license, this is an unbounded contingent liability.

**Recommended fix:** Amend § 10.2(b) to exclude Claims "to the extent arising from or caused by a defect in, Error in, or failure of the Software." This aligns the indemnity with the logical allocation: Kovound owns the device design and manufacturing process; Noutor owns the software. If Noutor resists, seek at minimum a cap on this indemnity (e.g., the tech E&O insurance limit of $10M) and a right for Noutor to control the defense only where the Software is not alleged to be at fault.

---

## ISSUE 6 – Insurance Policies Expire Before Merger Closing; No Additional Insured Status (HIGH)

**Where:** Agreement § 16.3; Certificate of Insurance §§ 5.2, 5.5, 5.6, 10.5; Notice Letter ¶ 9.1.

**What:** All of Noutor's policies shown on the certificate (CGL, Tech E&O, Cyber, Workers' Comp) expire on **January 1, 2027**. The merger is expected to close on or about **January 15, 2027**. There is a two-week gap in which Noutor's coverage may be lapsed if renewal certificates have not been issued. Section 16.3 requires Noutor to maintain coverage "During the Term and for two (2) years thereafter" and to provide certificates "upon each renewal." The Notice Letter (¶ 9.1) requests updated certificates but does not set a deadline.

Additionally, the CGL policy shows "Additional Insured (Certificate Holder): **Not evidenced**" (§ 5.2). Kovound is only a "certificate holder"—it has no direct right to claim under Noutor's CGL policy. Given that Noutor personnel work on-site at the Warsaw facility and the Software is integral to Kovound's product, this is a gap.

**Why it matters:** If a claim arises in the January 1–15 window (or if Noutor's renewal contains materially reduced limits or new exclusions), Kovound has no insurance-backed recovery. The lack of additional insured status means Kovound must rely on Noutor's cooperation to make a claim under Noutor's own policies.

**Recommended fix:** (1) Request confirmation from Noutor (or its broker, Halvorsen Brennan) that the policies have been renewed for the period beginning January 1, 2027, and deliver updated certificates before the merger closing. (2) In the Change of Control consent negotiation, request that the renewed CGL policy add Kovound (and post-closing, Arbelon as parent) as an additional insured. (3) If Noutor resists additional insured status, at minimum require a waiver of subrogation in Kovound's favor.

---

## ISSUE 7 – Defense Costs Erode E&O and Cyber Limits (MEDIUM)

**Where:** Certificate of Insurance §§ 10.2(d), 10.3(e); Agreement § 16.3.

**What:** The Tech E&O policy (§ 10.2(d)) and the Cyber Liability policy (§ 10.3(e)) both state: "Defense costs. **Included within, and reduce, the limits of liability.**" By contrast, the CGL policy (§ 10.1(d)) provides that defense costs are "Payable in addition to the limits of insurance." The Agreement (§ 16.3) requires $10M limits for both Tech E&O and Cyber but does not specify whether defense costs are inside or outside the limits.

**Why it matters:** In a significant software failure or data breach, defense costs for a multi-year litigation can easily consume $3–5M of the $10M limit, leaving only $5–7M for actual damages, settlements, and regulatory fines. For a claims-made policy, this also means that if the limit is exhausted, Noutor must purchase a new policy (with a new retroactive date) to maintain coverage for subsequent claims.

**Recommended fix:** In the insurance renewal negotiation (tied to Issue 6), request that Noutor amend the Tech E&O and Cyber policies to provide that defense costs are outside the limits (as is standard for CGL). If Noutor will not do this, consider requiring a higher stated limit (e.g., $15M) to account for the erosion, or require Noutor to maintain a separate defense-costs policy.

---

## ISSUE 8 – Source Code Escrow: No Evidence of Compliance (MEDIUM)

**Where:** Agreement § 18.8; Term Sheet § 11.5.

**What:** Section 18.8 requires Noutor to deposit the source code with a recognized escrow agent "within sixty (60) days after the Effective Date" (i.e., by approximately May 15, 2026), under a three-party escrow agreement. The Term Sheet (§ 18.1(f)) identified the escrow agreement as one of the expected Definitive Agreements. The folder contains no escrow agreement and no confirmation that the deposit was made. The Software has been in commercial production since October 19, 2026 (Press Release § 1).

**Why it matters:** The escrow is Kovound's primary protection against Noutor's insolvency or cessation of business. Without it, if Noutor fails, Kovound loses access to the source code and may be unable to maintain the validated MES platform, risking device history record integrity and FDA compliance. The release conditions (§ 18.8) include Noutor's insolvency, cessation of business, and uncured failure to provide Support Services—precisely the scenarios in which Kovound most needs the code.

**Recommended fix:** Immediately request written confirmation from Noutor that the escrow deposit was made, the identity of the escrow agent, and a copy of the three-party escrow agreement. If the deposit was not made, this is a material breach of § 18.8 and should be raised as a condition of the Change of Control consent. Require the deposit to be completed (and confirmed) before the merger closing.

---

## ISSUE 9 – Cyber Policy: Funds Transfer Fraud Sublimit Only $250,000 (MEDIUM)

**Where:** Certificate of Insurance § 10.3(b); Notice Letter ¶ 7.4.

**What:** The Cyber Liability policy includes a first-party sublimit of only **$250,000** for "Funds transfer fraud and social engineering" (§ 10.3(b)). The Notice Letter (¶ 7.4) specifically warns Noutor to "remain alert to phishing and social engineering attempts that may try to exploit public announcements of the Merger."

**Why it matters:** A successful BEC (business email compromise) attack targeting Noutor's finance team around the merger announcement could result in a fraudulent wire transfer far exceeding $250,000. If the attack is directed at Noutor (e.g., impersonating Kovound to redirect a payment), Noutor's insurance would cover only $250K of the loss, and Noutor might seek to pass the remainder to Kovound. Even if directed at Kovound, the low sublimit signals that Noutor's overall cyber risk posture for social engineering is thin.

**Recommended fix:** In the insurance renewal discussion, request that Noutor increase the funds transfer fraud sublimit to at least $1M or remove the sublimit entirely. Separately, ensure that Kovound's own wire-transfer verification procedures (referenced in Notice Letter ¶ 5.2: "Please do not rely on email instructions alone") are documented and communicated to Noutor's accounts receivable team.

---

## ISSUE 10 – Service Credits Cap May Be Inadequate for Production-Critical Software (LOW)

**Where:** Service Level Schedule §§ 8.1–8.3, 9.

**What:** Total service credits are capped at 40% of Monthly Recurring Fees per Measurement Period (§ 8.3). Monthly Recurring Fees = $1,840,000 ÷ 12 ≈ $153,333. Maximum monthly credits ≈ $61,333. For a production MES that stops the line if unavailable, this is a modest remedy. The Chronic Service Level Failure termination right (§ 9.3) provides a backstop, but termination of a validated production system is itself disruptive.

**Why it matters:** If Noutor experiences repeated Priority 1 outages (e.g., 4–6 hours of downtime per month), Kovound's financial recovery via service credits is limited to ~$61K/month, while the actual production loss (idle labor, delayed shipments, potential regulatory exposure for incomplete device history records) could be substantially higher. The cap effectively socializes Noutor's performance risk.

**Recommended fix:** This is a lower-priority item given the other issues, but in any renegotiation (e.g., tied to the Change of Control consent), consider: (a) raising the cap to 60–80% of Monthly Recurring Fees; (b) adding a right to terminate without penalty if Availability falls below 99.0% in two consecutive months (a lower threshold than the current Chronic Failure trigger of 98.0% in a single month); or (c) adding a make-whole provision for Priority 1 Incidents that cause Kovound to invoke the local operation mode (since the manual recording and reconciliation process has real labor costs).

---

## Administrative Note

The Order Form (§ 1, table) states that Kovound's purchase order was to be issued "within ten (10) Business Days after the Order Form Effective Date" (i.e., by approximately March 30, 2026). No PO is in the folder. This is likely a housekeeping matter, but confirm that the PO was issued and that the PO number referenced in invoices (Order Form § 6.5(a)) is on file.

---

## Recommended Next Steps (in order)

| Priority | Action | Target |
|---|---|---|
| 1 | Send supplemental letter to Noutor requesting Change of Control consent under § 15.2; bundle requests for DPA § 9.1 amendment, Order Form § 7 governing-law correction, and § 4.4 exclusivity narrowing | Before Jan. 15, 2027 closing |
| 2 | Request confirmation of source code escrow deposit (§ 18.8) and delivery of the three-party escrow agreement | Immediately |
| 3 | Request renewed insurance certificates (policies expire 1/1/2027) with additional insured endorsement for Kovound/Arbelon on CGL | Before Jan. 15, 2027 closing |
| 4 | Address § 10.2(b) product liability indemnity scope in the same negotiation package | Near-term |
| 5 | Confirm PO was issued; file with contract records | Administrative |