# CELLTRACE SERVICE LEVEL SCHEDULE

**Dregor Systems LLC / Fainind Battery Recovery, Inc.**

**Schedule Effective Date:** February 1, 2024

This CellTrace Service Level Schedule (this "**Schedule**") is issued by Dregor Systems LLC ("**Licensor**") under the Software License Agreement between Licensor and Fainind Battery Recovery, Inc. ("**Licensee**") dated as of February 1, 2024 (as amended from time to time, the "**Agreement**"). Section 4.1 of the Agreement incorporates this Schedule into the Agreement, and it forms part of the Agreement.

## 1. INTRODUCTION AND DEFINITIONS

**1.1 Scope.** This Schedule sets out:

(a) Licensor's availability commitment for the hosted Platform;

(b) the scheduled maintenance rules referred to in Section 4.4 of the Agreement;

(c) the service credits and other remedies referred to in Section 4.3 of the Agreement;

(d) the support services and the response and resolution targets referred to in Section 4.2 of the Agreement; and

(e) the recovery point and recovery time objectives referred to in Section 7.6 of the Agreement.

**1.2 Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given to them in the Agreement.

**1.3 Schedule Definitions.** In this Schedule, the following terms have the following meanings:

"**Available**" means that the Production Environment is accessible to Authorized Users over the internet through the supported web interface and APIs, and that the Core Functions are operating materially in accordance with the Documentation. "**Availability**" has a corresponding meaning.

"**Core Functions**" means the following functions of the hosted Platform:

(a) user authentication and login;

(b) receipt, ingestion and storage of data transmitted by the Plant Connector;

(c) transmission of setpoints, recipes and process-control instructions to the Plant Connector;

(d) the creation, retrieval and update of traceability, chain-of-custody and lot genealogy records; and

(e) the compilation, validation and submission functions of the CellTrace Battery Passport module.

"**Downtime**" means any period of one (1) minute or longer during which the Production Environment is not Available, other than Excluded Downtime.

"**Emergency Maintenance**" means maintenance that Licensor must perform on short notice to address a critical security vulnerability, an imminent threat to the integrity of the Platform or Licensee Data, or a condition that is causing or is likely to cause Downtime.

"**Excluded Downtime**" has the meaning given in Section 4.1.

"**Maintenance Window**" has the meaning given in Section 3.1.

"**Monthly Availability**" means the percentage calculated under Section 2.2 for a calendar month.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect for the Subscription Year in which the relevant calendar month falls.

"**Production Environment**" means the production instance of the hosted Platform used by Licensee for the Licensed Facilities. It excludes any test, staging, sandbox or training environment.

"**Resolution**" means that Licensor has corrected the Incident, or has provided a workaround that restores the affected functionality in all material respects so that the Incident no longer meets the criteria of its original Severity Level. A workaround resolves an Incident only for the purpose of the resolution target for its original Severity Level. Licensor shall continue to work toward a permanent correction under Section 8.5.

"**Incident**" means any failure of the Platform, including the Plant Connector, to operate materially in accordance with the Documentation, or any Downtime, that is reported by Licensee or detected by Licensor.

"**Response**" means that a qualified member of Licensor's support staff has acknowledged an Incident to Licensee's reporting contact, assigned a ticket number, confirmed the Severity Level and begun active work on the Incident.

"**Service Credit**" means a credit calculated under Section 6.

"**Severity Level**" means the classification of an Incident under Section 8.3.

"**Support Hours**" has the meaning given in Section 8.2.

## 2. AVAILABILITY

**2.1 Availability Commitment.** Licensor shall make the Production Environment Available for at least 99.5% of each calendar month (the "**Availability Commitment**").

**2.2 Calculation.** Monthly Availability shall be calculated as follows:

Monthly Availability (%) = ((Total Minutes − Excluded Downtime Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Downtime Minutes)) × 100

In this formula:

(a) "**Total Minutes**" means the total number of minutes in the calendar month;

(b) "**Excluded Downtime Minutes**" means the total number of minutes of Excluded Downtime in the calendar month; and

(c) "**Downtime Minutes**" means the total number of minutes of Downtime in the calendar month.

**2.3 Partial Unavailability.** The Production Environment is not Available during any period in which:

(a) one or more Core Functions is unavailable to all Authorized Users at one or more Licensed Facilities; or

(b) the hosted Platform cannot receive data from, or transmit instructions to, the Plant Connector at one or more Licensed Facilities because of a fault in the hosted Platform or in Licensor's network.

A period of degraded performance in which a Core Function remains usable is treated as an Incident under Section 8 and is not Downtime, unless response times for the affected Core Function exceed ten (10) times the baseline response time stated in the Documentation for a continuous period of fifteen (15) minutes or longer.

**2.4 First Partial Month.** For any calendar month in which a Licensed Facility first goes live, the Availability Commitment applies to that Licensed Facility from the date of acceptance under Section 3.3 of the Agreement, and Total Minutes for that facility shall be counted from that date.

## 3. SCHEDULED MAINTENANCE

**3.1 Maintenance Windows.** Licensor may perform scheduled maintenance on the Production Environment during the following windows (each, a "**Maintenance Window**"):

(a) a standing weekly window from 1:00 a.m. to 5:00 a.m. Pacific Time each Sunday; and

(b) up to four (4) additional windows in each calendar year, each not exceeding six (6) hours, for major version releases or infrastructure changes, scheduled on dates agreed with Licensee's technical contacts.

**3.2 Notice.** Licensor shall give Licensee's technical contacts:

(a) at least three (3) Business Days' written notice of any maintenance in a standing weekly window that Licensor expects to cause the Production Environment to be unavailable; and

(b) at least fifteen (15) Business Days' written notice of any additional window under Section 3.1(b).

Each notice shall describe the work to be performed, its expected duration and the Core Functions expected to be affected. Where the work includes an Update requiring changes to Licensee's plant control interfaces or hardware, the notice period in Section 3.7 of the Agreement also applies.

**3.3 Production Schedules.** Licensee may notify Licensor of planned production campaigns, regulatory submission deadlines or audits at a Licensed Facility. Licensor shall use commercially reasonable efforts to reschedule any additional window under Section 3.1(b) that would coincide with them, in accordance with Section 4.4 of the Agreement.

**3.4 Annual Cap.** Scheduled maintenance that makes the Production Environment unavailable shall not exceed thirty (30) hours in any Subscription Year. Any unavailability for scheduled maintenance beyond that total is Downtime.

**3.5 Emergency Maintenance.** Licensor may perform Emergency Maintenance outside a Maintenance Window. Licensor shall give Licensee's technical contacts as much advance notice as is reasonably practicable, and in any event shall notify them by email and through the support portal no later than the start of the Emergency Maintenance. Unavailability during Emergency Maintenance is Downtime, except as provided in Section 4.1(b).

**3.6 Plant Connector Continuity.** During any maintenance, the Plant Connector shall continue to operate in the local fail-safe mode described in Section 8.2(d) of the Agreement. When the Production Environment becomes Available again, the Plant Connector shall transmit the data it buffered during the maintenance.

## 4. EXCLUDED DOWNTIME

**4.1 Exclusions.** "**Excluded Downtime**" means unavailability of the Production Environment to the extent caused by any of the following:

(a) scheduled maintenance performed within a Maintenance Window and noticed in accordance with Section 3.2, up to the annual cap in Section 3.4;

(b) Emergency Maintenance to apply a security patch for a vulnerability rated critical, up to a total of four (4) hours in any calendar month, where the vulnerability was not caused by Licensor's failure to apply a patch previously made available by its suppliers;

(c) a Force Majeure Event under Section 16.7 of the Agreement, except to the extent the unavailability would have been avoided had Licensor complied with its business continuity and disaster recovery procedures under Section 8.1 of the Agreement;

(d) failures of Licensee's hardware, operating systems, plant control systems, local networks or internet connectivity, or of any equipment or service that Licensee is required to provide under Section 3.4(a) of the Agreement;

(e) acts or omissions of Licensee, its Affiliates or Authorized Users, including use of the Platform in breach of Section 2.5 of the Agreement or contrary to the Documentation, or failure to install a Plant Connector Update within thirty (30) days after Licensor made it available with notice that it was required to maintain Availability;

(f) suspension of access in accordance with Section 5.7 of the Agreement; and

