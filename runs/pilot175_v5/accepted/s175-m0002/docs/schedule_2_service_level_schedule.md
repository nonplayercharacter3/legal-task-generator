# SCHEDULE 2

## SERVICE LEVEL SCHEDULE

**to the Software License Agreement dated as of February 1, 2025 between Doutal Systems, LLC and Gaivan Therapeutics, Inc.**

## 1. INTRODUCTION, DEFINITIONS AND SCOPE

**1.1 Purpose.** This Service Level Schedule forms part of the Software License Agreement dated as of February 1, 2025 (the "**Agreement**") between Doutal Systems, LLC ("**Licensor**") and Gaivan Therapeutics, Inc. ("**Licensee**"). It sets out:

(a) the service levels that Licensor shall meet in providing the Hosted Services and Support Services for the VigilCore pharmacovigilance and safety case-management platform;

(b) the service credits that apply if Licensor fails to meet those service levels; and

(c) the circumstances in which Licensee may terminate the Agreement under Section 12.5 of the Agreement.

**1.2 Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. In this Schedule, the following terms have the meanings set out below.

"**Availability**" means the percentage of time during a calendar month in which the Production Environment is Available, calculated in accordance with Section 2.2.

"**Available**" means that Authorized Users can log in to the Production Environment and use the core functions of the Licensed Software in all material respects in accordance with the Documentation. The core functions are case intake, case data entry, medical review, workflow routing, and the generation and transmission of individual case safety reports through the Regulatory Submissions module.

"**Chronic Failure**" has the meaning given in Section 5.1.

"**Downtime**" means any period, measured in minutes, during which the Production Environment is not Available, other than Excluded Downtime.

"**Error**" means any failure of the Licensed Software or the Hosted Services to perform materially in accordance with the Documentation or this Schedule.

"**Excluded Downtime**" has the meaning given in Section 2.3.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect for the contract year in which the relevant calendar month falls.

"**Production Environment**" means the production instance of the Licensed Software hosted by Licensor for Licensee's live safety case processing, as distinct from the validation and test environments described in Section 2.4 of the Agreement.

"**Resolution**" means the correction of an Error by a permanent fix or, where Licensor delivers a Workaround accepted by Licensee, the restoration of the affected functionality, followed in either case by Licensee's confirmation that the Error has been corrected. Licensee shall not unreasonably withhold or delay that confirmation.

"**Response**" means the acknowledgment of an Error report by a qualified Licensor support engineer, with the assignment of a ticket number, confirmation of the Severity Level and an initial assessment communicated to the reporting administrator.

"**Scheduled Maintenance**" means maintenance on the Production Environment that Licensor performs within a Maintenance Window in accordance with Section 6.

"**Maintenance Window**" means the periods described in Section 6.1.

"**Service Credit**" means the credit against fees calculated in accordance with Section 4.

"**Severity Level**" means the classification of an Error in accordance with Section 3.3.

"**Support Hours**" means the hours during which the help desk is staffed for the relevant Severity Level, as set out in Section 3.2.

"**Workaround**" means a temporary procedure or modification that restores the affected functionality in all material respects without materially impairing the performance, data integrity or regulatory compliance of the Licensed Software.

**1.3 Territory.** "**Territory**" means worldwide, being every jurisdiction in which Licensee or its Affiliates conduct pharmacovigilance activities. Licensor shall provide the Support Services and the help desk described in Section 3 to Licensee's designated system administrators throughout the Territory, in the English language, during the Support Hours applicable to each Severity Level.

**1.4 Interpretation.** Section 1.2 of the Agreement applies to this Schedule. All times stated in this Schedule refer to U.S. Eastern Time unless otherwise specified. References to Sections in this Schedule are to sections of this Schedule unless they refer expressly to the Agreement.

