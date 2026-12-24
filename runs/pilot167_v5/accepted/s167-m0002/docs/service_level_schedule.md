# SERVICE LEVEL SCHEDULE

**to the Software License Agreement dated March 16, 2026 between Noutor Systems, LLC and Kovound Orthopedics, Inc.**

## 1. INTRODUCTION AND DEFINITIONS

**1.1 Purpose.** This Service Level Schedule (this "**Schedule**") is the Service Level Schedule referred to in the Software License Agreement dated as of March 16, 2026 (the "**Agreement**") between Noutor Systems, LLC ("**Licensor**") and Kovound Orthopedics, Inc. ("**Licensee**"). It sets out:

(a) the availability, response and resolution commitments for the Software and the Support Services;

(b) the service credits that apply to service level failures; and

(c) Licensor's business continuity and disaster recovery obligations.

This Schedule forms part of the Agreement in accordance with Section 2.1 of the Agreement.

**1.2 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. In this Schedule:

"**Availability**" means, for a Measurement Period, the percentage calculated under Section 6.2.

"**Emergency Maintenance**" means maintenance that Licensor must perform outside a Scheduled Maintenance Window to address an urgent security vulnerability, a Security Incident or an imminent threat to the integrity or availability of the Hosted Environment.

"**Hosted Environment**" means the production instance of the Software, and the associated infrastructure, that Licensor hosts or manages for Licensee, if any, under the Order Form.

"**Incident**" means any Error, any unplanned interruption to or degradation of the Software or the Hosted Environment, and any other failure of the Software to operate as described in the Documentation.

"**Measurement Period**" means each calendar month during the Subscription Term.

"**Monthly Recurring Fees**" means one-twelfth (1/12) of the annual recurring license and support Fees payable under the Order Form for the affected Licensed Facility.

"**Priority Level**" means the priority classification assigned to an Incident under Section 4.

"**Resolution**" means one of the following:

(a) correction of the Incident by delivery of a fix, patch or configuration change that restores the affected functionality to conformance with the Documentation; or

(b) provision of a Workaround that Licensee accepts, acting reasonably, followed by a permanent correction within the time stated in Section 5.3.

"**Resolved**" has a corresponding meaning.

"**Response**" means acknowledgment of an Incident by a qualified Licensor support engineer, by telephone or by the support portal, together with assignment of a ticket number and initial triage, as further described in Section 5.1.

"**Scheduled Downtime**" means downtime of the Hosted Environment during a Scheduled Maintenance Window of which Licensor has given notice in accordance with Section 7.

"**Scheduled Maintenance Window**" has the meaning given in Section 7.1.

"**Support Desk**" means Licensor's technical support organization described in Section 3.

"**Support Hours**" means, for Priority 1 and Priority 2 Incidents, twenty-four (24) hours a day, seven (7) days a week, three hundred sixty-five (365) days a year. For Priority 3 and Priority 4 Incidents, it means 7:00 a.m. to 7:00 p.m. Eastern Time on Business Days.

"**Workaround**" means a temporary procedure or modification that restores the affected functionality without material loss of data integrity, traceability or regulatory compliance. A Workaround may be used pending a permanent correction.

## 2. SCOPE

**2.1 Coverage.** This Schedule applies to the Software deployed at each Licensed Facility during the Subscription Term. It covers both the production environment and any validation or test environment that Licensor supports under the Order Form. The service levels in Sections 4 and 5 apply to all deployments of the Software. The service levels in Sections 6, 7 and 10 apply only to the extent that Licensor hosts or manages the Software in a Hosted Environment under the Order Form.

**2.2 Relationship to the Agreement.** This Schedule supplements Section 6 of the Agreement. Service credits under this Schedule are the service credits referred to in Section 6.4 of the Agreement. The priority levels, response times and resolution targets in this Schedule are those referred to in Section 6.3 of the Agreement.

**2.3 Supported Releases.** Licensor shall provide Support Services for the current release of the Software and for the immediately preceding major release, in accordance with Section 6.2 of the Agreement. Licensor shall give Licensee at least twelve (12) months' written notice before a major release ceases to be supported.

