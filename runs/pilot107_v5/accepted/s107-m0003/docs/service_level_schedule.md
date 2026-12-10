# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this "**Schedule**") is entered into as of February 1, 2025 by and between **Baikeix Genomics Software, LLC**, a Delaware limited liability company ("**Licensor**"), and **Raigour Seed Genetics, Inc.**, a Delaware corporation ("**Licensee**"). It is entered into in connection with the Software License Agreement between Licensor and Licensee dated as of February 1, 2025 (the "**Agreement**").

This Schedule is the "Service Level Schedule" referred to in the Agreement. Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement.

## 1. SCOPE AND PURPOSE

1.1 **Purpose.** This Schedule sets out:

(a) the availability commitments for the Platform;

(b) the support tiers, severity levels and response and resolution targets for the Platform;

(c) the service credits that apply if Licensor does not meet those commitments; and

(d) the recovery time and recovery point objectives for the Platform referred to in Section 6.7 of the Agreement.

1.2 **Services Covered.** This Schedule applies to the production instance of the Platform made available to Licensee and its Authorized Users under the Agreement, including:

(a) the Platform web interface;

(b) the Platform APIs; and

(c) the analytics modules and Models configured for Licensee.

1.3 **Services Not Covered.** This Schedule does not apply to:

(a) any non-production, sandbox, training or test environment, except as stated in Section 9.9;

(b) the turnaround, certification, acceptance or rejection of Validation Batches, which are governed by the applicable Statement of Work and the Quality Agreement; or

(c) professional services milestones under a Statement of Work, which are governed by that Statement of Work.

1.4 **Relationship to the Agreement.** This Schedule supplements Sections 3.4, 3.5, 6.7 and 10.3 of the Agreement. Licensee's remedies for Licensor's failure to meet the service levels in this Schedule are the service credits in Section 7 of this Schedule and the termination right in Section 10.3 of the Agreement.

## 2. DEFINITIONS

2.1 In this Schedule, the following terms have the meanings set out below.

"**Availability Commitment**" has the meaning given in Section 3.1.

"**Business Day**" means any day other than a Saturday, Sunday or a federal public holiday in the United States.

"**Business Hours**" means 7:00 a.m. to 7:00 p.m. Central Time on each Business Day.

"**Downtime**" means any period during which the Platform is Unavailable, measured in minutes, excluding Excluded Downtime.

"**Emergency Maintenance**" has the meaning given in Section 4.3.

"**Excluded Downtime**" means any period of unavailability described in Section 5.1.

"**Incident**" means any failure of the Platform to operate materially in accordance with the Documentation, including any period of Unavailability, degradation of performance, defect, error or loss or corruption of Licensee Data.

"**Monthly Availability Percentage**" means the percentage calculated in accordance with Section 3.2.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect for the Contract Year in which the relevant calendar month falls.

"**Recovery Point Objective**" or "**RPO**" means the maximum period of Licensee Data loss, measured backward from the time of a Disaster, that Licensor may permit in recovering the Platform.

"**Recovery Time Objective**" or "**RTO**" means the maximum period, measured from Licensor's declaration of a Disaster, within which Licensor shall restore the production Platform to operation.

"**Disaster**" means an event that renders the primary hosting facility for the Platform, or a material part of it, inoperable or inaccessible for a period that Licensor reasonably expects to exceed four (4) hours.

"**Resolution**" means that the Incident has been corrected, or that a workaround has been implemented that restores the affected functionality without material loss of performance or data integrity, and that Licensee has been notified. "**Resolve**" has a corresponding meaning.

"**Response**" means that a qualified member of Licensor's support personnel has:

(a) acknowledged the Incident to Licensee, through the support portal or by telephone; and

(b) begun active work on the Incident.

"**Scheduled Maintenance**" has the meaning given in Section 4.1.

"**Service Credit**" means a credit calculated in accordance with Section 7.

"**Severity Level**" means the classification of an Incident under Section 9.3.

"**Unavailable**" and "**Unavailability**" have the meanings given in Section 3.3.

