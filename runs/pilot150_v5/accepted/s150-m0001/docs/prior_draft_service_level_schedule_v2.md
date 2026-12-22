**NALOUS DRAFT v2 – February 13, 2026**
**SUBJECT TO CONTRACT – FOR DISCUSSION PURPOSES ONLY**
*Superseded by the executed Service Level Schedule dated March 2, 2026*

---

# SERVICE LEVEL SCHEDULE

**DoseIQ Dosing-Control and Residual-Monitoring Software**

This Service Level Schedule (this "**Schedule**") is entered into as of [●], 2026 by and between **Nalous Process Systems, LLC**, a Delaware limited liability company ("**Licensor**"), and **Bratoul Aquachem, Inc.**, a Delaware corporation ("**Licensee**"). It is the Service Level Schedule under the Software License Agreement between Licensor and Licensee dated as of [●], 2026 (the "**Agreement**").

## 1. PURPOSE AND SCOPE

**1.1 Purpose.** This Schedule sets out the commitments that Licensor makes under Section 5.2 of the Agreement for the Licensed Software and the Support Services. Those commitments cover availability, response and resolution. This Schedule also sets out:

(a) the maintenance windows referred to in Section 5.4 of the Agreement;

(b) the recovery objectives referred to in Section 19.3 of the Agreement; and

(c) the service credits payable under Sections 5.2 and 6.9 of the Agreement.

**1.2 Incorporation.** This Schedule is an Order Document. It forms part of the Agreement under Section 1.3 of the Agreement.

**1.3 Scope.** This Schedule applies to:

(a) the hosted components of the Licensed Software (together, the "**Hosted Service**"), which include:

   (i) the DoseIQ server components;

   (ii) the operator interface modules accessed through hosted services; and

   (iii) the application programming interfaces made available by Licensor;

(b) the edge controller firmware and the on-site components of the Licensed Software installed at each Licensed Site (together, the "**Site Components**"); and

(c) the Support Services.

**1.4 Commencement.** The commitments in this Schedule apply to each Licensed Site from the date on which Licensee confirms acceptance of the Licensed Software at that Licensed Site under Section 4.5 of the Agreement (the "**Site Go-Live Date**"). A Licensed Site may be in test or parallel operation before its Site Go-Live Date. During that period, Licensor shall use commercially reasonable efforts to meet the response times in Section 5 for any incident affecting that Licensed Site.

## 2. DEFINITIONS

**2.1 Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement.

**2.2 Schedule Definitions.** In this Schedule:

"**Availability**" means, for any Measurement Period, the percentage calculated in accordance with Section 3.3.

"**Availability Service Level**" means the availability commitment for the Hosted Service stated in Section 3.1.

"**Business Hours**" means 7:00 a.m. to 7:00 p.m. Eastern Time on each Business Day.

"**Downtime**" means any period, measured under Section 3.4, during which the Hosted Service, or any material function of it:

(a) is unavailable to Licensee; or

(b) does not perform materially in accordance with the Documentation,

but excludes any Excluded Downtime.

"**Emergency Maintenance**" means maintenance of the Hosted Service that Licensor reasonably determines must be performed outside a Scheduled Maintenance Window to address any of the following:

(a) a critical security vulnerability;

(b) a Security Incident; or

(c) an imminent threat to the integrity or availability of the Hosted Service.

"**Excluded Downtime**" has the meaning given in Section 3.5.

"**Incident**" means any of the following:

(a) any failure of the Licensed Software to operate in accordance with the Documentation;

(b) any interruption of the Hosted Service or the Site Components; and

(c) any other event reported by Licensee that adversely affects Licensee's use of the Licensed Software.

"**Measurement Period**" means each calendar month during the Term. A Site Go-Live Date or the end of the Term may fall within a calendar month. In that case, the Measurement Period for that month is the portion of the month during which this Schedule applies.

"**Monthly Recurring Fees**" means one-twelfth (1/12) of the annual license and support Fees stated in the Order Form for the contract year in which the relevant Measurement Period falls.

