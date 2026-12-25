# STATEMENT OF WORK NO. 1 – IMPLEMENTATION SERVICES

**Stelox StayDesk Implementation for the Licensed Properties**

| | |
|---|---|
| **SOW Number** | SSI-DHG-SOW-0001 |
| **SOW Date** | March 3, 2025 (the "**SOW Effective Date**") |
| **Licensor** | Stelox Systems, Inc., a Delaware corporation, 400 Congress Avenue, Suite 1900, Austin, Texas 78701 |
| **Customer** | Danar Hospitality Group, LLC, a Delaware limited liability company, 1650 Market Street, Suite 2400, Philadelphia, Pennsylvania 19103 |
| **Governing Agreement** | Software License Agreement between Licensor and Customer dated as of March 3, 2025 (the "**Agreement**") |
| **Related Order Form** | Order Form No. 1 (Order Form Number SSI-DHG-0001) (the "**Order Form**") |
| **Customer Account Number** | DHG-25-0314 |

## 1. STATEMENT OF WORK AND AGREEMENT

**1.1 Incorporation.** This Statement of Work No. 1 (this "**SOW**", also referred to in the Order Form as the "**Implementation SOW**") is an SOW under, and is governed by and incorporates, the Agreement. Capitalized terms used but not defined in this SOW have the meanings given in the Agreement or, if not defined there, in the Order Form.

**1.2 Purpose.** This SOW describes the Professional Services that Licensor will perform to implement the Software at each of the Licensed Properties listed in Schedule A to the Order Form. It sets out the scope of the services, the deliverables, the project timeline and go-live dates, each party's responsibilities, the acceptance process and the Fees for the services.

**1.3 Relationship to the Order Form.** The subscription to the Software, the Annual Subscription Fee, the Availability Commitment and support are governed by the Order Form and the Agreement and are not ordered under this SOW. The go-live dates set out in Section 5 are the go-live dates referred to in Section 2.4 of the Order Form.

## 2. DEFINITIONS

In this SOW:

"**Acceptance**" means acceptance of a Property Go-Live by Customer under Section 7.

"**Acceptance Criteria**" means the criteria for each Property Go-Live set out in Section 7.2.

"**Go-Live Date**" means, for each Licensed Property, the date on which the production instance of the Software is first used at that Licensed Property for live front-desk operations, replacing the Legacy System at that Licensed Property.

"**Hypercare Period**" means, for each Licensed Property, the period of fourteen (14) days beginning on its Go-Live Date.

"**Legacy Systems**" means the on-premises and legacy hosted property management systems and related databases used at the Licensed Properties on the SOW Effective Date, as identified in the Discovery Report.

"**Discovery Report**" means the deliverable described in Section 3.2(c).

"**Milestone**" means each milestone listed in Section 9.2.

"**Project**" means the implementation of the Software at the Licensed Properties under this SOW.

"**Property Go-Live**" means the cutover of a Licensed Property from its Legacy System to the production instance of the Software on its Go-Live Date.

"**Scheduled Go-Live Date**" means, for each Licensed Property, the date set out for it in Section 5.2, as that date may be changed in accordance with Section 10.

"**Wave**" means each group of Licensed Properties scheduled to go live in the same period, as set out in Section 5.2.

## 3. SCOPE OF SERVICES

**3.1 Overview.** Licensor shall implement the Software, including each module listed in Schedule B to the Order Form, at each of the 14 Licensed Properties, using a phased approach in which a pilot property goes live first, followed by regional Waves. Licensor shall perform the Professional Services in accordance with the Agreement, this SOW and the Documentation.

**3.2 Phase 1 – Project Initiation and Discovery.** Licensor shall:

(a) hold a project kick-off meeting with Customer's project sponsor, project manager and other Customer personnel designated by Customer within ten (10) Business Days after the SOW Effective Date;

(b) conduct discovery workshops (remotely and, for the pilot property, on site) to document each Licensed Property's room types, rate structures, packages, taxes and fees, market and source codes, group and event processes, housekeeping workflows, night audit procedures, reporting requirements and Third-Party Integrations;

(c) deliver a written discovery report summarizing the configuration decisions for the Software, the Legacy Systems and data sources at each Licensed Property, the Third-Party Integrations to be connected and the risks identified (the "**Discovery Report**"); and

(d) deliver a detailed project plan consistent with Section 5, identifying tasks, owners and dependencies for each Wave (the "**Project Plan**").

