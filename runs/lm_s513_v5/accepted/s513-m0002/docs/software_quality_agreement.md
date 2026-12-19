# SOFTWARE QUALITY AGREEMENT

This Software Quality Agreement (this "**Quality Agreement**") is entered into as of March 1, 2024 (the "**QA Effective Date**") by and between **Glorond Controls, Inc.**, a Delaware corporation with its principal place of business at 4100 Meridian Park Drive, Suite 300, Wilmington, Delaware 19803 ("**Licensor**" or "**Glorond**"), and **Draigair Thermal Services, LLC**, a Delaware limited liability company with its principal place of business at 1850 Cascade Commerce Way, Reston, Virginia 20190 ("**Licensee**" or "**Draigair**"). Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## RECITALS

A. The Parties have entered into a Software License Agreement dated March 1, 2024 (as amended from time to time, the "**Agreement**"). Under the Agreement, Licensor licenses the cooling-control software platform known as "ThermaGrid Orchestrator" to Licensee for use at the Licensed Sites.

B. The Licensed Software directs the operation of liquid-cooling and air-cooling infrastructure supporting live data center operations. The Parties therefore wish to set out their responsibilities for the quality of the Licensed Software. These cover software development and testing, release management, validation, change control, configuration management and the classification and handling of Defects.

C. Section 7.7 of the Agreement provides that the Parties shall comply with this Quality Agreement in connection with the testing, release, validation and change control of the Licensed Software and the handling of Defects.

NOW, THEREFORE, the Parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Definitions.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement. In this Quality Agreement:

"**CAPA**" means a corrective and preventive action. A CAPA addresses the root cause of a Defect or quality nonconformity and prevents its recurrence.

"**Change**" means any modification to the Licensed Software, its build environment, its release process or its configuration at a Licensed Site. This includes any Update, Upgrade, hotfix, firmware release, configuration change or change to a Third-Party Component.

"**Change Request**" means a written request for a Change submitted under Section 7.

"**Emergency Change**" means a Change that is required to implement a workaround or correction for a Severity 1 Defect, or to remediate a critical security vulnerability, and that cannot wait for the standard change process in Section 7.3.

"**Hotfix**" means a targeted correction to the Licensed Software, released outside the scheduled release cycle, that addresses one or more specific Defects or vulnerabilities.

"**Known Defects List**" means the list maintained by Licensor under Section 4.6.

"**Quality Manager**" means the individual designated by a Party under Section 2.3.

"**Quality Review**" means a review meeting held under Section 10.3.

"**Release**" means any Update, Upgrade or Hotfix that Licensor makes available for installation at a Licensed Site.

"**Release Notes**" means the written notes accompanying a Release described in Section 6.3.

"**Root Cause Analysis**" or "**RCA**" means a structured investigation that identifies the underlying cause of a Defect or nonconformity and the contributing factors.

"**Validation Environment**" means the non-production staging instance of the Licensed Software installed by Licensee under Section 2.4 of Statement of Work No. 1, or any other non-production environment agreed by the Parties for validation testing.

**1.2 Interpretation.** Section 1.2 of the Agreement applies to this Quality Agreement as if set out in full. References in this Quality Agreement to Sections and Annexes are to sections of and annexes to this Quality Agreement unless they refer expressly to the Agreement or another document.

## 2. QUALITY RESPONSIBILITIES

**2.1 Licensor Quality Management System.** Licensor shall maintain a documented quality management system for the design, development, testing, release and support of the Licensed Software. The system shall be certified to ISO 9001, or Licensor shall maintain a system substantially equivalent to it. It shall include documented procedures for:

(a) requirements management and design review;

(b) secure software development, consistent with Annex 2 to the Data Processing Addendum;

(c) verification and regression testing;

(d) release management and build integrity;

(e) Defect management, RCA and CAPA;

(f) configuration management and version control; and

(g) control of quality records.

**2.2 Licensee Quality Responsibilities.** Licensee shall:

(a) validate Releases in the Validation Environment before installation in production, in accordance with Section 8;

