# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Gaivan Therapeutics, Inc. – Doutal Systems, LLC Software License: Issue Identification

---

## Summary

I have reviewed all six documents in the matter folder. I have identified thirteen issues ranging from critical to low severity. The most urgent is the apparent lateness of Gaivan's Chronic Failure termination notice, which may have resulted in a deemed waiver of that termination right under the Service Level Schedule. Several structural issues—territory mismatch, assignment asymmetry combined with automatic guaranty termination, and a 20-month gap during which no DPA was in effect—warrant immediate attention.

---

## Issue 1 – Chronic Failure Termination Notice Appears Four Days Late (CRITICAL)

**Documents and Sections:**
- Schedule 2 (Service Level Schedule), §5.1–5.2
- Data Processing Addendum, §14.1

**Finding:**
DPA §14.1 references "Licensee's notice dated September 18, 2026, which asserts a Chronic Failure under Section 5 of the Service Level Schedule for the calendar months of May, June and July 2026."

SLS §5.1 defines Chronic Failure as Availability below 99.5% in each of three consecutive calendar months. SLS §5.2 provides that Licensee may terminate "by written notice to Licensor given within 45 days after the last day of the third consecutive month, failing which Licensee's right to terminate under this Section 5.2 in respect of that Chronic Failure shall be deemed waived."

The third consecutive month is July 2026. The last day is July 31, 2026. Forty-five days after July 31 is **September 14, 2026**. The notice is dated **September 18, 2026**—four days late.

**Why It Matters:**
The consequence is express and automatic: the termination right is "deemed waived." The DPA's reservation of rights (§14.1) states that Gaivan enters the DPA "without prejudice to" the September 18 notice and "Licensee's right to terminate the Agreement on that basis." However, a reservation of rights in a subsequent document cannot revive a right that the contract itself declares waived upon the passage of a fixed deadline. There is no tolling, extension, or cure mechanism in SLS §5.2.

**Recommended Fix:**
- Obtain and review the actual September 18, 2026 notice to confirm the date and delivery method. If the notice was *delivered* on or before September 14 but merely *dated* September 18, the analysis changes.
- If the notice was in fact late, assess whether Gaivan has alternative termination rights: (a) material breach under Agreement §12.3 (30-day cure period); (b) Chronic Failure may have recurred in subsequent months (August, September, October 2026), giving rise to a new termination right with a new deadline; (c) SLS §5.3 (Critical Availability Failure: below 95% in two months within six consecutive months) or §5.4 (Repeated Severity 1 Failures: three or more in twelve months).
- Consider whether the 45-day deadline is subject to any equitable doctrines (unconscionability, course of dealing) under Delaware law, though the express "deemed waived" language makes this a difficult argument.
- **Flag:** I cannot resolve from the documents whether the notice was timely delivered versus merely late-dated, or whether a subsequent Chronic Failure has occurred. Request the notice and the monthly service reports for May–October 2026.

---

## Issue 2 – Territory Mismatch: Worldwide Exclusivity vs. U.S.-Only License (HIGH)

**Documents and Sections:**
- Agreement, §1.1 ("Territory" definition), §2.1 (License Grant), §3.4 (Exclusive Use)
- Schedule 2, §1.3 (Territory definition)
- Schedule 1, ¶2 (Licensed Sites)

**Finding:**
The Agreement defines "Territory" by reference to the Service Level Schedule (§1.1). SLS §1.3 defines Territory as "worldwide, being every jurisdiction in which Licensee or its Affiliates conduct pharmacovigilance activities." However, the license grant in §2.1 permits use "solely at and from the Licensed Sites in the United States," and Schedule 1 identifies only two U.S. sites (Lexington, MA and Morrisville, NC).

Section 3.4 provides: "During the Term, Licensee shall not, and shall cause its Affiliates not to, license, develop or use any Competing Solution in the Territory."

