# SERVICE LEVEL SCHEDULE

## GalleyOps Platform: Availability, Incident Management and Service Credits

This Service Level Schedule (this "**Schedule**") is entered into as of November 3, 2025 between:

**PRIGIL SOFTWARE SYSTEMS, LLC**, a Delaware limited liability company ("**Prigil**"); and

**LAMEITH FLIGHT KITCHENS, INC.**, a New York corporation ("**Licensee**").

It is entered into under the Software License Agreement between Prigil and Licensee dated as of November 3, 2025 (the "**Agreement**").

## 1. INTRODUCTION AND DEFINITIONS

1.1 **Relationship to the Agreement.** This Schedule is the "Service Level Schedule" referred to in the Agreement and is governed by the Agreement. It sets out:

(a) the availability commitment referred to in Sections 5.2 and 14.3 of the Agreement;

(b) the incident severity levels and the response and resolution targets referred to in Sections 6.2 and 6.3 of the Agreement;

(c) the maintenance window and notice provisions referred to in Section 5.4 of the Agreement; and

(d) the service credits payable by Prigil if it fails to meet those commitments.

1.2 **Defined Terms.** Capitalised terms used but not defined in this Schedule have the meanings given in the Agreement. In this Schedule, the following terms have the meanings set out below:

"**Availability**" means the percentage calculated in accordance with Section 2.2.

"**Availability Commitment**" has the meaning given in Section 2.1.

"**Downtime**" means any period, measured in minutes, during which the Core Platform, or any Critical Function, is not available to Authorized Users at any of Licensee's kitchens. An Excluded Event does not count as Downtime. The Core Platform or a Critical Function is not available if:

(a) Authorized Users cannot log in to it;

(b) it does not respond to user requests within sixty (60) seconds; or

(c) it returns errors or incomplete results for transactions that conform to the Documentation.

"**Critical Function**" means each of the following functions of the Core Platform:

(a) generation and publication of production plans;

(b) generation of galley load lists and flight provisioning instructions;

(c) receipt and processing of airline flight schedule and passenger load feeds;

(d) galley inventory transactions, including barcode scanning transactions; and

(e) access to airline customer specifications and special meal requests.

"**Emergency Maintenance**" has the meaning given in Section 4.3.

"**Excluded Event**" has the meaning given in Section 3.1.

"**Incident**" means any Defect, Downtime or other event that disrupts, or is likely to disrupt, the normal operation of the Licensed Software. This includes any Security Incident affecting the availability of the Licensed Software.

"**Measurement Period**" means each calendar month during the Term. The first Measurement Period begins on the date on which Prigil first provides production access to the Core Platform for any kitchen. If a Measurement Period is less than a full calendar month, it is prorated.

"**Monthly Subscription Fee**" means one-twelfth (1/12) of the annual Subscription Fees payable for the Licensed Software for the Term year in which the relevant Measurement Period falls, including fees for any additional kitchens, facilities, optional modules and named users.

"**Resolution**" means, for an Incident, either the permanent correction of the Incident or the implementation of a Workaround, and "**Resolve**" and "**Resolved**" have corresponding meanings. Where an Incident is Resolved by a Workaround, Prigil's obligation to provide a permanent correction continues under Section 5.6.

"**Response**" means acknowledgement of an Incident by a qualified Prigil support engineer, either by telephone or through the ticketing portal. The acknowledgement must include confirmation of the Severity Level, a ticket reference and the name of the engineer assigned. An automated acknowledgement is not a Response.

"**Scheduled Maintenance**" has the meaning given in Section 4.1.

"**Service Credit**" means a credit calculated in accordance with Section 6.

"**Severity Level**" means the severity level of an Incident determined under Section 5.1. "**Severity 1**", "**Severity 2**", "**Severity 3**" and "**Severity 4**" refer to the corresponding Severity Levels.