(b) maintain the hosting environment and the Cooling Infrastructure at each Licensed Site in accordance with Section 3.2 of the Agreement and Section 5.1 of Statement of Work No. 1;

(c) report Defects promptly and with the information described in Section 4.1; and

(d) control configuration changes made by its personnel at the Licensed Sites in accordance with Section 9.

**2.3 Quality Managers.** Within ten (10) Business Days after the QA Effective Date, each Party shall designate a Quality Manager. The Quality Manager is responsible for that Party's performance under this Quality Agreement and is the primary contact for quality matters. A Party may replace its Quality Manager on written notice to the other Party.

**2.4 Responsibility Matrix.** Annex 1 allocates the principal quality activities between the Parties. Where Annex 1 and the body of this Quality Agreement differ, the body of this Quality Agreement applies.

## 3. DEFECT CLASSIFICATION

**3.1 Severity 1 Defect.** "**Severity 1 Defect**" means a Defect as a result of which the Licensed Software is simultaneously unavailable across all Licensed Sites, such that it cannot monitor thermal conditions or issue Control Outputs to the cooling infrastructure at any Licensed Site.

**3.2 Severity 2 Defect.** "**Severity 2 Defect**" means a Defect that materially degrades a material function of the Licensed Software at one or more Licensed Sites, but that does not constitute a Severity 1 Defect. Examples include the loss of redundancy between server components or edge controllers, the failure of alarm generation or alarm routing, the failure of trend logging or reporting, and the failure of optimization routines.

**3.3 Severity 3 Defect.** "**Severity 3 Defect**" means any Defect that is not a Severity 1 Defect or a Severity 2 Defect. Examples include cosmetic errors, documentation errors and minor functional issues for which a reasonable workaround exists.

**3.4 Classification Procedure.** On receipt of a Defect report under Section 7.2 of the Agreement, Licensor's support center shall assign a severity level under this Section 3. In doing so, it shall take into account:

(a) Licensee's description of the Defect;

(b) the Licensed Sites and components affected;

(c) the operational impact on the cooling infrastructure; and

(d) any diagnostic data then available, including event logs and alarm histories.

Licensor shall record the classification, and the reasons for it, in the support ticket. It shall notify Licensee of the classification at the time of initial response.

**3.5 Reclassification.** The severity of a Defect may change as more information becomes available or as its operational impact changes. Either Party may propose reclassification. Licensor shall record each reclassification, the time it was made and the reasons for it in the support ticket. Where Licensee disagrees with a classification, the Quality Managers shall confer promptly and in good faith. Disagreements that the Quality Managers do not resolve within two (2) Business Days shall be referred to the next Quality Review or, if Licensee so requests, escalated under Section 15.2 of the Agreement. Until the disagreement is resolved, Licensor shall continue to work on the Defect.

**3.6 Security Vulnerabilities.** A security vulnerability in the Licensed Software is a Defect. Licensor shall also rate each vulnerability using the Common Vulnerability Scoring System (CVSS) version then current. Vulnerabilities rated critical or high shall be remediated within the periods set out in Annex 2 to the Data Processing Addendum, whatever their severity level under this Section 3.

## 4. DEFECT HANDLING AND CORRECTIVE ACTION

**4.1 Defect Reports.** Licensee shall report Defects in accordance with Section 7.2 of the Agreement. Each report shall include, to the extent then known:

(a) the Licensed Site and the components affected;

(b) the version of the Licensed Software installed;

(c) a description of the symptoms, including any alarms, error messages and the time of first observation;

(d) the steps taken to reproduce the Defect; and

(e) the operational impact, including whether manual or local control of the cooling infrastructure has been engaged.

**4.2 Diagnostic Data.** Licensee shall provide event logs, trend logs and configuration exports reasonably requested by Licensor for diagnosis, through the secure remote access connections described in Section 6.5 of the Agreement or by secure file transfer. Licensor shall handle that data in accordance with Section 9 of the Agreement and the Data Processing Addendum.

**4.3 Response and Resolution.** Licensor shall respond to and resolve Defects in accordance with Section 7.3 of the Agreement, based on the severity level assigned under Section 3.