(g) Licensee's written request that Licensor take the Production Environment, or any part of it, offline.

**4.2 Licensor Responsibility.** Unavailability caused by Licensor's subcontractors or hosting providers, including any Subprocessor listed in the DPA, is not Excluded Downtime unless it falls within Section 4.1(c).

**4.3 Burden.** Licensor shall identify in its monthly report under Section 5.2 each period it treats as Excluded Downtime and the exclusion on which it relies.

## 5. MEASUREMENT AND REPORTING

**5.1 Monitoring.** Licensor shall monitor Availability using automated synthetic transactions that test each Core Function from at least two (2) geographically separate monitoring locations in the United States at intervals of no more than one (1) minute. The Production Environment is treated as not Available when the synthetic transactions for a Core Function fail from both monitoring locations. Licensor shall also take into account Incidents reported by Licensee that are confirmed by Licensor's logs.

**5.2 Monthly Reports.** Within ten (10) Business Days after the end of each calendar month, Licensor shall deliver to Licensee's technical contacts a written service report that includes:

(a) the Monthly Availability for the month, in total and for each Licensed Facility;

(b) the start time, end time, duration and root cause of each period of Downtime;

(c) each period of Excluded Downtime and the exclusion relied on;

(d) the number of Incidents opened and resolved in the month by Severity Level, and Licensor's performance against the response and resolution targets in Section 8.4;

(e) the status of each open Severity 1 and Severity 2 Incident;

(f) the results of any backup restoration tests conducted in the month under Section 10.3; and

(g) any Service Credit due for the month.

**5.3 Status Page.** Licensor shall maintain an online status page, accessible to Authorized Users, that shows the current status of each Core Function and of scheduled and Emergency Maintenance.

**5.4 Records.** Licensor shall retain the monitoring data used to calculate Monthly Availability for at least twenty-four (24) months and shall make it available to Licensee on reasonable request to verify any report.

**5.5 Disputes.** If Licensee disputes any Monthly Availability figure or Service Credit calculation, it shall notify Licensor in writing within sixty (60) days after receiving the relevant monthly report. The Parties' technical contacts and Licensor's service delivery manager shall meet within ten (10) Business Days to review the monitoring data. Any dispute that is not resolved at that meeting shall be escalated under Section 11.

## 6. SERVICE CREDITS

**6.1 Credit Table.** If Monthly Availability in any calendar month falls below the Availability Commitment, Licensee shall be entitled to a Service Credit equal to the following percentage of the Monthly Fee for that month:

| Monthly Availability | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.5% but at least 99.0% | 5% |
| Less than 99.0% but at least 98.0% | 10% |
| Less than 98.0% but at least 97.0% | 15% |
| Less than 97.0% but at least 95.0% | 20% |
| Less than 95.0% | 30% |

**6.2 Single Downtime Event.** In addition to any Service Credit under Section 6.1, if any single period of Downtime lasts more than eight (8) consecutive hours, Licensee shall be entitled to a further Service Credit of five percent (5%) of the Monthly Fee for the month in which that Downtime began.

**6.3 Monthly Maximum.** The total Service Credits for any calendar month shall not exceed forty percent (40%) of the Monthly Fee for that month.

**6.4 Application.** Licensor shall apply Service Credits automatically, without the need for a claim by Licensee, to the next invoice for the Annual License Fee issued after the month in which the credit accrues. If no further invoice is due, including because the Agreement has expired or been terminated, Licensor shall pay the amount of any accrued and unapplied Service Credit to Licensee within thirty (30) days after the end of the Term. If Licensor fails to identify a Service Credit in its monthly report, Licensee may claim it by written notice within the period stated in Section 5.5.

**6.5 Relationship to Other Rights.** Service Credits are a price adjustment reflecting the reduced value of the Platform during the relevant month and are not a penalty. In accordance with Section 4.3 of the Agreement, the remedies in this Schedule are without prejudice to Licensee's rights under Section 12.3 of the Agreement. Service Credits count toward Licensor's aggregate liability under Section 11.3 of the Agreement as provided in Section 11.5 of the Agreement.

**6.6 Licensee Default.** Licensee's entitlement to Service Credits is not affected by any amount disputed in good faith under Section 5.5 of the Agreement.