**1.5 Commencement of Service Levels.** The Availability commitment in Section 2.1, the Service Credits in Section 4 and the termination rights in Section 5 apply from the first day of the first full calendar month following the Go-Live Date. The Support Services commitments in Section 3 apply to the validation, test and Production Environments from the date Licensor first makes the relevant environment available to Licensee.

## 2. AVAILABILITY

**2.1 Availability Commitment.** Licensor shall ensure that the Production Environment achieves Availability of at least 99.5% in each calendar month (the "**Availability Commitment**").

**2.2 Calculation.** Availability for each calendar month shall be calculated as follows:

Availability (%) = ((Total Minutes − Excluded Downtime − Downtime) ÷ (Total Minutes − Excluded Downtime)) × 100

where "**Total Minutes**" means the total number of minutes in the relevant calendar month. Availability shall be expressed as a percentage rounded to two decimal places.

**2.3 Excluded Downtime.** The following periods ("**Excluded Downtime**") shall not count as Downtime:

(a) Scheduled Maintenance performed within a Maintenance Window in accordance with Section 6, up to a maximum of eight (8) hours in any calendar month;

(b) unavailability caused by Licensee's network connections, workstations, browsers or other equipment for which Licensee is responsible under Section 6.1 of the Agreement;

(c) unavailability caused by the acts or omissions of Licensee or its Authorized Users in breach of the Agreement, including misuse of administrator privileges contrary to the Documentation;

(d) unavailability caused by a Force Majeure Event, subject to the conditions in Section 18.5 of the Agreement; and

(e) unavailability of a third-party regulatory gateway operated by a Regulatory Authority, to the extent that the Licensed Software otherwise remains Available and queues submissions for automatic transmission once the gateway is restored.

Scheduled Maintenance in excess of eight (8) hours in any calendar month, and any maintenance performed outside a Maintenance Window, shall count as Downtime. Emergency security patches applied under Section 6.4 shall count as Downtime unless applied within a Maintenance Window.

**2.4 Measurement.** Licensor shall measure Availability using automated synthetic transaction monitoring tools that test the login and core functions of the Production Environment from not fewer than two (2) geographically separate monitoring points at intervals of no more than five (5) minutes. A failure of any monitored transaction confirmed by two consecutive tests shall be treated as Downtime from the time of the first failed test until the time of the first successful test after restoration. Downtime that Licensee reports to the help desk and that Licensor's monitoring tools do not record shall also count as Downtime where it is verified by Licensor's system logs or otherwise reasonably substantiated by Licensee.

**2.5 Performance.** In addition to the Availability Commitment, Licensor shall use commercially reasonable efforts to ensure that, measured at Licensor's data center boundary:

(a) ninety-five percent (95%) of screen transitions within the Production Environment complete within two (2) seconds; and

(b) ninety-five percent (95%) of standard case searches return results within five (5) seconds.

Each month Licensor shall report its performance against these targets under Section 8.1. A sustained and material degradation in performance that prevents Authorized Users from processing cases in the ordinary course shall be classified as an Error at the appropriate Severity Level.

## 3. SUPPORT SERVICES

**3.1 Help Desk.** Licensor shall maintain a help desk staffed by qualified support engineers trained in the Licensed Software, its GxP controls and pharmacovigilance workflows. Licensee's designated system administrators may report Errors by telephone, by email or through Licensor's web-based support portal. Licensor shall give each Error report a unique ticket number and shall keep the ticket history available to Licensee through the support portal.

**3.2 Support Hours.** The help desk shall be available:

(a) for Severity 1 Errors, twenty-four (24) hours a day, seven (7) days a week, including public holidays; and

(b) for Severity 2, Severity 3 and Severity 4 Errors, from 7:00 a.m. to 9:00 p.m. U.S. Eastern Time on each Business Day.

Licensor shall use reasonable efforts to provide follow-the-sun coverage for Severity 2 Errors reported by administrators located outside the United States, provided that the Response and Resolution times in Section 3.4 shall be measured in accordance with this Section 3.2.

