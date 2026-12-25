# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Bodux Imaging Systems, Inc. – Zarun Software Ltd License Arrangement: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **twelve issues** ranging from critical (one apparent missed deadline that may have cost Bodux its right to dispute a fee increase) to moderate (structural gaps in insurance and guaranty enforcement). Issues 1–5 require immediate attention.

---

## Issue 1: Apparent Missed Deadline to Dispute the Fee Adjustment Notice

**Where:** License Agreement § 4.4; Bodux Notice Letter § 1.1 and § 1.4 (dated 14 October 2026)

**What:** Section 4.4 provides that Licensee "may dispute a Fee Adjustment Notice only by written notice delivered to Licensor within thirty (30) days after its receipt," and that "[a]ny Fee Adjustment Notice not disputed in accordance with this Section 4.4 shall be deemed accepted and binding on Licensee from the Contract Year stated in it."

Bodux's own Notice Letter states that the Fee Adjustment Notice was **received on 2 September 2026** (§ 1.1). The dispute letter is **dated 14 October 2026** — 42 days after receipt. This is 12 days outside the contractual dispute window.

**Why it matters:** On the face of the contract, the 9% Royalty increase (from US$18,500 to US$20,165 per Covered Scanner, effective 1 March 2027) is now "deemed accepted and binding." At Bodux's forecast volume of ~120 units for the Contract Year beginning 1 March 2027, this costs approximately US$199,800 per year (Notice Letter, Annex A). If the agreement renews for five-year terms under the Side Letter, the compounded cost over a single Renewal Term could approach US$1 million.

**Recommended fix:**

