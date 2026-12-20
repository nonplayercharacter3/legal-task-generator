# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Gilon Data Halls, LLC – Broumiv Thermal Services, Inc. MSA: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all six documents in the matter folder: the Master Services Agreement (MSA) with Exhibits A and B, the Data Processing Addendum (DPA), Gilon's November 20, 2026 objection letter to Broumiv's 2027 fee adjustment, the October 14, 2026 Side Letter on Account Continuity, the Mutual NDA dated November 4, 2024, and Broumiv's Certificate of Insurance dated February 26, 2026. I identify eleven issues, prioritized below. The most urgent are the DPA's conflicting governing-law and forum clause, the imminent expiration of the NDA (and the specific Facility Information protections it carries), and gaps in the cyber insurance program.

---

## Issue 1 – DPA Governing Law and Forum Conflict with the MSA

**Where:** DPA §12.1–12.2 (Texas law; exclusive jurisdiction in Dallas County, Texas) vs. MSA §17.1 (New York law; exclusive jurisdiction in New York County). MSA §17.3 (Order of Precedence) provides that the DPA prevails over the MSA body in the event of a conflict.

**Why it matters:** Any dispute arising out of the DPA—including a Security Incident, a subprocessor breach, or a data-subject claim—will be governed by Texas law and litigated in Dallas County. Gilon is a Delaware LLC headquartered in New York; all three Facilities are in New York and New Jersey; and the DPA itself references New York and New Jersey data-protection statutes (DPA §1.1, "Data Protection Laws"). Texas law may not provide the same protections or remedies Gilon would expect under New York law. The practical cost and inconvenience of defending or pursuing a claim in Dallas is significant, and the substantive differences between Texas and New York data-protection law (e.g., the Texas Data Privacy and Security Act's private right of action vs. New York SHIELD Act's regulatory enforcement model) could affect the outcome.

**Recommended fix:** Negotiate an amendment to DPA §12 (or a side letter, which has the highest precedence under MSA §17.3) conforming the DPA's governing law and forum to New York / New York County, consistent with MSA §17.1. If Broumiv resists, at minimum seek a provision that permits Gilon to bring an action in New York for injunctive relief related to a Security Incident (DPA §12.3 already allows this, but the exclusive-jurisdiction clause in §12.2 could be argued to limit it).

---

## Issue 2 – NDA Expiration and Loss of Specific Facility Information Protections

**Where:** NDA §9.1 (two-year term from November 4, 2024 → expires November 4, 2026); NDA §3.5 (specific handling restrictions on Facility Information); MSA §14 (general confidentiality regime).

**Why it matters:** The NDA expires in approximately two weeks. Section 3.5 of the NDA imposes specific, operational restrictions on Broumiv's handling of Facility Information that go beyond the MSA's general confidentiality clause: (a) access restricted to personnel directly involved in the proposal; (b) no copying, photographing or scanning of floor plans, security procedures or access-control documents except as reasonably necessary; (c) electronic Facility Information stored only on access-controlled, encrypted systems with logging; and (d) no transfer or access outside the United States without Gilon's prior written consent. Once the NDA expires, these specific restrictions lapse. MSA §14.3 imposes a general "reasonable care" standard but does not replicate the encryption, access-restriction, or geographic-transfer prohibitions. The DPA §6.4 prohibits processing Customer *Personal Data* outside the US, but Facility Information such as floor plans, single-line diagrams, and security procedures that do not contain personal data falls outside the DPA's scope.

