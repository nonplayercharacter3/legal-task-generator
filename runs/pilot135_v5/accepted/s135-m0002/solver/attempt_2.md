# MEMORANDUM

**TO:** Partner
**FROM:** Associate
**DATE:** [Current]
**RE:** Gilon Data Halls, LLC – Broumiv Thermal Services MSA: Issue Identification and Recommendations

---

## Summary

I have reviewed all six documents in the matter folder. I identify eight issues, prioritized below. The most urgent is a likely missed deadline on Gilon's fee-adjustment objection, which if uncorrected would bind Gilon to a 14% fee increase effective January 1, 2027. The second most significant is a governing-law conflict between the DPA and the MSA that, under the MSA's own order-of-precedence clause, gives Texas law and Dallas County jurisdiction primacy over data-protection disputes.

---

## Issue 1 (CRITICAL): Fee-Adjustment Objection Likely Untimely

**Where:** MSA § 4.3; Gilon objection letter dated November 20, 2026, §§ 1.1 and 2.1.

**What the documents say.** MSA § 4.3 provides that Customer "may object to an Adjustment Notice by written notice delivered to Provider within thirty (30) days after receipt of the Adjustment Notice." If Customer does not object within that window, "the adjustment set out in the Adjustment Notice shall be deemed accepted by Customer and shall take effect on the date stated in the Adjustment Notice." Gilon's own letter states that the Adjustment Notice (BTS-ADJ-2027-014) was "received by Gilon on September 28, 2026" (§ 1.1). Thirty days from September 28, 2026 is October 28, 2026. The objection letter is dated November 20, 2026—53 days after receipt and 23 days past the contractual deadline.

**Why it matters.** If the objection is deemed untimely, the 14% increase ($1,860,000 → $2,120,400 annually; $155,000 → $176,700 monthly) is contractually effective January 1, 2027. Gilon's letter at § 5.1–5.2 contemplates paying current rates and disputing any invoice at the adjusted rates under § 4.6, but a good-faith dispute under § 4.6 does not cure a missed § 4.3 objection deadline. Broumiv will likely argue the increase is deemed accepted and that Gilon's payment at the lower rate is a breach subject to § 15.3 (termination for non-payment after two missed installments).

**Recommended fix.**
- Immediately confirm the exact date and method of receipt of the Adjustment Notice. If Broumiv's notice did not comply with MSA § 18.2 (written, delivered by hand/overnight courier/certified mail, with email copy, to the designated address and attention line), there may be an argument that "receipt" under § 4.3 had not occurred until a conforming delivery. Review Broumiv's September 25 letter for compliance.
- If the deadline was in fact missed, consider whether Broumiv's conduct (e.g., continuing to invoice at the old rate, or not asserting deemed acceptance) gives rise to an estoppel or waiver argument under MSA § 18.5 (waiver must be in writing, so conduct alone is weak, but course of dealing may support a practical argument in negotiation).
- In the alternative, negotiate a retroactive extension or a side agreement confirming that the objection is treated as timely. Given that Gilon has already signaled strong objection and proposed a meeting (letter § 7), Broumiv may prefer commercial resolution over a technicality.
- Going forward, implement a legal-department docketing protocol for all contractual notice deadlines with internal alerts at 75% and 90% of the window.

---

## Issue 2 (HIGH): DPA Governing Law and Jurisdiction Conflict with MSA

**Where:** DPA §§ 12.1–12.2 (Texas law; Dallas County, Texas courts); MSA § 17.1 (New York law; New York County courts); MSA § 17.3 (order of precedence).

**What the documents say.** MSA § 17.3 establishes that, in the event of a conflict, "the Data Processing Addendum" prevails over "the body of this MSA." The DPA selects Texas governing law and exclusive jurisdiction in Dallas County. The MSA selects New York law and exclusive jurisdiction in New York County. Because the DPA prevails, any dispute "arising out of or relating to this DPA or to the processing of Customer Personal Data under the Agreement" (DPA § 12.1) will be governed by Texas law and litigated in Dallas.

