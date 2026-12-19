# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current]
**RE:** Zovath Veterinary Diagnostics, Inc. – Kogein Systems, LLC Software License Arrangement: Issue Identification and Recommended Fixes

---

## 1. Rejection Notice Likely Late – Risk of Deemed Acceptance

**Where:** SOW §5.2 (Rejection Notice); Rejection Letter §1.2 (Go-Live Date stated as October 26, 2026)

**Issue.** SOW §5.2 requires a Rejection Notice to be delivered "within ten (10) Business Days after the Go-Live Date." The Go-Live Date is October 26, 2026 (a Monday). Counting forward, and excluding weekends and Veterans Day (Wednesday, November 11, 2026, a day on which New York commercial banks are closed per the "Business Day" definition in License Agreement §1.5), the tenth Business Day is **Monday, November 9, 2026**. The Rejection Letter is dated **November 20, 2026** – eleven Business Days past the deadline.

Under SOW §5.2, if no Rejection Notice is delivered within the window, "the Go-Live Deliverables shall be deemed accepted." Deemed acceptance triggers, under SOW §5.3: (a) achievement of Milestone 3; (b) Kogein's right to invoice the $212,000 Milestone 3 payment; and (c) commencement of the 90-day Deliverables Warranty Period (SOW §10.1).

**Why it matters to Zovath.** If deemed acceptance has occurred, Zovath has lost its contractual right to reject the Go-Live Deliverables and to invoke the repeated-failure termination right in SOW §5.5. It also becomes obligated to pay the $212,000 Milestone 3 invoice. The practical effect is that Zovath is locked into a system with two unresolved Severity 1 defects (species reference range error affecting 1,140+ results; PCR interface misassigning results) and six Severity 2 defects, with its primary leverage reduced to the general warranty and breach provisions.

**Recommended fix.**
- Immediately assess whether Kogein has raised the lateness as a defense. If not, consider whether Kogein's conduct (failure to provide hourly status updates required by Exhibit B §B.3 for Severity 1 issues; failure to meet resolution targets) constitutes a separate material breach under License Agreement §13.2 that preserves Zovath's termination right regardless of deemed acceptance.
- Send a supplemental letter to Kogein asserting that the Rejection Notice is timely because Kogein's own failures (non-compliance with Exhibit B status-update obligations, failure to correct within resolution times) tolled or extended the acceptance period, or that Kogein is estopped from relying on the deadline given its conduct.
- In the alternative, negotiate a written waiver of the deemed-acceptance consequence from Kogein as part of a global resolution of the Nonconformities.
- Preserve all evidence of the operational disruption (manual review of 1,140+ results, quarantined PCR runs, 87 dropped CBC results, 2,316 duplicate billing messages) to support a claim for damages or a material-breach termination independent of the acceptance procedure.

---

## 2. "Data Incident" Definition Narrowed to Gross Negligence / Willful Misconduct

**Where:** Quality Agreement §2.4 (definition of "Data Incident"); License Agreement §11.3(b) (liability carve-out for Data Incidents); License Agreement §11.1–11.2 (consequential damages exclusion and liability cap)

**Issue.** License Agreement §11.3(b) carves "Licensor's liability arising from Data Incidents" out of both the consequential-damages exclusion (§11.1) and the 12-month-fees liability cap (§11.2). This is Zovath's primary protection against a catastrophic data breach. However, Quality Agreement §2.4 defines "Data Incident" as an event "solely to the extent caused by the **gross negligence or willful misconduct** of Licensor or its Subcontractors or their respective personnel."

