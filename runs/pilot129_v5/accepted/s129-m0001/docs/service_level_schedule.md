# SERVICE LEVEL SCHEDULE

**KOGOULGATE TICKETING AND VENUE ACCESS-CONTROL PLATFORM**

This Service Level Schedule (this "**Schedule**") is entered into as of February 2, 2026 by and between **KOGOUL SYSTEMS, INC.**, a Delaware corporation ("**Licensor**"), and **SOURETH LIVE ENTERTAINMENT, LLC**, a Delaware limited liability company ("**Licensee**"). It forms part of the Software License Agreement between Licensor and Licensee dated February 2, 2026 (the "**Agreement**").

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given to them in the Agreement.

1.2 **Schedule Definitions.** In this Schedule, the following terms have the meanings set out below:

"**Availability**" means the percentage of Scheduled Minutes in a calendar month during which the Platform is Available, calculated in accordance with Section 2.2.

"**Available**" means that the Platform's core ticketing, mobile ticket delivery, box-office transaction processing and access-control validation functions are accessible to Authorized Users and ticket purchasers and are operating materially in accordance with the Documentation.

"**Downtime**" means any period of one (1) minute or more during which the Platform is not Available, other than Excluded Downtime.

"**Emergency Maintenance**" means maintenance that Licensor reasonably determines is required immediately to address a critical security vulnerability or to prevent a material degradation of the Platform, and that cannot reasonably be postponed to a Maintenance Window.

"**Excluded Downtime**" has the meaning given in Section 2.3.

"**Incident**" means any failure of the Platform to operate materially in accordance with the Documentation, including any Downtime.

"**Maintenance Window**" means the period between 2:00 a.m. and 6:00 a.m. Eastern Time on any Tuesday or Wednesday, or such other period as the Parties may agree in writing.

"**Monthly Fee**" means one-twelfth (1/12) of the annual Subscription Fees payable under the applicable Statement of Work for the calendar month in which the Service Level Failure occurred.

"**Resolution**" means the restoration of the affected functionality of the Platform, whether by a permanent fix or by a workaround that is reasonably acceptable to Licensee, and "**Resolve**" and "**Resolved**" shall be construed accordingly.

"**Response**" means Licensor's acknowledgement of an Incident report by a qualified support engineer, assignment of a ticket number and commencement of diagnostic work.

"**Scheduled Minutes**" means the total number of minutes in a calendar month.

"**Service Level Failure**" means any failure by Licensor to meet the Availability commitment in Section 2.1 in any calendar month.

"**Severity Level**" means the classification of an Incident in accordance with Section 3.2.

"**Show Period**" means the hours of 6:00 p.m. to 11:59 p.m. Eastern Time on each Friday and Saturday on which an Event is scheduled at a Licensed Venue. This definition applies wherever the term is used in the Agreement and this Schedule.

"**Support Portal**" means Licensor's online customer support portal for the Platform, accessible to Licensee's designated support contacts.

1.3 **Interpretation.** Section 1.2 of the Agreement applies to this Schedule as if set out in full. References in this Schedule to Sections are to sections of this Schedule unless otherwise stated. All times are Eastern Time unless otherwise stated.

## 2. AVAILABILITY

2.1 **Availability Commitment.** Licensor shall ensure that the Platform achieves Availability of at least 99.9% in each calendar month during the Subscription Term (the "**Monthly Availability commitment**").

2.2 **Calculation.** Availability shall be calculated for each calendar month in accordance with the following formula:

Availability (%) = ((Scheduled Minutes − Excluded Downtime − Downtime) ÷ (Scheduled Minutes − Excluded Downtime)) × 100

Availability shall be calculated to two (2) decimal places. Where Downtime affects one or more but not all Licensed Venues, it shall nonetheless be counted in full for the purposes of this Section 2.2.

2.3 **Excluded Downtime.** The following shall constitute "**Excluded Downtime**" and shall not count as Downtime:

(a) planned maintenance performed during a Maintenance Window and notified to Licensee in accordance with Section 5.1, up to a maximum of eight (8) hours in any calendar month;

(b) Emergency Maintenance notified to Licensee in accordance with Section 5.2, up to a maximum of two (2) hours in any calendar month, provided that Emergency Maintenance performed during a Show Period shall not constitute Excluded Downtime;

(c) unavailability caused by a failure of the network connectivity, electrical power, wireless infrastructure or physical gate configuration that Licensee is responsible for providing under Section 5.2 of the Agreement or the applicable Statement of Work;

(d) unavailability caused by Licensee's or its Authorized Users' use of the Platform in breach of the Agreement or contrary to the Documentation, or by any modification of the Platform made by any person other than Licensor or its subcontractors;

(e) unavailability caused by any third-party payment gateway, card network or acquiring bank that is not a subcontractor or sub-processor of Licensor, to the extent the Platform is otherwise operating;

(f) unavailability caused by a Force Majeure Event in accordance with Section 15 of the Agreement; and

(g) suspension of Licensee's access to the Platform in accordance with Section 14.4 of the Agreement.

2.4 **Monitoring.** Licensor shall monitor the Availability of the Platform continuously using automated monitoring tools that test the core functions described in the definition of Available at intervals of not more than one (1) minute from at least two (2) geographically separate locations within the United States. Licensor's monitoring records shall be the basis on which Availability is calculated, provided that Licensee may submit its own records of Downtime observed at a Licensed Venue, including gate-scanning logs and box-office system logs, and Licensor shall consider those records in good faith.

2.5 **Offline Scanning Mode.** Licensor shall maintain the offline validation mode of the Scanning Equipment described in the Documentation, which permits Scanning Equipment to validate tickets against a locally cached manifest during a loss of connectivity. The operation of offline validation mode during Downtime shall not cause such period to be treated as time during which the Platform is Available.

## 3. SUPPORT

3.1 **Support Channels.** Licensor shall provide technical support for the Platform:

(a) through the Support Portal, twenty-four (24) hours a day, seven (7) days a week;

(b) by email to the support address notified by Licensor, twenty-four (24) hours a day, seven (7) days a week; and

(c) by telephone to Licensor's support hotline, twenty-four (24) hours a day, seven (7) days a week for Severity Level 1 and Severity Level 2 Incidents, and between 8:00 a.m. and 8:00 p.m. on Business Days for all other Incidents.

3.2 **Severity Levels.** Each Incident shall be assigned a Severity Level by Licensee when reported, acting reasonably, in accordance with the following classifications:

(a) **Severity Level 1 (Critical):** the Platform is not Available, or ticket validation, gate scanning or box-office transaction processing is materially impaired at any Licensed Venue, or an on-sale for any Event cannot proceed.

(b) **Severity Level 2 (High):** a major function of the Platform is materially degraded, including reporting, inventory management, mobile ticket delivery or the purchaser-facing storefront, but a workaround permits continued operation of core ticketing and access-control functions.

(c) **Severity Level 3 (Medium):** a non-critical function of the Platform is impaired, or a Severity Level 1 or Severity Level 2 Incident has been subject to a workaround but has not been permanently Resolved.

(d) **Severity Level 4 (Low):** a minor issue, cosmetic defect, documentation error or request for information that does not materially affect the use of the Platform.

Licensor may reasonably propose a reclassification of an Incident's Severity Level, but the Severity Level assigned by Licensee shall apply unless Licensee agrees to the reclassification.

3.3 **Response and Resolution Targets.** Licensor shall use commercially reasonable efforts to meet the following targets, measured from the time an Incident is reported through any support channel described in Section 3.1:

| Severity Level | Response Target | Status Update Frequency | Resolution Target |
|---|---|---|---|
| Severity Level 1 | 15 minutes | Every 30 minutes | 4 hours |
| Severity Level 2 | 1 hour | Every 2 hours | 12 hours |
| Severity Level 3 | 4 business hours | Daily | 5 Business Days |
| Severity Level 4 | 1 Business Day | Weekly | Next scheduled Update |

