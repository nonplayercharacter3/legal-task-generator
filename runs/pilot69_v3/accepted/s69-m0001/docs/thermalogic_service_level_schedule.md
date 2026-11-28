# THERMALOGIC EDGE SERVICE LEVEL SCHEDULE

This Service Level Schedule (this "**Schedule**") is entered into as of July 1, 2026 (the "**Schedule Effective Date**") by and between:

**Magos Controls, Inc.**, a Delaware corporation with its principal place of business at 2200 Meridian Park Drive, Suite 400, Wilmington, Delaware 19801 ("**Licensor**"); and

**Traiber Liquid Cooling Systems, Inc.**, a Delaware corporation with its principal place of business at 1475 Foundry Row, Allentown, Pennsylvania 18102 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## RECITALS

A. The Parties have entered into a Software License Agreement effective as of July 1, 2026 (the "**License Agreement**"). Under it, Licensor licenses its ThermaLogic Edge thermal-control software to Licensee for embedding in the controllers of Licensee Products.

B. Sections 4.1, 6.1 and 13 of the License Agreement provide that Licensor will provide support and maintenance, meet service levels and maintain security and incident response procedures as set out in a service level schedule.

C. This Schedule is the Service Level Schedule referred to in the License Agreement. It forms part of the License Agreement.

NOW, THEREFORE, the Parties agree as follows.

## 1. DEFINITIONS

Capitalized terms used but not defined in this Schedule have the meanings given in the License Agreement. In this Schedule:

1.1 "**Availability**" means, for any calendar month, the percentage of minutes in that month during which the Hosted Services are accessible and functioning materially in accordance with the Documentation, excluding minutes of Scheduled Maintenance and minutes of unavailability caused by an Excluded Event. Availability is calculated as: (total minutes in the month minus Scheduled Maintenance minutes minus Excluded Event minutes minus minutes of unavailability) divided by (total minutes in the month minus Scheduled Maintenance minutes minus Excluded Event minutes), multiplied by 100.

1.2 "**Business Hours**" means 8:00 a.m. to 6:00 p.m. U.S. Eastern Time on Business Days.

1.3 "**Business Day**" means any day other than a Saturday, Sunday or a U.S. federal public holiday.

1.4 "**Hosted Services**" means the following services that Licensor operates for Licensee in connection with the Licensed Software:
- the customer portal;
- the license key and entitlement server;
- the Update distribution service;
- the remote diagnostics and telemetry ingestion service; and
- the defect tracking system to which Licensee has access under Section 7.3 of the Quality Agreement.

1.5 "**Magos Hosted Environment**" means the servers, storage, networks, databases and cloud tenancies owned, leased or controlled by Licensor or its hosting subcontractors and used to provide the Hosted Services.

1.6 "**Security Incident**" means a confirmed unauthorized access to, or acquisition, disclosure, alteration or destruction of, Licensee Data stored in the Magos Hosted Environment, as determined by Licensor's forensic review.

1.7 "**Severity Level**" means the classification of a Defect or support case under Section 4.1.

1.8 "**Monthly Fee**" means one-twelfth of the annual license fee stated in the Order Form for the contract year in which a service level failure occurs.

1.9 "**Response**" means the first substantive communication from a qualified Licensor support engineer to Licensee acknowledging a support case, confirming its Severity Level and describing the initial diagnostic steps. An automated acknowledgment is not a Response.

1.10 "**Workaround**" means a temporary procedure, configuration change or patch that restores the affected function of the Licensed Software, or reduces the impact of the Defect to that of a lower Severity Level, until a permanent correction is delivered.

1.11 "**Resolution**" means delivery of a permanent correction to a Defect, by Update or otherwise, that has been verified in accordance with Section 5.2 of the Quality Agreement.

1.12 "**Scheduled Maintenance**" means maintenance of the Hosted Services carried out within a maintenance window notified under Section 5.3.