"**Workaround**" means a temporary procedure or fix, acceptable to Licensee acting reasonably, that restores the affected functionality without material loss of performance and without imposing a material additional burden on Licensee's personnel.

1.3 **References.** References in this Schedule to Sections are to sections of this Schedule unless they refer expressly to the Agreement or the Statement of Work.

## 2. AVAILABILITY

2.1 **Availability Commitment.** Prigil shall ensure that the Core Platform, including each Critical Function, is available to Authorized Users at each of Licensee's kitchens for at least 99.5% of Operating Hours in each Measurement Period (the "**Availability Commitment**"). Any optional module ordered by Licensee is subject to the Availability Commitment from the date on which it is first made available in production.

2.2 **Calculation.** Availability for each Measurement Period is calculated as follows:

Availability (%) = ((Scheduled Minutes − Downtime Minutes) ÷ Scheduled Minutes) × 100

where:

(a) "**Scheduled Minutes**" means the total number of minutes of Operating Hours in the Measurement Period, less the number of minutes of Scheduled Maintenance carried out during Operating Hours in accordance with Section 4; and

(b) "**Downtime Minutes**" means the total number of minutes of Downtime occurring during Operating Hours in the Measurement Period.

2.3 **Partial Unavailability.** If Downtime affects one or more Critical Functions but not the entire Core Platform, or affects one or more kitchens but not all of them, the full period of that Downtime counts as Downtime Minutes. Downtime is not prorated by the number of functions, kitchens or Authorized Users affected.

2.4 **Measurement.** Prigil shall measure Availability using automated synthetic monitoring tools. The tools shall test the login process and each Critical Function at intervals of no more than one (1) minute, from at least two (2) monitoring locations outside the Hosted Environment and in different geographic regions of the continental United States. A period of Downtime begins at the earlier of:

(a) the first failed test recorded by Prigil's monitoring tools that is confirmed by a second consecutive failed test; and

(b) the time at which Licensee reports the Downtime to Prigil's support desk or emergency hotline.

Downtime ends when the Core Platform and all affected Critical Functions are again available and Prigil has notified Licensee that service is restored.

2.5 **Licensee Reports.** If Licensee's records of Downtime differ from Prigil's monitoring records, the parties shall review the records in good faith. Licensee's contemporaneous records, including support tickets, kitchen incident logs and screen captures, shall be taken into account. Prigil's monitoring records are not conclusive.

2.6 **Status Page.** Prigil shall maintain an online status page for the Licensed Software. The page shall show current service status and the status of any open Severity 1 or Severity 2 Incident, and shall be updated at least every thirty (30) minutes while such an Incident is open.

## 3. EXCLUSIONS

3.1 **Excluded Events.** Unavailability of the Core Platform does not count as Downtime to the extent caused by any of the following (each, an "**Excluded Event**"):

(a) Scheduled Maintenance performed in accordance with Section 4.1 and Section 4.2;

(b) failure of Licensee's own local network, internet connectivity, hardware or browsers at its facilities, to the extent not provided or specified by Prigil and not caused by Prigil;

(c) failure of an airline customer's flight schedule or passenger load feed to be transmitted to the Hosted Environment, where Prigil's interfaces are operating in accordance with the Specifications;

(d) use of the Licensed Software by Licensee in breach of Section 3.1 or Section 3.2 of the Agreement;

(e) suspension of an individual Authorized User by Prigil in accordance with Section 3.3 of the Agreement, or suspension of Licensee's access in accordance with Section 7.6 of the Agreement; or

(f) a Force Majeure Event, subject to Section 3.2.

3.2 **Limits on Exclusions.** The following are not Excluded Events:

(a) any failure of the Hosted Environment, of Prigil's subcontractors or of any Third-Party Component;

(b) any Emergency Maintenance;

(c) any Scheduled Maintenance that exceeds the window notified for it, as to the excess; and

(d) any failure of Prigil to implement its business continuity and disaster recovery plan in accordance with Section 5.5 of the Agreement.

