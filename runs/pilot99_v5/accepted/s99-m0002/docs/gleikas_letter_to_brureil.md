**GLEIKAS EVENT RENTALS, LLC**
88 Terminal Road
Hauppauge, New York 11788

September 29, 2026

**BY EMAIL AND OVERNIGHT COURIER**

Brureil Software Corp.
410 Harrow Street, Suite 1200
Wilmington, Delaware 19801
Attention: General Counsel
Email: legal@brureil.com

With a copy by email to:
Tobias Hargreave, Project Manager, Brureil Software Corp.

**Re: Statement of Work No. 1: RentalOS Implementation Services dated as of March 2, 2026, Milestone 3 (Dispatch and Mobile Configuration): Rejection Notice**

Dear Counsel:

---

## 1. Delivery Notice for Milestone 3

1.1 We write on behalf of Gleikas Event Rentals, LLC ("**Gleikas**", "**we**" or "**us**") about the Software License Agreement between Brureil Software Corp. ("**Brureil**" or "**you**") and Gleikas dated as of March 2, 2026, as amended by Amendment No. 1 to Software License Agreement dated as of May 14, 2026 (the "**Agreement**"). We also write about Statement of Work No. 1: RentalOS Implementation Services between Brureil and Gleikas dated as of March 2, 2026 (the "**SOW**"). Capitalized terms used but not defined in this letter have the meanings given in the SOW or, if not defined there, in the Agreement.

1.2 Mr. Hargreave sent us Brureil's Delivery Notice dated September 8, 2026 for Milestone 3 (Dispatch and Mobile Configuration). Our Project Manager, Renata Voss, received it by email on that date. The Delivery Notice stated that Milestone 3 had been completed and was ready for acceptance testing in the Test Environment. It also stated that Brureil had completed its internal testing against the Acceptance Criteria in Section 3.3 of the SOW.

## 2. Rejection of Milestone 3

2.1 Gleikas has tested Milestone 3 against its Acceptance Criteria. On the basis of that testing, Gleikas rejects Milestone 3. This letter is Gleikas's written rejection notice under Section 5.2 of the SOW. It is given in accordance with Section 13.1 of the SOW and Section 15.4 of the Agreement.

2.2 Milestone 3 contains Nonconformities. In several material respects it does not meet the Acceptance Criteria in Section 3.3 of the SOW or the related requirements of the Configuration Design Document approved under Milestone 1. Each Nonconformity is described in Section 4 of this letter. Gleikas has not given an Acceptance Notice for Milestone 3, and does not accept Milestone 3.

## 3. Milestone 3 Fee

3.1 Under Section 4.3 of the SOW and Section 3.3 of the Agreement, Brureil may invoice a Milestone Fee only on acceptance of the applicable Milestone under Section 5 of the SOW. Milestone 3 has not been accepted. Gleikas therefore will not pay the Milestone 3 Fee of $84,000 unless and until Brureil corrects the Nonconformities described in this letter and re-delivers Milestone 3, and Milestone 3 is then accepted under Section 5 of the SOW.

3.2 If Brureil issues an invoice for the Milestone 3 Fee before then, Gleikas will treat the full amount of that invoice as disputed. It will give notice of the dispute under Section 3.5 of the Agreement.

---

## 4. Testing Carried Out

4.1 **Test Environment only.** Gleikas carried out all testing of Milestone 3 in the Test Environment. Gleikas has not used any Milestone 3 Deliverable in production to process live customer reservations or to dispatch live deliveries. Our drivers and dispatch staff continue to work from our Legacy Systems and spreadsheet-based dispatch schedules, as they did before Milestone 3 was delivered.

4.2 **Testers.** Under Section 7.1(d) of the SOW, Gleikas designated the following testers for Milestone 3:

(a) Renata Voss, Director of Operations and Gleikas's Project Manager;

(b) two senior dispatchers from our Hauppauge operating location;

(c) one dispatcher from each of our three other operating locations;

(d) six drivers and four crew leads, who between them covered each of the device models listed in the Configuration Design Document; and

(e) two members of our sales team, who created and confirmed the test reservations used to generate dispatch orders.

