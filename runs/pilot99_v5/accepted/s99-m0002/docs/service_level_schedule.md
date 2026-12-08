# SERVICE LEVEL SCHEDULE

**RentalOS Hosted Platform: Availability, Support and Service Credits**

This **SERVICE LEVEL SCHEDULE** (this "**Schedule**") is entered into as of **March 2, 2026** (the "**Schedule Effective Date**") by and between:

**BRUREIL SOFTWARE CORP.**, a Delaware corporation with its principal place of business at 410 Harrow Street, Suite 1200, Wilmington, Delaware 19801 ("**Licensor**"); and

**GLEIKAS EVENT RENTALS, LLC**, a New York limited liability company with its principal place of business at 88 Terminal Road, Hauppauge, New York 11788 ("**Licensee**").

Licensor and Licensee are each referred to in this Schedule as a "**Party**" and together as the "**Parties**."

---

## 1. INCORPORATION AND DEFINITIONS

**1.1 Agreement.** This Schedule is the Service Level Schedule referred to in the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**"). Under Section 6.3 of the Agreement, this Schedule is incorporated into and forms part of the Agreement.

**1.2 Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given to them in the Agreement. Section 1.4 of the Agreement applies to this Schedule as if references in it to "this Agreement" were references to this Schedule.

**1.3 Schedule Definitions.** In this Schedule, the following terms have the meanings given below:

"**Availability**" means, for a Measurement Period, the percentage calculated in accordance with Section 2.2.

"**Core Functions**" means: (a) creating, viewing, modifying and confirming reservations and quotes in the Reservations and Quoting module; (b) viewing and allocating inventory in the Inventory Management module; (c) generating, viewing and updating delivery and pickup orders and routes in the Dispatch and Route Planning module; (d) logging in to and using the RentalOS Driver mobile application to view assigned orders, complete delivery and pickup checklists, capture signatures and send status updates; and (e) recording check-in and check-out of items in the Warehouse Check-In/Check-Out module.

"**Downtime**" means any period during which the Software, or any Core Function, is unavailable to Licensee's Authorized Users, as determined under Section 2.3, other than Excluded Downtime.

"**Emergency Maintenance**" means maintenance that Licensor must perform outside a Scheduled Maintenance Window to address an imminent threat to the security, integrity or availability of the Software, as further described in Section 5.4.

"**Excluded Downtime**" has the meaning given in Section 2.4.

"**Incident**" means any failure of the Software to operate in accordance with the Documentation, any Downtime, or any degradation in the performance of the Software that materially affects Licensee's use of it.

"**Measurement Period**" means each calendar month during the Term. The first Measurement Period begins on the Schedule Effective Date and ends on the last day of that calendar month.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect during the relevant Measurement Period.

"**Notification**" means notice of an Incident given by Licensee to Licensor in accordance with Section 3.4, or Licensor's own detection of an Incident through its monitoring systems, whichever occurs first.

"**Response**" means acknowledgment of an Incident by a qualified member of Licensor's support staff who has begun work on the Incident, communicated to Licensee's reporting contact by telephone or email, together with an Incident ticket number.

"**Restoration**" means that the affected functionality of the Software has been restored to substantially normal operation, either by a permanent fix or by a workaround that is acceptable to Licensee, acting reasonably, and that allows Licensee's Authorized Users to perform the affected Core Functions without material loss of data or material additional effort. "**Restore**" and "**Restored**" have corresponding meanings.

"**Scheduled Maintenance Window**" has the meaning given in Section 5.1.

"**Service Credit**" means a credit calculated in accordance with Section 6.

"**Severity Level**" means the classification of an Incident under Section 3.1.

"**Standard Support Hours**" means 7:00 a.m. to 9:00 p.m. Eastern Time on every day of the year other than January 1, Thanksgiving Day and December 25.

"**Support Portal**" means Licensor's online support portal for the Software, through which Licensee may report Incidents, track Incident tickets and view Incident history.

