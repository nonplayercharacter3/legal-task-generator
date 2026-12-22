# SERVICE LEVEL SCHEDULE

**Platform Services: Availability, Support and Service Credits**

This Service Level Schedule (this **"SLA Schedule"**) is entered into as of March 1, 2025 by and between:

**Stugev Clinical Systems, Inc.**, a Delaware corporation with its principal place of business at 410 Lancaster Pike, Suite 300, Malvern, Pennsylvania 19355 (**"Provider"**); and

**Kuband Dental Partners, LLC**, a Delaware limited liability company with its principal place of business at 1201 North Orange Street, Suite 700, Wilmington, Delaware 19801 (**"Customer"**).

Provider and Customer are each a **"Party"** and together the **"Parties."**

## RECITALS

A. Provider and Customer are parties to a Master Services Agreement dated as of March 1, 2025 (the **"MSA"**). Under the MSA, Provider supplies Platform Services and Sterilization Services to Customer and the Covered Clinics.

B. The MSA provides that Provider will make the Platform Services available in accordance with this SLA Schedule. It also provides that Provider will provide support, perform disaster recovery and apply Service Credits in accordance with this SLA Schedule.

The Parties therefore agree as follows.

---

## 1. SCOPE AND DEFINITIONS

1.1 **Scope.** This SLA Schedule forms part of the Agreement as defined in the MSA. It applies to the Platform Services provided under each Order Form. It does not apply to the Sterilization Services. Service standards, turnaround times and corrective actions for the Sterilization Services are set out in the applicable Statement of Work and the Quality Agreement.

1.2 **MSA Definitions.** Capitalized terms used but not defined in this SLA Schedule have the meanings given in the MSA. These include Agreement, Authorized Users, Business Day, Covered Clinics, Customer Data, Documentation, Early Termination Fee, Fees, Order Form, Platform Services and Security Incident.

1.3 **Additional Definitions.** In this SLA Schedule:

**"Availability Commitment"** has the meaning given in Section 2.1.

**"Core Functions"** means the following functions of the Platform Services:
(a) Authorized User log-in and authentication;
(b) patient record retrieval, viewing and entry, including clinical charting, treatment planning and clinical notes;
(c) scheduling and appointment management;
(d) retrieval, viewing and storage of radiographs, intraoral images and cone-beam CT images in the imaging archive;
(e) claims preparation, billing and payment posting; and
(f) the export tools described in the Documentation.

**"Downtime"** means any period, measured in minutes, during which one or more Core Functions are unavailable to Authorized Users at one or more Covered Clinics, as determined under Section 3. A Core Function is unavailable if it cannot be accessed or used, or if it responds so slowly that it cannot be used for its ordinary purpose. A Core Function responds that slowly if a standard transaction in it takes more than fifteen (15) seconds to complete, measured at Provider's network edge.

**"Excluded Downtime"** means Downtime that results from any of the circumstances listed in Section 9.1.

**"Incident"** means any failure, error, defect or degradation of the Platform Services, including Downtime and any failure of the Platform Services to perform materially in accordance with the Documentation.

**"Monthly Availability"** means, for each calendar month, the percentage calculated under Section 2.2.

**"Monthly Platform Fees"** means the recurring Fees for Platform Services invoiced under the applicable Order Form for the calendar month in which the relevant Downtime occurs. Monthly Platform Fees exclude one-time implementation, migration and professional-services Fees.

**"Recovery Point Objective"** or **"RPO"** means the maximum period of Customer Data loss, measured backward from the time of a Disaster, that is acceptable under Section 8.

**"Recovery Time Objective"** or **"RTO"** means the maximum period, measured from the declaration of a Disaster, within which Provider must restore the Core Functions under Section 8.

**"Disaster"** means an event that causes, or is reasonably likely to cause, the loss or prolonged unavailability of the primary hosting environment for the Platform Services.

**"Scheduled Maintenance"** means maintenance performed in accordance with Section 7.1.

**"Service Credit"** means the credit calculated under Section 4.

**"Severity Level"** means the classification of an Incident under Section 6.2.

**"Support Hours"** has the meaning given in Section 6.1.

---

## 2. AVAILABILITY COMMITMENT

2.1 **Commitment.** Provider shall make the Core Functions available to Authorized Users at each Covered Clinic with Monthly Availability of at least 99.9% in each calendar month (the **"Availability Commitment"**).

2.2 **Calculation.** Monthly Availability is calculated for each Order Form as follows:

Monthly Availability (%) = ((Total Minutes − Excluded Downtime Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Downtime Minutes)) × 100

where:
(a) **"Total Minutes"** means the total number of minutes in the calendar month;
(b) **"Excluded Downtime Minutes"** means the total number of minutes of Excluded Downtime in the calendar month; and
(c) **"Downtime Minutes"** means the total number of minutes of Downtime in the calendar month, other than Excluded Downtime.

2.3 **Partial Downtime.** If Downtime affects one or more Core Functions but not all of them, or affects some Covered Clinics but not others, each minute of that Downtime counts as a full minute of Downtime for purposes of Section 2.2.

2.4 **Rounding.** Monthly Availability is rounded to one decimal place, except that a result of 99.9% or higher is rounded to two decimal places for the purpose of determining whether the Availability Commitment has been met.

2.5 **First Month.** For the calendar month in which an Order Form's go-live date occurs, Monthly Availability is calculated from the go-live date stated in Provider's written go-live confirmation for that Order Form.

---

## 3. MONITORING, MEASUREMENT AND REPORTING

3.1 **Monitoring.** Provider shall monitor the availability and response time of each Core Function continuously. It shall use automated synthetic transactions run at intervals of not more than one (1) minute from at least two (2) monitoring locations in the United States that are independent of the primary hosting environment.

3.2 **Downtime Measurement.** Downtime begins at the earlier of:
(a) the first failed monitoring check that is confirmed by a second consecutive failed check; and
(b) the time at which an Authorized User reports the Incident to Provider's support desk, if Provider later confirms that the Incident caused Downtime.
Downtime ends when the affected Core Function is restored and has passed two (2) consecutive monitoring checks.

3.3 **Monthly Reports.** Within ten (10) Business Days after the end of each calendar month, Provider shall deliver to Customer a written service report for each Order Form. Each report shall state:
(a) the Monthly Availability for that month;
(b) each period of Downtime and Excluded Downtime, with its start time, end time, duration, affected Core Functions and affected Covered Clinics;
(c) the cause of each Severity 1 and Severity 2 Incident and the remedial action taken;
(d) the number of Incidents opened and closed by Severity Level, and Provider's performance against the response and resolution targets in Section 6;
(e) any Service Credit owed; and
(f) the Scheduled Maintenance performed during the month.

3.4 **Status Page.** Provider shall maintain a status page, accessible to Authorized Users, that shows the current availability of each Core Function and posts notices of Incidents and Scheduled Maintenance.

3.5 **Customer Review.** Customer may dispute the contents of a monthly service report by written notice to Provider within sixty (60) days after receiving it. Provider shall give Customer the underlying monitoring logs and support tickets for the disputed period within ten (10) Business Days after the notice. The Parties shall then attempt in good faith to resolve the dispute. Any dispute not resolved within thirty (30) days after the notice may be escalated under Section 17.2 of the MSA.

3.6 **Records.** Provider shall retain monitoring data, support tickets and service reports for at least three (3) years after the end of the calendar month to which they relate.

---

## 4. SERVICE CREDITS

4.1 **Entitlement.** If Monthly Availability under an Order Form falls below the Availability Commitment in any calendar month, Provider shall credit Customer the percentage of the Monthly Platform Fees for that Order Form set out in the following table:

| Monthly Availability | Service Credit (% of Monthly Platform Fees) |
|---|---|
| Below 99.9% but at least 99.5% | 5% |
| Below 99.5% but at least 99.0% | 10% |
| Below 99.0% but at least 98.0% | 20% |
| Below 98.0% but at least 97.0% | 25% |
| Below 97.0% | 30% |

4.2 **Single Event Credit.** In addition to any credit under Section 4.1, if any single period of Downtime lasts longer than four (4) consecutive hours during the hours of 7:00 a.m. to 7:00 p.m. Eastern Time on a weekday, Provider shall credit Customer five percent (5%) of the Monthly Platform Fees for that Order Form for each such period.

4.3 **Maximum Credit.** The total Service Credits for an Order Form in any calendar month shall not exceed thirty-five percent (35%) of the Monthly Platform Fees for that Order Form for that month.

4.4 **Application.** Provider shall calculate Service Credits automatically and state them in the monthly service report. Customer need not make a claim to receive them. In accordance with Section 5.7 of the MSA, Provider shall apply each Service Credit against the next invoice for Fees under the affected Order Form. If no further invoice will be issued under that Order Form, Provider shall pay the amount of any unapplied Service Credit to Customer within thirty (30) days after the expiration or termination of the Order Form.