**3.3 Severity Levels.** The reporting administrator shall assign the initial Severity Level of each Error in good faith in accordance with the following classifications. Licensor may propose a reclassification, but the Severity Level assigned by Licensee shall apply unless Licensee agrees to the reclassification.

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | The Production Environment is not Available; or an Error prevents the intake, processing or submission of expedited (15-day) individual case safety reports; or an Error compromises the integrity of Licensee Data, the audit trail or electronic signature controls; or a Security Incident affects the Production Environment. |
| **Severity 2 (High)** | An Error materially impairs a core function of the Licensed Software, or affects a significant number of Authorized Users, and no acceptable Workaround is available; or an Error prevents the timely preparation of a periodic or aggregate safety report. |
| **Severity 3 (Medium)** | An Error impairs a non-core function, or impairs a core function for which an acceptable Workaround is available, without material effect on Licensee's regulatory reporting timelines. |
| **Severity 4 (Low)** | A cosmetic error, a documentation error, a request for information or an Error with minimal effect on the use of the Licensed Software. |

**3.4 Response and Resolution Times.** Licensor shall meet the following Response and Resolution times, measured from the time an Error is reported to the help desk or, if earlier, the time Licensor's monitoring tools detect it:

| Severity Level | Response Time | Workaround Target | Resolution Target | Status Updates |
|---|---|---|---|---|
| Severity 1 | 30 minutes | 4 hours | 24 hours | Every 2 hours until Resolution |
| Severity 2 | 2 hours | 1 Business Day | 5 Business Days | Every Business Day until Resolution |
| Severity 3 | 1 Business Day | 10 Business Days | Next scheduled Update, and in any event within 90 days | Weekly |
| Severity 4 | 2 Business Days | Not applicable | Next scheduled Update or Upgrade, as Licensor reasonably determines | On request |

Response times for Severity 1 Errors run continuously. Response and Resolution times for all other Severity Levels run only during the Support Hours applicable to that Severity Level. Where Licensor provides a Workaround, the Error shall be reclassified at the next lower Severity Level, and the Resolution time applicable to that lower Severity Level shall run from the time the Workaround is accepted.

**3.5 Severity 1 Procedures.** On the Response to a Severity 1 Error, Licensor shall:

(a) assign a dedicated incident manager;

(b) open a bridge line or video conference that Licensee's administrators and pharmacovigilance personnel may join;

(c) work on the Error continuously until Resolution, with all resources reasonably necessary; and

(d) within five (5) Business Days after Resolution, deliver to Licensee a written root cause analysis describing the cause of the Error, the corrective and preventive actions taken or planned, and their implementation dates.

Where a Severity 1 Error affects the transmission of expedited reports, Licensor shall promptly assist Licensee in preparing and submitting those reports to the U.S. Food and Drug Administration by an alternative means until Resolution.

**3.6 Escalation.** If Licensor fails to meet a Response or Resolution time, Licensee may escalate the Error through the following levels, and Licensor shall ensure that the relevant individual engages with Licensee within the stated period:

| Level | Licensor Contact | Engagement Period (Severity 1) | Engagement Period (Severity 2) |
|---|---|---|---|
| 1 | Support Manager | 1 hour | 4 Business Hours |
| 2 | Director of Customer Operations | 2 hours | 1 Business Day |
| 3 | Chief Technology Officer | 4 hours | 2 Business Days |

Licensor shall keep a current escalation contact list in the support portal and shall notify Licensee of any change within five (5) Business Days.

**3.7 Support Exclusions.** Licensor is not required to provide Support Services for Errors caused by modifications to the Licensed Software made by any person other than Licensor or its subcontractors, or by Licensee's use of the Licensed Software in breach of Section 3.1 of the Agreement. Licensor shall nevertheless use reasonable efforts to assist Licensee with such Errors, and may charge for that assistance at the Professional Services rates set out in Schedule 1 to the Agreement, provided Licensee has agreed in advance to the charge.

