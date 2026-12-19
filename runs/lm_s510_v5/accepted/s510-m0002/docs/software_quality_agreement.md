# SOFTWARE QUALITY AGREEMENT

This Software Quality Agreement (this **"Quality Agreement"**) is entered into as of March 2, 2026 (the **"Quality Agreement Effective Date"**) by and between **Kamer Clinical Software, Inc.**, a Delaware corporation (**"Licensor"**), and **Vapax Dental Partners, LLC**, a Delaware limited liability company (**"Customer"**). Licensor and Customer are each a **"Party"** and together the **"Parties."**

## RECITALS

A. Licensor and Customer have entered into a Software License Agreement dated as of March 2, 2026 (the **"License Agreement"**). Under the License Agreement, Licensor licenses to Customer its cloud-hosted practice management and clinical charting software, covering scheduling, clinical charting, imaging and billing, and provides related Hosted Services, Support Services and Implementation Services for the Licensed Sites.

B. Section 16.2 of the License Agreement requires the Parties to comply with this Quality Agreement. Section 4.5 of the License Agreement provides that Licensor will respond to and resolve reported Errors in accordance with the severity levels, response times and resolution targets set out in this Quality Agreement.

C. Customer's clinicians use the Software to create and maintain patient clinical records and diagnostic images. Customer's administrative and billing teams use it to schedule patients and submit claims. The Parties therefore wish to set out, in one place, their respective responsibilities for software quality, release management, Error classification and resolution, validation and change control.

NOW, THEREFORE, the Parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 License Agreement Definitions.** Capitalized terms used but not defined in this Quality Agreement have the meanings given to them in the License Agreement.

**1.2 Additional Definitions.** In this Quality Agreement:

**"Change"** means any modification to the Software, the Hosted Services or the hosted environment that could affect the functionality, performance, availability, data integrity or security of the Software as used by Customer. This includes Updates, configuration changes made by Licensor, infrastructure changes and changes to interfaces with clearinghouses or imaging devices.

**"Clinical Data Integrity Error"** means an Error that causes, or is reasonably likely to cause, clinical charting data, treatment plans, prescriptions, periodontal charts or diagnostic images to be lost, corrupted, misattributed to the wrong patient, displayed inaccurately or rendered unavailable.

**"Corrective and Preventive Action"** or **"CAPA"** means the documented process by which Licensor investigates the root cause of an Error or quality event, corrects it, and takes action to prevent it from recurring.

**"Emergency Change"** means a Change that Licensor must make urgently to resolve a Severity 1 Error, to address a critical security vulnerability, or to comply with Applicable Law.

**"Major Release"** means an Update that Licensor designates as a major version or that introduces material changes to the user interface, workflows or functionality of any licensed module.

**"Quality Management System"** or **"QMS"** means Licensor's documented system of policies, procedures, processes and records for the design, development, testing, release, operation and support of the Software, as described in Section 3.

**"Quality Representative"** means the individual each Party appoints under Section 4.1.

**"Resolution"** means the correction of an Error by a permanent fix deployed to Customer's production environment, verified in accordance with Section 9.6.

**"Response"** means Licensor's acknowledgment of a reported Error by a qualified support engineer who has begun diagnosis, communicated to Customer's reporting contact by telephone or through the support portal.

**"Severity Level"** means the classification of an Error under Section 9.2.

**"Workaround"** means a temporary procedure or configuration change that restores the affected functionality, or permits Customer to continue its operations with no material loss of functionality or data integrity, pending Resolution.

**1.3 Interpretation.** Section 17.15 of the License Agreement applies to this Quality Agreement, with references to "this License Agreement" read as references to this Quality Agreement where the context requires.

## 2. PURPOSE AND SCOPE

**2.1 Purpose.** This Quality Agreement sets out the quality standards, processes and responsibilities that apply to the Software and the Services. It is intended to ensure that the Software performs reliably and in material conformity with the Documentation, and that clinical, scheduling and billing records maintained in it are accurate and complete.

