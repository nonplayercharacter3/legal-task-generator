# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this "**Schedule**") is entered into as of July 1, 2025 by and between **BROULAV STUDENT TRANSIT, LLC**, a New York limited liability company with its principal office at 1180 Teller Point Road, Yonkers, New York 10701 ("**Customer**"), and **BROUVAIS FLEET SYSTEMS, INC.**, a Delaware corporation with its principal office at 400 Harmon Industrial Parkway, Edison, New Jersey 08837 ("**Supplier**"). Customer and Supplier are each a "**Party**" and together the "**Parties**."

## RECITALS

A. Customer and Supplier are parties to a Supply Agreement dated as of July 1, 2025 (the "**Agreement**"). Under the Agreement, Supplier supplies stop-arm camera units, RFID ridership readers, GPS telematics units and the hosted ridership platform for use in Customer's student transportation operations.

B. Sections 7.1, 7.3, 7.4 and 7.5 of the Agreement provide that Supplier will make the Hosted Platform available, meet service levels, provide technical support and schedule maintenance in accordance with this Schedule. Sections 12.4, 16.3 and 20.2 of the Agreement also refer to this Schedule for service credits, termination for chronic service failure and business continuity and disaster recovery obligations.

C. The Parties are entering into this Schedule to set out those commitments.

The Parties therefore agree as follows.

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement, including "Applicable Law," "Business Day," "Customer Data," "Defect," "District Contract," "Documentation," "Fees," "Force Majeure Event," "Hosted Platform," "Products," "Purchase Order," "Subprocessor" and "Vehicle."

1.2 **Additional Definitions.** In this Schedule:

(a) "**Availability**" has the meaning given in Section 3.2.

(b) "**Critical Function**" means each of the following functions of the Hosted Platform: (i) real-time vehicle location display; (ii) receipt and recording of student boarding and alighting events transmitted by RFID ridership readers; (iii) parent and school notifications; and (iv) generation and delivery of stop-arm violation evidence packages.

(c) "**Downtime**" means any period during which the Hosted Platform, or any Critical Function, is unavailable to Customer's authorized users or fails to perform materially in accordance with the Documentation, as measured under Section 3.3, other than an Excluded Event.

(d) "**Excluded Event**" has the meaning given in Section 3.4.

(e) "**Field Service**" means on-site diagnosis, repair or replacement of hardware Products installed in Vehicles, performed by Supplier's technicians or subcontractors at a Customer depot or other location agreed with Customer.

(f) "**Hardware Fault**" means any failure of an installed stop-arm camera unit, RFID ridership reader or GPS telematics unit to perform materially in accordance with its Specifications or the Documentation, whether reported by Customer or detected by Supplier through device health monitoring.

(g) "**Incident**" means any Downtime, Hardware Fault, error, malfunction or other failure of a Product reported by Customer to the Help Desk or detected by Supplier.

(h) "**Help Desk**" means the telephone, email and online ticketing support service described in Section 5.1.

(i) "**Measurement Period**" means each calendar month during the Term.

(j) "**Monthly Platform Fees**" means the Hosted Platform subscription Fees invoiced or payable for the applicable Measurement Period under Exhibit B to the Agreement.

(k) "**Priority Level**" means the classification of an Incident under Section 4.1.

(l) "**Resolution**" means the restoration of the affected Product or function to full operation in accordance with its Specifications and the Documentation, by permanent fix or by a Workaround accepted under Section 4.4, and "**Resolve**" has a corresponding meaning.

(m) "**Response**" means acknowledgement of an Incident by a qualified Supplier support engineer who has begun diagnosis and has contacted the person who reported the Incident, and "**Respond**" has a corresponding meaning.

(n) "**Route Operating Hours**" means 5:00 a.m. to 7:00 p.m. Eastern Time on each day on which Customer operates any route under a District Contract, including school days, summer session days and days on which Customer operates extracurricular or special education routes notified to Supplier.

(o) "**Scheduled Maintenance**" means maintenance of the Hosted Platform performed in accordance with Section 6.

(p) "**Service Credit**" means a credit against Fees calculated in accordance with Section 7.

(q) "**Workaround**" means a temporary procedure or fix that restores the affected function without material loss of functionality, data or performance.

