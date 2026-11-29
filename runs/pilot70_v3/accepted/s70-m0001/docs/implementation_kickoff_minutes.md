# IMPLEMENTATION KICKOFF MEETING: MINUTES

**Project:** Farein Platform Implementation for Fimov Event Rentals, LLC
**Order Form No.:** FSI-OF-2026-0417
**Meeting Date:** Thursday, March 12, 2026
**Time:** 9:30 a.m. to 1:15 p.m. Eastern Time
**Location:** Fimov Event Rentals, LLC, 2250 Holabird Industrial Parkway, Baltimore, Maryland 21222 (Main Conference Room), with video conference access
**Minutes prepared by:** Elise M. Garrow, Senior Project Manager, Farein Software, Inc.
**Circulated:** March 16, 2026
**Status:** Final, incorporating comments from Kevin A. Draper received March 15, 2026

---

## 1. ATTENDEES

**1.1 Fimov Event Rentals, LLC ("Fimov")**

| Name | Role | Attendance |
|---|---|---|
| Teresa M. Valcourt | Managing Member; Executive Sponsor | In person (opening session only) |
| Kevin A. Draper | Director of Operations; Fimov Project Lead | In person |
| Lena P. Hoskins | Controller | In person |
| Raj S. Menon | IT Manager | In person |
| Danielle K. Ortiz | Warehouse Manager, Baltimore | In person |
| Marcus J. Tillery | Dispatch Supervisor, Baltimore and Laurel | In person |
| Shauna R. Beckwith | Operations Lead, Wilmington | Video |
| Paul A. Navarro | Operations Lead, Richmond | Video |
| Christine L. Abara | Sales Manager | In person |

**1.2 Farein Software, Inc. ("Farein")**

| Name | Role | Attendance |
|---|---|---|
| Elise M. Garrow | Senior Project Manager; Farein Project Manager | In person |
| Tobias N. Reinholt | Solution Architect | In person |
| Jordan E. Whitcombe | Customer Success Manager | In person |
| Marisa Kettering | Enterprise Account Executive | In person (opening session only) |
| Hannah S. Lowery | Data Migration Specialist | Video |
| Nathaniel O. Pruitt | Director of Quality Engineering; Farein Quality Manager | Video (item 9 only) |

**1.3 Apologies.** None.

---

## 2. PURPOSE OF MEETING AND OPENING REMARKS

**2.1 Purpose.** The meeting was the project kickoff meeting required by Section 5.2 of the Order Form. It was held within ten (10) Business Days after the Order Form Date of March 2, 2026. Its purposes were to:

(a) introduce the project teams and confirm roles;
(b) review the scope of the Implementation Services described in Section 5 of the Order Form;
(c) agree the project plan, key dates and governance arrangements;
(d) identify the information, data and access that each Party needs from the other; and
(e) record initial risks, decisions and action items.

**2.2 Opening remarks.** Ms. Valcourt welcomed the Farein team. She explained that the move away from Fimov's legacy on-premises rental application and spreadsheets is the company's main operational project for 2026. She asked both teams to keep the June 1, 2026 target Go-Live Date in view while recognizing that Fimov's peak season begins on April 1. Ms. Kettering thanked Fimov for its business and confirmed that Ms. Garrow and Mr. Reinholt are the named project manager and solution architect for the implementation.

**2.3 Nature of minutes.** Ms. Garrow noted that the contract documents govern the project. These minutes record discussion, decisions on operational matters within the agreed scope, and action items. Any change to scope, timeline or Fees will be handled under the change request procedure in Section 5.9 of the Order Form.

---

## 3. ROLES AND PROJECT TEAM

**3.1 Project leads.** The Parties confirmed the following:

(a) Kevin A. Draper is Fimov's project lead under Section 5.8(a) of the Order Form. He has authority to make day-to-day decisions on the implementation.
(b) Elise M. Garrow is Farein's project manager. Her contact details are egarrow@fareinsoftware.com and (512) 555-0259.
(c) Tobias N. Reinholt is Farein's solution architect. He will own the solution design document.

**3.2 Subject-matter experts.** Fimov confirmed the following subject-matter experts for the purposes of Section 5.8(b) of the Order Form:

