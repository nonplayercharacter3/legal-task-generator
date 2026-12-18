# QUALITY AGREEMENT

**Under the Software License Agreement dated March 2, 2026**

**Quality Agreement Number:** LAC-FMI-QA-001

**Quality Agreement Effective Date:** March 2, 2026

This Quality Agreement is entered into by **Lousisk Analytics Corp.**, a Delaware corporation with its principal place of business at 410 Harborview Drive, Suite 1200, Boston, Massachusetts 02210 ("**Lousisk**"), and **Febeix Medical Imaging, Inc.**, a Delaware corporation with its principal place of business at 2250 Corporate Ridge Parkway, Waukesha, Wisconsin 53186 ("**Febeix**"). It is entered into under the Software License Agreement between Lousisk and Febeix dated March 2, 2026 (the "**Agreement**"). Lousisk and Febeix are each a "**Party**" and together the "**Parties**."

---

## 1. PURPOSE, INCORPORATION AND INTERPRETATION

1.1 **Purpose.** This Quality Agreement sets out each Party's quality-system responsibilities for the Software and the Services as they are incorporated into, distributed with or used in connection with Febeix Products. It covers design controls, change control, supplier controls, complaint handling, adverse event reporting, corrective and preventive action, field actions, records and regulatory inspections.

1.2 **Incorporation.** This document is the "Quality Agreement" referred to in Sections 13.3 and 13.5 of the Agreement. It is incorporated into and governed by the Agreement.

1.3 **Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement or, if not defined there, in Order Form No. 001 (LAC-FMI-OF-001) (the "**Order Form**"). References to Sections are to sections of this Quality Agreement unless they expressly refer to the Agreement, the Order Form or another document.

1.4 **Additional Definitions.** In this Quality Agreement:

(a) "**Applicable Regulations**" means all laws, regulations, standards and guidance applicable to the design, manufacture, labeling, distribution, installation, servicing and post-market surveillance of Febeix Products incorporating the Software in each jurisdiction where they are marketed. In the United States these include the Federal Food, Drug, and Cosmetic Act, the Quality Management System Regulation at 21 C.F.R. Part 820, the Medical Device Reporting regulation at 21 C.F.R. Part 803, the corrections and removals regulation at 21 C.F.R. Part 806, the unique device identification requirements at 21 C.F.R. Part 830, and Section 524B of the Federal Food, Drug, and Cosmetic Act.

(b) "**Complaint**" means any written, electronic or oral communication that alleges deficiencies related to the identity, quality, durability, reliability, usability, safety, effectiveness or performance of a Febeix Product incorporating the Software, or of the Software or a Service as used with a Febeix Product, after it has been released for distribution.

(c) "**CAPA**" means a corrective action or preventive action undertaken under a Party's quality management system.

(d) "**Design History File**" means the compilation of records describing the design and development of a device, including the records required by ISO 13485:2016 clause 7.3.10 as incorporated into the Quality Management System Regulation.

(e) "**Field Action**" means a correction, removal, recall, safety notice, field safety corrective action or similar action relating to Febeix Products incorporating the Software, whether or not reportable under 21 C.F.R. Part 806.

(f) "**Nonconformance**" means a failure of the Software, an Update or a Service, or of any deliverable under a Statement of Work, to meet a specified requirement, including a requirement of the Documentation, the design inputs agreed under Section 4 or this Quality Agreement.

(g) "**Quality Contacts**" means the individuals identified in Section 14.

(h) "**Reportable Event**" means any event that is required to be reported to a regulatory authority under Applicable Regulations, including a medical device report under 21 C.F.R. Part 803 and a report of correction or removal under 21 C.F.R. Part 806.

(i) "**Software Change**" means any change to the Software, including any Update, any change to trained models or model weights, inference engines, interfaces, third-party components, development tools or the infrastructure through which the Cloud Reconstruction Service is provided, that could affect the safety, effectiveness, performance, cybersecurity or regulatory status of a Febeix Product.

