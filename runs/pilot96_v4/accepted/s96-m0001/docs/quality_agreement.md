# QUALITY AGREEMENT

This Quality Agreement (this "**Quality Agreement**") is entered into as of January 15, 2024 (the "**QA Effective Date**") by and between:

**Meinax Practice Software, Inc.**, a Texas corporation with its principal place of business at 4100 Congress Avenue, Suite 900, Austin, Texas 78701 ("**Licensor**"); and

**Gusux Dental Group, LLC**, a New York limited liability company with its principal place of business at 275 Madison Avenue, 14th Floor, New York, New York 10016 ("**Licensee**").

Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## RECITALS

A. Licensor and Licensee have entered into a Software License Agreement dated January 15, 2024 (the "**Agreement**"). Under the Agreement, Licensor provides Licensee with access to a cloud-based dental practice management and imaging platform, together with related Support Services and Professional Services.

B. Sections 7.2, 7.3, 7.5 and 8.7 of the Agreement provide that Licensor shall meet the availability commitment, scheduled-maintenance windows, service credits, recovery objectives and quality procedures set out in this Quality Agreement.

C. Licensee's clinics depend on the Platform for scheduling, charting, imaging and billing during patient care. The Parties are therefore entering into this Quality Agreement to set out the service quality standards, service levels, incident management, corrective action and quality review procedures that apply to the Platform and Support Services.

In consideration of the mutual covenants in this Quality Agreement and the Agreement, the Parties agree as follows.

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Agreement Definitions.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement.

1.2 **Additional Definitions.** In this Quality Agreement:

(a) "**Available**" means that Authorized Users can log in to the Platform's production environment and use the core functions of each licensed module, as described in the Documentation, from a Licensed Location with internet connectivity that meets the Documentation's requirements.

(b) "**Business Hours**" means 7:00 a.m. to 9:00 p.m. Eastern Time, Monday through Saturday, excluding New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and Christmas Day.

(c) "**Clinic Operating Hours**" means 7:00 a.m. to 9:00 p.m. Eastern Time, Monday through Saturday.

(d) "**Corrective and Preventive Action**" or "**CAPA**" means the actions Licensor takes to correct the cause of an Incident or non-conformity and to prevent its recurrence, as described in Section 8.

(e) "**Downtime**" means any period, measured in minutes, during which the Platform or any licensed module is not Available, other than Excluded Downtime.

(f) "**Emergency Maintenance**" means maintenance that Licensor must perform outside a Scheduled Maintenance Window to address an urgent security vulnerability or to prevent an imminent Severity 1 Incident.

(g) "**Excluded Downtime**" has the meaning given in Section 4.3.

(h) "**Incident**" means any failure of the Platform to perform materially in accordance with the Documentation, any interruption or degradation of Platform availability or performance, or any error or defect reported by Licensee or detected by Licensor.

(i) "**Monthly Availability Percentage**" means the percentage calculated under Section 4.2.

(j) "**Monthly License Fee**" means one-twelfth (1/12) of the Annual License Fee then in effect under the Order Form.

(k) "**Recovery Point Objective**" or "**RPO**" means the maximum period of data loss, measured back from the time of a disruptive event, that may result from restoring Licensee Data from backup.

(l) "**Recovery Time Objective**" or "**RTO**" means the maximum period, measured from the declaration of a disaster, within which Licensor shall restore the Platform to Available status.

(m) "**Resolution**" means that Licensor has corrected the Incident, or has delivered a workaround that restores the affected functionality without material loss of performance and that Licensee has accepted, acting reasonably. A workaround does not relieve Licensor of its obligation to deliver a permanent correction under Section 6.5.

(n) "**Response**" means that a qualified Licensor support engineer has acknowledged the Incident to Licensee's reporting contact, confirmed the Severity Level and begun active diagnosis.

(o) "**Scheduled Maintenance Window**" has the meaning given in Section 5.1.

(p) "**Service Credit**" means a credit against Fees calculated under Section 11.

(q) "**Severity Level**" means the classification of an Incident under Section 6.2.

1.3 **Interpretation.** References to a Section are to a section of this Quality Agreement unless stated otherwise. "Including" means "including without limitation." Times are Eastern Time unless stated otherwise.

## 2. PURPOSE AND SCOPE

2.1 **Purpose.** This Quality Agreement defines the quality and service level commitments Licensor makes for the Platform and Support Services, and the procedures the Parties will follow to monitor, report on and improve service quality during the Term.

2.2 **Scope.** This Quality Agreement applies to:

