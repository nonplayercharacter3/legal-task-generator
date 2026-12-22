# QUALITY (SERVICE LEVEL) AGREEMENT

This Quality (Service Level) Agreement (this "**Quality Agreement**") is entered into as of March 2, 2026 (the "**QA Effective Date**") by and between:

**Tikos Hospitality Systems, Inc.**, a Delaware corporation with its principal place of business at 2200 Harborview Parkway, Suite 900, Wilmington, Delaware 19801 ("**Licensor**"); and

**Gavour Boutique Hotels, LLC**, a Delaware limited liability company with its principal place of business at 415 Meeting Street, Charleston, South Carolina 29401 ("**Licensee**").

Licensor and Licensee are each referred to in this Quality Agreement as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated as of March 2, 2026 (together with the documents described in Section 1.2 thereof, the "**Agreement**"). Under the Agreement, Licensor provides Licensee with a subscription to the Platform for use at the Covered Properties, together with related implementation, support and hosting services.

B. Sections 4.1 through 4.3 of the Agreement provide that Licensor shall make the Platform available, provide support and perform scheduled maintenance in accordance with the Quality Agreement.

C. The Parties wish to set out the availability, support response and resolution, maintenance and service credit commitments that apply to the Platform. This Quality Agreement is the "Quality Agreement" referred to in the Agreement.

NOW, THEREFORE, in consideration of the mutual covenants set out in this Quality Agreement and in the Agreement, and for other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the Parties agree as follows.

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given to them in the Agreement. In this Quality Agreement, the following terms have the following meanings:

"**Availability**" means, for any Measurement Period, the percentage calculated in accordance with Section 3.2.

"**Chronic Service Level Failure**" has the meaning given in Section 7.1.

"**Downtime**" means any period of one (1) minute or more during which the production instance of the Platform, or any of the Front Desk, Reservations or Housekeeping modules within it, is unavailable to Authorized Users at one or more Covered Properties, as described in Section 3.3, other than an Excluded Event.

"**Emergency Maintenance**" means maintenance that Licensor reasonably determines must be performed on an urgent basis outside a Maintenance Window to address a security vulnerability, a Severity 1 Incident or an imminent risk of a Severity 1 Incident.

"**Excluded Event**" has the meaning given in Section 3.4.

"**Incident**" means any failure of the Platform to perform materially in accordance with the Documentation, or any interruption or degradation of the Platform, that is reported by Licensee or detected by Licensor.

"**Maintenance Window**" means the periods described in Section 5.1.

"**Measurement Period**" means each calendar month during the Term, provided that the first Measurement Period begins on the Subscription Start Date and ends on the last day of that calendar month.

"**Monthly Subscription Fee**" means one-twelfth (1/12) of the Annual Subscription Fee set out in the Order Form, as adjusted from time to time in accordance with the Agreement.

"**Resolution**" means that an Incident has been corrected, or that a workaround has been implemented that restores the affected functionality so that the Incident no longer meets the criteria of its assigned Severity Level, in each case as confirmed by Licensor to Licensee through the Support Portal. An Incident resolved by workaround shall be downgraded to the Severity Level that reflects its remaining impact and shall remain open until permanently corrected.

"**Response**" means the first substantive communication from a qualified Licensor support engineer to Licensee acknowledging an Incident, confirming its Severity Level and describing the initial steps Licensor is taking to address it. Automated acknowledgments do not constitute a Response.

"**Scheduled Hours**" means all hours in a Measurement Period, being twenty-four (24) hours a day, seven (7) days a week.

"**Service Credit**" means a credit against Fees calculated in accordance with Section 6.

"**Severity Level**" means the classification of an Incident under Section 4.3.

"**Support Portal**" means Licensor's web-based customer support portal for the Platform described in the Documentation.