1.5 **Relationship to Applicable Regulations.** Nothing in this Quality Agreement relieves either Party of any obligation that Applicable Regulations impose on it directly. Where this Quality Agreement allocates a task to one Party, the other Party shall provide the cooperation that the first Party reasonably requires to perform it.

## 2. REGULATORY ROLES

2.1 **Febeix.** As provided in Section 13.1 of the Agreement, Febeix is the legal manufacturer of Febeix Products for regulatory purposes. Febeix is responsible for:

(a) obtaining and maintaining regulatory clearances and approvals for Febeix Products incorporating the Software, including premarket notifications and any algorithm change protocols included in them;

(b) the labeling, instructions for use and unique device identification of Febeix Products;

(c) final release of Febeix Products for distribution;

(d) complaint handling, medical device reporting and Field Actions for Febeix Products; and

(e) post-market surveillance of Febeix Products.

2.2 **Lousisk.** Lousisk is a supplier of the Software and the Services to Febeix. As provided in Section 13.1 of the Agreement, Lousisk is responsible for maintaining any regulatory clearance it holds for the Software as a stand-alone product and for the design controls applicable to the Software. Lousisk is also responsible for:

(a) designing, developing, verifying and validating the Software and each Update under a quality management system that meets Section 3.1;

(b) operating the Cloud Reconstruction Service and the Hosted Services in accordance with its quality management system, the Agreement and the Data Processing Addendum;

(c) investigating Nonconformances and Complaints to the extent they may relate to the Software or a Service; and

(d) providing the regulatory support described in Section 13.2 of the Agreement and in this Quality Agreement.

2.3 **Responsibility Matrix.** The following matrix summarizes the allocation of responsibilities. In the matrix, "R" means responsible, "S" means supports, and "I" means is informed.

| Activity | Febeix | Lousisk | Reference |
|---|---|---|---|
| Quality management system for Software design and development | I | R | Section 3.1 |
| Quality management system for Febeix Products | R | I | Section 3.2 |
| Software design controls and Design History File for the Software | I | R | Section 4 |
| System-level design controls for Febeix Products incorporating the Software | R | S | Section 4 |
| Software verification and validation | S | R | Section 4.3 |
| System verification and validation of Febeix Products | R | S | Section 4.4 |
| Change control for Software Changes | S | R | Section 5 |
| Assessment of regulatory impact of Software Changes on Febeix Products | R | S | Section 5.4 |
| Supplier qualification and monitoring of Lousisk | R | S | Section 6 |
| Control of Lousisk's own subcontractors and Subprocessors | I | R | Section 6.4 |
| Complaint intake and handling for Febeix Products | R | S | Section 7 |
| Investigation of Software-related Complaints | S | R | Section 7.4 |
| Medical device reporting | R | S | Section 8 |
| Field Action decisions | R | S | Section 9 |
| CAPA for Software Nonconformances | S | R | Section 10 |
| Product labeling and instructions for use | R | S | Section 4.5 |
| Cybersecurity documentation for the Software | S | R | Section 11 |
| Records retention for Software design and production | I | R | Section 12 |
| Regulatory submissions for Febeix Products | R | S | Section 13.1 of the Agreement |

## 3. QUALITY MANAGEMENT SYSTEMS

3.1 **Lousisk Quality System.** Lousisk shall maintain, for the design, development, maintenance, release and servicing of the Software and the operation of the Services, a quality management system that complies with ISO 13485:2016 and the Quality Management System Regulation at 21 C.F.R. Part 820. For software life-cycle processes it shall also comply with IEC 62304, and for risk management with ISO 14971. Lousisk shall maintain certification of that quality management system to ISO 13485:2016 by an accredited certification body and shall provide Febeix with a copy of each new certificate within thirty (30) days after it is issued.

3.2 **Febeix Quality System.** Febeix shall maintain a quality management system for Febeix Products that complies with Applicable Regulations.

3.3 **Notice of Changes in Certification.** Lousisk shall notify Febeix in writing within five (5) Business Days after any suspension, withdrawal or material restriction of its ISO 13485:2016 certification, any major nonconformity raised by its certification body that relates to the Software, or any receipt of a warning letter, Form FDA 483 observation or equivalent regulatory finding relating to the Software or the Services.

