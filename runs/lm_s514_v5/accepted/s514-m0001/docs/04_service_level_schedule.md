# SERVICE LEVEL SCHEDULE

**Chairside Subscription Services**

This Service Level Schedule (this "**Schedule**") is entered into as of March 2, 2026 by and between **Kimoul Dental Partners, LLC**, a Delaware limited liability company ("**Client**"), and **Mibeir Practice Systems, Inc.**, a Delaware corporation ("**Provider**"). It is the Service Level Schedule referred to in the Master Services Agreement between Client and Provider dated as of March 2, 2026 (the "**MSA**"), and it forms part of the MSA under Section 1.3 of the MSA.

Capitalized terms used but not defined in this Schedule have the meanings given in the MSA or the applicable Order Form.

## 1. SCOPE AND DEFINITIONS

**1.1 Scope.** This Schedule sets out the availability commitments, support response targets, maintenance windows, Service Credits, reporting obligations, business continuity objectives and related remedies that apply to the Subscription Services provided under each Order Form, including Order Form No. 001. Unless an Order Form states otherwise, this Schedule applies separately to the Subscription Services provided under each Order Form.

**1.2 Definitions.** In this Schedule:

"**Availability**" means, for a calendar month, the percentage calculated under Section 2.2.

"**Clinic Operating Hours**" means the operating hours of the Covered Locations stated in the applicable Order Form, as updated by Client from time to time under that Order Form.

"**Downtime**" means any period during which the Production Environment is Unavailable, measured in minutes, other than Excluded Downtime.

"**Emergency Maintenance**" means maintenance that Provider must perform outside a Maintenance Window to address an actual or imminent security vulnerability, a threat to the integrity of Client Data, or a defect that is causing or is reasonably likely to cause Downtime.

"**Excluded Downtime**" has the meaning given in Section 3.1.

"**Incident**" means any failure of the Subscription Services to operate materially in accordance with the Documentation, including any Unavailability, reported by Client to Provider or detected by Provider.

"**Maintenance Window**" means the periods set out in Section 3.2.

"**Monthly Subscription Fees**" means the subscription Fees attributable to the applicable calendar month under the affected Order Form, calculated as one-twelfth (1/12) of the annual subscription Fees under that Order Form, before the application of any credit or discount.

"**Production Environment**" means the production instance of the Platform provisioned for Client under an Order Form, including all ordered modules, but excluding any non-production or training environment.

"**Resolution**" means the restoration of the affected function of the Subscription Services, either by a permanent fix or by a workaround that Client, acting reasonably, accepts as restoring the affected function without material degradation.

"**Response**" means acknowledgment of an Incident by a qualified Provider support engineer, by telephone or through the support portal, who has begun active work on the Incident.

"**Scheduled Minutes**" means the total number of minutes in the applicable calendar month.

"**Service Level**" means the Monthly Availability commitment stated in Section 2.1.

"**Service Level Report**" means the written monthly report described in Section 7.

"**Severity Level**" means the classification of an Incident under Section 5.2.

"**Unavailable**" and "**Unavailability**" mean that Authorized Users cannot log in to the Production Environment, or cannot perform one or more Core Functions, through a supported browser and network connection, as measured under Section 2.3.

"**Core Functions**" means the following functions of the Platform: (a) user authentication; (b) viewing, creating and modifying patient appointments; (c) viewing and updating patient clinical charts and periodontal charts; (d) posting charges and payments to patient ledgers; (e) submitting electronic claims and eligibility requests to the connected clearinghouse; and (f) acquiring, storing, retrieving and viewing patient images through Chairside Imaging.

## 2. AVAILABILITY

**2.1 Monthly Availability Commitment.** Provider shall ensure that the Production Environment achieves Availability of at least 99.9% in each calendar month during the subscription term of each Order Form.

**2.2 Calculation.** Availability for a calendar month is calculated as follows:

Availability (%) = ((Scheduled Minutes − Excluded Downtime − Downtime) ÷ (Scheduled Minutes − Excluded Downtime)) × 100

Availability is calculated to two decimal places and is not rounded up.

