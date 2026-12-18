# STATEMENT OF WORK NO. 001

**Integration of Software with Febeix Products and Deployment of the Cloud Reconstruction Service**

**Under the Software License Agreement dated March 2, 2026**

**Statement of Work Number:** LAC-FMI-SOW-001

**Related Order Form:** Order Form No. 001 (LAC-FMI-OF-001)

**SOW Effective Date:** March 2, 2026

This Statement of Work is entered into by **Lousisk Analytics Corp.**, a Delaware corporation with its principal place of business at 410 Harborview Drive, Suite 1200, Boston, Massachusetts 02210 ("**Lousisk**"), and **Febeix Medical Imaging, Inc.**, a Delaware corporation with its principal place of business at 2250 Corporate Ridge Parkway, Waukesha, Wisconsin 53186 ("**Febeix**"). It is entered into under the Software License Agreement between Lousisk and Febeix dated March 2, 2026 (the "**Agreement**").

---

## 1. INCORPORATION AND DEFINITIONS

1.1 **Incorporation.** This document is a "Statement of Work" for purposes of the Agreement and is the Statement of Work referred to in Section 1.4 of Order Form No. 001 (the "**Order Form**"). It is incorporated into and governed by the Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this Statement of Work have the meanings given in the Agreement or, if not defined there, in the Order Form. References to Sections are to sections of this Statement of Work unless they expressly refer to the Agreement, the Order Form or another document.

1.3 **Additional Definitions.** In this Statement of Work:

(a) "**Acceptance**" means acceptance of the Cloud Reconstruction Service Deployment under Section 5. "**Accepted**" has a corresponding meaning.

(b) "**Acceptance Criteria**" means the criteria set out in Section 5.1 and Appendix A.

(c) "**Cloud Reconstruction Service Deployment**" means the configuration and deployment of the Cloud Reconstruction Service for production clinical use at the Pilot Sites, together with the connection of the Febeix Products at those sites to the production environment described in Section 6.3(a) of the Order Form.

(d) "**Go-Live Notice**" means the written notice described in Section 5.2.

(e) "**Integration Deliverables**" means the deliverables listed in Section 4.1 as Milestones 1 through 4.

(f) "**Pilot Sites**" means the healthcare provider customer sites listed in Section 3.2, as changed under Section 3.3.

(g) "**Project Plan**" means the detailed project plan prepared by Lousisk and approved by Febeix under Section 4.2, as updated under this Statement of Work.

(h) "**Validation Period**" means the period described in Section 5.1(b).

## 2. PURPOSE AND SCOPE

2.1 **Purpose.** Under this Statement of Work Lousisk shall:

(a) integrate the Software listed in Section 5.1 of the Order Form with Febeix's current CT and MRI scanner consoles and workstations; and

(b) deploy the Cloud Reconstruction Service for production clinical use at the Pilot Sites,

in each case as more fully described in this Statement of Work.

2.2 **In-Scope Services.** The services under this Statement of Work (the "**Implementation Services**") comprise:

(a) project initiation, including the kick-off meeting under Section 8.3 of the Order Form and the preparation of the Project Plan;

(b) technical discovery of the Febeix Product platforms listed in Appendix B, including review of Febeix's console software architecture, raw data formats and DICOM output pipelines;

(c) integration of the Lousisk ClarityRecon CT Engine and the Lousisk ClarityRecon MR Engine, through the Lousisk Inference Runtime and the Lousisk Integration SDK, with the Febeix Product platforms listed in Appendix B;

(d) configuration of the connection between Febeix Products and the Cloud Reconstruction Service, including authentication, encryption in transit, retry and failover behavior, and fallback to on-device reconstruction where the Cloud Reconstruction Service is unavailable;

(e) provisioning and configuration of the production environment, the staging environment and the development sandbox described in Section 6.3 of the Order Form;

(f) site onboarding at each Pilot Site, including credential provisioning, network allow-listing, connectivity verification and configuration of site-specific reconstruction protocols;

(g) support of Febeix's verification and validation activities, including provision of test data sets, test scripts, traceability documentation and validation reports reasonably required for Febeix's design history file;

(h) training of Febeix's field service engineers, clinical applications specialists and first-tier support personnel, as described in Section 4.4; and

(i) hypercare support during the thirty (30) days after Acceptance, as described in Section 4.5.

2.3 **Out of Scope.** The following are outside the scope of this Statement of Work unless added by a change order under Section 10:

(a) integration with Febeix Product platforms not listed in Appendix B;

(b) onboarding of sites other than the Pilot Sites (which is governed by Section 7.3 of the Order Form);

(c) development of new reconstruction models or retraining of existing models for scanner hardware not listed in Appendix B; and

(d) preparation of regulatory submissions, which remain Febeix's responsibility under Section 13.1 of the Agreement, without prejudice to Lousisk's obligations under Section 13.2 of the Agreement.

## 3. PILOT SITES

3.1 **Selection.** Febeix has selected the Pilot Sites in consultation with its healthcare provider customers. Each Pilot Site has agreed to participate in the deployment under arrangements between Febeix and that customer.

3.2 **Initial Pilot Sites.** The initial Pilot Sites are:

| Site | Location | Febeix Products Connected | Modalities |
|---|---|---|---|
| Lakeshore Regional Medical Center | Milwaukee, Wisconsin | 4 units | CT (3), MRI (1) |
| Prairie Valley Imaging Associates | Naperville, Illinois | 3 units | CT (2), MRI (1) |
| Saint Brendan University Hospital | Columbus, Ohio | 5 units | CT (3), MRI (2) |

3.3 **Substitution.** Febeix may substitute a Pilot Site on at least twenty (20) Business Days' written notice to Lousisk, provided that the substitute site is located in the United States and uses Febeix Product platforms listed in Appendix B. If a substitution made after Milestone 5 has begun causes Lousisk to incur additional effort, the Parties shall address any resulting adjustment to the schedule under Section 10.

3.4 **Site Access.** Febeix shall arrange for Lousisk personnel to have reasonable remote access and, where required, on-site access to each Pilot Site, subject to the site's security, safety and privacy policies as communicated to Lousisk in writing.

## 4. DELIVERABLES, MILESTONES AND SCHEDULE

4.1 **Milestones.** Lousisk shall perform the Implementation Services and deliver the deliverables in accordance with the following milestones. Target weeks are measured from the date of the kick-off meeting.

| Milestone | Deliverables | Target Week |
|---|---|---|
| 1. Project Initiation | Kick-off meeting; draft Project Plan; risk and issue log; communications plan | Week 2 |
| 2. Technical Discovery and Design | Integration design specification for each platform in Appendix B; interface control document; data flow diagrams; cybersecurity architecture document | Week 6 |
| 3. On-Device Integration | Integrated builds of the Software for each platform in Appendix B; integration test reports; updated Documentation for the integrated configuration | Week 14 |
| 4. Cloud Connectivity and Environments | Configured production, staging and sandbox environments; Febeix Product connectivity module; failover and fallback test report | Week 17 |
| 5. Cloud Reconstruction Service Deployment | Site onboarding at each Pilot Site; completion of the Validation Period; delivery of the Go-Live Notice | Week 24 |
| 6. Training and Hypercare | Training under Section 4.4; hypercare under Section 4.5; project closure report | Acceptance plus 30 days |

4.2 **Project Plan.** Lousisk shall deliver a draft Project Plan within ten (10) Business Days after the kick-off meeting. The Project Plan shall break each milestone down into tasks, identify dependencies on Febeix, and identify the Lousisk personnel responsible. Febeix shall review the draft and provide comments within ten (10) Business Days after receipt, and Lousisk shall incorporate Febeix's reasonable comments. The Project Plan may be updated by agreement of the Project Leads. An update that changes a target week for Milestone 5 requires a change order under Section 10.

4.3 **Review of Integration Deliverables.** Febeix shall review each Integration Deliverable within fifteen (15) Business Days after delivery. If Febeix notifies Lousisk in writing within that period that the deliverable does not materially conform to this Statement of Work or the integration design specification, Lousisk shall correct the non-conformity and redeliver the deliverable within fifteen (15) Business Days after that notice, and this Section 4.3 shall apply again to the redelivered deliverable. Approval of an Integration Deliverable is for project management purposes only and does not waive any warranty under Section 9 of the Agreement.

4.4 **Training.** Lousisk shall provide, at no additional charge:

(a) two (2) train-the-trainer sessions of up to two (2) days each for Febeix field service engineers, held at Febeix's Waukesha, Wisconsin facility or by video conference;

(b) one (1) session of up to two (2) days for Febeix clinical applications specialists on the reconstruction protocols configured at the Pilot Sites; and