3.4 **Management Review.** Each Party shall include the performance of the other under this Quality Agreement as an input to its management review in accordance with its quality management system.

## 4. DESIGN CONTROLS

4.1 **Design Inputs.** For each version of the Software integrated into Febeix Products, the Parties shall agree in writing the design inputs relevant to that integration. These include intended use, supported Febeix Product platforms, image quality and performance specifications, latency requirements for the Cloud Reconstruction Service, interface requirements and cybersecurity requirements. Design inputs for the integration performed under Statement of Work No. 001 (LAC-FMI-SOW-001) (the "**Statement of Work**") are those reflected in the integration design specifications, the interface control document and the Acceptance Criteria under that Statement of Work.

4.2 **Risk Management.** Lousisk shall maintain a risk management file for the Software in accordance with ISO 14971. That file shall identify hazards arising from the Software, including incorrect, degraded or delayed reconstruction, model performance on populations or acquisition conditions outside the validated range, and unavailability of the Cloud Reconstruction Service. Lousisk shall provide Febeix with the portions of that file reasonably required for Febeix's system-level risk management of Febeix Products, and shall participate in joint risk reviews at Febeix's reasonable request.

4.3 **Software Verification and Validation.** Lousisk shall verify and validate each version of the Software, including each Update, before release. This includes:

(a) unit, integration and system testing under IEC 62304;

(b) performance testing of the reconstruction models against the image quality and performance specifications in the Documentation, using test data sets that are independent of the training data and representative of the intended patient populations and scanner configurations; and

(c) documentation of the training, tuning and test data sets used for each model version, including their provenance, size and demographic and acquisition characteristics, to the extent permitted by applicable law and Lousisk's obligations under the Data Processing Addendum.

4.4 **System Verification and Validation.** Febeix shall perform system-level verification and validation of Febeix Products incorporating the Software in accordance with its quality management system. Lousisk shall support those activities as provided in Section 2.2(g) of the Statement of Work.

4.5 **Labeling.** Febeix shall prepare the labeling and instructions for use of Febeix Products. Lousisk shall review, on request and within ten (10) Business Days, any portion of that labeling that describes the Software, its intended use, its performance or its limitations, and shall notify Febeix of any statement it considers inaccurate. Lousisk shall provide Febeix with the intended-use statements, performance data and known limitations of the Software needed for accurate labeling.

4.6 **Design History File Access.** Lousisk shall maintain the Design History File for the Software. Lousisk shall make the portions of it that Febeix reasonably requires available to Febeix within the period stated in Section 13.2 of the Agreement. On request, Lousisk shall make the Design History File available for review by Febeix's quality personnel at Lousisk's premises or by secure electronic means. Information made available under this Section 4.6 is Confidential Information of Lousisk.

## 5. CHANGE CONTROL

5.1 **Lousisk Change Control.** Lousisk shall control all Software Changes through its change control procedures, including documented assessment of the impact of each change on safety, effectiveness, performance, cybersecurity and regulatory status, and verification and validation proportionate to that impact.

5.2 **Notice of Changes.** Lousisk shall notify Febeix in writing of each Software Change as follows:

(a) for any Update that changes the reconstruction model or intended use, at least sixty (60) days before the Update is made available, together with the validation data required by Section 4.2 of the Agreement;

(b) for any other Software Change that could affect the safety, effectiveness, performance or cybersecurity of Febeix Products, at least thirty (30) days before the change is made available or implemented in the Cloud Reconstruction Service; and

(c) for any other Software Change, in the release notes for the Update in which it is included.

5.3 **Cloud Reconstruction Service Changes.** Lousisk shall not implement in the production environment of the Cloud Reconstruction Service any change to the reconstruction model version serving Febeix Products until Febeix has confirmed in writing that it has completed its assessment under Section 5.4. Lousisk shall maintain, for each Febeix Product platform, the model version that Febeix has most recently confirmed, for the version support period stated in Section 4.2 of the Agreement.