**Why It Matters:**
Gaivan is contractually barred from using any competing pharmacovigilance platform *worldwide*, yet is only licensed to use the VigilCore platform *in the United States*. If Gaivan (or any Affiliate) conducts pharmacovigilance activities outside the U.S.—which is common for specialty pharmaceutical companies with international sales or clinical trials—it cannot use the Licensed Software there (no license) and cannot use a competing solution there (exclusive use restriction). This creates a compliance dead zone.

**Recommended Fix:**
- Negotiate an amendment to either (a) expand the Licensed Sites and license grant to cover Gaivan's actual pharmacovigilance footprint, or (b) narrow the Territory in §3.4 to the United States (or to the Licensed Sites).
- In the interim, confirm with Gaivan's business team whether any Affiliate conducts pharmacovigilance activities outside the U.S. If so, assess exposure to a §3.4 breach.

---

## Issue 3 – Assignment Asymmetry and Automatic Guaranty Termination (HIGH)

**Documents and Sections:**
- Agreement, §17.1 (Licensee Assignment), §17.2 (Licensor Assignment)
- Guaranty, §6.1(b) (Termination Events)

**Finding:**
Agreement §17.1 prohibits Licensee from assigning without Licensor's prior written consent. Agreement §17.2 permits Licensor to assign "to any person without Licensee's consent, including by way of merger, consolidation, change of control or sale of all or any part of its assets or equity."

Guaranty §6.1(b) provides that the Guaranty terminates automatically on "the effective date of any assignment or transfer of the License Agreement by the Licensor that is permitted under the License Agreement."

**Why It Matters:**
If Pentacrest sells Doutal, merges it into another entity, or effectuates a change of control, (a) Gaivan has no consent right over the transaction, and (b) the Pentacrest Guaranty terminates by its own terms. Gaivan would then be dealing with an unknown successor entity with no parent credit support. Given that the Agreement's liability cap is $3.72M (3× the Annual License Fee) and the uncapped provisions (data security, indemnity) could expose Gaivan to significant loss, the loss of the Guaranty is material.

**Recommended Fix:**
- Negotiate an amendment to either (a) require Licensee's consent (not to be unreasonably withheld) for any Licensor assignment, or (b) provide that the Guaranty survives any permitted assignment and the assignee must deliver a replacement guaranty from a parent of equivalent creditworthiness before the assignment takes effect.
- Add a covenant requiring Licensor to give advance notice (e.g., 60 days) of any contemplated change of control, merger, or asset sale.
- **Flag:** The current structure is one-sided and should be a priority renegotiation item, particularly if there is any market intelligence suggesting Pentacrest may be exploring a strategic transaction.

---

## Issue 4 – Twenty-Month Gap Without a DPA in Effect (HIGH)

**Documents and Sections:**
- Agreement, §10.1 (Data Protection), effective February 1, 2025
- DPA, Recital C and §13.1, effective October 5, 2026

**Finding:**
The Agreement took effect on February 1, 2025. Section 10.1 requires Licensor to "Process Personal Data only on Licensee's documented instructions and in accordance with Applicable Law and the DPA." However, the DPA was not executed until October 5, 2026—a gap of approximately 20 months.

During this gap, the Licensed Software was presumably in production (the Go-Live Date would have occurred during implementation, and the Chronic Failure assertion for May–July 2026 confirms the system was live and processing data). Personal Data was being processed without the contractual protections of a DPA.

**Why It Matters:**
- Any data protection breach occurring between February 2025 and October 2026 would not be subject to the DPA's specific obligations (subprocessor controls, data location restrictions, breach notification content requirements, data subject request procedures).
- The DPA's Annex A describes processing as "continuous for the duration of this Addendum"—it does not address the prior period.
- If a Personal Data Breach occurred during the gap, Gaivan's remedies would be limited to the Agreement's general provisions (§10.3, §14.1(b), §15.3(c)) rather than the DPA's more specific regime.
- For regulatory purposes (state AGs, FDA), the absence of a DPA during the period when patient data was being processed could be cited as a vendor management deficiency.

**Recommended Fix:**
- Confirm with Gaivan's information security team whether any Security Incident or Personal Data Breach occurred during the gap period.
- If the relationship continues, ensure the DPA is treated as retroactive for purposes of the processing that occurred during the gap, or at minimum confirm that no breach occurred.
- For future reference, ensure that any new DPA or amendment is executed before or concurrent with the start of processing.