## 7. CHRONIC AVAILABILITY FAILURE

**7.1 Termination Right.** If Monthly Availability falls below the Availability Commitment in any three (3) calendar months within any period of six (6) consecutive calendar months, Licensee may terminate the Agreement under Section 12.3 of the Agreement.

**7.2 Exercise.** Licensee may exercise the right in Section 7.1 by written notice given in accordance with Section 16.1 of the Agreement within ninety (90) days after receiving the monthly report for the third month in which the Availability Commitment was missed. Termination takes effect on the date stated in Licensee's notice, which shall be no earlier than the date of the notice.

**7.3 Consequences.** On termination under Section 7.1:

(a) Licensor shall refund any prepaid Annual License Fee for the period after the effective date of termination, as provided in Section 12.5 of the Agreement;

(b) Licensor shall pay any accrued and unapplied Service Credits in accordance with Section 6.4; and

(c) Licensee may request continued access and transition assistance under Section 12.6 of the Agreement.

**7.4 Remediation Plan.** If Monthly Availability falls below the Availability Commitment in any two (2) consecutive calendar months, Licensor shall, within fifteen (15) Business Days after delivering the monthly report for the second of those months, deliver to Licensee a written remediation plan identifying the root causes of the Downtime and the corrective actions and target dates Licensor will implement. Delivery or performance of a remediation plan does not affect Licensee's rights under Section 7.1.

## 8. SUPPORT SERVICES

**8.1 Support Channels.** Licensor shall provide technical support through:

(a) its online support portal, available twenty-four (24) hours a day, seven (7) days a week;

(b) email to the support address published in the Documentation; and

(c) a dedicated telephone support line for Severity 1 and Severity 2 Incidents, staffed twenty-four (24) hours a day, seven (7) days a week.

**8.2 Support Hours.** Standard support for Severity 3 and Severity 4 Incidents is provided from 6:00 a.m. to 6:00 p.m. Pacific Time on Business Days ("**Support Hours**"). Support for Severity 1 and Severity 2 Incidents is provided twenty-four (24) hours a day, seven (7) days a week.

**8.3 Severity Levels.** Licensee shall assign an initial Severity Level to each Incident it reports, using the following criteria. Licensor may propose a different Severity Level by reference to these criteria, and if the Parties disagree the higher Severity Level applies until the matter is resolved by escalation under Section 11.

| Severity Level | Criteria |
|---|---|
| Severity 1 (Critical) | Downtime; or a failure of the Process Control module or the Plant Connector that prevents the transmission of setpoints or process-control instructions, or forces any Licensed Facility into local fail-safe mode, other than during scheduled maintenance; or any Incident that creates a risk to safe operation of process equipment or to the integrity of Licensee Data. |
| Severity 2 (High) | A Core Function is materially impaired but remains usable, or a material function of a licensed module is unavailable with no reasonable workaround, including any failure that prevents a Battery Passport submission due within five (5) Business Days. |
| Severity 3 (Medium) | A non-critical function is impaired, or a material function is impaired but a reasonable workaround exists. |
| Severity 4 (Low) | A cosmetic defect, documentation error, general question or request for enhancement. |

**8.4 Response and Resolution Targets.** Licensor shall meet the following targets for each Incident. Response targets run from the time the Incident is reported by Licensee through any channel in Section 8.1 or detected by Licensor's monitoring, whichever is earlier. Targets for Severity 3 and Severity 4 Incidents run only during Support Hours.

| Severity Level | Response Target | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 30 minutes | Every 1 hour | 4 hours |
| Severity 2 | 2 hours | Every 4 hours | 1 Business Day |
| Severity 3 | 1 Business Day | Every 2 Business Days | 10 Business Days |
| Severity 4 | 2 Business Days | On request | Next scheduled release, or as agreed |

**8.5 Continuous Effort and Permanent Correction.** For Severity 1 Incidents, Licensor shall work continuously, twenty-four (24) hours a day, until Resolution. Where an Incident is resolved by a workaround, Licensor shall deliver a permanent correction:

(a) within ten (10) Business Days for an Incident originally classified as Severity 1; and

(b) within the next scheduled maintenance release, and in any event within thirty (30) days, for an Incident originally classified as Severity 2.

