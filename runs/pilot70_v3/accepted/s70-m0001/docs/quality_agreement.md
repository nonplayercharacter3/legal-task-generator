# QUALITY AGREEMENT

This Quality Agreement (this "**Quality Agreement**") is entered into as of March 2, 2026 by and between **Farein Software, Inc.**, a Delaware corporation ("**Licensor**"), and **Fimov Event Rentals, LLC**, a Maryland limited liability company ("**Licensee**"). It is made in connection with the Software License Agreement between the Parties dated March 2, 2026 (the "**Agreement**").

## 1. PURPOSE AND INTERPRETATION

**1.1 Purpose.** This Quality Agreement sets out the quality management requirements that Licensor shall meet in providing the Platform and the Services. It covers:

(a) Licensor's quality management system;
(b) change management and release management for the Platform;
(c) release testing;
(d) defect classification and defect management;
(e) corrective and preventive action;
(f) the security controls that support Section 9.2 of the Agreement;
(g) records, quality reporting and audits; and
(h) quality governance between the Parties.

**1.2 Incorporation.** This Quality Agreement is the Quality Agreement referred to in the Agreement. Section 1.3 of the Agreement incorporates it into the Agreement. Licensor's obligation to perform the Services in accordance with this Quality Agreement is set out in Section 3.6 of the Agreement.

**1.3 Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement or, where stated, in the Service Level Schedule. These include Platform, Authorized User, Business Day, Documentation, Implementation Services, Order Form, Services, Support Services, Updates, Incident, Severity Level, Scheduled Maintenance and Emergency Maintenance.

**1.4 Additional Definitions.** In this Quality Agreement:

"**Change**" means any addition to, modification of or removal of any element of the Platform or of the hosting environment used to provide it, including application code, configuration, database schema, infrastructure, network settings and Third-Party Components.

"**Corrective Action**" means an action taken to eliminate the cause of an identified Nonconformity and to prevent its recurrence.

"**Corrective Action Plan**" has the meaning given in Section 7.3.

"**Defect**" means any failure of the Platform, or of any Update or configuration delivered by Licensor, to perform in accordance with the Documentation, the approved solution design document under Section 5.2 of the Order Form, or the applicable test criteria, whether identified before or after deployment to the production instance.

"**Emergency Change**" means a Change that must be deployed on short notice to address an urgent security vulnerability, a Severity 1 Incident, or an imminent material degradation of the Platform.

"**Major Release**" means an Update that introduces new modules or material new functionality, changes the user interface in a way that requires action by Licensee or retraining of Authorized Users, or changes any published application programming interface in a way that is not backward compatible.

"**Minor Release**" means any Update other than a Major Release or an Emergency Change, including bug fixes, patches and maintenance releases.

"**Nonconformity**" means any failure by Licensor to meet a requirement of this Quality Agreement, the Service Level Schedule or Licensor's quality management system, and any recurring Defect or Incident.

"**Preventive Action**" means an action taken to eliminate the cause of a potential Nonconformity before it occurs.

"**Quality Manager**" has the meaning given in Section 10.1.

"**Quality Management System**" or "**QMS**" has the meaning given in Section 2.1.

"**Release Notes**" means the written description of an Update described in Section 4.5.

## 2. QUALITY MANAGEMENT SYSTEM

**2.1 Maintenance of the QMS.** Licensor shall establish, document, implement and maintain throughout the Term a quality management system for the design, development, testing, deployment, hosting, operation and support of the Platform (the "**Quality Management System**" or "**QMS**"). The QMS shall be consistent with recognized industry practice for software-as-a-service providers, such as ISO 9001 or ISO/IEC 20000-1, whether or not Licensor holds certification to either standard.

**2.2 Content of the QMS.** The QMS shall include, at a minimum, documented procedures for:

(a) software development life cycle management, including requirements, design review, code review and source code version control;
(b) change management and release management in accordance with Sections 3 and 4;
(c) testing and quality assurance in accordance with Section 5;
(d) defect management in accordance with Section 6;
(e) Incident management in accordance with the Service Level Schedule;
(f) corrective and preventive action in accordance with Section 7;
(g) control of documents and records in accordance with Section 9;
(h) training and competence of personnel; and
(i) management of subcontractors and suppliers of Third-Party Components.