The practical result: a data breach caused by ordinary negligence (e.g., a misconfigured access control, a successful phishing attack that exploits a reasonably deployed but ultimately insufficient defense, a subcontractor's inadvertent exposure) is **not** a "Data Incident." It remains subject to the consequential-damages exclusion and the liability cap. Zovath's uncapped, full-scope recovery is available only in the narrowest circumstances.

**Why it matters to Zovath.** Customer Data includes animal owner information, veterinary practice client data, and laboratory results (License Agreement §1.9). A negligent breach could trigger regulatory notification obligations, client contract claims, and reputational harm. The consequential-damages exclusion (§11.1) would bar recovery of lost profits, client attrition costs, and regulatory fines for anything short of gross negligence. The liability cap (§11.2) would limit total recovery to approximately $684,000 (one year of Subscription Fees), which is unlikely to cover a serious breach response.

**Recommended fix.**
- Negotiate an amendment to Quality Agreement §2.4 to remove the "gross negligence or willful misconduct" qualifier, so that "Data Incident" captures any unauthorized access, acquisition, use, disclosure, alteration, corruption, loss or destruction of Customer Data regardless of the standard of fault.
- If Kogein resists, seek at minimum a lower threshold (e.g., "negligence") or a separate uncapped liability provision for breaches of License Agreement §8 (Security and Compliance) and Quality Agreement §4 (Data Handling and Segregation).
- In the interim, ensure Zovath's own cyber insurance program is sized to cover the gap between the contractual cap and a realistic worst-case breach scenario.

---

## 3. Change of Control – No Express Consent from Kogein for the Ashcombe Merger

**Where:** License Agreement §14.2 (Change of Control deemed assignment); Side Letter Recitals C–D (merger described); Side Letter §8.1 (termination if Merger Agreement terminated)

**Issue.** License Agreement §14.2 provides that "Any Change of Control of Licensee, or of any entity that Controls Licensee, shall be deemed an assignment of this Agreement by Licensee and requires the prior written consent of Licensor under Section 14.1." If the Change of Control occurs without consent, "Licensor may terminate this Agreement by giving Licensee thirty (30) days' written notice."

Side Letter Recital C confirms that Zovath Holdings, LLC (which "owns all of the issued and outstanding equity interests of Licensee") is merging with Ashcombe Animal Health Partners, L.P., with Holdings surviving. This is a Change of Control of "an entity that Controls Licensee" under §14.2. The closing is expected January 2027.

The Side Letter, signed by Kogein's CEO on September 18, 2026, contemplates the merger and the post-closing addition of Site 3. However, it does **not** contain an express statement that Kogein consents to the Change of Control for purposes of §14.2. While one could argue that Kogein's execution of the Side Letter – which is meaningless unless the merger closes – constitutes implied consent, the contractual language requires "prior written consent," and the Side Letter does not use those words or cross-reference §14.2.

**Why it matters to Zovath.** If Kogein later asserts that it did not consent to the Change of Control, it could terminate the entire License Agreement (including SOW No. 1 and the Quality Agreement) on 30 days' notice. This would be catastrophic: Zovath would lose its LIMS platform mid-implementation, with two sites already live and a third site pending. The termination right under §14.2 is not subject to the cure period in §13.2.

**Recommended fix.**
- Before the merger closes, obtain a separate written consent from Kogein expressly stating that it consents to the Change of Control described in Side Letter Recital C for purposes of License Agreement §14.2, and that it waives any right to terminate under that Section.
- Alternatively, amend the Side Letter to add a provision (e.g., in §1 or a new section) that reads: "Licensor hereby consents to the Change of Control of Licensee and of Zovath Holdings, LLC contemplated by the Merger Agreement, for purposes of Section 14.2 of the License Agreement."
- Do not rely on implied consent. The cost of a short letter is trivial compared to the risk of losing the entire platform.

---

## 4. Conflicting Governing Law and Forum Clauses (SOW vs. License Agreement)

**Where:** SOW §9.1 (Texas law) and §9.2 (Travis County, Texas courts); License Agreement §16.1 (Delaware law) and §16.2 (Wilmington, Delaware courts)

**Issue.** The SOW selects Texas law and exclusive jurisdiction in Travis County, Texas. The License Agreement selects Delaware law and exclusive jurisdiction in Wilmington, Delaware. License Agreement §2.3 (Order of Precedence) provides that the SOW "shall prevail with respect to the Services." This means that disputes about the implementation Services (which is where most of the current friction lies) are governed by Texas law in Texas courts, while disputes about the subscription, data, security, and general contractual obligations are governed by Delaware law in Delaware courts.

**Why it matters to Zovath.** Zovath is a Delaware corporation headquartered in Ohio. Neither Texas nor Delaware is its home. The split creates: (a) the risk of parallel or sequential proceedings in two jurisdictions; (b) the possibility that the same facts give rise to different legal standards (e.g., Texas and Delaware differ on certain contract interpretation and UCC/CITA issues); (c) increased defense costs; and (d) strategic complexity in a dispute where the line between "Services" and the broader Agreement is blurred (as it is here, where the Nonconformities implicate both the SOW acceptance criteria and the License Agreement service levels, warranties, and data-integrity obligations).

**Recommended fix.**
- In the next amendment or renewal negotiation, conform SOW §9 to License Agreement §16 (Delaware law, Wilmington forum).
- If Kogein resists (it is a Texas company and likely prefers its home forum), at minimum add a provision to the SOW stating that the License Agreement's escalation procedure (§16.3) applies before either party files in either forum, and that the parties will seek to consolidate related claims in a single proceeding.
- For the current dispute, be prepared for Kogein to file (or remove) in Travis County. Consider whether Zovath has a strategic interest in filing first in Delaware on the non-SOW claims (e.g., data security, service levels) to shape the narrative.

---

## 5. Asymmetric Assignment Rights – Kogein Can Assign Freely; Zovath Cannot

**Where:** License Agreement §14.1

**Issue.** §14.1 provides that Zovath "may not assign or transfer this Agreement... without the prior written consent of Licensor." By contrast, "Licensor may assign this Agreement, or any of its rights or obligations under it, in whole or in part, to any person without the consent of Licensee, provided that Licensor gives Licensee written notice following the assignment."

There is no equivalent Change of Control restriction on Kogein. If Kogein is acquired by a competitor of Zovath, by a financially weaker entity, or by a company with inferior security practices, Zovath has no contractual right to object or terminate.

**Why it matters to Zovath.** Zovath is paying $684,000/year (plus $171,000 for Site 3) for a hosted platform that holds all its Customer Data. The identity and financial/security health of the host is material. A free-assignment right means Zovath could wake up to a new counterparty with no say.

**Recommended fix.**
- Negotiate an amendment to §14.1 requiring Kogein to obtain Zovath's consent (not to be unreasonably withheld) before assigning, or at minimum giving Zovath a termination right (with pro-rata refund) if Kogein assigns to a direct competitor of Zovath or to an entity that does not maintain the insurance and security commitments in §§8 and 15.
- Add a Change of Control provision for Licensor mirroring §14.2, giving Zovath the right to terminate if Kogein undergoes a Change of Control.

---

## 6. Quality Contact Not Formally Designated – Compliance Gap

**Where:** Quality Agreement §3.3 (designation required within 5 Business Days of QA Effective Date); Quality Agreement Appendix B (shows "To be designated"); Rejection Letter §9.2 (references security@zovathdx.com as interim contact)

**Issue.** The Quality Agreement became effective June 15, 2026. Section 3.3 required each Party to designate a Quality Contact (and deputy) in writing within five Business Days – i.e., by June 22, 2026. Appendix B still shows "To be designated under Section 3.3" for both parties. The Rejection Letter (November 20, 2026) routes Quality Agreement correspondence to a general security email "until Zovath's designation under Section 3.3 of the Quality Agreement is updated," confirming that no formal designation has been made.

**Why it matters to Zovath.** The Quality Contact is the named recipient of Security Event notifications (§9.2), Deviation notices (§10.4), interface failure alerts (§6.6), and the participant in quarterly quality review meetings (§3.4). Without a designated Quality Contact: (a) Kogein may argue that its notification obligations were satisfied by sending to the general security inbox, and that any delay in Zovath's response is Zovath's problem; (b) the quarterly review meetings lack a clear authority; and (c) in a dispute, Kogein could argue Zovath is in breach of the Quality Agreement's governance requirements, weakening Zovath's position on the Nonconformities.

**Recommended fix.**
- Immediately designate Zovath's Quality Contact and deputy in writing to Kogein, per §3.3. The natural choice is Gareth Lindqvist (Project Manager) or a quality director, with a deputy.
- Request confirmation of Kogein's Quality Contact designation (also apparently outstanding per Appendix B).
- Document the designation as a cure of the prior gap to prevent Kogein from raising it defensively.

---

## 7. Interface Monitoring Breach – 87 Dropped Results Undetected

**Where:** Quality Agreement §6.6 (interface monitoring and 4-hour notification); Rejection Letter §3.4 (Nonconformity 4); Rejection Letter §6.3 (request for explanation)

**Issue.** Quality Agreement §6.6 requires Licensor to "monitor the interfaces maintained under Section 4.6 of the License Agreement for transmission failures, rejected messages and queue backlogs" and to "notify Licensee's Quality Contact within four (4) hours after detecting any interface failure that has caused or may cause results to be lost, duplicated, misassigned or not transmitted."

The Rejection Letter documents that over a 10-day sampling period, 87 complete blood count results were produced by Site 2's hematology analyzers but never received by the LIMS. Zovath "has received no notice of these failures from Licensor's monitoring" (Rejection Letter §3.4(c)). This is a direct, ongoing breach of §6.6.

**Why it matters to Zovath.** The failure means patient results are silently lost – accessions remain in "pending" status with no indication that a result was produced. This is a patient-safety and laboratory-integrity issue, not merely a technical glitch. It also undermines confidence in the monitoring of all other interfaces (chemistry, PCR, microbiology, billing). If the monitoring system is not detecting ASTM session drops on the hematology interface, what else is it missing?

**Recommended fix.**
- Demand (as the Rejection Letter already does in §6.3) a written explanation from Kogein of why the monitoring failed, together with a CAPA under Quality Agreement §10.4.
- Require Kogein to provide evidence that the monitoring has been fixed and is now operating – e.g., a 30-day log showing detection and alerting for any interface anomalies.
- Consider whether this breach, combined with the other Nonconformities, supports a finding of material breach under License Agreement §13.2 (30-day cure period), which would give Zovath a termination right independent of the SOW acceptance procedure.

---

## 8. Order of Precedence Gives Quality Agreement Lowest Priority

**Where:** License Agreement §2.3

**Issue.** The order of precedence is: (a) SOW (for Services); (b) License Agreement; (c) Quality Agreement. The Quality Agreement – which contains the most detailed data-handling, security, audit-trail, and incident-response obligations – has the **lowest** priority. If any provision of the Quality Agreement conflicts with the License Agreement, the License Agreement controls.

**Why it matters to Zovath.** The Quality Agreement was negotiated to provide Zovath with specific, operationally detailed protections (e.g., 24-hour Security Event notification in §9.2, 48-hour Data Incident notification in §9.3, 30-day GxP change notice in §8.3, semi-annual restoration testing in §7.3). If a future amendment to the License Agreement or a SOW provision inadvertently conflicts with these, the Quality Agreement yields. This is the wrong hierarchy for a regulated laboratory environment where the quality and data-integrity terms are the most operationally critical.

**Recommended fix.**
- In the next amendment cycle, re-order the precedence to: (a) SOW (for Services); (b) Quality Agreement (for data handling, security, and quality matters); (c) License Agreement (for all other matters).
- Alternatively, add a carve-out: "Notwithstanding the order of precedence in Section 2.3, in the event of a conflict between the Quality Agreement and this Agreement regarding the handling, security, integrity or retention of Customer Data, the Quality Agreement shall control."

---

## 9. Transition Assistance at Uncapped "Then-Current" Rates

**Where:** License Agreement §13.6

**Issue.** On expiration or termination, Kogein must provide transition assistance "at Licensor's then-current professional services rates." There is no cap, no fixed schedule, and no requirement that these rates be reasonable. The SOW rates (Appendix 4: $165–$260/hour) are known, but "then-current" rates at the time of a future termination could be substantially higher.

**Why it matters to Zovath.** If the relationship ends badly (e.g., Kogein terminates for the Change of Control, or Zovath terminates for chronic service-level failure), Zovath needs Kogein's cooperation to migrate Customer Data and maintain operations during the up-to-6-month Transition Period. Uncapped rates give Kogein leverage to extract a premium at the most vulnerable moment.

**Recommended fix.**
- Amend §13.6 to cap transition-assistance rates at the rates in the then-current SOW (or at the rates in Appendix 4 to SOW No. 1, adjusted for CPI).
- Alternatively, agree a fixed transition-assistance fee schedule now, to be attached as an exhibit.

---

## 10. Lease HVAC Hours May Be Inadequate for 24/7 Laboratory Operations

**Where:** Lab Office Lease §8.1 (HVAC hours); §8.2 (after-hours cost); Exhibit B (Landlord's Work – dedicated lab exhaust)

**Issue.** Landlord provides base-building HVAC from 7:00 a.m. to 7:00 p.m. on Business Days and 8:00 a.m. to 1:00 p.m. on Saturdays. After-hours HVAC costs $65/hour **per floor** (§8.2). Zovath leases two floors (Suite 400 and Suite 500), so after-hours HVAC costs $130/hour.

A veterinary reference laboratory typically processes samples, runs incubations, and performs quality control outside standard business hours. If the laboratory zones rely on the base-building HVAC for temperature and humidity control (as distinct from the dedicated exhaust systems in Exhibit B, which handle fume hood and biosafety cabinet ventilation), Zovath faces significant after-hours costs.

**Why it matters to Zovath.** At $130/hour, 12 hours of after-hours HVAC per day (7 p.m. to 7 a.m.) × 365 days = approximately $569,400/year in after-hours HVAC charges. Even if only the laboratory zones need after-hours climate control and the office zones do not, the cost is material. The lease does not provide a mechanism to meter HVAC by zone.

**Recommended fix.**
- Confirm with Zovath's facilities team whether the Tenant's Laboratory Systems (dedicated exhaust, supplemental cooling per §2.7 and Exhibit B) independently maintain laboratory-zone temperatures 24/7, or whether they depend on the base-building HVAC.
- If they do depend on it, negotiate with Landlord: (a) extended HVAC hours at no charge for the laboratory zones; (b) a flat monthly rate for after-hours HVAC in lieu of the hourly charge; or (c) installation of zone-level HVAC controls so that only the laboratory floors are charged.
- Review the actual after-hours HVAC charges to date to quantify the exposure.

---

## 11. SOW Assumption on Test Menu Size – Verify Compliance

**Where:** SOW §8.1(b) (assumption: test menu does not exceed 1,400 orderable tests and panels)

**Issue.** The Implementation Fee and target timeline are predicated on Zovath's test menu not exceeding 1,400 orderable tests and panels across all Licensed Sites as of the SOW Effective Date (March 2, 2026). If Zovath's menu has grown since then (e.g., new species panels, extended molecular diagnostics), Kogein could argue the assumption is breached and seek a change order for additional fees under SOW §8.3 and License Agreement §2.4.

**Why it matters to Zovath.** A test-menu assumption breach could be used by Kogein to justify delays, additional charges, or to shift responsibility for configuration errors (e.g., the species reference range defect in Nonconformity 1 could be reframed as "we configured for 1,400 tests; you added more").

**Recommended fix.**
- Have Zovath's laboratory operations team confirm the current count of orderable tests and panels across Sites 1 and 2.
- If the count exceeds 1,400, proactively notify Kogein and agree whether a change order is needed, to avoid Kogein raising it defensively later.
- If the count is within 1,400, document the count with a dated extract from the LIMS test menu configuration as evidence.

---

## 12. Side Letter – SOW No. 2 Timeline and Circular Dependencies

**Where:** Side Letter §5.1 (SOW No. 2 within 30 days of Site 3 Activation Date); §5.3 (production tenant within 15 BD of later of Closing and SOW No. 2 signing); §1.2 (Activation Date definition)

**Issue.** The sequencing creates a potential delay loop:
- Site 3 Activation Date = later of (a) first BD after Closing, and (b) date Kogein makes production tenant available (§5.3).
- Kogein must make the tenant available within 15 BD after the **later of** Closing and SOW No. 2 signing (§5.3).
- SOW No. 2 must be signed within 30 days after the Activation Date (§5.1).

If SOW No. 2 is signed *after* the tenant is already available (the expected sequence), the "later of" in §5.3 is the SOW No. 2 signing date, but the tenant is already in place, so no further delay results. However, if Kogein uses the "later of" language to argue that the 15-BD clock restarts upon SOW No. 2 signing (even though the tenant is already available), it could delay the formal Activation Date and push out the service-level clock for Site 3.

More practically: if Kogein delays setting up the tenant (its obligation under §5.3), the Activation Date is pushed back, which pushes back the 30-day window for SOW No. 2, which delays Site 3 Go-Live. Zovath has no remedy for Kogein's delay in setting up the tenant – §5.3 is an obligation but has no stated consequence for breach.

**Why it matters to Zovath.** Zovath expects to consolidate Lexington operations onto the LIMS post-closing. Delays in Site 3 activation mean the Lexington lab continues on its legacy system longer, incurring dual-system costs and operational friction.

**Recommended fix.**
- In the planning meeting required by Side Letter §6.1 (within 20 BD of September 18, 2026 – i.e., by approximately October 16, 2026; confirm this occurred), obtain a firm date from Kogein for tenant setup post-Closing.
- Add a provision (or side letter amendment) stating that if Kogein fails to make the production tenant available within 15 BD after Closing, Zovath is entitled to a corresponding extension of the SOW No. 2 signing deadline and to service credits for any period the Site 3 Subscription Fee is paid before Go-Live.
- Track the §6.1 planning meeting deadline – if it has passed without the meeting occurring, this is a breach of the Side Letter.

---

## 13. Kogein's Free Assignment Right Combined with No Licensor Change-of-Control Restriction

**Where:** License Agreement §14.1 (Licensor may assign without consent); §14.2 (only Licensee's CoC is restricted)

**Issue.** As noted in Issue 5, Kogein can assign the Agreement to anyone without Zovath's consent. There is no provision restricting Kogein's own Change of Control. If Kogein is acquired by a private equity firm that strips its engineering team, or by a competitor of Zovath's clients, Zovath has no contractual exit.

**Why it matters to Zovath.** Zovath is in a 3-year initial term (through March 2, 2029) with auto-renewals. It is locked in. The platform holds all laboratory data for two (soon three) sites. Losing the counterparty's identity and capability is an existential operational risk.

**Recommended fix.**
- Add to §14.1: "Licensor may not assign this Agreement to a direct competitor of Licensee or to an entity that, immediately following the assignment, does not maintain the insurance coverage required by Section 15 and the security program required by Section 8, without Licensee's prior written consent."
- Add a new §14.4: "Any Change of Control of Licensor shall entitle Licensee to terminate this Agreement by written notice given within ninety (90) days after notice of such Change of Control, without liability for any termination charge, and with a pro rata refund of prepaid Subscription Fees."

---

## 14. NDA Disclosure Period Has Ended – Confirm No Residual Obligations Are Being Breached

**Where:** Mutual NDA §8.1 (Disclosure Period ends on signing of definitive agreement); §8.2 (obligations continue 3 years post-Disclosure Period)

**Issue.** The NDA's Disclosure Period ended on March 2, 2026 (signing of the License Agreement, per §8.1(b)). The NDA's confidentiality obligations for information disclosed during the evaluation period (October 14, 2025 – March 2, 2026) continue for 3 years – until March 2, 2029. Sample Data obligations continue until deletion is certified (§5.3, §8.2).

**Why it matters to Zovath.** Zovath provided Sample Data (masked laboratory data) to Kogein during the evaluation (NDA §5.1, Schedule 1 §2(d)). Zovath should confirm that Kogein deleted all Sample Data and provided the certification required by §5.3. If Kogein retained Sample Data beyond the 30-day deletion window, it is in breach of the NDA, and that data remains protected indefinitely under §8.2 (until deletion is complete and certified).

**Recommended fix.**
- Request written confirmation from Kogein that all Sample Data was deleted within 30 days of the completion of the evaluation activity and that the officer's certification required by §5.3 was provided.
- If no certification was given, demand it now.
- Confirm internally that Zovath has not inadvertently used any of Kogein's Confidential Information (product roadmaps, security documentation, pricing) for any purpose other than the License Agreement relationship.

---

## 15. Rejection Letter – Reservation of Rights on Service Credits May Be Time-Sensitive

**Where:** Rejection Letter §7.3; License Agreement §4.3; Exhibit B §B.1 (99.9% monthly availability); §B.7 (monthly reporting)

**Issue.** The Rejection Letter reserves Zovath's rights to service credits "for the period from October 26, 2026 onward" and states Zovath will "review Kogein's monthly report under Section B.7 when it is delivered." Exhibit B §B.7 requires Kogein to deliver a written availability and performance report within 10 Business Days after each month-end.

The November 2026 report (covering the first full month of Go-Live) should have been delivered by approximately December 10, 2026 (10 BD after November 30). If Kogein has not delivered it, that is a separate breach. If it has been delivered and shows availability below 99.9%, service credits are due.

**Why it matters to Zovath.** Service credits are a tangible (if modest) financial remedy and, more importantly, a documented record of Kogein's underperformance that supports any later claim of chronic failure (§4.4) or material breach (§13.2). Failing to claim credits when due could be characterized as acceptance of the service level.

**Recommended fix.**
- Confirm whether Kogein has delivered the November 2026 (and December 2026, if now past due) monthly reports under §B.7.
- If reports show availability below 99.9%, issue a service credit claim in writing, referencing the specific Exhibit B §B.2 tier.
- Track the rolling 6-month / 3-month chronic failure metric (§4.4) monthly. If the threshold is met, be prepared to issue the termination notice within the 60-day window.

---

## 16. Lease – Right of First Offer on Third Floor Is Narrowly Scoped

**Where:** Lab Office Lease §3.5

**Issue.** Zovath has a right of first offer on third-floor space only "if any space on the third floor of the Building becomes available for lease during the Term." This does not extend to: (a) space on other floors; (b) space that becomes available through a tenant's expansion or contraction (as opposed to a full vacancy); or (c) new construction or reconfiguration.

**Why it matters to Zovath.** Zovath currently occupies the entire 4th and 5th floors (48,600 RSF). If Zovath needs to expand (e.g., for additional instrument bays, a new molecular diagnostics suite, or growth in accession volume), the only adjacent space is the 3rd floor. The ROFO is useful but limited. If the 3rd-floor tenant expands into adjacent space (reducing availability) or if the building is reconfigured, Zovath's option may be illusory.

**Recommended fix.**
- Monitor the building's occupancy and any third-floor tenant changes.
- If expansion needs become likely, negotiate with Landlord well before the ROFO is triggered to secure the space on favorable terms.
- The renewal option (§3.4, two 5-year terms at 95% FMV) provides a longer-term solution if the current premises become too small – but note the renewal requires 12 months' notice and no Event of Default.

---

## 17. Quality Agreement – Security Event Notification (24 Hours) vs. Data Incident Notification (48 Hours) Creates Ambiguity

**Where:** Quality Agreement §9.2 (Security Event: notify within 24 hours); §9.3 (Data Incident: notify within 48 hours, per License Agreement §8.4)

**Issue.** A "Security Event" (§2.9) is any actual or suspected compromise of Customer Data or the Hosting Environment. A "Data Incident" (§2.4) is a subset – only those caused by gross negligence or willful misconduct. The notification deadlines differ: 24 hours for Security Events, 48 hours for Data Incidents.

In practice, when a breach occurs, the parties may initially not know whether it constitutes a Security Event only or a Data Incident. Kogein could argue that because the event is not yet confirmed as a Data Incident (i.e., gross negligence not yet established), the 48-hour clock applies. But §9.2 requires notification of *any* Security Event within 24 hours, and a Data Incident is by definition a Security Event (it "compromises" Customer Data). The 48-hour provision in §9.3 should be read as the deadline for the *full* Data Incident notification (with root cause and scope), while the initial 24-hour Security Event notice should still go out.

**Why it matters to Zovath.** In a real breach, every hour matters for containment, forensic preservation, and regulatory notification. Ambiguity about which clock applies gives Kogein an excuse to delay the initial notice by up to 48 hours.

**Recommended fix.**
- Clarify in an amendment that: (a) the 24-hour Security Event notice under §9.2 is the initial alert and is always triggered by any actual or suspected compromise; (b) the 48-hour deadline in §9.3 applies to the supplemental Data Incident notice with full details; and (c) the two are cumulative, not alternative.
- Add: "For the avoidance of doubt, a Data Incident is a Security Event, and the notification obligations in Section 9.2 apply to a Data Incident in addition to those in Section 9.3."

---

## 18. SOW – "Commercially Reasonable Efforts" Standard for Timeline Undercuts Milestone Accountability

**Where:** SOW §4.3 (Target Timing)

**Issue.** §4.3 states that the target timing "is an estimate" and that "Licensor shall use **commercially reasonable efforts** to meet the target timing." There is no liquidated damages provision, no termination right for missing the target date (absent the chronic-failure or material-breach routes), and no requirement that Kogein bear the cost of its own delays.

**Why it matters to Zovath.** The Go-Live was targeted for Week 30 after the SOW Effective Date (March 2, 2026 + 30 weeks ≈ September 14, 2026). Actual Go-Live was October 26, 2026 – roughly 6 weeks late. The "commercially reasonable efforts" standard makes it very difficult for Zovath to claim that the delay itself was a breach. Zovath absorbed 6 weeks of operating on the legacy system alongside the new one, with associated dual-running costs and staff overtime.

**Recommended fix.**
- For SOW No. 2 (Site 3), negotiate a firmer timeline standard: "Licensor shall use reasonable best efforts to meet the target timing" or include a liquidated damages clause (e.g., $X per day of delay beyond the target Go-Live Date, up to a cap).
- For the current SOW No. 1, document Zovath's actual costs of the 6-week delay (dual-system running, overtime, delayed client onboarding at Site 2) to support a claim for damages under the general breach provision, even if the timeline itself is not a strict obligation.

---

## 19. License Agreement – No SLA for Data Migration Accuracy or Interface Uptime

**Where:** License Agreement Exhibit B (Service Levels cover availability, response, resolution); SOW Appendix 2 (acceptance tolerances for the initial migration)

**Issue.** The Service Levels in Exhibit B address platform availability (99.9%), support response/resolution times, and maintenance windows. They do **not** address: (a) ongoing interface transmission accuracy (the 100% accuracy requirement in SOW Appendix 2 §2.3 applies only to the acceptance test set, not to ongoing production); (b) data migration accuracy post-go-live; or (c) the rate of interface session drops.

Once Acceptance occurs (or is deemed to occur), the SOW's functional specifications and acceptance tolerances are no longer the operative standard for ongoing performance – the Service Levels are. And the Service Levels say nothing about interface accuracy.

**Why it matters to Zovath.** The hematology interface is dropping results (87 in 10 days). The PCR interface is misassigning results. The billing interface is generating duplicates. None of these are "availability" failures – the platform is up and responding. They are **accuracy** failures. Under the current Service Levels, Kogein may be in full compliance (99.9% uptime) while systematically corrupting or losing data. Zovath's only recourse is the general warranty (§10.2: software performs "materially in accordance with the Documentation") and the Quality Agreement's interface monitoring obligation (§6.6), both of which are harder to enforce than a clear SLA metric.

**Recommended fix.**
- Add to Exhibit B a new service level for **Interface Accuracy**: "Each interface shall transmit and receive data with no less than 99.9% accuracy, measured monthly as (total messages successfully transmitted and received / total messages initiated) × 100. Below 99.9% triggers a service credit; below 99.0% triggers a Severity 2 ticket with the associated resolution time."
- Add a **Data Integrity** metric: "The rate of results posted to incorrect accessions shall be zero. Any instance triggers a Severity 1 ticket."
- These should be added by amendment to Exhibit B, which the Side Letter mechanism (or a simple written amendment under §17.7) can accomplish.

---

## 20. Side Letter – Confidentiality of Merger Information May Conflict with Zovath's Disclosure Obligations to Ashcombe

**Where:** Side Letter §7.1 (terms of Side Letter and Merger Agreement are Zovath's Confidential Information); §7.3 (Zovath may disclose to Holdings, Ashcombe and advisors); License Agreement §9.3(b) (permitted disclosure to "actual or prospective acquirers")

**Issue.** Side Letter §7.3 permits Zovath to disclose the Side Letter and Transaction Documents to "Holdings, Ashcombe and their respective advisors and financing sources in connection with the Merger Agreement, as permitted by Section 9.3(b) of the License Agreement." Section 9.3(b) permits disclosure to "actual or prospective acquirers who need to know it for those purposes and are bound by confidentiality obligations at least as protective as those in this Section 9."

The condition that Ashcombe and its advisors be "bound by confidentiality obligations at least as protective" as License Agreement §9 is significant. If Ashcombe's financing sources (e.g., a PE fund's limited partners) are not bound by such obligations, Zovath may not be able to share the Side Letter terms with them, which could complicate the merger's financing or integration planning.

**Why it matters to Zovath.** If Zovath cannot share the Side Letter (and by extension the License Agreement terms, including the $684,000 + $171,000 annual fees and the Change of Control consent issue) with Ashcombe's deal team and financiers, it creates information asymmetry in the merger integration and may delay closing.

**Recommended fix.**
- Confirm that Ashcombe and its advisors have executed confidentiality undertakings meeting the §9.3(b) standard before sharing the Side Letter.
- If any financing source cannot be bound to that standard, seek Kogein's written consent to disclose to that source under a narrower NDA, or rely on the "financing sources" language in §9.3(b) (which is listed as a permitted recipient category) and argue that the "need to know" and "bound by confidentiality" conditions are satisfied by the financing source's own fiduciary duties.
- Document all disclosures to Ashcombe parties to maintain a clean audit trail.

---

## Summary Table

| # | Issue | Document(s) / Section | Severity | Recommended Action Priority |
|---|---|---|---|---|
| 1 | Rejection Notice late – deemed acceptance risk | SOW §5.2; Rejection Letter | **Critical** | Immediate |
| 2 | Data Incident limited to gross negligence | QA §2.4; License §11.3(b) | **High** | Next amendment |
| 3 | No express CoC consent for merger | License §14.2; Side Letter Recital C | **Critical** | Before closing |
| 4 | Texas vs. Delaware governing law / forum | SOW §9; License §16 | Moderate | Next amendment |
| 5 | Kogein free assignment; no CoC restriction on Kogein | License §14.1–14.2 | Moderate | Next amendment |
| 6 | Quality Contact not designated | QA §3.3, App. B | Moderate | Immediate |
| 7 | Interface monitoring breach (87 dropped results) | QA §6.6; Rejection Letter §3.4 | **High** | Immediate (demand CAPA) |
| 8 | QA has lowest precedence | License §2.3 | Moderate | Next amendment |
| 9 | Transition assistance at uncapped rates | License §13.6 | Low–Moderate | Next amendment |
| 10 | Lease HVAC hours / after-hours cost | Lease §8.1–8.2 | Moderate | Confirm with facilities |
| 11 | Test menu assumption (1,400 limit) | SOW §8.1(b) | Low–Moderate | Verify now |
| 12 | SOW No. 2 circular timeline | Side Letter §5.1, §5.3, §1.2 | Moderate | Confirm at planning mtg |
| 13 | Kogein CoC – no Zovath exit right | License §14.1–14.2 | Moderate | Next amendment |
| 14 | NDA Sample Data deletion – confirm certification | NDA §5.3, §8.2 | Low | Confirm now |
| 15 | Service credits – track and claim | Rejection Letter §7.3; Ex. B §B.7 | Moderate | Monthly |
| 16 | Lease ROFO narrow scope | Lease §3.5 | Low | Monitor |
| 17 | 24-hr vs. 48-hr notification ambiguity | QA §9.2–9.3 | Moderate | Next amendment |
| 18 | "Commercially reasonable efforts" timeline | SOW §4.3 | Moderate | SOW No. 2 negotiation |
| 19 | No ongoing interface accuracy SLA | Ex. B; SOW App. 2 | **High** | Next amendment |
| 20 | Merger info sharing – confidentiality conditions | Side Letter §7.3; License §9.3(b) | Low–Moderate | Before sharing with Ashcombe |

---

*This memorandum is based solely on the seven documents in the matter folder. It does not address issues that may arise from facts outside those documents (e.g., the actual content of Kogein's monthly service reports, the current state of the Ashcombe merger conditions, or Zovath's actual test menu count). I recommend confirming those items with the client team before finalizing any negotiation positions.*