# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Traipol Bulk Carriers Corp. / Zisin Maritime Systems, Inc. — Review of Software License Agreement and Related Documents

---

## ISSUE 1 (CRITICAL): Termination Notice Likely Outside the 45-Day Window

**Where:** Service Level Schedule, Section 5.2(c); Notice Letter, paragraphs 1.2 and 3.1

**The problem.** Section 5.2(c) of the Service Level Schedule provides that Traipol "shall give the notice within forty-five (45) days after the date of the Monthly Service Report that records the third Severity 1 Incident in the relevant rolling six (6) month period (the 'triggering Monthly Service Report')." It further states: "If Licensee does not give notice by the end of the period of 45 days after the date of the triggering Monthly Service Report, Licensee's right to terminate under this Section 5.2 lapses in respect of that Chronic Service Failure."

The February Report is dated **27 February 2026** (Notice Letter, paragraph 2.1). It records all three Severity 1 Incidents (14 November 2025, 22 December 2025, and 11 February 2026). The 45-day deadline therefore fell on **13 April 2026** (27 February + 45 days; 2026 is not a leap year). Traipol's termination notice is dated **14 May 2026** — **31 days after the deadline**.

**Why it matters.** Zisin will almost certainly argue that Traipol's right to terminate for Chronic Service Failure under Section 11.4 of the Agreement and Section 5.2 of the Service Level Schedule has lapsed. If successful, the termination notice is ineffective, the Agreement continues, and Traipol remains bound (including to pay quarterly instalments in advance under Section 4.1).

**Recommended fix.**

- **Immediate:** Assess whether Traipol can terminate on an alternative ground. Section 11.3(a) of the Agreement permits termination for material breach with a 30-day cure period. Three Severity 1 Incidents in six months — including a Release deployed in breach of Quality Agreement Section 7.2 (no known Severity 1/2 defects) and a failure to display a warning when the weather feed went stale (breach of Quality Agreement Section 5.2(a)) — are a strong basis for a material breach claim. If we re-issue the notice under Section 11.3(a) with a 30-day cure period, we preserve the termination right. The cure period would run from receipt of the re-issued notice.
- **Alternative argument (weaker):** Each successive Monthly Service Report that shows three or more Severity 1 Incidents in the rolling six-month window could be argued to be a new "triggering" report, restarting the 45-day clock. The March report (due ~27 March 2026) and April report (due ~29 April 2026) would each show the same three incidents. If the April report is the triggering report, the deadline would be ~13 June 2026, and the 14 May notice would be in time. However, the use of the definite article "the triggering Monthly Service Report" in Section 5.2(c) suggests the *first* report to record the third incident. This argument is a fallback, not a primary position.
- **Practical:** Before re-issuing, confirm whether Zisin has already acknowledged the termination or raised the time-bar. If Zisin is treating the notice as valid (e.g., by engaging on transition planning), there may be an argument of waiver or estoppel, though this is fact-dependent and untested in the documents.

---

## ISSUE 2 (CRITICAL): Liability Cap May No Longer Exclude Security Breaches

**Where:** Agreement Section 10.3(b); Amendment No. 1, Sections 2.1–2.2 and Annex 1 (conformed text of Section 7.3)

**The problem.** Section 10.3(b) of the Agreement excludes "a Party's breach of Section 7 (Data Protection and Security)" from both the indirect-loss exclusion (Section 10.1) and the liability cap (Section 10.2). Originally, Section 7.3 contained detailed, self-contained security obligations (encryption, segregation, pen testing, SOC 2, 48-hour incident notification, cost-bearing, audit rights).

Amendment No. 1, Section 2.1, **deleted Section 7.3 in its entirety**. Section 2.2 replaced it with: "Licensor's information-security and data-protection obligations… are set out in the Quality Agreement, which shall be the exclusive statement of those obligations."

The Quality Agreement sits at the **bottom** of the order of precedence in Agreement Section 1.3 (Amendments > Agreement > Service Level Schedule > Quality Agreement). A breach of Quality Agreement Section 9 is, on its face, a breach of the Quality Agreement — not a breach of "Section 7" of the Agreement.

**Why it matters.** If Zisin suffers a data breach or security failure, Traipol's recovery may be capped at the Section 10.2 limit (fees paid or payable in the preceding 12 months, i.e., approximately USD 1.84 million) rather than being uncapped. For a maritime software provider holding charter party terms, crew data, and voyage particulars, a security breach could cause losses well above that cap. The insurance in Section 13.1 (USD 5M cyber liability) is only as good as Zisin's ability to pay, which is where the cap becomes the real constraint.