## 4. SERVICE CREDITS

**4.1 Availability Service Credits.** If Availability in any calendar month falls below the Availability Commitment, Licensee shall be entitled to a Service Credit equal to the following percentage of the Monthly Fee for that month:

| Availability in the Calendar Month | Service Credit (% of Monthly Fee) |
|---|---|
| At least 99.0% but less than 99.5% | 5% |
| At least 98.0% but less than 99.0% | 10% |
| At least 97.0% but less than 98.0% | 15% |
| At least 95.0% but less than 97.0% | 20% |
| Less than 95.0% | 30% |

**4.2 Resolution Service Credits.** If Licensor fails to achieve Resolution of a Severity 1 Error within the Resolution Target in Section 3.4, Licensee shall be entitled to a Service Credit equal to two percent (2%) of the Monthly Fee for each full or partial period of twelve (12) hours by which the Resolution Target is exceeded. If Licensor fails to achieve Resolution of a Severity 2 Error within the Resolution Target, Licensee shall be entitled to a Service Credit equal to one percent (1%) of the Monthly Fee for each full or partial Business Day by which the Resolution Target is exceeded.

**4.3 Maximum Service Credits.** The total Service Credits payable under Sections 4.1 and 4.2 for any calendar month shall not exceed forty percent (40%) of the Monthly Fee for that month.

**4.4 Accrual and Application.** Service Credits accrue automatically and do not require a claim by Licensee. Licensor shall identify all accrued Service Credits in the monthly service report delivered under Section 8.1. Accrued Service Credits shall be applied or refunded in accordance with Section 7.9 of the Agreement. If Licensee disputes the Availability figure or the Service Credits stated in a monthly report, it may notify Licensor within sixty (60) days after receiving the report. The Parties shall resolve the dispute in accordance with Section 18.3 of the Agreement.

**4.5 Relationship to Other Remedies.** Service Credits represent a price adjustment reflecting the reduced value of the services and are not a penalty. Section 5.5 of the Agreement governs the relationship between Service Credits and Licensee's other remedies.

## 5. CHRONIC FAILURE AND TERMINATION

**5.1 Chronic Failure.** A "**Chronic Failure**" occurs if Availability falls below 99.5% in each of three (3) consecutive calendar months.

**5.2 Termination for Chronic Failure.** On the occurrence of a Chronic Failure, Licensee may terminate the Agreement by written notice to Licensor given within 45 days after the last day of the third consecutive month, failing which Licensee's right to terminate under this Section 5.2 in respect of that Chronic Failure shall be deemed waived. The notice shall specify the effective date of termination, which shall be no earlier than the date the notice is given and no later than one hundred eighty (180) days after that date. Licensee may give the notice whether or not Licensor has issued, or Licensee has received, the Service Credits accrued for the relevant months.

**5.3 Termination for Critical Availability Failure.** If Availability falls below ninety-five percent (95%) in any two (2) calendar months within any period of six (6) consecutive calendar months, Licensee may terminate the Agreement by written notice to Licensor given within forty-five (45) days after the last day of the second such month. The notice shall specify the effective date of termination, which shall be no later than one hundred eighty (180) days after the date the notice is given.

**5.4 Termination for Repeated Severity 1 Failures.** If Licensor fails to meet the Resolution Target for Severity 1 Errors on three (3) or more occasions in any period of twelve (12) consecutive calendar months, Licensee may terminate the Agreement by written notice to Licensor given within forty-five (45) days after the third such failure.

**5.5 Consequences of Termination.** Termination under this Section 5 is termination under Section 12.5 of the Agreement. Sections 13.1 through 13.4 of the Agreement, including the refund of prepaid Annual License Fees, the Transition Period and the return of Licensee Data, apply to any such termination. Service Credits accrued before the effective date of termination remain payable and shall be refunded under Section 7.9 of the Agreement to the extent they cannot be applied against an invoice.

