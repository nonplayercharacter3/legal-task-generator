# INTEGRATION STATEMENT OF WORK

**Statement of Work No.:** MGC-TLE-SOW-001
**Statement of Work Date:** July 1, 2026
**Governing Agreement:** Software License Agreement between Magos Controls, Inc. and Traiber Liquid Cooling Systems, Inc., effective as of July 1, 2026 (the "**Agreement**")
**Related Order Form:** Order Form No. MGC-TLE-2026-0117

This Integration Statement of Work (this "**SOW**") is entered into under the Agreement by **Magos Controls, Inc.**, a Delaware corporation ("**Licensor**"), and **Traiber Liquid Cooling Systems, Inc.**, a Delaware corporation ("**Licensee**"). It is the "Integration Statement of Work" referred to in Section 1.11 of the Agreement and Section 9.1 of the Order Form.

Capitalized terms used but not defined in this SOW have the meanings given in the Agreement.

## 1. PURPOSE AND BACKGROUND

1.1 **Purpose.** This SOW describes the integration, configuration and engineering services that Licensor will perform for the initial integration of the Licensed Software into Licensee's coolant distribution unit product line. Licensor will perform the services under Section 3.2 of the Agreement. This SOW also describes:
- the deliverables Licensor will provide;
- the schedule and milestones;
- the acceptance procedures for deliverables;
- the materials each Party will contribute; and
- the fees for the services.

1.2 **Background.** Licensee currently ships its coolant distribution units with controller software developed internally by Licensee. Under the Agreement, Licensee will move those products to ThermaLogic Edge version 4.x. Licensee requires Licensor's assistance to:
- map Licensee's existing control sequences, alarms and setpoints to the Licensed Software;
- integrate the Licensed Software with Licensee's controller hardware, sensors and communication interfaces;
- prepare production-ready configurations for each in-scope product model; and
- validate the integrated controllers before production release.

1.3 **Governing Terms.** This SOW forms part of, and is governed by, the Agreement. Change requests under this SOW are handled in accordance with Section 3.5 of the Agreement and Section 9 of this SOW.

## 2. SCOPE OF SERVICES

2.1 **In-Scope Products.** The services apply to the following Licensee Products (the "**In-Scope Products**"):

| Product family | Models | Controller platform |
|---|---|---|
| TRX in-rack CDU | TRX-150, TRX-250 | Traiber TCB-310 control board |
| TRF facility CDU | TRF-800, TRF-1200, TRF-2000 | Traiber TCB-410 control board |
| TRF auxiliary pump skid | TRF-AUX | Traiber TCB-120 auxiliary controller |

Each controller platform is listed in Schedule 1 of the Order Form.

2.2 **Phases.** Licensor shall perform the services in the following phases:

**Phase 1 – Discovery and Requirements.** Licensor shall review Licensee's existing control software documentation, control narratives, sequence-of-operations documents, alarm lists and setpoint tables for each In-Scope Product. Licensor shall then prepare an Integration Requirements Specification. The specification shall identify:
- each control function to be carried over to the Licensed Software;
- the corresponding ThermaLogic Edge function block or configuration parameter;
- any gaps between Licensee's existing functions and the standard capabilities of the Licensed Software; and
- the proposed approach for closing each gap through configuration.

**Phase 2 – Platform Integration.** Licensor shall:
- port and build the Licensed Software runtime for each controller platform in Section 2.1, using the build configurations Licensor maintains for those platforms;
- integrate the Licensed Software with Licensee's sensor input drivers, pump and valve output drivers, variable frequency drive interfaces and leak detection circuits, using the hardware abstraction interfaces described in the Documentation;
- configure the Modbus TCP, BACnet/IP and Redfish northbound interfaces used by Licensee's customers for building management and data center infrastructure management systems; and
- configure the remote diagnostics and telemetry connection to the Hosted Services.

**Phase 3 – Product Configuration.** For each In-Scope Product model, Licensor shall prepare the configuration files that set:
- control loop parameters for coolant supply temperature, differential pressure and flow;
- pump staging, redundancy and failover sequences;
- alarm thresholds, alarm priorities and alarm actions;
- leak detection responses and safety interlocks; and
- user access roles for the local display and web interface.