**2.3 Measurement.** Provider shall measure Availability using automated synthetic monitoring that tests each Core Function from at least three (3) geographically separate monitoring locations within the United States at intervals of not more than one (1) minute. The Production Environment is treated as Unavailable for any minute in which the monitoring shows that any Core Function has failed from at least two (2) monitoring locations. Provider shall also record as Downtime any period of Unavailability reported by Client and confirmed by Provider's logs, whether or not it was detected by synthetic monitoring. Provider shall retain the underlying monitoring data for at least twenty-four (24) months and shall make it available to Client on reasonable request.

**2.4 Partial Unavailability.** Where Unavailability affects one or more Core Functions but not all of them, or affects some but not all Covered Locations, the affected period counts as Downtime in full if it affects either (a) any Core Function at five (5) or more Covered Locations, or (b) the Core Functions in clauses (a), (b) or (f) of that definition at any Covered Location. Any other partial Unavailability counts as Downtime at fifty percent (50%) of its duration.

**2.5 Performance.** Provider shall use commercially reasonable efforts to ensure that, during Clinic Operating Hours, ninety-five percent (95%) of page loads for scheduling and charting screens complete within two (2) seconds, and ninety-five percent (95%) of image retrievals for a standard full-mouth series complete within five (5) seconds, in each case measured at Provider's network edge. Performance targets under this Section 2.5 are reported in the Service Level Report but do not give rise to Service Credits.

## 3. EXCLUDED DOWNTIME AND MAINTENANCE

**3.1 Excluded Downtime.** "**Excluded Downtime**" means Unavailability to the extent caused by:

(a) scheduled maintenance performed within a Maintenance Window and notified in accordance with Section 3.3;

(b) failures of Client's or its Authorized Users' own hardware, local networks, internet service, browsers or imaging devices, or of third-party systems separately procured by Client and not embedded in the Platform;

(c) acts or omissions of Client or its Authorized Users in breach of the MSA or contrary to the Documentation;

(d) suspension of the Subscription Services by Provider in accordance with Section 5.4 of the MSA; or

(e) a Force Majeure Event, except to the extent the Unavailability results from Provider's failure to maintain or implement its business continuity and disaster recovery plan under Section 6.6 of the MSA and Section 8 of this Schedule.

Emergency Maintenance is not Excluded Downtime.

**3.2 Maintenance Windows.** Provider may perform scheduled maintenance on the Production Environment only during the following periods, each measured in Eastern Time:

(a) Sunday from 12:00 a.m. to 6:00 a.m.; and

(b) Tuesday or Thursday from 11:00 p.m. to 3:00 a.m. on the following day, not more than twice in any calendar month.

Total scheduled maintenance under this Section 3.2 may not exceed eight (8) hours in any calendar month. Any scheduled maintenance beyond that limit counts as Downtime. If Client updates the Clinic Operating Hours under the applicable Order Form so that they overlap any Maintenance Window, the parties shall agree in good faith on a replacement Maintenance Window of equivalent length outside Clinic Operating Hours.

**3.3 Notice of Scheduled Maintenance.** Provider shall give Client at least five (5) Business Days' prior notice of each scheduled maintenance event, through the support portal and by email to Client's operational / service level contact under the applicable Order Form. The notice shall describe the expected start time, duration, affected modules and expected effect on Authorized Users. Maintenance performed without that notice is not Excluded Downtime.

**3.4 Emergency Maintenance.** Provider shall give Client as much advance notice of Emergency Maintenance as is reasonably practicable, shall schedule it outside Clinic Operating Hours wherever possible, and shall use commercially reasonable efforts to minimize its effect on clinic operations. Within five (5) Business Days after any Emergency Maintenance performed during Clinic Operating Hours, Provider shall give Client a written explanation of the reason it could not be deferred.

**3.5 Release Management.** Provider shall make release notes for each update to the Platform available to Client at least five (5) Business Days before the update is deployed to the Production Environment, except for updates that address security vulnerabilities. Provider shall deploy each update that changes the user interface of Core Functions to the training environment at least ten (10) Business Days before deploying it to the Production Environment.

## 4. SERVICE CREDITS

**4.1 Availability Credits.** If Availability in any calendar month falls below the Service Level, Provider shall issue Client a Service Credit equal to the following percentage of the Monthly Subscription Fees for that month under the affected Order Form:

| Monthly Availability | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% but at least 95.0% | 30% |
| Less than 95.0% | 50% |