**2.2 Scope.** This Quality Agreement applies to:

(a) all modules of the Software licensed under the Order Form, including the scheduling, clinical charting, imaging and billing modules;

(b) all Updates, including Major Releases, minor releases, patches and hotfixes;

(c) the Hosted Services, including the production, staging, backup and disaster recovery environments;

(d) the Support Services; and

(e) the Implementation Services, including data migration and acceptance testing for each Licensed Site.

**2.3 Relationship to Other Documents.** This Quality Agreement forms part of the Agreement. The Parties' obligations relating to the Processing, protection and security of Customer Data, and to the notification of unauthorized access to Customer Data, are set out in Section 7 of the License Agreement and in the DPA. This Quality Agreement does not modify those obligations.

## 3. QUALITY MANAGEMENT SYSTEM

**3.1 Maintenance of QMS.** Licensor shall establish, document, implement and maintain a Quality Management System throughout the Term. The QMS shall be consistent with recognized industry standards for software quality management, such as ISO 9001 or ISO/IEC 25010, or an equivalent framework that Licensor reasonably selects and identifies to Customer.

**3.2 QMS Content.** The QMS shall include, at a minimum, documented procedures for:

(a) requirements management and traceability;

(b) software design, development and code review;

(c) verification and validation testing, including regression testing;

(d) release management and deployment;

(e) change control, including Emergency Changes;

(f) Error intake, classification, escalation and resolution;

(g) CAPA and root-cause analysis;

(h) configuration management and version control;

(i) supplier and third-party component management;

(j) document control and records retention; and

(k) personnel qualification and training.

**3.3 QMS Changes.** Licensor may update the QMS from time to time. Licensor shall not make any change that materially reduces the level of quality assurance applied to the Software. Licensor shall notify Customer's Quality Representative of any material change to the QMS within thirty (30) days after it takes effect.

**3.4 Internal Audits.** Licensor shall conduct internal audits of its compliance with the QMS at least annually. Licensor shall document the audit findings and track the resulting corrective actions to closure. On request, Licensor shall give Customer a summary of the findings of its most recent internal audit and the status of the related corrective actions.

## 4. ROLES AND RESPONSIBILITIES

**4.1 Quality Representatives.** Within ten (10) Business Days after the Quality Agreement Effective Date, each Party shall appoint a Quality Representative and notify the other Party of that individual's name and contact details. Each Party may replace its Quality Representative on written notice to the other Party. Licensor's Quality Representative shall be a member of Licensor's quality assurance or product management organization with authority to direct the activities required by this Quality Agreement.

**4.2 Licensor Responsibilities.** Licensor is responsible for:

(a) the design, development, testing and release of the Software in accordance with the QMS;

(b) operating the Hosted Services in accordance with Section 4 of the License Agreement;

(c) classifying, responding to and resolving Errors in accordance with Section 9;

(d) maintaining the Documentation so that it accurately describes the current functionality of the Software;

(e) managing Changes in accordance with Section 7;

(f) conducting root-cause analysis and CAPA in accordance with Section 10; and

(g) maintaining quality records in accordance with Section 11.

**4.3 Customer Responsibilities.** Customer is responsible for:

(a) reporting Errors promptly through the support channels described in Section 9.1, with the information reasonably available to Customer;

(b) designating super-users at each Licensed Site, or regionally, who are trained in the Software and can assist with reproducing Errors;

(c) configuring user roles and permissions in accordance with Section 3.4 of the License Agreement;

(d) performing user acceptance testing of Major Releases in the staging environment when Licensor makes it available under Section 6.3, where Customer elects to do so;

(e) maintaining Customer equipment, imaging sensors and network connectivity in accordance with Section 3.5 of the License Agreement; and

(f) cooperating reasonably with Licensor in the investigation of Errors.

**4.4 Personnel.** Licensor shall ensure that all personnel performing activities under this Quality Agreement are appropriately qualified by education, training and experience. Licensor shall maintain training records for those personnel.