**3.3 Phase 2 – Configuration.** Licensor shall:

(a) configure the Software for each Licensed Property in accordance with the Discovery Report, including property profiles, room types and room inventory, rate plans, packages, tax and fee rules, market and source codes, user roles and permissions, housekeeping sections, group and event settings, folio and invoice templates, guest-facing confirmation templates and standard reports;

(b) configure multi-property dashboards and scheduled report delivery in StayDesk Reporting & Analytics for Customer's corporate office;

(c) configure single sign-on for Authorized Users using Customer's identity provider, subject to Customer providing the information described in Section 6.2(f); and

(d) perform configuration first in the non-production instance made available under Section 2.3 of the Order Form, and promote approved configurations to the production instance before each Property Go-Live.

**3.4 Phase 3 – Integrations.** Licensor shall connect and test the Software with the Third-Party Integrations identified in the Discovery Report for which Licensor offers a standard integration, including Customer's designated payment processor through the StayDesk Payments Gateway, and Customer's door-lock systems, point-of-sale systems and distribution channels. Licensor's responsibility under this Section 3.4 is limited to configuring and testing Licensor's side of each standard integration. Customer is responsible for engaging the providers of its Third-Party Integrations to perform any work on their side, in accordance with Section 3.6 of the Agreement.

**3.5 Phase 4 – Data Migration.** Licensor shall:

(a) migrate the following data from the Legacy Systems to the Software for each Licensed Property: (i) guest profiles; (ii) future reservations, including deposits and special requests; (iii) group blocks and rooming lists; (iv) corporate and travel agent accounts; and (v) historical stay records for the thirty-six (36) months preceding the applicable Go-Live Date;

(b) prepare a data mapping document for each Wave and obtain Customer's written approval of it before performing any trial load;

(c) perform at least one (1) trial migration into the non-production instance for each Licensed Property and provide reconciliation reports comparing record counts and key totals (including future room nights, deposits held and group block inventory) between the Legacy System and the Software;

(d) correct migration errors identified in trial loads and repeat trial loads as reasonably necessary to meet the Acceptance Criteria; and

(e) perform the final migration into the production instance during the cutover window for each Licensed Property.

**3.6 Phase 5 – Testing.** Licensor shall prepare test scripts covering reservations, check-in and check-out, room moves, folio posting and payments, group blocks, housekeeping status updates, night audit and standard reports, and shall support Customer in conducting user acceptance testing in the non-production instance for each Wave. Licensor shall correct defects identified in testing in accordance with their severity before the applicable Scheduled Go-Live Date.

**3.7 Phase 6 – Training.** Licensor shall deliver the training described in Section 4.

**3.8 Phase 7 – Cutover and Go-Live Support.** For each Licensed Property, Licensor shall:

(a) deliver a cutover plan at least ten (10) Business Days before the Scheduled Go-Live Date, setting out the cutover window, the freeze period for the Legacy System, final migration steps, rollback criteria and responsibilities;

(b) provide at least one (1) Licensor implementation consultant on site at the Licensed Property for the Go-Live Date and the following two (2) days, including attendance at the first night audit; and

(c) provide remote hypercare support during the Hypercare Period, with a daily check-in call with the property's general manager or designee, and priority handling of all support requests from that Licensed Property.

**3.9 Phase 8 – Project Close.** Within twenty (20) Business Days after the end of the Hypercare Period for the last Licensed Property in Wave 4, Licensor shall deliver a project close report summarizing the Property Go-Lives, outstanding items (if any) and the transition of Customer's account to Licensor's customer success and support teams under the Order Form.

**3.10 Out of Scope.** The following are not included in the Professional Services under this SOW, and may be added only by a change order under Section 10: (a) custom development of the Software or of non-standard integrations; (b) migration of data other than the data listed in Section 3.5(a), or of historical stay records older than thirty-six (36) months; (c) implementation at any hotel that is not a Licensed Property; (d) hardware procurement, network installation or cabling at the Licensed Properties; (e) work performed by or on the systems of the providers of Third-Party Integrations; and (f) training beyond that described in Section 4.

## 4. TRAINING

**4.1 Train-the-Trainer.** Licensor shall deliver train-the-trainer sessions for up to three (3) Customer-designated trainers per Licensed Property, covering all modules licensed under the Order Form. Sessions for each Wave shall be completed no later than fifteen (15) Business Days before the first Scheduled Go-Live Date in that Wave.