**2.3 Changes to the QMS.** Licensor may update its QMS from time to time. Licensor shall not make any change to the QMS that materially reduces the level of quality assurance, testing or control described in this Quality Agreement. Licensor shall notify Licensee in writing of any material change to the QMS within thirty (30) days after the change takes effect.

**2.4 Personnel and Competence.** Licensor shall ensure that all personnel performing development, testing, release, operations and support activities for the Platform:

(a) are appropriately qualified and trained for their roles;
(b) have received training on the relevant QMS procedures before performing those activities; and
(c) receive refresher training at least annually.

Licensor shall maintain training records for those personnel in accordance with Section 9.

**2.5 Subcontractors.** Where Licensor uses subcontractors in accordance with Section 3.7 of the Agreement for any activity covered by this Quality Agreement, Licensor shall flow down to those subcontractors quality requirements no less protective than those in this Quality Agreement. Licensor remains responsible for their compliance.

## 3. CHANGE MANAGEMENT

**3.1 Change Control.** Licensor shall manage all Changes through a documented change control process. Each Change shall be:

(a) recorded in Licensor's change management system with a unique reference;
(b) assessed for its risk and its potential effect on the availability, performance, security and functionality of the Platform;
(c) reviewed and approved by an authorized person other than the person who developed the Change, before deployment to the production instance;
(d) tested in accordance with Section 5; and
(e) accompanied by a documented rollback plan.

**3.2 Risk Classification.** Licensor shall classify each Change as low, medium or high risk according to criteria set out in the QMS. High-risk Changes include any Change to the database schema, authentication or access control functions, encryption, backup or replication arrangements, and the core functions of the inventory, booking, dispatch and invoicing modules described in the definition of "Available" in the Service Level Schedule. Licensor shall require approval of each high-risk Change by its change advisory board or an equivalent senior review function.

**3.3 Deployment Windows.** Licensor shall deploy Changes that require the Platform to be unavailable only during Scheduled Maintenance performed in accordance with Section 4.2 of the Service Level Schedule, or as Emergency Maintenance in accordance with Section 4.3 of the Service Level Schedule. Licensor shall observe the restrictions on deployments during Licensee's peak periods set out in Section 2.2 of the Service Level Schedule.

**3.4 Emergency Changes.** Licensor may deploy an Emergency Change without completing every step of Section 3.1 before deployment, provided that:

(a) the Emergency Change is approved by a senior member of Licensor's engineering management;
(b) Licensor completes the remaining steps of Section 3.1, including retrospective review and any omitted testing, within five (5) Business Days after deployment; and
(c) Licensor records the reasons for treating the Change as an Emergency Change.

**3.5 Configuration Changes for Licensee.** Licensor shall not change any element of Licensee's configuration of the Platform, including pricing rules, damage-waiver rules, tax settings, user roles and permissions, document templates and integrations, without Licensee's prior approval through a designated contact or the project lead named in Section 8 of the Order Form, except where the change is necessary to resolve a Severity 1 Incident. In that case Licensor shall notify Licensee of the change promptly afterwards.

**3.6 Failed Changes.** If a Change causes Downtime, a Severity 1 Incident or a Severity 2 Incident, Licensor shall execute the rollback plan where doing so is reasonably practicable, and shall treat the failed Change as a Nonconformity under Section 7.

## 4. RELEASE MANAGEMENT

**4.1 Release Types.** Licensor shall deliver Updates as Major Releases, Minor Releases or Emergency Changes. Licensor shall deploy all Updates in accordance with Section 3.4 of the Agreement, Section 4.4 of the Service Level Schedule and this Section 4.

**4.2 Release Calendar.** Licensor shall publish to Licensee a rolling release calendar covering at least the following six (6) months. The calendar shall identify planned Major Releases and the expected cadence of Minor Releases. Licensor shall update the calendar at least once each calendar quarter and shall present it at the quarterly service review under Section 12 of the Service Level Schedule.

