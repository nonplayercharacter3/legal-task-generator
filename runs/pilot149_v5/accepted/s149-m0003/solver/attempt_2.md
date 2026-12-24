# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Nailus Technical Fabrics, Inc. – Software License Agreement with Vosand Systems LLC: Issue Identification and Recommended Fixes

---

## Scope

I have reviewed all ten documents in the matter folder: (1) Software License Agreement (the "Agreement"), (2) Order Form No. 1 (the "Order Form"), (3) Service Level Schedule (the "SLS"), (4) Data Processing Addendum (the "DPA"), (5) Quality Agreement (the "QA"), (6) Amendment No. 1, (7) Vosand Fee Adjustment Notice dated December 18, 2026, (8) Parent Guaranty dated March 16, 2026, (9) License Agreement Prior Draft v2 (circulated February 9, 2026, marked "subject to contract"), and (10) Implementation Kickoff Minutes dated March 10, 2026.

The Prior Draft is not a binding document and I have used it only to identify what changed between negotiation and execution. The Fee Adjustment Notice is a unilateral notice under Section 5.6 of the Agreement, not an amendment.

---

## Issue 1 – Platform Commitment (S-3) Creates a 24-Month Lock-Out Even After Licensor-Initiated Termination

**Where:** Order Form, Special Term S-3.

**The problem.** S-3 provides that "during the Term and for twenty-four (24) months following the expiration or termination of the Agreement **for any reason**," Nailus and its Affiliates may not "use, license, develop in-house or procure from any person other than Licensor any manufacturing execution, production analytics or quality inspection software, for use at any facility owned or operated by Licensee or its Affiliates anywhere in the world."

The phrase "for any reason" captures every termination scenario, including:

- Licensor's termination under Section 10.1(c) of the Amendment (IP infringement – Licensor determines no remedy is commercially reasonable and terminates the license);
- Licensor's termination for non-payment under Section 12.5 (even if the dispute was later resolved in Nailus's favor);
- Nailus's termination for Chronic Failure under SLS Section 11.3;
- Nailus's termination for Licensor's material breach under Section 12.3.

In the first scenario, the result is particularly acute: Licensor terminates the license because it cannot clear an IP cloud, and then S-3 prevents Nailus from procuring a replacement MES system from any other vendor for 24 months. A manufacturing operation cannot run without an MES for two years. The clause also extends to all Nailus Affiliates and all facilities worldwide, not just the two Licensed Sites, and covers in-house development – so Nailus cannot even build its own solution.

**Why it matters.** This is the single most commercially restrictive clause in the agreement package. It converts what should be a remedy (termination) into a penalty (24 months without alternative software). It also weakens Nailus's negotiating position in any future dispute because the cost of walking away is extremely high.

**Recommended fix.** Amend S-3 to provide that the post-termination restriction does not apply where:
(a) the Agreement is terminated by Licensor (for any reason, including under Section 10.1(c) as amended);
(b) the Agreement is terminated by Nailus for Licensor's material breach, Chronic Failure, or failure to meet acceptance criteria; or
(c) Licensor fails to perform its obligations under Section 13.2 (Transition Assistance).

At minimum, the restriction should be limited to the Licensed Sites (not all Nailus facilities worldwide) and should exclude in-house development.

---

## Issue 2 – Direct Conflict Between DPA Section 9.4 and Agreement Section 11.4(c) on Liability Cap

**Where:** DPA, Section 9.4; Agreement, Section 11.4(c).

**The problem.** DPA Section 9.4 states: "Each party's liability arising out of or in connection with this DPA is subject to Section 11 of the Agreement." Agreement Section 11.4(c) states that the limitations and exclusions in Sections 11.1 (indirect damages exclusion) and 11.3 (liability cap) "do not apply to… (c) any liability of either party arising under the Data Processing Addendum."

These two provisions are directly contradictory. DPA Section 9.4 says Section 11 applies in full to DPA liability. Agreement Section 11.4(c) says Section 11's cap and exclusions do NOT apply to DPA liability.

