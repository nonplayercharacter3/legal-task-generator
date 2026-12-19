# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Zovath Veterinary Diagnostics, Inc. — Kogein Systems, LLC: Issue Identification and Recommended Fixes

---

## 1. Rejection Notice Appears Untimely — Deemed Acceptance Risk

**Where:** SOW No. 1, § 5.2; Rejection Letter, § 1.3 and dated November 20, 2026; Go-Live Certificate (referenced in Rejection Letter § 1.2) identifying Go-Live Date as October 26, 2026.

**Issue.** SOW § 5.2 provides that if Licensee does not deliver a Rejection Notice "within ten (10) Business Days after the Go-Live Date, the Go-Live Deliverables shall be deemed accepted." "Business Day" is defined in License Agreement § 1.5 as any day other than Saturday, Sunday, or a day on which commercial banks in New York, New York are closed.

October 26, 2026 is a Monday. Counting forward:

| Business Day | Date |
|---|---|
| 1 | Oct 27 (Tue) |
| 2 | Oct 28 (Wed) |
| 3 | Oct 29 (Thu) |
| 4 | Oct 30 (Fri) |
| 5 | Nov 2 (Mon) |
| 6 | Nov 3 (Tue) |
| 7 | Nov 4 (Wed) |
| 8 | Nov 5 (Thu) |
| 9 | Nov 6 (Fri) |
| **10** | **Nov 9 (Mon)** |

The Rejection Notice is dated November 20, 2026 — the 18th Business Day after Go-Live (accounting for Veterans Day on November 11 as a non-Business Day). It is **eight Business Days late**.

**Why it matters.** If the Go-Live Deliverables are deemed accepted:
- Milestone 3 is achieved (SOW § 5.3(a)), making the $212,000 Milestone 3 payment due (SOW § 5.3(b)).
- The 90-day Deliverables Warranty Period begins (SOW § 5.3(c), § 10.1), expiring approximately February 7, 2027.
- Zovath loses the structured rejection → correction → re-test → repeated-failure-termination procedure in SOW §§ 5.4–5.5.
- Zovath's fallback is the License Agreement software warranty (§ 10.2): notice of nonconformity, 30 days for Kogein to cure, then termination with pro rata refund. This is a weaker remedy because it does not require Kogein to fix the issue at its own expense within the Exhibit B resolution times, and it does not preserve the SOW's "repeated failure" termination right.

The Rejection Letter (¶ 1.4) cites SOW § 5.6 (production use does not constitute Acceptance) but does not address the deemed-acceptance trigger in § 5.2. These are separate mechanisms: § 5.6 prevents *affirmative* acceptance through use; § 5.2 imposes *deemed* acceptance through inaction.

**Recommended fix.**
- Immediately assess whether Kogein's concurrent breaches (failure to provide hourly Severity 1 status updates required by Exhibit B § B.3; failure to meet resolution times) support a tolling, waiver, or estoppel argument against enforcement of the deemed-acceptance deadline. Document the specific dates Kogein failed to provide updates.
- Send a supplemental letter to Kogein acknowledging the timing issue, asserting that Kogein's own breaches (non-compliance with Exhibit B reporting obligations) prevented Zovath from making an informed acceptance decision within the contractual window, and that Zovath treats the Rejection Notice as valid and effective. Frame this as a good-faith dispute under License Agreement § 5.5 (disputed amounts) and § 16.3 (escalation).
- In parallel, issue a formal notice under License Agreement § 10.2 (software warranty) identifying each Nonconformity as a material nonconformity, starting the 30-day cure clock independently of the SOW acceptance procedure. This preserves the termination-and-refund remedy regardless of how the deemed-acceptance question is resolved.
- If Kogein invoices the $212,000 Milestone 3 payment, dispute it under License Agreement § 5.5 and assert that Milestone 3 has not been achieved because Acceptance has not validly occurred.

---

## 2. Change of Control Consent Not Obtained — Termination Risk at Merger Closing