## 5. SOFTWARE DEVELOPMENT LIFECYCLE

**5.1 Secure Development Lifecycle.** Licensor shall develop the Software under a documented software development lifecycle that includes requirements definition, design review, peer code review, automated and manual testing, and formal release approval. The lifecycle shall incorporate the secure development practices described in Annex B of the DPA.

**5.2 Requirements Traceability.** For each Major Release, Licensor shall maintain a traceability record that links functional requirements to the corresponding design elements and test cases. Licensor shall give particular attention to functionality affecting clinical charting, treatment planning, prescriptions, diagnostic imaging and patient identification.

**5.3 Testing.** Before any Update is deployed to production, Licensor shall:

(a) perform unit, integration and system testing appropriate to the scope of the Update;

(b) perform automated regression testing covering the core workflows of each licensed module, including appointment scheduling, chart entry and retrieval, image capture and display, treatment plan creation, claim generation and payment posting;

(c) perform specific testing for patient-matching and record-attribution logic whenever that logic is changed;

(d) verify that the Update does not degrade compatibility with the imaging devices and peripheral equipment listed in the Documentation as supported devices; and

(e) document the test results and any open defects, with their Severity Levels.

**5.4 Release Criteria.** Licensor shall not deploy an Update to production if it contains a known, unresolved Severity 1 or Severity 2 Error, or a known Clinical Data Integrity Error, unless the deployment itself resolves a more serious existing Error and Licensor has notified Customer's Quality Representative in advance.

**5.5 Use of Test Data.** Licensor shall not use production Customer Data in development or test environments except in accordance with the DPA.

**5.6 Third-Party Components.** Licensor shall maintain an inventory of third-party and open-source components incorporated into the Software. It shall monitor those components for published defects and vulnerabilities and shall apply the testing in Section 5.3 to any update of them. Section 4.8 of the License Agreement continues to apply to the performance of those components.

## 6. RELEASE MANAGEMENT

**6.1 Release Schedule.** Licensor shall give Customer a release calendar at least quarterly. The calendar shall identify the anticipated timing and principal content of upcoming Major Releases and minor releases.

**6.2 Release Notes.** Licensor shall give Customer at least thirty (30) days' advance notice of any Major Release, as required by Section 4.6 of the License Agreement, together with release notes describing material changes to functionality. For minor releases and patches, Licensor shall publish release notes on the support portal no later than the date of deployment. Release notes shall identify:

(a) new features and changes to existing workflows;

(b) Errors resolved, by reference number;

(c) known issues and any Workarounds;

(d) any change in supported devices, browsers or operating systems; and

(e) any action Customer is required or recommended to take.

**6.3 Staging Environment.** For each Major Release, Licensor shall make the release available in a staging environment configured for Customer at least fifteen (15) Business Days before production deployment. This allows Customer to conduct user acceptance testing and training. If Customer identifies a Severity 1 or Severity 2 Error during that testing, Licensor shall resolve it before production deployment or, with Customer's written agreement, provide a Workaround and a committed Resolution date.

**6.4 Deployment Windows.** Licensor shall deploy Updates to production only during scheduled maintenance performed in accordance with Section 4.3 of the License Agreement. The only exception is Emergency Changes deployed in accordance with Section 7.5.

**6.5 Rollback.** For each production deployment, Licensor shall maintain a tested rollback procedure. If a deployment causes a Severity 1 Error or a Clinical Data Integrity Error that cannot be promptly corrected, Licensor shall roll back the deployment, restore the affected functionality, and notify Customer in accordance with Section 9.

**6.6 Functionality Preservation.** Licensor shall not deploy any Update that materially reduces the core functionality of the scheduling, clinical charting, imaging or billing modules licensed under the Order Form, consistent with Section 4.6 of the License Agreement.

## 7. CHANGE CONTROL