| Area | Fimov Contact |
|---|---|
| Warehouse operations and inventory | Danielle K. Ortiz |
| Dispatch, routing, crew and vehicles | Marcus J. Tillery |
| Sales, quoting and bookings | Christine L. Abara |
| Finance, invoicing and general ledger | Lena P. Hoskins |
| Identity provider, single sign-on and IT | Raj S. Menon |
| Wilmington location workflows | Shauna R. Beckwith |
| Richmond location workflows | Paul A. Navarro |

**3.3 Customer success manager.** Farein confirmed that Jordan E. Whitcombe was named as Fimov's customer success manager by email on March 6, 2026. Mr. Whitcombe will attend the weekly status meetings during the implementation. After hypercare, he will take over as Fimov's primary contact under Section 7.5 of the Service Level Schedule.

**3.4 Escalation during implementation.** As Section 5.11 of the Order Form provides, unresolved implementation issues may be escalated to Farein's Vice President, Customer Operations, Gregory T. Sandoval, and to Fimov's Chief Operating Officer. Mr. Draper noted that Ms. Valcourt currently holds the Chief Operating Officer function on an interim basis. Implementation escalations on the Fimov side should therefore go to her.

---

## 4. SCOPE CONFIRMATION

**4.1 Subscribed modules.** Mr. Reinholt walked through the four subscribed modules listed in Section 3.1 of the Order Form: Farein Inventory, Farein Booking, Farein Dispatch and Farein Invoicing. Fimov confirmed that the module list is complete for this implementation.

**4.2 Included features.** The Parties confirmed that the implementation will configure the included features in Section 3.2 of the Order Form. This covers the standard reporting library, the REST APIs, the mobile dispatch and driver applications, SAML 2.0 single sign-on, the standard accounting export connector, and Fimov-branded quote, booking confirmation and invoice templates.

**4.3 Optional modules.** Ms. Abara asked whether online self-service quoting could go live together with the core modules. Ms. Kettering confirmed that Farein Customer Portal is one of the optional products in Section 3.6 of the Order Form and is not in the current scope. She offered to provide pricing. Mr. Draper said Fimov would consider the Customer Portal and the Barcode & RFID Scanning module after go-live. Neither will be included in the solution design document. *(See action item A-14.)*

**4.4 Locations.** The four Initial Locations in Section 3.4 of the Order Form were confirmed: Baltimore, Laurel, Wilmington and Richmond. Mr. Draper mentioned that Fimov is evaluating a seasonal satellite yard but has made no decision. If it goes ahead, it would be added by notice under Section 3.4 of the Order Form and would not form part of the initial configuration.

**4.5 User entitlements.** Fimov confirmed that its initial user plan fits within the entitlements in Section 3.3 of the Order Form: 120 Full Users (including up to 6 Administrator Users), 60 Warehouse Users and 75 Driver Users. Ms. Hoskins will provide a draft user list by role and location. *(See action item A-06.)*

**4.6 Instances.** Farein confirmed that the production instance and the sandbox instance were provisioned on March 9, 2026. Administrator credentials for both instances were issued to Mr. Menon on March 10, 2026.

---

## 5. PROJECT PLAN AND KEY DATES

**5.1 Draft plan.** Ms. Garrow presented the draft project plan. After discussion, the Parties agreed the following working dates. The dates may be adjusted through the weekly governance process under Section 5.11 of the Order Form, provided the target Go-Live Date is not affected. Any change that affects the target Go-Live Date will be escalated under paragraph 3.4.

| Phase / Activity | Working Dates | Related Provision |
|---|---|---|
| Project kickoff | March 12, 2026 | Order Form §5.2 |
| Discovery workshops (all locations) | March 16 to March 27, 2026 | Order Form §5.2 |
| Delivery of solution design document | On or before April 10, 2026 | Order Form §5.2 |
| Fimov review of solution design document | Within 10 Business Days after delivery | Order Form §5.2 |
| Sandbox configuration | April 13 to May 1, 2026 | Order Form §5.3 |
| Trial migration to sandbox and reconciliation | Week of April 20, 2026 | Order Form §5.4 |
| Rehearsal migration and reconciliation | Week of May 4, 2026 | Order Form §5.4 |
| User acceptance testing | May 4 to May 22, 2026 (15 Business Days planned, within the 20 Business Day allowance) | Order Form §5.5 |
| Train-the-trainer sessions (Baltimore) | May 11 to May 14, 2026 | Order Form §5.10(a) |
| Remote end-user training sessions | May 18 to May 29, 2026 | Order Form §5.10(b) |
| Final migration to production and reconciliation | May 28 to May 31, 2026 | Order Form §5.4 |
| Target Go-Live Date | June 1, 2026 | Order Form §5.6 |
| Hypercare | 30 days after the Go-Live Date | Order Form §5.7 |

