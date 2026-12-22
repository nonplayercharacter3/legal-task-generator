# EXHIBIT B

# SERVICE LEVEL SCHEDULE

**FoguvTrace Platform**

This Service Level Schedule (this **"Schedule"**) forms part of the Software License Agreement dated as of July 1, 2024 (the **"Agreement"**) between **Foguv Systems, LLC** (**"Licensor"**) and **Mekeis Organic Dairy Cooperative, Inc.** (**"Customer"**). It is the Service Level Schedule referred to in the Agreement and is attached to the Agreement as Exhibit B.

## 1. DEFINITIONS AND SCOPE

**1.1 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. In this Schedule:

**"Availability"** means, for any calendar month, the percentage of Scheduled Operating Minutes in that month during which the Platform is Available, calculated in accordance with Section 2.2.

**"Availability Commitment"** has the meaning given in Section 2.1.

**"Available"** means that Authorized Users can log in to the Platform through the web interface and the mobile applications, and that the core functions of the milk-collection routing, herd-health monitoring and organic-certification traceability modules described in Exhibit A to the Agreement respond and operate materially in accordance with the Documentation.

**"Chronic Failure"** has the meaning given in Section 5.1.

**"Downtime"** means any period, measured in minutes, during which the Platform is not Available, other than Excluded Downtime.

**"Excluded Downtime"** has the meaning given in Section 2.3.

**"Incident"** means any failure of the Platform or the Milk Route Integration to operate materially in accordance with the Documentation and Exhibit A to the Agreement, or any interruption or degradation of the Services.

**"Integration Latency"** has the meaning given in Section 6.1.

**"Monthly Fee"** means one-twelfth (1/12) of the Annual License Fee in effect for the applicable twelve-month period of the Term.

**"Resolution"** means that Licensor has corrected the Incident and restored the affected functionality to normal operation, as confirmed by Customer, acting reasonably.

**"Response"** means acknowledgement of an Incident by a qualified Licensor support engineer, by telephone or by an update to the support ticket, that includes an initial assessment and assignment of a severity level.

**"Scheduled Maintenance"** has the meaning given in Section 2.4.

**"Scheduled Operating Minutes"** means the total number of minutes in a calendar month, less minutes of Excluded Downtime.

**"Service Credit"** means the credit calculated in accordance with Section 4.

**"Severity Level"** means the classification of an Incident under Section 3.3.

**"Workaround"** means a temporary measure, procedure or fix that restores the affected functionality to a level that allows Customer to continue its operations without material impairment, pending Resolution.

**1.2 Scope.** This Schedule sets out the service levels that apply to the Platform and the Support Services, the Service Credits and the related remedies available to Customer, and Licensor's reporting, monitoring, business continuity and disaster recovery obligations. It applies throughout the Term, including any transition period under Section 12.7 of the Agreement.

**1.3 Measurement Start.** The Availability Commitment and the Service Credit regime apply from the date of go-live under milestone M5 of Exhibit A to the Agreement. Before go-live, Licensor shall use commercially reasonable efforts to keep the production and test environments of the Platform available for implementation activities.

## 2. AVAILABILITY

**2.1 Availability Commitment.** Licensor shall ensure that the Platform achieves Availability of at least 99.5% in each calendar month during the Term (the **"Availability Commitment"**).

**2.2 Calculation.** Availability for each calendar month shall be calculated as follows:

> Availability (%) = ((Scheduled Operating Minutes − Downtime) ÷ Scheduled Operating Minutes) × 100

Availability shall be rounded to two decimal places. Downtime begins at the earlier of (a) the time Licensor's monitoring systems first detect that the Platform is not Available, and (b) the time Customer reports the Incident to Licensor in accordance with Section 3.2, and it ends upon restoration of Availability. If only part of the Platform is unavailable, so that one or more of the core modules described in Exhibit A to the Agreement cannot be used while other modules remain usable, each minute of that partial unavailability counts as one minute of Downtime.

**2.3 Excluded Downtime.** The following periods are **"Excluded Downtime"** and are not counted as Downtime:

(a) Scheduled Maintenance carried out in accordance with Section 2.4;

(b) unavailability caused by a Force Majeure Event under Section 16.3 of the Agreement, except to the extent the unavailability would have been avoided or reduced had Licensor implemented and maintained the business continuity and disaster recovery measures required by Section 7;

(c) unavailability caused by Customer's or its Authorized Users' breach of Section 2.4 of the Agreement;

(d) unavailability caused by failure of Customer's own internet connectivity, end-user devices, tanker telematics devices or on-farm equipment that Customer is responsible for under Section 4.2 of the Agreement; and

(e) suspension of access by Licensor in accordance with Section 5.6 of the Agreement.

Failures of Licensor's hosting providers, subprocessors, subcontractors or third-party software or infrastructure suppliers are not Excluded Downtime.

**2.4 Scheduled Maintenance.** Licensor may carry out planned maintenance on the Platform (**"Scheduled Maintenance"**) only:

(a) between 11:00 p.m. and 3:00 a.m. Eastern Time on a Tuesday or Wednesday;

(b) for no more than eight (8) hours in total in any calendar month; and

(c) on at least five (5) Business Days' prior written notice to Customer's designated support contacts, describing the expected duration and the functions affected.

Licensor shall not schedule maintenance during the periods Customer notifies to Licensor as peak collection periods, which shall not exceed ten (10) days in any calendar quarter. Emergency maintenance needed to address a critical security vulnerability may be carried out on shorter notice, but any resulting unavailability counts as Downtime.

**2.5 Mobile Offline Functionality.** Licensor shall maintain the offline-capture functionality of the driver mobile application described in the Documentation, so that drivers can continue to record pickup volumes, temperatures and collection stops while the Platform is not Available and synchronize those records once Availability is restored. The availability of offline capture does not affect the calculation of Downtime.

## 3. SUPPORT SERVICES

**3.1 Support Hours.** Licensor shall provide Support Services as follows:

(a) for Severity Level 1 and Severity Level 2 Incidents, twenty-four (24) hours a day, seven (7) days a week, including holidays; and

(b) for Severity Level 3 and Severity Level 4 Incidents, between 6:00 a.m. and 8:00 p.m. Eastern Time on Business Days.

**3.2 Reporting Incidents.** Customer may report Incidents through Licensor's online support portal, by email to Licensor's designated support address, or, for Severity Level 1 and Severity Level 2 Incidents, by telephone to Licensor's dedicated support line. Licensor shall provide Customer with the current portal address, support email address and telephone number, and shall notify Customer in writing at least thirty (30) days before changing any of them. Licensor shall also open a ticket for any Incident detected by its own monitoring systems and notify Customer promptly.

**3.3 Severity Levels.** Licensor shall assign each Incident a Severity Level in accordance with the following definitions, acting reasonably and taking account of Customer's assessment of business impact:

| Severity Level | Description |
|---|---|
| **Severity Level 1 (Critical)** | The Platform is not Available; or the milk-collection routing module, the driver mobile application or the Milk Route Integration has failed so that Customer cannot dispatch, route or reconcile milk collections; or there is a confirmed or reasonably suspected security breach affecting Customer Data or Integration Data. |
| **Severity Level 2 (High)** | A core function of any module is materially impaired with no Workaround, or the Integration Latency standard in Section 6.1 is not met for more than one (1) hour, or the organic-certification traceability module cannot produce audit trail reports or certification packages. |
| **Severity Level 3 (Medium)** | A function of the Platform is impaired but a Workaround is available, or a non-core function is unavailable, with limited impact on Customer's operations. |
| **Severity Level 4 (Low)** | A cosmetic defect, a Documentation error, a general question about use of the Platform, or a request for an enhancement. |

Customer may request that Licensor reclassify an Incident, and Licensor shall not unreasonably refuse that request.

**3.4 Response and Resolution Times.** Licensor shall meet the following targets, measured from the time the Incident is reported to or detected by Licensor:

| Severity Level | Response | Workaround | Resolution | Status Updates |
|---|---|---|---|---|
| Severity Level 1 | 30 minutes | 4 hours | 24 hours | Every 60 minutes |
| Severity Level 2 | 1 hour | 8 hours | 3 Business Days | Every 4 hours |
| Severity Level 3 | 4 business hours | 3 Business Days | 15 Business Days | Every 2 Business Days |
| Severity Level 4 | 2 Business Days | Not applicable | Next scheduled release or as agreed | As agreed |

For a Severity Level 1 Incident, Licensor shall work continuously, using appropriately skilled personnel, until a Workaround has been implemented and thereafter until Resolution.

**3.5 Escalation.** If Licensor does not meet a Workaround or Resolution target for a Severity Level 1 or Severity Level 2 Incident, Customer may escalate the Incident to Licensor's customer success manager designated under Section 3.7 of the Agreement and, if the Incident remains unresolved for a further four (4) hours (Severity Level 1) or one (1) Business Day (Severity Level 2), to Licensor's Vice President of Customer Operations. Licensor shall provide Customer with current escalation contact details.

**3.6 Root Cause Analysis.** Within five (5) Business Days after Resolution of any Severity Level 1 Incident, and upon Customer's request for any Severity Level 2 Incident, Licensor shall deliver to Customer a written root cause analysis describing the Incident, its cause, its duration, the data or functions affected, the remediation steps taken, and the measures Licensor will implement to prevent recurrence, together with a timetable for implementing those measures.

**3.7 Support Personnel.** Licensor shall ensure that Support Services are delivered by personnel trained on the Platform and the Milk Route Integration and conversant in English. Licensor shall provide Customer's designated administrators with access to the support portal, the knowledge base and the status page described in Section 8.3.

## 4. SERVICE CREDITS

**4.1 Availability Credits.** If Availability in any calendar month falls below the Availability Commitment, Licensor shall credit Customer the following percentage of the Monthly Fee for that month:

| Availability in the calendar month | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.5% but at least 99.0% | 5% |
| Less than 99.0% but at least 98.0% | 10% |
| Less than 98.0% but at least 97.0% | 15% |
| Less than 97.0% | 25% |

**4.2 Response Credits.** If Licensor fails to meet the Response or Workaround target for a Severity Level 1 Incident, Licensor shall credit Customer two percent (2%) of the Monthly Fee for each such failure, up to a maximum of ten percent (10%) of the Monthly Fee in any calendar month.

**4.3 Integration Credits.** If Licensor fails to meet the Integration Latency standard in Section 6.1 in any calendar month, Licensor shall credit Customer five percent (5%) of the Monthly Fee for that month.

**4.4 Monthly Maximum.** The total Service Credits payable for any calendar month under Sections 4.1, 4.2 and 4.3 shall not exceed thirty-five percent (35%) of the Monthly Fee for that month.

**4.5 Application of Credits.** Licensor shall calculate Service Credits automatically and show them in the monthly service report delivered under Section 8.1. Customer is not required to submit a claim to receive a Service Credit. Service Credits shall be applied or refunded in accordance with Section 5.8 of the Agreement. If Customer disagrees with Licensor's calculation of Availability or of any Service Credit, Customer may notify Licensor within sixty (60) days after receiving the relevant monthly service report, and the parties shall resolve the disagreement in accordance with Section 15.3 of the Agreement.

**4.6 Nature of Credits.** The parties agree that Service Credits are a reasonable price adjustment reflecting the reduced value of the Services to Customer, and not a penalty. Service Credits are in addition to, and do not limit, Customer's other rights and remedies under the Agreement.

## 5. CHRONIC FAILURE

**5.1 Chronic Failure.** A **"Chronic Failure"** occurs if Availability falls below 99.5% in each of three (3) consecutive calendar months.

**5.2 Termination for Chronic Failure.** Upon a Chronic Failure, Customer may terminate the Agreement, in whole, by written notice delivered to Licensor in accordance with Section 16.1 of the Agreement within thirty (30) days after the last day of the third consecutive calendar month in which Availability falls below 99.5%. The notice shall specify the effective date of termination, which shall be no earlier than the date the notice is received and no later than ninety (90) days after that date.