## 3. SUPPORT DESK

**3.1 Access Channels.** Licensor shall maintain a Support Desk that Licensee's designated support contacts may reach by:

(a) a dedicated toll-free telephone number staffed by live support engineers during the applicable Support Hours;

(b) a web-based support portal available twenty-four (24) hours a day; and

(c) email to the support address notified by Licensor.

Priority 1 Incidents must be reported by telephone, followed by a ticket submitted through the support portal. Licensor shall notify Licensee in writing of the current telephone number, portal address and email address, and of any change to them.

**3.2 Designated Contacts.** Licensee may designate up to ten (10) named support contacts for each Licensed Facility, and may change its designated contacts by notice through the support portal. Licensee's designated contacts shall have received Licensor's standard administrator training or equivalent experience with the Software.

**3.3 Staffing and Language.** The Support Desk shall be staffed by Licensor employees or approved subcontractors who are trained on the Software and on the regulated manufacturing context in which Licensee uses it. Support shall be provided in English. Licensor shall maintain a sufficient number of qualified personnel to meet the service levels in this Schedule.

**3.4 Ticket Management.** Licensor shall record every reported Incident in its ticketing system and assign it a unique ticket number. Each ticket shall record the time of report, the Priority Level, all communications, the actions taken and the time of Response and Resolution. Licensee shall have read access through the support portal to all tickets relating to its deployments. On request, Licensor shall export ticket histories in a format suitable for inclusion in Licensee's quality records.

**3.5 Remote Access.** Where Licensee grants remote access to its systems for diagnostic purposes, Licensor shall:

(a) use only the secure remote access method approved by Licensee;

(b) access only the systems and data reasonably necessary to diagnose and correct the Incident; and

(c) comply with Licensee's remote access and audit logging procedures as communicated to Licensor in writing.

## 4. PRIORITY LEVELS

**4.1 Classification.** Licensee shall assign an initial Priority Level to each Incident when it reports the Incident, using the criteria below. Licensor may propose a reclassification if it reasonably believes the Incident has been misclassified. The Incident shall remain at the Priority Level assigned by Licensee until the Parties agree on reclassification or the matter is resolved under Section 12.

| Priority Level | Description |
|---|---|
| **Priority 1 (Critical)** | The Software or Hosted Environment is unavailable or inoperable in production at a Licensed Facility. Alternatively, an Incident prevents Licensee from recording, retrieving or verifying device history records, lot or serial data, or UDI data for production; causes or is reasonably likely to cause corruption or loss of Licensee Data; prevents label printing or label verification on a production line; or compromises audit trail or electronic signature functionality required under 21 C.F.R. Part 11. In each case, no Workaround is available. |
| **Priority 2 (High)** | A major function of the Software is materially impaired in production and production can continue only with material manual intervention or reduced throughput. Alternatively, a Priority 1 Incident for which a Workaround has been provided but not yet permanently corrected. |
| **Priority 3 (Medium)** | A function of the Software is impaired, or the Software does not conform to the Documentation, in a way that does not materially affect production, data integrity or regulatory compliance. Also includes any Incident affecting a validation or test environment that does not delay a scheduled go-live or validated release. |
| **Priority 4 (Low)** | A minor Incident, cosmetic defect, Documentation error, or request for information or advice. |

**4.2 Escalation of Priority.** If a Priority 2 or Priority 3 Incident is not Resolved within the applicable resolution target, Licensee may raise it by one Priority Level. The raised Priority Level then applies from the time Licensee notifies Licensor through the support portal.

## 5. RESPONSE AND RESOLUTION TARGETS

**5.1 Response Times.** Licensor shall provide a Response to each Incident within the following times, measured from Licensee's report through the channel required under Section 3.1:

| Priority Level | Response Time | Status Updates |
|---|---|---|
| Priority 1 | 30 minutes, at any time | Every 2 hours until Resolved, or as otherwise agreed |
| Priority 2 | 2 hours, at any time | Every 4 hours during Support Hours until Resolved |
| Priority 3 | 1 Business Day | Every 2 Business Days |
| Priority 4 | 2 Business Days | Weekly |