**4.2 Role-Based Sessions.** Licensor shall deliver role-based training sessions (front desk, reservations, housekeeping, sales and events, accounting and night audit, and property management) for each Wave. Sessions may be delivered remotely by live video, except that sessions for the pilot property shall be delivered on site.

**4.3 Corporate Office Training.** Licensor shall deliver up to four (4) remote sessions for Customer's corporate office users on multi-property reporting and dashboards, user administration and the StayDesk Mobile Manager application.

**4.4 Materials.** Licensor shall provide training guides and quick-reference cards for each role, in electronic form, which Customer may reproduce for internal use by Authorized Users. Customer's ongoing access to Licensor's online training library is provided under Section 9.2 of the Order Form.

## 5. PROJECT TIMELINE AND GO-LIVE SCHEDULE

**5.1 Approach.** The Project shall proceed in a pilot followed by four regional Waves. Licensor has scheduled the Waves so that no Licensed Property goes live during its peak season as identified by Customer during discovery, and so that go-live at all Licensed Properties is completed within approximately six (6) months after the Subscription Start Date.

**5.2 Scheduled Go-Live Dates.**

| Wave | Licensed Property (Schedule A No.) | Scheduled Go-Live Date |
|---|---|---|
| Pilot | The Rittenhouse Lantern (1) | May 6, 2025 |
| Wave 1 | Old City Foundry Hotel (2) | June 3, 2025 |
| Wave 1 | The Fishtown Mill (3) | June 5, 2025 |
| Wave 1 | Hotel Brandywine Commons (4) | June 10, 2025 |
| Wave 2 | Hotel Dupont Row (7) | July 8, 2025 |
| Wave 2 | The Federal Hill Ropewalk (6) | July 10, 2025 |
| Wave 2 | The Marlowe Annapolis (5) | July 15, 2025 |
| Wave 3 | The Cobble Hill Ledger (8) | August 5, 2025 |
| Wave 3 | The Fort Point Warehouse (13) | August 7, 2025 |
| Wave 3 | The Hudson Tannery (9) | August 12, 2025 |
| Wave 4 | The Lambertville Canal House (10) | September 16, 2025 |
| Wave 4 | Hotel Cape May Saltworks (11) | September 18, 2025 |
| Wave 4 | The Newport Chandlery (12) | September 23, 2025 |
| Wave 4 | The Portland Wharf Inn (14) | September 25, 2025 |

**5.3 Key Project Dates.**

| Activity | Target Date |
|---|---|
| Project kick-off | March 14, 2025 |
| Delivery of Discovery Report and Project Plan | April 4, 2025 |
| Pilot configuration complete in non-production instance | April 11, 2025 |
| Pilot trial migration and reconciliation report | April 18, 2025 |
| Pilot user acceptance testing | April 21 – April 30, 2025 |
| Pilot go/no-go decision | May 2, 2025 |
| Pilot Go-Live | May 6, 2025 |
| Wave 4 Hypercare Period ends | October 9, 2025 |
| Project close report | November 6, 2025 |

**5.4 Go/No-Go Decision.** At least two (2) Business Days before each Scheduled Go-Live Date, the parties' project managers shall hold a go/no-go meeting to confirm that the Acceptance Criteria in Sections 7.2(a) and 7.2(b) have been met in the non-production instance and that the cutover plan is ready. If the parties decide not to proceed, they shall agree a revised Scheduled Go-Live Date in accordance with Section 10.

**5.5 Effect of Delay.** A change to a Scheduled Go-Live Date does not change the Subscription Start Date, the Initial Term or the Fees under the Order Form, except as provided in Section 2.4 of the Order Form for delays caused by Licensor.

## 6. RESPONSIBILITIES OF THE PARTIES

**6.1 Licensor Responsibilities.** In addition to the activities described in Sections 3 and 4, Licensor shall:

(a) assign the personnel described in Section 8.1;

(b) maintain and update the Project Plan and a risks, actions, issues and decisions log, and make both available to Customer through a shared project workspace;

(c) deliver a written weekly status report to Customer's project manager, identifying progress against the Project Plan, upcoming activities, open risks and issues, and any Customer dependency that is at risk; and

(d) promptly notify Customer's project manager in writing if Licensor becomes aware of any circumstance that is reasonably likely to delay a Scheduled Go-Live Date.

**6.2 Customer Responsibilities.** Customer shall:

(a) assign a project sponsor and a project manager under Section 8.2, and make appropriate property-level personnel available for discovery, testing and training;

(b) provide Licensor with access to the Legacy Systems, or extracts of the data described in Section 3.5(a) in a format reasonably agreed by the parties, within ten (10) Business Days after approval of the applicable data mapping document;

(c) review and approve or provide comments on the Discovery Report, each data mapping document, each cutover plan and each reconciliation report within five (5) Business Days after receipt;

(d) conduct user acceptance testing for each Wave in accordance with the test scripts and within the periods in the Project Plan;

(e) engage and coordinate the providers of its Third-Party Integrations and Legacy Systems, and ensure they perform any work required on their side within the periods in the Project Plan;

(f) provide the configuration information for Customer's identity provider required for single sign-on;

(g) ensure that the network, workstations, printers, card terminals and other equipment at each Licensed Property meet the minimum requirements in the Documentation at least ten (10) Business Days before its Scheduled Go-Live Date;

(h) provide Licensor's on-site personnel with reasonable access to the Licensed Properties, workspace and internet access during on-site activities, subject to Customer's reasonable site and safety policies; and

(i) maintain access to the Legacy System at each Licensed Property after its Go-Live Date for such period as Customer determines for reconciliation, audit and archival purposes.

**6.3 Customer Dependencies.** Licensor's performance of the Professional Services depends on Customer's timely performance of its responsibilities under Section 6.2. If Customer fails to perform a responsibility and that failure delays Licensor's performance, Licensor shall promptly notify Customer in writing, the affected dates shall be extended to the extent of the delay, and Licensor shall use commercially reasonable efforts to mitigate the effect of the delay. Any change to the Fees resulting from that delay shall be made only through a change order under Section 10.

## 7. ACCEPTANCE

**7.1 Property Go-Live Acceptance.** Each Property Go-Live is subject to Acceptance by Customer in accordance with this Section 7.

**7.2 Acceptance Criteria.** A Property Go-Live meets the Acceptance Criteria when:

(a) the final data migration for the Licensed Property has been reconciled to Customer's reasonable satisfaction, with (i) record counts for guest profiles, future reservations and group blocks matching the Legacy System extract, or with any variance explained and approved by Customer, and (ii) future room nights, deposits held and group block inventory matching the Legacy System totals;

(b) all user acceptance test scripts for the Licensed Property have been executed with no open Severity 1 or Severity 2 defects;

(c) the Licensed Property has completed a test night audit in the Software, and the first live night audit after the Go-Live Date, without errors that prevent the close of the business day; and

(d) the Third-Party Integrations identified in the Discovery Report for that Licensed Property are operating in production.

**7.3 Acceptance Process.** Within three (3) Business Days after the end of the Hypercare Period for a Licensed Property, Licensor shall deliver to Customer's project manager a written acceptance request confirming that the Acceptance Criteria have been met, with supporting reconciliation reports and test results. Within five (5) Business Days after receipt, Customer shall either (a) confirm Acceptance in writing, or (b) notify Licensor in writing of each Acceptance Criterion that has not been met, describing the failure in reasonable detail.

**7.4 Correction.** If Customer notifies Licensor of a failure under Section 7.3(b), Licensor shall correct the failure at no additional charge and resubmit the acceptance request, and the process in Section 7.3 shall be repeated.

**7.5 Deemed Acceptance.** If Customer does not respond to an acceptance request within the period in Section 7.3, Licensor shall send a reminder notice to Customer's project manager and project sponsor. If Customer does not respond within three (3) Business Days after that reminder, the Property Go-Live is deemed accepted. Use of the Software for live operations at a Licensed Property does not by itself constitute Acceptance.

**7.6 Warranty.** Acceptance does not limit Licensor's warranty in Section 9.2(c) of the Agreement or Customer's remedies under Section 9.3 of the Agreement for Professional Services that do not conform to that warranty.

## 8. PERSONNEL AND GOVERNANCE

**8.1 Licensor Personnel.** Licensor shall assign the following named or designated personnel to the Project:

| Role | Responsibilities |
|---|---|
| Implementation Project Manager (named) | Overall delivery, Project Plan, status reporting, risk and issue management, coordination of Licensor resources |
| Solution Architect | Configuration design, Discovery Report, integration design |
| Data Migration Lead | Data mapping, trial and final migrations, reconciliation reports |
| Implementation Consultants (at least two) | Configuration, testing support, training delivery, on-site go-live support |
| Integration Engineer | Standard integration configuration and testing |
| Customer Success Manager (named) | Participation in steering meetings; transition to ongoing service under the Order Form |

