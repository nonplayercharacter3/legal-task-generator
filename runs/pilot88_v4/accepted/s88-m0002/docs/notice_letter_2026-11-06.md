**ZAIRASK COLD CHAIN LOGISTICS, INC.**
700 Meadowlands Parkway
Secaucus, New Jersey 07094
Office of the General Counsel

November 6, 2026

**VIA OVERNIGHT COURIER (FedEx Priority Overnight)**
**AND BY EMAIL (legal@taiseil.com)**

Taiseil Software, LLC
4100 Lakeshore Commons, Suite 600
Austin, Texas 78746
Attention: General Counsel

**Re: Notice of Termination – Software License and Subscription Agreement dated as of June 1, 2024 between Taiseil Software, LLC and Zairask Cold Chain Logistics, Inc.**

Dear Counsel:

## 1. Introduction

1.1 We write on behalf of Zairask Cold Chain Logistics, Inc. ("**Zairask**" or "**Customer**") about the Software License and Subscription Agreement between Taiseil Software, LLC ("**Taiseil**") and Zairask dated as of June 1, 2024, as amended by Amendment No. 1 dated February 12, 2026 (as amended, the "**Agreement**"). The Agreement includes the Data Processing Addendum dated June 1, 2024 and the Service Level Schedule attached as Schedule B, dated June 1, 2024 (the "**Service Level Schedule**"). Capitalized terms used but not defined in this letter have the meanings given in the Agreement or the Service Level Schedule, as applicable.

1.2 This letter is a notice under Section 17.3 of the Agreement. It is being delivered by nationally recognized overnight courier to the notice address stated in that Section. A copy is being sent by email.

## 2. Failure to Meet the Monthly Availability Commitment

2.1 Under Section 2.1 of the Service Level Schedule, Taiseil committed that the Platform would achieve Monthly Availability of 99.9% in each calendar month of the Term. Taiseil failed to meet that commitment in each of June, July and August 2026. The Platform's Monthly Availability in each of those three consecutive months, as calculated from Taiseil's own monthly service level reports and confirmed against Zairask's independent monitoring logs, was as follows:

| Month | Committed Monthly Availability | Reported Monthly Availability | Approximate Unscheduled Downtime |
|---|---|---|---|
| June 2026 | 99.9% | 99.58% | 2 hours 18 minutes |
| July 2026 | 99.9% | 99.37% | 3 hours 56 minutes |
| August 2026 | 99.9% | 99.71% | 2 hours 7 minutes |

2.2 Taiseil's monthly service level reports for June, July and August 2026 were delivered to Zairask on July 9, August 11, and September 10, 2026, respectively. Each report acknowledges that the Monthly Availability commitment was missed for the month concerned. Taiseil has applied Service Credits for June and July 2026 against Subscription Fee invoices. The Service Credit for August 2026 remains outstanding.

2.3 These were not isolated or technical shortfalls. The outages affected the core temperature-monitoring and excursion-alarm functions of the ColdTrace Monitor and ColdTrace Transit modules, the functions on which Zairask depends to protect temperature-sensitive product in its care. The principal incidents were:

(a) **June 9, 2026 (Taiseil Ticket No. CT-2026-04418).** Telemetry ingestion from the ColdTrace Gateways at the Newark Distribution Center stopped for approximately 1 hour 41 minutes. Taiseil's root-cause report attributes the outage to a failed database failover in its primary hosting region. During the outage, no excursion alarms were generated for freezer Zones F-2 through F-6. Zairask staff had to carry out manual probe checks across those zones to confirm product status.

(b) **June 23, 2026 (Ticket No. CT-2026-04602).** A defective configuration release made the excursion-notification service fail to deliver SMS and voice alarms for approximately 37 minutes. Taiseil classified this as a Severity 1 incident.

(c) **July 7–8, 2026 (Ticket No. CT-2026-04877).** An overnight platform-wide outage of approximately 2 hours 52 minutes affected the ColdTrace Monitor, Transit, and Comply modules. During the outage, in-transit telemetry from 41 refrigerated trailers was buffered on the data loggers. It was not visible to Zairask's dispatch team until service was restored. One pharmaceutical consignment had to be quarantined pending a stability review because the in-transit temperature record could not be verified in real time.

(d) **July 28, 2026 (Ticket No. CT-2026-05103).** A certificate expiry on an API endpoint disrupted ColdTrace Connect for approximately 1 hour 4 minutes. This interrupted order and receipt messaging between the Platform and Zairask's transportation management and ERP systems.

