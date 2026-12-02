# RENTALOPS IMPLEMENTATION PROJECT PLAN

## Drosur Event Rentals, LLC: Inventory Tracking, Delivery Scheduling and Booking Portal

**Prepared by:** Keireirt Software, Inc., Professional Services
**Prepared for:** Drosur Event Rentals, LLC
**Document Version:** 1.0 (Baseline)
**Date:** March 20, 2026
**Order Form Reference:** Order Form No. 1, Order Form Number KSI-OF-2026-0147, dated March 1, 2026
**Agreement Reference:** Software License Agreement dated March 1, 2026 between Keireirt Software, Inc. and Drosur Event Rentals, LLC

---

## 1. Introduction

1.1 **Purpose.** This document is the detailed implementation project plan that Keireirt Software, Inc. ("**Keireirt**") delivers to Drosur Event Rentals, LLC ("**Drosur**") under Section 4.2 of the Order Form. It sets out the phases, activities, responsibilities, dependencies and Drosur resource needs for implementing the RentalOps modules licensed under the Order Form. It is consistent with the target milestones in Section 5.1 of the Order Form.

1.2 **Defined Terms.** Capitalized terms used but not defined in this plan have the meanings given to them in the Software License Agreement dated March 1, 2026 (the "**Agreement**") or in the Order Form.

1.3 **Scope Reference.** The Professional Services covered by this plan are those described in Section 4.1 of the Order Form, which are included in the fixed implementation fee of $96,000.00 stated in Section 3.3 of the Order Form. Any work outside that scope will be handled under the change request process in Section 4.4 of the Order Form and Section 11 of this plan.

1.4 **Audience.** This plan is intended for the project leads, the steering committee members and the workstream owners named in Section 3. It will be stored in the shared project workspace and updated by Keireirt's Implementation Manager as described in Section 12.

## 2. Project Objectives

2.1 **Business Objectives.** Drosur's objectives for the implementation, as confirmed at the kickoff meeting on March 9, 2026, are:

(a) to replace Drosur's legacy on-premises inventory database and supporting spreadsheets with a single hosted inventory record for the Albany, Hartford and Worcester depots;

(b) to give dispatch teams a single view of delivery, set-up, strike and pickup work, with routes and crew assignments visible to delivery crews on mobile devices;

(c) to replace Drosur's third-party online quote form with a Drosur-branded Booking Portal connected directly to inventory availability; and

(d) to complete the go-live of all licensed modules before Drosur's peak operating season, which runs from mid-November to early January.

2.2 **Implementation Objectives.** Keireirt's objectives for the implementation are:

(a) to configure the Inventory Tracking (RO-INV-200), Delivery Scheduling (RO-DSP-200) and Booking Portal (RO-BKP-200) modules in accordance with an approved configuration design document;

(b) to migrate Drosur's existing inventory records, customer records and open orders accurately, using the three-stage migration approach in Section 4.1(e) of the Order Form;

(c) to equip Drosur's administrators to train new staff and maintain configuration after hypercare ends; and

(d) to deliver each milestone in Section 5.2 of the Order Form on or close to its target date.

2.3 **Success Measures.** The project leads have agreed the following measures for reporting to the steering committee:

| Measure | Target |
|---|---|
| Inventory record accuracy after production migration (sample audit of 300 assets per depot) | 98% or higher |
| Open orders migrated with correct delivery date, address and line items | 100% |
| User acceptance test scripts passed by the end of UAT | 95% or higher, with no open Severity 1 or Severity 2 defects |
| Dispatch staff trained before go-live at their depot | 100% |
| Booking Portal quote requests routed correctly to the sales queue during launch week | 100% |

## 3. Project Organization and Governance

3.1 **Project Leads.** Under Section 4.3 of the Order Form, each Party has appointed a project lead:

| Party | Project Lead | Title |
|---|---|---|
| Keireirt | Tobias Remmeling | Implementation Manager |
| Drosur | Damon Achterberg | Warehouse Systems Manager |

3.2 **Steering Committee.** The steering committee oversees scope, schedule and escalations. It meets monthly, and more often if a milestone is at risk.