4.3 **Test sessions.** Our testers ran structured test sessions in the Test Environment on September 10, 14, 17, 21 and 24, 2026. They worked from the test scripts that Mr. Hargreave's team circulated with the Milestone 2 close-out materials, extended to cover the dispatch and mobile workflows in the Configuration Design Document. Between sessions they also carried out ad hoc testing. Each session was recorded in the shared test log that the Project Managers maintain. Ms. Voss raised the principal findings at the weekly status meetings on September 15 and September 22, 2026, and Brureil's status report for each of those meetings refers to them.

4.4 **Test data.** The test reservations used realistic event profiles drawn from our 2025 and 2026 bookings. They included:

(a) single-vehicle deliveries of tables, chairs and linens;

(b) multi-vehicle tent and staging deliveries for weddings of between 150 and 400 guests;

(c) corporate events with set-up windows restricted by venue access times;

(d) same-day delivery and pickup orders at one venue; and

(e) weekend clusters of between twenty and thirty-five events across all four delivery zones, reflecting a typical peak-season Saturday.

4.5 **Network conditions.** The mobile application testing took place in our Hauppauge warehouse, which has Wi-Fi coverage that meets the minimum system requirements in the Documentation, and in the field on the delivery routes our crews ordinarily use, over the mobile data plans that Gleikas provides to its drivers and crew leads. Network conditions during field testing were normal. No tester reported any carrier outage or loss of signal during the sessions on which the findings below are based.

---

## 5. Nonconformities

Each Nonconformity is identified below by reference to the relevant Acceptance Criterion in Section 3.3 of the SOW. Test log references are to the shared test log described in Section 4.3.

### 5.1 Dispatch orders not generated correctly from confirmed reservations

5.1.1 **Acceptance Criterion.** Confirmed reservations in the Test Environment must generate dispatch orders correctly (SOW, Section 3.3, Acceptance Criteria; see also Section 3.3(c)).

5.1.2 **Nonconformity.** The integration between the Reservations and Quoting module and the Dispatch and Route Planning module does not reliably generate delivery and pickup orders from confirmed reservations. In particular:

(a) **Missing pickup orders.** Of 212 test reservations confirmed during the September 14 and September 17 sessions, 37 generated a delivery order but no pickup order. All 37 were reservations for multi-day rentals, or rentals with a pickup date different from the event date. The integration appears to generate the pickup order only where the pickup falls on the event date. (Test log entries M3-031 to M3-067.)

(b) **Modified reservations.** When a confirmed reservation was modified to change the event address or delivery time window, the existing dispatch order was not updated. In 14 of 19 test cases, a second dispatch order was generated and the first was not cancelled. Both orders then appeared on the dispatch board. (Test log entries M3-072 to M3-090.)

(c) **Kits and packages.** Reservations that included standard tent-and-flooring packages or banquet seating packages, as configured under Milestone 2, generated dispatch orders that listed the package name but not its component items. The load lists therefore did not show the poles, stakes, sidewalls, flooring panels or ballast needed for the job. (Test log entries M3-094 to M3-103.)

5.1.3 **Effect.** A missing pickup order means equipment is not collected from the venue. A duplicate delivery order risks two crews being sent to one event. A load list that omits package components would send crews to tent and staging jobs without the equipment needed to complete the set-up. Each of these failures prevents Gleikas from using the Software as its system of record for dispatch. None of them is a minor deviation.

### 5.2 Load-planning rules for multi-vehicle and multi-crew deliveries

5.2.1 **Acceptance Criterion.** Routes must be generated within the parameters set out in the Configuration Design Document (SOW, Section 3.3, Acceptance Criteria). This includes the load-planning rules for tent and staging deliveries that need multiple vehicles or crews (SOW, Section 3.3(a)).

5.2.2 **Nonconformity.** Section 6.4 of the Configuration Design Document requires the module to split any tent or staging order whose total load exceeds the payload or deck capacity of a single vehicle class into linked orders. It must assign those orders to separate vehicles and crews with matching arrival windows, and it must keep the order in which the vehicles arrive (structure first, then flooring, then furniture and linens). In testing:

(a) the module did not split orders that exceeded the capacity of the assigned vehicle. Instead it allocated the full load to a single box truck, generating loads of up to 160% of rated payload (test log entries M3-110 to M3-118);

