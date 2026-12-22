# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this **"Schedule"**) is entered into as of March 2, 2026 (the **"Schedule Effective Date"**) by and between **Vaveir Systems, Inc.**, a Delaware corporation (**"Licensor"**), and **Preipoun AgroAero, LLC**, a New York limited liability company (**"Licensee"**). It supplements the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the **"Agreement"**).

This Schedule is the "Service Level Schedule" referred to in Sections 1.1(p), 4.1, 4.3, 4.4 and 13.4 of the Agreement, and it forms part of the Agreement.

## 1. SCOPE AND DEFINITIONS

**1.1 Scope.** This Schedule sets out Licensor's availability commitment for the Platform, the support Licensor provides to Licensee, the response and resolution times for support requests, the service credits available to Licensee, and the related reporting and governance arrangements. It applies to the Platform as provided under each Order Form, including Order Form No. 1, throughout each Subscription Term.

**1.2 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given to them in the Agreement. In this Schedule:

(a) **"Availability"** means, for any calendar month, the percentage calculated under Section 2.2.

(b) **"Business Day"** means any day other than a Saturday, Sunday or a day on which banks in New York, New York are authorized or required to close.

(c) **"Core Functions"** means the following functions of the Platform: (i) Authorized User login and account access through the web application, mobile application and ground-control application; (ii) creation, editing, saving and loading of flight plans to aircraft connected through Drone Seats; (iii) upload of Field Data to the Platform; (iv) processing of uploaded Field Data into vegetation index layers, orthomosaics, elevation models and other analytics outputs; (v) viewing and export of Customer Data and Platform outputs; and (vi) the Platform's application programming interfaces.

(d) **"Downtime"** means any period, measured in minutes, during which any Core Function is unavailable to Licensee, as described in Section 2.3, excluding Excluded Downtime.

(e) **"Eastern Time"** means the prevailing local time in New York, New York.

(f) **"Emergency Maintenance"** means maintenance that Licensor must perform outside a Scheduled Maintenance Window to address an urgent security vulnerability or an imminent threat to the integrity or availability of the Platform.

(g) **"Excluded Downtime"** has the meaning given in Section 3.1.

(h) **"Monthly Fee"** means one-twelfth (1/12) of the annual subscription Fees payable under the applicable Order Form for the Subscription Term in which the relevant calendar month falls.

(i) **"Peak Season"** means the period from April 1 through October 31 (inclusive) of each calendar year.

(j) **"Scheduled Maintenance Window"** has the meaning given in Section 3.2.

(k) **"Service Credit"** means a credit against Fees calculated under Section 6.

(l) **"Severity Level"** means the classification of a support request under Section 5.2.

(m) **"Status Page"** means Licensor's web page, accessible to Licensee's Authorized Users, on which Licensor publishes the real-time operational status of the Platform and notices of maintenance and incidents.

(n) **"Support Request"** means a request for support submitted by Licensee through any of the channels described in Section 4.2.

## 2. AVAILABILITY COMMITMENT

**2.1 Commitment.** Licensor shall make the Platform available with an Availability of at least 99.5% in each calendar month during each Subscription Term (the **"Availability Commitment"**).

**2.2 Calculation.** Availability for each calendar month is calculated as follows:

> Availability (%) = ((Total Minutes − Excluded Downtime Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Downtime Minutes)) × 100

where **"Total Minutes"** means the total number of minutes in the calendar month, **"Excluded Downtime Minutes"** means the total number of minutes of Excluded Downtime in that month, and **"Downtime Minutes"** means the total number of minutes of Downtime in that month. Availability is rounded to two decimal places.

**2.3 Unavailability.** A Core Function is unavailable when:

(a) Authorized Users are unable to log in or access the Platform through the web application, the mobile application or the ground-control application;

(b) flight plans cannot be created, saved or loaded to connected aircraft;

(c) Field Data uploads fail, or uploaded Field Data cannot be processed, for more than five (5) consecutive minutes;

