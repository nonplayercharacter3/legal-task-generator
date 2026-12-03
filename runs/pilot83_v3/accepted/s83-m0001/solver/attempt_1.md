# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Traipol Bulk Carriers Corp. / Zisin Maritime Systems, Inc. – Review of Contract Documents and Identification of Issues

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **twelve issues** of varying severity. The most critical is that **Traipol's termination notice for Chronic Service Failure appears to be time-barred** under the Service Level Schedule. A second major issue is that **Amendment No. 1 may have inadvertently removed uncapped liability protection for data-security breaches** by relocating the operative security obligations to the Quality Agreement without conforming the Agreement's liability exclusions. The remaining issues concern risk allocation, structural gaps, and practical matters that should be addressed in our response to Zisin.

---

## Issue 1 – Termination Notice Likely Time-Barred (CRITICAL)

**Where:** Service Level Schedule, §5.2(c); Notice Letter, ¶¶1.1–1.2, 2.1, 3.1

**The problem.** Section 5.2(c) of the Service Level Schedule provides:

> "Licensee shall give the notice within forty-five (45) days after the date of the Monthly Service Report that records the third Severity 1 Incident in the relevant rolling six (6) month period (the 'triggering Monthly Service Report'). If Licensee does not give notice by the end of the period of 45 days after the date of the triggering Monthly Service Report, Licensee's right to terminate under this Section 5.2 **lapses** in respect of that Chronic Service Failure."

The triggering Monthly Service Report is the February Report, **dated 27 February 2026** (Notice Letter ¶2.1). Forty-five days after 27 February 2026 is **13 April 2026**. The termination notice was sent on **14 May 2026** – 31 days after the deadline.

The word "lapses" is unambiguous. The right to terminate for *this* Chronic Service Failure (the three Severity 1 Incidents of 14 November 2025, 22 December 2025 and 11 February 2026) has been extinguished.

**Why it matters.** Zisin will almost certainly challenge the termination on this ground. If the challenge succeeds, the Agreement continues in force, Traipol remains bound by the 5-year Initial Term (with automatic renewals), and the transition arrangements in the Notice Letter have no contractual basis.

**Recommended fix.**

