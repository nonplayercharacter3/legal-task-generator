# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current]
**RE:** Preigosk Interactive, Inc. – Asset Acquisition from Presurt Games LLC: Issue Identification and Recommended Fixes

---

## Priority 1 – Critical Issues

### 1. Adjustment Notice Appears Late; Deferred Revenue Amount May Be Final

**Where:** APA § 2.6(a)–(b); TSA § 12.14

APA § 2.6(a) gives Buyer 45 days after the Closing Date to deliver an Adjustment Notice disputing the Deferred Revenue Amount. Per TSA Recital B, the Closing Date was June 30, 2026. Forty-five days after June 30 is **August 14, 2026**. TSA § 12.14 acknowledges that Buyer delivered its Adjustment Notice on **September 8, 2026**—25 days after the deadline.

APA § 2.6(b) states: "If Buyer does not deliver an Adjustment Notice within the period in Section 2.6(a), the Estimated Closing Statement and the Deferred Revenue Amount in it shall be final and binding on the Parties for all purposes of this Agreement."

TSA § 12.14 includes a reservation-of-rights clause ("Recipient maintains that the Adjustment Notice is effective and reserves all of its rights"), but a unilateral reservation in a secondary agreement cannot override the express condition in the APA. The APA is the master agreement (§ 11.14), and its 45-day deadline is unambiguous.

**Why it matters:** The Purchase Price is $38M, reduced dollar-for-dollar by the Deferred Revenue Amount at Closing (APA § 2.5). If the Estimated Closing Statement understated the Deferred Revenue Amount (i.e., Seller received pre-Closing revenue for content Buyer must still deliver), Buyer has overpaid and may have no contractual mechanism to recover the difference. For a live-service game franchise with active season passes and in-app purchases, the deferred revenue pool could be material.

**Recommended fix:**
- Immediately assess whether Seller can be persuaded to treat the Adjustment Notice as valid (e.g., by arguing the deadline should run from delivery of the Estimated Closing Statement or from the date Buyer received all supporting data under § 2.6(e)). This is a weak argument given the plain text, but worth exploring before taking a harder position.
- If Seller resists, evaluate whether the amount in dispute justifies a commercial concession or a side letter.
- Going forward, calendar all contractual deadlines the day the APA is signed, not the day Closing occurs.

---

### 2. "IP Title Warranties" Are Too Narrow to Justify Uncapped Treatment

**Where:** APA § 1.1 (definition of "IP Title Warranties"); APA § 9.5(c); IP Assignment Agreement § 3

APA § 9.5(c) excludes "any inaccuracy in or breach of the IP Title Warranties" from both the $3.8M cap and the $190K basket, with liability up to the full Purchase Price ($38M). The definition of "IP Title Warranties" in APA § 1.1 is: "the representations and warranties of Seller in Section 3 of the IP Assignment Agreement."

IP Assignment Agreement § 3 contains only two representations:
- § 3.1: Assignor is the sole and exclusive owner of the **Registered Assigned IP** (i.e., the 8 trademark registrations/applications and 7 copyright registrations in Schedule 1).
- § 3.2: Each item of Registered Assigned IP is properly recorded and fees are paid.

This means the uncapped protection covers only the ownership and registration status of a small number of registered marks and copyrights. It does **not** cover:
- Unregistered trademarks (RIMEWARD used in commerce but not registered in all jurisdictions)
- The Rimeward Source Code or Hearthline Engine (the core value of the deal)
- Trade secrets
- Employee/contractor IP assignments (APA § 4.9(c))
- Open-source compliance (APA § 4.9(e))
- Freedom from infringement (APA § 4.9(f))
- Copyrights in game content, art, audio, story (APA § 4.9(b))

All of these fall under APA Article 4, which is subject to the $3.8M cap and $190K basket, and only 6-month survival.

