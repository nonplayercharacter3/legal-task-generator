# SERVICE LEVEL SCHEDULE

**Schedule Reference:** KET-MOV-SLS-2026-001
**Schedule Date:** March 2, 2026
**Governing Agreement:** Software License Agreement between Kogouv Engine Technologies, Inc. and Movusk Interactive, Inc. dated as of March 2, 2026 (the "**Agreement**")
**Related Order Form:** Order Form No. KET-MOV-2026-001 dated March 2, 2026 (the "**Order Form**")

This Service Level Schedule is entered into by **Kogouv Engine Technologies, Inc.**, a Delaware corporation ("**Licensor**"), and **Movusk Interactive, Inc.**, a New York corporation ("**Licensee**"). It is the "Service Level Schedule" referred to in Sections 1.19, 4.1 and 4.2 of the Agreement and Section 6 of the Order Form.

## 1. INTRODUCTION AND SCOPE

1.1 **Purpose.** This Service Level Schedule sets out the technical support, maintenance and related services that Licensor shall provide to Licensee for the Licensed Products during the Term, in accordance with Section 4.1 of the Agreement. It also sets out the response and resolution targets, version support periods, developer portal availability commitment and service credits that apply to those services.

1.2 **Support Tier.** Under Section 6.1 of the Order Form, Licensee is entitled to the "Enterprise" support tier for the full Term. Unless this Service Level Schedule states otherwise, each commitment in it is made at the Enterprise tier.

1.3 **Covered Products.** This Service Level Schedule applies to:

(a) the Licensed Engine, including Engine Source Code and Redistributable Components;

(b) the Developer Tools identified as DT-1 to DT-8 in Section 2.3 of the Order Form; and

(c) the Documentation,

in each case for every Supported Version (as defined in Section 2) and for the platforms listed in Section 2.5 of the Order Form.

1.4 **Interpretation.** Capitalized terms used but not defined in this Service Level Schedule have the meanings given in the Agreement or the Order Form. References to Sections are to sections of this Service Level Schedule unless stated otherwise.

## 2. DEFINITIONS

2.1 "**Business Day**" means any day other than a Saturday, a Sunday or a public holiday in New York, New York.

2.2 "**Business Hours**" means 7:00 a.m. to 7:00 p.m. Eastern Time on each Business Day, together with the extended coverage described in Section 3.3.

2.3 "**Designated Contact**" means one of the up to twenty-five (25) named individuals designated by Licensee under Section 6.2 of the Order Form.

2.4 "**Error**" means a reproducible failure of a Supported Version of the Licensed Products to perform materially in accordance with the Documentation, including any crash, data corruption, build failure, incorrect output, performance regression or certification blocker that is attributable to the Licensed Products.

2.5 "**Incident**" means a support request submitted by a Designated Contact reporting an Error or requesting technical assistance with the Licensed Products.

2.6 "**Portal**" means Licensor's developer portal and support portal through which Licensee accesses the Licensed Products, Updates, Documentation, Engine Source Code mirror tokens and the support ticketing system.

2.7 "**Resolution**" means that Licensor has delivered: (a) a code fix, patch or Update that corrects the Error; (b) a Workaround that Licensee, acting reasonably, confirms permits it to continue its development, certification or live operations without material impairment; or (c) a Documentation correction where the Error arises from incorrect Documentation. "**Resolved**" has a corresponding meaning.

2.8 "**Response**" means the first substantive reply to an Incident by a qualified Licensor support engineer, acknowledging the Incident, confirming the assigned Severity Level and either requesting specific further information or describing the initial diagnostic steps being taken. An automated acknowledgement is not a Response.

2.9 "**Severity Level**" means the classification of an Incident under Section 4.

2.10 "**Supported Version**" means each major version of the Licensed Engine and the Developer Tools during the period described in Section 6.3.

2.11 "**Workaround**" means a temporary procedure, configuration change or code change that avoids or mitigates the effect of an Error pending a permanent fix.

