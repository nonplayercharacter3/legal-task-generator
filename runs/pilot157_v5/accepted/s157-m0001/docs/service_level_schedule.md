# SERVICE LEVEL SCHEDULE

## TemperPath Licensed Software and Support Services

This Service Level Schedule (this "**Schedule**") is entered into as of March 1, 2025 by and between **Preral Fabrication Software, LLC**, a Delaware limited liability company ("**Licensor**"), and **Fumar Architectural Glass, Inc.**, a Pennsylvania corporation ("**Licensee**").

This Schedule is the Service Level Schedule referred to in the Software License Agreement between Licensor and Licensee dated as of March 1, 2025 (the "**Agreement**"). It forms part of the contract between the Parties under the Agreement.

## 1. SCOPE AND DEFINITIONS

**1.1 Scope.** This Schedule sets out the following commitments that Licensor makes under Section 6.2 of the Agreement:

(a) the availability commitment for the Licensed Software;

(b) the response-time and resolution-time commitments for the Support Services;

(c) the service credits payable when those commitments are not met; and

(d) the related reporting, maintenance, disaster recovery and business continuity obligations.

This Schedule applies throughout the Term.

**1.2 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. In addition, the following terms have these meanings:

"**Availability**" and "**Available**" have the meanings given in Section 2.2.

"**Excluded Downtime**" has the meaning given in Section 2.3.

"**Incident**" means any Error, failure, interruption or degradation of the Licensed Software, or any other request for assistance, reported to Licensor under Section 3 or detected by Licensor.

"**Licensee Infrastructure**" means the servers, operating systems, database software, storage, network equipment, internet and telecommunications connectivity, workstations, plant-floor terminals, label printers, barcode scanners and other hardware and software provided or maintained by or for Licensee. Licensee Infrastructure does not include the Licensed Software, the Equipment Interfaces or any Third-Party Components.

"**Monitoring Agent**" means the monitoring software component supplied by Licensor as part of the Licensed Software. It records the operational status of the Production Instance and reports it to the Support Portal.

"**Production Hours**" means 5:00 a.m. to 11:00 p.m. local time at the relevant Licensed Site, Monday through Saturday, excluding New Year's Day, Memorial Day, Independence Day, Labor Day, Thanksgiving Day and Christmas Day.

"**Production Instance**" means the production instance of the Licensed Software described in Part 4 of Exhibit B to the Agreement, including the Equipment Interfaces deployed in production.

"**Resolution**" means the permanent correction of an Incident in the Production Instance, by code fix, Update or configuration change, so that the affected functionality performs in material conformity with the Documentation. "**Resolve**" and "**Resolved**" have corresponding meanings.

"**Response**" means a substantive reply to Licensee from a qualified Licensor support engineer who has reviewed the Incident. The reply must acknowledge the Incident, confirm its Severity Level and state the initial diagnostic steps being taken. An automated acknowledgment is not a Response.

"**Scheduled Maintenance**" has the meaning given in Section 8.1.

"**Service Credit**" means a credit calculated in accordance with Section 6.

"**Severity Level**" means the classification of an Incident under Section 4.

"**Support Portal**" means Licensor's web-based support portal through which Licensee may log, track and update Incidents.

"**Workaround**" means a temporary procedure, configuration change or patch that restores the affected functionality, or substantially mitigates the effect of the Incident on Licensee's operations, pending Resolution. A procedure that requires Licensee to perform the affected function manually outside the Licensed Software is not a Workaround for a Severity 1 Incident unless Licensee agrees in writing.

## 2. AVAILABILITY

**2.1 Monthly Availability Commitment.** Licensor shall ensure that the Production Instance is Available for not less than 99.7% of each calendar month (the "**Monthly Availability Commitment**").

**2.2 Measurement.** The Production Instance is "**Available**" during any minute in which Authorized Users at the Licensed Sites can do both of the following:

(a) log in to the Licensed Software and use the core functions of each licensed module listed in Part 1 of Exhibit B to the Agreement, in material conformity with the Documentation; and

