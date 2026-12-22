# QUALITY AGREEMENT

This Quality Agreement (this **"Quality Agreement"**) is entered into as of May 1, 2025 (the **"Quality Agreement Effective Date"**) by and between:

**VAMUX SOFTWARE, INC.**, a Delaware corporation with its principal place of business at 2200 Brandywine Parkway, Suite 410, Wilmington, Delaware 19803 (**"Licensor"**); and

**RILESK LINEN SERVICES, INC.**, a Delaware corporation with its principal place of business at 1150 Key Industrial Drive, Baltimore, Maryland 21226 (**"Licensee"**).

Licensor and Licensee are each referred to in this Quality Agreement as a **"Party"** and together as the **"Parties."**

## RECITALS

A. Licensor and Licensee have entered into a Software License Agreement dated as of May 1, 2025 (as amended from time to time, the **"License Agreement"**). Under the License Agreement, Licensor licenses its VamuxRoute plant and route management software platform to Licensee for use at Licensee's Facilities.

B. Section 5.4 of the License Agreement requires Licensor to maintain a quality management system for the development, testing, release and maintenance of the Software that complies with this Quality Agreement. Section 5.2 of the License Agreement requires Licensor to deploy Updates in accordance with the change control procedures in this Quality Agreement.

C. The Software supports production, linen tracking and delivery operations at plants that process healthcare and hospitality linens. The Parties therefore wish to set out the quality management, validation, change control and release testing requirements that apply to the Software and to each Party's responsibilities for them.

NOW, THEREFORE, the Parties agree as follows:

## 1. PURPOSE AND SCOPE

1.1 **Purpose.** This Quality Agreement sets out the quality management, validation, change control and release testing requirements for the Software and allocates responsibility between the Parties for meeting them.

1.2 **Scope.** This Quality Agreement applies to:

(a) the Software, including each of its modules listed in Part 1 of Exhibit B to the License Agreement;

(b) all Updates;

(c) the production instance and the non-production test instance provisioned under Section 3.1 of the License Agreement;

(d) configurations of, and extensions to, the Software delivered under any Statement of Work; and

(e) any integration between the Software and Licensee systems that Licensor develops or maintains, to the extent the documents governing that integration make it subject to this Quality Agreement.

1.3 **Relationship to the License Agreement.** This Quality Agreement is entered into under, and forms part of the Parties' arrangement under, the License Agreement. Capitalized terms used but not defined in this Quality Agreement have the meanings given in the License Agreement. References to Sections are to sections of this Quality Agreement unless they refer expressly to the License Agreement or another document.

1.4 **Commercial Terms.** This Quality Agreement addresses quality matters only. Fees, payment, warranties, indemnification, limitation of liability, term and termination of the Parties' arrangement are governed by the License Agreement.

## 2. DEFINITIONS

In this Quality Agreement:

2.1 **"CAPA"** means a corrective and preventive action plan prepared and implemented under Section 12.

2.2 **"Change"** means any addition to, removal from or modification of the Software, its hosting environment, its interfaces or its configuration in the production instance, including the deployment of any Update.

2.3 **"Change Record"** means the written or electronic record of a Change maintained under Section 7.6.

2.4 **"Emergency Change"** means a Change required to correct an issue classified as Severity 1 or Severity 2 under the Service Level Schedule, or to remediate a Security Incident or a critical or high-severity security vulnerability.

2.5 **"Major Change"** means a Change that is a major version release, that adds, removes or materially alters any functionality described in the Documentation, or that alters a data field, format, unit of measure or validation rule in any interface between the Software and a Licensee system.

2.6 **"Minor Change"** means any Change that is not a Major Change or an Emergency Change, including bug fixes, patches, minor maintenance releases and infrastructure changes that do not affect functionality available to Authorized Users.

2.7 **"Nonconformance"** means any failure of the Software, a Change or a Party's processes to meet the requirements of this Quality Agreement, the Documentation or the applicable specification.

2.8 **"Quality Contact"** means the individual each Party designates under Section 4.1.

2.9 **"Quality Manual"** means the written manual describing Licensor's quality management system that Licensor maintains under Section 3.2.

2.10 **"Regression Test Suite"** means the set of automated and manual test cases that Licensor maintains to confirm that previously released functionality of the Software continues to operate as specified after a Change.