3.4 **Escalation.** If a Severity Level 1 Incident is not Resolved within two (2) hours, or a Severity Level 2 Incident is not Resolved within eight (8) hours, Licensor shall escalate the Incident to its Director of Platform Operations, and Licensee may escalate the Incident to Licensor's Vice President of Customer Success. Licensor shall maintain and provide to Licensee a current escalation contact list, including names, titles, telephone numbers and email addresses, and shall update it promptly upon any change.

3.5 **Licensee Contacts.** Licensee shall designate up to ten (10) individuals as support contacts authorized to report Incidents and receive status updates, including at least one (1) venue operations contact for each Licensed Venue. Licensee may change its designated contacts on written notice to Licensor through the Support Portal.

3.6 **Licensee Cooperation.** Licensee shall provide Licensor with such information, log files and access as Licensor may reasonably request to diagnose and Resolve an Incident, and shall make a knowledgeable contact available to Licensor for the duration of any Severity Level 1 Incident.

3.7 **Root Cause Analysis.** Within five (5) Business Days after the Resolution of any Severity Level 1 Incident, Licensor shall provide Licensee with a written root cause analysis describing the Incident, its cause, its duration and impact, the steps taken to Resolve it and the measures Licensor will implement to prevent recurrence.

## 4. SERVICE CREDITS

4.1 **Service Credit Amounts.** If Licensor fails to meet the Monthly Availability commitment in any calendar month, Licensee shall be entitled to a Service Credit calculated as a percentage of the Monthly Fee in accordance with the following table:

| Availability in the calendar month | Service Credit (% of Monthly Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% | 30% |

4.2 **Show Period Multiplier.** Where any Downtime in a calendar month occurs during a Show Period, the Service Credit applicable to that calendar month under Section 4.1 shall be doubled.

4.3 **Requesting Service Credits.** To receive a Service Credit, Licensee must request it by written notice received by Licensor within ten (10) Business Days after the end of the calendar month in which the Service Level Failure occurred. The request shall identify the date and approximate duration of the Downtime and the Licensed Venues affected, and may be submitted through the Support Portal or by notice in accordance with Section 18.1 of the Agreement. Service Credits not requested in accordance with this Section 4.3 are waived.

4.4 **Application of Service Credits.** Licensor shall confirm each validly requested Service Credit within ten (10) Business Days after receipt of the request and shall apply it against the next invoice for Subscription Fees issued under the applicable Statement of Work. If no further invoice is due under that Statement of Work, Licensor shall pay the amount of the Service Credit to Licensee within thirty (30) days after the end of the Subscription Term. Service Credits shall not be exchangeable for cash except as provided in this Section 4.4.

4.5 **Exclusive Remedy.** Service Credits are Licensee's sole and exclusive remedy for any Service Level Failure.

4.6 **Maximum Service Credits.** The total Service Credits payable in respect of any calendar month shall not exceed fifty percent (50%) of the Monthly Fee for that calendar month.

4.7 **Price Adjustment.** The Parties agree that Service Credits are a price adjustment reflecting the reduced value of the Platform during the relevant calendar month and are not a penalty.

## 5. MAINTENANCE

5.1 **Planned Maintenance.** Licensor shall perform planned maintenance only during a Maintenance Window and shall give Licensee not less than five (5) Business Days' prior notice of any planned maintenance that is expected to result in the Platform not being Available, specifying the expected start time, duration and functions affected. Licensor shall not perform planned maintenance during any Event of which Licensor has been notified under Section 5.5 of the Agreement, or during the twenty-four (24) hours preceding any public on-sale for an Event of which Licensee has given Licensor not less than five (5) Business Days' notice through the Platform's event management module.

5.2 **Emergency Maintenance.** Licensor may perform Emergency Maintenance at any time, provided that Licensor shall give Licensee as much prior notice as is reasonably practicable in the circumstances, by email and by notice on the Support Portal, and shall use commercially reasonable efforts to minimize the duration and impact of the Emergency Maintenance and to avoid performing it during any Event.

5.3 **Release Management.** Licensor shall publish release notes for each Update not less than five (5) Business Days before its deployment to the production environment, other than Updates deployed as Emergency Maintenance. Licensor shall make each major version release available in a staging environment for not less than ten (10) Business Days before deployment, during which Licensee may test the release against its configurations.

5.4 **Change Freeze.** Upon Licensee's written request made not less than ten (10) Business Days in advance, Licensor shall implement a change freeze for the Licensee production tenant for up to seventy-two (72) hours around any Event designated by Licensee as a major event, during which Licensor shall deploy only Emergency Maintenance. Licensee may designate up to twelve (12) major events in any calendar year.

## 6. DISASTER RECOVERY AND DATA BACKUP

6.1 **Backups.** Licensor shall back up Licensee Data not less than once every hour on an incremental basis and once every day on a full basis, and shall retain daily backups for not less than thirty (30) days. Backups shall be stored in a data center within the United States that is geographically separate from the primary production data center.

6.2 **Recovery Objectives.** In the event of a failure of the primary production environment, Licensor shall restore the Platform to Available status with a recovery time objective of four (4) hours and a recovery point objective of one (1) hour.

6.3 **Testing.** Licensor shall test its disaster recovery procedures for the Platform not less than once in each calendar year and shall provide Licensee, on request, with a summary of the results of the most recent test and any remedial actions identified.

## 7. REPORTING AND REVIEW

7.1 **Monthly Reports.** Within ten (10) Business Days after the end of each calendar month, Licensor shall make available to Licensee through the Support Portal a service level report for that month setting out:

(a) the Availability achieved for the month;

(b) each period of Downtime, including its start and end times and its cause, if known;

(c) each period of Excluded Downtime and the category under Section 2.3 into which it falls;

(d) the number of Incidents reported by Severity Level, and the Response and Resolution times achieved for each; and

(e) planned maintenance scheduled for the following calendar month.

7.2 **Status Page.** Licensor shall maintain a real-time status page for the Platform, accessible to Licensee's designated support contacts, that displays the current operating status of the Platform's core functions and any ongoing Incidents or maintenance.

7.3 **Service Reviews.** The Parties' project managers shall review the service level reports, open Incidents, root cause analyses and upcoming Events at the monthly meetings described in Section 4.2 of the Agreement. Licensor shall attend such meetings with personnel having sufficient knowledge of the operation of the Platform to address the matters reviewed.

7.4 **Annual Review.** Not later than sixty (60) days before each anniversary of the Effective Date, the Parties shall meet to review the operation of this Schedule. Any changes agreed by the Parties shall be effective only if documented in a written amendment signed by authorized representatives of both Parties in accordance with Section 18.7 of the Agreement.

## 8. GENERAL

8.1 **Incorporation.** This Schedule is the Service Level Schedule referred to in the Agreement and is incorporated into the Agreement by reference.

8.2 **Amendment.** This Schedule may be amended only by a written instrument signed by authorized representatives of both Parties.

8.3 **Counterparts.** This Schedule may be executed in counterparts, each of which shall be deemed an original and all of which together shall constitute one instrument. Signatures delivered by electronic means shall be deemed original signatures for all purposes.

IN WITNESS WHEREOF, the Parties have caused this Schedule to be executed by their duly authorized representatives as of the date first written above.

**KOGOUL SYSTEMS, INC.**

By: ______________________________
Name: Danielle M. Varkoni
Title: Chief Revenue Officer
Date: February 2, 2026

**SOURETH LIVE ENTERTAINMENT, LLC**

By: ______________________________
Name: Marcus T. Ellery
Title: Chief Operating Officer
Date: February 2, 2026