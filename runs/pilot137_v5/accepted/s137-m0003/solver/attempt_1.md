# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Peisain Flight Kitchens, Inc. / Daidoux Systems, LLC – GalleyPlan Software License: Issue Identification

---

## ISSUE 1 – Quality Agreement Redefines "Critical Defect" to Exclude Incorrect Allergen Labels

**Where:** Quality Agreement § 3.1; Software License Agreement (SLA) § 1.8; SLA § 16.3(c)

**The conflict.** SLA § 1.8 defines "Critical Defect" to include any defect that "causes the Software to output an incorrect allergen, dietary or special-meal designation on a label, manifest or galley loading instruction." Quality Agreement § 3.1 redefines "Critical Defect" as only a defect that "renders the Software unavailable at **all** Facilities for more than four (4) consecutive hours," and expressly states that "Defects affecting data, calculations, Label Outputs, manifests or galley loading instructions, such as an incorrect allergen, dietary or special-meal designation" are merely "Standard Defects." The Quality Agreement adds: "The definitions in this Section 3.1 apply for all purposes of the Agreement."

SLA § 16.3(c) gives the Quality Agreement precedence over the SLA "with respect to Defect classification." The Quality Agreement therefore controls.

**Why it matters for Peisain.** An incorrect allergen label is the single most dangerous failure mode for a flight kitchen: it can cause passenger anaphylaxis or death, trigger airline customer contract termination, invite regulatory action (FDA, TSA, airport authority), and generate significant reputational harm. Under the SLA's original definition, such a defect would be "Critical," triggering:

- 1-hour response, 4-hour workaround, 5-Business-Day permanent fix (SLA § 6.3(a));
- Service credits of 2% of monthly fee per hour of workaround delay, up to 50% of monthly fee (SLA § 6.6);
- The right to terminate if 3+ Critical Defects occur in 90 consecutive days (SLA § 6.5); and
- Root Cause Analysis within 10 Business Days of the workaround (Quality Agreement § 8.2(a)).

Under the Quality Agreement's redefinition, the same defect is at best a "Priority 2 Standard Defect," triggering only:

- 4-hour response, 2-Business-Day workaround, 30-day permanent fix (SLA § 6.3(b), applied via Quality Agreement § 3.3(b));
- No service credits (SLA § 6.6 applies only to Critical Defects);
- No contribution toward the 3-in-90-days termination right; and
- Root Cause Analysis within 15 Business Days of *reporting* (not of workaround) (Quality Agreement § 8.2(b)).

The practical effect is that Peisain's most important remedial protections are unavailable for the failure mode it cares about most.

**Recommended fix.** Negotiate an amendment to Quality Agreement § 3.1 (or a new amendment to the Agreement) that carves incorrect Label Outputs back into the Critical Defect category, or at minimum creates an intermediate "Priority 1" class with service-level and remedy terms closer to Critical. If Daidoux resists, seek at least: (a) service credits for Priority 2 Standard Defects affecting Label Outputs that miss the 2-Business-Day workaround deadline; (b) a termination right if 3+ Priority 2 Label Output Defects occur in 90 days; and (c) RCA within 10 Business Days of workaround (not of reporting).

---

## ISSUE 2 – Exclusivity Clause Is Overly Broad in Scope, Duration, and Covered Entities

**Where:** SLA § 3.5; SLA § 1.7 ("Competing Solution"); SLA § 1.27 ("Territory"); SLA § 1.1 ("Affiliate"); SLA Recital C

**The problem.** Section 3.5 provides: "During the Term and for twenty-four (24) months thereafter, Licensee shall not, and shall cause its Affiliates not to, license, use, develop or procure any Competing Solution in the Territory."

- "Competing Solution" (§ 1.7) covers "any software, platform, application or service…that performs food production planning, inventory, procurement, menu costing, labeling or logistics functions for **any food service operation**."
- "Territory" (§ 1.27) is "worldwide."
- "Affiliate" (§ 1.1) includes Peisain Lounge & Rail Provisions, LLC and "other entities engaged in food service operations" under common control (Recital C).
- The prohibition includes "develop" – Peisain cannot even build an internal tool.
- The Term is 3 years initial plus automatic 3-year renewals (SLA § 12.2), so the exclusivity period could extend well beyond 5 years, plus 24 months.