**Where:** License Agreement § 14.2; Side Letter, Recitals B–D and § 1.1–1.3; Lease § 13.2(c).

**Issue.** License Agreement § 14.2 provides:

> "Any Change of Control of Licensee, or of any entity that Controls Licensee, shall be deemed an assignment of this Agreement by Licensee and requires the prior written consent of Licensor under Section 14.1. If a Change of Control occurs without Licensor's prior written consent, Licensor may terminate this Agreement by giving Licensee thirty (30) days' written notice."

"Change of Control" is defined in § 1.6 to include a transaction in which a person acquires more than 50% of the voting equity, or a merger in which pre-transaction holders do not continue to hold more than 50%.

The Side Letter (Recital C) discloses that on September 4, 2026, Zovath Holdings, LLC (which owns 100% of Zovath) entered into a Merger Agreement with Ashcombe Animal Health Partners, L.P. Under the deal, a wholly owned subsidiary of Ashcombe merges with and into Holdings, and Holdings survives. At closing (expected January 2027), Ashcombe will control Holdings, which controls Zovath. This is unambiguously a "Change of Control of… any entity that Controls Licensee" under § 14.2.

The Side Letter acknowledges the merger in its Recitals but **does not obtain Kogein's consent, waive the consent requirement, or otherwise address § 14.2.** There is no provision in the Side Letter that the Change of Control will not be treated as a deemed assignment, nor any representation that Kogein consents to it.

By contrast, the Lease (§ 13.2(c)) expressly permits "any transfer of equity interests in Tenant, or in any entity that directly or indirectly controls Tenant, including by merger of any such entity" without Landlord consent. The Lease is not a problem.

**Why it matters.** If the Ashcombe merger closes in January 2027 without Kogein having given prior written consent under § 14.1/§ 14.2:
- The transaction is a deemed assignment.
- Kogein may terminate the entire License Agreement on 30 days' notice.
- Termination would end the license at all three sites (Sites 1, 2, and 3), trigger the data return/destruction obligations (§ 6.5), and eliminate the Side Letter's Site 3 arrangements.
- Zovath would be operating a veterinary reference laboratory without a LIMS, with only a 90-day data export window and a 6-month transition period (§ 13.6) — and Kogein could argue that the transition assistance obligation is itself subject to the terminated agreement's terms.

This is an existential risk to Zovath's operations.

**Recommended fix.**
- Before the merger closes, obtain Kogein's prior written consent to the Change of Control under § 14.2. This can be structured as:
  - A short amendment or side letter in which Kogein consents to the specific transaction described in Recital C of the existing Side Letter; or
  - A provision added to the Side Letter (or a new side letter) stating that Kogein consents to the Change of Control resulting from the Merger Agreement and that § 14.2 will not be triggered by it.
- If Kogein conditions consent on commercial terms (e.g., a fee increase, shortened term, or removal of the auto-renewal), negotiate those terms now while Zovath has leverage (Kogein wants the Site 3 revenue and the ongoing subscription).
- Calendar the consent as a **condition precedent** to closing the merger. If consent is not obtained before closing, Zovath should not close.
- Confirm that the Side Letter's termination provisions (§ 8.1–8.3) do not inadvertently provide Kogein with an additional exit: § 8.1 terminates the Side Letter if the Merger Agreement is terminated, but it does not address what happens if the Merger Agreement closes without § 14.2 consent.

---

## 3. "Data Incident" Definition Requires Gross Negligence or Willful Misconduct — Guts Uncapped Liability

**Where:** Quality Agreement § 2.4; License Agreement §§ 1.2, 11.2, 11.3(b), 8.4.

**Issue.** License Agreement § 11.3(b) carves "Licensor's liability arising from Data Incidents" out of the liability cap in § 11.2 (12 months of fees). The purpose is clear: Zovath should have uncapped recourse if Kogein compromises its data.