3.3 **Burden.** Prigil bears the burden of showing that unavailability was caused by an Excluded Event.

## 4. MAINTENANCE

4.1 **Scheduled Maintenance.** Prigil may perform planned maintenance of the Hosted Environment, including the deployment of Updates, that requires the Core Platform to be unavailable ("**Scheduled Maintenance**"), only:

(a) during the weekly maintenance window of 23:30 on Tuesday to 02:30 on Wednesday, Eastern Time; or

(b) at another time agreed in writing in advance by Licensee's project manager or designated system administrator.

4.2 **Notice and Limits.** Prigil shall give Licensee at least five (5) Business Days' written notice of each Scheduled Maintenance event. The notice shall state the expected start time, duration and scope of the maintenance, and the release notes for any Update to be deployed. Scheduled Maintenance shall not exceed:

(a) three (3) hours in any single event; or

(b) eight (8) hours in total in any Measurement Period.

Any Scheduled Maintenance in excess of those limits counts as Downtime.

4.3 **Emergency Maintenance.** Prigil may perform unplanned maintenance that is necessary to address an imminent and material threat to the security, integrity or availability of the Hosted Environment ("**Emergency Maintenance**"). Prigil shall give Licensee as much advance notice of Emergency Maintenance as is reasonably practicable. It shall limit the Emergency Maintenance to the minimum scope and duration necessary. Emergency Maintenance counts as Downtime.

4.4 **Blackout Periods.** Licensee may designate up to six (6) blackout periods in each Term year, each of no more than seven (7) consecutive days, by giving Prigil at least thirty (30) days' written notice. A blackout period may cover, for example, peak holiday travel periods or the onboarding of a new airline customer. Prigil shall not perform Scheduled Maintenance or deploy Updates during a blackout period, except Emergency Maintenance or as agreed in writing by Licensee.

4.5 **Non-Production Environments.** Prigil shall deploy each major version release to Licensee's non-production environment at least ten (10) Business Days before deploying it to production, so that Licensee may test it.

## 5. INCIDENT MANAGEMENT

5.1 **Severity Levels.** Each Incident shall be assigned one of the following Severity Levels:

| Severity Level | Description |
|---|---|
| **Severity 1** | The Core Platform is unavailable at any kitchen, or any Critical Function is unusable or materially impaired at any kitchen, and no Workaround is available. Severity 1 also includes any Security Incident that affects, or is reasonably likely to affect, the availability or integrity of Licensee Data. |
| **Severity 2** | A Critical Function is degraded, or a non-critical function is unusable, in a way that materially affects Licensee's operations, but a Workaround is available or the Core Platform remains substantially usable. Severity 2 also includes any material defect in data passed through any interface. |
| **Severity 3** | A function of the Licensed Software does not operate in accordance with the Documentation, but the effect on Licensee's operations is minor or a reasonable Workaround is available. |
| **Severity 4** | A cosmetic defect, a documentation error, a request for information or a request for an enhancement. |

5.2 **Assignment of Severity.** Licensee shall assign the initial Severity Level when reporting an Incident, acting reasonably. Prigil may propose a different Severity Level, giving its reasons. Prigil shall continue to treat the Incident at the Severity Level assigned by Licensee until the parties agree a change. If the parties cannot agree, the matter shall be escalated under Section 8. An Incident shall be upgraded if its effect on Licensee's operations increases.

5.3 **Reporting Channels.** Licensee may report Incidents:

(a) by telephone, e-mail or the online ticketing portal to Prigil's support desk under Section 6.2 of the Agreement; and

(b) in the case of a Severity 1 Incident, at any time through Prigil's emergency hotline, which shall be staffed twenty-four (24) hours a day, seven (7) days a week.

Prigil shall also open a ticket for, and notify Licensee of, any Incident detected by Prigil's own monitoring tools, without waiting for a report from Licensee.

