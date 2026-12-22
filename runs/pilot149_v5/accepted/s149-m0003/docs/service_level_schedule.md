# SERVICE LEVEL SCHEDULE

**Under the Software License Agreement dated March 2, 2026**

**Schedule Reference:** VS-NTF-SLS-001
**Schedule Date:** March 2, 2026

This Service Level Schedule (this "**Schedule**") is entered into between **VOSAND SYSTEMS LLC**, a Delaware limited liability company ("**Licensor**"), and **NAILUS TECHNICAL FABRICS, INC.**, a South Carolina corporation ("**Licensee**"). It is entered into under the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**").

## 1. PURPOSE AND INTERPRETATION

### 1.1 Purpose

This Schedule is the Service Level Schedule referred to in the Agreement. It sets out the service levels, response times, resolution targets and service credits that apply to the Support Services and to the performance of the Licensed Software under Section 4.2 of the Agreement. It also sets out the support coverage referred to in Item 13 of the Commercial Terms of Order Form No. 1.

### 1.2 Defined Terms

Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement or, where applicable, Order Form No. 1. References in this Schedule to Sections are to sections of this Schedule unless they expressly refer to the Agreement.

### 1.3 Relationship with the Agreement

This Schedule forms part of the Agreement. The Support Services described in this Schedule are provided in consideration of the Annual License Fee, as provided in Section 4.1 of the Agreement and Item 5 of the Commercial Terms. No additional fee is payable for any Support Services or hypercare described in this Schedule, except as expressly provided in Section 12.3.

## 2. DEFINITIONS

In this Schedule:

"**Business Hours**" means 7:00 a.m. to 7:00 p.m. Eastern Time on each Business Day.

"**Critical Function**" means any of the following functions of the Licensed Software at a Licensed Site: (a) collection and display of real-time production line status and machine sensor data through the line monitoring module; (b) operator authentication and shift log-in at loom and line terminals through the operator log-in module; (c) capture, classification and flagging of fabric defects at an inspection station through the vision defect inspection module; and (d) transmission of production order, material consumption and finished-roll data across the integrations described in Special Term S-2 of Order Form No. 1.

"**Incident**" means any Error, or any other failure, interruption or degradation of the Licensed Software or the Support Services, that Licensee reports to Licensor or that Licensor detects.

"**Live Production**" means use of the Licensed Software at a Licensed Site after Go-Live at that Licensed Site to monitor, control, record or inspect actual production runs.

"**Measurement Period**" means each calendar month during the Term. The first Measurement Period begins on the first Go-Live at a Licensed Site and ends on the last day of that calendar month.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect during the relevant Measurement Period.

"**Planned Maintenance**" means maintenance activity, including installation of an Update, that is scheduled in accordance with Section 8.

"**Resolution**" means that the Incident has been corrected by a fix, patch or Update that restores the affected functionality to operation materially in accordance with the Documentation, and that Licensee has confirmed, acting reasonably, that the correction is effective. "**Resolve**" and "**Resolved**" have corresponding meanings.

"**Resolution Time**" means the period from the time an Incident is logged under Section 6.1 until Resolution, excluding any period described in Section 5.4.

"**Response**" means a substantive response to Licensee from a qualified Licensor support engineer who has reviewed the Incident. The response acknowledges the Incident, confirms its Severity Level and describes the initial diagnostic steps being taken. An automated acknowledgement is not a Response.

"**Response Time**" means the period from the time an Incident is logged under Section 6.1 until Response.

"**Service Credit**" means a credit calculated in accordance with Section 10.

"**Service Level**" means each of the performance standards set out in Sections 3, 5 and 8.

"**Severity Level**" means the classification of an Incident as Severity 1, Severity 2, Severity 3 or Severity 4 in accordance with Section 4.

"**Support Portal**" means Licensor's online support portal through which Licensee may log, track and update Incidents.

"**Workaround**" means a temporary procedure or configuration change, provided or approved by Licensor, that restores the affected functionality without material loss of performance and without imposing an unreasonable burden on Licensee's operators, quality personnel or production throughput.

