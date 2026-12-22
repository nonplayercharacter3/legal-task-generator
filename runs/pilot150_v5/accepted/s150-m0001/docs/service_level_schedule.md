# SERVICE LEVEL SCHEDULE

**DoseIQ Dosing-Control and Residual-Monitoring Software**

This Service Level Schedule (this "**Schedule**") is entered into as of March 2, 2026 by and between **Nalous Process Systems, LLC**, a Delaware limited liability company ("**Licensor**"), and **Bratoul Aquachem, Inc.**, a Delaware corporation ("**Licensee**"). It is the Service Level Schedule under the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**").

## 1. PURPOSE AND SCOPE

**1.1 Purpose.** This Schedule sets out the availability, response and resolution commitments that Licensor makes for the Licensed Software and the Support Services under Section 5.2 of the Agreement. It also sets out the maintenance windows referred to in Section 5.4, the recovery objectives referred to in Section 19.3, and the service credits payable under Sections 5.2 and 6.9 of the Agreement.

**1.2 Incorporation.** This Schedule is an Order Document and forms part of the Agreement under Section 1.3 of the Agreement.

**1.3 Scope.** This Schedule applies to:

(a) the hosted components of the Licensed Software, including the DoseIQ server components, the operator interface modules accessed through hosted services, and the application programming interfaces made available by Licensor (together, the "**Hosted Service**");

(b) the edge controller firmware and on-site components of the Licensed Software installed at each Licensed Site (together, the "**Site Components**"); and

(c) the Support Services.

**1.4 Commencement.** The commitments in this Schedule apply to each Licensed Site from the date on which Licensee confirms acceptance of the Licensed Software at that Licensed Site under Section 4.5 of the Agreement (the "**Site Go-Live Date**"). Before the Site Go-Live Date, Licensor shall use commercially reasonable efforts to meet the response times in Section 5 for any incident affecting a Licensed Site that is in test or parallel operation.

## 2. DEFINITIONS

**2.1 Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement.

**2.2 Schedule Definitions.** In this Schedule:

"**Availability**" means, for any Measurement Period, the percentage calculated in accordance with Section 3.3.

"**Availability Service Level**" means the availability commitment for the Hosted Service stated in Section 3.1.

"**Business Hours**" means 7:00 a.m. to 7:00 p.m. Eastern Time on each Business Day.

"**Downtime**" means any period during which the Hosted Service, or any material function of it, is unavailable to Licensee or does not perform materially in accordance with the Documentation, as measured under Section 3.4, other than Excluded Downtime.

"**Emergency Maintenance**" means maintenance of the Hosted Service that Licensor reasonably determines must be performed outside a Scheduled Maintenance Window to address a Critical Vulnerability, a Security Incident or an imminent threat to the integrity or availability of the Hosted Service.

"**Excluded Downtime**" has the meaning given in Section 3.5.

"**Incident**" means any failure of the Licensed Software to operate in accordance with the Documentation, any interruption of the Hosted Service or the Site Components, and any other event reported by Licensee that adversely affects Licensee's use of the Licensed Software.

"**Measurement Period**" means each calendar month during the Term. Where a Site Go-Live Date or the end of the Term falls within a calendar month, the Measurement Period for that month shall be the portion of the month during which this Schedule applies.

"**Monthly Recurring Fees**" means one-twelfth (1/12) of the annual license and support Fees stated in the Order Form for the contract year in which the relevant Measurement Period falls.

"**Resolution**" means that Licensor has corrected the Incident and restored the affected function of the Licensed Software to operation in accordance with the Documentation, whether by a permanent fix, an Update or a configuration change. "**Resolve**" and "**Resolved**" have corresponding meanings.

"**Response**" means that a qualified Licensor support engineer has acknowledged the Incident to Licensee's reporting contact, by telephone for Severity 1 and Severity 2 Incidents and by telephone, email or the support portal for other Incidents, and has begun active diagnosis.

"**Scheduled Maintenance Window**" means the periods described in Section 4.1.

"**Service Credit**" means the amount calculated under Section 8.

"**Severity Level**" means the classification of an Incident under Section 5.1.

"**Workaround**" means a temporary measure, accepted by Licensee acting reasonably, that restores the affected function of the Licensed Software or reduces the impact of an Incident so that it would be classified at a lower Severity Level, pending Resolution.