**5.2 Peak season.** Mr. Tillery noted that Fimov's booking and dispatch volumes rise sharply from April 1. He stressed that warehouse and dispatch staff will have limited availability on Fridays and weekends from April onward. The Parties agreed that discovery workshops and user acceptance testing sessions involving warehouse and dispatch staff will be scheduled from Monday to Thursday, before 2:00 p.m. Eastern Time where possible.

**5.3 Phased go-live.** Under Section 5.6 of the Order Form, the Parties may agree to phase go-live across the Initial Locations. Mr. Reinholt raised this option. Mr. Draper said Fimov's preference is a single cutover for all four locations on June 1, 2026. The main reason is that inventory is shared between the Baltimore and Laurel warehouses, which would make running two systems in parallel difficult. Ms. Beckwith said Wilmington could support an earlier pilot if that helped reduce risk. The Parties agreed to revisit the question once the trial migration is complete. The decision will be recorded in the go-live plan. *(See action item A-11.)*

**5.4 Milestones.** Ms. Garrow summarized the Implementation Fee milestones in Section 4.3 of the Order Form. Milestone M1 covers signature of the Order Form and completion of the project kickoff meeting. Ms. Hoskins confirmed that Fimov would send written confirmation of M1 after these minutes are circulated. *(See action item A-01.)* Farein will invoice M1 after receiving that confirmation, quoting the Implementation Fees purchase order number.

---

## 6. DISCOVERY AND SOLUTION DESIGN

**6.1 Workshop schedule.** Mr. Reinholt proposed the following discovery workshops. Each will be held in person at Baltimore unless noted, with video access for the Wilmington and Richmond teams:

(a) inventory: item categories, kits and packages, serialized and bulk items, bin structures, and damage and maintenance logging;
(b) booking: quote-to-booking workflow, deposits, contract capture, venue records and package pricing;
(c) dispatch: delivery zones, route planning, crew and vehicle records, delivery manifests and proof of delivery;
(d) invoicing: pricing rules, damage-waiver rules, tax settings, invoice templates and general ledger export;
(e) Wilmington site workflows (by video);
(f) Richmond site workflows (by video); and
(g) users, roles, permissions and single sign-on.

**6.2 Solution design document contents.** Mr. Reinholt confirmed that the solution design document will cover the matters listed in Section 5.2(a) to (e) of the Order Form. Farein will provide a table of contents in advance so that Fimov reviewers can plan their time. *(See action item A-08.)*

**6.3 Pricing rules.** Ms. Abara explained that Fimov uses tiered pricing for multi-day events and minimum order values that vary by delivery zone. It also has a separate rate card for repeat corporate accounts. Mr. Reinholt confirmed that the standard pricing rules engine can support these structures. He will confirm the treatment of zone-based minimum order values during the booking workshop.

**6.4 Tax settings.** Ms. Hoskins noted that Fimov collects sales tax in Maryland, Delaware and Virginia. Delaware has no general sales tax, but Fimov charges certain fees there. Rental and delivery charges are treated differently in each state. Farein will reflect this in the tax configuration section of the solution design document. Ms. Hoskins will provide Fimov's current tax matrix. *(See action item A-05.)*

**6.5 Report templates.** Fimov will identify up to twenty-five (25) custom report templates and fifteen (15) branded document templates for configuration under Section 5.3 of the Order Form. Mr. Draper said that utilization reporting by warehouse, damage-waiver revenue and crew hours per event are Fimov's highest priorities.

---

## 7. DATA MIGRATION

**7.1 Legacy sources.** Ms. Lowery reviewed the legacy data sources. They are:

(a) Fimov's on-premises rental application, which holds inventory, customers, bookings and invoices;
(b) a set of spreadsheets that hold the Richmond inventory, the crew roster and the damage-waiver schedule; and
(c) a separate spreadsheet used by the Wilmington location for venue records.

**7.2 Migration scope.** The Parties confirmed the scope in Section 5.4 of the Order Form. This covers inventory and asset records, customer and venue accounts, open and future bookings, booking and invoice history for the thirty-six (36) months before the Order Form Date, and pricing tables, package definitions and damage-waiver schedules. Booking and invoice history will therefore start on March 2, 2023.

**7.3 Extract formats.** Ms. Lowery asked for CSV extracts with a field dictionary for each table. Mr. Menon confirmed that the legacy application can export CSV files. He noted that some historical invoices have line items stored in a free-text memo field. Ms. Lowery will review sample extracts and propose a mapping approach for the memo field. *(See action items A-03 and A-04.)*

**7.4 Data quality.** Ms. Ortiz warned that duplicate item records exist in the Baltimore and Laurel catalogs, particularly for tables, chairs and linens. Under Section 5.8(d) of the Order Form, Fimov will cleanse records that Farein identifies as unable to be migrated as provided. Ms. Lowery will run a duplicate detection report on the sample extracts to show the scale of the cleansing needed before the trial migration.

**7.5 Reconciliation.** Ms. Lowery explained the reconciliation approach. After each of the trial, rehearsal and final loads, Farein will reconcile:

(a) record counts by entity and location;
(b) total inventory quantities by item category;
(c) the total value of open bookings;
(d) total invoiced amounts by year; and
(e) open accounts receivable balances.

Ms. Hoskins asked that the open accounts receivable balance at the final load be reconciled to Fimov's general ledger as of the cutover date. Farein agreed to include this in the reconciliation report.

**7.6 Handling of extracts.** Mr. Menon asked how legacy extracts should be transferred. Farein confirmed that extracts will be uploaded to an encrypted transfer folder on Farein's support portal and will not be sent by email. Farein will delete the extract files from the transfer folder within thirty (30) days after the final migration reconciliation report has been accepted.

---

## 8. INTEGRATIONS AND SECURITY

**8.1 General ledger connector.** Ms. Hoskins confirmed Fimov's general ledger system and chart of accounts structure. Mr. Reinholt will cover the export mapping of invoice, payment and damage-waiver line items in the integration design section of the solution design document. Ms. Hoskins asked for a test export from the sandbox before user acceptance testing starts. Farein agreed.

**8.2 Single sign-on.** Mr. Menon confirmed that Fimov's identity provider supports SAML 2.0. Under Section 5.8(e) of the Order Form, Fimov will configure the identity provider in line with Farein's instructions. Farein will send the configuration guide and metadata by March 20, 2026. *(See action item A-09.)* Driver Users will sign in to the mobile application with Platform credentials, because not all drivers have accounts with Fimov's identity provider. Mr. Menon will confirm whether this approach is acceptable under Fimov's IT policy.

**8.3 Payment processing.** Ms. Hoskins confirmed that card payments will continue to be processed by Fimov's payment processor outside the Platform. Only payment status will be recorded in the Platform.

**8.4 Security deliverables.** Mr. Menon noted that Section 7.1 of the Order Form requires Farein to deliver its most recent SOC 2 Type II report, a summary of its most recent penetration test and its business continuity and disaster recovery plan summary within thirty (30) days after the Order Form Date. Mr. Whitcombe said the SOC 2 Type II report and the penetration test summary had been posted to the support portal on March 11, 2026. The business continuity and disaster recovery plan summary will be posted by March 20, 2026. *(See action item A-10.)*

**8.5 Insurance certificates.** Ms. Hoskins confirmed that Fimov received the certificates of insurance required by Section 7.2 of the Order Form on March 2, 2026.

---

## 9. QUALITY, TESTING AND RELEASES

**9.1 Quality Managers.** Mr. Pruitt joined for this item. Under Section 10.1 of the Quality Agreement, he is Farein's Quality Manager. Mr. Draper said Fimov expects to appoint Raj S. Menon as its Quality Manager and will confirm this in writing. Each Party must give notice of its Quality Manager within ten (10) Business Days after the date of the Quality Agreement, which falls on March 16, 2026. *(See action item A-12.)*