---

## Issue 5 – Guaranty Maximum Liability Does Not Track Increasing Fee Cap (MEDIUM)

**Documents and Sections:**
- Agreement, §7.4 (Renewal Fee Adjustment), §15.2 (Liability Cap)
- Guaranty, §2.2 (Maximum Liability), §3.4 (Consent to Amendments)

**Finding:**
The Agreement's liability cap is "three (3) times the Annual License Fee payable for the contract year in which the event giving rise to the liability occurs" (§15.2). The Annual License Fee starts at $1,240,000 and increases by 8% at each Renewal Term (§7.4). The initial cap is therefore $3,720,000.

The Guaranty's Maximum Liability is fixed at $3,720,000 (§2.2). Guaranty §3.4 provides that amendments to the Obligor Documents do not require Guarantor consent "provided that no such amendment or modification shall increase the Maximum Liability without the Guarantor's prior written consent."

**Why It Matters:**
If the Agreement renews (which it will automatically absent timely non-renewal notice—see Issue 8), the Annual License Fee increases to $1,339,200, and the Agreement's liability cap rises to $4,017,600. The Guaranty remains capped at $3,720,000. The $297,600 gap (and growing) represents exposure for which Gaivan has no credit support.

**Recommended Fix:**
- Negotiate an amendment to the Guaranty providing that the Maximum Liability automatically adjusts to track the Agreement's liability cap (i.e., 3× the then-current Annual License Fee).
- Alternatively, obtain Pentacrest's written consent now to an increased Maximum Liability that accounts for the first renewal.

---

## Issue 6 – NDA Not Addressed in Order of Precedence; Dual Confidentiality Regimes (MEDIUM)

**Documents and Sections:**
- Agreement, §18.6 (Order of Precedence), §9 (Confidentiality)
- NDA, §§1.1, 10.1–10.2 (Definitions, Term, Duration)

**Finding:**
The Agreement's order of precedence (§18.6) lists only three documents: DPA, License Agreement, and Service Level Schedule. The NDA (effective September 16, 2024) is not included. The NDA's Disclosure Period runs for two years from September 16, 2024, expiring September 16, 2026. Confidentiality obligations under the NDA continue for five years after the Disclosure Period (i.e., until September 16, 2031), and for Personal Information and Safety Information, for as long as the Receiving Party retains them (§10.2).

The NDA and the Agreement have overlapping but different confidentiality provisions:
- The NDA's definition of "Confidential Information" is broader (expressly includes "Safety Information" and "Personal Information" by category, §1.1).
- The NDA's exclusions do not apply to Personal Information or Safety Information (§2.3); the Agreement's exclusions do not apply to Personal Data (§9.2).
- The Agreement's confidentiality duration is 5 years post-termination (§9.6); the NDA's is 5 years post-Disclosure Period (a different starting point).
- The NDA's Purpose was limited to evaluating the business relationship; the Agreement's confidentiality covers the entire commercial relationship.

**Why It Matters:**
If a dispute arises over whether particular information is confidential, or over the duration of protection, the applicable agreement is unclear. The NDA remains in force well beyond the Agreement's Initial Term. There is no express supersession clause in either document.

**Recommended Fix:**
- Add a provision to the Agreement (or a side letter) stating that, upon execution of the Agreement, the NDA is superseded to the extent of any conflict, and that the Agreement's confidentiality provisions govern the commercial relationship. The NDA would continue to apply only to information disclosed during the pre-contract evaluation period that is not also covered by the Agreement.
- Alternatively, add the NDA to the order of precedence in §18.6.

---

## Issue 7 – Auto-Renewal with Narrow Non-Renewal Window (MEDIUM – Operational)

**Documents and Sections:**
- Agreement, §1.1 ("Non-Renewal Window" definition), §12.1 (Initial Term), §12.2 (Renewal)