(a) the production environment of each Platform module listed in Section 2.1 of the Order Form, at each Licensed Location;

(b) Support Services under Section 7.1 of the Agreement;

(c) Updates and other changes to the Platform under Section 7.4 of the Agreement;

(d) backup and disaster recovery under Sections 8.3(g) and 8.7 of the Agreement; and

(e) the quality of Professional Services, to the extent described in Section 13.

2.3 **Data Protection.** The notification, investigation and other obligations relating to Security Incidents and Breaches involving Licensee Data are set out in the Data Processing Addendum. Where an Incident is also a Security Incident under the Data Processing Addendum, Licensor shall meet the requirements of both documents. Incident classification under this Quality Agreement does not affect any notification period under the Data Processing Addendum.

2.4 **Incorporation.** This Quality Agreement is incorporated into and forms part of the Agreement.

## 3. QUALITY MANAGEMENT SYSTEM

3.1 **Quality Management System.** Licensor shall maintain a documented quality management system covering software development, testing, release management, hosting operations, Support Services and Professional Services. The system shall be consistent with recognized industry frameworks, such as ISO 9001 and ITIL, as applicable to cloud software providers.

3.2 **Quality Manager.** Licensor shall designate a quality manager responsible for Licensor's performance of this Quality Agreement. Licensor's quality manager shall be Licensee's primary contact for quality matters, CAPA tracking and quality reviews. Licensee shall designate a quality contact, who may be Licensee's Director of Information Technology. Each Party may change its designee by written notice to the other.

3.3 **Software Development and Testing.** Before releasing any Update to the production environment, Licensor shall:

(a) perform documented functional, regression, performance and security testing appropriate to the scope of the Update;

(b) verify continued compatibility with the imaging devices listed as supported in the Documentation, in accordance with Section 2.6 of the Agreement;

(c) verify that claims transactions continue to meet the HIPAA standard transaction and code set requirements referred to in Section 10.5(e) of the Agreement; and

(d) keep records of test plans, results and release approvals under Section 14.

3.4 **Personnel Competence.** Licensor shall ensure that its support engineers, hosting operations staff and Professional Services personnel are trained on the Platform and on the dental practice workflows supported by it, and shall keep records of that training.

3.5 **Subcontractors.** Licensor shall ensure that any subcontractor whose services affect the availability or quality of the Platform, including the Subprocessors listed in Annex A of the Data Processing Addendum, performs to a standard that enables Licensor to meet its obligations under this Quality Agreement. Licensor remains responsible for its subcontractors' performance under Section 14.1 of the Agreement.

## 4. AVAILABILITY COMMITMENT

4.1 **Availability Commitment.** Licensor shall ensure that the Platform achieves a Monthly Availability Percentage of at least 99.9% in each calendar month.

4.2 **Calculation.** The Monthly Availability Percentage for a calendar month is calculated as follows:

Monthly Availability Percentage = ((Total Minutes − Downtime) ÷ Total Minutes) × 100

where "Total Minutes" means the total number of minutes in the calendar month, less Excluded Downtime. Downtime affecting one or more modules or Licensed Locations, but not the entire Platform, counts as Downtime for the affected modules or Licensed Locations. The Monthly Availability Percentage shall be calculated separately for each affected module, and the lowest resulting figure shall be used for that month.

4.3 **Excluded Downtime.** The following are "**Excluded Downtime**":

(a) scheduled maintenance performed within a Scheduled Maintenance Window and notified under Section 5;

(b) Emergency Maintenance notified under Section 5.3, up to a total of four (4) hours in any calendar month;

(c) unavailability caused by Licensee's own systems, network connectivity or internet service providers, or by Licensee's breach of the Agreement;

(d) unavailability caused by a Force Majeure Event under Section 16.5 of the Agreement, except to the extent Licensor failed to carry out its business continuity and disaster recovery plans as required by Section 8.3(g) of the Agreement; and

(e) suspension of access under Section 5.5 of the Agreement.

Unavailability of a third-party component listed in Section 2.5 of the Order Form is not Excluded Downtime, because Licensor is responsible for those components as part of the Platform.

4.4 **Performance Standards.** In addition to the availability commitment, Licensor shall use commercially reasonable efforts to ensure that, measured monthly at Licensor's hosting environment:

(a) ninety-five percent (95%) of patient chart and schedule page loads complete within two (2) seconds;

(b) ninety-five percent (95%) of requests to open a stored two-dimensional diagnostic image complete within three (3) seconds; and

