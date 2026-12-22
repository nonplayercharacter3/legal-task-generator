# QUALITY AGREEMENT

This Quality Agreement (this "**Quality Agreement**") is entered into as of March 2, 2025 (the "**QA Effective Date**") by and between:

**Kaidurt Systems, Inc.**, a Delaware corporation with its principal place of business at 1801 Westlake Avenue North, Suite 600, Seattle, Washington 98109 ("**Licensor**"); and

**Steiton Hospitality Group, LLC**, a Delaware limited liability company with its principal place of business at 410 Park Avenue South, 14th Floor, New York, New York 10016 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated as of March 2, 2025 (the "**Agreement**"). Under the Agreement, Licensor licenses to Licensee the Kaidurt Concierge PMS (property management and direct-booking engine modules) and performs related implementation, hosting, support and maintenance services.

B. Sections 7.1, 7.2, 7.3, 7.5 and 8.5 of the Agreement provide that the service levels, service credit terms, support priority classifications, response and resolution times, planned maintenance terms and recovery objectives for the Licensed Software are set out in the Quality Agreement.

C. The Parties are entering into this Quality Agreement to set out those commitments.

NOW, THEREFORE, in consideration of the mutual covenants in this Quality Agreement and the Agreement, and other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the Parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given to them in the Agreement. In this Quality Agreement, the following capitalized terms have the meanings set out below:

"**Availability**" means, for any Measurement Period, the percentage calculated under Section 3.2.

"**Emergency Maintenance**" means maintenance that is not Planned Maintenance and that Licensor reasonably determines must be performed urgently to address a material security vulnerability or an imminent threat to the stability or integrity of the Production Environment.

"**Excluded Downtime**" has the meaning given in Section 3.3.

"**Incident**" means any failure of the Licensed Software to operate in material conformity with the Documentation, any interruption or degradation of the Production Environment, or any other problem reported by Licensee or detected by Licensor that affects the use of the Licensed Software at one or more Licensed Properties.

"**Measurement Period**" means each calendar month during the Term. The first Measurement Period begins on the Go-Live Date and ends on the last day of that calendar month.

"**Monthly Subscription Fee**" means one-twelfth (1/12) of the annual subscription Fees payable under the SOW for the contract year in which the relevant Measurement Period falls.

"**Planned Maintenance**" means maintenance of the Production Environment that Licensor schedules and notifies in accordance with Section 5.1.

"**Priority Level**" means the priority classification assigned to an Incident under Section 4.2.

"**Production Environment**" means the hosted environment from which Licensor makes the Licensed Software available to Licensee for live use at the Licensed Properties, including the application, database, network and integration layers operated by or on behalf of Licensor. It does not include any training, sandbox or test environment.

"**Resolution**" means that the Incident has been corrected or that a Workaround has been implemented that restores the affected functionality so that the Incident no longer meets the criteria of its original Priority Level. "**Resolve**" and "**Resolved**" have corresponding meanings.

"**Response**" means Licensor's acknowledgment of an Incident by a qualified support engineer, through the support portal, by telephone or by email, together with the assignment of a ticket number and a confirmed Priority Level. "**Respond**" has a corresponding meaning.

"**Scheduled Minutes**" means the total number of minutes in a Measurement Period.

"**Service Credit**" means a credit against Fees calculated under Section 6.

"**Unavailability**" means any period during which the Production Environment, or any material function of the Licensed Software, is not accessible or usable by Authorized Users at one or more Licensed Properties, as determined under Section 3.4.

"**Workaround**" means a temporary procedure or fix, reasonably acceptable to Licensee, that allows the affected functionality to be used without material loss of performance or material additional burden on Licensee's personnel, pending a permanent correction.

1.2 **Interpretation.** Section 1.2 of the Agreement applies to this Quality Agreement as if set out in full, with references to "this Agreement" read as references to this Quality Agreement where the context requires.

1.3 **Relationship to the Agreement.** This Quality Agreement is entered into in connection with the Agreement and is the Quality Agreement referred to in the Agreement. Section and other references in this Quality Agreement are to sections of this Quality Agreement unless stated otherwise.

## 2. SCOPE AND GOVERNANCE