## 3. AVAILABILITY COMMITMENT

3.1 **Commitment.** Licensor shall make the Platform available to Licensee and its Authorized Users with a Monthly Availability Percentage of at least ninety-nine and nine-tenths percent (99.9%) in each calendar month during the Term (the "**Availability Commitment**").

3.2 **Calculation.** The Monthly Availability Percentage for a calendar month is calculated as follows:

Monthly Availability Percentage = ((Total Minutes − Downtime) ÷ Total Minutes) × 100

In this formula, "**Total Minutes**" means the total number of minutes in the calendar month, less the number of minutes of Excluded Downtime in that month.

3.3 **Unavailability.** The Platform is "**Unavailable**" during any period of one (1) minute or more in which any of the following occurs:

(a) Authorized Users cannot log in to, or access, the Platform web interface;

(b) the Platform APIs return server-side error responses (HTTP 5xx status codes) to more than five percent (5%) of properly formed requests;

(c) Authorized Users cannot submit, execute or retrieve the results of genomic prediction, marker-analysis or multi-environment trial analysis jobs; or

(d) Authorized Users cannot upload Licensee Data to, or export Licensee Data from, the Platform using the tools described in the Documentation.

3.4 **Partial Unavailability.** If a condition in Section 3.3 affects only one or more analytics modules while the remainder of the Platform remains available, each minute of that condition counts as one-half (1/2) of a minute of Downtime. However, if the affected module is the genomic prediction module or the data upload and export tools, each minute counts as a full minute of Downtime.

3.5 **Performance Degradation.** If the median completion time for standard genomic prediction jobs exceeds three (3) times the baseline completion time stated in the Documentation for a continuous period of more than two (2) hours, the period beyond the first two (2) hours counts as Downtime under Section 3.4. This applies only where the degradation is not caused by Licensee exceeding its compute allocation.

## 4. MAINTENANCE

4.1 **Scheduled Maintenance.** Licensor may perform scheduled maintenance on the Platform ("**Scheduled Maintenance**") during the following window: between 10:00 p.m. Saturday and 4:00 a.m. Sunday, Central Time. Scheduled Maintenance shall not exceed:

(a) six (6) hours in any calendar month; and

(b) four (4) hours in any single maintenance window.

4.2 **Notice.** Licensor shall give Licensee at least five (5) Business Days' prior notice of Scheduled Maintenance through the support portal and by email to Licensee's designated support contacts. The notice shall describe the expected duration and the functionality affected.

4.3 **Emergency Maintenance.** Licensor may perform unscheduled maintenance where it is reasonably necessary to address a critical security vulnerability or to prevent imminent harm to the Platform or to Licensee Data ("**Emergency Maintenance**"). Licensor shall give Licensee as much notice of Emergency Maintenance as is reasonably practicable. Emergency Maintenance not exceeding two (2) hours in any calendar month is Excluded Downtime. Any Emergency Maintenance in excess of that limit counts as Downtime.

4.4 **Breeding-Season Blackout.** Licensor shall not perform Scheduled Maintenance that is expected to make the Platform Unavailable for more than one (1) hour on any day during the following periods, unless Licensee agrees in writing:

(a) from March 1 through May 15 (planting and advancement decisions); and

(b) from September 1 through November 30 (harvest data processing and selection).

4.5 **Minimizing Disruption.** Licensor shall use commercially reasonable efforts to perform maintenance without making the Platform Unavailable. Licensor shall use rolling deployment and redundancy techniques where they are reasonably available.

## 5. EXCLUSIONS

5.1 **Excluded Downtime.** The following periods are Excluded Downtime and do not count as Downtime:

(a) Scheduled Maintenance performed in accordance with Sections 4.1, 4.2 and 4.4;

(b) Emergency Maintenance within the limit in Section 4.3;

(c) unavailability caused by Licensee's or its Authorized Users' equipment, software, network connections or internet service providers on Licensee's side of the network demarcation point;

(d) unavailability caused by Licensee's breach of the Agreement or use of the Platform in a manner contrary to the Documentation;

