# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this **"Service Level Schedule"** or this **"Schedule"**) is entered into as of May 1, 2025 (the **"Schedule Effective Date"**) by and between:

**VAMUX SOFTWARE, INC.**, a Delaware corporation with its principal place of business at 2200 Brandywine Parkway, Suite 410, Wilmington, Delaware 19803 (**"Licensor"**); and

**RILESK LINEN SERVICES, INC.**, a Delaware corporation with its principal place of business at 1150 Key Industrial Drive, Baltimore, Maryland 21226 (**"Licensee"**).

Licensor and Licensee are each referred to in this Schedule as a **"Party"** and together as the **"Parties."**

## RECITALS

A. Licensor and Licensee have entered into a Software License Agreement dated as of May 1, 2025 (as amended from time to time, the **"License Agreement"**). Under the License Agreement, Licensor licenses its VamuxRoute plant and route management software platform to Licensee for use at Licensee's Facilities.

B. Sections 5.1, 5.3 and 5.5 of the License Agreement require Licensor to provide support, to make the Software available, and to perform scheduled maintenance in accordance with this Service Level Schedule. Section 7.6 of the License Agreement refers to the recovery point objective and recovery time objective stated in this Schedule. Section 13.3 of the License Agreement refers to the availability commitment in this Schedule.

C. The Software supports production, linen tracking and delivery operations at plants that process healthcare and hospitality linens on tight daily schedules. The Parties therefore wish to set out the availability, response time, resolution time and service credit commitments that apply to the Software.

NOW, THEREFORE, the Parties agree as follows:

## 1. PURPOSE, SCOPE AND RELATIONSHIP TO THE LICENSE AGREEMENT

1.1 **Purpose.** This Schedule sets out:

(a) Licensor's commitment as to the availability of the Software;

(b) the maintenance windows during which Licensor may make the Software unavailable;

(c) the support channels, hours and contacts for reporting issues;

(d) the severity classification of issues and the response and resolution times that apply to each severity level;

(e) the service credits payable when Licensor does not meet those commitments; and

(f) the recovery point objective and recovery time objective for the Software.

1.2 **Scope.** This Schedule applies to the production instance of the Software provisioned under Section 3.1 of the License Agreement, including each module listed in Part 1 of Exhibit B to the License Agreement, and to support for the non-production test instance as described in Section 6.5. It applies at each Facility from the date on which Licensor provisions the production instance, and during any transition period under Section 14.3 of the License Agreement.

1.3 **Relationship to the License Agreement.** This Schedule is the Service Level Schedule referred to in the License Agreement and forms part of the Parties' arrangement under it. Capitalized terms used but not defined in this Schedule have the meanings given in the License Agreement. References to Sections are to sections of this Schedule unless they refer expressly to the License Agreement or another document.

1.4 **Commercial Terms.** This Schedule addresses service levels only. Fees, payment, warranties, indemnification, limitation of liability, term and termination of the Parties' arrangement are governed by the License Agreement, except to the extent this Schedule provides for service credits under Section 8.

## 2. DEFINITIONS

In this Schedule:

2.1 **"Availability"** means, for any Measurement Period, the percentage calculated under Section 3.2.

2.2 **"Business Day"** means any day other than a Saturday, a Sunday or a United States federal holiday.

2.3 **"Business Hours"** means 7:00 a.m. to 7:00 p.m. Eastern Time on Business Days.

2.4 **"Core Function"** means any of the following functions of the Software: (a) recording soil receipt, sort, wash aisle staging, finishing and pack-out events in the VamuxRoute Plant Production module; (b) recording linen movements and inventory counts in the VamuxRoute Linen Tracking module; (c) generating, publishing or modifying delivery routes in the VamuxRoute Route Planner module; (d) recording proof of delivery, soil pickup counts and signature capture in the VamuxRoute Driver Mobile application, including synchronization of records captured offline; and (e) user authentication and access to the Software.

2.5 **"Downtime"** means any period, measured in minutes, during which the production instance is Unavailable, other than Excluded Downtime.

2.6 **"Emergency Maintenance"** means maintenance that Licensor reasonably determines must be performed outside a Scheduled Maintenance Window to address an imminent threat to the security, integrity or availability of the Software or the Licensee Data.