**Why it matters.** Under the order of precedence (Agreement Section 1.3), the Agreement body prevails over the DPA. So Section 11.4(c) controls: DPA liability is uncapped and the indirect damages exclusion does not apply. This is favorable to Nailus (it can recover consequential damages for a data breach, and there is no cap). However, the conflict creates ambiguity that Vosand could exploit in a dispute, arguing that DPA Section 9.4 was a later, more specific expression of the parties' intent on this point. In a biometric data breach involving statutory damages (e.g., under a state biometric privacy law), the difference between capped and uncapped liability could be the difference between a manageable and an existential financial exposure.

**Recommended fix.** Delete DPA Section 9.4 in its entirety, or replace it with: "Each party's liability arising out of or in connection with this DPA is subject to Section 11 of the Agreement, except that Section 11.4(c) applies." This removes the ambiguity while preserving the Agreement's carve-out.

---

## Issue 3 – DPA Section 9.2: Overly Broad Controller Indemnity for Biometric Privacy

**Where:** DPA, Section 9.2.

**The problem.** Section 9.2 requires Nailus (as Controller) to indemnify Vosand (as Processor) for "all claims, demands, suits, fines, penalties, statutory damages, settlements and other Losses arising out of or relating to… (b) the collection of Operator Biometric Data and the lawfulness of the processing of Operator Biometric Data, including any claim by an Authorized User, a class of Authorized Users or a governmental authority alleging a failure to provide notice, obtain consent or release, publish a retention policy or otherwise comply with Biometric Privacy Laws."

The indemnity is triggered by any claim "arising out of or relating to" biometric data processing. It is not limited to claims caused by Nailus's own breach. Compare with DPA Section 9.1 (Processor indemnity), which is limited to claims "to the extent caused by Processor's or any Subprocessor's breach of this DPA or of Applicable Data Protection Law."

**Why it matters.** If Vosand fails to implement the Annex 2 technical safeguards (e.g., fails to encrypt biometric templates at rest, or transmits raw fingerprint images to its support environment in contravention of Annex 2, item 3), and a data breach results in a class action by Nailus's operators, Section 9.2(b) would require Nailus to indemnify Vosand for that claim – even though the breach was caused by Vosand's own failure. Simultaneously, Section 9.1 would require Vosand to indemnify Nailus. The net result depends on the relative sizes of the cross-claims, but the structure forces Nailus to defend and indemnify its own vendor for the vendor's misconduct.

The reference to "statutory damages" is particularly concerning. Under some state biometric privacy statutes (e.g., Illinois BIPA), statutory damages are $1,000 (negligent) to $5,000 (willful) per violation. A single fingerprint scan that lacks proper consent could constitute a separate violation. For a workforce of hundreds of operators scanning multiple times per shift, the theoretical exposure is enormous.

**Recommended fix.** Amend DPA Section 9.2(b) to add a causation limitation: "…arising out of or relating to the collection of Operator Biometric Data and the lawfulness of the processing of Operator Biometric Data, **to the extent caused by Controller's breach of this DPA or of Applicable Data Protection Law**." This mirrors the structure of Section 9.1 and ensures each party bears the consequences of its own breach.

---

## Issue 4 – Asymmetric Assignment Rights (Agreement Section 15.2)

**Where:** Agreement, Section 15.2; Section 1.1 (definition of "Permitted Assignee").

**The problem.** Section 15.2 prohibits Nailus from assigning without Licensor's consent (not to be unreasonably withheld) but permits Licensor to assign to any "Permitted Assignee" without consent. "Permitted Assignee" is defined as: (i) any Affiliate of Licensor; (ii) any successor to all or substantially all of Licensor's business or assets to which the Agreement relates; or (iii) **any person that assumes in writing Licensor's obligations under this Agreement**.