## 3. SUPPORT CHANNELS AND COVERAGE

3.1 **Support Portal.** Designated Contacts may submit Incidents at any time through the ticketing system on the Portal. Each Incident shall receive a unique ticket number. Licensee may view the status, history and assigned engineer of every open and closed Incident through the Portal.

3.2 **Priority Escalation Channel.** In addition to the Portal, Designated Contacts may report Severity 1 and Severity 2 Incidents through Licensor's priority escalation channel, consisting of a dedicated telephone line staffed twenty-four (24) hours a day, seven (7) days a week, and a dedicated shared messaging channel between Licensor's support team and Licensee's engineering leads. Licensor shall provide Licensee with the access details for the priority escalation channel within ten (10) Business Days after the Order Effective Date.

3.3 **Coverage Hours.**

(a) **Severity 1.** Severity 1 Incidents are supported twenty-four (24) hours a day, seven (7) days a week, including public holidays.

(b) **Severity 2.** Severity 2 Incidents are supported twenty-four (24) hours a day on Business Days, and from 9:00 a.m. to 5:00 p.m. Eastern Time on other days during any Launch Window notified under Section 8.3.

(c) **Severity 3 and Severity 4.** Severity 3 and Severity 4 Incidents are supported during Business Hours. In recognition of Licensee's development locations in Montréal, Québec and Kraków, Poland, as identified in Section 4.4 of the Order Form, Licensor shall also provide coverage for Severity 3 Incidents from 8:00 a.m. to 5:00 p.m. Central European Time on each day that is a business day in Poland.

3.4 **Language.** All support shall be provided in English. Licensor shall use reasonable efforts to accommodate French-language communication with Licensee's Montréal studio where requested.

3.5 **Qualified Personnel.** Licensor shall staff all support services with engineers who are trained on the Licensed Engine and the Developer Tools. Severity 1 and Severity 2 Incidents involving Engine Source Code, the rendering pipeline, platform modules or the build pipeline shall be handled by engineers with direct access to Licensor's engine development team.

3.6 **Remote Access.** Where Licensee agrees, Licensor support engineers may access Licensee systems through a screen-sharing session controlled by Licensee in order to diagnose an Incident. Licensor shall not access any Licensee system without Licensee's express permission for each session. Licensor shall comply with Licensee's reasonable security instructions during any such session. Any information Licensor obtains during such a session is Licensee's Confidential Information under Section 8 of the Agreement.

## 4. SEVERITY LEVELS

4.1 **Classification.** Each Incident shall be assigned one of the following Severity Levels:

| Severity Level | Description | Examples |
|---|---|---|
| **Severity 1 (Critical)** | An Error that prevents Licensee from building, shipping, certifying or operating a Licensed Game, or that causes a crash, data loss or security vulnerability in a commercially released Licensed Game affecting a material number of end users, with no Workaround available. | Runtime crash on launch on a supported platform; build pipeline cannot produce a shippable build; security vulnerability in Redistributable Components; platform certification failure attributable to the Licensed Engine within thirty (30) days of a submission deadline. |
| **Severity 2 (High)** | An Error that materially impairs development or live operations of a Licensed Game, or a Severity 1 Error for which a Workaround is available but which materially degrades performance or productivity. | Editor crashes affecting a team; significant performance regression after an Update; profiler or debugger unusable on a target platform; asset import failures affecting a production pipeline. |
| **Severity 3 (Medium)** | An Error that causes a non-critical loss of functionality or inconvenience, where a reasonable Workaround is available. | Isolated tool defects; non-blocking rendering artifacts; localization toolkit defects with a manual workaround. |
| **Severity 4 (Low)** | A request for information, a Documentation question, a cosmetic defect or a feature request. | API usage questions; Documentation errors; enhancement suggestions. |