**4.4 Root Cause Analysis.** Licensor shall perform an RCA for:

(a) each Severity 1 Defect;

(b) each Severity 2 Defect that recurs at the same Licensed Site within ninety (90) days; and

(c) any other Defect that the Quality Managers agree warrants an RCA.

Licensor shall deliver a written RCA report within fifteen (15) Business Days after implementing a workaround or correction. The report shall describe the Defect, the timeline of events, the root cause, the contributing factors, the Licensed Sites and versions affected, and the corrective and preventive actions proposed.

**4.5 CAPA.** Licensor shall implement each CAPA identified in an RCA report in accordance with a schedule agreed by the Quality Managers. Licensor shall track each CAPA to closure and report its status at each Quality Review. Where a CAPA requires a Change at a Licensed Site, the Change shall be made under Section 7.

**4.6 Known Defects List.** Licensor shall maintain a list of all open Defects reported by Licensee and all Defects disclosed in Release Notes that affect any version of the Licensed Software installed at a Licensed Site. For each Defect, the list shall show its severity level, the affected versions, any available workaround and the target Release for correction. Licensor shall make the list available to Licensee through its online support portal and update it at least weekly.

**4.7 Defects in Third-Party Components.** Where a Defect is caused by a Third-Party Component, Licensor shall remain responsible for its diagnosis and correction under this Section 4. Licensor shall pursue correction with the supplier of the Third-Party Component and keep Licensee informed of progress.

## 5. SOFTWARE DEVELOPMENT AND TESTING

**5.1 Requirements and Design.** Licensor shall document the functional and safety-related requirements of each Upgrade before development begins. Licensor shall conduct design reviews for each change affecting control loops, failover logic, alarm generation or Control Output limits. Personnel independent of the developer of the change shall participate in those reviews.

**5.2 Verification Testing.** Before each Release, Licensor shall perform verification testing that covers at least:

(a) unit and integration testing of changed components;

(b) full regression testing of control sequences, alarm functions, failover functions and integration adapters;

(c) testing of Control Output limits and fail-safe behavior, including behavior on loss of sensor input and loss of communications;

(d) performance and load testing representative of the scale of the Licensed Sites; and

(e) security testing in accordance with Annex 2 to the Data Processing Addendum.

**5.3 Reference Test Environment.** Licensor shall maintain a reference test environment that includes hardware-in-the-loop simulation of the cooling architectures described in Section 2.1 of Statement of Work No. 1. Licensor shall use that environment for verification testing of each Release that affects control sequences or integration adapters relevant to those architectures.

**5.4 Test Records.** Licensor shall retain test plans, test cases, test results and records of test failures and their disposition for each Release, in accordance with Section 10.1. Licensor shall provide a summary of verification testing with each Release under Section 6.3.

**5.5 Exit Criteria.** Licensor shall not make a Release available to Licensee unless:

(a) all planned verification testing has been completed;

(b) no known Severity 1 Defect or Severity 2 Defect introduced by the Release remains open; and

(c) any open Severity 3 Defect introduced by the Release has been disclosed in the Release Notes.

## 6. RELEASE MANAGEMENT

**6.1 Release Cycle.** Licensor shall publish a release calendar at least twice in each calendar year. The calendar shall show the planned dates of Updates and Upgrades for the following twelve (12) months. Licensor shall give Licensee at least thirty (30) days' notice of any material change to the calendar.

**6.2 Build Integrity.** Each Release shall be built from version-controlled source code in a controlled build environment. Each Release shall be digitally signed by Licensor. Licensor shall provide checksums and signing certificates so that Licensee can verify the integrity of each Release before installation.

**6.3 Release Notes.** Each Release shall be accompanied by Release Notes that describe:

(a) the version identifier and release date;

(b) new features and functional changes;

(c) Defects corrected, by reference to the Known Defects List;

(d) known Defects and limitations in the Release;

(e) changes to Third-Party Components, including a current software bill of materials;

(f) changes to minimum system requirements;