**Recommended fix:** Before the NDA expires on November 4, 2026, either (a) extend the NDA term by mutual written agreement (NDA §9.1 permits termination on 30 days' notice but does not expressly address extension; NDA §13.9 requires a written amendment), or (b) negotiate an amendment to MSA §14 or a side letter that incorporates the specific Facility Information handling requirements from NDA §3.5 into the ongoing MSA confidentiality regime. Option (b) is preferable because it aligns the protection with the duration of the MSA term rather than a fixed NDA period.

---

## Issue 3 – Cyber Insurance: Eroding Limit, No Additional Insured, No Waiver of Subrogation

**Where:** Certificate of Insurance, Schedule B.4 (defense costs and Data Breach Response Costs payable *within* the $5M Each Claim limit); Certificate §5.4 (additional insured on CGL, Auto, and Umbrella only); Certificate §5.5 (waiver of subrogation on CGL, Umbrella, Auto, WC, and EL only); MSA §13.1(g) (requires $5M cyber coverage); MSA §13.2 (requires additional insured and waiver of subrogation on §§13.1(a)–(e) only).

**Why it matters:** Three compounding gaps:

- *Eroding limit.* A single significant cyber event (e.g., ransomware affecting the Monitoring Platform, leading to forensics, notification, credit monitoring, and network interruption) could consume the entire $5M limit on defense and response costs alone, leaving no indemnity limit for third-party claims. For a data center operator whose customers may have their own breach claims against Gilon, this is a material exposure.
- *No additional insured status.* If Broumiv's cyber negligence causes a breach that affects Gilon's customers, Gilon cannot look to the cyber policy directly. Gilon must rely on the MSA indemnification provisions (§12) or its own cyber insurance.
- *No waiver of subrogation.* If Gilon's own cyber insurer pays a claim, it retains subrogation rights against Broumiv. This creates an adversarial dynamic and potential litigation between Gilon's insurer and Broumiv that Gilon would prefer to avoid.

The MSA §13.2 requirement for additional insured and waiver of subrogation extends only to §§13.1(a) through (e) (CGL, Umbrella, Auto, WC, EL). It does not extend to the Professional Liability (§13.1(f)) or Cyber (§13.1(g)) policies. The certificate is therefore compliant with the MSA as drafted, but the MSA as drafted leaves Gilon exposed.

**Recommended fix:** Amend MSA §13.2 to extend additional insured status and waiver of subrogation to the policies in §§13.1(f) and (g). Additionally, require that the cyber policy provide defense costs *outside* the indemnity limit (i.e., a "defense outside the limits" or "SIU" structure), or increase the cyber limit to account for the eroding structure. Request a revised certificate reflecting these changes at the next renewal (March 1, 2027).

---

## Issue 4 – DPA Breach Response Costs Potentially Subject to the MSA Liability Cap

**Where:** DPA §9.1 (liability under the DPA is subject to MSA §11); DPA §7.5 (Provider reimburses Customer's reasonable costs of investigation, notification, call-center support, and credit monitoring where a Security Incident results from Provider's DPA breach); MSA §11.1 (cap = fees paid/payable in the 12 months preceding the claim, approximately $1.86M); MSA §11.3 (exclusions from cap: indemnification obligations, breach of §14, gross negligence/willful misconduct/fraud, undisputed fees).

**Why it matters:** DPA §7.5 is framed as a cost-reimbursement obligation, not an "indemnification obligation" under MSA §12. It is also not clearly a breach of MSA §14 (Confidentiality) unless the Security Incident involves unauthorized *disclosure* of Confidential Information. If a Security Incident results from, say, a failure to patch a vulnerability (DPA Annex B.5) that leads to unauthorized *access* but not yet disclosure, Gilon's recovery of breach-response costs under DPA §7.5 could be capped at ~$1.86M. A single breach affecting Gilon's enterprise and cloud customers could easily generate notification, forensics, credit-monitoring, and customer-remediation costs well in excess of that amount. MSA §11.4(d) treats "service credits and refunds paid by Customer to its own customers as a result of a loss of cooling" as direct damages, but this is specific to cooling loss, not data breach.

**Recommended fix:** Amend DPA §9.1 to provide that DPA §7.5 obligations are excluded from the MSA §11.1 cap (i.e., add to MSA §11.3 a new subparagraph: "obligations under Section 7.5 of the Data Processing Addendum"). Alternatively, clarify in the DPA that a Security Incident constituting a breach of DPA §3 (Processing Instructions) or §5 (Security) is deemed a breach of MSA §14 for purposes of §11.3(b), thereby removing it from the cap.

---

## Issue 5 – Auto-Renewal for 36-Month Terms with a Narrow Notice Window

**Where:** MSA §2.1 (Initial Term: 36 months from March 1, 2025 → expires March 1, 2028); MSA §2.2 (auto-renews for successive 36-month terms unless non-renewal notice delivered 90–120 days before expiration).

**Why it matters:** If Gilon does not deliver non-renewal notice between approximately September 1, 2027 (120 days) and October 2, 2027 (90 days), the MSA automatically renews for another 36 months (through March 1, 2031). Given that (a) the fee-adjustment dispute is ongoing and may not be resolved before that window, (b) the Ostrander acquisition is expected to close in Q1 2027 and the Continuity Period runs 12 months post-closing (through approximately Q1 2028), and (c) Gilon may want to reassess the relationship post-integration, the auto-renewal could lock Gilon in for three more years on terms it has not re-evaluated. The 30-day window is operationally tight.

**Recommended fix:** Calendar the non-renewal notice deadline immediately (target: deliver notice by September 1, 2027, to be safe). Internally, begin a renewal-vs.-recompete assessment no later than Q2 2027, incorporating (i) the outcome of the fee negotiation, (ii) Broumiv's performance during the Continuity Period, and (iii) whether Ostrander integration has degraded service quality. If Gilon intends to renew, use the negotiation leverage to seek improved terms (e.g., the index-linked cap proposed in Gilon's objection letter, §6(b)).