(b) where orders were split manually by a dispatcher, the linked orders were not kept together when routes were optimized. They were assigned arrival windows up to three hours apart, and in two cases the furniture vehicle was routed to arrive before the structure vehicle (test log entries M3-121 to M3-126); and

(c) the crew assignment rules ignored the minimum crew size for each tent class configured in the Configuration Design Document. Routes were generated with a two-person crew for 40-foot by 80-foot frame tents, which need a minimum crew of five (test log entries M3-128 to M3-131).

5.2.3 **Effect.** Tent and staging deliveries are among the largest and highest-value jobs we carry out, and their timing at the venue cannot slip. Routes that overload vehicles, separate linked deliveries or understaff crews cannot be used, and would raise safety concerns if they were.

### 5.3 Route generation outside delivery zones and service time windows

5.3.1 **Acceptance Criterion.** As stated in Section 5.2.1.

5.3.2 **Nonconformity.** In the September 21 session, which tested a simulated peak-season Saturday of 32 events, the route optimizer:

(a) assigned eleven orders to vehicles based at operating locations outside the delivery zone in which the venue sits, contrary to the zone assignments in Section 6.2 of the Configuration Design Document (test log entries M3-140 to M3-150);

(b) scheduled seven deliveries outside the venue access windows entered on the reservation, including three arrivals after the event start time (test log entries M3-151 to M3-157); and

(c) failed to complete route generation for the full day's orders on two of four attempts, timing out after approximately nine minutes with the message "Optimization incomplete: partial routes saved" (test log entries M3-158 and M3-159).

5.3.3 **Effect.** Our dispatchers build the weekend schedule on Thursday and Friday and adjust it continuously through Saturday and Sunday. If the module cannot produce compliant routes for a typical peak day, or cannot produce them at all, it does not meet the Acceptance Criteria and cannot replace our current process.

### 5.4 RentalOS Driver mobile application functions

5.4.1 **Acceptance Criterion.** The RentalOS Driver mobile application must perform the checklist, photo, signature and status functions described in Section 3.3(b) of the SOW on the device models listed in the Configuration Design Document (SOW, Section 3.3, Acceptance Criteria).

5.4.2 **Nonconformities.**

(a) **Checklists.** The delivery and pickup checklists configured in the application do not match the checklists approved in Section 7.1 of the Configuration Design Document. The tent set-up checklist omits the stake-and-ballast verification step and the customer walk-through confirmation. Both are required by our insurance carrier and by our internal safety procedures. The pickup checklist does not allow a crew lead to record missing or damaged items against individual line items, so damage-waiver charges under the rules configured in Milestone 2 cannot be applied. (Test log entries M3-170 to M3-176.)

(b) **Photo capture.** On two of the four device models listed in the Configuration Design Document, the application closed without warning when a user attached more than six photographs to a single delivery or pickup. Photographs taken before the closure were not saved. Our crews routinely take ten to twenty photographs of a tent installation to record set-up and condition. (Test log entries M3-180 to M3-188.)

(c) **Signature capture.** Customer signatures captured while the device had no connection were not uploaded when the connection was restored. The delivery record showed "Signature pending" indefinitely. In eight of twelve tests the signature could not be recovered from the device. (Test log entries M3-190 to M3-201.)

(d) **Device models.** The application could not be installed on one of the device models listed in the Configuration Design Document, because the build supplied required a newer operating system version than that model supports. Device enrollment instructions provided under Section 3.3(d) of the SOW did not mention this restriction. (Test log entry M3-205.)

5.4.3 **Effect.** Photographs and signed delivery confirmations are our principal evidence in disputes with customers over set-up, damage and missing items. A mobile application that loses photographs or signatures, or that leaves out required checklist steps, cannot be deployed to our crews.

### 5.5 Status update latency

5.5.1 **Acceptance Criterion.** Status updates from the mobile application must appear in the dispatch console within sixty (60) seconds under normal network conditions (SOW, Section 3.3, Acceptance Criteria).

5.5.2 **Nonconformity.** Across the September 17, 21 and 24 sessions, our testers sent 486 status updates ("en route", "arrived", "set-up complete", "picked up") from the application under normal network conditions. Of those:

(a) 301 (approximately 62%) appeared in the dispatch console within sixty (60) seconds;

(b) 139 (approximately 29%) appeared after more than sixty (60) seconds but within ten (10) minutes;

(c) 31 (approximately 6%) appeared after more than ten (10) minutes; and

(d) 15 (approximately 3%) never appeared in the dispatch console, although the application showed each of them as sent.

(Test log entries M3-210 to M3-244, with the timestamp extract attached to the September 24 entry.)

5.5.3 **Effect.** On a peak day our dispatchers use live status to reassign crews, warn customers of delays and send support to jobs running late. Updates that arrive late or not at all defeat that purpose. The latency we observed also does not match Brureil's statement in the Delivery Notice that internal testing against this Acceptance Criterion had been completed.

---

## 6. Milestone Schedule

6.1 Section 4.1 of the SOW sets a Target Completion Date of August 28, 2026 for Milestone 3. The Delivery Notice was given on September 8, 2026. Brureil did not notify us under Section 5.7 of the Agreement of any delay caused by Gleikas, and we do not believe that any Gleikas dependency under Section 7.1 of the SOW was outstanding when Milestone 3 fell due.

6.2 Section 4.1 of the SOW sets a Target Completion Date of November 13, 2026 for Milestone 4 (Training, Cutover and Go-Live). Section 3.4(c) of the SOW requires the cutover to be scheduled to avoid our peak event weekends. Cutover and Go-Live depend on a working dispatch and mobile configuration. Training of dispatchers, drivers and crew leads under Section 3.4(a) of the SOW cannot usefully start until the dispatch and mobile workflows are stable. We ask that Brureil's re-delivery plan under Section 7 of this letter explain how Brureil proposes to protect the Milestone 4 date. If that date cannot be met, we ask that Brureil propose an alternative date for discussion at the next steering committee meeting under Section 6.4 of the SOW.

---

## 7. Correction and Re-Delivery

7.1 Under Section 5.3 of the SOW, Brureil must correct each Nonconformity described in this letter and re-deliver Milestone 3 with a new Delivery Notice within twenty (20) days after it receives this letter, unless the Project Managers agree a different period in writing.

7.2 To help with re-delivery and acceptance testing, we ask that Brureil:

(a) within five (5) days after receiving this letter, deliver to Ms. Voss a written correction plan. The plan should identify the cause of each Nonconformity, the corrective action proposed, the Brureil personnel responsible and the target date for each correction;

(b) give priority to the Nonconformities in Sections 5.1, 5.4 and 5.5, which prevent the most basic dispatch and mobile workflows from running;

(c) with the new Delivery Notice, provide the results of Brureil's internal testing against each Acceptance Criterion. This should include the test cases run, the test data used and the status update latency measurements recorded. It should also confirm that the regression tests run cover the Milestone 2 configuration, so that we can confirm that corrections to the integration have not affected the Reservations and Quoting or Inventory Management modules;

(d) provide a mobile application build that installs and runs on each device model listed in the Configuration Design Document. If Brureil considers that any listed model cannot be supported, it should raise this as a change request under Section 9.1 of the SOW, not resolve it in the build; and

(e) make Brureil's dispatch and mobile configuration specialist available to attend at least one test session in person at our Hauppauge facility during the retest period, so that issues found can be diagnosed on the spot.

7.3 Gleikas will make its testers available promptly after it receives the new Delivery Notice. It will continue to meet its dependencies under Section 7.1 of the SOW. Ms. Voss will update the shared test log so that Brureil's team has full access to the entries cited in this letter, including the screenshots, screen recordings and device information attached to them.

---

## 8. Governance

8.1 We ask that the Project Managers place Milestone 3 first on the agenda for the next weekly status meeting under Section 6.2 of the SOW.

8.2 We also ask that the steering committee convene under Section 6.4 of the SOW within the next five (5) days, at the request of our Project Manager. The purpose is to review the correction plan, the effect on the Milestone 4 schedule and the staffing of Brureil's team for the remainder of the project. Our Chief Executive Officer will attend.

