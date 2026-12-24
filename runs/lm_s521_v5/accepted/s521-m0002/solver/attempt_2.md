# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Ridun Interactive, Inc. – Review of Glaikoux Engine Technologies Ltd Software License Arrangement

---

## Summary

I have reviewed all eight documents in the matter folder. The arrangement consists of a Software License Agreement, an Engine Quality Agreement, a Co-Marketing Side Letter, a Player Data Processing Addendum (DPA), a pre-negotiation Term Sheet, a Mutual NDA, and Ridun's November 10, 2026 letter rejecting Glaikoux's proposed royalty increase. Ridun's Brooklyn office lease is also in the folder but is not directly relevant to the Glaikoux relationship.

I have identified **nine issues** that warrant attention, ranging from a material discrepancy between the Term Sheet and the signed agreement to ongoing commercial risk. They are set out below in order of practical importance.

---

## Issue 1: Exclusivity Scope Materially Broader Than Term Sheet

**Where:**
- Term Sheet, Section 5.1: *"During the term, Ridun would agree to develop titles within the following scope exclusively on the Licensed Engine: **Stormbound franchise titles on console platforms only**."*
- Term Sheet, Section 5.2: limits "Included Titles" to *"Stormbound franchise titles…released on console platforms."*
- License Agreement, Section 4.3: *"During the Term, Licensee shall, and shall cause its Affiliates to, develop **all Covered Titles** exclusively on the Licensed Engine, and neither Licensee nor any of its Affiliates shall license, acquire or use any competing game engine for the development, porting or publication of **any Covered Title**."*
- License Agreement, Section 1.1 (definition of "Covered Titles"): *"any interactive entertainment product developed or published by Licensee or any of its Affiliates **on any platform worldwide** during the Term, including any expansion, downloadable content, sequel, port, remaster or live-service update of such a product."*