5.4 **Febeix Regulatory Assessment.** Febeix shall assess the regulatory impact of each Software Change notified under Section 5.2(a) or Section 5.2(b) on Febeix Products, including whether the change falls within an authorized algorithm change protocol or requires a new regulatory submission. As provided in Section 4.2 of the Agreement, Febeix is not obligated to deploy any Update in Febeix Products.

5.5 **Emergency Changes.** Where a Software Change is required urgently to address a risk to patient safety or an actively exploited cybersecurity vulnerability, Lousisk may shorten the notice periods in Section 5.2(b) to the extent reasonably necessary. In that case Lousisk shall notify Febeix's Quality Contact by telephone and email before implementing the change, and shall provide the documentation described in Section 5.1 as soon as practicable. This Section 5.5 does not apply to changes to the reconstruction model or intended use.

5.6 **Febeix Changes.** Febeix shall notify Lousisk in writing at least thirty (30) days before implementing any change to a Febeix Product platform listed in Appendix B to the Statement of Work that could affect the operation of the Software or the connection of Febeix Products to the Cloud Reconstruction Service, so that Lousisk can assess its impact.

## 6. SUPPLIER CONTROLS AND AUDITS

6.1 **Approved Supplier.** Febeix has qualified Lousisk as an approved supplier of the Software and the Services under Febeix's supplier controls. Lousisk shall provide the information Febeix reasonably requires to maintain that qualification, including periodic supplier questionnaires not more than once in any twelve (12) month period.

6.2 **Quality Audits.** Febeix, or an independent auditor appointed by Febeix and bound by confidentiality obligations, may audit Lousisk's quality management system as it relates to the Software and the Services:

(a) not more than once in any twelve (12) month period, on at least thirty (30) days' written notice; and

(b) at any time, on at least five (5) Business Days' written notice, where reasonably required in connection with a Complaint, a Reportable Event, a Field Action, a significant Nonconformance or a regulatory inspection or request.

Audits shall be conducted during normal business hours, shall not exceed three (3) Business Days on site unless the Parties agree otherwise, and shall be conducted in a manner that does not unreasonably interfere with Lousisk's operations. Audits under this Section 6.2 are separate from audits under Section 8.2 of the Data Processing Addendum, and the Parties shall coordinate their timing where practicable.

6.3 **Audit Findings.** Febeix shall provide Lousisk with a written report of audit findings within twenty (20) Business Days after the audit. Within twenty (20) Business Days after receipt, Lousisk shall provide a written response with a CAPA plan for each finding, and shall implement the plan in accordance with Section 10.

6.4 **Lousisk Suppliers.** Lousisk shall qualify, monitor and control its own suppliers, subcontractors and Subprocessors whose products or services may affect the quality of the Software or the Services. This includes Stratacore Cloud Services, Inc. and the other Subprocessors listed in Annex 3 to the Data Processing Addendum. Lousisk remains responsible for them as provided in Section 15.7 of the Agreement.

## 7. COMPLAINT HANDLING

7.1 **Responsibility.** Febeix is responsible for receiving, documenting, evaluating and closing Complaints relating to Febeix Products, including Complaints that may relate to the Software or a Service.

7.2 **Notification.** As provided in Section 13.4 of the Agreement, each Party shall notify the other within two (2) Business Days after becoming aware of any Complaint, adverse event or malfunction that may relate to the Software. Lousisk shall forward to Febeix any Complaint relating to a Febeix Product that Lousisk receives directly from a healthcare provider, patient or other person, and shall not respond to the complainant on the substance of the Complaint except as directed by Febeix.

7.3 **Information.** Each notice under Section 7.2 shall include, to the extent known, the date of the event, the site, the Febeix Product, its serial number and software versions, the Software version and model version involved, a description of the event, any patient involvement or injury, and the name of the reporting person. Notices shall be sent to the other Party's Quality Contact. Information that includes PHI shall be handled in accordance with the Data Processing Addendum.

7.4 **Investigation.** Where Febeix determines that a Complaint may relate to the Software or a Service, Febeix may request that Lousisk investigate. Lousisk shall:

(a) acknowledge the request within one (1) Business Day;

(b) where the Complaint involves death or serious injury, or a malfunction that would be likely to cause or contribute to death or serious injury if it recurred, provide a preliminary investigation report within five (5) Business Days after the request;

(c) in all other cases, provide a preliminary investigation report within fifteen (15) Business Days after the request; and

(d) provide a final investigation report, including the root cause where it can be determined, the affected Software and model versions, and any proposed CAPA, within thirty (30) days after the request or such longer period as Febeix agrees in writing.

7.5 **Retention of Evidence.** Lousisk shall preserve all logs, reconstruction requests, model version records, monitoring data and other records relevant to a Complaint for the period stated in Section 12, and shall not delete them while an investigation, Reportable Event or Field Action relating to them remains open.

7.6 **Trending.** Lousisk shall provide Febeix each calendar quarter with a summary of Software-related Complaints investigated and Nonconformances identified during that quarter, with trend analysis. The Parties may combine that summary with the quarterly business review described in Section 10.6 of the Order Form.

7.7 **Relationship to Support.** Reporting an Incident under the Service Level Schedule does not by itself satisfy the notification requirements of Section 7.2. An Incident that is also a Complaint shall be handled under both the Service Level Schedule and this Section 7.

## 8. ADVERSE EVENT AND REGULATORY REPORTING

8.1 **Febeix Reporting.** Febeix shall determine whether any event relating to a Febeix Product is a Reportable Event and shall submit all reports required of the manufacturer of Febeix Products under Applicable Regulations.

8.2 **Lousisk Support.** Lousisk shall provide the information Febeix reasonably requires to make a timely Reportable Event determination and report, within the periods in Section 7.4 or any shorter period that Febeix reasonably specifies to meet a regulatory deadline.

8.3 **Lousisk Reporting.** Where Lousisk holds a regulatory clearance for the Software as a stand-alone product and determines that an event is reportable by Lousisk under Applicable Regulations, Lousisk shall notify Febeix's Quality Contact before submitting the report, or, where that is not possible within the regulatory deadline, at the same time. Lousisk shall provide Febeix with a copy of the report, redacted as necessary to remove information relating to other customers.

8.4 **Consistency.** The Parties shall cooperate in good faith so that information about the same event that each provides to regulatory authorities is accurate and consistent.

## 9. FIELD ACTIONS

9.1 **Authority.** As provided in Section 13.4 of the Agreement, Febeix has final authority to decide whether to initiate a Field Action relating to Febeix Products.

9.2 **Notification and Consultation.** If either Party becomes aware of information suggesting that a Field Action may be needed, it shall notify the other Party's Quality Contact promptly, and in any event within two (2) Business Days. Where reasonably practicable, Febeix shall consult Lousisk before initiating a Field Action relating to the Software.

9.3 **Lousisk Support.** Lousisk shall provide the support Febeix reasonably requires to plan and carry out a Field Action relating to the Software. This includes identification of affected Software and model versions, the Febeix Products and sites on which they are deployed (to the extent known to Lousisk through the Hosted Services or the Cloud Reconstruction Service), the preparation of corrected Software or Updates, and technical input to customer communications.

9.4 **Lousisk Stand-Alone Actions.** If Lousisk proposes to initiate a correction or removal of the Software as a stand-alone product that would affect Febeix Products, Lousisk shall notify Febeix in writing before doing so and shall coordinate the action with Febeix.

9.5 **Costs.** This Quality Agreement does not allocate the costs of Field Actions or any other liability between the Parties. Those matters are governed by the Agreement.

## 10. NONCONFORMANCE AND CAPA

10.1 **Nonconformances.** Lousisk shall identify, document, evaluate and disposition Nonconformances in the Software and the Services in accordance with its quality management system. Lousisk shall notify Febeix within five (5) Business Days after identifying any Nonconformance in a released version of the Software or in the Cloud Reconstruction Service that could affect the safety, effectiveness or performance of Febeix Products.