**5.2 Resolution Targets.** Licensor shall work continuously on Priority 1 Incidents, and on Priority 2 Incidents during Support Hours, until they are Resolved. Licensor shall use commercially reasonable efforts to Resolve Incidents within the following targets, measured from the time of Response:

| Priority Level | Workaround Target | Resolution Target |
|---|---|---|
| Priority 1 | 4 hours | 24 hours |
| Priority 2 | 1 Business Day | 5 Business Days |
| Priority 3 | Not applicable | 20 Business Days, or the next scheduled maintenance release, whichever is earlier |
| Priority 4 | Not applicable | Next scheduled maintenance or minor release |

**5.3 Permanent Correction.** Where an Incident is Resolved by a Workaround, Licensor shall deliver a permanent correction within the following periods after the Workaround is provided:

(a) for an Incident originally classified as Priority 1, thirty (30) days; and

(b) for an Incident originally classified as Priority 2, sixty (60) days.

In each case, the permanent correction shall be accompanied by release notes and a change impact assessment as required by Section 6.2 of the Agreement.

**5.4 Licensee Cooperation.** Licensee shall provide information reasonably requested by Licensor to reproduce and diagnose an Incident, including logs, screenshots, error messages and a description of the steps leading to the Incident. The time that elapses while Licensor is awaiting information it has reasonably requested from Licensee, and that is necessary to proceed, shall not count toward the resolution targets. Licensor shall promptly notify Licensee through the support portal when it begins and ends such a waiting period.

**5.5 Root Cause Analysis.** For each Priority 1 Incident, Licensor shall provide Licensee with a written root cause analysis within ten (10) Business Days after Resolution. Each analysis shall describe:

(a) the cause of the Incident;

(b) the Licensee Data and functions affected;

(c) the corrective actions taken; and

(d) the preventive actions Licensor will implement to prevent recurrence.

Licensor shall cooperate with Licensee's investigation of any related nonconformance or corrective and preventive action in accordance with the Quality Agreement.

## 6. AVAILABILITY

**6.1 Availability Commitment.** Licensor shall make the production Hosted Environment available to Licensee with an Availability of at least 99.9% in each Measurement Period.

**6.2 Calculation.** Availability for each Measurement Period is calculated as follows:

Availability (%) = ((Total Minutes − Excluded Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Minutes)) × 100

In this formula:

(a) "**Total Minutes**" means the total number of minutes in the Measurement Period;

(b) "**Excluded Minutes**" means minutes of Scheduled Downtime and minutes of unavailability caused by an exclusion under Section 13; and

(c) "**Downtime Minutes**" means minutes during which the production Hosted Environment is unavailable. For this purpose, the production Hosted Environment is unavailable when Authorized Users at a Licensed Facility cannot log in, or cannot record, retrieve or verify production or traceability data through the Software's core manufacturing execution and UDI functions.

Downtime begins at the earlier of Licensor's automated detection of the unavailability or Licensee's report to the Support Desk. It ends when the affected functionality is restored.

**6.3 Monitoring.** Licensor shall monitor the Hosted Environment continuously using automated tools that test application availability at intervals of no more than five (5) minutes. Licensor shall maintain monitoring records for at least the Subscription Term and shall make them available to Licensee on reasonable request. If Licensor's monitoring data and Licensee's records conflict, the Parties shall review both sets of records in good faith to determine actual Downtime Minutes.

**6.4 Emergency Maintenance.** Licensor shall give Licensee as much advance notice of Emergency Maintenance as is reasonably practicable. Licensor shall schedule Emergency Maintenance to minimize disruption to Licensee's production shifts where possible. Emergency Maintenance counts as Downtime Minutes, except to the extent required to address a vulnerability or condition caused by Licensee.

## 7. MAINTENANCE WINDOWS

**7.1 Scheduled Maintenance Windows.** Licensor may perform routine maintenance on the Hosted Environment during the following windows (each, a "**Scheduled Maintenance Window**"):