(b) exchange data through the Equipment Interfaces with the connected cutting tables, tempering furnaces, laminating lines and insulating-glass lines.

"**Availability**" for a calendar month is calculated as follows and expressed as a percentage:

> Availability = ((Total Minutes − Excluded Downtime − Unavailable Minutes) ÷ (Total Minutes − Excluded Downtime)) × 100

In this formula:

- "**Total Minutes**" means the total number of minutes in the calendar month; and
- "**Unavailable Minutes**" means the number of minutes in the calendar month, other than Excluded Downtime, during which the Production Instance is not Available.

A module or Equipment Interface that is unavailable makes the Production Instance not Available for that period, even if other modules remain usable.

**2.3 Excluded Downtime.** The following periods ("**Excluded Downtime**") are excluded from the calculation of Availability:

(a) Scheduled Maintenance conducted in accordance with Section 8;

(b) unavailability caused by a failure of Licensee Infrastructure, unless the failure was caused by the Licensed Software, an Update or an act or omission of Licensor personnel;

(c) unavailability caused by Licensee's modification of the Licensed Software or its configuration in a manner not permitted by the Documentation, or caused by Licensee's failure to install, within thirty (30) days after Licensor makes it available, an Update that Licensor has notified Licensee in writing is required to correct the cause of the unavailability;

(d) unavailability caused by the failure of fabrication equipment or its control systems, other than a failure of the Equipment Interfaces themselves; and

(e) unavailability resulting from a force majeure event under Section 16.8 of the Agreement, except to the extent Licensor's disaster recovery and business continuity obligations under Section 9 are designed to address the event.

Third-Party Components are part of the Licensed Software for the purposes of this Schedule. Their failure is not Excluded Downtime.

**2.4 Monitoring.** Licensor shall supply and support the Monitoring Agent as part of the Licensed Software. Licensee shall permit the Monitoring Agent to report status data to the Support Portal through the remote-access methods approved by Licensee under Section 7.3 of the Agreement. The Monitoring Agent shall transmit only operational status, performance and log data. It shall not transmit Licensee Data other than system identifiers reasonably necessary to diagnose Incidents.

**2.5 Records Used to Measure Availability.** Availability shall be measured using the Monitoring Agent records, the Incident records in the Support Portal and any records Licensee provides. If the Monitoring Agent is not operating, Availability shall be measured using the Support Portal records and Licensee's records. If the Parties disagree about the measurement, the dispute shall be resolved under Section 11.

## 3. SUPPORT HOURS AND CHANNELS

**3.1 Support Hours.** Licensor shall provide Support Services as follows:

(a) for Severity 1 Incidents, twenty-four (24) hours a day, seven (7) days a week, including holidays; and

(b) for all other Incidents, during Production Hours.

**3.2 Support Channels.** Licensee may report Incidents through any of the following channels:

(a) the Support Portal, at any time;

(b) Licensor's dedicated toll-free support telephone line, staffed by qualified support engineers during the hours stated in Section 3.1; and

(c) email to Licensor's designated support address, at any time.

Severity 1 Incidents should be reported by telephone. Licensee should then log the Incident in the Support Portal when reasonably practicable.

**3.3 Timing.** Each Incident is time-stamped when it is first reported by any of the channels in Section 3.2, or when Licensor first detects it, whichever is earlier. Response and resolution times run from that time stamp.

**3.4 Support Contacts.** Licensee may designate up to ten (10) named support contacts who are authorized to report Incidents and receive updates. Licensee may change its designated contacts by notice through the Support Portal. Licensor shall accept Severity 1 reports from any Authorized User who identifies the affected Licensed Site.

**3.5 Language and Personnel.** Licensor shall provide Support Services in English. Each support engineer shall be trained on the Licensed Software and on the Equipment Interfaces for the equipment identified in Exhibit B to the Agreement. Severity 1 and Severity 2 Incidents involving Equipment Interfaces shall be assigned to an engineer with specific knowledge of the affected interface.

## 4. SEVERITY LEVELS

**4.1 Classification.** Licensee shall assign a Severity Level to each Incident when it is reported, in accordance with the following definitions:

| Severity Level | Definition |
|---|---|
| **Severity 1 (Critical)** | The Production Instance, or any licensed module, is not Available, or an Incident prevents or materially halts production on any cutting, tempering, laminating or insulating-glass line at a Licensed Site. Examples: failure of an Equipment Interface to transmit cutting plans or furnace load plans; inability to enter or release orders; corruption or loss of production data. |
| **Severity 2 (High)** | An Incident materially impairs a significant function of the Licensed Software or materially degrades production throughput, but production can continue at reduced capacity or with substantial manual intervention. Examples: incorrect autoclave scheduling outputs; insulating-glass labels printing incorrect order or unit identifiers; cutting-optimization results materially worse than the configured parameters should produce. |
| **Severity 3 (Medium)** | An Incident impairs a non-critical function or causes inconvenience, but does not materially affect production, order processing or shipment. Examples: errors in non-critical reports; performance degradation not affecting plant-floor operations; a defect for which a reasonable Workaround exists. |
| **Severity 4 (Low)** | A cosmetic defect, documentation error, general question or request for information or enhancement that does not affect the operation of the Licensed Software. |

**4.2 Reclassification.** Licensor may propose a different Severity Level if it reasonably believes the Incident has been misclassified. It must give its reasons when it does so. Licensee's classification applies until the Parties agree otherwise. If the Parties do not agree within two (2) hours for a Severity 1 Incident, or within one (1) Business Day for any other Incident, the matter shall be escalated under Section 11. When a Workaround is implemented, an Incident may be reclassified to a lower Severity Level with Licensee's agreement. That agreement shall not be unreasonably withheld. Reclassification does not stop Licensor's obligation to Resolve the Incident within the resolution time applicable to the original Severity Level, measured from the original time stamp.

**4.3 Use of Severity Levels for Acceptance.** These Severity Level definitions also apply to the classification of issues found during acceptance testing under any Statement of Work.

## 5. RESPONSE, WORKAROUND AND RESOLUTION TIMES

**5.1 Targets.** Licensor shall meet the following targets for each Incident:

| Severity Level | Response | Workaround | Resolution | Status Updates |
|---|---|---|---|---|
| Severity 1 | 30 minutes, at any time | 4 hours, at any time | 24 hours, at any time | Every 60 minutes until a Workaround is in place, then every 4 hours until Resolved |
| Severity 2 | 2 Production Hours | 1 Business Day | 5 Business Days | Every 4 Production Hours until a Workaround is in place, then daily until Resolved |
| Severity 3 | 1 Business Day | 10 Business Days | 30 days, or the next maintenance release, if earlier | Weekly |
| Severity 4 | 2 Business Days | Not applicable | Next maintenance release, or as agreed for enhancement requests | On request |

**5.2 Continuous Effort.** For Severity 1 Incidents, Licensor shall work continuously, twenty-four (24) hours a day, until a Workaround is implemented. It shall then work diligently during Production Hours until the Incident is Resolved. For Severity 2 Incidents, Licensor shall work diligently during Production Hours until the Incident is Resolved.

**5.3 On-Site Attendance.** Licensor may be unable to implement a Workaround for a Severity 1 Incident by remote access within the Workaround time. In that case, at Licensee's request, Licensor shall send a qualified engineer to the affected Licensed Site as soon as reasonably practicable, and in any event within twenty-four (24) hours after Licensee's request. Licensor bears the cost of that attendance and the related travel expenses. While on site, Licensor personnel shall comply with Section 5.4 of the Agreement.

**5.4 Root Cause Analysis.** Within five (5) Business Days after Resolving a Severity 1 Incident, or a Severity 2 Incident that recurs within thirty (30) days, Licensor shall deliver a written root cause analysis to Licensee. It shall describe:

(a) the cause of the Incident;

(b) the actions taken to Resolve it; and

(c) the measures Licensor will take to prevent it from recurring, with target dates.