**4.3 Notice of Major Releases.** Licensor shall give Licensee at least thirty (30) days' prior notice of each Major Release, in accordance with Section 3.4 of the Agreement. Licensor shall make each Major Release available in Licensee's sandbox instance at least fifteen (15) Business Days before deploying it to the production instance, so that Licensee can review it and perform its own testing.

**4.4 Licensee Testing of Major Releases.** Licensee may report Defects identified in the sandbox instance during the period described in Section 4.3. If Licensee reports a Defect that Licensor classifies, under Section 6, as Severity 1 or Severity 2 and that affects a subscribed module, Licensor shall not deploy the Major Release to Licensee's production instance until the Defect has been corrected or a workaround acceptable to Licensee, acting reasonably, is available. Any resulting delay does not relieve Licensor of its obligations under the Service Level Schedule.

**4.5 Release Notes.** For each Update, Licensor shall provide Release Notes no later than the date of deployment to the production instance, and for Major Releases no later than the date of the notice under Section 4.3. Release Notes shall describe:

(a) new features and functional changes;
(b) Defects corrected, with reference to any related Incident ticket numbers;
(c) known Defects remaining in the release and any workarounds;
(d) any changes to application programming interfaces, data export formats or integration behavior; and
(e) any action required of Licensee or Authorized Users.

**4.6 Backward Compatibility.** Licensor shall maintain each published version of its application programming interfaces for at least twelve (12) months after it announces a replacement version, and shall not change the format of the standard accounting export connector described in Section 3.2(e) of the Order Form without at least ninety (90) days' prior notice to Licensee.

**4.7 Mobile Applications.** Licensor shall support at least the current and immediately preceding major versions of the iOS and Android operating systems for the mobile dispatch and driver applications, and shall give Licensee at least sixty (60) days' prior notice before ending support for any operating system version.

## 5. RELEASE TESTING

**5.1 Testing Requirement.** Licensor shall test each Change and each Update before deploying it to the production instance. Testing shall be performed in non-production environments that are representative of the production environment in architecture, configuration and data volume. Licensor shall not use production data in non-production environments except in Licensee's own sandbox instance, as provided in Section 2.6 of the Order Form.

**5.2 Levels of Testing.** Licensor's testing shall include, as appropriate to the risk classification of the Change:

(a) unit testing and peer code review;
(b) integration testing of the affected modules and interfaces;
(c) automated regression testing of the core functions of the inventory, booking, dispatch and invoicing modules;
(d) performance and load testing for any Change that may affect the measures in Section 2.3 of the Service Level Schedule or peak transaction volumes;
(e) security testing, including static code analysis and dependency vulnerability scanning, for every release; and
(f) testing of upgrade and rollback procedures for high-risk Changes and Major Releases.

**5.3 Regression Suite.** Licensor shall maintain an automated regression test suite covering the core functions described in the definition of "Available" in the Service Level Schedule, the published application programming interfaces and the standard accounting export connector. Licensor shall extend the regression suite to cover each Defect of Severity 1 or Severity 2 corrected during the Term, so that recurrence would be detected.

**5.4 Release Criteria.** Licensor shall not deploy an Update to the production instance unless:

(a) all planned tests have been executed and their results recorded;
(b) no open Defect of Severity 1 or Severity 2 affects the release;
(c) every open Defect of Severity 3 affecting the release has been documented in the Release Notes with a workaround; and
(d) the release has been approved in accordance with Section 3.1(c).

**5.5 Test Records.** Licensor shall retain test plans, test results and release approvals for each Update in accordance with Section 9 and shall make a summary of the test results for any Update available to Licensee on reasonable request.

**5.6 Implementation Testing.** During the Implementation Services, testing of Licensee's configuration and data migration shall be performed in accordance with Sections 5.4 and 5.5 of the Order Form. Defects identified during user acceptance testing shall be classified and managed in accordance with Section 6.

