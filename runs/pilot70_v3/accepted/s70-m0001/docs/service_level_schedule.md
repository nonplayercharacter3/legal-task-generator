# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this "**Schedule**") is entered into as of March 2, 2026 by and between **Farein Software, Inc.**, a Delaware corporation ("**Licensor**"), and **Fimov Event Rentals, LLC**, a Maryland limited liability company ("**Licensee**"). It is made in connection with the Software License Agreement between the Parties dated March 2, 2026 (the "**Agreement**").

## 1. PURPOSE AND INTERPRETATION

**1.1 Purpose.** This Schedule sets out the following for the Platform:

(a) the availability commitments;
(b) the support response and resolution times;
(c) the service credits that apply if Licensor does not meet those commitments;
(d) the recovery time and recovery point objectives referred to in Section 9.5 of the Agreement; and
(e) the reporting and service review arrangements.

**1.2 Incorporation.** This Schedule is the Service Level Schedule referred to in the Agreement. Section 1.3 of the Agreement incorporates it into the Agreement.

**1.3 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. These include Platform, Authorized User, Business Day, Documentation, Order Form, Services, Subscription Fees, Support Services and Updates.

**1.4 Additional Definitions.** In this Schedule:

"**Availability**" means the percentage of minutes in a Measurement Period during which the Platform is Available. It is calculated under Section 3.

"**Available**" means that Authorized Users can log in to the Platform and use the core functions of each module subscribed for under the Order Form. Those core functions are:

(a) creating, viewing and updating inventory records;
(b) creating and modifying bookings and quotes;
(c) generating and updating dispatch schedules and delivery manifests; and
(d) generating and issuing invoices.

In each case the function must perform substantially in accordance with the Documentation, through the web application and the Platform's application programming interfaces.

"**Downtime**" means any period during which the Platform is not Available, other than Excluded Downtime.

"**Emergency Maintenance**" means maintenance that Licensor must perform on short notice to address an urgent security vulnerability or to prevent an imminent material degradation of the Platform.

"**Excluded Downtime**" has the meaning given in Section 4.1.

"**Incident**" means any of the following:

(a) a reproducible failure of the Platform to perform materially in accordance with the Documentation;
(b) any Downtime; or
(c) any degradation in performance of the Platform reported by Licensee or detected by Licensor.

"**Measurement Period**" means each calendar month during the Term. The first Measurement Period begins on the date Licensor first makes the production instance of the Platform available to Licensee. If that date is not the first day of a calendar month, the first Measurement Period is the remaining part of that month.

"**Monthly Fee**" means one-twelfth (1/12) of the annual Subscription Fees payable for the Platform for the contract year in which the relevant Measurement Period falls.

"**Resolution**" means that the Incident has been corrected, or that Licensor has provided a workaround which:

(a) restores the affected functionality in all material respects; and
(b) does not impose a material additional burden on Licensee's operations.

"**Resolved**" has a corresponding meaning. Where Licensor provides a workaround, it shall continue to work on a permanent correction in accordance with Section 8.4.

"**Response**" means that a qualified member of Licensor's support personnel has:

(a) acknowledged the Incident to Licensee's designated contact by telephone or email;
(b) assigned a ticket number; and
(c) started active diagnosis of the Incident.

An automated acknowledgment does not count as a Response.

"**Scheduled Maintenance**" means maintenance performed in accordance with Section 4.2.

"**Service Credit**" means a credit against Subscription Fees calculated in accordance with Section 5.

"**Severity Level**" means the classification of an Incident in accordance with Section 8.1.

"**Support Hours**" means 7:00 a.m. to 8:00 p.m. Eastern Time on each Business Day. For Severity 1 Incidents, Support Hours means twenty-four (24) hours a day, seven (7) days a week, including weekends and public holidays.

## 2. AVAILABILITY COMMITMENT

**2.1 Availability Target.** Licensor shall make the Platform Available at least 99.9% of the time in each Measurement Period (the "**Availability Target**").