**4.2 Support Response Credits.** If, in any calendar month, Provider fails to meet the Response target for two (2) or more Severity 1 Incidents, or for five (5) or more Severity 2 Incidents, Provider shall issue Client an additional Service Credit equal to five percent (5%) of the Monthly Subscription Fees for that month under the affected Order Form.

**4.3 Maximum Credits.** The total Service Credits under Sections 4.1 and 4.2 for any calendar month under an Order Form shall not exceed fifty percent (50%) of the Monthly Subscription Fees for that month under that Order Form.

**4.4 Issuance and Application.** Provider shall calculate the Service Credits due for each calendar month and state them in the Service Level Report for that month. Service Credits do not depend on any request or claim by Client. Service Credits shall be applied and, where applicable, paid in accordance with Section 5.8 of the MSA. If Client disputes the calculation of any Service Credit, it may notify Provider in writing within sixty (60) days after receiving the relevant Service Level Report, and the parties shall resolve the dispute under Section 15.3 of the MSA.

**4.5 Nature of Credits.** As provided in Section 6.2 of the MSA, Service Credits are a price adjustment reflecting the reduced value of the Subscription Services and are not a penalty. Service Credits are in addition to, and not in lieu of, Client's other rights and remedies under the MSA, including under Section 12.3 of the MSA.

**4.6 Implementation Credit.** The implementation credit described in the applicable Order Form is not a Service Credit and does not reduce any Service Credit due under this Schedule.

## 5. SUPPORT

**5.1 Support Channels and Hours.** Provider shall provide technical support for the Subscription Services by telephone, email and web support portal. Under the Premier support tier:

(a) support for Severity 1 Incidents is available twenty-four (24) hours a day, seven (7) days a week, including holidays, by telephone and portal; and

(b) support for Severity 2, 3 and 4 Incidents is available from 7:00 a.m. to 8:00 p.m. Eastern Time, Monday through Friday, and from 8:00 a.m. to 3:00 p.m. Eastern Time on Saturday, excluding New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and Christmas Day.

**5.2 Severity Levels.** Client shall assign an initial Severity Level to each Incident it reports, acting reasonably, using the following classifications. Provider may propose a reclassification, but the Severity Level assigned by Client shall apply unless Client agrees to the change.

| Severity Level | Description |
|---|---|
| Severity 1 (Critical) | The Production Environment is Unavailable, or a Core Function is not working at one or more Covered Locations, and no workaround is available; or an actual or suspected Security Incident. |
| Severity 2 (High) | A Core Function is materially degraded, or a non-core function essential to clinic operations (such as patient communications or eligibility batch processing) is not working, and no reasonable workaround is available. |
| Severity 3 (Medium) | A function is impaired but a reasonable workaround is available, or a non-essential function is not working. |
| Severity 4 (Low) | A cosmetic defect, documentation error, general question or enhancement request. |

**5.3 Response and Resolution Targets (Premier).**

| Severity Level | Response Target | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 15 minutes, 24x7 | Every 60 minutes until Resolution | 4 hours |
| Severity 2 | 1 hour during support hours | Every 4 hours during support hours | 1 Business Day |
| Severity 3 | 4 hours during support hours | Daily | 10 Business Days, or next scheduled release |
| Severity 4 | 1 Business Day | Weekly | Considered for future release |

Response targets are measured from the earlier of Client's report of the Incident through the support portal or by telephone and Provider's detection of it. Resolution targets are targets and do not, of themselves, give rise to Service Credits, but repeated failure to meet them shall be addressed in the corrective action process under Section 7.4.

**5.4 Escalation.** If a Severity 1 Incident is not resolved within two (2) hours, Provider shall escalate it to its Vice President of Customer Operations and shall notify Client's operational / service level contact. If it is not resolved within four (4) hours, Provider shall escalate it to its Chief Technology Officer and shall convene a bridge call with Client at intervals agreed with Client until Resolution.

**5.5 Customer Success Manager.** Provider shall assign a named Customer Success Manager to Client, who shall be Client's primary point of contact for service performance, shall coordinate escalations and shall attend the quarterly business reviews described in the applicable Order Form. Provider shall give Client at least fifteen (15) Business Days' notice of any change in the Customer Success Manager, except where the change results from resignation or leave.