"**Resolution**" means that Licensor has corrected the Incident and restored the affected function of the Licensed Software to operation in accordance with the Documentation, whether by a permanent fix, an Update or a configuration change. "**Resolve**" and "**Resolved**" have corresponding meanings.

"**Response**" means that a qualified Licensor support engineer has begun active diagnosis of the Incident and has acknowledged it to Licensee's reporting contact. For Severity 1 and Severity 2 Incidents, the acknowledgment must be given by telephone. For other Incidents, it may be given by telephone, email or the support portal.

"**Scheduled Maintenance Window**" means the periods described in Section 4.1.

"**Service Credit**" means the amount calculated under Section 8.

"**Severity Level**" means the classification of an Incident under Section 5.1.

"**Workaround**" means a temporary measure, accepted by Licensee acting reasonably, that applies pending Resolution and that either:

(a) restores the affected function of the Licensed Software; or

(b) reduces the impact of an Incident so that it would be classified at a lower Severity Level.

## 3. AVAILABILITY

**3.1 Availability Service Level.** Licensor shall ensure that the Hosted Service achieves Availability of at least **[99.9%]** in each Measurement Period.

**3.2 Site Components.** Licensor shall ensure that the Site Components at each Licensed Site continue to execute local dosing control and residual monitoring during any interruption of the Hosted Service. The same applies during any interruption of connectivity between a Licensed Site and the Hosted Service. In each case, the Site Components shall operate in accordance with the configuration deployed under the Statement of Work. Licensor shall also ensure that the affected chemical feed systems revert to the local fail-safe dosing settings in accordance with Section 5.5 of the Agreement. Any failure of the Site Components to do either of these things is a Severity 1 Incident. It is subject to Section 5 whether or not the Hosted Service is available.

**3.3 Calculation.** Availability for each Measurement Period shall be calculated as follows:

Availability (%) = ((Total Minutes − Excluded Downtime Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Downtime Minutes)) × 100

In this formula, "Total Minutes" means the total number of minutes in the Measurement Period.

**3.4 Measurement.** Licensor shall monitor the Hosted Service using automated synthetic transactions. The transactions shall run at intervals of not more than one (1) minute, from at least two geographically separate monitoring locations within the United States. [*Nalous note: monitoring locations to be confirmed by Nalous hosting team.*]

Downtime begins at the earlier of:

(a) the first failed monitoring check that is confirmed by a second consecutive failed check; and

(b) the time at which Licensee reports the Incident to Licensor, if Licensor's monitoring has not detected it.

Downtime ends when the Hosted Service is restored and the restoration is confirmed by successful monitoring checks. A material function of the Hosted Service may be unavailable while other functions remain available. In that case, the period of unavailability of that function counts as Downtime.

**3.5 Excluded Downtime.** The following periods are "**Excluded Downtime**". They are not counted as Downtime:

(a) scheduled maintenance performed within a Scheduled Maintenance Window in accordance with Section 4, up to the monthly limit in Section 4.2;

(b) unavailability caused by the failure of Licensee's own networks, hardware or third-party systems not supplied by Licensor, except to the extent Licensor is responsible for their integration under the Statement of Work;

(c) unavailability caused by:

   (i) Licensee's use of the Licensed Software in breach of the Agreement or the Documentation; or

   (ii) modification of the Licensed Software by anyone other than Licensor or its subcontractors; and

(d) unavailability caused by a force majeure event under Section 19.2 of the Agreement, provided that Licensor has complied with its business continuity and disaster recovery obligations under Section 19.3 of the Agreement and Section 7 of this Schedule.

Emergency Maintenance is not Excluded Downtime.

**3.6 Monitoring Data.** Licensor shall retain the monitoring data used to calculate Availability for at least twenty-four (24) months. It shall make that data available to Licensee on request.

## 4. MAINTENANCE