**9.2 User acceptance testing.** Mr. Pruitt explained that Farein will provide test scripts for the principal workflows described in the solution design document. Defects found during user acceptance testing will be classified and handled under Section 6 of the Quality Agreement, including the pre-production defect targets in Section 6.3. Fimov intends to add its own test cases for multi-location inventory transfers and damage-waiver invoicing. Mr. Pruitt confirmed that user acceptance testing is successfully completed when all agreed test scripts have been executed and no open defects of Severity 1 or Severity 2 remain, as Section 5.5 of the Order Form provides.

**9.3 Releases during implementation.** Mr. Draper asked whether any Major Release is planned before go-live. Mr. Pruitt said that the current release calendar shows only Minor Releases on the usual two-week cadence until after June 2026. Farein will post the rolling release calendar under Section 4.2 of the Quality Agreement to the support portal. *(See action item A-13.)*

**9.4 Sandbox refreshes.** The Parties noted that during the implementation the sandbox will be populated by the trial and rehearsal migrations rather than by refreshes from production. Scheduled quarterly refreshes under Section 2.6 of the Order Form will begin after the Go-Live Date.

---

## 10. TRAINING

**10.1 Train-the-trainer.** Fimov will nominate up to twelve (12) super-users for the four (4) days of on-site train-the-trainer sessions in Baltimore under Section 5.10(a) of the Order Form. Mr. Draper said the super-users will include at least two (2) staff from each Initial Location. The Wilmington and Richmond super-users will travel to Baltimore for these sessions.

**10.2 End-user sessions.** The eight (8) remote training sessions under Section 5.10(b) of the Order Form will be split as follows:

(a) three (3) sessions for Full Users, covering sales, booking and invoicing;
(b) three (3) sessions for Warehouse Users; and
(c) two (2) sessions for Driver Users, held at 6:00 a.m. Eastern Time to fit drivers' shift patterns.

**10.3 Training library.** Mr. Whitcombe confirmed that all Authorized Users will have access to the online training library once their accounts are created.

---

## 11. GOVERNANCE AND COMMUNICATIONS

**11.1 Weekly status meetings.** Under Section 5.11 of the Order Form, the project leads will meet every Tuesday at 10:00 a.m. Eastern Time by video conference, starting March 17, 2026. Ms. Garrow will circulate the written status report by close of business each Monday. The report will cover progress against plan, risks and issues, open decisions and upcoming milestones.

**11.2 Steering check-ins.** The Parties agreed to a monthly thirty-minute steering check-in with Ms. Valcourt and Mr. Sandoval during the implementation. The check-ins will be scheduled by Ms. Garrow.

**11.3 Project workspace.** Farein will set up a shared project folder on its support portal for project documents, including the project plan, the RAID log, workshop outputs, the solution design document, migration reconciliation reports and test results.

**11.4 Change requests.** Ms. Garrow restated the change request procedure in Section 5.9 of the Order Form. Either Party may submit a written change request. Farein will respond within five (5) Business Days with an estimate of the effect on timeline and Fees. No change takes effect until both project leads have agreed it in writing. A change that would increase Fees by more than $10,000 also needs approval from an authorized signatory of each Party. No change requests were raised at the meeting.

**11.5 On-site visits and expenses.** Ms. Garrow estimated four (4) on-site visits: this kickoff; the discovery workshops; the train-the-trainer sessions; and go-live support. Ms. Hoskins reminded Farein that expenses must be pre-approved and must follow Fimov's travel and expense policy, which she sent to Farein on March 4, 2026. Total expenses must not exceed $9,000 without Fimov's prior written approval.

---

## 12. RISKS AND ISSUES

The following initial risks were recorded in the RAID log:

| Ref. | Risk | Owner | Mitigation |
|---|---|---|---|
| R-01 | Staff availability reduced during peak season from April 1 | K. Draper | Schedule workshops and UAT Monday to Thursday mornings; confirm attendees one week in advance |
| R-02 | Duplicate item records in Baltimore and Laurel catalogs | D. Ortiz | Duplicate detection report; cleansing before trial migration |
| R-03 | Free-text invoice line items in legacy memo field | H. Lowery | Review sample extracts; agree mapping approach in solution design document |
| R-04 | Shared inventory between Baltimore and Laurel complicates phased go-live | T. Reinholt | Decide cutover approach after trial migration |
| R-05 | Driver sign-in approach may need IT policy confirmation | R. Menon | Confirm by March 20, 2026 |
| R-06 | Single cutover at start of June coincides with wedding and graduation season | M. Tillery | Go-live plan to include rollback plan and extended hypercare coverage on the first two weekends |

