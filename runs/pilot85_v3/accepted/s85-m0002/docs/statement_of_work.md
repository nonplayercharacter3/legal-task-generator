# STATEMENT OF WORK

## GalleyOps Platform Implementation and Subscription

This Statement of Work (this "**Statement of Work**" or "**SOW**") is entered into as of November 3, 2025 (the "**SOW Effective Date**") between:

**PRIGIL SOFTWARE SYSTEMS, LLC**, a Delaware limited liability company ("**Prigil**"); and

**LAMEITH FLIGHT KITCHENS, INC.**, a New York corporation ("**Licensee**").

It is entered into under the Software License Agreement between Prigil and Licensee dated as of November 3, 2025 (the "**Agreement**").

## 1. INTRODUCTION AND DEFINITIONS

1.1 **Relationship to the Agreement.** This Statement of Work is the "Statement of Work" referred to in the Agreement and is governed by the Agreement. It describes:

(a) the Subscription Period;

(b) the modules comprising the Core Platform;

(c) the Implementation Services and Deliverables;

(d) the Fees and milestones; and

(e) the testing and Acceptance procedures referred to in Section 4.5 of the Agreement.

1.2 **Defined Terms.** Capitalised terms used but not defined in this Statement of Work have the meanings given in the Agreement. In this Statement of Work, the following terms have the meanings set out below:

"**Acceptance Criteria**" means, for the Core Platform or any other Deliverable, the criteria set out in Exhibit B, together with conformity in all material respects with the Specifications.

"**Acceptance Testing Period**" has the meaning given in Section 5.2.

"**Go-Live**" means, for a kitchen, the first day on which that kitchen uses the Core Platform in production to plan and provision scheduled flights.

"**Milestone**" means each milestone listed in the table in Section 4.2, and "**Milestone Fee**" means the Implementation Fee payable on achievement of the relevant Milestone.

"**Operating Hours**" means, for purposes of this Statement of Work only, the production hours of Licensee's kitchens. Those hours are 03:00 to 23:00 local time at the relevant kitchen, seven days a week.

"**Project Plan**" means the project plan prepared and maintained under Section 6.3.

"**Readiness Notice**" means a written notice from Prigil to Licensee, delivered under Section 5.1, stating that the Core Platform is ready for Acceptance testing.

"**Rejection Notice**" means a written notice from Licensee to Prigil, delivered under Section 5.3, identifying the respects in which the Core Platform fails to meet the Acceptance Criteria.

"**Test Scripts**" means the test cases, test data and expected results for Acceptance testing agreed under Section 5.2.

1.3 **References.** References in this Statement of Work to Sections are to sections of this Statement of Work unless they refer expressly to the Agreement. References to Exhibits are to the exhibits attached to this Statement of Work.

## 2. SUBSCRIPTION PERIOD

2.1 **Subscription Period.** The Subscription Period is sixty (60) months from the Effective Date.

2.2 **Subscription Commencement.** Licensee's subscription to the Licensed Software begins on the Effective Date. Prigil shall provide a non-production configuration environment from that date for use during the Implementation Services. Prigil shall provide production access for each kitchen no later than its scheduled Go-Live date under the Project Plan.

2.3 **Initial Term.** The Subscription Period specified in Section 2.1 is the period referred to in Section 14.1 of the Agreement.

## 3. SCOPE OF SERVICES

3.1 **Core Platform.** The Core Platform comprises the production configuration of the following GalleyOps modules, as configured, integrated and deployed for Licensee's kitchens at JFK, BOS and PHL:

(a) Production Planning;

(b) Galley Inventory and Forecasting;

(c) Menu and Specification Management; and

(d) Flight Provisioning and Load Planning.

3.2 **Optional Modules.** Licensee may add any of the following optional modules at any time during the Term, by written order, at the subscription rates in Section 4.4:

(a) Supplier Ordering;

(b) Labour Scheduling; and

(c) Airline Customer Portal.

Prigil shall perform implementation services for any optional module ordered under a change order under Section 9.