**7.1 Change Control Procedure.** Licensor shall manage all Changes under a documented change control procedure. Under that procedure, each Change must be:

(a) recorded with a description, rationale and scope;

(b) assessed for its impact on functionality, performance, availability, data integrity and security;

(c) assigned a risk classification;

(d) reviewed and approved by an authorized change advisory function within Licensor before implementation;

(e) tested in accordance with Section 5.3 where applicable; and

(f) verified after implementation.

**7.2 Notifiable Changes.** In addition to the release notes required by Section 6.2, Licensor shall give Customer's Quality Representative at least thirty (30) days' prior written notice of any Change that would:

(a) alter the format, structure or retention of clinical records or diagnostic images in a way visible to Customer;

(b) alter claim formats or clearinghouse connectivity;

(c) discontinue support for any imaging device or peripheral equipment listed in the Documentation as a supported device;

(d) require Customer to change its equipment, network configuration or workflows; or

(e) move the production or backup hosting of the Software to a different data center region.

Nothing in this Section 7.2 affects Licensor's obligations under Section 4 of the DPA regarding Subprocessors.

**7.3 Customer-Requested Changes.** Customer may request configuration changes or enhancements through the support portal or through the governance process in Section 16.3 of the License Agreement. Licensor shall assess each request and respond within fifteen (15) Business Days. The response shall state whether Licensor will implement the request, the anticipated timing, and any applicable charges at the professional services rates set out in the Order Form.

**7.4 Customer Configuration.** Customer is responsible for configuration changes that its own administrators make within the Software using the configuration tools that Licensor provides. Licensor shall maintain an audit trail of those configuration changes and make it available to Customer on request.

**7.5 Emergency Changes.** Licensor may implement an Emergency Change without following the full procedure in Section 7.1 or the notice periods in Section 7.2, provided that Licensor:

(a) obtains approval from an authorized Licensor manager before implementation;

(b) notifies Customer's Quality Representative as soon as practicable, and in any event within twenty-four (24) hours after implementation;

(c) completes the documentation and post-implementation review required by Section 7.1 within five (5) Business Days after implementation; and

(d) uses commercially reasonable efforts to perform the Emergency Change outside clinic operating hours, consistent with Section 4.3 of the License Agreement.

## 8. VALIDATION AND DATA MIGRATION QUALITY

**8.1 Validation.** Licensor shall validate each Major Release against its documented requirements and intended use before general availability. Licensor shall maintain a validation summary report for each Major Release and give it to Customer on request.

**8.2 Implementation Validation.** For each Licensed Site, Licensor shall perform the data validation and provide the reconciliation report required by Section 5.3 of the License Agreement before go-live. The reconciliation report shall include, at a minimum:

(a) record counts by category for the legacy system and for the Software, including patients, appointments, clinical notes, treatment plans, images, ledger entries and outstanding claims;

(b) a sample-based field-level accuracy check of clinical and financial records;

(c) confirmation that diagnostic images are correctly associated with the corresponding patient and date of service; and

(d) a list of any records that could not be migrated, with the reason and a proposed remediation.

**8.3 Acceptance Testing Support.** During the acceptance period under Section 5.4 of the License Agreement, Licensor shall make a named implementation engineer available to assist Customer with testing. Licensor shall classify any failure that Customer identifies under Section 9.2 and resolve it in accordance with Section 9.

**8.4 Periodic Integrity Checks.** Licensor shall run automated integrity checks on Customer Data at least weekly to detect orphaned records, broken image links, duplicate patient records created by system error, and ledger imbalances. Licensor shall report the results to Customer at least quarterly and shall treat any identified system-caused anomaly as an Error under Section 9.

## 9. ERROR CLASSIFICATION AND RESOLUTION

**9.1 Reporting.** Customer may report Errors by telephone, email or the online support portal during the support hours set out in Section 4.5 of the License Agreement. Customer may report Severity 1 Errors by telephone at any time through Licensor's 24/7 emergency support line. Licensor shall assign a unique reference number to each reported Error and shall give Customer access to the status of all open Errors through the support portal.