**2.2 Peak Operating Periods.** Licensor acknowledges that Licensee's event rental operations are seasonal. Booking, dispatch and invoicing activity is concentrated in the period from April 1 through October 31 of each year and on weekends before major holidays. Licensor shall:

(a) schedule capacity so that the Platform can handle peak transaction volumes without material performance degradation; and
(b) not schedule any non-essential infrastructure migration or major version release during Licensee's peak periods, unless Licensee consents in advance.

Licensee's consent under clause (b) shall not be unreasonably withheld.

**2.3 Performance.** In addition to the Availability Target, Licensor shall use commercially reasonable efforts to ensure the following:

(a) at least 95% of page loads in the web application complete within three (3) seconds in each Measurement Period;
(b) at least 95% of API calls to the inventory, booking and dispatch endpoints return a response within one (1) second in each Measurement Period; and
(c) report generation for standard reports described in the Documentation completes within sixty (60) seconds for data sets within the volume limits stated in the Documentation.

All three measures apply under normal operating conditions and are measured at Licensor's hosting environment boundary. Sustained failure to meet these performance measures that materially impairs the core functions described in the definition of "Available" will be treated as Downtime for the period of that impairment.

**2.4 Mobile Applications.** The Availability Target applies to the server-side services that support Licensor's mobile dispatch and driver applications. Licensor is not responsible for unavailability caused solely by:

(a) a device's operating system;
(b) a mobile carrier network; or
(c) an Authorized User's failure to install a current version of the mobile application that Licensor has made available.

## 3. MEASUREMENT AND CALCULATION

**3.1 Monitoring.** Licensor shall monitor the Availability of the Platform continuously using automated synthetic monitoring tools. Those tools shall test login and each core function from at least two (2) geographically separate external locations at intervals of no more than one (1) minute. Licensor shall:

(a) retain monitoring data for at least twelve (12) months; and
(b) make it available to Licensee on reasonable request.

**3.2 Calculation.** Availability for a Measurement Period is calculated as follows:

Availability (%) = ((Total Minutes − Excluded Downtime Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Downtime Minutes)) × 100

In this formula, "Total Minutes" means the total number of minutes in the Measurement Period.

**3.3 Partial Unavailability.** If one or more core functions of a subscribed module are not Available while others remain Available, each minute of that unavailability counts as a full minute of Downtime. This applies where the unavailable function affects all Authorized Users or a group of Authorized Users at one or more of Licensee's locations.

**3.4 Licensee Reports.** Licensee may report Downtime that Licensor's monitoring tools did not detect. Licensor shall investigate each such report in good faith. Where Licensor's records do not show that the Platform was Available at the relevant time, Licensor shall treat the reported period as Downtime.

**3.5 Start and End of Downtime.** Downtime begins at the earlier of:

(a) the time Licensor's monitoring tools first detect it; and
(b) the time Licensee reports it to Licensor in accordance with Section 7.

Downtime ends when the Platform is again Available, as confirmed by Licensor's monitoring tools and notified to Licensee.

## 4. EXCLUDED DOWNTIME AND MAINTENANCE

**4.1 Excluded Downtime.** "**Excluded Downtime**" means unavailability of the Platform to the extent caused by any of the following:

(a) Scheduled Maintenance performed in accordance with Section 4.2;
(b) Emergency Maintenance performed in accordance with Section 4.3, up to a total of four (4) hours in any Measurement Period;
(c) a Force Majeure Event under Section 17.2 of the Agreement. This exclusion does not cover any failure by Licensor to implement its business continuity and disaster recovery plan in accordance with Section 9.5 of the Agreement and Section 10 of this Schedule;
(d) acts or omissions of Licensee or its Authorized Users in breach of the Agreement, including use of the Platform in breach of Section 2.3 or Section 4.6 of the Agreement;
(e) failures of Licensee's own equipment, networks, internet connectivity or third-party systems not provided by Licensor. This exclusion does not cover integrations that Licensor provides as part of the Platform or the Implementation Services;
(f) suspension of access permitted under Section 4.6 or Section 5.4 of the Agreement; or
(g) Licensee's written request for Licensor to take the Platform offline.

