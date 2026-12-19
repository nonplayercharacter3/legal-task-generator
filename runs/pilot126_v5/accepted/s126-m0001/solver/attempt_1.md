# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current]
**RE:** Zovath Veterinary Diagnostics, Inc. — Issues Identified in Kogein Systems Transaction Documents

---

## Issue 1: Rejection Notice Delivered Outside the Contractual Deadline — Risk of Deemed Acceptance

**Where:** Statement of Work No. 1, §5.2 (SOW); Rejection Letter, §1.2–1.3

**The problem.** SOW §5.2 provides that if Zovath does not deliver a Rejection Notice "within ten (10) Business Days after the Go-Live Date," the Go-Live Deliverables "shall be deemed accepted." The Go-Live Certificate states the Go-Live Date as October 26, 2026 (a Monday). Counting forward using the License Agreement's definition of Business Day (§1.5 — excludes Saturdays, Sundays, and New York bank holidays), the tenth Business Day falls on **November 9, 2026** (November 11, Veterans Day, is a New York bank holiday and is excluded). The Rejection Notice was delivered on **November 20, 2026** — the eighteenth Business Day after Go-Live. It is therefore **eleven days late** under the SOW.

**Why it matters.** If Kogein asserts deemed acceptance, the consequences under SOW §5.3 are: (a) Milestone 3 is achieved; (b) the $212,000 Milestone 3 payment becomes due; and (c) the 90-day Deliverables Warranty Period (SOW §10.1) begins to run, after which Zovath's warranty remedy for the Go-Live Deliverables expires. Kogein could also argue that Zovath's continued production use (SOW §5.6 carves out only use "by itself" as non-acceptance, but deemed acceptance under §5.2 is a separate mechanism) combined with the late notice constitutes acceptance.

**Mitigating factors.** Zovath's letter expressly disclaims acceptance (§1.4), cites §5.6, and reserves all rights (§8). Kogein has acknowledged the defects through its help desk tickets and has not yet disputed the rejection. There may be arguments for waiver, estoppel, or equitable tolling (e.g., if Kogein's failure to provide the hourly status updates required by Exhibit B §B.3 for Severity 1 issues contributed to Zovath's delayed identification of the full scope of Nonconformities). But these are fact-intensive and uncertain.

**Recommended fix.**
- Immediately notify Kogein in writing that Zovath treats the Rejection Notice as timely, citing Kogein's own failures (noncompliance with Exhibit B §B.3 status-update obligations; failure to monitor interfaces under Quality Agreement §6.6) as grounds for equitable tolling or waiver of the deadline.
- Preserve all evidence of when Zovath first identified each Nonconformity and when Kogein was aware of it, to support a tolling or estoppel argument.
- If Kogein disputes timeliness, consider whether License Agreement §10.2 (software warranty — 30-day cure for material nonconformity, then termination right) provides an independent remedy that does not depend on the SOW acceptance procedure. The §10.2 notice can be the Rejection Notice itself; if Kogein fails to correct within 30 days (by approximately December 20, 2026), Zovath may terminate the entire Agreement with a pro rata refund.

---

## Issue 2: Change of Control of Zovath's Parent Requires Kogein's Consent — Not Obtained

**Where:** License Agreement §14.2 and §1.6; Side Letter, Recitals C–D and §1.1

**The problem.** License Agreement §14.2 provides that "Any Change of Control of Licensee, **or of any entity that Controls Licensee**, shall be deemed an assignment of this Agreement by Licensee and requires the prior written consent of Licensor." Side Letter Recital B confirms that Zovath Holdings, LLC owns 100% of Zovath. Recital C describes the pending merger in which a wholly owned subsidiary of Ashcombe Animal Health Partners will merge into Holdings, with Holdings surviving. Post-merger, Ashcombe will control Holdings, which controls Zovath. This is a Change of Control of "an entity that Controls Licensee" under §1.6(b) (the pre-transaction holders of Holdings will no longer hold >50% of the surviving entity).

The Side Letter — which contemplates the merger and adds Site 3 in connection with it — **does not include Kogein's consent to the Change of Control** and does not address §14.2 at all.