**9.2 Severity Levels.** Licensor shall assign a Severity Level to each Error, acting reasonably and taking into account Customer's description of its impact, as follows:

(a) **Severity 1 (Critical):** The Software, or any licensed module, is unavailable or substantially unusable at one or more Licensed Sites. Severity 1 also covers any Clinical Data Integrity Error, and any Error that prevents Customer from accessing patient clinical records or diagnostic images needed for patient care, with no Workaround available.

(b) **Severity 2 (High):** A major function of the Software is materially impaired at one or more Licensed Sites, causing significant disruption to scheduling, charting, imaging or billing operations, and no reasonable Workaround is available. Severity 2 also covers any Error that prevents claim submission for one or more Licensed Sites.

(c) **Severity 3 (Medium):** A function of the Software is impaired, but a reasonable Workaround is available, or the Error affects a non-critical function or a limited number of users.

(d) **Severity 4 (Low):** A cosmetic issue, a Documentation error, or a minor issue with no material impact on operations.

**9.3 Reclassification.** If Customer disagrees with the Severity Level that Licensor assigns, the Quality Representatives shall confer promptly. Pending agreement, the Error shall be handled at the higher of the two proposed Severity Levels. An Error shall be reclassified upward if its impact increases, and may be reclassified downward once Licensor has provided an acceptable Workaround.

**9.4 Response and Resolution Targets.** Licensor shall meet the following targets, measured from the time Customer reports the Error:

| Severity Level | Response | Workaround | Resolution | Status Updates |
|---|---|---|---|---|
| Severity 1 | 30 minutes, 24/7 | 4 hours | 2 calendar days | Every 2 hours until Workaround; daily until Resolution |
| Severity 2 | 2 hours during support hours | 1 Business Day | 10 Business Days | Daily |
| Severity 3 | 1 Business Day | 5 Business Days | Next scheduled minor release, and no more than 60 days | Weekly |
| Severity 4 | 3 Business Days | Not applicable | Next scheduled Major Release, or as agreed | On request |

**9.5 Severity 1 Procedures.** For each Severity 1 Error, Licensor shall:

(a) assign a dedicated incident manager and work on the Error continuously, 24 hours a day, until a Workaround is in place;

(b) open a bridge call that Customer's designated personnel may join;

(c) notify Customer's Quality Representative and relationship manager directly; and

(d) for any Clinical Data Integrity Error, identify the affected patient records to Customer as soon as reasonably possible, so that Customer can assess any impact on patient care.

**9.6 Verification of Resolution.** Licensor shall not close an Error until Licensor has verified the Resolution in production and Customer has confirmed that the Error is resolved. Customer shall not unreasonably withhold that confirmation. If Customer does not respond within five (5) Business Days after Licensor's request for confirmation, the Error may be closed, but Customer may reopen it within thirty (30) days if it recurs.

**9.7 Escalation.** If Licensor does not meet the Workaround or Resolution target for a Severity 1 or Severity 2 Error, the Error shall be escalated automatically to Licensor's Vice President of Customer Support and then, if it remains unresolved for a further period equal to the original Resolution target, to Licensor's Chief Technology Officer. Customer may also invoke the escalation process in Section 16.4 of the License Agreement.

**9.8 Exclusions.** Licensor's targets under Section 9.4 do not apply to the extent an Error is caused by:

(a) Customer's equipment, network connectivity or third-party software not provided or specified by Licensor;

(b) modification of the Software by anyone other than Licensor or its subcontractors; or

(c) use of the Software other than in accordance with the Documentation.

Licensor shall nevertheless use commercially reasonable efforts to assist Customer in diagnosing any such Error.

**9.9 Relationship to Other Remedies.** The targets in this Section 9 are in addition to, and do not limit, the Availability Commitment and service credits under Section 4.4 of the License Agreement or the remedies under Section 9.3 of the License Agreement.