**Why it matters:** For a $38M acquisition whose primary assets are proprietary source code, a game engine, and unregistered IP, the most likely and most damaging IP failures (e.g., a key engineer never signed an assignment; GPL code was linked into the engine; a third party claims copyright in the game's story) would be capped at $3.8M. That is 10% of the purchase price for what could be a total loss of the asset.

**Recommended fix:**
- Negotiate an amendment to expand the "IP Title Warranties" definition to include APA §§ 4.9(b)–(g) (ownership of all Purchased IP, employee/contractor assignments, no third-party material, open-source compliance, non-infringement, and confidentiality measures). Alternatively, add a specific IP indemnity in the APA that is uncapped (or capped at the Purchase Price) for breaches of § 4.9.
- If the deal has already closed (as the TSA suggests), assess whether any IP issues have surfaced within the 6-month survival window and preserve claims immediately.

---

### 3. "Competing Business" Excludes Mobile Games – Gap in Both Non-Competes

**Where:** Key Employee Agreement § 8.1; APA § 1.1 (definition of "Competing Business"); APA § 6.7(a)

KEA § 8.1 defines "Competing Business" as "the business of developing or publishing tactical role-playing video games for play on personal computers or home video game consoles, **and not including games designed for play on smartphones or tablets**."

APA § 1.1 incorporates this same definition for the Seller's non-compete under APA § 6.7(a). As a result:
- **Presurt Games** is free to launch a competing mobile tactical RPG the day after Closing.
- **Fenwright** is free to join or found a mobile game studio.

Schedule A of the APA lists *Rimeward: Pocket Tactics* (iOS/Android) as an Acquired Title with "live operations and in-app purchases ongoing." The mobile title is part of the franchise and part of the purchased business.

**Why it matters:** If mobile is a meaningful revenue stream (in-app purchases, season passes), a competitor could replicate the mobile experience without triggering either non-compete. The 4-year Seller restriction (APA § 6.7(a))—which is already at the outer limit of enforceability—is hollowed out for the mobile segment.

**Recommended fix:**
- Amend KEA § 8.1 to delete the mobile exclusion, or at minimum to include "tactical role-playing video games" regardless of platform. If Fenwright resists, offer a narrower fix: exclude only "casual" or "free-to-play hyper-casual" mobile games, but keep competitive/tactical mobile RPGs in scope.
- Conform APA § 6.7(a) by reference (it already pulls from KEA § 8.1, so fixing the KEA fixes the APA).
- If the deal has closed and amendments are not practical, consider whether the APA § 6.7(c) blue-pencil clause or the general non-solicitation in § 6.7(b) provide any fallback protection.

---

### 4. Internal Inconsistency: Fenwright's Title at Seller

**Where:** APA Recital C; APA § 1.1 ("Knowledge of Seller"); KEA Recital A

- APA Recital C: "Odalys Fenwright, **Seller's creative director**"
- APA § 1.1, "Knowledge of Seller": "the actual knowledge of Odalys Fenwright, **Seller's chief executive officer**, Seller's chief technology officer and Seller's head of live operations"
- KEA Recital A: "Executive serves as **creative director** of Presurt Games LLC"

Two of three documents identify Fenwright as creative director. The APA's Knowledge definition misidentifies her as CEO.

**Why it matters:** "Knowledge of Seller" qualifies several important representations (APA §§ 4.8(b), 4.9(f), 4.12, 4.14). If the definition is ambiguous as to whose knowledge is imputed, Seller could argue that the actual CEO (a different person) had no knowledge of, e.g., a threatened IP claim or a litigation risk, and the representation was therefore true. Conversely, if Fenwright is not the CEO, the definition may inadvertently exclude the actual CEO's knowledge.

**Recommended fix:**
- Correct APA § 1.1 to identify Fenwright by her actual title ("creative director") and, if the actual CEO is a different person, add that person to the Knowledge definition.
- If the deal has closed, this is less urgent but should be documented in a side letter or confirmed in writing to avoid ambiguity in any future indemnity claim.

---

## Priority 2 – High-Risk Issues

### 5. Six-Month Survival Period for Key Representations

**Where:** APA § 9.1

All representations and warranties (other than Fundamental Representations) survive only **6 months** after the Closing Date. Closing was June 30, 2026, so the survival period expired (or is about to expire) on **December 30, 2026**.

This includes:
- IP ownership and employee assignments (§ 4.9)
- Open-source compliance (§ 4.9(e))
- Non-infringement (§ 4.9(f))
- Financial statements and deferred revenue detail (§ 4.6)
- IT systems and data privacy (§ 4.10)
- Compliance with laws, including loot box regulations (§ 4.11)
- Litigation (§ 4.12)
- Taxes (§ 4.14)

**Why it matters:** IP title defects, open-source contamination, and regulatory issues (e.g., a loot box enforcement action) often surface well after 6 months. Buyer will have no indemnity recourse for these after the survival period lapses. The only exceptions are Fundamental Representations (organization, authority, title to tangible assets/contracts, brokers) and Fraud, both of which are narrow.

**Recommended fix:**
- If the deal has not yet closed: negotiate to extend survival for IP representations (§ 4.9) to at least 18–24 months, or tie them to the statute of limitations for the underlying claim.
- If the deal has closed: immediately conduct a thorough IP audit (source code review for open-source components, verification of all employee/contractor assignments, freedom-to-operate search) before the survival period expires. Any issues found must be noticed in writing before December 30, 2026, to preserve the claim under § 9.1.

---

### 6. $3.8M Indemnity Cap Is Low for an IP-Centric Deal

**Where:** APA § 9.5(a)

The cap on Seller's indemnification for representation/warranty breaches is $3,800,000—10% of the Purchase Price. Market practice for deals of this size, particularly where IP is the primary asset, is 15–25% of enterprise value.

**Why it matters:** A single material IP defect (e.g., the Hearthline Engine incorporates code from a departed employee who never assigned his work product) could require Buyer to re-engineer the game, license the code from a third party, or face an infringement injunction. The cost could far exceed $3.8M, but Buyer's recovery is capped there.

**Recommended fix:**
- If pre-closing: negotiate to increase the cap to at least $7.6M (20%) or carve out § 4.9 from the cap entirely.
- If post-closing: this is a lost opportunity, but the cap still applies. Ensure all potential claims are identified and noticed before the survival period expires.

---

### 7. Seller Cannot Assume Defense of IP Infringement Claims Against the Games

**Where:** APA § 9.4(b)(iii)

The Indemnifying Party (Seller) may **not** assume the defense of any Third-Party Claim that "alleges infringement of Intellectual Property by any Acquired Title currently distributed by Buyer." Buyer must defend such claims itself, with Seller's indemnification for resulting Losses (subject to the cap and basket).

**Why it matters:** In the gaming industry, IP infringement claims (copyright in game mechanics, trade dress, character designs) are common. If a claim is filed against *Rimeward*, Preigosk must retain and pay its own defense counsel, manage the litigation, and only recover losses (capped at $3.8M) from Seller afterward. The practical burden and risk fall on Buyer.

**Recommended fix:**
- If pre-closing: delete clause (iii) or limit it to claims arising from Seller's own pre-Closing conduct (not claims about the IP itself).
- If post-closing: ensure the company's IP insurance (if any) covers defense costs for third-party infringement claims. Review the D&O and technology E&O policies.

---

### 8. TSA Governed by Delaware Law; APA Governed by New York Law

**Where:** TSA § 11.1–11.2; APA § 11.9–11.10

The APA specifies New York law and exclusive jurisdiction in New York County. The Amended and Restated TSA specifies **Delaware** law and exclusive jurisdiction in the **Court of Chancery of Delaware** (or Superior Court / federal court if Chancery lacks subject matter jurisdiction).

**Why it matters:**
- Different substantive law applies to the same commercial relationship. A breach of the TSA (e.g., Provider fails to meet service levels) is governed by Delaware law, while a breach of the APA (e.g., Seller's indemnification obligation) is governed by New York law.
- If a dispute spans both agreements (e.g., a service failure causes Buyer to miss a platform deadline, triggering both a TSA claim and an APA covenant claim), the parties could end up litigating in two forums under two bodies of law.
- The APA's order-of-precedence clause (§ 11.14) says "An Ancillary Agreement controls as to its specific subject matter; otherwise the APA controls." One could argue the TSA's Delaware choice controls for TSA-specific disputes, but the result is a fragmented legal framework.

**Recommended fix:**
- Amend TSA § 11.1–11.2 to conform to the APA (New York law, New York County jurisdiction). This is a clean fix and should be non-controversial.
- If the TSA has already been executed (it was signed October 5, 2026), negotiate a conforming amendment.

---

### 9. Non-Renewal of Key Employee Agreement Treated as Termination Without Cause

**Where:** KEA § 3.2

"Non-renewal by the Company is treated as a termination without Cause under Section 6.4."

**Why it matters:** After the 3-year Initial Term (or any 1-year Renewal Term), if Preigosk simply lets the agreement expire, Fenwright is entitled to:
- 12 months' base salary ($335,000)
- Prorated target bonus (up to $134,000)
- Any Retention Award installment due within 12 months post-termination ($200,000)
- COBRA premiums (12 months)
- Accelerated vesting of 12 months of options

Total cash exposure: approximately **$669,000+** per non-renewal event. This creates a significant recurring "exit tax" if the relationship sours after the Initial Term.

**Recommended fix:**
- If pre-closing: negotiate to limit non-renewal consequences to Accrued Obligations only (i.e., treat non-renewal as a mutual expiration, not a termination without Cause). Alternatively, reduce the salary continuation to 6 months for non-renewal specifically.
- If post-closing: calendar the 90-day non-renewal notice deadline (KEA § 3.2) well in advance. If the company intends to renew, confirm in writing before the deadline to avoid inadvertent non-renewal.

---

### 10. Original TSA Terms Not in the File

**Where:** TSA §§ 4.1, 12.13

TSA § 4.1 provides that "Services provided under the Original TSA before the Restatement Date remain governed by the Original TSA, and the fees for them remain payable as provided in the Original TSA." Section 12.13 confirms the restatement is not a novation.

The Original TSA is not in the matter folder. If there is a dispute about services rendered between June 30, 2026 (Closing) and October 5, 2026 (Restatement Date), the governing terms are unknown to us.

**Why it matters:** If the Original TSA had different (less favorable) service levels, fee structures, or termination rights, and Provider asserts those terms apply to pre-Restatement services, Buyer could face unexpected obligations or have fewer protections than assumed.

**Recommended fix:**
- Obtain a copy of the Original TSA immediately.
- Confirm in writing (e.g., via the Service Coordinators) that no disputes or outstanding obligations exist under the Original TSA for the period June 30 – October 5, 2026.

---

## Priority 3 – Moderate-Risk Issues

### 11. TSA Service Credits Are Inadequate Relative to Business Impact

**Where:** TSA Schedule B, ¶¶ 1, 3

The availability target is 99.5% per month. The maximum service credit is 20% of the Service 1.1 monthly fee ($185,000 × 20% = $37,000) for a month where availability drops below 98.0%.

For a live-service game with active player bases on multiple platforms, a month of 98% availability implies roughly 14.4 hours of downtime. The revenue loss, player churn, and reputational damage from 14.4 hours of downtime across three live titles could easily exceed $37,000.

**Why it matters:** While TSA § 3.2 confirms credits are "not Recipient's exclusive remedy," the low credit amounts reduce Provider's financial incentive to maintain high availability and make it harder to justify the cost of aggressive remediation.

**Recommended fix:**
- Negotiate to increase the credit percentages (e.g., 10% / 25% / 50% tiers) or add a "super credit" for extended outages (>4 hours continuous).
- Add a termination right if availability falls below 97% for two consecutive months.

---

### 12. TSA Volume Limitation Could Constrain Content Releases During Migration

**Where:** TSA § 2.2(b)

Provider is not required to provide services "at volumes that materially exceed those the Business required during that twelve-month period, adjusted for the content release schedule set out in the Migration Plan."

**Why it matters:** If Preigosk plans a major content drop (e.g., a new season for *Rimeward II* or the launch of *Rimeward III*) during the transition period (through March 31, 2027), the resulting spike in server load, matchmaking sessions, and content delivery could exceed the historical baseline. Provider could argue it is not obligated to scale.

**Recommended fix:**
- Ensure the updated Migration Plan (required within 15 Business Days of the Restatement Date, i.e., by approximately October 26, 2026) explicitly accounts for planned content releases and the associated volume increases.
- Add a provision requiring Provider to scale for known content drops at least 30 days in advance, with Out-of-Pocket Costs pass-through for incremental cloud spend.

---

### 13. Fenwright's Non-Compete Is Geographically Limited

**Where:** KEA § 8.2

The non-compete covers only the United States, Canada, United Kingdom, European Union, and Japan. It does not cover South Korea, Australia, Brazil, or other significant gaming markets.

**Why it matters:** If Fenwright relocates to (or is recruited by a competitor in) an uncovered jurisdiction, she could lead a competing tactical RPG without breaching the covenant. Given the global nature of the Rimeward franchise (registered trademarks in US, EU, UK, and Japan per IPAA Schedule 1), this gap is notable.

**Recommended fix:**
- If pre-closing: expand the geographic scope to "worldwide" or add South Korea and Australia.
- If post-closing: rely on the confidentiality covenant (KEA § 7, which has no geographic limit) and the non-solicitation (KEA § 8.3) as fallback protections. Document Fenwright's access to trade secrets to support a misappropriation claim under the DTSA if she joins a competitor abroad.

---

### 14. Equity Award Is Subject to Board Approval

**Where:** KEA § 4.5

"Subject to approval by the Board, within sixty (60) days after the Effective Date the Company shall grant Executive an option to purchase 150,000 shares."

**Why it matters:** If the Board declines to approve the grant, Fenwright receives no equity under the agreement. This creates a potential retention gap: she was recruited on the expectation of equity, and its absence could affect her commitment during the critical integration period.

**Recommended fix:**
- Confirm that the Board has approved (or will approve) the grant within the 60-day window. If the deal has closed, verify the grant was made. If not, document the business reason and consider an alternative retention mechanism.

---

### 15. Development Device Transfer Depends on Platform Consent

**Where:** Bill of Sale § 4.2; APA § 2.9; APA § 7.2(e)

Development kits (PlayStation, Xbox, Nintendo) are subject to platform-holder transfer requirements. APA § 2.9 provides that the APA does not constitute an agreement to assign if third-party consent is required. APA § 7.2(e) makes obtaining the listed consents a condition to Buyer's Closing obligation.

**Why it matters:** If a platform holder (e.g., Sony or Microsoft) withholds consent to transfer development kits, Buyer cannot develop or submit patches for *Rimeward III* on that platform. The "hold for benefit of Buyer" mechanism in § 2.9 is a fallback but does not give Buyer direct access.

**Recommended fix:**
- Confirm that all platform consents for development kit transfers were obtained at or before Closing. If any are outstanding, escalate immediately—this is a condition to Closing that, if not satisfied, could have allowed Buyer to walk.
- For any kit not yet transferred, invoke Bill of Sale § 4.2 and APA § 2.9 to require Seller to submit transfer forms and hold the device for Buyer's benefit.

---

### 16. IT Systems Representation Uses a 12-Hour Outage Threshold

**Where:** APA § 4.10(a)

Seller represents that in the past 3 years there has been "no unplanned outage of the IT Systems that caused the Acquired Titles to be unavailable to players for more than **twelve (12) consecutive hours**."

**Why it matters:** A 12-hour outage is a very high threshold. A 6-hour outage would not breach this representation, even if it caused significant player dissatisfaction, revenue loss, or platform penalties. For a live-service game, even 1–2 hours of downtime can be material.

**Recommended fix:**
- This representation has likely already survived (6-month period). If the deal has closed, this is a lost point.
- For ongoing operations, ensure the TSA service levels (99.5% monthly availability) and the company's own SLAs with its infrastructure providers are calibrated to a lower tolerance.

---

## Priority 4 – Lower-Risk / Drafting Issues

### 17. Bill of Sale: Warranty and Service Contract Transfer Qualified by "To the Extent Transferable"

**Where:** Bill of Sale § 2.1(h)

Warranties, indemnities, and service contracts relating to transferred equipment are included "to the extent transferable." Many hardware warranties (e.g., server, audio equipment) are non-transferable by their terms.

**Why it matters:** Buyer could receive equipment that is out of warranty with no recourse against Seller. The financial exposure is limited (individual equipment items), but it could affect the useful life of the build infrastructure.

**Recommended fix:**
- During the 10-Business-Day inventory reconciliation period (Bill of Sale § 3.4), identify any critical equipment that is under warranty and confirm whether the warranty is transferable. If not, request that Seller extend coverage or credit the Purchase Price for the remaining warranty value.

---

### 18. TSA Extension Fee of 110% Creates Incentive Misalignment

**Where:** TSA § 4.2

If Buyer extends the Live-Ops Hosting Services beyond March 31, 2027, the monthly fee increases to 110% of the base rate. Total base monthly fees for Live-Ops Hosting are approximately $347,000; at 110%, that is ~$381,700/month.

**Why it matters:** The migration has already taken longer than planned (per TSA Recital D). If it slips further, the penalty rate increases the cost of delay. However, the alternative (incomplete migration) is worse.

**Recommended fix:**
- Focus resources on completing the migration before March 31, 2027. If an extension is likely, negotiate the extension now (while the relationship is cooperative) rather than invoking the 110% rate reactively. Consider whether a flat extension fee (rather than a percentage surcharge) would be more predictable.

---

### 19. APA § 6.12: 90-Day Name Removal May Conflict with Platform Processes

**Where:** APA § 6.12

Buyer must remove Seller's name from credits, splash screens, and storefront listings within 90 days after Closing, "other than historical credits and legal notices required by Law or by a Platform Agreement."

**Why it matters:** Platform storefront updates (Steam, PlayStation Store, etc.) require developer account transfers and may involve platform review cycles that exceed 90 days. If the Platform Agreements themselves require Seller's name in certain contexts (e.g., "Published by Presurt Games" in the store listing), the exception clause covers this, but it should be verified.

**Recommended fix:**
- Confirm with each platform holder what name changes are required and what their review timelines are. If any platform requires more than 90 days, document the delay as falling within the "required by a Platform Agreement" exception.

---

## Summary Table

| # | Issue | Document(s) | Risk Level | Status |
|---|---|---|---|---|
| 1 | Adjustment Notice late (25 days) | APA § 2.6; TSA § 12.14 | Critical | Likely lost right; assess remedy |
| 2 | IP Title Warranties too narrow for uncapped treatment | APA § 9.5(c); IPAA § 3 | Critical | Negotiate expansion or accept risk |
| 3 | "Competing Business" excludes mobile | KEA § 8.1; APA § 6.7 | Critical | Amend definition |
| 4 | Fenwright title inconsistency (CEO vs. Creative Director) | APA Recital C; APA § 1.1; KEA Recital A | Critical | Correct drafting error |
| 5 | 6-month survival for key IP reps | APA § 9.1 | High | Audit IP before deadline |
| 6 | $3.8M cap low for IP-centric deal | APA § 9.5(a) | High | Negotiate increase or carve-out |
| 7 | Seller can't defend IP infringement claims | APA § 9.4(b)(iii) | High | Delete or narrow clause |
| 8 | TSA in Delaware; APA in New York | TSA § 11.1; APA § 11.9 | High | Conform TSA to APA |
| 9 | Non-renewal = termination without Cause | KEA § 3.2 | High | Limit consequences |
| 10 | Original TSA not in file | TSA §§ 4.1, 12.13 | High | Obtain and review |
| 11 | Service credits inadequate | TSA Schedule B | Moderate | Increase tiers |
| 12 | Volume limitation for content drops | TSA § 2.2(b) | Moderate | Address in Migration Plan |
| 13 | Non-compete geographic gap | KEA § 8.2 | Moderate | Expand or rely on confidentiality |
| 14 | Equity subject to Board approval | KEA § 4.5 | Moderate | Confirm approval |
| 15 | Dev kit transfer needs platform consent | Bill of Sale § 4.2; APA § 2.9 | Moderate | Confirm consents obtained |
| 16 | 12-hour outage threshold | APA § 4.10(a) | Moderate | Calibrate internal SLAs |
| 17 | Warranty transferability | Bill of Sale § 2.1(h) | Low | Verify during reconciliation |
| 18 | 110% extension fee | TSA § 4.2 | Low | Plan migration timeline |
| 19 | 90-day name removal | APA § 6.12 | Low | Confirm platform timelines |

---

*Prepared based solely on the six documents in the matter folder. The Disclosure Schedule, Schedule A (itemized equipment list), the Original TSA, and any platform consent documents were not available for review. Several issues (notably #1, #5, and #15) turn on facts outside the folder and should be verified with the client.*