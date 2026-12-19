**SOURETH LIVE ENTERTAINMENT, LLC**
455 Commerce Street, Suite 900
Nashville, Tennessee 37219

August 28, 2026

**VIA EMAIL (legal@kogoulsystems.com) AND OVERNIGHT COURIER**

Kogoul Systems, Inc.
1180 Avenue of the Americas, Suite 2200
New York, New York 10036
Attention: General Counsel

cc: Danielle M. Varkoni, Chief Revenue Officer, Kogoul Systems, Inc.
cc: Vice President of Customer Success, Kogoul Systems, Inc.

**Re: Notice of Service Level Failure and Request for Service Credits: KogoulGate Platform Outage of July 11, 2026**

Dear Counsel:

## 1. Purpose of this Notice

1.1 We write on behalf of Soureth Live Entertainment, LLC ("**Soureth**" or "**Licensee**") under the Software License Agreement between Kogoul Systems, Inc. ("**Kogoul**" or "**Licensor**") and Soureth dated February 2, 2026 (the "**Agreement**"). We also write under the Service Level Schedule forming part of the Agreement and entered into on the same date (the "**Schedule**"). Capitalized terms used but not defined in this letter have the meanings given to them in the Agreement or the Schedule, as applicable.

1.2 This letter is Soureth's written notice under Section 4.3 of the Schedule. It requests the Service Credit to which Soureth is entitled for the Service Level Failure that occurred in the calendar month of July 2026. The failure arises from the outage of the KogoulGate Platform on Saturday, July 11, 2026, which affected ticket validation, gate scanning, mobile ticket delivery and box-office transaction processing. The outage occurred on the second day of the Summer Ridge Music Festival (the "**Festival**"), held at Calderwood Ridge Amphitheater, a Licensed Venue under the Statement of Work for Soureth's amphitheater deployment (the "**Statement of Work**").

1.3 This letter is delivered by email and by nationally recognized overnight courier in accordance with Section 18.1 of the Agreement. A copy is also being submitted through the Support Portal.

## 2. Background

2.1 Under the Statement of Work, Kogoul licenses the Platform to Soureth for ticketing and venue access control at four Soureth-owned amphitheaters. Annual Subscription Fees are $420,000. The Platform went live across the Licensed Venues on the Go-Live Date of April 6, 2026. Since then, Soureth has used it as the sole ticketing and access-control system for all Events at the Licensed Venues, including the Festival.

2.2 The Festival is Soureth's largest annual event at Calderwood Ridge Amphitheater. It was scheduled over three days, Friday, July 10 through Sunday, July 12, 2026. Approximately 18,400 ticket holders and credential holders were expected on the Saturday. Under Section 5.5 of the Agreement, Soureth entered the Festival in the Platform's event management module well in advance. That entry included the gates-open time of 1:00 p.m. Eastern Time and the scheduled curfew of 11:00 p.m. Eastern Time for each day. Soureth also designated the Festival as a major event under Section 5.4 of the Schedule. Kogoul confirmed a change freeze for the Licensee production tenant from 12:00 p.m. Eastern Time on Thursday, July 9 through 12:00 p.m. Eastern Time on Sunday, July 12, 2026.

2.3 Before the Festival, Soureth's venue operations team confirmed that the venue's network connectivity, electrical power, wireless infrastructure and physical gate configuration met the minimum specifications in the Documentation, as Section 5.2 of the Agreement requires. Kogoul's implementation team took part in a walk-through of the gate configuration on July 8, 2026 and identified no deficiencies.

## 3. The July 11, 2026 Incident

3.1 At approximately 2:47 p.m. Eastern Time on July 11, 2026, handheld scanners and turnstile readers at all six entry plazas at Calderwood Ridge Amphitheater began returning connection errors when validating tickets against the Platform. At about the same time, the purchaser-facing storefront and the mobile ticket delivery function stopped loading ticket barcodes for ticket holders. Box-office terminals at the venue could not complete transactions, including will-call releases, day-of-show sales and credential pickups.

3.2 Soureth's designated venue operations contact reported the Incident through Kogoul's support hotline at 2:52 p.m. and through the Support Portal at 2:55 p.m. It was classified as a Severity Level 1 Incident under Section 3.2(a) of the Schedule. Kogoul assigned support ticket number KG-SR-0711-0418.