Category (iii) is extremely broad. It allows Vosand to assign the Agreement to any entity – a competitor, a shell company, a financially weaker entity – so long as that entity signs a written assumption. There is no requirement of equivalent financial strength, no right of consent, and no termination right for Nailus.

**Why it matters.** The entire risk allocation in this agreement package (the Parent Guaranty, the insurance requirements in Section 14.1, the service levels) is underwritten on the assumption that Vosand Systems LLC – backed by Vosand Group Holdings – is the counterparty. If Vosand assigns to an unknown entity with no credit support, Nailus's remedies (service credits, termination, damages) become practically worthless because the assignee may lack the resources to pay.

The Parent Guaranty (Section 5.1(b)) provides that the Guarantor's obligations are not affected by "any… novation… of the Agreement," which should preserve the Guaranty after an assignment. But this is not entirely clear: an assignment is not technically a novation (the original obligor remains liable unless expressly released), and the Guaranty guarantees "the Licensor's obligations" – if the Licensor assigns and is released, the referent of the guaranty shifts.

**Recommended fix.** Amend Section 15.2 to provide that:
(a) Licensor may assign only to a Permitted Assignee that has net worth or credit support (including a guaranty) no less favorable to Nailus than the existing Parent Guaranty;
(b) Nailus has the right to terminate the Agreement (with a pro rata refund) if Licensor assigns to a Permitted Assignee that does not meet the financial standard in (a); and
(c) any assignment does not relieve Licensor of its obligations unless the assignee expressly assumes them AND the Parent Guarantor confirms in writing that the Guaranty continues.

---

## Issue 5 – Conflict Between Security Patch Timeline (SLS Section 8.5) and Quality Agreement Revalidation Requirement (QA Section 7.4)

**Where:** SLS, Section 8.5; QA, Sections 7.4 and 7.5.

**The problem.** SLS Section 8.5 requires Licensor to "make available a patch or Workaround for any vulnerability in the Licensed Software rated critical under CVSS within fourteen (14) days" (30 days for high). QA Section 7.4 provides that "No Change that requires Revalidation shall be used in Live Production at an inspection station until the Revalidation has been completed and the results approved by Licensee's Quality Lead."

QA Section 7.5 extends Nailus's right to defer a "non-security Update" for Revalidation, but does not extend that right to security patches. So the question is: if a critical security patch affects the vision defect inspection module (and therefore requires Revalidation under QA Section 7.2), can Nailus be compelled to install it in Live Production within 14 days without completing Revalidation?

**Why it matters.** For a quality-critical inspection system, deploying an unvalidated change to Live Production risks producing incorrect defect classifications. If a security patch alters image processing parameters even slightly, the Detection Rate or False-Reject Rate could shift outside Acceptance Criteria. Installing without Revalidation could result in:
- Rolls being wrongly rejected (production loss);
- Defective rolls being released to customers (quality claim, potential recall);
- Loss of customer certifications (QA Section 10.2).

Conversely, delaying a critical security patch exposes Nailus's systems to exploitation.

**Recommended fix.** Amend QA Section 7.5 to provide: "Licensee's right to defer installation under Section 8.4 of the Service Level Schedule applies to any Update, including security patches, for the period reasonably needed to complete Revalidation under this Quality Agreement, provided that Licensee installs the patch in its test environment within the timeframe required by Section 8.5 of the Service Level Schedule and implements compensating controls in Live Production during the Revalidation period." This preserves the security timeline (patch available and tested within 14 days) while protecting quality (no unvalidated change in Live Production).

---

## Issue 6 – Ambiguity in "All Fees Paid for That Licensed Site" (Agreement Section 3.6)

**Where:** Agreement, Section 3.6; Order Form, Items 5 and 6.

**The problem.** Section 3.6 provides that if the Licensed Software fails acceptance after a second resubmission at a Licensed Site, Nailus may terminate with respect to that site and "receive a refund of all Fees paid for that Licensed Site." The Implementation Fees are clearly site-specific (M2/M3 for Greenville; M4/M5 for Dalton). But the Annual License Fee ($412,000) is a single amount covering both sites. There is no allocation formula.