1.3 **Interpretation.** Section 1.22 of the Agreement applies to this Schedule. References to Sections and Annexes are to sections of and annexes to this Schedule unless stated otherwise. The Annexes form part of this Schedule. All times are Eastern Time.

## 2. SCOPE

2.1 **Scope.** This Schedule sets out Supplier's commitments for (a) Availability of the Hosted Platform; (b) Response and Resolution of Incidents affecting the Hosted Platform and the hardware Products; (c) Field Service; (d) Scheduled Maintenance; (e) data transmission and latency; (f) business continuity and disaster recovery; and (g) service reporting and review.

2.2 **Relationship with Other Documents.** Quality control, inspection, testing, change control and corrective action requirements for the hardware Products are set out in the Quality Agreement. Security Incident notification and related obligations are set out in the Data Processing Addendum. Nothing in this Schedule limits Supplier's warranty obligations under Section 9 of the Agreement, and the time periods in this Schedule do not extend the time periods for Supplier's performance of the remedies in Sections 5.5 and 9.4 of the Agreement.

## 3. HOSTED PLATFORM AVAILABILITY

3.1 **Availability Commitment.** Supplier shall ensure that the Hosted Platform, including each Critical Function, achieves Availability of at least:

(a) 99.9% during Route Operating Hours in each Measurement Period; and

(b) 99.5% measured across all hours in each Measurement Period.

3.2 **Calculation.** "**Availability**" for a Measurement Period is calculated, separately for Route Operating Hours and for all hours, as follows:

Availability (%) = ((Total Minutes − Downtime Minutes) ÷ Total Minutes) × 100

where "Total Minutes" means the total number of minutes in the Measurement Period (or, for Section 3.1(a), the total number of minutes of Route Operating Hours in the Measurement Period), and "Downtime Minutes" means the total number of minutes of Downtime in that period. Downtime of any single Critical Function counts as Downtime of the Hosted Platform.

3.3 **Measurement.** Supplier shall measure Availability using automated synthetic monitoring that tests each Critical Function from at least two (2) geographically separate locations in the United States at intervals of not more than one (1) minute. Downtime begins at the earlier of the first failed monitoring test and the time Customer reports the Downtime to the Help Desk, and ends when the affected function is restored. Supplier shall retain monitoring logs for at least twelve (12) months and shall make them available to Customer on request.

3.4 **Excluded Events.** The following are "**Excluded Events**" and are not counted as Downtime:

(a) Scheduled Maintenance performed in accordance with Section 6;

(b) unavailability caused by Customer's breach of the Agreement, by equipment, software or network connections operated by Customer or its authorized users and not supplied by Supplier, or by modifications to the Products made by Customer without Supplier's authorization; and

(c) unavailability caused by a Force Majeure Event, subject to Section 9.5 and Section 20.2 of the Agreement.

Failures of Supplier's Subprocessors, subcontractors, hosting providers or cellular carriers engaged by Supplier are not Excluded Events except to the extent they are themselves caused by a Force Majeure Event.

3.5 **Status Page.** Supplier shall maintain an online status page, accessible to Customer's administrative users, that displays the current status of each Critical Function, any open Priority 1 or Priority 2 Incident affecting the Hosted Platform and any upcoming Scheduled Maintenance.

## 4. INCIDENT CLASSIFICATION, RESPONSE AND RESOLUTION

4.1 **Priority Levels.** Each Incident shall be assigned one of the following Priority Levels:

(a) **Priority 1 (Critical):** (i) the Hosted Platform or any Critical Function is unavailable to all or substantially all of Customer's authorized users; (ii) Customer Data is lost or corrupted; (iii) RFID ridership readers or GPS telematics units in ten percent (10%) or more of Customer's Vehicles at any depot are not transmitting data to the Hosted Platform; or (iv) any Incident that prevents Customer from confirming student boarding or alighting on any route in operation.

(b) **Priority 2 (High):** (i) a Critical Function is materially degraded but available; (ii) a Hardware Fault affects a stop-arm camera unit, so that stop-arm events are not recorded on a Vehicle in route service; (iii) Hardware Faults affect RFID ridership readers or GPS telematics units in more than one Vehicle at a depot but fewer than the threshold in Section 4.1(a)(iii); or (iv) a Priority 3 Incident for which no Workaround is available and which affects route service or District Contract reporting.