**Why it matters.** If the merger closes without Kogein's prior written consent, Kogein may terminate the entire License Agreement on 30 days' notice (§14.2). This would deprive Zovath (and the post-merger entity) of the LIMS platform at all three sites, trigger the data return/destruction obligations (§6.5), and undermine the entire Side Letter arrangement for Site 3. Given that the Closing is expected in January 2027, this is an imminent risk.

**Recommended fix.**
- Before the Closing, obtain Kogein's written consent to the Change of Control, either as a standalone consent letter or as an amendment to the Side Letter. Frame it as a condition to the Site 3 activation.
- If Kogein resists, negotiate a provision in the Side Letter stating that Kogein's execution of the Side Letter (which expressly contemplates the merger in Recital C) constitutes its consent to the Change of Control under §14.2.
- Calendar the Closing date and ensure consent is in hand before it occurs.

---

## Issue 3: "Data Incident" Defined to Require Gross Negligence or Willful Misconduct — Liability Carve-Out Effectively Gutted

**Where:** Quality Agreement §2.4; License Agreement §1.2, §11.3(b), §8.4

**The problem.** License Agreement §11.3(b) carves "Licensor's liability arising from Data Incidents" out of both the consequential-damages exclusion (§11.1) and the liability cap (§11.2). This was presumably negotiated to give Zovath uncapped recovery for data breaches. However, §1.2 incorporates the Quality Agreement's definition of "Data Incident," which §2.4 limits to events "solely to the extent caused by the **gross negligence or willful misconduct** of Licensor or its Subcontractors or their respective personnel."

Ordinary negligence — a misconfigured interface, a failed backup job, a software defect that corrupts data, a patch applied without proper testing — does **not** constitute a Data Incident. For those events, Zovath is subject to the 12-month-fees liability cap and the exclusion of consequential damages (lost revenue, client notification costs, regulatory fines, reputational harm).

The Quality Agreement's separate "Security Event" definition (§2.9) is broader ("whether or not it is later determined to be a Data Incident") and carries its own notification and response obligations (§§9.2–9.8), but Security Events do **not** trigger the §11.3(b) liability carve-out.

**Why it matters.** For a veterinary reference laboratory, a data breach or corruption event caused by ordinary negligence could generate: regulatory notification obligations (state data breach laws), client and animal-owner notification costs, forensic investigation, credit monitoring, lost business, and potential class-action exposure. All of these are arguably "consequential" and would be excluded. Zovath's only recovery would be capped at roughly $684,000–$950,000 (12 months of fees). The insurance Kogein is required to carry (§15.1(c) — $5M cyber liability) may cover some of this, but Zovath is not an additional insured under Kogein's policies and has no direct claim against the insurer.

**Recommended fix.**
- Amend Quality Agreement §2.4 to remove the "gross negligence or willful misconduct" qualifier, so that Data Incident covers any unauthorized access, loss, corruption or destruction of Customer Data caused by Licensor's or its Subcontractors' negligence (including ordinary negligence).
- Alternatively, add a new carve-out in License Agreement §11.3 for "Licensor's liability arising from Security Events that result in actual loss, corruption or unauthorized disclosure of Customer Data," without the gross-negligence threshold.
- If Kogein resists, at minimum negotiate that the cyber liability insurance (§15.1(c)) names Zovath as an additional insured or that Kogein's insurance proceeds are available to Zovath for Data Incident / Security Event losses.

---

## Issue 4: Split Governing Law and Forum — SOW in Texas, License Agreement in Delaware

**Where:** SOW §9.1–9.2 (Texas law; Travis County, Texas courts); License Agreement §16.1–16.2 (Delaware law; Wilmington, Delaware courts); Side Letter §9.3 (incorporates License Agreement §16, i.e., Delaware)

**The problem.** The SOW expressly selects Texas law and exclusive jurisdiction in Travis County, Texas. The License Agreement selects Delaware law and exclusive jurisdiction in Wilmington, Delaware. The Side Letter follows the License Agreement (Delaware). The order of precedence in License Agreement §2.3 gives the SOW priority "with respect to the Services."