2.7 **"Excluded Downtime"** means any period of unavailability described in Section 3.3.

2.8 **"Incident"** means any failure of the Software to operate in accordance with the Documentation, any unavailability or material degradation of the Software, or any other issue with the Software that Licensee reports to Licensor or that Licensor identifies.

2.9 **"Measurement Period"** means each calendar month during the Term.

2.10 **"Resolution"** means either (a) a permanent correction of the Incident, or (b) a Workaround that restores the affected function so that the Incident is downgraded to a lower severity level, in which case the response and resolution times for the lower severity level apply to the remaining issue from the time the Workaround is implemented. **"Resolve"** has a corresponding meaning.

2.11 **"Resolution Time"** means the period from the time an Incident is reported to Licensor in accordance with Section 5, or identified by Licensor, to the time of its Resolution.

2.12 **"Response Time"** means the period from the time an Incident is reported to Licensor in accordance with Section 5, or identified by Licensor, to the time a qualified Licensor support engineer acknowledges the Incident to Licensee, confirms its severity level and begins working on it.

2.13 **"Scheduled Maintenance Window"** has the meaning given in Section 4.1.

2.14 **"Service Credit"** means a credit calculated under Section 8.

2.15 **"Severity Level"** means the severity classification of an Incident under Section 6, and **"Severity 1," "Severity 2," "Severity 3"** and **"Severity 4"** refer to the corresponding classifications.

2.16 **"Support Portal"** means Licensor's web-based support portal described in Section 5.1.

2.17 **"Unavailable"** means that Authorized Users are unable to access the production instance, or that any Core Function is inoperable, at one or more Facilities, in each case as a result of a failure of the Software or of Licensor's hosting environment.

2.18 **"Workaround"** means a temporary procedure, configuration change or code change that Licensor provides and that restores the affected function in a manner that is reasonably acceptable to Licensee in the context of its operations.

## 3. AVAILABILITY COMMITMENT

3.1 **Commitment.** Licensor shall make the production instance of the Software available so that Availability in each Measurement Period is at least ninety-nine and eight-tenths percent (99.8%) (the **"Availability Commitment"**).

3.2 **Calculation.** Availability for a Measurement Period is calculated as follows:

Availability (%) = ((Total Minutes − Excluded Downtime) − Downtime) ÷ (Total Minutes − Excluded Downtime) × 100

where **"Total Minutes"** means the total number of minutes in the Measurement Period. Downtime affecting one or more Facilities counts as Downtime for the Measurement Period as a whole. Concurrent Downtime at more than one Facility is counted once.

3.3 **Excluded Downtime.** The following periods are Excluded Downtime and are not counted as Downtime:

(a) scheduled maintenance performed during a Scheduled Maintenance Window in accordance with Section 4, up to the monthly limit in Section 4.2;

(b) unavailability caused by Licensee's equipment, networks, internet connectivity or third-party software not supplied by Licensor, including the equipment described in Section 4.3 of the License Agreement;

(c) unavailability caused by use of the Software other than in accordance with the License Agreement and the Documentation, or by modifications to the Software not made or authorized by Licensor;

(d) suspension of access by Licensor in accordance with Section 6.6 of the License Agreement; and

(e) unavailability caused by a Force Majeure Event, except to the extent the unavailability would have been avoided or reduced had Licensor complied with its business continuity and disaster recovery plan and with Section 10.

Emergency Maintenance and any scheduled maintenance that exceeds the monthly limit in Section 4.2 or is performed outside a Scheduled Maintenance Window are not Excluded Downtime.

3.4 **Measurement.** Licensor shall measure Availability using automated monitoring tools that test access to the production instance and to each Core Function from at least two (2) geographically separate locations at intervals of no more than one (1) minute. A period during which monitoring shows the production instance or a Core Function to be Unavailable for two (2) or more consecutive intervals is counted as Downtime from the start of the first failed interval. Where Licensee reports an Incident that Licensor's monitoring tools have not detected, Downtime begins at the time of Licensee's report, unless Licensor demonstrates that the production instance and the Core Functions were available at that time.

3.5 **Driver Mobile Offline Operation.** The ability of the VamuxRoute Driver Mobile application to capture records while a mobile device is offline does not prevent a period from counting as Downtime if records captured offline cannot be synchronized with the production instance because of a failure of the Software or of Licensor's hosting environment.