**1.2 Interpretation.** Section 1.4 of the Agreement applies to this Quality Agreement as if set out in full in this Quality Agreement, with references to "this Agreement" read as references to this Quality Agreement where the context requires. References in this Quality Agreement to Sections are to sections of this Quality Agreement unless they are expressly stated to be references to Sections of the Agreement. All times stated in this Quality Agreement are Eastern Time unless otherwise stated.

## 2. SCOPE

**2.1 Services Covered.** This Quality Agreement applies to the production instance of the Platform, consisting of the Front Desk, Reservations and Housekeeping modules identified in the Order Form, as provided to the Covered Properties, and to the technical support for the Platform described in Section 4.2 of the Agreement.

**2.2 Commencement.** The availability commitments and Service Credits in Sections 3 and 6 apply to each Covered Property from the earlier of: (a) the date on which the Platform goes live at that Covered Property in accordance with the project plan under the SOW; and (b) the date that is one hundred twenty (120) days after the Subscription Start Date. Before that date, Licensor shall provide support for the Platform at that Covered Property in accordance with Section 4, and support during implementation shall also be provided in accordance with the SOW.

**2.3 Implementation Services.** Except as provided in Section 2.2, this Quality Agreement does not govern the performance of the Implementation Services, which are governed by Section 3 of the Agreement and the SOW.

## 3. AVAILABILITY

**3.1 Availability Commitment.** Licensor shall make the production instance of the Platform available to Authorized Users at the Covered Properties with an Availability of at least 99.9% in each Measurement Period (the "**Availability Commitment**").

**3.2 Calculation.** Availability for each Measurement Period is calculated as follows:

> Availability (%) = ((Scheduled Hours, expressed in minutes) − (Downtime, expressed in minutes)) ÷ (Scheduled Hours, expressed in minutes) × 100

Availability is calculated across the Platform as a whole. Downtime affecting one or more, but not all, Covered Properties counts as Downtime for purposes of this Section 3.2, and Licensor shall in addition report Availability for each affected Covered Property under Section 8.1.

**3.3 Measurement of Downtime.** Licensor shall monitor the availability of the Platform using automated synthetic transactions executed at intervals of not more than one (1) minute from at least two (2) geographically separate monitoring locations in the United States. Downtime begins at the earlier of: (a) the time at which Licensor's monitoring first detects that the Platform or a module is unavailable; and (b) the time at which Licensee reports an Incident that is subsequently confirmed to have caused the Platform or a module to be unavailable. Downtime ends when the affected functionality is restored. A module is "unavailable" for purposes of this Quality Agreement if Authorized Users cannot log in to it, or cannot perform any of its core functions described in the Documentation, including check-in, check-out, posting to guest folios, creating or modifying reservations, or updating room status.

**3.4 Excluded Events.** The following are "**Excluded Events**" and do not count as Downtime:

(a) scheduled maintenance performed during a Maintenance Window in accordance with Section 5.1, up to the monthly limit set out in Section 5.2;

(b) Emergency Maintenance notified in accordance with Section 5.3, up to a total of four (4) hours in any Measurement Period;

(c) unavailability caused by Licensee's systems, network connectivity, hardware, browsers or third-party systems that Licensee is responsible for under Section 5.2 of the Agreement, or by Licensee's identity provider;

(d) unavailability caused by Licensee's or any Authorized User's breach of the Agreement, including use of the Platform in a manner inconsistent with the Documentation;

(e) suspension of access to the Platform by Licensor in accordance with Section 6.4 of the Agreement; and

(f) a Force Majeure Event, except to the extent the unavailability would have been avoided had Licensor complied with its disaster recovery and business continuity obligations under Section 4.4 of the Agreement.

**3.5 Degraded Performance.** If the median response time of the Platform for standard user transactions, as measured by Licensor's monitoring, exceeds five (5) seconds for a continuous period of more than thirty (30) minutes, the period during which the median response time exceeds that threshold shall be treated as Downtime.

## 4. SUPPORT

**4.1 Support Channels.** Licensor shall provide technical support for the Platform twenty-four (24) hours a day, seven (7) days a week, through each of the following channels:

(a) telephone, at the dedicated support number for Licensee published in the Support Portal;

(b) email, at the support email address published in the Support Portal; and

(c) the Support Portal.

Severity 1 Incidents and Severity 2 Incidents must be reported by telephone, and may also be logged in the Support Portal. Severity 3 Incidents and Severity 4 Incidents may be reported through any channel.

**4.2 Support Personnel.** Support shall be provided in English by qualified support engineers trained on the Platform. Licensor may provide support from its own personnel in the United States and, to the extent permitted under Section 6.4 of the DPA, from Licensor's Affiliates and Subprocessors identified in Annex 3 of the DPA, provided that Licensor remains responsible for meeting the targets in this Section 4.

**4.3 Severity Levels.** Licensee shall assign an initial Severity Level to each Incident it reports, acting reasonably and in accordance with the following definitions. Licensor may propose a change to the Severity Level with reasons, and the Parties shall cooperate in good faith to agree the appropriate Severity Level. Pending agreement, the Severity Level assigned by Licensee shall apply.

| Severity Level | Definition |
|---|---|
| Severity 1 (Critical) | The Platform or any module is unavailable at one or more Covered Properties, or a defect prevents check-in, check-out, posting to guest folios or the creation of reservations at one or more Covered Properties, or a Security Incident is suspected or confirmed, and no workaround is available. |
| Severity 2 (High) | A core function of a module is materially impaired at one or more Covered Properties, including night audit, room assignment, group reservations or housekeeping status updates, or a Severity 1 condition exists for which a temporary workaround is available. |
| Severity 3 (Medium) | A non-core function is impaired, or a core function is impaired in a manner that has a limited operational impact, and a reasonable workaround is available. |
| Severity 4 (Low) | A minor defect, cosmetic issue, Documentation error, general question about use of the Platform or request for information. |

**4.4 Response and Resolution Targets.** Licensor shall meet the following targets for each Incident, measured from the time the Incident is reported by Licensee through the applicable channel or, if earlier, detected by Licensor:

| Severity Level | Response Target | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 15 minutes | Every 60 minutes until Resolution | 4 hours |
| Severity 2 | 30 minutes | Every 4 hours until Resolution | 12 hours |
| Severity 3 | 4 hours | Every 2 Business Days until Resolution | 5 Business Days |
| Severity 4 | 1 Business Day | As reasonably requested by Licensee | Next scheduled maintenance release or as otherwise agreed |

**4.5 Work Effort.** For Severity 1 Incidents and Severity 2 Incidents, Licensor shall work continuously, twenty-four (24) hours a day, until Resolution, and shall assign such additional engineering resources as are reasonably necessary to achieve Resolution within the applicable target. For Severity 3 Incidents and Severity 4 Incidents, Licensor shall use commercially reasonable efforts during Business Days to achieve Resolution within the applicable target.

**4.6 Escalation.** If Licensor does not achieve Resolution of a Severity 1 Incident within two (2) hours, or of a Severity 2 Incident within eight (8) hours, the Incident shall be escalated to Licensor's Director of Customer Support. If Licensor does not achieve Resolution of a Severity 1 Incident within the applicable Resolution Target, the Incident shall be escalated to Licensor's Vice President of Engineering, who shall contact Licensee's designated contact directly. Licensee may at any time escalate an Incident through the escalation contacts listed in the Support Portal, which Licensor shall keep current.

**4.7 Root Cause Analysis.** Within five (5) Business Days after Resolution of each Severity 1 Incident, Licensor shall provide Licensee with a written root cause analysis describing the Incident, its cause, its impact on the Covered Properties, the steps taken to achieve Resolution and the measures Licensor has taken or will take to prevent recurrence, with target dates for those measures.

