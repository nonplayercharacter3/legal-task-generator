# STATEMENT OF WORK NO. 1

## VamuxRoute Implementation at the Exhibit A Facilities

This Statement of Work No. 1 (this **"Statement of Work"** or this **"SOW"**) is entered into as of May 1, 2025 (the **"SOW Effective Date"**) by and between:

**VAMUX SOFTWARE, INC.**, a Delaware corporation with its principal place of business at 2200 Brandywine Parkway, Suite 410, Wilmington, Delaware 19803 (**"Licensor"**); and

**RILESK LINEN SERVICES, INC.**, a Delaware corporation with its principal place of business at 1150 Key Industrial Drive, Baltimore, Maryland 21226 (**"Licensee"**).

Licensor and Licensee are each referred to in this Statement of Work as a **"Party"** and together as the **"Parties."**

## 1. BACKGROUND AND RELATIONSHIP TO THE LICENSE AGREEMENT

1.1 **License Agreement.** This Statement of Work is entered into under the Software License Agreement dated as of May 1, 2025 between Licensor and Licensee (the **"License Agreement"**). It is a Statement of Work for purposes of Section 3.2 of the License Agreement and is governed by the License Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this Statement of Work have the meanings given in the License Agreement. References to Sections are to sections of this Statement of Work unless they refer expressly to the License Agreement or another document.

1.3 **Purpose.** This Statement of Work describes the Professional Services that Licensor will perform to implement the Software at the four industrial laundry plants listed in Exhibit A to the License Agreement as of the SOW Effective Date (each, an **"Implementation Facility"**):

| No. | Facility Name | Address |
|---|---|---|
| 1 | Rilesk Baltimore Plant | 1150 Key Industrial Drive, Baltimore, Maryland 21226 |
| 2 | Rilesk New Castle Plant | 400 Commons Boulevard, New Castle, Delaware 19720 |
| 3 | Rilesk Camden Plant | 2711 Federal Street, Camden, New Jersey 08105 |
| 4 | Rilesk Allentown Plant | 6380 Tilghman Street, Allentown, Pennsylvania 18106 |

## 2. SCOPE OF SERVICES

2.1 **Overview.** Licensor shall plan, configure, migrate data to, test, validate and deploy the Software modules listed in Part 1 of Exhibit B to the License Agreement at each Implementation Facility, and shall train Licensee's Authorized Users, in each case as described in this Section 2 (the **"Implementation Services"**).

2.2 **Project Initiation and Planning.** Licensor shall:

(a) conduct a project kickoff meeting with Licensee's project team within ten (10) business days after the SOW Effective Date;

(b) prepare and deliver a detailed project plan identifying tasks, dependencies, responsible persons and target dates for each phase and each Implementation Facility (the **"Project Plan"**);

(c) establish a project governance structure, including the status meetings and steering committee described in Section 6; and

(d) maintain a risks, actions, issues and decisions log throughout the project and make it available to Licensee through a shared project workspace.

2.3 **Discovery and Process Design.** Licensor shall conduct on-site discovery workshops at each Implementation Facility to document Licensee's current operating processes for soil receiving and sort, wash aisle staging, finishing and pack-out, linen inventory and par management, route planning and dispatch, proof of delivery and customer service. Based on those workshops, Licensor shall prepare a future-state process design document describing how each process will be performed using the Software (the **"Process Design Document"**).

2.4 **Configuration.** Licensor shall configure the production instance and the non-production test instance provisioned under Section 3.1 of the License Agreement in accordance with the approved Process Design Document. Configuration includes:

(a) plant structures for each Implementation Facility, including production stages, wash equipment and finishing station identifiers;

(b) linen category codes, soil classifications and product catalogs;

(c) customer account structures, delivery addresses and initial par levels;

(d) route, vehicle and driver master data and route planning parameters;

(e) user roles, permissions and Access Credentials for Authorized Users;

(f) standard dashboards and reports in the VamuxRoute Analytics module, together with up to twenty (20) custom reports specified by Licensee during discovery; and

(g) customer portal settings for the customer portal module under Section 2.3 of the License Agreement.

Licensor shall document the approved configuration in a written configuration specification for each Implementation Facility (each, a **"Configuration Specification"**).

2.5 **Data Migration.** Licensor shall migrate the following data from Licensee's existing plant and route management systems and spreadsheets into the Software:

(a) customer master records, including names, delivery addresses, account identifiers and contract par levels;

(b) open customer orders and standing delivery schedules;