5.4 **Response and Resolution Targets.** Prigil shall Respond to and Resolve each Incident within the following periods, measured from the earlier of the time the Incident is reported by Licensee and the time it is detected by Prigil:

| Severity Level | Response | Resolution | Status Updates | Coverage |
|---|---|---|---|---|
| **Severity 1** | 30 minutes | 4 hours | Every 60 minutes until Resolved | 24 hours a day, 7 days a week |
| **Severity 2** | 2 hours | 1 Business Day | Every 4 hours until Resolved | Operating Hours |
| **Severity 3** | 1 Business Day | 10 Business Days | Weekly | Operating Hours |
| **Severity 4** | 2 Business Days | Next scheduled release, or as agreed | On request | Operating Hours |

5.5 **Conduct of Resolution.** For each Severity 1 Incident, Prigil shall:

(a) work continuously, with appropriately skilled personnel, until the Incident is Resolved;

(b) open a conference bridge with Licensee's designated contacts within the Response period; and

(c) escalate the Incident immediately to the contacts at the second level of the escalation matrix in Section 8.

For each Severity 2 Incident, Prigil shall work diligently on it during Operating Hours, and outside Operating Hours where reasonably necessary, until it is Resolved.

5.6 **Permanent Correction.** Where an Incident is Resolved by a Workaround, Prigil shall deliver a permanent correction:

(a) within ten (10) Business Days for a Severity 1 Incident;

(b) within twenty (20) Business Days for a Severity 2 Incident; and

(c) in the next scheduled maintenance release for a Severity 3 Incident.

5.7 **Root Cause Analysis.** Within five (5) Business Days after Resolution of each Severity 1 Incident, and of any Severity 2 Incident that Licensee reasonably requests, Prigil shall deliver a written root cause analysis. The analysis shall describe:

(a) the timeline of the Incident;

(b) its root cause;

(c) its effect on the Licensed Software and on Licensee Data;

(d) the actions taken to Resolve it; and

(e) the preventive measures that Prigil will implement, with target dates.

5.8 **Licensee Cooperation.** Licensee shall provide information reasonably requested by Prigil to diagnose an Incident, and shall make a contact available who can assist with diagnosis. In the case of a Severity 1 Incident, that contact shall be available at all times while the Incident is open. Prigil's targets are extended only to the extent that Prigil's performance is delayed by Licensee's failure to comply with this Section 5.8, and only after Prigil has promptly notified Licensee of that failure.

## 6. SERVICE CREDITS

6.1 **Availability Credits.** If Availability in any Measurement Period is less than the Availability Commitment, Prigil shall credit Licensee the following percentage of the Monthly Subscription Fee for that Measurement Period:

| Availability in the Measurement Period | Service Credit (% of Monthly Subscription Fee) |
|---|---|
| Less than 99.5% but at least 99.0% | 5% |
| Less than 99.0% but at least 98.0% | 10% |
| Less than 98.0% but at least 97.0% | 15% |
| Less than 97.0% | 25% |

6.2 **Resolution Credits.** In addition to any credit under Section 6.1, for each Incident that Prigil fails to Resolve within the Resolution period in Section 5.4, Prigil shall credit Licensee:

(a) for a Severity 1 Incident, 3% of the Monthly Subscription Fee, plus a further 3% for each additional period of four (4) hours, or part of such a period, by which Resolution is late; and

(b) for a Severity 2 Incident, 1% of the Monthly Subscription Fee, plus a further 1% for each additional Business Day, or part of a Business Day, by which Resolution is late.

6.3 **Response Credits.** For each Severity 1 Incident to which Prigil fails to Respond within the Response period in Section 5.4, Prigil shall credit Licensee 1% of the Monthly Subscription Fee.

6.4 **Maximum Credits.** The total Service Credits payable for any Measurement Period under this Section 6 shall not exceed thirty-five percent (35%) of the Monthly Subscription Fee for that Measurement Period.