## 6. DEFECT CLASSIFICATION AND MANAGEMENT

**6.1 Classification.** Licensor shall classify each Defect using the Severity Levels described in Section 8.1 of the Service Level Schedule, applying them to the effect the Defect has or would have on Licensee's operations if deployed to the production instance. For Defects identified in the sandbox instance or during user acceptance testing, the same descriptions apply as if the affected function were in production use.

**6.2 Defects in Production.** A Defect in the production instance is an Incident. Its classification, Response, Resolution, escalation and any resulting Service Credits are governed by the Service Level Schedule. Nothing in this Quality Agreement extends any Response or Resolution target in the Service Level Schedule.

**6.3 Pre-Production Defect Targets.** For Defects identified in the sandbox instance, during user acceptance testing under Section 5.5 of the Order Form, or during Licensee's review of a Major Release under Section 4.4, Licensor shall:

(a) acknowledge each reported Defect within one (1) Business Day;
(b) provide a correction or workaround for Severity 1 and Severity 2 Defects within five (5) Business Days;
(c) provide a correction for Severity 3 Defects within twenty (20) Business Days or in the next scheduled Minor Release, whichever is earlier; and
(d) address Severity 4 Defects in a future Update, as agreed with Licensee.

**6.4 Disputed Classification.** If the Parties disagree on the classification of a Defect, the procedure in Section 8.1 of the Service Level Schedule applies. Pending agreement, the Defect shall be treated at the Severity Level assigned by Licensee.

**6.5 Defect Records.** Licensor shall record every Defect in its defect tracking system, including its classification, the affected module and version, the date it was identified, the corrective work performed, the release in which it was corrected, and any link to a related Incident ticket.

**6.6 Defect Data Accuracy.** Where a Defect has caused inaccurate data in the Platform, including inaccurate inventory quantities, booking records, dispatch schedules or invoice amounts, Licensor shall, in addition to correcting the Defect, assist Licensee at no additional charge to identify and correct the affected records, including by restoring data from backups in accordance with Section 4.4 of the Agreement where appropriate.

## 7. CORRECTIVE AND PREVENTIVE ACTION

**7.1 Triggers.** Licensor shall open a corrective action record for each of the following:

(a) each Severity 1 Incident;
(b) any Severity 2 Incident that recurs within ninety (90) days after Resolution of an Incident with the same root cause;
(c) each failed Change under Section 3.6;
(d) each failure to meet the Availability Target in a Measurement Period, as those terms are defined in the Service Level Schedule;
(e) each audit finding under Section 8 that identifies a Nonconformity; and
(f) any other Nonconformity identified by Licensor or notified to Licensor in writing by Licensee.

**7.2 Root Cause Analysis.** For each corrective action record, Licensor shall perform a root cause analysis using a structured method documented in the QMS. For Severity 1 Incidents, the root cause analysis shall be delivered within the period required by Section 8.3(e) of the Service Level Schedule.

**7.3 Corrective Action Plans.** Where a root cause analysis identifies a cause within Licensor's control, Licensor shall prepare a written plan (a "**Corrective Action Plan**") identifying the Corrective Actions and Preventive Actions to be taken, the persons responsible, and target completion dates. Licensor shall deliver the Corrective Action Plan to Licensee within ten (10) Business Days after completing the root cause analysis. A remediation plan delivered under Section 6.2 of the Service Level Schedule shall be prepared and implemented in accordance with this Section 7.

**7.4 Implementation and Verification.** Licensor shall implement each Corrective Action Plan in accordance with its terms. After implementation, Licensor shall verify the effectiveness of the actions taken and record the results. A corrective action record may be closed only after effectiveness has been verified. Licensor shall report the status of open Corrective Action Plans to Licensee in the quality report under Section 10.3.

**7.5 Licensee Comments.** Licensee may comment on any Corrective Action Plan within ten (10) Business Days after receiving it. Licensor shall consider Licensee's comments in good faith and shall revise the plan where Licensee's comments reasonably identify a gap in the proposed actions.