(c) cone-beam CT volumes begin rendering within fifteen (15) seconds of request.

Sustained failure to meet these standards in two (2) consecutive months shall be treated as a Severity 3 Incident and shall be subject to Section 8.

4.5 **Monitoring.** Licensor shall monitor the availability and performance of the Platform continuously using automated tools that test each licensed module at intervals of no more than five (5) minutes. Licensor shall make a real-time status page available to Licensee that shows current Platform status and any ongoing Incidents or maintenance.

## 5. MAINTENANCE

5.1 **Scheduled Maintenance Windows.** Consistent with Section 7.5 of the Agreement, Licensor shall perform scheduled maintenance only within the following windows (each, a "**Scheduled Maintenance Window**"):

(a) Sunday, 12:00 a.m. to 6:00 a.m. Eastern Time; and

(b) Monday through Saturday, 11:00 p.m. to 5:00 a.m. Eastern Time the following day, for maintenance that Licensor reasonably expects to cause no more than thirty (30) minutes of Downtime.

5.2 **Notice of Scheduled Maintenance.** Licensor shall give Licensee at least five (5) business days' prior notice of any scheduled maintenance expected to cause Downtime, through the status page and by email to Licensee's quality contact. Scheduled maintenance that causes Downtime shall not exceed eight (8) hours in any calendar month.

5.3 **Emergency Maintenance.** Licensor may perform Emergency Maintenance outside a Scheduled Maintenance Window when reasonably necessary. Licensor shall give Licensee as much prior notice as is practicable, and shall perform Emergency Maintenance outside Clinic Operating Hours wherever reasonably possible. Licensor shall provide a written explanation of the reasons for any Emergency Maintenance performed during Clinic Operating Hours within five (5) business days afterward.

5.4 **Maintenance Records.** Licensor shall keep a record of each maintenance event, including its start and end times, the systems affected and the purpose of the maintenance.

## 6. INCIDENT MANAGEMENT

6.1 **Reporting Incidents.** Licensee's support administrators designated under Section 5.1 of the Order Form, and other Authorized Users, may report Incidents to Licensor's help desk by telephone, email or web portal, as provided in Section 7.1(a) of the Agreement. Severity 1 Incidents shall be reported by telephone, with a follow-up ticket. Licensor shall also open a ticket for any Incident it detects through its own monitoring and shall notify Licensee of any Severity 1 or Severity 2 Incident it detects.

6.2 **Severity Levels.** Licensor shall assign each Incident one of the following Severity Levels. The Severity Level shall reflect Licensee's reasonable assessment of the clinical and business impact:

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | The Platform, or any of the Practice Management and Scheduling, Clinical Charting and Treatment Planning or Diagnostic Imaging modules, is not Available at one or more Licensed Locations; or Licensee Data is corrupted or inaccessible such that patient care is materially impaired; or an Incident prevents Licensee from accessing medical history alerts, allergy or medication information. |
| **Severity 2 (High)** | A major function of a licensed module is materially degraded or unavailable, with no acceptable workaround, but patient care can continue. Examples include failure of electronic claims submission, failure of image capture from a supported device at a Licensed Location, or failure of electronic prescribing. |
| **Severity 3 (Medium)** | A function of the Platform does not perform in accordance with the Documentation, and an acceptable workaround is available, or the impact is limited to a small number of Authorized Users. |
| **Severity 4 (Low)** | A cosmetic defect, documentation error, general question or request for enhancement. |

Issues classified as Severity 1 are the issues classified as critical for purposes of Section 7.1(a) of the Agreement.

6.3 **Reclassification.** Either Party may request reclassification of an Incident if its impact changes. Licensor shall not downgrade the Severity Level of an Incident reported by Licensee without Licensee's agreement, which Licensee shall not unreasonably withhold.

6.4 **Response and Resolution Targets.** Licensor shall meet the following targets, measured from the time Licensee reports the Incident or Licensor detects it, whichever is earlier:

| Severity Level | Response | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | Within 30 minutes, 24 hours a day, 7 days a week | Every 60 minutes until Resolution | Within 4 hours |
| Severity 2 | Within 2 hours during Business Hours | Every 4 hours during Business Hours | Within 1 business day |
| Severity 3 | Within 8 Business Hours | Weekly | Within 15 business days, or in the next scheduled release, whichever is earlier |
| Severity 4 | Within 2 business days | On request | At Licensor's reasonable discretion, with Licensee informed of planned timing |

