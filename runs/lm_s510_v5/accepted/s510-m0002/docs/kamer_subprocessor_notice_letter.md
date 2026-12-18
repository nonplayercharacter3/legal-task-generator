**KAMER CLINICAL SOFTWARE, INC.**
1800 Harborview Drive, Suite 400
Baltimore, Maryland 21230

November 20, 2026

**VIA NATIONALLY RECOGNIZED OVERNIGHT COURIER AND EMAIL**

Vapax Dental Partners, LLC
2250 Corporate Commons Parkway, Suite 300
Malvern, Pennsylvania 19355
Attention: Chief Legal Officer
Email: legal@vapaxdental.com

With a copy by email to:
Privacy Officer, Vapax Dental Partners, LLC (privacy@vapaxdental.com)
Quality Representative, Vapax Dental Partners, LLC

**Re: Notice of New Subprocessor: Backup, Storage and Disaster Recovery Services. Software License Agreement dated as of March 2, 2026 between Kamer Clinical Software, Inc. and Vapax Dental Partners, LLC, and related Data Processing Addendum**

Dear Counsel:

## 1. PURPOSE OF THIS NOTICE

**1.1 Notice Given.** This letter is written notice from Kamer Clinical Software, Inc. (**"Licensor"**) to Vapax Dental Partners, LLC (**"Customer"**) under Section 4.2 of the Data Processing Addendum dated as of March 2, 2026 between Licensor and Customer (the **"DPA"**). The DPA forms part of the Software License Agreement dated as of March 2, 2026 between the same parties (the **"License Agreement"**). Licensor intends to engage a new Subprocessor to provide backup, storage and disaster recovery services for the Hosted Services.

**1.2 Delivery.** This letter is delivered in accordance with Section 17.4 of the License Agreement and Section 12.3 of the DPA.

**1.3 Defined Terms.** Capitalized terms used but not defined in this letter have the meanings given to them in the License Agreement or the DPA, as applicable.

**1.4 Quality Agreement Notice.** This letter also serves as notice to Customer's Quality Representative under Section 7.2(e) of the Software Quality Agreement dated as of March 2, 2026 (the **"Quality Agreement"**). Section 7.2(e) requires notice because the backup hosting of the Software will move to different data center regions.

## 2. THE NEW SUBPROCESSOR

**2.1 Identity.** Licensor intends to engage the following entity as a Subprocessor:

**Granitefield Data Vaulting, Inc.**, a Delaware corporation with its principal place of business at 4400 Lakeshore Commerce Drive, Suite 210, Columbus, Ohio 43219 (**"Granitefield"**).

**2.2 Nature of Engagement.** Granitefield is an independent provider of encrypted backup, immutable storage and disaster recovery infrastructure. Its customers are primarily in the healthcare and financial services sectors. Granitefield is not an Affiliate of Licensor or of Kamer Holdings Corp.

**2.3 Effect on Existing Subprocessor.** Granitefield will replace Northvale Cloud Services, Inc. (**"Northvale"**) for the backup and disaster recovery functions that Northvale currently performs under Annex C of the DPA. Northvale will continue to provide infrastructure hosting and production storage for the Hosted Services from its Virginia and Oregon regions. Licensor's other Subprocessors listed in Annex C are unchanged:

(a) Clearpath Claims Exchange, LLC;

(b) Relaymark Communications, Inc.; and

(c) Kamer Support Services LLC.

## 3. INFORMATION REQUIRED BY SECTION 4.2 OF THE DPA

**3.1 Legal Name and Location.** The Subprocessor's legal name is Granitefield Data Vaulting, Inc. Its principal place of business is in Columbus, Ohio, United States.

**3.2 Processing Activities.** Granitefield will perform the following Processing activities for Customer Data:

(a) receiving and storing encrypted daily backup copies of Customer Data from Licensor's production environment;

(b) maintaining encrypted backup copies in immutable, write-once storage for the applicable backup rotation cycle;

(c) storing encrypted snapshots and replication data used for disaster recovery;

(d) providing the standby infrastructure from which the Hosted Services would be restored and operated during a declared disaster recovery event;

(e) supporting Licensor's annual disaster recovery testing under Section 4.7 of the License Agreement; and

(f) destroying backup media and backup copies at the end of the applicable rotation cycle, or on Licensor's instruction.