(d) Customer Data or Platform outputs cannot be viewed or exported; or

(e) the Platform's application programming interfaces return server error responses for more than five percent (5%) of requests over any five (5) consecutive minutes,

in each case as determined under Section 2.4. Where only some Authorized Users or some Drone Seats are affected, the period counts as Downtime if the affected Authorized Users or Drone Seats are unable to use the relevant Core Function, unless the cause is a matter described in Section 3.1.

**2.4 Measurement.** Licensor shall measure Availability using automated synthetic monitoring that tests each Core Function from at least two (2) geographically separate monitoring locations in the United States at intervals of no more than one (1) minute. A Core Function is treated as unavailable for any minute in which monitoring from at least two locations detects a failure. Licensor shall also take into account Support Requests and other reports from Licensee showing that a Core Function was unavailable, and shall treat those periods as Downtime unless Licensor demonstrates by reasonable evidence that the Core Function was available or that the period is Excluded Downtime.

**2.5 Degraded Processing.** If uploaded Field Data is accepted by the Platform but processing of standard analytics outputs takes more than three (3) times the processing time objective set out in Section 7.1 for a period of more than sixty (60) consecutive minutes, the period beyond those sixty (60) minutes counts as Downtime of the Core Function described in Section 1.2(c)(iv).

## 3. EXCLUDED DOWNTIME AND MAINTENANCE

**3.1 Excluded Downtime.** The following periods are **"Excluded Downtime"** and do not count as Downtime:

(a) scheduled maintenance performed within a Scheduled Maintenance Window in accordance with Section 3.2, up to a maximum of eight (8) hours in any calendar month;

(b) Emergency Maintenance performed in accordance with Section 3.3, up to a maximum of four (4) hours in any calendar month;

(c) unavailability caused by Licensee's aircraft, sensors, ground-control devices, mobile devices, firmware or local network or internet connectivity, or by Licensee's failure to meet the minimum specifications set out in the Documentation;

(d) unavailability caused by Licensee's or its Authorized Users' use of the Platform in breach of the Agreement;

(e) suspension of Licensee's access in accordance with Section 3.3 of the Agreement;

(f) unavailability of third-party weather, satellite imagery or airspace data feeds displayed in the Platform, provided that all Core Functions otherwise remain available; and

(g) unavailability caused by a Force Majeure Event in accordance with Section 16.2 of the Agreement.

Maintenance that exceeds the limits in Section 3.1(a) or Section 3.1(b) counts as Downtime for the excess period.

**3.2 Scheduled Maintenance.** Licensor shall perform scheduled maintenance only during the following windows (each, a **"Scheduled Maintenance Window"**):

(a) outside Peak Season, between 10:00 p.m. on Saturday and 6:00 a.m. on the following Sunday, Eastern Time, and between 11:00 p.m. on Tuesday and 3:00 a.m. on the following Wednesday, Eastern Time; and

(b) during Peak Season, between 11:00 p.m. on Saturday and 3:00 a.m. on the following Sunday, Eastern Time.

Licensor shall give Licensee at least five (5) Business Days' prior notice of each scheduled maintenance event by email to Licensee's designated operations contact and on the Status Page. The notice shall describe the expected duration and the Core Functions affected. During Peak Season, Licensor shall not schedule any maintenance that is expected to make any Core Function unavailable for more than two (2) hours in a single Scheduled Maintenance Window without Licensee's prior written consent.

**3.3 Emergency Maintenance.** Licensor may perform Emergency Maintenance outside a Scheduled Maintenance Window only where reasonably necessary. Licensor shall give Licensee as much advance notice as is reasonably practicable by email and on the Status Page, and shall complete the Emergency Maintenance as quickly as reasonably possible. Within five (5) Business Days after any Emergency Maintenance, Licensor shall provide Licensee with a short written explanation of the reason for it.

