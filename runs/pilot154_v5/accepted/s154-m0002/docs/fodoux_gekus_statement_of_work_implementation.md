# STATEMENT OF WORK NO. 1

## DoseLogic Dosing Optimizer Implementation

This Statement of Work No. 1 (this "**SOW**") is entered into as of March 2, 2026 (the "**SOW Effective Date**") between **Gekus Process Software, LLC**, a Delaware limited liability company ("**Gekus**" or "**Licensor**"), and **Fodoux Water Chemistry, Inc.**, a Delaware corporation ("**Fodoux**" or "**Licensee**"). It is entered into under the Software License Agreement dated as of March 2, 2026 between Gekus and Fodoux (the "**Agreement**").

This SOW is a "Statement of Work" under the Agreement and is governed by and incorporated into it. Capitalized terms used but not defined in this SOW have the meanings given in the Agreement.

## 1. PURPOSE AND BACKGROUND

1.1 **Purpose.** Fodoux has licensed the DoseLogic Dosing Optimizer module (the "**Licensed Module**") under the Order Form. The Licensed Module will monitor and control chemical feed at the four Licensed Sites identified in Section 1.2. This SOW describes the Professional Services that Gekus will perform to implement, configure, integrate and commission the Licensed Module at each Licensed Site (together, the "**Project**").

1.2 **Licensed Sites.** The Project covers the following Fodoux plants (each a "**Site**"):

| Site | Location | Distributed Control System Platform |
|---|---|---|
| Site 1 | Cuyahoga Falls, Ohio | Emerson DeltaV v14.3 |
| Site 2 | Pasadena, Texas | Honeywell Experion PKS R520 |
| Site 3 | Sarnia, Ontario | Yokogawa CENTUM VP R6.09 |
| Site 4 | Geismar, Louisiana | Emerson DeltaV v14.3 |

1.3 **Project Objectives.** The Project is intended to:

(a) install and configure the Licensed Module for the coagulant, corrosion inhibitor and biocide feed systems on the treatment trains identified for each Site in Attachment B;

(b) integrate the Licensed Module with the distributed control system at each Site so that dosing recommendations and, where Fodoux elects, setpoint outputs pass between the Licensed Module and Fodoux's control systems;

(c) calibrate the Licensed Module's dosing models to each Site's historical Operational Data and process conditions;

(d) train Fodoux's operators, process engineers and administrators; and

(e) bring each Site to go-live and complete the stabilization period described in Section 3.4.

## 2. SCOPE OF SERVICES

2.1 **Phase 1 – Project Initiation and Discovery.** Gekus shall:

(a) conduct a project kickoff meeting with Fodoux's project team within ten (10) Business Days after the SOW Effective Date;

(b) issue a project management plan setting out the project schedule, communication plan, risk register and RACI matrix;

(c) conduct a discovery visit of up to three (3) days at each Site to review chemical feed equipment, instrumentation, analyzer locations, control system architecture, network topology and operating procedures; and

(d) collect and review at least twenty-four (24) months of historical Operational Data for each Site, as provided by Fodoux under Section 4.1(c).

2.2 **Phase 2 – Solution Design.** Gekus shall prepare and deliver a solution design document for the Project (the "**Solution Design**"), which shall include:

(a) the deployment architecture, including server specifications, virtualization requirements and the network segmentation between the Licensed Module and each Site's control network;

(b) the integration design for each Site's distributed control system, including tag lists, communication protocols, data exchange frequencies and failover behavior;

(c) the dosing model configuration for each treatment train, including input variables, constraints, operating limits and alarm thresholds proposed for Fodoux's approval;

(d) the operating mode for each treatment train, being either advisory mode (recommendations displayed to operators only) or closed-loop mode (setpoint outputs written to the control system), as selected by Fodoux;

(e) the remote-access design for Support Services, consistent with Section 14.2 of the Agreement; and

(f) the site acceptance test protocol for each Site.

2.3 **Phase 3 – Build and Configuration.** Gekus shall:

(a) install the Licensed Module in the deployment environment specified in the Solution Design;

(b) configure the Licensed Module for each treatment train in accordance with the approved Solution Design;

(c) develop and test the control system interfaces for each Site in a non-production staging environment;

(d) calibrate the dosing models using each Site's historical Operational Data and document the calibration results; and