(e) **August 14, 2026 (Ticket No. CT-2026-05391).** Degraded performance in the ColdTrace WMS module, followed by a full outage of approximately 1 hour 22 minutes, interrupted receiving and putaway at the Newark Distribution Center during a peak inbound window.

(f) **August 26, 2026 (Ticket No. CT-2026-05520).** A second failure of the alarm-delivery service lasted approximately 45 minutes. Taiseil's preliminary root-cause analysis attributed it to the same subprocessor integration defect identified after the June 23 incident.

2.4 Zairask raised these failures with Taiseil repeatedly. At the quarterly service review held under Section 15.4 of the Agreement on July 22, 2026, Zairask's Vice President of Operations described the June incidents and the July 7–8 outage and asked for a written remediation plan. Taiseil provided a remediation outline on August 5, 2026. It did not prevent the further outages in August 2026. On September 3, 2026, Zairask's Chief Information Officer wrote to Taiseil's assigned customer success manager. That letter summarized the three consecutive months of missed Monthly Availability and asked for an executive-level meeting. A call took place on September 17, 2026, but Taiseil has offered no commitment that the underlying architectural defects will be corrected, and none has been agreed.

## 3. Termination for Chronic Failure

3.1 Taiseil failed to achieve the Monthly Availability commitment of 99.9% in three consecutive calendar months, June, July and August 2026. That failure constitutes a Chronic Failure under Section 5.2 of the Service Level Schedule.

3.2 Accordingly, under Section 5.2 of the Service Level Schedule, Zairask hereby terminates the Agreement, including all SOWs and Orders under it, for Chronic Failure. Termination is effective on the date this notice is deemed given under Section 17.3 of the Agreement (the "**Termination Date**"). Under Section 12.5 of the Agreement, termination of the Agreement also terminates SOW No. 1 (Newark Sensor Integration) and every other SOW and Order then in effect.

3.3 Zairask's decision to terminate is final. Zairask does not request, and will not accept, any further remediation proposal as an alternative to termination.

## 4. Transition Period and Continued Access

4.1 Zairask cannot interrupt temperature monitoring at its Facilities while product is in storage or in transit, and it must migrate to a replacement solution in an orderly way. Under Section 13.2 of the Agreement, Zairask requests that Taiseil continue to provide access to the Platform throughout the Transition Period of ninety (90) days after the Termination Date. That access should extend to all modules, Facilities, and Authorized Users subscribed as of the date of this letter, on the terms of the Agreement and at the Subscription Fee rates in effect immediately before the Termination Date, prorated for the period of continued access.

4.2 During the Transition Period, Zairask expects Taiseil to keep providing the Platform in accordance with the Service Levels and the support obligations in Section 15.1 of the Agreement. Taiseil must not suspend or degrade the temperature-alarm and excursion-notification functions of the Platform for any Facility.

4.3 Zairask may decide to end continued access before the Transition Period expires, Facility by Facility or module by module, as its migration progresses. If it does, it will give Taiseil at least five (5) business days' written notice, and the prorated Fees for continued access will be reduced accordingly.

## 5. Data Export and Transition Assistance

5.1 **Data Export.** Under Section 13.1 of the Agreement, Zairask will export all Customer Data using the Platform's export functionality. The export will include complete historical temperature telemetry, location and route data, inventory and lot records, excursion and corrective-action records, and audit-trail records with their associated metadata and time stamps. Please confirm, within five (5) business days after receipt of this letter, that full export functionality is enabled for Zairask's administrator accounts and that no export volume or rate limits will apply during the Transition Period.

5.2 **Audit Trail Integrity.** Zairask relies on the Platform's audit-trail and electronic-record functionality to support its compliance with 21 C.F.R. Part 11 and its obligations to pharmaceutical and food-industry customers. Please provide, with the data export, a written certification from Taiseil's quality function that the exported audit-trail records are complete and unaltered for the full period from the Effective Date to the date of export. The certification should identify any period for which records are incomplete as a result of the outages described in Section 2.3 of this letter.

5.3 **Transition Services.** Under Section 13.3 of the Agreement, Zairask requests Taiseil's reasonable transition assistance, including:

(a) cooperation with Zairask's successor provider, whose identity Zairask will confirm to Taiseil separately under confidentiality;

(b) reconfiguration of the Sensor Equipment owned by Zairask, including the ColdTrace Gateways and data loggers installed under SOW No. 1, so that they report to the successor platform, where technically feasible, together with the device credentials and configuration files needed to do so;