4.2 **Assignment.** The Designated Contact submitting an Incident shall propose a Severity Level. Licensor shall accept the proposed Severity Level unless, acting reasonably, it considers that the Incident does not meet the description for that Severity Level. In that case Licensor shall explain the basis for any reclassification in its Response. Disagreements about classification shall be escalated under Section 9, and the Incident shall be handled at the Severity Level proposed by Licensee until the disagreement is resolved.

4.3 **Reclassification.** The Severity Level of an Incident may be raised at any time if the impact of the Error increases. It may be lowered with Licensee's agreement, which shall not be unreasonably withheld, once a Workaround is provided.

## 5. RESPONSE AND RESOLUTION TARGETS

5.1 **Targets.** Licensor shall meet the following targets for each Incident:

| Severity Level | Response Target | Status Update Frequency | Workaround Target | Resolution Target |
|---|---|---|---|---|
| Severity 1 | 1 hour (24x7) | Every 4 hours until a Workaround is provided, then daily | 24 hours | 5 calendar days |
| Severity 2 | 4 hours | Daily | 3 Business Days | 15 Business Days |
| Severity 3 | 1 Business Day | Weekly | 10 Business Days | Next scheduled maintenance release, and in any event within 90 days |
| Severity 4 | 2 Business Days | On request | Not applicable | Reasonable efforts, including consideration for a future release |

5.2 **Measurement.** Response and Resolution times are measured from the time the Incident is logged on the Portal or, for Incidents reported through the priority escalation channel, from the time of the call or message. The clock is suspended only for the periods during which Licensor is awaiting information or access from Licensee that it has specifically requested and that is reasonably necessary to progress the Incident. Licensor shall record each suspension in the ticket.

5.3 **Continuous Effort.** For Severity 1 Incidents, Licensor shall assign dedicated engineering resources to work continuously, twenty-four (24) hours a day, until a Workaround is provided, and shall then continue to work diligently towards a permanent fix. Licensee shall make a suitably qualified Designated Contact reasonably available during that period.

5.4 **Workaround Follow-Up.** Where an Incident is Resolved by a Workaround, Licensor shall continue to work towards a permanent fix and shall include that fix in a maintenance release or Update within ninety (90) days, unless Licensee agrees that a permanent fix is not required.

5.5 **Root Cause Analysis.** For each Severity 1 Incident, Licensor shall deliver to Licensee a written root cause analysis within ten (10) Business Days after Resolution. The analysis shall describe the cause of the Error, the corrective actions taken and the preventive measures Licensor will implement.

5.6 **Warranty Interaction.** Licensor's correction of non-conformities reported under the performance warranty in Section 9.2 of the Agreement shall be carried out under this Section 5. The sixty (60) day correction period in Section 9.2 of the Agreement runs from Licensee's written notice and is not extended by any suspension of the clock under Section 5.2.

## 6. MAINTENANCE, UPDATES AND VERSION SUPPORT

6.1 **Maintenance Releases.** Licensor shall issue maintenance releases for each Supported Version not less than once per calendar quarter. Each release shall contain accumulated bug fixes, security patches and platform compatibility updates. Each maintenance release shall be accompanied by release notes identifying the Errors corrected, any known issues and any changes affecting backward compatibility.

6.2 **Updates.** In accordance with Section 4.2 of the Agreement, Licensor shall make each Update available to Licensee through the Portal promptly after, and in any event not later than the same day as, it is made generally available to Licensor's other licensees. Licensee is not required to adopt any Update. Licensor shall not condition support for a Supported Version on Licensee's adoption of a later version, except as provided in Section 6.4.

6.3 **Version Support Period.** Each major version of the Licensed Engine and the Developer Tools is a Supported Version from its general availability release until **eighteen (18) months after the general availability release of the next major version**. This is the period referred to in Section 4.2 of the Agreement. During the version support period Licensor shall provide full support under Section 5 and maintenance releases under Section 6.1 for that version.