**8.6 Root-Cause Analysis.** For each Severity 1 Incident, Licensor shall deliver a written root-cause analysis to Licensee's technical contacts within ten (10) Business Days after Resolution, describing the cause, the impact on each Licensed Facility, the corrective action taken and the measures Licensor will take to prevent recurrence. Where an Incident is also a Security Incident, the reporting obligations in Section 8.4 of the Agreement also apply.

**8.7 Technical Contacts.** In accordance with Section 4.2 of the Agreement, Licensee may designate up to six (6) technical contacts who are authorized to submit support requests. Licensee may change its technical contacts by notice through the support portal. Any Authorized User may report a Severity 1 Incident by telephone, and Licensor shall accept the report.

**8.8 Licensee Cooperation.** To facilitate Resolution, Licensee shall provide reasonably available information about each Incident, including a description of the symptoms, affected Licensed Facilities, relevant error messages and logs, and, for Plant Connector Incidents, reasonable remote access to the Plant Connector host in accordance with Section 3.4(b) of the Agreement. A target is suspended for any period during which Licensor is waiting for information or access that it has requested from Licensee and that is necessary to continue work on the Incident.

**8.9 Exclusions from Support.** Licensor is not obligated to provide support under this Section 8 for problems caused by modifications to the Platform made by anyone other than Licensor or its subcontractors, or for Licensee's plant control systems or hardware, except to the extent of their interface with the Plant Connector. Licensor shall nonetheless use commercially reasonable efforts to assist Licensee in diagnosing whether an Incident originates in the Platform or in Licensee's systems.

## 9. PLANT CONNECTOR SUPPORT

**9.1 Health Monitoring.** Licensor shall monitor the connection status and health telemetry of each Plant Connector instance that is connected to the hosted Platform. If a production Plant Connector instance stops communicating with the hosted Platform for more than ten (10) minutes, Licensor shall open an Incident and notify Licensee's technical contacts.

**9.2 Standby Instances.** Licensor shall support the failover of each Licensed Facility's production Plant Connector instance to its standby instance, as listed in Schedule 1 to the Agreement, in accordance with the procedures in the Documentation. Licensor shall assist with the failover on request as part of the handling of the related Incident.

**9.3 Version Support.** Licensor shall support the current major version of the Plant Connector and the immediately preceding major version. Licensor shall give Licensee at least twelve (12) months' written notice before ending support for any major version that Licensee is running at a Licensed Facility.

**9.4 Security Updates.** Licensor shall make security Updates for the Plant Connector available in accordance with Section 8.2 of the Agreement. At Licensee's request, Licensor shall install security Updates remotely at a time agreed with Licensee's technical contacts to avoid disruption to production.

**9.5 On-Site Assistance.** Where a Severity 1 Incident affecting the Plant Connector cannot be resolved remotely within the Resolution target, Licensor shall, at Licensee's request, dispatch qualified personnel to the affected Licensed Facility as soon as reasonably practicable. Licensee shall reimburse reasonable, pre-approved travel expenses for that visit unless the Incident resulted from a defect in the Platform.

## 10. BACKUP AND RECOVERY

**10.1 Backups.** Licensor shall perform backups of Licensee Data stored in the hosted Platform in accordance with Section 7.6 of the Agreement. Backups shall be encrypted and stored in a geographically separate data center located in the United States.

**10.2 Recovery Objectives.** In the event of a failure of the Production Environment requiring restoration from backup or failover to a secondary site, Licensor shall meet the following objectives:

| Objective | Commitment |
|---|---|
| Recovery Point Objective (maximum period of data loss) | 1 hour for transactional and traceability records; 24 hours for analytics and reporting data |
| Recovery Time Objective (maximum time to restore the Core Functions) | 8 hours |

Data buffered by a Plant Connector during the recovery period shall be transmitted to the restored Production Environment once it is Available and is not treated as lost for the purpose of the Recovery Point Objective.

**10.3 Testing.** Licensor shall test restoration from backup of a representative data set at least quarterly and shall test failover to its secondary site at least annually. Licensor shall report the results in its monthly report under Section 5.2 and shall provide a summary of its annual disaster recovery test to Licensee on request.