3.3 **Implementation Services.** Prigil shall perform the following Implementation Services:

(a) **Discovery and design.** Prigil shall run workshops at each kitchen to document current production, inventory and provisioning processes. It shall then prepare a solution design document setting out the configuration of the Core Platform for Licensee's operations.

(b) **Configuration.** Prigil shall configure the Core Platform in accordance with the approved solution design. This includes:

(i) kitchen, cost-centre and storage-location structures;

(ii) airline customer specification libraries;

(iii) meal and galley-equipment master data structures; and

(iv) user roles and permissions.

(c) **Integrations.** Prigil shall design, build and test interfaces between the Core Platform and the following systems:

(i) the flight schedule and passenger load feeds made available by Licensee's airline customers, in the formats described in Exhibit A;

(ii) Licensee's existing ERP and accounts payable system; and

(iii) Licensee's warehouse barcode scanning hardware.

(d) **Data migration.** Prigil shall extract, cleanse, transform and load Licensee's historical and current master data from Licensee's legacy tools and spreadsheets into the Core Platform. This covers recipes, menu specifications, inventory records, supplier records and airline customer specifications. Prigil shall reconcile the loaded data against source records.

(e) **Testing.** Prigil shall perform unit, integration, system and performance testing before delivering any Readiness Notice. It shall support Licensee during Acceptance testing under Section 5.

(f) **Training.** Prigil shall deliver the training described in Section 8.

(g) **Deployment and hypercare.** Prigil shall deploy the Core Platform to production at each kitchen. It shall provide on-site hypercare support for fourteen (14) days following each Go-Live. During hypercare, Prigil shall have at least one consultant on site during the kitchen's Operating Hours.

3.4 **Deliverables.** The Deliverables are listed in Exhibit A. They include:

(a) the solution design document;

(b) the configured Core Platform;

(c) the interfaces described in Section 3.3(c);

(d) the data migration reconciliation reports;

(e) the training materials; and

(f) the cut-over plan for each kitchen.

3.5 **Phased Deployment.** The Core Platform shall be deployed in phases:

(a) Phase 1: the JFK kitchen, as the pilot site;

(b) Phase 2: the BOS kitchen; and

(c) Phase 3: the PHL kitchen.

Target dates for each phase are set out in the Project Plan.

3.6 **Users.** The Subscription Fees include the following allocations:

(a) three hundred fifty (350) named users; and

(b) one hundred twenty (120) concurrent users.

Licensee may purchase additional named users at the rate set out in Section 4.4.

3.7 **Volumes.** Prigil has sized the Hosted Environment for the following volumes, with reasonable growth, for purposes of Section 5.6 of the Agreement:

(a) up to 1,400 flight departures per day across all kitchens; and

(b) up to 95,000 meal and galley-equipment line items per day.

## 4. FEES AND PAYMENT

4.1 **Subscription Fees.** Licensee shall pay annual Subscription Fees for the Core Platform at the JFK, BOS and PHL kitchens of $684,000 per year. These fees are fixed for the Initial Term. Prigil shall invoice the first annual Subscription Fee on the Effective Date. It shall invoice each subsequent annual Subscription Fee on each anniversary of the Effective Date.

4.2 **Implementation Fees.** The total Implementation Fees for the Implementation Services described in Section 3 are $1,240,000. They are payable on achievement of the following Milestones:

| Milestone | Description | Milestone Fee |
|---|---|---|
| Milestone 1 | Approval by Licensee of the solution design document | $186,000 |
| Milestone 2 | Completion of configuration and integration build, and delivery of the data migration reconciliation report for the JFK kitchen | $248,000 |
| Milestone 3 | Acceptance of the Core Platform under Section 5 | $310,000 |
| Milestone 4 | Go-Live at the BOS kitchen and completion of hypercare | $248,000 |
| Milestone 5 | Go-Live at the PHL kitchen and completion of hypercare | $248,000 |