(c) **Priority 3 (Medium):** (i) a non-Critical Function of the Hosted Platform, such as standard or custom reporting, route playback or application programming interfaces, is unavailable or materially degraded; or (ii) a Hardware Fault affects an RFID ridership reader or GPS telematics unit in a single Vehicle.

(d) **Priority 4 (Low):** a minor defect, cosmetic issue, documentation error or request for information that does not materially affect use of the Products.

4.2 **Classification.** Customer shall assign the initial Priority Level when reporting an Incident, acting reasonably by reference to Section 4.1. Supplier may propose a different Priority Level with reasons, but shall treat the Incident at the Priority Level assigned by Customer until the Parties agree otherwise. Incidents detected by Supplier shall be classified by Supplier in accordance with Section 4.1 and notified to Customer through the Help Desk ticketing system.

4.3 **Response and Resolution Times.** Supplier shall Respond to and Resolve each Incident within the following times, measured from the time the Incident is reported to the Help Desk or detected by Supplier, whichever is earlier:

| Priority Level | Response Time | Status Updates | Resolution Time |
|---|---|---|---|
| Priority 1 | 15 minutes, at all times | Every 30 minutes until Resolved | 4 hours |
| Priority 2 | 1 hour during Route Operating Hours; 2 hours otherwise | Every 2 hours until Resolved | 1 Business Day for Hosted Platform Incidents; Field Service under Section 5.3 for Hardware Faults |
| Priority 3 | 4 business hours | Daily | 3 Business Days for Hosted Platform Incidents; Field Service under Section 5.3 for Hardware Faults |
| Priority 4 | 1 Business Day | Weekly | Next scheduled release, and in any event within 60 days |

For purposes of this Section 4.3, "business hours" means 7:00 a.m. to 6:00 p.m. on Business Days.

4.4 **Workarounds.** Supplier may Resolve an Incident by a Workaround only if Customer approves the Workaround, acting reasonably. Where an Incident is Resolved by Workaround, Supplier shall continue to work on a permanent fix and shall implement it within thirty (30) days for Priority 1 and Priority 2 Incidents and within sixty (60) days for Priority 3 Incidents. If the permanent fix is not implemented within that period, the Incident shall be treated as unresolved from the end of that period for purposes of Section 7.

4.5 **Escalation.** If a Priority 1 Incident is not Resolved within two (2) hours, or a Priority 2 Incident is not Resolved within the applicable Resolution Time, Supplier shall escalate the Incident to the Supplier contacts at the second and third levels of the escalation matrix in Annex 1, and those contacts shall participate in status calls with Customer until the Incident is Resolved.

4.6 **Root Cause Analysis.** For each Priority 1 Incident, and for any Priority 2 Incident that recurs within thirty (30) days, Supplier shall deliver to Customer a written root cause analysis within ten (10) Business Days after Resolution. The report shall describe the Incident, its duration, the Vehicles, depots and routes affected, the root cause, the actions taken to Resolve it and the actions Supplier will take to prevent recurrence. Where an Incident relates to a hardware Product, Supplier shall also handle it as a Nonconformance under the Quality Agreement where the Quality Agreement so requires.

## 5. SUPPORT AND FIELD SERVICE

5.1 **Help Desk.** Supplier shall maintain a Help Desk staffed by qualified support engineers fluent in English and familiar with the Products and with student transportation operations. The Help Desk shall be available:

(a) by telephone and email throughout Route Operating Hours;

(b) by telephone at all times, twenty-four (24) hours per day, seven (7) days per week, for Priority 1 Incidents; and

(c) through Supplier's online ticketing system at all times.

The Help Desk telephone number, email address and ticketing portal are set out in Annex 1. Each Incident shall be assigned a unique ticket number, and Customer's administrative users shall be able to view the status and history of each ticket through the ticketing portal.

5.2 **Remote Diagnostics.** Supplier shall continuously monitor the device health of each installed hardware Product through the Hosted Platform, including power status, connectivity, storage capacity, last data transmission and firmware version. Supplier shall open a ticket and notify Customer of any hardware Product that has not transmitted data to the Hosted Platform for more than two (2) hours during Route Operating Hours while the associated Vehicle's ignition is on, and shall attempt remote diagnosis and correction before dispatching Field Service.