3.3 By 3:05 p.m., Kogoul's real-time status page under Section 7.2 of the Schedule showed a "major outage" affecting "ticket validation and order services" in the Platform's production environment. The status page later attributed the outage to a failed database failover in Kogoul's primary hosting region. We understand from the status page and from Kogoul's support engineers that the outage affected the Licensee production tenant. It was not confined to the Calderwood Ridge Amphitheater network.

3.4 From about 3:10 p.m., the Scanning Equipment at some entry plazas switched to the offline validation mode described in Section 2.5 of the Schedule. However, the locally cached manifests on a significant number of devices had last synchronized before the final day-of-show ticket releases and transfers. As a result, valid tickets issued or transferred after the last synchronization were rejected at the gates. Ticket holders who depended on mobile ticket delivery could not display barcodes at all. Gate staff had to resort to manual visual checks and to a paper list of credentials kept by the production office. Ingress slowed substantially, and queues at the main entry plaza at times extended beyond the venue's outer parking areas.

3.5 Kogoul restored the Platform's core ticketing, mobile ticket delivery, box-office transaction processing and access-control validation functions at about 7:58 p.m. Eastern Time on July 11, 2026. Scanning Equipment at the venue resumed normal online validation by 8:06 p.m. Box-office transaction processing was restored by 8:02 p.m. Soureth's gate-scanning logs and box-office system logs, which Soureth will make available to Kogoul on request under Section 2.4 of the Schedule, are consistent with these times.

3.6 The Downtime therefore ran from about 2:47 p.m. to 7:58 p.m. Eastern Time on Saturday, July 11, 2026, a total of 311 minutes. The period from 6:00 p.m. to 7:58 p.m. falls within the Show Period as defined in the Schedule, because July 11, 2026 was a Saturday on which an Event was scheduled at a Licensed Venue.

3.7 None of the Downtime is Excluded Downtime under Section 2.3 of the Schedule. In particular:

(a) Kogoul did not notify any planned maintenance for July 11, 2026, and the outage did not fall within a Maintenance Window;

(b) Kogoul did not give notice of Emergency Maintenance under Section 5.2 of the Schedule. In any case, Emergency Maintenance during a Show Period is not Excluded Downtime;

(c) the outage was not caused by any failure of the network connectivity, electrical power, wireless infrastructure or physical gate configuration that Soureth is responsible for. Kogoul's own status page placed the cause in Kogoul's production environment;

(d) the outage was not caused by any use of the Platform by Soureth or its Authorized Users in breach of the Agreement or contrary to the Documentation, or by any modification of the Platform by any person other than Kogoul;

(e) the outage was not caused by any third-party payment gateway, card network or acquiring bank. The Platform as a whole was not operating;

(f) a failed database failover in Kogoul's hosting environment is not a Force Majeure Event. Section 15.2(a) of the Agreement excludes failures of Kogoul's hosting providers from the definition; and

(g) Soureth's access to the Platform was not suspended under Section 14.4 of the Agreement.

## 4. Calculation of Availability for July 2026

4.1 Under Section 2.2 of the Schedule, Availability for July 2026 is calculated as follows:

| Item | Value |
|---|---|
| Scheduled Minutes (31 days × 1,440 minutes) | 44,640 |
| Excluded Downtime | 0 |
| Downtime (July 11, 2026, 2:47 p.m. to 7:58 p.m. ET) | 311 |
| Availability = ((44,640 − 0 − 311) ÷ (44,640 − 0)) × 100 | 99.30% |

4.2 Section 2.2 of the Schedule provides that Downtime affecting one or more but not all Licensed Venues is counted in full. In any event, we understand that the outage affected the entire Licensee production tenant. Soureth's other Licensed Venues had no Events scheduled on July 11, 2026, but the Platform was equally unavailable to Soureth's box offices and to purchasers of tickets for future Events during the outage.

4.3 Soureth is not aware of any other Downtime in July 2026. If Kogoul's monitoring records show any additional Downtime in that month, Soureth asks that it be included in the calculation. On that basis, Availability for July 2026 was 99.30%, below the Monthly Availability commitment of 99.9% in Section 2.1 of the Schedule.