| Member | Party | Role on Committee |
|---|---|---|
| Marisol Tervandt, Chief Revenue Officer | Keireirt | Executive sponsor |
| Tobias Remmeling, Implementation Manager | Keireirt | Project lead |
| Priya Valcourt-Edmunds, Director of Operations Technology | Drosur | Executive sponsor |
| Damon Achterberg, Warehouse Systems Manager | Drosur | Project lead |

3.3 **Keireirt Project Team.**

| Name | Role | Primary Responsibilities |
|---|---|---|
| Tobias Remmeling | Implementation Manager | Plan ownership, status reporting, risk and issue management, change requests |
| Anjali Strathmore | Solution Architect | Configuration design document, data model, integrations |
| Corwin Adebayo-Lund | Implementation Consultant | Inventory Tracking and Delivery Scheduling configuration, scanner profiles, label templates |
| Elspeth Varga | Implementation Consultant | Booking Portal configuration, branding, email templates |
| Mateo Lindqvist | Data Migration Specialist | Data mapping, migration scripts, reconciliation reports |
| Harriet Osei-Brandt | Trainer | Train-the-trainer sessions, role-based training materials |
| To be named before July 2026 | Hypercare Consultant | Daily check-ins and post-go-live support during hypercare |

3.4 **Drosur Project Team.**

| Name | Role | Primary Responsibilities |
|---|---|---|
| Damon Achterberg | Project Lead | Day-to-day coordination, Drosur decisions, data cleansing oversight |
| Priya Valcourt-Edmunds | Executive Sponsor | Approval of configuration design document, steering committee escalations |
| Owen Kasprzak | Inventory Workstream Owner | Asset categories, item attributes, Worcester depot coordination |
| Terrence Haldane | Dispatch Workstream Owner | Crew types, service areas, Hartford depot coordination |
| Renata Obuya | Finance Workstream Owner | Accounting export requirements, invoice and deposit data |
| Sales and customer service lead (to be confirmed by Drosur) | Booking Portal Workstream Owner | Catalog structure, quote rules, order confirmation templates |

3.5 **Meetings.**

| Meeting | Frequency | Attendees | Output |
|---|---|---|---|
| Status meeting | Weekly (Tuesdays, 10:00 a.m. Eastern Time) | Project leads; workstream owners as needed | Status report; updated risk and issue log |
| Workstream working sessions | As scheduled in each phase | Keireirt consultants; Drosur workstream owners | Configuration decisions; action items |
| Steering committee | Monthly (first Thursday) | Committee members | Decisions on escalations and change requests |
| Go/no-go review | Before each go-live | Project leads; executive sponsors | Written go/no-go decision |

3.6 **Status Reporting.** Keireirt's Implementation Manager will circulate a written status report by close of business each Wednesday. Each report will show progress against the timeline in Section 4, milestone status, open risks and issues, decisions needed from Drosur, and actions due in the following two weeks.

## 4. Project Timeline

4.1 **Phase Summary.** The timeline below follows the target timeline in Section 5.1 of the Order Form:

| Phase | Target Timing | Key Activities |
|---|---|---|
| Discovery and design | March 2026 | Discovery workshops; configuration design document; data mapping specification |
| Build and data migration | April to May 2026 | Configuration of modules; test and trial migrations; scanner and label set-up |
| Testing | June 2026 | User acceptance testing at the Albany depot |
| Go-live: Inventory Tracking and Delivery Scheduling | July 2026 | Albany, followed by Hartford and Worcester |
| Go-live: Booking Portal | August 2026 | Public launch of the branded Booking Portal |
| Hypercare | Six weeks after each go-live | Enhanced support and daily check-ins |

4.2 **Detailed Schedule.** The detailed schedule below shows target weeks. Dates are targets only. Section 5.3 of the Order Form and Section 3.2 of the Agreement govern any adjustment.