4.3 **Milestone 3 Fee.** The Milestone 3 Fee is $310,000. Prigil may invoice it on Acceptance of the Core Platform under Section 5.

4.4 **Rate Card.** The following rates apply during the Initial Term:

(a) **Additional kitchens or facilities** (Section 2.3 of the Agreement): $198,000 per facility per year, prorated for any partial year.

(b) **Optional modules**, per year for all covered kitchens:

(i) Supplier Ordering: $72,000;

(ii) Labour Scheduling: $96,000; and

(iii) Airline Customer Portal: $84,000.

(c) **Additional named users**, in blocks of 25: $11,500 per block per year.

(d) **Professional services** (change orders, additional instructor-led training and transition assistance):

(i) Solution Architect: $285 per hour;

(ii) Senior Consultant: $240 per hour;

(iii) Consultant: $195 per hour; and

(iv) Trainer: $175 per hour.

4.5 **Renewal Pricing.** The annual Subscription Fees for any Renewal Term are the annual Subscription Fees in effect during the final year of the preceding term. Prigil may increase those fees by no more than four percent (4%), provided it gives Licensee written notice of the increase at least ninety (90) days before the start of the Renewal Term.

4.6 **Expenses.** The Implementation Fees include all travel and out-of-pocket expenses of Prigil personnel for travel to the JFK kitchen. Expenses for travel to the BOS and PHL kitchens are reimbursable in accordance with Section 7.7 of the Agreement. Those expenses must not exceed $60,000 in total without Licensee's prior written approval.

4.7 **Payment.** All Fees are invoiced and payable in accordance with Section 7 of the Agreement.

## 5. TESTING AND ACCEPTANCE

5.1 **Readiness Notice.** When Prigil has completed configuration, integration and data migration for the JFK kitchen and its own testing under Section 3.3(e), Prigil shall deliver a Readiness Notice to Licensee. The Readiness Notice shall be accompanied by:

(a) Prigil's internal test results;

(b) a list of known Defects, with their severity and planned correction dates; and

(c) confirmation that the Acceptance test environment is available with migrated data loaded.

5.2 **Acceptance Testing.** Licensee shall conduct Acceptance testing of the Core Platform against the Acceptance Criteria using the Test Scripts. The parties shall agree the Test Scripts no later than thirty (30) days before the scheduled date of the Readiness Notice in the Project Plan. Licensee shall carry out testing during the period following receipt of the Readiness Notice (the "**Acceptance Testing Period**"). Prigil shall make a Senior Consultant available on site at the JFK kitchen throughout the Acceptance Testing Period to support testing and to log and triage any Defects found.

5.3 **Acceptance or Rejection.** Licensee shall deliver a Rejection Notice within ten (10) Business Days after receipt of a Readiness Notice if the Core Platform fails to meet the Acceptance Criteria in any material respect. The Rejection Notice shall describe each failure in reasonable detail, with reference to the relevant Test Scripts. If Licensee does not deliver a Rejection Notice within that period, the Core Platform shall be deemed accepted on the last day of that period. If Licensee confirms Acceptance in writing before the end of that period, the Core Platform is Accepted on the date of that confirmation. On receipt of a Rejection Notice, Prigil shall:

(a) correct the failures identified;

(b) re-perform its own testing; and

(c) deliver a further Readiness Notice.

This Section 5.3 applies to each further Readiness Notice.

5.4 **Repeated Failure.** If the Core Platform fails to meet the Acceptance Criteria following Prigil's third Readiness Notice, and Licensee has delivered a Rejection Notice in respect of that Readiness Notice under Section 5.3, Licensee may elect one of the following by written notice to Prigil:

(a) require Prigil to continue correction efforts under Section 5.3 for a further period agreed in writing;

(b) accept the Core Platform subject to an equitable reduction of the Milestone 3 Fee, as agreed by the parties; or

(c) terminate this Statement of Work.