4.5 **Nature of Credits.** Service Credits are a price adjustment that reflects the reduced value of the Platform Services. They are not a penalty.

4.6 **Support Performance Credits.** If, in any calendar month, Provider fails to meet the initial response target in Section 6.3 for more than two (2) Severity 1 Incidents, Provider shall credit Customer an additional five percent (5%) of the Monthly Platform Fees for the affected Order Form. That credit counts toward the maximum in Section 4.3.

---

## 5. CHRONIC FAILURE; TERMINATION; REMEDIES

5.1 **Remediation Plan.** If Monthly Availability under an Order Form falls below the Availability Commitment in any two (2) calendar months within a rolling period of six (6) calendar months, Provider shall, within fifteen (15) Business Days after delivering the second such monthly service report, give Customer a written remediation plan. The plan shall identify the root causes of the failures and the corrective actions Provider will take, with target completion dates. Provider shall implement the plan and report to Customer on its progress in each later monthly service report until the corrective actions are complete.

5.2 **Termination for Chronic Availability Failure.** If Monthly Availability under an Order Form is below 99.0% in each of two consecutive calendar months, Customer may terminate that Order Form by written notice to Provider, without liability for the Early Termination Fee. Customer must give that notice no later than 30 days after the last day of the second such calendar month. If Customer does not give notice within that period, Customer's right to terminate under this Section 5.2 lapses with respect to those months. Termination under this Section 5.2 takes effect on the date stated in Customer's notice, which may not be earlier than the date the notice is given or later than one hundred twenty (120) days after it.

5.3 **Effect of Termination.** If Customer terminates an Order Form under Section 5.2:
(a) the termination is a termination under Section 6.6 of the MSA;
(b) no Early Termination Fee is payable under Section 6.8 of the MSA;
(c) Provider shall refund any prepaid Fees for Platform Services relating to the period after the effective date of termination;
(d) Provider shall pay Customer any Service Credits accrued but not applied, in accordance with Section 4.4; and
(e) the data-return and transition provisions of Section 14 of the MSA apply. Provider shall not charge Customer for read-only access or transition assistance during the first ninety (90) days of the Transition Period.

5.4 **Sole Remedies.** Service Credits under Section 4 and the termination right under Section 5.2 are Customer's sole and exclusive remedies for any failure of the Platform Services to meet the Availability Commitment.

---

## 6. SUPPORT AND INCIDENT MANAGEMENT

6.1 **Support Hours.** Provider shall provide support for the Platform Services as follows (together, the **"Support Hours"**):
(a) for Severity 1 Incidents, twenty-four (24) hours a day, seven (7) days a week, including holidays; and
(b) for all other Incidents, from 7:00 a.m. to 8:00 p.m. Eastern Time on Monday through Friday, and from 8:00 a.m. to 2:00 p.m. Eastern Time on Saturday, excluding New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and Christmas Day.

6.2 **Severity Levels.** Customer shall assign an initial Severity Level to each Incident it reports, acting reasonably. Provider may propose a different Severity Level with a written explanation, and the Parties shall agree the Severity Level in good faith. Until they agree, Customer's classification applies.

| Severity Level | Description |
|---|---|
| Severity 1 (Critical) | Any Core Function is unavailable at one or more Covered Clinics; patient records or images cannot be retrieved; any actual or suspected corruption or loss of Customer Data; or any Security Incident affecting the Platform Services. |
| Severity 2 (High) | A Core Function is materially degraded, or a significant feature fails, with no reasonable workaround, materially affecting clinical or business operations at one or more Covered Clinics. |
| Severity 3 (Medium) | A feature fails or performs incorrectly, but a reasonable workaround exists, or the effect on operations is limited. |
| Severity 4 (Low) | A cosmetic defect, a documentation error, a general question or a request for enhancement. |

6.3 **Response and Resolution Targets.** Provider shall respond to and resolve Incidents within the following targets, measured from the time the Incident is reported to Provider or detected by Provider's monitoring, whichever is earlier:

| Severity Level | Initial Response | Status Updates | Workaround or Restoration | Permanent Resolution |
|---|---|---|---|---|
| Severity 1 | 15 minutes | Every 60 minutes | 4 hours | 5 Business Days |
| Severity 2 | 1 hour | Every 4 hours during Support Hours | 1 Business Day | 15 Business Days |
| Severity 3 | 4 Support Hours | Daily | 5 Business Days | Next scheduled release, not later than 90 days |
| Severity 4 | 2 Business Days | Weekly | Not applicable | At Provider's reasonable discretion |