Licensor shall prepare each configuration file using ThermaLogic Edge Configuration Studio. Licensor shall deliver each file in the format that the Production Loader Utility accepts.

**Phase 4 – Verification and Validation Support.** Licensor shall:
- execute the integration test plan on Licensee's test benches at Licensee's Allentown engineering facility, jointly with Licensee's test engineers;
- support Licensee's hardware-in-the-loop testing of each In-Scope Product model;
- investigate and correct Defects identified during testing, in accordance with the Quality Agreement; and
- provide technical documentation and test evidence for product safety certification of the In-Scope Products under Section 7.3 of the Agreement.

**Phase 5 – Production Release and Hypercare.** Licensor shall:
- support Licensee's first production loading runs on each of Licensee's production line stations;
- review end-of-line verification results for the first fifty (50) units of each In-Scope Product model; and
- provide on-call engineering support for ninety (90) days after the production release of each In-Scope Product family (the "**Hypercare Period**"). During the Hypercare Period, Licensor shall respond to integration-related issues within the times for the applicable Severity Level under the Service Level Schedule.

2.3 **Out of Scope.** The following are not included in this SOW unless added by change order:
- integration of the Licensed Software into Licensee Products other than the In-Scope Products;
- design or modification of Licensee's controller hardware, printed circuit boards, sensors or wiring;
- development of new features of the Licensed Software beyond the standard capabilities described in the Documentation;
- migration of field-installed units running Licensee's legacy controller software;
- translation of the local display or web interface into languages other than English, French and Spanish; and
- certification test fees charged by certification bodies.

## 3. LICENSEE MATERIALS

3.1 **Contribution of Materials.** Licensee shall make available to Licensor the materials listed in Section 3.2, in accordance with Section 3.3 of the Agreement. Licensor shall use those materials solely as permitted by Section 8.2 of the Agreement.

3.2 **Designation of Licensee Materials.** The following are designated as Licensee Materials for purposes of the Agreement:

(a) Licensee's control narratives, sequence-of-operations documents, alarm lists and setpoint tables for the In-Scope Products;

(b) Licensee's hardware specifications, schematics, pin assignments and interface control documents for the TCB-310, TCB-410 and TCB-120 controller platforms;

(c) Licensee's sensor input drivers, pump and valve output drivers and other board support package components developed by Licensee;

(d) the product configuration files for each In-Scope Product model prepared under Phase 3;

(e) the Control Image, being the Licensed Software as compiled, configured and loaded onto the controllers of the In-Scope Products, together with the configuration files and board support package components installed with it;

(f) Licensee's test benches, test fixtures, test scripts, hardware-in-the-loop models and test data; and

(g) operational and telemetry data generated by the In-Scope Products during testing.

3.3 **Delivery of Materials.** Licensee shall deliver the materials in Sections 3.2(a), 3.2(b) and 3.2(c) to Licensor within ten (10) Business Days after the SOW Start Date. Licensee shall deliver them through the secure file exchange that Licensor designates. Licensee shall give Licensor access to the test benches and fixtures described in Section 3.2(f) in accordance with the schedule in Section 5.

3.4 **Version Control.** Each Party shall maintain the materials it creates or modifies under this SOW in a version-controlled repository. Each Party shall record the version of each configuration file and build it delivers to the other Party, in accordance with Section 10.3 of the Quality Agreement.

## 4. DELIVERABLES

4.1 **Deliverables List.** Licensor shall deliver the following (each, a "**Deliverable**"):

| No. | Deliverable | Phase | Description |
|---|---|---|---|
| D-1 | Integration Requirements Specification | 1 | Function mapping, gap analysis and configuration approach for each In-Scope Product |
| D-2 | Integration Test Plan | 1 | Test cases, pass criteria and test bench configurations for Phases 2 through 4 |
| D-3 | Platform Builds | 2 | Builds of the Licensed Software runtime for the TCB-310, TCB-410 and TCB-120 platforms, with hash values |
| D-4 | Interface Configuration Package | 2 | Configured Modbus TCP, BACnet/IP and Redfish point maps and telemetry connection settings |
| D-5 | Product Configuration Files | 3 | One configuration file for each In-Scope Product model |
| D-6 | Integration Test Report | 4 | Results of each test case in D-2, Defects found and their resolution |
| D-7 | Certification Support Package | 4 | Technical documentation and test evidence for safety certification |
| D-8 | Production Loading Procedure | 5 | Work instructions for production loading and end-of-line verification |
| D-9 | Hypercare Closure Report | 5 | Summary of issues handled during the Hypercare Period and open items |