This creates a split: a dispute about the implementation Services (e.g., whether Kogein breached the SOW by delivering defective interfaces) is governed by Texas law in Texas courts, while a dispute about data ownership, confidentiality, IP, or the license itself is governed by Delaware law in Delaware courts. A single factual scenario (e.g., the PCR interface misassigning results) could implicate both the SOW (Services defect) and the License Agreement (Customer Data integrity, software warranty under §10.2), forcing Zovath to litigate in two forums under two bodies of law.

**Why it matters.** Texas and Delaware differ on issues material to this dispute: the economic loss rule, the availability of certain remedies, statute of limitations periods, and the treatment of disclaimer and limitation-of-liability clauses. The split also increases Zovath's litigation cost and complexity and gives Kogein a tactical advantage (it is a Texas company; Zovath is in Ohio/Delaware).

**Recommended fix.**
- Negotiate an amendment conforming SOW §9 to the License Agreement's governing law and forum (Delaware / Wilmington). If Kogein insists on Texas for the SOW, at minimum add a provision permitting Zovath to bring all related claims (including License Agreement claims arising from the same facts) in a single forum.
- In the interim, be aware that any demand letter or complaint regarding the SOW defects should be drafted with the Texas forum in mind, while License Agreement claims (e.g., §10.2 termination) should reference Delaware.

---

## Issue 5: One-Sided Assignment Right in Favor of Kogein

**Where:** License Agreement §14.1

**The problem.** Zovath may not assign the Agreement without Kogein's prior written consent. Kogein may assign "to any person without the consent of Licensee," with only after-the-fact written notice. There is no requirement that the assignee have comparable financial strength, technical capability, or security certifications.

**Why it matters.** Zovath has invested in validation, training, interface development, and data migration tied to Kogein's specific platform and hosting environment. If Kogein is acquired by, or assigns to, a competitor of Zovath's clients, a financially weaker entity, or a company with inferior security practices, Zovath has no contractual right to object or terminate. The Customer Data (including client and animal-owner information) would transfer to the new party.

**Recommended fix.**
- Amend §14.1 to require that any assignee: (a) have net worth or credit support no less than Kogein's; (b) assume all of Kogein's obligations in writing; (c) maintain the same security certifications (SOC 2, ISO 27001); and (d) not be a direct competitor of Zovath or its clients. Give Zovath the right to terminate (with pro rata refund) if Kogein assigns to a party that does not meet these criteria.
- At minimum, add a requirement that Kogein give Zovath 30 days' **prior** (not after-the-fact) notice of any proposed assignment, with Zovath's consent not to be unreasonably withheld.

---

## Issue 6: Liability Cap and Consequential Damages Exclusion Inadequate for Zovath's Risk Profile

**Where:** License Agreement §11.1–11.2

**The problem.** The aggregate liability cap is the fees paid or payable in the 12 months preceding the claim. At current fee levels ($684,000 subscription + up to $530,000 SOW fees), the cap is approximately $684,000–$1,214,000. All indirect, consequential, special, exemplary and punitive damages are excluded, including "loss of profits, revenue or goodwill."

The current Nonconformities have already caused: 1,140 incorrectly auto-verified results requiring manual review and amended reports; 87 dropped hematology results requiring re-testing; 31 misassigned PCR results requiring withdrawal and re-testing; 2,316 duplicate billing messages requiring manual correction and delayed client invoicing; and 431 unexplained missing animal-owner records. Zovath's actual costs (staff time for manual review, re-testing, amended reports, client communications, billing corrections) plus downstream risks (client attrition, regulatory inquiry, accreditation impact) are likely to exceed the cap, and most of the downstream items are "consequential" and excluded.

**Why it matters.** The cap and exclusion shift virtually all operational risk to Zovath. Kogein's maximum exposure for even a catastrophic failure is limited to roughly one year of fees.

**Recommended fix.**
- Negotiate a super-cap (e.g., 2× or 3× the 12-month fees) for breaches of data security obligations (§8), Customer Data ownership (§6.1), and the software warranty (§10.2).
- Carve "loss of revenue directly attributable to the Licensed Software's failure to perform" out of the consequential damages exclusion, at least for Severity 1 defects that prevent Zovath from releasing results.
- Confirm that Kogein's $5M technology E&O and $5M cyber insurance (§15.1(b)–(c)) are available to satisfy the capped liability, and consider requiring Zovath to be named as an additional insured or loss payee.