2.11 **"Release Package"** means the documentation that Licensor prepares for each release of an Update under Section 6.4.

2.12 **"Validation"** means the documented process of establishing that the Software, as configured for Licensee, consistently performs in accordance with the Documentation and the applicable specifications, as described in Section 5.

## 3. QUALITY MANAGEMENT SYSTEM

3.1 **Maintenance of the System.** Throughout the Term, Licensor shall establish, document, implement and maintain a quality management system covering the design, development, testing, release, deployment, hosting, support and maintenance of the Software. Licensor's quality management system shall be consistent with recognized industry practice for providers of cloud-hosted business software, such as ISO 9001 or ISO/IEC 25010 principles, and with Licensor's information security program under Section 7.3 of the License Agreement.

3.2 **Quality Manual.** Licensor shall maintain a Quality Manual that describes, at a minimum:

(a) Licensor's quality policy and quality objectives;

(b) the organizational structure and responsibilities for quality within Licensor;

(c) Licensor's software development lifecycle, including requirements management, design review, code review and source control;

(d) Licensor's testing, Validation and release procedures;

(e) Licensor's change control, configuration management and deployment procedures;

(f) Licensor's procedures for defect tracking, root cause analysis and CAPA; and

(g) Licensor's document control and record retention procedures.

Licensor shall make the table of contents of the Quality Manual, and on request the relevant sections, available to Licensee for review, subject to Section 8 of the License Agreement.

3.3 **Management Review.** Licensor's senior management shall review the effectiveness of its quality management system at least once in each calendar year. Upon Licensee's request, Licensor shall provide a written summary of the conclusions of the most recent management review insofar as they relate to the Software.

3.4 **Material Changes to the System.** Licensor shall notify Licensee in writing at least thirty (30) days before implementing any change to its quality management system that would materially reduce the controls described in this Quality Agreement. No such change relieves Licensor of its obligations under this Quality Agreement.

## 4. QUALITY CONTACTS AND GOVERNANCE

4.1 **Quality Contacts.** Each Party shall designate a Quality Contact with responsibility for coordinating that Party's performance under this Quality Agreement. The initial Quality Contacts are identified in Schedule 1. Each Party may change its Quality Contact by written notice to the other Party.

4.2 **Licensor Quality Function.** Licensor shall maintain a quality assurance function that is organizationally independent of the personnel who write the code for a given Change, and that has authority to approve or reject the release of any Update to the production instance.

4.3 **Quarterly Quality Reviews.** The Quality Contacts shall meet, in person or by videoconference, at least once each calendar quarter to review:

(a) Changes deployed during the preceding quarter and Changes planned for the following quarter;

(b) open Nonconformances and the status of any CAPA;

(c) the results of any audits conducted under Section 11; and

(d) any proposed amendments to this Quality Agreement or its Schedules.

Licensor shall circulate a written agenda at least five (5) business days before each review and written minutes within ten (10) business days after it.

4.4 **Escalation.** If the Quality Contacts cannot resolve a quality matter within fifteen (15) business days after it is raised in writing, either Party may refer the matter for resolution under Section 16.3 of the License Agreement.

## 5. VALIDATION

5.1 **Initial Validation.** Before Licensee begins production use of the Software at any Facility, Licensor shall perform, and document the results of, Validation of the Software as configured for that Facility. Initial Validation shall include:

(a) installation qualification, confirming that the production instance has been provisioned and configured in accordance with the configuration specification approved under the applicable Statement of Work;

(b) operational qualification, confirming that each module of the Software performs in accordance with the Documentation in the non-production test instance; and

(c) performance qualification, confirming that the Software performs in accordance with the Documentation under representative operating conditions at that Facility, including representative volumes of production records, linen tracking events and route stops.

5.2 **Validation Plan.** For each Facility, Licensor shall prepare a written Validation plan identifying the test protocols, acceptance criteria, responsibilities and schedule for initial Validation. Licensor shall deliver each Validation plan to Licensee at least ten (10) business days before Validation testing begins. Licensee may provide written comments within five (5) business days after delivery, and Licensor shall consider those comments in good faith.