10.2 **CAPA.** Lousisk shall open a CAPA for any Nonconformance, Complaint investigation finding or audit finding that requires it under its quality management system, and for any matter that Febeix reasonably requests in writing. For each CAPA relating to the Software or the Services, Lousisk shall provide Febeix with the CAPA plan, the target completion date, and evidence of completion and verification of effectiveness.

10.3 **Febeix CAPA.** Where Febeix opens a CAPA that involves the Software or the Services, Lousisk shall provide the information and cooperation Febeix reasonably requires to complete it.

10.4 **Review.** The Quality Contacts shall review open CAPAs relating to the Software or the Services at least once each calendar quarter.

## 11. CYBERSECURITY

11.1 **Documentation.** Lousisk shall provide Febeix with the cybersecurity documentation for the Software that Febeix reasonably requires to meet Section 524B of the Federal Food, Drug, and Cosmetic Act and related guidance. This includes a software bill of materials, threat model, security architecture views, security risk assessment and the results of security testing, and Lousisk shall update that documentation for each Update.

11.2 **Vulnerability Management.** Lousisk shall monitor, identify and address post-market cybersecurity vulnerabilities in the Software, including in third-party components identified in the Documentation. Lousisk shall notify Febeix's Quality Contact and the Febeix security contact identified in Section 12.2 of the Order Form within two (2) Business Days after determining that a vulnerability could affect the safety or effectiveness of Febeix Products. Vulnerabilities in the infrastructure used to process PHI are also subject to Annex 2 to the Data Processing Addendum.

11.3 **Coordinated Disclosure.** Lousisk shall maintain a coordinated vulnerability disclosure policy. Lousisk shall not publicly disclose a vulnerability affecting Febeix Products without first coordinating the timing and content of the disclosure with Febeix, except as required by law.

11.4 **Security Incidents.** Security Incidents involving PHI or Customer Data are governed by the Data Processing Addendum.

## 12. DOCUMENTS AND RECORDS

12.1 **Document Control.** Each Party shall control the documents it is responsible for under this Quality Agreement in accordance with its quality management system.

12.2 **Retention.** Lousisk shall retain the Design History File, risk management file, verification and validation records, release records, change control records, Complaint investigation records, Nonconformance and CAPA records, and model version records for the Software for at least the longer of:

(a) the expected life of the Febeix Products in which the relevant version of the Software is deployed, as notified by Febeix in writing; and

(b) ten (10) years after the last release of that version for use with Febeix Products.

12.3 **Model Traceability.** Lousisk shall maintain records sufficient to identify, for each reconstruction performed by the Cloud Reconstruction Service for a Febeix Product, the model version and inference engine version used, for the period stated in Section 12.2. These records shall not include PHI except as permitted by the Data Processing Addendum.

12.4 **Access.** Lousisk shall make the records in Section 12.2 available to Febeix and to regulatory authorities as provided in Section 13.5 of the Agreement. Before disposing of any such record during the Term or within the period stated in Section 12.2, Lousisk shall give Febeix at least sixty (60) days' written notice and, at Febeix's request and expense, deliver copies to Febeix.

## 13. REGULATORY INSPECTIONS

13.1 **Notice.** Each Party shall notify the other within two (2) Business Days after being notified of any regulatory inspection that relates to, or may be expected to relate to, the Software, the Services or Febeix Products incorporating the Software. Where advance notice of the inspection is not given, the notifying Party shall notify the other as soon as practicable during the inspection.

13.2 **Support.** Lousisk shall make appropriate personnel and records available to support any regulatory inspection of Febeix that concerns the Software or the Services, as provided in Section 13.2 of the Agreement. Febeix shall provide comparable support for any regulatory inspection of Lousisk that concerns the integration of the Software with Febeix Products.

13.3 **Observations.** Each Party shall provide the other with a copy of any inspection observations, to the extent they relate to the Software, the Services or Febeix Products incorporating the Software, within five (5) Business Days after receipt. It shall also provide its proposed response to those observations before submitting it, where reasonably practicable. Information relating to other customers or products may be redacted.

## 14. QUALITY CONTACTS AND COMMUNICATION