**Why it matters.** Gilon is a Delaware LLC headquartered in New York City. All three Facilities are in New York and New Jersey. The Data Protection Laws most likely to be implicated are the New York SHIELD Act and the New Jersey Identity Theft Prevention Act (both expressly listed in DPA § 1.1). Requiring Texas law and a Texas forum for data-protection disputes creates: (a) a substantial travel and cost burden; (b) the risk that a Texas court will apply Texas interpretations to NY/NJ statutory concepts; and (c) a split-forum problem where, say, a cooling failure and a data breach arising from the same incident are litigated in different states under different laws.

**Recommended fix.**
- Negotiate an amendment to DPA § 12 conforming it to MSA § 17.1 (New York law, New York County forum). The most natural time to raise this is in connection with the fee-adjustment negotiation already underway, or as a condition of Gilon's consent to any post-acquisition integration changes.
- If Broumiv resists, accept a compromise: New York governing law but permission for either party to seek injunctive relief in any court of competent jurisdiction (which DPA § 12.3 already provides). The key ask is to eliminate the exclusive Texas forum.
- Note that the Side Letter § 11.2 expressly incorporates MSA § 17.1 for Side Letter disputes, so the conflict is limited to DPA/data-protection claims. This confirms the drafters were aware of the MSA forum clause and chose a different one for the DPA—likely a Broumiv home-state preference that was not negotiated down.

---

## Issue 3 (HIGH): Liability Cap and Consequential-Damages Exclusion Inadequate for Data-Breach Risk

**Where:** MSA §§ 11.1, 11.2, 11.3; DPA § 9.1.

**What the documents say.** DPA § 9.1 states: "Each Party's liability arising out of or relating to this DPA is subject to Section 11 of the MSA." MSA § 11.1 caps aggregate liability at "the fees paid or payable by Customer under this Agreement in the twelve (12) months preceding the claim"—currently approximately $1,860,000. MSA § 11.2 excludes all indirect, incidental, consequential, special, exemplary or punitive damages, including "loss of profits, revenue, business or goodwill." MSA § 11.3 carves out from both the cap and the exclusion only: (a) indemnification obligations (§ 12); (b) breach of § 14 (Confidentiality); (c) gross negligence, willful misconduct or fraud; and (d) Customer's payment obligation.

**Why it matters.** A security incident at a colocation data center can trigger: regulatory fines (NY SHIELD Act, NJ ITA), notification costs for thousands of data subjects, credit-monitoring obligations, class-action exposure, and—most critically—breach of Gilon's own SLAs and data-protection commitments to its enterprise, carrier and cloud customers, resulting in service-credit payouts and termination rights. Many of these are "consequential" as a matter of contract and would be excluded under § 11.2. Even direct costs (forensics, notification, call center) are subject to the ~$1.86M cap unless the incident involves gross negligence or willful misconduct—a high bar. DPA § 7.5 (Provider reimburses investigation/notification/credit-monitoring costs) is helpful but is itself "subject to Section 11 of the MSA" per § 9.1.