If Licensee terminates under Section 5.4(c), Prigil shall refund all Implementation Fees paid under this Statement of Work within thirty (30) days after the termination. Licensee may also, by the same notice, terminate the Agreement. In that case Prigil shall refund all prepaid Subscription Fees, and Section 15.2 of the Agreement shall apply. The rights in this Section 5.4 apply only before Acceptance of the Core Platform.

5.5 **Effect of Acceptance.** On Acceptance of the Core Platform:

(a) Milestone 3 is achieved;

(b) the Warranty Period begins in accordance with the Agreement; and

(c) Prigil shall proceed with the Phase 2 and Phase 3 deployments in accordance with the Project Plan.

Acceptance does not relieve Prigil of its obligation to correct Defects identified during Acceptance testing that were listed as known Defects, or of its warranty, support and service level obligations under the Agreement and the Service Level Schedule.

5.6 **Other Deliverables.** Each Deliverable other than the Core Platform is subject to review and written approval by Licensee within ten (10) Business Days after delivery. If Licensee identifies material non-conformities with the Specifications in writing within that period, Prigil shall correct them and redeliver the Deliverable.

5.7 **Production Use.** Licensee's use of the Core Platform in production at the JFK kitchen before Acceptance does not constitute Acceptance, except to the extent the Core Platform is Accepted under Section 5.3. During any such use, the Service Level Schedule applies.

## 6. PROJECT GOVERNANCE

6.1 **Project Managers.** Each party's project manager under Section 4.2 of the Agreement is set out below:

| Party | Project Manager |
|---|---|
| Prigil | Marisol Thandeka-Reyes, Director of Implementation |
| Licensee | Gregory P. Lindqvist, Director of Kitchen Systems |

Either party may change its project manager by written notice to the other party.

6.2 **Key Personnel.** The following Prigil personnel are key personnel for purposes of Section 4.3 of the Agreement:

(a) Marisol Thandeka-Reyes, Director of Implementation;

(b) Arjun Kessler-Banerjee, Solution Architect; and

(c) Hollis M. Fairweather, Lead Integration Engineer.

6.3 **Project Plan.** Prigil shall deliver a detailed Project Plan within fifteen (15) Business Days after the SOW Effective Date for Licensee's approval. The Project Plan shall show tasks, dependencies, responsible parties, Milestones and target dates for each phase. Prigil shall update it at least every two (2) weeks. Changes to Milestone dates require a change order under Section 9, except changes caused by delay to which Section 4.7 of the Agreement applies.

6.4 **Status Meetings.** The project managers shall meet weekly, in person or by video conference, during the Implementation Services. Prigil shall circulate a written status report before each meeting. The report shall cover progress against the Project Plan, open risks and issues, Defect status, and actions required of each party.

6.5 **Steering Committee.** A steering committee shall meet monthly during the Implementation Services to review overall progress and resolve escalated issues. The committee shall comprise each party's project manager and one senior executive of each party. Disputes not resolved by the steering committee are subject to Section 19.3 of the Agreement.

## 7. LICENSEE RESPONSIBILITIES

7.1 **Responsibilities.** In addition to its responsibilities under Section 3.5 of the Agreement, Licensee shall:

(a) make available subject-matter experts from production, inventory, menu planning and provisioning at each kitchen for discovery workshops and Acceptance testing, as scheduled in the Project Plan;

(b) provide timely access to legacy data extracts, and to the technical contacts for the ERP and accounts payable system and the barcode scanning hardware;

(c) use reasonable efforts to procure that its airline customers provide access to their flight schedule and passenger load feeds in the formats described in Exhibit A;

(d) provide workspace, network access and airport badging sponsorship for Prigil personnel working on site; and

(e) review and respond to Deliverables submitted for approval within the periods stated in this Statement of Work.

7.2 **Assumptions.** The Implementation Fees assume that:

(a) airline customer feeds will be provided in one of the standard formats listed in Exhibit A;

(b) Licensee's legacy data will be provided in delimited text or spreadsheet formats; and

(c) no more than four (4) airline customer specification libraries will require bespoke configuration.

If any assumption proves incorrect, either party may request a change order under Section 9.