**Recommended fix.**

- Seek a clarifying amendment (or a side letter) confirming that a breach of Quality Agreement Section 9 constitutes a breach of "Section 7" of the Agreement for the purposes of Section 10.3(b), so the uncapped-liability protection is preserved.
- If Zisin resists, at minimum seek to add Quality Agreement Section 9 expressly to the list in Section 10.3.
- In the interim, ensure that any claim arising from a security incident is framed as a breach of Section 7.3 of the Agreement (as amended) *and* of Quality Agreement Section 9, to preserve the argument.

---

## ISSUE 3 (HIGH): Overly Broad Licensee Indemnity in Favour of Zisin

**Where:** Agreement Section 9.2

**The problem.** Section 9.2 requires Traipol to indemnify Zisin against "any claim, suit or proceeding brought by a third party arising out of or relating to Licensee's operation of any Vessel **using** the Licensed Software or any Routing Outputs." The scope is not limited to claims *caused by* the software or Routing Outputs. It covers any claim where the vessel was "using" the software at the time — including claims where the software played no causal role.

The section expressly lists as covered: "any claim by cargo interests, charterers, crew members, port and harbour authorities, salvors, other vessel owners or operators, or any governmental or regulatory authority."

**Why it matters.** In a dry-bulk operation, charterers routinely make performance claims (off-hire, short working days, consumption overage). If a charterer brings a claim against Zisin (unlikely but possible if Zisin is named as a party or if the claim is framed as arising from the routing advice), Traipol would have to defend and indemnify Zisin even if the Routing Outputs were not the cause. More realistically, if a cargo claim or P&I claim names Zisin as a party (e.g., for negligent advice), Traipol's indemnity kicks in. The breadth of "arising out of or relating to" is a significant exposure.

**Recommended fix.**

- Negotiate a limitation: the indemnity should apply only to claims to the extent the Licensed Software or Routing Outputs **caused or contributed to** the loss. A causation qualifier would be standard.
- Alternatively, cap Traipol's indemnity obligation at the Section 10.2 limit (currently it is excluded from the cap by Section 10.3(a), which covers "a Party's obligations under Section 9").
- In the current termination context, this issue is less urgent (the indemnity survives termination under Section 11.8, but the scope of future claims narrows as the relationship ends). However, it remains relevant for the Transition Period and for any claims arising from Incidents 1–3.

---

## ISSUE 4 (HIGH): One-Sided Assignment Right

**Where:** Agreement Sections 14.1 and 14.2

**The problem.** Section 14.1 requires Traipol to obtain Zisin's consent to assign (consent not to be unreasonably withheld). Section 14.2 permits Zisin to assign "to any person on written notice and without the consent of Licensee." There is no restriction on who Zisin can assign to — a competitor, a less-capable provider, or an entity in financial distress.