---

## Issue 7: Order of Precedence Places Quality Agreement Last

**Where:** License Agreement §2.3

**The problem.** The order of precedence is: (a) SOW; (b) License Agreement; (c) Quality Agreement. The Quality Agreement — which contains the detailed data-handling, audit-trail, change-control, and incident-response requirements that underpin Zovath's AAVLD and ISO/IEC 17025 accreditation compliance — is subordinate to both the SOW and the License Agreement. If any provision of the License Agreement or SOW is arguably inconsistent with the Quality Agreement, the Quality Agreement yields.

**Why it matters.** For example, License Agreement §3.5 requires 30 days' notice of Upgrades and makes them available in the validation environment "on request." Quality Agreement §8.3 requires 30 days' notice of GxP-Relevant Changes with an impact assessment, and §8.4 requires deployment to the validation environment 30 days before production. If Kogein argues that §3.5 (in the License Agreement, which has higher precedence) is sufficient and that the more detailed QA requirements are merely aspirational, Zovath's change-control protections are weakened.

**Recommended fix.**
- Amend §2.3 to provide that the Quality Agreement prevails over the License Agreement with respect to the handling, security, integrity, retention and destruction of Customer Data, and the response to Security Events and Data Incidents. The SOW should still prevail for scope and fees of Services.

---

## Issue 8: Quality Contacts Not Designated — Governance Gap

**Where:** Quality Agreement §3.3 and Appendix B; Rejection Letter §9.2

**The problem.** Quality Agreement §3.3 required each Party to designate a Quality Contact (and deputy) in writing within five Business Days after the QA Effective Date (June 15, 2026). Appendix B shows both parties' Quality Contacts as "To be designated under Section 3.3." The Rejection Letter (§9.2) directs Quality Agreement correspondence to "security@zovathdx.com until Zovath's designation under Section 3.3 of the Quality Agreement is updated," confirming that Zovath's designation is not in place. There is no evidence in the folder that Kogein's has been designated either.

**Why it matters.** The Quality Contact is the named recipient for: Deviation notifications (§10.4), interface failure alerts (§6.6), Security Event notifications (§9.2), Data Incident notifications (§9.3), and quality review meeting coordination (§3.4). Without designated contacts, Kogein could argue that it has no one to notify and that its notification obligations are not triggered (or that any notification it did send was not to the proper person). This undermines Zovath's ability to enforce the Quality Agreement's operational requirements.

**Recommended fix.**
- Designate Zovath's Quality Contact and deputy immediately by written notice to Kogein, as permitted by §3.3.
- Demand in writing that Kogein confirm its Quality Contact and deputy designations, and request confirmation that all notifications required under the Quality Agreement since June 15, 2026 were sent to the correct person.
- At the next quality review meeting (§3.4), raise the failure to designate contacts as a Deviation.

---

## Issue 9: Interface Monitoring Breach — No Notice of Dropped Results

**Where:** Quality Agreement §6.6; Rejection Letter, Nonconformity 4 (§3.4)

**The problem.** Quality Agreement §6.6 requires Kogein to "monitor the interfaces maintained under Section 4.6 of the License Agreement for transmission failures, rejected messages and queue backlogs" and to "notify Licensee's Quality Contact within four (4) hours after detecting any interface failure that has caused or may cause results to be lost, duplicated, misassigned or not transmitted."

The Rejection Letter (Nonconformity 4) documents that 87 complete blood count results were produced by Site 2's hematology analyzers but never received by the Licensed Software over a 10-day period, and that Zovath "has received no notice of these failures from Licensor's monitoring."

**Why it matters.** This is a direct, ongoing breach of the Quality Agreement. It means Kogein's monitoring systems are not functioning as contracted, which raises questions about the reliability of all other monitoring (backup jobs, security events, audit trails). It also means that additional results may be dropping silently right now. For a reference laboratory, undetected result loss is a patient-safety and accreditation issue.

**Recommended fix.**
- Demand immediate written confirmation from Kogein that the Site 2 hematology interface is functioning correctly and that no further results are being lost.
- Require Kogein to provide the monitoring logs for the affected interfaces for the past 30 days to confirm the scope of the failure.
- Record this as a Deviation under Quality Agreement §10.4 and require a CAPA under §10.2.
- Consider whether this breach, combined with the other Nonconformities, constitutes a material breach of the License Agreement (of which the Quality Agreement is a part) supporting termination under §13.2.