(e) suspension of access to the Platform by Licensor under Section 5.6 of the Agreement; and

(f) unavailability caused by a Force Majeure Event under Section 16.5 of the Agreement, to the extent that the Force Majeure Event is not one that Licensor's business continuity and disaster recovery plan is designed to address.

5.2 **Limits on Exclusions.** The following are not Excluded Downtime:

(a) unavailability caused by Licensor's subcontractors, including its cloud hosting providers, except to the extent caused by a Force Majeure Event within Section 5.1(f); and

(b) unavailability arising from the failure of Licensor's business continuity or disaster recovery arrangements to perform as required by Section 11.

## 6. MEASUREMENT AND REPORTING

6.1 **Monitoring.** Licensor shall monitor the availability of the Platform continuously. Monitoring shall use automated synthetic transactions run at intervals of no more than one (1) minute from at least two (2) geographically separate monitoring locations in the United States. Monitoring shall cover each of the conditions in Section 3.3.

6.2 **Status Page.** Licensor shall maintain a status page, accessible to Licensee's Authorized Users, that displays the current operational status of the Platform and each analytics module. Licensor shall post notices of Incidents affecting availability to the status page within fifteen (15) minutes after confirming them.

6.3 **Monthly Report.** Within ten (10) Business Days after the end of each calendar month, Licensor shall deliver to Licensee a written service level report. The report shall state:

(a) the Monthly Availability Percentage for that month;

(b) the date, start time, duration and cause of each period of Downtime and Excluded Downtime;

(c) the number of Incidents opened and closed, by Severity Level;

(d) Licensor's performance against the Response and Resolution targets in Section 9.4;

(e) any Service Credit due for that month; and

(f) a summary of root-cause analyses delivered under Section 9.7 during that month.

6.4 **Records.** Licensor shall retain the monitoring data and records used to prepare each monthly report for at least twenty-four (24) months. Licensor shall make those records available to Licensee upon reasonable request.

6.5 **Licensee Reports.** If Licensee's own monitoring records or support tickets indicate Downtime not reflected in Licensor's monthly report, Licensee may submit those records to Licensor. The Parties shall review them in good faith. Licensor shall correct the monthly report, and any Service Credit, to the extent the records show Downtime that Licensor's monitoring did not detect.

## 7. SERVICE CREDITS

7.1 **Availability Credits.** If the Monthly Availability Percentage for a calendar month is below the Availability Commitment, Licensor shall provide Licensee with a Service Credit equal to the following percentage of the Monthly Fee for that month:

| Monthly Availability Percentage | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% but at least 95.0% | 35% |
| Less than 95.0% | 50% |

7.2 **Support Credits.** If Licensor fails to meet the Response target for a Severity 1 Incident or a Severity 2 Incident in a calendar month, Licensor shall provide an additional Service Credit. That credit equals two percent (2%) of the Monthly Fee for each such failure, up to ten percent (10%) of the Monthly Fee in that month.

7.3 **Monthly Cap.** The total Service Credits for any calendar month under Sections 7.1 and 7.2 shall not exceed fifty percent (50%) of the Monthly Fee for that month.

7.4 **Application.** Licensor shall apply Service Credits automatically. Licensee is not required to submit a claim. Each Service Credit shall be stated in the monthly report under Section 6.3 and applied against the next invoice issued to Licensee under the Agreement. If no further invoice is to be issued, including on termination or expiration of the Agreement, Licensor shall pay the amount of any accrued but unapplied Service Credit to Licensee within thirty (30) days.

7.5 **Disputes.** Licensee may dispute the calculation of any Service Credit by written notice to Licensor. The Parties shall resolve any such dispute in accordance with Section 16.2 of the Agreement.

7.6 **Nature of Credits.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the Platform and are not a penalty. Service Credits are without prejudice to Licensee's right to terminate under Section 10.3 of the Agreement. Service Credits do not count toward the limitation of liability in Section 12.2 of the Agreement.

## 8. CHRONIC AVAILABILITY FAILURE