1.13 "**Excluded Event**" has the meaning given in Section 13.1.

1.14 "**Critical Service Level**" means each service level identified as a Critical Service Level in Section 11.

## 2. SCOPE

2.1 **Coverage.** This Schedule sets out the following:
- the support and maintenance Licensor provides under Section 4 of the License Agreement;
- the service levels for the Hosted Services;
- the timeframes for critical security fixes referred to in Section 4.2 of the License Agreement;
- the information security program and incident procedures referred to in Sections 13.3 and 13.4 of the License Agreement;
- Licensor's business continuity obligations;
- service credits under Section 6.2 of the License Agreement; and
- the monthly service level report under Section 6.3 of the License Agreement.

2.2 **Support Tier.** The support described in this Schedule is Licensor's Premier Support tier, as identified in Line 5 of the Order Form. It is included in the annual license fee.

2.3 **Supported Releases.** Support under this Schedule applies to each release of the Licensed Software that is supported under Section 4.3 of the License Agreement, on the controller platforms listed in Schedule 1 of the Order Form or otherwise identified as supported in the Documentation.

## 3. SUPPORT CHANNELS AND SUPPORT LINES

3.1 **Support Channels.** Licensee's named support contacts and the Licensee Technical Contact may submit support cases through any of the following channels:
- the customer portal, available twenty-four (24) hours a day, seven (7) days a week;
- email to support@magoscontrols.com; and
- telephone to (302) 555-0199.

3.2 **Telephone Availability.** Telephone support is staffed during Business Hours for all Severity Levels. For Severity Level 1 cases, telephone support is staffed twenty-four (24) hours a day, seven (7) days a week, including holidays.

3.3 **Severity Level 1 Submission.** Licensee shall report each Severity Level 1 case by telephone, followed by a portal or email submission. A Severity Level 1 case submitted only by portal or email outside Business Hours is treated as submitted when Licensor next staffs its Business Hours support desk, unless Licensee also calls.

3.4 **Support Lines.** Licensee provides first-line support to its customers under Section 4.4 of the License Agreement. Licensor provides:

(a) **second-line support**, consisting of diagnosis of reported issues, review of logs, alarm data and configuration files, reproduction of Defects on reference hardware and provision of Workarounds; and

(b) **third-line support**, consisting of engineering investigation by the ThermaLogic development team, root-cause analysis, code-level correction and preparation of Updates.

3.5 **Escalation Contacts.** If a Severity Level 1 or Severity Level 2 case is not progressing in accordance with this Schedule, Licensee may escalate it in the following order:

| Escalation level | Licensor contact |
|---|---|
| Level 1 | Support Desk Duty Manager, through the support telephone number |
| Level 2 | Customer Success Manager (Teresa M. Quillon) |
| Level 3 | Director, ThermaLogic Support Engineering |
| Level 4 | Vice President, ThermaLogic Products |

Licensor shall notify Licensee of any change to the escalation contacts within five (5) Business Days.

3.6 **Case Information.** Licensee shall include in each case the information described in Section 7.1 of the Quality Agreement, to the extent available. Licensor may ask Licensee for additional information reasonably required to diagnose the case. The time Licensor waits for information it has requested in writing, and that is reasonably required, is excluded from the measurement of resolution times.

## 4. SEVERITY LEVELS, RESPONSE AND RESOLUTION

4.1 **Severity Levels.** Each Defect and support case shall be assigned one of the following Severity Levels:

(a) **Severity Level 1 (Critical):** a Defect that causes, or creates an imminent risk of, any of the following in one or more Licensee Products in production or in the field:
- loss of coolant flow;
- uncontrolled temperature excursion;
- failure of leak detection;
- failure of a safety interlock; or
- loss of control of a Licensee Product.

Severity Level 1 also includes any Defect that prevents Licensee from loading the Licensed Software on a production line.

