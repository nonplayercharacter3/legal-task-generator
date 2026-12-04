# SCHEDULE B — SERVICE LEVEL SCHEDULE

**(Amended and Restated as of 16 March 2026)**

to the Software License Agreement dated as of 1 January 2024 between **Foumaiv Process Software, LLC** ("**Licensor**") and **Lareith Battery Recovery, Inc.** ("**Licensee**")

This Service Level Schedule (this "**Schedule**") is Schedule B to the Software License Agreement between Licensor and Licensee (the "**Agreement**"). It amends and restates in its entirety the Service Level Schedule attached to the Agreement as of its Effective Date. It is executed by both Parties in accordance with Section 17.6 of the Agreement and takes effect on 16 March 2026 (the "**Schedule Effective Date**").

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Definitions.** In this Schedule, the following capitalized terms have the meanings given below:

"**Availability**" means, for a Measurement Period, the percentage calculated under Section 3.2.

"**Backup**" means a complete, restorable copy of Licensee Data held in the Hosted Environment, made in accordance with Section 6.

"**Chronic Failure**" has the meaning given in Section 8.3.

"**Critical Security Patch**" means any Update, hotfix, configuration change or vendor-supplied patch that remediates a Vulnerability with a Common Vulnerability Scoring System (CVSS) v3.1 base score of 9.0 or higher, or that is designated "critical" by Licensor, by the supplier of an affected Third-Party Component, or by the Cybersecurity and Infrastructure Security Agency (CISA), including by listing in the CISA Known Exploited Vulnerabilities Catalog. This applies to Vulnerabilities in the Licensed Software, the CellTrace Edge Gateway firmware or the Hosted Environment.

"**Downtime**" means any period during which a Production Environment, or any cloud-hosted component of the Licensed Software used in a Production Environment, is Unavailable, excluding Excused Downtime.

"**Emergency Maintenance**" means maintenance that Licensor reasonably determines must be performed outside a Maintenance Window to prevent or remedy an imminent threat to the security, integrity or availability of the Licensed Software, the Hosted Environment or Licensee Data.

"**Excused Downtime**" has the meaning given in Section 3.3.

"**High Security Patch**" means any Update, hotfix, configuration change or vendor-supplied patch that remediates a Vulnerability with a CVSS v3.1 base score of 7.0 to 8.9.

"**Maintenance Window**" means the periods for scheduled maintenance described in Section 3.4.

"**Measurement Period**" means each calendar month during the Term.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect for the contract year in which the relevant Measurement Period falls.

"**Patch Window**" means:

(a) for a Critical Security Patch, seven (7) days after the Critical Security Patch is first made available by Licensor or by the supplier of the affected Third-Party Component or infrastructure, or, where the Vulnerability is listed in the CISA Known Exploited Vulnerabilities Catalog, seventy-two (72) hours after that listing, whichever is earlier; and

(b) for a High Security Patch, thirty (30) days after the High Security Patch is first made available.

"**Recovery Point Objective**" or "**RPO**" means the maximum period of Licensee Data, measured back from the time of an incident, that may be lost on restoration of the Hosted Environment.

"**Recovery Time Objective**" or "**RTO**" means the maximum period from declaration of a disaster to restoration of the affected Production Environment functionality.

"**Resolution**" means that an Error has been corrected by an Update, a configuration change or another permanent fix. "**Resolve**" has a corresponding meaning.

"**Response**" means the first substantive acknowledgment of a Support Request by a qualified Licensor support engineer. It must confirm the assigned Severity Level and identify the engineer responsible.

"**Security Breach**" means any unauthorized access to Licensee Data caused by Licensor's failure to install a Critical Security Patch within the Patch Window.

"**Service Credit Percentage**" means the percentage of the Monthly Fee set out in the applicable table in Section 7.

"**Severity Level**" means the classification of an Error under Section 4.1.

"**Support Request**" means a report of an Error or request for assistance submitted by Licensee through a channel described in Section 4.3.

"**Unavailable**" means that Authorized Users cannot log in to, access or use the material functions of a module of the Licensed Software in a Production Environment, or that a module fails to send or receive data to or from a CellTrace Edge Gateway instance, where the cause is attributable to the Licensed Software or the Hosted Environment. "**Unavailability**" has a corresponding meaning.

"**Vulnerability**" means a weakness in software, firmware, configuration or infrastructure that could be exploited to compromise the confidentiality, integrity or availability of a system or data.

"**Workaround**" means a temporary procedure or fix that restores the affected functionality in all material respects. Licensee must be able to implement it without unreasonable effort or material disruption to plant operations.