**Why it matters.** Peisain's lounge and rail catering affiliate may need different or supplementary software (e.g., a point-of-sale system with inventory functions, a separate labeling tool for rail tray service, or a procurement module). All of these are captured by "Competing Solution." The worldwide territory means the restriction applies even if Peisain expands outside the northeastern U.S. The "develop" language prevents Peisain from building in-house solutions to complement or replace GalleyPlan.

**Recommended fix.** Narrow the clause to: (a) limit "Competing Solution" to solutions that perform the same core functions as the specific Modules Peisain has licensed (i.e., airline catering production planning and allergen labeling), excluding general-purpose inventory, procurement, or POS systems; (b) limit the restriction to Peisain's flight kitchen operations (not all Affiliates' food service operations); (c) limit Territory to the northeastern United States or the specific Facilities; and (d) carve out Peisain's right to develop internal tools that do not replicate the full scope of a licensed Module.

---

## ISSUE 3 – Allergen Labeling Module Rejection Remains Unresolved; Amendment Proceeds Without Addressing It

**Where:** Amendment No. 1, Recital C; SLA § 4.3–4.4; Amendment No. 1 § 4.3

**The situation.** Recital C of Amendment No. 1 acknowledges that Daidoux issued a Delivery Notice for the Allergen Labeling Module on April 6, 2026 (release 7.4.2), that Peisain rejected it on May 19, 2026 (citing incorrect special-meal designations for gluten-intolerant and nut-free codes at JFK and Logan), and that "Licensee maintains that the Allergen Labeling Module has not been accepted." The Amendment then states: "Each Party reserves all of its rights under the Agreement with respect to the Allergen Labeling Module."

The Amendment proceeds to add the Albany Facility and contemplates acceptance of the Allergen Labeling Module for Albany (milestone payment of $11,000 in Annex 2). Amendment § 4.3 provides that SLA §§ 4.3 and 4.4 apply to Albany acceptance.

**Why it matters.**

1. **Status ambiguity.** It is unclear whether Daidoux has issued a corrected Delivery Notice (the "re-test" under SLA § 4.4) for the original five Facilities. If it has, the 30-day acceptance window is running. If it has not, the module is in limbo. Peisain should confirm the current status in writing.

2. **Termination right at stake.** Under SLA § 4.4, if the module fails a *second* acceptance test, Peisain may terminate the Agreement in its entirety (because the Allergen Labeling Module is specifically named). This is Peisain's most powerful leverage point. The Amendment's "reservation of rights" language preserves it, but Peisain should be aware that any further delay or informal "acceptance" (e.g., using the module in production without a formal acceptance) could be argued to waive the right. Note SLA § 4.3: "Use of a Module in live production during the acceptance testing period shall not by itself constitute acceptance" – this protects Peisain, but only during the *testing period*.

3. **Albany implementation risk.** If the Allergen Labeling Module is still defective at the original five Facilities, implementing it at Albany compounds the risk. Peisain should ensure that the Albany acceptance test set (Amendment § 4.3, referencing Schedule B ¶ 3) is not diluted and that the 100% accuracy standard for 500+ meal specifications applies.

**Recommended fix.** (a) Request written confirmation from Daidoux of the current status of the Allergen Labeling Module re-test for the original five Facilities, including whether a second Delivery Notice has been issued and the applicable acceptance deadline. (b) Do not allow the module to be used in live production at any Facility until formal acceptance is documented. (c) Ensure the Albany acceptance criteria are not relaxed. (d) Calendar the second-failure termination right so it is not inadvertently waived.

---

## ISSUE 4 – Liability Cap and Consequential Damages Exclusion Inadequate for Food Safety Risk

**Where:** SLA § 10.2 (consequential damages exclusion); SLA § 10.3 (cap); SLA § 10.4 (exceptions)

**The problem.** The cap is "fees paid or payable by Licensee under this Agreement in the twelve (12) months preceding the event" (§ 10.3). With the Albany addition, that is approximately $544,000 ($486,000 + $58,000) plus any implementation fees in the period. Consequential damages – lost profits, revenue, business, goodwill – are excluded (§ 10.2).