**4.1 Scheduled Maintenance Windows.** Licensor may perform scheduled maintenance of the Hosted Service only:

(a) between 1:00 a.m. and 5:00 a.m. Eastern Time on Sundays; or

(b) at other times that Licensee approves in writing.

**4.2 Limit.** Scheduled maintenance that makes the Hosted Service unavailable shall not exceed eight (8) hours in any Measurement Period. Any unavailability during a Scheduled Maintenance Window beyond that limit counts as Downtime.

**4.3 Notice.** Licensor shall give Licensee at least ten (10) Business Days' prior notice of any scheduled maintenance that is expected to:

(a) make the Hosted Service unavailable; or

(b) affect dosing control or data collection at any Licensed Site.

Each notice shall describe the scope of the maintenance, its expected duration and any expected effect on the Licensed Sites.

**4.4 Emergency Maintenance.** Licensor shall give Licensee as much notice of Emergency Maintenance as is reasonably practicable. Where possible, the notice shall be not less than four (4) hours. Licensor shall coordinate the timing of Emergency Maintenance with Licensee's operations contacts designated in the Statement of Work. It shall confirm completion in writing.

**4.5 Site Components.** No Update or maintenance shall be applied to edge controllers or other Site Components at a Licensed Site without Licensee's prior approval in accordance with Section 5.4 of the Agreement. With each request for approval, Licensor shall provide release notes, testing information and rollback instructions sufficient for Licensee to assess and schedule the change.

## 5. INCIDENT MANAGEMENT

**5.1 Severity Levels.** Licensee, acting reasonably, shall classify each Incident at one of the Severity Levels in the table below. Licensor may propose a reclassification. Until the Parties agree otherwise, the Incident shall be treated at the Severity Level assigned by Licensee.

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | Any of the following: (a) loss or material impairment of dosing control at any Licensed Site; (b) uncommanded reversion to fail-safe dosing settings, or failure to revert to them; (c) complete unavailability of the Hosted Service; (d) loss of residual monitoring at a Licensed Site; (e) any compromise of the Licensed Software that may affect dosing control; or (f) any loss or corruption of Licensee Data. |
| **Severity 2 (High)** | Material degradation of a key function of the Licensed Software, where no acceptable Workaround is available and dosing control continues to operate. Key functions include alarm management, set-point management, regulatory reporting and data collection from sensors and analyzers. |
| **Severity 3 (Medium)** | Impairment of a non-critical function of the Licensed Software, or impairment of a key function for which an acceptable Workaround is available. |
| **Severity 4 (Low)** | Minor defects, cosmetic issues, Documentation errors, and requests for information or assistance. |

**5.2 Response and Resolution Times.** Licensor shall meet the targets in the table below for each Incident. Each target is measured from the earlier of:

(a) the time the Incident is reported to Licensor through a channel described in Section 6.1; and

(b) the time the Incident is detected by Licensor's monitoring.

| Severity Level | Response | Workaround | Resolution | Coverage |
|---|---|---|---|---|
| Severity 1 | 30 minutes | 4 hours | 24 hours | 24 hours a day, 7 days a week |
| Severity 2 | 1 hour | 12 hours | 3 days | 24 hours a day, 7 days a week |
| Severity 3 | 4 Business Hours | 5 Business Days | 10 Business Days | Business Hours |
| Severity 4 | 1 Business Day | Not applicable | Next scheduled maintenance release | Business Hours |

**5.3 Continuous Effort.** For Severity 1 and Severity 2 Incidents, Licensor shall work continuously, using appropriately qualified personnel, until a Workaround is in place. Licensor shall then continue to work diligently until Resolution. Where the Incident affects a Licensed Site, Licensor shall make available by telephone a support engineer who is familiar with the deployment at that Licensed Site. That engineer shall be available to Licensee's site operations personnel throughout that period.