**3.3 Categories of Customer Data.** Backups and disaster recovery replicas are complete copies of the production data set. Granitefield will therefore store all categories of Customer Data described in Annex A of the DPA. This includes:

(a) patient demographic and contact information;

(b) dates of birth;

(c) insurance identifiers and subscriber information;

(d) appointment histories;

(e) medical and dental histories, clinical notes, periodontal charts, treatment plans and prescriptions;

(f) radiographs, intraoral images and other diagnostic images;

(g) consent forms;

(h) ledgers, claims, remittances and payment records; and

(i) Authorized User account and audit log data.

**3.4 Locations of Processing and Storage.** Customer Data will be Processed and stored only in the following Granitefield facilities in the United States:

(a) **primary backup vault:** New Albany, Ohio (Granitefield region US-Central-1); and

(b) **secondary backup vault and disaster recovery site:** Phoenix, Arizona (Granitefield region US-Southwest-1).

No Customer Data will be Processed, stored or accessed outside the United States. Granitefield personnel with logical access to the storage environment are located in the United States. Those personnel have no access to Customer Data in unencrypted form during routine operations. Section 3.7 of the DPA applies, and Licensor does not seek Customer's consent to any offshore Processing.

**3.5 Proposed Commencement Date.** Granitefield will not begin Processing Customer Data before **January 4, 2027**. That date is more than thirty (30) days after the date of this notice, as Section 4.2 of the DPA requires. The transition steps and timing are described in Attachment 4.

## 4. REASONS FOR THE CHANGE

**4.1 Background.** Licensor is consolidating its backup and disaster recovery architecture across its customer base. It has selected Granitefield following a competitive review of providers. The review considered the following factors:

(a) security certifications and audit history;

(b) support for immutable, ransomware-resistant backup storage;

(c) geographic separation between the production environment and backup locations;

(d) recovery performance; and

(e) healthcare-specific compliance experience.

**4.2 Expected Benefits.** Licensor expects the change to deliver the following:

(a) **Separation from production infrastructure.** Backup copies will be held by a different provider and in different regions from the production environment. Customer Data will therefore no longer depend on a single infrastructure provider for both production and recovery.

(b) **Immutable storage.** Backup copies will be written to immutable storage that cannot be altered or deleted during the retention period, including by Licensor administrators.

(c) **Improved recovery performance.** Granitefield's standby infrastructure has been tested to support recovery well within the recovery point objective of four (4) hours and the recovery time objective of eight (8) hours required by Section 4.7 of the License Agreement and Annex B of the DPA.

(d) **Independent audit coverage.** Granitefield maintains its own SOC 2 Type II report and HITRUST certification covering the services it will provide. These are summarized in Attachment 2.

**4.3 No Change to Customer Commitments.** The change does not affect Licensor's commitments to Customer under any of the following:

(a) the License Agreement, including the backup frequency, the geographic separation requirement and the disaster recovery commitments in Section 4.7;

(b) the security program in Section 7.4 of the License Agreement;

(c) the Availability Commitment in Section 4.2 of the License Agreement; or

(d) the DPA.

No action is required of Customer's Authorized Users, and there will be no change to the Software or to clinic workflows.

## 5. CONTRACTUAL AND COMPLIANCE ARRANGEMENTS

**5.1 Subprocessor Agreement.** Licensor and Granitefield have executed a master services agreement and a business associate subcontractor agreement. Both were signed on November 12, 2026, and both take effect on the commencement date in Section 3.5. Licensor confirms that, consistent with Section 4.4 of the DPA, these agreements:

(a) impose data protection obligations on Granitefield that are no less protective of Customer Data than those in the DPA;

(b) meet the requirements for business associate subcontractor agreements in 45 C.F.R. §§ 164.502(e)(1)(ii) and 164.504(e);

(c) prohibit Granitefield from accessing, using or disclosing Customer Data except as necessary to perform the services described in Section 3.2 or as required by law;

(d) prohibit Processing or storage of Customer Data outside the United States;

(e) require Granitefield to notify Licensor within twenty-four (24) hours after becoming aware of any actual or reasonably suspected unauthorized access to, or acquisition, use, disclosure, alteration, loss or destruction of, Customer Data in Granitefield's systems, so that Licensor can comply with Section 5.1 of the DPA;

(f) require Granitefield to cooperate with forensic investigations and preserve logs and evidence;