(e) perform factory acceptance testing of the configured Licensed Module and integrations in the staging environment, with Fodoux's representatives entitled to attend.

2.4 **Phase 4 – Site Deployment and Commissioning.** For each Site, in the sequence set out in Section 3.2, Gekus shall:

(a) deploy the configured Licensed Module and integrations to the production environment;

(b) perform loop checks and point-to-point verification of all integrated tags with Fodoux's instrument and control technicians;

(c) perform the site acceptance test in accordance with the approved protocol;

(d) support Fodoux during an initial operation period of up to ten (10) days in advisory mode before any treatment train is switched to closed-loop mode; and

(e) provide on-site commissioning support during go-live.

2.5 **Phase 5 – Training.** Gekus shall deliver the following training, which is included in the Implementation Fee:

(a) one (1) two-day operator training course at each Site, delivered on up to three (3) occasions per Site to accommodate shift patterns;

(b) one (1) three-day process engineer course covering dosing model configuration, tuning and interpretation of optimization reports, delivered once remotely for all Sites;

(c) one (1) two-day administrator course covering user management, backup and recovery, Updates and system monitoring, delivered once remotely; and

(d) electronic copies of all training materials, which form part of the Documentation.

2.6 **Phase 6 – Stabilization and Handover.** For each Site, Gekus shall provide stabilization support for thirty (30) days after go-live, including daily review of dosing performance during the first ten (10) days and weekly tuning sessions after that. At the end of the stabilization period for the last Site, Gekus shall deliver a project close-out report and transition the Sites to Support Services under Section 6 of the Agreement.

2.7 **Out of Scope.** The following are outside the scope of this SOW unless added by change order under Section 10:

(a) supply, installation, repair or modification of chemical feed pumps, metering skids, storage tanks, piping, valves, analyzers, sensors or other field equipment;

(b) programming changes to Fodoux's distributed control system beyond configuration of the interface points identified in the Solution Design;

(c) implementation of any module of the DoseLogic platform other than the Licensed Module;

(d) implementation at any Fodoux plant other than the Sites;

(e) procurement of server hardware, virtualization licenses or network equipment; and

(f) regulatory filings, permit applications or permit modifications.

## 3. DELIVERABLES, MILESTONES AND SCHEDULE

3.1 **Deliverables.** Gekus shall deliver the following deliverables (each a "**Deliverable**"):

| No. | Deliverable | Target Date |
|---|---|---|
| D-1 | Project management plan | March 27, 2026 |
| D-2 | Discovery report for all Sites | May 8, 2026 |
| D-3 | Solution Design | June 12, 2026 |
| D-4 | Factory acceptance test report | August 7, 2026 |
| D-5 | Site acceptance test report – Site 1 (Cuyahoga Falls) | September 11, 2026 |
| D-6 | Site acceptance test report – Site 2 (Pasadena) | October 23, 2026 |
| D-7 | Site acceptance test report – Site 3 (Sarnia) | December 4, 2026 |
| D-8 | Site acceptance test report – Site 4 (Geismar) | January 29, 2027 |
| D-9 | Training materials and attendance records | With each Site go-live |
| D-10 | Project close-out report | March 12, 2027 |

3.2 **Deployment Sequence.** The Sites shall be deployed in the order Site 1, Site 2, Site 3 and Site 4. Fodoux may change the sequence by written notice given at least thirty (30) days before the scheduled start of Phase 4 at the affected Site. Gekus shall adjust the schedule accordingly without additional charge, provided the change does not extend the overall Project duration.

3.3 **Go-Live.** "**Go-Live**" for a Site occurs when the site acceptance test for that Site has been accepted under Section 6 and the Licensed Module is in production use at that Site, in advisory mode or closed-loop mode, on all treatment trains identified for that Site in Attachment B.

3.4 **Stabilization Period.** The stabilization period for each Site begins on Go-Live and ends thirty (30) days later.

3.5 **Schedule Dependencies.** The target dates in Section 3.1 assume timely performance by Fodoux of its responsibilities in Section 4. Where a delay is caused by Fodoux's failure to perform those responsibilities, Section 4.5 of the Agreement applies and the affected target dates shall be extended by a period reasonably reflecting the delay.

## 4. FODOUX RESPONSIBILITIES

4.1 **Fodoux Obligations.** Fodoux shall:

(a) designate a project lead with authority to make decisions on Fodoux's behalf for the Project, and a site coordinator at each Site;