(c) route definitions, stop sequences and service windows;

(d) linen inventory balances by customer and linen category as of the cutover date; and

(e) RFID tag and barcode registries for linen items in circulation.

Licensor shall perform up to two (2) trial migrations for each Implementation Facility before the final cutover migration. Licensee shall provide extracts of source data in a format reasonably specified by Licensor and shall be responsible for cleansing source data before extraction. Licensor shall deliver a reconciliation report after each trial and final migration comparing record counts and control totals between the source data and the Software.

2.6 **Equipment and Peripheral Setup.** Licensor shall configure the Software to communicate with the RFID readers, barcode scanners, label printers and scales at each Implementation Facility that are listed as supported in the Documentation, and shall test each connection in the non-production test instance and on site. Licensee remains responsible for procuring, installing and maintaining that equipment and the network at each Implementation Facility in accordance with Section 4.3 of the License Agreement.

2.7 **Testing.** Licensor shall:

(a) perform system testing of the configured Software against the Configuration Specification;

(b) prepare user acceptance test scripts covering the end-to-end processes in the Process Design Document and deliver them to Licensee for approval at least ten (10) business days before user acceptance testing begins;

(c) support Licensee's execution of user acceptance testing in the non-production test instance; and

(d) record and track all defects identified during testing in accordance with Section 9 of the Quality Agreement.

2.8 **Validation.** Before Licensee begins production use of the Software at each Implementation Facility, Licensor shall perform initial Validation in accordance with Section 5 of the Quality Agreement, including delivery of a Validation plan under Section 5.2 of the Quality Agreement and a Validation report under Section 5.3 of the Quality Agreement.

2.9 **Training.** Licensor shall provide:

(a) administrator training for up to eight (8) Licensee administrators, delivered remotely in up to four (4) sessions;

(b) train-the-trainer instruction at each Implementation Facility for up to six (6) Licensee super users per Implementation Facility, covering plant production, linen tracking, route planning and reporting;

(c) driver mobile application training at each Implementation Facility, delivered in sessions scheduled around route departure times, for all route drivers based at that Implementation Facility; and

(d) customer portal orientation materials that Licensee may distribute to its customers.

Licensor shall provide training materials in electronic form, and Licensee may reproduce them for internal training purposes.

2.10 **Cutover and Go-Live.** For each Implementation Facility, Licensor shall prepare a cutover plan, perform the final data migration, confirm readiness against the go-live criteria in Section 5.3, and provide on-site support during the first five (5) production days following go-live.

2.11 **Hypercare.** For two (2) weeks following go-live at each Implementation Facility (the **"Hypercare Period"**), Licensor shall provide a dedicated support team, hold daily stabilization calls with Licensee's site lead, and prioritize resolution of defects affecting the Implementation Facility. At the end of each Hypercare Period, Licensor shall transition the Implementation Facility to standard support under Section 5 of the License Agreement and the Service Level Schedule.

## 3. OUT OF SCOPE

3.1 **Excluded Services.** The following are not part of the Implementation Services and, if requested, will be provided only under a separate Statement of Work or a change order under Section 3.6 of the License Agreement:

(a) the design, development, testing and deployment of the integration between the Software and Licensee's automated chemical dosing systems, which the Parties address in a separate letter agreement;

(b) integration with Licensee's enterprise resource planning, accounting, payroll or human resources systems;

(c) development of new Software functionality or custom code, other than configuration and the custom reports described in Section 2.4(f);

(d) migration of historical transactional data beyond that described in Section 2.5;

(e) implementation of the Software at any plant other than the Implementation Facilities;

(f) procurement, installation or repair of network equipment, mobile devices, RFID readers, scanners, printers or scales; and

(g) cleansing or correction of Licensee's source data.

## 4. DELIVERABLES

4.1 **Deliverables.** Licensor shall deliver the following deliverables (each, a **"Deliverable"**):

| Ref. | Deliverable | Section |
|---|---|---|
| D-1 | Project Plan | 2.2(b) |
| D-2 | Process Design Document | 2.3 |
| D-3 | Configuration Specification for each Implementation Facility | 2.4 |
| D-4 | Data migration reconciliation reports | 2.5 |
| D-5 | User acceptance test scripts | 2.7(b) |
| D-6 | Validation plan and Validation report for each Implementation Facility | 2.8 |
| D-7 | Training materials | 2.9 |
| D-8 | Cutover plan for each Implementation Facility | 2.10 |
| D-9 | Hypercare closure report for each Implementation Facility | 2.11 |