6.4 **Extended Security Support.** After the version support period for a major version ends, and for the remainder of the Term, Licensor shall continue to provide security patches for Severity 1 security vulnerabilities in the Redistributable Components of that version where a Licensed Game built on that version has been commercially released and is in active distribution. For other Incidents relating to that version, Licensor shall provide commercially reasonable assistance, but the targets in Section 5.1 do not apply.

6.5 **Major Version Notice.** Licensor shall give Licensee not less than ninety (90) days' notice through the Portal before the general availability of each new major version. That notice shall include a summary of material changes, deprecations and migration requirements. Licensor shall make pre-release builds available to Licensee's Source Code Seat holders on the same basis as to Licensor's other enterprise licensees.

6.6 **Deprecation.** Licensor shall not remove or materially reduce any documented feature of a Supported Version through a maintenance release. Any deprecation of a documented feature shall be announced not less than one major version in advance, with migration guidance in the Documentation.

6.7 **Engine Source Code Updates.** Each maintenance release and Update shall be reflected in the Engine Source Code repository at the same time as the corresponding object code is released. Licensor shall tag each release in the repository so that Licensee can mirror and merge it under Exhibit B to the Agreement.

6.8 **Scheduled Maintenance of the Portal.** Licensor may carry out scheduled maintenance of the Portal on not less than five (5) Business Days' notice. Scheduled maintenance shall not exceed eight (8) hours in any calendar month and shall be scheduled between 10:00 p.m. Saturday and 6:00 a.m. Sunday Eastern Time, unless Licensee agrees otherwise.

## 7. PORTAL AVAILABILITY

7.1 **Availability Commitment.** Licensor shall ensure that the Portal, including the ticketing system, the download service for the Licensed Products and Updates, and the Engine Source Code repository endpoint, is available to Licensee at least **99.5%** of the time in each calendar month, measured under Section 7.2.

7.2 **Calculation.** Monthly availability is calculated as:

> ((Total minutes in the month − Scheduled maintenance minutes − Excluded minutes − Unavailable minutes) ÷ (Total minutes in the month − Scheduled maintenance minutes − Excluded minutes)) × 100

The Portal is "unavailable" for any minute in which Designated Contacts are unable to log in, submit Incidents, or download the Licensed Products or Updates, as confirmed by Licensor's monitoring or reasonably demonstrated by Licensee. "Excluded minutes" are minutes of unavailability caused by the matters described in Section 13.

7.3 **Local Operation.** The Parties acknowledge that the Licensed Engine and the Developer Tools, once installed on Licensee systems, operate locally and do not depend on the availability of the Portal. Licensor shall not introduce any license check, activation step or online dependency that would prevent the installed Licensed Products from operating during Portal unavailability, other than the seat-management features described in the Documentation as at the Order Effective Date. Those features must permit offline operation for not less than thirty (30) days.

## 8. PLATFORM AND LAUNCH SUPPORT

8.1 **Certification Assistance.** Where Licensee reports that a Licensed Game has failed, or is at risk of failing, platform holder certification for a reason attributable to the Licensed Engine or the Forge Platform Modules (DT-8), Licensor shall treat the Incident as Severity 1 if the certification submission or resubmission deadline is within thirty (30) days, and otherwise as Severity 2.

8.2 **Platform SDK Updates.** Licensor shall release an update to the relevant Forge Platform Module within sixty (60) days after a platform holder makes generally available a new mandatory SDK version or certification requirement for a platform listed in Section 2.5 of the Order Form. This applies only where the update is required for Licensed Games built on a Supported Version to continue to pass certification. Where the platform holder requires compliance by an earlier date, Licensor shall use commercially reasonable efforts to meet that date.

8.3 **Launch Windows.** Licensee may notify Licensor through its technical account manager of the release date of a Licensed Game not less than thirty (30) days in advance. The period from fourteen (14) days before to fourteen (14) days after that release date is a "**Launch Window**". During a Launch Window:

(a) Licensor shall designate a named senior support engineer as the primary contact for Incidents relating to that Licensed Game;

(b) the extended coverage in Section 3.3(b) applies to Severity 2 Incidents relating to that Licensed Game; and

(c) Licensor shall not schedule Portal maintenance under Section 6.8 without Licensee's consent.

Licensee may notify up to six (6) Launch Windows in each Contract Year. Additional Launch Windows may be agreed by the Parties' relationship managers.

## 9. ESCALATION

9.1 **Escalation Path.** If an Incident is not progressing in accordance with Section 5, or if the Parties disagree about the Severity Level of an Incident, Licensee may escalate the Incident through the following levels:

| Level | Licensor Contact | Escalation Timing (Severity 1) | Escalation Timing (Severity 2) |
|---|---|---|---|
| Level 1 | Support Duty Manager | Immediately on missed Response Target | 1 Business Day after missed target |
| Level 2 | Technical Account Manager | 4 hours after Level 1 | 2 Business Days after Level 1 |
| Level 3 | Director of Customer Engineering | 12 hours after Level 2 | 3 Business Days after Level 2 |
| Level 4 | Chief Technology Officer | 24 hours after Level 3 | 5 Business Days after Level 3 |

9.2 **Escalation Contacts.** Licensor shall publish and maintain the names, telephone numbers and email addresses of each escalation contact on the Portal and shall update them within two (2) Business Days after any change.

9.3 **Relationship with Dispute Escalation.** Escalation of an Incident under this Section 9 is an operational process. It does not constitute notice of a dispute under Section 14.1 of the Agreement and does not limit either Party's rights under Section 14 of the Agreement.

## 10. SERVICE CREDITS

10.1 **Entitlement.** If Licensor fails to meet a service level in the table below, Licensee is entitled to the service credit stated, calculated as a percentage of one-twelfth (1/12) of the Annual License Fee for the Contract Year in which the failure occurs (the "**Monthly Fee Equivalent**"):

| Service Level Failure | Service Credit |
|---|---|
| Severity 1 Response Target missed | 5% of Monthly Fee Equivalent per Incident |
| Severity 1 Workaround Target missed | 10% of Monthly Fee Equivalent per Incident, plus 5% for each additional full 24-hour period |
| Severity 2 Response Target missed on more than two (2) Incidents in a calendar month | 5% of Monthly Fee Equivalent |
| Severity 2 Resolution Target missed on more than two (2) Incidents in a calendar month | 5% of Monthly Fee Equivalent |
| Portal availability between 99.0% and 99.5% in a calendar month | 5% of Monthly Fee Equivalent |
| Portal availability between 97.0% and 99.0% in a calendar month | 10% of Monthly Fee Equivalent |
| Portal availability below 97.0% in a calendar month | 20% of Monthly Fee Equivalent |
| Platform Module update under Section 8.2 not released within the required period | 10% of Monthly Fee Equivalent for each full 30-day period of delay |

10.2 **Monthly and Annual Limits.** The total service credits for any calendar month shall not exceed fifty percent (50%) of the Monthly Fee Equivalent. The total service credits for any Contract Year shall not exceed fifteen percent (15%) of the Annual License Fee for that Contract Year.

10.3 **Claiming Credits.** Licensor shall calculate the service credits due for each calendar month and include them in the monthly service report under Section 11.1. Licensee may also claim a service credit by written notice to Licensor's technical account manager within sixty (60) days after the end of the month in which the failure occurred. Licensor shall confirm or reasonably dispute the claim within fifteen (15) Business Days. Any dispute shall be escalated under Section 9.

10.4 **Application.** Service credits shall be applied against the next invoice for the Annual License Fee. Any service credits remaining at the end of the Term, or accrued in the final Contract Year, shall be paid to Licensee within thirty (30) days after the end of the Term.