(b) **Severity Level 2 (High):** a Defect that materially degrades a control, monitoring or alarm function of the Licensed Software without causing a Severity Level 1 condition, and for which no acceptable Workaround is available.

(c) **Severity Level 3 (Medium):** a Defect that impairs a non-critical function, or a Severity Level 2 Defect for which an acceptable Workaround has been provided.

(d) **Severity Level 4 (Low):** a cosmetic or documentation Defect, or a request for information or guidance.

4.2 **Assignment of Severity Level.** Licensee shall propose the Severity Level when it opens a case. Licensor may propose a different Severity Level if it reasonably believes the proposed level is not supported by the facts, and shall give reasons. Until the Parties agree, Licensor shall treat the case at the Severity Level proposed by Licensee.

4.3 **Response and Resolution Targets.** Licensor shall meet the following targets for each case:

| Severity Level | Response | Workaround | Resolution | Status updates |
|---|---|---|---|---|
| Severity Level 1 | 30 minutes, 24x7 | 8 hours | 10 calendar days | Every 2 hours until Workaround, then daily |
| Severity Level 2 | 2 Business Hours | 3 Business Days | 30 calendar days | Daily on Business Days |
| Severity Level 3 | 1 Business Day | 15 Business Days | Next scheduled maintenance release | Weekly |
| Severity Level 4 | 2 Business Days | Not applicable | Next scheduled minor release, at Licensor's reasonable discretion | On request |

4.4 **Measurement.** Response and Workaround times run from the time a case is submitted in accordance with Section 3. Times for Severity Level 1 cases are measured on a continuous, twenty-four (24) hour basis. Times for other Severity Levels are measured in Business Hours or Business Days as stated in Section 4.3.

4.5 **Continuous Effort.** For each Severity Level 1 case, Licensor shall assign qualified engineers to work continuously until a Workaround is delivered, and shall make a third-line engineer available within four (4) hours after the Response.

4.6 **On-Site Assistance.** If Licensor cannot deliver a Workaround for a Severity Level 1 case within twenty-four (24) hours after the Response, Licensor shall, at Licensee's request and at no additional charge, send an engineer to the affected Licensee facility or customer site in the United States or Canada within forty-eight (48) hours after the request. On-site assistance in other locations shall be provided as promptly as practicable, with travel expenses reimbursable under Section 5.7 of the License Agreement.

4.7 **Case Closure.** Licensor may close a case only after it has delivered a Resolution or Licensee has confirmed in writing that the case may be closed. Each case closure shall be recorded in the defect tracking system.

## 5. HOSTED SERVICES AVAILABILITY

5.1 **Availability Commitment.** Licensor shall ensure that the Hosted Services achieve Availability of at least 99.9% in each calendar month.

5.2 **Licensed Software Independence.** Licensor shall ensure that the Licensed Software, as embedded in Licensee Products, continues to operate its control, monitoring, alarm and safety functions during any unavailability of the Hosted Services. Any license key validation shall include an offline grace period of not less than ninety (90) days.

5.3 **Scheduled Maintenance.** Licensor may carry out Scheduled Maintenance for up to eight (8) hours per calendar month, between 10:00 p.m. on Saturday and 6:00 a.m. on Sunday U.S. Eastern Time. Licensor shall give Licensee at least five (5) Business Days' notice of each maintenance window through the customer portal and by email to the Licensee Technical Contact. Maintenance outside these limits counts as unavailability.

5.4 **Emergency Maintenance.** Licensor may perform emergency maintenance to address an active security threat or an imminent risk to the Hosted Services, on as much notice as is practicable. Emergency maintenance counts as unavailability unless it is required by an Excluded Event.

5.5 **Monitoring.** Licensor shall monitor the Hosted Services using automated monitoring tools at intervals of not more than one (1) minute. Availability shall be calculated from Licensor's monitoring records, which Licensor shall provide to Licensee on reasonable request.