**Finding:**
The Initial Term is three years from February 1, 2025, expiring January 31, 2028. Each Renewal Term is 60 months (five years). The Agreement auto-renews unless either Party delivers written notice of non-renewal during the Non-Renewal Window, which is "the period of ten (10) consecutive Business Days beginning on the day that is two hundred ten (210) days before the last day of the then-current Initial Term or Renewal Term."

For the Initial Term: 210 days before January 31, 2028 is approximately July 4, 2027. The Non-Renewal Window is the 10 Business Days starting around July 4, 2027 (roughly July 4–15, 2027).

**Why It Matters:**
If Gaivan misses this 10-Business-Day window, it is locked in for a five-year Renewal Term at an 8% higher fee. The window is narrow, the look-back is long (approximately 7 months before term end), and the consequence of missing it is severe (5-year commitment). Given the current performance issues (Chronic Failure assertion), Gaivan may want the option to exit at the end of the Initial Term.

**Recommended Fix:**
- Immediately calendar the Non-Renewal Window dates (target: no later than June 30, 2027 for internal decision; notice delivery by July 15, 2027 at the latest).
- Assign ownership of the notice to a specific individual with a backup.
- Consider whether the current performance issues support a termination for material breach (§12.3) before the renewal question becomes moot.

---

## Issue 8 – Transition Period Fee Ambiguity (MEDIUM)

**Documents and Sections:**
- Agreement, §7.1 (Annual License Fee), §13.2 (Transition Assistance)

**Finding:**
Section 13.2 provides that during the Transition Period (up to 12 months post-termination), "Licensee shall pay a prorated portion of the Annual License Fee then in effect for the Hosted Services and Support Services."

The Annual License Fee (§7.1) is stated to be "in consideration of the license granted under Section 2 and the Hosted Services and Support Services." During the Transition Period, the license has terminated (§13.1(a)), so the fee is no longer compensating a license. Yet §13.2 references the "Annual License Fee" rather than a separate Hosted Services/Support Services fee.

**Why It Matters:**
It is ambiguous whether Gaivan pays (a) the full Annual License Fee prorated by time (e.g., $103,333/month for $1.24M/year), or (b) only the portion of the fee attributable to Hosted Services and Support Services (which is not separately stated). If the license component is, say, 40% of the fee, Gaivan could be overpaying by $41,333/month during transition.

**Recommended Fix:**
- Negotiate a clarification that the Transition Period fee excludes the license component, or that it is set at a fixed monthly rate (e.g., 50% of the monthly Annual License Fee).
- If the relationship is terminating due to Chronic Failure or material breach, make this a condition of any settlement.

---

## Issue 9 – Technology E&O / Cyber Policy: Claims-Made, $100K Retention, No Additional Insured (MEDIUM)

**Documents and Sections:**
- Agreement, §16.1(b), §16.2
- Certificate of Insurance, §5.2 (Tech E&O line), §7.1 (claims-made), §7.4 (retroactive date), §10.2 (additional insured scope)

**Finding:**
The Technology E&O / Cyber policy (Halberd Specialty, Policy No. TEO-HS-0094417) is:
- Written on a **claims-made and reported** basis (§7.1)
- Subject to a **$100,000 retention per claim** (§5.2)
- **Not** naming Gaivan as an additional insured (§5.2 shows "N" in the Addl Insd column; §10.2 confirms additional insured status only under CGL and Umbrella)
- The retroactive date is June 1, 2019, maintained without interruption (§7.4)

The Agreement (§16.2) only requires additional insured status under CGL (§16.1(a)) and Umbrella (§16.1(d)), so the certificate is technically compliant. However, for a data breach or security incident—the most likely scenario for a pharmacovigilance platform—Gaivan's direct protection is the contractual indemnity (§14.1(b)) and uncapped liability (§15.3(c)), not the insurance policy.

**Why It Matters:**
- The $100K retention means the first $100,000 of any covered claim is borne by Doutal, not the insurer. If Doutal is financially distressed, that $100K may be unrecoverable.
- The claims-made structure means that if the policy is cancelled or non-renewed, claims first made after the policy period are not covered (even if the breach occurred during the policy period). The Agreement requires coverage for 2 years post-Term (§16.1), but the current certificate only shows a 1-year policy period.
- Gaivan cannot make a direct claim under the Tech E&O policy; it must look to Doutal (and then Pentacrest under the Guaranty) for recovery.