4.2 **Ownership.** Ownership of the Deliverables is governed by Section 9.2 of the License Agreement. Configurations of the Software are licensed to Licensee as part of the Software under Section 2.1 of the License Agreement. The Process Design Document, the data migration reconciliation reports and other documents prepared specifically for Licensee that contain Licensee Data become the property of Licensee upon payment in full of the applicable fees.

## 5. MILESTONES, SCHEDULE AND ACCEPTANCE

5.1 **Milestones.** Licensor shall use commercially reasonable efforts to achieve the following milestones by the target dates stated below. Target dates are estimates and will be refined in the Project Plan.

| Milestone | Description | Target Date |
|---|---|---|
| M1 | Project kickoff completed; Project Plan accepted | May 30, 2025 |
| M2 | Process Design Document accepted | July 11, 2025 |
| M3 | Configuration complete and system testing passed for all Implementation Facilities | August 29, 2025 |
| M4 | Go-live at Rilesk Baltimore Plant | October 6, 2025 |
| M5 | Go-live at Rilesk New Castle Plant | November 3, 2025 |
| M6 | Go-live at Rilesk Camden Plant | January 12, 2026 |
| M7 | Go-live at Rilesk Allentown Plant | February 9, 2026 |
| M8 | Final Hypercare Period completed; project closure | February 27, 2026 |

5.2 **Acceptance Procedure.** For purposes of Section 3.5 of the License Agreement, the following acceptance procedure applies to each Deliverable and each milestone:

(a) Licensor shall deliver the Deliverable, or notify Licensee in writing that a milestone has been achieved, together with any supporting test results.

(b) Within ten (10) business days after receipt, Licensee shall either confirm acceptance in writing or deliver a written notice describing in reasonable detail each material nonconformity with the applicable specification, the Process Design Document, the Configuration Specification or the acceptance criteria in this Statement of Work.

(c) If Licensee delivers a nonconformity notice, Licensor shall correct the nonconformities and resubmit the Deliverable or milestone, and this Section 5.2 shall apply again.

(d) If Licensee does not respond within the ten (10) business day period, the Deliverable or milestone is deemed accepted.

(e) Licensee's production use of the Software at an Implementation Facility, other than during a supervised go-live under Section 2.10, constitutes acceptance of the go-live milestone for that Implementation Facility.

5.3 **Go-Live Criteria.** Go-live at an Implementation Facility may proceed only when each of the following has been satisfied, as confirmed in writing by both Parties' project managers:

(a) user acceptance testing for that Implementation Facility has been completed with no open defect classified as Severity 1 or Severity 2 under the Service Level Schedule;

(b) the Validation report for that Implementation Facility has been delivered under Section 2.8;

(c) the final data migration reconciliation report shows no unreconciled variance above the thresholds agreed in the Project Plan;

(d) Licensee's super users and route drivers based at that Implementation Facility have completed the applicable training; and

(e) Licensee has confirmed that the equipment and network at that Implementation Facility meet the minimum requirements in Part 2 of Exhibit B to the License Agreement.

5.4 **Rescheduling.** Either Party may request to reschedule a go-live date to avoid a peak operating period or to address an unmet go-live criterion. The project managers shall agree on any revised date in writing. A rescheduling that does not change the scope of the Implementation Services or the fees does not require a change order.

## 6. PROJECT GOVERNANCE AND PERSONNEL

6.1 **Project Managers.** Each Party shall designate a project manager with authority to make day-to-day decisions on its behalf under this Statement of Work. The initial project managers are:

| Party | Name | Title |
|---|---|---|
| Licensor | Owen R. Castellano | Senior Implementation Manager |
| Licensee | Elena M. Kurowski | Director, Plant Systems |

Licensee's project manager is the project manager designated under Section 4.4 of the License Agreement. Either Party may replace its project manager by written notice to the other Party, and Licensor's replacement of personnel is subject to Section 3.3 of the License Agreement.

6.2 **Licensor Team.** Licensor shall staff the project with a project manager, a solution architect, at least two (2) implementation consultants, a data migration specialist and a trainer, together with additional personnel as reasonably necessary to meet the Project Plan.

6.3 **Status Meetings.** The project managers shall hold weekly status meetings, by videoconference unless otherwise agreed. Licensor shall circulate a written status report before each meeting covering progress against the Project Plan, upcoming tasks, open risks and issues, and hours consumed against the estimates in Section 7.