**7.6 Preventive Action.** Licensor shall review trends in Incidents, Defects, failed Changes and monitoring data at least once each calendar quarter to identify potential Nonconformities, and shall take Preventive Action where appropriate. Licensor shall summarize the results of that review in the quarterly trend report under Section 11.3 of the Service Level Schedule.

**7.7 Rights Unaffected.** Delivery or implementation of a Corrective Action Plan does not limit Licensee's rights under Section 12.3 of the Agreement or Section 6.1 of the Service Level Schedule.

## 8. SECURITY CONTROLS AND AUDITS

**8.1 Security Controls.** In support of Section 9.2 of the Agreement, Licensor's QMS shall include documented security procedures covering:

(a) encryption of data in transit and at rest;
(b) role-based access controls and the principle of least privilege for Licensor personnel;
(c) multi-factor authentication for all administrative and production access;
(d) quarterly review of privileged access to production systems, with prompt removal of access no longer required;
(e) logging and monitoring of access to production systems, with logs retained for at least twelve (12) months;
(f) vulnerability management, including remediation of critical vulnerabilities within fifteen (15) days and high vulnerabilities within thirty (30) days after identification;
(g) secure development practices, including secure coding training for developers;
(h) annual penetration testing by an independent third party, with remediation of findings in accordance with clause (f); and
(i) background screening of personnel with access to production systems, to the extent permitted by applicable law.

**8.2 Independent Audit Report.** Licensor shall maintain the SOC 2 Type II report, or equivalent independent audit report, required by Section 9.2 of the Agreement, covering at least the security, availability and confidentiality trust services criteria. Licensor shall notify Licensee of any qualified opinion or material exception in that report and shall address it through a Corrective Action Plan under Section 7.

**8.3 Quality Audits by Licensee.** Once in each Contract Year, as defined in the Order Form, Licensee or an independent auditor appointed by Licensee and bound by confidentiality obligations consistent with Section 8 of the Agreement may audit Licensor's compliance with this Quality Agreement. Licensee shall give Licensor at least thirty (30) days' prior written notice of the audit and its scope. The audit shall:

(a) be conducted during Licensor's normal business hours;
(b) be performed remotely or at Licensor's offices, as Licensor reasonably determines;
(c) not exceed three (3) Business Days unless the Parties agree otherwise; and
(d) be conducted so as to minimize disruption to Licensor's operations and not to compromise the security of other customers' data.

Licensee may rely on Licensor's most recent independent audit report under Section 8.2 for any matter it covers, and Licensor may satisfy an audit request in part by providing that report. Each Party bears its own costs of an audit, except that Licensor shall reimburse Licensee's reasonable audit costs if the audit identifies a material Nonconformity.

**8.4 Additional Audits.** In addition to the annual audit under Section 8.3, Licensee may conduct a further audit following a Severity 1 Incident involving suspected unauthorized access to data on the Platform, limited in scope to matters relevant to that Incident. Audits relating to the processing of Personal Data are subject to the Data Processing Addendum.

**8.5 Audit Findings.** Licensee shall provide Licensor with a written summary of audit findings. Licensor shall respond to each finding within fifteen (15) Business Days and shall address each finding that identifies a Nonconformity in accordance with Section 7.

## 9. RECORDS AND DOCUMENT CONTROL

**9.1 Document Control.** Licensor shall control QMS procedures and other quality documents so that current versions are available to relevant personnel, superseded versions are withdrawn from use, and changes are reviewed and approved before issue.

**9.2 Records.** Licensor shall create and retain accurate records of the activities required by this Quality Agreement, including:

(a) change records under Section 3;
(b) release approvals, Release Notes and test records under Sections 4 and 5;
(c) defect records under Section 6;
(d) Incident tickets and associated communications;
(e) corrective action records and Corrective Action Plans under Section 7;
(f) access reviews, vulnerability scans and penetration test reports under Section 8; and
(g) training records under Section 2.4.