**5.3 Effect of Termination for Chronic Failure.** Termination under Section 5.2 is a termination under Section 12.5 of the Agreement, and Section 12.6 of the Agreement, including the refund of prepaid Annual License Fees under Section 12.6(c), and Section 12.7 of the Agreement apply. Licensor shall not charge Customer for any transition period under Section 12.7 of the Agreement that follows a termination under Section 5.2 to the extent the transition period does not exceed ninety (90) days. Service Credits accrued for the months making up the Chronic Failure remain payable.

**5.4 Remediation Plan.** If Availability falls below the Availability Commitment in any two (2) consecutive calendar months, Licensor shall, within ten (10) Business Days after the end of the second month, deliver to Customer a written remediation plan identifying the causes of the shortfall and the steps Licensor will take to restore and maintain Availability at or above the Availability Commitment. Licensor shall implement the remediation plan at its own cost and report on its progress at each service review meeting under Section 9.

## 6. MILK ROUTE INTEGRATION SERVICE LEVELS

**6.1 Integration Latency.** Licensor shall ensure that, in each calendar month, at least 99.0% of data records transmitted to the Platform through the Milk Route Integration from Customer's tanker telematics devices, on-farm bulk-tank monitoring equipment and plant receiving systems are received, processed and displayed in the Platform within five (5) minutes after the record is transmitted to Licensor's integration endpoint (**"Integration Latency"**). Records delayed because of failures of devices or connectivity that Customer is responsible for under Section 4.2 of the Agreement are excluded from the calculation.

**6.2 Integration Monitoring.** Licensor shall monitor the Milk Route Integration continuously and shall alert Customer's designated support contacts within fifteen (15) minutes after detecting that any integration feed has stopped transmitting or that records are being rejected, whether the cause lies with the Platform or with a connected Customer system.

**6.3 Data Integrity.** Licensor shall ensure that Integration Data received through the Milk Route Integration is processed without loss, duplication or alteration, other than formatting changes described in the integration specifications agreed under Section 3.2 of the Agreement. Licensor shall maintain logs of all records received through the Milk Route Integration for at least ninety (90) days and shall provide Customer with reasonable access to those logs to investigate reconciliation discrepancies.

**6.4 Specification Changes.** Licensor shall give Customer the prior notice of changes to the Milk Route Integration specifications required by Section 3.5 of the Agreement and shall maintain the previous version of any changed interface for at least ninety (90) days after the change takes effect, so that Customer can update its systems without interruption.

## 7. BUSINESS CONTINUITY AND DISASTER RECOVERY

**7.1 Plan.** Licensor shall maintain, test and keep current a written business continuity and disaster recovery plan covering the Platform, the Milk Route Integration and the Support Services. The plan shall be consistent with accepted industry standards for cloud-hosted business applications and shall address loss of a hosting facility, loss of key personnel, failure of critical suppliers, and cyberattack, including ransomware.

**7.2 Recovery Objectives.** In the event of a disaster or other event that makes the primary hosting environment unavailable, Licensor shall:

(a) restore Availability of the Platform from a geographically separate data center within the United States within four (4) hours (recovery time objective); and

(b) ensure that no more than one (1) hour of Customer Data and Integration Data is lost (recovery point objective).

**7.3 Redundancy.** Licensor shall host the Platform in a configuration that includes redundant application servers, databases and network connections, with automatic failover within the primary hosting region, and shall replicate Customer Data and Integration Data to the secondary data center on a continuous or near-continuous basis, in addition to the backups required by Section 6.5 of the Agreement.

**7.4 Testing.** Licensor shall test the business continuity and disaster recovery plan, including a full failover to the secondary data center, at least once in each calendar year. Licensor shall give Customer reasonable advance notice of each failover test and, within thirty (30) days after the test, provide Customer with a written summary of the results, any deficiencies identified and the remediation steps taken.