| Ref | Activity | Owner | Target Start | Target Finish |
|---|---|---|---|---|
| 1.1 | Project kickoff meeting | Keireirt / Drosur | March 9, 2026 | March 9, 2026 |
| 1.2 | Discovery workshop 1: inventory and warehouse | Keireirt | March 10, 2026 | March 10, 2026 |
| 1.3 | Discovery workshop 2: dispatch and delivery | Keireirt | March 12, 2026 | March 12, 2026 |
| 1.4 | Discovery workshop 3: sales, Booking Portal and finance | Keireirt | March 17, 2026 | March 17, 2026 |
| 1.5 | Delivery of this project plan | Keireirt | — | March 20, 2026 |
| 1.6 | Draft configuration design document | Keireirt | March 18, 2026 | March 27, 2026 |
| 1.7 | Draft data mapping specification | Keireirt | March 18, 2026 | March 27, 2026 |
| 1.8 | Drosur review and approval of design document and mapping specification | Drosur | March 30, 2026 | April 10, 2026 |
| 2.1 | Inventory Tracking configuration | Keireirt | April 13, 2026 | May 8, 2026 |
| 2.2 | Delivery Scheduling configuration and RentalOps Crew set-up | Keireirt | April 20, 2026 | May 15, 2026 |
| 2.3 | Booking Portal configuration and branding | Keireirt | April 27, 2026 | May 29, 2026 |
| 2.4 | Integration configuration (accounting export, mapping services, email delivery) | Keireirt | May 4, 2026 | May 22, 2026 |
| 2.5 | Legacy data cleansing complete | Drosur | March 30, 2026 | April 24, 2026 |
| 2.6 | Test migration and reconciliation | Keireirt / Drosur | April 27, 2026 | May 8, 2026 |
| 2.7 | Trial migration and reconciliation | Keireirt / Drosur | May 18, 2026 | May 29, 2026 |
| 2.8 | Scanner profiles and label templates validated at Albany | Keireirt / Drosur | May 11, 2026 | May 22, 2026 |
| 3.1 | UAT scripts delivered to Drosur | Keireirt | May 26, 2026 | June 3, 2026 |
| 3.2 | Train-the-trainer session 1 (administrators) | Keireirt | June 2, 2026 | June 2, 2026 |
| 3.3 | User acceptance testing at the Albany depot (up to ten business days) | Drosur, with Keireirt support | June 8, 2026 | June 19, 2026 |
| 3.4 | Defect correction and retest | Keireirt | June 15, 2026 | June 26, 2026 |
| 3.5 | Train-the-trainer session 2 (administrators) | Keireirt | June 23, 2026 | June 23, 2026 |
| 4.1 | On-site role-based training: Albany | Keireirt | June 30, 2026 | June 30, 2026 |
| 4.2 | Production migration and go-live: Albany | Keireirt / Drosur | July 6, 2026 | July 7, 2026 |
| 4.3 | On-site role-based training: Hartford | Keireirt | July 14, 2026 | July 14, 2026 |
| 4.4 | Go-live: Hartford | Keireirt / Drosur | July 20, 2026 | July 20, 2026 |
| 4.5 | On-site role-based training: Worcester | Keireirt | July 22, 2026 | July 22, 2026 |
| 4.6 | Go-live: Worcester | Keireirt / Drosur | July 27, 2026 | July 27, 2026 |
| 5.1 | Remote training for sales and customer service, session 1 | Keireirt | August 4, 2026 | August 4, 2026 |
| 5.2 | Remote training for sales and customer service, session 2 | Keireirt | August 6, 2026 | August 6, 2026 |
| 5.3 | Booking Portal DNS cutover and TLS certificate installation | Drosur / Keireirt | August 10, 2026 | August 11, 2026 |
| 5.4 | Booking Portal public launch | Keireirt / Drosur | August 17, 2026 | August 17, 2026 |
| 6.1 | Hypercare: Albany | Keireirt | July 7, 2026 | August 18, 2026 |
| 6.2 | Hypercare: Hartford | Keireirt | July 20, 2026 | August 31, 2026 |
| 6.3 | Hypercare: Worcester | Keireirt | July 27, 2026 | September 7, 2026 |
| 6.4 | Hypercare: Booking Portal | Keireirt | August 17, 2026 | September 28, 2026 |
| 6.5 | Project closure review | Keireirt / Drosur | September 29, 2026 | October 2, 2026 |