**4.8 Licensee Responsibilities.** Licensee shall: (a) report Incidents promptly through the applicable channel, with reasonable detail of the symptoms and the affected Covered Properties; (b) make knowledgeable personnel reasonably available to assist Licensor in diagnosing Incidents; and (c) implement reasonable workarounds provided by Licensor. Licensor shall not be responsible for a failure to meet a Resolution Target to the extent caused by Licensee's failure to perform its responsibilities under this Section 4.8, and the time during which Licensor is awaiting information reasonably requested from Licensee shall not count toward the Resolution Target.

**4.9 Named Support Contacts.** Licensee may designate named support contacts in accordance with Section 7.3 of the Order Form. Licensor shall accept Incident reports from any Authorized User, but may require that escalations under Section 4.6 be made by a named support contact.

## 5. MAINTENANCE

**5.1 Maintenance Windows.** Licensor shall perform scheduled maintenance of the production instance of the Platform only during the following windows: Tuesday and Wednesday between 2:00 a.m. and 5:00 a.m. Eastern Time, or such other windows as the Parties may agree in writing. Licensor shall use commercially reasonable efforts to schedule maintenance during periods of low hotel activity in the time zone of the affected Covered Properties, and shall not schedule maintenance during the night audit period configured for any Covered Property, as notified by Licensee.

**5.2 Notice and Limits.** Licensor shall give Licensee at least five (5) Business Days' notice through the Support Portal and by email to Licensee's designated hotel technology contact of each scheduled maintenance event that is expected to cause any unavailability of the Platform, stating its expected duration and the functionality affected. Scheduled maintenance that causes unavailability of the Platform shall not exceed six (6) hours in any Measurement Period. Unavailability during scheduled maintenance in excess of that limit, or outside a Maintenance Window, counts as Downtime.

**5.3 Emergency Maintenance.** Licensor may perform Emergency Maintenance outside a Maintenance Window, provided that Licensor gives Licensee as much advance notice as is reasonably practicable, and in any event notifies Licensee through the Support Portal and by email before beginning the Emergency Maintenance or, if that is not practicable, promptly after beginning it.

**5.4 Offline Contingency.** Licensor shall make available to each Covered Property the offline contingency reports described in the Documentation, including arrivals, in-house guests, room status and folio balances, refreshed at intervals of not more than one (1) hour, so that the Covered Property can continue operations during any unavailability of the Platform.

## 6. SERVICE CREDITS

**6.1 Availability Credits.** If Availability in any Measurement Period falls below the Availability Commitment, Licensee shall be entitled to a Service Credit equal to the following percentage of the Monthly Subscription Fee for that Measurement Period:

| Availability in the Measurement Period | Service Credit (% of Monthly Subscription Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% but at least 97.0% | 30% |
| Less than 97.0% | 40% |

**6.2 Support Credits.** If Licensor fails to meet the Response Target or the Resolution Target for any Severity 1 Incident, Licensee shall be entitled to a Service Credit equal to 2.5% of the Monthly Subscription Fee for each such failure. If Licensor fails to meet the Resolution Target for any Severity 2 Incident, Licensee shall be entitled to a Service Credit equal to 1% of the Monthly Subscription Fee for each such failure.

**6.3 Monthly Limit.** The total Service Credits for any Measurement Period under Sections 6.1 and 6.2 shall not exceed fifty percent (50%) of the Monthly Subscription Fee for that Measurement Period.

**6.4 Claiming Service Credits.** Licensor shall calculate Service Credits for each Measurement Period and identify them in the monthly report under Section 8.1. If Licensee believes that it is entitled to a Service Credit that is not identified in that report, Licensee may submit a claim through the Support Portal within sixty (60) days after receiving the report, with reasonable detail of the basis of the claim. Licensor shall respond to the claim within ten (10) Business Days. Any dispute regarding a Service Credit shall be handled in accordance with Section 16.3 of the Agreement.

**6.5 Application of Service Credits.** In accordance with Section 4.1 of the Agreement, Service Credits shall be applied against the Fees next invoiced, and shall be shown on the invoice in accordance with Sections 5.3 and 5.4 of the Order Form. Any Service Credits that have accrued but have not been applied at the expiration or termination of the Agreement shall be paid by Licensor to Licensee within thirty (30) days after expiration or termination.

**6.6 Nature of Service Credits.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the subscription and are not a penalty. Service Credits are in addition to Licensee's rights and remedies under Section 10.2 and Section 14 of the Agreement and Section 7 of this Quality Agreement. Service Credits paid or credited count toward Licensor's aggregate liability as provided in Section 12.4 of the Agreement.

## 7. CHRONIC SERVICE LEVEL FAILURE

**7.1 Definition.** A "**Chronic Service Level Failure**" occurs if:

(a) Availability falls below 99.5% in any three (3) Measurement Periods within any rolling period of six (6) consecutive Measurement Periods;

(b) Availability falls below 97.0% in any single Measurement Period; or

(c) Licensor fails to meet the Resolution Target for three (3) or more Severity 1 Incidents within any rolling period of three (3) consecutive Measurement Periods.

**7.2 Termination Right.** Upon the occurrence of a Chronic Service Level Failure, Licensee may terminate the Agreement, or the subscription for the affected Covered Properties, by written notice to Licensor under Section 14.5(b) of the Agreement, given within ninety (90) days after Licensee receives the monthly report under Section 8.1 for the Measurement Period in which the Chronic Service Level Failure occurs. Termination shall take effect on the date specified in Licensee's notice, which shall be not more than one hundred eighty (180) days after the date of the notice. The consequences of termination are as set out in Section 15 of the Agreement, including the refund of prepaid Fees under Section 15.1(c) of the Agreement and transition assistance under Section 15.2 of the Agreement.

**7.3 Partial Termination.** If Licensee terminates the subscription for some but not all Covered Properties under Section 7.2, the Annual Subscription Fee shall be reduced by the per-property Fees set out in Part 2 of Order Form Schedule A for the terminated Covered Properties, effective as of the date of termination, and Licensor shall refund the prepaid Fees attributable to those Covered Properties for the period after that date. A partial termination under this Section 7.3 is not subject to the limit on reductions in Section 14.6 of the Agreement.

**7.4 Remediation Plan.** Upon the occurrence of a Chronic Service Level Failure, and whether or not Licensee exercises its termination right, Licensor shall within ten (10) Business Days deliver to Licensee a written remediation plan describing the causes of the failure and the actions Licensor will take to restore compliance with this Quality Agreement, and shall review progress under that plan with Licensee at the next quarterly business review.

## 8. REPORTING AND REVIEW

**8.1 Monthly Reports.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall make available to Licensee through the Support Portal a written report that sets out, for that Measurement Period:

(a) Availability for the Platform as a whole and for each Covered Property, and each period of Downtime, with its duration, cause and the Covered Properties affected;

(b) scheduled maintenance and Emergency Maintenance performed, with dates and durations;

(c) the number of Incidents reported or detected, by Severity Level and by Covered Property, and Licensor's performance against the Response Targets and Resolution Targets;

(d) any root cause analyses delivered under Section 4.7;

(e) the Service Credits calculated under Section 6; and

(f) any open Incidents of Severity 1 or Severity 2 and their status.

**8.2 Access to Monitoring.** Licensor shall provide Licensee's Authorized Users with administrative privileges with read-only access to a status page showing the current availability of the Platform and any ongoing Incidents of Severity 1 or Severity 2 or maintenance affecting the Covered Properties.

**8.3 Records.** Licensor shall retain monitoring data, Incident records and support tickets relating to the Platform for at least twenty-four (24) months, and shall provide Licensee with copies of the records relating to any Measurement Period upon reasonable request, to the extent reasonably necessary to verify Licensor's performance under this Quality Agreement.

**8.4 Annual Review.** The Parties shall review the operation of this Quality Agreement at least once in each Subscription Year, including whether the Severity Level definitions, Maintenance Windows and reporting formats remain appropriate to the operations of the Covered Properties. Any change agreed as a result of that review shall be made only in accordance with Section 17.5 of the Agreement.

## 9. DISASTER RECOVERY

**9.1 Recovery Objectives.** In the event of a disaster affecting the primary data center hosting the production instance of the Platform, Licensor shall restore the availability of the Platform from its disaster recovery arrangements under Section 4.4 of the Agreement with a recovery time objective of not more than four (4) hours and a recovery point objective of not more than fifteen (15) minutes.

**9.2 Backups.** Licensor shall back up Licensee Content at least daily, with continuous transaction log replication to the disaster recovery environment, and shall retain daily backups for at least thirty (30) days, in each case in data centers located in the United States in accordance with Section 4.4 of the Agreement and Section 6.4 of the DPA.

**9.3 Downtime.** Unavailability of the Platform during a disaster recovery event counts as Downtime, except to the extent it results from a Force Majeure Event and Licensor has complied with its obligations under Section 4.4 of the Agreement and Section 9.1 of this Quality Agreement.

## 10. GENERAL

**10.1 Incorporation.** This Quality Agreement is incorporated into and forms part of the Agreement as described in Section 1.2 of the Agreement.

**10.2 Term.** This Quality Agreement takes effect on the QA Effective Date and remains in effect for the Term and any transition period under Section 15.2 of the Agreement, during which the commitments in this Quality Agreement shall continue to apply.

**10.3 Governing Law and Disputes.** This Quality Agreement is governed by Section 16 of the Agreement, and any dispute arising out of or relating to this Quality Agreement shall be resolved in accordance with Section 16 of the Agreement.

**10.4 Notices.** Operational notices under Sections 4, 5 and 8 may be given through the Support Portal and by email to the Parties' designated support and hosting contacts. All other notices under this Quality Agreement shall be given in accordance with Section 17.1 of the Agreement.

**10.5 Amendment.** This Quality Agreement may be amended only in accordance with Section 17.5 of the Agreement.

**10.6 Severability.** If any provision of this Quality Agreement is held invalid, illegal or unenforceable in any respect, that provision shall be enforced to the maximum extent permissible and the remaining provisions of this Quality Agreement shall continue in full force and effect.

**10.7 Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by email in PDF format or by a recognized electronic signature service are deemed original signatures for all purposes.

---

## SCHEDULE 1: SERVICE CREDIT WORKED EXAMPLE

This Schedule illustrates the operation of Section 6 and does not vary it.

1. The Annual Subscription Fee set out in the Order Form is $486,000. The Monthly Subscription Fee is therefore $40,500, before any adjustment under the Agreement.

2. Assume that in a Measurement Period of thirty (30) days (43,200 minutes), the Platform experiences 300 minutes of Downtime. Availability is ((43,200 − 300) ÷ 43,200) × 100 = 99.31%. Under Section 6.1, the applicable Service Credit is 10% of the Monthly Subscription Fee, or $4,050.

3. Assume that in the same Measurement Period Licensor also fails to meet the Resolution Target for one (1) Severity 1 Incident. Under Section 6.2, an additional Service Credit of 2.5% of the Monthly Subscription Fee, or $1,012.50, applies.

4. The total Service Credit for the Measurement Period is $5,062.50, which is below the limit of 50% of the Monthly Subscription Fee ($20,250) under Section 6.3. The Service Credit is applied against the Fees next invoiced under Section 6.5.

---

IN WITNESS WHEREOF, the Parties have caused this Quality (Service Level) Agreement to be executed by their duly authorized representatives as of the QA Effective Date.

**TIKOS HOSPITALITY SYSTEMS, INC.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Revenue Officer
Date: March 2, 2026

**GAVOUR BOUTIQUE HOTELS, LLC**

By: ______________________________
Name: Celeste M. Gavour
Title: Chief Executive Officer
Date: March 2, 2026