**8.2 Customer Personnel.** Customer shall assign a project sponsor (its Chief Operating Officer or a designee) and a full-time project manager, and shall designate a property lead at each Licensed Property.

**8.3 Replacement.** Licensor shall assign appropriately qualified personnel, consistent with Section 9.2(c) of the Agreement. Licensor shall not replace its named Implementation Project Manager without at least ten (10) Business Days' prior written notice to Customer, except for reasons outside Licensor's reasonable control, such as illness or termination of employment. Licensor shall replace any of its personnel assigned to the Project on Customer's reasonable written request based on unsatisfactory performance or conduct. Licensor shall ensure an orderly handover at no additional charge to Customer.

**8.4 Status Meetings.** The parties' project managers shall meet weekly (by video conference unless otherwise agreed) throughout the Project.

**8.5 Steering Committee.** A steering committee comprising Customer's project sponsor, Licensor's Implementation Project Manager, Licensor's Customer Success Manager and a senior Licensor delivery executive shall meet monthly, and before each Wave, to review progress, risks and any proposed change orders. Matters the steering committee cannot resolve may be referred by either party to the dispute resolution process in Section 17.4 of the Agreement.

**8.6 Non-Solicitation.** Section 16.5 of the Agreement applies to personnel of each party materially involved in the performance of this SOW.

**8.7 Site Conduct.** Licensor personnel at the Licensed Properties shall comply with Customer's reasonable site policies, including policies on guest privacy, safety and access to back-of-house areas, as communicated to Licensor in advance.

## 9. FEES AND PAYMENT

**9.1 Fixed Fee.** The Fees for the Professional Services under this SOW are a fixed fee of **$186,400** (the "**Implementation Fee**"), allocated by phase as follows:

| Phase | Amount (USD) |
|---|---|
| Project Initiation and Discovery | $18,600 |
| Configuration and Integrations | $46,600 |
| Data Migration | $41,000 |
| Testing and Training | $37,300 |
| Cutover, Go-Live Support and Hypercare | $33,500 |
| Project Close | $9,400 |
| **Total Implementation Fee** | **$186,400** |

**9.2 Milestone Invoicing.** For purposes of Section 5.2 of the Agreement, Licensor shall invoice the Implementation Fee on achievement of the following Milestones, rather than monthly in arrears:

| Milestone | Percentage of Implementation Fee | Amount (USD) |
|---|---|---|
| M1 – Customer approval of Discovery Report and Project Plan | 10% | $18,640 |
| M2 – Acceptance of pilot Property Go-Live | 20% | $37,280 |
| M3 – Acceptance of all Wave 1 Property Go-Lives | 15% | $27,960 |
| M4 – Acceptance of all Wave 2 Property Go-Lives | 15% | $27,960 |
| M5 – Acceptance of all Wave 3 Property Go-Lives | 15% | $27,960 |
| M6 – Acceptance of all Wave 4 Property Go-Lives | 15% | $27,960 |
| M7 – Delivery of project close report | 10% | $18,640 |
| **Total** | **100%** | **$186,400** |

**9.3 Payment.** Customer shall pay each undisputed invoice under this SOW in accordance with Section 5.2 of the Agreement. Section 5.3 of the Agreement applies to any amount Customer disputes in good faith. Each invoice shall reference this SOW Number and the Milestone achieved.

**9.4 Expenses.** Customer shall reimburse Licensor's travel and out-of-pocket expenses for on-site Professional Services in accordance with Section 5.6 of the Agreement. Licensor estimates that those expenses will not exceed $38,000 for the Project. Licensor shall not incur expenses in excess of that estimate without Customer's prior written approval. Licensor shall invoice approved expenses monthly in arrears, with receipts.

**9.5 Taxes.** Taxes on the Fees under this SOW shall be determined in accordance with Section 5.5 of the Agreement.

**9.6 Fixed-Fee Basis.** The Implementation Fee is not subject to increase for additional effort required by Licensor to perform the Professional Services described in Section 3, including additional trial migrations under Section 3.5(d) and corrections under Section 7.4. The Implementation Fee may be adjusted only through a change order under Section 10.

## 10. CHANGE CONTROL

**10.1 Change Requests.** Either party may request a change to the scope, Scheduled Go-Live Dates, Milestones or Fees under this SOW by written change request to the other party's project manager, in accordance with Section 2.3 of the Agreement.