**3.4 Offline Operation.** Licensor shall maintain the offline capability of the Platform's ground-control application described in the Documentation, under which flight plans previously loaded to a ground-control device may be executed, and Field Data may be captured and queued for later upload, while the device is not connected to the Platform. The availability of offline operation does not reduce or exclude any Downtime.

## 4. SUPPORT SERVICES

**4.1 Scope of Support.** Licensor shall provide technical support for the Platform in accordance with Section 4.4 of the Agreement, including reasonable assistance with flight-plan configuration, sensor and aircraft integration, data upload troubleshooting and analytics interpretation, and the diagnosis and correction of errors in the Platform.

**4.2 Support Channels.** Licensee may submit Support Requests through any of the following channels:

(a) **Telephone:** Licensor's dedicated customer support line, as notified to Licensee in writing, which shall be staffed by Licensor support personnel (and not an answering service) during Support Hours and for Severity Level 1 Support Requests at all times;

(b) **Email:** Licensor's support email address, as notified to Licensee in writing; and

(c) **Web portal:** Licensor's online support portal, through which Licensee can submit, track and update Support Requests and view their history.

Severity Level 1 Support Requests shall be submitted by telephone, or by web portal followed by a telephone call. Licensor shall confirm receipt of each Support Request by automated email containing a ticket number.

**4.3 Support Hours.** Licensor shall provide support during the following hours (**"Support Hours"**):

(a) outside Peak Season, 7:00 a.m. to 7:00 p.m. Eastern Time on Business Days;

(b) during Peak Season, 5:00 a.m. to 9:00 p.m. Eastern Time, seven (7) days per week, including public holidays; and

(c) for Severity Level 1 Support Requests, twenty-four (24) hours per day, seven (7) days per week, throughout the year.

**4.4 Named Contacts.** Licensee may designate up to six (6) individuals as authorized support contacts and may change them on written notice. Any Authorized User may submit a Support Request, but Licensor may direct communications about the resolution of Severity Level 1 and Severity Level 2 Support Requests to Licensee's authorized support contacts.

**4.5 Customer Success Manager.** In accordance with Section 4.4 of the Agreement, Licensor shall assign Licensee a named customer success manager for the Initial Term. The customer success manager shall act as Licensee's primary point of contact for account management, escalations, implementation follow-up and the service reviews described in Section 8.3. Licensor shall give Licensee at least fifteen (15) Business Days' prior written notice of any change in the named customer success manager, except where the change results from the individual's departure from Licensor, and shall ensure an orderly handover.

**4.6 Language and Personnel.** Support shall be provided in English by personnel who are trained on the Platform and on the aircraft models and sensor payloads listed as supported in the Documentation.

## 5. SEVERITY LEVELS, RESPONSE AND RESOLUTION

**5.1 Classification.** Licensee shall propose a Severity Level when submitting a Support Request. Licensor shall accept the proposed Severity Level unless it reasonably disagrees, in which case Licensor shall promptly explain its reasons to Licensee and the parties shall discuss the classification in good faith. Pending agreement, Licensor shall treat the Support Request as having the Severity Level proposed by Licensee. Licensor may reclassify a Support Request at a lower Severity Level only where a workaround described in Section 5.4 has been implemented.

**5.2 Severity Levels.**

| Severity Level | Description |
|---|---|
| **Severity Level 1 (Critical)** | A Core Function is unavailable or materially impaired for all or a substantial number of Authorized Users or Drone Seats; or a suspected or actual Security Incident; or a defect that causes flight plans to load to aircraft with incorrect boundaries, altitudes or waypoints. |
| **Severity Level 2 (High)** | A Core Function is materially impaired for some Authorized Users or Drone Seats, or significantly degraded for all users, with no reasonable workaround; or processing of Field Data is materially delayed during Peak Season. |
| **Severity Level 3 (Medium)** | A non-critical function of the Platform is impaired, or a Core Function is impaired but a reasonable workaround is available. |
| **Severity Level 4 (Low)** | A minor defect, cosmetic issue, documentation error, general question or request for information or enhancement. |