## 4. MAINTENANCE

4.1 **Scheduled Maintenance Windows.** Licensor may perform scheduled maintenance that requires the Software to be unavailable only between 12:00 a.m. and 4:00 a.m. Eastern Time on Sundays (each, a **"Scheduled Maintenance Window"**), or at another time that Licensee's Service Manager agrees in writing in advance.

4.2 **Monthly Limit.** Scheduled maintenance that requires the Software to be unavailable shall not exceed eight (8) hours in total in any Measurement Period.

4.3 **Notice.** In accordance with Section 5.5 of the License Agreement, Licensor shall give Licensee at least seventy-two (72) hours' advance notice of any scheduled maintenance that requires the Software to be unavailable. Each notice shall state the expected start time and duration of the maintenance, the modules and functions affected, and any action Licensee should take before or after the maintenance.

4.4 **Peak Periods.** Licensor shall use commercially reasonable efforts to avoid performing scheduled maintenance during any period that Licensee has notified to Licensor at least thirty (30) days in advance as a peak operating period at one or more Facilities, such as major holiday weekends.

4.5 **Emergency Maintenance.** Licensor may perform Emergency Maintenance at any time. Licensor shall notify Licensee's Service Manager and the support contacts listed in Attachment 2 as far in advance as reasonably practicable and, in any event, at the start of the Emergency Maintenance. Licensor shall minimize the duration and impact of Emergency Maintenance, and shall provide a written summary of its cause and the work performed within two (2) Business Days after completion.

4.6 **Maintenance without Downtime.** Licensor may perform maintenance that does not cause the Software to be Unavailable at any time, provided that it complies with the change control procedures in the Quality Agreement.

## 5. SUPPORT CHANNELS, HOURS AND CONTACTS

5.1 **Support Channels.** Licensee may report Incidents and request support through any of the following channels:

(a) the Support Portal, accessible through the Software and at the address that Licensor designates in writing;

(b) Licensor's support telephone line; and

(c) email to Licensor's support desk.

The contact details for each support channel are listed in Attachment 2. Licensee should report Severity 1 and Severity 2 Incidents by telephone, followed by a Support Portal ticket, so that the Response Time can begin immediately.

5.2 **Support Hours.** In accordance with Section 5.1 of the License Agreement, Licensor's support desk shall be staffed twenty-four (24) hours a day, seven (7) days a week for Severity 1 and Severity 2 Incidents, and during Business Hours for all other Incidents.

5.3 **Ticket Records.** Licensor shall log each Incident in the Support Portal with a unique ticket number, the time of report, the reporting individual, the Severity Level, the affected Facilities and modules, and a description of the Incident. Licensor shall update each ticket as work progresses and shall record the time of response and the time of Resolution. Licensee may view the status and history of all its tickets through the Support Portal.

5.4 **Authorized Contacts.** Licensee may designate up to twelve (12) individuals at any time as authorized support contacts, including at least one at each Facility. Licensor shall accept Incident reports from any authorized support contact and from Licensee's Service Manager. Licensee shall ensure that its authorized support contacts are familiar with the Software and able to provide information reasonably needed to diagnose Incidents.

5.5 **Service Managers.** Each Party shall designate a service manager responsible for overseeing performance under this Schedule (each, a **"Service Manager"**). The initial Service Managers are identified in Attachment 2. Either Party may change its Service Manager by written notice to the other Party.

5.6 **Language and Personnel.** Support shall be provided in English by Licensor personnel who are trained in the Software and familiar with the operation of industrial laundry plants.

## 6. SEVERITY LEVELS

6.1 **Classification.** Each Incident shall be classified at one of the following Severity Levels:

| Severity Level | Description |
|---|---|
| **Severity 1 (Critical)** | The production instance is Unavailable at one or more Facilities; or a Core Function is inoperable at one or more Facilities with no Workaround; or a Security Incident is in progress or Licensee Data has been lost or corrupted in a way that prevents operations. |
| **Severity 2 (High)** | A Core Function is materially degraded at one or more Facilities, including materially slowed response times, intermittent failures or failed synchronization of driver mobile records, such that plant production, linen tracking or route operations are significantly impaired; or a Severity 1 condition exists for which a Workaround has been implemented. |
| **Severity 3 (Medium)** | A function of the Software other than a Core Function does not operate in accordance with the Documentation, or a Core Function is impaired in a way that has a moderate effect on operations, and a reasonable Workaround is available. This includes failure of a standard or custom report or dashboard, or of a customer portal function. |
| **Severity 4 (Low)** | A minor defect, cosmetic issue, Documentation error or question about use of the Software that has little or no effect on operations, or a request for an enhancement. |