---

## 2. AVAILABILITY

**2.1 Availability Commitment.** Licensor shall make the Software, including each Core Function, available to Licensee's Authorized Users with an Availability of not less than **99.9%** in each Measurement Period (the "**Availability Commitment**").

**2.2 Calculation.** Availability for a Measurement Period is calculated as follows:

Availability (%) = ((Total Minutes − Downtime Minutes) ÷ Total Minutes) × 100

where "**Total Minutes**" means the total number of minutes in the Measurement Period, and "**Downtime Minutes**" means the total number of minutes of Downtime in the Measurement Period. Downtime affecting one or more Core Functions counts as Downtime of the Software as a whole for the period during which it continues. Concurrent Downtime affecting more than one Core Function is counted only once.

**2.3 Measurement.** Licensor shall measure Availability using automated monitoring tools that test each Core Function, including authentication to the RentalOS Driver mobile application, from at least two (2) monitoring locations in the United States at intervals of not more than one (1) minute. The Software or a Core Function is treated as unavailable for any minute in which it fails to respond to a monitoring test from at least two (2) monitoring locations, or in which Licensee reports, and Licensor's logs confirm, that Authorized Users at one or more of Licensee's operating locations cannot use it. If Licensee reports Downtime that Licensor's monitoring did not detect, the Parties shall review the available logs and Incident records in good faith to determine its duration.

**2.4 Excluded Downtime.** The following are "**Excluded Downtime**" and are not counted as Downtime:

(a) unavailability during a Scheduled Maintenance Window for which notice was given in accordance with Section 5.2, up to the maximum duration permitted under Section 5.1;

(b) unavailability caused by a Force Majeure Event, to the extent Section 15.8 of the Agreement excuses Licensor's performance;

(c) unavailability caused by the failure of Licensee's own internet connectivity, mobile data plans, local network, mobile devices or other equipment that Licensee is responsible for under Section 4.3(c) of the Agreement;

(d) unavailability caused by Licensee's or an Authorized User's use of the Software in breach of Section 4.1 or Section 4.6 of the Agreement; and

(e) suspension of Licensee's access in accordance with Section 3.6 of the Agreement.

Emergency Maintenance is not Excluded Downtime.

**2.5 Performance.** In addition to the Availability Commitment, Licensor shall use commercially reasonable efforts to ensure that, under normal operating conditions, ninety-five percent (95%) of page loads and transactions in each Core Function complete within three (3) seconds, and that status updates sent from the RentalOS Driver mobile application appear in the dispatch console within sixty (60) seconds. A sustained failure to meet these targets that materially affects Licensee's use of a Core Function is an Incident and shall be classified under Section 3.1.

---

## 3. INCIDENT MANAGEMENT

**3.1 Severity Levels.** Each Incident shall be classified at one of the following Severity Levels:

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | The Software, or any Core Function, is unavailable or inoperable for all Authorized Users, or for all Authorized Users at any operating location, or for all users of the RentalOS Driver mobile application; or there is a Security Incident or Data Loss Event; or there is corruption of reservation, inventory or dispatch data affecting live operations. In each case no workaround acceptable to Licensee is available. |
| **Severity 2 (High)** | A Core Function is materially degraded or partially unavailable, or a significant number of Authorized Users cannot use a Core Function, but Licensee can continue to operate using a workaround that involves material additional effort; or a non-core module (including Reporting and Analytics) is unavailable. |
| **Severity 3 (Medium)** | The Software is operational but a feature does not operate in accordance with the Documentation, causing limited disruption, and a reasonable workaround is available. |
| **Severity 4 (Low)** | A cosmetic defect, documentation error, request for information or request for enhancement that does not affect the operation of the Software. |

**3.2 Response and Restoration Times.** Licensor shall Respond to and Restore each Incident within the following times, measured from Notification:

| Severity Level | Response Time | Restoration Time | Status Updates |
|---|---|---|---|
| **Severity 1** | Within thirty (30) minutes, at any time | Within one (1) Business Day | Every sixty (60) minutes until Restoration |
| **Severity 2** | Within two (2) hours during Standard Support Hours | Within two (2) Business Days | Every four (4) hours during Standard Support Hours until Restoration |
| **Severity 3** | Within eight (8) hours during Standard Support Hours | Within ten (10) Business Days, or in the next scheduled Update if earlier | Weekly until Restoration |
| **Severity 4** | Within two (2) Business Days | As agreed by the Parties, or in a future Update at Licensor's discretion | On request |

Without limiting the table above, Licensor shall Restore each Severity 1 Incident within one (1) Business Day after Notification. Licensor shall work on each Severity 1 Incident continuously, on a twenty-four (24) hours a day, seven (7) days a week basis, with appropriately skilled personnel until it is Restored. Licensor shall work on each Severity 2 Incident continuously during Standard Support Hours until it is Restored.

**3.3 Classification.** Licensee shall assign an initial Severity Level when it reports an Incident, acting reasonably and in accordance with the descriptions in Section 3.1. Licensor may propose a different Severity Level, giving its reasons, but the Severity Level assigned by Licensee applies unless and until Licensee agrees to the change. Any disagreement shall be escalated under Section 4.3. Licensor shall not reclassify a Severity 1 Incident to a lower Severity Level merely because a workaround has been proposed until Licensee has confirmed that the workaround is acceptable to it. If an Incident's impact increases, Licensee may raise its Severity Level at any time, and the Response and Restoration Times for the higher Severity Level then run from the time of the change.

**3.4 Reporting Incidents.** Licensee may report Incidents through the Support Portal, by email to Licensor's support desk or by telephone to Licensor's support line. Licensee shall report Severity 1 Incidents by telephone to Licensor's support line, and may in addition confirm them through the Support Portal or by email. Each report shall, to the extent known, describe the Incident, the affected Core Functions, the operating locations and Authorized Users affected, and the time at which the Incident was first observed. Licensor shall maintain its support line, staffed by qualified support personnel, twenty-four (24) hours a day, seven (7) days a week for Severity 1 Incidents, in accordance with Section 6.2 of the Agreement, and during Standard Support Hours for all other Incidents.

**3.5 Support Contact Details.** Within five (5) days after the Schedule Effective Date, Licensor shall give Licensee in writing the telephone number of its support line, the email address of its support desk and the URL of the Support Portal, together with the names and contact details of the persons identified in the escalation matrix under Section 4.3. Licensor shall notify Licensee in writing of any change to those details at least five (5) days before the change takes effect.

**3.6 Licensee Cooperation.** Licensee shall give Licensor reasonable cooperation in diagnosing and resolving Incidents. This includes making knowledgeable personnel available, providing screenshots, error messages and device information, and testing proposed fixes or workarounds. Any delay in Restoration caused by Licensee's failure to provide cooperation reasonably requested by Licensor is excluded from the measurement of the Restoration Time, but only for the period of that failure and only if Licensor notified Licensee promptly of the cooperation required.

**3.7 Root Cause Analysis.** Within five (5) Business Days after Restoration of each Severity 1 Incident, and within ten (10) Business Days after Restoration of any Severity 2 Incident that Licensee requests be reviewed, Licensor shall deliver to Licensee a written root cause analysis. The analysis shall describe the Incident, its timeline, its root cause, the Core Functions and operating locations affected, any Customer Data affected and the corrective and preventive actions taken or planned, with target dates. Licensor shall implement the preventive actions identified by the target dates stated.

**3.8 Permanent Fix.** Where an Incident is Restored by a workaround, Licensor shall continue to work on a permanent fix and shall implement it within thirty (30) days after Restoration for a Severity 1 Incident and within sixty (60) days after Restoration for a Severity 2 Incident, or within such longer period as Licensee may agree in writing. Until the permanent fix is implemented, the Incident remains open in the Support Portal.