(b) provide Gekus personnel with escorted access to each Site, control rooms and relevant equipment areas at the times reasonably required by the project schedule;

(c) provide at least twenty-four (24) months of historical Operational Data for each Site in a format reasonably agreed by the parties, within fifteen (15) Business Days after the discovery visit at that Site;

(d) procure, install and maintain the server hardware, virtualization environment and network infrastructure specified in the Solution Design by the dates set out in the project management plan;

(e) make Fodoux's instrument and control technicians available for loop checks and site acceptance testing;

(f) provide Gekus with Fodoux's site safety, security, environmental and health policies and site induction requirements in accordance with Section 4.6 of the Agreement;

(g) review and approve or reject each Deliverable within the period in Section 6;

(h) confirm in writing, before the start of Phase 4 at each Site, the operating limits, alarm thresholds and manual override procedures to be configured for each treatment train; and

(i) make operators and other trainees available for scheduled training sessions.

4.2 **Plant Operation.** Consistent with Section 3.3 of the Agreement, Fodoux retains control of the operation of each Site during the Project, including the decision to switch any treatment train from advisory mode to closed-loop mode and the exercise of manual override.

4.3 **Third-Party Vendors.** Fodoux shall coordinate the participation of its distributed control system vendors and any other third-party contractors whose cooperation is required for integration at a Site.

## 5. FEES AND PAYMENT

5.1 **Implementation Fee.** In consideration of the Professional Services described in Sections 2.1 through 2.6, Fodoux shall pay Gekus a fixed implementation fee of USD 186,500 (the "**Implementation Fee**").

5.2 **Milestone Payments.** The Implementation Fee shall be invoiced on achievement of the following milestones:

| Milestone | Event | Percentage | Amount (USD) |
|---|---|---|---|
| M-1 | Execution of this SOW | 15% | 27,975 |
| M-2 | Acceptance of the Solution Design (D-3) | 20% | 37,300 |
| M-3 | Go-Live at Site 1 (Cuyahoga Falls) | 15% | 27,975 |
| M-4 | Go-Live at Site 2 (Pasadena) | 15% | 27,975 |
| M-5 | Go-Live at Site 3 (Sarnia) | 15% | 27,975 |
| M-6 | Go-Live at Site 4 (Geismar) | 15% | 27,975 |
| M-7 | Acceptance of the project close-out report (D-10) | 5% | 9,325 |
| | **Total** | **100%** | **186,500** |

5.3 **Payment Terms.** Invoices issued under this SOW are payable in accordance with Section 5.3 of the Agreement. Section 5.4 (Disputed Invoices), Section 5.5 (Late Payment) and Section 5.6 (Taxes) of the Agreement apply to this SOW.

5.4 **Expenses.** Fodoux shall reimburse Gekus for reasonable, documented travel and out-of-pocket expenses incurred for on-site Professional Services under this SOW in accordance with Section 5.7 of the Agreement. Reimbursable expenses shall not exceed USD 38,000 in total for the Project without Fodoux's prior written approval. Gekus shall invoice expenses monthly in arrears with supporting receipts.

5.5 **Additional Services.** Professional Services requested by Fodoux outside the scope of this SOW, and any additional effort agreed in a change order, shall be charged at the rates set out in the rate card in Attachment A, unless the change order states a fixed fee.

## 6. ACCEPTANCE

6.1 **Document Deliverables.** For each of Deliverables D-1, D-2, D-3 and D-10, Fodoux shall, within ten (10) Business Days after receipt, either accept the Deliverable in writing or give Gekus written notice identifying in reasonable detail any material non-conformity with the requirements of this SOW. Gekus shall correct any non-conformity so identified and resubmit the Deliverable within ten (10) Business Days, and the review process shall be repeated.

6.2 **Test Deliverables.** Each of Deliverables D-4 through D-8 is accepted when the applicable test has been executed in accordance with the approved protocol and all test cases designated as critical in that protocol have passed, with no open Severity 1 or Severity 2 issues (as defined in Section 6.2 of the Agreement). Fodoux shall sign the test report within five (5) Business Days after successful completion of the test.

6.3 **Deemed Acceptance.** A Deliverable is deemed accepted if Fodoux does not accept it or give notice of non-conformity within the applicable review period, or if Fodoux uses the Deliverable in production at a Site for more than fifteen (15) consecutive days other than for testing or stabilization.