**Why it matters.** If Greenville fails acceptance and Nailus terminates with respect to Greenville, what portion of the Annual License Fee is "paid for that Licensed Site"? A 50/50 split would be simple but may not reflect the actual value (Greenville has more lines, terminals, and inspection stations than Dalton – see Item 8). An allocation based on deployment quantities would be more equitable but is not specified. Without clarity, Vosand could argue that the Annual License Fee is not "for" any particular site and that no portion is refundable.

**Recommended fix.** Add a sentence to Section 3.6 (or to the Order Form) specifying the allocation method: "For purposes of this Section 3.6, the Annual License Fee shall be allocated between Licensed Sites in proportion to the number of deployment units (production lines + operator log-in terminals + inspection stations) at each site as set out in Item 8 of the Order Form." Based on current quantities, Greenville has 14+120+10=144 units and Dalton has 9+80+6=95 units, so the allocation would be approximately 60.3%/39.7%.

---

## Issue 7 – Transition Assistance at Undefined "Then-Current Professional Services Rates" (Agreement Section 13.2)

**Where:** Agreement, Section 13.2; Fee Adjustment Notice, Section 4.2(d).

**The problem.** Section 13.2 provides that transition services beyond the return of Licensee Data "shall be charged at Licensor's then-current professional services rates." These rates are not defined anywhere in the agreement package. The Fee Adjustment Notice expressly confirms it does not address them (Section 4.2(d)).

**Why it matters.** If the relationship ends (for any reason), Nailus is entitled to up to six months of transition assistance. But the cost of that assistance (beyond data return) is open-ended. In a contested termination, Vosand could set professional services rates at a level that makes transition assistance prohibitively expensive, effectively forcing Nailus to either pay a premium or migrate without assistance. Given the Platform Commitment (S-3), transition is particularly important – Nailus needs help moving to an alternative system.

**Recommended fix.** Either:
(a) specify a cap on transition services rates in the Order Form (e.g., "not to exceed $[X] per hour for professional services"); or
(b) provide that the first [30/60] days of transition assistance are included in the Annual License Fee at no additional charge, with rates for any extension to be agreed in good faith and not to exceed Licensor's standard rates as published in its then-current professional services price list provided to Licensee at least 30 days before the transition begins.

---

## Issue 8 – Automatic Renewal for 60-Month Terms (Agreement Section 12.2)

**Where:** Agreement, Section 12.2; Order Form, Item 4.

**The problem.** The Initial Term is 60 months (Item 4). Section 12.2 provides for automatic renewal "for successive renewal terms, each equal in length to the Initial Term" (i.e., another 60 months each time), unless either party gives 90 days' non-renewal notice.

**Why it matters.** If Nailus misses the 90-day window (which falls on approximately December 1, 2030 for the Initial Term), it is locked in for another five years – until March 2036 – with the right to a 5% annual fee increase. Over two renewal cycles, the fee could compound to approximately $500,000+/year (at 5% annually). The 90-day notice period is reasonable in isolation, but the combination of a long notice period with a very long renewal term creates a "lock-in trap": the decision point comes 90 days before the end of a 5-year term, when Nailus may not yet have a viable alternative (particularly given S-3).

**Recommended fix.** This is a commercial decision rather than a legal defect, but I would recommend:
(a) Calendar the non-renewal notice deadline (December 1, 2030) immediately and set internal reminders at 180 days and 120 days before;
(b) In any future amendment, negotiate to reduce the Renewal Term to 12 or 24 months, or to reduce the non-renewal notice period to 180 days (giving more time to plan an exit); and
(c) Ensure that the S-3 fix recommended in Issue 1 above addresses the interaction between renewal and the Platform Commitment.

---

## Issue 9 – Severity 2 Coverage Gap on Weekday Evenings (SLS Section 3.2)