4.3 **Sequencing Rationale.** Albany goes live first because it is Drosur's largest depot, hosts UAT and has the most experienced administrators. Hartford follows two weeks later so that Keireirt's consultants can apply lessons from Albany. Worcester follows one week after Hartford. The Booking Portal launches only after go-live at all three depots, so that availability shown in the portal draws on migrated inventory from every depot.

4.4 **Peak Season Buffer.** The schedule leaves roughly seven weeks between the end of Booking Portal hypercare and the start of Drosur's peak season in mid-November. If a delay pushes any go-live past September 30, 2026, the steering committee will decide whether to proceed or to defer the affected activity until after early January, taking Section 7.5 of the Order Form into account.

## 5. Phase Detail

### 5.1 Discovery and Design

5.1.1 **Workshops.** Keireirt will run the three discovery workshops permitted by Section 4.1(a) of the Order Form at Drosur's Albany offices. Each workshop will last up to six hours. Drosur will make the relevant workstream owner and at least two front-line users available for each workshop.

5.1.2 **Configuration Design Document.** The configuration design document will record the agreed configuration of each module, including:

(a) asset categories, item attributes (including dimensions, weights and capacity ratings for tents and structures), storage locations and barcode label formats;

(b) damage, repair and retirement workflows, and depot-to-depot transfer workflows;

(c) crew types, vehicle classes, service areas, delivery windows, set-up and strike durations, dispatch views and delivery manifest layouts;

(d) Booking Portal catalog structure, category pages, quote request forms, service-area rules, minimum order rules and email templates; and

(e) the settings for each standard integration listed in Section 8.1 of the Order Form.

5.1.3 **Data Mapping Specification.** The data mapping specification will identify each legacy data source, the fields to be migrated, transformation rules, default values and the reconciliation checks to be run after each migration.

5.1.4 **Approval.** Drosur's approval of the configuration design document triggers the second implementation fee milestone in Section 5.2 of the Order Form. Acceptance is handled under Section 4.5 of the Order Form.

### 5.2 Build and Data Migration

5.2.1 **Configuration.** Keireirt will build the approved configuration first in the sandbox environment described in Section 2.7 of the Order Form. Once Keireirt's internal testing passes, it will promote the configuration to the production environment. Drosur's administrators will have read-only access to the sandbox from April 13, 2026, so they can follow progress.

5.2.2 **Scanners and Labels.** Drosur will procure handheld scanners of a model listed in the Documentation and an initial stock of barcode labels by April 24, 2026, as provided in Section 1.5 of the Order Form. Keireirt will configure scanner profiles and label templates and will validate them with Drosur's warehouse staff at Albany.

5.2.3 **Mobile Devices.** Drosur will supply the mobile devices for delivery crews and confirm that each runs a supported operating system version, as provided in Section 1.4 of the Order Form. Keireirt will publish an enrollment guide for the RentalOps Crew application by May 8, 2026.

5.2.4 **Data Migration Approach.** Under Section 4.1(e) of the Order Form, migration will take place in three stages:

| Stage | Purpose | Data Set | Exit Criteria |
|---|---|---|---|
| Test migration | Validate mapping rules and identify data quality issues | Full extract from legacy database and spreadsheets as of April 24, 2026 | Reconciliation report reviewed; mapping corrections agreed |
| Trial migration | Rehearse the production run and confirm timings | Full refreshed extract as of May 15, 2026 | Record counts reconcile; sample audit at 98% or higher; runbook confirmed |
| Production migration | Load live data at go-live | Final extract taken after close of business on the day before each depot go-live | Record counts reconcile; open orders verified by dispatch |

5.2.5 **Data Cleansing.** Drosur is responsible for cleansing its legacy data before the first test migration. That includes removing duplicate asset records, correcting depot assignments and closing out orders that have been delivered and invoiced. Mr. Kasprzak will coordinate cleansing for inventory records. Ms. Obuya will coordinate cleansing for customer records.