(c) one (1) session of up to one (1) day for Febeix first-tier support personnel on troubleshooting, escalation to Lousisk support and use of the support portal.

Lousisk shall provide training materials in editable electronic form. Febeix may reproduce and adapt them for internal training and for training its healthcare provider customers.

4.5 **Hypercare.** During the thirty (30) days after Acceptance, Lousisk shall make a named Integration Engineer and a named Clinical Applications Specialist available to Febeix during the hours of 7:00 a.m. to 7:00 p.m. Central Time on Business Days to monitor the Cloud Reconstruction Service Deployment, triage issues reported by Febeix or the Pilot Sites, and coordinate with Lousisk support. Hypercare is in addition to the Support Services.

4.6 **Delays Caused by Febeix.** If Lousisk is delayed in meeting a target week because Febeix fails to perform a responsibility in Section 8, Lousisk shall notify Febeix promptly in writing, identifying the responsibility and the expected impact. The affected target weeks shall be extended by a period reasonably reflecting the delay.

## 5. TESTING, GO-LIVE AND ACCEPTANCE

5.1 **Acceptance Criteria and Validation Period.**

(a) The Cloud Reconstruction Service Deployment shall meet the Acceptance Criteria set out in Appendix A.

(b) Before delivering the Go-Live Notice, Lousisk shall run the Cloud Reconstruction Service Deployment at each Pilot Site for a validation period of at least fifteen (15) consecutive Business Days in which the connected Febeix Products send reconstruction requests to the production environment in parallel with on-device reconstruction (the "**Validation Period**"). During the Validation Period, images reconstructed by the Cloud Reconstruction Service shall not be used for clinical diagnosis unless the Pilot Site has elected otherwise in writing to Febeix.

(c) Lousisk shall give Febeix's Project Lead access to the test logs, latency measurements, availability records and image quality comparison data generated during the Validation Period, and Febeix may observe and participate in all testing.

5.2 **Go-Live Notice.** When Lousisk considers that the Cloud Reconstruction Service Deployment has completed the Validation Period and meets the Acceptance Criteria, Lousisk shall deliver to Febeix a written notice (the "**Go-Live Notice**") that:

(a) states that the Cloud Reconstruction Service Deployment is ready for production clinical use at the Pilot Sites;

(b) attaches a validation summary report showing the results of the Validation Period against each Acceptance Criterion; and

(c) identifies any known defects and the workarounds and planned correction dates for them.

The Go-Live Notice shall be delivered by email to Febeix's Project Lead identified in Section 12.2 of the Order Form, with a copy to Febeix's Relationship Manager. Upon delivery of the Go-Live Notice, the Pilot Sites are treated as having gone live for purposes of Section 2.4 of the Order Form.

5.3 **Rejection.** Febeix may reject the Cloud Reconstruction Service Deployment by written notice to Lousisk given within ten (10) Business Days after delivery of the Go-Live Notice (the "**Rejection Period**", being 10 Business Days after delivery of the Go-Live Notice). A rejection notice shall identify, in reasonable detail, each Acceptance Criterion that Febeix considers has not been met. If Febeix does not give a rejection notice within the Rejection Period, the Cloud Reconstruction Service Deployment shall be deemed accepted on the last day of the Rejection Period. If Febeix confirms Acceptance in writing before the end of the Rejection Period, Acceptance occurs on the date of that confirmation.

5.4 **Correction and Resubmission.** If Febeix gives a rejection notice in accordance with Section 5.3, Lousisk shall:

(a) within five (5) Business Days after receipt, deliver to Febeix a written correction plan addressing each non-conformity identified;

(b) correct the non-conformities, repeating such portion of the Validation Period as is reasonably necessary to demonstrate the correction, within twenty (20) Business Days after receipt of the rejection notice or such longer period as Febeix agrees in writing; and

(c) deliver a new Go-Live Notice, to which Sections 5.2 and 5.3 shall apply.

5.5 **Repeated Failure.** If the Cloud Reconstruction Service Deployment is rejected under Section 5.3 for a second time, Febeix may, by written notice to Lousisk, either: (a) require Lousisk to make a further attempt to correct the non-conformities under Section 5.4; or (b) terminate this Statement of Work under Section 9.6 of the Agreement, in which case no Acceptance Milestone Fee shall be payable.