6.2 **Initial Classification.** Licensee shall assign an initial Severity Level when reporting an Incident, acting reasonably and in good faith. Licensor shall accept Licensee's initial classification for the purpose of measuring Response Time.

6.3 **Reclassification.** If Licensor reasonably believes that an Incident has been misclassified, it shall notify Licensee's reporting contact promptly, explain the basis for its view, and continue working on the Incident at the original Severity Level until the Parties agree on a new classification. If the Parties cannot agree within two (2) hours for a Severity 1 or Severity 2 Incident, or within one (1) Business Day for any other Incident, either Service Manager may escalate the matter under Section 11.4, and the original Severity Level applies pending resolution.

6.4 **Upgrading.** An Incident may be reclassified to a higher Severity Level if its impact increases. Response and Resolution Times for the higher Severity Level apply from the time of reclassification.

6.5 **Integrations.** Incidents affecting an integration between the Software and a Licensee system that Licensor develops or maintains shall be classified under this Section 6, subject to any classification of particular failures agreed in the documents governing that integration.

## 7. RESPONSE AND RESOLUTION TIMES

7.1 **Targets.** Licensor shall respond to and Resolve each Incident within the following times:

| Severity Level | Response Time | Status Updates | Resolution Time |
|---|---|---|---|
| Severity 1 | 15 minutes, 24x7 | Every 60 minutes until Resolution | 4 hours |
| Severity 2 | 30 minutes, 24x7 | Every 4 hours until Resolution | 12 hours |
| Severity 3 | 4 Business Hours | Every 2 Business Days | 5 Business Days |
| Severity 4 | 1 Business Day | Weekly, or as agreed | Next scheduled Update, or as agreed |

7.2 **Measurement.** Response Times and Resolution Times for Severity 1 and Severity 2 Incidents are measured in elapsed clock time. Response Times and Resolution Times for Severity 3 and Severity 4 Incidents are measured in Business Hours or Business Days, as stated in Section 7.1.

7.3 **Continuous Effort.** For each Severity 1 Incident, Licensor shall assign dedicated engineering resources to work continuously, twenty-four (24) hours a day, until Resolution, and shall open a bridge line that Licensee's personnel may join. For each Severity 2 Incident, Licensor shall work continuously during the support hours in Section 5.2 until Resolution.

7.4 **Permanent Correction.** Where an Incident is Resolved by a Workaround, Licensor shall use commercially reasonable efforts to deliver a permanent correction within thirty (30) days for a Severity 1 or Severity 2 Incident, and in the next scheduled Update for a Severity 3 Incident, in each case in accordance with the change control procedures in the Quality Agreement.

7.5 **Licensee Cooperation.** The Resolution Time for an Incident is suspended for any period during which Licensor is waiting for information, access or action that it has reasonably requested from Licensee in writing and that is necessary to Resolve the Incident, provided that Licensor has continued to work on the Incident to the extent possible without that information, access or action.

7.6 **Root Cause Analysis.** Within five (5) Business Days after Resolving each Severity 1 Incident, and on request for any Severity 2 Incident, Licensor shall deliver to Licensee a written root cause analysis describing the Incident, its timeline, its root cause, the actions taken to Resolve it and the actions Licensor will take to prevent recurrence. Root cause analyses shall be coordinated with any corrective and preventive action required under the Quality Agreement.

## 8. SERVICE CREDITS

8.1 **Availability Credits.** If Availability in a Measurement Period falls below the Availability Commitment, Licensor shall issue a Service Credit equal to the following percentage of the Monthly Subscription Fees invoiced for that Measurement Period:

| Availability in the Measurement Period | Service Credit |
|---|---|
| Less than 99.8% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 15% |
| Less than 98.0% | 25% |

8.2 **Resolution Credits.** In addition to any Service Credit under Section 8.1, Licensor shall issue a Service Credit equal to:

(a) two percent (2%) of the Monthly Subscription Fees invoiced for the Measurement Period for each Severity 1 Incident in that Measurement Period that Licensor does not Resolve within the applicable Resolution Time, plus a further one percent (1%) for each additional full four (4) hour period that passes before Resolution; and

(b) one percent (1%) of the Monthly Subscription Fees invoiced for the Measurement Period for each Severity 2 Incident in that Measurement Period that Licensor does not Resolve within the applicable Resolution Time.

8.3 **Response Credits.** If, in any Measurement Period, Licensor fails to meet the Response Time for more than ten percent (10%) of Severity 1 and Severity 2 Incidents taken together, or for more than one such Incident where there were fewer than ten (10) such Incidents, Licensor shall issue a Service Credit equal to two percent (2%) of the Monthly Subscription Fees invoiced for that Measurement Period.

8.4 **Monthly Limit.** The total Service Credits for any Measurement Period under Sections 8.1 through 8.3 shall not exceed thirty percent (30%) of the Monthly Subscription Fees invoiced for that Measurement Period.

8.5 **Calculation and Application.** Licensor shall calculate the Service Credits for each Measurement Period and state them in the monthly service report under Section 11.1. In accordance with Section 5.3 of the License Agreement, Service Credits shall be applied against the Subscription Fees next falling due. Licensee need not submit a claim to receive a Service Credit. If Licensee reasonably believes that Licensor has not calculated a Service Credit correctly, Licensee may notify Licensor within sixty (60) days after receiving the monthly service report, and the Service Managers shall review the calculation in good faith.

8.6 **Credits after Expiration or Termination.** If any Service Credit has not been applied when the License Agreement expires or terminates, Licensor shall pay the amount of that Service Credit to Licensee within thirty (30) days after the final invoice under the License Agreement is issued.

8.7 **Nature of Service Credits.** Service Credits are a price adjustment reflecting the reduced value of the services received. They are not a penalty. The issue of Service Credits does not limit Licensee's rights under Section 9.5 or Section 13.3 of the License Agreement.

## 9. CHRONIC SERVICE FAILURE

9.1 **Termination Right.** Under Section 13.3 of the License Agreement, Licensee may terminate the License Agreement on written notice if Licensor fails to meet the Availability Commitment in any three (3) months within any rolling six (6) month period. For that purpose, Licensor fails to meet the Availability Commitment in a month if Availability in the Measurement Period for that month is less than the Availability Commitment in Section 3.1.

9.2 **Improvement Plan.** If Licensor fails to meet the Availability Commitment in any two (2) Measurement Periods within any rolling six (6) month period, Licensor shall, within ten (10) Business Days after the end of the second such Measurement Period, deliver to Licensee a written service improvement plan identifying the causes of the failures and the measures Licensor will take to prevent further failures. Delivery or performance of a service improvement plan does not affect Licensee's rights under Section 9.1.

## 10. BUSINESS CONTINUITY AND DISASTER RECOVERY

10.1 **Recovery Objectives.** For purposes of Section 7.6 of the License Agreement, the recovery point objective for the production instance is four (4) hours, and the recovery time objective for the production instance is eight (8) hours, in each case measured from the time of the event that requires recovery.

10.2 **Architecture.** Licensor shall host the production instance in a manner that supports the recovery objectives in Section 10.1, including by replicating the Licensee Data to a secondary hosting region within the United States that is geographically separate from the primary hosting region. This replication is in addition to the daily backups required by Section 7.6 of the License Agreement.

10.3 **Plan Testing.** Licensor shall test its business continuity and disaster recovery plan at least once in each calendar year, including a failover of the production environment to the secondary hosting region or an equivalent exercise. Within thirty (30) days after each test, Licensor shall provide Licensee with a written summary of the test, its results against the recovery objectives in Section 10.1, and any remediation actions identified.

10.4 **Invocation.** Licensor shall notify Licensee's Service Manager promptly upon invoking its disaster recovery plan, and shall provide status updates at least every sixty (60) minutes until the production instance is restored. Any period during which the production instance is Unavailable while the disaster recovery plan is invoked counts as Downtime, subject to Section 3.3(e).

## 11. REPORTING AND SERVICE REVIEWS