6.5 **Permanent Correction.** Where an Incident is resolved by a workaround, Licensor shall deliver a permanent correction within thirty (30) days for Severity 1 Incidents and within sixty (60) days for Severity 2 Incidents, unless the Parties agree a longer period in writing.

6.6 **Continuous Effort.** For Severity 1 Incidents, Licensor shall work continuously, around the clock, until Resolution, and shall make senior engineering personnel available as needed. Licensee shall make a knowledgeable contact available to assist Licensor during that period.

6.7 **Clinical Continuity.** During any Severity 1 Incident, Licensor shall provide Licensee with reasonable assistance in using any read-only access, offline schedule export or other continuity capability made available under the Documentation, so that Licensed Locations can continue to treat patients.

## 7. ESCALATION

7.1 **Escalation Path.** If an Incident is not responded to or resolved within the applicable target in Section 6.4, or if Licensee is dissatisfied with Licensor's handling of an Incident, Licensee may escalate as follows:

| Level | Licensor Contact | Escalation Point |
|---|---|---|
| 1 | Support team lead | At any time |
| 2 | Director of Customer Support and Licensor's quality manager | Severity 1 not resolved within 2 hours; Severity 2 not resolved within 1 business day |
| 3 | Vice President of Engineering and Licensee's customer success manager | Severity 1 not resolved within 4 hours; Severity 2 not resolved within 3 business days |
| 4 | Licensor's executive escalation contact named under Section 5.2 of the Order Form | Severity 1 not resolved within 8 hours, or any repeated Severity 1 Incident within 30 days |

7.2 **Escalation Contacts.** The individual contacts at each level shall be the contacts named by each Party under Section 5.2 of the Order Form, as updated by written notice. Licensor shall ensure that its Level 3 and Level 4 contacts, or their designated deputies, can be reached at all times for Severity 1 escalations.

7.3 **Licensee Escalation.** Licensee shall escalate internally as reasonably needed to give Licensor timely decisions, access and information required to resolve Incidents.

## 8. ROOT CAUSE ANALYSIS AND CORRECTIVE AND PREVENTIVE ACTION

8.1 **Root Cause Analysis.** For each Severity 1 Incident, each Severity 2 Incident that lasts more than one (1) business day, and each recurrence of a Severity 2 Incident within ninety (90) days, Licensor shall perform a root cause analysis. Licensor shall deliver a written report to Licensee's quality contact:

(a) within three (3) business days after Resolution, a preliminary report describing the Incident, its impact on Licensed Locations and modules, the timeline of events and the immediate actions taken; and

(b) within fifteen (15) business days after Resolution, a final report identifying the root cause and contributing factors, the CAPA Licensor will take, the persons responsible and target completion dates.

8.2 **CAPA Plans.** Each CAPA plan shall describe the corrective actions needed to eliminate the identified root cause and the preventive actions needed to prevent similar Incidents across the Platform. Licensor shall implement each CAPA plan by its target completion dates and shall verify its effectiveness after completion.

8.3 **CAPA Register.** Licensor shall maintain a register of all open and closed CAPA items affecting the Platform as used by Licensee. The register shall record the source of each item, its root cause, actions, owners, target and actual completion dates, and verification of effectiveness. Licensor shall make the register available to Licensee before each quality review and on reasonable request.

8.4 **Other Sources of CAPA.** In addition to Incidents, Licensor shall open CAPA items for:

(a) repeated failure to meet any service level in this Quality Agreement;

(b) material findings in Licensor's SOC 2 Type II report or other audits that affect the Platform;

(c) non-conformities in Professional Services identified under Section 13; and

(d) post-incident reports for Security Incidents or Breaches that identify actions affecting the Platform.

8.5 **Overdue Items.** Licensor shall notify Licensee's quality contact of any CAPA item that is more than thirty (30) days overdue, with an explanation and a revised completion date. Any CAPA item relating to a Severity 1 Incident that is more than thirty (30) days overdue may be escalated by Licensee to Level 4 under Section 7.1.

## 9. CHANGE MANAGEMENT AND RELEASES

9.1 **Change Management Process.** Licensor shall maintain a documented change management process for all changes to the Platform's production environment, including code, configuration, infrastructure and third-party components. Each change shall be risk-assessed, tested, approved and recorded before deployment. Each change shall have a documented rollback plan.

9.2 **Release Calendar.** Licensor shall publish a release calendar to Licensee at least quarterly, showing planned major and minor releases for the following two quarters.