5.2.6 **Integrations.** Keireirt will configure the accounting export, mapping services and email delivery integrations listed in Section 8.1 of the Order Form. Drosur will confirm its accounting system file format by April 17, 2026, and will provide the sender address for transactional email by May 1, 2026.

### 5.3 Testing

5.3.1 **UAT Scripts.** Keireirt will prepare UAT scripts covering each workflow in the configuration design document. Scripts will be grouped by role (warehouse, dispatch, delivery crew, sales and customer service, finance and administration), so that each workstream owner can assign testers.

5.3.2 **UAT Period.** Drosur will run UAT at the Albany depot for up to ten business days, with Keireirt's support, as provided in Section 4.1(g) of the Order Form. Keireirt will have a consultant on site for the first three days of UAT and available remotely for the remainder.

5.3.3 **Defect Classification.** Defects found in UAT will be logged in the shared project workspace and classified using the severity levels in Section A.4 of Exhibit A to the Agreement. Severity 1 and Severity 2 defects must be corrected and retested before go-live at Albany. Severity 3 and Severity 4 defects may be carried into hypercare with the agreement of both project leads.

5.3.4 **UAT Acceptance.** Acceptance of UAT at the Albany depot triggers the third implementation fee milestone in Section 5.2 of the Order Form, under the acceptance process in Section 4.5 of the Order Form.

### 5.4 Go-Live: Inventory Tracking and Delivery Scheduling

5.4.1 **Go/No-Go Criteria.** Before each depot go-live, the project leads will confirm that:

(a) the production migration for that depot has completed and reconciled;

(b) scanners and mobile devices at that depot have been enrolled and tested;

(c) all warehouse and dispatch staff at that depot have completed role-based training;

(d) no open Severity 1 or Severity 2 defects affect that depot; and

(e) a rollback plan for that depot has been reviewed.

5.4.2 **Cutover.** At each depot, cutover will begin after close of business on the day before go-live. The legacy inventory database will be set to read-only for that depot at the start of cutover. Dispatch will use the printed manifests prepared before cutover for the first morning's deliveries, and will switch to RentalOps manifests from the second delivery wave.

5.4.3 **On-Site Support.** Keireirt will provide go-live support on site at each depot on the go-live day and the following business day, as provided in Section 4.1(i) of the Order Form.

### 5.5 Go-Live: Booking Portal

5.5.1 **Pre-Launch Activities.** Before the public launch of the Booking Portal:

(a) Drosur will register or retain the domain or subdomain for the Booking Portal and make the necessary DNS changes, and Keireirt will provide the TLS certificate, as provided in Section 11.2 of the Order Form;

(b) Drosur will supply final brand assets, catalog descriptions, images, rental terms and cancellation policies, as provided in Sections 11.1 and 11.3 of the Order Form;

(c) Keireirt will confirm that Drosur's terms are displayed and acknowledged before an order is submitted; and

(d) Drosur's sales and customer service staff will complete the two remote training sessions on Booking Portal order handling.

5.5.2 **Retirement of Legacy Quote Form.** Drosur will redirect its legacy online quote form to the Booking Portal on the launch date and will keep the legacy form's submissions available for reference for 30 days.

5.5.3 **Final Fee Milestone.** Go-live of all licensed modules at all depots, including the Booking Portal launch, triggers the fourth implementation fee milestone in Section 5.2 of the Order Form.

### 5.6 Hypercare and Project Closure

5.6.1 **Hypercare.** For six weeks after each go-live, Keireirt will provide enhanced support through a named hypercare consultant, including a daily 15-minute check-in call with the relevant depot or workstream lead, as provided in Section 4.1(i) of the Order Form. Issues raised during hypercare will be logged in Keireirt's support portal so that they carry over to ordinary Support Services when hypercare ends.

5.6.2 **Transition to Support.** In the final week of each hypercare period, the hypercare consultant will hand open items over to Keireirt's support team and to Drosur's named Customer Success Manager. The designated administrators listed in Section 7.3 of the Order Form will be the authorized contacts for support requests from that point.