6.5 **Reporting and Application.** Prigil shall calculate the Service Credits due for each Measurement Period and show them in the monthly report under Section 7.1. Prigil shall apply each Service Credit against the next invoice for Subscription Fees issued after the end of the Measurement Period. Licensee is not required to request a Service Credit in order to receive it. If no further invoice is to be issued, for example because the Agreement has expired or terminated, Prigil shall pay the amount of the Service Credit to Licensee within thirty (30) days after the end of the Measurement Period.

6.6 **Disputed Credits.** If Licensee believes that a Service Credit has been omitted or miscalculated, Licensee may notify Prigil within sixty (60) days after receipt of the relevant monthly report. The parties shall resolve the matter in accordance with Section 2.5 and, failing agreement, Section 19.3 of the Agreement. Licensee may deduct any Service Credit that is due but not applied from any amount it owes Prigil, in accordance with Section 7.4 of the Agreement.

6.7 **Nature of Credits.** Service Credits are a price adjustment reflecting the reduced value of the services. They are not a penalty. In accordance with Section 5.2 of the Agreement, Service Credits are without prejudice to Licensee's other rights and remedies. Under Section 12.2 of the Agreement, amounts paid as Service Credits are treated as direct damages.

## 7. REPORTING AND REVIEW

7.1 **Monthly Report.** Within ten (10) Business Days after the end of each Measurement Period, Prigil shall deliver to Licensee a written service level report. The report shall set out:

(a) Availability for the Measurement Period, for the Core Platform as a whole and for each Critical Function;

(b) each period of Downtime, with its start and end time, its duration, the kitchens and Critical Functions affected, and its cause;

(c) each Scheduled Maintenance and Emergency Maintenance event, with its start and end time;

(d) the number of Incidents opened and Resolved, by Severity Level;

(e) Prigil's performance against each Response and Resolution target, identifying each Incident for which a target was missed;

(f) the status of all open Incidents, permanent corrections and root cause analysis actions;

(g) the Service Credits due for the Measurement Period, with supporting calculations; and

(h) Availability for each of the preceding eleven (11) Measurement Periods.

7.2 **Raw Data.** On Licensee's request, Prigil shall provide the underlying monitoring data and support ticket records for any Measurement Period, in a commonly used, machine-readable format.

7.3 **Quarterly Service Reviews.** At each quarterly review under Section 6.4 of the Agreement, the parties shall review:

(a) service performance over the preceding quarter;

(b) trends in Incidents and their root causes;

(c) capacity in the Hosted Environment against the volumes described in the Statement of Work;

(d) planned Updates and Scheduled Maintenance; and

(e) any service improvement plan in effect under Section 7.4.

7.4 **Service Improvement Plan.** If Prigil fails to meet the Availability Commitment in any Measurement Period, or fails to meet the Resolution target for two (2) or more Severity 1 Incidents in any rolling three (3) month period, Prigil shall deliver a written service improvement plan within ten (10) Business Days after Licensee's request. The plan shall identify the causes of the failure and the corrective actions, with target dates. Prigil shall implement the plan at its own cost and report on its progress in each monthly report until the plan is complete. Delivery or implementation of a service improvement plan does not affect Licensee's right to Service Credits or its rights under Section 9.

## 8. ESCALATION

8.1 **Escalation Matrix.** Each party shall maintain the following escalation contacts for Incidents and service level matters:

| Level | Prigil | Licensee |
|---|---|---|
| Level 1 | Support desk and emergency hotline | Designated system administrator at the affected kitchen |
| Level 2 | Customer success manager and Support Operations Manager | Gregory P. Lindqvist, Director of Kitchen Systems |
| Level 3 | Vice President, Customer Operations | Chief Operating Officer |
| Level 4 | Chief Executive Officer | President and Chief Executive Officer |

8.2 **Escalation Triggers.** An Incident shall be escalated to the next level:

(a) for a Severity 1 Incident, if it is not Resolved within two (2) hours after Response, and again if it is not Resolved within the Resolution period; and

(b) for a Severity 2 Incident, if it is not Resolved within the Resolution period.

Either party may also escalate any Incident, or any disagreement about a Severity Level or a Service Credit, at any time by notice to the other party's contact at the next level.

8.3 **Contact Details.** Each party shall give the other written details of its escalation contacts, including names, telephone numbers and e-mail addresses. Each party shall notify the other promptly of any change. Notice by e-mail is sufficient for the purposes of this Section 8.3.

## 9. CHRONIC FAILURE

9.1 **Termination Right.** In addition to the termination right in Section 14.3 of the Agreement for failure to meet the Availability Commitment in any three (3) months within any rolling twelve (12) month period, Licensee may terminate the Agreement by written notice to Prigil if:

(a) Availability is less than 97.0% in any single Measurement Period; or

(b) Prigil fails to meet the Resolution target for three (3) or more Severity 1 Incidents in any rolling six (6) month period.

9.2 **Exercise.** Licensee may exercise a termination right under Section 9.1 by giving notice within ninety (90) days after the end of the Measurement Period in which the relevant event occurs. Termination under this Section 9 is a termination under Section 14.3 of the Agreement, and Sections 15.2 and 15.3 of the Agreement apply.

## 10. DATA BACKUP AND RECOVERY

10.1 **Backup.** In accordance with Section 5.5 of the Agreement, Prigil shall back up all Licensee Data at least daily and shall replicate transaction logs at least every fifteen (15) minutes. Backups shall be stored in a geographically separate facility in the continental United States. Prigil shall retain daily backups for at least thirty-five (35) days and monthly backups for at least twelve (12) months.

10.2 **Recovery Objectives.** If a disaster affects the primary Hosted Environment, Prigil shall restore the Core Platform and the Critical Functions in its recovery environment within four (4) hours after the disaster is declared (the recovery time objective). Data loss shall not exceed fifteen (15) minutes of transactions (the recovery point objective).

10.3 **Testing.** Prigil shall test its ability to meet the recovery objectives in Section 10.2 at least annually, as part of the testing required by Section 5.5 of the Agreement. It shall report the results to Licensee on request. If a test shows that a recovery objective was not met, Prigil shall remedy the deficiency and repeat the relevant part of the test within sixty (60) days.

10.4 **Restoration Requests.** On Licensee's request, Prigil shall restore specified Licensee Data from backup within one (1) Business Day, at no additional charge, up to four (4) times in each Term year. Additional restorations are chargeable at the rates in Section 4.4(d) of the Statement of Work, unless the restoration is needed because of an act or omission of Prigil.

## 11. GENERAL

11.1 **Agreement Terms.** Except as expressly stated in this Schedule, all terms of the Agreement apply to this Schedule.

11.2 **Notices.** Notices under this Schedule shall be given in accordance with Section 19.5 of the Agreement, except that routine operational communications may be given by e-mail. These include Incident reports, Severity Level discussions, monthly reports and maintenance notices.

11.3 **Changes to Monitoring.** Prigil may change its monitoring tools or monitoring locations on thirty (30) days' written notice to Licensee. No change shall reduce the frequency or coverage of monitoring described in Section 2.4.

11.4 **Amendment.** This Schedule may be amended only by a written instrument signed by authorized representatives of both parties that refers to this Schedule, in accordance with Section 19.10 of the Agreement.

11.5 **Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 19.15 of the Agreement.

IN WITNESS WHEREOF, the parties have executed this Service Level Schedule as of the date first written above.

**PRIGIL SOFTWARE SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Okonkwo-Hale
Title: Chief Executive Officer
Date: November 3, 2025

**LAMEITH FLIGHT KITCHENS, INC.**

By: ______________________________
Name: Theresa M. Vaillancourt
Title: President and Chief Executive Officer
Date: November 3, 2025