---

## Issue 10: Auto-Renewal with One-Sided Fee Escalation

**Where:** License Agreement §13.1 (auto-renewal); §5.3 (fee increases)

**The problem.** The Agreement auto-renews for successive one-year terms unless either Party gives 90 days' notice of non-renewal before the end of the then-current term. Kogein may increase Subscription Fees by up to 3% per renewal with 90 days' notice. Zovath has no right to terminate in response to a fee increase, no right to cap the cumulative increase over multiple renewal terms, and no most-favored-customer provision.

The initial three-year term ends March 1, 2029. Zovath must give non-renewal notice by approximately **December 1, 2028** to avoid a fourth year.

**Why it matters.** If Zovath is unhappy with the service (as it currently is) but has not terminated during the initial term, it will be locked into at least one more year at potentially higher fees. The 3% annual increase compounds: over three renewal years, fees could rise by ~9.3% without any service improvement.

**Recommended fix.**
- Calendar the non-renewal notice deadline (December 1, 2028) and any subsequent renewal deadlines.
- Negotiate a provision allowing Zovath to terminate without penalty if Kogein proposes a fee increase, or if Kogein fails to meet the Service Levels in two or more months of the preceding renewal term.
- If the current defects are not resolved, consider whether Zovath's termination right under §10.2 (material nonconformity not cured in 30 days) or §13.2 (material breach not cured in 30 days) should be exercised before the end of the initial term, to avoid entering a renewal with an underperforming vendor.

---

## Issue 11: SOW Target Timing Is Non-Binding — No Remedy for Late Go-Live

**Where:** SOW §4.3

**The problem.** SOW §4.3 states that the target timing (Go-Live by Week 30, i.e., approximately early August 2026) "is an estimate" and that Kogein need only use "commercially reasonable efforts" to meet it. The actual Go-Live was October 26, 2026 — roughly 12 weeks late. Zovath has no liquidated damages, no termination right, and no fee abatement for the delay.

**Why it matters.** The 12-week delay extended the period during which Zovath operated on its legacy system (incurring dual-running costs), delayed the realization of efficiency benefits, and pushed the implementation into a period where Zovath's resources were stretched. The delay also compressed the time available for UAT and validation before Go-Live, which may have contributed to the defects now identified.

**Recommended fix.**
- This issue is largely moot as to the initial Go-Live, but it is relevant to negotiating SOW No. 2 for Site 3. Insist on a firm Go-Live date with liquidated damages (e.g., $X per day of delay) and a termination right if Go-Live is delayed by more than Y weeks.
- In the current dispute, reference the delay as context supporting Zovath's position that Kogein's performance has been materially below standard, which may support a material-breach termination under License Agreement §13.2.

---

## Issue 12: NDA Sample Data — No Evidence of Deletion or Certification

**Where:** Mutual NDA §5.3

**The problem.** NDA §5.3 required Kogein to delete all Sample Data from its evaluation environments within 30 days after the earlier of completion of the evaluation or Zovath's written request, and to certify the deletion in writing upon request. There is no document in the folder evidencing that Kogein deleted the Sample Data or provided a certification.

**Why it matters.** Sample Data included Zovath's actual laboratory data (accession records, test results, reports, instrument output) with client and animal-owner identifiers masked. If Kogein retains this data, it is holding Zovath's Confidential Information beyond the scope authorized. In the event of a Kogein data breach, residual Sample Data could be exposed. The NDA's obligations continue until deletion is complete and certified (§8.2).

**Recommended fix.**
- Send a written request to Kogein under NDA §5.3 demanding immediate confirmation (with officer-level certification) that all Sample Data has been deleted from all systems, including backups.
- If Kogein cannot confirm, require a deletion plan with a deadline and treat any retention as a breach of the NDA.

---

## Issue 13: Subcontractor Identity Not Specified in Exhibit A

**Where:** License Agreement §8.6; Exhibit A, §A.4