**3.9 Relationship with Other Obligations.** The Response and Restoration Times in this Section 3 are in addition to, and do not limit, Licensor's obligations in respect of Security Incidents and Customer Data under Section 7 of the Agreement.

---

## 4. SUPPORT SERVICES AND ESCALATION

**4.1 Scope of Support.** Licensor's support services include: (a) diagnosis and resolution of Incidents; (b) answering questions from Licensee's administrators about the configuration and use of the Software; (c) assistance with the RentalOS Driver mobile application on device models listed in the Documentation; (d) guidance on the installation and use of Updates; and (e) access to the Support Portal, the Documentation and Licensor's online knowledge base. Support services are included in the Annual License Fee in accordance with Section 3.1 of the Agreement.

**4.2 Support Personnel.** Licensor shall ensure that all personnel providing support services are trained in the Software, including the Dispatch and Route Planning module and the RentalOS Driver mobile application. Licensor shall assign a named customer success manager to Licensee who is familiar with Licensee's configuration and who will serve as Licensee's primary contact for service level reporting and service reviews.

**4.3 Escalation.** Licensor shall maintain a written escalation matrix identifying at least three (3) levels of escalation within Licensor's support and engineering organization, ending with a member of Licensor's executive leadership. If a Severity 1 Incident is not Restored within four (4) hours after Notification, Licensor shall automatically escalate it to the second level of the escalation matrix. If it is not Restored within twelve (12) hours after Notification, Licensor shall escalate it to the third level. Licensee may escalate any Incident, or any disagreement about the classification of an Incident, to the next level of the escalation matrix at any time if it reasonably believes that the Incident is not receiving appropriate attention.

**4.4 Severity 1 Communications.** During any Severity 1 Incident, Licensor shall, if Licensee requests, open and maintain a conference bridge or equivalent real-time communication channel with Licensee's designated personnel until Restoration. Licensor shall also post a notice of any Severity 1 Incident affecting multiple licensees on its service status page.

**4.5 Service Reviews.** The Parties' customer success manager and Licensee's designated representative shall meet, in person or by video conference, at least once each calendar quarter to review Licensor's performance under this Schedule, open Incidents, root cause analyses, planned Updates and maintenance, and any Service Credits.

---

## 5. MAINTENANCE

**5.1 Scheduled Maintenance Windows.** Licensor may perform scheduled maintenance that makes the Software unavailable only between 1:00 a.m. and 5:00 a.m. Eastern Time on Tuesdays and Wednesdays (each, a "**Scheduled Maintenance Window**"). Scheduled maintenance in any Measurement Period shall not exceed six (6) hours in total. Any unavailability during a Scheduled Maintenance Window that exceeds that limit, or that extends beyond the end of the Scheduled Maintenance Window, is Downtime.

**5.2 Notice.** In accordance with Section 6.5 of the Agreement, Licensor shall give Licensee not less than five (5) days' prior notice of any scheduled maintenance expected to make the Software unavailable for more than thirty (30) minutes. The notice shall be given by email to Licensee's designated administrators and posted on the Support Portal. It shall state the expected start time and duration, the Core Functions affected and a description of the work.

**5.3 Minimizing Disruption.** Licensor shall use commercially reasonable efforts to perform maintenance in a manner that does not make the Software unavailable, including by using rolling deployments and redundant infrastructure. Licensor shall not perform scheduled maintenance outside a Scheduled Maintenance Window without Licensee's prior written consent.

**5.4 Emergency Maintenance.** Licensor may perform Emergency Maintenance at any time where it is reasonably necessary to address a critical security vulnerability or an imminent threat to the integrity or availability of the Software. Licensor shall give Licensee as much advance notice of Emergency Maintenance as is reasonably practicable, shall limit its scope and duration to the minimum necessary, and shall explain the reasons for it in writing within two (2) Business Days afterwards. Any unavailability resulting from Emergency Maintenance is Downtime.