## 10. ROOT-CAUSE ANALYSIS AND CAPA

**10.1 Root-Cause Analysis.** For each Severity 1 Error, each Clinical Data Integrity Error, and each recurring Severity 2 Error, Licensor shall conduct a root-cause analysis. Within ten (10) Business Days after Resolution, Licensor shall give Customer a written report that describes:

(a) the Error and its impact;

(b) the timeline of detection, Response, Workaround and Resolution;

(c) the root cause;

(d) the corrective actions taken; and

(e) the preventive actions planned, with target completion dates.

**10.2 CAPA Tracking.** Licensor shall track all corrective and preventive actions identified under Section 10.1 to completion. It shall report their status at each quarterly governance meeting under Section 16.3 of the License Agreement.

**10.3 Trend Analysis.** Licensor shall analyze Error data at least quarterly to identify recurring defects, modules with elevated defect rates, and systemic quality issues. Licensor shall share the results with Customer and shall initiate CAPA for any adverse trend.

## 11. DOCUMENTATION AND QUALITY RECORDS

**11.1 Documentation Accuracy.** Licensor shall keep the Documentation current, and shall update it no later than the date on which each Major Release is deployed to production. If Customer identifies an inaccuracy in the Documentation, Licensor shall treat it as a Severity 4 Error, unless the inaccuracy could cause clinical or billing errors, in which case Licensor shall treat it as a Severity 3 Error.

**11.2 Quality Records.** Licensor shall maintain complete and accurate records of all activities under this Quality Agreement. These include test records, validation reports, change records, Error records, root-cause analyses and CAPA records.

**11.3 Retention.** Licensor shall retain quality records relating to the Software as used by Customer for the Term and for at least six (6) years afterwards, or any longer period required by Applicable Law. Any quality record that contains Customer Data shall be handled, returned and deleted in accordance with the DPA.

**11.4 Access to Records.** On reasonable request, Licensor shall give Customer access to, or copies of, the quality records relating to the Software as used by Customer. Licensor may redact information relating to its other customers. Records provided under this Section 11.4 are Licensor's Confidential Information.

## 12. CLINICAL SAFETY AND REGULATORY MATTERS

**12.1 Clinical Safety Review.** Licensor shall maintain a clinical safety review function, staffed or advised by at least one licensed dental professional. That function shall review proposed Changes to clinical charting, treatment planning, prescription and imaging functionality for potential patient-safety impact before release.

**12.2 Safety Notices.** If Licensor becomes aware of any defect in the Software that could reasonably affect patient safety, it shall notify Customer's Quality Representative without undue delay, and in any event within twenty-four (24) hours. The notice shall describe the defect, the affected functionality and versions, and any interim measures Customer should take. Licensor shall treat any such defect as a Severity 1 Error until it is resolved or reclassified by agreement.

**12.3 Regulatory Status.** Licensor shall notify Customer promptly if it determines that any functionality of the Software is, or will become, subject to regulation as a medical device or other regulated product under Applicable Law. Licensor shall then comply with the resulting regulatory requirements.

**12.4 Record-Keeping Support.** Licensor shall maintain the functionality needed to support the warranty in Section 9.2(e) of the License Agreement. It shall notify Customer at least ninety (90) days in advance of any Change that could affect Customer's ability to comply with record-keeping requirements in any state in which a Licensed Site is located.

**12.5 Interoperability.** Licensor shall test any Change to its standard interoperability interfaces against the applicable published specifications, consistent with Section 15.3 of the License Agreement.

## 13. QUALITY METRICS AND REPORTING

**13.1 Monthly Report.** Within ten (10) Business Days after the end of each calendar month, Licensor shall give Customer a quality report that sets out:

(a) the number of Errors reported, opened and closed, by Severity Level and module;

(b) performance against the Response, Workaround and Resolution targets in Section 9.4;

(c) monthly availability measured against the Availability Commitment;

