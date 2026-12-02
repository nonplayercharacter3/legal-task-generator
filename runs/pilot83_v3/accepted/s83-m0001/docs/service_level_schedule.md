# SERVICE LEVEL SCHEDULE

**ZisinRoute Fleet Voyage-Optimization Platform**

This Service Level Schedule (this "**Schedule**") is entered into as of 1 September 2025 by and between:

**ZISIN MARITIME SYSTEMS, INC.**, a Delaware corporation with its principal place of business at 1200 Smith Street, Suite 2400, Houston, Texas 77002 ("**Licensor**"); and

**TRAIPOL BULK CARRIERS CORP.**, a Marshall Islands corporation with its fleet operations centre at 140 Broadway, 22nd Floor, New York, New York 10005 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## RECITALS

A. The Parties have entered into a Software License Agreement dated as of 1 September 2025 (the "**Agreement**"). Under the Agreement, Licensor licenses the ZisinRoute fleet voyage-optimization platform to Licensee and provides related hosting, implementation, training, support and maintenance services.

B. Sections 3.4, 5.1, 5.2, 5.3 and 11.4 of the Agreement refer to this Schedule for the service levels, incident severity classifications, response and resolution times, service credits, reporting obligations and the right of Licensee to terminate for Chronic Service Failure.

C. The Parties have also entered into a Data and Software Quality Agreement dated as of 1 September 2025 (the "**Quality Agreement**"). It governs data quality, model calibration, release management, change control, and information security and data protection.

The Parties therefore agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Agreement Definitions.** Capitalised terms used but not defined in this Schedule have the meanings given to them in the Agreement.

**1.2 Additional Definitions.** In this Schedule:

"**Availability**" means, for a Reporting Period, the percentage calculated under Section 3.2.

"**Chronic Service Failure**" has the meaning given in Section 5.2(a).

"**Core Services**" means:

(a) the shore-side web interface;

(b) the application programming interfaces used for Licensee's noon-reporting and fleet-management integrations;

(c) the delivery of Routing Outputs from the Hosting Environment to the onboard client application of each Covered Vessel; and

(d) the third-party data feeds described in Section 3.6 of the Agreement, as used by the Licensed Modules.

"**Downtime**" means any period during which any Core Service is unavailable to Licensee or to one or more Covered Vessels, or is so degraded that it cannot be used for its intended purpose, other than during Excluded Time.

"**Emergency Maintenance**" means maintenance that is not Scheduled Maintenance and that Licensor reasonably considers necessary to correct a Severity 1 Incident or to address an imminent security threat.

"**Excluded Time**" means the periods described in Section 9.1.

"**Incident**" means any Error, failure, interruption or degradation affecting the Licensed Software or the Services, whether reported by Licensee or detected by Licensor.

"**Monthly Service Report**" means the report that Licensor delivers to Licensee for each Reporting Period under Section 7.

"**Reporting Period**" means each period beginning on the twenty-first (21st) day of a calendar month and ending at the end of the twentieth (20th) day of the following calendar month. The first Reporting Period begins on the Effective Date and ends at the end of 20 October 2025.

"**Resolution**" means that the Incident has been corrected by a permanent fix, or by a Workaround accepted by Licensee under Section 4.5, and that the affected functionality has been restored. "**Resolved**" has a corresponding meaning.

"**Response**" means that a qualified member of Licensor's support personnel has acknowledged the Incident to Licensee, assigned a ticket number, confirmed the Severity Level and begun work on the Incident.

"**Scheduled Maintenance**" means maintenance carried out within a Maintenance Window in accordance with Section 6.

"**Service Credit**" means a credit calculated in accordance with Section 5.1 and Annex 2.

"**Service Desk**" means the support function described in Section 2.

"**Severity Level**" means the classification of an Incident under Section 4.1. "**Severity 1 Incident**", "**Severity 2 Incident**", "**Severity 3 Incident**" and "**Severity 4 Incident**" mean Incidents classified at the relevant Severity Level.

"**Workaround**" means a temporary measure that restores the affected functionality without material loss of accuracy, performance or usability, pending a permanent fix.

**1.3 Interpretation.** Section 1.2 of the Agreement applies to this Schedule as if references to "this Agreement" were references to this Schedule. All times in this Schedule are stated in Coordinated Universal Time (UTC), unless otherwise stated.