For Severity 1 Incidents, the time periods run continuously. For all other Incidents, time periods measured in hours run only during Support Hours.

6.4 **Initial Response.** An initial response means an acknowledgment from a qualified Provider support engineer who has begun work on the Incident. An automated acknowledgment is not an initial response.

6.5 **Escalation.** If Provider does not restore or provide a workaround for a Severity 1 Incident within two (2) hours, Provider shall escalate the Incident to its Vice President of Operations. If Provider does not restore or provide a workaround within four (4) hours, Provider shall escalate it to its Chief Technology Officer. Provider shall give Customer the names and contact details of its escalation contacts and keep them current.

6.6 **Root-Cause Analysis.** Within ten (10) Business Days after resolving any Severity 1 Incident, Provider shall deliver to Customer a written root-cause analysis. The analysis shall describe the Incident, its cause, its effect on the Covered Clinics and the corrective and preventive actions taken or planned. Where a Severity 1 Incident is also a Security Incident involving PHI, Section 8 of the MSA and Section 7 of the DPA also apply.

6.7 **Support Channels.** Customer and its designated Authorized Users may report Incidents by telephone, by email or through Provider's online support portal. Severity 1 Incidents should be reported by telephone. Provider shall maintain a dedicated support telephone line for Customer and shall assign Customer a named customer success manager.

6.8 **Customer Support Contacts.** Customer shall designate up to ten (10) support contacts who are trained on the Platform Services. Customer shall use reasonable efforts to channel Incident reports through those contacts, except that any Authorized User may report a Severity 1 Incident.

---

## 7. MAINTENANCE

7.1 **Scheduled Maintenance.** Provider may perform maintenance that makes Core Functions unavailable only during the following windows:
(a) between 11:00 p.m. on a Saturday and 5:00 a.m. on the following Sunday, Eastern Time; and
(b) any other window that Customer approves in writing at least five (5) Business Days in advance.
Scheduled Maintenance shall not exceed six (6) hours in any calendar month. Provider shall give Customer at least seven (7) days' prior written notice of each Scheduled Maintenance window, stating its expected duration and the Core Functions affected.

7.2 **Emergency Maintenance.** Provider may perform emergency maintenance outside the windows in Section 7.1 only where it is reasonably necessary to address a critical security vulnerability or to prevent an imminent threat to the integrity of the Platform Services or Customer Data. Provider shall give Customer as much advance notice as is reasonably practicable and shall keep the duration and effect of the maintenance to a minimum. Emergency maintenance is Downtime unless Section 9.1(b) applies.

7.3 **Maintenance Overruns.** Any Scheduled Maintenance that exceeds the notified window, or that causes the total Scheduled Maintenance in a calendar month to exceed six (6) hours, is Downtime to the extent of the excess.

---

## 8. BACKUP, BUSINESS CONTINUITY AND DISASTER RECOVERY

8.1 **Backups.** Provider shall back up all Customer Data as follows:
(a) continuous replication of transactional data to a secondary hosting environment that is geographically separate from the primary hosting environment;
(b) full encrypted backups at least daily, retained for at least thirty-five (35) days; and
(c) monthly encrypted backups, retained for at least twelve (12) months.
All backups shall be stored only in the continental United States.

8.2 **Recovery Objectives.** In the event of a Disaster, Provider shall meet the following objectives:

| Objective | Target |
|---|---|
| Recovery Point Objective | 15 minutes |
| Recovery Time Objective (Core Functions other than the imaging archive) | 4 hours |
| Recovery Time Objective (imaging archive, including historical images) | 8 hours |

8.3 **Business Continuity and Disaster Recovery Plan.** Provider shall maintain a documented business-continuity and disaster-recovery plan for the Platform Services that is designed to meet the recovery objectives in Section 8.2. Provider shall test the plan, including a full failover to the secondary hosting environment, at least once in each calendar year. Within thirty (30) days after each test, Provider shall give Customer a written summary of the results and of any deficiencies found, together with a plan to correct them.

8.4 **Declaration and Communication.** Provider shall notify Customer within thirty (30) minutes after declaring a Disaster. It shall give Customer status updates at least every hour until the Core Functions are restored.

8.5 **Restoration Requests.** At Customer's written request, Provider shall restore specified Customer Data from backup, where the data has been deleted or corrupted. Provider shall complete the restoration within two (2) Business Days after the request. Restorations needed because of an act or omission of Provider or its subcontractors are at no charge. Other restorations are chargeable at the rates in the applicable Order Form, not to exceed four (4) restorations per calendar year at no charge.