(g) installation, rollback and configuration migration instructions; and

(h) a summary of verification testing under Section 5.4.

**6.4 Hotfixes.** Licensor may issue a Hotfix to address a Severity 1 Defect, a Severity 2 Defect or a critical or high security vulnerability. A Hotfix shall be subject to verification testing proportionate to the scope of the change and to the risk to the cooling infrastructure. Licensor shall incorporate each Hotfix into the next scheduled Update.

**6.5 Installation.** Unless a Statement of Work provides otherwise, Licensee shall decide when to install each Release at each Licensed Site, subject to Section 7.5(d) of the Agreement. Licensor shall support installation in accordance with the Support Services. Licensor shall make no Release available for automatic installation at any Licensed Site.

**6.6 Rollback.** Each Release shall include a tested rollback procedure that restores the previously installed version and its configuration. If a Release causes a Defect at a Licensed Site, Licensor shall assist Licensee in rolling back to the previous version on request.

## 7. CHANGE CONTROL

**7.1 Scope.** This Section 7 applies to all Changes to the Licensed Software at a Licensed Site made by or on behalf of either Party, other than changes by Licensee's Authorized Users to setpoints within the limits configured for that Licensed Site.

**7.2 Change Requests.** Each Change Request shall describe:

(a) the Change proposed and the reason for it;

(b) the Licensed Sites and components affected;

(c) the risk assessment, including the potential impact on automated cooling control;

(d) the testing to be performed before and after the Change;

(e) the implementation plan and rollback procedure; and

(f) the personnel of each Party required.

**7.3 Approval.** Licensee shall approve or reject each Change Request within five (5) Business Days after receipt, or within any longer period reasonably needed to obtain the Site Operator's approval. No Change shall be implemented at a Licensed Site without Licensee's written approval and, where required, the Site Operator's approval and an approved method of procedure.

**7.4 Emergency Changes.** Licensor may implement an Emergency Change with the verbal or email approval of Licensee's on-site representative or designated support contact. Licensor shall submit a retrospective Change Request within two (2) Business Days after implementing the Emergency Change.

**7.5 Change Records.** Licensor shall maintain a change log for each Licensed Site. The log shall record each Change, the approval obtained, the date of implementation, the personnel involved and the results of post-implementation testing. Licensor shall make the change log available to Licensee on request.

**7.6 Relationship to Change Orders.** A Change Request under this Section 7 does not alter the scope of services under any Statement of Work or the Fees. Any such alteration requires a change order or amendment under Section 4.3 of the Agreement.

## 8. VALIDATION

**8.1 Validation Testing.** Before installing a Release in production at a Licensed Site, Licensee shall perform validation testing of the Release in the Validation Environment. That testing shall cover the sequences of operation and integration adapters used at that Licensed Site. Licensor shall provide reasonable technical guidance on validation testing as part of the Support Services.

**8.2 Validation Protocols.** Licensor shall provide Licensee with a standard validation protocol for each Upgrade at least fifteen (15) Business Days before its general availability. Licensee may adapt the protocol to the configuration of each Licensed Site.

**8.3 Validation Failures.** If a Release fails validation testing, Licensee shall report the failure as a Defect under Section 4.1. Licensee is not required to install a Release in production until the failure has been corrected or a workaround acceptable to Licensee, acting reasonably, has been provided.

**8.4 Post-Installation Verification.** After installing a Release at a Licensed Site, Licensee shall perform post-installation verification in accordance with the Release Notes. That verification shall include confirmation of communication with all edge controllers, execution of control sequences, alarm generation and failover. Licensor shall provide remote support during post-installation verification on request.

**8.5 Relationship to Acceptance.** Validation testing under this Section 8 applies to Releases after acceptance. It does not replace the Site Acceptance Test under Section 7 of Statement of Work No. 1 or acceptance under Section 4.4 of the Agreement.

## 9. CONFIGURATION MANAGEMENT