## 3. SUPPORT DESK

### 3.1 Channels

Licensor shall provide a support desk that Licensee may contact through the following channels:

(a) a dedicated telephone line for Licensee: (919) 555-0199;

(b) email to support@vosandsystems.com; and

(c) the Support Portal.

### 3.2 Hours of Coverage

(a) The support desk shall be available during Business Hours for all Incidents.

(b) For Severity 1 Incidents affecting Live Production at either Licensed Site, the support desk shall be available twenty-four hours a day, seven days a week, including weekends and public holidays. Licensee shall report those Incidents by telephone. Licensor shall staff the line with a support engineer qualified to diagnose all three modules of the Licensed Software. It shall not use an answering service that only takes messages.

(c) For Severity 2 Incidents affecting Live Production outside Business Hours, Licensor shall provide on-call coverage from 6:00 a.m. to 10:00 p.m. Eastern Time on Saturdays, Sundays and public holidays.

### 3.3 Support Desk Availability

The telephone channel in Section 3.1(a) shall be answered by a live support engineer within fifteen (15) minutes for at least ninety-five percent (95%) of calls during each Measurement Period, within the hours of coverage applicable to the relevant Incident.

### 3.4 Language and Personnel

All Support Services shall be provided in English by Licensor personnel or approved subcontractors who are trained on the Licensed Software as configured for Licensee. Licensor shall maintain a written summary of Licensee's configuration, integrations and site-specific settings for each Licensed Site. Support engineers shall have access to that summary when handling Licensee Incidents.

### 3.5 Authorized Contacts

Licensee may designate up to twelve (12) individuals at each Licensed Site and at its Greenville head office as authorized support contacts. Licensee may change those designations at any time by notice through the Support Portal. Any authorized contact may log, update and close Incidents.

## 4. SEVERITY LEVELS

### 4.1 Classification

Each Incident shall be assigned one of the following Severity Levels:

| Severity Level | Description |
|---|---|
| **Severity 1** | A Critical Function is unavailable or is producing materially incorrect results at a Licensed Site in Live Production, and no Workaround is available. Examples include: line monitoring data not being captured for one or more production lines; operators unable to log in at multiple terminals on a production line; the vision defect inspection module failing to flag defects, or flagging rolls as defective at a rate that requires a line to be stopped or inspection to be performed manually; or failure of the enterprise resource planning interface that prevents release of production orders. |
| **Severity 2** | A Critical Function is materially degraded at a Licensed Site in Live Production, or a Severity 1 Incident has been reduced by a Workaround. Production can continue, but with significant manual intervention, reduced throughput, reduced inspection coverage or loss of reporting data. |
| **Severity 3** | A non-critical function is unavailable or degraded, or a Critical Function has a minor defect that does not materially affect production, inspection or reporting. Examples include errors in non-production reports, dashboards or administrative screens. |
| **Severity 4** | A cosmetic defect, a documentation error, a general question about the use or configuration of the Licensed Software, or a request for enhancement. |

### 4.2 Assignment of Severity Level

Licensee shall assign the initial Severity Level when it logs an Incident, acting reasonably and in accordance with Section 4.1. Licensor may propose a different Severity Level if it reasonably believes that the Incident has been misclassified, and shall give reasons. Until the parties agree on a reclassification, the Severity Level assigned by Licensee applies. Disagreements that are not resolved between the support teams shall be escalated under Section 6.4.

### 4.3 Reclassification

A Severity 1 Incident may be reclassified as Severity 2 once a Workaround has been implemented and Licensee has confirmed that the Workaround is effective. The Resolution Time for the original Severity 1 Incident stops at that point. A new Resolution Time for Severity 2 begins, which ends on permanent Resolution. If the Workaround fails, the Incident reverts to Severity 1 and the Severity 1 Resolution Time resumes from the point at which it stopped.

### 4.4 Pre-Go-Live Incidents