(g) give Licensor audit rights sufficient for Licensor to meet its audit obligations to Customer under Section 7 of the DPA;

(h) require Granitefield to destroy Customer Data in accordance with NIST Special Publication 800-88 at the end of each backup rotation cycle and on termination, and to certify that destruction in writing; and

(i) prohibit Granitefield from engaging any further subcontractor to Process Customer Data without Licensor's prior written consent.

**5.2 Copies of Data Protection Terms.** On Customer's request, Licensor will provide a copy of the data protection terms of the Granitefield agreements under Section 4.4 of the DPA. Commercial terms unrelated to data protection will be redacted.

**5.3 Due Diligence.** Licensor completed its pre-engagement security assessment of Granitefield on October 30, 2026, as required by Section 4.6 of the DPA. Licensor concluded that Granitefield maintains safeguards at least equivalent to the Security Measures in Annex B of the DPA. A summary of the assessment is in Attachment 2. Licensor will repeat the assessment at least annually.

**5.4 Responsibility for Subprocessor.** As provided in Section 4.5 of the DPA, Licensor remains responsible to Customer for Granitefield's performance of its obligations, and for Granitefield's acts and omissions in Processing Customer Data, as if they were Licensor's own.

**5.5 Risk Analysis Update.** Licensor will update its HIPAA risk analysis to reflect the engagement of Granitefield before Granitefield begins Processing Customer Data, as Section 6.2 of the DPA requires. A summary of the updated risk analysis will be available to Customer on request under Section 7.1(c) of the DPA.

## 6. CUSTOMER'S RIGHT TO OBJECT

**6.1 Right to Object.** Under Section 4.3 of the DPA, Customer may object to the engagement of Granitefield on reasonable grounds relating to data protection or security. To do so, Customer must give written notice to Licensor within thirty (30) days after receiving this letter.

**6.2 Where to Send an Objection.** Any objection should be sent to Licensor's notice address in Section 17.4 of the License Agreement, Attention: General Counsel, with a copy by email to legal@kamerclinical.com and privacy@kamerclinical.com.

**6.3 Content of an Objection.** To allow the parties to address Customer's concerns efficiently, Licensor asks that any objection describe the grounds for it in reasonable detail.

**6.4 Procedure After an Objection.** If Customer objects, Licensor will discuss Customer's concerns in good faith, as Section 4.3 of the DPA provides. Pending resolution, Licensor will not begin transferring Customer Data to Granitefield. Northvale will continue to perform backup and disaster recovery for Customer Data in the meantime.

**6.5 Requests for Information.** Licensor will be glad to arrange a call with Customer's Privacy Officer, information security team or Quality Representative before the objection period expires. Licensor's information security team can walk through the Granitefield architecture and respond to any questions. Customer may also request additional due diligence materials, including Granitefield's SOC 2 Type II report, under appropriate confidentiality protections.

## 7. GOVERNANCE AND REPORTING

**7.1 Quarterly Governance Meeting.** Licensor will report on the status of the transition at the next quarterly governance meeting under Section 16.3 of the License Agreement. Licensor will also report on Granitefield's performance in the monthly quality report under Section 13.1 of the Quality Agreement once the transition is complete.

**7.2 Disaster Recovery Testing.** Licensor's 2027 annual disaster recovery test will be the first to use the Granitefield environment. It is scheduled for the second calendar quarter of 2027. Licensor will give Customer a summary of the results under Section 4.7 of the License Agreement.

## 8. CONTACTS

Please direct questions about this notice to:

**Legal and contractual matters:**
Priya N. Venkataraman, General Counsel
Kamer Clinical Software, Inc.
legal@kamerclinical.com
(410) 555-0182

**Privacy and security matters:**
Marcus J. Ellery, Chief Information Security Officer and HIPAA Security Official
Kamer Clinical Software, Inc.
privacy@kamerclinical.com
(410) 555-0147

**Transition and operational matters:**
Customer's assigned relationship manager, or the Licensor Quality Representative designated under Section 4.1 of the Quality Agreement.

Thank you for your continued partnership. We look forward to answering any questions Customer may have.

Very truly yours,

**KAMER CLINICAL SOFTWARE, INC.**

By: ______________________________
Name: Priya N. Venkataraman
Title: General Counsel

cc: Daniel R. Ostrowski, Chief Executive Officer, Kamer Clinical Software, Inc.
Marcus J. Ellery, Chief Information Security Officer, Kamer Clinical Software, Inc.