## 2. SERVICE DESK AND SUPPORT

**2.1 Availability of the Service Desk.** Licensor shall operate the Service Desk twenty-four (24) hours a day, seven (7) days a week, including public holidays. The Service Desk shall be staffed by English-speaking support personnel trained in the Licensed Software and familiar with the operation of ocean-going vessels.

**2.2 Channels.** Licensee, its Authorized Users and the masters and officers of the Covered Vessels may report Incidents to the Service Desk:

(a) by telephone, on the dedicated numbers set out in Annex 3;

(b) by email to the Service Desk address set out in Annex 3; or

(c) through the support portal accessible from the shore-side web interface and the onboard client application.

Severity 1 Incidents and Severity 2 Incidents shall be reported by telephone and confirmed through the support portal or by email.

**2.3 Licensor Detection.** Licensor shall continuously monitor the Core Services. Where Licensor detects an Incident before Licensee reports it, Licensor shall open a ticket, classify the Incident and notify Licensee's fleet operations centre in accordance with Section 4.4.

**2.4 Support Scope.** The Service Desk shall provide:

(a) Incident logging, classification, diagnosis and Resolution;

(b) assistance to Authorized Users and to masters and officers on the use of the Licensed Software;

(c) assistance with the onboard client application, including reinstallation and credential issues; and

(d) liaison with Licensor's development, hosting, data-feed and quality personnel as required to Resolve Incidents.

**2.5 Escalation.** If an Incident is not Resolved within the applicable resolution time, the Service Desk shall escalate it in accordance with the escalation path in Annex 3. Licensee may at any time escalate an Incident to the next level in that path by notice to the relevant contact.

## 3. AVAILABILITY

**3.1 Availability Target.** Licensor shall ensure that each Core Service achieves Availability of at least 99.5% in each Reporting Period.

**3.2 Calculation.** Availability for each Core Service for a Reporting Period is calculated as follows:

Availability (%) = ((Total Minutes − Excluded Time − Downtime) ÷ (Total Minutes − Excluded Time)) × 100

where "**Total Minutes**" means the total number of minutes in the Reporting Period.

**3.3 Partial Unavailability.** Where Downtime affects some but not all Covered Vessels, or some but not all Licensed Modules, Licensor shall count that Downtime in full for the purposes of Section 3.2 if it affects:

(a) more than twenty percent (20%) of the Covered Vessels then on passage; or

(b) any Licensed Module for all Covered Vessels.

Otherwise, Licensor shall count the Downtime pro rata to the proportion of Covered Vessels affected.

**3.4 Measurement.** Licensor shall measure Availability using automated monitoring tools that test each Core Service at intervals of not more than five (5) minutes. Licensor shall retain the monitoring records for at least twelve (12) months and shall make them available to Licensee on request. Where Licensee's own records show Downtime that Licensor's monitoring did not detect, the Parties shall reconcile the records in good faith.

**3.5 Onboard Client Application.** The onboard client application shall continue to display the most recent Routing Outputs received, with a clear indication of the time of last update, during any interruption in communication between a Covered Vessel and the Hosting Environment. An interruption caused solely by the unavailability of the Vessel's own satellite communications is Excluded Time under Section 9.1(c).

## 4. INCIDENT MANAGEMENT

**4.1 Severity Levels.** Each Incident shall be classified at one of the following Severity Levels:

(a) **Severity 1 (Critical).** An Incident that:

(i) makes any Core Service unavailable to Licensee or to all or substantially all Covered Vessels;

(ii) causes, or is reasonably likely to cause, Routing Outputs that are materially inaccurate to be delivered to one or more Covered Vessels on passage, including where weather or sea-state data used by the ZisinRoute Weather Routing module is not refreshed in accordance with Part 1 of Schedule A to the Agreement and no warning is displayed;

(iii) causes the loss or corruption of Vessel Data or of a vessel performance profile for one or more Covered Vessels; or

(iv) is a Security Incident.

(b) **Severity 2 (High).** An Incident that materially impairs the use of any Licensed Module, or makes any Core Service unavailable to some but not substantially all Covered Vessels, but does not meet the description of a Severity 1 Incident.

(c) **Severity 3 (Medium).** An Incident that impairs non-critical functionality of the Licensed Software, or for which a Workaround is available, without material effect on the Routing Outputs.

(d) **Severity 4 (Low).** A minor Error, cosmetic defect, documentation error or request for information that does not affect the operation of the Licensed Software.