---

## 13. DECISIONS

The following decisions were made at the meeting:

**D-01.** The working project plan in paragraph 5.1 is adopted, subject to adjustment through the weekly governance process.

**D-02.** Discovery workshops and UAT sessions involving warehouse and dispatch staff will be held Monday to Thursday, before 2:00 p.m. Eastern Time where possible.

**D-03.** Optional modules will not be included in the solution design document.

**D-04.** Legacy extracts will be transferred only through the encrypted transfer folder on Farein's support portal.

**D-05.** The final migration reconciliation report will include reconciliation of open accounts receivable to Fimov's general ledger as of the cutover date.

**D-06.** The weekly status meeting will be held on Tuesdays at 10:00 a.m. Eastern Time, starting March 17, 2026.

---

## 14. ACTION ITEMS

| No. | Action | Owner | Due Date |
|---|---|---|---|
| A-01 | Send written confirmation of Milestone M1 under Section 4.3 of the Order Form | L. Hoskins | March 18, 2026 |
| A-02 | Circulate the final project plan and RAID log to the project folder | E. Garrow | March 17, 2026 |
| A-03 | Provide sample CSV extracts and field dictionary from the legacy application | R. Menon | March 20, 2026 |
| A-04 | Review sample extracts; propose mapping for memo-field invoice lines; run duplicate detection report | H. Lowery | March 27, 2026 |
| A-05 | Provide Fimov's current sales tax matrix for Maryland, Delaware and Virginia | L. Hoskins | March 20, 2026 |
| A-06 | Provide draft user list by role and location | L. Hoskins / K. Draper | March 27, 2026 |
| A-07 | Send discovery workshop invitations and agendas | E. Garrow | March 13, 2026 |
| A-08 | Circulate table of contents for the solution design document | T. Reinholt | March 20, 2026 |
| A-09 | Send SAML 2.0 configuration guide and metadata | T. Reinholt | March 20, 2026 |
| A-10 | Post business continuity and disaster recovery plan summary to the support portal | J. Whitcombe | March 20, 2026 |
| A-11 | Present recommendation on single or phased cutover | T. Reinholt | Week of April 27, 2026 |
| A-12 | Give written notice of Fimov's Quality Manager under Section 10.1 of the Quality Agreement | K. Draper | March 16, 2026 |
| A-13 | Post the rolling release calendar to the support portal | N. Pruitt | March 20, 2026 |
| A-14 | Provide pricing for Farein Customer Portal and Farein Barcode & RFID Scanning | M. Kettering | March 27, 2026 |
| A-15 | Nominate up to twelve (12) super-users for train-the-trainer sessions | K. Draper | April 17, 2026 |
| A-16 | Confirm driver sign-in approach against Fimov IT policy | R. Menon | March 20, 2026 |

---

## 15. NEXT MEETING

The first weekly status meeting will be held on Tuesday, March 17, 2026, at 10:00 a.m. Eastern Time by video conference. Ms. Garrow will circulate the status report by close of business on Monday, March 16, 2026.

---

## 16. APPROVAL OF MINUTES

These minutes were circulated in draft to the attendees on March 13, 2026. Mr. Draper's comments of March 15, 2026 have been incorporated. They concerned the Chief Operating Officer escalation contact in paragraph 3.4 and the addition of risk R-06. These minutes are a record of the meeting only. They do not amend the Software License Agreement dated March 2, 2026, the Order Form, the Service Level Schedule, the Quality Agreement or the Data Processing Addendum.

**Prepared by:**
Elise M. Garrow, Senior Project Manager, Farein Software, Inc.

**Reviewed by:**
Kevin A. Draper, Director of Operations, Fimov Event Rentals, LLC

**Distribution:** All attendees listed in Section 1; Gregory T. Sandoval, Vice President, Customer Operations, Farein Software, Inc.