# STATEMENT OF WORK NO. 1

**Kaidurt Concierge PMS Implementation and Subscription**

This Statement of Work No. 1 (this "**SOW**") is entered into as of March 2, 2025 (the "**SOW Effective Date**") by and between:

**Kaidurt Systems, Inc.**, a Delaware corporation with its principal place of business at 1801 Westlake Avenue North, Suite 600, Seattle, Washington 98109 ("**Licensor**"); and

**Steiton Hospitality Group, LLC**, a Delaware limited liability company with its principal place of business at 410 Park Avenue South, 14th Floor, New York, New York 10016 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## 1. RELATIONSHIP TO THE AGREEMENT

1.1 **Agreement.** This SOW is entered into under the Software License Agreement between Licensor and Licensee dated as of March 2, 2025 (the "**Agreement**"). It is the SOW referred to in the Agreement. Under Section 4.1 of the Agreement, this SOW is governed by and forms part of the Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this SOW have the meanings given to them in the Agreement. Section 1.2 of the Agreement applies to this SOW as if set out in full, with references to "this Agreement" read as references to this SOW where the context requires.

1.3 **Purpose.** This SOW describes the Licensed Properties, the implementation services Licensor will perform to deploy the Licensed Software at the Licensed Properties, the project timeline and milestones, the acceptance criteria for the purposes of Section 5 of the Agreement, the data migration procedures for the purposes of Section 4.7 of the Agreement, the Licensee responsibilities for the purposes of Section 4.6 of the Agreement, the Fees, and the Initial Term and Renewal Period.

1.4 **Licensed Software.** The Licensed Software deployed under this SOW is Kaidurt Concierge PMS (property management and direct-booking engine modules).

## 2. LICENSED PROPERTIES

2.1 **Licensed Properties.** The Licensed Properties as of the SOW Effective Date are the following twelve (12) hotel properties:

| No. | Property | Location | Guest Rooms |
|---|---|---|---|
| 1 | The Halden House | New York, New York | 118 |
| 2 | Steiton Gramercy | New York, New York | 94 |
| 3 | The Corliss | Boston, Massachusetts | 76 |
| 4 | Wrenfield Hotel | Philadelphia, Pennsylvania | 88 |
| 5 | The Ostrander | Washington, District of Columbia | 102 |
| 6 | Marlowe & Pike | Charleston, South Carolina | 54 |
| 7 | The Velloran | Savannah, Georgia | 61 |
| 8 | Steiton Wynwood | Miami, Florida | 110 |
| 9 | The Calderwood | Nashville, Tennessee | 83 |
| 10 | Hotel Ardency | Chicago, Illinois | 126 |
| 11 | The Brisling | Austin, Texas | 72 |
| 12 | Saltmarsh Inn | Portland, Maine | 41 |

2.2 **Changes.** Licensed Properties may be added or removed only by written agreement of the Parties in accordance with the definition of Licensed Properties in Section 1.1 of the Agreement. Any such written agreement shall state the effective date of the change and the resulting adjustment, if any, to the Fees under Section 5.

2.3 **Property Information.** Within ten (10) Business Days after the SOW Effective Date, Licensee shall provide Licensor with the information listed in Exhibit A for each Licensed Property.

## 3. SCOPE OF IMPLEMENTATION SERVICES

3.1 **Overview.** Licensor shall perform the implementation services described in this Section 3 (the "**Implementation Services**") to configure, integrate and deploy the Licensed Software for production use at each Licensed Property.

3.2 **Project Initiation.** Licensor shall:

(a) hold a project kickoff meeting of up to four (4) hours with Licensee's project manager and functional leads to confirm project scope, governance, timeline, communication plan and risk register;

(b) deliver a written project plan within ten (10) Business Days after the kickoff meeting, setting out tasks, owners, dependencies and dates consistent with the milestones in Section 4; and

(c) provision the hosted training and test environments of the Licensed Software within five (5) Business Days after the kickoff meeting.

3.3 **Discovery and Design.** Licensor shall conduct discovery workshops with Licensee's operations, front office, finance, reservations and revenue personnel, of up to twelve (12) hours in total, and shall deliver a written configuration design document describing, for each Licensed Property:

(a) property profile, room types, room numbers, room features and connecting-room relationships;

(b) rate plans, rate codes, packages, cancellation policies, deposit rules and guarantee types;

(c) market segments, source codes and channel codes;