4.2 **Form of Deliverables.** Licensor shall deliver documents in editable electronic form and in PDF. Licensor shall deliver builds and configuration files by secure electronic download, together with the cryptographic hash values required by Section 10.4 of the Quality Agreement.

4.3 **Ownership.** Ownership of Deliverables is determined in accordance with Section 8.3 of the Agreement. Deliverables D-1, D-2, D-6, D-8 and D-9 consist of Licensee-specific documentation and test reports. They are owned by Licensee upon payment in full of the Fees for the applicable milestone.

## 5. SCHEDULE AND MILESTONES

5.1 **SOW Start Date.** The services begin on July 1, 2026 (the "**SOW Start Date**").

5.2 **Milestones.** Licensor shall use commercially reasonable efforts to achieve each milestone by its target date:

| Milestone | Deliverables | Target date |
|---|---|---|
| M1 – Requirements Approved | D-1, D-2 | August 28, 2026 |
| M2 – Platform Integration Complete | D-3, D-4 | October 30, 2026 |
| M3 – TRX Configuration Accepted | D-5 (TRX models) | December 11, 2026 |
| M4 – TRF Configuration Accepted | D-5 (TRF models and TRF-AUX) | February 26, 2027 |
| M5 – Validation Complete | D-6, D-7 | April 16, 2027 |
| M6 – Production Release | D-8 | May 28, 2027 |
| M7 – Hypercare Closure | D-9 | 90 days after production release of the TRF family |

5.3 **Dependencies.** The milestone dates depend on Licensee doing the following:
- delivering the materials in Section 3.3 on time;
- providing test bench access for at least four (4) days per week during Phases 2 through 4;
- making its engineering personnel available for requirements workshops and design reviews; and
- reviewing Deliverables within the periods in Section 6.

If a dependency is not met, the affected milestone dates are extended by the period of the delay, as provided in Section 3.3 of the Agreement.

5.4 **Schedule Reporting.** Licensor shall deliver a written status report to the Licensee Program Manager every two weeks. Each report shall show progress against each milestone, the risks and issues identified, open action items and hours consumed against the time-and-materials budget in Section 7.3.

## 6. ACCEPTANCE

6.1 **Acceptance Procedures.** The acceptance procedures in this Section 6 are the acceptance procedures for this SOW under Section 3.4 of the Agreement.

6.2 **Document Deliverables.** Licensee shall review each document Deliverable (D-1, D-2, D-6, D-7, D-8 and D-9) within ten (10) Business Days after delivery. Licensee shall then either accept the Deliverable in writing or notify Licensor of specific deficiencies. Licensor shall correct the deficiencies and redeliver within ten (10) Business Days after notice.

6.3 **Software and Configuration Deliverables.** For D-3, D-4 and D-5, the following steps apply:

(a) Licensor shall deliver the Deliverable together with evidence that it has passed the applicable Licensor-executed test cases in the Integration Test Plan.

(b) Licensee shall execute the applicable acceptance test cases on its test benches within twenty (20) Business Days after delivery.

(c) A Deliverable is accepted when it passes all acceptance test cases designated as mandatory in the Integration Test Plan. It must also have no open Severity Level 1 or Severity Level 2 Defects.

(d) If a Deliverable fails, Licensee shall notify Licensor with the test results. Licensor shall correct the failure and redeliver within fifteen (15) Business Days after notice. Licensee shall then re-test within ten (10) Business Days after redelivery.

6.4 **Deemed Acceptance.** A Deliverable is deemed accepted if Licensee does not notify Licensor of a deficiency or failure within the applicable review or test period. Deemed acceptance does not apply where Licensee's failure to review or test is caused by Licensor's failure to provide test evidence or support required under this SOW.

6.5 **Repeated Failure.** If a software or configuration Deliverable fails acceptance testing three (3) times, Licensee may do either of the following:
- require Licensor to continue correction efforts at no additional charge; or
- terminate this SOW under Section 9.6 of the Agreement and receive a refund of fees paid for the failed milestone.

