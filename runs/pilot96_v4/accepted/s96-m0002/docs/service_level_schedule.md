# SERVICE LEVEL SCHEDULE

## Lamir ThermaTrack Platform: Availability, Alert Delivery, Support and Service Credits

This Service Level Schedule (this "**Schedule**") is entered into as of March 1, 2025 by and between **Lamir Systems, LLC**, a Delaware limited liability company ("**Lamir**"), and **Fapun Cold Chain, Inc.**, a Delaware corporation ("**Licensee**"). It is the "Service Level Schedule" referred to in the Software License Agreement between Lamir and Licensee dated March 1, 2025 (the "**Agreement**").

## 1. SCOPE AND INTERPRETATION

1.1 **Application.** This Schedule sets out Lamir's commitments on the following for the Platform and the Hardware at every Covered Facility under every Statement of Work:

(a) availability;
(b) Alert delivery;
(c) maintenance windows;
(d) support response and resolution;
(e) Hardware replacement;
(f) business continuity; and
(g) service credits.

Under Section 2.2 of the Agreement, Lamir performs its obligations under this Schedule as part of its obligations under the Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement or, where applicable, the relevant Statement of Work. In this Schedule:

"**Alert Delivery Time**" means the time from the first reading that falls outside a configured threshold, plus any delay setting Licensee has configured for that zone, until the Alert is delivered through each configured channel. Delivery through a channel means delivery to the SMS gateway, e-mail relay, voice platform or push notification service.

"**Available**" means that Authorized Users can log in to the hosted Platform through the web application and the mobile applications, view current and historical readings, and acknowledge Alerts. It also means that the Platform is receiving readings from the gateways and generating and dispatching Alerts. "**Availability**" has a corresponding meaning.

"**Chronic Service Level Failure**" has the meaning given in Section 9.1.

"**Downtime**" means any period during which the Platform is not Available, measured in minutes. Excluded Downtime is not Downtime.

"**Excluded Downtime**" has the meaning given in Section 2.4.

"**Incident**" means any failure, degradation or malfunction of the Platform or the Hardware, or any other event that interrupts or impairs the service the Platform provides.

"**Monthly Subscription Fee**" means, for each Statement of Work, one-twelfth of the annual subscription fee payable under that Statement of Work for the calendar month concerned. Where a Statement of Work provides for pro rata invoicing during deployment, it means one-twelfth of the pro rata annual amount for that month.

"**Resolution**" means the restoration of the affected function to full operation, by a permanent fix or by a workaround that Licensee has accepted, acting reasonably. A workaround must not require Licensee to revalidate the Platform or to adopt manual temperature-recording procedures for more than forty-eight (48) hours. "**Resolve**" has a corresponding meaning.

"**Response**" means that a qualified Lamir support engineer has acknowledged an Incident to Licensee's reporting contact by telephone or e-mail and has started active diagnosis. An automated acknowledgment is not a Response.

"**Scheduled Maintenance**" means maintenance of the hosted Platform performed within a Maintenance Window in accordance with Section 4.

"**Scheduled Minutes**" means the total number of minutes in the calendar month concerned.

"**Service Credit**" means a credit calculated under Section 8.

"**Severity Level**" means the severity classification of an Incident under Section 5.2.

1.3 **Measurement Period.** Unless this Schedule states otherwise, each service level is measured over each calendar month. The first measurement period for a Statement of Work begins on Go-Live under that Statement of Work. If that period is a partial month, the service levels apply to it pro rata.

## 2. PLATFORM AVAILABILITY

2.1 **Availability Commitment.** Lamir shall ensure that the hosted Platform is Available at least 99.9% per calendar month (the "**Availability Commitment**").

2.2 **Calculation.** Availability for each calendar month is calculated as follows, expressed as a percentage and rounded to two decimal places:

Availability % = ((Scheduled Minutes − Excluded Downtime − Downtime) ÷ (Scheduled Minutes − Excluded Downtime)) × 100

2.3 **Monitoring.** Lamir shall measure Availability through:

(a) automated synthetic transactions run at least every sixty (60) seconds from at least two monitoring locations that are geographically separate from the primary hosting region; and
(b) gateway heartbeat monitoring, which detects any loss of the Platform's ability to receive readings.

Downtime begins at the earlier of the first failed synthetic transaction confirmed by a second monitoring location and the time Licensee reports the Incident, if Lamir later confirms it. Downtime ends when the Platform is again Available. Lamir shall keep the monitoring records for at least twenty-four (24) months and make them available to Licensee on request.

2.4 **Excluded Downtime.** The following is excluded from the calculation in Section 2.2 ("**Excluded Downtime**"):

(a) Scheduled Maintenance performed in accordance with Section 4;
(b) unavailability caused by a failure of Licensee-provided network infrastructure or internet connectivity at a Covered Facility, to the extent Section 4.4 of the Agreement relieves Lamir of responsibility for it;
(c) unavailability caused by Licensee's or its Authorized Users' use of the Platform in breach of the Agreement or contrary to the Documentation, after Lamir has given notice of the breach;
(d) suspension in accordance with Section 12.7 of the Agreement; and
(e) unavailability caused by a Force Majeure Event, except to the extent Lamir's business continuity and disaster recovery plan under Section 7.5 of the Agreement and Section 7 of this Schedule, if properly implemented, would have prevented or limited it.

Unavailability caused by Lamir's hosting providers, subcontractors, telecommunications carriers engaged by Lamir (including cellular backhaul supplied by Lamir) or third-party notification services engaged by Lamir is not Excluded Downtime.

2.5 **Local Logging.** Excluded Downtime does not relieve Lamir of its obligation under Section 7.3 of the Agreement. Lamir shall ensure that the Hardware continues to log readings locally during any period in which the Platform is not Available. Lamir shall also ensure that buffered readings are uploaded to the Platform and placed in the correct position in the audit trail once Availability is restored. Each gateway shall have buffer capacity for at least seventy-two (72) hours of readings from all connected sensors.

## 3. ALERT DELIVERY

3.1 **Alert Delivery Commitment.** Lamir shall ensure that, in each calendar month, at least 99.5% of Alerts are delivered through every configured channel within an Alert Delivery Time of two (2) minutes. Lamir shall also ensure that no Alert is delivered later than fifteen (15) minutes after its trigger, other than during Excluded Downtime.

3.2 **Gateway Alerting.** Lamir shall configure each gateway to generate a local audible and visual alarm when a monitored reading exceeds a critical threshold that Licensee designates. The gateway shall do this even when it cannot reach the hosted Platform.

3.3 **Device Health Alerts.** The Platform shall generate an Alert within fifteen (15) minutes after any of the following:

(a) a sensor fails to report for two (2) consecutive reporting intervals;
(b) a gateway loses connection to the hosted Platform over all available paths; or
(c) a gateway switches from wired connectivity to cellular backhaul.

The Platform shall generate low-battery Alerts in accordance with Section 5.6 of the Agreement, at least thirty (30) days before the projected battery depletion date.

3.4 **Measurement.** Lamir shall measure Alert Delivery Time from the Platform's dispatch logs and from delivery receipts that the channel providers return. Lamir shall report Alert delivery performance by Covered Facility and by channel in the monthly service report under Section 10.1.

3.5 **Failed Delivery.** If the Platform does not receive a delivery receipt for an Alert within five (5) minutes, it shall resend the Alert through every other configured channel for that zone and escalate it to the next escalation contact.

## 4. MAINTENANCE WINDOWS

4.1 **Maintenance Windows.** Lamir may perform Scheduled Maintenance only during the following windows (each, a "**Maintenance Window**"):

(a) a standard weekly window from 1:00 a.m. to 4:00 a.m. Eastern Time on Sunday; and
(b) up to four (4) extended windows in each calendar year, each lasting no more than six (6) hours, between 12:00 a.m. and 6:00 a.m. Eastern Time on a Sunday that Lamir designates by notice under Section 4.2.

4.2 **Notice.** Lamir shall give Licensee at least the following written notice of Scheduled Maintenance, stating the expected duration and the functions affected:

(a) five (5) Business Days for any Scheduled Maintenance in a standard weekly window that is expected to make the Platform unavailable to Authorized Users; and
(b) fifteen (15) Business Days for any extended window.

Notice of a major version release is also subject to the notice periods in Section 7.2 of the Agreement.

4.3 **Limits.** Total Scheduled Maintenance in any calendar month shall not exceed eight (8) hours. Any time that exceeds that limit, or that falls outside a Maintenance Window, is Downtime.

4.4 **Continuity During Maintenance.** During Scheduled Maintenance, Lamir shall use its redundant hosting environment so that Alerts continue to be generated and dispatched wherever technically feasible. If Alert dispatch from the hosted Platform will be interrupted, Lamir shall say so in its notice under Section 4.2. Gateway local alarms under Section 3.2 shall remain active throughout.

4.5 **Emergency Maintenance.** Lamir may perform emergency maintenance outside a Maintenance Window only to address a critical security vulnerability or to prevent imminent failure of the Platform. Lamir shall give Licensee as much notice as is reasonably practicable. Emergency maintenance is Downtime.

## 5. SUPPORT AND INCIDENT MANAGEMENT

5.1 **Support Channels.** Lamir shall provide support through:

(a) a telephone support line staffed by qualified support engineers 24 hours per day, 7 days per week, 365 days per year, for Severity 1 and Severity 2 Incidents and for any Incident affecting monitoring or Alert delivery;
(b) a web-based support portal and e-mail support, monitored 24 hours per day, 7 days per week, 365 days per year; and
(c) for Severity 3 and Severity 4 Incidents, telephone support from 8:00 a.m. to 8:00 p.m. Eastern Time on Business Days.

Lamir shall give every Incident a unique ticket number and shall make ticket status visible to Licensee through the support portal.

5.2 **Severity Levels.** Licensee assigns the initial Severity Level when it reports an Incident, acting reasonably. Lamir may propose a change to the Severity Level, but the change takes effect only if Licensee agrees, acting reasonably. The Severity Levels are:

| Severity Level | Description |
|---|---|
| Severity 1 (Critical) | The Platform is not Available, or Alerts are not being generated or delivered, for one or more monitored zones at any Covered Facility. This includes any failure of a gateway or loss of readings from multiple sensors that leaves a monitored zone without monitoring, and any actual or suspected loss or corruption of Licensee Data or audit trails. |
| Severity 2 (High) | A material function of the Platform is impaired, but monitoring and Alert delivery continue for all monitored zones. Examples are failure of a single Alert channel, failure of a single sensor where redundant sensors keep the zone monitored, failure of compliance reporting or electronic signature functions, or material performance degradation. |
| Severity 3 (Medium) | A non-material function of the Platform is impaired, or a workaround is available that does not affect monitoring, Alert delivery, data integrity or regulatory compliance. |
| Severity 4 (Low) | Cosmetic defects, documentation errors, general questions and enhancement requests. |

5.3 **Response and Resolution Times.** Lamir shall meet the following Response and Resolution times for at least ninety-five percent (95%) of Incidents at each Severity Level in each calendar month. Lamir shall also meet them for every Severity 1 Incident.

| Severity Level | Response Time | Status Updates | Resolution Time |
|---|---|---|---|
| Severity 1 | 15 minutes, 24x7 | Every 60 minutes until Resolution | 4 hours |
| Severity 2 | 1 hour, 24x7 | Every 4 hours until Resolution | 24 hours |
| Severity 3 | 4 Business Hours | Every 2 Business Days | 10 Business Days |
| Severity 4 | 2 Business Days | On request | Next scheduled release, or as agreed |

In this Section 5.3, "**Business Hours**" means 8:00 a.m. to 8:00 p.m. Eastern Time on Business Days.

5.4 **Time Measurement.** Response and Resolution times run from the earlier of:

(a) the time Licensee reports the Incident through any channel in Section 5.1; and
(b) the time Lamir's own monitoring detects the Incident.