(d) folio structure, transaction codes, taxes, fees and routing rules;

(e) user roles, permissions and approval workflows;

(f) night audit procedures and end-of-day reports; and

(g) direct-booking engine configuration, including branding, booking flow, room and rate display, promotional codes and confirmation communications.

Licensee shall review the configuration design document and either approve it or provide written comments within ten (10) Business Days after receipt. Licensor shall revise the document to address Licensee's reasonable comments and resubmit it within five (5) Business Days.

3.4 **Configuration.** Licensor shall configure the Licensed Software in the test environment and, following Licensee's approval of system testing under Section 3.7, in the Production Environment, in each case in accordance with the approved configuration design document.

3.5 **Direct-Booking Engine.** Licensor shall configure and deploy a branded direct-booking engine for each Licensed Property and a multi-property search page for Licensee's portfolio. Licensor shall provide the embed code and technical guidance needed for Licensee's website vendor to connect Licensee's websites to the direct-booking engine, and shall support Licensee's website vendor during integration testing.

3.6 **Interfaces.** Licensor shall configure, test and deploy the following interfaces between the Licensed Software and the third-party systems used at the Licensed Properties, through the application programming interfaces described in the Documentation:

(a) payment gateway and card tokenization services designated by Licensee;

(b) electronic door lock systems in use at each Licensed Property;

(c) telephone and call accounting (PBX) systems in use at each Licensed Property; and

(d) a general ledger export to Licensee's corporate accounting system, in the file format specified in the configuration design document.

Licensee is responsible for procuring the cooperation of its third-party system vendors and for any fees those vendors charge Licensee for interface licenses or certification.

3.7 **System Testing.** Licensor shall perform system testing of the configured Licensed Software and interfaces in the test environment and shall deliver a test summary report to Licensee identifying the test scripts executed, results and any open defects with their severity and planned resolution.

3.8 **Training.** Licensor shall provide:

(a) a train-the-trainer program of up to five (5) days, delivered on site at a Licensed Property in New York, New York, for up to twenty-four (24) Licensee trainers;

(b) remote administrator training of up to two (2) days for Licensee's systems administrators;

(c) remote finance and night audit training of up to one (1) day; and

(d) access to Licensor's online training library for the Licensed Software for all Authorized Users for the Term.

3.9 **Cutover and Go-Live Support.** Licensor shall prepare a cutover plan for each Licensed Property and, for each go-live wave described in Section 4.2, shall provide on-site go-live support at each Licensed Property in the wave for not less than three (3) consecutive days beginning on the property's cutover date, together with remote support from Licensor's implementation team.

3.10 **Hypercare.** For thirty (30) days following the cutover of the final go-live wave, Licensor shall provide dedicated hypercare support from its implementation team, including a daily status call during the first ten (10) Business Days and priority handling of all implementation-related issues, in addition to the support provided under the Quality Agreement.

3.11 **Out of Scope.** The following are outside the scope of this SOW unless added by a change order under Section 4.2 of the Agreement: (a) custom software development or modification of the Licensed Software; (b) interfaces other than those listed in Section 3.6; (c) redesign of Licensee's websites; (d) hardware procurement, network cabling or workstation installation at the Licensed Properties; and (e) migration of data other than as described in Section 8.

## 4. PROJECT TIMELINE AND MILESTONES

4.1 **Milestones.** Licensor shall use commercially reasonable efforts to achieve the following milestones by the target dates shown:

| Milestone | Target Date |
|---|---|
| M1 – Project kickoff | March 17, 2025 |
| M2 – Project plan delivered | March 31, 2025 |
| M3 – Configuration design document approved | April 18, 2025 |
| M4 – Configuration and interfaces complete in test environment | May 9, 2025 |
| M5 – System testing complete; test summary report delivered | May 16, 2025 |
| M6 – Train-the-trainer program complete | May 23, 2025 |
| M7 – Go-live wave 1 cutover | June 2, 2025 |
| M8 – Go-live wave 2 cutover; Licensed Software submitted for acceptance testing under Section 5.1 of the Agreement | June 9, 2025 |
| M9 – End of hypercare | July 9, 2025 |

4.2 **Go-Live Waves.** The Licensed Properties shall be cut over in two waves:

(a) **Wave 1:** The Halden House, Steiton Gramercy, The Corliss, Wrenfield Hotel, The Ostrander and Saltmarsh Inn; and