**5.5 Closure.** An Incident is closed when Licensor has Resolved it and Licensee has confirmed the Resolution. Licensee's confirmation shall not be unreasonably withheld. If Licensee does not respond within five (5) Business Days after Licensor's notice that an Incident has been Resolved, the Incident is treated as closed. Licensee may reopen it if the Incident recurs within thirty (30) days.

**5.6 Measurement Periods.** Compliance with the targets in Section 5.1 is measured each calendar month. The measurement covers each Incident whose applicable target time expires in that month.

## 6. SERVICE CREDITS

**6.1 Monthly Fee Basis.** For purposes of this Section 6, the "**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee for the Contract Year in which the relevant calendar month falls.

**6.2 Availability Credits.** If Availability in any calendar month is below the Monthly Availability Commitment, Licensor shall credit Licensee the following percentage of the Monthly Fee:

| Availability in the Calendar Month | Service Credit |
|---|---|
| Below 99.7% but at least 99.0% | 5% |
| Below 99.0% but at least 98.0% | 10% |
| Below 98.0% but at least 97.0% | 15% |
| Below 97.0% | 25% |

**6.3 Response and Resolution Credits.** Licensor shall credit Licensee the following percentages of the Monthly Fee for the calendar month in which the relevant failure occurs:

(a) **Severity 1 Response.** 2% for each Severity 1 Incident for which Licensor fails to meet the Response time.

(b) **Severity 1 Workaround or Resolution.** 5% for each Severity 1 Incident for which Licensor fails to meet the Workaround or Resolution time. An additional 2% applies for each further complete period of twenty-four (24) hours that passes without a Workaround or Resolution, as applicable.

(c) **Severity 2 Response, Workaround or Resolution.** 2% for each Severity 2 Incident for which Licensor fails to meet the Response, Workaround or Resolution time.

(d) **Severity 3 Resolution.** 0.5% for each Severity 3 Incident for which Licensor fails to meet the Resolution time, up to a maximum of 2% in any calendar month.

**6.4 Monthly Maximum.** The total Service Credits for any calendar month shall not exceed thirty-five percent (35%) of the Monthly Fee. Credits above that amount are not carried forward.

**6.5 Claiming and Application.** Service Credits are calculated by Licensor and shown in the monthly service report delivered under Section 10.1. They do not depend on a claim by Licensee. Licensee may notify Licensor of any Service Credit it believes is due but not shown in a monthly service report. It must do so within ninety (90) days after it receives that report. Service Credits shall be applied in accordance with Section 4.8 of the Agreement.

**6.6 Nature of Service Credits.** Service Credits are a price adjustment that reflects the reduced value of the Licensed Software and Support Services received. They are not a penalty. Service Credits are without prejudice to Licensee's other rights and remedies under the Agreement, including Licensee's rights under Sections 12.3 and 13.2 of the Agreement and under Section 7 of this Schedule. If Licensee recovers damages for a failure for which it has received a Service Credit, the Service Credit shall be deducted from those damages.

## 7. CHRONIC FAILURE

**7.1 Chronic Failure Events.** Each of the following is a "**Chronic Failure**":

(a) Availability below the Monthly Availability Commitment in any three (3) calendar months within any period of six (6) consecutive calendar months;

(b) Availability below 97.0% in any single calendar month;

(c) four (4) or more Severity 1 Incidents in any period of three (3) consecutive calendar months; or

(d) Licensor's failure to meet the Resolution time for three (3) or more Severity 1 or Severity 2 Incidents in any period of three (3) consecutive calendar months.

**7.2 Remediation Plan.** Within ten (10) Business Days after a Chronic Failure, Licensor shall deliver a written remediation plan to Licensee. The plan shall describe the causes of the Chronic Failure and the corrective actions Licensor will take, with target dates. The plan shall be reviewed at a meeting under Section 10.2 held within five (5) Business Days after delivery. Licensor shall implement the plan at its own cost.

**7.3 Material Breach.** A Chronic Failure constitutes a material breach of the Agreement for the purposes of Section 12.3 of the Agreement.

## 8. SCHEDULED MAINTENANCE

**8.1 Scheduled Maintenance.** "**Scheduled Maintenance**" means planned downtime of the Production Instance that meets all of the following conditions:

(a) it is needed to install an Update or carry out other maintenance that Licensor requires;

(b) Licensor notifies Licensee in writing at least ten (10) Business Days in advance, describing the work and its expected duration;

(c) it occurs outside Production Hours, unless Licensee agrees otherwise in writing; and

(d) Licensee has approved it in writing in accordance with Section 4.3 of the Statement of Work, where that section applies, or otherwise under this Section 8.

**8.2 Limits.** Scheduled Maintenance shall not exceed eight (8) hours in any calendar month. Any downtime beyond eight (8) hours, or beyond the notified duration, is not Excluded Downtime.

**8.3 Emergency Maintenance.** Licensor may need to carry out urgent maintenance to correct a Severity 1 Incident or a security vulnerability. It may do so with less notice than Section 8.1 requires, but only with the prior approval of Licensee's designated support contact. That approval may be given by telephone and confirmed by email. Downtime for emergency maintenance is not Excluded Downtime unless Licensee agrees in writing.

**8.4 Updates.** Licensor shall deliver Updates in accordance with Section 6.1 of the Agreement. Each Update shall come with release notes. Each major version release shall also come with installation instructions and a rollback procedure. Before Licensor makes an Update generally available, Licensor shall test it against the Equipment Interfaces for the equipment models identified in Exhibit B to the Agreement. Licensee may first install any Update in its test instance. Licensee is not required to install an Update in the Production Instance during the period from November 1 through December 15 of any year, unless the Update is needed to correct a Severity 1 Incident or a security vulnerability.

## 9. DISASTER RECOVERY AND BUSINESS CONTINUITY

**9.1 Licensor Plan.** Licensor shall maintain a written disaster recovery and business continuity plan throughout the Term. The plan shall cover:

(a) Licensor's support operations;

(b) its software build, release and distribution systems;

(c) its source code repositories; and

(d) the systems that support the Support Portal and the Monitoring Agent.

Licensor shall test the plan at least once in each Contract Year. Upon request, it shall give Licensee a summary of the test results and of any corrective actions.

**9.2 Continuity of Support.** If a disaster or other event disrupts Licensor's primary support operations, Licensor shall restore the Support Services within four (4) hours. During any such disruption, it shall continue to meet the Severity 1 Response and Workaround times from alternate facilities or personnel.

**9.3 Recovery Assistance.** The Production Instance is hosted on Licensee Infrastructure. If that infrastructure becomes unavailable through a disaster or similar event, Licensor shall help Licensee restore the Production Instance to replacement infrastructure designated by Licensee. Licensor's assistance shall include the following:

(a) providing installation media, license keys and configuration guidance within four (4) hours after Licensee's request;

(b) providing remote engineering assistance continuously until the Production Instance is restored; and

(c) re-commissioning the Equipment Interfaces.

Licensor shall provide this assistance at no additional charge for up to forty (40) engineering hours for each event. Beyond that, Licensor shall charge the hourly rates in the applicable Statement of Work or, if there are none, its then-current professional services rates.

**9.4 Recovery Documentation.** Within sixty (60) days after the final Go-Live under the Statement of Work, Licensor shall deliver to Licensee documentation describing the following:

(a) the procedures for backing up and restoring the Production Instance and its database;

(b) the recommended backup frequency; and

(c) the steps needed to restore the Production Instance and Equipment Interfaces to replacement infrastructure.

Licensor shall update this documentation whenever a major version release materially changes those procedures.

**9.5 Source Code Security.** Licensor shall keep at least one complete, current and secure copy of the source code for the Licensed Software and the Equipment Interfaces, with the build tools and documentation needed to compile it. This copy shall be stored at a location geographically separate from Licensor's primary development facility.

## 10. REPORTING AND SERVICE REVIEWS

**10.1 Monthly Service Report.** Within ten (10) Business Days after the end of each calendar month, Licensor shall deliver a written service report to Licensee. The report shall state:

(a) the Availability achieved in the month, the Unavailable Minutes and each period of Excluded Downtime, with the basis for treating it as Excluded Downtime;