5.6 **Production Use Pending Acceptance.** Febeix and the Pilot Sites may continue to use the Cloud Reconstruction Service in production pending correction under Section 5.4. That use does not by itself constitute Acceptance.

5.7 **Effect of Acceptance.** Acceptance is without prejudice to Lousisk's warranties in Section 9 of the Agreement and to Febeix's remedies for any breach of those warranties.

## 6. FEES

6.1 **Acceptance Milestone Fee.** In consideration of the Cloud Reconstruction Service Deployment, Febeix shall pay Lousisk a one-time fee of $640,000 (the "**Acceptance Milestone Fee**"). The Acceptance Milestone Fee is earned on Acceptance.

6.2 **Invoicing.** Lousisk may invoice the Acceptance Milestone Fee on or after the date of Acceptance. Each invoice shall comply with Section 9.4 of the Order Form, shall state this Statement of Work Number and shall identify the date of Acceptance. Febeix shall pay the invoice in accordance with Section 6.2 of the Agreement and Section 9.3 of the Order Form. Sections 6.3 (Taxes), 6.4 (Disputed Amounts) and 6.5 (Late Payment) of the Agreement apply.

6.3 **Other Implementation Services.** The Implementation Services described in Sections 2.2 and 4, including training and hypercare, are provided without charge in addition to the Acceptance Milestone Fee. Consistent with Section 3.7 of the Order Form, Lousisk shall not invoice any other fee for the Implementation Services.

6.4 **Additional Work.** Work added by change order under Section 10 shall be charged at the rates in Section 3.5 of the Order Form unless the change order provides otherwise.

6.5 **Expenses.** Travel and living expenses are reimbursable only as provided in Section 3.6 of the Order Form.

## 7. PROJECT GOVERNANCE

7.1 **Project Leads.** The Project Leads are those identified in Section 12 of the Order Form: Thomas J. Brennan for Lousisk and Elena M. Castellano for Febeix. Each Project Lead is responsible for coordinating its Party's performance of this Statement of Work and is the primary point of contact for day-to-day matters. Either Party may replace its Project Lead under Section 8.2 of the Order Form.

7.2 **Status Meetings.** The Project Leads shall meet, in person or by video conference, at least once every two (2) weeks until completion of Milestone 6. Lousisk shall circulate a written status report at least two (2) Business Days before each meeting covering progress against the Project Plan, completed and upcoming deliverables, open risks and issues, and any dependencies on Febeix.

7.3 **Steering Committee.** The Parties shall form a steering committee made up of each Party's Project Lead and Relationship Manager and one executive sponsor from each Party. The steering committee shall meet at least once each calendar month until Acceptance, and at the request of either Project Lead, to review progress, resolve issues escalated by the Project Leads and approve material changes to the Project Plan.

7.4 **Escalation.** Any issue not resolved by the Project Leads within five (5) Business Days may be escalated to the steering committee. Issues not resolved by the steering committee within ten (10) Business Days may be escalated under Section 4.4 of the Agreement and, where applicable, Section 15.3 of the Agreement.

7.5 **Records.** Lousisk shall keep accurate records of the work performed under this Statement of Work, including test records and configuration records, in a form suitable for inclusion in Febeix's design history file. Lousisk shall make them available to Febeix on request and in accordance with Section 13 of the Agreement and the Quality Agreement.

## 8. FEBEIX RESPONSIBILITIES

8.1 **Responsibilities.** Febeix shall:

(a) provide Lousisk with access to the Febeix Product platforms listed in Appendix B, including engineering units, software builds, interface specifications and raw data samples reasonably required for the integration, within ten (10) Business Days after Lousisk's written request;

(b) make appropriately skilled engineering, quality and clinical personnel available to answer Lousisk's questions and to participate in design reviews and testing;

(c) coordinate with each Pilot Site to provide the network connectivity, on-premises equipment and site access described in Section 5.6(a) of the Agreement and Section 3.4;

(d) review deliverables within the periods stated in this Statement of Work; and

(e) perform Febeix's own verification and validation of Febeix Products incorporating the Software in accordance with its quality system.

8.2 **Febeix Materials.** Febeix materials provided to Lousisk under this Statement of Work remain Febeix's property under Section 7.2 of the Agreement and are Febeix Confidential Information. Lousisk shall use them only to perform this Statement of Work.

## 9. LOUSISK PERSONNEL

9.1 **Key Personnel.** Lousisk shall assign the following personnel to this Statement of Work for its duration (the "**Key Personnel**"):