**5.3 Response and Resolution Times.** Licensor shall respond to and resolve Support Requests within the following times:

| Severity Level | Initial Response Time | Update Frequency | Target Resolution or Workaround Time |
|---|---|---|---|
| Severity Level 1 | 30 minutes, at any time | Every 60 minutes until resolved or workaround implemented | 4 hours |
| Severity Level 2 | 2 hours within Support Hours | Every 4 hours within Support Hours | 1 Business Day (during Peak Season, 12 hours) |
| Severity Level 3 | 1 Business Day | Every 2 Business Days | 10 Business Days |
| Severity Level 4 | 2 Business Days | Weekly | Next scheduled Platform release, or as otherwise agreed |

**5.4 Meaning of Response and Resolution.** An **"Initial Response"** means a substantive response by a qualified member of Licensor's support personnel, by telephone or by email, that acknowledges the Support Request, confirms the Severity Level and describes the initial steps Licensor is taking. An automated acknowledgment is not an Initial Response. A Support Request is resolved when Licensor has corrected the underlying error or provided a workaround that restores the affected functionality in all material respects without unreasonable additional effort or cost for Licensee. Where Licensor provides a workaround, Licensor shall continue to work on a permanent correction, which shall be treated as a Severity Level 3 Support Request.

**5.5 Escalation.** If Licensor does not meet the target resolution time for a Severity Level 1 or Severity Level 2 Support Request, Licensee may escalate as follows:

(a) **First level:** Licensor's support manager and Licensee's named customer success manager, immediately on missing the target;

(b) **Second level:** Licensor's Vice President of Customer Operations, if the Support Request remains unresolved four (4) hours after the first-level escalation (for Severity Level 1) or one (1) Business Day after it (for Severity Level 2); and

(c) **Third level:** Licensor's Chief Technology Officer, if the Support Request remains unresolved twenty-four (24) hours after the first-level escalation (for Severity Level 1) or three (3) Business Days after it (for Severity Level 2).

Licensor shall provide Licensee with current names and contact details for each escalation level, and shall update them promptly on any change. During Peak Season, Licensor shall also provide a seasonal escalation contact available by mobile telephone outside Support Hours for Severity Level 1 matters.

**5.6 Root-Cause Analysis.** For each Severity Level 1 Support Request, and for any Severity Level 2 Support Request that Licensee reasonably requests, Licensor shall provide Licensee with a written root-cause analysis within ten (10) Business Days after resolution, describing the cause, the remediation taken and the steps Licensor will take to prevent recurrence. Where a Severity Level 1 Support Request relates to a Security Incident, Licensor's notification and reporting obligations for the Security Incident are set out in the DPA.

**5.7 Licensee Cooperation.** Licensee shall provide Licensor with information reasonably required to diagnose and resolve a Support Request, including descriptions of the problem, affected aircraft and Drone Seats, relevant flight logs and error messages, and reasonable access to Authorized Users familiar with the problem. Response and resolution times are suspended only for any period during which Licensor has requested, and is reasonably waiting for, information from Licensee that is necessary to proceed.

## 6. SERVICE CREDITS

**6.1 Availability Credits.** If Availability in any calendar month falls below the Availability Commitment, Licensee is entitled to a Service Credit equal to the following percentage of the Monthly Fee:

| Availability in the Calendar Month | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.5% but at least 99.0% | 5% |
| Less than 99.0% but at least 98.0% | 10% |
| Less than 98.0% but at least 96.0% | 20% |
| Less than 96.0% | 30% |

**6.2 Peak Season Adjustment.** For any calendar month falling within Peak Season, each percentage in Section 6.1 is increased by one-half (for example, from 5% to 7.5%).

**6.3 Response Time Credits.** If Licensor fails to provide an Initial Response within the Initial Response Time, or fails to resolve or provide a workaround within the Target Resolution or Workaround Time, for a Severity Level 1 Support Request, Licensee is entitled to a Service Credit of two percent (2%) of the Monthly Fee for each such failure. If Licensor fails to meet those times for a Severity Level 2 Support Request, Licensee is entitled to a Service Credit of one percent (1%) of the Monthly Fee for each such failure.

