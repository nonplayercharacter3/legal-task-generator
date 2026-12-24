# SCHEDULE 1 – SERVICE LEVEL SCHEDULE

**to the Software License and Subscription Agreement dated as of January 15, 2026 between Peipart Surgical Systems, LLC ("Licensor") and Nogon Orthopedics, Inc. ("Licensee")**

## 1. INTRODUCTION AND SCOPE

**1.1 Purpose.** This Service Level Schedule is Schedule 1 to the Software License and Subscription Agreement dated as of January 15, 2026 between Licensor and Licensee (the "**Agreement**"). It sets out the Service Levels for the availability of the Software and for technical support. It also sets out the Monthly Service Report, the service credits payable when the Service Levels are not met, and Licensee's other rights and remedies for Service Level failures.

**1.2 Application.** This Service Level Schedule applies to each Order Form and to each module of the Software licensed under it, from that Order Form's Subscription Start Date. Unless an Order Form provides otherwise, Service Level performance is measured and reported separately for each Order Form.

**1.3 Defined Terms.** Capitalized terms used but not defined in this Service Level Schedule have the meanings given in the Agreement. Under Section 1.2 of the Agreement, the definitions in Section 1 of the Agreement apply in this Service Level Schedule.

**1.4 Relationship to the Agreement.** This Service Level Schedule forms part of the Agreement under Section 16.18 of the Agreement. It may be amended only in accordance with Section 16.5 of the Agreement.

## 2. DEFINITIONS

In this Service Level Schedule, the following terms have the following meanings:

"**Availability Commitment**" has the meaning given in Section 3.1.

"**Chronic SLA Failure**" has the meaning given in Section 5.2.

"**Core Functions**" means the following functions of the Software: (a) Authorized User log-in and authentication; (b) receipt of patient imaging through the imaging intake channels configured for a Site; (c) creation and progression of case files, including segmentation and three-dimensional modeling; (d) implant templating using loaded Implant Templates; (e) surgeon review and sign-off of surgical plans; and (f) viewing, retrieval and export of signed-off surgical plans in PDF and DICOM formats.

"**Downtime**" means each minute during which one or more Core Functions are unavailable to Authorized Users at one or more Sites, or are degraded to the point that Authorized Users cannot reasonably use them, as measured in accordance with Section 3.3. Downtime excludes Scheduled Maintenance and Excluded Events.

"**Emergency Maintenance**" means maintenance that is not Scheduled Maintenance and that Licensor reasonably determines is necessary to address an imminent security vulnerability or to prevent or remedy a material degradation of the Software.

"**Excluded Events**" has the meaning given in Section 3.4.

"**Incident**" means any single event, or series of related events arising from the same cause, that causes Downtime or a failure of the Software to perform materially in accordance with the Documentation.

"**Measurement Month**" means each calendar month during the Subscription Term of an Order Form. If an Order Form's Subscription Start Date is not the first day of a calendar month, the first Measurement Month for that Order Form is the period from the Subscription Start Date to the last day of that calendar month.

"**Monthly Availability**" means, for an Order Form and a Measurement Month, the percentage calculated under Section 3.2.

"**Monthly Fees**" means, for an Order Form and a Measurement Month: (a) one-twelfth (1/12) of the annual platform Subscription Fee payable under that Order Form for the contract year in which the Measurement Month falls; plus (b) the Per-Case Fees invoiced under that Order Form for that Measurement Month.

"**Resolution**" means the restoration of the affected Core Function or functionality to Authorized Users, either by a permanent fix or by a workaround that is reasonably acceptable to Licensee, and "**Resolve**" has a corresponding meaning.

"**Response**" means acknowledgment of an Incident by a qualified Licensor support engineer who has begun work on it and has communicated with the reporting Authorized User or Licensee contact by telephone, e-mail or the support portal.

"**Scheduled Maintenance**" means maintenance performed within a Maintenance Window and notified in accordance with Section 4.2.

"**Maintenance Window**" has the meaning given in Section 4.1.