Time does not run while Lamir is waiting for information or access that it has reasonably requested from Licensee and that is needed to progress the Incident. Lamir must have made the request promptly and in writing, and Licensee must not yet have provided the information or access.

5.5 **Escalation.** If Lamir does not Resolve a Severity 1 Incident within two (2) hours, it shall escalate the Incident to its Vice President of Customer Operations. If Lamir does not Resolve a Severity 1 Incident within its Resolution time, it shall escalate the Incident to its Chief Technology Officer. In either case Lamir shall notify Licensee's project manager or other designated contact of the escalation. Lamir shall keep an escalation contact list current and provide it to Licensee.

5.6 **Root Cause Analysis.** For each Severity 1 Incident, and for each Severity 2 Incident that recurs within thirty (30) days, Lamir shall deliver a written root cause analysis within five (5) Business Days after Resolution. The analysis shall set out:

(a) a timeline of the Incident;
(b) the root cause;
(c) the Covered Facilities, monitored zones and Licensee Data affected;
(d) any gaps in readings or Alerts; and
(e) the corrective and preventive actions Lamir will take, with target dates.

Lamir shall provide the information Licensee reasonably needs to document the Incident under its deviation and quality procedures and under the Quality Agreement.

## 6. HARDWARE SUPPORT AND REPLACEMENT

6.1 **Hardware Replacement Times.** If an item of Hardware fails or breaches the warranty in Section 5.4 of the Agreement, Lamir shall make the following available at the affected Covered Facility within the times below:

| Hardware Item | On-Site Spare Available | No On-Site Spare Available |
|---|---|---|
| Gateway | Remote guidance for swap-out within 1 hour; new unit configured and reporting within 4 hours | Replacement delivered and reporting within 24 hours |
| Sensor or probe | Remote guidance for swap-out within 4 hours; new unit registered and reporting within 8 hours | Replacement delivered and reporting within 2 Business Days |
| Repeater | Replacement reporting within 1 Business Day | Replacement delivered and reporting within 2 Business Days |

6.2 **Advance Replacement.** Lamir shall ship replacement Hardware in advance and shall not wait for return of the failed unit. Lamir shall pay for return shipping of failed units. Licensee shall make failed units available for collection within thirty (30) days after the replacement is installed.

6.3 **Field Service.** Lamir shall dispatch a field technician to a Covered Facility in either of the following cases, and the technician shall arrive within the following times:

(a) where Licensee personnel cannot complete a swap-out with remote guidance, within eight (8) hours after Licensee's request for a Severity 1 Incident and within two (2) Business Days for any other Incident; and
(b) where Lamir's remote diagnosis indicates that on-site work is needed.

6.4 **Calibration Status.** Lamir shall ensure that no sensor or probe in service at a Covered Facility is used past the expiry of its calibration certificate. Lamir shall report calibration status by Covered Facility monthly. It shall give Licensee at least sixty (60) days' notice of each scheduled recalibration or swap-out visit under Section 5.3 of the Agreement and the applicable Statement of Work.

6.5 **Out-of-Tolerance Findings.** If recalibration of a returned sensor or probe shows that it was outside its accuracy tolerance as found, Lamir shall notify Licensee in writing within five (5) Business Days. The notice shall state:

(a) the device identifier;
(b) the monitored zone;
(c) the magnitude of the deviation; and
(d) the period since the last conforming calibration.

This allows Licensee to assess the impact on product stored in that zone under the Quality Agreement.

## 7. BUSINESS CONTINUITY AND DISASTER RECOVERY

7.1 **Redundant Hosting.** Lamir shall host the Platform in a primary hosting region and a secondary hosting region in the continental United States, at least two hundred fifty (250) miles apart. Licensee Data shall be continuously replicated to the secondary region.

7.2 **Recovery Objectives.** If the primary hosting region suffers a disaster or a prolonged outage, Lamir shall restore the Platform in the secondary region within the following objectives:

(a) a recovery time objective (RTO) of four (4) hours for Platform Availability and two (2) hours for Alert generation and dispatch; and
(b) a recovery point objective (RPO) of fifteen (15) minutes for Licensee Data held on the hosted Platform.