(a) a recurring window of up to four (4) hours between 12:00 a.m. and 4:00 a.m. Eastern Time on the first Sunday of each calendar month; and

(b) such other windows as Licensee approves in writing in advance.

Scheduled Downtime shall not exceed eight (8) hours in any Measurement Period.

**7.2 Notice.** Licensor shall give Licensee at least ten (10) Business Days' prior written notice of each Scheduled Maintenance Window. The notice shall include a description of the maintenance to be performed and its expected duration. Where the maintenance involves deployment of an Update to Licensee's production environment, it shall proceed only in accordance with Section 6.2 of the Agreement and the change control process in the Quality Agreement.

**7.3 Production Coordination.** On Licensee's request made at least five (5) Business Days in advance, Licensor shall reschedule a Scheduled Maintenance Window that would conflict with a planned production campaign, validation run, regulatory inspection or other critical event at a Licensed Facility, at no additional charge.

## 8. SERVICE CREDITS

**8.1 Availability Credits.** If Availability in any Measurement Period falls below the commitment in Section 6.1, Licensee shall be entitled to a service credit equal to the following percentage of the Monthly Recurring Fees for the affected Licensed Facility:

| Availability in Measurement Period | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% | 30% |

**8.2 Response and Resolution Credits.** If Licensor fails to meet a Response Time or Resolution Target for a Priority 1 or Priority 2 Incident, Licensee shall be entitled to a service credit equal to the following percentage of the Monthly Recurring Fees for the affected Licensed Facility:

| Failure | Service Credit per Incident |
|---|---|
| Priority 1 Response Time missed | 3% |
| Priority 1 Resolution Target missed | 5%, plus 2% for each additional 24-hour period until Resolved |
| Priority 2 Response Time missed | 1% |
| Priority 2 Resolution Target missed | 2%, plus 1% for each additional 5 Business Days until Resolved |

**8.3 Maximum Credits.** The total service credits under Sections 8.1 and 8.2 for any Measurement Period shall not exceed forty percent (40%) of the Monthly Recurring Fees for the affected Licensed Facility for that Measurement Period.

**8.4 Claiming Credits.** Licensor shall identify all service level failures and the resulting service credits in the monthly report delivered under Section 11.1. Licensee may also claim a service credit by notice through the support portal within sixty (60) days after the end of the Measurement Period in which the failure occurred. Licensor shall not deny a service credit because Licensee did not claim it, where the failure is shown in Licensor's own monitoring or ticketing records.

**8.5 Application of Credits.** In accordance with Section 6.4 of the Agreement, service credits shall be applied against the next invoice for Fees. If no further invoice will be issued under the Order Form because the Subscription Term has ended or the Order Form has been terminated, Licensor shall pay the amount of any accrued service credits to Licensee within thirty (30) days.

**8.6 Nature of Credits.** The Parties agree that service credits are a price adjustment reflecting the reduced value of the Support Services and the Hosted Environment. Service credits are not a penalty.

## 9. CHRONIC SERVICE LEVEL FAILURE

**9.1 Definition.** A "**Chronic Service Level Failure**" occurs if any of the following happens:

(a) Availability falls below 99.5% in any three (3) Measurement Periods within any rolling period of six (6) consecutive Measurement Periods;

(b) Availability falls below 98.0% in any single Measurement Period; or

(c) Licensor fails to meet the Resolution Target for three (3) or more Priority 1 Incidents within any rolling period of six (6) consecutive Measurement Periods.

**9.2 Remediation Plan.** Within ten (10) Business Days after a Chronic Service Level Failure, Licensor shall deliver to Licensee a written remediation plan. The plan shall identify the causes of the failure and the measures Licensor will take to prevent recurrence. Licensor shall implement the plan at its own cost.

**9.3 Termination Right.** A Chronic Service Level Failure is a material breach of the Agreement. In that event, Licensee may terminate the affected Order Form under Section 14.3 of the Agreement. For this purpose, the cure period in Section 14.3 is deemed satisfied if a further service level failure of the kind described in Section 9.1 occurs within the ninety (90) days following delivery of the remediation plan. Section 14.6 of the Agreement applies to any such termination.