5.3 **Validation Report.** Within ten (10) business days after completing initial Validation for a Facility, Licensor shall deliver to Licensee a Validation report that summarizes the tests performed, records the results against the acceptance criteria and identifies any deviations and their disposition. Initial Validation of the Software at a Facility does not replace, and is without prejudice to, the acceptance procedures in the applicable Statement of Work or in Section 3.5 of the License Agreement.

5.4 **Revalidation.** Licensor shall perform revalidation, to the extent appropriate to the risk of the Change, in connection with each Major Change, and in connection with any change to the hosting environment that affects the infrastructure on which the production instance runs. Licensor shall document the scope of revalidation in the Change Record.

5.5 **Licensee Participation.** Licensee may observe any Validation testing and may perform its own user acceptance testing in the non-production test instance. Licensee shall make reasonably available the Authorized Users, sample data and Facility equipment that Licensor reasonably requires for performance qualification.

## 6. RELEASE TESTING

6.1 **Testing Environments.** Licensor shall maintain development, testing and staging environments that are logically segregated from the production instance. Licensor shall not use Licensee Data in any development environment. Licensor shall use Licensee Data in testing or staging environments only to the extent necessary to reproduce a reported defect, and only in accordance with Section 7 of the License Agreement.

6.2 **Required Testing.** Before releasing any Update to the production instance, Licensor shall complete, at a minimum, the following testing, as applicable to the nature of the Update:

(a) unit testing and peer code review of all changed code;

(b) execution of the Regression Test Suite, with all critical test cases passing;

(c) functional testing of new or modified functionality against its written specification;

(d) integration testing of each interface between the Software and any Licensee system that the Update affects;

(e) security testing, including static code analysis and dependency vulnerability scanning; and

(f) performance testing for any Update that may affect response times or throughput.

The minimum testing required for each category of Change is set out in Schedule 2.

6.3 **Release Criteria.** Licensor shall not release an Update to the production instance if any test case classified by Licensor as critical has failed, or if the Update contains any known defect that would be classified as Severity 1 or Severity 2 under the Service Level Schedule. Licensor's quality assurance function shall approve each release in writing before deployment.

6.4 **Release Package.** For each Update, Licensor shall prepare a Release Package containing:

(a) release notes describing the Changes included in the Update and any changes to functionality, interfaces or the Documentation;

(b) a summary of the testing performed and its results;

(c) a list of known defects that remain open, with their severity classification and planned resolution; and

(d) the rollback plan for the Update.

Licensor shall make the release notes available to Licensee before deployment, in accordance with the notice periods in Section 7. Licensor shall make the remainder of the Release Package available to Licensee on request.

6.5 **Test Instance Availability.** For each Major Change, Licensor shall deploy the Update to Licensee's non-production test instance at least fifteen (15) business days before its scheduled deployment to the production instance, so that Licensee may perform its own testing.

## 7. CHANGE CONTROL

7.1 **General.** Licensor shall make Changes to the production instance only in accordance with this Section 7. Licensor shall classify each Change as a Major Change, a Minor Change or an Emergency Change, and shall record the classification in the Change Record.

7.2 **Major Changes.** For each Major Change, Licensor shall:

(a) give Licensee written notice of the Major Change, together with release notes describing material changes to functionality, at least thirty (30) days before its deployment to the production instance;

(b) assess the impact of the Major Change on Licensee's configuration, interfaces and processes, and include that assessment with the notice;

(c) make the Major Change available in the non-production test instance in accordance with Section 6.5; and

(d) consider in good faith any written concerns that Licensee raises before deployment, including any request to reschedule deployment to avoid a peak operating period at one or more Facilities.

7.3 **Minor Changes.** Licensor may deploy Minor Changes in the ordinary course, provided that Licensor has completed the testing required under Section 6 and Schedule 2, and that Licensor makes release notes available to Licensee no later than the date of deployment.

7.4 **Emergency Changes.** Licensor may deploy an Emergency Change without the advance notice required for a Major Change. Licensor shall:

(a) notify Licensee's Quality Contact and the support contacts designated under the Service Level Schedule as soon as practicable, and in any event before or promptly after deployment;

(b) perform the testing that is reasonably practicable in the circumstances before deployment, and complete any remaining testing required under Section 6 within five (5) business days after deployment; and

(c) document the Emergency Change, the reason it was required and the testing performed in the Change Record.