5.3 **Field Service Times.** Where a Hardware Fault cannot be corrected remotely, Supplier shall provide Field Service at the depot to which the affected Vehicle is assigned within the following times after the Hardware Fault is reported or detected:

| Hardware Fault | On-site arrival | Repair or replacement complete |
|---|---|---|
| Priority 1 (multiple Vehicles at a depot) | Same day if reported before 12:00 noon on a Business Day; otherwise by 9:00 a.m. on the next Business Day | Within 1 Business Day after arrival |
| Priority 2 (stop-arm camera unit, or multiple Vehicles) | By the end of the next Business Day | At the same visit |
| Priority 3 (single Vehicle) | Within 2 Business Days | At the same visit |

Supplier shall schedule Field Service with the depot manager so as not to interfere with morning and afternoon route service, and may perform Field Service outside Route Operating Hours where the depot manager agrees.

5.4 **Replacement Units.** Supplier's technicians shall carry replacement units of each hardware Product on each Field Service visit sufficient to replace the affected units at the same visit. Supplier shall ensure that each replacement unit is configured, loaded with the current released firmware and ready for activation on the Hosted Platform before installation, and shall complete activation and functional testing at the same visit.

5.5 **Cost of Support.** The Help Desk, remote diagnostics and all Field Service for Hardware Faults covered by Section 9 of the Agreement are included in the Fees at no additional charge, including all labor, travel, parts and freight. Field Service for damage excluded under Section 9.6 of the Agreement shall be charged at Supplier's standard rates notified to Customer in writing, provided that Supplier informs Customer before performing the work that the work is chargeable and Customer approves it.

5.6 **Support Personnel.** Supplier shall assign a named customer success manager to Customer who shall be familiar with Customer's operations, depots and District Contract reporting requirements, and who shall act as Customer's day-to-day contact for matters under this Schedule.

## 6. SCHEDULED MAINTENANCE AND RELEASES

6.1 **Maintenance Windows.** Supplier shall perform Scheduled Maintenance of the Hosted Platform only between 11:00 p.m. and 4:00 a.m. on any day, or at any time on Sundays outside Route Operating Hours, and in either case not during Route Operating Hours.

6.2 **Notice.** Supplier shall give Customer at least five (5) Business Days' prior notice of each Scheduled Maintenance window through the status page and by email to Customer's administrative contacts, describing the work to be performed, the expected duration and any functions that will be affected. Where a change resulting from maintenance requires action by Customer or changes the user interface in a material way, the notice period in Section 7.5 of the Agreement applies.

6.3 **Limits.** Scheduled Maintenance shall not exceed eight (8) hours in any Measurement Period. Any maintenance beyond that limit, and any maintenance performed without the notice required by Section 6.2 or outside the windows in Section 6.1, is Downtime, except emergency maintenance needed to address a security vulnerability, which shall be performed outside Route Operating Hours where practicable and shall be notified to Customer as early as practicable.

6.4 **Data Buffering During Maintenance.** Supplier shall ensure that hardware Products installed in Vehicles continue to record and locally buffer data during Scheduled Maintenance, and that all buffered data is transmitted to and recorded in the Hosted Platform without loss when maintenance ends.

6.5 **Firmware Releases.** Firmware releases to hardware Products installed in Vehicles are governed by Section 8.4 of the Quality Agreement.

## 7. SERVICE CREDITS

7.1 **Availability Credits.** If Availability during Route Operating Hours in any Measurement Period falls below the commitment in Section 3.1(a), Supplier shall issue Service Credits as follows:

| Availability during Route Operating Hours | Service Credit (% of Monthly Platform Fees) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% | 30% |

If Availability across all hours in any Measurement Period falls below the commitment in Section 3.1(b), and no Service Credit is payable for that Measurement Period under the table above, Supplier shall issue a Service Credit equal to 5% of the Monthly Platform Fees.

7.2 **Resolution Credits.** For each Priority 1 Incident affecting the Hosted Platform that is not Resolved within the Resolution Time in Section 4.3, Supplier shall issue a Service Credit equal to 5% of the Monthly Platform Fees for each additional period of four (4) hours, or part of it, until the Incident is Resolved. For each Priority 2 Incident affecting the Hosted Platform that is not Resolved within the Resolution Time in Section 4.3, Supplier shall issue a Service Credit equal to 2% of the Monthly Platform Fees for each additional Business Day, or part of it, until the Incident is Resolved.