**4.2 Classification.** The person reporting an Incident shall propose a Severity Level. The Service Desk shall confirm the Severity Level at Response. If the Parties disagree on the Severity Level, the Incident shall be treated at the higher Severity Level proposed until the disagreement is resolved under Section 8.3. Licensor shall not downgrade an Incident while its effect on any Covered Vessel on passage remains unresolved.

**4.3 Response and Resolution Times.** Licensor shall achieve Response and Resolution within the times set out in Annex 1. Times run from the earlier of the report of the Incident to the Service Desk and its detection by Licensor. For Severity 1 Incidents and Severity 2 Incidents, times run continuously. For Severity 3 Incidents and Severity 4 Incidents, times run during Business Days only.

**4.4 Communication during Incidents.** For each Severity 1 Incident, Licensor shall:

(a) notify Licensee's fleet operations centre by telephone and in writing promptly after detection, identifying the affected Core Services, Licensed Modules and Covered Vessels;

(b) provide written status updates at least every hour until Resolution;

(c) where Routing Outputs delivered to a Covered Vessel on passage may have been affected, identify those outputs and advise whether they should be disregarded; and

(d) assign a named incident manager with authority to deploy Licensor's development, hosting and data-feed personnel as required.

For each Severity 2 Incident, Licensor shall provide written status updates at least every four (4) hours until Resolution.

**4.5 Workarounds.** Licensor may Resolve an Incident by a Workaround only if Licensee accepts the Workaround, acting reasonably. Where an Incident is Resolved by a Workaround, Licensor shall continue to work on a permanent fix and shall deploy it within thirty (30) days after the Workaround, or within such other period as the Parties agree in writing. The Incident shall be reported as open in the Monthly Service Report until the permanent fix is deployed.

**4.6 Root-Cause Analysis.** Within ten (10) Business Days after Resolution of each Severity 1 Incident, Licensor shall deliver to Licensee a written root-cause analysis. The root-cause analysis shall describe the Incident, its timeline, its effect on the Covered Vessels, its root cause and the corrective and preventive actions taken or proposed. Where the Incident is also a Quality Incident, the root-cause analysis may be combined with the CAPA prepared under Section 10.4 of the Quality Agreement.

**4.7 Licensee Cooperation.** Licensee shall provide such information and access as Licensor reasonably requires to diagnose and Resolve an Incident. Where Licensee does not provide information or access reasonably requested by Licensor, the time taken for Licensee to provide it shall not count towards the Resolution time.

## 5. SERVICE CREDITS AND TERMINATION RIGHTS

**5.1 Service Credits.**

(a) If Licensor fails to meet the Availability target in Section 3.1, or the Response or Resolution times in Annex 1, in any Reporting Period, Licensee shall be entitled to the Service Credits set out in Annex 2.

(b) Service Credits are calculated as a percentage of the monthly fee, being one-twelfth (1/12) of the Annual License Fee then in effect.

(c) The total Service Credits for any Reporting Period shall not exceed fifteen percent (15%) of the monthly fee.

(d) Licensor shall calculate the Service Credits accrued in each Reporting Period and show them in the Monthly Service Report. Service Credits shall be applied in accordance with Section 5.3 of the Agreement.

(e) Service Credits are a price adjustment reflecting the reduced value of the Services. As provided in Section 10.4 of the Agreement, Service Credits are not Licensee's exclusive remedy for a failure to meet the service levels.

**5.2 Chronic Service Failure.**

(a) A "**Chronic Service Failure**" occurs if three (3) or more Severity 1 Incidents occur in any rolling six (6) month period. For this purpose, a Severity 1 Incident occurs on the date on which it is first reported to the Service Desk or detected by Licensor, as recorded in the Monthly Service Report.

(b) Licensee may terminate the Agreement for Chronic Service Failure under Section 11.4 of the Agreement by written notice to Licensor given in accordance with Section 16.1 of the Agreement. The notice shall identify the Severity 1 Incidents on which Licensee relies.

(c) Licensee shall give the notice within forty-five (45) days after the date of the Monthly Service Report that records the third Severity 1 Incident in the relevant rolling six (6) month period (the "**triggering Monthly Service Report**"). If Licensee does not give notice by the end of the period of 45 days after the date of the triggering Monthly Service Report, Licensee's right to terminate under this Section 5.2 lapses in respect of that Chronic Service Failure.