14.1 **Quality Contacts.** The Parties' Quality Contacts are:

| Party | Role | Name | Email | Telephone |
|---|---|---|---|---|
| Lousisk | Vice President, Quality and Regulatory Affairs | Helena S. Moravec | h.moravec@lousisk.com | +1 (617) 555-0174 |
| Lousisk | Quality Engineering Manager | Kwame A. Asante | k.asante@lousisk.com | +1 (617) 555-0177 |
| Febeix | Director, Supplier Quality | Daniel P. Rourke | d.rourke@febeix.com | +1 (262) 555-0141 |
| Febeix | Manager, Complaint Handling and Vigilance | Mei-Lin Ostrowski | m.ostrowski@febeix.com | +1 (262) 555-0148 |

14.2 **Changes.** Either Party may change its Quality Contacts by written notice (which may be given by email) to the other Party's Quality Contacts. A change to a Quality Contact does not require an amendment to this Quality Agreement.

14.3 **Quality Reviews.** The Quality Contacts shall meet, in person or by video conference, at least once each calendar quarter to review Complaints, Nonconformances, CAPAs, Software Changes, audit findings and regulatory matters. The quarterly quality review may be held together with the quarterly business review under Section 10.6 of the Order Form.

14.4 **Escalation.** Any quality matter that the Quality Contacts cannot resolve within ten (10) Business Days may be escalated under Section 4.4 of the Agreement and, where applicable, Section 15.3 of the Agreement. Pending resolution, neither Party shall take any action under this Quality Agreement that would compromise patient safety or either Party's compliance with Applicable Regulations.

14.5 **Legal Notices.** Notices of breach or termination relating to this Quality Agreement shall be given in accordance with Section 15.5 of the Agreement.

## 15. TERM, REVIEW AND GENERAL

15.1 **Term.** This Quality Agreement begins on the Quality Agreement Effective Date. It remains in effect for the Term of the Agreement and for so long afterwards as any Febeix Product incorporating the Software remains supported under Section 12.8 of the Agreement or Lousisk provides Services under Section 12.9 of the Agreement.

15.2 **Survival.** Sections 7.5, 8, 9, 12 and 13 survive expiry or termination of this Quality Agreement for the retention period stated in Section 12.2, to the extent they relate to Febeix Products shipped, or Services provided, before expiry or termination.

15.3 **Periodic Review.** The Quality Contacts shall review this Quality Agreement at least once every twenty-four (24) months, and promptly after any material change in Applicable Regulations, and shall propose any amendments they consider appropriate.

15.4 **Governing Terms.** The terms of the Agreement, including Sections 8 (Confidentiality), 11 (Limitation of Liability), 12 (Term and Termination) and 15 (General), apply to this Quality Agreement. This Quality Agreement is governed by the laws of the State of New York, in accordance with Section 15.1 of the Agreement.

15.5 **Confidentiality.** Records, reports and other information exchanged under this Quality Agreement are Confidential Information of the disclosing Party. Either Party may disclose them to regulatory authorities to the extent required by Applicable Regulations or permitted by Section 8.4 of the Agreement.

15.6 **Amendment.** This Quality Agreement may be amended only by a written instrument that references this Quality Agreement and is signed by authorized representatives of both Parties. Each Party's Quality Contact listed first in Section 14.1 shall also sign any amendment for quality-system approval purposes.

15.7 **Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic-signature platforms, are binding as originals.

15.8 **Authority.** Each individual signing this Quality Agreement represents that he or she is authorized to sign it on behalf of the Party for which he or she signs.

---

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Effective Date.

**LOUSISK ANALYTICS CORP.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

Quality approval:

By: ______________________________
Name: Helena S. Moravec
Title: Vice President, Quality and Regulatory Affairs
Date: March 2, 2026

**FEBEIX MEDICAL IMAGING, INC.**

By: ______________________________
Name: Margaret L. Hensley
Title: President and Chief Executive Officer
Date: March 2, 2026

Quality approval:

By: ______________________________
Name: Daniel P. Rourke
Title: Director, Supplier Quality
Date: March 2, 2026