**10.4 Restoration Requests.** Where Licensee Data is lost or corrupted through the act or omission of Licensee or an Authorized User, Licensee may request restoration from the most recent available backup. Licensor shall complete the restoration within two (2) Business Days after the request. The first two (2) such restorations in each Subscription Year are included in the Annual License Fee; further restorations are chargeable at Licensor's then-current professional services rates. Restoration of Licensee Data lost or corrupted through Licensor's breach is governed by Section 11.2 of the Agreement and is not chargeable.

## 11. ESCALATION

**11.1 Escalation Path.** Either Party may escalate an Incident that has not been resolved within its target, or any dispute under this Schedule, through the following levels:

| Level | Licensor | Licensee |
|---|---|---|
| 1 | Support Team Lead | Designated technical contact |
| 2 | Service Delivery Manager | Vice President, Operations Technology |
| 3 | Vice President, Customer Operations | Chief Operating Officer |
| 4 | Chief Executive Officer | President and Chief Executive Officer |

**11.2 Timing.** For a Severity 1 Incident, escalation to Level 2 occurs automatically if Resolution has not been achieved within two (2) hours after Response, and to Level 3 if Resolution has not been achieved within the Resolution target. For other matters, a Party may escalate to the next level if the matter has not been resolved within five (5) Business Days after it was raised at the current level.

**11.3 Effect.** Escalation under this Section 11 does not suspend or extend any target in this Schedule and does not limit either Party's rights under the Agreement, including its rights under Section 12 of the Agreement.

## 12. SERVICE REVIEWS

**12.1 Quarterly Reviews.** Within thirty (30) days after the end of each calendar quarter, Licensor's Service Delivery Manager and Licensee's Vice President, Operations Technology, or their delegates, shall meet, in person or by video conference, to review:

(a) Availability and support performance for the quarter;

(b) open Incidents, root-cause analyses and remediation plans;

(c) scheduled maintenance and the Update roadmap for the following two (2) quarters, including any Updates affecting plant control interfaces;

(d) planned changes to Licensee's production schedules or plant control environment; and

(e) results of backup, restoration and disaster recovery testing.

**12.2 Annual Review.** As part of the review following the end of each Subscription Year, the Parties shall review the Core Functions and Severity Level criteria in light of any changes to the licensed modules or the Licensed Facilities. Any agreed change to this Schedule shall be made by written amendment under Section 16.5 of the Agreement.

**12.3 Service Delivery Manager.** Licensor shall designate a named Service Delivery Manager who is familiar with the Licensed Facilities and is responsible for Licensor's performance under this Schedule. Licensor shall give Licensee at least fifteen (15) Business Days' written notice of any change of Service Delivery Manager, except where the change results from the individual's departure from Licensor.

## 13. GENERAL

**13.1 Additional Licensed Facilities.** When a facility is added to Schedule 1 to the Agreement by a written amendment under Section 3.6 of the Agreement, this Schedule applies to the new Licensed Facility from the date of its acceptance under Section 3.3 of the Agreement, unless the amendment provides otherwise.

**13.2 Non-Production Environments.** Licensor shall use commercially reasonable efforts to keep any test, staging, sandbox or training environment provided to Licensee available during Support Hours. The Availability Commitment and Service Credits do not apply to those environments.

**13.3 Communications.** Operational communications under this Schedule, including maintenance notices, monthly reports and Incident updates, may be given by email to Licensee's technical contacts and through the support portal. Notices of termination, and notices under Sections 5.5 and 7.2, shall be given in accordance with Section 16.1 of the Agreement.

**13.4 Changes to This Schedule.** Licensor may not change this Schedule unilaterally. This Schedule may be amended only in accordance with Section 16.5 of the Agreement.

**13.5 Term.** This Schedule takes effect on the Schedule Effective Date and remains in effect for the Term, including during any period of continued access under Section 12.6 of the Agreement.

---

Issued by Licensor and acknowledged by Licensee as of the Schedule Effective Date.

**DREGOR SYSTEMS LLC**

By: ______________________________
Name: Marcus T. Ellison
Title: Chief Executive Officer

**FAININD BATTERY RECOVERY, INC.**

By: ______________________________
Name: Priya Halvorsen
Title: President and Chief Executive Officer