7.3 **Field Service Credits.** For each Vehicle in which a Hardware Fault is not repaired or the affected unit replaced within the times in Section 5.3, Supplier shall issue a Service Credit equal to the full monthly Hosted Platform subscription Fee for that Vehicle for the applicable Measurement Period, and an additional credit of the same amount for each further five (5) Business Days, or part of them, until the repair or replacement is complete.

7.4 **Maximum Credits.** The total Service Credits issued under Sections 7.1, 7.2 and 7.3 for any Measurement Period shall not exceed fifty percent (50%) of the Monthly Platform Fees for that Measurement Period.

7.5 **Issuing Credits.** Supplier shall calculate Service Credits for each Measurement Period and report them in the monthly service report under Section 10.1. Supplier shall apply each Service Credit against the next invoice issued after the end of the Measurement Period, or, where no further invoice will be issued, pay the amount of the Service Credit to Customer within thirty (30) days. Customer is not required to request Service Credits. If Customer disputes Supplier's calculation, Customer may notify Supplier within sixty (60) days after receiving the monthly service report, and the Parties shall resolve the dispute in accordance with Section 19.3 of the Agreement.

7.6 **Nature of Credits.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the services received and are not a penalty. As provided in Section 12.4 of the Agreement, Service Credits do not count toward the cap in Section 12.2 of the Agreement. Service Credits are without prejudice to Customer's other rights and remedies under the Agreement, except that, where Customer recovers damages for a failure to meet a service level in a Measurement Period, the amount of any Service Credit issued for that failure shall be deducted from those damages.

## 8. DATA TRANSMISSION AND PERFORMANCE

8.1 **Data Latency.** Supplier shall ensure that, in each Measurement Period, at least 98% of the following events transmitted by hardware Products while the Vehicle has cellular connectivity are displayed in the Hosted Platform within the following times after the event:

(a) vehicle location reports: thirty (30) seconds;

(b) student boarding and alighting events: sixty (60) seconds; and

(c) stop-arm events, as an alert in the Hosted Platform: five (5) minutes, with the complete evidence package available within two (2) hours after the Vehicle returns to its depot or otherwise has sufficient connectivity to upload video.

8.2 **Data Completeness.** Supplier shall ensure that all events recorded and buffered by hardware Products are transmitted to and recorded in the Hosted Platform without loss, duplication or corruption once connectivity is restored, subject to the onboard storage capacity stated in Exhibit A to the Agreement.

8.3 **Notifications.** Supplier shall ensure that at least 98% of parent and school notifications triggered in each Measurement Period are dispatched by the Hosted Platform within sixty (60) seconds after the triggering event is recorded.

8.4 **Platform Responsiveness.** Supplier shall ensure that, in each Measurement Period, the median page load time for the real-time vehicle location map and the student ridership screens of the Hosted Platform does not exceed three (3) seconds, measured by Supplier's synthetic monitoring under Section 3.3.

8.5 **Remedy.** A failure to meet any commitment in this Section 8 in a Measurement Period shall be treated as a Priority 2 Incident and reported in the monthly service report. Supplier shall deliver a root cause analysis under Section 4.6 for any such failure.

## 9. BUSINESS CONTINUITY AND DISASTER RECOVERY

9.1 **Plan.** Supplier shall maintain a written business continuity and disaster recovery plan for the Hosted Platform and for the Help Desk (the "**BCDR Plan**") that meets the requirements of this Section 9. Supplier shall review the BCDR Plan at least annually and after any material change to its hosting arrangements, and shall provide a summary of the BCDR Plan to Customer on request.

9.2 **Recovery Objectives.** The BCDR Plan shall provide for:

(a) a recovery time objective of not more than four (4) hours for each Critical Function and twenty-four (24) hours for all other functions of the Hosted Platform; and

(b) a recovery point objective of not more than fifteen (15) minutes for Customer Data held in the Hosted Platform.

9.3 **Redundancy.** Supplier shall host the Hosted Platform in at least two (2) geographically separate data centers located in the United States, each capable of supporting the full production load of the Hosted Platform, consistent with the data location requirements of the Data Processing Addendum.