**1.2 Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement.

**1.3 Times.** All times in this Schedule are Eastern Time (U.S.), as observed in Columbus, Ohio, unless stated otherwise.

## 2. SCOPE

**2.1 Services Covered.** This Schedule sets out the Service Levels and Service Credits that apply to:

(a) the CellTrace Custody Ledger, CellTrace HazMat Manifest and CellTrace Analytics modules, as made available through the Hosted Environment;

(b) the CellTrace Plant Control module and the CellTrace Edge Gateway firmware, as installed at the Facilities, to the extent of Licensor's support and patching obligations; and

(c) the Support Services.

**2.2 Facilities.** The Service Levels apply to each Production Environment at each Facility listed in Part 3 of Schedule A. They also apply to any additional Facility from its Go-Live Date.

**2.3 Licensee Cooperation.** Licensee shall provide reasonable cooperation in diagnosing and resolving Errors. This includes remote access to on-premises components through the secure access method described in the Documentation, and access to log files and personnel with knowledge of the affected operations. Licensor shall not be responsible for failing to meet a Service Level to the extent the failure is caused by Licensee's unreasonable delay in providing that cooperation after Licensor's written request.

## 3. AVAILABILITY

**3.1 Availability Service Level.** Licensor shall ensure that each cloud-hosted module of the Licensed Software used in a Production Environment achieves Availability of at least 99.9% in each Measurement Period.

**3.2 Calculation.** Availability is calculated for each module separately as follows:

Availability (%) = ((Total Minutes − Downtime Minutes) ÷ Total Minutes) × 100

where "Total Minutes" is the total number of minutes in the Measurement Period less any Excused Downtime, and "Downtime Minutes" is the total number of minutes of Downtime in the Measurement Period. Downtime begins at the earlier of (a) the time Licensor's monitoring systems detect the Unavailability and (b) the time Licensee reports it through a channel described in Section 4.3. It ends when the affected module is restored to normal operation.

**3.3 Excused Downtime.** "**Excused Downtime**" means Unavailability caused by:

(a) scheduled maintenance performed within a Maintenance Window in accordance with Section 3.4;

(b) Emergency Maintenance, up to a total of four (4) hours per Measurement Period, provided Licensor gives Licensee as much advance notice as reasonably practicable;

(c) failure of Licensee's own networks, internet connectivity, hardware or third-party systems not supplied or managed by Licensor;

(d) acts or omissions of Licensee or its Authorized Users in breach of the Agreement or contrary to the Documentation; or

(e) a Force Majeure Event, as defined and limited in Section 17.3 of the Agreement.

**3.4 Maintenance Windows.** Licensor may perform scheduled maintenance of the Hosted Environment only between 01:00 and 05:00 on Sundays. It shall give Licensee at least five (5) Business Days' notice of any scheduled maintenance expected to interrupt access to the Hosted Environment. Scheduled maintenance shall not exceed eight (8) hours in total in any Measurement Period. Licensor shall schedule maintenance of the on-premises components at the Facilities with Licensee's operations manager at each Facility, in accordance with Section 5.3 of the Agreement.

**3.5 Local Operation.** The on-premises cache of the CellTrace Custody Ledger and the CellTrace Plant Control module shall keep supporting plant operations, intake recording and lot tracking at each Facility for at least seventy-two (72) hours during any interruption of connectivity to the Hosted Environment. Each shall then synchronize all locally recorded transactions on restoration of connectivity, without loss or duplication.

## 4. SUPPORT SERVICES

**4.1 Severity Levels.** Licensee shall assign an initial Severity Level to each Support Request, acting reasonably. The Parties' support contacts may reclassify a Support Request by agreement.

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | A Production Environment, or a material module of it, is Unavailable or materially inoperable. Or: an Error prevents operation of an active discharge, shredding, separation or thermal-processing line; prevents recording of chain-of-custody or hazardous-materials data required for shipping or regulatory compliance; creates a risk to personnel safety; or results in corruption or loss of Licensee Data. No Workaround is available. |
| **Severity 2 (High)** | An Error materially degrades a Production Environment or a material function. Or: a Severity 1 Error for which a Workaround has been implemented. |
| **Severity 3 (Medium)** | An Error with a moderate effect on non-critical functions, or on a Production Environment where a reasonable Workaround is available. |
| **Severity 4 (Low)** | A minor Error, cosmetic issue, documentation error or general question with no material operational effect. |

**4.2 Response and Resolution Times.** Licensor shall meet the following Service Levels for each Support Request:

| Severity Level | Response Time | Workaround Target | Resolution Time | Status Updates |
|---|---|---|---|---|
| Severity 1 | 30 minutes, 24x7 | 4 hours | 24 hours | Every 60 minutes until Workaround; then every 4 hours |
| Severity 2 | 2 hours, 24x7 | 24 hours | 5 Business Days | Every 8 hours |
| Severity 3 | 1 Business Day | 5 Business Days | Next scheduled Update, not later than 60 days | Weekly |
| Severity 4 | 2 Business Days | Not applicable | Next scheduled Update or Upgrade | On request |

Response and Resolution times run from receipt of the Support Request. For Severity 1 and Severity 2 Errors, the time runs continuously. For Severity 3 and Severity 4 Errors, it runs only during Licensor's standard support hours of 08:00 to 18:00 on Business Days.

**4.3 Support Channels.** Licensee may submit Support Requests:

(a) for Severity 1 and Severity 2 Errors, by telephone to Licensor's 24x7 support line, followed by a ticket in the support portal; and

(b) for all Severity Levels, through Licensor's web-based support portal or by email to Licensor's designated support address.

Licensor shall give each Support Request a unique ticket number. Licensee shall have real-time visibility of the status of each ticket through the support portal.

**4.4 Escalation.** If Licensor fails to meet a Response or Workaround target for a Severity 1 or Severity 2 Error, the Support Request shall be escalated automatically:

(a) to Licensor's Director of Customer Support, on failure to meet the Response time or Workaround target; and

(b) to Licensor's Chief Technology Officer, if a Severity 1 Error is not Resolved within twelve (12) hours, or a Severity 2 Error is not Resolved within three (3) Business Days.

Licensor shall keep a current escalation contact list in the support portal.

**4.5 Root Cause Analysis.** For each Severity 1 Error, and for any Severity 2 Error affecting more than one Facility, Licensor shall give Licensee a written root cause analysis within ten (10) Business Days after Resolution. It shall describe the cause of the Error, the corrective actions taken, and the preventive measures Licensor will implement to avoid recurrence.

**4.6 On-Site Support.** If a Severity 1 Error affecting the on-premises components at a Facility cannot be resolved remotely within twelve (12) hours, Licensor shall, at Licensee's request, dispatch a qualified Controls Engineer to the affected Facility. The engineer shall arrive within forty-eight (48) hours of the request, at no additional charge to Licensee.

## 5. SECURITY PATCHING

**5.1 Patching Obligation.** Licensor shall install, or make available to Licensee with installation instructions where installation is Licensee's responsibility, each Critical Security Patch and High Security Patch within the applicable Patch Window. This applies to:

(a) all cloud-hosted components of the Licensed Software and the Hosted Environment, including operating systems, databases, middleware and Third-Party Components; and

(b) the CellTrace Plant Control module and the CellTrace Edge Gateway firmware.

**5.2 On-Premises Components.** For the on-premises components, Licensor shall supply each Critical Security Patch, validated for compatibility with the supported programmable logic controllers and industrial protocols listed in the Documentation. Licensor shall deliver it in time to allow installation within the Patch Window, and shall coordinate installation with Licensee in accordance with Section 3.4. Where Licensor installs on-premises patches by remote access, the Patch Window applies to that installation.

**5.3 Compensating Controls.** If a Critical Security Patch cannot be installed within the Patch Window without unacceptable risk to plant operations, Licensor shall notify Licensee within twenty-four (24) hours after the patch becomes available. It shall implement compensating controls acceptable to Licensee, acting reasonably, until the patch is installed.

**5.4 Vulnerability Scanning.** Licensor shall run authenticated vulnerability scans of the Hosted Environment at least weekly, and an independent external penetration test at least annually. It shall give Licensee a summary of the penetration test findings and remediation status within thirty (30) days after receiving the report.

**5.5 Patching Report.** As part of the monthly report under Section 8.1, Licensor shall report for the Measurement Period:

(a) each Critical Security Patch and High Security Patch released;

(b) the date it was installed; and

(c) any patch not installed within the Patch Window, with the reason and the compensating controls applied.

**5.6 Security Breach.** If a Security Breach occurs, Licensor shall:

(a) notify Licensee and investigate the Security Breach in accordance with Section 8.4 of the Agreement;

(b) install the outstanding Critical Security Patch immediately; and

(c) provide a root cause analysis in accordance with Section 4.5.

## 6. BACKUP AND RECOVERY

**6.1 Backup Frequency.** Licensor shall back up all Licensee Data in the Hosted Environment as follows:

(a) continuous transaction-log replication to a standby environment;

(b) incremental Backups at least every four (4) hours; and