10.5 **Nature of Credits.** Service credits are a price adjustment reflecting the reduced value of the services and are not a penalty. The award of a service credit does not limit Licensee's rights under Section 9.2 or Section 13.2 of the Agreement.

10.6 **Chronic Failure.** If Licensor fails to meet the Severity 1 Workaround Target on three (3) or more Incidents in any rolling period of six (6) months, or Portal availability falls below 97.0% in any two (2) consecutive calendar months, that failure is a material breach of the Agreement for the purposes of Section 13.2 of the Agreement.

## 11. REPORTING AND GOVERNANCE

11.1 **Monthly Service Report.** Within ten (10) Business Days after the end of each calendar month, Licensor shall provide Licensee with a service report through the Portal setting out:

(a) the number of Incidents opened, Resolved and remaining open, by Severity Level;

(b) actual Response, Workaround and Resolution times against the targets in Section 5.1;

(c) Portal availability for the month, calculated under Section 7.2, and details of any unavailability;

(d) maintenance releases and Updates issued during the month;

(e) service credits accrued under Section 10; and

(f) any root cause analyses delivered under Section 5.5.

11.2 **Monthly Review Call.** The technical account manager assigned under Section 4.4 of the Agreement and Section 6.3 of the Order Form shall hold a monthly review call with Licensee's technical contact. The call shall cover the monthly service report, open Severity 1 and Severity 2 Incidents, upcoming Launch Windows and planned Updates.

11.3 **Quarterly Business Review.** The technical account manager shall hold a quarterly business review with Licensee's relationship manager. The review shall cover service performance trends, roadmap and major version planning, platform certification status, and any proposed changes to this Service Level Schedule.

11.4 **Annual Review.** Not later than sixty (60) days before the end of each Contract Year, the Parties' relationship managers shall review this Service Level Schedule in good faith in light of Licensee's development plans and the performance data for the Contract Year. Any changes agreed shall be made only in accordance with Section 14.

## 12. LICENSEE RESPONSIBILITIES

12.1 **Designated Contacts.** Licensee shall maintain its list of Designated Contacts on the Portal. Each Designated Contact shall have reasonable technical familiarity with the Licensed Products. Licensee may replace Designated Contacts at any time.

12.2 **Incident Information.** When submitting an Incident, Licensee shall provide such information as is reasonably available and relevant. This includes a description of the Error, the Supported Version and platform affected, steps to reproduce the Error, relevant logs, crash dumps or captures, and any Licensee Modifications that may be relevant.

12.3 **Reproduction Cases.** Where Licensor reasonably requires a reproduction case to diagnose an Error, Licensee shall use reasonable efforts to provide a minimal reproduction project. Licensee is not required to provide any Licensed Game, unreleased build or Licensee Content to Licensor. Any such material that Licensee elects to provide is Licensee's Confidential Information under Section 8 of the Agreement and shall be used by Licensor only to resolve the Incident and deleted on Resolution, unless Licensee agrees otherwise.

12.4 **Licensee Modifications.** Where an Error arises in a Licensed Engine build that includes Licensee Modifications, Licensor shall provide support for the Error to the extent it is reproducible in the unmodified Supported Version or is attributable to the unmodified portions of the Licensed Engine. Licensor shall also use reasonable efforts to provide advisory assistance on the interaction of Licensee Modifications with the Licensed Engine.

## 13. EXCLUSIONS

13.1 **Excluded Causes.** Licensor is not responsible for failing to meet a target in Section 5 or Section 7, and no service credit is payable, to the extent the failure is caused by:

(a) a Force Majeure Event under Section 16.4 of the Agreement;

(b) Licensee's failure to perform its responsibilities under Section 12, after Licensor has notified Licensee of the failure;

(c) Licensee Modifications, or Licensee Content, to the extent the Error is not reproducible in the unmodified Supported Version;

(d) use of the Licensed Products on a platform, operating system or hardware configuration not listed as supported in the Documentation;

(e) use of a version of the Licensed Products that is not a Supported Version, subject to Section 6.4;