**Why it matters.** If Zisin is acquired by or assigns to a party that Traipol does not want as its software provider (e.g., a direct competitor of Traipol's charterers, or a company with a weaker security posture), Traipol has no veto. The parent guaranty (Section 11.1) requires Traipol's consent for the *Guarantor* to assign, but that doesn't help if the Licensor assigns to a new entity that isn't covered by the existing guaranty.

**Recommended fix.**

- In any renegotiation or as a condition of waiving the time-bar on the termination notice, seek to amend Section 14.2 to require Traipol's consent (not to be unreasonably withheld) for any assignment by Zisin, or at minimum to require that the assignee assumes the obligations and that the parent guaranty continues to cover the assignee.
- If the termination is successful, this issue becomes moot.

---

## ISSUE 5 (MEDIUM): No Downward Fee Adjustment

**Where:** Agreement Section 4.8; Side Letter Section 5.4

**The problem.** Section 4.8 permits Zisin to increase the Annual License Fee by up to the lower of 3% and CPI-U from Contract Year 3. There is no corresponding right for Traipol to seek a reduction if its fleet shrinks. Side Letter Section 5.4 confirms: "The Annual License Fee is not reduced by reason of the Fleet Count falling below thirty-six (36) in any Measurement Month."

**Why it matters.** If Traipol sells vessels or its fleet strategy changes, it continues to pay the full USD 1.84M for up to 36 vessels whether it has 36 or 12. The fee is fixed for two years and then only goes up.

**Recommended fix.**

- If the relationship continues (e.g., if the termination fails due to Issue 1), negotiate a right to reduce the Annual License Fee if the Fleet Count falls below a threshold (e.g., 24 vessels) for more than two consecutive Measurement Months.
- If the termination succeeds, this is moot.

---

## ISSUE 6 (MEDIUM): Vessels in Drydock Continue to Count in Fleet Count

**Where:** Side Letter Section 2.2(c)

**The problem.** "A Vessel temporarily out of service for drydocking, repairs, lay-up or similar reasons remains in the Fleet Count unless Licensee removes it under Section 2.4 of the Agreement."

**Why it matters.** Dry-bulk vessels require regular drydocking (intermediate surveys every ~2.5 years, special surveys every ~5 years). If Traipol's fleet exceeds 36 and several vessels are simultaneously in drydock, Traipol pays Expansion Fees for vessels that are not generating Routing Outputs. For a fleet of, say, 45 vessels with 5 in drydock, that is 5 × USD 46,000/12 ≈ USD 19,167 per month in fees for idle vessels.

**Recommended fix.**

- If the relationship continues, negotiate an exclusion: vessels in drydock for more than 30 consecutive days should not count in the Fleet Count (or should count at a reduced rate).
- Note that Traipol can remove a vessel under Section 2.4 at any time (Side Letter Section 7.1), but re-adding it later may trigger a new activation fee (Side Letter Section 3.5, subject to the 12-month re-add exception).

---

## ISSUE 7 (MEDIUM): Parent Guaranty — English Law and Same Cap

**Where:** Parent Guaranty Sections 2.5 and 8.1–8.2

**The problem.** Two distinct issues:

(a) **Same cap.** Section 2.5: "The Guarantor may rely on any limitation or exclusion of liability in the License Agreement on which the Licensor is entitled to rely." The guaranty provides credit support (Zisin Holdings plc is a London-listed parent) but does not increase the quantum of recovery above the Section 10.2 cap.

(b) **Different jurisdiction.** Section 8.1: English law. Section 8.2: exclusive jurisdiction of the courts of England. The Agreement is governed by New York law with exclusive New York jurisdiction (Agreement Sections 15.1–15.2). Enforcing the guaranty requires a separate proceeding in England.

**Why it matters.** If Zisin Maritime Systems (the Delaware subsidiary) is judgment-proof or insolvent, Traipol must pursue Zisin Holdings plc in England. The different governing law and jurisdiction add cost, delay, and complexity. The cap means the guaranty is only useful if Zisin Maritime Systems cannot pay — it doesn't give Traipol access to more money.

**Recommended fix.**

- If the termination succeeds and Zisin disputes the refund or transition obligations, prepare to issue a Demand under the Guaranty (form in Schedule to the Guaranty) in parallel with any New York proceedings. The Demand can be made without first proceeding against Zisin Maritime Systems (Guaranty Section 3.4), subject only to the proviso that Traipol has given Zisin Maritime Systems any notice the Agreement requires and any cure period has expired.
- For the Transition Period obligations (data return, continued service), the guaranty covers non-monetary obligations (Guaranty Section 2.3). If Zisin fails to provide transition assistance, Traipol can Demand performance or damages from Zisin Holdings plc.

---

## ISSUE 8 (MEDIUM): No Remedy for Late Activation

**Where:** Agreement Section 2.4; Side Letter Section 4.2

**The problem.** Section 2.4 requires Zisin to activate the software for an added vessel within 10 Business Days. Side Letter Section 4.2 extends this to 20 Business Days where more than 5 vessels are notified in a month. There is no service credit, penalty, or termination right if Zisin misses the deadline.

**Why it matters.** If Traipol takes a vessel on time charter and Zisin takes 3 weeks to activate, the vessel is operating without the platform during that period. There is no contractual remedy short of arguing material breach (which would be hard for a single late activation).

**Recommended fix.**

- If the relationship continues, add a service credit for late activation (e.g., 1% of the monthly per-vessel fee for each 5 Business Days of delay beyond the activation deadline).
- Low priority given the termination context.

---

## ISSUE 9 (MEDIUM): Side Letter Not Expressly in the Order of Precedence

**Where:** Agreement Section 1.3; Side Letter Section 8.5

**The problem.** Section 1.3 sets the order: Amendments > Agreement > Service Level Schedule > Quality Agreement. The Side Letter is not mentioned. Side Letter Section 8.5 states it "does not amend Section 2.4 of the Agreement" but "records the written agreement on fees that Section 2.4 contemplates." Its legal character is therefore that of a contractually agreed term under Section 2.4, not an "Amendment" under Section 16.6.

If a conflict arises between the Side Letter and, say, the Service Level Schedule (e.g., on what constitutes a "fee" for service credit calculations), the precedence is unclear.

**Why it matters.** Service credits under the Service Level Schedule are calculated as a percentage of "the monthly fee, being one-twelfth (1/12) of the Annual License Fee then in effect" (Service Level Schedule Section 5.1(b)). It is unclear whether "Annual License Fee" includes Expansion Fees under the Side Letter. If the fleet is at 50 vessels, the effective monthly cost is significantly higher than USD 1.84M/12, and service credits should arguably reflect that.

**Recommended fix.**

- Seek clarification that service credits are calculated by reference to the total fees payable (Annual License Fee + Expansion Fees + activation fees) for the relevant period, not just the base Annual License Fee.
- In the termination context, this affects the calculation of any unapplied service credits Traipol is entitled to (Notice Letter, paragraph 6.3).

---

## ISSUE 10 (LOW): Data Deletion Timing During Transition Period

**Where:** Agreement Section 11.6(e); Notice Letter, paragraph 5.4

**The problem.** Section 11.6(e) provides for deletion "following Licensee's written confirmation that it has received the Vessel Data, or ninety (90) days after the effective date of termination or expiry **if earlier**." Termination takes effect 13 June 2026. Ninety days later is 11 September 2026. The requested Transition Period ends 11 October 2026. There is a **30-day gap** in which the auto-deletion trigger could fire while Zisin is still providing the software and generating new Vessel Data.

**Why it matters.** If Zisin relies on the "if earlier" language and deletes data on 11 September, it would be deleting data while still operating the platform for Traipol's vessels. This would be a breach of the Transition Period obligations and could destroy data Traipol needs.

**Recommended fix.**

- Traipol has already flagged this in the Notice Letter (paragraph 5.4), requesting confirmation that deletion will not occur until after Traipol confirms receipt of the final extract. **Ensure Zisin confirms in writing.** If Zisin does not confirm, treat any premature deletion as a material breach and a claim for damages (uncapped if framed as a Section 7 breach — see Issue 2).
- The final extract is requested within 30 days after the end of the Transition Period (Notice Letter, paragraph 5.1(b)), i.e., by ~10 November 2026. Deletion should follow confirmation of that extract.

---

## ISSUE 11 (LOW): Late Delivery of Emissions Reporting Enhancements

**Where:** Amendment No. 1, Section 4.3 and Annex 2; Notice Letter, paragraph 7.2

**The problem.** Amendment No. 1, Section 4.3 required EU ETS (maritime) reporting and verifier export (Sections 4.2(a) and 4.2(d)) by **31 March 2026**. The Notice Letter (paragraph 7.2) records that Zisin delivered these on **6 April 2026** — six days late.

**Why it matters.** Traipol needs these reports for its 2026 EU ETS compliance submissions. A six-day delay may not have caused a missed deadline (EU ETS maritime reporting deadlines are typically at year-end or quarterly), but it is a breach of the Amendment and supports a finding of Zisin's broader pattern of non-performance. It also strengthens a material breach argument under Section 11.3(a) if the Chronic Service Failure termination is held time-barred (Issue 1).

**Recommended fix.**

- Record the late delivery in correspondence to Zisin. It is a discrete breach that does not require the 45-day window.
- If Traipol re-issues the termination under Section 11.3(a), include this as part of the pattern of material breaches.

---

## ISSUE 12 (LOW): NDA Evaluation Data — Confirm Zisin Did Not Use Traipol's Data to Improve Models for Other Customers

**Where:** NDA Section 5.2(c); Agreement Section 7.1

**The problem.** NDA Section 5.2(c) prohibits Zisin from using Evaluation Data to "calibrate, train or improve any model, algorithm or product other than for the Evaluation." The NDA expires on 10 March 2027 (two years from 10 March 2025). During the Agreement term, Section 7.1(b) permitted Zisin to use Vessel Data to "calibrate the vessel performance models applied to the Covered Vessels." The line between permissible calibration (for Traipol's vessels) and impermissible model improvement (benefiting other customers) is not always clear.

**Why it matters.** If Zisin used Traipol's noon-report data, sea-trial data, or voyage performance data during the evaluation or the Agreement term to improve the accuracy of its models for other shipowners, that would be a breach of the NDA (for the evaluation phase) and potentially of the Agreement (for the operational phase, under Section 7.1's prohibition on using Vessel Data "for its own commercial purposes").

**Recommended fix.**

- In the transition planning, request from Zisin a written confirmation that no model improvements derived from Traipol's Evaluation Data or Vessel Data have been deployed for the benefit of other customers.
- The NDA survives until March 2027 and its confidentiality obligations for Evaluation Data survive indefinitely (NDA Section 9.2). Preserve the right to investigate if there is any indication of misuse.

---

## ISSUE 13 (LOW): Publicity — Opt-Out Was Required Affirmative Action

**Where:** Agreement Section 16.11; Notice Letter, paragraph 8.4

**The problem.** Section 16.11 permits Zisin to identify Traipol as a customer "unless Licensee objects in writing." The default was inclusion; Traipol had to affirmatively object. Traipol has now objected in the termination notice (paragraph 8.4), effective from the Termination Date.

**Why it matters.** Between go-live and the Termination Date, Zisin may have listed Traipol in customer lists, case studies, or marketing materials. If Zisin is a public company (its parent, Zisin Holdings plc, is listed in London), this could have had commercial implications for Traipol (e.g., signalling to the market that Traipol uses a particular vendor, or being used in a competitive context).

**Recommended fix.**

- Confirm in writing (as done in paragraph 8.4) that Zisin removes Traipol's name from all materials by the Termination Date.
- If Zisin has already used Traipol's name in marketing, assess whether this constitutes a breach of Section 16.11 (it would not, if Traipol had not objected before the go-live) or of the NDA Section 3.7 (which prohibits disclosing the fact of discussions without consent — though the NDA's non-disclosure obligation would have been superseded by the Agreement's publicity clause once the Agreement was signed).
- Low priority; the objection is now made.

---

## ISSUE 14 (CONTEXT): Office Lease Commitment

**Where:** Office Lease, Section 1.1 (Term: 1 August 2025 to 31 July 2035)

**The problem (contextual, not a defect in the Zisin documents).** Traipol has a 10-year lease for its fleet operations centre at 140 Broadway, with rent commencing 1 November 2025 and a renewal option to 2040. The Permitted Use expressly includes "a fleet operations centre staffed on a continuous basis." The lease includes provisions for 24/7 access, supplemental HVAC, UPS, and emergency generator connection (Sections 3.2, 7.4, 8.4) — all tailored to the operations centre function.

**Why it matters.** The Zisin platform is used from this operations centre. If Traipol transitions to a replacement platform, the lease continues regardless. The lease is not at risk from the Zisin termination. However, if Traipol were to consolidate or relocate its operations centre in the future, the lease is a 10-year commitment with a holdover penalty of 125–150% of rent (Section 20.2).

**Recommended fix.** None required in the Zisin matter. Flag to the client that the lease is independent of the software relationship and continues unaffected.

---

## SUMMARY OF RECOMMENDED ACTIONS (IN PRIORITY ORDER)

| Priority | Action | Deadline / Timing |
|---|---|---|
| 1 | Assess whether to re-issue termination under Section 11.3(a) (material breach) to cure the time-bar problem in Issue 1 | Immediately — before Zisin raises the time-bar |
| 2 | Request written confirmation from Zisin that it accepts the termination notice and the Transition Period terms | With Zisin's acknowledgment (requested by 20 May 2026 per Notice Letter paragraph 10.1) |
| 3 | Seek confirmation on data deletion timing (Issue 10) | With Zisin's response to the termination notice |
| 4 | If relationship continues (termination fails): seek amendment to preserve uncapped liability for security breaches (Issue 2) and to fix the assignment clause (Issue 4) | Before responding to Zisin's counter |
| 5 | Calculate and demand unapplied service credits for Incidents 1–3, using the total fee base (Issue 9) | With next Monthly Service Report |
| 6 | Record the late delivery of Emissions Reporting Enhancements (Issue 11) in correspondence | Immediate |
| 7 | Request Zisin's confirmation re: Evaluation Data / model improvement (Issue 12) | During transition planning |
| 8 | Ensure Zisin maintains insurance through the Transition Period and notifies its insurers (Notice Letter paragraph 9.1) | With next Monthly Service Report |

---

*Documents reviewed: Software License Agreement (9 pp.); Side Letter on Fleet Expansion Pricing (4 pp.); Data and Software Quality Agreement (6 pp.); Amendment No. 1 (4 pp.); Notice Letter from Traipol to Zisin (5 pp.); Parent Guaranty from Zisin Holdings plc (5 pp.); Service Level Schedule (5 pp.); Office Lease – 140 Broadway (7 pp.); Mutual NDA (5 pp. — read through page 3).*