**5.6 Notice Formalities.** Any notice under this Section 5 shall be given in accordance with Section 18.4 of the Agreement.

## 6. MAINTENANCE

**6.1 Maintenance Windows.** Licensor shall perform Scheduled Maintenance on the Production Environment only during the following periods (each a "**Maintenance Window**"):

(a) a standing weekly window from 10:00 p.m. on Saturday to 4:00 a.m. on Sunday, U.S. Eastern Time; and

(b) one additional window per calendar quarter of up to eight (8) hours for Upgrades or infrastructure changes, scheduled on a weekend at a time agreed with Licensee not less than thirty (30) days in advance.

**6.2 Notice.** Licensor shall give Licensee not less than five (5) Business Days' prior written notice of any Scheduled Maintenance that Licensor expects to make the Production Environment unavailable for more than thirty (30) minutes, describing the nature of the maintenance and its expected duration. This Section 6.2 is in addition to the release notice periods set out in Section 5.4 of the Agreement.

**6.3 Regulatory Deadlines.** Where Licensee notifies Licensor at least ten (10) Business Days in advance that a periodic safety report, aggregate report or other regulatory submission falls due during or immediately after a planned Maintenance Window, Licensor shall reschedule any non-urgent maintenance planned for that window to a time reasonably acceptable to Licensee.

**6.4 Emergency Maintenance.** Licensor may perform emergency maintenance outside a Maintenance Window only where reasonably necessary to address a critical security vulnerability or to prevent imminent harm to the Production Environment or Licensee Data. Licensor shall give Licensee as much prior notice as is reasonably practicable and shall keep the period of unavailability to a minimum. Section 2.3 governs whether emergency maintenance counts as Downtime.

## 7. BACKUP, BUSINESS CONTINUITY AND DISASTER RECOVERY

**7.1 Backups.** Licensor shall back up all Licensee Data in the Production Environment as follows:

(a) continuous transaction log backups, replicated to the secondary data center described in Section 10.6 of the Agreement at intervals not exceeding fifteen (15) minutes;

(b) full daily backups, retained for thirty-five (35) days;

(c) full monthly backups, retained for thirteen (13) months; and

(d) encryption of all backups in accordance with Section 10.2 of the Agreement.

**7.2 Restoration Testing.** Licensor shall test the restoration of Licensee Data from backup not less than quarterly. Each test shall verify the completeness of the restored data, the integrity of the audit trail and the operation of electronic signature records. Licensor shall document the results in accordance with its quality management system and make them available to Licensee on request.

**7.3 Recovery Objectives.** In the event of a disaster affecting the primary data center, Licensor shall restore the Production Environment at the secondary data center so as to meet:

(a) a recovery time objective of eight (8) hours, measured from the declaration of a disaster to the restoration of Availability; and

(b) a recovery point objective of fifteen (15) minutes, measured as the maximum period of Licensee Data loss.

Licensor shall declare a disaster no later than two (2) hours after the onset of any outage that Licensor reasonably expects will not be resolved at the primary data center within the recovery time objective.

**7.4 Disaster Recovery Testing.** In accordance with Section 5.7 of the Agreement, Licensor shall conduct a full failover test of the Hosted Services not less than annually. Licensor shall give Licensee not less than thirty (30) days' notice of each test and shall permit a reasonable number of Licensee personnel to observe it. Any failure to meet the recovery objectives in a test shall be remediated, and the remediation verified by a further test, within ninety (90) days.

**7.5 Restoration Requests.** At Licensee's request, Licensor shall restore specified Licensee Data from backup to the validation or test environment, or to the Production Environment where Licensee confirms that restoration is required to correct data loss or corruption. Restorations required because of an Error, a Security Incident or Licensor's breach of the Agreement shall be performed at no charge. Licensor shall perform up to four (4) other restorations per contract year at no charge, and any further restorations at the Professional Services rates set out in Schedule 1 to the Agreement.