**Where:** SLS, Section 3.2; Section 5.1; Section 6.1.

**The problem.** Section 3.2 provides:
- (a) Business Hours (7 a.m.–7 p.m. ET, Business Days) coverage for all Incidents;
- (b) 24×7 coverage for Severity 1 affecting Live Production;
- (c) On-call coverage for Severity 2 affecting Live Production outside Business Hours, but only "on Saturdays, Sundays and public holidays" from 6:00 a.m. to 10:00 p.m. ET.

There is no express coverage for Severity 2 Incidents on weekday evenings (7:00 p.m.–6:00 a.m. on Monday through Friday). Section 6.1 provides that Incidents reported outside applicable hours of coverage are "logged at the start of the next period of coverage." So a Severity 2 Incident reported at 8:00 p.m. on a Tuesday would not be logged until 7:00 a.m. Wednesday – an 11-hour delay before the Response Time clock even starts.

**Why it matters.** Nailus operates production lines that run multiple shifts. A Severity 2 Incident (material degradation of a Critical Function, e.g., reduced inspection coverage or loss of reporting data) on a weekday evening is not an unusual scenario. The 11-hour logging delay, plus the 2-hour Response Time, means Nailus could be waiting 13 hours before a substantive response. During that time, production continues with degraded quality assurance.

**Recommended fix.** Amend SLS Section 3.2(c) to extend on-call coverage for Severity 2 Incidents affecting Live Production to all hours outside Business Hours (not just weekends and holidays), or alternatively provide that Severity 2 Incidents reported by telephone on weekday evenings are logged immediately (not deferred to the next Business Hours) and the Response Time runs from the time of the call.

---

## Issue 10 – Component Register Delivery: Cannot Confirm Compliance from the Documents

**Where:** Amendment No. 1, Section 3.2 (new Agreement Section 2.11(b)).

**The problem.** The Amendment requires Licensor to deliver the Component Register for the Greenville release "within twenty (20) Business Days after the Amendment Effective Date." The Amendment Effective Date is September 14, 2026. Twenty Business Days later is October 12, 2026. None of the documents in the folder evidence that the Component Register was delivered, nor that it was not.

**Why it matters.** The Component Register is the mechanism by which Nailus gains visibility into Third-Party Components (including open-source licenses and known vulnerabilities). Without it, Nailus cannot verify that the representations in Amendment Section 3.1 (new Section 2.10(b)) are being honored, cannot assess security vulnerability exposure (Annex A, item 9), and cannot fulfill its own obligations to customers' quality auditors (Agreement Section 14.3).

**Flag – cannot resolve from documents.** I recommend confirming with Garrett Ostrander (Project Manager) or Wesley Albrecht (Information Security) whether the Component Register was received by October 12, 2026. If not, this is a breach of the Amendment that should be noted and, if not cured, could support a claim under Section 12.3 (material breach with 30-day cure period).

---

## Issue 11 – Independent Security Audit Report: Cannot Confirm Delivery

**Where:** Agreement, Section 6.6; Kickoff Minutes, Section 8.6 and Action Item A15.

**The problem.** Section 6.6 entitles Nailus to a copy of Licensor's "most recent independent security audit report or certification relating to the Licensed Software and Support Services." At the kickoff meeting, Wesley Albrecht requested this report, and Dana Kowalczyk agreed to provide it (Action Item A15, due March 20, 2026). No document in the folder evidences that the report was delivered.

**Why it matters.** The security audit report is Nailus's primary tool for assessing whether Vosand's security program (Section 6.3) is adequate, particularly given the sensitivity of Operator Biometric Data. Without it, Nailus is flying blind on the security posture of the entity holding its employees' fingerprint templates.

**Flag – cannot resolve from documents.** Confirm with Wesley Albrecht whether the report was received. If not, send a formal request under Section 6.6.

---

## Issue 12 – Annual License Fee Not Allocated Between Sites; Phase 2 Non-Approval Creates Uncertainty