2.1 **Scope.** This Quality Agreement applies to the Licensed Software and the Production Environment from the Go-Live Date until the end of the Term, including any transition period under Section 16.2 of the Agreement. Before the Go-Live Date, Licensor shall provide support for the implementation, training and test environments in accordance with the SOW, and Sections 3 and 6 do not apply.

2.2 **Service Delivery Manager.** Licensor shall appoint a named service delivery manager who is responsible for Licensor's performance under this Quality Agreement, attends the service review meetings described in Section 8, and serves as Licensee's primary point of contact for service level matters. Licensor shall give Licensee at least fifteen (15) Business Days' prior written notice of any change to its service delivery manager, except where the change results from the individual's departure from Licensor's employment, in which case Licensor shall notify Licensee promptly.

2.3 **Licensee Service Contact.** Licensee shall appoint a service contact who is responsible for coordinating Licensee's reporting of Incidents, receiving service level reports and attending the service review meetings described in Section 8.

2.4 **Escalation Contacts.** Each Party shall designate the escalation contacts described in Section 7.5 of the Agreement in Exhibit 1 and shall keep that information current by written notice to the other Party's service contact.

## 3. AVAILABILITY

3.1 **Availability Commitment.** Licensor shall make the Production Environment available so that Availability in each Measurement Period is at least ninety-nine point nine percent (99.9%) (the "**Availability Commitment**").

3.2 **Calculation.** Availability for a Measurement Period is calculated as follows:

Availability (%) = ((Scheduled Minutes − Excluded Downtime − Unavailability) ÷ (Scheduled Minutes − Excluded Downtime)) × 100

Availability is measured across the Production Environment as a whole. Unavailability affecting one or more, but not all, Licensed Properties counts as Unavailability for the full period during which it affects any Licensed Property.

3.3 **Excluded Downtime.** The following periods are "**Excluded Downtime**" and are disregarded when calculating Availability:

(a) Planned Maintenance performed in accordance with Section 5.1, up to a maximum of eight (8) hours in any Measurement Period;

(b) Unavailability caused by Licensee's or its Authorized Users' use of the Licensed Software in breach of the Agreement or contrary to Licensor's written instructions in the Documentation;

(c) Unavailability caused by failure of Licensee's own network, internet connectivity, hardware or third-party systems that Licensee procures directly and that Licensor does not operate or control, including Licensee's property-level local area networks and workstations;

(d) Unavailability caused by a Force Majeure Event under Section 19.7 of the Agreement, other than Unavailability that would have been avoided had Licensor complied with its business continuity and disaster recovery plan; and

(e) suspension of access by Licensor in accordance with Section 6.4 of the Agreement.

Emergency Maintenance is not Excluded Downtime.

3.4 **Measurement.** Licensor shall monitor the Production Environment using automated synthetic transactions run from at least two (2) geographically separate monitoring locations in the United States at intervals of no more than one (1) minute. The synthetic transactions shall test, at a minimum, user login, retrieval of a reservation record, creation of a reservation, check-in and check-out processing, and completion of a booking through the direct-booking engine. Unavailability begins at the earlier of (a) the first failed monitoring interval that is confirmed by a second consecutive failed interval, and (b) the time at which Licensee reports an Incident that is later confirmed as Unavailability, and ends when the affected functionality is restored.

3.5 **Performance.** In addition to the Availability Commitment, Licensor shall use commercially reasonable efforts to ensure that, measured monthly across the Production Environment, ninety-five percent (95%) of standard user interface page loads complete within two (2) seconds and ninety-five percent (95%) of direct-booking engine availability searches return results within three (3) seconds, in each case measured at Licensor's network edge. Sustained performance materially below these targets for more than four (4) consecutive hours shall be treated as a Priority 2 Incident.

3.6 **Status Page.** Licensor shall maintain a status page, accessible to Licensee's Authorized Users, that shows the current operational status of the Production Environment, any ongoing Incidents of Priority 1 or Priority 2, and scheduled Planned Maintenance. Licensor shall update the status page within fifteen (15) minutes after confirming any Priority 1 Incident and at least every thirty (30) minutes until the Incident is Resolved.

## 4. SUPPORT

4.1 **Help Desk.** Licensor shall provide the help desk described in Section 7.2 of the Agreement as follows:

(a) for Priority 1 and Priority 2 Incidents, twenty-four (24) hours a day, seven (7) days a week, three hundred sixty-five (365) days a year, by telephone and through the support portal; and

(b) for Priority 3 and Priority 4 Incidents and general inquiries, from 7:00 a.m. to 9:00 p.m. Eastern Time on Business Days, by telephone, email and the support portal.

Help desk personnel shall be fluent in English and trained on the Licensed Software. Licensee may report Incidents through any of its Authorized Users designated as support contacts, up to a maximum of thirty (30) designated contacts at any time.

4.2 **Priority Levels.** Licensee shall assign an initial Priority Level when reporting an Incident, acting reasonably by reference to the following classifications. Licensor may propose a change to the Priority Level, but the Priority Level assigned by Licensee shall apply unless Licensee agrees to the change, which Licensee shall not unreasonably withhold.

(a) **Priority 1 (Critical):** The Production Environment is unavailable at one or more Licensed Properties; or Authorized Users are unable to perform check-in, check-out, room assignment or reservation creation or modification at one or more Licensed Properties; or the direct-booking engine is unable to accept bookings; or there is an actual or reasonably suspected Security Incident affecting the Production Environment.

(b) **Priority 2 (High):** A material function of the Licensed Software is unavailable or severely degraded at one or more Licensed Properties, including night audit processing, rate and inventory updates, folio posting, interfaces to third-party systems connected through the published application programming interfaces, or reporting needed for daily operations, and no Workaround is available.

(c) **Priority 3 (Medium):** A function of the Licensed Software does not operate in material conformity with the Documentation but a Workaround is available, or a non-critical function is unavailable, in each case with a moderate impact on operations.

(d) **Priority 4 (Low):** A minor defect, cosmetic issue, documentation error, general question or request for information, with little or no impact on operations.

4.3 **Response and Resolution Times.** Licensor shall Respond to and Resolve Incidents within the following times, measured from the time Licensee reports the Incident to the help desk or, if earlier, from the time Licensor detects the Incident:

| Priority Level | Response Time | Status Updates | Resolution Time |
|---|---|---|---|
| Priority 1 | 15 minutes | Every 30 minutes | 4 hours |
| Priority 2 | 1 hour | Every 2 hours | 12 hours |
| Priority 3 | 4 Business Hours | Daily | 5 Business Days |
| Priority 4 | 1 Business Day | Weekly | Next scheduled maintenance release, or as agreed |

For Priority 1 and Priority 2 Incidents, times run continuously. For Priority 3 and Priority 4 Incidents, "Business Hours" means the help desk hours in Section 4.1(b) and times run only during those hours.

4.4 **Continuous Effort.** For each Priority 1 Incident, Licensor shall assign qualified personnel to work on the Incident continuously until it is Resolved, and shall open a conference bridge that Licensee's representatives may join. For each Priority 2 Incident, Licensor shall work on the Incident continuously during the help desk hours in Section 4.1(b) and shall use commercially reasonable efforts outside those hours.

4.5 **Permanent Correction.** Where an Incident is Resolved by a Workaround, Licensor shall provide a permanent correction (a) for a Priority 1 Incident, within ten (10) Business Days after Resolution, and (b) for a Priority 2 Incident, within twenty (20) Business Days after Resolution, or in each case within such longer period as Licensee may agree in writing. A Priority 3 Incident resolved by Workaround shall be permanently corrected no later than the second scheduled maintenance release after Resolution.

4.6 **Root Cause Analysis.** Within five (5) Business Days after Resolution of any Priority 1 Incident, and upon Licensee's request after Resolution of any Priority 2 Incident, Licensor shall deliver to Licensee a written root cause analysis describing the Incident, its timeline, its root cause, its impact on the Licensed Properties, the actions taken to Resolve it, and the preventive measures Licensor has taken or will take to prevent recurrence, with target dates.

4.7 **Escalation.** If a Priority 1 Incident is not Resolved within the Resolution Time in Section 4.3, the matter shall be escalated in accordance with Section 7.5 of the Agreement. If a Priority 2 Incident is not Resolved within twice its Resolution Time, either Party may escalate the matter to the escalation contacts in Exhibit 1.