However, License Agreement § 1.2 defines "Data Incident" by reference to the Quality Agreement: *"'Data Incident' has the meaning given in the Quality Agreement."*

Quality Agreement § 2.4 defines "Data Incident" as:

> "any unauthorized access to, or acquisition, use, disclosure, alteration, corruption, loss or destruction of, Customer Data while in the custody or control of Licensor or its Subcontractors, **solely to the extent caused by the gross negligence or willful misconduct** of Licensor or its Subcontractors or their respective personnel."

The bolded qualifier means that a data breach caused by ordinary negligence — a misconfigured access control, a failed patch, a phishing success despite reasonable security measures, a subcontractor's inadvertent exposure — is **not** a "Data Incident." It is only a "Security Event" (QA § 2.9), which triggers the 24-hour notification obligation (QA § 9.2) but does **not** trigger the uncapped liability in License Agreement § 11.3(b).

**Why it matters.** For a veterinary reference laboratory handling client data, animal owner information, and potentially sensitive medical records, the most likely data breach scenarios involve ordinary negligence (human error, configuration mistakes, social engineering), not gross negligence or willful misconduct. As drafted, Zovath's liability cap (12 months of fees ≈ $684,000, or ≈ $855,000 with the Site 3 fee) would apply to most realistic data breach scenarios. The uncapped protection that § 11.3(b) was designed to provide is effectively illusory.

This also interacts with the insurance requirements: License Agreement § 15.1(c) requires Kogein to carry $5,000,000 in cyber liability insurance, suggesting the parties contemplated data breach exposure well above the liability cap. The cap and the insurance requirement are in tension given the narrow "Data Incident" definition.

**Recommended fix.**
- Amend Quality Agreement § 2.4 to remove the "solely to the extent caused by the gross negligence or willful misconduct" qualifier. The definition should cover any unauthorized access, acquisition, use, disclosure, alteration, corruption, loss, or destruction of Customer Data, regardless of fault. Fault should be relevant to whether Kogein is *liable* (through warranty, breach, or negligence claims), not to whether the *uncapped liability carve-out* applies.
- If Kogein resists, a fallback position: remove the qualifier for "loss," "corruption," and "destruction" of Customer Data (where the harm is objective and measurable) while retaining it for "unauthorized access" or "disclosure" (where the harm is more speculative). Even this partial fix would protect Zovath against the most damaging scenarios (e.g., ransomware destroying data, a failed backup leading to data loss).
- This amendment should be negotiated before the Site 3 Activation Date, when Zovath has maximum leverage (Kogein needs the Site 3 expansion to proceed).

---

## 4. Conflicting Governing Law and Forum: SOW (Texas) vs. License Agreement (Delaware)

**Where:** SOW No. 1, §§ 9.1–9.2; License Agreement, §§ 16.1–16.2; Side Letter, § 9.3; NDA, §§ 10.1–10.2.

**Issue.** The documents specify different governing laws and forums:

| Document | Governing Law | Forum |
|---|---|---|
| License Agreement (§§ 16.1–16.2) | Delaware | State or federal courts, Wilmington, DE |
| SOW No. 1 (§§ 9.1–9.2) | Texas | **State courts only**, Travis County, TX |
| Side Letter (§ 9.3) | Delaware (by incorporation of License Agreement §§ 16.1–16.5) | Wilmington, DE |
| NDA (§§ 10.1–10.2) | Delaware | State or federal courts, Wilmington, DE |

License Agreement § 2.3 (Order of Precedence) provides that the SOW "shall prevail with respect to the Services." The current dispute involves the Go-Live Deliverables and implementation Services, so Texas law and Travis County state court would likely govern.