---

## Issue 6 – Claims-Made Policies: Tail Coverage and Continuity Risk

**Where:** Certificate of Insurance, Schedule B.1–B.3 (Professional Liability and Cyber Liability are claims-made and reported; Retroactive Date June 15, 2012; automatic ERP of 60 days; optional ERP up to 36 months); MSA §13.1 preamble (coverage required "throughout the Term and for two (2) years thereafter").

**Why it matters:** The MSA Initial Term ends March 1, 2028, and the two-year tail extends to March 1, 2030. If the MSA renews (see Issue 5), the tail extends further. For claims-made policies, coverage applies only to claims first made and reported during the policy period (or ERP). If Broumiv cancels or non-renews the claims-made policies at the end of a policy period and does not purchase the optional 36-month ERP, there is a gap: a claim arising from wrongful acts committed during the MSA term but first made after the policy period (and after the 60-day automatic ERP) would be uncovered. The 60-day automatic ERP is short; the optional 36-month ERP must be affirmatively purchased. The Side Letter §7.1 confirms the Transaction will not cause cancellation, but it does not address the need for tail coverage at MSA expiration.

**Recommended fix:** Add a provision to MSA §13 (or the Side Letter) requiring Broumiv to maintain continuous claims-made coverage with the same or earlier Retroactive Date throughout the Term and the two-year tail, and to purchase the optional extended reporting period (or "tail" coverage) at its own cost upon cancellation or non-renewal, with a duration no shorter than the remaining MSA term plus two years. Request confirmation of this commitment in writing before the Q1 2027 closing.

---

## Issue 7 – No Gilon Consent Right over the Ostrander Acquisition

**Where:** Side Letter §2.1(c) ("no consent of Gilon is a condition to the Closing"); MSA §18.1 (assignment requires consent, but equity acquisition is not an assignment).

**Why it matters:** Gilon has no veto over the change of control. The Side Letter provides robust continuity protections during the 12-month Continuity Period, and §11.6 makes breach of those protections a material breach of the MSA (triggering termination rights under §15.2). However, after the Continuity Period ends, Gilon is back to the base MSA protections only. If Ostrander integrates Broumiv into a larger platform and service quality degrades gradually (not rising to a "material breach" or "Chronic Failure"), Gilon's options are limited to waiting out the term or the fee-adjustment termination right (which requires a fee dispute to be the trigger).