11.1 **Monthly Service Report.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a service report for that Measurement Period. The report shall include:

(a) Availability for the Measurement Period, with the date, time, duration, affected Facilities and cause of each period of Downtime and Excluded Downtime;

(b) scheduled maintenance and Emergency Maintenance performed;

(c) the number of Incidents reported and Resolved, by Severity Level and by Facility;

(d) Response Time and Resolution Time performance against the targets in Section 7.1, identifying each Incident for which a target was not met;

(e) the Service Credits calculated under Section 8;

(f) the status of open Severity 1 and Severity 2 Incidents and of permanent corrections under Section 7.4; and

(g) trends and recurring issues identified during the Measurement Period.

11.2 **Quarterly Service Reviews.** The Service Managers shall meet, in person or by videoconference, at least once each calendar quarter to review Licensor's performance under this Schedule, open Incidents, root cause analyses, any service improvement plan, and planned maintenance for the following quarter. Where practicable, the quarterly service review may be held together with the quarterly quality review under the Quality Agreement.

11.3 **Annual Review.** Once in each year of the Term, the Service Managers shall review whether the Severity Level definitions, Core Functions and Scheduled Maintenance Windows continue to reflect Licensee's operations. Any change agreed as a result of that review is effective only if made in accordance with Section 13.

11.4 **Escalation.** If an Incident is not progressing toward Resolution within the applicable Resolution Time, or if the Parties disagree about a matter under this Schedule, Licensee may escalate the matter through the escalation path listed in Attachment 2. Licensor shall ensure that each person in its escalation path responds within the times stated in Attachment 2. Disputes that are not resolved through escalation under this Section 11.4 may be referred for resolution under Section 16.3 of the License Agreement.

## 12. SUPPORT EXCLUSIONS AND LICENSEE RESPONSIBILITIES

12.1 **Exclusions.** The response and resolution commitments in Section 7 do not apply to Incidents to the extent caused by any of the matters described in Section 5.6 of the License Agreement. Licensor shall nonetheless use commercially reasonable efforts to help Licensee identify the cause of any such Incident and, where the cause lies outside the Software, to provide reasonable guidance on its correction.

12.2 **Licensee Responsibilities.** Licensee shall:

(a) report Incidents through the channels described in Section 5.1, with a reasonable description of the Incident, the affected Facilities and modules, and any error messages;

(b) make its authorized support contacts reasonably available to assist Licensor in diagnosing and Resolving Incidents, including outside Business Hours for Severity 1 and Severity 2 Incidents;

(c) implement Workarounds that Licensor provides, where reasonable to do so in the context of its operations; and

(d) maintain the equipment and networks at each Facility in accordance with Section 4.3 of the License Agreement.

## 13. CHANGES TO THIS SCHEDULE

13.1 **Amendment.** This Schedule may be amended only in accordance with Section 17.6 of the License Agreement.

13.2 **Contact Updates.** The Service Managers may update Attachment 2 by exchange of written notices without formal amendment.

13.3 **No Reduction.** Licensor shall not reduce the service levels in this Schedule during the Term except by an amendment under Section 13.1.

## 14. TERM

14.1 **Duration.** This Schedule takes effect on the Schedule Effective Date and continues for the Term of the License Agreement. It terminates automatically upon the expiration or termination of the License Agreement, except that it continues to apply during any transition period under Section 14.3 of the License Agreement.

14.2 **Survival.** Section 8.6 survives expiration or termination of this Schedule.

## 15. GENERAL

15.1 **Governing Law and Disputes.** Sections 16.1 through 16.5 of the License Agreement apply to this Schedule as if set out in full in it.

15.2 **Notices.** Notices under this Schedule shall be given in accordance with Section 17.1 of the License Agreement. Operational communications under Sections 4, 5, 6, 7, 10 and 11 may also be given by telephone, by email to the contacts listed in Attachment 2, or through the Support Portal.

15.3 **Confidentiality.** The monthly service reports, root cause analyses, service improvement plans and disaster recovery test summaries delivered under this Schedule are Confidential Information of Licensor under Section 8 of the License Agreement, except to the extent they contain Licensee Data or information about Licensee's operations, which remain Confidential Information of Licensee.