6.4 **Steering Committee.** A steering committee consisting of a senior executive of each Party and both project managers shall meet monthly to review overall progress, resolve escalated issues and approve material changes to the Project Plan. Disputes not resolved by the steering committee shall be resolved in accordance with Section 16.3 of the License Agreement.

6.5 **Site Rules.** Licensor personnel working at any Implementation Facility shall comply with Section 3.4 of the License Agreement. Licensee shall provide Licensor with its written site rules for each Implementation Facility before Licensor personnel first attend that Implementation Facility.

## 7. FEES AND PAYMENT

7.1 **Fixed Fee.** Licensee shall pay Licensor a fixed fee of One Hundred Eighty-Six Thousand U.S. Dollars ($186,000) for the Implementation Services described in Sections 2.2 through 2.11 (the **"Fixed Fee"**), payable on acceptance of the milestones set out below:

| Milestone | Portion of Fixed Fee | Amount |
|---|---|---|
| M1 | 10% | $18,600 |
| M2 | 15% | $27,900 |
| M3 | 20% | $37,200 |
| M4 | 15% | $27,900 |
| M5 | 10% | $18,600 |
| M6 | 10% | $18,600 |
| M7 | 10% | $18,600 |
| M8 | 10% | $18,600 |
| **Total** | **100%** | **$186,000** |

7.2 **Time and Materials Services.** Services performed under an executed change order on a time-and-materials basis shall be charged at the following hourly rates, which remain fixed for the term of this Statement of Work:

| Role | Hourly Rate |
|---|---|
| Project Manager | $215 |
| Solution Architect | $245 |
| Implementation Consultant | $185 |
| Data Migration Specialist | $195 |
| Trainer | $160 |

Time-and-materials services shall be invoiced monthly in arrears in accordance with Section 6.2 of the License Agreement, with supporting time records by individual, date and task.

7.3 **Expenses.** Licensee shall reimburse Licensor for travel and lodging expenses incurred in performing on-site Implementation Services only in accordance with Section 6.3 of the License Agreement. Licensor shall invoice approved expenses monthly in arrears with copies of receipts. Licensor estimates that expenses will not exceed Twenty-Two Thousand U.S. Dollars ($22,000) for the project, and shall notify Licensee in writing before incurring expenses that would cause that estimate to be exceeded.

7.4 **Invoicing and Payment.** Licensor shall invoice each milestone payment upon acceptance of the corresponding milestone. Payment terms, disputed invoices, late payment and taxes are governed by Sections 6.4 through 6.7 of the License Agreement.

7.5 **Subscription Fees.** The fees in this Section 7 are in addition to, and do not include, the Monthly Subscription Fees payable under Section 6.1 of the License Agreement.

## 8. LICENSEE RESPONSIBILITIES

8.1 **General.** Licensee shall perform the following responsibilities, in addition to its obligations under Section 4.4 of the License Agreement:

(a) make available knowledgeable plant, route and customer service personnel for discovery workshops, design reviews and testing, on the schedule set out in the Project Plan;

(b) review and respond to each Deliverable within the period stated in Section 5.2;

(c) provide source data extracts for migration in accordance with Section 2.5 and cleanse that data before extraction;

(d) execute user acceptance testing using the approved test scripts, with Licensee personnel;

(e) ensure that equipment and network at each Implementation Facility meet the minimum requirements in Part 2 of Exhibit B to the License Agreement before system testing begins for that Implementation Facility;

(f) provide Licensor personnel with workspace, network access and safety orientation at each Implementation Facility during on-site work; and

(g) communicate the implementation to its customers and arrange customer participation in customer portal onboarding.

8.2 **Delays.** If Licensee's failure to perform a responsibility in Section 8.1 delays Licensor's performance, Licensor shall promptly notify Licensee in writing, describing the failure and its expected impact. The affected target dates shall be extended by a period reasonably corresponding to the delay. If the delay causes Licensor to incur additional effort, the Parties shall address that effort through a change order under Section 3.6 of the License Agreement.

## 9. ASSUMPTIONS

9.1 The Implementation Services and the Fixed Fee are based on the following assumptions. If any assumption proves materially incorrect, either Party may request a change order under Section 3.6 of the License Agreement.

(a) Each Implementation Facility uses substantially the same production, linen tracking and route processes, so that a single Process Design Document can be applied to all Implementation Facilities with plant-specific variations documented in the Configuration Specifications.