## 6. UPDATES AND CRITICAL SECURITY FIXES

6.1 **Maintenance Releases.** Licensor shall make a maintenance release of the Licensed Software available at least once in each calendar quarter, which shall include corrections of Severity Level 3 Defects scheduled for that release.

6.2 **Licensor Security Fix Timeframes.** Licensor shall make a security fix available for each vulnerability in the Licensed Software within the following periods after Licensor becomes aware of it:

| CVSS rating | Security fix available |
|---|---|
| Critical (9.0 to 10.0) | 14 calendar days |
| High (7.0 to 8.9) | 30 calendar days |
| Medium (4.0 to 6.9) | 90 calendar days |
| Low (below 4.0) | Next scheduled maintenance release |

Licensor shall provide available mitigations under Section 13.5 of the License Agreement while a security fix is being prepared.

6.3 **Licensee Deployment Timeframes.** For purposes of Section 4.2 of the License Agreement, Licensee shall use commercially reasonable efforts to deploy each security fix designated by Licensor as critical:
- to Licensee Products in production, within thirty (30) days after the Release Package is delivered; and
- to Licensee Products in the field that are connected to Licensee's remote update service, within sixty (60) days after the Release Package is delivered.

For Licensee Products in the field that are not so connected, Licensee shall use commercially reasonable efforts to notify the affected customers within thirty (30) days after the Release Package is delivered and to make the security fix available to them.

6.4 **Field Deployment Support.** Licensor shall provide Licensee with deployment guidance, rollback procedures and second-line support for each critical security fix. Licensor's inability to meet these obligations extends Licensee's deployment timeframes by the period of the delay.

## 7. INFORMATION SECURITY PROGRAM

7.1 **Program Elements.** Licensor's information security program under Section 13.3 of the License Agreement shall include, at a minimum:
- a designated information security officer with responsibility for the program;
- annual risk assessments;
- role-based access control and least-privilege access to source code, build systems and the Magos Hosted Environment;
- multi-factor authentication for all administrative access;
- encryption of Licensee Data in transit using TLS 1.2 or later and at rest using AES-256 or equivalent;
- logging of administrative and security-relevant events, with log retention of at least twelve (12) months;
- vulnerability scanning of the Magos Hosted Environment at least monthly;
- annual penetration testing of the Hosted Services by a qualified independent tester;
- code signing of each release of the Licensed Software and each Update;
- background screening of personnel with access to source code or Licensee Data, to the extent permitted by law; and
- annual security awareness training for all personnel.

7.2 **Certifications and Reports.** Licensor shall maintain, for the Magos Hosted Environment, either an ISO/IEC 27001 certification or an annual SOC 2 Type II report. Licensor shall provide the current certificate or report to Licensee on request, subject to Section 12 of the License Agreement.

7.3 **Security Questionnaires.** Licensor shall complete one industry-standard security questionnaire reasonably requested by Licensee in each contract year, and any additional questionnaire reasonably required to respond to a Licensee customer request.

7.4 **Penetration Test Findings.** Licensor shall provide Licensee with an executive summary of each annual penetration test of the Hosted Services and each penetration test of a major release of the Licensed Software. Licensor shall remediate findings within the timeframes in Section 6.2, applied according to the rating of the finding.

## 8. SECURITY INCIDENT RESPONSE

8.1 **Incident Response Plan.** Licensor shall maintain a documented incident response plan, test it at least annually through a tabletop or live exercise, and provide a summary of the plan to Licensee on request.

8.2 **Notification.** Licensor shall notify the Licensee Technical Contact and Licensee's Chief Legal Officer of a Security Incident without undue delay, and in any event within forty-eight (48) hours after the Security Incident is confirmed. The notice shall be given by telephone and email and shall describe, to the extent known:
- the nature of the Security Incident;
- the categories and approximate volume of Licensee Data affected;
- the systems involved;
- the likely consequences; and
- the containment measures taken or proposed.