Readings buffered on gateways under Section 2.5 do not count as lost for RPO purposes if they are uploaded once Availability is restored.

7.3 **Testing.** Lamir shall test failover to the secondary region at least annually, in accordance with Section 7.5 of the Agreement. Lamir shall give Licensee at least thirty (30) days' notice of each test that may affect Availability, and shall perform any such test within a Maintenance Window. Lamir shall give Licensee a summary of the test results within thirty (30) days after each test.

7.4 **Backups.** Lamir shall take full backups of Licensee Data at least daily and incremental backups at least hourly. Backups shall be encrypted and kept in a location separate from both hosting regions for at least ninety (90) days. Lamir shall test restoration from backup at least quarterly.

## 8. SERVICE CREDITS

8.1 **Availability Credits.** If Availability in a calendar month falls below the Availability Commitment, Licensee is entitled to a Service Credit for each affected Statement of Work. The credit is a percentage of the Monthly Subscription Fee for that month:

| Availability in the Calendar Month | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% | 30% |

8.2 **Alert Delivery Credits.** Licensee is entitled to a further Service Credit equal to ten percent (10%) of the Monthly Subscription Fee for the month in which either of the following occurs:

(a) the Alert delivery commitment in Section 3.1 is not met; or
(b) any Alert is delivered later than fifteen (15) minutes after its trigger, or not at all, other than during Excluded Downtime.

8.3 **Support Credits.** Licensee is entitled to a Service Credit for each Severity 1 Incident that Lamir fails to Resolve within its Resolution time. The credit is two percent (2%) of the Monthly Subscription Fee for each full or partial hour by which Resolution exceeds that time. Licensee is entitled to a Service Credit of five percent (5%) of the Monthly Subscription Fee for any calendar month in which Lamir fails to meet the Response and Resolution commitments in Section 5.3 for Severity 2 Incidents.

8.4 **Hardware Credits.** Licensee is entitled to a Service Credit for each failure to meet a gateway replacement time in Section 6.1. The credit is one percent (1%) of the Monthly Subscription Fee for each full or partial four-hour period of delay, up to a maximum of ten percent (10%) of the Monthly Subscription Fee in any calendar month.

8.5 **Maximum Credits.** The total Service Credits under this Section 8 for any Statement of Work in any calendar month shall not exceed fifty percent (50%) of the Monthly Subscription Fee for that month.

8.6 **Calculation and Application.** Lamir shall calculate Service Credits and report them in the monthly service report under Section 10.1. The credits are applied automatically, and Licensee does not need to make a claim. Lamir shall apply each Service Credit against the next invoice for subscription fees under the affected Statement of Work. If no further invoice will be issued, Lamir shall pay the amount to Licensee within thirty (30) days. If Licensee disputes a calculation, it may give notice within sixty (60) days after receiving the monthly service report, and the dispute is handled under Section 8.3 of the Agreement.

8.7 **Nature of Service Credits.** Service Credits have the nature and effect described in Section 15.5 of the Agreement.

8.8 **Earn-Back.** Lamir has no right to earn back, offset or reduce any Service Credit because of performance above a service level in any other month.

## 9. CHRONIC SERVICE LEVEL FAILURE

9.1 **Definition.** A "**Chronic Service Level Failure**" occurs under a Statement of Work if any of the following happens:

(a) Availability falls below the Availability Commitment in any three (3) consecutive calendar months, or in any four (4) calendar months within a rolling twelve (12) month period;
(b) Availability falls below 98.0% in any single calendar month;
(c) a Service Credit is payable under Section 8.2 in any three (3) calendar months within a rolling twelve (12) month period;
(d) any single period of Downtime, or any single interruption of Alert generation or dispatch, lasts longer than twelve (12) consecutive hours; or
(e) three (3) or more Severity 1 Incidents in a rolling ninety (90) day period result in a loss of monitoring of any monitored zone at a Covered Facility for more than one (1) hour each.