**The problem.** Exhibit A §A.4 lists the approved Subcontractors as "Third-party infrastructure-as-a-service provider **designated by Licensor in its notice to Licensee of March 2, 2026**" and "Third-party help desk ticketing platform **designated by Licensor in its notice to Licensee of March 2, 2026**." The actual names of these providers are not stated in the contract. Zovath's consent or awareness is referenced to a separate notice that is not in the folder.

**Why it matters.** Zovath has contractual rights under §8.6 to receive 30 days' prior notice of any **new** Subcontractor with access to Customer Data, and to require that each Subcontractor be bound by obligations no less protective than the Agreement. But if the identity of the current hosting provider is not documented in the contract, Zovath cannot easily verify compliance, assess the provider's security posture, or determine whether a change has occurred. For a regulated laboratory, knowing who physically hosts your Customer Data is essential.

**Recommended fix.**
- Request that Kogein provide the March 2, 2026 notice identifying the Subcontractors, and that the names be incorporated into a conformed copy of Exhibit A.
- Require that any future change of hosting Subcontractor be subject to Zovath's prior written consent (not merely notice), given the sensitivity of Customer Data.

---

## Issue 14: Customer Data Retention Period Not Specified in Writing

**Where:** Quality Agreement §7.2

**The problem.** Quality Agreement §7.2 provides that Kogein shall retain Customer Data "for the duration of the Term, **or for any longer period Licensee specifies in writing** to meet its record retention obligations under applicable law or accreditation standards." There is no document in the folder in which Zovath has specified a longer retention period in writing.

**Why it matters.** AAVLD accreditation and ISO/IEC 17025 typically require retention of laboratory records for a minimum period (often 5–10 years or longer, depending on the test type and jurisdiction). If the License Agreement terminates (e.g., due to the Change of Control issue or a material breach), Kogein's obligation to retain Customer Data ends at the earlier of the Term expiry or Zovath's written instruction. If Zovath has not given that instruction, Kogein could argue it is entitled to destroy data 90 days after the end of the Transition Period (§6.5), even if Zovath still needs it for accreditation or legal purposes.

**Recommended fix.**
- Send a written notice to Kogein under Quality Agreement §7.2 specifying the retention period Zovath requires (e.g., "not less than ten (10) years from the date of the related laboratory report, or such longer period as required by applicable law or AAVLD/ISO 17025 standards, whichever is greater").
- Confirm that this notice is logged and acknowledged by Kogein's Quality Contact.

---

## Issue 15: Lease HVAC Hours May Be Inadequate for Laboratory Operations