| Role | Name |
|---|---|
| Project Lead | Thomas J. Brennan |
| Principal Solutions Architect | Sunita R. Malhotra |
| Senior Machine Learning Engineer | Andrei V. Kostecki |
| Clinical Applications Specialist | Rachel E. Dunmore |

9.2 **Replacement.** Lousisk shall not remove or replace any Key Personnel without Febeix's prior written consent, not to be unreasonably withheld, except in the case of death, disability, resignation, termination of employment or leave of absence. Any replacement shall have at least equivalent qualifications. Lousisk shall provide a transition period of at least five (5) Business Days, at no additional charge, whenever reasonably practicable.

9.3 **Qualifications and Conduct.** Lousisk shall assign appropriately qualified and trained personnel to perform the Implementation Services. While on Febeix or Pilot Site premises, Lousisk personnel shall comply with the applicable safety, security, privacy and conduct policies communicated to Lousisk in writing. Febeix may require, on reasonable grounds communicated in writing, that Lousisk remove any individual from work at a Pilot Site, and Lousisk shall promptly provide a suitable replacement.

9.4 **Background Checks and Training.** Before any Lousisk personnel are given access to a Pilot Site or to PHI, Lousisk shall ensure that they have completed background checks to the extent permitted by law and HIPAA privacy and security training, as required by the Data Processing Addendum.

9.5 **Subcontractors.** Lousisk may use subcontractors to perform the Implementation Services only in accordance with Section 15.7 of the Agreement and the Data Processing Addendum.

## 10. CHANGE CONTROL

10.1 **Change Requests.** Either Party may request a change to the scope, deliverables, schedule or Pilot Sites under this Statement of Work by written change request to the other Party's Project Lead.

10.2 **Impact Assessment.** Within ten (10) Business Days after receipt or delivery of a change request, Lousisk shall provide Febeix with a written assessment of the impact of the requested change on the scope, schedule and Fees, together with any assumptions on which the assessment is based.

10.3 **Change Orders.** No change is binding unless set out in a written change order signed by authorized representatives of both Parties in accordance with Section 2.4 of the Agreement. Until a change order is signed, each Party shall continue to perform this Statement of Work without the requested change.

## 11. DELIVERABLES AND INTELLECTUAL PROPERTY

11.1 **Ownership.** Section 7.3 of the Agreement applies to deliverables created by Lousisk specifically for Febeix under this Statement of Work. Without limiting that Section, the Febeix Product connectivity module, the integration design specifications, the interface control document and the training materials delivered under this Statement of Work are deliverables created specifically for Febeix, to the extent they do not consist of the Software, Updates or Lousisk's pre-existing materials.

11.2 **Payment Condition.** For purposes of Section 7.3 of the Agreement, the Fees applicable to the deliverables under this Statement of Work are the Acceptance Milestone Fee. Until payment, Lousisk grants Febeix a non-exclusive, royalty-free license to use those deliverables for the purposes of the Agreement.

11.3 **Lousisk Materials.** Section 7.1 of the Agreement applies to the Software, the Services and Lousisk's pre-existing materials used in performing this Statement of Work.

## 12. DATA PROTECTION AND SECURITY

12.1 **PHI.** Lousisk shall not access or process PHI under this Statement of Work, including during the Validation Period, until the Data Processing Addendum has been executed by both Parties, as provided in Section 11.1 of the Order Form. All processing of PHI under this Statement of Work is governed by the Data Processing Addendum.

12.2 **Test Data.** Wherever reasonably practicable, Lousisk shall perform integration and testing using de-identified data or synthetic phantom data. Febeix shall provide or arrange for de-identified data sets on Lousisk's reasonable request.

12.3 **Environments.** The staging environment and development sandbox shall be used in accordance with Section 6.3 of the Order Form.

12.4 **Hosting.** The Cloud Reconstruction Service Deployment shall be hosted at the facilities identified in Section 6.4 of the Order Form, in accordance with Section 5.2 of the Agreement.

12.5 **Security Testing.** Before delivery of the Go-Live Notice, Lousisk shall commission an independent penetration test of the production environment and the Febeix Product connectivity module. Lousisk shall provide Febeix with a summary of the results and its remediation plan, and shall remediate all critical and high-severity findings before delivering the Go-Live Notice.

## 13. TERM AND TERMINATION