**10.2 Impact Assessment.** Within five (5) Business Days after submitting or receiving a change request, Licensor shall provide a written impact assessment describing the effect of the requested change on the scope, the Project Plan, the Scheduled Go-Live Dates and the Fees. Unless the parties agree otherwise, Licensor shall price additional work on a fixed-fee basis or at the rates in Section 10.4.

**10.3 Change Orders.** No change shall be effective unless set out in a written change order signed by authorized representatives of both parties. Until a change order is signed, each party shall continue to perform this SOW without the requested change.

**10.4 Rates for Additional Work.** Any additional work agreed in a change order on a time-and-materials basis shall be charged at the following hourly rates, which apply until March 31, 2026:

| Role | Hourly Rate (USD) |
|---|---|
| Implementation Project Manager | $225 |
| Solution Architect | $250 |
| Data Migration Lead / Integration Engineer | $210 |
| Implementation Consultant | $185 |

**10.5 Rescheduling of a Wave.** Either party may propose to reschedule a Wave by change request at least twenty (20) Business Days before the first Scheduled Go-Live Date in that Wave. Licensor shall not charge for one (1) rescheduling of each Wave requested by Customer on that notice, provided that the rescheduled dates fall within the period of the Project Plan.

## 11. DELIVERABLES AND DATA

**11.1 Deliverables.** The Deliverables under this SOW include the Discovery Report, the Project Plan, data mapping documents, reconciliation reports, test scripts, cutover plans, training materials and the project close report, together with the configurations of the Software for the Licensed Properties. Ownership of and rights in the Deliverables are as provided in Section 13.2 of the Agreement. Customer may use and reproduce the written Deliverables internally for the purposes of operating the Licensed Properties.

**11.2 Customer Data.** All data extracted from the Legacy Systems and loaded into the Software, including in trial migrations, is Customer Data. Licensor's Processing of Personal Data contained in that data, including in migration working files, is governed by the DPA.

**11.3 Migration Working Files.** Licensor shall store migration extracts and working files only within the Hosted Platform or other Licensor-controlled environments located in the United States, in accordance with Section 6.5 of the Agreement, and shall delete them within thirty (30) days after Acceptance of the Property Go-Live to which they relate, except for reconciliation reports retained as Deliverables.

**11.4 Confidentiality.** Information exchanged under this SOW is subject to Section 12 of the Agreement.

## 12. TERM AND TERMINATION OF THIS SOW

**12.1 Term.** This SOW begins on the SOW Effective Date and continues until the earlier of delivery of the project close report under Section 3.9 and the termination of this SOW in accordance with the Agreement.

**12.2 Termination.** This SOW may be terminated only in accordance with Section 14 of the Agreement.

**12.3 Effect of Termination.** If this SOW is terminated before completion, Customer shall pay the Fees for Milestones achieved before the effective date of termination and approved expenses incurred before that date, in each case subject to Section 14.4 of the Agreement, and Licensor shall deliver to Customer all Deliverables completed or in progress as of that date.

## 13. GENERAL

**13.1 Notices.** Legal notices under this SOW shall be given in accordance with Section 17.5 of the Agreement. Routine project communications, status reports, acceptance requests and responses may be given by email between the parties' project managers.

**13.2 Project Contacts.**

| Party | Project Sponsor | Project Manager |
|---|---|---|
| Licensor | Senior Delivery Executive designated by Licensor | Named Implementation Project Manager, to be confirmed in writing at kick-off |
| Customer | Chief Operating Officer | Full-time project manager, to be confirmed in writing at kick-off |

**13.3 Amendments.** This SOW may be amended only by a change order or other written instrument that refers to this SOW and is signed by authorized representatives of both parties.

**13.4 Effectiveness.** This SOW becomes effective when signed by authorized representatives of both parties.

**13.5 Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 17.16 of the Agreement.

---

IN WITNESS WHEREOF, the parties have caused this Statement of Work No. 1 to be executed by their duly authorized representatives as of the SOW Effective Date.

**STELOX SYSTEMS, INC.**

By: _______________________________
Name: Marisa T. Okonkwo
Title: Chief Revenue Officer
Date: March 3, 2025

**DANAR HOSPITALITY GROUP, LLC**

By: _______________________________
Name: Julian R. Achterberg
Title: Chief Operating Officer
Date: March 3, 2025