**Where:** Order Form, Items 5 and 11; Agreement, Section 12.6.

**The problem.** The Annual License Fee ($412,000, now $430,540) is a single amount covering both Licensed Sites. Item 11 provides that Phase 2 (Dalton) begins only on Nailus's written approval. If Nailus declines to approve Phase 2 (e.g., because Greenville performance is unsatisfactory), it continues to pay the full Annual License Fee for a site where no software is installed.

Section 12.6 (Partial Termination) provides for "equitable reduction" of the Annual License Fee, but it applies only to termination – not to a situation where a phase is simply not initiated.

**Why it matters.** If Greenville has chronic issues and Nailus decides to hold Phase 2, it is paying $430,540/year for software that is only deployed at one site. The per-site value is not specified, so Nailus has no contractual basis to demand a reduction.

**Recommended fix.** Add a provision to the Order Form stating: "If Phase 2 has not commenced within [180] days after acceptance at the Greenville, South Carolina plant, the Annual License Fee shall be reduced by [X]% for so long as Phase 2 remains uncommenced, reflecting the portion of the Licensed Software deployed at a single site." Alternatively, specify the per-site allocation of the Annual License Fee (as recommended in Issue 6).

---

## Issue 13 – DPA Subprocessor Termination Right Limited to "Affected Module" (DPA Section 7.3)

**Where:** DPA, Section 7.3; Annex 3.

**The problem.** If Nailus objects to a new Subprocessor and the objection cannot be resolved, and Vosand "cannot perform the Support Services without that Subprocessor, Controller may terminate the Agreement with respect to the affected module." The issue is that some Subprocessors support all modules. For example, Northlake Cloud Infrastructure LLC (Annex 3) hosts the Support Portal, which is used for all Incident logging, tracking, and reporting across all three modules. If Nailus objects to Northlake (or a replacement) and Vosand cannot operate without it, the "affected module" is arguably all three modules – but the termination right is drafted in the singular ("the affected module"), and Section 12.6 (Partial Termination) contemplates termination of a single module or site.

**Why it matters.** In the worst case, Nailus could be forced to either accept an objectionable Subprocessor or terminate the entire Agreement (losing the IP indemnity, the warranty, and the transition assistance that apply on a per-module basis). The drafting does not clearly support a whole-Agreement termination in this scenario.

**Recommended fix.** Amend DPA Section 7.3 to provide: "If Processor cannot perform the Support Services without that Subprocessor, Controller may terminate the Agreement with respect to the affected module or modules, or, if the Subprocessor's services are required for the performance of Support Services across all modules, Controller may terminate this Agreement in its entirety."

---

## Issue 14 – Acceptance Criteria Deadlock (QA Section 4.3)

**Where:** Quality Agreement, Section 4.3; Kickoff Minutes, Section 6.6.

**The problem.** Section 4.3 requires the parties to "agree the Acceptance Criteria in good faith" based on Nailus's customer quality requirements, Licensor's technical advice, and feasibility trial results. There is no mechanism for resolving a deadlock. If Vosand advises (under Section 4.2) that the minimum detectable defect size is 0.5mm, but Nailus's customer requires detection of 0.3mm defects, the parties are stuck. The only escalation path is the general dispute mechanism (Agreement Section 16.2), which is designed for contractual disputes, not technical disagreements about performance thresholds.

**Why it matters.** The Acceptance Criteria determine whether the vision defect inspection module passes Performance Qualification (QA Section 5.4), which is a gate to Go-Live (QA Section 5.7) and to acceptance (Agreement Section 3.6). A deadlock here delays the entire Phase 1 timeline and, by extension, Phase 2.

The feasibility trial (Kickoff Minutes, Section 6.6) is supposed to inform the criteria, but it is not a binding mechanism. If the trial shows the software cannot meet Nailus's customer requirements, there is no specified consequence.