6.6 **Acceptance and Warranty.** Acceptance of a Deliverable does not affect the warranties in Sections 9.2 and 9.4 of the Agreement.

## 7. FEES AND INVOICING

7.1 **Fixed Fees.** Licensee shall pay the following fixed fees for the milestones in Section 5.2:

| Milestone | Fixed fee |
|---|---|
| M1 – Requirements Approved | $96,000 |
| M2 – Platform Integration Complete | $184,000 |
| M3 – TRX Configuration Accepted | $132,000 |
| M4 – TRF Configuration Accepted | $168,000 |
| M5 – Validation Complete | $118,000 |
| M6 – Production Release | $62,000 |
| M7 – Hypercare Closure | $40,000 |
| **Total fixed fees** | **$800,000** |

7.2 **Milestone Invoicing.** Licensor may invoice the fixed fee for each milestone on acceptance of all Deliverables for that milestone. For M7, Licensor may invoice on delivery of D-9. This milestone invoicing replaces the monthly invoicing in Section 5.2 of the Agreement and Section 5.3 of the Order Form for the fixed fees.

7.3 **Time-and-Materials Services.** Licensee may request additional engineering services within the scope of Section 2 that exceed the effort assumed in the fixed fees, by written work authorization from the Licensee Program Manager. The following apply to those services:
- they are charged at the hourly rates in Section 4.3 of the Order Form;
- they are invoiced monthly in arrears; and
- they are subject to a not-to-exceed amount of $150,000, subject to Section 9.4 of the Order Form.

7.4 **On-Site Work.** The fixed fees include up to one hundred twenty (120) engineer-days of on-site work at Licensee's Allentown engineering facility and production sites in Pennsylvania. Travel expenses for on-site work at other Licensee facilities are reimbursable under Section 5.7 of the Agreement.

7.5 **Payment.** Licensee shall pay invoices under this SOW in accordance with Section 5.3 of the Agreement. Each invoice shall reference this SOW number and Licensee's purchase order number, as required by Section 5.5 of the Order Form.

7.6 **Taxes.** Fees under this SOW exclude taxes. Taxes are dealt with in accordance with Section 5.6 of the Agreement.

## 8. PERSONNEL AND GOVERNANCE

8.1 **Licensor Personnel.** Licensor shall assign the following key personnel to the services:

| Role | Name | Expected allocation |
|---|---|---|
| Principal Controls Architect | Mira S. Kovalenko | 50% during Phases 1 through 3 |
| Senior Embedded Software Engineer | Jonah P. Eberhart | 100% during Phases 2 through 4 |
| Embedded Software Engineer | Luis A. Ferraro | 100% during Phases 2 through 5 |
| Test and Validation Engineer | Grace H. Mbeki | 100% during Phases 3 and 4 |
| Technical Project Manager | Nathan C. Wexley | 50% throughout |

Licensor may replace key personnel in accordance with Section 3.2 of the Agreement. Licensor shall give Licensee at least ten (10) Business Days' notice of any planned replacement and shall provide a handover period of at least five (5) Business Days.

8.2 **Licensee Personnel.** Licensee shall make available the following:
- the Licensee Program Manager, as the primary point of contact for this SOW;
- the Licensee Technical Contact;
- at least two (2) controls engineers familiar with Licensee's existing controller software; and
- test engineers to execute acceptance testing.

8.3 **Steering Committee.** The Licensee Program Manager, Licensor's Technical Project Manager and Licensor's customer success manager shall form a steering committee. The steering committee shall meet monthly to review progress, risks, change requests and resource needs. Matters the steering committee cannot resolve shall be escalated under Section 16.3 of the Agreement.

8.4 **Site Rules.** While at Licensee facilities, Licensor personnel shall comply with Licensee's site safety, security and electrostatic discharge procedures as provided to Licensor in advance.

8.5 **Subcontractors.** Licensor shall not subcontract any services under this SOW without Licensee's prior written approval, which Licensee shall not unreasonably withhold. Any approved subcontracting is subject to Section 15.4 of the Agreement.

## 9. CHANGE CONTROL

9.1 **Change Requests.** Either Party may request a change to the scope, Deliverables, schedule or fees under this SOW by submitting a written change request to the steering committee.