**7.5 Invocation.** Licensor shall notify Customer within thirty (30) minutes after invoking the business continuity and disaster recovery plan, and shall keep Customer informed of recovery progress at least every hour until normal operations are restored.

## 8. MONITORING AND REPORTING

**8.1 Monthly Service Report.** Within ten (10) Business Days after the end of each calendar month, Licensor shall deliver to Customer a written service report for that month that includes:

(a) Availability for the month, with a breakdown of each period of Downtime and Excluded Downtime, its duration, its cause and the modules affected;

(b) the number of Incidents reported or detected, by Severity Level, and Licensor's performance against the Response, Workaround and Resolution targets in Section 3.4;

(c) Integration Latency performance under Section 6.1;

(d) the Service Credits accrued for the month under Section 4;

(e) a summary of Scheduled Maintenance carried out and planned for the following month; and

(f) the status of any open root cause analysis actions and any remediation plan under Section 5.4.

**8.2 Measurement Tools.** Licensor shall measure Availability and Integration Latency using automated monitoring tools that test the Platform from at least two (2) geographically separate locations at intervals of no more than one (1) minute. Licensor shall retain monitoring data for at least twenty-four (24) months and make it available to Customer upon reasonable request to verify the monthly service reports.

**8.3 Status Page.** Licensor shall maintain an online status page, accessible to Customer's Authorized Users, that shows the current operational status of each Platform module and the Milk Route Integration, and shall update it within fifteen (15) minutes after the start of any Severity Level 1 Incident and at regular intervals until Resolution.

**8.4 Security Incident Reporting.** Licensor's obligations to notify Customer of security incidents affecting personal data are set out in the Data Processing Addendum. Without limiting those obligations, Licensor shall treat any confirmed or reasonably suspected unauthorized access to Customer Data or Integration Data as a Severity Level 1 Incident under this Schedule.

## 9. SERVICE GOVERNANCE

**9.1 Service Review Meetings.** The parties' designated representatives shall meet, in person or by video conference, at least once each calendar quarter, and monthly during the first six (6) months after go-live, to review Licensor's performance under this Schedule, the monthly service reports, open Incidents, any remediation plan, the Platform roadmap and planned Updates, and any changes to Customer's collection routes, plants or member-farm participation that may affect the Services.

**9.2 Annual Review.** Once in each twelve-month period of the Term, the parties shall review this Schedule in good faith to consider whether the service levels and measurement methods remain appropriate to Customer's operations and to the technology then generally available. Any agreed changes shall be made only in accordance with Section 10.

**9.3 Continuous Improvement.** Licensor shall use commercially reasonable efforts to improve the performance, reliability and security of the Platform over the Term, and shall report on its improvement initiatives at each annual review.

## 10. GENERAL

**10.1 Amendment.** This Schedule may be amended only in accordance with Section 14.2 of the Agreement.

**10.2 Relationship to the Agreement.** This Schedule is incorporated into the Agreement under Section 14.1 of the Agreement. Section 3.6 and Section 12.5 of the Agreement refer to this Schedule.

**10.3 Notices.** Notices under this Schedule that are required to be given in writing shall be given in accordance with Section 16.1 of the Agreement. Operational communications, including Incident reports, status updates and monthly service reports, may be given through the support portal or by email to the parties' designated support contacts.

**10.4 Designated Contacts.** Each party shall designate, and keep current, a list of support contacts for operational communications under this Schedule, including at least two (2) contacts available for Severity Level 1 Incidents at all times. Customer's list shall identify the plant and route personnel who are authorized to report Incidents on Customer's behalf.

---

Acknowledged and agreed as part of the Agreement:

| **FOGUV SYSTEMS, LLC** | **MEKEIS ORGANIC DAIRY COOPERATIVE, INC.** |
|---|---|
| By: ______________________________ | By: ______________________________ |
| Name: Daniel R. Okafor | Name: Margaret L. Henning |
| Title: Chief Executive Officer | Title: Chief Executive Officer |
| Date: July 1, 2024 | Date: July 1, 2024 |