## 8. REPORTING AND GOVERNANCE

**8.1 Monthly Service Reports.** Within ten (10) Business Days after the end of each calendar month, Licensor shall deliver to Licensee a written service report that includes:

(a) the Availability achieved, with the calculation under Section 2.2;

(b) each instance of Downtime and Excluded Downtime, with its start time, end time, duration and cause;

(c) performance against the targets in Section 2.5;

(d) the number of Errors reported, by Severity Level, and performance against the Response and Resolution times in Section 3.4;

(e) the status of all open Severity 1 and Severity 2 Errors;

(f) all Service Credits accrued for the month;

(g) Scheduled Maintenance and emergency maintenance performed; and

(h) any Security Incidents notified under Section 10.3 of the Agreement and their status.

**8.2 Raw Data.** On Licensee's reasonable request, Licensor shall provide the underlying monitoring data and system logs used to prepare a monthly service report, so that Licensee may verify the Availability calculation.

**8.3 Quarterly Service Reviews.** Each Party shall designate a service manager. The service managers shall meet, in person or by video conference, at least once each calendar quarter to review:

(a) Licensor's performance under this Schedule;

(b) trends in Errors and Downtime and the status of corrective and preventive actions;

(c) the planned release roadmap and upcoming Upgrades;

(d) changes in regulatory requirements relevant to the Licensed Software; and

(e) any other matters either Party reasonably raises.

Licensor shall circulate written minutes of each review within five (5) Business Days.

**8.4 Annual Review.** Once each contract year, the Parties shall review this Schedule in good faith to determine whether the service levels, measurement methods or Severity Level classifications should be updated to reflect changes in Licensee's use of the Licensed Software, changes in the Hosted Services or changes in Applicable Law. Any such update shall take effect only on a written amendment signed in accordance with Section 18.7 of the Agreement.

**8.5 Service Improvement Plans.** If Licensor fails to meet the Availability Commitment in any calendar month, or fails to meet the Resolution Target for any Severity 1 Error, Licensor shall deliver to Licensee within fifteen (15) Business Days a written service improvement plan. The plan shall identify the root cause, the corrective actions and the dates by which they will be completed. Licensor shall implement the plan and report on its progress at each quarterly service review until completion. The delivery or implementation of a service improvement plan does not limit Licensee's rights under Section 4 or Section 5.

## 9. GENERAL

**9.1 Licensee Responsibilities.** Licensee shall:

(a) report Errors through the channels described in Section 3.1, with information reasonably sufficient to permit Licensor to reproduce and diagnose the Error;

(b) make its system administrators reasonably available to assist Licensor in diagnosing and correcting Errors; and

(c) apply to its own systems any configuration changes that Licensor reasonably specifies as necessary for the Resolution of an Error.

To the extent Licensor's failure to meet a Response or Resolution time is caused by Licensee's failure to perform these responsibilities, the affected time shall be extended by a period reasonably corresponding to the delay.

**9.2 Records.** Licensor shall retain all monitoring data, ticket records and service reports relating to this Schedule for not less than three (3) years after the end of the calendar month to which they relate, or for such longer period as Applicable Law requires.

**9.3 Amendment.** This Schedule may be amended only in accordance with Section 18.7 of the Agreement.

**9.4 Incorporation.** This Schedule is incorporated into and forms part of the Agreement as Schedule 2 in accordance with Section 1.3 of the Agreement.

---

Acknowledged and agreed as part of the Agreement as of February 1, 2025.

| **DOUTAL SYSTEMS, LLC** | **GAIVAN THERAPEUTICS, INC.** |
|---|---|
| By: ______________________ | By: ______________________ |
| Name: Marcus J. Ellery | Name: Dr. Renata Volkov |
| Title: Chief Executive Officer | Title: Chief Executive Officer |
| Date: ____________________ | Date: ____________________ |