15.4 **Counterparts; Electronic Signatures.** This Schedule may be executed in counterparts, and signatures delivered by PDF, DocuSign or other electronic means are deemed original signatures, in each case in accordance with Section 17.14 of the License Agreement.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have caused this Service Level Schedule to be executed by their duly authorized representatives as of the Schedule Effective Date.

**VAMUX SOFTWARE, INC.**

By: ______________________________
Name: Dana K. Whitcombe
Title: Chief Executive Officer

**RILESK LINEN SERVICES, INC.**

By: ______________________________
Name: Marcus J. Ilverson
Title: President

---

## ATTACHMENT 1

### SERVICE CREDIT CALCULATION EXAMPLES

The following examples illustrate the operation of Section 8. They do not modify it. "MSF" means the Monthly Subscription Fees invoiced for the Measurement Period.

**Example 1: Availability shortfall only.** In a 30-day Measurement Period (43,200 Total Minutes), Excluded Downtime for scheduled maintenance is 180 minutes and Downtime is 150 minutes. Availability = ((43,200 − 180) − 150) ÷ (43,200 − 180) × 100 = 99.65%. The Service Credit under Section 8.1 is 5% of MSF.

**Example 2: Availability shortfall and late Severity 1 Resolution.** In a Measurement Period, Availability is 99.30%, and one Severity 1 Incident is Resolved nine (9) hours after it is reported. The Service Credit under Section 8.1 is 10% of MSF. The Service Credit under Section 8.2(a) is 2% for missing the four (4) hour Resolution Time, plus 1% for the one additional full four (4) hour period that passed before Resolution, for a total of 3% of MSF. The total Service Credit is 13% of MSF.

**Example 3: Monthly limit.** In a Measurement Period, Availability is 97.50%, two Severity 1 Incidents each miss the Resolution Time by more than eight (8) hours, and Licensor misses the Response Time for two of eight Severity 1 and Severity 2 Incidents. The Service Credits under Sections 8.1 through 8.3 total 25% + 2 × (2% + 2%) + 2% = 35% of MSF. Under Section 8.4, the Service Credit is limited to 30% of MSF.

---

## ATTACHMENT 2

### SUPPORT CONTACTS, SERVICE MANAGERS AND ESCALATION PATH

**Part 1: Licensor Support Channels**

| Channel | Details | Availability |
|---|---|---|
| Support Portal | support.vamuxsoftware.com | 24x7 for ticket submission |
| Support telephone | (302) 555-0147 | 24x7 for Severity 1 and Severity 2; Business Hours for other Incidents |
| Support email | support@vamuxsoftware.com | Monitored 24x7 for Severity 1 and Severity 2; Business Hours for other Incidents |

**Part 2: Service Managers**

| Party | Name | Title | Email |
|---|---|---|---|
| Licensor | Natalie J. Brenner | Customer Success Manager | nbrenner@vamuxsoftware.com |
| Licensee | Darnell S. Pryce | IT Operations Manager | itops@rilesklinen.com |

**Part 3: Licensor Escalation Path**

| Level | Role | Name | Response Time to Escalation |
|---|---|---|---|
| 1 | Support Team Lead (on duty) | Rotating | 30 minutes for Severity 1 and Severity 2; 4 Business Hours otherwise |
| 2 | Customer Success Manager | Natalie J. Brenner | 1 hour for Severity 1; 4 hours for Severity 2; 1 Business Day otherwise |
| 3 | Vice President, Customer Operations | Rafael M. Duquesne | 2 hours for Severity 1; 1 Business Day otherwise |
| 4 | Chief Technology Officer | Imogen L. Sato | 4 hours for Severity 1; 2 Business Days otherwise |

**Part 4: Licensee Authorized Support Contacts (Initial)**

| Name | Title | Location |
|---|---|---|
| Elena M. Kurowski | Director, Plant Systems | Rilesk Baltimore Plant |
| Darnell S. Pryce | IT Operations Manager | Rilesk Baltimore Plant |
| Plant systems lead (to be designated) | Site Systems Lead | Rilesk New Castle Plant |
| Plant systems lead (to be designated) | Site Systems Lead | Rilesk Camden Plant |
| Plant systems lead (to be designated) | Site Systems Lead | Rilesk Allentown Plant |

Licensee shall notify Licensor of the individuals designated for each location before go-live at that location under the applicable Statement of Work.