**5.6 Go-Live Hypercare.** During the hypercare period for each Covered Location described in the applicable Order Form, any Incident reported by that Covered Location that prevents clinic staff from scheduling, charting, billing or imaging patients shall be handled as a Severity 1 Incident, and any other Incident affecting clinical or front-office workflows shall be handled as no lower than Severity 2.

**5.7 Root Cause Analysis.** Within five (5) Business Days after Resolution of any Severity 1 Incident, Provider shall deliver to Client a written root cause analysis describing the Incident timeline, the cause, the Covered Locations and Core Functions affected, the remediation performed and the preventive measures Provider will take, with target completion dates.

**5.8 Client Obligations.** Client shall report Incidents through the support portal or by telephone, give reasonable detail of the Incident and its effect, and make knowledgeable personnel reasonably available to assist Provider in diagnosis. Client's central systems team shall act as first-line support for Authorized Users at the Covered Locations for routine user questions.

## 6. CHRONIC FAILURE

**6.1 Chronic Failure.** A "**Chronic Failure**" occurs under an Order Form if Availability of the Production Environment under that Order Form falls below the Service Level in three (3) months in any rolling six (6) month period.

**6.2 Termination for Chronic Failure.** If Availability falls below the Service Level in three (3) months in any rolling six (6) month period, Client may terminate the affected Order Form by written notice to Provider given within thirty (30) days after Provider delivers the Service Level Report showing the third failure. Termination takes effect on the date stated in Client's notice, which may not be later than one hundred eighty (180) days after the date of the notice.

**6.3 Effect of Termination.** On termination under Section 6.2, Section 12.6 of the MSA applies. Provider shall refund to Client all prepaid Fees for the terminated portion of the subscription term, and no termination fee or acceleration of Fees shall apply. Service Credits accrued up to the effective date of termination remain payable in accordance with Section 5.8 of the MSA.

**6.4 Transition.** Termination under Section 6.2 does not affect Client's rights under Sections 7.8 and 7.9 of the MSA. During the period between Client's termination notice and the effective date of termination, Provider shall continue to provide the Subscription Services in accordance with this Schedule and shall cooperate with Client in planning the migration of Client Data.

## 7. SERVICE LEVEL REPORTING AND GOVERNANCE

**7.1 Monthly Service Level Report.** Provider shall deliver a Service Level Report for each calendar month under each Order Form no later than the tenth (10th) Business Day of the following month. Provider shall deliver each Service Level Report to the contacts designated for that purpose in the applicable Order Form, by email or through Provider's customer portal, as permitted by Section 16.1 of the MSA.

**7.2 Content.** Each Service Level Report shall include, for the reported month:

(a) Availability, calculated under Section 2.2, for the Production Environment, together with the total minutes of Downtime and Excluded Downtime and a breakdown of Excluded Downtime by category under Section 3.1;

(b) a log of each period of Downtime, with start and end times, the Core Functions and Covered Locations affected, and the root cause;

(c) a statement of whether the Service Level was met and, for the then-current rolling six (6) month period, the months in which Availability fell below the Service Level;

(d) the number of Incidents opened and resolved by Severity Level, and Provider's performance against each Response and Resolution target;

(e) the Service Credits due, with the supporting calculation;

(f) performance against the targets in Section 2.5;

(g) all scheduled and Emergency Maintenance performed, with durations; and

(h) the status of any open root cause analyses and corrective action plans.

**7.3 Accuracy.** Provider shall prepare each Service Level Report accurately and in good faith from its monitoring data and support records. If Provider becomes aware that a Service Level Report was inaccurate, it shall promptly deliver a corrected Service Level Report and adjust any Service Credits accordingly.

**7.4 Corrective Action Plan.** If Availability falls below the Service Level in any calendar month, or if Provider fails to meet the Resolution target for any Severity 1 Incident, Provider shall deliver to Client, within ten (10) Business Days after delivery of the relevant Service Level Report, a written corrective action plan describing the measures Provider will take to prevent recurrence, with responsible personnel and target dates. Provider shall report on the implementation of each corrective action plan in subsequent Service Level Reports until it is complete.

**7.5 Quarterly Business Reviews.** At each quarterly business review held under the applicable Order Form, the parties shall review the Service Level Reports for the preceding quarter, trends in Incidents and support performance, the status of corrective action plans, planned Platform changes and any proposed changes to Clinic Operating Hours or Maintenance Windows.

