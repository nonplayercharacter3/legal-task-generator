# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this "**Schedule**") is attached to and forms part of the Software License Agreement dated as of March 2, 2026 (the "**Agreement**") between **Puseirt Galley Systems, Inc.** ("**Licensor**") and **Zibel Inflight Provisions, LLC** ("**Licensee**"). It sets out the availability commitment for the Platform, the method of measuring and reporting availability, the service credits payable for failure to meet that commitment, Licensee's rights in the event of repeated failures, and the Support Services and recovery commitments that apply to the Platform.

## PART A — AVAILABILITY, REPORTING AND SERVICE CREDITS

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Incorporation of Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. References in this Schedule to Sections are to sections of this Schedule unless they expressly refer to the Agreement.

**1.2 Schedule Definitions.** In this Schedule:

(a) "**Availability**" means, for a Measurement Period, the percentage calculated in accordance with Section 3.2.

(b) "**Core Functions**" means the following functions of the production instance of the Platform: (i) user login and authentication for Authorized Users; (ii) meal-count forecasting and the entry and confirmation of meal counts; (iii) galley load planning, including generation and printing of galley load plans and trolley labels; (iv) allergen and special-meal tracking, including the display and flagging of special-meal and allergen records; and (v) bonded-store inventory recording and reporting.

(c) "**Downtime**" means any period, measured in minutes, during which one or more Core Functions are unavailable to Authorized Users at any Licensed Site, as determined in accordance with Section 3.3, other than Excluded Downtime.

(d) "**Emergency Maintenance**" means maintenance that Licensor must perform outside a Scheduled Maintenance Window to address a critical security vulnerability or to prevent imminent and material harm to the Platform or Licensee Data.

(e) "**Excluded Downtime**" has the meaning given in Section 3.4.

(f) "**Measurement Period**" means each calendar month during the Term, except that the first Measurement Period begins on the Subscription Start Date and ends on the last day of the calendar month in which the Subscription Start Date falls.

(g) "**Monthly Fee**" means one-twelfth (1/12) of the Annual Subscription Fee in effect during the applicable Measurement Period.

(h) "**Monthly Performance Report**" means the report described in Section 4.1.

(i) "**Scheduled Maintenance Window**" has the meaning given in Section 2.3.

(j) "**Service Credit**" means the credit calculated in accordance with Section 5.

(k) "**Service Level**" means the Availability commitment set out in Section 2.1.

(l) "**Severity Level**" means the classification of an incident in accordance with Section 7.2.

(m) "**Total Minutes**" means the total number of minutes in the applicable Measurement Period.

## 2. AVAILABILITY COMMITMENT

**2.1 Service Level.** Licensor shall make the Core Functions available to Licensee and its Authorized Users so that Availability in each Measurement Period is at least ninety-nine and one-half percent (99.5%) (the "**Service Level**").

**2.2 Peak Production Periods.** Licensee may notify Licensor in writing, from time to time, of the hours during which its Licensed Sites carry out peak meal assembly and dispatch operations. As of the Subscription Start Date, the peak production periods for each Licensed Site are 03:00 to 10:00 and 13:00 to 19:00, Eastern Time, every day. Licensor shall take those peak production periods into account in scheduling maintenance under Section 2.3 and in allocating resources to the resolution of incidents under Section 7.

**2.3 Scheduled Maintenance.** Licensor may perform scheduled maintenance on the Platform during the following windows (each a "**Scheduled Maintenance Window**"): Sundays and Tuesdays between 00:30 and 02:30, Eastern Time. Scheduled maintenance in any Measurement Period shall not exceed eight (8) hours in the aggregate. Licensor shall give Licensee at least five (5) Business Days' prior notice by email of each scheduled maintenance event that is expected to make any Core Function unavailable, specifying the expected start time, duration and affected functions.