**5.4 On-Site Attendance.** This Section 5.4 applies to a Severity 1 Incident affecting the Site Components at a Licensed Site that has been neither Resolved nor made subject to a Workaround within eight (8) hours. At Licensee's request, Licensor shall dispatch a qualified field engineer to the affected Licensed Site without additional charge. The engineer shall arrive within twenty-four (24) hours after the request, subject to Licensee's site access rules.

**5.5 Status Updates.** Until Resolution, Licensor shall give Licensee's reporting contact status updates on each open Incident at the following minimum intervals:

(a) Severity 1: every hour;

(b) Severity 2: every four (4) hours;

(c) Severity 3: every two (2) Business Days; and

(d) Severity 4: weekly.

**5.6 Escalation.** Licensee may escalate an Incident through the levels in the table below if:

(a) a Response, Workaround or Resolution target is missed; or

(b) Licensee reasonably considers that the Incident is not being progressed with sufficient urgency.

Licensor shall ensure that the relevant individual engages with Licensee within the stated time.

| Level | Licensor Contact | Engagement Time |
|---|---|---|
| Level 1 | Support Duty Manager | 30 minutes (Severity 1 and 2); 4 Business Hours (other) |
| Level 2 | Director of Customer Support | 1 hour (Severity 1 and 2); 1 Business Day (other) |
| Level 3 | Vice President, Operations | 2 hours (Severity 1); 2 Business Days (other) |

Escalation under this Section 5.6 is an operational process. It is without prejudice to Section 18.2 of the Agreement.

**5.7 Root Cause Analysis.** Licensor shall deliver to Licensee a written root cause analysis:

(a) within five (5) Business Days after Resolution of each Severity 1 Incident; and

(b) within ten (10) Business Days after Resolution of each Severity 2 Incident.

Each root cause analysis shall:

(i) describe the Incident and its timeline;

(ii) identify its root cause;

(iii) describe its effect on each affected Licensed Site and on Licensee Data; and

(iv) set out the corrective and preventive actions taken or planned, with dates for completion.

**5.8 Security Incidents.** An Incident that is also a Security Incident is subject to Section 7.5 of the Agreement in addition to this Section 5.

## 6. SUPPORT CHANNELS AND CONTACTS

**6.1 Reporting Channels.** Licensee may report Incidents through any of the following:

(a) Licensor's 24x7 support telephone line, which shall be staffed by a live support engineer at all times for Severity 1 and Severity 2 Incidents;

(b) Licensor's web-based support portal; and

(c) email to Licensor's designated support address.

Severity 1 and Severity 2 Incidents should be reported by telephone and confirmed through the support portal. A report made only through the support portal or only by email still starts the measurement of Response time.

**6.2 Ticketing.** Licensor shall:

(a) log every Incident in its ticketing system;

(b) assign each Incident a unique reference number and its Severity Level; and

(c) give Licensee read access, through the support portal, to the status, history and correspondence of every ticket relating to Licensee.

**6.3 Contacts.** The operations and security contacts of each Party for the purposes of this Schedule are those designated in the Statement of Work, as updated from time to time by notice under Section 17.2 of the Agreement. Licensor shall maintain a current contact list for the support line, the support portal, the support email address and each escalation level in Section 5.6. Licensor shall notify Licensee of any change to that list at least five (5) Business Days in advance.

**6.4 Language and Personnel.** Support shall be provided in English. It shall be provided by personnel who are trained on the Licensed Software and familiar with the configuration deployed at the Licensed Sites.

## 7. BUSINESS CONTINUITY AND RECOVERY OBJECTIVES

**7.1 Recovery Objectives.** For the purposes of Section 19.3 of the Agreement, Licensor shall design, maintain and test its business continuity and disaster recovery plan for the Hosted Service to achieve:

(a) a recovery time objective of not more than **four (4) hours** from the declaration of a disaster to the restoration of the Hosted Service; and

(b) a recovery point objective of not more than **fifteen (15) minutes** of Licensee Data.