**Recommended fix:** This is largely a commercial judgment call. If Gilon wants a change-of-control consent right, it would need to be negotiated now (pre-closing) as an amendment to the MSA or an addition to the Side Letter. However, given that the Purchase Agreement is already signed and the Side Letter is in place with strong continuity protections, the marginal benefit of a consent right (which Broumiv/Ostrander are unlikely to grant at this stage) may not justify the relationship risk. Instead, ensure that the Continuity Period protections are being monitored (steering calls, Continuity Reports) and that Gilon is prepared to exercise its MSA §15.2 termination right if post-Continuity Period performance deteriorates.

---

## Issue 8 – Fee Adjustment: Gilon's Termination Right Is the Primary Leverage, but Operationally Costly

**Where:** MSA §4.3 (if negotiation fails, Gilon may terminate effective 90+ days after notice); MSA §15.4 (cross-reference); Gilon Objection Letter §8.1 (rights reserved).

**Why it matters:** The fee-adjustment mechanism gives Gilon a termination right if it objects and negotiations fail, but for a data center operator, terminating a cooling services agreement is extremely disruptive. The transition assistance period is 180 days (MSA §15.5), and Gilon would need to find and onboard a replacement provider for three facilities simultaneously while maintaining cooling. The threat of termination is Gilon's primary negotiating leverage, but actually exercising it carries significant operational and financial risk. The 90-day termination notice period also means Gilon cannot use this right on short notice.

**Recommended fix:** Continue the negotiation strategy set out in the objection letter (CPI-U cap, performance linkage, index-linked future adjustments). If Broumiv is intransigent, consider whether a partial concession (e.g., accepting a 5–6% increase in exchange for a contractual cap on future adjustments and a performance-condition precedent) is preferable to the risk of a failed negotiation and forced termination. Document all negotiation positions without prejudice (as the letter already does in §8.2). Ensure the 30-day negotiation period under §4.3 is tracked carefully—once it expires without agreement, the termination clock starts.

---

## Issue 9 – Side Letter Continuity Period Is Only 12 Months Post-Closing

**Where:** Side Letter §1.2 ("Continuity Period" ends 12 months after Closing Date); Side Letter §10.1 (Side Letter terminates at end of Continuity Period).

**Why it matters:** The enhanced protections in the Side Letter—staffing guarantees (§3.2), Key Personnel retention (§4.1), system-change notice (§5.1), Integration Plan requirements (§3.3), Continuity Reports (§6.3), steering calls (§6.2), and the material-breach designation (§11.6)—all lapse 12 months after closing. If the Ostrander integration is phased over 18–24 months (which is common for mid-market acquisitions), Gilon could lose its protections before integration is complete. The MSA's base protections (e.g., §6.2 Key Personnel notice, §3.5 MOP requirements) remain, but they are less specific and do not carry the material-breach consequence.

**Recommended fix:** Seek to extend the Continuity Period to 24 months post-closing, or tie it to the completion of specific Integration Activities identified in the Integration Plan (whichever is later). If Broumiv resists, at minimum negotiate a "long-stop" provision: if the Integration Plan (as updated) identifies activities extending beyond 12 months post-closing, the Continuity Period automatically extends to cover those activities.

---

## Issue 10 – Insurance Certificate: No Evidence of Initial Policy Period

**Where:** MSA §13.3 (certificates required on the Effective Date and upon each renewal); Certificate of Insurance (evidences policy period 03/01/2026 to 03/01/2027 only).

**Why it matters:** The MSA Effective Date is March 1, 2025. The certificate in the folder covers the 2026–2027 policy period. There is no certificate in the folder for the initial 2025–2026 policy period. This may simply be a documentation gap in the folder (the initial certificate may exist but was not provided), or it may indicate that Broumiv failed to deliver a certificate on the Effective Date as required by MSA §13.3. If the latter, it is a technical breach (though likely cured by the delivery of the 2026–2027 certificate).

**Recommended fix:** Request from Broumiv (or its broker, Calloway Rourke) a copy of the certificate delivered for the initial policy period (03/01/2025 to 03/01/2026) to confirm compliance with MSA §13.3. If none was delivered, note the breach in the file but do not escalate unless a pattern emerges. Going forward, calendar the March 1 annual renewal date to request the updated certificate promptly.