**9.1 Baseline Configuration.** For each Licensed Site, Licensor shall maintain a baseline configuration record. The record shall reflect the as-built configuration delivered under Section 3.7 of Statement of Work No. 1 and the as-commissioned configuration recorded under the Side Letter on commissioning support dated March 1, 2024. Licensor shall update the record after each approved Change.

**9.2 Configuration Backups.** Licensor shall maintain current configuration backups of the Licensed Software at each Licensed Site in accordance with Section 5.2(e) of Statement of Work No. 1. Backups shall be taken at least weekly and before and after each Change. They shall be retained for at least twelve (12) months.

**9.3 Configuration Drift.** Licensor shall compare the running configuration at each Licensed Site with its baseline configuration record at least monthly. Licensor shall report any unapproved difference to Licensee's Quality Manager within two (2) Business Days after identifying it.

**9.4 Version Control.** Each Party shall install at each Licensed Site only versions of the Licensed Software that are supported under Section 7.6 of the Agreement. Licensor shall notify Licensee at least twelve (12) months before support for any installed version ends.

## 10. QUALITY RECORDS, METRICS AND REVIEWS

**10.1 Retention of Records.** Each Party shall retain the quality records it creates under this Quality Agreement during the Term and for three (3) years afterward. These records include test records, Release Notes, RCA reports, CAPA records, change logs, configuration records and support tickets.

**10.2 Quality Metrics.** Licensor shall report the quality metrics set out in Annex 2 to Licensee monthly. Each report shall present the metrics separately for each Licensed Site and in aggregate.

**10.3 Quality Reviews.** The Quality Managers, together with such other personnel as each Party considers appropriate, shall meet quarterly, in person or by video conference. At each Quality Review the Parties shall review:

(a) the quality metrics for the preceding quarter;

(b) Severity 1 Defects and Severity 2 Defects reported during the quarter, and their RCA reports;

(c) the status of open CAPAs;

(d) the release calendar and Releases installed or pending at each Licensed Site;

(e) open disagreements on Defect classification referred under Section 3.5; and

(f) any proposed improvements to the processes under this Quality Agreement.

Licensor's Quality Manager shall circulate minutes within five (5) Business Days after each Quality Review.

**10.4 Annual Review.** The Parties shall review this Quality Agreement at least once a year at a Quality Review. Any changes agreed at that review shall be made by written amendment under Section 13.4.

## 11. AUDITS

**11.1 Quality Audits.** Licensee, or an independent auditor it appoints that is bound by confidentiality obligations, may audit Licensor's compliance with this Quality Agreement. Licensee shall give at least thirty (30) days' prior written notice. Audits may take place not more than once in any twelve (12) month period. Licensee may also audit within ninety (90) days after any Severity 1 Defect.

**11.2 Conduct of Audits.** Audits shall be conducted during Licensor's normal business hours and in a manner that does not unreasonably interfere with Licensor's operations. Licensee shall bear its own audit costs. Licensor shall give the auditor reasonable access to its quality records, procedures and personnel. Licensor need not disclose source code, information relating to other licensees, or Confidential Information of third parties.

**11.3 Certification Reports.** Licensor shall provide Licensee with a copy of its current ISO 9001 certificate, or equivalent evidence, on request. Licensee shall consider whether that evidence and the reports provided under Section 5.2 of the Data Processing Addendum are sufficient before conducting an audit. Their provision does not limit Licensee's rights under Section 11.1.

**11.4 Findings.** Licensor shall provide Licensee with a written remediation plan for any finding of non-compliance within thirty (30) days after receiving the audit findings. Licensor shall implement that plan in accordance with its terms.

## 12. TERM

**12.1 Duration.** This Quality Agreement takes effect on the QA Effective Date. It continues for the Term of the Agreement and any transition period under Section 12.7 of the Agreement.

**12.2 Survival.** Sections 10.1, 11 (for one (1) year after expiration or termination) and 13 survive the expiration or termination of this Quality Agreement.

## 13. GENERAL

**13.1 Relationship to the Agreement.** This Quality Agreement is entered into in connection with the Agreement and forms part of the contractual arrangements between the Parties for the Licensed Software. Except as set out in this Quality Agreement, the Agreement remains unchanged and in full force and effect.