## 5. Service Credit Requested

5.1 Under Section 4.1 of the Schedule, Availability below 99.5% but at least 99.0% in a calendar month entitles Licensee to a Service Credit of ten percent (10%) of the Monthly Fee.

5.2 Under Section 4.2 of the Schedule, the Service Credit is doubled where any Downtime in the calendar month occurs during a Show Period. As set out in paragraph 3.6, 118 minutes of the Downtime on July 11, 2026 fell within the Show Period.

5.3 The Monthly Fee is one-twelfth of the annual Subscription Fees payable under the Statement of Work, that is, $420,000 ÷ 12 = $35,000.

5.4 The Service Credit for July 2026 is therefore calculated as follows:

| Item | Value |
|---|---|
| Monthly Fee | $35,000.00 |
| Base Service Credit (Availability 99.30%) | 10% |
| Show Period multiplier (Section 4.2) | × 2 |
| Applicable Service Credit percentage | 20% |
| Service Credit amount | $7,000.00 |

5.5 The Service Credit of $7,000.00 is within the maximum of fifty percent (50%) of the Monthly Fee in Section 4.6 of the Schedule.

5.6 As Section 4.3 of the Schedule requires, Soureth identifies the following:

(a) **Date of the Downtime:** Saturday, July 11, 2026;

(b) **Approximate duration of the Downtime:** 311 minutes (about 2:47 p.m. to 7:58 p.m. Eastern Time); and

(c) **Licensed Venue affected:** Calderwood Ridge Amphitheater. The Downtime also affected the Licensee production tenant serving all Licensed Venues, as described in paragraph 4.2.

5.7 Soureth requests that Kogoul confirm the Service Credit in writing within ten (10) Business Days after receipt of this letter, as Section 4.4 of the Schedule requires, and apply it against the next invoice for Subscription Fees issued under the Statement of Work.

## 6. Root Cause Analysis and Information Requests

6.1 Section 3.7 of the Schedule requires Kogoul to provide a written root cause analysis within five (5) Business Days after the Resolution of any Severity Level 1 Incident. To date, Soureth has received only the summary posted on Kogoul's status page and a short email from Kogoul's support team. That email described the cause as "a failover event affecting the primary order and validation database cluster" and stated that "a full RCA will follow." Soureth has not received a written root cause analysis that meets the requirements of Section 3.7. Soureth asks Kogoul to provide one promptly. It should describe:

(a) the Incident and the sequence of events, with timestamps, from first detection to Resolution;

(b) the technical cause of the failed database failover, and why automated failover did not restore service within the recovery time objective in Section 6.2 of the Schedule;

(c) the duration and scope of the impact, including whether any other Licensor customers were affected and whether any Licensee Data was lost or corrupted;

(d) the steps taken to Resolve the Incident; and

(e) the measures Kogoul will implement to prevent recurrence, with target completion dates.

6.2 Soureth also asks Kogoul to provide the following within ten (10) Business Days after receipt of this letter:

(a) Kogoul's monitoring records for the Platform for July 11, 2026 under Section 2.4 of the Schedule, including the results of each automated monitoring test between 2:30 p.m. and 8:30 p.m. Eastern Time;

(b) the service level report for July 2026 under Section 7.1 of the Schedule, if not already available on the Support Portal;

(c) the response, status update and Resolution times recorded for support ticket KG-SR-0711-0418, measured against the Severity Level 1 targets in Section 3.3 of the Schedule;

(d) confirmation of whether the Incident was escalated to Kogoul's Director of Platform Operations under Section 3.4 of the Schedule, and if so, when; and

(e) a summary of the results of Kogoul's most recent disaster recovery test under Section 6.3 of the Schedule, and of any remedial actions identified in that test.

## 7. Offline Validation and Manifest Synchronization

7.1 The partial failure of offline validation mode during the Incident is a significant operational concern for Soureth, independent of the Service Credit. Offline validation mode is meant to let Events continue to admit ticket holders during a loss of connectivity. On July 11, 2026, it did not do so effectively, because cached manifests on many devices were stale.