13.1 **Term.** This Statement of Work begins on the SOW Effective Date and continues until completion of Milestone 6, unless terminated earlier in accordance with the Agreement or Section 5.5.

13.2 **Termination.** This Statement of Work may be terminated as provided in Sections 9.6, 12.3, 12.4 and 12.6 of the Agreement. Termination of this Statement of Work does not by itself terminate the Agreement or the Order Form.

13.3 **Effect of Termination.** On termination of this Statement of Work before Acceptance, Lousisk shall deliver to Febeix all deliverables completed or in progress at the date of termination, and Section 12.7 of the Agreement shall apply.

## 14. GENERAL

14.1 **Governing Terms.** The terms of the Agreement, including Sections 8 (Confidentiality), 9 (Warranties), 10 (Indemnification), 11 (Limitation of Liability) and 12 (Term and Termination), apply to the Implementation Services and the deliverables under this Statement of Work.

14.2 **Notices.** Operational communications under this Statement of Work, including the Go-Live Notice, status reports and change requests, may be given between the Project Leads as provided in this Statement of Work. Notices of breach or termination shall be given in accordance with Section 15.5 of the Agreement.

14.3 **Amendment.** This Statement of Work may be amended only by a change order under Section 10 or another written instrument that references this Statement of Work and is signed by authorized representatives of both Parties.

14.4 **Confidentiality.** The terms of this Statement of Work are Confidential Information of each Party.

14.5 **Counterparts; Electronic Signatures.** This Statement of Work may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic-signature platforms, are binding as originals.

14.6 **Authority.** Each individual signing this Statement of Work represents that he or she is authorized to sign it on behalf of the Party for which he or she signs.

---

## APPENDIX A — ACCEPTANCE CRITERIA

The Cloud Reconstruction Service Deployment shall meet each of the following criteria during the Validation Period, measured across all Febeix Products connected at the Pilot Sites:

| No. | Criterion | Requirement |
|---|---|---|
| A-1 | Reconstruction latency (CT) | 95th percentile end-to-end time from transmission of raw data to receipt of reconstructed series of no more than 45 seconds for a standard chest/abdomen/pelvis protocol |
| A-2 | Reconstruction latency (MRI) | 95th percentile end-to-end time of no more than 60 seconds per sequence for the brain and knee protocols configured at the Pilot Sites |
| A-3 | Request success rate | At least 99.5% of reconstruction requests completed without error or timeout |
| A-4 | Image quality | Reconstructed images meet the image quality and performance specifications in the Documentation, as confirmed by phantom testing and by blinded review by at least two board-certified radiologists designated by Febeix of not less than 50 paired studies per modality |
| A-5 | Image fidelity | No reconstruction artifacts classified as clinically significant by the reviewing radiologists under A-4 |
| A-6 | DICOM conformance | Reconstructed images conform to the DICOM conformance statement for each Febeix Product platform and are correctly routed to the Pilot Site PACS |
| A-7 | Fallback | Automatic fallback to on-device reconstruction within 10 seconds when the Cloud Reconstruction Service is unreachable, verified by at least three induced-failure tests per Pilot Site |
| A-8 | Security | Completion of the penetration test and remediation required by Section 12.5; encryption in transit using TLS 1.2 or higher; no unresolved critical or high-severity vulnerabilities |
| A-9 | Audit logging | Complete audit logs of reconstruction requests, user access and administrative actions, available to Febeix through the Hosted Services |
| A-10 | Documentation | Delivery of updated Documentation for the deployed configuration, including the site configuration record for each Pilot Site |

## APPENDIX B — FEBEIX PRODUCT PLATFORMS IN SCOPE

| Platform | Modality | Console Software Version |
|---|---|---|
| Febeix Aurex 128 | CT | AXC 7.4 |
| Febeix Aurex 256 Spectral | CT | AXC 7.4 |
| Febeix Meridian 1.5T | MRI | MDS 5.2 |
| Febeix Meridian 3.0T | MRI | MDS 5.2 |
| Febeix Vantis Advanced Workstation | CT and MRI post-processing | VTW 3.9 |

---

IN WITNESS WHEREOF, the Parties have caused this Statement of Work to be executed by their duly authorized representatives as of the SOW Effective Date.

**LOUSISK ANALYTICS CORP.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

**FEBEIX MEDICAL IMAGING, INC.**

By: ______________________________
Name: Margaret L. Hensley
Title: President and Chief Executive Officer
Date: March 2, 2026