Before Go-Live at a Licensed Site, Incidents arising during installation, configuration and acceptance testing at that Licensed Site are handled under the Implementation Plan and Section 3.6 of the Agreement. The Response Times and Resolution Times in Section 5 apply to those Incidents, but Service Credits do not accrue for them.

## 5. RESPONSE AND RESOLUTION TARGETS

### 5.1 Targets

Licensor shall meet the following targets for each Incident:

| Severity Level | Response Time | Status updates | Workaround target | Resolution Time |
|---|---|---|---|---|
| **Severity 1** | 30 minutes, 24x7 | Every 2 hours until Workaround, then every 8 hours | 4 hours | 24 hours |
| **Severity 2** | 2 hours (within coverage under Section 3.2) | Every 8 hours during Business Hours | 1 Business Day | 5 Business Days |
| **Severity 3** | 1 Business Day | Weekly | Not applicable | 20 Business Days, or the next scheduled maintenance release, whichever is earlier |
| **Severity 4** | 3 Business Days | On request | Not applicable | Documentation corrections in the next maintenance release; enhancement requests considered under Section 13.3 |

### 5.2 Service Level Attainment

For each Measurement Period, Licensor shall meet:

(a) the Response Time for one hundred percent (100%) of Severity 1 Incidents and at least ninety-five percent (95%) of Severity 2 Incidents; and

(b) the Resolution Time for one hundred percent (100%) of Severity 1 Incidents and at least ninety percent (90%) of Severity 2 Incidents.

Severity 3 and Severity 4 targets are measured and reported under Section 9 but do not give rise to Service Credits.

### 5.3 Continuous Effort

For Severity 1 Incidents, Licensor shall work continuously, twenty-four hours a day, until a Workaround is implemented. It shall then continue to use diligent efforts until Resolution. For Severity 2 Incidents, Licensor shall work diligently during the hours of coverage in Section 3.2 until Resolution.

### 5.4 Suspension of Time

The Response Time and Resolution Time for an Incident are suspended only during any period in which:

(a) Licensor has requested information, remote access or on-site access reasonably necessary to diagnose or correct the Incident, and Licensee has not provided it, measured from the time of the request until it is provided;

(b) Licensee has asked Licensor in writing to defer work on the Incident, for the period of the deferral; or

(c) a correction has been delivered and Licensee is verifying it, for up to two (2) Business Days for Severity 1 and Severity 2 Incidents.

Licensor shall record each suspension in the Support Portal with the reason and the start and end times.

### 5.5 On-Site Attendance

If a Severity 1 Incident at a Licensed Site is not Resolved or subject to an effective Workaround within eight (8) hours of being logged, and the Incident cannot be resolved remotely, Licensor shall, at Licensee's request, send a qualified engineer to the affected Licensed Site. The engineer shall arrive within twenty-four (24) hours of the request. On-site attendance under this Section 5.5 is at no additional charge to Licensee. Section 5.8 of the Agreement does not apply to the expenses of that attendance.

## 6. INCIDENT MANAGEMENT

### 6.1 Logging

An Incident is logged when Licensee reports it through any channel in Section 3.1, or when Licensor detects it and records it in the Support Portal. For Incidents reported by email or through the Support Portal outside the applicable hours of coverage, the Incident is logged at the start of the next period of coverage. Severity 1 Incidents reported by telephone are logged when the call is placed. Licensor shall issue a unique ticket number for each Incident and record the time it was logged.

### 6.2 Information from Licensee

When logging an Incident, Licensee shall provide, to the extent reasonably available, the affected Licensed Site, module, production line or inspection station, a description of the symptoms, the time at which they were first observed, and any error messages or log files. Licensee is not required to diagnose the cause of an Incident.

### 6.3 Remote Access

Licensor shall access Licensee's systems for the purpose of diagnosing or correcting Incidents only in accordance with Section 4.6 of the Agreement. Licensee shall maintain the secure remote access method approved under that Section so that it is available to Licensor on a 24x7 basis for Severity 1 Incidents.

### 6.4 Escalation