## 10. BUSINESS CONTINUITY AND DISASTER RECOVERY

**10.1 Business Continuity Plan.** Licensor shall maintain a written business continuity and disaster recovery plan (the "**BC/DR Plan**") covering the Hosted Environment, the Support Desk and the personnel and facilities needed to perform the Support Services. The BC/DR Plan shall be consistent with industry standards for providers of regulated manufacturing software. Licensor shall:

(a) review and update the BC/DR Plan at least annually; and

(b) provide a summary of the BC/DR Plan to Licensee on request.

**10.2 Recovery Objectives.** In the event of a disaster or other event that renders the primary Hosted Environment unavailable, Licensor shall restore the production Hosted Environment as follows:

| Objective | Commitment |
|---|---|
| Recovery Time Objective (RTO) | 4 hours from declaration of a disaster |
| Recovery Point Objective (RPO) | 15 minutes of Licensee Data |

**10.3 Backups.** Licensor shall:

(a) take incremental backups of Licensee Data in the Hosted Environment at least every fifteen (15) minutes;

(b) take full backups at least daily;

(c) retain daily backups for at least thirty-five (35) days and monthly backups for at least the Subscription Term;

(d) store backups in a geographically separate data center located in the United States, encrypted in accordance with Section 13.3 of the Agreement; and

(e) test restoration from backup at least quarterly.

Backup retention under this Section 10.3 does not limit Licensor's obligations under Section 13.5 of the Agreement.

**10.4 Testing.** Licensor shall test the BC/DR Plan, including a failover of the production Hosted Environment to the secondary site, at least once in each twelve (12) month period. Licensor shall provide Licensee with a written summary of the test results, including any deficiencies identified and the corrective actions taken, within thirty (30) days after each test. Licensee may observe a test on reasonable notice.

**10.5 Local Continuity.** Licensor shall document and support a local operation mode or contingency procedure for each Licensed Facility. This mode or procedure shall allow Licensee to continue recording production and traceability data during an outage of the Hosted Environment or of the network connection to it, and to reconcile that data into the Software once service is restored. The procedure shall be described in the Documentation and included in the validation documentation package referred to in Section 5.8 of the Agreement.

**10.6 Force Majeure.** In accordance with Section 18.2 of the Agreement, a Force Majeure Event does not excuse Licensor from its obligations under this Section 10.

## 11. REPORTING AND SERVICE REVIEWS

**11.1 Monthly Reports.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a service level report. The report shall set out:

(a) Availability for the Measurement Period, with Downtime Minutes and Excluded Minutes itemized;

(b) the number of Incidents reported, by Priority Level and Licensed Facility;

(c) Response and Resolution performance against the targets in Section 5;

(d) all Incidents open at the end of the Measurement Period and their status;

(e) any service level failures and the resulting service credits;

(f) Scheduled Downtime and Emergency Maintenance performed; and

(g) any Security Incidents notified during the Measurement Period, by reference to the notifications made under Section 13.4 of the Agreement.

**11.2 Quarterly Service Reviews.** The Parties' designated service managers shall meet, in person or by videoconference, at least once each calendar quarter to review:

(a) service performance;

(b) trends in Incidents;

(c) the status of remediation plans and root cause analyses;

(d) the upcoming Update roadmap and its anticipated validation impact; and

(e) any proposed changes to this Schedule.

Licensor shall prepare and circulate minutes within five (5) Business Days after each review.

**11.3 Annual Review.** At the fourth quarterly review in each year of the Subscription Term, the Parties shall consider in good faith whether the service levels in this Schedule remain appropriate for Licensee's use of the Software. Any change shall be made only in accordance with Section 15.1.

## 12. ESCALATION

**12.1 Escalation Path.** If Licensee is not satisfied with the progress of an Incident, it may escalate the Incident to the levels below, after the time stated, measured from the time of Response:

| Level | Licensor Contact | Priority 1 | Priority 2 | Priority 3 and 4 |
|---|---|---|---|---|
| 1 | Support Desk Manager | 2 hours | 1 Business Day | 5 Business Days |
| 2 | Director, Customer Support | 4 hours | 2 Business Days | 10 Business Days |
| 3 | Vice President, Customer Operations | 8 hours | 5 Business Days | 20 Business Days |
| 4 | Chief Technology Officer | 24 hours | 10 Business Days | Not applicable |

Licensor shall provide Licensee with current names, telephone numbers and email addresses for each escalation contact and shall update them promptly upon any change.

**12.2 Disputes.** Any dispute about the classification of an Incident, the calculation of Availability or the amount of a service credit that is not resolved by the escalation path in Section 12.1 shall be resolved in accordance with Section 17.3 of the Agreement.

## 13. EXCLUSIONS

**13.1 Excluded Causes.** Consistent with Section 6.5 of the Agreement, the service levels in this Schedule do not apply to any failure, and Downtime Minutes do not include any unavailability, to the extent caused by any of the following:

(a) modifications to the Software not made or authorized by Licensor;

(b) use of the Software other than in accordance with the Documentation;

(c) hardware, software or networks not supplied by Licensor and not meeting the minimum system requirements in the Documentation, including Licensee's local network and internet connectivity;

(d) Licensee's failure to deploy, within a reasonable time, an Update that Licensor made available to correct the Error;

(e) Scheduled Downtime performed in accordance with Section 7; or

(f) a suspension permitted by the Agreement.

**13.2 Burden.** Licensor bears the burden of showing that an exclusion under Section 13.1 applies. Licensor shall identify the relevant exclusion in the applicable ticket or monthly report.

**13.3 Continued Support.** An exclusion under Section 13.1 relieves Licensor only of the service level commitment. It does not relieve Licensor of its obligation to use commercially reasonable efforts to help Licensee restore operation of the Software. Where the cause falls under Section 13.1(a), (b) or (c), Licensor may charge for that assistance at its then-current time and materials rates, provided it first notifies Licensee and obtains Licensee's approval.

## 14. VALIDATED ENVIRONMENT

**14.1 Change Impact.** Every fix, patch or Update that Licensor delivers to Resolve an Incident shall be accompanied by the release notes and change impact assessment required by Section 6.2 of the Agreement. The timing of its deployment in Licensee's validated production environment shall be governed by the change control process in the Quality Agreement.

**14.2 Validation Time.** The following time shall not count toward the resolution targets in Section 5.2:

(a) time reasonably required by Licensee to validate a permanent correction before production deployment, provided Licensor has delivered the correction and supporting documentation within the applicable target; and

(b) time reasonably required by Licensee to validate a Workaround before use.

The time required by Licensor to provide the correction or Workaround continues to count.

**14.3 Records.** Licensor shall retain all ticket records, root cause analyses, monitoring records and BC/DR test summaries relating to Licensee for at least the Term plus two (2) years. Licensor shall make them available to Licensee and to Governmental Authorities in accordance with Section 16.2 of the Agreement and the Quality Agreement.

## 15. GENERAL

**15.1 Amendment.** This Schedule may be amended only in accordance with Section 18.5 of the Agreement.

**15.2 Additional Licensed Facilities.** When an additional Licensed Facility is added under an Order Form, this Schedule applies to that Licensed Facility from its go-live date. Before that date, the Priority 3 service levels apply to Incidents affecting implementation and validation environments for that Licensed Facility, unless the Order Form provides otherwise.

**15.3 Service Managers.** Each Party shall designate a service manager responsible for the day-to-day administration of this Schedule. Each Party shall notify the other of its service manager in writing and may replace its service manager on written notice.

*[Signature page follows.]*

---

## SIGNATURE PAGE

Acknowledged and agreed as of March 16, 2026, as the Service Level Schedule under the Agreement.

**NOUTOR SYSTEMS, LLC**

By: ______________________________

Name: Daniel R. Hathaway

Title: Chief Executive Officer

**KOVOUND ORTHOPEDICS, INC.**

By: ______________________________

Name: Margaret L. Osterholt

Title: Chief Operating Officer