(b) Licensee's source data for each Implementation Facility can be extracted into delimited text or spreadsheet files using Licensee's existing systems.

(c) The aggregate number of active customer accounts across the Implementation Facilities does not exceed 650, and the aggregate number of active delivery routes does not exceed 120.

(d) The equipment at each Implementation Facility consists of models listed as supported in the Documentation.

(e) Training sessions at each Implementation Facility will be scheduled on consecutive business days during Licensee's regular operating hours, except for driver training under Section 2.9(c).

(f) Licensee will make decisions on design and configuration questions within five (5) business days after Licensor raises them, unless the Project Plan provides otherwise.

## 10. WARRANTY AND REMEDIES

10.1 **Services Warranty.** The Implementation Services are subject to the services warranty in Section 9.6 of the License Agreement.

10.2 **Defect Correction.** Defects in the configured Software identified during testing, Validation or a Hypercare Period shall be corrected by Licensor at no additional charge, and after the applicable Hypercare Period shall be addressed in accordance with Section 5 of the License Agreement and the Service Level Schedule.

## 11. TERM AND TERMINATION

11.1 **Term.** This Statement of Work commences on the SOW Effective Date and continues until acceptance of milestone M8, unless terminated earlier in accordance with this Section 11 or the License Agreement.

11.2 **Termination for Convenience.** Licensee may terminate this Statement of Work for convenience on thirty (30) days' written notice to Licensor. Upon any such termination, Licensee shall pay (a) the portion of the Fixed Fee attributable to milestones accepted before the effective date of termination, (b) for work performed toward the next milestone, an amount calculated at the rates in Section 7.2 for hours actually worked, not to exceed the portion of the Fixed Fee allocated to that milestone, and (c) reimbursable expenses incurred before the effective date of termination.

11.3 **Effect on License Agreement.** Termination or completion of this Statement of Work does not terminate the License Agreement. Section 12.4 of the License Agreement applies to this Statement of Work upon expiration or termination of the License Agreement.

## 12. GENERAL

12.1 **Change Orders.** Changes to the scope, Deliverables, milestones or fees under this Statement of Work are effective only if set out in a change order executed in accordance with Section 3.6 of the License Agreement.

12.2 **Confidentiality.** The terms of this Statement of Work and all information exchanged under it are subject to Section 8 of the License Agreement.

12.3 **Non-Solicitation.** Section 17.11 of the License Agreement applies to the personnel performing this Statement of Work.

12.4 **Notices.** Notices under this Statement of Work shall be given in accordance with Section 17.1 of the License Agreement. Routine project communications may be given by email between the project managers.

12.5 **Counterparts; Electronic Signatures.** This Statement of Work may be executed in counterparts, and signatures delivered by PDF, DocuSign or other electronic means are deemed original signatures, in each case in accordance with Section 17.14 of the License Agreement.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have caused this Statement of Work No. 1 to be executed by their duly authorized representatives as of the SOW Effective Date.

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

### RESPONSIBILITY MATRIX

R = Responsible; A = Approves; C = Consulted; I = Informed

| Activity | Licensor | Licensee |
|---|---|---|
| Project Plan | R | A |
| Discovery workshops | R | C |
| Process Design Document | R | A |
| Configuration of production and test instances | R | C |
| Source data extraction and cleansing | C | R |
| Trial and final data migration | R | A |
| Equipment and network readiness | I | R |
| Peripheral configuration and testing | R | C |
| System testing | R | I |
| User acceptance test scripts | R | A |
| User acceptance test execution | C | R |
| Validation plan and report | R | C |
| Training delivery | R | C |
| Customer communication and portal onboarding | C | R |
| Cutover plan | R | A |
| Go-live decision | C | A |
| Hypercare support | R | C |

---

## ATTACHMENT 2

### INDICATIVE TRAINING CURRICULUM

| Audience | Topics | Format | Duration |
|---|---|---|---|
| Administrators | User and role management, configuration settings, report builder, Update review procedures | Remote | 4 sessions of 3 hours |
| Super users (per Implementation Facility) | Soil sort and wash aisle staging, finishing and pack-out, linen tracking and par management, route planning, dashboards | On site | 3 days |
| Route drivers (per Implementation Facility) | Driver mobile application, proof of delivery, soil pickup counts, signature capture, exception reporting | On site | 90-minute sessions |
| Customer service staff | Customer portal administration, service requests, invoice views | On site or remote | 1 session of 2 hours |