7.5 **Scheduling.** Licensor shall deploy Changes that require the Software to be unavailable only during the maintenance windows defined in the Service Level Schedule and on the notice required by Section 5.5 of the License Agreement. This Section 7.5 does not apply to Emergency Changes where waiting for a maintenance window would extend a Severity 1 or Severity 2 issue.

7.6 **Change Records.** Licensor shall maintain a Change Record for each Change that identifies, at a minimum:

(a) a unique change identifier;

(b) a description of the Change and its classification;

(c) the reason for the Change and any related defect or request;

(d) the testing and, where applicable, revalidation performed and its results;

(e) the individuals who requested, approved and deployed the Change;

(f) the date and time of deployment; and

(g) whether the Change was rolled back and, if so, why.

7.7 **Licensee-Requested Changes.** Licensee may request Changes to the configuration of its instances or enhancements to the Software. Licensor shall process configuration Changes requested by Licensee in accordance with this Section 7. Any request that requires Professional Services shall be addressed through a Statement of Work or a change order under Section 3.6 of the License Agreement.

7.8 **Configuration Management.** Licensor shall maintain a configuration baseline for Licensee's production instance and shall update it following each Change. Licensor shall provide a copy of the current configuration baseline to Licensee on request.

## 8. DEPLOYMENT AND ROLLBACK

8.1 **Deployment Verification.** Following deployment of each Update to the production instance, Licensor shall perform post-deployment verification testing to confirm that the Software is available and that core functions of each module operate correctly. Licensor shall record the results of verification testing in the Change Record.

8.2 **Rollback.** If post-deployment verification fails, or if an Update causes an issue classified as Severity 1 or Severity 2 under the Service Level Schedule that Licensor cannot promptly correct, Licensor shall roll back the Update in accordance with the rollback plan in the Release Package and restore the production instance to its prior state. Licensor shall notify Licensee's Quality Contact of each rollback within one (1) business day.

8.3 **Data Integrity.** Licensor shall design each deployment and each rollback so as to preserve the integrity and completeness of the Licensee Data. If a deployment or rollback results in loss or corruption of Licensee Data, Licensor shall restore the affected data from the most recent available backup maintained under Section 7.6 of the License Agreement and shall notify Licensee of the scope of any data that could not be restored.

## 9. DEFECT MANAGEMENT

9.1 **Defect Tracking.** Licensor shall record each defect in the Software reported by Licensee or identified by Licensor in a defect tracking system. Each record shall include a description of the defect, its severity classification under the Service Level Schedule, the affected modules and Facilities, and its status.

9.2 **Severity Classification.** Defects shall be classified, responded to and resolved in accordance with the Service Level Schedule. Nothing in this Quality Agreement alters the severity definitions, response times, resolution times or service credits in the Service Level Schedule.

9.3 **Defect Reporting.** Licensor shall provide Licensee with access, through Licensor's web-based support portal, to the status of each defect that Licensee has reported. Licensor shall provide a monthly report of all open defects affecting Licensee's production instance, organized by severity.

9.4 **Verification of Fixes.** Licensor shall verify each fix for a defect classified as Severity 1 or Severity 2 under the Service Level Schedule by testing that confirms the defect is resolved and that the fix has not introduced regressions, before closing the defect record.

## 10. DOCUMENTATION AND RECORDS

10.1 **Documentation.** Licensor shall update the Documentation to reflect each Major Change no later than the date of its deployment to the production instance, and to reflect each Minor Change that affects functionality available to Authorized Users within thirty (30) days after its deployment.

10.2 **Document Control.** Licensor shall maintain version control over the Quality Manual, the Validation plans and reports, the Release Packages, the Change Records, the Regression Test Suite and the configuration baseline, so that the version in effect at any date can be identified.

10.3 **Record Retention.** Licensor shall retain the records described in Section 10.2 for the Term and for at least three (3) years thereafter, or for any longer period required by applicable law. At the end of the retention period, Licensor shall dispose of records that contain Licensee Data in accordance with Section 7.8 of the License Agreement.

10.4 **Access to Records.** Upon reasonable request, Licensor shall provide Licensee with copies of the records described in Section 10.2 that relate to Licensee's instances, subject to Section 8 of the License Agreement. Licensor need not disclose its source code or information relating to its other licensees.

## 11. AUDITS