Attachments:
1. Subprocessor Information Sheet
2. Security and Due Diligence Summary
3. Updated Annex C (Approved Subprocessors)
4. Transition Plan and Timeline

---

## ATTACHMENT 1: SUBPROCESSOR INFORMATION SHEET

| Item | Information |
|---|---|
| Legal name | Granitefield Data Vaulting, Inc. |
| Jurisdiction of organization | Delaware |
| Principal place of business | 4400 Lakeshore Commerce Drive, Suite 210, Columbus, Ohio 43219 |
| Ownership | Privately held; not an Affiliate of Licensor or Kamer Holdings Corp. |
| Years in operation | Eleven (11) |
| Role | Backup, storage and disaster recovery provider for the Hosted Services |
| Replaces | Northvale Cloud Services, Inc., for backup and disaster recovery functions only |
| Processing locations | New Albany, Ohio (US-Central-1); Phoenix, Arizona (US-Southwest-1) |
| Offshore access | None |
| Categories of Customer Data | All categories described in Annex A of the DPA |
| Categories of Individuals | All categories described in Annex A of the DPA |
| Encryption in transit | TLS 1.2 or higher over dedicated private interconnect |
| Encryption at rest | AES-256; keys held in Licensor's key management service, not by Granitefield |
| Backup frequency | At least once every twenty-four (24) hours, with incremental snapshots every four (4) hours |
| Backup retention cycle | Rolling cycle not exceeding ninety (90) days |
| Storage model | Immutable, write-once storage with retention lock |
| Certifications | SOC 2 Type II (Security, Availability, Confidentiality); HITRUST CSF r2 Certified; ISO/IEC 27001:2022 |
| Business associate agreement | Executed November 12, 2026; effective January 4, 2027 |
| Further subcontracting | Not permitted without Licensor's prior written consent |
| Proposed commencement | Not earlier than January 4, 2027 |

---

## ATTACHMENT 2: SECURITY AND DUE DILIGENCE SUMMARY

**1. Assessment Scope.** Licensor's information security and privacy teams carried out the assessment between September 14 and October 30, 2026. The assessment covered:

(a) Granitefield's information security program, policies and governance;

(b) its most recent SOC 2 Type II report, covering the period July 1, 2025 to June 30, 2026, which included no exceptions relevant to the services to be provided to Licensor;

(c) its HITRUST CSF r2 certification and its ISO/IEC 27001:2022 certificate;

(d) the executive summary and remediation status of its most recent independent penetration test;

(e) physical security at both the New Albany and Phoenix facilities, including an on-site visit to the New Albany facility on October 8, 2026;

(f) personnel security, background check and training practices;

(g) incident response procedures and notification timelines;

(h) business continuity arrangements for Granitefield's own operations; and

(i) data destruction practices and certificates.

**2. Comparison with DPA Annex B.** The following table compares Granitefield's controls with the corresponding Security Measures in Annex B of the DPA.

| Annex B Control Area | Granitefield Control | Assessment |
|---|---|---|
| Governance | Written security program; designated CISO and HIPAA Security Officer; annual policy review | Equivalent |
| Access control | Role-based least-privilege access; unique IDs; MFA for all administrative access; quarterly access reviews; same-day revocation on separation | Equivalent or stronger |
| Encryption | AES-256 at rest; TLS 1.2+ in transit; customer-managed keys (Licensor retains key custody) | Stronger |
| Logging and monitoring | Centralized logging; 24/7 security operations center; log retention of seven (7) years | Equivalent or stronger |
| Vulnerability management | Weekly scanning; annual third-party penetration testing; critical vulnerabilities remediated within seven (7) days and high vulnerabilities within thirty (30) days | Equivalent or stronger |
| Physical security | SOC 2 Type II data centers in the United States; badge and biometric entry; video surveillance; environmental controls | Equivalent |
| Business continuity | Dual-region architecture; annual DR testing | Equivalent |
| Incident response | Documented and tested plan; notification to Licensor within 24 hours | Equivalent or stronger |
| Personnel | Background checks; exclusion list screening; annual HIPAA training | Equivalent |

**3. Findings.** The assessment identified no high-risk findings. Two low-risk observations were noted:

(a) **Visitor log retention.** Visitor log retention at the Phoenix facility was ninety (90) days. Licensor requested twelve (12) months. Granitefield implemented the change on November 6, 2026.

(b) **Disaster recovery runbook.** Granitefield's standard disaster recovery runbook did not include a Licensor-specific contact escalation path. A joint runbook has been prepared and will be finalized during the transition described in Attachment 4.

**4. Conclusion.** Licensor has concluded that Granitefield maintains safeguards at least equivalent to the Security Measures, as Section 4.6 of the DPA requires. On request and under appropriate confidentiality protections, Licensor will provide Customer with the following:

(a) a copy of Granitefield's SOC 2 Type II report;

(b) Granitefield's HITRUST letter of certification; and

(c) the executive summary of Licensor's assessment.

---

## ATTACHMENT 3: UPDATED ANNEX C (APPROVED SUBPROCESSORS)

Subject to Section 4.3 of the DPA, from the commencement date in Section 3.5 of this letter, the list of Subprocessors in Annex C of the DPA will read as follows:

| Subprocessor | Location of Processing | Processing Activities | Categories of Customer Data |
|---|---|---|---|
| Northvale Cloud Services, Inc. | United States (Virginia and Oregon regions) | Infrastructure hosting and production storage for the Hosted Services | All categories |
| Granitefield Data Vaulting, Inc. | United States (New Albany, Ohio and Phoenix, Arizona) | Backup storage, immutable backup retention and disaster recovery for the Hosted Services | All categories |
| Clearpath Claims Exchange, LLC | United States | Electronic claims submission, eligibility verification and remittance processing | Patient demographics, insurance data, claims and remittance data |
| Relaymark Communications, Inc. | United States | Patient appointment reminders by SMS and email | Patient name, contact details, appointment date and time, Licensed Site |
| Kamer Support Services LLC (Affiliate of Licensor) | United States | Tier 2 and Tier 3 technical support | All categories, accessed only as needed for support |

---

## ATTACHMENT 4: TRANSITION PLAN AND TIMELINE

**1. Overview.** The transition will move the backup and disaster recovery functions for Customer Data from Northvale to Granitefield. Licensor's backup protection will not lapse at any point. During the transition, Northvale and Granitefield will run in parallel until Licensor has verified complete, restorable backups in the Granitefield environment.

**2. Timeline.**

| Phase | Target Dates | Activities |
|---|---|---|
| Notice and objection period | November 20, 2026 to thirty (30) days after Customer's receipt of this letter | Customer review; Licensor available for questions and diligence calls |
| Pre-transition readiness | December 2026 | Finalize joint DR runbook; update HIPAA risk analysis; configure private interconnect and key management integration |
| Initial seeding | January 4 to January 15, 2027 | Encrypted full copy of Customer Data replicated to the Granitefield primary vault, then to the secondary vault |
| Parallel operation | January 15 to February 28, 2027 | Daily backups written to both Northvale and Granitefield; restore testing from the Granitefield environment |
| Restore validation | By February 15, 2027 | Full test restore of Customer Data to an isolated environment; integrity checks on record counts, image links and ledger balances |
| Cutover | March 1, 2027 | Granitefield becomes sole backup and DR provider; Northvale backup copies enter the destruction cycle |
| Destruction of Northvale backup copies | By May 30, 2027 | Northvale backup copies destroyed under NIST SP 800-88 within the backup rotation cycle; certificate of destruction obtained |

**3. Customer Impact.** The transition will be performed entirely within Licensor's hosted environment. No scheduled maintenance, downtime or change to the Software is expected. If any step of the transition requires scheduled maintenance, Licensor will give notice and perform the work in accordance with Section 4.3 of the License Agreement and Section 6.4 of the Quality Agreement.

**4. Change Control.** The transition is being managed as a Change under Section 7.1 of the Quality Agreement. It has been assigned a risk classification of "moderate." Licensor's change advisory function will review it before each phase begins.

**5. Rollback.** If restore validation does not succeed, or if parallel operation reveals any data integrity issue, Licensor will continue to rely on Northvale for backup and disaster recovery until the issue is resolved. Licensor will notify Customer's Quality Representative and will not proceed with cutover until a successful restore validation has been completed.

**6. Status Reporting.** Licensor will give Customer's Quality Representative written status updates at the end of each phase. Licensor will also confirm completion of cutover, and later the destruction of Northvale backup copies, in writing.