(b) **Wave 2:** Marlowe & Pike, The Velloran, Steiton Wynwood, The Calderwood, Hotel Ardency and The Brisling.

4.3 **Dependencies.** Target dates assume timely performance of the Licensee responsibilities in Section 9 and timely cooperation of Licensee's third-party system vendors. Section 4.6 of the Agreement applies to any delay caused by Licensee's failure to perform its responsibilities. Licensor shall promptly notify Licensee's project manager of any expected delay to a milestone, its cause and a proposed recovery plan.

4.4 **Blackout Dates.** Neither Party shall schedule a cutover at any Licensed Property on a Friday, Saturday or the day before a public holiday, or on any date identified by Licensee in the project plan as a high-occupancy date for that property.

## 5. FEES AND INVOICING

5.1 **Annual Subscription Fee.** In consideration of the license to the Licensed Software and the hosting, support and maintenance Services, Licensee shall pay Licensor an annual subscription fee of $486,000 for the twelve (12) Licensed Properties listed in Section 2.1, equivalent to $40,500 per Licensed Property per contract year. The annual subscription fee includes hosting of the Production Environment and the training and test environments, all Updates, help desk support and the service commitments in the Quality Agreement.

5.2 **Commencement and Invoicing of Subscription Fees.** The annual subscription fee commences on the Go-Live Date. Licensor shall invoice the annual subscription fee annually in advance, on the Go-Live Date and on each anniversary of the Go-Live Date during the Term. No subscription fee is payable for any period before the Go-Live Date.

5.3 **Contract Year.** In this SOW and the Quality Agreement, "**contract year**" means each period of twelve (12) months beginning on the Go-Live Date or on an anniversary of the Go-Live Date.

5.4 **Implementation Fee.** Licensee shall pay Licensor a fixed fee of $164,000 for the Implementation Services (the "**Implementation Fee**"), invoiced on achievement of the following milestones:

| Milestone | Percentage | Amount |
|---|---|---|
| M3 – Configuration design document approved | 25% | $41,000 |
| M5 – System testing complete | 25% | $41,000 |
| M8 – Go-live wave 2 cutover | 25% | $41,000 |
| Signature of the Go-Live Acceptance Certificate under Section 5.3 of the Agreement | 25% | $41,000 |

The Implementation Fee is the implementation Fee under this SOW for the purposes of Section 5.2 of the Agreement.

5.5 **Added and Removed Properties.** The annual subscription fee for any Licensed Property added under Section 2.2 shall be $40,500 per contract year, prorated from the effective date of the addition to the next anniversary of the Go-Live Date and invoiced on that effective date. Implementation services for any added property shall be quoted by Licensor and agreed in the written agreement adding the property. Any reduction in the annual subscription fee for a removed property shall be as set out in the written agreement removing the property.

5.6 **Fees for Renewal Terms.** For the purposes of Section 14.3 of the Agreement, the annual subscription fee for each contract year of a Renewal Term shall be the annual subscription fee in effect under this Section 5 at the end of the immediately preceding contract year, unless the Parties agree otherwise in writing.

5.7 **Professional Services Rates.** Services requested by Licensee outside the scope of this SOW, including transition assistance under Section 16.2 of the Agreement, shall be charged at the following rates unless a change order states otherwise:

| Role | Hourly Rate |
|---|---|
| Solution Architect | $245 |
| Senior Implementation Consultant | $210 |
| Implementation Consultant | $175 |
| Integration Engineer | $225 |
| Trainer | $150 |

These rates are Licensor's then-current professional services rates for the period of eighteen (18) months after the SOW Effective Date. Licensor may revise these rates thereafter on sixty (60) days' prior written notice, by no more than five percent (5%) in any twelve (12) month period.

5.8 **Expenses.** Travel and out-of-pocket expenses for on-site Implementation Services under Sections 3.8(a) and 3.9 are reimbursable in accordance with Section 6.6 of the Agreement, up to a total of $28,000 for this SOW without further approval. Licensor shall invoice expenses monthly in arrears with supporting receipts.

5.9 **Payment Terms.** Sections 6.2 through 6.7 of the Agreement apply to all Fees and expenses under this SOW.

## 6. TERM

6.1 **Initial Term: 36 months from the Go-Live Date.**

6.2 **Renewal Period: sixty (60) months.**

6.3 **SOW Term.** This SOW takes effect on the SOW Effective Date and remains in effect for the Term, subject to Section 14.4 of the Agreement.