## 8. TRAINING

8.1 **Included Training.** The Implementation Fees include:

(a) a five (5) day train-the-trainer program for up to twenty (20) Licensee super-users at the JFK kitchen;

(b) two (2) days of instructor-led end-user training at each of the BOS and PHL kitchens before Go-Live; and

(c) administrator training for up to six (6) Licensee system administrators.

8.2 **Scheduling.** Prigil shall schedule end-user training sessions within each kitchen's Operating Hours. Where Licensee requests, Prigil shall split sessions across shifts so that early-morning and evening production staff can attend.

8.3 **Materials.** Prigil shall provide training materials in editable electronic form. Licensee may copy and adapt them for its internal training purposes.

8.4 **Additional Training.** Additional instructor-led training is available at the Trainer rate in Section 4.4(d).

## 9. CHANGE ORDERS

9.1 **Procedure.** Changes to the Implementation Services, Deliverables, Specifications, Fees or Project Plan are subject to Section 4.6 of the Agreement. A party requesting a change shall submit a written change request describing the proposed change. Within ten (10) Business Days after receiving a change request, Prigil shall provide a written impact assessment. The assessment shall describe the effect of the change on scope, Fees, timeline and Specifications, and shall be priced at the rates in Section 4.4(d) where applicable.

9.2 **No Obligation.** Neither party is obliged to perform or pay for any change until a change order has been signed by authorized representatives of both parties.

## 10. GENERAL

10.1 **Agreement Terms.** Except as expressly stated in this Statement of Work, all terms of the Agreement apply to the Implementation Services and Deliverables under this Statement of Work.

10.2 **Notices.** Notices under this Statement of Work, including Readiness Notices and Rejection Notices, shall be given in accordance with Section 19.5 of the Agreement. A copy shall also be sent by e-mail to the other party's project manager.

10.3 **Amendment.** This Statement of Work may be amended only by a written instrument signed by authorized representatives of both parties, or by a change order under Section 9.

10.4 **Counterparts.** This Statement of Work may be executed in counterparts and by electronic signature in accordance with Section 19.15 of the Agreement.

## EXHIBIT A: DELIVERABLES AND INTERFACE FORMATS

A.1 **Deliverables.** The Deliverables are:

(a) the solution design document;

(b) the configured Core Platform for each kitchen;

(c) the airline flight schedule and passenger load interface;

(d) the ERP and accounts payable interface;

(e) the barcode scanning hardware interface;

(f) a data migration reconciliation report for each kitchen;

(g) end-user, super-user and administrator training materials;

(h) a cut-over plan for each kitchen; and

(i) a hypercare closure report for each kitchen.

A.2 **Standard Feed Formats.** The standard airline feed formats are:

(a) IATA SSIM schedule files;

(b) industry-standard passenger load messages delivered by SFTP or secure API; and

(c) airline-specific CSV schedules conforming to Prigil's published import template.

## EXHIBIT B: ACCEPTANCE CRITERIA

B.1 **Criteria.** The Core Platform meets the Acceptance Criteria if, during Acceptance testing at the JFK kitchen, all of the following are met:

(a) all Test Scripts designated critical execute with expected results;

(b) no Severity 1 or Severity 2 Defects (as defined in the Service Level Schedule) remain open;

(c) the flight schedule and passenger load interface processes five (5) consecutive days of live feeds without data loss;

(d) production plans and galley load lists are generated for a full day's scheduled departures within the processing times stated in the Specifications; and

(e) migrated master data reconciles to source records with an accuracy of at least 99.8%.

IN WITNESS WHEREOF, the parties have executed this Statement of Work as of the SOW Effective Date.

**PRIGIL SOFTWARE SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Okonkwo-Hale
Title: Chief Executive Officer
Date: November 3, 2025

**LAMEITH FLIGHT KITCHENS, INC.**

By: ______________________________
Name: Theresa M. Vaillancourt
Title: President and Chief Executive Officer
Date: November 3, 2025