(d) Termination under this Section 5.2 takes effect in accordance with Section 11.4 of the Agreement. Sections 11.6 and 11.7 of the Agreement apply on that termination.

**5.3 Persistent Service Level Failure.** If Licensor fails to meet the Availability target in Section 3.1 for any Core Service in three (3) consecutive Reporting Periods, Licensor shall, within ten (10) Business Days after delivery of the third Monthly Service Report, deliver to Licensee a written service improvement plan. The plan shall identify the causes of the failures and the measures Licensor will take to meet the Availability target. The Senior Account Manager, or before his or her appointment the Licensor account lead identified in Annex 3, shall present the plan at a meeting with Licensee within five (5) Business Days after its delivery.

**5.4 Other Rights.** The rights in this Section 5 are in addition to Licensee's rights under Section 11.3 of the Agreement.

## 6. MAINTENANCE

**6.1 Maintenance Windows.** Licensor may carry out Scheduled Maintenance of the Hosting Environment and deploy Releases (as defined in the Quality Agreement) to the production environment only within the following windows (each a "**Maintenance Window**"):

(a) a weekly window of up to four (4) hours, beginning at 02:00 UTC on Sunday; and

(b) one additional monthly window of up to six (6) hours, on a date notified to Licensee at least ten (10) Business Days in advance.

**6.2 Notice.** Licensor shall notify Licensee at least five (5) Business Days before any Scheduled Maintenance that is expected to make any Core Service unavailable. The notice shall state the expected duration and the Core Services affected.

**6.3 Conduct of Maintenance.** Licensor shall carry out Scheduled Maintenance in a manner that minimises disruption to the Covered Vessels. During Scheduled Maintenance, the onboard client application shall continue to operate in accordance with Section 3.5. Licensor shall not carry out Scheduled Maintenance that interrupts the delivery of weather routing updates for more than six (6) hours in total.

**6.4 Overruns.** Any period by which Scheduled Maintenance exceeds the Maintenance Window, or the duration stated in the notice under Section 6.2, is Downtime.

**6.5 Emergency Maintenance.** Licensor may carry out Emergency Maintenance outside a Maintenance Window. Licensor shall give Licensee as much notice as is reasonably practicable, and shall notify Licensee within one (1) Business Day after completion, in accordance with Section 8.4 of the Quality Agreement. Emergency Maintenance is Downtime, except to the extent it is required by reason of an event described in Section 9.1(c) to (f).

**6.6 Onboard Updates.** Updates to the onboard client application shall be deployed in accordance with Section 7.4 of the Quality Agreement. The deferral of an onboard update by the master is not an Incident and does not give rise to Downtime.

## 7. MONTHLY SERVICE REPORT

**7.1 Delivery.** Within five (5) Business Days after the end of each Reporting Period, Licensor shall deliver to Licensee a Monthly Service Report for that Reporting Period. Each Monthly Service Report shall be dated with its date of delivery.

**7.2 Content.** Each Monthly Service Report shall include at least:

(a) the Availability of each Core Service for the Reporting Period, with supporting monitoring data;

(b) a list of all Incidents opened, Resolved and remaining open during the Reporting Period, showing for each its Severity Level, the Covered Vessels and Licensed Modules affected, and the Response and Resolution times achieved against Annex 1;

(c) a log of all Severity 1 Incidents that have occurred in the rolling six (6) month period ending on the last day of the Reporting Period, showing the date on which each occurred under Section 5.2(a);

(d) the Scheduled Maintenance and Emergency Maintenance carried out during the Reporting Period, with its duration;

(e) the Service Credits accrued for the Reporting Period, the Service Credits applied to date, and the Service Credits remaining unapplied;

(f) the status of root-cause analyses under Section 4.6 and of any service improvement plan under Section 5.3;

(g) the monthly quality data required by Section 11.1 of the Quality Agreement, unless delivered separately with the Monthly Service Report; and

(h) Service Desk statistics, including the number of contacts received by channel, average time to Response, and the number of Incidents escalated under Section 2.5.

**7.3 Fleet Count Statements.** Licensor may include in, or deliver together with, a Monthly Service Report any Fleet Count statement required under the side letter on fleet expansion pricing dated 3 November 2025.