8.6 **Offline Access.** Provider shall make available to each Covered Clinic a read-only offline schedule and patient-contact extract, refreshed at least every twelve (12) hours, for use during Downtime. It shall provide this in the manner described in the Documentation.

8.7 **Force Majeure.** In accordance with Section 17.5 of the MSA, a Force Majeure Event does not excuse Provider from performing its obligations under this Section 8.

---

## 9. EXCLUSIONS

9.1 **Excluded Downtime.** Downtime is Excluded Downtime to the extent it results from:
(a) Scheduled Maintenance performed in accordance with Section 7.1, subject to Section 7.3;
(b) emergency maintenance performed in accordance with Section 7.2 to apply a security patch that a third-party software vendor releases to address a vulnerability rated "critical," but only for the first two (2) hours of that maintenance in any calendar month;
(c) a failure of the internet connectivity, local network, workstations, imaging sensors or other equipment at a Covered Clinic that is Customer's responsibility under Section 4.4 of the MSA;
(d) an act or omission of Customer or any Authorized User in breach of the Agreement or the Documentation;
(e) suspension of the Platform Services in accordance with Section 6.7 of the MSA; or
(f) a Force Majeure Event, except to the extent that Provider's failure to comply with Section 8 caused or prolonged the Downtime.

9.2 **Provider Systems.** The following are not Excluded Downtime: failures of Provider's hosting providers, subcontractors, third-party software or network carriers engaged by Provider; failures of Provider's security controls; and Downtime caused by a Security Incident affecting the Platform Services.

9.3 **Burden.** Provider bears the burden of showing that any Downtime is Excluded Downtime. Provider shall identify each period of Excluded Downtime, and the ground on which it relies, in the relevant monthly service report.

---

## 10. GOVERNANCE AND SERVICE REVIEWS

10.1 **Monthly Operational Meetings.** The Parties' operational leads shall meet by videoconference at least monthly to review the monthly service report, open Incidents, any remediation plan under Section 5.1, and upcoming Scheduled Maintenance and releases.

10.2 **Quarterly Business Reviews.** Senior representatives of each Party shall meet at least once in each calendar quarter to review overall service performance, trends in Incidents, the product roadmap, security and compliance matters, and any changes Customer requests to the Covered Clinics or the scope of the Platform Services.

10.3 **Annual Review of Service Levels.** At Customer's request, the Parties shall review the Availability Commitment and the targets in this SLA Schedule once in each contract year, having regard to Provider's actual performance and to prevailing industry standards. No change to this SLA Schedule is effective unless it is made in accordance with Section 17.8 of the MSA.

10.4 **Continuous Improvement.** Provider shall not reduce the Availability Commitment, the Service Credit percentages, the response and resolution targets or the recovery objectives in this SLA Schedule during the term of any Order Form. If Provider offers its customers generally a higher standard of service for the Platform Services than is stated in this SLA Schedule, at no additional charge, Provider shall also make that standard available to Customer.

---

## 11. GENERAL

11.1 **Relationship to the MSA.** Except as expressly stated in this SLA Schedule, the MSA governs this SLA Schedule. This SLA Schedule applies to each Order Form for Platform Services, whether executed before or after the date of this SLA Schedule.

11.2 **Notices.** Notices under Sections 3.5 and 5.2 shall be given in accordance with Section 17.4 of the MSA. Operational communications under Sections 6, 7 and 8, including Incident reports, status updates and maintenance notices, may be given by email, telephone, the online support portal or the status page to the contacts each Party designates for the purpose.

11.3 **Amendment.** This SLA Schedule may be amended only in accordance with Section 17.8 of the MSA.

11.4 **Governing Law and Disputes.** This SLA Schedule is governed by the laws of the State of Delaware, and Sections 17.1 through 17.3 of the MSA apply to any dispute arising out of or relating to it.

11.5 **Counterparts.** This SLA Schedule may be executed in counterparts and by electronic signature in accordance with Section 17.16 of the MSA.

---

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the date first written above.

**STUGEV CLINICAL SYSTEMS, INC.**

By: ______________________________
Name: Corinne A. Whitlatch
Title: Chief Executive Officer
Date: March 1, 2025

**KUBAND DENTAL PARTNERS, LLC**

By: ______________________________
Name: Dev R. Okonkwo-Hale
Title: Chief Executive Officer
Date: March 1, 2025