**13.2 Confidentiality.** This Quality Agreement, the RCA reports, the quality metrics, the change logs and the configuration records are Confidential Information subject to Section 9 of the Agreement. Configuration records and change logs relating to a Licensed Site are Licensee's Confidential Information.

**13.3 Notices.** Notices under this Quality Agreement shall be given in accordance with Section 15.5 of the Agreement. Day-to-day communications between the Quality Managers, including Defect reports, Change Requests and approvals of Emergency Changes, may be given by email or through Licensor's online support portal.

**13.4 Amendment and Waiver.** This Quality Agreement may be amended or waived only in accordance with Section 15.9 of the Agreement.

**13.5 Governing Law and Jurisdiction.** This Quality Agreement is governed by the laws of the State of Delaware, without regard to its conflict-of-laws principles. Sections 15.2 and 15.3 of the Agreement apply to any dispute arising out of or relating to this Quality Agreement.

**13.6 Severability.** If any provision of this Quality Agreement is held invalid, illegal or unenforceable, the remaining provisions continue in full force and effect.

**13.7 Counterparts.** This Quality Agreement may be executed in counterparts and by electronic signature in accordance with Section 15.17 of the Agreement.

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the QA Effective Date.

**GLOROND CONTROLS, INC.**

By: ______________________________
Name: Theodora V. Marchetti
Title: Chief Executive Officer
Date: March 1, 2024

**DRAIGAIR THERMAL SERVICES, LLC**

By: ______________________________
Name: Callum R. Ashdown
Title: President and Chief Operating Officer
Date: March 1, 2024

---

## ANNEX 1 – RESPONSIBILITY MATRIX

R = responsible; A = approves; C = consulted; I = informed.

| Activity | Licensor | Licensee |
|---|---|---|
| Quality management system (Section 2.1) | R | I |
| Defect reporting (Section 4.1) | I | R |
| Defect classification (Section 3.4) | R | C |
| Root Cause Analysis and CAPA (Sections 4.4 and 4.5) | R | C |
| Known Defects List (Section 4.6) | R | I |
| Verification testing (Section 5.2) | R | I |
| Release Notes and build integrity (Sections 6.2 and 6.3) | R | I |
| Scheduling of Release installation (Section 6.5) | C | R/A |
| Change Requests (Section 7.2) | R | A |
| Emergency Changes (Section 7.4) | R | A |
| Validation testing (Section 8.1) | C | R |
| Post-installation verification (Section 8.4) | C | R |
| Baseline configuration and backups (Sections 9.1 and 9.2) | R | I |
| Configuration drift review (Section 9.3) | R | I |
| Quality metrics reporting (Section 10.2) | R | I |
| Quality Reviews (Section 10.3) | R | R |

## ANNEX 2 – QUALITY METRICS

| No. | Metric | Measurement |
|---|---|---|
| 1 | Defects reported | Number of Defects reported in the month, by severity level and Licensed Site |
| 2 | Initial response performance | Percentage of Defects for which the initial response time in Section 7.3 of the Agreement was met, by severity level |
| 3 | Workaround and resolution performance | Percentage of Defects for which the target workaround and target resolution times in Section 7.3 of the Agreement were met, by severity level |
| 4 | Open Defects | Number and age of open Defects on the Known Defects List, by severity level |
| 5 | Reclassifications | Number of Defects reclassified under Section 3.5, and the direction of each reclassification |
| 6 | RCA timeliness | Percentage of RCA reports delivered within the period in Section 4.4 |
| 7 | CAPA closure | Number of open CAPAs and number closed on schedule |
| 8 | Release quality | Number of Defects attributed to each Release within ninety (90) days after its general availability |
| 9 | Change success rate | Percentage of Changes at the Licensed Sites implemented without rollback |
| 10 | Configuration drift | Number of unapproved configuration differences identified under Section 9.3 |
| 11 | Vulnerability remediation | Number of critical and high vulnerabilities open, and the percentage remediated within the periods in Annex 2 to the Data Processing Addendum |