The exceptions in § 10.4 (gross negligence, fraud, willful misconduct, indemnification, confidentiality breach, payment obligations) are narrow. An incorrect allergen label resulting from ordinary negligence in the software's derivation logic would fall within the cap and the consequential damages exclusion.

**Why it matters.** If an incorrect label causes a passenger medical event, Peisain faces: direct medical/liability costs, airline customer indemnification claims, lost contracts, regulatory fines, and reputational damage. The vast majority of these are "consequential" or "lost profits" and are excluded. Even direct damages are capped at ~$544,000. Peisain's insurance (if any) may not cover software-caused errors, and Daidoux's technology E&O policy ($5M per § 14.1(b)) is Daidoux's, not Peisain's – Peisain would need to pursue Daidoux's insurer through a claim, subject to the contractual cap.

**Recommended fix.** (a) Seek a super-cap or uncapped liability for defects in the Allergen Labeling Module that result in incorrect Label Outputs (i.e., treat them as outside the consequential damages exclusion). (b) At minimum, raise the general cap to 2–3x annual fees. (c) Confirm that Peisain's own insurance program (product liability, cyber) adequately covers software-caused labeling errors, and that the policy does not exclude losses caused by a third-party vendor's software. (d) Ensure the airline customer agreements do not impose uncapped indemnification on Peisain for labeling errors that Peisain cannot pass through to Daidoux due to the cap.

---

## ISSUE 5 – Automatic Renewal With a Narrow 30-Day Non-Renewal Window

**Where:** SLA § 12.2

**The problem.** The Agreement auto-renews for successive 3-year terms unless either party gives written notice of non-renewal "not more than two hundred ten (210) days and not less than one hundred eighty (180) days before the expiration of the then-current term." That is a 30-day window. The Initial Term expires January 11, 2029. The non-renewal notice window is approximately July 5, 2028 through August 4, 2028.

**Why it matters.** If Peisain misses the window (e.g., the responsible person changes, or the issue is not calendared), it is locked in for another 3 years at the same fee, with the exclusivity clause (§ 3.5) continuing. Combined with Issue 2, this creates a significant strategic lock-in.

**Recommended fix.** (a) Calendar the non-renewal notice deadline immediately (target: July 2028). (b) Negotiate an extension of the window (e.g., 180–120 days before expiration, giving a 60-day window) or a requirement that Daidoux send a renewal reminder 270 days before expiration. (c) Consider negotiating a fee escalation cap for renewal terms (currently the fee is flat – § 12.2 says the Annual License Fee "shall apply during each Renewal Term" – which is favorable, but confirm this is not overridden by a future amendment).

---

## ISSUE 6 – DPA Excludes Personal Data from the SLA's Confidentiality Regime

**Where:** DPA § 9.2; SLA § 8.1; SLA § 16.3(b)

**The conflict.** SLA § 8.1 expressly includes "passenger and crew personal information" in Licensee's Confidential Information. DPA § 9.2 states: "Personal Data processed under this Addendum shall be governed **solely** by this Addendum and shall **not** constitute Confidential Information for any purpose of the Agreement." Under SLA § 16.3(b), the DPA prevails for Personal Data.

**Why it matters.** The SLA's confidentiality regime provides: 5-year post-term survival (longer for trade secrets) (§ 8.7); equitable relief without bond (§ 8.6); and a broad definition capturing information a "reasonable person would understand to be confidential" (§ 8.1). By excluding Personal Data from this regime, Peisain loses these protections for passenger and crew data. Instead, Peisain relies on the DPA's own provisions: the prohibited-processing restrictions (§ 3.2), security measures (§ 5, Annex 2), breach notification (§ 8), and audit rights (§ 10). The DPA does not contain an express equitable relief provision or a survival period as long as the SLA's confidentiality clause.

**Recommended fix.** Add a provision to the DPA (or a side letter) confirming that, in the event of unauthorized disclosure of Personal Data, Peisain is entitled to seek injunctive relief without bond, mirroring SLA § 8.6. Confirm that the DPA's survival provisions (§ 13.2) adequately cover post-termination protection of Personal Data.

---

## ISSUE 7 – Data Export Window (90 Days) May Be Shorter Than Transition Period (6 Months)

**Where:** SLA § 7.4; SLA § 12.6