**2.4 Emergency Maintenance.** Licensor may perform Emergency Maintenance at any time, provided that Licensor gives Licensee as much advance notice as is reasonably practicable (and in any event notice by email and telephone to Licensee's IT and Security Contact named in Exhibit B to the Agreement before the work begins), limits the scope and duration of the Emergency Maintenance to what is reasonably necessary, and, where practicable, avoids performing it during peak production periods.

**2.5 Offline Contingency.** Licensor shall maintain within the Platform a function that permits each Licensed Site to download, at intervals selected by Licensee, the current day's and following day's galley load plans, meal-count confirmations and special-meal and allergen manifests in printable form, so that Licensee may continue operations during any period of unavailability. The availability of this function does not reduce any Downtime or relieve Licensor of any obligation under this Schedule.

## 3. MEASUREMENT OF AVAILABILITY

**3.1 Monitoring.** Licensor shall monitor the availability of each Core Function on a continuous basis using automated synthetic transaction monitoring that tests each Core Function from at least two (2) geographically separate external monitoring locations at intervals of not more than one (1) minute. Licensor shall retain the underlying monitoring data for at least twelve (12) months and shall make it available to Licensee upon reasonable request.

**3.2 Calculation.** Availability for each Measurement Period shall be calculated as follows:

Availability (%) = ((Total Minutes − Excluded Downtime − Downtime) ÷ (Total Minutes − Excluded Downtime)) × 100

Availability shall be calculated to two (2) decimal places.

**3.3 Determination of Downtime.** A Core Function is unavailable for purposes of this Schedule during any minute in which: (a) Licensor's monitoring under Section 3.1 records that the Core Function is not responding or is returning errors; (b) the Core Function is responding so slowly that a standard transaction takes more than thirty (30) seconds to complete; or (c) an incident affecting the Core Function has been reported by Licensee and classified as Severity 1 under Section 7.2, from the time of the report until Licensor restores the Core Function, whether or not the incident is detected by Licensor's monitoring. Each minute is counted only once, regardless of the number of Core Functions or Licensed Sites affected during it.

**3.4 Excluded Downtime.** The following periods are "**Excluded Downtime**" and shall not count as Downtime:

(a) scheduled maintenance performed within a Scheduled Maintenance Window and notified in accordance with Section 2.3, up to the monthly limit in Section 2.3;

(b) unavailability caused by a failure of Licensee's own internet connectivity, local network, workstations, tablets, label printers or other equipment at a Licensed Site, or by any software or system not provided by Licensor or its subcontractors;

(c) unavailability caused by Licensee's or its Authorized Users' use of the Platform in breach of the Agreement;

(d) suspension of access in accordance with Section 4.4 of the Agreement; and

(e) unavailability caused by a Force Majeure Event in accordance with Section 16.8 of the Agreement.

Emergency Maintenance, maintenance performed outside a Scheduled Maintenance Window, and maintenance in excess of the monthly limit in Section 2.3 are not Excluded Downtime. Unavailability caused by the acts or omissions of Licensor's subcontractors, including its hosting providers, is not Excluded Downtime.

## 4. REPORTING

**4.1 Monthly Performance Report.** Within seven (7) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a written report (the "**Monthly Performance Report**") for that Measurement Period setting out, at a minimum:

(a) the Availability achieved, calculated in accordance with Section 3.2, and whether the Service Level was met;

(b) each period of Downtime, with its start and end times, duration, the Core Functions and Licensed Sites affected, and a summary of the cause;

(c) each period of Excluded Downtime claimed by Licensor, with the basis on which it is claimed;

(d) all scheduled maintenance and Emergency Maintenance performed;

(e) the number of incidents reported by Licensee, by Severity Level, and Licensor's performance against the response and resolution targets in Section 7.3;

(f) the Service Credit, if any, payable for the Measurement Period;

(g) the number of Measurement Periods in the preceding six (6) Measurement Periods in which Availability fell below the Service Level; and

(h) the results of any backup restoration tests and disaster recovery tests performed during the Measurement Period under Section 9.

**4.2 Delivery.** Licensor shall deliver each Monthly Performance Report by email to Licensee's Project Manager and IT and Security Contact named in Exhibit B to the Agreement, in accordance with Section 16.1 of the Agreement.

**4.3 Licensee Review.** Licensee may dispute any statement in a Monthly Performance Report by written notice to Licensor given within sixty (60) days after delivery of the report, setting out the basis of the dispute in reasonable detail. The Parties shall review the monitoring data and any other relevant records in good faith and shall endeavor to resolve the dispute within thirty (30) days after Licensee's notice. Any adjustment agreed or determined shall be reflected in the next invoice.

**4.4 Failure to Report.** If Licensor fails to deliver a Monthly Performance Report when due, Licensee may give Licensor written notice of the failure. If the report is not delivered within five (5) Business Days after that notice, Availability for the relevant Measurement Period shall be deemed to be below the Service Level for purposes of Section 6, and Licensee may calculate the Service Credit for that Measurement Period based on its own reasonable records.

**4.5 Quarterly Service Review.** The Parties' respective project managers, or other appropriate representatives, shall meet by videoconference within thirty (30) days after the end of each calendar quarter to review the Monthly Performance Reports for the quarter, open incidents, root cause analyses, planned Updates and maintenance, and any proposed improvements to the Platform's performance.

## 5. SERVICE CREDITS

**5.1 Service Credits.** If Availability in any Measurement Period is below the Service Level, Licensor shall provide Licensee with a Service Credit calculated as a percentage of the Monthly Fee for that Measurement Period, as follows:

| Availability in Measurement Period | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.5% but at least 99.0% | 5% |
| Less than 99.0% but at least 98.0% | 10% |
| Less than 98.0% but at least 97.0% | 15% |
| Less than 97.0% but at least 95.0% | 25% |
| Less than 95.0% | 35% |

**5.2 Support Credits.** If, in any Measurement Period, Licensor fails to meet the response target in Section 7.3 for two (2) or more Severity 1 incidents, Licensor shall provide Licensee with an additional Service Credit equal to five percent (5%) of the Monthly Fee for that Measurement Period.

**5.3 Maximum Credits.** The aggregate Service Credits payable for any Measurement Period under Sections 5.1 and 5.2 shall not exceed forty percent (40%) of the Monthly Fee for that Measurement Period.

**5.4 Application.** Service Credits shall be shown on the Monthly Performance Report for the relevant Measurement Period and applied in accordance with Section 6.3 of the Agreement. Licensee need not request a Service Credit in order to receive it.

**5.5 Nature of Service Credits.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the Platform to Licensee in the affected Measurement Period and are not a penalty. Service Credits are without prejudice to Licensee's rights under Section 6 of this Schedule and, subject to Section 6.5 of the Agreement, to Licensee's other rights and remedies.

## 6. CHRONIC FAILURE

**6.1 Definition.** A "**Chronic Failure**" occurs if Availability falls below the Service Level in any three (3) Measurement Periods within a rolling period of six (6) consecutive Measurement Periods, whether or not those Measurement Periods are consecutive.

**6.2 Termination Right.** Upon the occurrence of a Chronic Failure, Licensee may terminate the Agreement by written notice to Licensor given within thirty (30) days after Licensor delivers the Monthly Performance Report for the third such month. Licensee's notice shall specify the Measurement Periods in which the Service Level was not met and the date on which termination is to take effect, which shall be not earlier than thirty (30) days and not later than one hundred eighty (180) days after the date of the notice.

**6.3 Effect of Chronic Failure Termination.** Termination under Section 6.2 is termination under Section 6.4 of the Agreement. Upon such termination:

(a) Licensor shall refund prepaid Fees in accordance with Section 13.5(c) of the Agreement;

(b) Licensee shall not be liable for any early termination charge, and Section 13.2 of the Agreement shall not apply;

(c) Licensee shall be entitled to transition assistance and the return of Licensee Data in accordance with Section 13.6 of the Agreement; and

(d) all Service Credits accrued up to the effective date of termination shall be paid to Licensee within thirty (30) days after that date, to the extent not already applied.

**6.4 Remediation Plan.** If Availability falls below the Service Level in any two (2) Measurement Periods within a rolling period of six (6) consecutive Measurement Periods, Licensor shall, within fifteen (15) Business Days after delivering the Monthly Performance Report for the second such Measurement Period, deliver to Licensee a written remediation plan identifying the root causes of the failures and the corrective measures Licensor will take, with target dates. Licensor shall implement the remediation plan at its own cost and report on its progress in each subsequent Monthly Performance Report until the corrective measures are complete. Delivery or implementation of a remediation plan does not affect Licensee's rights under Section 6.2.

## PART B — SUPPORT SERVICES AND RECOVERY

## 7. SUPPORT SERVICES

**7.1 Help Desk.** Licensor shall provide a help desk staffed by trained support personnel, available as follows:

(a) for Severity 1 and Severity 2 incidents, twenty-four (24) hours a day, seven (7) days a week, including public holidays, by telephone and through Licensor's online ticketing portal; and

(b) for Severity 3 and Severity 4 incidents and general enquiries, between 06:00 and 20:00, Eastern Time, on Business Days, by telephone, email and through Licensor's online ticketing portal.

Licensor shall provide Licensee with the help desk telephone number, email address and portal access details before the Subscription Start Date and shall notify Licensee of any change at least ten (10) Business Days in advance.

**7.2 Severity Levels.** Licensee shall assign an initial Severity Level to each incident when reporting it, acting reasonably and in accordance with the following definitions. Licensor may propose a different Severity Level, but the Severity Level assigned by Licensee shall apply unless Licensee agrees to the change.

| Severity Level | Description |
|---|---|
| Severity 1 (Critical) | One or more Core Functions are unavailable or materially impaired at any Licensed Site, or any defect causes special-meal or allergen records to be displayed, flagged or printed incorrectly, or a Security Incident is suspected, and no workaround is available. |
| Severity 2 (High) | A Core Function is degraded in a manner that significantly affects operations at a Licensed Site, or a Severity 1 incident has been mitigated by a temporary workaround. |
| Severity 3 (Medium) | A non-core function is unavailable or degraded, or a Core Function is affected in a manner that has a limited operational impact and a reasonable workaround is available. |
| Severity 4 (Low) | A cosmetic issue, documentation error, general question or request for enhancement. |

**7.3 Response and Resolution Targets.** Licensor shall meet the following targets, measured from the time Licensee reports the incident by telephone or through the online ticketing portal:

| Severity Level | Initial Response | Status Updates | Target Restoration or Workaround | Target Permanent Fix |
|---|---|---|---|---|
| Severity 1 | 15 minutes | Every 60 minutes | 4 hours | 5 Business Days |
| Severity 2 | 1 hour | Every 4 hours | 12 hours | 15 Business Days |
| Severity 3 | 4 business hours | Every 2 Business Days | 5 Business Days | Next scheduled maintenance release |
| Severity 4 | 2 Business Days | As agreed | Not applicable | At Licensor's reasonable discretion |

"Initial Response" means a response from a qualified support engineer, by telephone in the case of Severity 1 and Severity 2 incidents, acknowledging the incident and beginning diagnosis. For Severity 1 incidents, Licensor shall work on the incident continuously until a restoration or workaround is in place.

**7.4 Escalation.** If Licensor does not meet a target in Section 7.3, or Licensee is otherwise dissatisfied with the handling of an incident, Licensee may escalate the incident through the following levels: (a) Licensor's support manager; (b) Licensor's Vice President of Customer Operations; and (c) Licensor's Chief Technology Officer. Licensor shall provide Licensee with current contact details for each escalation level and shall ensure that a person at each level is reachable within one (1) hour for Severity 1 incidents.

**7.5 Root Cause Analysis.** For each Severity 1 incident, Licensor shall deliver to Licensee, within five (5) Business Days after restoration, a written root cause analysis describing the incident, its cause, its impact on Licensee, the actions taken to restore service, and the measures Licensor will take to prevent recurrence.

**7.6 Licensee Cooperation.** Licensee shall report incidents through the channels described in Section 7.1, provide the information reasonably requested by Licensor to diagnose the incident, and make knowledgeable personnel reasonably available to assist. Licensee shall designate no more than ten (10) named support contacts per Licensed Site who may log incidents with the help desk, and may change those contacts at any time by notice to Licensor.

**7.7 Exclusions from Support.** Licensor is not required to provide Support Services for problems caused by Licensee's own equipment or networks, by software or systems not provided by Licensor or its subcontractors, or by use of the Platform in breach of the Agreement. Licensor shall nevertheless use commercially reasonable efforts to assist Licensee in identifying the cause of any such problem.

## 8. UPDATES AND CHANGE MANAGEMENT

**8.1 Release Notes.** Licensor shall provide release notes for each Update at least five (5) Business Days before the Update is deployed to the production instance, describing new features, changes to existing functionality, resolved defects and any action required by Licensee.

**8.2 Test Environment.** Licensor shall make available to Licensee a non-production test instance of the Platform, refreshed on request and not more than once per calendar month with a copy of Licensee's production configuration, on which Licensee may test Updates before they are deployed to the production instance. Each Update that changes the allergen and special-meal tracking functionality shall be made available in the test instance at least ten (10) Business Days before production deployment.

**8.3 Deployment.** Licensor shall deploy Updates to the production instance only during Scheduled Maintenance Windows, except for Emergency Maintenance. Licensor shall maintain the ability to roll back any Update and shall do so promptly if the Update causes a Severity 1 incident.

**8.4 Notice of Material Changes.** The notice period in Section 3.4 of the Agreement applies to any Update that materially changes the user interface, data exports or integration points used by Licensee.

## 9. BACKUP, BUSINESS CONTINUITY AND DISASTER RECOVERY

**9.1 Recovery Objectives.** Licensor shall design, operate and test the Platform so as to achieve the following recovery objectives in the event of a disaster or other event that renders the primary hosting environment unavailable:

(a) a recovery point objective of not more than fifteen (15) minutes, meaning that no more than fifteen (15) minutes of Licensee Data entered before the event shall be lost; and

(b) a recovery time objective of not more than four (4) hours, meaning that the Core Functions shall be restored to Authorized Users within four (4) hours after the event begins.

**9.2 Backups.** Licensor shall perform continuous replication of Licensee Data to a secondary hosting environment located in a different geographic region within the United States, and shall in addition take full backups of Licensee Data at least daily. Licensor shall retain daily backups for at least thirty-five (35) days and monthly backups for at least twelve (12) months, subject to Section 13.6 of the Agreement.

**9.3 Restoration Testing.** Licensor shall test the restoration of Licensee Data from backups at least quarterly and shall report the results in the Monthly Performance Report for the Measurement Period in which the test is performed.

**9.4 Disaster Recovery Testing.** Licensor shall test its disaster recovery plan for the Platform, including failover to the secondary hosting environment, at least annually. Licensor shall provide Licensee with a written summary of the results of each test, including any failure to meet the recovery objectives in Section 9.1 and the corrective measures Licensor will take, within thirty (30) days after the test.

**9.5 Invocation.** Licensor shall notify Licensee promptly, and in any event within thirty (30) minutes, after invoking its disaster recovery plan, and shall keep Licensee informed of progress at intervals of not more than sixty (60) minutes until the Core Functions are restored. Any unavailability during the recovery period counts as Downtime unless it is Excluded Downtime under Section 3.4.

## 10. GENERAL

**10.1 Review of Schedule.** The Parties shall review this Schedule at the first quarterly service review following each anniversary of the Subscription Start Date to consider whether any adjustment is appropriate in light of changes to Licensee's operations or the Platform. Any change to this Schedule shall be made only by written amendment in accordance with Section 16.7 of the Agreement.

**10.2 Additional Licensed Sites.** Each Licensed Site added to Exhibit A to the Agreement in accordance with Section 5.9 of the Agreement shall be covered by this Schedule from the date on which the Platform is first made available for live use at that site, and its peak production periods shall be those notified by Licensee under Section 2.2.

**10.3 Records.** Licensor shall retain the records used to prepare each Monthly Performance Report and to calculate each Service Credit in accordance with Section 15.3 of the Agreement.

**10.4 Notices.** Except for Monthly Performance Reports, maintenance notices and routine operational communications, which may be delivered by email under Section 16.1 of the Agreement, any notice under this Schedule, including a notice under Section 6.2, shall be given in accordance with Section 16.1 of the Agreement.

*[End of Service Level Schedule.]*