9.2 **Consequences.** If a Chronic Service Level Failure occurs, Licensee may exercise its termination right under Section 12.6 of the Agreement by written notice. Licensee must give the notice within one hundred twenty (120) days after the end of the calendar month in which the Chronic Service Level Failure occurs. This termination right is in addition to Licensee's other rights and remedies under the Agreement.

9.3 **Remediation Plan.** Within ten (10) Business Days after any calendar month in which Availability falls below the Availability Commitment, Lamir shall deliver a written remediation plan to Licensee. The plan shall describe the causes of the failure and the steps Lamir will take to prevent recurrence. Lamir shall report on progress against the plan at each steering committee meeting until the steering committee agrees that the plan is complete. Delivery or performance of a remediation plan does not limit Section 9.2.

## 10. REPORTING AND SERVICE REVIEWS

10.1 **Monthly Service Report.** Within ten (10) Business Days after the end of each calendar month, Lamir shall deliver to Licensee a service report. The report shall cover the items listed in the applicable Statement of Work and, at a minimum:

(a) Availability for the month, with each period of Downtime and Excluded Downtime itemized by start time, end time, cause and classification;
(b) Alert delivery performance by Covered Facility and by channel, including every Alert delivered outside the times in Section 3.1;
(c) all Incidents opened, Resolved and open, by Severity Level, with Response and Resolution times measured against Section 5.3;
(d) Hardware failures and replacements, measured against Section 6.1, and spare stock levels;
(e) calibration status by Covered Facility, including upcoming recalibration dates and any out-of-tolerance findings;
(f) Scheduled Maintenance and emergency maintenance performed;
(g) Service Credits payable; and
(h) the status of any remediation plan under Section 9.3.

10.2 **Quarterly Reviews.** The service levels and the monthly service reports shall be reviewed at the steering committee meetings held under the applicable Statement of Work. Lamir shall present trends, recurring Incidents and planned improvements to the Platform and support processes.

10.3 **Access to Data.** Lamir shall give Licensee read-only access, through the Platform or the support portal, to real-time status information for the hosted Platform and to historical Availability and Alert delivery data.

10.4 **Records.** Lamir shall keep the records underlying each monthly service report for at least three (3) years. Those records are subject to Section 8.8 of the Agreement.

## 11. LICENSEE COOPERATION

11.1 **Reporting Incidents.** Licensee shall report Incidents through the channels in Section 5.1. It shall provide the information reasonably available to it, including the affected Covered Facility, monitored zone, device identifiers and a description of the symptoms.

11.2 **Contacts.** Licensee shall keep current in the Platform the escalation contacts and notification routing for each monitored zone, in accordance with Section 4.3 of the Agreement. Lamir is not responsible for an Alert failing to reach a person whom Licensee has not configured as a recipient. Lamir remains responsible for delivering each Alert to each configured recipient through each configured channel.

11.3 **On-Site Assistance.** Where Section 6.1 contemplates swap-out with remote guidance, Licensee shall make reasonably available a trained member of its personnel at the Covered Facility to perform the swap-out. Any delay in Licensee making that person available is excluded from the replacement time.

## 12. GENERAL

12.1 **Changes to this Schedule.** This Schedule may be amended only in accordance with Section 19.4 of the Agreement. Lamir may not reduce any service level or Service Credit by changing the Documentation, its support policies or the Platform. Lamir may improve a service level by notice to Licensee.

12.2 **Statements of Work.** A Statement of Work may set additional or more stringent service levels for the Covered Facilities under it. Each such service level applies in addition to this Schedule.

12.3 **Notices.** Notices under this Schedule, other than operational communications about Incidents, shall be given in accordance with Section 19.1 of the Agreement. Operational communications about Incidents may be given through the support portal, by e-mail or by telephone.

12.4 **Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 19.13 of the Agreement.

IN WITNESS WHEREOF, the Parties have executed this Service Level Schedule as of March 1, 2025.

**LAMIR SYSTEMS, LLC**

By: _______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 1, 2025

**FAPUN COLD CHAIN, INC.**

By: _______________________________
Name: Teresa M. Valcourt
Title: Chief Operating Officer
Date: March 1, 2025