## 3. AVAILABILITY

**3.1 Availability Service Level.** Licensor shall ensure that the Hosted Service achieves Availability of at least **99.9%** in each Measurement Period.

**3.2 Site Components.** Licensor shall ensure that the Site Components at each Licensed Site continue to execute local dosing control and residual monitoring in accordance with the configuration deployed under the Statement of Work during any interruption of the Hosted Service or of connectivity between a Licensed Site and the Hosted Service, and that the affected chemical feed systems revert to the local fail-safe dosing settings in accordance with Section 5.5 of the Agreement. Any failure of the Site Components to do so is a Severity 1 Incident and is subject to Section 5 regardless of whether the Hosted Service is available.

**3.3 Calculation.** Availability for each Measurement Period shall be calculated as follows:

Availability (%) = ((Total Minutes − Excluded Downtime Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Downtime Minutes)) × 100

where "Total Minutes" means the total number of minutes in the Measurement Period.

**3.4 Measurement.** Licensor shall monitor the Hosted Service using automated synthetic transactions run from at least two geographically separate monitoring locations within the United States at intervals of not more than one (1) minute. Downtime begins at the earlier of: (a) the first failed monitoring check that is confirmed by a second consecutive failed check; and (b) the time at which Licensee reports the Incident to Licensor, if Licensor's monitoring has not detected it. Downtime ends when the Hosted Service is restored and confirmed by successful monitoring checks. Where a material function of the Hosted Service is unavailable but other functions remain available, the period of unavailability of that function counts as Downtime.

**3.5 Excluded Downtime.** The following periods are "**Excluded Downtime**" and are not counted as Downtime:

(a) scheduled maintenance performed within a Scheduled Maintenance Window in accordance with Section 4, up to the monthly limit in Section 4.2;

(b) unavailability caused by the failure of Licensee's own networks, hardware or third-party systems not supplied by Licensor, except to the extent Licensor is responsible for their integration under the Statement of Work;

(c) unavailability caused by Licensee's use of the Licensed Software in breach of the Agreement or the Documentation, or by modification of the Licensed Software by anyone other than Licensor or its subcontractors; and

(d) unavailability caused by a force majeure event under Section 19.2 of the Agreement, subject to Licensor's compliance with its business continuity and disaster recovery obligations under Section 19.3 of the Agreement and Section 7 of this Schedule.

Emergency Maintenance is not Excluded Downtime.

**3.6 Monitoring Data.** Licensor shall retain the monitoring data used to calculate Availability for at least twenty-four (24) months and shall make it available to Licensee on request.

## 4. MAINTENANCE

**4.1 Scheduled Maintenance Windows.** Licensor may perform scheduled maintenance of the Hosted Service only between 1:00 a.m. and 5:00 a.m. Eastern Time on Sundays, or at such other times as Licensee may approve in writing.

**4.2 Limit.** Scheduled maintenance that renders the Hosted Service unavailable shall not exceed eight (8) hours in any Measurement Period. Unavailability during a Scheduled Maintenance Window in excess of that limit counts as Downtime.

**4.3 Notice.** Licensor shall give Licensee at least ten (10) Business Days' prior notice of scheduled maintenance that is expected to render the Hosted Service unavailable or to affect dosing control or data collection at any Licensed Site. Each notice shall describe the scope of the maintenance, its expected duration and any expected effect on the Licensed Sites.

**4.4 Emergency Maintenance.** Licensor shall give Licensee as much notice of Emergency Maintenance as is reasonably practicable and, where possible, not less than four (4) hours. Licensor shall coordinate the timing of Emergency Maintenance with Licensee's operations contacts designated in the Statement of Work and shall confirm completion in writing.

**4.5 Site Components.** No Update or maintenance shall be applied to edge controllers or other Site Components at a Licensed Site without Licensee's prior approval in accordance with Section 5.4 of the Agreement. Licensor shall provide, with each request for approval, release notes, testing information and rollback instructions sufficient for Licensee to assess and schedule the change.

## 5. INCIDENT MANAGEMENT