**7.2 Infrastructure.** Licensor shall host the Hosted Service in a primary data center and shall maintain a geographically separate secondary data center. Both data centers shall be located in the United States in accordance with Section 7.6 of the Agreement. Licensor shall replicate Licensee Data continuously between them.

**7.3 Backups.** Licensor shall:

(a) back up Licensee Data held in the Hosted Service at least daily;

(b) retain daily backups for at least thirty (30) days and monthly backups for at least twelve (12) months;

(c) encrypt all backups in accordance with Section 7.4 of the Agreement; and

(d) test restoration from backup at least quarterly.

**7.4 Site Data Buffering.** During any interruption of connectivity to the Hosted Service, the Site Components at each Licensed Site shall buffer locally all dosing, residual, alarm and operator action data generated during the interruption. They shall be able to do so for at least seventy-two (72) hours. When connectivity is restored, the Site Components shall transmit the buffered data to the Hosted Service without loss or duplication.

**7.5 Disaster Declaration.** Licensor shall notify Licensee within thirty (30) minutes after declaring a disaster affecting the Hosted Service. It shall provide status updates at least hourly until the Hosted Service is restored. Downtime during a disaster counts towards Availability in accordance with Section 3.

## 8. SERVICE CREDITS

**8.1 Availability Credits.** If Availability in any Measurement Period is below the Availability Service Level, Licensor shall provide a Service Credit equal to the percentage of the Monthly Recurring Fees shown in the table below:

| Availability in Measurement Period | Service Credit |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 15% |
| Less than 98.0% | 25% |

**8.2 Resolution Credits.** Licensor shall provide the following Service Credits where it fails to meet the Workaround or Resolution target in Section 5.2:

(a) for each Severity 1 Incident, five percent (5%) of the Monthly Recurring Fees; and

(b) for each Severity 2 Incident, two percent (2%) of the Monthly Recurring Fees.

A single Incident shall give rise to no more than one Service Credit under this Section 8.2.

**8.3 Site Component Credits.** For each failure of the Site Components at a Licensed Site to operate in accordance with Section 3.2, Licensor shall provide a Service Credit of five percent (5%) of the Monthly Recurring Fees. This Service Credit is in addition to any Service Credit under Section 8.2 for the same Incident.

**8.4 Monthly Limit.** The total Service Credits for any Measurement Period shall not exceed thirty-five percent (35%) of the Monthly Recurring Fees.

**8.5 Application.** Service Credits shall be applied against the next invoice for recurring Fees, or paid to Licensee, in accordance with Section 6.9 of the Agreement. On the relevant invoice, Licensor shall identify each Service Credit applied by reference to:

(a) the Measurement Period; and

(b) the service level failure to which it relates.

**8.6 Claim Not Required.** Service Credits accrue automatically on the basis of the monthly report delivered under Section 10.1. Licensee need not submit a claim. Licensee may consider that a Service Credit has been omitted or miscalculated. In that case, it may notify Licensor within ninety (90) days after receiving the relevant monthly report. The Parties shall then resolve the matter under Section 6.4 of the Agreement as if it were a disputed amount.

**8.7 Effect.** Service Credits have the effect stated in Section 12.4 of the Agreement.

## 9. PERSISTENT FAILURE

**9.1 Termination Right.** If Licensor fails to meet the Availability Service Level in any three (3) months within any rolling period of six (6) consecutive months, Licensee may terminate the Agreement in accordance with Section 14.2(b) of the Agreement. Termination may be in whole or in respect of any affected Licensed Site.

**9.2 Remediation Plan.** This Section 9.2 applies if Licensor:

(a) fails to meet the Availability Service Level in any two (2) consecutive Measurement Periods; or

(b) fails to meet the Resolution target for three (3) or more Severity 1 or Severity 2 Incidents in any Measurement Period.

In either case, within ten (10) Business Days after Licensee's request, Licensor shall deliver a written remediation plan. The plan shall describe the causes of the failures and the measures Licensor will take to prevent them from recurring. Licensor shall implement the plan in accordance with its timetable. Delivery of a remediation plan does not affect Licensee's rights under Section 9.1 or the Agreement.