6.4 **Minor Non-Conformities.** Fodoux shall not withhold acceptance for non-conformities that do not materially affect the use of the Deliverable. Gekus shall correct any such non-conformities within a timeframe agreed in the acceptance record.

## 7. PERSONNEL AND PROJECT GOVERNANCE

7.1 **Key Personnel.** For purposes of Section 4.7 of the Agreement, the following Gekus personnel are key personnel:

| Role | Name |
|---|---|
| Project Manager | Priya S. Lindqvist |
| Lead Process Engineer | Tomasz J. Arrighi |
| Controls Integration Lead | Hannah M. Ebuka |

7.2 **Fodoux Project Team.** Fodoux's project lead is Rafael D. Castellanos, Director of Process Automation. Fodoux shall notify Gekus of the site coordinator for each Site before the discovery visit at that Site.

7.3 **Status Reporting.** Gekus's Project Manager shall deliver a written status report to Fodoux's project lead every two (2) weeks. Each report shall cover progress against the schedule, upcoming activities, open risks and issues, decisions required from Fodoux and expenses incurred.

7.4 **Steering Committee.** The parties shall form a steering committee consisting of Fodoux's project lead, Gekus's Project Manager and one senior representative of each party. The steering committee shall meet monthly to review Project progress, approve material schedule changes and resolve escalated issues. Disputes not resolved by the steering committee shall be handled under Section 16.3 of the Agreement.

7.5 **Site Conduct.** Gekus personnel at any Site shall comply with Section 4.6 of the Agreement. Gekus personnel shall not operate valves, pumps, feed equipment or control system faceplates, other than through the Licensed Module interfaces during testing under the supervision of Fodoux's operators.

7.6 **Background Checks.** Before any Gekus personnel receive unescorted access to a Site, Gekus shall confirm in writing that those personnel have completed any background screening and Transportation Worker Identification Credential or equivalent requirements applicable to that Site and notified by Fodoux in writing.

## 8. SITE OPERATIONS AND INDEMNIFICATION

8.1 **Indemnification by Fodoux.** Fodoux shall defend, indemnify and hold harmless Gekus and its Affiliates and their respective officers, directors, employees and subcontractors from and against all claims, suits, proceedings, losses, damages, fines, penalties, costs and expenses, including reasonable attorneys' fees, arising from the operation of chemical feed equipment at any Site during the Project, including any actual or alleged exceedance or violation of any discharge permit, pretreatment permit or other environmental authorization applicable to a Site, any release or spill of water treatment chemicals, and any claim under environmental laws relating to a Site.

8.2 **Indemnification by Gekus.** Gekus shall defend, indemnify and hold harmless Fodoux and its Affiliates and their respective officers, directors and employees from and against all third-party claims for bodily injury, death or damage to tangible property to the extent caused by the negligent acts or omissions of Gekus personnel while present at a Site.

8.3 **Procedure.** The procedure in Section 9.3 of the Agreement applies to each claim for defense or indemnity under this Section 8.

8.4 **Insurance.** Gekus shall maintain the insurance required by Section 13 of the Agreement throughout the Project. Before the first discovery visit, Gekus shall deliver to Fodoux the certificate of insurance required by Section 13.2 of the Agreement.

8.5 **Incident Reporting.** Each party shall notify the other promptly, and in any event within twenty-four (24) hours, of any safety incident, near miss, chemical release or environmental event at a Site that involves Gekus personnel or the Licensed Module during the Project.

## 9. ASSUMPTIONS

9.1 **Project Assumptions.** The Implementation Fee and schedule are based on the following assumptions. If any assumption proves incorrect, either party may request a change order under Section 10.

(a) Each Site's distributed control system is the platform and version identified in Section 1.2 and supports OPC UA or OPC DA communication without additional licensing from the control system vendor.

(b) The number of treatment trains and chemical feed points at each Site does not exceed the number set out in Attachment B.

(c) Historical Operational Data for each Site is available in electronic form with time-stamped readings at intervals of no more than five (5) minutes.

(d) Instrumentation and analyzers at each Site are calibrated and in working order before site acceptance testing.

(e) Gekus personnel can complete discovery and commissioning activities during normal day-shift hours, except for go-live support, which may require night or weekend coverage as reasonably scheduled by the parties.

(f) Fodoux's server hardware and network infrastructure are available at least ten (10) Business Days before the scheduled start of Phase 3.