**Recommended fix.** Add a provision to QA Section 4.3: "If the parties are unable to agree on the Acceptance Criteria within thirty (30) days after completion of the feasibility trial, either party may engage an independent expert in machine vision inspection, selected by mutual agreement or (failing agreement) appointed by [a named body], whose determination shall be final and binding. The costs of the expert shall be borne by the party whose position is further from the expert's determination." Alternatively, provide that if the Acceptance Criteria cannot be agreed, Nailus may terminate with respect to the vision defect inspection module and receive a pro rata refund.

---

## Issue 15 – Defect Model Administration Transfers to Nailus in Phase 3 (QA Section 7.6; Order Form Item 11)

**Where:** Quality Agreement, Section 7.6; Order Form, Item 11 (Phase 3 description).

**The problem.** Phase 3 (target June 30, 2027) includes "transfer of administration of the defect recognition models to Licensee's quality team." QA Section 7.6 then provides that following this transfer, "Licensee shall maintain that version control and Licensor shall support it as part of the Support Services."

This means that after Phase 3, Nailus is responsible for:
- Maintaining version control over Defect Models (training data records, approval records, validation references);
- Assessing its own Changes under QA Section 7.3;
- Ensuring Revalidation is completed before Live Production use (QA Section 7.4).

If Nailus makes a Change to a Defect Model (e.g., adjusts a threshold) without proper Revalidation, and defective product is released, the failure would be attributable to Nailus (as the party that made the Change), not to Vosand. The QA responsibility matrix (Section 3.2) confirms: "Revalidation following Licensee Changes – Licensor: C; Licensee: R, A."

**Why it matters.** This is a significant operational responsibility transfer. Nailus's quality team must have the technical competence to manage Defect Model versions, assess changes, and execute Revalidation protocols. The training under S-6 (4 sessions for quality personnel at Greenville, 3 at Dalton, plus a train-the-trainer program) may not be sufficient to build that competence. If the team is not ready at the Phase 3 transfer, Nailus could inadvertently introduce unvalidated changes.

**Recommended fix.**
(a) Add a "readiness gate" to Phase 3: the transfer of Defect Model administration shall not occur until Nailus's Quality Lead certifies in writing that its team has completed the required training and has successfully executed at least one full Change assessment and Revalidation cycle under Licensor's supervision.
(b) Provide a period of "shared administration" (e.g., 90 days post-transfer) during which Licensor remains jointly responsible for version control and Change assessment, with sole responsibility transferring only after the shared period.

---

## Issue 16 – Fee Adjustment Notice: Compliant but Worth Noting the Compounding Effect

**Where:** Fee Adjustment Notice, Sections 3 and 7; Agreement, Section 5.6.

**The problem (or rather, the observation).** The notice is compliant: 4.5% is below the 5% cap; the notice period (74 days from deemed receipt to the Adjustment Date) exceeds the 60-day requirement; it is the first adjustment in the 12-month period. No action is required for it to take effect.

However, the compounding effect over the 60-month Initial Term is significant. At the maximum 5% annually:

| Year | Annual License Fee |
|------|---|
| 1 (Mar 2026 – Mar 2027) | $412,000 |
| 2 (Mar 2027 – Mar 2028) | $432,600 |
| 3 (Mar 2028 – Mar 2029) | $454,230 |
| 4 (Mar 2029 – Mar 2030) | $476,942 |
| 5 (Mar 2030 – Mar 2031) | $500,789 |

Total fees over the Initial Term at maximum increases: approximately $2,276,561, versus $2,060,000 at the base rate – a difference of $216,561 (10.5% increase over the term). At the 4.5% rate actually notified for Year 2, the total would be slightly lower.

**Why it matters.** This is not a defect but a commercial consideration for budgeting. The fee adjustment right is one-directional (only Licensor can increase; there is no corresponding right for Nailus to demand a decrease for underutilization or service failures beyond Service Credits).

**Recommended fix.** None required for the current notice. For future renewals or amendments, consider negotiating a coll