7.2 Soureth asks that Kogoul, within thirty (30) days after receipt of this letter:

(a) explain the manifest synchronization frequency configured on the Scanning Equipment deployed at the Licensed Venues, and whether it matches the frequency described in the Documentation;

(b) propose a configuration change, or an Update, under which cached manifests capture ticket releases and transfers made within a reasonable period before doors open and during an Event; and

(c) confirm whether mobile tickets already delivered to a ticket holder's device can be displayed and validated in offline mode when the storefront is unavailable, and if not, propose a remedy.

7.3 Soureth's venue operations team is available to test any proposed configuration change at a Licensed Venue at a mutually convenient time before Soureth's next designated major event.

## 8. Upcoming Events

8.1 Soureth has a full calendar of Events at the Licensed Venues for the remainder of the 2026 outdoor season, including several Events that Soureth has designated, or will designate, as major events under Section 5.4 of the Schedule. Soureth asks Kogoul to confirm that the measures described in its root cause analysis, or any interim measures, will be in place before Soureth's next designated major event.

8.2 Soureth also asks that, for the remainder of the 2026 season, Kogoul give Soureth's venue operations contacts direct telephone access to a named member of Kogoul's platform operations team on each day on which a designated major event is held. Soureth's project manager will raise this with Kogoul's project manager at the next monthly meeting under Section 4.2 of the Agreement.

## 9. Licensee Data

9.1 Kogoul's support team indicated that the failed failover affected the "primary order and validation database cluster." Soureth asks Kogoul to confirm in writing that:

(a) no Licensee Data was lost, corrupted or rendered inaccessible as a result of the Incident, other than temporarily during the Downtime;

(b) all ticket purchases, transfers, will-call releases and access-control scan records made or attempted during the Downtime, including any captured in offline validation mode, have been fully reconciled in the Platform; and

(c) Licensee Data was restored, where needed, from backups maintained under Section 6.1 of the Schedule, and the recovery point objective in Section 6.2 of the Schedule was met.

9.2 Soureth is reconciling its Festival ticket and admission records against the Platform. It will notify Kogoul of any discrepancies identified.

## 10. Impact on Soureth

10.1 The Incident caused significant disruption to the Festival and to Soureth's relationships with ticket holders, artists and sponsors. Among other things:

(a) the main stage start was delayed by about forty minutes to allow ingress to catch up, which required Soureth to adjust the set times of three performing artists;

(b) Soureth's guest services team received more than 1,100 complaints from ticket holders through its customer service channels on July 11 and 12, 2026;

(c) Soureth extended discretionary goodwill credits and refunds to ticket holders who were unable to enter the venue, or were materially delayed in entering, during the Downtime;

(d) Soureth incurred additional staffing costs for gate, guest services and security personnel to manage extended queues and manual admission processes; and

(e) food, beverage and merchandise revenue for the Saturday of the Festival was materially below projections, which Soureth attributes in substantial part to delayed ingress.

10.2 Soureth is still quantifying these impacts and will share a summary at an appropriate time.

## 11. Reservation of Rights

11.1 This letter is without prejudice to any of Soureth's rights and remedies under the Agreement, the Schedule, the Statement of Work and the other Contract Documents, or at law or in equity, all of which are expressly reserved. No delay or omission by Soureth in exercising any right or remedy is a waiver of it, as Section 18.8 of the Agreement confirms.

11.2 Nothing in this letter admits that any act or omission of Soureth, its Affiliates or its Authorized Users caused or contributed to the Incident.

## 12. Next Steps

12.1 Soureth asks Kogoul to:

(a) confirm the Service Credit of $7,000.00 for July 2026 within ten (10) Business Days after receipt of this letter and apply it to the next invoice for Subscription Fees under the Statement of Work;

(b) deliver the written root cause analysis described in paragraph 6.1 promptly;

(c) provide the information requested in paragraphs 6.2 and 9.1 within ten (10) Business Days after receipt of this letter;

(d) respond to the requests in paragraph 7.2 within thirty (30) days after receipt of this letter; and

(e) make appropriate personnel available to discuss this letter at the next monthly meeting of the Parties' project managers under Section 4.2 of the Agreement and Section 7.3 of the Schedule.