8.1 **Termination Right.** For purposes of the final paragraph of Section 10.3 of the Agreement, the Platform fails to meet the availability service level in a calendar month if the Monthly Availability Percentage for that month, as calculated under Section 3.2, is below the Availability Commitment.

8.2 **Measurement.** Licensor's monthly reports under Section 6.3, as corrected under Section 6.5 or Section 7.5, are the measurement of the availability service level for purposes of Section 10.3 of the Agreement.

8.3 **Remediation Plan.** If the Monthly Availability Percentage is below the Availability Commitment in any two (2) consecutive calendar months, Licensor shall deliver a written remediation plan to Licensee within fifteen (15) Business Days. The plan shall identify the root causes and the corrective actions Licensor will take, with target completion dates. Licensor shall implement the plan diligently. The delivery or implementation of a remediation plan does not limit Licensee's rights under Section 10.3 of the Agreement.

## 9. SUPPORT SERVICES

9.1 **Support Channels.** Licensor shall provide technical support for the Platform through the following channels:

(a) the Licensor support portal, available twenty-four (24) hours a day, seven (7) days a week;

(b) email to support@baikeix.com; and

(c) a telephone support line, staffed twenty-four (24) hours a day, seven (7) days a week for Severity 1 Incidents and during Business Hours for all other Incidents.

9.2 **Support Tiers.** Licensor shall provide support in the following tiers:

(a) **Tier 1:** intake, triage, classification and resolution of access, account, configuration and usage questions, by Licensor's support desk;

(b) **Tier 2:** investigation and resolution of Platform defects, data import and export failures, pipeline failures and performance issues, by Licensor's application support engineers; and

(c) **Tier 3:** investigation and resolution of defects in the Platform code, Models or infrastructure, by Licensor's engineering and quantitative genetics personnel, including the technical lead designated under Section 3.6 of the Agreement where relevant.

9.3 **Severity Levels.** Licensee shall assign an initial Severity Level to each Incident it reports, acting reasonably. Licensor may propose a different Severity Level, but shall not reclassify an Incident without Licensee's agreement, which Licensee shall not unreasonably withhold. Severity Levels are as follows:

(a) **Severity 1 (Critical):** the Platform is Unavailable; or there is actual or suspected loss, corruption or unauthorized access to Licensee Data; or a core function is inoperable for all or a substantial number of Authorized Users, with no workaround.

(b) **Severity 2 (High):** a core function of the Platform, including genomic prediction, multi-environment trial analysis, data import or data export, is materially impaired or producing incorrect results, and no reasonable workaround is available.

(c) **Severity 3 (Medium):** a non-core function is impaired, or a core function is impaired but a reasonable workaround is available.

(d) **Severity 4 (Low):** a minor defect, cosmetic issue, documentation error, or a request for information or enhancement.

9.4 **Response and Resolution Targets.** Licensor shall meet the following targets for each Incident, measured from the time Licensee reports the Incident through any support channel in Section 9.1 or from the time Licensor detects the Incident, whichever is earlier:

| Severity Level | Response Target | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 30 minutes, 24x7 | Every 1 hour | 4 hours |
| Severity 2 | 2 hours, 24x7 | Every 4 hours | 1 Business Day |
| Severity 3 | 4 Business Hours | Every 2 Business Days | 10 Business Days |
| Severity 4 | 2 Business Days | Weekly | Next scheduled minor release, or as agreed |

9.5 **Continuous Effort.** For Severity 1 Incidents, Licensor shall work continuously, twenty-four (24) hours a day, until the Incident is Resolved. For Severity 2 Incidents, Licensor shall work continuously during Business Hours and shall use commercially reasonable efforts outside Business Hours until the Incident is Resolved.

9.6 **Licensee Cooperation.** Licensee shall provide Licensor with information reasonably requested to diagnose an Incident, including job identifiers, error messages, screenshots and steps to reproduce. For Severity 1 and Severity 2 Incidents, Licensee shall make a knowledgeable contact available while Licensor is working on the Incident. Time during which Licensor is awaiting information reasonably requested from Licensee does not count toward the Resolution target.