(c) delivery of the current alarm-threshold, escalation-tree, and notification-recipient configurations for each storage zone, in a documented, machine-readable format; and

(d) delivery of current interface specifications and message mappings for the ColdTrace Connect integrations with Zairask's transportation management, ERP, and customer portal systems.

5.4 Before performing any assistance that Taiseil considers chargeable at the rates set out in Schedule A of the Agreement, please give Zairask a written estimate of the hours and charges. Zairask will not be responsible for charges incurred without its prior written approval of the estimate.

5.5 **Project Contacts.** Please designate a transition project manager within five (5) business days after receipt of this letter. Zairask's transition lead is:

Rafael T. Ostergaard
Director, Enterprise Applications
Zairask Cold Chain Logistics, Inc.
Email: r.ostergaard@zairask.com
Telephone: (201) 555-0147

## 6. Deletion of Customer Data

6.1 Taiseil must not delete any Customer Data before the end of the Transition Period. Zairask will confirm in writing when its export and validation of Customer Data are complete.

6.2 Within thirty (30) days after the end of the Transition Period, Taiseil must securely delete all Customer Data from its systems, including backups, in accordance with Section 13.4 of the Agreement. Taiseil must also ensure that each Subprocessor deletes Customer Data within the same period, as required by Section 10.1 of the Data Processing Addendum. Zairask requests written certification of deletion under Section 13.4 of the Agreement when deletion is complete.

6.3 Taiseil may claim that it is required by law to retain any Customer Data after the end of the Transition Period. If so, please identify the legal requirement, the categories of Customer Data retained, and the expected retention period. Sections 7 and 8 of the Agreement and Section 10.3 of the Data Processing Addendum continue to apply to any retained data.

## 7. Fees, Credits, and Refunds

7.1 **Final Accounting.** Please provide, within fifteen (15) business days after receipt of this letter, a final statement of account. The statement should show:

(a) all Fees invoiced to Zairask under the Agreement and each SOW, and the amounts paid;

(b) all Service Credits earned under the Service Level Schedule from the Effective Date to the Termination Date, and how each was applied; and

(c) any Subscription Fees or other Fees prepaid by Zairask that are attributable to any period after the Termination Date.

7.2 **Service Credits.** Under Section 5.8 of the Agreement, any Service Credits earned but not yet applied, including the Service Credit for August 2026, must be refunded to Zairask within thirty (30) days, since no further Subscription Fee invoice other than for continued access under Section 4 of this letter will be issued.

7.3 **Prepaid Fees.** Zairask requests the refund of any prepaid Fees attributable to the period after the Termination Date, net of the prorated Fees for continued access during the Transition Period.

7.4 **Disputed Amounts.** Zairask reserves its right under Section 5.4 of the Agreement to dispute in good faith any amount invoiced by Taiseil, including any amount invoiced for a period after the Termination Date other than continued access requested under Section 4 of this letter.

## 8. Return of Confidential Information

8.1 Under Section 7.5 of the Agreement, Zairask requests that, after the end of the Transition Period, Taiseil return or destroy all of Zairask's Confidential Information in its possession, other than Customer Data, which will be handled in accordance with Section 6 of this letter. Copies required by law or held in routine backup systems may be retained, subject to Section 7 of the Agreement. Zairask will likewise return or destroy Taiseil's Confidential Information on Taiseil's written request, subject to the same exceptions and to Zairask's right to retain the Documentation and validation records needed to support its regulatory record-keeping for product handled using the Platform.

8.2 Zairask reminds Taiseil that the obligations in Section 7 of the Agreement survive termination for the periods stated in Section 7.6, and that Section 8 of the Agreement continues to apply for as long as Taiseil holds Customer Data.

## 9. Preservation of Records

9.1 Zairask expects a dispute may arise about the outages described in this letter and their consequences, including product quarantine, stability reviews, and remediation costs. Taiseil should therefore preserve all documents and electronically stored information relating to the availability and performance of the Platform for Zairask from April 1, 2026 to the end of the Transition Period. These include:

(a) system, application, and infrastructure logs;

(b) monitoring and alerting data;

(c) incident tickets and internal communications concerning the incidents described in Section 2.3 of this letter;

(d) root-cause analyses and post-incident reviews;

(e) change and release records;

(f) the data and calculations underlying Taiseil's monthly service level reports; and

(g) communications with any Subprocessor concerning those incidents.