5.6.3 **Closure Review.** At the end of the last hypercare period, the project leads will hold a closure review. It will record outstanding items, agreed owners and dates for each, and lessons learned. Any outstanding item that requires work outside the scope of Section 4.1 of the Order Form will be handled under Section 11 of this plan.

## 6. Training Plan

6.1 **Included Training.** The training included under Section 4.1(h) of the Order Form is scheduled as follows:

| Session | Format | Audience | Target Date |
|---|---|---|---|
| Train-the-trainer 1 | On site, Albany | Designated administrators | June 2, 2026 |
| Train-the-trainer 2 | On site, Albany | Designated administrators | June 23, 2026 |
| Role-based training: Albany | On-site full day | Warehouse and dispatch staff | June 30, 2026 |
| Role-based training: Hartford | On-site full day | Warehouse and dispatch staff | July 14, 2026 |
| Role-based training: Worcester | On-site full day | Warehouse and dispatch staff | July 22, 2026 |
| Booking Portal order handling 1 | Remote half day | Sales and customer service staff | August 4, 2026 |
| Booking Portal order handling 2 | Remote half day | Sales and customer service staff | August 6, 2026 |

6.2 **Materials.** Keireirt will provide trainer guides, quick-reference cards for each role and recorded walkthroughs of key workflows. Drosur may adapt the materials for internal use under Section 2.4 of the Agreement.

6.3 **Administrator Topics.** The train-the-trainer sessions will cover user administration, deactivation and reassignment of login credentials, generation of the quarterly User report from the administrative console, catalog and pricing maintenance in the Booking Portal, label printing, and submitting support requests.

6.4 **Additional Training.** Drosur may order additional sessions at the rates in Section 3.5 of the Order Form.

## 7. Implementation Fee Invoicing

7.1 Keireirt will invoice the implementation fee on the milestones in Section 5.2 of the Order Form:

| Milestone | Percentage | Amount | Target Timing |
|---|---|---|---|
| Signature of the Order Form | 25% | $24,000.00 | March 1, 2026 |
| Drosur approval of the configuration design document | 25% | $24,000.00 | April 2026 |
| Acceptance of user acceptance testing at the Albany depot | 25% | $24,000.00 | June 2026 |
| Go-live of all licensed modules at all depots | 25% | $24,000.00 | August 2026 |
| **Total** | **100%** | **$96,000.00** | |

7.2 Invoices will be issued and paid in accordance with Section 6 of the Order Form.

## 8. Responsibility Matrix

8.1 The matrix below uses R (responsible), A (accountable), C (consulted) and I (informed).

| Activity | Keireirt | Drosur |
|---|---|---|
| Project plan and status reporting | R, A | C |
| Discovery workshops | R, A | C |
| Configuration design document | R | A (approval) |
| Legacy data extraction | C | R, A |
| Legacy data cleansing | C | R, A |
| Data mapping and migration scripts | R, A | C |
| Migration reconciliation sign-off | C | R, A |
| Module configuration | R, A | C |
| Scanner, label and mobile device procurement | I | R, A |
| Scanner profiles and label templates | R, A | C |
| UAT scripts | R, A | C |
| UAT execution | C | R, A |
| Defect correction | R, A | I |
| Training delivery | R, A | C |
| Attendance of staff at training | I | R, A |
| Domain and DNS changes | C | R, A |
| TLS certificate | R, A | I |
| Brand assets and portal content | C | R, A |
| Go/no-go decision | R | A |
| Hypercare | R, A | C |

## 9. Drosur Resource Requirements

9.1 Section 3.2 of the Agreement requires Drosur to provide timely access to personnel, information, data and systems. The table below estimates the Drosur time needed in each phase.

| Phase | Drosur Role | Estimated Time Commitment |
|---|---|---|
| Discovery and design | Project lead | 50% |
| Discovery and design | Workstream owners | 2 days each for workshops and review |
| Build and data migration | Project lead | 40% |
| Build and data migration | Inventory and finance workstream owners | 30% each during cleansing and reconciliation |
| Testing | Testers (at least two per role) | Full time for the UAT period |
| Go-live | Depot managers | Full day on the go-live day at their depot |
| Hypercare | Workstream owners | 15 minutes per day for check-ins, plus issue follow-up |