**Where:** Lab Office Lease §8.1 (HVAC hours); §8.2 (after-hours cost); §2.7 (Tenant's Laboratory Systems)

**The problem.** Landlord-provided HVAC runs 7:00 a.m.–7:00 p.m. on Business Days and 8:00 a.m.–1:00 p.m. on Saturdays. A veterinary reference laboratory that receives, processes and tests animal samples likely operates into the evening and possibly overnight (the LIMS maintenance window of Saturday 11 p.m.–Sunday 5 a.m. implies the system is in use on weekend evenings). After-hours HVAC costs $65/hour **per floor** (§8.2), and Zovath leases two floors (Suite 400 and Suite 500), so the cost is $130/hour.

While Tenant's Laboratory Systems include "supplemental cooling" (§2.7) that Zovath maintains (§8.4), these are dedicated to specific equipment (fume hoods, biosafety cabinets, purified water, specialty gas). General laboratory ambient temperature and humidity control for the work areas depends on the building HVAC. If the building HVAC is off at night, the lab environment could drift outside acceptable ranges, potentially affecting reagent stability, instrument performance, and result accuracy.

**Why it matters.** If ambient conditions affect test results, Zovath could face Deviations, out-of-specification events, or accreditation findings. The after-hours HVAC cost, if needed 24/7, is significant: $130/hour × 12 hours/night × 260 Business Days ≈ $405,600/year, plus weekends.

**Recommended fix.**
- Assess with Zovath's laboratory operations team whether the current HVAC schedule is adequate for the lab's operating hours.
- If after-hours HVAC is needed regularly, negotiate with the Landlord for extended HVAC hours at a reduced rate, or for a cap on the after-hours charge.
- Document the lab's environmental requirements (temperature, humidity ranges) and confirm that Tenant's Laboratory Systems are sufficient to maintain them independent of building HVAC, or that the building HVAC schedule is extended.

---

## Issue 16: SOW §5.5 Requires Three Failed Correction Cycles Before Termination for Repeated Failure

**Where:** SOW §5.5

**The problem.** Zovath may terminate the SOW under §5.5(c) only if the Go-Live Deliverables "fail to meet the Acceptance Criteria after Licensor's **third** attempt at correction under Section 5.4." This means Zovath must endure two full cycles of Kogein correction → Zovath re-testing → Zovath re-rejection before it can terminate for repeated failure. Each cycle could take weeks (Kogein corrects, Zovath re-tests within 10 Business Days, Zovath re-rejects).

**Why it matters.** Given the severity and number of current Nonconformities (two Severity 1, six Severity 2), it is unlikely that Kogein will fix all of them perfectly on the first or second attempt. Zovath could be locked into the SOW (and the associated obligations, including payment of undisputed invoices) for an extended period while cycling through corrections.

**Recommended fix.**
- This is a structural issue that cannot be unilaterally fixed, but Zovath should:
  - Make clear in its correspondence that it is reserving its rights under License Agreement §10.2 (30-day cure for material nonconformity → termination of the entire Agreement) and §13.2 (material breach → 30-day cure → termination), which are **not** subject to the three-strike requirement.
  - If Kogein's first correction attempt is inadequate, assess immediately whether the failure constitutes a material breach of the License Agreement (independent of the SOW acceptance procedure) to preserve the shorter-notice termination path.

---

## Issue 17: Side Letter Does Not Address What Happens to SOW No. 1 Defects If the Merger Closes

**Where:** Side Letter §5.7; SOW (general)

**The problem.** Side Letter §5.7 provides that the Side Letter "does not change the scope, Milestones, fees, acceptance procedure or other terms of SOW No. 1" and that "No activity under this Side Letter or Statement of Work No. 2 shall delay Licensor's performance of the Services under SOW No. 1." However, the Side Letter is silent on whether Kogein's obligation to correct the Nonconformities identified in the Rejection Notice continues unaffected by the pending Change of Control and the addition of Site 3.

**Why it matters.** Kogein could argue that the Change of Control (which, if consent is not obtained, gives Kogein a termination right under §14.2) or the resource demands of Site 3 planning justify deprioritizing the SOW No. 1 corrections. Zovath needs assurance that the correction obligations under the Rejection Notice and SOW §5.4 remain in full force regardless of the merger timeline.

**Recommended fix.**
- In the consent to Change of Control (see Issue 2), include an express confirmation that Kogein's obligations under SOW No. 1, including the correction of the Nonconformities identified in the Rejection Notice, continue unaffected by the merger and the addition of Site 3.
- Require Kogein to confirm in writing (per Rejection Letter §5.3) the named personnel and target dates for each correction, and make clear that failure to meet those dates is a breach independent of the SOW acceptance procedure.

---

## Summary of Recommended Immediate Actions

| Priority | Action | Deadline / Trigger |
|---|---|---|
| 1 | Address late Rejection Notice: send equitable tolling / waiver letter to Kogein; preserve §10.2 termination right | Immediately |
| 2 | Obtain Kogein's written consent to Change of Control before merger Closing | Before January 2027 Closing |
| 3 | Demand Kogein's written confirmation that Site 2 hematology interface is fixed and no further results are being lost; request monitoring logs | Immediately |
| 4 | Designate Zovath Quality Contact and deputy in writing; demand Kogein's designations | Immediately |
| 5 | Send written retention period instruction under Quality Agreement §7.2 | Within 30 days |
| 6 | Request NDA Sample Data deletion certification | Within 30 days |
| 7 | Request identification of Subcontractors from March 2, 2026 notice; incorporate into conformed Exhibit A | Within 30 days |
| 8 | Calendar non-renewal notice deadline (December 1, 2028) and all other key dates | Now |
| 9 | Begin negotiation of amendments: Data Incident definition (§2.4), governing law (SOW §9), assignment (§14.1), order of precedence (§2.3), liability cap (§11) | Next contract amendment cycle |