8.3 **Updates.** Licensor shall provide Licensee with written updates on each Security Incident at least every forty-eight (48) hours until it is contained, and then weekly until remediation is complete.

8.4 **Investigation and Remediation.** Licensor shall, at its expense:
- investigate each Security Incident and identify its root cause;
- contain it and remediate the affected systems;
- preserve relevant logs and forensic evidence; and
- take reasonable steps to prevent recurrence.

8.5 **Final Report.** Within thirty (30) days after containment, Licensor shall deliver to Licensee a written report describing the Security Incident, its root cause, the Licensee Data affected and the remediation and preventive measures taken.

8.6 **Cooperation.** Licensor shall cooperate with Licensee in meeting Licensee's obligations to its customers, regulators and insurers in connection with a Security Incident, in accordance with Section 13.4 of the License Agreement. Licensor shall not name Licensee in any public statement about a Security Incident without Licensee's prior written consent, except as required by law.

## 9. BUSINESS CONTINUITY AND DISASTER RECOVERY

9.1 **Plan.** Licensor shall maintain a business continuity and disaster recovery plan covering the Hosted Services, the support desk, the ThermaLogic development and build environment, and source code repositories. Licensor shall test the plan at least annually and provide a summary of the results to Licensee on request.

9.2 **Recovery Objectives.** Licensor shall meet the following recovery objectives:

| Function | Recovery time objective | Recovery point objective |
|---|---|---|
| License key and entitlement server | 4 hours | 1 hour |
| Update distribution service | 24 hours | 24 hours |
| Customer portal and support desk | 8 hours | 4 hours |
| Remote diagnostics and telemetry ingestion | 24 hours | 4 hours |
| Source code repositories and build environment | 72 hours | 24 hours |

9.3 **Geographic Redundancy.** Licensor shall maintain backup copies of the Hosted Services data, source code and build environment at a location geographically separate from the primary site.

9.4 **Force Majeure.** In accordance with Section 16.8 of the License Agreement, a force majeure event does not excuse Licensor's obligations under this Section 9.

## 10. SERVICE CREDITS

10.1 **Credit Amounts.** If Licensor fails to meet a service level in a calendar month, Licensee is entitled to the following service credits, calculated as a percentage of the Monthly Fee:

| Service level | Failure | Service credit |
|---|---|---|
| Hosted Services Availability | Below 99.9% but at least 99.5% | 3% |
| Hosted Services Availability | Below 99.5% but at least 99.0% | 7% |
| Hosted Services Availability | Below 99.0% | 12% |
| Severity Level 1 Response | Each missed Response | 2% |
| Severity Level 1 Workaround | Each missed Workaround | 5% |
| Severity Level 1 Resolution | Each missed Resolution | 5% |
| Severity Level 2 Response | More than one missed Response in the month | 1% |
| Severity Level 2 Workaround | Each missed Workaround | 2% |
| Critical security fix availability (Section 6.2) | Each missed security fix rated Critical | 5% |
| Security Incident notification (Section 8.2) | Each late notification | 5% |

10.2 **Monthly Maximum.** The total service credits for any calendar month shall not exceed twenty-five percent (25%) of the Monthly Fee.

10.3 **Claiming Credits.** Licensor shall calculate service credits in each monthly report under Section 12. Licensee need not claim them separately. If Licensee disputes the calculation, it may notify Licensor within sixty (60) days after receiving the report, and the dispute shall be resolved under Section 16.3 of the License Agreement.

10.4 **Application.** Licensor shall apply service credits against the next invoice or pay them to Licensee in accordance with Section 6.2 of the License Agreement. Service credits are subject to Section 11.4 of the License Agreement.

## 11. CRITICAL SERVICE LEVELS