If a Response or Resolution target is missed, or Licensee is dissatisfied with the progress of an Incident, Licensee may escalate it through the following levels. Each level shall respond within the period shown for Severity 1 and Severity 2 Incidents:

| Level | Licensor role | Response to escalation |
|---|---|---|
| Level 1 | Support Desk Manager | 1 hour |
| Level 2 | Director of Customer Support | 4 hours |
| Level 3 | Vice President, Customer Operations | 1 Business Day |

Licensor shall provide the names and contact details of the persons holding these roles on the Schedule Date and shall keep them current in the Support Portal. Escalation under this Section 6.4 is separate from, and does not start, the dispute escalation process under Section 16.2 of the Agreement.

### 6.5 Root Cause Analysis

Within ten (10) Business Days after Resolution of each Severity 1 Incident, and of any Severity 2 Incident that recurs within a Measurement Period, Licensor shall deliver to Licensee a written root cause analysis. The analysis shall describe the Incident, its timeline, its root cause, the corrective action taken and the preventive measures Licensor will implement. It shall also give the target dates for those measures.

### 6.6 Closure

Licensor may close an Incident only after Resolution and after notice to the Licensee contact who logged it. If Licensee reports within ten (10) Business Days after closure that the same Incident has recurred, the Incident shall be reopened with its original Severity Level and logging time, and the period during which it was closed shall not count toward the Resolution Time.

## 7. HYPERCARE

### 7.1 On-Site Hypercare

As provided in Item 13 of the Commercial Terms, during Phase 1 and Phase 2 Licensor shall provide on-site hypercare support at each Licensed Site for the ten (10) production days immediately following Go-Live at that site, at no additional charge.

### 7.2 Hypercare Staffing

During each hypercare period, Licensor shall have at least one engineer on site at the affected Licensed Site for each production shift. The engineer shall be qualified in the modules going live, and the vision defect inspection module shall be covered by an engineer with experience in defect model tuning. The implementation project lead or technical lead designated under Section 15.4 of the Agreement shall be available by telephone throughout the hypercare period.

### 7.3 Hypercare Incidents

Incidents arising during a hypercare period are subject to the Response Times and Resolution Times in Section 5. Severity 1 Incidents arising during a hypercare period shall be attended immediately by the on-site engineer.

### 7.4 Hypercare Exit Report

At the end of each hypercare period, Licensor shall deliver a written report to Licensee's project manager. The report shall list all Incidents raised during the period and their status, and give an assessment of the readiness of the Licensed Software for steady-state support at that Licensed Site.

## 8. PLANNED MAINTENANCE AND UPDATES

### 8.1 Scheduling

Licensor shall agree the timing of all Planned Maintenance that requires downtime of any Critical Function with Licensee's site contact at the affected Licensed Site. It shall give at least ten (10) Business Days' notice of each proposed window. Planned Maintenance shall be scheduled during production changeovers, scheduled line shutdowns or other periods nominated by Licensee. It shall not be scheduled during Live Production runs unless Licensee agrees in writing.

### 8.2 Duration

Planned Maintenance at a Licensed Site shall not exceed six (6) hours of downtime of any Critical Function in a single window, or twelve (12) hours in total in any Measurement Period, unless Licensee agrees otherwise in writing.

### 8.3 Emergency Maintenance

Licensor may perform emergency maintenance on shorter notice where necessary to address a security vulnerability or to Resolve a Severity 1 Incident. Licensor shall give Licensee as much notice as is reasonably practicable and shall coordinate the timing with the affected Licensed Site.

### 8.4 Updates

Updates shall be provided in accordance with Sections 4.3 and 4.4 of the Agreement. Each Update shall be accompanied by release notes that describe the changes, any known issues, and any effect on the integrations described in Special Term S-2 of Order Form No. 1. Licensor shall make each maintenance release available for installation in Licensee's test environment before it is installed in Live Production. Licensee may defer the installation of a non-security Update in Live Production for up to ninety (90) days to complete its own testing and, for the vision defect inspection module, any revalidation required under the Quality Agreement.

### 8.5 Security Patches

