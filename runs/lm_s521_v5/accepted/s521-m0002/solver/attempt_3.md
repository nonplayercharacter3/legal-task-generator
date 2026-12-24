# MEMORANDUM

**To:** Partner of Record
**From:** Associate
**Date:** [Current Date]
**Re:** Ridun Interactive, Inc. – Review of Glaikoux Engine Technologies Ltd Software License Arrangement: Issues and Recommended Fixes

---

## Summary

I have reviewed all eight documents in the matter folder. The arrangement consists of a Software License Agreement (the "License Agreement"), an Engine Quality Agreement (the "Quality Agreement"), a Co-Marketing Side Letter (the "Side Letter"), a Player Data Processing Addendum (the "DPA"), a pre-deal Mutual NDA, a non-binding Term Sheet, and Ridun's Brooklyn office lease (which I have reviewed for completeness but which raises no issues relevant to the licensing relationship). Ridun's letter of November 10, 2026 rejecting Glaikoux's proposed royalty increase is also in the folder.

I have identified the following issues, in order of materiality.

---

## Issue 1: Exclusivity Scope – Material Departure from Term Sheet

**Where:**
- Term Sheet, Section 5.1: exclusivity limited to "Stormbound franchise titles on console platforms only."
- License Agreement, Section 1.1 (definition of "Covered Titles"): "any interactive entertainment product developed or published by Licensee or any of its Affiliates on any platform worldwide during the Term."
- License Agreement, Section 4.3: "Licensee shall, and shall cause its Affiliates to, develop all Covered Titles exclusively on the Licensed Engine."

**Why it matters:**
The Term Sheet negotiated a narrow exclusivity obligation (Stormbound franchise, console only). The executed License Agreement expands this to *all* products Ridun or its Affiliates develop on *any* platform *worldwide* during the Term. If Ridun has non-Stormbound titles in development or planned (e.g., mobile, PC, or a different franchise), Section 4.3 prohibits using any competing engine for those titles. This is a fundamental change to the commercial deal that was not flagged in the Term Sheet's summary of key terms (Annex to Term Sheet, which lists "Exclusivity: Stormbound franchise titles on console platforms only").

**Recommended fix:**
Negotiate an amendment to Section 4.3 (and the "Covered Titles" definition if necessary) to restore the exclusivity scope to Stormbound franchise titles on console platforms, consistent with the Term Sheet. If Glaikoux resists, seek at minimum a carve-out for (a) titles already in development on another engine before the Effective Date, and (b) mobile-only titles. Ridun should also confirm whether any non-Stormbound titles are currently in development that would be caught by the broader definition.

---

## Issue 2: Fee Adjustment Mechanism – Unilateral Right with No Objective Constraints

**Where:**
- License Agreement, Section 6.4: Licensor may adjust the royalty rate once per Contract Year by delivering a Fee Adjustment Notice. No cap on the size of the adjustment. No requirement to provide supporting data or meet any objective criterion. If Licensee rejects, the current rate continues and the parties "discuss in good faith" with no deadline or consequence.
- Term Sheet, Section 6.8: "Any mechanism for review or adjustment of the royalty rate during the term would be addressed in the Definitive Agreements."
- Ridun Letter, Section 1 (describing the September 15, 2026 notice proposing an increase from 6% to 9%).

**Why it matters:**
Ridun is currently in a live dispute over this provision. The mechanism as drafted gives Glaikoux a recurring unilateral right to propose any increase it wants, every Contract Year, with no obligation to justify the number, no cap, and no consequence if negotiations fail. The "good faith discussion" has no endpoint. Glaikoux can re-issue a notice the next Contract Year with a higher number. This creates perpetual leverage for Glaikoux and uncertainty for Ridun's financial planning. The Term Sheet language suggests the parties intended to *negotiate* a balanced mechanism, but the final draft gave all the power to Licensor.