**Why it matters:**
The Term Sheet limited exclusivity to the Stormbound franchise on console. The signed agreement extends it to every title Ridun or any Affiliate develops or publishes on any platform (mobile, PC, cloud, VR, etc.) for the entire Term. If Ridun has other franchises, is developing mobile titles, or plans to port existing titles to new platforms, all of that is locked into the Glaikoux engine. A breach of Section 4.3 is a material breach entitling Glaikoux to terminate under Section 15.3(a) and, critically, would deprive Ridun of its post-termination sell-off rights under Section 16.3 (which are unavailable where termination is for Licensee's uncured material breach).

The Term Sheet is non-binding (Term Sheet, Section 20.1), so it cannot be enforced as a contract term. However, it is strong evidence of the commercial understanding at the time of signing and could be relevant in any dispute over whether the broader exclusivity was knowingly accepted.

**Recommended fix:**
Negotiate a written amendment to Section 4.3 and the definition of "Covered Titles" to restore the Term Sheet scope: exclusivity limited to Stormbound franchise titles on console platforms. If Glaikoux resists, seek at minimum a carve-out for (a) titles outside the Stormbound franchise and (b) non-console platforms. As a fallback, ensure Ridun's product roadmap is reviewed against the current Section 4.3 to confirm no existing or planned titles fall within "Covered Titles" that would require a different engine.

---

## Issue 2: Unilateral Fee Adjustment with Deemed Acceptance

**Where:**
- Term Sheet, Section 6.8: *"Any mechanism for review or adjustment of the royalty rate during the term would be addressed in the Definitive Agreements."*
- License Agreement, Section 6.4: Licensor may adjust the royalty rate once per Contract Year by delivering a Fee Adjustment Notice. If Licensee does not reject within **45 days**, the adjustment is **deemed accepted**. There is no cap on the size of the adjustment and no objective criteria (e.g., CPI, cost-pass-through formula) governing what is reasonable.

**Why it matters:**
Ridun has already experienced this mechanism. Glaikoux's September 15, 2026 Fee Adjustment Notice proposed a 50% increase (6% to 9%), which Ridun rejected by letter dated November 10, 2026 (ridun_letter_2026-11-10.md, Section 2.1). The rejection was timely (within 45 days of the September 15 notice), so the 6% rate continues. But the structural problem remains: Glaikoux can propose any rate it wishes, once per year, and Ridun has only 45 days to reject or it is locked in. There is no ceiling, no formula, and no requirement that the proposed rate be tied to documented cost changes. The "good faith discussion" obligation in Section 6.4 (after rejection) has no deadline and no consequence for failure to agree.

**Recommended fix:**
In the upcoming discussions proposed in Ridun's November 10 letter (Section 5), push for an amendment to Section 6.4 that: (a) caps any single adjustment at a defined percentage (e.g., 2%); (b) requires the Fee Adjustment Notice to include supporting cost data (as Ridun has already requested in Section 6 of the letter); (c) extends the rejection window to 60 or 90 days; and (d) provides that if the parties cannot agree after good faith discussions, the pre-adjustment rate continues to apply for the remainder of the then-current Contract Year. Until such an amendment is signed under Section 18.6, Ridun should calendar a reminder well ahead of the 45-day deadline for any future Fee Adjustment Notice.

---

## Issue 3: Data Protection Breach Subject to Liability Cap

**Where:**
- License Agreement, Section 13.1: aggregate liability capped at fees paid or payable in the 12 months preceding the claim (approximately $1.2M Annual License Fee plus any royalties).
- License Agreement, Section 13.3(a): the cap does **not** apply to *"a party's breach of Section 9 (Confidentiality), **other than a breach relating to Personal Data**."*
- DPA, Section 9.3: *"Each party's liability arising out of or in connection with this Addendum, including under Section 9.1, is subject to Section 13 of the Agreement."*

**Why it matters:**
The drafting in Section 13.3(a) expressly carves confidentiality breaches out of the cap **except** where the breach relates to Personal Data. Combined with DPA Section 9.3, this means that if Glaikoux suffers a data breach of player Personal Data, its liability to Ridun is capped at roughly 12 months of fees. As the controller, Ridun bears the regulatory exposure (UK GDPR fines up to £17.5M or 4% of global turnover; US state privacy enforcement; class actions). The DPA's controller indemnity (Section 9.1) runs in the opposite direction—Ridun indemnifies Glaikoux—so Ridun has indemnity exposure to Glaikoux for its own failures but only capped recovery from Glaikoux for Glaikoux's failures.

The Term Sheet (Section 12.3) contemplated that exceptions to the cap would be "negotiated in the Definitive Agreements, in line with market practice for engine licenses." Carving data protection out of the cap is market practice in processor agreements; its absence here is a gap.

**Recommended fix:**
Seek an amendment to Section 13.3 to add a carve-out for (a) Licensor's breach of the DPA and (b) Licensor's indemnification obligations under DPA Section 9.1 (to the extent they cover Personal Data Breaches caused by Licensor). At minimum, negotiate a super-cap for data protection claims (e.g., 3x the general cap or the insurance limit under Section 14.1(c), which is $5M). Confirm that Ridun's cyber liability insurance ($5M under Section 14.1(c)) adequately covers the gap.

---

## Issue 4: Split Governing Law and Jurisdiction (DPA vs. License Agreement)

**Where:**
- License Agreement, Section 18.8: governed by New York law.
- License Agreement, Section 18.9: exclusive jurisdiction of state and federal courts in New York County.
- DPA, Section 12.1: governed by the laws of **England and Wales**.
- DPA, Section 12.2: exclusive jurisdiction of the **courts of England**.
- License Agreement, Section 18.10 (Order of Precedence): the DPA *"shall prevail with respect to the Processing of Personal Data."*

**Why it matters:**
A data protection dispute (e.g., a Personal Data Breach at Glaikoux's UK or Irish data centers, or a sub-processor issue in Canada per DPA Annex 3) would be litigated in England under English law, while a commercial dispute (e.g., the royalty rate) would be litigated in New York under New York law. This creates practical complexity: different procedural rules, potential for inconsistent outcomes, and the cost of maintaining parallel counsel. It also means that if a data breach and a service failure occur simultaneously, the remedies may be governed by different legal regimes.

This is common in international DPAs and may be driven by UK GDPR requirements. The Term Sheet (Section 18) addressed only the "software license agreement" governing law and did not flag the DPA split.

**Recommended fix:**
This is difficult to change post-signing and may not be worth the effort given it is standard for UK-based processors. However, Ridun should: (a) ensure its insurance program (Section 14.1) covers claims in both jurisdictions; (b) confirm that its outside counsel includes or can engage UK data protection specialists; and (c) note in any future amendment that the DPA's English jurisdiction does not extend to disputes that are primarily commercial (e.g., whether a service credit is due) even if they touch on Personal Data.

---

## Issue 5: Narrow Non-Renewal Notice Window

**Where:**
- License Agreement, Section 15.2: automatic renewal for successive 3-year terms unless either party gives written notice of non-renewal *"not more than 210 days nor less than 180 days before the expiration of the Initial Term or the then-current Renewal Term."*

**Why it matters:**
The notice window is only 30 days wide. For the Initial Term (expiring January 14, 2028), Ridun must deliver non-renewal notice between approximately **June 19, 2027** and **July 19, 2027**. If Ridun misses this window—due to internal approval delays, a change in management, or simply overlooking it—it is locked in for another three years (through January 2031) on the terms in effect at that time, including any royalty rate that may have been adjusted under Section 6.4. Given the current royalty dispute, being locked in for another three years at a potentially increased rate is a significant commercial risk.

**Recommended fix:**
Calendar the non-renewal notice window immediately (June 19 – July 19, 2027) with internal reminders starting no later than April 2027. Assign ownership to a specific individual (e.g., General Counsel or CFO). Consider seeking an amendment to widen the window (e.g., 270 to 150 days before expiration) to reduce the risk of missing it.

---

## Issue 6: Order of Precedence Places Quality Agreement Last

**Where:**
- License Agreement, Section 18.10: *"first, the Data Processing Addendum…; then side letters; then this License Agreement; then the Quality Agreement."*

**Why it matters:**
The Quality Agreement contains the detailed service levels, bug-fix SLAs, and availability commitments that are operationally critical for Ridun's live titles. By placing it last in the hierarchy, any ambiguity or conflict between the Quality Agreement and the License Agreement is resolved in favor of the License Agreement. For example, if the License Agreement's general limitation of liability (Section 13) were read to override a specific remedy in the Quality Agreement, the Quality Agreement would lose. In practice, the Quality Agreement incorporates Section 13 by reference (Quality Agreement, Section 1.3), so the cap applies either way. But the hierarchy could matter in edge cases—for instance, if the License Agreement's force majeure clause (Section 18.5) were argued to excuse a service level failure that the Quality Agreement does not exclude.

**Recommended fix:**
This is a low-priority issue in practice because the Quality Agreement expressly incorporates the License Agreement's general provisions. No immediate action needed, but flag for any future renegotiation: the Quality Agreement should be elevated above the License Agreement in the order of precedence, or at minimum the parties should confirm in writing that the Quality Agreement's specific service level provisions prevail over any general provision of the License Agreement to the extent of a conflict.

---

## Issue 7: Service Credit Cap Is Low Relative to Annual Fee

**Where:**
- Quality Agreement, Section 8.4: *"The total Service Credits payable in any Contract Year shall not exceed fifteen percent (15%) of the Annual License Fee for that Contract Year."*
- Quality Agreement, Schedule 2: availability credits range from 5% to 20% of one-twelfth of the Annual License Fee per month; resolution time credits up to 15% per Severity 1 Defect.

**Why it matters:**
15% of $1.2M = **$180,000** per Contract Year maximum. If the Engine Online Services experience sustained degradation (e.g., availability at 99.5% for several months plus multiple missed Severity 1 resolution times), Ridun's total recovery is capped at $180,000—less than two months of the Annual License Fee. The Term Sheet (Section 8.1(d)) referenced a cap "at a percentage of the Annual License Fee" without specifying, so this was set during negotiation. The cap is not unreasonable in isolation, but combined with the general liability cap (Issue 3) and the fact that Service Credits are characterized as a "price adjustment" rather than damages (Quality Agreement, Section 8.5), Ridun's total monetary recovery for service failures is quite limited.

**Recommended fix:**
In the context of the ongoing royalty dispute discussions, raise the Service Credit cap as a trade: if Ridun concedes any royalty adjustment, seek an increase in the Service Credit cap to 25% or 30% of the Annual License Fee. Alternatively, negotiate that the Service Credit cap does not apply to a "persistent service failure" (Quality Agreement, Section 9), so that the termination right in Section 9.3 is not undermined by the credit cap.

---

## Issue 8: Engine-Level Modification Disclosure Obligation

**Where:**
- License Agreement, Section 4.2: *"Licensee shall, upon Licensor's reasonable request, provide Licensor with a description of any engine-level modification that alters the Licensed Engine's core rendering, physics, networking or telemetry subsystems."*

**Why it matters:**
Ridun is permitted to create Derivative Works and owns title-specific modifications (Section 4.2, first sentence). But if Ridun develops a proprietary rendering technique, networking optimization, or telemetry improvement at the engine level, Glaikoux can request a description. While the obligation is limited to a "description" (not source code), and is subject to confidentiality (Section 9), it creates a risk that Ridun's technical innovations could be disclosed to a company that licenses the same engine to Ridun's competitors. The NDA (now expired as to its term but surviving as to confidentiality until July 2029) and the License Agreement's Section 9 both protect the information, but the competitive risk is real if Glaikoux integrates the described concept into a future Build for other licensees.

**Recommended fix:**
Seek a clarification or amendment to Section 4.2 providing that (a) the description obligation is limited to modifications that affect the Licensed Engine's interoperability or security (not all modifications to core subsystems); (b) any information provided is expressly designated as Licensee's Confidential Information with a longer protection period; and (c) Glaikoux shall not use the description to develop features for other licensees that are substantially similar to the described modification for a defined period (e.g., 24 months).

---

## Issue 9: Post-Termination Online Services Tail Is Only 18 Months

**Where:**
- License Agreement, Section 16.3(d): *"Licensor shall continue to provide the Engine Online Services for those Covered Titles for not less than eighteen (18) months after the effective date of expiration or termination."*
- Quality Agreement, Section 14.2: during this period, Quality Agreement Sections 6, 7, 8 and 11 continue to apply.
- License Agreement, Section 16.4: transition assistance (data export) is available during the 18-month period, at Glaikoux's "then-current professional services rates."

**Why it matters:**
If the agreement ends (whether by expiration, non-renewal, or termination), Ridun has only 18 months to migrate its live titles' telemetry and online services to an alternative provider. For a live-service game with ongoing player engagement, 18 months may be insufficient to re-architect the telemetry stack, re-certify with platform holders, and transition without service disruption. The data export is at Glaikoux's professional services rates (not included in the fee), adding cost. If Ridun is terminated for cause (its own material breach), it loses even the sell-off rights (Section 16.3, chapeau), making the 18-month tail irrelevant.

**Recommended fix:**
If Ridun is considering non-renewal at the end of the Initial Term (see Issue 5), begin planning the migration at least 12 months before the 18-month tail starts (i.e., by mid-2027). Budget for the data export fees. Seek an amendment to extend the tail to 24 months, or at minimum to include the data export in the transition assistance at no additional charge.

---

## Additional Observations (Lower Priority)

**A. Co-Marketing Fund Lapse (Side Letter, Section 3.5).** Unused fund lapses at the end of each Fund Year unless the Marketing Committee agrees to carry it forward. Ridun should ensure its marketing team commits the full $250,000 each year or formally requests carry-over before year-end.

**B. NDA Expiry (NDA, Section 9.1).** The NDA expired on July 22, 2026. Confidentiality obligations survive until July 22, 2029 (Section 9.2), but the NDA can no longer be used to authorize new disclosures. All ongoing confidentiality is now governed by Section 9 of the License Agreement. No action needed, but Ridun should be aware that any information exchanged during the evaluation phase (August–November 2024) that is not captured by the License Agreement's definition of Confidential Information may lose protection after July 2029.

**C. Sub-Processor in Canada (DPA, Annex 3).** Glaikoux Engine Technologies Canada Inc. (an Affiliate) provides Tier 2 support with "limited access to crash data" from Canada. Canada has not received a UK adequacy decision (though it has a US adequacy decision under the UK Extension to the EU-US DPF). The DPA's transfer mechanisms (EU SCCs / UK Transfer Addendum) should cover this, but Ridun should confirm in its next data protection audit that the SCCs are properly executed for the Canadian sub-processor.

**D. Insurance (License Agreement, Section 14.1).** Both parties must maintain $5M tech E&O and $5M cyber liability. Ridun should confirm with its broker that its current policies meet these requirements and that the coverage is primary and non-contributory. The obligation runs for the Term plus 2 years.

---

## Recommended Next Steps (Priority Order)

| # | Action | Owner | Deadline |
|---|--------|-------|----------|
| 1 | Calendar non-renewal notice window (June 19 – July 19, 2027) | GC / CFO | Immediately |
| 2 | In the December 2026 / January 2027 meeting with Glaikoux (proposed in Ridun's Nov 10 letter), raise Issues 1, 2, 3, and 8 as amendment targets | GC + outside counsel | Before meeting |
| 3 | Confirm cyber and tech E&O insurance meets Section 14.1 requirements | Risk / Finance | 30 days |
| 4 | Review product roadmap against Section 4.3 exclusivity to identify any titles that may be in scope | CTO + Product | 30 days |
| 5 | Confirm Canadian sub-processor transfer mechanisms are in order | Privacy / DPO | 60 days |
| 6 | If non-renewal is being considered, begin migration planning for Engine Online Services | CTO | By Q2 2027 |

---

*This memo is based solely on the documents in the matter folder. I have not independently verified insurance coverage, product roadmap details, or the status of any ongoing discussions with Glaikoux beyond what is reflected in Ridun's November 10, 2026 letter.*