(c) full Backups at least daily.

**6.2 Retention.** Licensor shall retain:

(a) daily full Backups for at least thirty-five (35) days;

(b) weekly full Backups for at least thirteen (13) weeks;

(c) monthly full Backups for at least twelve (12) months; and

(d) year-end full Backups for the Term.

**6.3 Backup Location and Security.** Licensor shall store Backups in a data center located in the United States, geographically separate from the primary Hosted Environment, in accordance with Sections 8.6 and 8.7 of the Agreement. Backups shall be encrypted using AES-256 or equivalent. At least one copy shall be held in immutable or logically isolated storage.

**6.4 Recovery Objectives.** In the event of a disaster affecting the primary Hosted Environment, Licensor shall meet:

(a) an RPO of fifteen (15) minutes; and

(b) an RTO of four (4) hours for the CellTrace Custody Ledger and CellTrace HazMat Manifest modules, and twelve (12) hours for the CellTrace Analytics module.

**6.5 Restoration on Request.** At Licensee's request, Licensor shall restore Licensee Data from Backup to a point in time specified by Licensee within the retention periods in Section 6.2. Licensor shall complete restoration within eight (8) hours for restorations to the Production Environment and two (2) Business Days for restorations to a non-production environment. Licensor shall perform up to four (4) such restorations per contract year at no charge. Further restorations are chargeable at the Professional Services rates in Schedule A, unless the restoration is required because of an Error or an act or omission of Licensor.

**6.6 Testing.** Licensor shall test restoration from Backup at least quarterly, and shall test its disaster recovery plan for the Hosted Environment at least annually. Licensor shall give Licensee a written summary of the results of each annual test within twenty (20) Business Days after the test.

## 7. SERVICE CREDITS

**7.1 Availability Credits.** If a cloud-hosted module fails to meet the Availability Service Level in a Measurement Period, Licensor shall provide a Service Credit equal to the following Service Credit Percentage of the Monthly Fee:

| Availability in Measurement Period | Service Credit Percentage |
|---|---|
| Below 99.9% but at or above 99.5% | 5% |
| Below 99.5% but at or above 99.0% | 10% |
| Below 99.0% but at or above 98.0% | 15% |
| Below 98.0% | 25% |

Where more than one module fails to meet the Availability Service Level in the same Measurement Period, a separate Service Credit applies to each module, subject to Section 7.5.

**7.2 Support Credits.** For each Support Request for which Licensor fails to meet the applicable Response time or Resolution time, Licensor shall provide a Service Credit as follows:

| Failure | Service Credit Percentage |
|---|---|
| Severity 1 Response time missed | 3% |
| Severity 1 Resolution time missed | 5%, plus 2% for each further 24-hour period until Resolution |
| Severity 2 Response time missed | 1% |
| Severity 2 Resolution time missed | 2%, plus 1% for each further 5 Business Days until Resolution |

**7.3 Patching Credits.** For each Critical Security Patch not installed within the Patch Window, Licensor shall provide a Service Credit equal to 5% of the Monthly Fee. A further 2% applies for each additional seven (7) days until installation. For each High Security Patch not installed within the Patch Window, the Service Credit is 2% of the Monthly Fee. This Section 7.3 does not apply where Licensor has implemented compensating controls in accordance with Section 5.3 and installs the patch within the period agreed with Licensee.

**7.4 Recovery Credits.** If Licensor fails to meet the RPO or RTO in Section 6.4, or the restoration time in Section 6.5, Licensor shall provide a Service Credit equal to 10% of the Monthly Fee for each failure.

**7.5 Monthly Maximum.** The total Service Credits for any Measurement Period shall not exceed fifty percent (50%) of the Monthly Fee.

**7.6 Claiming and Application.** Licensor shall calculate the Service Credits accrued in each Measurement Period and include them in the monthly report under Section 8.1. Licensee may, within sixty (60) days after receiving the report, notify Licensor of any additional Service Credits it reasonably believes have accrued, with supporting detail. Service Credits shall be applied and paid in accordance with Section 6.7 of the Agreement.

**7.7 Nature of Service Credits.** Service Credits are subject to Section 11.4 of the Agreement.

## 8. REPORTING, GOVERNANCE AND CHRONIC FAILURE

**8.1 Monthly Report.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall give Licensee a written report covering that Measurement Period. The report shall set out:

(a) Availability for each cloud-hosted module, with the start time, end time and cause of each period of Downtime;

(b) all scheduled maintenance and Emergency Maintenance performed;

(c) the number of Support Requests opened and closed by Severity Level, with actual Response and Resolution times against the Service Levels;