A data breach caused by ordinary negligence (e.g., a misconfigured gateway, a phishing compromise of a Provider technician's credentials) would leave Gilon bearing the excess over $1.86M with no recourse against Broumiv.

**Recommended fix.**
- Negotiate a super-cap or uncapped liability for Security Incidents caused by Provider's breach of the DPA or MSA § 8. A market-standard approach for mission-critical infrastructure is to set the data-breach super-cap at 2–3× the general cap or at the limit of Provider's cyber insurance ($5M per the certificate of insurance, § 4.6).
- Alternatively, add a specific carve-out from § 11.2 for "costs of regulatory notification, data-breach response, and credit monitoring" so that at least the direct out-of-pocket costs of a breach are recoverable without being characterized as consequential.
- Ensure the cyber insurance policy (currently $5M, claims-made) is maintained with a retroactive date that predates the MSA Effective Date (it does: June 15, 2012) and that the extended reporting period is purchased if the policy is cancelled or non-renewed in connection with the Ostrander integration.

---

## Issue 4 (MEDIUM): Side Letter Protections Expire 12 Months Post-Closing with No Further Safeguard

**Where:** Side Letter §§ 1.2 (definition of "Continuity Period"), 10.1 (term).

**What the documents say.** The Continuity Period runs from October 14, 2026 until 12 months after the Closing Date. All of the Side Letter's substantive protections—no reduction in service scope (§ 3.1), staffing commitments (§ 3.2), Key Personnel retention (§ 4.1), system-migration notice (§ 5.1), subprocessor restrictions (§ 5.3), insurance continuity (§ 7.1)—expire at the end of that period. The Side Letter contains no "clawback" or "material adverse change" termination right that survives beyond the Continuity Period.

**Why it matters.** If Ostrander's integration is delayed or phased, the most disruptive changes (NOC migration, platform replacement, workforce rationalization) may land just after the Continuity Period ends, at which point Gilon is back to the base MSA with only the general protections of §§ 3.5 (MOP approval), 6.2 (Key Personnel notice), and 15.2 (termination for material breach). A 30-day cure period under § 15.2 may be too short to protect against a sudden NOC migration or staffing cut at a mission-critical facility.

**Recommended fix.**
- In the fee-adjustment negotiation or a separate side agreement, seek to extend the Continuity Period to 24 months post-closing, or at minimum add a "material adverse change" provision: if, within 24 months post-closing, Ostrander or its affiliates make a change that (a) reduces the Monitoring Platform's functionality, (b) migrates the NOC outside the New York metropolitan area, or (c) reduces 24×7 on-site coverage at any Facility, Gilon may terminate the MSA without penalty on 90 days' notice.
- Alternatively, negotiate a right of first refusal or a consent right over any post-Continuity Period change to the NOC location, Monitoring Platform hosting, or subprocessor list that would affect the Facilities.

---

## Issue 5 (MEDIUM): Assignment to Affiliates Without Consent

**Where:** MSA § 18.1 (second sentence); Side Letter § 2.1(b) (Broumiv continues to exist as a Texas corporation post-closing).

**What the documents say.** MSA § 18.1 permits either Party to assign the Agreement "to any of its Affiliates without consent upon written notice to the other Party." Post-closing, Ostrander will own 100% of Broumiv, making Ostrander (and its other portfolio companies) Broumiv's parent. If Broumiv later assigns the MSA to an Ostrander affiliate (e.g., a newly formed Ostrander Facilities Services entity), Gilon cannot block the assignment—only receive notice.

**Why it matters.** The affiliate receiving the assignment may have different financial strength, insurance programs, staffing, or operational capabilities. Gilon's credit and performance risk shifts to an entity it did not underwrite. The Side Letter's protections are given by "Broumiv" and do not expressly bind Ostrander or its affiliates as successors to the Side Letter obligations (though Side Letter § 11.1 states it "supplements the MSA," and MSA § 18.1 provides the Agreement "binds and benefits the Parties and their respective permitted successors and assigns").

**Recommended fix.**
- Negotiate an amendment to MSA § 18.1 requiring Gilon's consent (not to be unreasonably withheld) for any assignment to an Affiliate, or at minimum requiring that the assigning Affiliate (a) assumes all obligations in writing, (b) maintains insurance at the levels in MSA § 13, and (c) has a net worth or credit rating no less than Broumiv's at the time of assignment.
- In the interim, the Side Letter § 7.2 (replacement insurance policies must satisfy MSA §§ 13.1–13.2 with no gap) provides some protection during the Continuity Period, but nothing equivalent applies after it ends.

---

## Issue 6 (MEDIUM): 90-Day Transition Window May Be Insufficient for Mission-Critical Cooling

**Where:** MSA §§ 4.3 (termination for fee disagreement), 15.2 (termination for material breach), 15.5 (transition assistance, up to 180 days).

**What the documents say.** If the fee negotiation under § 4.3 fails, Gilon may terminate on 90 days' notice. If Broumiv materially breaches and fails to cure within 30 days, Gilon may terminate under § 15.2. In both cases, § 15.5 provides that Broumiv shall offer transition assistance for "up to one hundred eighty (180) days thereafter at Customer's request," including continuing to perform the Services at then-current fees. However, § 15.5 is framed as an obligation of Broumiv to "provide reasonable transition assistance," not a guarantee that Broumiv will continue full operations for 180 days. The 90-day termination notice and the 180-day transition window overlap, but the practical question is whether Gilon can find and onboard a replacement provider for three mission-critical cooling plants (totaling 54 MW of IT load) within 90 days.

**Why it matters.** Commissioning a replacement cooling provider requires: site surveys, MOP development, personnel background checks and training (MSA § 6.3–6.4), spare-parts inventory transfer, Monitoring Platform migration or replacement, and regulatory inspections. For liquid-cooled data halls (GDH-NYC3 Halls 2–3, GDH-NYC1 Halls 4–5), the complexity is higher. A 90-day window is aggressive. If Gilon terminates and the transition is not seamless, Gilon faces its own customer SLA breaches (which are recoverable as direct damages under MSA § 11.4(d), but only up to the cap).

**Recommended fix.**
- Do not rely on the § 4.3 termination right as a practical lever unless Gilon has already identified and pre-qualified a backup provider. The termination right is better used as a negotiating chip in the fee discussion.
- If Gilon does terminate, invoke § 15.5 immediately and in writing, specifying that Gilon requires the full 180-day transition period and that Broumiv shall continue all Services (including 24×7 on-site coverage) at the then-current Base Service Fee for the entire transition.
- Consider negotiating a longer transition period (e.g., 270 days) as part of any fee settlement, to be documented in a side letter or amendment.

---

## Issue 7 (LOW): NDA Term Has Expired; Residual Protections Are Narrower in One Respect

**Where:** NDA §§ 9.1 (2-year term from November 4, 2024 → expired November 4, 2026), 9.2 (3-year survival for confidentiality), 3.5(d) (no transfer of Facility Information outside the US without Gilon's consent).

**What the documents say.** The NDA's active term expired on November 4, 2026. No new Confidential Information can be disclosed under the NDA. The survival provision (§ 9.2) protects information disclosed during the NDA term for three additional years (to November 4, 2029), and indefinitely for trade secrets and security-related Facility Information. The NDA's specific restriction in § 3.5(d)—that Broumiv shall not "transfer or permit access to Facility Information outside the United States without Gilon's prior written consent"—is broader in scope than DPA § 6.4, which restricts only "Customer Personal Data or Telemetry Data" from being processed outside the US. Pure Facility Data (e.g., thermal maps, equipment configurations) that does not contain Personal Data or Telemetry Data as defined in the DPA may fall into a gap: the NDA is expired, the DPA does not cover it, and MSA § 8.3 permits Broumiv to use Facility Data in de-identified aggregated form without a geographic restriction.

**Why it matters.** The risk is low because MSA § 8.2 makes all Facility Data Gilon's Confidential Information (protected under § 14 for 5 years post-term, indefinitely for security information), and § 8.3's aggregation right is limited to de-identified, non-attributable data. But if Broumiv (or post-closing, Ostrander) were to send Facility Data to a foreign NOC or analytics center for "aggregated" modeling, the MSA does not expressly prohibit cross-border transfer of Facility Data (as opposed to Customer Personal Data or Telemetry Data under the DPA).

**Recommended fix.**
- Add a sentence to MSA § 8.3 (or the Side Letter, if a further side letter is negotiated) stating that Facility Data shall not be transferred or made accessible outside the United States without Gilon's prior written consent, mirroring the former NDA § 3.5(d).
- This can be bundled with the DPA governing-law amendment (Issue 2) as part of a single cleanup amendment.

---

## Issue 8 (LOW): Claims-Made Insurance—Monitor Continuity Through Ostrander Integration

**Where:** Certificate of Insurance, Schedule B (§§ B.1–B.4); MSA § 13.1 (preamble: "throughout the Term and for two (2) years thereafter"); Side Letter § 7.2.

**What the documents say.** The Professional Liability and Cyber Liability policies are claims-made and reported, with a retroactive date of June 15, 2012. Schedule B confirms continuous coverage since that date. The automatic extended reporting period is only 60 days post-cancellation; the optional extended reporting period (up to 36 months) must be purchased. Side Letter § 7.2 requires that if any policy is replaced in connection with an Integration Activity, the replacement must satisfy MSA §§ 13.1–13.2 "with no gap in coverage" and a certificate must be delivered before the effective date.

**Why it matters.** If Ostrander's integration causes Broumiv to cancel or non-renew the current Pemberton Specialty policies (Insurer C) and move to an Ostrander-group program, there is a risk that: (a) the new policy has a later retroactive date, leaving a gap for wrongful acts committed under the old policy but first reported after the switch; or (b) the 60-day automatic extended reporting period is insufficient if a claim is not discovered until later. The MSA requires insurance "for two (2) years" after the Term ends (i.e., through approximately February 2030 for the Initial Term), so Gilon's protection window is long.

**Recommended fix.**
- Require Broumiv to confirm in writing, as part of the Integration Plan (Side Letter § 3.3), that the retroactive date of any replacement claims-made policy will be no later than June 15, 2012, and that the optional extended reporting period will be purchased at Broumiv's cost if the current policy is cancelled before the MSA Term ends.
- Calendar a review of the certificate of insurance at each annual renewal (next: March 1, 2027) and confirm that the Side Letter § 7.2(c) certificate has been delivered if any policy was replaced.

---

## Priority Summary

| Priority | Issue | Document / Section | Recommended Action |
|---|---|---|---|
| 1 – Critical | Fee-adjustment objection 23 days late | MSA § 4.3; Gilon letter § 1.1 | Confirm receipt date; explore estoppel/waiver; negotiate retroactive cure |
| 2 – High | DPA governed by Texas law / Dallas forum | DPA § 12; MSA §§ 17.1, 17.3 | Amend DPA § 12 to conform to MSA § 17.1 |
| 3 – High | Liability cap (~$1.86M) and consequential-damages exclusion inadequate for data breach | MSA §§ 11.1–11.3; DPA § 9.1 | Negotiate super-cap or carve-out for breach-response costs |
| 4 – Medium | Side Letter protections expire 12 months post-closing | Side Letter §§ 1.2, 10.1 | Extend Continuity Period or add MAC termination right |
| 5 – Medium | Assignment to Ostrander affiliates without Gilon consent | MSA § 18.1 | Require consent or minimum credit/insurance conditions for assignee |
| 6 – Medium | 90-day termination window insufficient for cooling transition | MSA §§ 4.3, 15.2, 15.5 | Use as negotiating leverage only; if terminating, invoke full 180-day transition in writing |
| 7 – Low | NDA expired; cross-border Facility Data transfer not expressly restricted in MSA | NDA §§ 9.1, 3.5(d); MSA § 8.3 | Add geographic restriction to MSA § 8.3 |
| 8 – Low | Claims-made insurance continuity risk through Ostrander integration | COI Schedule B; Side Letter § 7.2 | Require retroactive-date confirmation and ERP purchase in Integration Plan |

---

## Suggested Next Steps

1. **This week:** Confirm the receipt date and delivery method of Broumiv's Adjustment Notice. If there is any defect in Broumiv's delivery under MSA § 18.2, preserve the argument that the 30-day clock had not started. Prepare a short internal memo on the estoppel/waiver fallback position.
2. **Before the December 7 meeting (Gilon letter § 7.1):** Draft a proposed amendment package covering Issues 2, 3, 5, and 7 (DPA governing law, data-breach super-cap, assignment consent, cross-border data restriction). Table Issue 4 (Side Letter extension) for discussion but do not lead with it—Broumiv/Ostrander may be more receptive to the insurance and data-protection points.
3. **Ongoing:** Calendar the March 1, 2027 insurance renewal and the 120/90-day non-renewal notice window for the MSA's Initial Term (which expires February 29, 2028; non-renewal notice must be delivered between October 31, 2027 and January 31, 2028).