- **Immediately** assess whether there is any argument that the 30-day period had not yet run (e.g., whether "receipt" should be measured differently under § 18.1's deemed-receipt rules, or whether the Fee Adjustment Notice itself was defective in a way that tolls the period). The Notice Letter states the Fee Adjustment Notice was "delivered by courier to our offices" and "sent by email to legalnotices@bodux.com" on 2 September. Under § 18.1, email notice is deemed received "at the time of transmission, provided that the confirmatory copy is dispatched within one (1) Business Day." If Zarun cannot evidence that the confirmatory courier copy was dispatched within one Business Day of the email, there is a potential argument that valid receipt had not occurred by 2 September. This is a narrow argument but worth exploring before conceding the point.
- **In parallel**, continue the commercial negotiation as set out in the Notice Letter. Even if the dispute deadline is missed, Zarun may prefer to resolve commercially rather than litigate a technicality. Frame the senior executive meeting as a pricing discussion, not a formal dispute under § 4.4.
- **Going forward**, implement a calendar-based compliance protocol for all contractual notice deadlines, with escalation to the CLO at T-minus 10 days.

---

## Issue 2: Change of Control – Kestrelline Merger Requires Zarun's Consent

**Where:** License Agreement § 1.1 (definition of "Change of Control"), § 15.2; Bodux Notice Letter § 3.1–3.4

**What:** Section 15.2 provides that a Change of Control of either party "shall be deemed an assignment of this Agreement by that party and shall require the other party's prior written consent." If a Change of Control occurs without consent, "the other party, as the non-consenting party, may terminate this Agreement upon written notice."

The defined term "Change of Control" (§ 1.1) includes clause (b): "any merger, consolidation, amalgamation or similar transaction involving that party after which that party becomes a subsidiary of another entity." The Notice Letter confirms that under the Kestrelline merger, "Bodux [will survive] the merger as a wholly owned subsidiary of Kestrelline" (§ 3.1). This is a Change of Control of Bodux.

The Notice Letter discloses the merger to Zarun "for [its] information" (§ 3.1) but **does not request consent** under § 15.2. Closing is expected in Q1 2027.

**Why it matters:** If the merger closes without Zarun's prior written consent, Zarun has an immediate right to terminate the entire Agreement. Termination would trigger § 12.6, giving Bodux only a 12-month sell-off period for inventory and binding orders, after which all licenses end. Given that LumaRecon is embedded in Bodux's MRI product line, this would be an existential commercial event. Additionally, the Parent Guaranty (Clause 4.1(d)) is not discharged by a change in Licensor's ownership, but if the Agreement is terminated, the scope of guaranteed obligations narrows dramatically.

**Recommended fix:**

- **Before closing**, send Zarun a formal request for consent under § 15.2, accompanied by the representations in Notice Letter § 3.4 (continuing operations, same management, same notice contacts). Offer to execute a consent letter or amendment confirming that the merger does not materially alter the credit or performance profile.
- If Zarun withholds consent, negotiate a side arrangement (e.g., a new guaranty from Kestrelline, or a consent conditioned on specific covenants). Zarun's commercial interest is in continuing to receive Royalties from a going concern; a termination right is more likely a negotiating lever than a genuine intent.
- **Do not close the merger without resolving this.** The HSR waiting period and stockholder approval provide natural time to complete the consent process.

---

## Issue 3: "Critical Defect" Defined Differently in the License Agreement and the Service Level Schedule

**Where:** License Agreement § 1.1; Service Level Schedule § 1.1; License Agreement § 1.3 (order of precedence)

**What:** The two documents define "Critical Defect" differently:

| Source | Definition |
|--------|-----------|
| License Agreement § 1.1 | "any Defect that renders **any** Covered Scanner unable to acquire or display diagnostic images" |
| Service Level Schedule § 1.1 | "a Defect that renders the Licensed Software inoperable **across all** Covered Scanners at **more than one** Customer Site and that Licensor **can reproduce** in its reference environment" |

Under § 1.3, the Service Level Schedule (precedence rank (c)) overrides the body of the Agreement (rank (d)). So for service-level purposes, the SLS definition controls.

**Why it matters:** The SLS definition is dramatically narrower. A defect that takes down a single scanner at a single hospital — the most common real-world scenario — is **not** a Critical Defect under the SLS. It is a Major Defect, which carries:

- Acknowledgment: 4 Support Hours (vs. 30 minutes)
- Initial Response: 1 Business Day (vs. 1 hour)
- Workaround: 5 Business Days (vs. 8 hours)
- Resolution: 10 Business Days (vs. 24 hours)

For a hospital with a single MRI scanner, a 10-Business-Day resolution time means the scanner is offline for two weeks. This has direct patient-care and revenue implications for Bodux's Customers and reputational implications for Bodux.

**Recommended fix:**

- Raise this at the senior executive meeting (Issue 1) or in a separate amendment request. Propose that the SLS definition be conformed to the License Agreement definition, or at minimum that a Defect rendering any single Covered Scanner unable to acquire or display diagnostic images at any Customer Site be treated as Critical for response and workaround purposes (while retaining the broader "across all / more than one site" test only for the resolution time).
- If Zarun resists, negotiate a middle ground: a "Severe Defect" intermediate category with 4-hour acknowledgment and 48-hour resolution for single-site outages.
- Until amended, ensure Bodux's first-line support team is trained to log single-site outages as Critical Defects in the Support Portal (even though Zarun may reclassify under § 4.3), and to escalate under SLS § 6.2 / Appendix 2 if Zarun assigns Major Defect status.

---

## Issue 4: Non-Renewal Window Is Extremely Narrow and Miss-Lock-In Is Five Years

**Where:** Side Letter ¶¶ 2.1, 2.3; License Agreement § 12.2 (superseded)

**What:** The Side Letter replaces the Agreement's one-year auto-renewal (with 90-day notice) with a **five-year** auto-renewal. The Non-Renewal Window is "the thirty (30) day period ending one hundred eighty (180) days before expiry of the then-current term" (¶ 2.1). Side Letter ¶ 2.3 is explicit: "A notice of non-renewal received before or after the Non-Renewal Window does not prevent the renewal."

For the Initial Term (expiring 1 March 2028), the Non-Renewal Window is approximately **4 August 2027 to 2 September 2027** — a 30-day window. If Bodux misses it by even one day, it is locked in for five additional years (to 1 March 2033), and the next opportunity to exit is a further 30-day window in 2032.

**Why it matters:** Combined with Issue 2 (the Kestrelline merger), Bodux's corporate situation will have changed significantly by August 2027. The five-year lock-in limits strategic flexibility (e.g., if Kestrelline wishes to develop its own reconstruction software, the Competing Products restriction in § 2.6 would apply for the duration of the locked-in term plus two years). It also means that any dissatisfaction with service quality, pricing, or Zarun's financial condition cannot be addressed by walking away for up to five years.

**Recommended fix:**

- **Set an internal calendar reminder for 1 July 2027** (one month before the window opens) to initiate the non-renewal decision process. The decision should involve the CLO, CFO, and the head of the Covered Scanner product line.
- If Bodux intends to renew, no action is needed. If it intends to exit, the notice must be drafted, approved, and delivered (by hand courier to London, with email copy per Side Letter ¶ 7.2) so as to be **received** within the window. Given the § 18.1 deemed-receipt rules and the time zone difference, send by courier no later than 29 August 2027 to ensure London receipt by 2 September 2027.
- Consider negotiating an amendment to widen the window (e.g., to 90 days) or to reduce the renewal term from five years to two or three years. This is a reasonable ask in the context of the fee dispute (Issue 1) or the merger consent discussion (Issue 2), where Bodux has leverage to package requests.

---

## Issue 5: Competing Products Restriction Is Overly Broad and Interacts with the Merger

**Where:** License Agreement § 2.6; Side Letter ¶ 2.1 (five-year renewal terms)

**What:** Section 2.6 provides: "During the Term and for two (2) years thereafter, Licensee shall not, and shall cause its Affiliates not to, directly or indirectly, develop, license, acquire or distribute any software that performs image reconstruction, denoising or enhancement for **any medical imaging modality** **anywhere in the world**, other than the Licensed Software."

Key features:
- Covers all modalities (CT, ultrasound, PET, nuclear medicine), not just MRI.
- Global in scope, not limited to the Territory (US/Canada).
- Prohibits "acquire" — meaning Bodux cannot even buy a company that has such software.
- Binds Affiliates.
- Survives for two years post-term.

**Why it matters:** If the Kestrelline merger closes, Kestrelline becomes Bodux's parent and thus an Affiliate. If Kestrelline (or any of its other subsidiaries) develops, licenses, acquires, or distributes image reconstruction or denoising software for any modality, Bodux would be in breach of § 2.6 by virtue of the Affiliate restriction. This is a real risk: Kestrelline is a diagnostics company and may have or acquire adjacent software capabilities.

Furthermore, with five-year renewal terms (Issue 4), the "Term" could extend to 2033 or beyond, meaning the restriction (plus two years) could run to 2035 or later.

**Recommended fix:**

- **Before the merger closes**, conduct a diligence review of Kestrelline's existing and pipeline software products to identify any that could fall within § 2.6. If any exist, negotiate a carve-out or consent as part of the Change of Control consent process (Issue 2).
- Seek to amend § 2.6 to: (a) limit it to the Territory; (b) limit it to MRI (or at minimum to the modality of the Covered Scanners); (c) remove "acquire" or limit it to acquisitions that are competitive in the Territory; and (d) exclude software held by the Acquiring entity prior to the Change of Control.
- If Zarun refuses to narrow the clause, ensure the Kestrelline consent letter (Issue 2) includes a representation that no Affiliate product falls within § 2.6, and a covenant to notify Bodux of any future development that might.

---

## Issue 6: Parent Guaranty Governed by English Law and English Courts

**Where:** Parent Guaranty Clauses 9.1–9.4; License Agreement § 17.1–17.2

**What:** The License Agreement is governed by New York law with exclusive jurisdiction in New York County courts (§ 17.1–17.2). The Parent Guaranty is governed by the laws of **England and Wales** with exclusive jurisdiction in the **courts of England** (Clauses 9.1–9.2).

**Why it matters:** If Zarun Software Ltd fails to perform (e.g., becomes insolvent, ceases to provide support, or breaches its indemnity obligations), Bodux would need to:
1. Establish the underlying breach under New York law in New York courts (or rely on a NY judgment); and
2. Enforce the Guaranty under English law in English courts.

This creates (a) higher enforcement costs, (b) the risk that English and New York courts reach different conclusions on the scope of the "Guaranteed Obligations," and (c) delay. The Guarantor (Zarun Group Holdings plc) is a public limited company, so it is not without assets, but the jurisdictional split complicates rapid enforcement in a distress scenario.

Additionally, Clause 2.5 of the Guaranty permits the Guarantor to "rely on any limitation or exclusion of liability in the License Agreement" — meaning the US$10M cap in § 14.2 applies to the Guaranty. In a scenario where Zarun Software Ltd causes a patient injury resulting in a multi-million-dollar verdict plus recall costs, the Guaranty may not cover the full exposure.

**Recommended fix:**

- This is a structural issue that is difficult to fix after the fact without Zarun's agreement. However, in the context of negotiating the merger consent (Issue 2) or the fee dispute (Issue 1), request that the Guaranty be amended to: (a) be governed by New York law; and (b) submit to New York jurisdiction. Frame it as a convenience and cost-saving for both parties.
- Alternatively, request that the Guaranty include a clause permitting the Beneficiary to rely on a New York judgment as conclusive evidence of the Licensor's liability for purposes of the Guaranty, to avoid re-litigation in England.
- **In the interim**, ensure that Bodux monitors Zarun Group Holdings plc's financial condition (the Guaranty requires annual delivery of audited financial statements under Clause 7.2). Set a reminder to request the FY2026 statements within 120 days of Zarun Group's fiscal year-end.

---

## Issue 7: Bodux Is Not Named as Additional Insured on Products Liability or Technology E&O Policies

**Where:** License Agreement § 16.2; Certificate of Insurance § 5.1–5.4, § 7

**What:** Section 16.2 requires Licensor to name Licensee as additional insured only under the CGL policy (§ 16.1(a)). The certificate confirms additional insured status on the CGL (Section 7, Endorsement CG-AI-ZSL-01) but does **not** extend it to the Products Liability (Section 5.2), Technology E&O (Section 5.3), or Cyber (Section 5.4) policies.

The Products Liability policy does include a "Vendors and Licensees Extension" (Endorsement MTPL-VL-03, Certificate § 10), which extends coverage to "vendors and licensees of the Named Insured's products, where the Named Insured has agreed in writing to provide that coverage." However, this is not the same as additional insured status — it requires a separate written agreement, and it is subject to the policy's "vendors' exclusions, including exclusions for repackaging or modification of the product by the vendor" (Certificate § 9.2(b)).

**Why it matters:** As the legal manufacturer of the Covered Scanners, Bodux is the primary target for patient injury claims. If a LumaRecon defect causes a misdiagnosis or patient harm, the claim will be brought against Bodux. Bodux's recovery from Zarun depends on:
- The § 13.1(b) indemnity (Defect causing bodily injury) — which is uncapped under § 14.3(a);
- Zarun's insurance — but Bodux cannot access the Products Liability or Tech E&O policies directly as an additional insured;
- The Parent Guaranty — which is subject to English law and the $10M cap (for non-carve-out claims).

The gap between Bodux's potential exposure (a single catastrophic patient injury claim could exceed $10M) and its direct access to Zarun's insurance is a real risk.

**Recommended fix:**

- Request that Zarun add Bodux as an additional insured on the Products Liability and Technology E&O policies at the next renewal (1 March 2027). This is a standard request in medical device supply agreements and should not be commercially objectionable to Zarun.
- In the interim, confirm that the "Vendors and Licensees Extension" (MTPL-VL-03) has been activated by a written agreement between Zarun and Bodux. If not, execute one immediately. Review the endorsement to confirm that the "repackaging or modification" exclusion does not capture Bodux's integration of LumaRecon into its scanner platform.
- Ensure Bodux's own product liability insurance program accounts for the gap (i.e., that its tower includes adequate limits for software-related product claims, with the understanding that subrogation against Zarun may be limited).

---

## Issue 8: Assignment Consent Standard – No "Reasonableness" Qualifier

**Where:** License Agreement § 15.1; compare Prior Draft v3 § 15.1

**What:** The final Agreement provides: "Neither party may assign, delegate or otherwise transfer this Agreement... without the other party's prior written consent." The prior draft (v3, § 15.1) included the qualifier "not to be unreasonably withheld." The final version **omits** this qualifier.

**Why it matters:** Zarun can refuse consent to any assignment (including a Change of Control under § 15.2) for any reason or no reason, and the refusal cannot be challenged as unreasonable. This gives Zarun significant leverage over Bodux's corporate transactions. In the context of the Kestrelline merger, Zarun could theoretically withhold consent to extract commercial concessions (e.g., accepting the fee increase, agreeing to a longer term, or providing a new guaranty from Kestrelline on unfavorable terms).

**Recommended fix:**

- In the merger consent request (Issue 2), explicitly note that Bodux expects consent to be granted given the representations in Notice Letter § 3.4 (continuing operations, same personnel, same notice addresses). If Zarun conditions consent on commercial concessions, assess whether those concessions are acceptable before closing.
- For future reference, if the Agreement is ever amended, seek to restore the "not to be unreasonably withheld" standard.

---

## Issue 9: Escrow Fees Borne by Licensee

**Where:** License Agreement § 3.5

**What:** "Escrow fees shall be borne by Licensee."

**Why it matters:** Software escrow is for Bodux's protection (to ensure access to source code if Zarun becomes insolvent or ceases to support). It is unusual for the beneficiary of the escrow to bear the cost. The fees (agent fees, update fees) will recur at least semi-annually (per the update requirement in § 3.5) and over the life of the Agreement (potentially 15+ years with renewals).

**Recommended fix:**

- This is a low-priority commercial item. If it comes up in a broader amendment negotiation (e.g., in connection with Issues 2, 3, or 7), request that escrow fees be split or borne by Licensor. Do not make this a standalone ask.
- Ensure the escrow deposit was actually made within 60 days of the Effective Date (by 30 April 2025) and has been updated semi-annually as required. If not, send a reminder to Zarun.

---

## Issue 10: Software Safety Class May Be Inadequate

**Where:** Quality Agreement § 4.1; IEC 62304

**What:** The Quality Agreement specifies that the Licensed Software is developed to IEC 62304 **software safety class B**, "unless Licensee's system-level risk analysis requires a higher class and Licensee notifies Licensor in writing. In that case, the parties shall agree in writing a reasonable plan for Licensor to meet the higher class."

**Why it matters:** IEC 62304 class B applies to software where a failure could result in minor or no injury. Class C applies where a failure could result in serious injury or death. An AI reconstruction engine that produces diagnostic images used for clinical decision-making arguably should be class C, particularly given the risks identified in the Quality Agreement's own risk management requirements (§ 4.2: "reconstruction artifacts, hallucinated or suppressed anatomical features, and performance degradation outside the validated operating conditions").

If the FDA or Health Canada expects class C and Bodux's system-level risk analysis concludes class C is required, the parties must "agree in writing a reasonable plan." Zarun could resist or delay, creating a regulatory risk for Bodux's 510(k) clearances.

**Recommended fix:**

- Confirm with Bodux's regulatory team whether the current 510(k) clearances for the Covered Scanners were obtained on the basis of class B, and whether the FDA has raised any concern about the appropriate class.
- If Bodux's risk analysis supports class C, notify Zarun in writing under § 4.1 and begin the planning discussion early. Document the risk analysis to support the notification.
- At the November 2026 quality review meeting (referenced in Notice Letter § 4.4(a)), raise the safety class question with Zarun's Quality Representative.

---

## Issue 11: Service Credit Cap May Be Inadequate for Persistent Failures

**Where:** Service Level Schedule § 10.2–10.3, § 10.6

**What:** Service Credits are capped at 20% of the Royalty invoiced for the Measurement Period (§ 10.3). At ~30 units per quarter × $18,500 = ~$555,000 per quarter, the maximum credit is ~$111,000 per quarter.

Section 10.6 provides that if Licensor fails to meet the Resolution Time for Critical Defects in two consecutive Measurement Periods (or three in four), the failure is a "material breach" for purposes of § 12.3 (termination for breach, with 60-day cure period).

**Why it matters:** The 20% cap means that even in a quarter with multiple Critical Defect failures, Bodux's maximum financial remedy is modest relative to the operational disruption. The material breach trigger in § 10.6 is the more meaningful protection, but it requires **two consecutive** quarters of Critical Defect Resolution Time failures — and given Issue 3 (the narrow SLS definition of Critical Defect), it may be difficult to accumulate the necessary failures.

**Recommended fix:**

- Track all service level failures meticulously in the quarterly reports (SLS § 11.1). If the pattern emerges, invoke § 10.6 promptly rather than waiting for the second consecutive period.
- In the context of negotiating the Critical Defect definition fix (Issue 3), also request that the service credit cap be increased to 30% or that the cap not apply to Critical Defect failures.
- Note that Service Credits are "without prejudice to Licensee's other rights and remedies" (§ 10.5, License Agreement § 8.6), so Bodux can still pursue damages or termination in addition to credits.

---

## Issue 12: Data Processing Addendum – Single Subprocessor and Concentration Risk

**Where:** Data Processing Addendum Annex 3; § 8.1–8.2

**What:** The only approved Subprocessor is Amazon Web Services, Inc., with processing in US East and Canada Central regions. Section 8.2 requires 30 days' prior notice for any new or replacement Subprocessor, and Licensee may object on "reasonable grounds relating to data protection."

**Why it matters:** This is currently adequate, but it creates a single point of failure. If AWS experiences a regional outage in US East, Zarun's support portal, case repository, and reference environment (all hosted there per SLS § 1.1 and DPA Annex 3) could be unavailable. The SLS § 9.3 provides alternative channels (telephone, email) during portal unavailability, and § 12.3 requires geographic resilience for Critical Defect support operations. However, the Reference Environment (needed to reproduce Defects) is also on AWS.

Additionally, if Zarun wishes to add a Subprocessor (e.g., a cloud-based AI training platform), Bodux's objection right is limited to "reasonable grounds relating to data protection" — it cannot object on commercial or competitive grounds.

**Recommended fix:**

- Request that Zarun confirm in writing that its business continuity plan (SLS § 12) includes failover to a second AWS region or a secondary cloud provider for the Reference Environment and Support Portal.
- Monitor Subprocessor change notices. If Zarun proposes a new Subprocessor that would process PHI outside the US/Canada, object under DPA § 8.2 on the grounds that it would violate the data location restrictions in § 9.1.
- No immediate action required beyond monitoring.

---

## Priority Action List

| Priority | Issue | Action | Owner | Deadline |
|----------|-------|--------|-------|----------|
| **1** | Issue 1 – Missed fee dispute deadline | Assess receipt-date argument; continue commercial negotiation | CLO + outside counsel | Immediately |
| **2** | Issue 2 – Merger consent | Send formal § 15.2 consent request to Zarun | CLO | Before Kestrelline closing (Q1 2027) |
| **3** | Issue 5 – Competing products / Kestrelline | Diligence review of Kestrelline software portfolio; negotiate carve-out | CLO + Corp Dev | Before closing |
| **4** | Issue 3 – Critical Defect definition | Raise at senior executive meeting; propose amendment | CLO + VP Service | At meeting (Oct/Nov 2026) |
| **5** | Issue 4 – Non-renewal window | Set internal calendar for 1 July 2027 | CLO | Now |
| **6** | Issue 7 – Additional insured | Request endorsement at March 2027 renewal; confirm MTPL-VL-03 activation | Risk Mgmt + CLO | By 1 Jan 2027 |
| **7** | Issue 6 – Guaranty jurisdiction | Raise in amendment package | CLO | Next amendment opportunity |
| **8** | Issue 10 – Safety class | Confirm with regulatory team; raise at Nov 2026 quality review | VP Quality | Nov 2026 |
| **9** | Issues 8, 9, 11, 12 | Bundle into broader amendment negotiation | CLO | As opportunities arise |

---

## Documents Reviewed

1. `bodux_zarun_software_license_agreement.md` (10 pages)
2. `zarun_parent_guaranty.md` (4 pages)
3. `side_letter_fee_and_term.md` (3 pages)
4. `quality_agreement.md` (6 pages)
5. `data_processing_addendum.md` (6 pages)
6. `bodux_notice_letter_2026-10-14.md` (4 pages)
7. `service_level_schedule.md` (5 pages)
8. `license_agreement_prior_draft_v3.md` (6 pages)
9. `zarun_certificate_of_insurance.md` (5 pages)