**5.5 Updates.** Licensor shall deploy Updates to the Software in accordance with Section 2.5 of the Agreement. Licensor shall make each major release available in a non-production environment for Licensee's review at least fourteen (14) days before it is deployed to Licensee's production environment, unless the release is needed to address a security vulnerability.

---

## 6. SERVICE CREDITS

**6.1 Availability Credits.** If the Availability in a Measurement Period falls below the Availability Commitment, Licensee is entitled to a Service Credit equal to the following percentage of the Monthly Fee for that Measurement Period:

| Availability in the Measurement Period | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% of the Monthly Fee |
| Less than 99.5% but at least 99.0% | 10% of the Monthly Fee |
| Less than 99.0% but at least 98.0% | 20% of the Monthly Fee |
| Less than 98.0% | 30% of the Monthly Fee |

**6.2 Restoration Credits.** If Licensor fails to Restore a Severity 1 Incident within the Restoration Time in Section 3.2, Licensee is entitled to a Service Credit of five percent (5%) of the Monthly Fee for the Measurement Period in which Notification occurred, and a further five percent (5%) of that Monthly Fee for each additional Business Day, or part of a Business Day, until the Incident is Restored. If Licensor fails to Restore a Severity 2 Incident within the Restoration Time in Section 3.2, Licensee is entitled to a Service Credit of two percent (2%) of the Monthly Fee for the Measurement Period in which Notification occurred.

**6.3 Response Credits.** If Licensor fails to Respond to a Severity 1 Incident within the Response Time in Section 3.2, Licensee is entitled to a Service Credit of two percent (2%) of the Monthly Fee for the Measurement Period in which Notification occurred.

**6.4 Aggregate Credits.** Service Credits under Sections 6.1, 6.2 and 6.3 are cumulative. The total Service Credits for any Measurement Period shall not exceed fifty percent (50%) of the Monthly Fee for that Measurement Period. Any Service Credits in excess of that amount are not carried forward.

**6.5 Calculation and Application.** Licensor shall calculate the Service Credits due for each Measurement Period and state them in the monthly report delivered under Section 7.1. Service Credits shall be applied and paid in accordance with Section 6.4 of the Agreement. Licensor shall not condition any Service Credit on a claim or request by Licensee. If Licensee believes that a Service Credit is due that was not stated in the monthly report, it may notify Licensor in writing within sixty (60) days after receipt of that report, and the Parties shall review the available monitoring data and Incident records in good faith. Any disagreement may be treated by Licensee as a dispute under Section 3.5 of the Agreement in respect of the invoice against which the Service Credit should have been applied.

**6.6 Nature of Service Credits.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the Software to Licensee and are not a penalty. In accordance with Section 6.4 of the Agreement, Service Credits are without prejudice to Licensee's other rights and remedies under the Agreement, including its right to terminate under Section 12.4 of the Agreement. If Licensee recovers damages for a failure to meet a service level, the amount of any Service Credit received for the same failure shall be deducted from those damages.

---

## 7. REPORTING AND RECORDS

**7.1 Monthly Reports.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee, through the Support Portal and by email to Licensee's designated representative, a written service level report stating, for that Measurement Period:

(a) the Availability achieved, the total Downtime and Excluded Downtime, and the start time, duration and cause of each period of Downtime;

(b) each Incident reported or detected, its Severity Level, the time of Notification, Response and Restoration, and whether the applicable Response and Restoration Times were met;

(c) the performance achieved against the targets in Section 2.5;

(d) all scheduled maintenance and Emergency Maintenance performed;

(e) the Service Credits due, with the calculation for each; and

(f) the status of all open Incidents and of any preventive actions identified in root cause analyses.

**7.2 Monitoring Data.** Licensor shall retain the monitoring data, logs and Incident records used to measure its performance under this Schedule for at least twenty-four (24) months after the end of the Measurement Period to which they relate. Upon Licensee's reasonable request, Licensor shall provide Licensee with copies of the data, logs and records relevant to any report, Incident or Service Credit.