9.4 **Testing.** Supplier shall test the BCDR Plan, including failover of the Hosted Platform to its secondary data center, at least once each calendar year, outside Route Operating Hours. Supplier shall deliver to Customer a written summary of the test results, including any failure to meet the recovery objectives in Section 9.2 and the corrective actions Supplier will take, within twenty (20) Business Days after each test.

9.5 **Activation.** Supplier shall activate the BCDR Plan promptly on the occurrence of any event that prevents or is likely to prevent the operation of the Hosted Platform from its primary data center, including a Force Majeure Event. As provided in Section 20.2 of the Agreement, Supplier's obligations under this Section 9 are not excused by a Force Majeure Event, and Downtime beyond the recovery time objective in Section 9.2(a) shall count as Downtime for purposes of Sections 3 and 7 notwithstanding that the underlying event is a Force Majeure Event.

## 10. REPORTING AND GOVERNANCE

10.1 **Monthly Service Report.** Within ten (10) Business Days after the end of each Measurement Period, Supplier shall deliver to Customer a service report for that Measurement Period that includes:

(a) Availability during Route Operating Hours and across all hours, with a list of each period of Downtime, its duration, the affected functions and its cause;

(b) the number of Incidents opened and closed by Priority Level, and the Response and Resolution times achieved against the commitments in Section 4.3;

(c) Field Service visits by depot, with on-site arrival and completion times against the commitments in Section 5.3;

(d) performance against the commitments in Section 8;

(e) Scheduled Maintenance performed and its duration;

(f) Service Credits issued, with supporting calculations; and

(g) any root cause analyses delivered during the Measurement Period and the status of actions to prevent recurrence.

10.2 **Quarterly Service Reviews.** The Parties' designated representatives shall meet, in person or by videoconference, at least once each calendar quarter to review service performance, trends, open Incidents, planned Hosted Platform changes, upcoming District Contract requirements and Customer's planned fleet changes. These reviews may be held together with the quality reviews under Section 2.4 of the Quality Agreement.

10.3 **School Year Readiness.** On or before August 1 of each year, Supplier shall confirm to Customer in writing that it has completed any Hosted Platform changes planned before the start of the school year, that it has tested the Hosted Platform against Customer's projected Vehicle count for the coming school year, and that Help Desk and Field Service staffing is sufficient to meet this Schedule during the first four (4) weeks of the school year.

10.4 **Continuous Improvement.** Supplier shall review the commitments in this Schedule with Customer at least once each year and shall propose improvements that reflect improvements in Supplier's technology and service delivery. No change to the commitments in this Schedule is effective unless made in accordance with Section 12.4.

## 11. CHRONIC SERVICE FAILURE

11.1 **Chronic Service Failure.** A "**Chronic Service Failure**" occurs if:

(a) Availability during Route Operating Hours falls below 99.5% in any three (3) Measurement Periods within any rolling period of six (6) consecutive Measurement Periods;

(b) Availability during Route Operating Hours falls below 98.0% in any single Measurement Period;

(c) four (4) or more Priority 1 Incidents affecting the Hosted Platform occur within any rolling period of three (3) consecutive Measurement Periods;

(d) Supplier fails to meet the Field Service times in Section 5.3 for more than fifteen percent (15%) of Field Service visits in any two (2) consecutive Measurement Periods; or

(e) Supplier fails to meet the recovery time objective in Section 9.2(a) on activation of the BCDR Plan on more than one occasion in any twelve (12) month period.

11.2 **Termination Right.** On the occurrence of a Chronic Service Failure, Customer may, under Section 16.3 of the Agreement and by written notice to Supplier delivered within ninety (90) days after the end of the Measurement Period in which the Chronic Service Failure occurs, terminate the Agreement or, at Customer's option, terminate only the Hosted Platform portion of the Agreement. Termination takes effect on the date stated in Customer's notice, which shall be no earlier than thirty (30) days after the notice, and Sections 16.4 and 16.5 of the Agreement apply.

11.3 **Effect of Partial Termination.** If Customer terminates only the Hosted Platform portion of the Agreement, Supplier shall, at Customer's request, provide reasonable cooperation to enable the hardware Products installed in Customer's Vehicles to transmit data to a replacement platform chosen by Customer, to the extent technically feasible using the hardware Products' documented interfaces, and the remaining provisions of the Agreement continue in effect for the hardware Products.