4.8 **Licensee Cooperation.** Licensee shall provide Licensor with reasonable information about each Incident, including a description of the problem, the affected Licensed Properties, the steps to reproduce it where known, and any relevant error messages, and shall make knowledgeable personnel reasonably available to assist Licensor in diagnosing the Incident. Licensor is not responsible for any failure to meet a Response or Resolution Time to the extent caused by Licensee's failure to provide such cooperation, provided that Licensor promptly notifies Licensee of the information or assistance it requires.

## 5. MAINTENANCE AND CHANGE MANAGEMENT

5.1 **Planned Maintenance.** Licensor shall perform Planned Maintenance only between 1:00 a.m. and 5:00 a.m. in the local time zone of the Licensed Properties most affected (or, where maintenance affects Licensed Properties in more than one time zone, during a window agreed with Licensee's service contact), and shall give Licensee at least seven (7) days' prior notice through the status page and by email to Licensee's service contact, identifying the expected start time, duration and functions affected. Licensor shall not schedule Planned Maintenance during the period from December 20 through January 2, or during any other blackout period of up to five (5) days per calendar year that Licensee designates by at least thirty (30) days' prior written notice.

5.2 **Night Audit.** Licensor shall schedule Planned Maintenance so as not to interrupt night audit processing at any Licensed Property. Where Planned Maintenance cannot avoid the night audit window, Licensor shall coordinate the timing with Licensee's service contact in advance.

5.3 **Emergency Maintenance.** Licensor may perform Emergency Maintenance on such notice as is reasonably practicable in the circumstances, and shall notify Licensee's service contact and update the status page before beginning Emergency Maintenance where possible and in any event promptly after beginning it. Licensor shall provide Licensee with a written explanation of the reasons for any Emergency Maintenance within two (2) Business Days after completing it.

5.4 **Release Management.** Licensor shall publish release notes for each Update at least five (5) Business Days before deploying it to the Production Environment, except for Updates that are Emergency Maintenance. For each major version release, Licensor shall make the release available in a sandbox environment for at least fifteen (15) Business Days before deployment to the Production Environment, so that Licensee may test it with its configuration and connected interfaces.

5.5 **Change Control.** Licensor shall operate a documented change management process for the Production Environment consistent with recognized industry practice, including risk assessment, peer review, testing in a non-production environment and a documented rollback plan for each change. Upon request, Licensor shall make a summary of the process available to Licensee.

## 6. SERVICE CREDITS

6.1 **Availability Credits.** If Availability in any Measurement Period falls below the Availability Commitment, Licensor shall issue Service Credits to Licensee as follows:

| Availability in the Measurement Period | Service Credit (% of Monthly Subscription Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 15% |
| Less than 98.0% | 25% |

6.2 **Resolution Credits.** If Licensor fails to Resolve a Priority 1 Incident within the Resolution Time in Section 4.3, Licensor shall issue a Service Credit equal to two percent (2%) of the Monthly Subscription Fee for each full hour (or part of an hour) by which Resolution exceeds that Resolution Time. If Licensor fails to Resolve a Priority 2 Incident within the Resolution Time in Section 4.3, Licensor shall issue a Service Credit equal to one percent (1%) of the Monthly Subscription Fee for each full period of four (4) hours by which Resolution exceeds that Resolution Time.

6.3 **Monthly Maximum.** The total Service Credits issued for any Measurement Period under Sections 6.1 and 6.2 shall not exceed thirty percent (30%) of the Monthly Subscription Fee for that Measurement Period.

6.4 **Claiming and Applying Credits.** Licensor shall identify any Service Credit due in the monthly service level report under Section 8.1. If Licensee believes a Service Credit is due that Licensor has not identified, Licensee may notify Licensor within sixty (60) days after receiving the relevant monthly report, and the Parties shall resolve the claim in good faith by reference to Licensor's monitoring data and Licensee's records. Licensor shall apply each Service Credit against the next invoice for subscription Fees issued after the credit is confirmed. Any Service Credit outstanding at the end of the Term shall be paid to Licensee within thirty (30) days.

6.5 **Relationship to the Agreement.** Service Credits are a price adjustment reflecting the reduced value of the service and are not a penalty. Service Credits are subject to Section 12.5 of the Agreement. The issue of a Service Credit does not affect Licensee's rights under Section 6.6, Section 10 or Section 15 of the Agreement.

6.6 **Chronic Failure.** If Availability falls below ninety-nine percent (99.0%) in any three (3) Measurement Periods within any period of six (6) consecutive Measurement Periods, or below ninety-eight percent (98.0%) in any single Measurement Period, Licensee may terminate the Agreement by written notice given within sixty (60) days after the end of the Measurement Period in which the right arises. On such termination, Licensor shall refund to Licensee any prepaid subscription Fees for the period after the effective date of termination, and Section 16 of the Agreement applies.

## 7. BUSINESS CONTINUITY AND DISASTER RECOVERY

7.1 **Recovery Objectives.** In the event of a disaster affecting the primary data center used to host the Production Environment, Licensor shall restore the Production Environment in accordance with its business continuity and disaster recovery plan under Section 8.5 of the Agreement with:

(a) a recovery time objective of four (4) hours, measured from Licensor's declaration of a disaster until the Production Environment is available to Authorized Users at all Licensed Properties; and

(b) a recovery point objective of one (1) hour, so that no more than one (1) hour of Licensee Data committed to the Production Environment before the disaster is lost.

7.2 **Replication and Backups.** To support the recovery point objective, Licensor shall replicate Licensee Data on a near-continuous basis to a secondary data center located in the United States, geographically separate from the primary data center, in addition to the daily backups required by Section 8.5 of the Agreement. Licensor shall retain daily backups for at least thirty (30) days and shall encrypt all backups in accordance with Section 8.2 of the Agreement.

7.3 **Disaster Declaration.** Licensor shall declare a disaster no later than one (1) hour after it becomes reasonably apparent that the primary data center will not be restored within the recovery time objective, and shall notify Licensee's service contact and escalation contacts promptly upon declaration.

7.4 **Testing.** Licensor shall test its business continuity and disaster recovery plan at least annually, including a failover test of the Production Environment to the secondary data center. Within thirty (30) days after each test, Licensor shall provide Licensee with a written summary of the test scope, results, any failure to meet the recovery objectives, and the corrective actions taken or planned.

7.5 **Property-Level Continuity.** Licensor shall make available, as part of the Licensed Software, a read-only contingency report set (including arrivals, departures, in-house guest list, room status and guest folio balances) that Authorized Users at each Licensed Property can download at configurable intervals of no less than once per hour, to support manual operations during any period of Unavailability.

## 8. REPORTING AND SERVICE REVIEWS

8.1 **Monthly Reports.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee's service contact a service level report showing, for that Measurement Period:

(a) Availability, with a list of each period of Unavailability, Excluded Downtime, Planned Maintenance and Emergency Maintenance, and the cause and duration of each;

(b) performance against the targets in Section 3.5;

(c) the number of Incidents reported and Resolved at each Priority Level, and performance against the Response and Resolution Times in Section 4.3;

(d) a list of open Incidents of Priority 1, Priority 2 and Priority 3, with their status and target Resolution dates;

(e) any Service Credits due; and

(f) any Updates deployed and any Updates scheduled for the following Measurement Period.

8.2 **Quarterly Service Reviews.** The service review meetings described in Section 7.6 of the Agreement shall review the monthly reports for the preceding quarter, trends in Incidents, root cause analyses, the status of preventive measures, the results of any business continuity testing, and any proposed improvements to the service. Licensor shall circulate an agenda and supporting materials at least five (5) Business Days before each meeting and shall circulate written minutes, including agreed action items with owners and target dates, within five (5) Business Days after each meeting.

8.3 **Service Improvement Plans.** If Licensor fails to meet the Availability Commitment in two (2) consecutive Measurement Periods, or fails to meet the Resolution Time for more than ten percent (10%) of Priority 2 Incidents in any calendar quarter, Licensor shall, within fifteen (15) Business Days after Licensee's request, deliver a written service improvement plan identifying the causes of the failure and the specific measures and timetable by which Licensor will remedy them. Licensor shall implement the plan and report on its progress at each subsequent service review meeting until the relevant commitments have been met for three (3) consecutive Measurement Periods.

8.4 **Records.** Licensor shall retain the monitoring data, ticket records and other records used to prepare the monthly reports for at least two (2) years after the Measurement Period to which they relate, and shall make relevant extracts available to Licensee upon reasonable request to verify any report or Service Credit calculation.

## 9. SECURITY OPERATIONS

9.1 **Security Incidents.** Each Security Incident affecting the Production Environment shall be treated as a Priority 1 Incident for purposes of Section 4. Licensor's notification and other obligations in respect of Security Incidents are set out in Section 9.4 of the Agreement and in the DPA.

9.2 **Vulnerability Remediation.** Licensor shall remediate vulnerabilities in the Production Environment identified by its vulnerability management program under Section 8.2 of the Agreement within the following periods after identification: critical vulnerabilities, seven (7) days; high vulnerabilities, thirty (30) days; medium vulnerabilities, ninety (90) days; and low vulnerabilities, in the ordinary course of release management. Severity shall be assessed using the then-current version of the Common Vulnerability Scoring System, adjusted reasonably for the configuration of the Production Environment.

9.3 **Penetration Testing Results.** Upon Licensee's request, and no more than once in any twelve (12) month period, Licensor shall provide Licensee with an executive summary of the most recent independent penetration test of the Production Environment, including the number of findings by severity and confirmation of the remediation status of critical and high findings, subject to Section 13 of the Agreement.

## 10. TERM; AMENDMENT

10.1 **Term.** This Quality Agreement takes effect on the QA Effective Date and continues for the Term, including any transition period under Section 16.2 of the Agreement, and expires or terminates automatically upon the expiration or termination of the Agreement and any such transition period.

10.2 **Review.** At the first quarterly service review meeting after each anniversary of the Go-Live Date, the Parties shall review whether the service levels in this Quality Agreement remain appropriate in light of changes to the Licensed Software, the Licensed Properties and industry practice. No change to this Quality Agreement is binding unless made in writing and signed by authorized representatives of both Parties.

10.3 **No Reduction.** Licensor shall not reduce the service levels, support hours, Response or Resolution Times, recovery objectives or Service Credits in this Quality Agreement during the Term except by written agreement under Section 10.2.

## 11. GENERAL

11.1 **Notices.** Notices under this Quality Agreement shall be given in accordance with Section 18 of the Agreement, to the addresses set out in Section 18.2 of the Agreement. Monthly reports, status page updates, Incident communications and service review materials are operational communications under Section 18.3 of the Agreement.

11.2 **Governing Law and Forum.** Sections 19.1, 19.2 and 19.3 of the Agreement apply to this Quality Agreement and to all claims arising out of or relating to it.

11.3 **Dispute Resolution.** Disputes concerning the calculation of Availability, the classification of an Incident or the amount of any Service Credit shall first be raised at the next service review meeting or, if either Party requests, at a meeting of the Parties' service contacts within ten (10) Business Days after the request. Any dispute not resolved in that way is subject to Section 19.4 of the Agreement.

11.4 **Confidentiality.** The terms of this Quality Agreement, the monthly reports, root cause analyses, business continuity test summaries and penetration test summaries are Confidential Information under Section 13 of the Agreement.

11.5 **Severability.** Section 19.13 of the Agreement applies to this Quality Agreement.

11.6 **Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are binding as originals.

## EXHIBIT 1 – SERVICE AND ESCALATION CONTACTS

| Level | Licensor | Licensee |
|---|---|---|
| Service contact | Service Delivery Manager, Kaidurt Customer Success (servicedelivery@kaidurt.com) | Director of Guest Experience Systems (plindqvist@steitonhospitality.com) |
| First escalation | Director, Customer Support Operations (support-escalations@kaidurt.com) | Vice President, Information Technology (it-escalations@steitonhospitality.com) |
| Executive escalation (Section 7.5 of the Agreement) | Chief Technology Officer (cto-office@kaidurt.com) | President and Chief Operating Officer (coo-office@steitonhospitality.com) |
| 24x7 help desk | +1 (206) 555-0148; support.kaidurt.com | — |

Each Party may update its contacts in this Exhibit 1 by written notice to the other Party's service contact, without the need for an amendment under Section 10.2.

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the QA Effective Date.

**KAIDURT SYSTEMS, INC.**

By: ______________________________
Name: Marisol Vantreese
Title: Chief Executive Officer
Date: March 2, 2025

**STEITON HOSPITALITY GROUP, LLC**

By: ______________________________
Name: Desmond Arkwright
Title: President and Chief Operating Officer
Date: March 2, 2025