Third-Party Components and Licensor's hosting and infrastructure providers are part of the Platform. Their failures are not Excluded Downtime.

**4.2 Scheduled Maintenance.** Licensor may perform Scheduled Maintenance only during the maintenance window. The maintenance window is between 11:00 p.m. and 4:00 a.m. Eastern Time on Tuesday or Wednesday nights. Licensor shall:

(a) give Licensee at least five (5) Business Days' prior notice of each Scheduled Maintenance by email and in-application notification, stating the expected start time, duration and affected functions;
(b) limit Scheduled Maintenance to no more than eight (8) hours in any Measurement Period; and
(c) not perform Scheduled Maintenance on any Friday, Saturday or Sunday, or on the day before a U.S. federal public holiday.

Any maintenance that exceeds these limits, or is performed outside the maintenance window, counts as Downtime unless Licensee has agreed to it in writing in advance.

**4.3 Emergency Maintenance.** Licensor may perform Emergency Maintenance outside the maintenance window where reasonably necessary. Licensor shall:

(a) give Licensee as much advance notice as is reasonably practicable in the circumstances, and in any event notice no later than the start of the Emergency Maintenance;
(b) limit the Emergency Maintenance to the minimum duration reasonably necessary; and
(c) provide Licensee, within five (5) Business Days afterwards, with a written explanation of the reasons for it.

**4.4 Updates.** Licensor shall deploy Updates in accordance with Section 3.4 of the Agreement and the release management requirements of the Quality Agreement. Deployment of an Update that causes the Platform not to be Available outside Scheduled Maintenance counts as Downtime.

## 5. SERVICE CREDITS

**5.1 Availability Credits.** If Availability in any Measurement Period falls below the Availability Target, Licensee is entitled to a Service Credit as follows:

| Availability in Measurement Period | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 97.0% | 25% |
| Less than 97.0% | 50% |

**5.2 Support Response Credits.** Licensor shall meet the Response times in Section 8.2. If Licensor fails to do so for any Severity 1 Incident or Severity 2 Incident, Licensee is entitled to a Service Credit as follows:

(a) for each Severity 1 Incident for which the Response time is missed, 5% of the Monthly Fee; and
(b) for each Severity 2 Incident for which the Response time is missed, 2% of the Monthly Fee.

Support Service Credits are capped at 15% of the Monthly Fee in any Measurement Period.

**5.3 Resolution Credits.** If a Severity 1 Incident is not Resolved within the Resolution target in Section 8.2, Licensee is entitled to a further Service Credit. The credit is 5% of the Monthly Fee for each additional period of four (4) hours, or part of such a period, during which the Incident remains unresolved.

**5.4 Aggregate Cap.** The total Service Credits payable for any Measurement Period under Sections 5.1, 5.2 and 5.3 will not exceed 50% of the Monthly Fee for that Measurement Period.

**5.5 Application of Credits.** Licensor shall apply Service Credits automatically against the next invoice for Subscription Fees issued after the relevant Measurement Period. Licensee does not need to claim them.

Licensee may also notify Licensor in writing of any Service Credit it believes is owed but has not been applied. Licensee must give that notice within sixty (60) days after receiving the monthly service report for the relevant Measurement Period under Section 11. Licensor shall investigate and respond within ten (10) Business Days.

If the Agreement expires or is terminated and no further invoice will be issued, Licensor shall pay any outstanding Service Credits to Licensee within thirty (30) days after the date of expiry or termination.

**5.6 Nature of Credits.** The Parties agree that Service Credits are a price adjustment. They reflect the reduced value of the Services received and are not a penalty. Licensee's remedies for failure to meet the service levels in this Schedule are set out in this Schedule. This is without prejudice to Licensee's rights under Section 12.3 of the Agreement.

**5.7 Disputes.** Any dispute about the calculation of Availability or of a Service Credit will be resolved in accordance with Section 16.3 of the Agreement. While a dispute is pending, Licensee may withhold payment of the amount in dispute in accordance with Section 5.3 of the Agreement.

## 6. CHRONIC AVAILABILITY FAILURE