## 7. ACCEPTANCE CRITERIA

7.1 **Acceptance Criteria.** For the purposes of Section 5 of the Agreement, the Licensed Software materially conforms to the acceptance criteria when, at each Licensed Property, all of the following are met:

(a) Authorized Users can create, modify, cancel and search reservations, including group blocks and multi-room reservations;

(b) Authorized Users can perform check-in, room assignment, room moves and check-out, including split folios and payment by each configured tender type;

(c) rates, packages, taxes and fees calculate in accordance with the approved configuration design document;

(d) night audit completes successfully for three (3) consecutive business dates, and the end-of-day reports listed in the configuration design document generate correctly;

(e) the direct-booking engine accepts bookings for each room type and rate plan configured for direct sale, processes payment through the payment gateway, and creates the corresponding reservation in the Licensed Software;

(f) each interface listed in Section 3.6 operates in accordance with the test scripts in the test summary report;

(g) the migrated data meets the validation thresholds in Section 8.4; and

(h) there are no open Priority 1 or Priority 2 defects, and no more than ten (10) open Priority 3 defects across all Licensed Properties, each with an agreed remediation date.

7.2 **Priority Classification.** For the purposes of Section 7.1(h), defects are classified using the Priority Levels in Section 4.2 of the Quality Agreement.

7.3 **Acceptance Testing.** Licensee shall conduct acceptance testing during the Acceptance Period in accordance with Section 5.1 of the Agreement, using test scripts prepared by Licensee with Licensor's reasonable assistance. Licensor shall make knowledgeable personnel available throughout the Acceptance Period to assist with testing and to address reported nonconformities.

## 8. DATA MIGRATION

8.1 **Scope.** Licensor shall migrate the following data from Licensee's legacy systems to the Licensed Software for each Licensed Property: (a) future reservations, including deposits and guarantee information; (b) guest profiles with stay history for the thirty-six (36) months before cutover; (c) company and travel agent profiles; (d) open group blocks; and (e) open accounts receivable balances. Payment card data shall be migrated only in tokenized form through the payment gateway designated by Licensee.

8.2 **Data Extraction.** Licensee shall provide data extracts from its legacy systems in the format specified in Licensor's data template, which Licensor shall deliver to Licensee within five (5) Business Days after the kickoff meeting.

8.3 **Mapping.** Licensor shall prepare a written data mapping document identifying, for each migrated data element, the source field, the target field in the Licensed Software and any transformation rule. Licensee shall approve the data mapping document, or provide written comments, within five (5) Business Days after receipt.

8.4 **Validation.** Licensor shall perform at least two (2) trial migrations in the test environment before cutover. For each trial migration and for the production migration at each Licensed Property, Licensor shall deliver a reconciliation report comparing record counts and control totals between the source extract and the Licensed Software. A migration is validated when: (a) record counts for future reservations, group blocks and accounts receivable balances match the source extract exactly; (b) the total value of deposits and accounts receivable balances matches the source extract exactly; and (c) at least ninety-nine percent (99%) of guest, company and travel agent profiles are migrated without error, with all exceptions listed in the reconciliation report.

8.5 **Cutover Migration.** Licensor shall perform the production migration for each Licensed Property within the cutover window agreed in the cutover plan, and shall complete a delta migration of reservations created or changed in the legacy systems after the initial production extract.

8.6 **Source Data.** Section 4.7 of the Agreement applies to the accuracy and completeness of source data provided by Licensee.

## 9. LICENSEE RESPONSIBILITIES

9.1 **Responsibilities.** For the purposes of Section 4.6 of the Agreement, Licensee shall:

(a) appoint a project manager with authority to make day-to-day project decisions and make that person available for at least twenty (20) hours per week during the implementation;

(b) make its functional leads available for discovery workshops, design reviews and acceptance testing in accordance with the project plan;

(c) provide the property information listed in Exhibit A within the period in Section 2.3;

(d) provide data extracts and approve the data mapping document within the periods in Section 8;

(e) procure the cooperation of its third-party system vendors for the interfaces in Section 3.6 and of its website vendor for Section 3.5;

(f) ensure that each Licensed Property has internet connectivity, workstations, printers and other equipment meeting the minimum technical requirements in the Documentation at least ten (10) Business Days before its cutover date;

(g) make its trainers available for the train-the-trainer program and deliver end-user training to its Authorized Users before cutover;