---

## Issue 11 – MSA §8.3 Aggregated Data Right: Broad Permission with Narrow Safeguards

**Where:** MSA §8.3 (Provider may use Facility Data in de-identified and aggregated form to improve the Monitoring Platform and predictive maintenance models); DPA §3.3 (aggregation right does not extend to Customer Personal Data; all identifiers must be removed).

**Why it matters:** MSA §8.3 permits Broumiv to use Gilon's Facility Data (temperatures, pressures, flows, power consumption, alarm histories, set-points, maintenance histories) in aggregated form to improve its commercial product—the Monitoring Platform—which it sells to other customers. The safeguards are that the data must be de-identified and aggregated so that "neither Customer nor any Facility can reasonably be identified." For a data center operator with only three facilities in the New York metropolitan area, the "reasonable identifiability" standard is a low bar. If Broumiv has only a handful of data center customers in the region, aggregated data from Gilon's facilities could be reasonably attributable to Gilon, especially if combined with publicly available information about data center locations and capacities. This gives Broumiv (and post-closing, Ostrander) a competitive product improvement derived from Gilon's operational data, while Gilon receives no compensation or restriction.

**Recommended fix:** Negotiate a narrowing of MSA §8.3: (a) require that the aggregated dataset include data from no fewer than a specified number of unrelated facilities (e.g., at least 10) before Gilon's data can be included; (b) prohibit Broumiv from using Gilon's Facility Data to develop or improve predictive maintenance models that are then offered to Gilon's direct competitors; or (c) require Broumiv to provide annual certification that the de-identification and aggregation standards have been met. At minimum, ensure the DPA §3.3 personal-data restriction is clearly cross-referenced in any future amendment to §8.3.

---

## Additional Observations (Lower Priority)

| # | Observation | Reference | Comment |
|---|---|---|---|
| A | NDA non-solicitation expired November 4, 2025 | NDA §10.1 | MSA §6.8 (12 months post-term) provides ongoing protection. No action needed. |
| B | MSA §11.4(d) treats customer pass-through credits as direct damages | MSA §11.4 | Favorable to Gilon; ensures the consequential-damages waiver does not bar recovery of the most significant real-world loss. No action needed. |
| C | Side Letter §9.1: all Transaction/Integration costs borne by Broumiv | Side Letter §9.1 | Favorable; no pass-through risk. Monitor invoices during Continuity Period. |
| D | Certificate §6.5: CGL aggregate applies per location | Certificate, Schedule C-5/C-6 | Favorable; $4M aggregate available at each Facility independently. |
| E | DPA Annex C: Broumiv Field Services, LLC (affiliate) is an approved subprocessor performing NOC staffing | DPA Annex C | Post-closing, confirm whether Ostrander personnel will be added as subprocessors; DPA §6.2 requires 30 days' notice and gives Gilon objection rights. |

---

## Suggested Next Steps (Prioritized)

1. **Before November 4, 2026:** Address the NDA expiration (Issue 2). Send a brief to Broumiv proposing either a 12-month NDA extension or incorporation of NDA §3.5 protections into the MSA.
2. **Before Q1 2027 closing:** Seek amendments on DPA governing law (Issue 1), cyber insurance terms (Issue 3), DPA liability cap (Issue 4), and Continuity Period length (Issue 9). Package these as a single amendment request tied to the closing, when Broumiv has the most incentive to accommodate.
3. **By March 1, 2027:** Request updated insurance certificate for the 2027–2028 policy period; verify claims-made continuity and tail coverage (Issues 3, 6, 10).
4. **By June 30, 2027:** Complete internal renewal-vs.-recompete assessment ahead of the September 1, 2027 non-renewal notice deadline (Issue 5).
5. **Ongoing through 2027:** Track the fee-adjustment negotiation deadlines under MSA §4.3 (30-day objection period; 30-day negotiation period; 90-day termination notice) and ensure the objection letter's information requests (§4) are followed up if Broumiv does not respond within 10 Business Days (Issue 8).