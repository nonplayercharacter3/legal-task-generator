# SCHEDULE B: SERVICE LEVEL SCHEDULE

**ColdTrace™ Cold-Chain Monitoring and Warehouse Management Platform**

This Service Level Schedule (this "**Schedule**") is dated June 1, 2024. It is attached as Schedule B to, and forms part of, the Software License and Subscription Agreement dated as of June 1, 2024 (the "**Agreement**") between **TAISEIL SOFTWARE, LLC** ("**Taiseil**") and **ZAIRASK COLD CHAIN LOGISTICS, INC.** ("**Customer**").

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Agreement Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement.

1.2 **Definitions.** In this Schedule:

(a) "**Alarm Delivery Service**" means the components of the Platform that evaluate incoming telemetry against configured thresholds and generate and transmit excursion alarms, escalations, and notifications by SMS, voice, email, and push notification.

(b) "**Chronic Failure**" has the meaning given in Section 5.1.

(c) "**Core Functions**" means: (i) ingestion of telemetry from Sensor Equipment and ColdTrace Gateways; (ii) the Alarm Delivery Service; (iii) display of current and historical temperature and environmental data in the ColdTrace Monitor and ColdTrace Transit modules; (iv) the receiving, putaway, picking, and shipping transactions of the ColdTrace WMS module; (v) the audit-trail and electronic-signature functions of the ColdTrace Comply module; and (vi) the production APIs of the ColdTrace Connect module.

(d) "**Downtime**" means any period, measured in minutes, during which any Core Function is Unavailable, other than Excluded Downtime.

(e) "**Emergency Maintenance**" means maintenance that Taiseil reasonably determines must be performed on less notice than is required for Scheduled Maintenance in order to address an imminent threat to the security, integrity, or availability of the Platform.

(f) "**Excluded Downtime**" has the meaning given in Section 2.4.

(g) "**Incident**" means any failure, defect, error, or degradation of the Platform that causes it not to perform in accordance with the Documentation or this Schedule.

(h) "**Maintenance Window**" means the period from 1:00 a.m. to 5:00 a.m. Eastern Time on any Sunday.

(i) "**Monthly Availability**" has the meaning given in Section 2.2.

(j) "**Monthly Subscription Fee**" means one-third (1/3) of the quarterly installment of Subscription Fees payable for the calendar quarter in which the relevant month falls, as set out in Schedule A or any applicable Order or amendment.

(k) "**Resolution**" means the restoration of the affected functionality, by permanent fix or by a workaround that is acceptable to Customer acting reasonably, such that the Incident no longer has the impact associated with its Severity Level.

(l) "**Response**" means Taiseil's acknowledgment of an Incident by a qualified support engineer who has begun active diagnosis, communicated to Customer's reporting contact by telephone or through the support portal.

(m) "**Scheduled Maintenance**" means maintenance of the Platform performed within a Maintenance Window and notified to Customer in accordance with Section 3.1.

(n) "**Service Credit**" means the credit calculated under Section 4.

(o) "**Severity Level**" means the classification of an Incident under Section 6.2.

(p) "**Total Minutes**" means the total number of minutes in the relevant calendar month.

(q) "**Unavailable**" means, with respect to a Core Function, that the Core Function cannot be accessed or used by Authorized Users, or does not perform in material accordance with the Documentation, as determined under Section 2.3.

1.3 **Interpretation.** References to Sections are to sections of this Schedule unless otherwise stated. References to "months" are to calendar months. All times are Eastern Time unless otherwise stated. The words "include," "includes," and "including" are deemed to be followed by "without limitation."

## 2. AVAILABILITY

2.1 **Monthly Availability Commitment.** Taiseil will make the Platform available so that Monthly Availability in each calendar month during the Term is at least 99.9%.

2.2 **Calculation.** "**Monthly Availability**" for a calendar month is calculated as follows, expressed as a percentage and rounded to two decimal places:

> Monthly Availability = ((Total Minutes − Excluded Downtime minutes − Downtime minutes) ÷ (Total Minutes − Excluded Downtime minutes)) × 100

Where more than one Core Function is Unavailable during the same minute, that minute is counted once.

2.3 **Measurement.** Taiseil will measure availability of each Core Function using automated synthetic monitoring from at least two (2) geographically separate monitoring locations outside Taiseil's primary hosting region, polling at intervals of not more than one (1) minute. A Core Function is Unavailable for a given minute if the monitoring checks for that Core Function fail from at least two (2) monitoring locations during that minute. In addition, the Alarm Delivery Service is Unavailable for any period during which excursion alarms generated by the Platform are not delivered to the configured recipients within five (5) minutes after the triggering telemetry is received by the Platform, as shown by the Platform's alarm-delivery logs. Customer may submit its own independent monitoring records, and the Parties will consider those records in good faith in determining Downtime.

2.4 **Excluded Downtime.** The following do not count as Downtime ("**Excluded Downtime**"):

(a) Scheduled Maintenance, up to a total of eight (8) hours in any calendar month;

(b) Unavailability caused by Customer's breach of Section 4.2 of the Agreement, or by suspension of access in accordance with Section 4.4 of the Agreement;

(c) Unavailability caused by failure of Customer's own network connectivity, local power, or equipment at a Facility, or by Sensor Equipment not supplied or approved by Taiseil, to the extent the Unavailability is limited to the affected Facility or equipment;

(d) Unavailability caused by a Force Majeure Event, subject to the limitations in Section 17.4 of the Agreement; and

(e) Unavailability of a beta, preview, or test feature that Customer has elected to use and that is identified as such in the Documentation.

Emergency Maintenance, Scheduled Maintenance in excess of the limit in Section 2.4(a), and maintenance performed outside a Maintenance Window are not Excluded Downtime. Failures of Third-Party Components, Subprocessors, or hosting providers are not Excluded Downtime unless they are themselves caused by a Force Majeure Event.

2.5 **Telemetry Buffering.** Where Sensor Equipment buffers telemetry during a period of Downtime and later transmits it to the Platform, the later receipt of buffered telemetry does not reduce or offset the Downtime recorded for that period.

## 3. MAINTENANCE

3.1 **Scheduled Maintenance.** Taiseil will give Customer at least seven (7) days' prior written notice of Scheduled Maintenance, by email to Customer's designated operations contacts and by posting on the support portal. The notice will describe the expected start time, duration, and functionality affected. Taiseil will perform Scheduled Maintenance only within a Maintenance Window.

3.2 **Alarm Continuity.** Taiseil will design and perform all maintenance so that the Alarm Delivery Service remains operational during maintenance, through failover or redundant processing, except where that is not technically feasible for the specific maintenance activity. Where it is not feasible, Taiseil will state so in the notice under Section 3.1 so that Customer can arrange manual monitoring.

3.3 **Emergency Maintenance.** Taiseil will give Customer as much prior notice of Emergency Maintenance as is reasonably practicable and will notify Customer promptly after completion, describing the reason for the Emergency Maintenance and its duration.

3.4 **Peak Periods.** Customer may designate in writing up to four (4) periods in each calendar year, each not exceeding fourteen (14) consecutive days, as peak operational periods. Taiseil will not perform Scheduled Maintenance affecting the ColdTrace WMS or ColdTrace Transit modules during a designated peak period unless Customer agrees in writing.

## 4. SERVICE CREDITS

4.1 **Service Credit Schedule.** If Monthly Availability in any calendar month is below the commitment in Section 2.1, Customer will receive a Service Credit equal to the following percentage of the Monthly Subscription Fee for that month:

| Monthly Availability | Service Credit (% of Monthly Subscription Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 10% |
| Less than 99.5% but at least 99.0% | 20% |
| Less than 99.0% but at least 98.0% | 35% |
| Less than 98.0% | 50% |

4.2 **Alarm Delivery Service Credit.** In addition to any Service Credit under Section 4.1, if the Alarm Delivery Service is Unavailable for a cumulative total of more than thirty (30) minutes in any calendar month, Customer will receive an additional Service Credit equal to 10% of the Monthly Subscription Fee for that month.

4.3 **Support Credits.** If Taiseil fails to meet the Response time for a Severity 1 Incident under Section 6.3 on more than one occasion in any calendar month, Customer will receive an additional Service Credit equal to 5% of the Monthly Subscription Fee for that month.

4.4 **Maximum Monthly Credit.** The total Service Credits for any calendar month under this Section 4 will not exceed 60% of the Monthly Subscription Fee for that month.

4.5 **Application of Service Credits.** Service Credits do not require a claim by Customer. Taiseil will calculate the Service Credits earned for each month and state them in the monthly service level report under Section 7.1. Service Credits will be applied or refunded in accordance with Section 5.8 of the Agreement. If Customer disputes the calculation of any Service Credit, Customer will notify Taiseil within sixty (60) days after receipt of the relevant monthly report, and the Parties will resolve the dispute under Section 16 of the Agreement.

4.6 **Nature of Service Credits.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the Platform during the affected month and are not a penalty. Service Credits are not Customer's exclusive remedy for a failure to meet the Service Levels. Any damages recovered by Customer for a failure that gave rise to a Service Credit will be reduced by the amount of that Service Credit.

## 5. CHRONIC FAILURE

5.1 **Definition.** A "**Chronic Failure**" occurs if Monthly Availability is below the commitment in Section 2.1 in each of three (3) consecutive calendar months.

5.2 **Termination for Chronic Failure.** If a Chronic Failure occurs, Customer may terminate the Agreement, including all SOWs and Orders under it, by written notice to Taiseil delivered within forty-five (45) days after the end of the third consecutive calendar month in which Monthly Availability was below the commitment in Section 2.1. Termination under this Section 5.2 is effective on the date the notice is deemed given under Section 17.3 of the Agreement, or on any later date stated in the notice. No cure period applies to termination for Chronic Failure.

5.3 **Effect of Termination for Chronic Failure.** If Customer terminates the Agreement under Section 5.2:

(a) Taiseil will refund to Customer all prepaid Fees attributable to the period after the effective date of termination, together with all Service Credits earned but not yet applied, within thirty (30) days after the effective date of termination;

(b) no early termination fee, cancellation charge, or other payment for the remainder of the Initial Term or any Renewal Term will be payable by Customer;

(c) Section 13 of the Agreement (Transition Assistance and Return of Customer Data) applies; and

(d) Customer retains all other rights and remedies available to it under the Agreement in respect of the failures that constituted the Chronic Failure, subject to Section 4.6 and Section 10 of the Agreement.

5.4 **Subsequent Chronic Failures.** Customer's decision not to terminate the Agreement following a Chronic Failure does not waive Customer's right to terminate under Section 5.2 following any later Chronic Failure. For this purpose, a month that formed part of one Chronic Failure may also form part of a later Chronic Failure.

5.5 **Remediation Plan.** Within fifteen (15) days after the end of any calendar month in which Monthly Availability is below the commitment in Section 2.1 for the second consecutive month, Taiseil will deliver to Customer a written remediation plan identifying the root causes of the Downtime in both months, the corrective actions Taiseil has taken or will take, and the dates by which those actions will be completed. Delivery or implementation of a remediation plan does not affect Customer's rights under Section 5.2.

## 6. SUPPORT

6.1 **Support Channels.** Taiseil will provide technical support for the Platform twenty-four (24) hours a day, seven (7) days a week, every day of the year, in accordance with Section 15.1 of the Agreement. Customer may report Incidents by telephone to Taiseil's support hotline, by email to Taiseil's support address, or through the support portal. Severity 1 and Severity 2 Incidents must be reported, or confirmed, by telephone. Taiseil will notify Customer in writing of its support hotline number and support email address, and of any change to them.

6.2 **Severity Levels.** Customer will assign an initial Severity Level to each Incident it reports, acting reasonably. Taiseil may propose a reclassification, with reasons, but the Customer's classification will apply until Customer agrees to the reclassification. Taiseil will assign a Severity Level to Incidents it detects itself on the same basis.

| Severity Level | Description |
|---|---|
| Severity 1 (Critical) | A Core Function is Unavailable for one or more Facilities or for in-transit monitoring; the Alarm Delivery Service is not delivering alarms; or a Security Incident is affecting Customer Data |
| Severity 2 (High) | A Core Function is materially degraded, or a non-core function is Unavailable, with a significant impact on Customer's operations and no reasonable workaround |
| Severity 3 (Medium) | A function is impaired but a reasonable workaround is available, or the Incident has a limited operational impact |
| Severity 4 (Low) | A cosmetic defect, documentation error, general question, or request for enhancement |

6.3 **Response and Resolution Times.** Taiseil will meet the following Response and Resolution targets, measured from the time the Incident is reported by Customer or detected by Taiseil, whichever is earlier:

| Severity Level | Response | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 15 minutes | Every 30 minutes until Resolution | 4 hours |
| Severity 2 | 1 hour | Every 2 hours until Resolution | 12 hours |
| Severity 3 | 4 hours | Daily | 5 business days |
| Severity 4 | 1 business day | Weekly | Next scheduled release, or as agreed |

Response, status update, and Resolution times for Severity 1 and Severity 2 Incidents run continuously, twenty-four (24) hours a day. Response times for Severity 3 and Severity 4 Incidents run during business hours (8:00 a.m. to 6:00 p.m. Eastern Time on business days), although Taiseil may respond sooner.

6.4 **Escalation.** If a Severity 1 Incident is not Resolved within two (2) hours, Taiseil will escalate it to its Vice President of Engineering, and will make that executive or a designee available to Customer by telephone. If a Severity 1 Incident is not Resolved within the Resolution target, or a Severity 2 Incident is not Resolved within twenty-four (24) hours, Taiseil will escalate it to its Chief Technology Officer, and Customer's customer success manager will provide Customer with a written action plan within four (4) hours after the escalation.

6.5 **Root-Cause Reports.** For each Severity 1 Incident, Taiseil will deliver to Customer a preliminary written root-cause analysis within three (3) business days after Resolution and a final root-cause report within ten (10) business days after Resolution. Each final report will describe the Incident timeline, the root cause, the impact on Core Functions and Customer Data, the Downtime attributed to the Incident, and the corrective and preventive actions taken or planned, with target dates.

6.6 **Customer Cooperation.** Customer will provide Taiseil with information reasonably requested to diagnose an Incident, including affected Facility, zone, device identifiers, and time stamps, and will make knowledgeable personnel reasonably available. Any delay by Customer in providing requested information that prevents Taiseil from making progress on Resolution will extend the Resolution target by the period of the delay.

6.7 **Sensor Equipment Support.** For Sensor Equipment supplied by Taiseil, Taiseil will provide remote diagnosis within the Response times above. Where on-site attendance is required to resolve a Severity 1 or Severity 2 Incident affecting Sensor Equipment at a Facility, Taiseil will dispatch a Field Sensor Technician to arrive on site within twenty-four (24) hours after determining that attendance is required. On-site attendance to repair or replace Sensor Equipment covered by the warranty in Section 3.6 of the Agreement is at no charge.

## 7. REPORTING AND REVIEW

7.1 **Monthly Service Level Reports.** Within ten (10) business days after the end of each calendar month, Taiseil will deliver to Customer a written service level report for that month. Each report will include:

(a) the Monthly Availability achieved, both overall and for each Core Function;

(b) a list of each period of Downtime and Excluded Downtime, with its start and end times, duration, affected Core Functions and Facilities, and cause;

(c) the Service Credits earned for the month under Section 4, with the supporting calculation;

(d) the number of Incidents opened and closed by Severity Level, and Taiseil's performance against the Response and Resolution targets in Section 6.3;

(e) the status of corrective actions from any open root-cause report or remediation plan; and

(f) the Scheduled Maintenance planned for the following month.

7.2 **Supporting Data.** On Customer's reasonable request, Taiseil will provide the monitoring data and calculations underlying any monthly report within ten (10) business days after the request.

7.3 **Service Reviews.** Performance against this Schedule will be reviewed at the quarterly service reviews under Section 15.4 of the Agreement. Before each review, Taiseil will deliver a quarterly summary showing trends in Monthly Availability, Incidents, and support performance over the preceding three (3) months.

7.4 **Status Page.** Taiseil will maintain a status page, accessible to Customer's Authorized Users, showing the current operational status of each Core Function, active Incidents affecting the Platform, and scheduled maintenance. Taiseil will update the status page within fifteen (15) minutes after the start of any Severity 1 Incident and at least every thirty (30) minutes until Resolution. Information on the status page does not replace the notices and reports required by this Schedule.

## 8. BUSINESS CONTINUITY AND DATA RECOVERY

8.1 **Recovery Objectives.** Taiseil will maintain the business continuity and disaster recovery capabilities required by Section 8.2(h) of the Agreement, including a recovery point objective of no more than one (1) hour and a recovery time objective of no more than four (4) hours.

8.2 **Failover.** Taiseil will maintain a secondary hosting environment, in a hosting region geographically separate from the primary environment and located in the continental United States, capable of running the Core Functions. Taiseil will test failover to the secondary environment at least annually and will provide Customer with a written summary of the results of each test, including any failure to meet the recovery objectives and the corrective actions taken.

8.3 **Telemetry Integrity.** Following any Downtime affecting telemetry ingestion, Taiseil will, at Customer's request, provide a report identifying any period for which telemetry from Customer's Sensor Equipment was not received, was received late, or could not be recovered, by Facility, zone, and device.

## 9. GENERAL

9.1 **Changes to this Schedule.** This Schedule may be amended only in accordance with Section 17.7 of the Agreement. Taiseil may not reduce the Service Levels or Service Credits in this Schedule during the Term by updating its Documentation or its standard service level terms.

9.2 **Additional Facilities and Modules.** The Service Levels apply to all Facilities, modules, and Authorized Users added under any Order or amendment, unless the Order or amendment expressly provides otherwise.

9.3 **Notices.** Notices under Sections 5.2 and 9.1 must be given in accordance with Section 17.3 of the Agreement. Operational communications, maintenance notices, and monthly reports under this Schedule may be given by email to the contacts designated by each Party in writing from time to time.

9.4 **Designated Contacts.** Each Party will designate in writing, within ten (10) business days after the Effective Date, an operations contact and a backup contact for the purposes of this Schedule, and will keep those designations current. Customer's designated contacts will include at least one individual available twenty-four (24) hours a day to receive Severity 1 communications.

9.5 **Survival.** Sections 4.5, 5.3, and 7.2 survive termination or expiry of the Agreement to the extent necessary to give effect to them.

---

Acknowledged as Schedule B to the Software License and Subscription Agreement dated as of June 1, 2024.

**TAISEIL SOFTWARE, LLC**

By: ______________________________
Name: Corwin A. Hallstrom
Title: Chief Executive Officer
Date: May 29, 2024

**ZAIRASK COLD CHAIN LOGISTICS, INC.**

By: ______________________________
Name: Delphine R. Okonkwo-Barr
Title: President and Chief Operating Officer
Date: May 30, 2024