"**Severity Level**" means the classification of an Incident under Section 6.2.

## 3. AVAILABILITY

**3.1 Availability Commitment.** Licensor shall make the Core Functions available to Authorized Users at all Sites so that Monthly Availability for each Order Form is at least ninety-nine and one-half percent (99.5%) in each Measurement Month (the "**Availability Commitment**").

**3.2 Calculation.** Monthly Availability is calculated as follows and expressed as a percentage to two decimal places:

> Monthly Availability = ((Total Minutes − Downtime Minutes) ÷ Total Minutes) × 100

where "**Total Minutes**" means the total number of minutes in the Measurement Month, less the minutes of Scheduled Maintenance in that Measurement Month, and "**Downtime Minutes**" means the total minutes of Downtime in that Measurement Month.

**3.3 Measurement.** Licensor shall measure availability continuously, using automated synthetic transaction monitoring that tests each Core Function at intervals of not more than one (1) minute from at least two (2) monitoring locations in the United States that are independent of Licensor's primary hosting region. Downtime begins at the earlier of: (a) the first failed monitoring check that is confirmed by a second consecutive failed check; and (b) the time Licensee or an Authorized User first reports the Incident to Licensor's support desk, if Licensor's monitoring does not detect it. Downtime ends when the affected Core Function is restored, as confirmed by Licensor's monitoring. If an Incident affects only some Sites, the full period of the Incident counts as Downtime.

**3.4 Excluded Events.** Downtime does not include unavailability to the extent caused by any of the following (each, an "**Excluded Event**"):

(a) Scheduled Maintenance;

(b) Emergency Maintenance, up to a total of four (4) hours in any Measurement Month, provided that Licensor gives notice in accordance with Section 4.3;

(c) a failure of Licensee's or a Site's own internet connectivity, workstations, browsers, imaging systems or local networks, or of Licensee's identity provider, that is not caused by Licensor;

(d) any act or omission of Licensee or an Authorized User in breach of the Agreement, or any use of the Software contrary to the Documentation;

(e) a suspension of access by Licensor in accordance with Section 6.6 of the Agreement; or

(f) a Force Majeure Event under Section 16.8 of the Agreement, other than an event that Licensor's business continuity and disaster recovery plan under Section 3.5 of the Agreement is designed to address.

Failures of Licensor's third-party hosting providers, subcontractors or Third-Party Components are not Excluded Events.

**3.5 Disputes Over Measurement.** If Licensee reasonably believes that the Downtime recorded in a Monthly Service Report is understated, it may notify Licensor in writing, with supporting information such as support ticket records or Site reports. The parties shall review the information in good faith. Licensor shall correct the Monthly Service Report and any affected service credit calculation if the review shows that Downtime was understated.

## 4. MAINTENANCE

**4.1 Maintenance Windows.** Licensor shall perform Scheduled Maintenance only between 10:00 p.m. on Saturday and 4:00 a.m. on the following Sunday, Eastern Time (each, a "**Maintenance Window**"). Scheduled Maintenance shall not exceed six (6) hours in any Measurement Month in total.

**4.2 Notice of Scheduled Maintenance.** Licensor shall give Licensee at least five (5) Business Days' notice of each Scheduled Maintenance, by e-mail to the operational contacts designated by Licensee and by posting on Licensor's customer portal. The notice shall describe the expected duration, the Core Functions affected and any action required of Authorized Users. Maintenance that exceeds the notified Maintenance Window counts as Downtime for the minutes outside the Maintenance Window.

**4.3 Emergency Maintenance.** Licensor shall give Licensee as much notice of Emergency Maintenance as is reasonably practicable in the circumstances, and in any event at least two (2) hours' notice except where a shorter period is necessary to address an actively exploited security vulnerability. Licensor shall not perform Emergency Maintenance between 5:00 a.m. and 6:00 p.m. local time at any affected Site on a Business Day unless it is necessary to prevent or remedy a Severity 1 Incident.