9.2 **Impact Assessment.** Within ten (10) Business Days after receiving or submitting a change request, Licensor shall provide a written impact assessment. The assessment shall describe the effect of the change on:
- the scope and Deliverables;
- the milestone dates;
- the fixed fees or time-and-materials estimate; and
- the Integration Test Plan.

9.3 **Change Orders.** No change is binding until documented in a written change order signed by authorized representatives of both Parties, in accordance with Section 3.5 of the Agreement.

## 10. QUALITY

10.1 **Quality Responsibilities.** The Parties shall perform the services in accordance with the Quality Agreement. For the activities under this SOW, the responsibilities in Section 4.1 of the Quality Agreement are allocated in more detail as follows:
- Licensor is responsible for verification of D-3 and D-4 before delivery;
- Licensor and Licensee share responsibility for integration testing under Phase 4;
- Licensee is responsible for approval of each product configuration file before production use; and
- Licensee is responsible for end-of-line verification during production loading.

10.2 **Defects Found During Integration.** Licensor shall log each Defect found during the services in the defect tracking system described in Section 7.3 of the Quality Agreement. Defects shall be assigned Severity Levels in accordance with the Service Level Schedule.

10.3 **Safety-Related Defects.** Section 7.4 of the Quality Agreement applies to any safety-related Defect identified during the services.

## 11. TERM AND TERMINATION

11.1 **Term.** This SOW begins on the SOW Start Date and continues until acceptance of D-9, unless terminated earlier.

11.2 **Termination for Convenience.** Licensee may terminate this SOW for convenience on thirty (30) days' written notice. On termination for convenience, Licensee shall pay the following:
- the fixed fees for all accepted milestones;
- a pro rata portion of the fixed fee for the milestone in progress, based on the percentage of work completed as reasonably documented by Licensor; and
- time-and-materials fees for authorized services performed through the effective date of termination.

11.3 **Other Termination.** This SOW may also be terminated in accordance with Sections 9.6 and 14 of the Agreement.

11.4 **Effect of Termination.** On termination of this SOW, Licensor shall deliver to Licensee all completed and in-progress Deliverables. Each Party shall return or destroy the other Party's Confidential Information relating to this SOW in accordance with Section 12.5 of the Agreement.

## 12. GENERAL

12.1 **Notices.** Routine communications under this SOW may be exchanged by email between the Licensee Program Manager and Licensor's Technical Project Manager. Formal notices shall be given in accordance with Section 16.5 of the Agreement.

12.2 **Governing Law.** This SOW is governed by the laws of the State of Delaware, in accordance with Section 16.1 of the Agreement.

12.3 **Amendment.** This SOW may be amended only by a change order under Section 9 or by another written instrument signed by authorized representatives of both Parties.

12.4 **Counterparts.** This SOW may be executed in counterparts and by electronic signature, in accordance with Section 16.16 of the Agreement.

---

## SCHEDULE A: INTEGRATION ASSUMPTIONS

The fixed fees in Section 7.1 are based on the following assumptions. If an assumption proves incorrect, either Party may submit a change request under Section 9.

1. The In-Scope Products use the controller platforms listed in Section 2.1 without hardware revisions during the term of this SOW, except as notified under Section 6.4 of the Quality Agreement.
2. Licensee's existing control functions can be implemented using standard ThermaLogic Edge function blocks and configuration parameters. No more than fifteen (15) gaps will require custom configuration logic.
3. The total number of alarm points across all In-Scope Product models does not exceed 1,200.
4. The northbound interfaces are limited to Modbus TCP, BACnet/IP and Redfish.
5. Licensee will provide at least two (2) test benches for each controller platform.
6. Licensee's sensor and actuator drivers will be delivered in a form that compiles with the toolchain specified in the Documentation for the applicable controller platform.
7. Integration testing will be performed at Licensee's Allentown engineering facility.

---

## SIGNATURES

The Parties have caused this Integration Statement of Work to be executed by their duly authorized representatives as of the Statement of Work Date.

**MAGOS CONTROLS, INC.**

By: ______________________________
Name: Daniel R. Ostrander
Title: Chief Executive Officer
Date: June 26, 2026

**TRAIBER LIQUID COOLING SYSTEMS, INC.**

By: ______________________________
Name: Helena V. Marcotte
Title: President and Chief Executive Officer
Date: June 29, 2026