Licensor shall make available a patch or Workaround for any vulnerability in the Licensed Software rated critical under the Common Vulnerability Scoring System (version 3.1 or later) within fourteen (14) days after Licensor becomes aware of it. For vulnerabilities rated high, the period is thirty (30) days.

## 9. MEASUREMENT AND REPORTING

### 9.1 Records

Licensor shall record in the Support Portal, for each Incident, the time logged, the Severity Level and any changes to it, the times of Response, Workaround and Resolution, any suspension under Section 5.4, and the actions taken. Licensee shall have read access to these records at all times.

### 9.2 Monthly Report

Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a service level report covering that Measurement Period. The report shall include:

(a) the number of Incidents logged at each Licensed Site, by module and Severity Level;

(b) Licensor's attainment of each Service Level, including support desk availability under Section 3.3;

(c) details of each missed Service Level and the reasons for it;

(d) the Service Credits accrued, with the calculation;

(e) Planned Maintenance and emergency maintenance performed, with the downtime of each Critical Function;

(f) the status of open root cause analyses and preventive measures; and

(g) trends in Incidents and any recommendations for reducing them.

### 9.3 Disputes about Measurement

Licensee may dispute any report within thirty (30) days after receipt by written notice to Licensor's account executive. The parties shall review the disputed records together within ten (10) Business Days after the notice. Any dispute not resolved by that review may be escalated under Section 16.2 of the Agreement.

## 10. SERVICE CREDITS

### 10.1 Accrual

If Licensor fails to meet a Service Level in a Measurement Period, Service Credits accrue as follows, each expressed as a percentage of the Monthly Fee:

| Service Level failure | Service Credit |
|---|---|
| Each Severity 1 Incident not Responded to within the Response Time | 2% |
| Each Severity 1 Incident without an effective Workaround within 4 hours | 3% |
| Each Severity 1 Incident not Resolved within the Resolution Time | 5%, plus 2% for each further full 24-hour period until Resolution |
| Severity 2 Response Time attainment below 95% | 2% |
| Severity 2 Resolution Time attainment below 90% | 3% |
| Support desk availability under Section 3.3 below 95% | 1% |
| Planned Maintenance exceeding the limits in Section 8.2, or performed without the notice required by Section 8.1 | 2% per occurrence |
| Failure to deliver a root cause analysis under Section 6.5 within the required period | 1% per analysis |

### 10.2 Cap

The total Service Credits accruing in any Measurement Period shall not exceed twenty-five percent (25%) of the Monthly Fee.

### 10.3 Application

Licensor shall apply accrued Service Credits as a credit against the next invoice for the Annual License Fee. If no further invoice is due, because the Agreement has expired or terminated or for any other reason, Licensor shall pay the amount of accrued Service Credits to Licensee within thirty (30) days after the end of the Term. Licensee is not required to claim Service Credits; they accrue automatically on the basis of the monthly report and any adjustment agreed or determined under Section 9.3.

### 10.4 Nature of Service Credits

Service Credits are subject to Section 11.6 of the Agreement.

## 11. CHRONIC FAILURE

### 11.1 Definition

A "**Chronic Failure**" occurs if:

(a) Licensor fails to meet the Severity 1 Resolution Time for three (3) or more Incidents affecting the same module in any rolling period of six (6) consecutive Measurement Periods;

(b) Service Credits reach the cap in Section 10.2 in any two (2) consecutive Measurement Periods, or in any three (3) Measurement Periods within a rolling period of twelve (12) Measurement Periods; or

(c) the same Critical Function at a Licensed Site is unavailable due to Severity 1 Incidents for more than forty-eight (48) hours in total in any Measurement Period.

### 11.2 Remediation Plan

Within ten (10) Business Days after a Chronic Failure, Licensor shall deliver a written remediation plan to Licensee. The plan shall describe the causes of the Chronic Failure, the actions Licensor will take to correct them and the dates by which those actions will be completed. The parties shall review the plan at a meeting convened under Section 13.2 within five (5) Business Days after its delivery. Licensor shall implement the plan as agreed.