(d) the patching information required by Section 5.5;

(e) Backup completion status, and the results of any restoration test;

(f) Service Credits accrued; and

(g) any open root cause analyses and the status of preventive measures.

**8.2 Service Review Meetings.** The Parties' Project Managers, or their nominated service managers, shall meet by video conference at least quarterly to review the monthly reports, open Support Requests, trends in Errors, planned Updates and Upgrades, and security matters. Either Party may request an additional meeting after any Severity 1 Error or Security Breach.

**8.3 Chronic Failure.** A "**Chronic Failure**" occurs if:

(a) any cloud-hosted module fails to meet the Availability Service Level in any three (3) Measurement Periods within a rolling period of six (6) Measurement Periods;

(b) Availability of any cloud-hosted module falls below 98.0% in any single Measurement Period;

(c) Licensor fails to meet the Resolution time for three (3) or more Severity 1 Errors within any rolling period of six (6) Measurement Periods; or

(d) Licensor fails to install two (2) or more Critical Security Patches within the Patch Window in any rolling period of twelve (12) Measurement Periods.

**8.4 Remediation Plan.** Within ten (10) Business Days after a Chronic Failure, Licensor shall give Licensee a written remediation plan. The plan shall identify the causes of the Chronic Failure and the actions, resources and timetable to correct them. Licensor shall implement the plan at its own cost and report weekly on progress until Licensee, acting reasonably, confirms that the failure has been corrected.

**8.5 Termination for Chronic Failure.** A Chronic Failure constitutes a material breach of the Agreement for the purposes of Section 13.3 of the Agreement. If a further failure of the same type occurs within six (6) Measurement Periods after Licensor delivers a remediation plan under Section 8.4, Licensee may terminate the Agreement under Section 13.3 of the Agreement by written notice, without a further cure period. Licensor shall then refund prepaid Fees in accordance with Section 14.1(c) of the Agreement.

**8.6 Measurement Tools.** Licensor shall measure Availability using independent, industry-standard synthetic monitoring tools that test each cloud-hosted module from at least two (2) geographically separate locations at intervals of not more than one (1) minute. Licensee shall have read-only access to a real-time service status page. On request, Licensor shall provide raw monitoring data for any Measurement Period within the previous twelve (12) months.

**8.7 Records.** Licensor shall keep complete and accurate records of all data used to calculate the Service Levels and Service Credits for at least twenty-four (24) months after the end of the relevant Measurement Period. On reasonable notice, Licensor shall make those records available to Licensee or its independent auditor.

## 9. GOVERNING LAW AND JURISDICTION

**9.1 Governing Law.** This Schedule, and any dispute, claim or controversy arising out of or relating to the Service Levels or Service Credits, shall be governed by and construed in accordance with the laws of the State of New York, without giving effect to any choice-of-law or conflict-of-laws rule that would result in the application of the laws of any other jurisdiction.

**9.2 Jurisdiction.** Each Party irrevocably submits to the exclusive jurisdiction of the state and federal courts located in New York County, New York, for any action or proceeding arising out of or relating to this Schedule or to the Service Levels or Service Credits. Each Party waives any objection to venue in those courts and any claim that those courts are an inconvenient forum.

## 10. GENERAL

**10.1 Annual Review.** The Parties shall review this Schedule at least once in each contract year, at the service review meeting held nearest to the anniversary of the Schedule Effective Date. They shall consider changes to the Service Levels reflecting changes in the Licensed Software, the Facilities or Licensee's operations. No change to this Schedule is effective unless made in accordance with Section 17.6 of the Agreement.

**10.2 Continuous Improvement.** Licensor shall not reduce the functionality, performance, security or resilience of the Hosted Environment below the levels in effect on the Schedule Effective Date. Licensor shall use commercially reasonable efforts to improve the Service Levels over the Term in line with improvements generally made available to its other licensees.

**10.3 Notices.** Operational communications under this Schedule, including Support Requests, maintenance notices and monthly reports, may be given by email or through the support portal. Notices of Chronic Failure, termination or dispute shall be given in accordance with Section 17.2 of the Agreement.

**10.4 Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 17.13 of the Agreement.

---

IN WITNESS WHEREOF, the Parties have caused this Amended and Restated Service Level Schedule to be executed by their duly authorized representatives as of the Schedule Effective Date.

**FOUMAIV PROCESS SOFTWARE, LLC**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: ______________________________

**LAREITH BATTERY RECOVERY, INC.**

By: ______________________________
Name: Miriam K. Halvorsen
Title: Chief Executive Officer
Date: ______________________________