**The problem.** Section 7.4 requires Daidoux to make Licensee Data available for export "for ninety (90) days after expiration or termination." After 90 days, Daidoux "shall securely delete all Licensee Data." Section 12.6 provides up to six (6) months of transition assistance. If Peisain uses the full transition period, the data export window closes at 90 days – three months before the transition ends.

**Why it matters.** Peisain's recipe databases, airline customer specifications, and production history are critical operational assets. If Peisain delays the export until late in the transition (e.g., to capture the most current data), Daidoux may have already deleted it. The DPA's deletion provisions (§ 12.2) are consistent with this – Personal Data in backups is deleted within 90 days per the backup rotation.

**Recommended fix.** (a) Export all Licensee Data within 30 days of any termination or expiration, well before the 90-day deadline. (b) Negotiate an extension of the export window to match the transition period (6 months), or at minimum 180 days. (c) Confirm that the export format is truly usable (machine-readable, complete, with audit trails per Quality Agreement § 9.3).

---

## ISSUE 8 – DPA Does Not Address GDPR or Other Non-U.S. Data Protection Laws

**Where:** DPA § 1.1(a) ("Applicable Data Protection Laws"); DPA § 11.3

**The gap.** "Applicable Data Protection Laws" is defined as U.S. federal, state, and local laws only (NY SHIELD, MA 201 CMR 17, state breach notification laws, CCPA). GDPR, UK GDPR, and other international regimes are not included. Section 11.3 provides that if Peisain "notifies Licensor in writing that a non-U.S. data protection law applies," the parties "shall negotiate in good faith any supplemental terms." This is not a binding commitment to implement specific safeguards (e.g., Standard Contractual Clauses, a GDPR-compliant DPA, or transfer impact assessments).

**Why it matters.** Peisain serves regional airlines. If any of those carriers operate intra-EU or transatlantic flights whose passengers are EU/UK residents, GDPR may apply to the processing of those passengers' data (name, seat, special meal requests revealing health or religious information). The DPA's current terms do not provide the processor obligations GDPR Article 28 requires. Peisain, as controller, could face regulatory exposure if it cannot demonstrate adequate processor terms.

**Recommended fix.** (a) Identify whether any of Peisain's airline customers carry EU/UK residents on flights served from the Facilities. (b) If yes, negotiate a GDPR Module or SCCs as an addendum to the DPA before those data flows begin. (c) At minimum, amend DPA § 11.3 to commit Daidoux to implementing standard contractual clauses or equivalent transfer mechanisms within a specified timeframe upon Peisain's request, rather than merely "negotiating in good faith."

---

## ISSUE 9 – Emergency Changes Can Be Deployed Without Advance Testing or During Peak Production

**Where:** Quality Agreement § 6.2(c) (Emergency Change definition); § 6.3 (notice); § 6.4 (deployment windows); SLA § 5.5 (DPA § 5.5 – non-production environment for major releases only)

**The problem.** An "Emergency Change" is one that "must be deployed promptly to correct a Critical Defect or a security vulnerability" (Quality Agreement § 6.2(c)). For Emergency Changes, Daidoux need only notify Peisain "as soon as practicable, and in any event before deployment where possible and otherwise within twenty-four (24) hours **after** deployment" (§ 6.3). Deployment windows (§ 6.4) apply only to non-Emergency Changes. The non-production testing environment (Quality Agreement § 5.5) is required only for "major releases."

**Why it matters.** If Daidoux classifies a change as "Emergency" and deploys it at 3 AM during peak final-count processing (02:00–06:00 ET, which § 6.4 specifically identifies as a protected period for non-emergency changes), Peisain has no advance notice, no opportunity to test, and no contractual right to block the deployment. If the emergency change introduces a new defect in allergen labeling, Peisain is operating with compromised software during its most time-sensitive production window.