**Recommended Fix:**
- Require Doutal to confirm in writing that it will maintain the Tech E&O / Cyber policy (or equivalent) for the full duration required by §16.1, including the 2-year tail, and to purchase an extended reporting period if the policy is cancelled.
- Consider negotiating additional insured status under the Tech E&O policy, or at minimum a loss payable clause directing proceeds to Gaivan for data breach claims.
- Monitor the annual renewal certificates to ensure the retroactive date is maintained without gap.

---

## Issue 10 – DPA "Data Protection Laws" Defined as U.S.-Only (MEDIUM – Fact-Dependent)

**Documents and Sections:**
- DPA, §1.1 ("Data Protection Laws" definition)
- Agreement, §1.1 ("Applicable Law" definition)

**Finding:**
The DPA defines "Data Protection Laws" as "all laws and regulations of the United States and its states" that apply to the Processing of Personal Data. It specifically lists U.S. state privacy laws (CCPA/CPRA, Virginia CDPA, Washington MHMD, Connecticut DPA).

The Agreement's broader definition of "Applicable Law" includes "foreign laws." If Gaivan's safety reports include data subjects outside the U.S. (e.g., a patient in Germany or a healthcare professional in Japan who reported an adverse event), the personal data of those individuals would be processed under the Agreement's general obligations but not under the DPA's specific data protection framework.

**Why It Matters:**
- The DPA's subprocessor restrictions, data location requirements, breach notification procedures, and data subject request mechanisms are all keyed to "Data Protection Laws" (U.S. only).
- If Gaivan has any non-U.S. data subjects, it may be exposed to GDPR or other international data protection enforcement without the DPA's protective framework in place.
- The FDA accepts adverse event reports from worldwide sources; it is likely that Gaivan's safety database includes non-U.S. reporters and patients.

**Recommended Fix:**
- Confirm with Gaivan's pharmacovigilance team whether the Licensed Software processes Personal Data of non-U.S. data subjects.
- If yes, negotiate an amendment to the DPA to expand the "Data Protection Laws" definition to include applicable foreign data protection laws, or to add a module addressing cross-border data transfer.
- If no, document that confirmation for the file.

---

## Issue 11 – DPA Drafting Error: Cross-Reference to Wrong Section (LOW)

**Documents and Sections:**
- DPA, §2.3(c)
- Agreement, §6.4 (Accuracy of Licensee Data), §10.6 (Data Integrity and Backup)

**Finding:**
DPA §2.3(c) states that Licensee is responsible for "the accuracy of the Personal Data it or its Authorized Users enter into the Licensed Software, without prejudice to Licensor's obligations under Section 6.4 of the Agreement."

Section 6.4 of the Agreement is "Accuracy of Licensee Data"—a Licensee obligation, not a Licensor obligation. The intended reference is almost certainly **Section 10.6** (Data Integrity and Backup), which imposes obligations on Licensor to "maintain the integrity, completeness and accuracy of Licensee Data in the Hosted Services."

**Why It Matters:**
While the error is unlikely to change the practical allocation of responsibility (both sections exist and are unambiguous in their substance), it creates an avoidable ambiguity that could be exploited in a dispute. If Licensor argued that §6.4 (as referenced) is a Licensee obligation, it could attempt to shift data accuracy issues entirely to Gaivan.

**Recommended Fix:**
- Correct the cross-reference to §10.6 by amendment or side letter. This is a low-cost fix that eliminates an unnecessary ambiguity.

---

## Issue 12 – Insurance Cancellation Notice: 10-Day Gap for Non-Payment (LOW)

**Documents and Sections:**
- Agreement, §16.2 (30-day notice requirement)
- Certificate of Insurance, §11.2 (10-day notice for non-payment cancellation)