**7.4 Format and Delivery.** Licensor shall deliver each Monthly Service Report in electronic form by email to the Licensee contacts designated in Annex 3, and shall make it available through the shore-side web interface. On request, Licensor shall provide the underlying data in a machine-readable format.

**7.5 Queries.** Licensee may raise queries on a Monthly Service Report within fifteen (15) Business Days after its delivery. Licensor shall respond in writing within ten (10) Business Days. Where the Parties agree that a Monthly Service Report contains an error, Licensor shall issue a corrected report, and any adjustment to Service Credits shall be reflected in the next Monthly Service Report.

## 8. SERVICE REVIEWS AND GOVERNANCE

**8.1 Monthly Service Review.** Licensor's service delivery manager and Licensee's Fleet Performance Manager, or their nominees, shall meet by video conference within ten (10) Business Days after delivery of each Monthly Service Report. The meeting shall review the Monthly Service Report, open Incidents, upcoming Maintenance Windows and any operational concerns raised by either Party.

**8.2 Quarterly Review.** Service performance shall be a standing item at the Quarterly Quality Review held under Section 11.2 of the Quality Agreement.

**8.3 Disputes on Classification and Measurement.** Any disagreement on the Severity Level of an Incident, the measurement of Availability or the calculation of Service Credits shall first be discussed at the next monthly service review. If it is not resolved within ten (10) Business Days after that review, either Party may refer it to escalation under Section 15.3 of the Agreement.

**8.4 Continuous Improvement.** Licensor shall review the service levels in this Schedule with Licensee at least once in each Contract Year. Any changes shall take effect only in accordance with Section 10.2.

## 9. EXCLUSIONS

**9.1 Excluded Time.** The following periods are Excluded Time and do not count as Downtime:

(a) Scheduled Maintenance carried out within a Maintenance Window in accordance with Section 6;

(b) any period during which Licensor has suspended access in accordance with Section 11.5 of the Agreement;

(c) unavailability caused solely by the failure of a Covered Vessel's satellite communications equipment or airtime service, or of Licensee's own networks, equipment or Identity Provider, not supplied or managed by Licensor;

(d) unavailability caused by a Force Majeure Event, as defined in Section 16.2 of the Agreement, subject to the limitations in that Section;

(e) unavailability caused by any modification of the Licensed Software by Licensee, or by use of the Licensed Software other than in accordance with the Agreement and the Documentation; and

(f) unavailability caused by Licensee's failure to implement an onboard update for more than thirty (30) days after the Vessel's next port call following its release, where Licensor has notified Licensee that the update is required to maintain the Core Services.

**9.2 Third-Party Data Feeds.** The failure of a third-party data-feed provider is not Excluded Time. Licensor is responsible for its data-feed providers in accordance with Section 3.6 of the Agreement.

**9.3 Burden.** Licensor shall identify in the Monthly Service Report each period it treats as Excluded Time, and the basis for doing so.

## 10. GENERAL

**10.1 Term.** This Schedule takes effect on the date stated at its head and continues for the Term of the Agreement, including any period of continued provision under Section 11.7 of the Agreement.

**10.2 Amendment.** This Schedule may be amended only by a written instrument that expressly refers to this Schedule and is signed by an authorised representative of each Party.

**10.3 Notices.** Notices under this Schedule shall be given in accordance with Section 16.1 of the Agreement. Routine operational communications, including Incident reports, status updates and Monthly Service Reports, may be given by email to the contacts set out in Annex 3, without a confirmation copy by courier.

**10.4 Governing Law and Jurisdiction.** This Schedule, and any dispute or claim arising out of or in connection with it, is governed by and shall be construed in accordance with the laws of the State of New York. Sections 15.2 through 15.5 of the Agreement apply to this Schedule as if set out in full, with references to "this Agreement" read as references to this Schedule.

**10.5 Waiver and Severability.** Sections 16.7 (Waiver) and 16.8 (Severability) of the Agreement apply to this Schedule.

**10.6 Counterparts and Electronic Signature.** This Schedule may be executed in counterparts. Signatures delivered by email in PDF format or by a recognised electronic signature platform are as effective as original signatures.

IN WITNESS WHEREOF, the Parties have caused this Schedule to be executed by their duly authorised representatives as of the date stated at its head.

**ZISIN MARITIME SYSTEMS, INC.**

By: ______________________________
Name:
Title:
Date:

**TRAIPOL BULK CARRIERS CORP.**