(f) failures of Licensee's own networks, systems or internet connectivity; or

(g) scheduled maintenance carried out in accordance with Section 6.8.

13.2 **Third-Party Components.** Licensor shall provide support for Errors in Third-Party Components as integrated in the Licensed Products on the same basis as for other parts of the Licensed Products. Where a permanent fix depends on the third-party licensor, Licensor shall provide a Workaround in accordance with Section 5.1 and shall use commercially reasonable efforts to obtain a fix from the third-party licensor.

13.3 **Professional Services.** Custom development, porting of Licensed Games, performance optimization of Licensee Content, on-site engineering and training beyond the onboarding services in Section 5.4 of the Order Form are not support services under this Service Level Schedule. They are available as professional services under Section 4.5 of the Agreement and Section 7 of the Order Form.

## 14. CHANGES TO THIS SCHEDULE

14.1 **Amendment.** This Service Level Schedule may be amended only in accordance with Section 16.7 of the Agreement.

14.2 **No Reduction.** Licensor shall not reduce the level of support, the targets or the version support periods in this Service Level Schedule during the Term. Improvements that Licensor makes generally available to its Enterprise-tier licensees shall apply automatically to Licensee at no additional charge.

14.3 **Operational Details.** Licensor may update operational details, such as escalation contact names, telephone numbers and Portal procedures, by notice through the Portal under Section 9.2, provided that no update reduces any commitment in this Service Level Schedule.

## 15. COUNTERPARTS

15.1 **Execution.** This Service Level Schedule may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

---

## SIGNATURE PAGE

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of March 2, 2026.

**KOGOUV ENGINE TECHNOLOGIES, INC.**

By: ______________________________
Name: Daniela R. Whitcombe
Title: Chief Executive Officer
Date: March 2, 2026

**MOVUSK INTERACTIVE, INC.**

By: ______________________________
Name: Elias T. Varga
Title: President and Chief Operating Officer
Date: March 2, 2026

---

## ANNEX 1 — INCIDENT SUBMISSION TEMPLATE

Designated Contacts shall use the following fields, which are also built into the Portal ticketing system:

| Field | Description |
|---|---|
| Designated Contact | Name, studio location and contact details |
| Proposed Severity Level | Severity 1, 2, 3 or 4, with a brief justification |
| Product | Licensed Engine or Developer Tool reference (DT-1 to DT-8) |
| Version | Supported Version and maintenance release number |
| Platform | Target platform(s) affected |
| Licensee Modifications | Whether the build includes Licensee Modifications (yes/no) |
| Description | Summary of the Error and its impact |
| Reproduction Steps | Steps to reproduce, and whether a reproduction project is available |
| Attachments | Logs, crash dumps, captures or screenshots |
| Launch Window | Whether the Incident relates to a Licensed Game within a notified Launch Window |

## ANNEX 2 — MONTHLY SERVICE REPORT FORMAT

**Reporting Month:** [__]
**Prepared by:** [Technical Account Manager]

Part A — Incident Summary

| Severity Level | Opened | Resolved | Open at Month End | Response Target Met (%) | Resolution Target Met (%) |
|---|---|---|---|---|---|
| Severity 1 | | | | | |
| Severity 2 | | | | | |
| Severity 3 | | | | | |
| Severity 4 | | | | | |

Part B — Portal Availability

| Total Minutes | Scheduled Maintenance Minutes | Excluded Minutes | Unavailable Minutes | Availability (%) |
|---|---|---|---|---|
| | | | | |

Part C — Releases Issued

| Release | Version | Date | Summary |
|---|---|---|---|
| | | | |

Part D — Service Credits

| Failure | Section 10.1 Reference | Credit (% of Monthly Fee Equivalent) |
|---|---|---|
| | | |

Part E — Root Cause Analyses Delivered

| Incident Number | Date of Resolution | Date of Delivery |
|---|---|---|
| | | |