**6.4 Maximum Credits.** The total Service Credits for any calendar month under this Section 6 shall not exceed fifty percent (50%) of the Monthly Fee.

**6.5 Calculation and Application.** Licensor shall calculate Service Credits on the basis of the monthly report described in Section 8.1 and shall show them in that report. Licensee may dispute any calculation by written notice within thirty (30) days after receiving the report, and the parties shall resolve the dispute in accordance with Section 15.3 of the Agreement. Licensee need not submit a separate claim to receive a Service Credit shown in a monthly report. If Licensor fails to show a Service Credit that Licensee is entitled to, Licensee may claim it by written notice within sixty (60) days after the end of the relevant calendar month.

**6.6 Payment of Credits.** Licensor shall apply Service Credits against the next invoice for Fees issued under the applicable Order Form. If no further invoice is due, including because the Agreement or the applicable Order Form has expired or terminated, Licensor shall pay the amount of any accrued and unapplied Service Credits to Licensee within thirty (30) days.

**6.7 Relationship to Other Remedies.** In accordance with Section 4.3 of the Agreement, Service Credits are in addition to, and not in substitution for, Licensee's other rights and remedies under the Agreement, including Licensee's right to terminate under Section 13.4 of the Agreement. The parties agree that Service Credits are a price adjustment reflecting the reduced value of the Platform and are not a penalty.

**6.8 Chronic Failure.** For the purposes of Section 13.4 of the Agreement, Licensor fails to meet the availability commitment in this Schedule in any calendar month in which Availability is less than the Availability Commitment in Section 2.1. Licensor's monthly reports under Section 8.1 shall identify each such month and the number of such months in the then-current rolling six (6) month period.

## 7. PERFORMANCE OBJECTIVES

**7.1 Processing Time Objectives.** Licensor shall use commercially reasonable efforts to meet the following processing time objectives for standard analytics outputs, measured from completion of the upload of a complete dataset to availability of the outputs in Licensee's account:

| Dataset Size (per flight) | Processing Time Objective |
|---|---|
| Up to 500 images | 45 minutes |
| 501 to 2,000 images | 2 hours |
| 2,001 to 5,000 images | 4 hours |
| More than 5,000 images | 8 hours |

These objectives are not Service Credit commitments, except to the extent Section 2.5 applies.

**7.2 Recovery Objectives.** Licensor shall maintain its business continuity and disaster recovery arrangements so as to achieve a recovery point objective of no more than twenty-four (24) hours and a recovery time objective of no more than eight (8) hours for the Core Functions. Any period during which a Core Function is unavailable as a result of a disaster recovery event is Downtime, unless it is Excluded Downtime under Section 3.1(g).

**7.3 Seasonal Capacity Planning.** Before March 1 of each calendar year during the Term, Licensor shall review with Licensee Licensee's expected flight volumes and data upload volumes for the coming Peak Season, and shall provision Platform processing capacity sufficient to support those volumes in accordance with this Schedule.

## 8. REPORTING AND GOVERNANCE

**8.1 Monthly Reports.** Within ten (10) Business Days after the end of each calendar month, Licensor shall provide Licensee with a written report showing, for that month:

(a) Availability, Downtime Minutes and Excluded Downtime Minutes, with a description of each Downtime and Excluded Downtime event;

(b) the number of Support Requests opened, resolved and outstanding, by Severity Level;

(c) performance against the response and resolution times in Section 5.3;

(d) performance against the processing time objectives in Section 7.1;

(e) any Service Credits due under Section 6; and

(f) the information required by Section 6.8.

**8.2 Status Page and Incident Communications.** Licensor shall maintain the Status Page and update it within fifteen (15) minutes after Licensor becomes aware of any event that makes a Core Function unavailable, and at least every sixty (60) minutes until the event is resolved. Licensor shall also notify Licensee's designated operations contact by email of any such event that lasts more than fifteen (15) minutes.