11.1 **Designation.** The following are Critical Service Levels for purposes of Section 6.4 of the License Agreement:
- Hosted Services Availability under Section 5.1;
- Severity Level 1 Response under Section 4.3;
- Severity Level 1 Workaround under Section 4.3; and
- critical security fix availability under Section 6.2.

11.2 **Failure.** A failure to meet a Critical Service Level occurs in a calendar month if, during that month, Licensor misses the applicable target on one or more occasions, or Availability falls below the commitment in Section 5.1.

## 12. REPORTING

12.1 **Monthly Report.** Licensor shall deliver the report required by Section 6.3 of the License Agreement within fifteen (15) days after the end of each calendar month to the Licensee Technical Contact and the Licensee Program Manager.

12.2 **Form of Report.** Each monthly report shall contain the following sections:

(a) **Summary:** whether each service level was met, and any Critical Service Level failure;

(b) **Support cases:** the number of cases opened, closed and open at month end, by Severity Level, with the actual Response, Workaround and Resolution time for each Severity Level 1 and Severity Level 2 case;

(c) **Availability:** Availability of the Hosted Services, with each unavailability event, its duration and cause, and all Scheduled Maintenance and emergency maintenance performed;

(d) **Security:** vulnerabilities identified in the month, by CVSS rating, security fixes released, and any Security Incidents;

(e) **Service credits:** the service credits due for the month and the calculation; and

(f) **Corrective actions:** for each missed service level, the root cause and the actions taken to prevent recurrence, cross-referenced to any CAPA opened under Section 8 of the Quality Agreement.

12.3 **Retention.** Licensor shall retain monthly reports and supporting data for the period set out in Section 12.2 of the Quality Agreement.

## 13. EXCLUSIONS

13.1 **Excluded Events.** A failure to meet a service level is excused to the extent caused by any of the following (each, an "**Excluded Event**"):
- an event of force majeure under Section 16.8 of the License Agreement, subject to Section 9.4 of this Schedule;
- Licensee's failure to provide cooperation or information required under Section 3.3 of the License Agreement or Section 3.6 of this Schedule;
- modification of the Licensed Software by anyone other than Licensor or its subcontractors;
- operation of the Licensed Software on a controller platform not identified as supported in the Documentation, unless approved by Licensor in writing; or
- failures of Licensee's own networks or internet connectivity outside the Magos Hosted Environment.

13.2 **Notice of Exclusion.** Licensor may rely on an Excluded Event only if it identifies the Excluded Event and its effect in the monthly report for the affected month.

## 14. GOVERNANCE AND REVIEW

14.1 **Service Reviews.** The customer success manager and the Licensee Program Manager shall review service level performance at least quarterly. Reviews may be held together with the quarterly quality reviews under Section 7.4 of the License Agreement.

14.2 **Annual Review.** The Parties shall review the service levels in this Schedule at least once in each contract year. Any change requires a written amendment under Section 14.3.

14.3 **Amendment.** This Schedule may be amended only by a written instrument signed by authorized representatives of both Parties, in accordance with Section 16.6 of the License Agreement. Licensor may update the escalation contacts in Section 3.5 by notice under that Section.

14.4 **Term.** This Schedule commences on the Schedule Effective Date and continues for the Term of the License Agreement and any Wind-Down Period under Section 14.7 of the License Agreement.

14.5 **Governing Law.** This Schedule is governed by the laws of the State of Delaware, in accordance with Section 16.1 of the License Agreement.

14.6 **Counterparts.** This Schedule may be executed in counterparts and by electronic signature, in accordance with Section 16.16 of the License Agreement.

---

## SIGNATURE PAGE

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the Schedule Effective Date.

**MAGOS CONTROLS, INC.**

By: ______________________________
Name: Daniel R. Ostrander
Title: Chief Executive Officer
Date: June 26, 2026

**TRAIBER LIQUID COOLING SYSTEMS, INC.**

By: ______________________________
Name: Helena V. Marcotte
Title: President and Chief Executive Officer
Date: June 29, 2026