**Why it matters.**
- **Home-court advantage for Kogein.** Kogein is a Texas LLC with its principal place of business in Austin (Travis County). Zovath is an Ohio corporation. Litigating in Kogein's home forum is costly and inconvenient for Zovath.
- **State court only.** SOW § 9.2 specifies "state courts" — not "state or federal courts" as in the License Agreement. This may limit Zovath's ability to access federal court (e.g., for injunctive relief or if diversity jurisdiction exists).
- **Split governance.** A single dispute (e.g., the Nonconformities) may implicate both the SOW (acceptance, correction, fees for Services) and the License Agreement (warranty, data rights, termination, liability cap). The parties could end up with competing characterizations of the same facts under different legal regimes.
- **Texas vs. Delaware substantive law.** Texas and Delaware differ on issues such as the enforceability of deemed-acceptance clauses, the scope of warranty remedies, and the availability of equitable relief. The outcome of the current dispute could depend on which body of law applies.

**Recommended fix.**
- In the next amendment or renewal negotiation, conform SOW § 9 to the License Agreement's Delaware governing law and forum. At minimum, add "federal" to the forum clause.
- For the current dispute, if Kogein files in Travis County state court, evaluate whether Zovath can remove to federal court on diversity grounds (Zovath is a Delaware corporation with principal place of business in Ohio; Kogein is a Texas LLC — diversity exists if the LLC's citizens are considered). If removal is unavailable due to the state-court-only language, consider whether the clause is unenforceable as applied to a party seeking injunctive relief (License Agreement § 16.3 carves out "an action for injunctive or other equitable relief" from the escalation requirement, and NDA § 10.2 similarly preserves interim injunctive relief "in any court of competent jurisdiction").
- Going forward, ensure that any new SOW (including SOW No. 2 for Site 3) uses the same governing law and forum as the License Agreement.

---

## 5. Asymmetric Assignment Rights

**Where:** License Agreement § 14.1.

**Issue.** § 14.1 provides:
- **Licensee** may not assign without Licensor's prior written consent.
- **Licensor** may assign "to any person without the consent of Licensee," with only after-the-fact written notice.

Combined with § 14.2 (Change of Control of Licensee = deemed assignment requiring consent), the result is:
- If Zovath is acquired or changes control → Kogein can terminate.
- If Kogein is acquired or changes control → Zovath must accept the new owner, with no consent right and no termination right.

**Why it matters.** Kogein could be acquired by a competitor of Zovath, by a private equity firm that strips support investment, or by an entity with inferior security practices. Zovath would have no contractual right to object, terminate, or renegotiate. Given that Zovath's entire laboratory operations run on this platform, being locked into a relationship with an unknown successor is a significant operational and security risk.

**Recommended fix.**
- Negotiate a mutual assignment provision: either party may assign only with the other's consent (not to be unreasonably withheld), or at minimum, give Zovath a termination right (with pro rata refund) if Kogein undergoes a Change of Control or assigns the Agreement to a competitor.
- Add a provision that any assignment by Kogein does not relieve it of liability for obligations accrued before the assignment.
- Include this in the next amendment (e.g., when negotiating the § 14.2 consent for the Ashcombe merger, use the leverage to also fix § 14.1).

---

## 6. Side Letter Circularity: SOW No. 2 Signing Deadline Runs from Site 3 Activation Date, Which Depends on SOW No. 2

**Where:** Side Letter §§ 1.2, 5.1, 5.3.

**Issue.** The provisions create a circular dependency:

- § 1.2: Site 3 Activation Date = the **later** of (a) first Business Day after Closing, and (b) date Licensor makes a production tenant available under § 5.3.
- § 5.3: Licensor shall make the tenant available within 15 Business Days after the **later** of Closing and **signing of SOW No. 2**.
- § 5.1: Parties shall use commercially reasonable efforts to sign SOW No. 2 "no later than thirty (30) days **after the Site 3 Activation Date**."

If SOW No. 2 is not signed, the 15-Business-Day clock in § 5.3 does not start, the tenant is not made available, prong (b) of § 1.2 is not satisfied, and the Site 3 Activation Date does not occur. But the deadline to sign SOW No. 2 runs from the Site 3 Activation Date. The result is a **deadlock**: neither obligation has a trigger.

**Why it matters.** If the Parties disagree on SOW No. 2 terms (scope, pricing, timeline), Kogein has no contractual deadline to sign it. Zovath cannot activate Site 3, cannot begin migrating the Lexington Facility, and cannot meet its post-merger integration timeline. Meanwhile, Zovath is operating the Lexington Facility on a legacy system with no contractual obligation on Kogein to resolve the impasse.

**Recommended fix.**
- Amend § 5.1 to require the Parties to sign SOW No. 2 within 30 days after the **Closing** (not after the Site 3 Activation Date). Alternatively, set a long-stop date: if SOW No. 2 is not signed within 60 days after Closing, either Party may terminate the Side Letter.
- Add a dispute resolution mechanism specific to SOW No. 2 negotiation: if the Parties cannot agree within 30 days after Closing, the issue goes to the steering committee or executive escalation under License Agreement § 16.3.
- Clarify that the indicative pricing in § 5.5 ($245,000) serves as the starting point for SOW No. 2 and that material deviation requires justification.

---

## 7. Kogein's Failure to Provide Required Status Updates — Independent Breach

**Where:** License Agreement, Exhibit B § B.3; Rejection Letter § 4.2.

**Issue.** Exhibit B § B.3 requires: "Licensor shall provide status updates for Severity 1 issues at least every hour, and for Severity 2 issues at least every four (4) hours, until resolved."

The Rejection Letter (§ 4.2) states: "Status updates for the Severity 1 defects have not been provided at the hourly intervals that Section B.3 requires."

The two Severity 1 defects (KGN-INC-40409, PCR misassignment; KGN-INC-40417, auto-verification against wrong species ranges) have been open since at least the Go-Live Date (October 26, 2026). As of the Rejection Letter date (November 20, 2026), that is approximately 25 days. If Kogein has not provided hourly updates, it has missed roughly 600 required updates for the Severity 1 issues alone.

**Why it matters.**
- This is an independent, continuing breach of the Support Services obligations (License Agreement § 4.2) and the Service Levels (Exhibit B).
- It supports Zovath's argument that Kogein's conduct prevented timely rejection (see Issue 1): if Kogein was not providing the required status updates, Zovath could not have made an informed go/no-go decision within the 10-Business-Day window.
- It contributes to a pattern of material breach supporting termination under License Agreement § 13.2 (30-day cure period).
- It may support a claim for service credits or damages, though Exhibit B § B.2 ties credits to availability (not responsiveness). The License Agreement § 4.3 states that service credits "are not Licensee's sole remedy for a failure to meet the Service Levels," preserving other claims.

**Recommended fix.**
- Send a formal breach notice under License Agreement § 13.2 identifying the failure to provide status updates as a material breach, with a 30-day cure period. This starts the clock for termination if Kogein does not cure.
- Document the specific dates and times when updates were required but not provided (pull from the help desk ticket history in Attachment B to the Rejection Letter).
- In any negotiation with Kogein, use this independent breach as leverage: it is not subject to the SOW's deemed-acceptance issue and it is ongoing.

---

## 8. Quality Contacts Not Designated in Appendix B

**Where:** Quality Agreement § 3.3, Appendix B; Rejection Letter § 9.2.

**Issue.** Quality Agreement § 3.3 required each Party to designate a Quality Contact and deputy "within five (5) Business Days after the QA Effective Date" (June 15, 2026), i.e., by approximately June 22, 2026. Appendix B still reads "To be designated under Section 3.3" for both Parties' Quality Contacts and deputies.

The Rejection Letter (§ 9.2) directs quality-related correspondence to "security@zovathdx.com until Zovath's designation under Section 3.3 of the Quality Agreement is updated," implying that a designation was made informally but never reflected in the Appendix.

**Why it matters.**
- The Quality Contact is the designated recipient for Deviation notices (QA § 10.4), Security Event notifications (QA § 9.2), interface failure alerts (QA § 6.6), and quality review meeting coordination (QA § 3.4). If no valid designation exists, there is ambiguity about who at each Party has authority to receive these notices and make quality decisions.
- In the current dispute, Zovath has recorded the Nonconformities as Deviations (Rejection Letter § 6.1) and is requesting Kogein's Deviation records and CAPAs. If Kogein's Quality Contact is not properly designated, Kogein could argue it has not been validly notified.

**Recommended fix.**
- Immediately confirm in writing (e-mail is sufficient for operational communications under QA § 14.1) the names and contact details of both Parties' Quality Contacts and deputies, and amend Appendix B by a short written instrument under QA § 14.3.
- Confirm that Kogein's Quality Contact has received the Deviation records referenced in Rejection Letter § 6.1.

---

## 9. SOW Forum Limited to State Court — No Federal Forum Access

**Where:** SOW No. 1 § 9.2.

**Issue.** SOW § 9.2 submits the Parties to "the exclusive jurisdiction of the **state courts** located in Travis County, Texas." Unlike License Agreement § 16.2 ("state **or federal** courts located in Wilmington, Delaware"), the SOW omits federal court.

**Why it matters.**
- If Zovath needs to seek injunctive relief in federal court (e.g., to prevent Kogein from destroying Customer Data or assigning the Agreement to an unsuitable successor), the SOW's state-court-only clause may be invoked to block federal jurisdiction over Services-related claims.
- The clause may also limit Zovath's ability to remove a Kogein-filed state court action to federal court on diversity grounds, depending on how a Texas court interprets the forum selection clause.
- This issue is compounded by Issue 4 (Texas governing law): Zovath would be litigating in Kogein's home state, under Kogein's home state law, in Kogein's home state court.

**Recommended fix.**
- In the next SOW amendment or in SOW No. 2, conform the forum clause to the License Agreement: "state or federal courts located in [agreed venue]."
- For the current dispute, if Kogein files in Travis County state court, evaluate removal to the United States District Court for the Western District of Texas on diversity grounds. The state-court-only language in § 9.2 may not bar removal (which is a statutory right under 28 U.S.C. § 1441), but it could support a motion to remand. This should be assessed with local Texas counsel if it comes to that.

---

## 10. Side Letter Does Not Address Carry-Over of SOW No. 1 Nonconformities to Site 3

**Where:** Side Letter §§ 4.1, 5.2, 5.7; SOW No. 1 § 2.11(a); Rejection Letter § 3.

**Issue.** Side Letter § 5.7 states: "No activity under this Side Letter or Statement of Work No. 2 shall delay Licensor's performance of the Services under SOW No. 1." This addresses the risk that Site 3 work diverts Kogein resources away from fixing SOW No. 1 issues. However, it does not address the reverse risk: that the **systemic** Nonconformities identified in the Rejection Letter (auto-verification logic, interface mapping, data migration quality, report amendment tracking) will manifest at Site 3 when it goes live.

The Nonconformities are not site-specific configuration errors; they reflect defects in how the Licensed Software handles:
- Species-specific reference ranges in auto-verification (Nonconformity 1) — a platform-level logic issue.
- Interface result mapping (Nonconformities 3, 4) — a platform-level integration issue.
- Report status codes transmitted through gateways (Nonconformity 7) — a platform-level reporting issue.
- Billing interface trigger logic (Nonconformity 8) — a platform-level interface issue.

When Site 3 is implemented under SOW No. 2, the same platform defects will likely recur unless they are fixed at the platform level first.

**Why it matters.** Zovath does not want to repeat the current crisis at Site 3: another Go-Live, another set of Nonconformities, another 10-Business-Day rejection window (which Zovath already missed once). The Lexington Facility will be processing 1,800–2,200 accessions per Business Day (Side Letter, Schedule 1), so the impact of any defect will be significant.

**Recommended fix.**
- In SOW No. 2, include an express precondition: Go-Live at Site 3 shall not occur until all Severity 1 and Severity 2 Nonconformities identified in the Rejection Letter dated November 20, 2026 have been corrected, deployed to production, and verified by Zovath.
- Include in SOW No. 2's acceptance criteria a specific test that the platform-level defects (auto-verification species logic, interface mapping integrity, report amendment status codes, billing trigger logic) have been resolved and will not recur at Site 3.
- Extend the UAT period for Site 3 to include regression testing of the specific Nonconformities from SOW No. 1.
- Negotiate this as part of the SOW No. 2 discussion, using the current dispute as leverage: Kogein needs Zovath's cooperation to resolve the SOW No. 1 issues, and Zovath needs Kogein's commitment to fix them before Site 3 goes live.

---

## 11. NDA Sample Data Deletion — No Certification on File

**Where:** NDA § 5.3; License Agreement effective March 2, 2026.

**Issue.** NDA § 5.3 requires Kogein to delete all Sample Data "within thirty (30) days after the earlier of: (a) the completion of the evaluation activity for which it was provided; and (b) Zovath's written request." On request, "an officer of Kogein shall certify the deletion in writing."

The evaluation was completed no later than March 2, 2026 (signing of the License Agreement), which ended the Disclosure Period under NDA § 8.1(b). The 30-day deletion deadline would have been approximately April 1, 2026. There is no certification of deletion in the file.

**Why it matters.** Sample Data includes "sample accession records, test orders, test results, laboratory reports and instrument output files, and any information in them about Zovath's veterinary practice clients or about animal owners" (NDA § 1.5). If Kogein still possesses this data, it is outside the License Agreement's data protection framework (which governs "Customer Data" in the production environment) and subject only to the NDA's general confidentiality obligations. The NDA's obligations continue for 3 years after the Disclosure Period ends (NDA § 8.2), i.e., until March 2, 2029, but the protection is less specific than the Quality Agreement's security requirements.

**Recommended fix.**
- Send a written request to Kogein under NDA § 5.3 for certification that all Sample Data has been deleted. If Kogein cannot certify, request a description of where the data resides and the security measures applied.
- Confirm that the NDA's obligations (which continue until March 2, 2029) are not inadvertently superseded by the License Agreement's confidentiality provisions (which run 5 years post-termination). The two regimes should be read as cumulative.

---

## Summary Table

| # | Issue | Severity | Document(s) | Urgency |
|---|---|---|---|---|
| 1 | Rejection Notice 8 BD late — deemed acceptance | **Critical** | SOW § 5.2; Rejection Letter | Immediate |
| 2 | Change of Control consent not obtained | **Critical** | License Agt § 14.2; Side Letter Recital C | Before merger closing (Jan 2027) |
| 3 | "Data Incident" requires gross negligence | **High** | QA § 2.4; License Agt §§ 1.2, 11.3(b) | Next amendment cycle |
| 4 | Conflicting governing law/forum (TX vs. DE) | **High** | SOW §§ 9.1–9.2; License Agt §§ 16.1–16.2 | Next SOW / amendment |
| 5 | Asymmetric assignment rights | **Medium** | License Agt § 14.1 | Next amendment cycle |
| 6 | Side Letter circularity (SOW No. 2 / Activation Date) | **Medium** | Side Letter §§ 1.2, 5.1, 5.3 | Before Closing |
| 7 | Kogein's failure to provide status updates | **Medium** | Exhibit B § B.3; Rejection Letter § 4.2 | Ongoing — use as leverage |
| 8 | Quality Contacts not designated | **Low** | QA § 3.3, App. B | Immediate (administrative) |
| 9 | SOW forum state-court only | **Low** | SOW § 9.2 | Next SOW |
| 10 | Site 3 carry-over risk from SOW No. 1 defects | **Medium** | Side Letter § 5.7; SOW No. 2 (to be negotiated) | Before SOW No. 2 signed |
| 11 | NDA Sample Data deletion not certified | **Low** | NDA § 5.3 | Prompt |