9.3 **Major Releases.** Consistent with Section 7.4 of the Agreement, Licensor shall give Licensee at least thirty (30) days' prior notice of any major release that materially changes Platform workflows used by Licensee's clinics. The notice shall include release notes, a summary of workflow changes by module and any recommended Authorized User training. Licensor shall make each major release available in a test environment accessible to Licensee for at least fourteen (14) days before deployment to production.

9.4 **Minor Releases and Patches.** Licensor shall deliver release notes for each minor release and patch no later than the date of deployment.

9.5 **Release Quality.** If a release causes a Severity 1 or Severity 2 Incident, Licensor shall promptly evaluate rollback of the release and shall roll it back where rollback is the fastest means of Resolution without loss of Licensee Data.

9.6 **Imaging Device Support.** Changes to the list of supported imaging devices are subject to the ninety (90) day notice requirement in Section 2.6 of the Agreement.

## 10. BACKUP AND DISASTER RECOVERY

10.1 **Backups.** Licensor shall perform backups of Licensee Data in accordance with Section 8.7 of the Agreement.

10.2 **Recovery Objectives.** For purposes of Section 8.7 of the Agreement, Licensor shall meet the following recovery objectives for the production environment of the Platform:

(a) **Recovery Point Objective:** one (1) hour for patient records, schedules, clinical charting and billing data, and twenty-four (24) hours for diagnostic images; and

(b) **Recovery Time Objective:** eight (8) hours from Licensor's declaration of a disaster.

10.3 **Disaster Declaration.** Licensor shall declare a disaster, and invoke its disaster recovery plan, if a Severity 1 Incident affecting all or substantially all Licensed Locations is not resolved, or is not reasonably expected to be resolved, within two (2) hours. Licensor shall notify Licensee's quality contact promptly upon declaring a disaster.

10.4 **Testing.** Licensor shall test its disaster recovery plan at least annually, as required by Section 8.3(g) of the Agreement, including failover of the Platform to its backup hosting region. Licensor shall provide Licensee with a summary of the test results, including the recovery point and recovery time actually achieved, within thirty (30) days after each test.

## 11. SERVICE CREDITS

11.1 **Availability Credits.** If the Monthly Availability Percentage in any calendar month falls below the commitment in Section 4.1, Licensee shall be entitled to a Service Credit calculated as a percentage of the Monthly License Fee, as follows:

| Monthly Availability Percentage | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% | 30% |

11.2 **Resolution Credits.** If Licensor fails to meet the Resolution target for a Severity 1 Incident, Licensee shall be entitled to an additional Service Credit equal to 2% of the Monthly License Fee for each full hour by which Resolution exceeds the target, up to a maximum of 20% of the Monthly License Fee per Incident.

11.3 **Monthly Maximum.** The total Service Credits under Sections 11.1 and 11.2 for any calendar month shall not exceed fifty percent (50%) of the Monthly License Fee.

11.4 **Claiming Credits.** Licensor shall report its performance against the availability commitment and Resolution targets in each monthly service report under Section 12.1, and shall calculate any Service Credits due. Licensee may also request a Service Credit by written notice within sixty (60) days after the end of the month in which the failure occurred. Licensor shall apply Service Credits against the next invoice for the Annual License Fee. If no further invoice will be issued, Licensor shall pay the amount of any accrued Service Credits to Licensee within thirty (30) days after the end of the Term.

11.5 **Chronic Failure.** If the Monthly Availability Percentage falls below 99.0% in any three (3) calendar months within a rolling period of six (6) calendar months, Licensor shall be deemed to have materially breached the Agreement for purposes of Section 13.1 of the Agreement.

11.6 **Relationship to Other Remedies.** Service Credits are a price adjustment reflecting the reduced value of the Platform. They are in addition to, and not in place of, Licensee's other rights and remedies under the Agreement, including Sections 10.6 and 13 of the Agreement.

## 12. REPORTING AND QUALITY REVIEWS

12.1 **Monthly Service Report.** Within ten (10) business days after the end of each calendar month, Licensor shall deliver to Licensee's quality contact a service report that includes:

(a) the Monthly Availability Percentage for each licensed module, and a list of all Downtime and Excluded Downtime with causes;

(b) performance against the standards in Section 4.4;

(c) Incidents opened, resolved and outstanding, by Severity Level and Licensed Location, and performance against the targets in Section 6.4;

(d) any Service Credits due under Section 11;

(e) maintenance performed, including any Emergency Maintenance; and

(f) a summary of the CAPA register, including overdue items.

12.2 **Quarterly Quality Reviews.** The Parties' quality contacts, together with other appropriate personnel, shall meet at least once each calendar quarter, in person or by video conference, to review:

(a) the monthly service reports for the quarter and any trends in Incidents or performance;

(b) the status of root cause analyses and the CAPA register;

(c) the release calendar and upcoming major releases;

(d) the results of any disaster recovery test during the quarter; and

(e) any quality concerns raised by either Party, including feedback from Licensed Locations.

Quality reviews are separate from the customer success reviews described in Section 5.3 of the Order Form, although the Parties may hold them on the same day for convenience.

12.3 **Annual Quality Review.** At the fourth quarterly quality review in each contract year, the Parties shall also review the operation of this Quality Agreement as a whole, including whether the Severity Level definitions, targets and reports remain appropriate for Licensee's operations. Any changes agreed shall be made in accordance with Section 15.2.

12.4 **Minutes.** Licensor shall prepare written minutes of each quality review recording the matters discussed and the action items agreed, with owners and target dates, and shall circulate them to Licensee within ten (10) business days after the meeting.

## 13. PROFESSIONAL SERVICES QUALITY

13.1 **Standards.** Licensor shall perform Professional Services in accordance with Section 10.5(c) of the Agreement and the applicable Statement of Work.

13.2 **Data Migration Quality.** For any data migration under a Statement of Work, Licensor shall:

(a) prepare a written data mapping and migration plan for Licensee's review before migration;

(b) perform at least one test migration and provide Licensee with reconciliation reports comparing record counts and sample records for patients, appointments, ledgers, treatment plans and diagnostic images between the source system and the Platform; and

(c) obtain Licensee's written sign-off of the test migration results before performing the production migration.

13.3 **Go-Live Support.** For each Licensed Location that goes live on the Platform under a Statement of Work, Licensor shall treat any Incident at that Licensed Location during the first ten (10) business days after go-live as one Severity Level higher than its classification under Section 6.2, up to Severity 1, unless the applicable Statement of Work provides otherwise.

13.4 **Non-Conformities.** Licensee may notify Licensor of any deliverable or service that does not conform to the applicable Statement of Work. Licensor shall record the non-conformity, open a CAPA item where appropriate under Section 8.4(c), and re-perform or correct the non-conforming work in accordance with Section 10.6 of the Agreement.

## 14. RECORDS AND AUDIT

14.1 **Quality Records.** Licensor shall keep complete and accurate records of its performance under this Quality Agreement, including monitoring data, Incident tickets, root cause analysis reports, the CAPA register, change records, test records, maintenance records and disaster recovery test results. Licensor shall keep those records for the Term and for at least three (3) years afterward.

14.2 **Access to Records.** On reasonable written request, and no more than once in any twelve (12) month period unless following a Severity 1 Incident or a failure under Section 11.5, Licensor shall make records relating to Licensee's use of the Platform available to Licensee for review, to verify Licensor's compliance with this Quality Agreement. Any review shall take place during normal business hours and shall not unreasonably disrupt Licensor's operations. Records containing Licensor's Confidential Information are subject to Section 9 of the Agreement.

14.3 **Relationship to Other Audits.** Reviews under this Section 14 are in addition to Licensor's obligations relating to security assessments under Section 8.5 of the Agreement and to assessments under Section 9 of the Data Processing Addendum.

## 15. TERM AND GENERAL

15.1 **Term.** This Quality Agreement takes effect on the QA Effective Date and continues for as long as the Agreement remains in effect. Section 11.4, as it relates to accrued Service Credits, and Section 14.1 survive expiration or termination of the Agreement.

15.2 **Amendment.** This Quality Agreement may be amended only in accordance with Section 16.3 of the Agreement.

15.3 **Notices.** Notices under this Quality Agreement shall be given in accordance with Section 16.2 of the Agreement. Routine operational communications, including Incident updates, maintenance notices, monthly service reports and quality review minutes, may be given by email to the Parties' designated contacts or through the status page and help desk portal.

15.4 **Cooperation.** Each Party shall cooperate reasonably and in good faith with the other in carrying out this Quality Agreement, including by providing timely information, access and decisions.

15.5 **Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts and by electronic signature in accordance with Section 16.13 of the Agreement.

---

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the QA Effective Date.

**MEINAX PRACTICE SOFTWARE, INC.**

By: ______________________________
Name: Marcus D. Hale
Title: Chief Financial Officer
Date: January 15, 2024

**GUSUX DENTAL GROUP, LLC**

By: ______________________________
Name: Dr. Elena R. Varga
Title: Chief Executive Officer
Date: January 15, 2024