**8.3 Service Reviews.** Licensor's customer success manager and Licensee's project lead shall meet, in person or by video conference, at least once each calendar quarter to review Licensor's performance under this Schedule, open Support Requests, planned Platform updates and maintenance, and Licensee's upcoming operational needs. During Peak Season, the parties shall hold these reviews monthly if Licensee requests.

**8.4 Records.** Licensor shall keep records of its monitoring data, Support Requests and Service Credit calculations for at least twenty-four (24) months, and shall provide Licensee with reasonable supporting information from those records on request to verify any monthly report.

## 9. CHANGES TO THIS SCHEDULE

**9.1 Amendment.** This Schedule may be amended only in accordance with Section 16.7 of the Agreement.

**9.2 Contact Details.** Either party may change its operations contact, authorized support contacts or escalation contacts by written notice to the other party, without amending this Schedule.

**9.3 No Reduction.** Licensor shall not change its support channels, Support Hours, monitoring methodology or Status Page in any way that reduces the level of service provided to Licensee under this Schedule during a Subscription Term.

## 10. GENERAL

**10.1 Notices.** Formal notices under this Schedule shall be given in accordance with Section 16.1 of the Agreement. Operational communications, including maintenance notices, Status Page updates, Support Request correspondence and monthly reports, may be sent by email to the contacts designated under this Schedule.

**10.2 Governing Law and Disputes.** Section 15 of the Agreement applies to this Schedule and to any dispute arising out of or relating to it.

**10.3 Severability.** Section 16.10 of the Agreement applies to this Schedule.

**10.4 Counterparts; Electronic Signatures.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

IN WITNESS WHEREOF, the parties have caused this Schedule to be executed by their duly authorized representatives as of the Schedule Effective Date.

**VAVEIR SYSTEMS, INC.**

By: ______________________________
Name: Corinne T. Halvorsen
Title: Chief Revenue Officer
Date: March 2, 2026

**PREIPOUN AGROAERO, LLC**

By: ______________________________
Name: Desmond R. Okafor-Leith
Title: Managing Member
Date: March 2, 2026

---

## ANNEX A: SUPPORT AND ESCALATION CONTACTS

| Role | Vaveir Systems, Inc. | Preipoun AgroAero, LLC |
|---|---|---|
| Support line and support email | As notified by Licensor in writing before go-live | — |
| Named customer success manager | As notified by Licensor in writing within five (5) Business Days after the Schedule Effective Date | — |
| Operations contact | — | Project lead, as designated under the implementation plan |
| First-level escalation | Support Manager | Project lead |
| Second-level escalation | Vice President of Customer Operations | Desmond R. Okafor-Leith, Managing Member |
| Third-level escalation | Chief Technology Officer | Desmond R. Okafor-Leith, Managing Member |
| Formal notices | General Counsel, legal@vaveir.com | contracts@preipoun-agroaero.com |

## ANNEX B: WORKED EXAMPLE OF SERVICE CREDIT CALCULATION

*For illustration only.* In a 31-day calendar month during Peak Season, Total Minutes are 44,640. Assume 180 minutes of scheduled maintenance within a Scheduled Maintenance Window (Excluded Downtime) and 300 minutes of Downtime.

Availability = ((44,640 − 180 − 300) ÷ (44,640 − 180)) × 100 = (44,160 ÷ 44,460) × 100 = 99.33%.

Availability is less than 99.5% but at least 99.0%, so the base Service Credit under Section 6.1 is 5% of the Monthly Fee. Because the month falls within Peak Season, Section 6.2 increases this to 7.5%. If, in the same month, Licensor also missed the Target Resolution or Workaround Time for one Severity Level 1 Support Request, Section 6.3 adds a further 2%, for a total Service Credit of 9.5% of the Monthly Fee, which is within the limit in Section 6.4. The month also counts toward the chronic failure threshold described in Section 6.8.