**7.6 Status Page.** Provider shall maintain a status page accessible to Authorized Users that shows the real-time operational status of each Core Function and posts updates on any Severity 1 Incident at least every sixty (60) minutes until Resolution.

## 8. BUSINESS CONTINUITY, DISASTER RECOVERY AND BACKUP

**8.1 Recovery Objectives.** Provider's business continuity and disaster recovery plan under Section 6.6 of the MSA shall be designed to achieve, following a disaster affecting the primary production region:

(a) a recovery time objective of four (4) hours, being the maximum period from declaration of a disaster to restoration of the Core Functions in the secondary United States region; and

(b) a recovery point objective of fifteen (15) minutes, being the maximum period of Client Data that may be lost, measured from the last successful replication before the disaster.

**8.2 Disaster Declaration.** Provider shall declare a disaster, and invoke its disaster recovery plan, no later than sixty (60) minutes after it determines that the primary production region cannot be restored within the recovery time objective. Provider shall notify Client's operational / service level contact and security contact promptly after declaring a disaster.

**8.3 Backups.** In accordance with Section 7.7 of the MSA, Provider shall:

(a) continuously replicate Client Data from the primary production region to the secondary United States region;

(b) take full encrypted backups of Client Data at least daily and incremental backups at least hourly;

(c) retain daily backups for thirty-five (35) days and monthly backups for twelve (12) months;

(d) store backups in a geographically separate location within the United States from the primary production environment, with logical separation sufficient to protect them from ransomware or other malicious encryption of the production environment; and

(e) test the restoration of backups at least quarterly.

**8.4 Restoration Requests.** On Client's request, Provider shall restore Client Data for any Covered Location from the most recent available backup within one (1) Business Day, or within four (4) hours where the request arises from a Severity 1 Incident. Provider shall not charge for restorations needed because of a failure of the Subscription Services or a Security Incident. Other restorations are chargeable at Provider's then-current professional services rates, not to exceed two (2) restorations per Covered Location per calendar year.

**8.5 Testing and Reporting.** Provider shall test its disaster recovery plan, including failover of the Production Environment to the secondary region, at least annually, and shall give Client a summary of the results, including actual recovery times and recovery points achieved and any remediation required, within thirty (30) days after each test, in addition to providing it on request under Section 6.6 of the MSA.

**8.6 Downtime Procedures.** Provider shall make available to Client, as part of the Documentation, recommended downtime procedures for the Covered Locations, including the ability to generate, outside Clinic Operating Hours each day, a read-only extract of the next two (2) Business Days' appointment schedules and associated patient medical alerts for each Covered Location, so that clinics can continue to see scheduled patients during any period of Unavailability.

## 9. GENERAL

**9.1 Relationship to the MSA.** This Schedule is subject to the MSA. Sections 6.1 through 6.6 of the MSA apply to the obligations described in this Schedule.

**9.2 Changes to this Schedule.** Provider may not change this Schedule during the subscription term of any Order Form except by an Amendment executed in accordance with Section 16.6 of the MSA. Provider may improve its support processes and monitoring tools from time to time, provided that no such change reduces the service levels, Service Credits or remedies provided in this Schedule.

**9.3 Annual Review.** The parties shall review this Schedule at the quarterly business review nearest to each anniversary of the Subscription Start Date under Order Form No. 001 to consider whether any changes are appropriate in light of changes to the Platform, the Covered Locations or Client's clinic operations. Any agreed change shall be documented by Amendment.

**9.4 Notices.** Notices of termination or of dispute under this Schedule shall be given in accordance with Section 16.1 of the MSA. Operational communications under this Schedule, including maintenance notices, Incident updates and Service Level Reports, may be delivered by email or through Provider's customer portal to the contacts designated in the applicable Order Form.

**9.5 Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 16.13 of the MSA.

**IN WITNESS WHEREOF**, the parties have executed this Service Level Schedule as of March 2, 2026.

| **KIMOUL DENTAL PARTNERS, LLC** | **MIBEIR PRACTICE SYSTEMS, INC.** |
|---|---|
| By: ______________________________ | By: ______________________________ |
| Name: ____________________________ | Name: ____________________________ |
| Title: _____________________________ | Title: _____________________________ |
| Date: _____________________________ | Date: _____________________________ |