11.1 **Licensee Quality Audits.** Not more than once in any twelve (12) month period, and on not less than thirty (30) days' written notice, Licensee or an independent auditor bound by confidentiality obligations at least as protective as those in Section 8 of the License Agreement may audit Licensor's compliance with this Quality Agreement. Audits shall be conducted during Licensor's normal business hours, shall not exceed two (2) business days, and shall be conducted in a manner that does not unreasonably interfere with Licensor's operations. Audits may be conducted remotely by document review and videoconference where the Parties agree.

11.2 **For-Cause Audits.** In addition to the audit right in Section 11.1, Licensee may conduct an audit on not less than ten (10) business days' written notice following (a) a Severity 1 issue under the Service Level Schedule caused by a Change, or (b) a Security Incident.

11.3 **Audit Findings.** Licensee shall provide Licensor with a written summary of any audit findings within fifteen (15) business days after completing the audit. Licensor shall respond in writing within fifteen (15) business days after receipt, and shall address any finding of Nonconformance through a CAPA under Section 12.

11.4 **Costs.** Each Party shall bear its own costs of any audit under this Section 11.

11.5 **Independent Reports.** Licensor's SOC 2 Type II report, or equivalent independent audit report provided under Section 7.4 of the License Agreement, may be used to satisfy any audit request to the extent it addresses the matters within the scope of that request.

## 12. CORRECTIVE AND PREVENTIVE ACTION

12.1 **Triggers.** Licensor shall initiate a CAPA following:

(a) any audit finding of Nonconformance under Section 11;

(b) any rollback of an Update under Section 8.2;

(c) any Severity 1 issue under the Service Level Schedule; and

(d) any recurring defect or pattern of defects that Licensee's Quality Contact reasonably identifies in writing.

12.2 **Content.** Each CAPA shall identify the Nonconformance, its root cause, the corrective actions to address it, the preventive actions to reduce the likelihood of recurrence, the responsible personnel and the target completion dates.

12.3 **Timing.** Licensor shall deliver each CAPA to Licensee within fifteen (15) business days after the triggering event or, for a CAPA arising from a Severity 1 issue, within ten (10) business days after the issue is resolved. Licensor shall report on progress at each quarterly quality review until the CAPA is closed.

12.4 **Effectiveness Check.** Licensor shall verify the effectiveness of each CAPA after its implementation and shall record the result before closing it.

## 13. SUBCONTRACTORS AND HOSTING PROVIDER

13.1 **Flow-Down.** Licensor shall require each subcontractor that performs development, testing, release, hosting or support activities for the Software to comply with quality requirements consistent with this Quality Agreement, to the extent applicable to its activities. Licensor remains responsible for the performance of each subcontractor in accordance with Section 15.4 of the License Agreement.

13.2 **Hosting Provider.** Licensor shall monitor the performance of its third-party hosting provider, shall review the hosting provider's independent audit reports at least annually, and shall address in its change control procedures any change by the hosting provider that affects the infrastructure on which the production instance runs.

## 14. TRAINING

14.1 **Licensor Personnel.** Licensor shall ensure that its personnel who perform development, testing, release, deployment or support activities for the Software are trained in the procedures of the Quality Manual relevant to their roles before performing those activities, and receive refresher training at least annually. Licensor shall maintain records of that training.

14.2 **Licensee Personnel.** Licensee shall ensure that its Authorized Users who hold administrator roles in the Software are trained in the use of those roles and in the configuration change procedures set out in the Documentation.

## 15. LICENSEE RESPONSIBILITIES

15.1 **Cooperation.** Licensee shall cooperate with Licensor as reasonably required for Licensor to perform its obligations under this Quality Agreement, including by participating in quarterly quality reviews and by responding to Validation plans and Major Change notices within the periods stated in this Quality Agreement.

15.2 **Reporting.** Licensee shall report defects to Licensor through the channels described in the Service Level Schedule and shall provide reasonable information to enable Licensor to reproduce them.

15.3 **Licensee Systems.** Licensee is responsible for the quality, maintenance and change control of its own equipment, networks and third-party systems described in Section 4.3 of the License Agreement. Licensee shall notify Licensor in advance of any planned change to those systems that Licensee reasonably expects to affect the operation of the Software or of an interface with it.

15.4 **Licensee Configuration Changes.** Where the Software permits Licensee's administrators to change configuration settings directly, Licensee shall maintain a record of each change that identifies the Authorized User who made it, the date and the reason.