**4.4 Updates.** Licensor shall deploy Updates during Maintenance Windows. Section 2.4 of the Agreement applies to the notice of any Update that materially changes user workflows, clinical outputs, data formats or integrations.

## 5. SERVICE CREDITS AND REMEDIES

**5.1 Service Credits.** If Monthly Availability for an Order Form in any Measurement Month falls below the Availability Commitment, Licensor shall issue Licensee a service credit equal to the following percentage of the Monthly Fees for that Order Form and Measurement Month:

| **Monthly Availability** | **Service Credit (% of Monthly Fees)** |
|---|---|
| Less than 99.50% but at least 99.00% | 5% |
| Less than 99.00% but at least 98.00% | 10% |
| Less than 98.00% but at least 97.00% | 15% |
| Less than 97.00% | 25% |

Licensor shall also issue Licensee a service credit of two percent (2%) of the Monthly Fees for that Order Form and Measurement Month for each Severity 1 Incident in that Measurement Month for which Licensor fails to meet the Response time or Resolution target in Section 6.3. The total service credits for any Order Form and Measurement Month shall not exceed thirty percent (30%) of the Monthly Fees for that Order Form and Measurement Month. Service credits are calculated by Licensor and stated in the Monthly Service Report. Licensee does not need to request them.

**5.2 Chronic SLA Failure.** If Monthly Availability for an Order Form falls below the Availability Commitment in each of three (3) consecutive Measurement Months (a "**Chronic SLA Failure**"), Licensee may terminate the affected Order Form by written notice to Licensor given within thirty (30) days after delivery of the Monthly Service Report showing the third consecutive failure. Termination takes effect on the date of Licensee's notice or on any later date stated in it. On termination under this Section 5.2, Licensor shall refund any Fees prepaid for the period after the effective date of termination, Section 12.7 of the Agreement applies, and Licensor shall issue all service credits accrued up to the effective date of termination.

**5.3 Application and Payment of Service Credits.** Licensor shall apply each service credit against the next invoice issued under the affected Order Form after the Monthly Service Report that states it. If no further invoice is to be issued under that Order Form, or if the next invoice is not large enough to absorb the full credit, Licensor shall pay the unapplied amount to Licensee within thirty (30) days after delivery of the relevant Monthly Service Report or the effective date of expiration or termination of the Order Form, whichever is later. Service credits are not a penalty. The parties agree that they are a reasonable price adjustment reflecting the reduced value of the Software to Licensee.

**5.4 Sole and Exclusive Remedies.** The service credits under Sections 5.1 and 5.3 and the termination right under Section 5.2 are Licensee's sole and exclusive remedies for any failure by Licensor to meet the Service Levels. This Section 5.4 does not limit: (a) Licensee's rights under Section 10.2 of the Agreement in respect of a failure of the Software to perform materially in accordance with the Documentation; (b) Licensee's rights under Section 7 or Section 11 of the Agreement in respect of a Security Incident; (c) Licensee's rights under Section 16.8 of the Agreement; or (d) Licensor's obligations under Section 7 of this Service Level Schedule.

**5.5 Measurement Months Before Go-Live.** Service credits accrue under Section 5.1 from the first Measurement Month in which Go-Live (as defined in the applicable Order Form) has occurred at any Site under the affected Order Form.

## 6. SUPPORT

**6.1 Support Channels.** Licensor shall provide technical support to Licensee's account administrators, clinical specialists and Authorized Users through: (a) a toll-free support telephone line; (b) e-mail to Licensor's support desk; and (c) Licensor's online support portal. Each Incident shall be logged as a ticket with a unique reference number, and Licensee shall have access through the portal to the status and history of each ticket raised under its account.

**6.2 Severity Levels.** The reporting party shall assign each Incident an initial Severity Level in accordance with the following table. Licensor may reclassify an Incident only with the agreement of Licensee's reporting contact, which shall not be unreasonably withheld.