11.4 **Other Remedies.** The termination right in this Section 11 is in addition to Customer's right to terminate under Section 16.1 of the Agreement and its other rights and remedies.

## 12. GENERAL

12.1 **Relationship to Agreement.** This Schedule supplements the Agreement and forms part of the documents described in Section 2.2 of the Agreement. Section 2.3 of the Agreement applies to any conflict between this Schedule and the Agreement or the other documents listed there.

12.2 **Term.** This Schedule takes effect on the date first written above and continues for the Term of the Agreement and any period during which Supplier provides the Hosted Platform or support under Section 16.5 of the Agreement.

12.3 **Customer Responsibilities.** Customer shall (a) report Incidents through the Help Desk with reasonable detail; (b) make Vehicles available at the relevant depot for Field Service at the times scheduled with the depot manager; and (c) notify Supplier of its school calendars, summer session dates and other days on which routes will operate, so that Route Operating Hours can be determined. Supplier is excused from a commitment in this Schedule only to the extent its failure is caused by Customer's failure to perform these responsibilities, and only if Supplier promptly notifies Customer of that failure.

12.4 **Amendments.** This Schedule may be amended only by a written instrument signed by authorized representatives of both Parties. Either Party may update its contacts in Annex 1 by written notice to the other Party.

12.5 **Governing Law and Forum.** Section 19 of the Agreement applies to this Schedule.

12.6 **Notices.** Notices under this Schedule, other than Incident reports, status updates and routine operational communications through the Help Desk, shall be given in accordance with Section 18 of the Agreement.

12.7 **Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 20.13 of the Agreement.

*[Signature page follows.]*

## SIGNATURES

IN WITNESS WHEREOF, the Parties have caused this Schedule to be executed by their duly authorized representatives as of the date first written above.

**BROULAV STUDENT TRANSIT, LLC**

By: ______________________________
Name: Teodora Valcescu
Title: Chief Executive Officer
Date: ____________________________

**BROUVAIS FLEET SYSTEMS, INC.**

By: ______________________________
Name: Marcus Ellery Dunmore
Title: President
Date: ____________________________

## ANNEX 1 — HELP DESK AND ESCALATION CONTACTS

**Help Desk**

| Channel | Contact | Availability |
|---|---|---|
| Telephone | (800) 555-0147 | Route Operating Hours; 24/7 for Priority 1 Incidents |
| Email | support@brouvaisfleet.com | Route Operating Hours |
| Ticketing portal | Accessible from the Hosted Platform administrative console | At all times |

**Escalation Matrix**

| Level | Supplier contact | Customer contact |
|---|---|---|
| 1 | Help Desk duty manager | Depot manager or dispatcher reporting the Incident |
| 2 | Customer success manager assigned under Section 5.6 | Director of Fleet Maintenance and Equipment |
| 3 | Vice President, Customer Operations | Chief Operating Officer |
| 4 | President | Chief Executive Officer |

## ANNEX 2 — SUMMARY OF SERVICE LEVELS

| Service level | Commitment | Section |
|---|---|---|
| Availability, Route Operating Hours | 99.9% per Measurement Period | 3.1(a) |
| Availability, all hours | 99.5% per Measurement Period | 3.1(b) |
| Priority 1 Response / Resolution | 15 minutes / 4 hours | 4.3 |
| Priority 2 Response / Resolution | 1 hour (Route Operating Hours) / 1 Business Day | 4.3 |
| Priority 3 Response / Resolution | 4 business hours / 3 Business Days | 4.3 |
| Field Service, Priority 2 Hardware Fault | On site by end of next Business Day | 5.3 |
| Field Service, Priority 3 Hardware Fault | On site within 2 Business Days | 5.3 |
| Location report latency | 30 seconds (98%) | 8.1(a) |
| Ridership event latency | 60 seconds (98%) | 8.1(b) |
| Notification dispatch | 60 seconds (98%) | 8.3 |
| Recovery time objective, Critical Functions | 4 hours | 9.2(a) |
| Recovery point objective | 15 minutes | 9.2(b) |
| Scheduled Maintenance limit | 8 hours per Measurement Period, outside Route Operating Hours | 6.1 and 6.3 |