**Recommended fix:**
In the upcoming discussions (proposed for December 2026 / January 2027 per Ridun's letter), seek to amend Section 6.4 to add:
- An objective trigger (e.g., adjustment only if Licensor's per-unit hosting costs increase by more than a defined threshold, verified by audit);
- A cap on any single adjustment (e.g., no more than 1 percentage point per Contract Year);
- A requirement that the Fee Adjustment Notice include supporting cost data;
- A deadline for good-faith discussions (e.g., 60 days) after which the matter may be referred to expert determination or the existing rate continues for the remainder of the Term.

Until an amendment is agreed, Ridun's position in the November 10 letter (rejecting the increase, continuing to pay at 6%, treating any invoice at 9% as disputed under Section 6.6) is well-supported by the contract text.

---

## Issue 3: Data Protection Risk Allocation – No Licensor Indemnity and Cap Applies to DPA Breaches

**Where:**
- DPA, Section 9.1: One-way indemnity from Licensee to Licensor for data protection losses arising from Licensee's instructions or failure to obtain consents.
- DPA, Section 9.3: "Each party's liability arising out of or in connection with this Addendum, including under Section 9.1, is subject to Section 13 of the Agreement."
- License Agreement, Section 13.1: Cap at fees paid or payable in the 12 months preceding the claim (~$1.2M + royalties).
- License Agreement, Section 13.3(a): Excludes from the cap "a party's breach of Section 9 (Confidentiality), **other than a breach relating to Personal Data**."

**Why it matters:**
Ridun is the Controller. Under UK GDPR and US state privacy laws, the Controller bears primary regulatory exposure for any Personal Data Breach, even one caused entirely by the Processor. If Glaikoux suffers a security breach (e.g., at its hosting sub-processor Northwall Cloud Services), Ridun faces:
- Regulatory fines (up to 4% of global annual turnover under UK GDPR);
- Consumer class actions;
- Reputational damage.

Yet Ridun's contractual recovery from Glaikoux for such a breach is capped at approximately 12 months of fees (roughly $1.2M–$2.5M depending on royalty levels), because Section 13.3(a) explicitly carves Personal Data-related confidentiality breaches *out* of the uncapped category. There is no indemnity from Glaikoux for its own ordinary negligence causing a data breach. The only uncapped scenarios are gross negligence, fraud, or willful misconduct (Section 13.3(c)), which are a high bar to prove.

**Recommended fix:**
Negotiate an amendment to add:
- A Licensor indemnity in the DPA for Losses arising from Licensor's breach of the DPA (mirroring Section 9.1 but in the opposite direction);
- An exclusion from the liability cap for Licensor's breach of the DPA (amend Section 13.3(a) to remove the "other than a breach relating to Personal Data" qualifier, or add a new sub-clause specifically excluding DPA breaches);
- Confirmation that Glaikoux's $5M cyber liability insurance (License Agreement, Section 14.1(c)) is intended to backstop this risk, and request a certificate of insurance now.

---

## Issue 4: Governing Law and Jurisdiction Conflict – DPA vs. License Agreement

**Where:**
- License Agreement, Section 18.8: Governed by New York law.
- License Agreement, Section 18.9: Exclusive jurisdiction of New York County courts.
- DPA, Section 12.1: Governed by the laws of England and Wales.
- DPA, Section 12.2: Exclusive jurisdiction of the courts of England.
- License Agreement, Section 18.10 (Order of Precedence): DPA prevails "with respect to the Processing of Personal Data."

**Why it matters:**
A data protection dispute will almost certainly implicate both the DPA and the License Agreement (e.g., the liability cap in Section 13, the indemnification procedure in Section 12.5, the confidentiality provisions in Section 9). The DPA says English law and English courts govern; the License Agreement says New York law and New York courts govern. The precedence clause resolves this only for "the Processing of Personal Data," which is ambiguous when the dispute is really about *liability* for a processing failure. In practice, this could lead to a threshold fight over forum and applicable law, delaying resolution and increasing costs.

**Recommended fix:**
Amend DPA Section 12 to provide that, except as required by the EU SCCs or UK Transfer Addendum (which mandate their own governing law for those clauses), the DPA is governed by New York law and subject to the exclusive jurisdiction of New York County courts, consistent with the License Agreement. The EU SCCs' mandatory Irish law provision (DPA Section 12.3) can remain as a carve-out. This eliminates the conflict without undermining the transfer mechanisms.

---

## Issue 5: Automatic Renewal – Narrow Notice Window

**Where:**
- License Agreement, Section 15.2: Agreement auto-renews for successive 3-year terms unless either party gives written notice of non-renewal "not more than 210 days nor less than 180 days before the expiration" of the then-current term.

**Why it matters:**
The Initial Term expires on January 15, 2028. To prevent auto-renewal, Ridun must deliver notice between July 19, 2027 (210 days prior) and August 17, 2027 (180 days prior). This is a narrow ~30-day window. If missed, Ridun is locked in for another three years on the terms "as in effect at the end of the preceding term, including any royalty rate then in effect under Section 6.4" (i.e., whatever rate is in play at that point). Given the current royalty dispute, auto-renewal could cement an unfavorable rate or extend the exclusivity obligation (see Issue 1) for another three years.

**Recommended fix:**
- Calendar the notice window immediately (July 19 – August 17, 2027) and assign ownership to the General Counsel's office.
- In the amendment negotiations, seek to (a) widen the window (e.g., 270 to 120 days), and/or (b) provide that if the parties are in an active dispute over commercial terms at the time the window opens, the renewal is suspended until the dispute is resolved.

---

## Issue 6: Service Credit Cap – Limited Monetary Remedy for SLA Failures

**Where:**
- Quality Agreement, Section 8.4: Total Service Credits in any Contract Year shall not exceed 15% of the Annual License Fee (i.e., $180,000).
- Quality Agreement, Schedule 2: Credit percentages for availability failures and resolution time failures.

**Why it matters:**
If the Engine Online Services experience chronic availability problems or repeated Severity 1 failures, Ridun's monetary remedy is capped at $180,000 per year. The escalation path is termination for "persistent service failure" (Quality Agreement, Section 9), but that requires either three months below 99.9% in a rolling six-month period, one month below 99.0%, or three missed Severity 1 resolution times in six months. A pattern of "just short of" persistent failure (e.g., 99.85% for two months, then recovery) would yield modest credits and no termination right. For a live-service title where engine telemetry underpins anti-cheat, crash reporting, and player analytics, even brief outages have operational and reputational consequences that $180,000 in credits does not address.

**Recommended fix:**
- Seek to raise the Service Credit cap to 25–30% of the Annual License Fee.
- Add a provision that if Service Credits in excess of 10% of the Annual License Fee are accrued in any two consecutive Measurement Periods, that constitutes a "persistent service failure" for purposes of Section 9.3 (termination right).
- Confirm that the 18-month post-termination online services period (License Agreement, Section 16.3(d)) includes full service levels (it does, per Quality Agreement, Section 14.2).

---

## Issue 7: Post-Termination Data Export at Uncapped Rates

**Where:**
- License Agreement, Section 16.4: During the 18-month post-termination period, Licensor shall provide "reasonable assistance requested by Licensee to export telemetry data held by Licensor on Licensee's behalf in a commonly used, machine-readable format, **at Licensor's then-current professional services rates**."
- DPA, Section 11.3: Within 90 days after Licensor ceases to provide the Engine Online Services for all Covered Titles, Licensor shall return Personal Data "in accordance with Section 16.4 of the License Agreement."

**Why it matters:**
"Then-current professional services rates" are not defined or capped. If Ridun terminates (or the agreement expires) and needs to migrate telemetry data for live titles to a new provider, Glaikoux could quote rates that make the transition economically painful. This gives Glaikoux post-termination leverage. The DPA return obligation (Section 11.3) is also channeled through Section 16.4, so the same uncapped rates apply to the return of Personal Data.

**Recommended fix:**
Amend Section 16.4 to cap transition assistance at a defined rate (e.g., not to exceed $[X] per hour or a fixed project fee) or to provide that the first [X] hours/days of export assistance are included in the existing license fee. Alternatively, specify that export of data in a standard format (e.g., CSV, Parquet) is provided at no charge, with charges applying only to custom transformation or consulting.

---

## Issue 8: NDA Has Expired – Gap in Protection for Ongoing Negotiations

**Where:**
- NDA, Section 9.1: Term of 2 years from July 22, 2024 → expired July 22, 2026.
- NDA, Section 9.2: Confidentiality obligations continue for 3 years post-expiry (until July 22, 2029) for information disclosed *during* the NDA term.
- License Agreement, Section 9.1: "Confidential Information" covers information disclosed "in connection with this Agreement, whether before or after the Effective Date."

**Why it matters:**
The NDA expired on July 22, 2026. The parties are now in active commercial negotiations (Ridun's letter of November 10, 2026 proposes meetings in December 2026 / January 2027 and requests detailed cost and telemetry data from Glaikoux). Information exchanged in those negotiations is protected by the License Agreement's confidentiality clause (Section 9.1), which is broader in some respects (no marking requirement; "reasonable person" standard). However, the NDA contained specific protections that the License Agreement does not replicate, such as the no-reverse-engineering clause (NDA Section 3.6) and the specific definition of "Transaction Information" (NDA Section 1.1). If the negotiations break down and the parties part ways without amending the License Agreement, there is no standalone agreement governing the pre-contractual information exchange beyond the License Agreement's confidentiality clause.

**Recommended fix:**
Before the proposed December/January meeting, confirm in writing (email suffices under License Agreement Section 1.2(f)) that all information exchanged in connection with the Section 6.4 discussions is Confidential Information under Section 9 of the License Agreement. If the discussions are expected to involve technical data or benchmarking that goes beyond the License Agreement's scope, consider a short extension or renewal of the NDA, or a side letter specifically covering the negotiation period.

---

## Issue 9: Defect Reclassification – Licensor Can Downgrade Severity

**Where:**
- Quality Agreement, Section 5.2: "Licensor shall accept the proposed Severity Level unless it reasonably determines... that a different Severity Level applies, in which case Licensor shall notify Licensee of the reclassification and its reasons in writing within the Response Time applicable to the originally proposed Severity Level."
- Quality Agreement, Section 5.3: During a disputed reclassification, "the Severity Level proposed by Licensee applies for Service Level purposes."

**Why it matters:**
The mechanism works in theory: if Licensor downgrades a Severity 1 to Severity 2 and Ridun disputes it, the Severity 1 clock keeps running. But in practice, the Response Time for a Severity 1 is 1 hour (Schedule 1), meaning Licensor must communicate its reclassification within 1 hour of receiving the Defect Report. If Licensor sits on the defect for several hours (within the 5-day Resolution Time) and then reclassifies it as Severity 2, the "Response Time applicable to the originally proposed Severity Level" has already passed, and the reclassification notice is late. The contract does not specify the consequence of a late reclassification notice. Meanwhile, the lower Severity 2 Resolution Time (15 Business Days vs. 5 days) may already be operationally in effect.

**Recommended fix:**
Amend Section 5.2 to provide that if Licensor's reclassification notice is not delivered within the Response Time for the originally proposed Severity Level, the reclassification is ineffective and the originally proposed Severity Level applies. Alternatively, provide that the Resolution Time for the originally proposed level continues to run regardless of reclassification until the dispute is resolved under Section 5.3 or Section 12.

---

## Issue 10: Co-Marketing Fund – Termination Leverage

**Where:**
- Side Letter, Section 9.2: Either party may terminate the fund (Sections 3, 4, and 5) with 90 days' notice before the end of a Fund Year.
- Side Letter, Section 9.2 (second sentence): If Licensor terminates, Licensee may elect to drop splash screen attribution (Sections 6.1 and 6.3) for new titles but must retain credits attribution (Sections 6.2, 6.4, 6.5).
- Side Letter, Section 6.8: If Licensee fails to provide attribution, the Co-Marketing Fund is unavailable for the affected title until corrected.

**Why it matters:**
The $250,000 annual fund is modest, but its termination gives Glaikoux a lever in the ongoing commercial dispute. If Glaikoux signals it will let the fund lapse at the end of the current Fund Year (January 14, 2027) unless the royalty rate is increased, Ridun faces a choice: lose the marketing support or concede on price. The Side Letter does not prevent this tactical use. Additionally, Section 6.8 creates a reverse lever: if Ridun inadvertently omits attribution in a title, the fund is suspended for that title until corrected, which could be used punitively.

**Recommended fix:**
- In the amendment negotiations, seek to make the Co-Marketing Fund non-terminable by Licensor during the Initial Term (or at least for the first two Contract Years), so it cannot be used as bargaining leverage.
- Clarify in Section 6.8 that the fund suspension applies only to the specific title with the omission and only for the period until correction (which the current text does say, but make explicit that it does not affect other titles).

---

## Issue 11: Order of Precedence – Quality Agreement at the Bottom

**Where:**
- License Agreement, Section 18.10: Precedence is (1) DPA, (2) side letters, (3) License Agreement, (4) Quality Agreement.

**Why it matters:**
The Quality Agreement is subordinate to the License Agreement. If there is any tension between the Quality Agreement's service level remedies and the License Agreement's limitation of liability or termination provisions, the License Agreement controls. In practice, the Quality Agreement incorporates the License Agreement's limitation of liability (Quality Agreement, Section 1.3), so this is consistent. However, if Ridun ever seeks to argue that a particular Quality Agreement provision should override a License Agreement provision (e.g., a broader remedy for service failure), the precedence clause works against it.

**Recommended fix:**
This is a lower-priority issue. If renegotiating, consider elevating the Quality Agreement above the License Agreement in the precedence order (at least for matters within its scope), or add a specific provision that "for the avoidance of doubt, the Quality Agreement prevails over the License Agreement with respect to build quality standards, service levels and related remedies."

---

## Issue 12: DPA Sub-processor in Canada – Confirm Transfer Mechanism

**Where:**
- DPA, Annex 3: "Glaikoux Engine Technologies Canada Inc. (Affiliate)" listed as sub-processor for "Tier 2 technical support with limited access to crash data," location: Canada.
- DPA, Section 8.3: "Licensor shall not make any Restricted Transfer of Personal Data to a Sub-processor unless an appropriate safeguard under Data Protection Laws is in place for that transfer."
- DPA, Section 4.6: Processing locations are those in Annex 3; no relocation outside UK/EEA/US without notice.

**Why it matters:**
Canada is outside the UK, EEA, and US. The initial sub-processor list includes a Canadian entity. While Canada benefits from EU adequacy (for PIPEDA-covered organizations) and UK adequacy, the DPA does not expressly confirm that an adequacy decision or other safeguard applies to this specific sub-processor. If the adequacy decision were to be challenged or withdrawn (as happened with the US under Schrems II), the transfer mechanism would need to be updated. The risk is low but non-zero.

**Recommended fix:**
Request written confirmation from Glaikoux that the Canadian sub-processor is covered by an adequacy decision (EU and UK) and that the crash data accessed by that sub-processor does not include special categories or data that falls outside the scope of the adequacy decision. Add this confirmation to Annex 3 or the DPA as an amendment.

---

## Issue 13: No MFN or Price Protection Clause

**Where:**
- License Agreement: No most-favored-nation or price-protection provision.
- Ridun Letter, Section 6.5: Ridun requests "confirmation of whether Glaikoux has given notice of a similar adjustment to its other licensees."

**Why it matters:**
If Glaikoux is offering other licensees a lower royalty rate or a more favorable fee adjustment mechanism, Ridun has no contractual right to claim equivalent terms. In the current dispute, this is relevant: if Glaikoux has not proposed a 50% increase to other licensees, that undercuts its justification. But Ridun has no contractual lever to force disclosure or parity.

**Recommended fix:**
In the amendment negotiations, seek an MFN clause providing that if Glaikoux grants a lower royalty rate or more favorable commercial term to another licensee of substantially similar scale (e.g., annual Net Receipts within 50% of Ridun's), Ridun is entitled to the same term. If Glaikoux resists a full MFN, seek at minimum a right to be informed (without identifying the other licensee) whether a lower rate has been offered to any other licensee in the same Contract Year.

---

## Issue 14: Insurance – No Ongoing Verification Obligation

**Where:**
- License Agreement, Section 14.1: Both parties must maintain CGL ($2M), Tech E&O ($5M), and Cyber ($5M) insurance.
- License Agreement, Section 14.2: Certificates provided "upon written request." 30 days' notice of cancellation or material reduction.
- Term Sheet, Section 19.3(d): Glaikoux was to provide current certificates of insurance before signing.

**Why it matters:**
There is no obligation for Glaikoux to provide certificates proactively or on a regular schedule. If Glaikoux's cyber insurance lapses or is reduced and Ridun does not request a certificate, Ridun would not know until a claim arises. Given the data protection risk allocation (Issue 3), confirming that Glaikoux's $5M cyber policy is in force is important.

**Recommended fix:**
Amend Section 14.2 to require each party to deliver certificates of insurance annually (or upon renewal) without waiting for a request. Add a provision that a material reduction in coverage (e.g., below the minimum limits) constitutes a material breach of the License Agreement, giving Ridun a termination right under Section 15.3(a).

---

## Issue 15: Licensee Content Warranty – Broad Indemnity to Licensor

**Where:**
- License Agreement, Section 11.4(b): "Covered Titles and Licensee Content will not infringe or misappropriate any third party's Intellectual Property Rights, **except to the extent caused by the Licensed Engine**."
- License Agreement, Section 12.4: Licensee indemnifies Licensor against Title IP Claims.

**Why it matters:**
The warranty in Section 11.4(b) is a representation that Ridun's content is clean, with a carve-out only for infringement "caused by the Licensed Engine." In practice, if a third party alleges that a Covered Title infringes its IP, the question of whether the Licensed Engine "caused" the infringement can be fact-intensive. For example, if the engine's rendering pipeline produces output that resembles a copyrighted work, or if the engine's networking code is substantially similar to a competitor's, the "caused by" analysis could go either way. Section 12.2(b) excludes from Licensor's indemnity claims arising from "combination" where the claim "would not have arisen but for the combination" – this is a narrow exclusion that may not protect Ridun in all combination scenarios.

**Recommended fix:**
This is a standard allocation and hard to change retroactively. However, in the amendment negotiations, seek to clarify Section 12.2(b) to provide that the combination exclusion applies only where the infringing element is wholly attributable to Licensee Content and would not have been triggered by the Licensed Engine's standard operation. Alternatively, add a provision that in any Title IP Claim where the Licensed Engine's contribution is disputed, the parties shall cooperate in a good-faith technical analysis before allocating defense responsibility.

---

## Practical Next Steps

1. **Immediately:** Calendar the non-renewal notice window (July 19 – August 17, 2027) for the auto-renewal under Section 15.2.
2. **Before the December/January meeting:** Confirm in writing that negotiation communications are protected under Section 9 of the License Agreement (see Issue 8). Request certificates of insurance from Glaikoux (see Issue 14).
3. **In the amendment negotiations:** Prioritize Issues 1 (exclusivity), 2 (fee adjustment), and 3 (data protection) as the most material. Package Issues 5, 6, 7, and 10 as secondary asks.
4. **Internally:** Confirm with Ridun's development teams whether any non-Stormbound titles or non-console titles are in development that would be affected by the broad "Covered Titles" definition (Issue 1).
5. **Ongoing:** Monitor the royalty dispute. Ridun's position in the November 10 letter is contractually sound – Section 6.4 provides that a rejected adjustment means the existing rate continues. Ensure that all Royalty Reports through Q1 2027 are prepared at 6% and that any Glaikoux invoice at 9% is promptly disputed under Section 6.6.