| **Severity Level** | **Description** |
|---|---|
| Severity 1 (Critical) | A Core Function is unavailable at one or more Sites, or Authorized Users cannot retrieve signed-off surgical plans for a procedure scheduled within the next forty-eight (48) hours, and no workaround is available. |
| Severity 2 (High) | A Core Function is materially degraded, or a non-core function of the Software is unavailable, so that the work of Authorized Users is seriously impaired, but a workaround is available or no scheduled procedure is affected within the next forty-eight (48) hours. |
| Severity 3 (Medium) | A function of the Software does not perform in accordance with the Documentation, with a limited effect on the work of Authorized Users. |
| Severity 4 (Low) | A cosmetic defect, a documentation error, a general question or a feature request. |

**6.3 Response and Resolution Targets.** Licensor shall meet the following Response times and use commercially reasonable efforts to meet the following Resolution targets:

| **Severity Level** | **Response Time** | **Resolution Target** | **Status Updates** |
|---|---|---|---|
| Severity 1 | 15 minutes, at all times | 4 hours | Every 30 minutes until Resolution |
| Severity 2 | 1 hour during Support Hours | 1 Business Day | Every 4 hours during Support Hours |
| Severity 3 | 4 hours during Support Hours | 10 Business Days, or the next scheduled Update | Weekly |
| Severity 4 | 1 Business Day | As agreed, or the next scheduled Update | On request |

Response times run from the time the Incident is reported to Licensor through a support channel or, if earlier, the time Licensor's monitoring detects it.

**6.4 Support Hours.** "**Support Hours**" means 7:00 a.m. to 8:00 p.m., Eastern Time, on Business Days. Severity 1 Incidents are supported twenty-four (24) hours a day, seven (7) days a week, including weekends and public holidays.

**6.5 Enterprise Support Tier.** Licensee's Enterprise support tier includes, in addition to the support described in Sections 6.1 through 6.4:

(a) extended-hours coverage for Severity 1 and Severity 2 Incidents from 5:00 a.m. local time at each Site on each weekday, for Sites with early-morning surgical schedules;

(b) a priority telephone queue for Licensee's account administrators and clinical specialists;

(c) the dedicated customer success manager required by Section 3.2 of the Agreement, who shall act as Licensee's escalation contact for unresolved Incidents; and

(d) a monthly ticket review with Licensee's operational contacts, covering open Incidents, trends and planned remediation.

**6.6 Escalation.** If a Severity 1 Incident is not Resolved within two (2) hours after Response, Licensor shall escalate it to its Vice President of Engineering or equivalent officer. If a Severity 1 Incident is not Resolved within the Resolution target, Licensor shall escalate it to its Chief Technology Officer, and Licensee's commercial contact may request an executive call with Licensor's Chief Executive Officer. Escalation under this Section 6.6 is separate from the dispute escalation procedure in Section 16.3 of the Agreement.

**6.7 Licensee Cooperation.** Licensee shall use reasonable efforts to provide Licensor with information reasonably required to diagnose an Incident, such as Site identifiers, case identifiers (excluding patient identifiers unless required and transmitted securely), screenshots and error messages. Licensee is not required to provide Protected Health Information through the support channels except as permitted by Section 7.7 of the Agreement.

## 7. MONTHLY SERVICE REPORTS AND ROOT CAUSE ANALYSIS

**7.1 Delivery.** Licensor shall deliver a Monthly Service Report for each Order Form within five (5) Business Days after the end of each Measurement Month. Under Section 16.7 of the Agreement, Monthly Service Reports may be delivered by e-mail or through Licensor's customer portal to the contacts designated by Licensee from time to time, including the contacts identified in the applicable Order Form.

**7.2 Contents.** Each Monthly Service Report shall state, for the affected Order Form and Measurement Month:

(a) Total Minutes, Downtime Minutes and Monthly Availability, and whether the Availability Commitment was met;

(b) each Incident causing Downtime, with its date, start and end times (Eastern Time), duration, Core Functions and Sites affected, and Licensor's summary of its cause;

(c) each Scheduled Maintenance and Emergency Maintenance performed, with its notified and actual duration;

(d) any period Licensor treats as an Excluded Event, and the basis for that treatment;