**5.1 Severity Levels.** Each Incident shall be classified by Licensee, acting reasonably, at one of the following Severity Levels. Licensor may propose a reclassification, but the Incident shall be treated at the Severity Level assigned by Licensee until the Parties agree otherwise.

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | Loss or material impairment of dosing control at any Licensed Site; uncommanded reversion to, or failure to revert to, fail-safe dosing settings; complete unavailability of the Hosted Service; loss of residual monitoring at a Licensed Site; any compromise of the Licensed Software that may affect dosing control; or any loss or corruption of Licensee Data. |
| **Severity 2 (High)** | Material degradation of a key function of the Licensed Software (including alarm management, set-point management, regulatory reporting or data collection from sensors and analyzers) with no acceptable Workaround, where dosing control continues to operate. |
| **Severity 3 (Medium)** | Impairment of a non-critical function of the Licensed Software, or impairment of a key function for which an acceptable Workaround is available. |
| **Severity 4 (Low)** | Minor defects, cosmetic issues, Documentation errors and requests for information or assistance. |

**5.2 Response and Resolution Times.** Licensor shall meet the following targets for each Incident, measured from the time the Incident is reported to Licensor through a channel described in Section 6.1 or detected by Licensor's monitoring, whichever is earlier:

| Severity Level | Response | Workaround | Resolution | Coverage |
|---|---|---|---|---|
| Severity 1 | 30 minutes | 4 hours | 24 hours | 24 hours a day, 7 days a week |
| Severity 2 | 1 hour | 12 hours | 3 days | 24 hours a day, 7 days a week |
| Severity 3 | 4 Business Hours | 5 Business Days | 10 Business Days | Business Hours |
| Severity 4 | 1 Business Day | Not applicable | Next scheduled maintenance release | Business Hours |

**5.3 Continuous Effort.** For Severity 1 and Severity 2 Incidents, Licensor shall work continuously, using appropriately qualified personnel, until a Workaround is in place and shall then continue to work diligently until Resolution. Where the Incident affects a Licensed Site, Licensor shall make a support engineer familiar with the deployment at that Licensed Site available by telephone to Licensee's site operations personnel throughout that period.

**5.4 On-Site Attendance.** If a Severity 1 Incident affecting the Site Components at a Licensed Site is not Resolved or subject to a Workaround within eight (8) hours, Licensor shall, at Licensee's request and without additional charge, dispatch a qualified field engineer to the affected Licensed Site to arrive within twenty-four (24) hours after the request, subject to Licensee's site access rules.

**5.5 Status Updates.** Licensor shall provide status updates on each open Incident to Licensee's reporting contact at the following minimum intervals until Resolution: Severity 1, every hour; Severity 2, every four (4) hours; Severity 3, every two (2) Business Days; Severity 4, weekly.

**5.6 Escalation.** If a Response, Workaround or Resolution target is missed, or Licensee reasonably considers that an Incident is not being progressed with sufficient urgency, Licensee may escalate the Incident through the following levels, and Licensor shall ensure that the relevant individual engages with Licensee within the stated time:

| Level | Licensor Contact | Engagement Time |
|---|---|---|
| Level 1 | Support Duty Manager | 30 minutes (Severity 1 and 2); 4 Business Hours (other) |
| Level 2 | Director of Customer Support | 1 hour (Severity 1 and 2); 1 Business Day (other) |
| Level 3 | Vice President, Operations | 2 hours (Severity 1); 2 Business Days (other) |

Escalation under this Section 5.6 is an operational process and is without prejudice to Section 18.2 of the Agreement.

**5.7 Root Cause Analysis.** Within five (5) Business Days after Resolution of each Severity 1 Incident, and within ten (10) Business Days after Resolution of each Severity 2 Incident, Licensor shall deliver to Licensee a written root cause analysis that describes the Incident and its timeline, identifies its root cause, describes the effect on each affected Licensed Site and on Licensee Data, and sets out the corrective and preventive actions taken or planned, with dates for completion.

**5.8 Security Incidents.** An Incident that is also a Security Incident is subject to Section 7.5 of the Agreement in addition to this Section 5, and an Incident arising from a Vulnerability is subject to Section 7.8 of the Agreement in addition to this Section 5.

## 6. SUPPORT CHANNELS AND CONTACTS

**6.1 Reporting Channels.** Licensee may report Incidents through:

(a) Licensor's 24x7 support telephone line, which shall be staffed by a live support engineer at all times for Severity 1 and Severity 2 Incidents;

(b) Licensor's web-based support portal; and

(c) email to Licensor's designated support address.