12.2 Please direct all correspondence about this letter to the undersigned, with a copy to Soureth's project manager for the Statement of Work. Questions about the venue operations matters in paragraphs 7 and 8 may also be directed to Soureth's Vice President of Venue Operations at the contact details below.

12.3 We look forward to Kogoul's prompt response and to continuing to work with Kogoul to ensure the Platform performs reliably for Soureth's Events and ticket holders.

Sincerely,

**SOURETH LIVE ENTERTAINMENT, LLC**

By: ______________________________
Name: Priya N. Castellane
Title: Chief Legal Officer
Email: legal@soureth.com

cc: Marcus T. Ellery, Chief Operating Officer, Soureth Live Entertainment, LLC
cc: Jordan R. Whitlow, Vice President of Venue Operations, Soureth Live Entertainment, LLC (venueops@soureth.com)
cc: Project Manager, Amphitheater Deployment, Soureth Live Entertainment, LLC

---

## Annex A: Incident Timeline, Saturday, July 11, 2026 (Eastern Time)

| Time | Event | Source |
|---|---|---|
| 1:00 p.m. | Festival gates open at all six entry plazas, Calderwood Ridge Amphitheater | Soureth event management record |
| 1:00 p.m. – 2:46 p.m. | Normal online validation; about 6,900 admissions scanned | Soureth gate-scanning logs |
| ~2:47 p.m. | Scanners and turnstile readers begin returning connection errors; storefront and mobile ticket delivery stop loading barcodes; box-office transactions fail | Soureth gate-scanning and box-office logs |
| 2:52 p.m. | Incident reported by telephone to Kogoul support hotline (Severity Level 1) | Soureth venue operations log |
| 2:55 p.m. | Incident submitted through Support Portal; ticket KG-SR-0711-0418 assigned | Support Portal |
| 3:05 p.m. | Kogoul status page reports "major outage" affecting ticket validation and order services | Kogoul status page |
| ~3:10 p.m. | Scanning Equipment at certain entry plazas enters offline validation mode; stale manifests cause rejection of valid tickets issued or transferred after last synchronization | Soureth gate-scanning logs |
| 3:20 p.m. | Soureth production office activates manual admission procedures and paper credential list | Soureth venue operations log |
| 4:15 p.m. | Kogoul status page attributes outage to database failover in primary hosting region | Kogoul status page |
| 5:30 p.m. | Main stage programming delayed; set times adjusted | Soureth production log |
| 6:00 p.m. | Show Period begins | Schedule, Section 1.2 |
| ~7:58 p.m. | Core Platform functions restored | Kogoul status page; Soureth logs |
| 8:02 p.m. | Box-office transaction processing restored at venue | Soureth box-office logs |
| 8:06 p.m. | Scanning Equipment resumes normal online validation at all entry plazas | Soureth gate-scanning logs |
| 8:40 p.m. | Kogoul status page marks Incident "resolved" | Kogoul status page |

## Annex B: Service Credit Computation Summary

| Line | Description | Amount / Value |
|---|---|---|
| 1 | Calendar month of Service Level Failure | July 2026 |
| 2 | Scheduled Minutes | 44,640 |
| 3 | Excluded Downtime | 0 minutes |
| 4 | Downtime | 311 minutes |
| 5 | Availability (Schedule, Section 2.2) | 99.30% |
| 6 | Monthly Availability commitment (Schedule, Section 2.1) | 99.9% |
| 7 | Base Service Credit tier (Schedule, Section 4.1) | 10% of Monthly Fee |
| 8 | Downtime during Show Period (Schedule, Section 4.2) | Yes (118 minutes) |
| 9 | Adjusted Service Credit percentage | 20% of Monthly Fee |
| 10 | Annual Subscription Fees (Statement of Work) | $420,000.00 |
| 11 | Monthly Fee (Line 10 ÷ 12) | $35,000.00 |
| 12 | Service Credit (Line 9 × Line 11) | $7,000.00 |
| 13 | Maximum monthly Service Credit (Schedule, Section 4.6) | $17,500.00 |
| 14 | Service Credit requested | **$7,000.00** |