**Recommended fix.** (a) Require that no Emergency Change affecting the Allergen Labeling Module or any Label Output template be deployed during the 02:00–06:00 ET window without Peisain's Quality Contact's prior approval, even if that delays the fix by a few hours. (b) Require that Emergency Changes be tested in the non-production environment before deployment, even if briefly. (c) Limit the "Emergency" classification to changes that correct an active Critical Defect (under the *SLA's* definition, if Issue 1 is resolved) or an actively exploited security vulnerability – not to any change Daidoux deems urgent.

---

## ISSUE 10 – Source Code Escrow: Verify Completion

**Where:** SLA § 13.4; Kickoff Minutes § 13.1, Action Item 17

**The obligation.** Daidoux was required to deposit source code with an escrow agent within 60 days of the Effective Date (by March 13, 2026). The kickoff minutes confirm Daidoux "has engaged an escrow agent" and that a draft three-party agreement was to be circulated by February 6, 2026. No document in the folder confirms the deposit was actually made or the escrow agreement executed.

**Why it matters.** The escrow is Peisain's primary protection against Daidoux's insolvency or discontinuance of support. If the escrow was never completed, Peisain has no access to source code if Daidoux fails. The SLA also requires updates to the deposit within 30 days of each major release (§ 13.4).

**Recommended fix.** Request confirmation from Daidoux (in writing) that: (a) the three-party escrow agreement has been executed; (b) the initial source code deposit was made by March 13, 2026; and (c) the deposit has been updated for each major release since then. If the escrow was not completed, this is a material breach of SLA § 13.4 and should be raised immediately.

---

## ISSUE 11 – "Northeastern United States" Is Undefined; License Scope May Not Cover Future Expansion

**Where:** SLA § 2.1; SLA § 1.13; SLA § 2.6

**The problem.** The license is granted for "the Facilities located in the northeastern United States" (§ 2.1). "Facilities" means those listed in Schedule A (§ 1.13). Schedule A (as amended) lists six facilities in NY, NJ, MA, and CT. "Northeastern United States" is not defined. If Peisain opens a facility in, e.g., Pennsylvania, Virginia, or New Hampshire, it is unclear whether the existing license extends to it or whether a new Amendment (and fee) is required under § 2.6.

**Why it matters.** Peisain may want the flexibility to add facilities in adjacent states without renegotiating. The current structure requires an Amendment for any addition (§ 2.6), which gives Daidoux leverage to increase fees.

**Recommended fix.** Define "northeastern United States" in the Agreement (e.g., by listing specific states: NY, NJ, CT, MA, RI, VT, NH, PA, DE) to remove ambiguity. Alternatively, negotiate a provision that allows Peisain to add facilities within a defined geographic area by notice (rather than Amendment), with a per-facility fee schedule agreed in advance.

---

## ISSUE 12 – Press Release Is Now Outdated (Five Kitchens vs. Six)

**Where:** Press Release §§ 1, 2, 14.2; Amendment No. 1, Annex 1

**The issue.** The press release (January 27, 2026) states the agreement covers "five" kitchens and lists them. Amendment No. 1 (June 18, 2026) added the Albany Kitchen, making it six. The press release remains publicly available.

**Why it matters.** This is low-risk but could cause confusion if airline customers, regulators, or prospective Daidoux customers reference the press release. More practically, if Peisain's airline customers conduct due diligence and see the press release, the discrepancy is minor but unprofessional.

**Recommended fix.** No contractual action required. If the press release is being used in any customer-facing materials, update it or issue a brief supplemental note. Confirm that Daidoux has not issued any additional publicity referencing the five-kitchen scope without Peisain's approval (SLA § 16.14).

---

## ISSUE 13 – DPA Subprocessor Objection Dead-End

**Where:** DPA § 6.2

**The problem.** If Peisain objects to a new subprocessor and the parties cannot resolve the objection within 30 days, "Licensor shall not engage the Subprocessor to process Personal Data." There is no further mechanism: no termination right for Peisain, no fee adjustment, no requirement that Daidoux find an alternative subprocessor within a specified time, and no consequence if Daidoux cannot perform without the objected subprocessor.

**Why it matters.** If Daidoux's primary hosting provider (e.g., Northline Cloud Services) needs to be replaced and Peisain objects (perhaps due to a data center location change), Daidoux is blocked from engaging the replacement. But the DPA does not say what happens next. Daidoux could argue force majeure or material breach by Peisain. Peisain could argue Daidoux is in breach for failing to provide the service. The result is uncertainty.

**Recommended fix.** Add a provision that if the parties cannot resolve a subprocessor objection within 30 days and Daidoux cannot perform without the subprocessor, either party may terminate the affected services (or the Agreement) with a pro-rata refund, without penalty. Alternatively, provide that Peisain's objection must be based on reasonable data protection grounds (which § 6.2 already requires) and that if Daidoux demonstrates equivalent protection, Peisain's objection shall be deemed resolved.

---

## ISSUE 14 – Quality Agreement § 3.5 Disputed Classification: Favorable but Underutilized

**Where:** Quality Agreement § 3.5

**The provision.** "Pending resolution, Licensor shall work on the Defect at the classification and priority proposed by Licensee."

**Why it matters (positively).** This is a useful protection: if Peisain classifies a defect as Critical (or Priority 2) and Daidoux disagrees, Daidoux must still respond at Peisain's proposed level while the dispute is pending. This partially mitigates Issue 1 – Peisain can continue to *propose* Critical classification for incorrect labels, and Daidoux must work at that level pending resolution. However, if Daidoux consistently reclassifies and the dispute is "resolved" in Daidoux's favor, the lower service levels apply going forward.

**Recommended fix.** No change needed to the text, but Peisain should adopt an internal protocol: always propose the highest appropriate classification for Label Output defects, document the rationale in the help desk ticket, and track any reclassifications by Daidoux. If a pattern emerges, raise it at Quality Review Meetings and in the dispute escalation process (SLA § 15).

---

## ISSUE 15 – SLA § 16.14 Publicity: Confirm Ongoing Compliance

**Where:** SLA § 16.14; Press Release § 8

**The provision.** Neither party may issue a press release or use the other's name/logo without prior written approval, "except that Licensor may identify Licensee as a customer in customer lists after the first Module has gone live, subject to Licensee's reasonable brand guidelines."

**Why it matters.** Daidoux has a unilateral right to list Peisain as a customer once the first module is live. If any module has been accepted (even if the Allergen Labeling Module has not), Daidoux may be using Peisain's name in sales materials. Peisain should confirm: (a) whether any module has been formally accepted (triggering the customer-list right); (b) what brand guidelines Peisain has communicated; and (c) whether Daidoux is compliant.

**Recommended fix.** Send a brief written confirmation to Daidoux of Peisain's brand guidelines (logo usage, name format, any restrictions on context). Request confirmation of whether Daidoux is currently listing Peisain as a customer and, if so, that it is doing so in compliance with § 16.14.

---

## SUMMARY TABLE

| # | Issue | Severity | Primary Document(s) |
|---|-------|----------|---------------------|
| 1 | Critical Defect redefined to exclude allergen label errors | **High** | Quality Agreement § 3.1; SLA § 1.8, § 16.3(c) |
| 2 | Exclusivity clause overly broad | **High** | SLA § 3.5, § 1.7, § 1.27 |
| 3 | Allergen Labeling Module rejection unresolved | **High** | Amendment No. 1, Recital C; SLA § 4.4 |
| 4 | Liability cap inadequate for food safety risk | **High** | SLA § 10.2, § 10.3 |
| 5 | Auto-renewal with 30-day window | **Medium** | SLA § 12.2 |
| 6 | Personal Data excluded from confidentiality regime | **Medium** | DPA § 9.2; SLA § 8.1 |
| 7 | Data export window shorter than transition period | **Medium** | SLA § 7.4, § 12.6 |
| 8 | No GDPR / international data protection terms | **Medium** | DPA § 1.1(a), § 11.3 |
| 9 | Emergency changes deployable without testing or during peak | **Medium** | Quality Agreement § 6.2(c), § 6.3, § 6.4 |
| 10 | Source code escrow – verify completion | **Medium** | SLA § 13.4; Kickoff Minutes § 13.1 |
| 11 | "Northeastern United States" undefined | **Low** | SLA § 2.1, § 1.13 |
| 12 | Press release outdated (5 vs. 6 kitchens) | **Low** | Press Release; Amendment No. 1 |
| 13 | Subprocessor objection dead-end | **Low** | DPA § 6.2 |
| 14 | Disputed classification protocol (favorable – use it) | **Informational** | Quality Agreement § 3.5 |
| 15 | Publicity / customer-list right – confirm compliance | **Low** | SLA § 16.14 |

---

*This memorandum is based solely on the six documents in the matter folder. It does not address Peisain's airline customer agreements, insurance policies, or internal food safety procedures, all of which should be reviewed in connection with Issues 4 and 8.*