Severity 1 and Severity 2 Incidents should be reported by telephone and confirmed through the support portal. A report through the support portal or by email alone shall still start the measurement of Response time.

**6.2 Ticketing.** Licensor shall log every Incident in its ticketing system, assign it a unique reference number and its Severity Level, and give Licensee read access through the support portal to the status, history and correspondence of every ticket relating to Licensee.

**6.3 Contacts.** The operations and security contacts of each Party for the purposes of this Schedule are those designated in the Statement of Work, as updated from time to time by notice under Section 17.2 of the Agreement. Licensor shall maintain a current contact list for the support line, the support portal, the support email address and each escalation level in Section 5.6, and shall notify Licensee of any change at least five (5) Business Days in advance.

**6.4 Language and Personnel.** Support shall be provided in English by personnel trained on the Licensed Software and familiar with the configuration deployed at the Licensed Sites.

## 7. BUSINESS CONTINUITY AND RECOVERY OBJECTIVES

**7.1 Recovery Objectives.** For the purposes of Section 19.3 of the Agreement, Licensor shall design, maintain and test its business continuity and disaster recovery plan for the Hosted Service to achieve:

(a) a recovery time objective of not more than **four (4) hours** from the declaration of a disaster to restoration of the Hosted Service; and

(b) a recovery point objective of not more than **fifteen (15) minutes** of Licensee Data.

**7.2 Infrastructure.** Licensor shall host the Hosted Service in a primary data center and maintain a geographically separate secondary data center, both located in the United States in accordance with Section 7.6 of the Agreement, with continuous replication of Licensee Data between them.

**7.3 Backups.** Licensor shall back up Licensee Data held in the Hosted Service at least daily, retain daily backups for at least thirty (30) days and monthly backups for at least twelve (12) months, and encrypt all backups in accordance with Section 7.4 of the Agreement. Licensor shall test restoration from backup at least quarterly.

**7.4 Site Data Buffering.** The Site Components at each Licensed Site shall buffer locally all dosing, residual, alarm and operator action data generated during any interruption of connectivity to the Hosted Service for at least seventy-two (72) hours, and shall transmit the buffered data to the Hosted Service upon restoration of connectivity without loss or duplication.

**7.5 Disaster Declaration.** Licensor shall notify Licensee within thirty (30) minutes after declaring a disaster affecting the Hosted Service and shall provide status updates at least hourly until the Hosted Service is restored. Downtime during a disaster counts towards Availability in accordance with Section 3.

## 8. SERVICE CREDITS

**8.1 Availability Credits.** If Availability in any Measurement Period is below the Availability Service Level, Licensor shall provide a Service Credit equal to the following percentage of the Monthly Recurring Fees:

| Availability in Measurement Period | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 15% |
| Less than 98.0% | 25% |

**8.2 Resolution Credits.** For each Severity 1 Incident for which Licensor fails to meet the Workaround or Resolution target in Section 5.2, Licensor shall provide a Service Credit of five percent (5%) of the Monthly Recurring Fees. For each Severity 2 Incident for which Licensor fails to meet the Workaround or Resolution target in Section 5.2, Licensor shall provide a Service Credit of two percent (2%) of the Monthly Recurring Fees. A single Incident shall give rise to no more than one Service Credit under this Section 8.2.

**8.3 Site Component Credits.** For each failure of the Site Components at a Licensed Site to operate in accordance with Section 3.2, Licensor shall provide a Service Credit of five percent (5%) of the Monthly Recurring Fees, in addition to any Service Credit under Section 8.2 for the same Incident.

**8.4 Monthly Limit.** The total Service Credits for any Measurement Period shall not exceed thirty-five percent (35%) of the Monthly Recurring Fees.

**8.5 Application.** Service Credits shall be applied against the next invoice for recurring Fees or paid to Licensee in accordance with Section 6.9 of the Agreement. Licensor shall identify each Service Credit applied on the relevant invoice by reference to the Measurement Period and the service level failure to which it relates.

**8.6 Claim Not Required.** Service Credits accrue automatically on the basis of the monthly report delivered under Section 10.1. Licensee need not submit a claim. If Licensee considers that a Service Credit has been omitted or miscalculated, it may notify Licensor within ninety (90) days after receiving the relevant monthly report, and the Parties shall resolve the matter under Section 6.4 of the Agreement as if it were a disputed amount.