**9.3 Retention.** Licensor shall retain the records described in Section 9.2 for at least the Term and three (3) years thereafter, except that monitoring data shall be retained for the period stated in Section 3.1 of the Service Level Schedule and access logs for the period stated in Section 8.1(e). Records shall be stored in a manner that protects them from loss, unauthorized alteration and unauthorized access.

**9.4 Availability of Records.** Licensor shall make records relating to Licensee's account available to Licensee on reasonable request and during audits under Section 8, subject to Section 8 of the Agreement. Records shall be the basis for the reports delivered under Section 11 of the Service Level Schedule, as required by Section 11.4 of that schedule.

## 10. QUALITY GOVERNANCE AND REPORTING

**10.1 Quality Managers.** Each Party shall appoint a quality manager (each, a "**Quality Manager**") responsible for coordinating its obligations under this Quality Agreement. Licensor's Quality Manager shall be a member of Licensor's quality assurance or engineering management with authority to direct Corrective Action. Each Party shall notify the other of its Quality Manager within ten (10) Business Days after the date of this Quality Agreement and of any change within five (5) Business Days after the change.

**10.2 Licensee Responsibilities.** Licensee shall:

(a) report Defects through the support channels described in Section 7 of the Service Level Schedule;
(b) provide the information reasonably requested by Licensor to diagnose Defects, as described in Section 7.3 of the Service Level Schedule;
(c) review Major Releases in the sandbox instance where it chooses to do so within the period described in Section 4.3; and
(d) maintain the confidentiality of any Licensor quality records provided to it, in accordance with Section 8 of the Agreement.

**10.3 Quarterly Quality Report.** Licensor shall deliver a written quality report to Licensee before each quarterly service review under Section 12 of the Service Level Schedule. The quality report shall include:

(a) a summary of Changes deployed during the quarter, by risk classification, and the number of failed Changes;
(b) Updates released during the quarter, with links to Release Notes;
(c) Defect counts by Severity Level and module, including Defects opened, corrected and remaining open;
(d) the status of all open Corrective Action Plans;
(e) the results of the preventive action review under Section 7.6;
(f) any material changes to the QMS under Section 2.3; and
(g) any security testing results or audit findings relevant to the Platform during the quarter, summarized at a level that does not compromise security.

**10.4 Review Meetings.** The Quality Managers shall attend the quarterly service reviews under Section 12 of the Service Level Schedule to discuss the quality report. Either Party's Quality Manager may request an additional quality review meeting following a Severity 1 Incident or a material audit finding, and the other Party shall make its Quality Manager available within ten (10) Business Days after the request.

**10.5 Annual Quality Review.** As part of the annual review under Section 12.2 of the Service Level Schedule, the Parties shall review the effectiveness of this Quality Agreement and consider whether any changes are appropriate. Any agreed change takes effect only in accordance with Section 11.1.

## 11. GENERAL

**11.1 Amendment.** This Quality Agreement may be amended only in accordance with Section 17.5 of the Agreement. Licensor may not reduce any requirement of this Quality Agreement by changing its QMS, its policies or the Documentation.

**11.2 Relationship to the Agreement.** This Quality Agreement forms part of the Agreement as provided in Section 1.3 of the Agreement. Any failure by Licensor to comply with this Quality Agreement is subject to the remedies available under the Agreement.

**11.3 Term.** This Quality Agreement takes effect on the Effective Date of the Agreement. It continues for the Term of the Agreement and during any transition period under Section 13.3 of the Agreement in which Licensor continues to provide access to the Platform. Sections 9.3 and 9.4 survive termination or expiry for the retention period stated in Section 9.3.

**11.4 Notices.** Operational communications under this Quality Agreement may be given between the Quality Managers by email. Formal notices shall be given in accordance with Section 17.1 of the Agreement.

**11.5 Counterparts.** This Quality Agreement may be executed in counterparts and by electronic signature in accordance with Section 17.13 of the Agreement.

---

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the date first written above.

**FAREIN SOFTWARE, INC.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

**FIMOV EVENT RENTALS, LLC**

By: ______________________________
Name: Teresa M. Valcourt
Title: Managing Member
Date: March 2, 2026