- **Short term:** Do not assume the termination is effective. Prepare an alternative position. The strongest fallback is **termination for material breach under Agreement §11.3(a)**. The pattern of three Severity 1 Incidents in six months – including one in which Zisin failed to display a warning when its weather feed went stale (Incident 2, which Zisin's own monitoring should have detected under SLS §2.3) and one in which a defective Release corrupted models and was only rolled back after Traipol escalated (Incident 3) – constitutes a material breach of the service-level and quality obligations. Because the breaches are past events, they are not "capable of remedy" within the meaning of §11.3(a), so no 30-day cure period applies. We should be prepared to re-issue or supplement the Notice Letter on this basis if Zisin objects.
- **Check for a new trigger:** If any further Severity 1 Incidents have been recorded in Monthly Service Reports after the February Report, assess whether a *new* Chronic Service Failure has arisen within a subsequent rolling six-month period. If so, a fresh termination notice within 45 days of that new triggering report would be valid.
- **Negotiating leverage:** Even if the §11.4 termination is technically time-barred, Zisin has acknowledged the incidents in its own reporting and classified them as Severity 1. It faces reputational and commercial risk in contesting the termination aggressively. A negotiated exit on terms similar to those in the Notice Letter is likely achievable.

---

## Issue 2 – Amendment No. 1 May Have Removed Uncapped Liability for Security Breaches (HIGH)

**Where:** Amendment No. 1, §§2.1–2.2 (deleting and replacing Agreement §7.3); Agreement, §10.3(b); Quality Agreement, §9

**The problem.** Originally, Agreement §7.3 contained detailed, operative security obligations (encryption, segregation, pen testing, SOC 2, 48-hour incident notification, cost-bearing, audit rights). Agreement §10.3(b) excludes "a Party's breach of **Section 7** (Data Protection and Security)" from both the indirect-loss exclusion (§10.1) and the liability cap (§10.2). So originally, a breach of §7.3 was **uncapped**.

Amendment No. 1 §2.1 deletes §7.3 in its entirety. Section 2.2 replaces it with:

> "Licensor's information-security and data-protection obligations in respect of the Licensed Software, the Hosting Environment, the Vessel Data and the Personal Data are set out in the Quality Agreement, which shall be the **exclusive statement** of those obligations."

The actual security obligations now live in **Quality Agreement §9**. But §10.3(b) of the Agreement still refers to "breach of Section 7." A court asked whether a breach of Quality Agreement §9 is a "breach of Section 7" of the Agreement faces a genuine ambiguity:

- *For Traipol:* §7.3 (as amended) incorporates the Quality Agreement by reference, so the Quality Agreement §9 obligations are, in substance, part of Section 7.
- *For Zisin:* Section 7.3 (as amended) contains no operative covenant – it is a pointer. The covenants are in a separate document (the Quality Agreement) with its own contractual framework. A "breach of Section 7" means a breach of a covenant actually contained in Section 7 of the Agreement, not a covenant in another document that Section 7 references.

If Zisin's argument prevails, a data-security breach (e.g., a ransomware attack on the Hosting Environment exposing Vessel Data) would be **subject to the ~USD 1.84M cap** in §10.2 rather than being uncapped.

**Why it matters.** The entire purpose of the parent guaranty and the insurance requirements is to back up Zisin's financial obligations. If the most serious category of breach (data security) is now capped, the practical value of both the guaranty and the insurance is significantly reduced. For a shipping company whose Vessel Data includes charter party terms, cargo particulars and crew data, a security breach could generate regulatory fines, notification costs and third-party claims well in excess of USD 1.84M.

**Recommended fix.**

- Seek a **confirming amendment** (or side letter) from Zisin stating that, for the purposes of §10.3(b), a breach of Quality Agreement §9 constitutes a "breach of Section 7" of the Agreement. This should be a low-friction ask given that Zisin drafted the Amendment.
- In the interim, the Notice Letter (¶5.6) already asserts that "Licensor's obligations under Section 7 of the Agreement, Section 9 of the Quality Agreement and Section 12 of the Agreement continue" until deletion is certified. If Zisin accepts the Notice Letter's terms, this provides at least partial contractual confirmation of the intended reading.
- Flag the issue internally: if Traipol later wishes to make a claim for a security breach, the first step will be to argue that the uncapped exclusion applies. We should be prepared for Zisin to contest this.

---

## Issue 3 – Quality Agreement Does Not Survive Termination (HIGH)

**Where:** Quality Agreement, §14.1; Agreement, §§11.6(e), 11.7, 11.8

**The problem.** Quality Agreement §14.1 provides:

> "It terminates automatically on the termination or expiry of the Agreement. **Sections 13 and 14 survive termination.**"

Section 13 is Records and Retention. Section 14 is Term and General. **Section 9 (Information Security and Data Protection) does not survive.**

Agreement §11.6(e) provides that, after Traipol confirms receipt of the Vessel Data (or 90 days after termination, if earlier), Zisin shall "securely delete all Vessel Data and Personal Data." During the gap between the Termination Date and the deletion certification, Zisin still holds the data. But once the Quality Agreement has terminated (which it does automatically on the Termination Date, subject to §11.7), the security protections in Quality Agreement §9 – encryption, access controls, segregation, audit rights – have no contractual force.

Agreement §11.7 (Transition Assistance) provides that the Quality Agreement continues during the Transition Period (because §14.1 says it continues "for the Term of the Agreement, **including any period of continued provision under Section 11.7**"). So during the 120-day Transition Period requested in the Notice Letter, the Quality Agreement is alive. But after the Transition Period ends, if deletion has not yet been certified (e.g., because the final Vessel Data extract is still being prepared under Notice Letter ¶5.1(b), which is due 30 days *after* the end of the Transition Period), there is a window in which Zisin holds Vessel Data with no contractual security obligations.

**Why it matters.** Vessel Data includes charter party terms, cargo information, crew data and commercial fixture information. A security breach during the post-transition, pre-deletion window would leave Traipol without the contractual remedies in Quality Agreement §9 (cost-bearing, audit, CAPA) and, potentially, without the uncapped liability protection (see Issue 2).

**Recommended fix.**

- The Notice Letter (¶5.6) addresses this by stating that security and confidentiality obligations continue until deletion is certified. We should ensure Zisin **expressly agrees** to this in its response. If Zisin resists, seek a short amendment to Quality Agreement §14.1 to provide that Section 9 survives until deletion is certified under Agreement §11.6(e).
- As a practical matter, confirm that the initial Vessel Data extract (due 12 June 2026 under Notice Letter ¶5.1(a)) is complete and that Traipol has no operational need for Zisin to retain data after the Transition Period. The sooner deletion is certified, the shorter the gap.

---

## Issue 4 – Traipol's Indemnity to Zisin Is Unconditional (HIGH)

**Where:** Agreement, §9.2; §5.5; §8.5

**The problem.** Section 9.2 requires Traipol to indemnify Zisin against **any** third-party claim "arising out of or relating to Licensee's operation of any Vessel using the Licensed Software or any Routing Outputs." This includes claims by "cargo interests, charterers, crew members, port and harbour authorities, salvors, other vessel owners or operators, or any governmental or regulatory authority."

The indemnity is **not qualified** by fault or by Zisin's own breach. So if a Routing Output is materially inaccurate because of a software defect (as happened in Incident 3), and that inaccuracy contributes to a charter party dispute or a maritime claim, Traipol must still defend and indemnify Zisin. Section 5.5 (Navigational Responsibility) and Section 8.5 (Disclaimer) reinforce this: the master retains "sole responsibility for safe navigation," and Zisin does not warrant any particular voyage result.

Traipol's only recourse is a separate claim against Zisin for breach of warranty (§8.2(a)) or service-level failure – subject to the liability cap (see Issue 2) and the exclusion of indirect losses (§10.1).

**Why it matters.** For a dry-bulk operator, the most likely third-party claims are charter party performance disputes (warranted speed and consumption) and cargo claims. If the software's Charter Party Compliance module produces inaccurate analyses that Traipol relies on in a performance claim, and the claim fails, the charterer could sue Traipol – and Traipol would have to indemnify Zisin against any resulting claim by the charterer against Zisin (e.g., for negligent misstatement). The Notice Letter (¶2.4(c)) confirms that Incident 3 "compromised the reliability of performance analyses on which we had intended to rely in pending charter party performance discussions with two of our charterers."

**Recommended fix.**

- In any negotiation with Zisin (whether over the termination or otherwise), seek to **qualify §9.2** to exclude claims to the extent caused by Zisin's breach of the Agreement, the Service Level Schedule or the Quality Agreement. A reasonable formulation: "Licensee's obligation under this Section 9.2 shall not extend to any claim to the extent arising from or attributable to a breach by Licensor of its obligations under this Agreement, the Service Level Schedule or the Quality Agreement."
- If Zisin resists (and it likely will, as this was presumably negotiated), at minimum ensure that the **liability cap does not apply** to Zisin's breach of §8.2(a) (the performance warranty), so that Traipol's back-to-back claim against Zisin is uncapped. This ties into Issue 2.
- For the pending charter party discussions, advise the client that it should **not rely on the outputs of the Charter Party Compliance module** for the voyages affected by Incident 3, and should independently verify its performance data before making or defending any claim.

---

## Issue 5 – Liability Cap and Exclusion of Indirect Losses Severely Limit Recovery (MEDIUM-HIGH)

**Where:** Agreement, §§10.1, 10.2

**The problem.** Section 10.1 excludes all indirect, consequential, special and exemplary damages, and specifically "loss of profits, revenue, **hire, freight, charter opportunities** or goodwill." Section 10.2 caps aggregate liability at "fees paid or payable in the 12 months preceding the event giving rise to the claim" – approximately **USD 1,840,000** (plus any Expansion Fees).

The Notice Letter (¶9.2) identifies Traipol's losses as including "the cost of reverting to manual voyage planning and third-party weather services, the additional bunker consumption on affected voyages, and the costs of the charter party performance discussions." Some of these are direct costs (potentially recoverable within the cap). But:

- **Additional bunker consumption** could be argued by Zisin to be a loss of profit/revenue (the vessel burned more fuel than it would have with correct routing, reducing the margin on the voyage). If characterized as a loss of freight margin, it falls within the §10.1 exclusion.
- **Lost charter opportunities** (e.g., if a vessel missed a laycan because of stale weather routing) are expressly excluded.
- **Costs of charter party performance discussions** are likely to be characterized as indirect/consequential.

**Why it matters.** Even if Traipol succeeds on liability, its recovery is likely to be limited to out-of-pocket direct costs (e.g., the price of third-party weather services during Incident 2, the cost of manual planning staff during Incident 1), subject to the USD 1.84M cap. The commercially significant losses (lost time, extra fuel, charter party exposure) are probably unrecoverable.

**Recommended fix.**

- This is a negotiated term and difficult to change retrospectively. However, in the context of the termination negotiation, Traipol can use the **service credits** (which are not the exclusive remedy under §10.4) and the **guaranty** as leverage.
- For the guaranty: because §2.5 of the Guaranty provides that Zisin Holdings "may rely on any limitation or exclusion of liability in the License Agreement on which the Licensor is entitled to rely," the guarantor's exposure is also capped. The practical value of the guaranty is therefore limited to the same USD 1.84M (plus uncapped items under §10.3, if they apply – see Issue 2).
- Advise the client realistically: the financial recovery from the three incidents will be modest. The primary value of the termination is **strategic** (removing a underperforming vendor, transitioning to a replacement platform) rather than **financial**.

---

## Issue 6 – One-Sided Assignment Right (MEDIUM)

**Where:** Agreement, §§14.1, 14.2

**The problem.** Section 14.1 requires Traipol to obtain Zisin's consent to assign (consent not to be unreasonably withheld). Section 14.2 permits Zisin to assign "in whole or in part, to any person on written notice and **without the consent of Licensee**."

**Why it matters.** If Zisin Maritime Systems is acquired, restructured or sold (it is a subsidiary of the London-listed Zisin Holdings plc), the new owner steps into the Agreement without Traipol's approval. Traipol could find itself dealing with an entity it has not vetted, with different financial strength, different security practices, or different commercial priorities. Given that the parent guaranty is from Zisin Holdings plc, an acquisition of Zisin Holdings by a third party could change the guarantor's identity and financial position.

**Recommended fix.**

- In any renegotiation or as a condition of continuing the relationship during the Transition Period, seek to amend §14.2 to require Traipol's consent (not to be unreasonably withheld) for any assignment by Zisin, or at minimum to require that any assignee assumes the parent guaranty or provides an equivalent credit support.
- Monitor Zisin Holdings plc's corporate announcements for any change-of-control events.

---

## Issue 7 – Split Governing Law and Jurisdiction for the Guaranty (MEDIUM)

**Where:** Parent Guaranty, §§8.1–8.2; Agreement, §§15.1–15.2

**The problem.** The Agreement is governed by **New York law** with exclusive jurisdiction in **New York County courts**. The Guaranty is governed by **English law** with exclusive jurisdiction in the **courts of England**.

**Why it matters.** If Traipol needs to enforce both the Agreement (e.g., for a refund of prepaid fees or payment of service credits) and the Guaranty (e.g., if Zisin Maritime Systems is insolvent and cannot pay), it must do so in two different jurisdictions under two different bodies of law. This increases cost, creates timing mismatches, and complicates any attempt to consolidate proceedings. The Guaranty's "no prior recourse" provision (§3.4) helps – Traipol doesn't need to sue Zisin Maritime first – but it still has to bring the guaranty claim in England.

**Recommended fix.**

- This is a structural feature of the Guaranty that is difficult to change now (it would require Zisin Holdings' consent as a deed). However, in practice, if Zisin Maritime Systems is financially sound (as it presumably is during the Transition Period), the Guaranty is a backstop rather than the primary enforcement route. The practical enforcement will be under the Agreement in New York.
- If Zisin Maritime Systems were to become insolvent, we would need to instruct English counsel to enforce the Guaranty in the English courts. Diarize this contingency.
- Note that the Guaranty's "Business Day" definition (§1.1) requires banks to be open in **both** London and New York, which can create minor timing differences for Demands.

---

## Issue 8 – Guaranty Subject to the Liability Cap (MEDIUM)

**Where:** Parent Guaranty, §2.5

**The problem.** Section 2.5 provides:

> "The Guarantor's liability under this Guaranty shall not exceed the liability that the Licensor has... under the License Agreement. The Guarantor **may rely on any limitation or exclusion of liability** in the License Agreement on which the Licensor is entitled to rely."

This means Zisin Holdings plc's exposure under the Guaranty is capped at the same amount as Zisin Maritime Systems' exposure under the Agreement – approximately USD 1.84M (subject to the §10.3 exclusions). The Guaranty does not provide any additional financial security beyond what the Agreement itself provides.

**Why it matters.** The commercial purpose of a parent guaranty is typically to provide Traipol with a creditworthy fallback if the operating subsidiary cannot pay. If the guarantor's liability is capped at the same amount as the subsidiary's, the guaranty only adds value if the subsidiary is **insolvent** (i.e., has no assets to satisfy even a capped judgment). In that scenario, the guaranty is valuable. But if the subsidiary is solvent but simply disputes a claim, the guaranty adds nothing – Traipol's recovery is the same whether it sues the subsidiary or the parent.

**Recommended fix.**

- Accept this as a negotiated term, but be aware of its limitation. The real credit protection is Zisin Holdings plc's listing on the London Stock Exchange (which provides some transparency and regulatory oversight) and the insurance requirements in Agreement §13.1 (USD 5M professional indemnity, USD 5M cyber liability).
- Ensure that the **certificates of insurance** required by §13.2 are current and that the insurers are reputable. The Notice Letter (¶9.1) already requests updated certificates.

---

## Issue 9 – HVAC and Power for 24/7 Operations Centre (MEDIUM – LEASE)

**Where:** Office Lease, §§3.2, 8.1(b), 8.2, 8.3, 8.4

**The problem.** The Permitted Use expressly contemplates "a fleet operations centre staffed on a continuous basis" (§1.1, §3.2). However:

- **HVAC** is provided only "on Business Days from 8:00 a.m. to 6:00 p.m." (§8.1(b)). After-hours HVAC is available "on reasonable advance request, at Landlord's actual cost without mark-up" (§8.2). There is no fixed price or cap on this cost.
- **Electricity** is at Landlord's actual cost plus a **5% administrative charge** (§8.3). For a server room and operations centre running 24/7, this can be significant.
- **Emergency generator** capacity is limited to **75 kW** (§8.4). If the operations centre and server room require more, Traipol needs its own backup power (the UPS permitted under §7.4 helps, but a UPS is not a generator).

**Why it matters.** A fleet operations centre that monitors 36+ vessels 24/7 cannot tolerate HVAC failure or power loss. The "actual cost without mark-up" for after-hours HVAC is open-ended and could become a source of dispute. The 75 kW generator cap may be insufficient if the server room load grows.

**Recommended fix.**

- Request from Landlord a **firm quote** for the after-hours HVAC schedule that the operations centre requires (effectively 24/7/365). Consider whether this should be reflected in a supplemental agreement or a schedule to the Lease.
- Verify with Traipol's facilities team whether 75 kW of emergency generator capacity is sufficient for the operations centre and server room. If not, negotiate an increase under §8.4 or install a supplemental generator/UPS system under §7.4.
- The 5% electricity markup is standard but worth monitoring – if the operations centre's power draw is significant, the annual cost of the markup could be material.

---

## Issue 10 – NDA/Agreement Overlap on Data Use (LOW-MEDIUM)

**Where:** NDA, §§5.2, 9.2; Agreement, §7.1

**The problem.** NDA §5.2(c) provides that Zisin shall not "use Evaluation Data to calibrate, train or improve any model, algorithm or product **other than for the Evaluation**." NDA §9.2 provides that this obligation continues for **as long as the information remains confidential** (because Evaluation Data gets indefinite protection).

Agreement §7.1(b) permits Zisin to use Vessel Data to "calibrate the vessel performance models applied to the Covered Vessels."

The data is substantially the same (noon reports, engine data, voyage particulars), but the legal categories are different: "Evaluation Data" under the NDA vs. "Vessel Data" under the Agreement. The NDA was for the pre-contractual evaluation; the Agreement governs the commercial relationship.

**Why it matters.** In theory, Zisin could argue that data provided during the Evaluation phase (before 1 September 2025) remains "Evaluation Data" subject to the NDA's restriction, while data provided after that date is "Vessel Data" subject to the Agreement's broader permission. In practice, the vessel performance profiles calibrated during the Evaluation would have been carried forward into the commercial deployment. If Zisin used Traipol's Evaluation Data to improve its models (in breach of NDA §5.2(c)), those improvements would be embedded in the Licensed Software used for all customers.

This is unlikely to be a live issue (the NDA expires on 10 March 2027, and the survival for Evaluation Data is indefinite), but it could become relevant if Traipol later discovers that Zisin used the Evaluation Data to benefit other customers.

**Recommended fix.**

- No immediate action required. Note the issue for the file.
- If Traipol ever wishes to make a claim based on misuse of Evaluation Data, the NDA's New York governing law (§12.1) and jurisdiction (§12.2) align with the Agreement, so enforcement would be in the same forum.

---

## Issue 11 – Vessels in Drydock Continue to Count in Fleet Count (LOW-MEDIUM – SIDE LETTER)

**Where:** Side Letter, §2.2(c)

**The problem.** Section 2.2(c) provides:

> "a Vessel temporarily out of service for drydocking, repairs, lay-up or similar reasons **remains in the Fleet Count** unless Licensee removes it under Section 2.4 of the Agreement."

**Why it matters.** For a dry-bulk fleet, vessels undergo regular drydocking (typically every 2–3 years for special surveys, and more frequently for hull cleaning). If Traipol's fleet exceeds 36 vessels and one or more are in drydock, Traipol continues to pay Expansion Fees for them. The cost is not enormous (Tier 1 is ~USD 3,833 per vessel per month), but it is an avoidable cost.

**Recommended fix.**

- Advise the client to **remove vessels from Part 2 of Schedule A** (by notice under Agreement §2.4) when they go into extended drydock or lay-up, and re-add them when they return to service. The Side Letter §7.1 confirms that "No early-removal, cancellation or minimum-term charge applies." Re-adding a vessel within 12 months of removal avoids the activation fee (Side Letter §3.5(b)).
- This is a practical cost-saving measure, not a legal issue.

---

## Issue 12 – Publicity / Customer List Reference (LOW)

**Where:** Agreement, §16.11; Notice Letter, ¶8.4

**The problem.** Section 16.11 permits Zisin to identify Traipol as a customer "after the go-live of the initial Covered Vessels, unless Licensee objects in writing." The Notice Letter (¶8.4) objects "with effect from the Termination Date" (13 June 2026) and requests removal from all customer lists, case studies and marketing materials by that date.

**Why it matters.** The objection is prospective only. If Zisin has already listed Traipol in marketing materials, customer case studies or its website, those references remain permissible until the Termination Date. For a shipping company, being publicly identified as a customer of a voyage-optimization platform is not inherently sensitive, but Traipol may prefer to remove the reference sooner – particularly if the relationship ends on less than amicable terms (three Severity 1 Incidents, a disputed termination).

**Recommended fix.**

- In our response to Zisin, request that Traipol be removed from all customer lists and marketing materials **immediately** upon receipt of the Notice Letter, rather than waiting until the Termination Date. This is a reasonable ask and costs Zisin nothing.
- Check Zisin's website and any public case studies now to identify existing references.

---

## Additional Observations (Not Actionable Issues, but Worth Noting)

| # | Observation | Reference |
|---|---|---|
| A | The side letter is dated 3 November 2025 but applies retroactively to Measurement Months from 1 September 2025 (the Agreement's Effective Date). Any Expansion Vessels activated in September–October 2025 are captured. | Side Letter §11.8 |
| B | The Emissions Reporting Enhancements (EU ETS) were delivered on 6 April 2026, six days after the 31 March 2026 deadline in Amendment No. 1 §4.3. Minor delay; no fee impact. | Amendment No. 1 §4.3; Notice Letter ¶7.2 |
| C | Two of the five Deferred Vessels had not achieved go-live by the 31 March 2026 deadline in Amendment No. 1 §3.3. Traipol has released Zisin from this obligation in the Notice Letter (¶7.1), which is appropriate. | Amendment No. 1 §3.3; Notice Letter ¶7.1 |
| D | The Agreement's order of precedence (§1.3) is: Amendments → Agreement → Service Level Schedule → Quality Agreement. The Side Letter is not mentioned. In practice, the Side Letter is an "amendment" to the fee provisions of §2.4, so it should rank at the top. But if a conflict arose between the Side Letter and the Service Level Schedule (e.g., on reporting), the precedence is unclear. | Agreement §1.3 |
| E | The Guaranty's "License Agreement" definition (§1.1) includes the Service Level Schedule and Quality Agreement "as amended, varied, supplemented or extended from time to time." This means the Guaranty covers obligations under the Side Letter (which supplements the Agreement) without any further amendment. | Guaranty §1.1 |

---

## Recommended Next Steps

1. **Before responding to Zisin:** Confirm internally whether any Severity 1 Incidents have been recorded in Monthly Service Reports after the February Report. If a new Chronic Service Failure has arisen, issue a fresh termination notice within the 45-day window.
2. **Prepare a fallback position** for termination under Agreement §11.3(a) (material breach, irremediable) in case Zisin challenges the §11.4/Chronic Service Failure basis.
3. **In our response to Zisin's expected objection to the termination notice,** do not concede the point. Zisin has acknowledged the incidents in its own reports. The practical resolution is a negotiated exit. Use the material-breach fallback as leverage.
4. **Seek confirming language** from Zisin that Quality Agreement §9 breaches fall within the §10.3(b) uncapped exclusion (Issue 2). This can be packaged as part of the transition agreement.
5. **Diarize** the following dates:
   - 13 June 2026 – Termination Date (if effective)
   - 11 October 2026 – End of requested Transition Period
   - 10 March 2027 – NDA expiry
   - 1 August 2033 – Outside date for Lease renewal option notice (15 months before 31 July 2035)
   - 31 May 2034 – Latest date for Lease renewal option notice (24 months before 31 July 2035)

---

*Prepared from the nine documents in the matter folder. No external sources relied upon.*