### 11.3 Termination for Chronic Failure

A Chronic Failure is a material breach of the Agreement for the purposes of Section 12.3 of the Agreement. Licensee may terminate the Agreement with respect to the affected module of the Licensed Software or the affected Licensed Site under that Section. Section 12.6 of the Agreement applies to any such partial termination.

## 12. EXCLUSIONS

### 12.1 Excluded Causes

A failure to meet a Service Level does not count toward Service Credits or a Chronic Failure to the extent that it is caused by:

(a) any of the matters described in Section 4.5 of the Agreement;

(b) a Force Majeure Event under Section 17.2 of the Agreement, subject to Licensor's business continuity and disaster recovery obligations under that Section;

(c) failure of hardware, networks, cameras, lighting or terminals that Licensee is responsible for providing under Section 3.4(b) of the Agreement and Special Term S-1 of Order Form No. 1, except where the equipment was confirmed by Licensor under that Special Term or the failure is caused by the Licensed Software; or

(d) Planned Maintenance performed in accordance with Section 8.

### 12.2 Licensor to Assist

Where an Incident appears to arise from an excluded cause, Licensor shall nonetheless provide a Response within the applicable Response Time and shall use reasonable efforts to identify the cause. Licensor shall notify Licensee promptly, with supporting evidence, once it determines that the Incident arises from an excluded cause.

### 12.3 Chargeable Assistance

If Licensee asks Licensor to correct an Incident that arises from an excluded cause under Section 12.1(a), Licensor may charge for that work in accordance with the last paragraph of Section 4.5 of the Agreement.

## 13. GOVERNANCE

### 13.1 Service Managers

Each party shall appoint a service manager responsible for the operation of this Schedule. Licensor's service manager shall be the primary point of contact for service level reporting, escalations not resolved under Section 6.4 and root cause analyses.

### 13.2 Service Review Meetings

The service managers shall meet monthly, by video conference or in person, during the first six (6) Measurement Periods after the first Go-Live, and quarterly afterwards. Either service manager may convene an additional meeting on five (5) Business Days' notice. At each meeting, the service managers shall review the latest monthly report, open Severity 1 and Severity 2 Incidents, root cause analyses, upcoming Planned Maintenance and Updates, and any remediation plan in progress.

### 13.3 Enhancement Requests

Licensee may submit enhancement requests through the Support Portal. Licensor shall acknowledge each request and, at the next quarterly service review meeting, indicate whether the enhancement is on its product roadmap. Enhancement requests are not Incidents and do not give rise to Service Credits. Licensor is not obliged to implement any enhancement except as provided in an Update made generally available, or as agreed by change request under Section 3.7 of the Agreement.

### 13.4 Annual Review

Once in each year of the Term, at a quarterly service review meeting, the parties shall review the Service Levels and Severity Level definitions in light of Licensee's production experience and any changes to the Licensed Software or the Licensed Sites. No change to this Schedule takes effect unless it is made in accordance with Section 14.

## 14. GENERAL

### 14.1 Amendment

This Schedule may be amended only in accordance with Section 17.4 of the Agreement.

### 14.2 Notices

Operational communications under this Schedule, including the logging of Incidents, status updates and monthly reports, may be given through the Support Portal or by email between the contacts identified in Item 10 of the Commercial Terms or designated under Section 3.5 of this Schedule. Notices of a Chronic Failure, notices of termination and notices disputing a report shall also be given in accordance with Section 17.1 of the Agreement.

### 14.3 Counterparts

This Schedule may be executed in counterparts and signed electronically, in accordance with Section 17.14 of the Agreement.

## 15. SIGNATURES

The parties have caused this Schedule to be executed by their duly authorized representatives as of the Schedule Date.

**VOSAND SYSTEMS LLC**

By: ______________________________
Name: Marcus D. Ellery
Title: Chief Executive Officer
Date: March 2, 2026

**NAILUS TECHNICAL FABRICS, INC.**

By: ______________________________
Name: Renata K. Whitlow
Title: Chief Operating Officer
Date: March 2, 2026