**6.1 Termination Right.** As provided in Section 12.3 of the Agreement, Licensee may terminate the Agreement if Licensor fails to meet the Availability Target in any three (3) months within any rolling period of six (6) consecutive months.

**6.2 Remediation Plan.** If Licensor fails to meet the Availability Target in any two (2) Measurement Periods within any rolling period of six (6) consecutive months, Licensor shall deliver a written remediation plan to Licensee within ten (10) Business Days after the end of the second such Measurement Period. The plan must:

(a) identify the root causes of the failures;
(b) describe the corrective actions Licensor will take; and
(c) set out the timetable for those actions.

Licensor shall implement the plan in accordance with its terms and the corrective action procedures of the Quality Agreement. Delivery or implementation of a remediation plan does not limit Licensee's rights under Section 6.1.

## 7. SUPPORT SERVICES

**7.1 Support Channels.** Licensor shall provide the Support Services at the support tier specified in the Order Form. Licensee may report Incidents through the following channels:

(a) **Web portal.** Licensor's support portal, available twenty-four (24) hours a day, seven (7) days a week.
(b) **Email.** Email to Licensor's designated support address, monitored during Support Hours.
(c) **Telephone.** Licensor's support telephone line, staffed during Support Hours. For Severity 1 Incidents, the telephone line is staffed twenty-four (24) hours a day, seven (7) days a week.

Licensee should report Severity 1 Incidents by telephone, followed by a ticket on the support portal.

**7.2 Designated Contacts.** Licensee may designate up to five (5) individuals as authorized support contacts. Licensee may change them by notice to Licensor through the support portal. Authorized Users who are not designated contacts may use the Documentation and the online help materials. Incidents should be reported through a designated contact.

**7.3 Information to Be Provided.** When reporting an Incident, Licensee shall provide the following information, to the extent reasonably available:

(a) a description of the Incident;
(b) the affected module and functions;
(c) the number of Authorized Users or locations affected;
(d) the time the Incident was first observed;
(e) any error messages; and
(f) the steps needed to reproduce the Incident.

Licensee's failure to provide complete information does not delay the start of the Response time. However, Resolution times are suspended for any period during which Licensor is waiting for information it has reasonably requested from Licensee and that is necessary to diagnose the Incident.

**7.4 Language and Personnel.** Support Services are provided in English by Licensor's personnel or approved subcontractors in accordance with Section 3.7 of the Agreement. Licensor's personnel must be trained on the Platform and familiar with event rental workflows.

**7.5 Named Customer Success Manager.** Licensor shall assign a named customer success manager to Licensee's account. The customer success manager shall:

(a) act as Licensee's primary point of contact for non-urgent matters;
(b) coordinate escalations; and
(c) attend the service reviews described in Section 12.

Licensor shall give Licensee reasonable prior notice of any change in the assigned customer success manager.

## 8. INCIDENT SEVERITY, RESPONSE AND RESOLUTION

**8.1 Severity Levels.** Licensee shall assign the initial Severity Level when reporting an Incident, acting reasonably. Licensor may propose a reclassification. A reclassification takes effect only once Licensee has agreed to it, and Licensee's agreement shall not be unreasonably withheld. The Severity Levels are:

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | The Platform, or any core function of a subscribed module, is not Available to all or a material number of Authorized Users, or to any warehouse or dispatch location. Also includes any suspected unauthorized access to data on the Platform, and any Incident that prevents Licensee from dispatching scheduled deliveries or issuing invoices. No workaround is available. |
| **Severity 2 (High)** | A core function of a subscribed module is materially degraded or produces materially inaccurate results, significantly affecting Licensee's operations, but the Platform remains Available. Also includes a Severity 1 Incident for which a workaround has been provided. |
| **Severity 3 (Medium)** | A non-core function is impaired, or a core function is impaired in a way that has a limited effect on Licensee's operations, and a reasonable workaround is available. |
| **Severity 4 (Low)** | A cosmetic defect, a documentation error, a general question about use or configuration of the Platform, or a request for an enhancement. |