**8.7 Effect.** Service Credits have the effect stated in Section 12.4 of the Agreement.

## 9. PERSISTENT FAILURE

**9.1 Termination Right.** If Licensor fails to meet the Availability Service Level in any three (3) months within any rolling period of six (6) consecutive months, Licensee may terminate the Agreement, in whole or in respect of any affected Licensed Site, in accordance with Section 14.2(b) of the Agreement.

**9.2 Remediation Plan.** If Licensor fails to meet the Availability Service Level in any two (2) consecutive Measurement Periods, or fails to meet the Resolution target for three (3) or more Severity 1 or Severity 2 Incidents in any Measurement Period, Licensor shall, within ten (10) Business Days after Licensee's request, deliver a written remediation plan describing the causes of the failures and the measures Licensor will take to prevent recurrence, and shall implement that plan in accordance with its timetable. Delivery of a remediation plan does not affect Licensee's rights under Section 9.1 or the Agreement.

## 10. REPORTING AND REVIEW

**10.1 Monthly Report.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a service report that sets out, for that Measurement Period:

(a) Availability of the Hosted Service, with details of each period of Downtime and Excluded Downtime;

(b) each scheduled maintenance and Emergency Maintenance event, with its duration;

(c) the number of Incidents opened, Resolved and remaining open, by Severity Level and by Licensed Site;

(d) Licensor's performance against each Response, Workaround and Resolution target, identifying each target missed;

(e) the status of each root cause analysis and the related corrective actions;

(f) the Service Credits accrued, with the calculation; and

(g) any trend, risk or recurring issue that Licensor has identified.

**10.2 Quarterly Review.** The Parties' project managers shall meet, in person or by video conference, at least once each calendar quarter to review Licensor's performance under this Schedule, open Incidents, remediation plans, planned Updates and maintenance, and any proposed improvements to the support process.

**10.3 Annual Review.** At least once each contract year, the Parties shall review this Schedule in good faith to consider whether any service levels, Severity Level definitions or reporting requirements should be updated to reflect changes in the Licensed Software, the Licensed Sites or Licensee's operations. Any change shall take effect only in accordance with Section 13.

## 11. EXCLUSIONS

**11.1 Exclusions.** Licensor shall not be responsible for failing to meet a service level to the extent the failure is caused by any of the matters described in Section 5.6 of the Agreement or Section 3.5 of this Schedule.

**11.2 Licensee Delay.** Response, Workaround and Resolution times shall be suspended for any period during which Licensor is unable to progress an Incident because Licensee has failed, after a reasonable request, to provide access to a Licensed Site, information or personnel reasonably required to diagnose or correct the Incident, provided that Licensor has promptly notified Licensee of the request and of its effect on the Incident.

**11.3 Burden.** Licensor shall bear the burden of demonstrating that an exclusion under this Section 11 applies.

## 12. LICENSEE RESPONSIBILITIES

**12.1 Cooperation.** Licensee shall:

(a) report Incidents promptly through the channels in Section 6.1 and provide the information reasonably available to it to help Licensor diagnose them;

(b) maintain the network connectivity, control-system interfaces and site infrastructure that Licensee is required to provide under the Statement of Work;

(c) make its operations contacts reasonably available during the diagnosis and correction of Severity 1 and Severity 2 Incidents; and

(d) review and respond to requests for approval of Updates to Site Components under Section 4.5 within a reasonable time, having regard to the Severity Level of any Incident the Update is intended to address.

**12.2 No Other Conditions.** Licensor's obligations under this Schedule are not conditional on Licensee's performance of its responsibilities under this Section 12, except to the extent provided in Section 11.2.

## 13. GENERAL

**13.1 Amendment.** This Schedule may be amended only in accordance with Section 19.8 of the Agreement.

**13.2 Notices.** Notices under this Schedule shall be given in accordance with Section 17.1 of the Agreement, and operational communications in accordance with Section 17.2 of the Agreement.

**13.3 Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 19.15 of the Agreement.

---

## SIGNATURES

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the date first written above.

**NALOUS PROCESS SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Whitcombe
Title: Chief Executive Officer
Date: March 2, 2026

**BRATOUL AQUACHEM, INC.**

By: ______________________________
Name: Elena M. Castellano
Title: Executive Vice President and Chief Operating Officer
Date: March 2, 2026