9.2 **Access.** Drosur will give Keireirt's consultants access to the Albany, Hartford and Worcester depots during scheduled on-site visits, a workspace with internet access, and remote read access to the legacy inventory database for data extraction.

## 10. Risks and Dependencies

10.1 **Initial Risk Register.**

| Ref | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Legacy data cleansing takes longer than planned | Medium | High | Weekly cleansing progress check; prioritize assets with future bookings | Drosur |
| R2 | Scanner delivery delayed by supplier | Low | Medium | Order by April 3, 2026; use loaner units for configuration if needed | Drosur |
| R3 | Testers unavailable during UAT because of early-summer event volume | Medium | Medium | Confirm tester names by May 22, 2026; schedule testing around delivery peaks | Drosur |
| R4 | Delivery crews have limited time for mobile application training | Medium | Medium | Short in-yard sessions at shift start; quick-reference cards | Keireirt / Drosur |
| R5 | DNS change for the Booking Portal delayed by Drosur's web host | Low | Medium | Start DNS change request two weeks before launch | Drosur |
| R6 | Slippage of go-live dates into peak season | Low | High | Steering committee review if any go-live moves beyond September 30, 2026 | Both |

10.2 **Key Dependencies.**

| Dependency | Needed By | Affects |
|---|---|---|
| Approval of configuration design document | April 10, 2026 | Start of build |
| Completion of legacy data cleansing | April 24, 2026 | Test migration |
| Accounting system file format confirmed | April 17, 2026 | Accounting export configuration |
| Scanners and labels on site at Albany | April 24, 2026 | Scanner validation |
| Tester names confirmed | May 22, 2026 | UAT |
| Final brand assets and portal content | July 24, 2026 | Booking Portal launch |

10.3 **Risk Management.** The Implementation Manager will review the risk register at each weekly status meeting. Any risk rated high on both likelihood and impact will be escalated to the steering committee.

## 11. Change Management

11.1 **Change Requests.** Either Party may propose a change to the scope or timing of the Professional Services by written change request under Section 4.4 of the Order Form. Keireirt will use its standard change request template, which records the requested change, the reason for it, the effect on fees, if any, and the effect on the milestones in Section 5.1 of the Order Form.

11.2 **Approval.** A change request is not binding until both project leads have signed it. Where a change request affects fees by more than $10,000.00 or moves a go-live date, it will also be presented to the steering committee before signature.

11.3 **Change Log.** The Implementation Manager will keep a change log in the shared project workspace, showing the status of each change request.

## 12. Plan Maintenance

12.1 **Baseline.** This version 1.0 is the baseline plan. Keireirt will update the detailed schedule in Section 4.2 and the risk register in Section 10 as the project progresses. Updates will be circulated with the weekly status report.

12.2 **Version Control.** Each updated version will carry a new version number and a summary of changes. Changes to the milestones in Section 5.1 of the Order Form will be made only through an agreed change request or under Section 5.3 of the Order Form.

## 13. Communication Plan

13.1 **Internal Communications at Drosur.** Drosur will brief depot managers before each phase, using summary notes prepared by Keireirt. Drosur will announce go-live dates to depot staff at least two weeks in advance.

13.2 **Customer Communications.** Drosur is responsible for notifying its customers of the move from the legacy quote form to the Booking Portal. Keireirt will provide template wording on request.

13.3 **Contacts.** Operational contacts for the project are as set out in Section 9.1 of the Order Form. Formal notices continue to be given under Section 15.7 of the Agreement.

## 14. Approval

14.1 By signing below, the project leads confirm that this plan reflects the agreed approach to the implementation as at its date.

**KEIREIRT SOFTWARE, INC.**

By: ______________________________
Name: Tobias Remmeling
Title: Implementation Manager
Date: March 20, 2026

**DROSUR EVENT RENTALS, LLC**

By: ______________________________
Name: Damon Achterberg
Title: Warehouse Systems Manager
Date: March 20, 2026