(g) Training at each Site is delivered to no more than twelve (12) participants per session.

9.2 **Remote Work.** Except for the on-site activities described in Sections 2.1(c), 2.4, 2.5(a) and 2.6, Gekus may perform the Professional Services remotely, using remote-access methods approved under Section 14.2 of the Agreement.

## 10. CHANGE CONTROL

10.1 **Change Requests.** Either party may request a change to the scope, Deliverables, schedule or Fees under this SOW by submitting a written change request to the other party's project lead. Gekus shall, within ten (10) Business Days after submitting or receiving a change request, provide a written impact assessment describing the effect of the change on scope, schedule, Fees and resources.

10.2 **Change Orders.** No change is effective until set out in a written change order signed by authorized representatives of both parties in accordance with Section 4.4 of the Agreement. Until a change order is signed, Gekus shall continue to perform the Professional Services in accordance with this SOW.

10.3 **Credited Days.** Fodoux may apply any Professional Services days available to it under any written agreement between the parties against the fees for a change order.

## 11. TERM OF THIS SOW

11.1 **Duration.** This SOW begins on the SOW Effective Date and continues until acceptance of the project close-out report (D-10), unless terminated earlier under Section 11.2.

11.2 **Termination.** This SOW may be terminated in accordance with Sections 12.3 and 16.6 of the Agreement. On termination of this SOW, Fodoux shall pay Gekus for all milestones achieved and expenses incurred before the effective date of termination. For any milestone in progress, Fodoux shall pay for work performed toward that milestone, calculated at the rates in Attachment A and not exceeding the amount of that milestone.

11.3 **Effect on Agreement.** Termination of this SOW does not by itself terminate the Agreement or the Order Form.

## 12. GENERAL

12.1 **Deliverables Ownership.** Ownership of the Deliverables is governed by Section 7.5 of the Agreement. Fodoux may reproduce the Solution Design, test reports and close-out report for its internal purposes, including regulatory recordkeeping, during and after the Term.

12.2 **Notices.** Notices under this SOW shall be given in accordance with Section 16.5 of the Agreement, with a copy to each party's project lead.

12.3 **Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 16.14 of the Agreement.

IN WITNESS WHEREOF, the parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**GEKUS PROCESS SOFTWARE, LLC**

By: ______________________________
Name: Daniel R. Okonkwo-Hale
Title: Chief Executive Officer
Date: March 2, 2026

**FODOUX WATER CHEMISTRY, INC.**

By: ______________________________
Name: Margaret L. Ventris
Title: Senior Vice President, Operations
Date: March 2, 2026

---

## ATTACHMENT A – RATE CARD

Professional Services outside the Implementation Fee are charged at the following rates. Daily rates apply to an eight (8) hour working day. Work at a Site on weekends or U.S. or Canadian public holidays at Fodoux's request is charged at 1.5 times the hourly rate.

| Role | Hourly Rate (USD) | Daily Rate (USD) |
|---|---|---|
| Engagement Director | 315 | 2,400 |
| Project Manager | 245 | 1,860 |
| Lead Process Engineer | 270 | 2,050 |
| Process Engineer | 225 | 1,710 |
| Controls Integration Lead | 260 | 1,980 |
| Controls Integration Engineer | 210 | 1,600 |
| Data Scientist | 240 | 1,820 |
| Trainer | 185 | 1,400 |

Rates are fixed for the first twelve (12) months after the SOW Effective Date.

---

## ATTACHMENT B – SITE TREATMENT TRAINS

| Site | Treatment Trains in Scope | Chemical Feed Points |
|---|---|---|
| Site 1 – Cuyahoga Falls, Ohio | Process water clarification train; cooling tower circuit | Coagulant (2); corrosion inhibitor (1); biocide (1) |
| Site 2 – Pasadena, Texas | Wastewater pretreatment train; cooling tower circuits A and B | Coagulant (2); corrosion inhibitor (2); biocide (2) |
| Site 3 – Sarnia, Ontario | Process water clarification train; boiler feedwater train | Coagulant (1); corrosion inhibitor (2); biocide (1) |
| Site 4 – Geismar, Louisiana | Wastewater pretreatment train; cooling tower circuit | Coagulant (2); corrosion inhibitor (1); biocide (1) |

Feed point counts are maximums for purposes of Section 9.1(b).