(b) the number of Incidents reported, Resolved and open, by Severity Level and by Licensed Site;

(c) Licensor's performance against each target in Section 5.1;

(d) the Service Credits due for the month and the cumulative Service Credits for the Contract Year;

(e) any Chronic Failure and the status of any remediation plan; and

(f) Updates released and Scheduled Maintenance performed or planned.

**10.2 Service Review Meetings.** The Parties' designated service managers shall meet each month to review the monthly service report, open Incidents, trends and planned Updates. The meetings may be held by videoconference. Senior representatives of each Party shall also meet each calendar quarter to review overall service performance, the product roadmap for the Licensed Software and any proposed changes to this Schedule.

**10.3 Service Managers.** Each Party shall designate a service manager within thirty (30) days after the Effective Date. Each Party shall notify the other in writing of any change in its service manager.

## 11. ESCALATION

**11.1 Escalation Path.** If an Incident is not progressing within the targets in Section 5.1, or if the Parties disagree about a Severity Level, a measurement or a Service Credit, either Party may escalate the matter in the following order:

| Level | Licensor | Licensee |
|---|---|---|
| 1 | Support Team Lead | Designated support contact |
| 2 | Director of Customer Support | Service manager |
| 3 | Vice President, Customer Operations | Vice President, Operations |
| 4 | Chief Executive Officer | President and Chief Executive Officer |

**11.2 Timing.** For a Severity 1 Incident, escalation to Level 2 occurs automatically if the Workaround time is missed. Escalation to Level 3 occurs automatically if the Workaround time is missed by more than four (4) hours. For all other matters, each level has two (2) Business Days to resolve the matter before either Party may escalate it to the next level.

**11.3 Disputes.** A dispute not resolved at Level 4 within five (5) Business Days may be pursued under Section 16.3 of the Agreement. Escalation under this Section 11 does not relieve Licensor of its obligations to Respond to and Resolve Incidents within the applicable targets.

## 12. LICENSEE RESPONSIBILITIES

**12.1 Cooperation.** To support Licensor's performance under this Schedule, Licensee shall use reasonable efforts to do the following:

(a) report Incidents with enough information for Licensor to begin diagnosis, including the affected Licensed Site, module, equipment and error messages;

(b) make knowledgeable personnel available to help Licensor diagnose and correct Incidents;

(c) provide Licensor with remote access to the Production Instance through the methods approved under Section 7.3 of the Agreement;

(d) maintain Licensee Infrastructure in accordance with the hardware and infrastructure specification in the solution design document under the Statement of Work; and

(e) perform regular backups of the Production Instance in accordance with the documentation delivered under Section 9.4.

**12.2 Effect of Non-Performance.** Licensee's failure to perform a responsibility in Section 12.1 excuses Licensor's failure to meet a target in this Schedule only if both of the following apply:

(a) Licensee's failure directly caused Licensor's failure; and

(b) Licensor promptly notified Licensee of Licensee's failure.

In that case, Licensor is excused only for the period of delay caused by Licensee's failure.

## 13. GENERAL

**13.1 Amendment.** This Schedule may be amended only by a written instrument that refers to this Schedule and is signed by authorized representatives of both Parties, in accordance with Section 16.5 of the Agreement.

**13.2 Annual Review.** At the quarterly review meeting held nearest to each anniversary of the Effective Date, the Parties shall review whether the targets and Severity Level definitions in this Schedule remain appropriate to Licensee's operations. Any change agreed by the Parties takes effect only upon an amendment under Section 13.1.

**13.3 Counterparts; Electronic Signatures.** This Schedule may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by PDF or through a recognized electronic signature platform are effective as originals.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have executed this Service Level Schedule as of the date first written above.

**PRERAL FABRICATION SOFTWARE, LLC**

By: ______________________________
Name: Gregory T. Halvorsen
Title: Chief Executive Officer

**FUMAR ARCHITECTURAL GLASS, INC.**

By: ______________________________
Name: Delia M. Fumar
Title: President and Chief Executive Officer