8.3 Gleikas remains committed to the RentalOS implementation and to completing the project as planned. Milestones 1 and 2 were delivered and accepted, and the Inventory Management and Reservations and Quoting configuration delivered under Milestone 2 is working well in the Test Environment. Our objective is a dispatch and mobile configuration that our dispatchers and crews can rely on during the 2027 wedding season.

---

## 9. Other Matters

9.1 **Warranty.** Under Section 5.7 of the SOW, acceptance of a Milestone does not limit Brureil's warranties under Sections 8.2 and 8.3 of the Agreement. Nothing in this letter limits any right or remedy of Gleikas under those Sections or any other provision of the Agreement or the SOW.

9.2 **Repeated failure.** Gleikas notes Section 5.4 of the SOW, which applies if a Milestone is rejected for a third time on account of the same Nonconformity. We hope and expect that the re-delivered Milestone will make it unnecessary to consider that Section.

9.3 **Confidentiality.** This letter, the test log and the attached materials contain information about Gleikas's operations, customers, venues and event schedules. That information is Gleikas's Confidential Information under Section 11 of the Agreement.

9.4 **Communications.** Operational communications about the correction and re-delivery of Milestone 3 may be sent by email between the Project Managers in accordance with Section 13.1 of the SOW. Any new Delivery Notice for Milestone 3 should be sent to Ms. Voss, with a copy to Gleikas's notice address under Section 15.4 of the Agreement:

Gleikas Event Rentals, LLC
88 Terminal Road
Hauppauge, New York 11788
Attention: Chief Executive Officer
Email: notices@gleikasrentals.com

---

## 10. Contact

10.1 Please contact Ms. Voss at our Hauppauge office for any questions about the findings in this letter or to arrange access to the test log materials. Please contact me directly about the commercial matters in Sections 3 and 6.

10.2 We look forward to receiving Brureil's correction plan and to completing Milestone 3 promptly.

Very truly yours,

**GLEIKAS EVENT RENTALS, LLC**

By: ______________________________
Name: Dimitri Gleikas
Title: Chief Executive Officer
Date: September 29, 2026

cc: Tobias Hargreave, Project Manager, Brureil Software Corp. (by email)
Marisol Okonkwo-Teague, Chief Revenue Officer, Brureil Software Corp. (by email)
Renata Voss, Director of Operations and Project Manager, Gleikas Event Rentals, LLC
Controller, Gleikas Event Rentals, LLC (ap@gleikasrentals.com)

---

**Attachment A: Summary of Nonconformities**

| Ref. | Acceptance Criterion (SOW Section 3.3) | Nonconformity | Test Log Entries |
|---|---|---|---|
| 5.1(a) | Dispatch orders generated correctly | No pickup order for multi-day or off-date pickups | M3-031 to M3-067 |
| 5.1(b) | Dispatch orders generated correctly | Duplicate orders on modification of reservation | M3-072 to M3-090 |
| 5.1(c) | Dispatch orders generated correctly | Package components missing from load lists | M3-094 to M3-103 |
| 5.2(a) | Routes within Configuration Design Document parameters | Over-capacity loads not split | M3-110 to M3-118 |
| 5.2(b) | Routes within Configuration Design Document parameters | Linked orders separated in optimization | M3-121 to M3-126 |
| 5.2(c) | Routes within Configuration Design Document parameters | Minimum crew sizes not applied | M3-128 to M3-131 |
| 5.3(a) | Routes within Configuration Design Document parameters | Orders assigned outside delivery zones | M3-140 to M3-150 |
| 5.3(b) | Routes within Configuration Design Document parameters | Deliveries outside venue access windows | M3-151 to M3-157 |
| 5.3(c) | Routes within Configuration Design Document parameters | Optimization fails to complete for peak day | M3-158 to M3-159 |
| 5.4(a) | Mobile checklist function | Checklists do not match approved design | M3-170 to M3-176 |
| 5.4(b) | Mobile photo function | Application closes; photographs lost | M3-180 to M3-188 |
| 5.4(c) | Mobile signature function | Offline signatures not uploaded | M3-190 to M3-201 |
| 5.4(d) | Listed device models | Application will not install on one listed model | M3-205 |
| 5.5 | Status updates within sixty (60) seconds | Approximately 38% late or not received | M3-210 to M3-244 |