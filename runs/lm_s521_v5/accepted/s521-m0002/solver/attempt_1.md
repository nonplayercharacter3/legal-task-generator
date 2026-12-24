# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current]
**RE:** Ridun Interactive, Inc. — Issues Identified in Glaikoux Engine License Arrangement

---

## 1. Exclusivity Scope: Material Deviation from Term Sheet

**Where:** Term Sheet § 5.1 vs. License Agreement §§ 1.1 ("Covered Titles"), 4.3

**Issue:** The non-binding Term Sheet (Dec. 6, 2024) limited exclusivity to "Stormbound franchise titles on console platforms only" (Term Sheet § 5.1). The executed License Agreement is far broader. Section 4.3 requires Ridun to "develop **all Covered Titles** exclusively on the Licensed Engine," and "Covered Titles" is defined in § 1.1 as "any interactive entertainment product developed or published by Licensee or any of its Affiliates **on any platform worldwide** during the Term." The definition of "competing game engine" in § 4.3 also captures internally developed engines.

**Why it matters:** Ridun is locked into Glaikoux Forge for its entire slate — not just Stormbound, not just console. If Ridun wants to develop a mobile-only title, a PC indie project, or an internal prototype on a different engine, it would breach § 4.3. The "internally developed" language means Ridun cannot even build its own engine tooling for non-Glaikoux projects if those projects qualify as Covered Titles (i.e., any product developed during the Term). This is a significant competitive constraint that was not in the commercial deal as understood during negotiation.

**Recommended fix:** Negotiate a narrowing amendment restoring the Term Sheet scope (Stormbound franchise, console platforms) or, at minimum, carve out (a) titles not yet in development as of the Effective Date, (b) mobile-only titles below a revenue threshold, and (c) internal R&D prototypes not intended for commercial release. If Glaikoux will not agree, Ridun should calendar the non-renewal notice window (see Issue 5 below) and treat the Initial Term expiration as a hard decision point.

---

## 2. Fee Adjustment Mechanism: One-Sided and Currently in Dispute

**Where:** License Agreement § 6.4; Ridun rejection letter (Nov. 10, 2026) §§ 1–5

**Issue:** Section 6.4 allows Licensor to unilaterally propose a royalty rate adjustment once per Contract Year. If Licensee does not reject within 45 days, the adjustment is "deemed accepted." There is:

- No cap on the percentage increase;
- No objective criteria or formula for the adjustment;
- No termination right for Licensee if it rejects and discussions stall;
- No requirement that Licensor provide supporting data (Ridun's Nov. 10 letter requests cost breakdowns and derivation methodology in § 6, but the Agreement does not obligate Licensor to provide them).

Glaikoux's September 15, 2026 Fee Adjustment Notice proposes an increase from 6% to 9% (a 50% increase) effective January 15, 2027. Ridun rejected it on November 10, 2026. The rejection was timely (within 45 days of the September 15 notice). Per § 6.4, the 6% rate continues and the parties are to "discuss in good faith."

**Why it matters:** The current rate of 6% is preserved for now, but Glaikoux can propose a new adjustment in the next Contract Year (on or after January 15, 2027). If Ridun misses the 45-day rejection window for any future notice, the new rate is deemed accepted automatically. The mechanism gives Glaikoux recurring leverage without giving Ridun an exit. Additionally, § 2.1 makes the development license "subject to Licensee's payment of all fees and royalties when due" — if the parties cannot agree on the rate and Glaikoux invoices at 9%, a payment dispute could theoretically be characterized as non-payment, triggering the 10-day cure period in § 15.3(a). Section 6.6 (no suspension for good-faith disputes) mitigates this but does not eliminate the risk.

**Recommended fix:**
- (a) In the upcoming discussions (proposed for Dec. 7–14, 2026 per Ridun's letter § 5.1), push for an amendment to § 6.4 that (i) caps any single adjustment at 1–2 percentage points, (ii) requires Licensor to provide cost data as a condition of the notice being valid, and (iii) grants Licensee a termination right (with pro-rata refund) if it rejects and no agreement is reached within 90 days.
- (b) Ensure that the Q4 2026 Royalty Report (due ~Feb. 14, 2027) is filed at 6% with a clear notation of the dispute, to create an unambiguous paper trail.
- (c) If Glaikoux invoices at 9%, respond immediately under § 6.6, paying only the 6% portion and disputing the delta in writing.

---

## 3. Liability Cap: Asymmetric Exceptions Favor Licensor

**Where:** License Agreement §§ 13.1, 13.3(d)–(e); Term Sheet § 12.3

**Issue:** The general cap is 12 months of fees (≈ $1.2M Annual License Fee + ~$2.4M Royalties at current volumes, so roughly $3.6M). However, § 13.3 carves the following out of the cap:

- § 13.3(d): Licensee's obligation to pay the Annual License Fee and Royalties;
- § 13.3(e): Licensee's use of the Licensed Engine outside the scope of § 2 or in breach of § 4.1.

These are both Licensee-side uncapped exposures. There is no corresponding Licensor-side uncapped exposure for, e.g., failure to provide the Engine Online Services, breach of the Quality Agreement service levels, or data protection failures (the DPA indemnity in § 9.1 is itself subject to the cap per DPA § 9.3).

The Term Sheet (§ 12.3) contemplated that exceptions "would be negotiated in the Definitive Agreements, in line with market practice." The result is not balanced.

**Why it matters:** If a Glaikoux engine defect causes a major title to crash at launch, or the Engine Online Services go down for an extended period during a live event, Ridun's recovery is capped at ~$3.6M. Meanwhile, if Ridun is found to have used the engine in a way that stretches § 4.1(e) (circumventing a security mechanism) or § 4.3 (exclusivity), its exposure is unlimited. The exclusivity risk is amplified by Issue 1 above.

**Recommended fix:** Seek an amendment adding to § 13.3: (a) Licensor's breach of § 10 (Data Protection and Security) or the DPA; (b) Licensor's failure to meet the Availability commitment in Quality Agreement § 7.1 for more than 30 consecutive days; and (c) a mutual super-cap (e.g., 2× or 3× the general cap) for these items rather than full uncapped exposure. At minimum, clarify that § 13.3(e) does not apply to good-faith disputes about the scope of the license.

---

## 4. Post-Termination: "Commercial Life" Undefined and 18-Month Online Services Window

**Where:** License Agreement § 16.3(a)–(d); Term Sheet § 15.2

**Issue:** Upon expiration or termination (other than for Ridun's uncured material breach), Ridun may continue to distribute live titles "for the commercial life of those Covered Titles" (§ 16.3(a)). "Commercial life" is not defined. For a live-service title, this could be 5–10+ years. However, Licensor's obligation to continue the Engine Online Services ends after only 18 months (§ 16.3(d)). After that, Ridun's live titles lose their backend telemetry infrastructure unless Ridun migrates to an alternative.

**Why it matters:** If the relationship ends (whether by non-renewal, termination for cause, or the fee adjustment dispute escalating), Ridun faces a scenario where it must keep paying royalties indefinitely on live titles but loses the online services those titles depend on after 18 months. The transition assistance in § 16.4 (data export at professional services rates) helps but does not solve the ongoing service dependency. For a live-service game, losing the telemetry backend could mean losing anti-cheat, performance monitoring, and player analytics — potentially affecting the game's viability and Ridun's platform holder relationships.

**Recommended fix:** Negotiate (a) a definition of "commercial life" with an outer limit (e.g., 5 years from last major content update), or (b) an extension of the § 16.3(d) online services commitment to match the actual expected life of live titles, with a step-down in service levels after 18 months. Alternatively, require Licensor to provide a migration path and API compatibility guarantee for the 18-month window so Ridun can transition to an alternative backend without a hard cutoff.

---

## 5. Automatic Renewal: Narrow Notice Window

**Where:** License Agreement § 15.2

**Issue:** The Initial Term (3 years from Jan. 15, 2025) ends January 14, 2028. The agreement auto-renews for successive 3-year terms unless either party gives written notice of non-renewal "not more than 210 days nor less than 180 days before" expiration. That window is approximately **July 18, 2027 through August 17, 2027**.

**Why it matters:** If Ridun misses this ~3-month window, it is locked in for another 3 years (through January 2031) on the terms as they exist at that time — including any royalty rate that was in effect (potentially the 9% if the dispute resolves that way, or a new adjustment). Given the exclusivity issues (Issue 1) and the fee adjustment dispute (Issue 2), Ridun needs to preserve the option to walk away.

**Recommended fix:** Calendar the non-renewal notice window immediately (July 18 – August 17, 2027). Set internal reminders for June 2027 to begin the decision process. The notice should be sent by courier and email per § 18.4, with proof of delivery retained.

---

## 6. Split Governing Law and Jurisdiction: Data Processing Addendum

**Where:** License Agreement §§ 18.8–18.9 (New York law / New York County courts); Data Processing Addendum §§ 12.1–12.2 (England and Wales law / English courts)

**Issue:** The DPA is governed by English law with exclusive jurisdiction in English courts, while the License Agreement is governed by New York law with exclusive jurisdiction in New York County. Section 18.10 gives the DPA precedence "with respect to the Processing of Personal Data," but does not resolve the jurisdictional split. A dispute involving both data processing and, say, a service level failure or fee issue could require parallel proceedings in two jurisdictions.

**Why it matters:** If a Personal Data Breach at Glaikoux also causes a service disruption that triggers Quality Agreement remedies, Ridun could face the practical difficulty of pursuing the data protection claim in London and the service credit/termination claim in New York. Enforcement of judgments between the jurisdictions adds cost and delay.

**Recommended fix:** This is harder to fix post-signing without Glaikoux's agreement (the EU SCCs and UK Transfer Addendum have their own governing law requirements under DPA § 12.3). However, Ridun should (a) ensure its internal dispute escalation protocol accounts for the split, (b) confirm that the § 18.9 carve-out for "interim injunctive relief in any court of competent jurisdiction" can be used to secure evidence or preserve assets in either forum, and (c) in any renegotiation, seek to align the DPA's general governing law with New York (keeping the SCC-specific Irish/English law provisions in § 12.3 as required by the transfer mechanisms).

---

## 7. Service Credit Cap Is Modest

**Where:** Quality Agreement § 8.4; Schedule 2

**Issue:** Total Service Credits in any Contract Year are capped at 15% of the Annual License Fee = **$180,000**. For context, a single month of below-99.0% availability generates a 20% credit on one-twelfth of the fee (~$20,000). Multiple Severity 1 resolution failures add 5–15% each. It would take sustained, serious failures to hit the $180,000 cap.

**Why it matters:** The service credits are the primary ongoing financial remedy for underperformance. The "persistent service failure" termination right (Quality Agreement § 9) is the more meaningful remedy, but it requires specific thresholds (e.g., three months below 99.9% in a rolling six-month period, or a single month below 99.0%). For a live-service game, even a single day of significant downtime during a major event could cause player churn and revenue loss far exceeding $180,000, yet the credit remedy would be minimal.

**Recommended fix:** This is a lower-priority item given the termination right as backstop. If renegotiating, seek to (a) raise the cap to 25–30% of the Annual License Fee, and (b) add a specific credit for downtime occurring during a notified launch window (Quality Agreement § 4.4) that is not subject to the general cap.

---

## 8. Aggregated Data: Licensor Improves Engine for All Licensees

**Where:** License Agreement § 5.3; DPA § 2.6

**Issue:** Licensor may compile and use Aggregated Data (de-identified, non-attributable statistics) "to maintain, secure and improve the Licensed Engine." The DPA (§ 2.6) confirms this is not restricted. While the data cannot identify Ridun or its titles, the *improvements* made to the engine are then available to all of Glaikoux's licensees — including Ridun's competitors.

**Why it matters:** If Ridun's live-service titles generate unique telemetry patterns (e.g., novel gameplay mechanics, specific anti-cheat challenges), the aggregated learning from those patterns feeds into engine improvements that competitors can then use. This is a mild but real competitive concern, particularly given the broad exclusivity obligation (Issue 1) that prevents Ridun from diversifying its engine base.

**Recommended fix:** Low priority. If raised in negotiations, seek a clarification that Aggregated Data improvements will not incorporate identifiable architectural or design patterns specific to a single licensee's titles. Realistically, this is difficult to enforce and may not be worth the capital.

---

## 9. IP Indemnity Mitigation: Inadequate Last-Resort Remedy

**Where:** License Agreement § 12.3(c)

**Issue:** If the Licensed Engine is subject to an IP claim and neither procuring a license nor modifying the component is "commercially reasonable," Licensor may terminate the affected component and refund only "any prepaid Annual License Fee attributable to the remainder of the then-current Contract Year." This does not address: (a) Royalties already paid; (b) the value of Covered Titles that incorporated the affected component; or (c) Ridun's development costs.

**Why it matters:** In the worst case (a core rendering or physics component is enjoined), Ridun could lose the ability to ship or update its titles, with a refund of at most ~$1.2M (the remaining Annual License Fee) and no compensation for sunk development costs or lost revenue. The § 13.3(b) carve-out means the indemnity itself is uncapped, but the *mitigation* option in § 12.3(c) effectively lets Licensor walk away from the indemnity by terminating the component.

**Recommended fix:** Seek to amend § 12.3(c) to require that, in addition to the refund, Licensor (a) provide reasonable transition assistance to migrate to a non-infringing alternative, and (b) contribute to Ridun's reasonable costs of re-engineering the affected component (capped at a defined amount, e.g., 2× the Annual License Fee).

---

## 10. NDA Has Expired; Residual Obligations Continue

**Where:** NDA §§ 9.1–9.2

**Issue:** The NDA (effective July 22, 2024) had a 2-year term, expiring July 22, 2026. Confidentiality obligations continue for 3 years post-expiry (i.e., until July 22, 2029) for most information, and indefinitely for trade secrets. The NDA's "Purpose" (evaluating a possible commercial relationship) has been fulfilled.

**Why it matters:** Practically, this means information exchanged during the evaluation phase (benchmark results, architecture discussions, pricing proposals) remains protected until mid-2029. The License Agreement's own confidentiality provisions (§ 9) now govern the ongoing relationship. There is no conflict, but Ridun should be aware that pre-agreement disclosures are still protected and that the NDA's broader definition of "Representatives" (including third-party technical consultants, NDA § 1.1) may capture people who are no longer bound under the License Agreement's narrower definition.

**Recommended fix:** No action required. Note for the file. Ensure that any former evaluation-phase consultants who still hold Glaikoux information are reminded of their ongoing NDA obligations before July 2029.

---

## 11. Order of Precedence: Quality Agreement Has Lowest Priority

**Where:** License Agreement § 18.10

**Issue:** The order of precedence is: (1) DPA (for Personal Data), (2) side letters, (3) License Agreement, (4) Quality Agreement. If the Quality Agreement and the License Agreement conflict, the License Agreement controls.

**Why it matters:** The Quality Agreement contains the detailed service levels, defect classification, and remedies that Ridun relies on for operational protection. If a provision in the License Agreement (e.g., § 3.3's general reference to the Quality Agreement, or § 13's liability cap) could be read to override a specific Quality Agreement remedy, the Quality Agreement loses. For example, § 13.1's cap applies to the Quality Agreement via § 1.3 (incorporation), but if there were a conflict between a Quality Agreement credit mechanism and the License Agreement's general liability framework, the License Agreement would prevail.

**Recommended fix:** Low risk in practice because the Quality Agreement is drafted to work within the License Agreement's framework. No action needed unless a specific conflict arises.

---

## 12. Brooklyn Office Lease (Informational)

**Where:** brooklyn_office_lease.md, § 1.1, § 3.3

**Issue:** Not part of the Glaikoux license arrangement. Included in the folder for reference. The lease runs March 1, 2023 – February 28, 2033 (10 years, 28,400 RSF). The 5-year extension option must be exercised between 18 and 12 months before expiration (i.e., **August 28, 2031 – February 28, 2032**).

**Why it matters:** No direct impact on the Glaikoux relationship. Noted only to confirm it was reviewed and is not relevant to the license issues.

**Recommended fix:** None. Calendar the extension option window for 2031 if the space remains appropriate.

---

## Summary of Priority Actions

| Priority | Issue | Action | Deadline |
|---|---|---|---|
| **Urgent** | Fee adjustment dispute (Issue 2) | Attend proposed meeting (Dec. 7–14, 2026); file Q4 2026 Royalty Report at 6% | Q1 2027 |
| **Urgent** | Auto-renewal window (Issue 5) | Calendar non-renewal notice window | July 18, 2027 |
| **High** | Exclusivity scope (Issue 1) | Raise in fee adjustment discussions; seek narrowing amendment | Q1–Q2 2027 |
| **High** | Liability cap asymmetry (Issue 3) | Raise in any renegotiation; seek balanced exceptions | Next amendment opportunity |
| **Moderate** | Post-termination online services (Issue 4) | Seek clarification or extension of 18-month window | Next amendment opportunity |
| **Moderate** | Split governing law (Issue 6) | Note for dispute protocol; raise if renegotiating DPA | Ongoing |
| **Lower** | Service credit cap (Issue 7), IP mitigation (Issue 9), Aggregated data (Issue 8) | Raise opportunistically | Next amendment opportunity |