(e) the number of Incidents reported by Severity Level, and Licensor's performance against the Response times and Resolution targets in Section 6.3;

(f) the service credit payable under Section 5.1, and the calculation of it; and

(g) the Monthly Availability for each of the two (2) preceding Measurement Months, if any.

**7.3 Root Cause Analysis.** For each Severity 1 Incident, Licensor shall deliver to Licensee: (a) a preliminary root cause analysis within three (3) Business Days after Resolution; and (b) a final written root cause analysis within ten (10) Business Days after Resolution, describing the cause of the Incident, the steps taken to Resolve it and the preventive measures Licensor has taken or will take to prevent recurrence, with target dates. Licensor shall deliver a final root cause analysis for any Severity 2 Incident on Licensee's reasonable request.

**7.4 Remediation Plan.** If Monthly Availability for an Order Form falls below the Availability Commitment in any two (2) Measurement Months within any rolling period of six (6) Measurement Months, Licensor shall, within fifteen (15) Business Days after delivery of the Monthly Service Report showing the second failure, deliver a written remediation plan to Licensee and review it with Licensee's commercial contact. Licensor shall report on its progress against the remediation plan in each later Monthly Service Report until Monthly Availability has met the Availability Commitment for three (3) consecutive Measurement Months.

**7.5 Records.** Licensor shall retain its availability monitoring data, support ticket records and Monthly Service Reports for at least three (3) years after the relevant Measurement Month. Section 6.10 of the Agreement applies to those records to the extent they support the calculation of service credits.

## 8. BUSINESS CONTINUITY AND DATA RECOVERY

**8.1 Recovery Objectives.** In the event of a disruptive event affecting Licensor's primary hosting region, Licensor shall restore the Core Functions in accordance with its business continuity and disaster recovery plan under Section 3.5 of the Agreement, with a recovery time objective of eight (8) hours and a recovery point objective of twenty-four (24) hours.

**8.2 Backups.** Licensor shall perform the daily backups of Licensee Data required by Section 3.5 of the Agreement and shall test restoration from backup at least quarterly. Licensor shall provide Licensee on request with confirmation that the most recent quarterly restoration test was completed successfully.

**8.3 Disaster Recovery Downtime.** Downtime resulting from a disruptive event addressed by Licensor's business continuity and disaster recovery plan counts as Downtime for purposes of this Service Level Schedule.

## 9. SERVICE REVIEWS

**9.1 Quarterly Review.** Licensor's customer success manager shall review Service Level performance, Monthly Service Reports, open root cause analyses and any remediation plan with Licensee at each executive business review held under the applicable Order Form, and in any event at least once in each calendar quarter.

**9.2 Annual Review.** Once in each contract year, the parties shall review this Service Level Schedule in good faith to consider whether the Core Functions, Severity Level definitions, support hours or measurement methods should be updated to reflect changes in the Software, in the Sites or in Licensee's use of the Software. Any change agreed as a result of the review shall be made only by written amendment in accordance with Section 16.5 of the Agreement.

**9.3 No Reduction.** Licensor shall not reduce the Availability Commitment, the Response times, the Resolution targets or the support hours set out in this Service Level Schedule during the Subscription Term of any Order Form, except by written amendment signed by both parties under Section 16.5 of the Agreement.

## 10. GENERAL

**10.1 Contacts.** Each party shall designate, and keep up to date through the customer portal or by e-mail, the operational contacts who are to receive notices of maintenance, Incident communications and Monthly Service Reports under this Service Level Schedule. Licensor's support desk contact details as of the Effective Date are: telephone 1-888-555-0142; e-mail support@peipartsurgical.com; and the support portal accessible from Licensor's customer log-in page.

**10.2 Notices.** Except as otherwise provided in this Service Level Schedule, notices under this Service Level Schedule shall be given in accordance with Section 16.7 of the Agreement.

**10.3 Headings.** Headings in this Service Level Schedule are for convenience only and do not affect its interpretation.

*[End of Schedule 1]*