By: ______________________________
Name:
Title:
Date:

---

## ANNEX 1: RESPONSE AND RESOLUTION TIMES

| Severity Level | Response time | Status updates | Resolution time | Time basis |
|---|---|---|---|---|
| Severity 1 (Critical) | 15 minutes | Every hour | 4 hours | Continuous (24 × 7) |
| Severity 2 (High) | 1 hour | Every 4 hours | 12 hours | Continuous (24 × 7) |
| Severity 3 (Medium) | 4 Business Hours | Daily | 5 Business Days | Business Days |
| Severity 4 (Low) | 1 Business Day | On Resolution | Next scheduled Update, and in any event within 90 days | Business Days |

In this Annex, "**Business Hours**" means 08:00 to 18:00 New York time on a Business Day.

Where a Severity 1 Incident is Resolved by a Workaround within the Resolution time, the Resolution time is met, subject to Section 4.5. Where a Severity 1 Incident affects Routing Outputs delivered to a Covered Vessel on passage, Licensor shall in addition notify the fleet operations centre within fifteen (15) minutes after detection, whether or not the Incident has been reported by Licensee.

## ANNEX 2: SERVICE CREDITS

### Part 1: Availability

| Availability of any Core Service in the Reporting Period | Service Credit (percentage of monthly fee) |
|---|---|
| 99.5% or higher | None |
| 99.0% to less than 99.5% | 3% |
| 98.0% to less than 99.0% | 6% |
| 97.0% to less than 98.0% | 9% |
| Less than 97.0% | 12% |

Where more than one Core Service falls below the Availability target in the same Reporting Period, the Service Credit is calculated by reference to the Core Service with the lowest Availability.

### Part 2: Resolution Times

| Failure | Service Credit (percentage of monthly fee) |
|---|---|
| Each Severity 1 Incident not Resolved within the Resolution time | 2%, plus a further 1% for each additional 4 hours or part of 4 hours until Resolution |
| Each Severity 2 Incident not Resolved within the Resolution time | 1% |
| Failure to meet the Response time for a Severity 1 Incident | 1% |

### Part 3: Reporting

| Failure | Service Credit (percentage of monthly fee) |
|---|---|
| Monthly Service Report not delivered within the time in Section 7.1 | 1% for each Business Day of delay, up to 3% |
| Root-cause analysis for a Severity 1 Incident not delivered within the time in Section 4.6 | 1% |

### Part 4: Application

Service Credits under Parts 1, 2 and 3 are cumulative, subject to the limit in Section 5.1(c). Service Credits are shown in the Monthly Service Report for the Reporting Period in which the failure occurs. A Severity 1 Incident that spans two Reporting Periods is credited in the Reporting Period in which it is Resolved.

## ANNEX 3: CONTACTS AND ESCALATION

### Part 1: Service Desk

| Channel | Details |
|---|---|
| Telephone (Americas) | Dedicated toll-free number notified by Licensor on the Effective Date |
| Telephone (Europe and Asia) | Dedicated international number notified by Licensor on the Effective Date |
| Email | support@zisinmaritime.com |
| Support portal | Accessible from the shore-side web interface and the onboard client application |

### Part 2: Licensee Contacts

| Purpose | Role | Contact |
|---|---|---|
| Incident notifications and status updates | Fleet operations centre (24 × 7 duty desk) | Contact details notified by Licensee on the Effective Date |
| Monthly Service Reports and monthly service reviews | Fleet Performance Manager | fleetperformance@traipolbulk.com |
| Security Incidents | Head of IT and Cyber Security | itsecurity@traipolbulk.com |

### Part 3: Escalation Path

| Level | Licensor | Timing for Severity 1 Incidents | Timing for Severity 2 Incidents |
|---|---|---|---|
| 1 | Service Desk shift lead | On Response | On Response |
| 2 | Service delivery manager | If not Resolved within 2 hours | If not Resolved within 8 hours |
| 3 | Vice President, Customer Operations (and, until the appointment of a Senior Account Manager, the Licensor account lead) | If not Resolved within 4 hours | If not Resolved within 12 hours |
| 4 | Chief Technology Officer | If not Resolved within 8 hours | If not Resolved within 24 hours |

Each Party shall notify the other of the names of the individuals holding the roles in this Annex within five (5) Business Days after the date of this Schedule, and of any change promptly afterwards.