**Finding:**
Agreement §16.2 requires "not less than thirty (30) days' prior written notice of the cancellation or material reduction of any required coverage." The certificate provides 30 days' notice for cancellation other than for non-payment of premium, but only **10 days** for cancellation due to non-payment (§11.2).

**Why It Matters:**
If Doutal fails to pay its insurance premium and the policy is cancelled for non-payment, Gaivan would receive only 10 days' notice—less than the 30 days the Agreement requires. In a 10-day window, Gaivan may not have time to secure alternative coverage or take protective action.

**Recommended Fix:**
- Negotiate an amendment to §16.2 clarification that the 30-day notice applies to all cancellations regardless of cause, or require Doutal to maintain a premium payment escrow or to provide 30 days' notice of any premium payment difficulty.
- Lower priority given that non-payment cancellation is less common, but worth addressing in the next amendment cycle.

---

## Issue 13 – DPA Survival Clause Omits Section 15 (General Provisions) (LOW)

**Documents and Sections:**
- DPA, §13.2 (Survival)

**Finding:**
DPA §13.2 provides: "Sections 3, 4, 8, 9.3, 11, 12 and 14, and any other provision that by its nature is intended to survive, shall survive the expiration or termination of this Addendum."

Section 15 (General—governing law, jurisdiction, notices, amendment, successors, severability, counterparts) is not expressly listed. The catch-all ("any other provision that by its nature is intended to survive") may or may not be sufficient to preserve the dispute resolution and notice provisions post-termination.

**Why It Matters:**
If a data protection dispute arises after the DPA has terminated (e.g., during the Transition Period or regarding post-termination data handling), there is an argument that the governing law, jurisdiction, and notice provisions no longer apply. This could create procedural uncertainty.

**Recommended Fix:**
- Add Section 15 (or at least §§15.1, 15.2, and 15.6) to the survival list in the next amendment, or confirm by side letter that the general provisions survive.

---

## Items I Cannot Resolve from the Documents

| # | Item | Why It Cannot Be Resolved |
|---|------|--------------------------|
| A | Whether the September 18, 2026 Chronic Failure notice was timely *delivered* (vs. merely dated) | The notice itself is not in the folder; only the DPA's reference to it is available. Delivery method and date are critical to the timeliness analysis. |
| B | Actual Availability figures for May–July 2026 (and any subsequent months) | The monthly service reports (SLS §8.1) are not in the folder. Without them, I cannot confirm whether a Chronic Failure actually occurred or whether a new one has arisen. |
| C | Whether Gaivan or its Affiliates conduct pharmacovigilance activities outside the U.S. | Required to assess the practical impact of the Territory mismatch (Issue 2) and the U.S.-only DPA (Issue 10). |
| D | Whether any Security Incident or Personal Data Breach occurred during the February 2025 – October 2026 DPA gap | Required to assess the practical impact of Issue 4. |
| E | Gaivan's corporate structure (parent, subsidiaries, Affiliates) | Required to assess the scope of the §3.4 exclusive use restriction as it applies to Affiliates. |
| F | Whether the Go-Live Date has occurred and when | The SLS service levels commence from the first full calendar month after Go-Live (SLS §1.5). The Go-Live Date is not stated in any document in the folder. |
| G | Whether Pentacrest is exploring any strategic transaction (sale, merger, IPO) | Required to assess the urgency of Issue 3. |

---

## Recommended Next Steps (Priority Order)

1. **Obtain the September 18, 2026 notice** and all monthly service reports for May–October 2026. Determine whether the Chronic Failure termination right is truly waived or whether a new basis for termination exists.
2. **Confirm Go-Live Date** and actual system usage to establish the timeline of obligations.
3. **Raise the assignment/guaranty issue** with Gaivan's business team to assess whether any strategic transaction is anticipated at Pentacrest.
4. **Prepare a term sheet for amendments** addressing Issues 2, 3, 5, 7, 8, 9, 10, and 11 in a single negotiation cycle, to be presented at the next quarterly service review (SLS §8.3) or in connection with any settlement of the Chronic Failure dispute.
5. **Calendar the Non-Renewal Window** (target decision date: June 1, 2027; notice delivery deadline: approximately July 15, 2027).