## 16. TERM

16.1 **Duration.** This Quality Agreement takes effect on the Quality Agreement Effective Date and continues for the Term of the License Agreement. It terminates automatically upon the expiration or termination of the License Agreement.

16.2 **Transition Period.** If Licensor continues to provide access to the Software during a transition period under Section 14.3 of the License Agreement, this Quality Agreement continues to apply to the Software during that period.

16.3 **Survival.** Sections 10.3 and 10.4 survive expiration or termination of this Quality Agreement for the retention period stated in Section 10.3.

## 17. GENERAL

17.1 **Governing Law and Disputes.** Sections 16.1 through 16.5 of the License Agreement apply to this Quality Agreement as if set out in full in it.

17.2 **Notices.** Notices under this Quality Agreement shall be given in accordance with Section 17.1 of the License Agreement. Operational communications under Sections 4, 7, 8 and 9 may also be given by email to the Quality Contacts or through Licensor's web-based support portal.

17.3 **Amendment and Waiver.** This Quality Agreement may be amended or waived only in accordance with Section 17.6 of the License Agreement. The Quality Contacts may update Schedule 1 by exchange of written notices without formal amendment.

17.4 **Confidentiality.** The Quality Manual, Validation plans and reports, Release Packages, Change Records, audit findings and CAPAs are Confidential Information of the Party that prepared them under Section 8 of the License Agreement.

17.5 **Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, and signatures delivered by PDF, DocuSign or other electronic means are deemed original signatures, in each case in accordance with Section 17.14 of the License Agreement.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Effective Date.

**VAMUX SOFTWARE, INC.**

By: ______________________________
Name: Dana K. Whitcombe
Title: Chief Executive Officer

**RILESK LINEN SERVICES, INC.**

By: ______________________________
Name: Marcus J. Ilverson
Title: President

---

## SCHEDULE 1

### QUALITY CONTACTS

| Party | Role | Name | Title | Email |
|---|---|---|---|---|
| Licensor | Quality Contact | Priya N. Okafor | Director, Quality Assurance | quality@vamuxsoftware.com |
| Licensor | Alternate | Gregory T. Hallam | Release Manager | releases@vamuxsoftware.com |
| Licensee | Quality Contact | Elena M. Kurowski | Director, Plant Systems | plantsystems@rilesklinen.com |
| Licensee | Alternate | Darnell S. Pryce | IT Operations Manager | itops@rilesklinen.com |

---

## SCHEDULE 2

### MINIMUM TESTING BY CHANGE CATEGORY

| Testing Activity | Major Change | Minor Change | Emergency Change |
|---|---|---|---|
| Unit testing and peer code review | Required | Required | Required before deployment |
| Full Regression Test Suite | Required | Required (critical test cases at minimum) | Critical test cases before deployment; full suite within five (5) business days after deployment |
| Functional testing against specification | Required | Required for changed functionality | Required for changed functionality, to the extent practicable |
| Interface integration testing | Required for each affected interface | Required for each affected interface | Required for each affected interface, to the extent practicable |
| Static code analysis and dependency scanning | Required | Required | Required before deployment |
| Performance testing | Required | Required where response times or throughput may be affected | As practicable |
| Revalidation | Risk-based, documented in Change Record | Not required unless hosting infrastructure is affected | Not required unless hosting infrastructure is affected |
| Deployment to non-production test instance before production | At least fifteen (15) business days in advance | Before production deployment | As practicable |
| Post-deployment verification | Required | Required | Required |
| Quality assurance release approval | Written approval required | Written approval required | Written approval required, which may be given after deployment where delay would extend a Severity 1 or Severity 2 issue |

---

## SCHEDULE 3

### RELEASE PACKAGE CHECKLIST

1. Update version number and release date.
2. Classification of each included Change (Major, Minor or Emergency).
3. Release notes describing Changes to functionality, interfaces and Documentation.
4. Summary of testing performed and results, by testing activity listed in Schedule 2.
5. Open known defects, with severity classification under the Service Level Schedule and planned resolution.
6. Rollback plan, including the estimated rollback duration and the data integrity checks to be performed.
7. Written release approval from Licensor's quality assurance function.
8. Reference to each related Change Record.