(d) Updates and Changes deployed during the month, including any Emergency Changes;

(e) any rollbacks; and

(f) the status of open root-cause analyses and CAPA.

**13.2 Quarterly Review.** The quality reports and the quarterly integrity results under Section 8.4 shall be reviewed at the quarterly governance meetings under Section 16.3 of the License Agreement. Licensor's Quality Representative shall attend those meetings.

**13.3 Performance Improvement Plan.** If Licensor fails to meet the Resolution targets for Severity 1 or Severity 2 Errors in more than ten percent (10%) of cases in any calendar quarter, Licensor shall prepare a written performance improvement plan within fifteen (15) Business Days after the end of that quarter. The plan shall be reviewed with Customer and implemented by Licensor.

## 14. QUALITY AUDITS

**14.1 Customer Quality Audit.** Customer, or an independent auditor bound by confidentiality obligations, may audit Licensor's compliance with this Quality Agreement once in any twelve (12) month period. Customer may also audit following a Severity 1 Error that has a material impact on Customer's operations. Each audit shall be conducted on at least thirty (30) days' prior written notice, during normal business hours, and in a manner that does not unreasonably disrupt Licensor's operations.

**14.2 Coordination.** Where practicable, the Parties shall coordinate any audit under this Section 14 with any audit under Section 7 of the DPA, to avoid duplication.

**14.3 Findings.** Licensor shall respond in writing to audit findings within thirty (30) days. It shall remediate material findings at its own cost within a reasonable period agreed with Customer.

**14.4 Costs.** Each Party bears its own costs of an audit under this Section 14.

## 15. TRAINING

**15.1 Release Training.** For each Major Release, Licensor shall make available training materials and at least one live or recorded training session covering material changes to workflows. It shall do so no later than the start of the staging period under Section 6.3.

**15.2 Super-User Support.** Licensor shall keep Customer's super-users informed of known issues, Workarounds and upcoming changes through a dedicated communication channel or periodic briefings.

**15.3 Training Library.** Licensor shall keep the online training library described in Section 5.5 of the License Agreement current with each Major Release.

## 16. TERM

**16.1 Term.** This Quality Agreement takes effect on the Quality Agreement Effective Date. It continues for as long as the License Agreement remains in effect, including any Transition Period.

**16.2 Survival.** Sections 11 and 17, and Licensor's obligations to complete any open root-cause analysis under Section 10 relating to an Error reported before expiration or termination, survive expiration or termination of this Quality Agreement.

## 17. GENERAL

**17.1 Governing Law and Disputes.** Section 17.1 (Governing Law and Jurisdiction) and Section 17.2 (Waiver of Jury Trial) of the License Agreement apply to this Quality Agreement. Disputes under this Quality Agreement are subject to the escalation process in Section 16.4 of the License Agreement.

**17.2 Notices.** Notices under this Quality Agreement shall be given in accordance with Section 17.4 of the License Agreement. Day-to-day operational communications, including Error reports, release notes and quality reports, may be exchanged between the Quality Representatives by email or through the support portal.

**17.3 Amendment.** This Quality Agreement may be amended only by a written instrument signed by authorized representatives of both Parties. The Quality Representatives may agree in writing to operational changes to reporting formats and meeting schedules, provided that those changes do not reduce either Party's obligations.

**17.4 Severability.** If any provision of this Quality Agreement is held invalid or unenforceable, the remaining provisions will continue in full force and effect.

**17.5 Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts and by electronic signature. Each counterpart is an original, and all of them together constitute one instrument.

---

IN WITNESS WHEREOF, the Parties have caused this Software Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Effective Date.

**KAMER CLINICAL SOFTWARE, INC.**

By: ______________________________
Name: Daniel R. Ostrowski
Title: Chief Executive Officer
Date: March 2, 2026

**VAPAX DENTAL PARTNERS, LLC**

By: ______________________________
Name: Melissa T. Harlan
Title: Chief Executive Officer
Date: March 2, 2026