**7.3 Chronic Failure.** Licensor shall notify Licensee in writing, within five (5) Business Days after the end of the relevant Measurement Period, whenever it has failed to meet the Availability Commitment in two (2) Measurement Periods within any rolling six (6) month period. The notice shall include a remediation plan describing the steps Licensor will take to prevent further failures. This notice does not affect Licensee's right to terminate under Section 12.4(a) of the Agreement if Licensor fails to meet the Availability Commitment in any three (3) months within any rolling six (6) month period.

---

## 8. HOSTING AND CAPACITY

**8.1 Hosting Environment.** Licensor shall host the Software in accordance with Section 6.1 of the Agreement in data centers that maintain redundant power, cooling and network connectivity, and that hold a current SOC 2 Type II report or equivalent independent certification.

**8.2 Capacity.** Licensor shall maintain sufficient capacity in the hosting environment to support the number of Authorized Users and operating locations licensed by Licensee under Section 2.3 of the Agreement, including during periods of peak usage, without material degradation in performance. Licensor shall monitor capacity utilization continuously and shall add capacity before utilization reaches levels that would reasonably be expected to affect the performance targets in Section 2.5.

**8.3 Business Continuity.** Licensor's business continuity and disaster recovery plan maintained under Section 6.6 of the Agreement shall provide for Restoration of the Software following a disaster affecting the primary production data center within the Restoration Time applicable to a Severity 1 Incident. Unavailability resulting from a disaster is Downtime unless it is Excluded Downtime under Section 2.4(b).

---

## 9. CHANGES TO THIS SCHEDULE

**9.1 Amendment.** This Schedule may be amended only by a written instrument that refers to this Schedule and is signed by authorized representatives of both Parties, in accordance with Section 15.6 of the Agreement.

**9.2 Review.** Not later than sixty (60) days before the end of each contract year, either Party may propose changes to the service levels, Severity Level descriptions or Scheduled Maintenance Windows in this Schedule to reflect changes in Licensee's operations or in the Software. The Parties shall consider any proposal in good faith at the next quarterly service review. No proposed change takes effect unless agreed under Section 9.1, and no change may reduce the Availability Commitment or lengthen any Response or Restoration Time without Licensee's written agreement.

---

## 10. GENERAL

**10.1 Term.** This Schedule takes effect on the Schedule Effective Date and continues for the Term of the Agreement. It terminates automatically on the expiration or termination of the Agreement, except that Licensor's obligations to report on and pay or apply Service Credits for Measurement Periods ending on or before that date survive in accordance with Section 6.4 of the Agreement.

**10.2 Governing Law and Jurisdiction.** This Schedule is governed by Section 15.1 of the Agreement, and Section 15.2 of the Agreement applies to any dispute arising out of or relating to it.

**10.3 Notices.** Operational communications under Sections 3, 4, 5 and 7 may be given by email, by telephone or through the Support Portal as provided in those Sections. All other notices under this Schedule shall be given in accordance with Section 15.4 of the Agreement.

**10.4 Severability.** If any provision of this Schedule is held invalid, illegal or unenforceable in any respect, that provision will be enforced to the maximum extent permissible, and the remaining provisions of this Schedule and the Agreement will continue in full force and effect.

**10.5 Counterparts and Electronic Signatures.** This Schedule may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are deemed original signatures for all purposes.

---

**IN WITNESS WHEREOF**, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the Schedule Effective Date.

**BRUREIL SOFTWARE CORP.**

By: ______________________________
Name: Marisol Okonkwo-Teague
Title: Chief Revenue Officer
Date: March 2, 2026

**GLEIKAS EVENT RENTALS, LLC**

By: ______________________________
Name: Dimitri Gleikas
Title: Chief Executive Officer
Date: March 2, 2026