9.7 **Root-Cause Analysis.** For each Severity 1 Incident, and for each Severity 2 Incident that is not Resolved within its Resolution target, Licensor shall deliver to Licensee a written root-cause analysis within ten (10) Business Days after Resolution. The analysis shall describe:

(a) the Incident and its impact;

(b) its root cause;

(c) the actions taken to Resolve it; and

(d) the preventive measures Licensor will take to avoid recurrence.

9.8 **Data Import Failures.** Failures of the automated data imports configured under a Statement of Work that are caused by the Platform shall be handled as Incidents under this Section 9. The Severity Level of an import failure depends on its impact. However, a failure that prevents the import of phenotypic or genotypic data for more than one (1) Business Day during the periods described in Section 4.4 shall be a Severity 2 Incident.

9.9 **Sandbox Environment.** Licensor shall provide Licensee with one non-production sandbox environment for testing configurations and integrations. The sandbox is not subject to the Availability Commitment. Licensor shall respond to Incidents affecting the sandbox within the Severity 3 targets in Section 9.4.

9.10 **Designated Contacts.** Licensee may designate up to ten (10) support contacts who are authorized to log Incidents on Licensee's behalf. Authorized Users who are not designated contacts may submit questions through the support portal, and Licensor shall route those questions to Licensee's designated contacts where appropriate.

9.11 **Language and Personnel.** Support shall be provided in English by Licensor personnel who are trained on the Platform and, for Tier 3, who are familiar with the Models configured for Licensee.

## 10. ESCALATION

10.1 **Escalation Path.** If an Incident is not Resolved within its Resolution target, or if Licensee is dissatisfied with Licensor's handling of an Incident, Licensee may escalate the Incident as follows:

| Level | Licensor Contact | Escalation Point |
|---|---|---|
| 1 | Support Manager | At any time after the Response target is missed |
| 2 | Customer Success Manager designated under Section 3.6 of the Agreement | Severity 1: after 2 hours unresolved; Severity 2: after 1 Business Day unresolved |
| 3 | Vice President, Customer Operations | Severity 1: after 4 hours unresolved; Severity 2: after 3 Business Days unresolved |
| 4 | Chief Technology Officer | Severity 1: after 8 hours unresolved |

10.2 **Contact Details.** Licensor shall maintain current names, email addresses and telephone numbers for each escalation level on the support portal. Licensor shall notify Licensee of any change within five (5) Business Days.

10.3 **Relationship to Dispute Resolution.** Escalation under this Section 10 relates to the operational handling of Incidents. It does not replace the dispute resolution procedure in Section 16.2 of the Agreement.

## 11. BUSINESS CONTINUITY AND DISASTER RECOVERY

11.1 **Objectives.** For purposes of Section 6.7 of the Agreement, the objectives for the production Platform are as follows:

(a) Recovery Time Objective: eight (8) hours; and

(b) Recovery Point Objective: twenty-four (24) hours.

11.2 **Arrangements.** Licensor shall maintain the following:

(a) a secondary hosting environment in a data center located in the United States that is geographically separate from the primary hosting facility, consistent with Section 6.8 of the Agreement;

(b) replication of Licensee Data and Platform configuration to that secondary environment at intervals sufficient to meet the Recovery Point Objective; and

(c) documented failover procedures that are designed to meet the Recovery Time Objective.

11.3 **Backups.** Consistent with Section 6.7 of the Agreement, Licensor shall back up Licensee Data at least daily. Licensor shall retain the following backups:

(a) daily backups, for at least thirty-five (35) days; and

(b) monthly backups, for at least twelve (12) months.

Backups shall be encrypted at rest and stored in a facility geographically separate from the primary hosting facility.

11.4 **Restore Requests.** At Licensee's request, Licensor shall restore specified Licensee Data from backup where the data was deleted or corrupted. The request shall be handled as follows:

(a) where the deletion or corruption was caused by Licensor or the Platform, the request is a Severity 2 Incident, at no additional charge; and