(h) provide Licensor's on-site personnel with reasonable workspace and network access at the Licensed Properties; and

(i) perform acceptance testing within the Acceptance Period.

9.2 **Decisions.** Licensee shall provide decisions and approvals requested by Licensor within the periods stated in this SOW or, where no period is stated, within five (5) Business Days after the request.

## 10. PROJECT GOVERNANCE

10.1 **Project Managers.** The project managers under Section 4.3 of the Agreement are:

Licensor: Tobias Rennick, Director of Implementation Services, trennick@kaidurt.com

Licensee: Priya Lindqvist, Director of Guest Experience Systems, plindqvist@steitonhospitality.com

10.2 **Status Reporting.** Licensor's project manager shall deliver a written status report to Licensee's project manager each week during the implementation, covering progress against the project plan, milestones achieved, upcoming activities, open issues and risks, and pending decisions required from Licensee.

10.3 **Steering Committee.** The Parties shall establish a steering committee consisting of each Party's project manager and one senior executive from each Party. The steering committee shall meet every two (2) weeks during the implementation, and otherwise at either Party's request, to review project status, resolve escalated issues and approve material changes to the project plan.

10.4 **Issue Escalation.** Issues that the project managers cannot resolve within five (5) Business Days shall be escalated to the steering committee. Issues that the steering committee cannot resolve within ten (10) Business Days are subject to Section 19.4 of the Agreement.

10.5 **Change Control.** Changes to this SOW are subject to Section 4.2 of the Agreement. Each change order shall reference this SOW and state the change in scope, any change to the milestones in Section 4 and any change to the Fees.

## 11. ASSUMPTIONS

11.1 **Assumptions.** Licensor's Fees and timeline in this SOW are based on the following assumptions:

(a) the Licensed Properties and guest room counts are as stated in Section 2.1;

(b) each Licensed Property uses one (1) electronic door lock system and one (1) PBX system, each with an interface certified by Licensor as of the SOW Effective Date;

(c) Licensee's rate structures can be configured using the standard functionality of the Licensed Software described in the Documentation;

(d) data extracts are provided in Licensor's data template and require no more than two (2) trial migrations; and

(e) all Implementation Services other than those described in Sections 3.8(a) and 3.9 are performed remotely.

11.2 **Effect of Assumptions.** If any assumption in Section 11.1 proves materially inaccurate, either Party may request a change order under Section 4.2 of the Agreement to address the resulting effect on the scope, timeline or Fees.

## 12. GENERAL

12.1 **Notices.** Notices under this SOW shall be given in accordance with Section 18 of the Agreement, to the addresses set out in Section 18.2 of the Agreement. Status reports, project plans, design documents and other project deliverables are operational communications under Section 18.3 of the Agreement.

12.2 **Governing Law and Forum.** Sections 19.1, 19.2 and 19.3 of the Agreement apply to this SOW and to all claims arising out of or relating to it.

12.3 **Confidentiality.** The terms of this SOW and all project deliverables are Confidential Information under Section 13 of the Agreement. Licensee Data contained in data extracts and migration files is subject to Section 9 of the Agreement and the DPA.

12.4 **Severability.** Section 19.13 of the Agreement applies to this SOW.

12.5 **Counterparts; Electronic Signatures.** This SOW may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are binding as originals.

## EXHIBIT A – PROPERTY INFORMATION

For each Licensed Property, Licensee shall provide:

1. Legal entity operating the property, tax registration numbers and applicable occupancy, sales and other lodging taxes.
2. Room inventory, including room numbers, room types, bed configurations, accessibility features and connecting rooms.
3. Current rate plans, packages, cancellation and deposit policies, and seasonal calendars.
4. Market segment, source and channel code structures currently in use.
5. Chart of accounts and transaction code mapping for the general ledger export.
6. Details of the payment gateway, door lock system and PBX system in use, including vendor contacts and version numbers.
7. Organizational structure and list of intended Authorized Users with their roles.
8. Brand guidelines, logos, imagery and content for the direct-booking engine.
9. Network and workstation inventory for the front desk and back office.
10. Known high-occupancy dates during the implementation period.

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**KAIDURT SYSTEMS, INC.**

By: ______________________________
Name: Marisol Vantreese
Title: Chief Executive Officer
Date: March 2, 2025

**STEITON HOSPITALITY GROUP, LLC**

By: ______________________________
Name: Desmond Arkwright
Title: President and Chief Operating Officer
Date: March 2, 2025