9.2 This preservation request does not limit Taiseil's obligation to delete Customer Data under Section 13.4 of the Agreement. It applies to Taiseil's own operational records.

## 10. Reservation of Rights

10.1 This letter is without prejudice to, and Zairask expressly reserves, all of its rights and remedies under the Agreement, the Data Processing Addendum, the Service Level Schedule, each SOW, and applicable law. These include claims for:

(a) the costs of procuring replacement services;

(b) amounts paid to third parties for temperature-sensitive product spoiled or rendered unsaleable as a result of the failure of the Platform's temperature-alarm or excursion-notification functions; and

(c) any other damages arising from Taiseil's failure to perform.

10.2 Zairask's request for continued access and transition assistance under Sections 4 and 5 of this letter is made under Section 13 of the Agreement. It does not affirm, extend, or reinstate the Agreement, or waive Zairask's termination.

10.3 Nothing in this letter waives any right or remedy of Zairask. No failure or delay by Zairask in exercising any right waives that right, as provided in Section 17.5 of the Agreement.

10.4 This letter is not a complete statement of the relevant facts or of Zairask's claims. Zairask reserves the right to supplement it.

## 11. Publicity and Communications

11.1 Section 17.12 of the Agreement applies. Zairask asks that Taiseil not make any public statement about the termination of the Agreement, or about Zairask's use of the Platform, without Zairask's prior written consent.

11.2 Communications with Zairask's shippers, consignees, and other customers about the transition will be handled by Zairask. If Taiseil receives an inquiry from any of them about the Platform or Zairask's account, please refer it to Zairask's transition lead identified in Section 5.5 of this letter.

## 12. Requested Confirmations

12.1 Please confirm the following in writing within five (5) business days after receipt of this letter:

(a) the date on which Taiseil received this notice;

(b) that Taiseil will provide continued access to the Platform during the Transition Period as requested in Section 4 of this letter;

(c) that full export functionality is available as described in Section 5.1 of this letter;

(d) the identity of Taiseil's transition project manager; and

(e) that Taiseil will preserve records as requested in Section 9 of this letter.

12.2 Please also deliver the final statement of account described in Section 7.1 of this letter within the period stated there.

## 13. Contacts

13.1 Please direct all legal correspondence about this letter to the undersigned at the notice address stated in Section 17.3 of the Agreement, with a copy by email to legalnotices@zairask.com. Operational and transition matters may be addressed to Zairask's transition lead identified in Section 5.5 of this letter.

13.2 Zairask values the working relationship between the companies' operations teams. It will cooperate in good faith to complete an orderly transition that protects the integrity of the cold chain for the product in its care.

Very truly yours,

**ZAIRASK COLD CHAIN LOGISTICS, INC.**

By: ______________________________
Name: Marisol K. Achterberg
Title: General Counsel and Corporate Secretary

cc:
Delphine R. Okonkwo-Barr, President and Chief Operating Officer, Zairask Cold Chain Logistics, Inc.
Bertrand L. Nakashima-Fell, Chief Information Officer, Zairask Cold Chain Logistics, Inc.
Rafael T. Ostergaard, Director, Enterprise Applications, Zairask Cold Chain Logistics, Inc.
Corwin A. Hallstrom, Chief Executive Officer, Taiseil Software, LLC (by email)

---

**Enclosures:**

1. Taiseil monthly service level reports for June 2026 (delivered July 9, 2026), July 2026 (delivered August 11, 2026), and August 2026 (delivered September 10, 2026)
2. Zairask independent availability monitoring summary, June 1 – August 31, 2026
3. Taiseil root-cause reports for Ticket Nos. CT-2026-04418, CT-2026-04602, CT-2026-04877, CT-2026-05103, CT-2026-05391, and CT-2026-05520
4. Minutes of quarterly service review held July 22, 2026
5. Taiseil remediation outline dated August 5, 2026
6. Letter from Zairask Chief Information Officer to Taiseil dated September 3, 2026

---

**PROOF OF DELIVERY**

I certify that on November 6, 2026, I caused the foregoing Notice of Termination, with enclosures, to be:

(a) deposited with FedEx for Priority Overnight delivery, with delivery confirmation requested, addressed to Taiseil Software, LLC, 4100 Lakeshore Commons, Suite 600, Austin, Texas 78746, Attention: General Counsel (Tracking No. 7791 4402 8836); and

(b) sent by email, as a PDF attachment, to legal@taiseil.com.

______________________________
Annika J. Fairweather
Legal Operations Coordinator
Zairask Cold Chain Logistics, Inc.