## 10. REPORTING AND REVIEW

**10.1 Monthly Report.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a service report. The report shall set out, for that Measurement Period:

(a) Availability of the Hosted Service, with details of each period of Downtime and Excluded Downtime;

(b) each scheduled maintenance and Emergency Maintenance event, with its duration;

(c) the number of Incidents opened, Resolved and remaining open, by Severity Level and by Licensed Site;

(d) Licensor's performance against each Response, Workaround and Resolution target, identifying each target missed;

(e) the status of each root cause analysis and the related corrective actions;

(f) the Service Credits accrued, with the calculation; and

(g) any trend, risk or recurring issue that Licensor has identified.

**10.2 Quarterly Review.** The Parties' project managers shall meet at least once each calendar quarter, in person or by video conference. At each meeting they shall review:

(a) Licensor's performance under this Schedule;

(b) open Incidents;

(c) remediation plans;

(d) planned Updates and maintenance; and

(e) any proposed improvements to the support process.

**10.3 Annual Review.** At least once each contract year, the Parties shall review this Schedule in good faith. The review shall consider whether any service levels, Severity Level definitions or reporting requirements should be updated to reflect changes in the Licensed Software, the Licensed Sites or Licensee's operations. Any change shall take effect only in accordance with Section 13.

## 11. EXCLUSIONS

**11.1 Exclusions.** Licensor is not responsible for failing to meet a service level to the extent the failure is caused by any of the matters described in:

(a) Section 5.6 of the Agreement; or

(b) Section 3.5 of this Schedule.

**11.2 Licensee Delay.** Response, Workaround and Resolution times shall be suspended for any period during which Licensor cannot progress an Incident because Licensee has failed to provide access to a Licensed Site, or information or personnel, reasonably required to diagnose or correct the Incident. This suspension applies only if:

(a) Licensor made a reasonable request for that access, information or personnel; and

(b) Licensor promptly notified Licensee of the request and of its effect on the Incident.

**11.3 Burden.** Licensor bears the burden of demonstrating that an exclusion under this Section 11 applies.

## 12. LICENSEE RESPONSIBILITIES

**12.1 Cooperation.** Licensee shall:

(a) report Incidents promptly through the channels in Section 6.1, and provide the information reasonably available to it to help Licensor diagnose them;

(b) maintain the network connectivity, control-system interfaces and site infrastructure that Licensee is required to provide under the Statement of Work;

(c) make its operations contacts reasonably available while Severity 1 and Severity 2 Incidents are being diagnosed and corrected; and

(d) review and respond within a reasonable time to requests for approval of Updates to Site Components under Section 4.5, having regard to the Severity Level of any Incident the Update is intended to address.

**12.2 No Other Conditions.** Licensor's obligations under this Schedule are not conditional on Licensee's performance of its responsibilities under this Section 12, except to the extent provided in Section 11.2.

## 13. GENERAL

**13.1 Amendment.** This Schedule may be amended only in accordance with Section 19.8 of the Agreement.

**13.2 Notices.** Notices under this Schedule shall be given in accordance with Section 17.1 of the Agreement. Operational communications shall be given in accordance with Section 17.2 of the Agreement.

**13.3 Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 19.15 of the Agreement.

---

## SIGNATURES

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the date first written above.

**NALOUS PROCESS SYSTEMS, LLC**

By: ______________________________
Name: [●]
Title: [●]
Date: [●]

**BRATOUL AQUACHEM, INC.**

By: ______________________________
Name: [●]
Title: [●]
Date: [●]

---

*Document control: Nalous Draft v2 (February 13, 2026). Circulated to Bratoul Aquachem, Inc. for review. Version history: v1 (February 2, 2026) – initial Licensor draft; v2 (February 13, 2026) – revised to add Site Component credits (Section 8.3), the remediation plan trigger (Section 9.2) and site data buffering (Section 7.4).*