(b) in all other cases, the request is a Severity 3 Incident, at Licensor's then-current professional services rates.

11.5 **Testing.** Licensor shall test its business continuity and disaster recovery plan, including a failover to the secondary environment, at least once per Contract Year. Within thirty (30) days after each test, Licensor shall provide Licensee with a written summary of the test results. The summary shall state whether the Recovery Time Objective and Recovery Point Objective were met, and shall describe any corrective actions identified.

11.6 **Declaration and Notice.** Licensor shall notify Licensee within one (1) hour after declaring a Disaster. Licensor shall provide status updates at least every two (2) hours until the Platform is restored. Any period of Unavailability resulting from a Disaster counts as Downtime, subject only to Section 5.1(f).

## 12. SECURITY INCIDENTS

12.1 **Handling.** An actual or suspected security incident affecting Licensee Data is a Severity 1 Incident under this Schedule.

12.2 **Notification.** Licensor's notification obligations for any such incident are as set out in Section 6.6 of the Agreement and the Data Processing Addendum. The handling of the incident as a Severity 1 Incident under this Schedule is in addition to those obligations.

## 13. CAPACITY AND PERFORMANCE

13.1 **Capacity Planning.** Licensor shall maintain sufficient hosting capacity to support Licensee's use of the Platform within the named-user seat, storage and compute allocations specified in the applicable Statement of Work. Licensor shall plan for peak usage during the periods described in Section 4.4.

13.2 **Usage Notifications.** Licensor shall notify Licensee through the Platform's administrative console when Licensee's use reaches eighty percent (80%) and ninety-five percent (95%) of any storage or compute allocation in a Contract Year.

13.3 **No Throttling Within Allocation.** Licensor shall not throttle, queue or deprioritize Licensee's jobs while Licensee's use remains within its allocations, except as reasonably necessary to address a Severity 1 Incident.

## 14. SERVICE REVIEWS

14.1 **Quarterly Reviews.** The Parties shall review Licensor's performance under this Schedule at least quarterly. Those reviews may be held as part of any quarterly business review provided for in a Statement of Work. Each review shall cover:

(a) the monthly reports for the preceding quarter;

(b) open Incidents and root-cause analyses;

(c) the status of any remediation plan under Section 8.3; and

(d) planned maintenance and major releases for the following quarter.

14.2 **Annual Review.** Once per Contract Year, the Parties shall review this Schedule in good faith to consider whether any service levels, Severity Level definitions or support arrangements should be updated to reflect changes in Licensee's use of the Platform. Any update is effective only if made in accordance with Section 15.1.

## 15. GENERAL

15.1 **Amendment.** This Schedule may be amended only by a written instrument executed by authorized representatives of both Parties, in accordance with Section 16.9 of the Agreement.

15.2 **No Reduction.** Licensor shall not reduce the service levels in this Schedule during the Term, including on any renewal of the Agreement, except by an amendment under Section 15.1.

15.3 **Notices.** Formal notices under this Schedule shall be given in accordance with Section 15 of the Agreement. Operational communications under this Schedule, including maintenance notices, Incident reports, status updates and monthly reports, may be given through the support portal or by email to the Parties' designated contacts.

15.4 **Term.** This Schedule takes effect on the Effective Date of the Agreement. It continues for so long as the Agreement remains in effect, including during the Transition Period under Section 10.6 of the Agreement, except that the Availability Commitment applies to the read-only Platform during the Transition Period only as to the export functions described in Section 3.3(d).

15.5 **Governing Law.** This Schedule is governed by the governing law provision in Section 16.1 of the Agreement.

15.6 **Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

---

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the date first written above.

**BAIKEIX GENOMICS SOFTWARE, LLC**

By: ______________________________
Name: Corrine A. Haldane
Title: Vice President, Commercial Operations
Date: February 1, 2025

**RAIGOUR SEED GENETICS, INC.**

By: ______________________________
Name: Matthias J. Okonkwo-Reyes
Title: Chief Operating Officer
Date: February 1, 2025