**8.2 Response and Resolution Targets.** Licensor shall meet the following targets for each Incident. Targets are measured from the time the Incident is reported under Section 7, or detected by Licensor, if earlier.

| Severity Level | Response Time | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 30 minutes, 24x7 | Every 1 hour until Resolved | 4 hours |
| Severity 2 | 2 hours during Support Hours | Every 4 hours during Support Hours | 1 Business Day |
| Severity 3 | 8 Support Hours | Every 2 Business Days | 10 Business Days |
| Severity 4 | 2 Business Days | On request | Next scheduled Update, or as agreed |

**8.3 Severity 1 Procedure.** For each Severity 1 Incident, Licensor shall:

(a) immediately assign a senior support engineer and notify its engineering on-call team;
(b) open a bridge call or shared communication channel with Licensee's designated contacts on Licensee's request;
(c) work continuously on the Incident until it is Resolved;
(d) post status updates on its status page and provide them directly to Licensee at the intervals set out in Section 8.2; and
(e) provide Licensee with a written root cause analysis within five (5) Business Days after Resolution.

The root cause analysis must describe the cause of the Incident, its duration and impact, the steps taken to resolve it, and the measures taken to prevent recurrence. Where a Severity 1 Incident involves suspected unauthorized access to data, Licensor shall also comply with Section 9.4 of the Agreement and the Data Processing Addendum.

**8.4 Permanent Corrections.** Where an Incident has been Resolved by a workaround, Licensor shall use commercially reasonable efforts to deliver a permanent correction within the following periods:

(a) for an Incident originally classified as Severity 1, within ten (10) Business Days; and
(b) for an Incident originally classified as Severity 2, within thirty (30) days.

In either case, the period may be extended if the Parties agree in writing.

**8.5 Closure.** Licensor may close an Incident ticket only after Licensee confirms Resolution, or after Licensee has failed to respond to two (2) requests for confirmation sent at least two (2) Business Days apart. Licensee may reopen a closed ticket within ten (10) Business Days if the Incident recurs.

## 9. ESCALATION

**9.1 Escalation Path.** If an Incident is not Resolved within its Resolution target, or Licensee is dissatisfied with the handling of an Incident, Licensee may escalate as follows:

| Level | Licensor Contact | Escalation Trigger |
|---|---|---|
| Level 1 | Support Team Lead | On request at any time |
| Level 2 | Customer Success Manager and Director of Support | Resolution target exceeded, or on request for Severity 1 |
| Level 3 | Vice President, Customer Operations | Severity 1 not Resolved within 8 hours, or Severity 2 not Resolved within 3 Business Days |
| Level 4 | Chief Technology Officer | Severity 1 not Resolved within 24 hours |

**9.2 Contact Details.** Licensor shall provide Licensee with current names, telephone numbers and email addresses for each escalation level. Licensor shall:

(a) give this information at the start of the Term; and
(b) update it within five (5) Business Days after any change.

**9.3 Relationship to Dispute Resolution.** Escalation under this Section 9 is an operational process. It does not replace the informal dispute resolution procedure in Section 16.3 of the Agreement.

## 10. BUSINESS CONTINUITY AND DISASTER RECOVERY

**10.1 Recovery Objectives.** For the purposes of Section 9.5 of the Agreement, Licensor shall maintain a business continuity and disaster recovery plan for the Platform. The plan must meet the following objectives:

(a) **Recovery Time Objective.** Following a disaster or other event that makes the primary hosting environment unavailable, the Platform will be restored to Available status within eight (8) hours.
(b) **Recovery Point Objective.** No more than twenty-four (24) hours of data committed to the Platform will be lost.

**10.2 Hosting Architecture.** Licensor shall host the production environment of the Platform in data centers located in the United States. Licensor shall maintain a secondary recovery environment in a geographically separate region of the United States, located at least 250 miles from the primary environment. Backups shall be performed in accordance with Section 4.4 of the Agreement. Copies of backups shall be stored in the secondary region.

**10.3 Testing.** Licensor shall test the plan at least once in each calendar year, including a failover test to the secondary environment. Licensor shall provide Licensee with a summary of the results on request, as required by Section 9.5 of the Agreement. If a test shows that the recovery objectives in Section 10.1 cannot be met, Licensor shall:

(a) notify Licensee within ten (10) Business Days; and
(b) remediate the deficiency and retest within sixty (60) days.

**10.4 Invocation.** Licensor shall notify Licensee within one (1) hour after invoking its disaster recovery plan. Licensor shall provide status updates at least every two (2) hours until the Platform has been restored. Downtime during a disaster recovery event counts toward Availability, except to the extent it is Excluded Downtime under Section 4.1(c).

## 11. MONITORING AND REPORTING

**11.1 Status Page.** Licensor shall maintain a publicly accessible or customer-accessible status page. The status page shall show:

(a) the current operational status of each module of the Platform;
(b) any ongoing Incidents affecting multiple customers; and
(c) upcoming Scheduled Maintenance.

**11.2 Monthly Service Report.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a written service report. The report shall include:

(a) Availability for the Measurement Period, calculated in accordance with Section 3, together with a breakdown of all Downtime and Excluded Downtime with dates, times and causes;
(b) performance against the measures in Section 2.3;
(c) the number of Incidents reported, by Severity Level, together with Response and Resolution times achieved against the targets in Section 8.2;
(d) a list of open Incidents and their status;
(e) any Service Credits earned and the invoice against which they will be applied;
(f) Scheduled Maintenance and Emergency Maintenance performed; and
(g) Updates deployed during the Measurement Period.

**11.3 Quarterly Trend Report.** As part of each quarterly service review under Section 12, Licensor shall provide a trend analysis. The analysis shall cover:

(a) Availability, Incident volumes and Resolution performance over the preceding four (4) quarters; and
(b) any recurring Incident categories, together with Licensor's planned actions to address them.

**11.4 Accuracy.** Licensor shall ensure that each report delivered under this Section 11 is accurate and complete in all material respects. Each report must be based on the monitoring data and ticketing records retained under Section 3.1 and the Quality Agreement.

## 12. SERVICE REVIEWS

**12.1 Quarterly Reviews.** The Parties shall hold a service review meeting at least once in each calendar quarter, by video conference or in person at Licensee's premises in Baltimore, Maryland. Licensor's customer success manager and an appropriate member of Licensor's support management shall attend. The meeting shall address:

(a) the monthly service reports and quarterly trend report;
(b) open Incidents and remediation plans;
(c) Licensor's product roadmap as it relates to the modules subscribed for under the Order Form;
(d) planned Updates and their expected effect on Licensee's operations;
(e) Licensee's anticipated peak periods and capacity needs; and
(f) any proposed changes to this Schedule.

**12.2 Annual Review.** Once in each contract year, the quarterly review shall include a review of the adequacy of the service levels in this Schedule. In that review the Parties shall consider whether changes in Licensee's operations or the Platform's architecture justify any adjustment. Any agreed adjustment takes effect only in accordance with Section 13.

**12.3 Minutes.** Licensor shall circulate written minutes of each service review within five (5) Business Days after the meeting, including a list of agreed action items. Minutes are for record only and do not amend the Agreement or this Schedule.

## 13. GENERAL

**13.1 Amendment.** This Schedule may be amended only in accordance with Section 17.5 of the Agreement. Licensor may not reduce any service level, extend any Response or Resolution target, or expand the categories of Excluded Downtime by changing its policies, the Documentation or its status page.

**13.2 Continuous Improvement.** Licensor may improve any service level in this Schedule at any time by notice to Licensee. Any improvement Licensor makes generally available to its customers on the same support tier applies to Licensee automatically.

**13.3 Term.** This Schedule takes effect on the Effective Date of the Agreement. It continues for the Term of the Agreement and during any transition period under Section 13.3 of the Agreement in which Licensor continues to provide access to the Platform.

**13.4 Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 17.13 of the Agreement.

---

**FAREIN SOFTWARE, INC.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

**FIMOV EVENT RENTALS, LLC**

By: ______________________________
Name: Teresa M. Valcourt
Title: Managing Member
Date: March 2, 2026