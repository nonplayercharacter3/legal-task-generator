# STATEMENT OF WORK NO. 1: IMPLEMENTATION SERVICES

**KogeinLab LIMS Implementation for Zovath Veterinary Diagnostics, Inc.**

This Statement of Work No. 1 (this "**SOW**") is entered into as of March 2, 2026 (the "**SOW Effective Date**") by and between **Kogein Systems, LLC**, a Texas limited liability company ("**Licensor**"), and **Zovath Veterinary Diagnostics, Inc.**, a Delaware corporation ("**Licensee**"). It is made under the Software License and Subscription Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**License Agreement**"). This SOW is the initial Statement of Work contemplated by Section 2.1 of the License Agreement.

## 1. PURPOSE AND DEFINITIONS

1.1 **Purpose.** This SOW describes the Services that Licensor will perform to implement the KogeinLab LIMS laboratory information management platform (the "**Licensed Software**") at the Licensed Sites. It also sets out the Deliverables, the project timeline and milestones, the acceptance procedure, the Fees for the Services, and the assumptions and dependencies on which the Services are based.

1.2 **Defined Terms.** Capitalized terms used but not defined in this SOW have the meanings given in the License Agreement, including "Business Day," "Customer Data," "Deliverables," "Documentation," "Licensed Sites," "Quality Agreement" and "Services." In this SOW:

(a) "**Acceptance**" means acceptance of the Go-Live Deliverables under Section 5, whether by Licensee's written acceptance or under Section 5.3.

(b) "**Acceptance Criteria**" means the criteria in Section 5.1 and Appendix 2.

(c) "**Go-Live**" means the cutover of laboratory operations at all Licensed Sites to the production instance of the Licensed Software, so that the production instance is used to accession samples, manage testing workflows and release results to Licensee's clients.

(d) "**Go-Live Certificate**" means a written certificate issued by Licensor's Project Manager to Licensee's Project Manager under Section 4.4. It confirms that Go-Live has occurred at all Licensed Sites and identifies the date of Go-Live.

(e) "**Go-Live Date**" means the date of Go-Live stated in the Go-Live Certificate.

(f) "**Go-Live Deliverables**" means the Deliverables identified as Go-Live Deliverables in Appendix 1.

(g) "**Hypercare Period**" means the period of thirty (30) days beginning on the day after the Go-Live Date.

(h) "**Milestone**" means each milestone set out in Section 4.2.

(i) "**Nonconformity**" means any failure of a Go-Live Deliverable to meet the applicable Acceptance Criteria or the functional specifications in Appendix 2.

(j) "**Project Plan**" means the detailed project plan prepared by Licensor and approved by Licensee under Section 4.1, as updated from time to time through the governance process in Section 7.

(k) "**Rejection Notice**" has the meaning given in Section 5.2.

(l) "**UAT**" means user acceptance testing of the configured Licensed Software by Licensee in the validation environment, carried out under Section 3.5.

## 2. SCOPE OF SERVICES

2.1 **Overview.** Licensor shall perform the implementation Services described in this Section 2 for the Licensed Sites identified in Exhibit A to the License Agreement as of the SOW Effective Date:

| Site | Description | Location |
|---|---|---|
| Site 1 | Primary Reference Laboratory | Columbus, Ohio |
| Site 2 | Regional Reference Laboratory | Raleigh, North Carolina |

2.2 **Project Initiation and Discovery.** Licensor shall conduct a project kickoff meeting with Licensee's project team within ten (10) Business Days after the SOW Effective Date. During discovery, Licensor shall review Licensee's current laboratory workflows, test menu, reference ranges, report formats, client billing arrangements and instrument inventory at each Licensed Site. It shall document the results in a current-state assessment and a future-state design document.

2.3 **System Configuration.** Licensor shall configure the licensed modules of the Licensed Software identified in Exhibit A to the License Agreement in line with the approved future-state design. Configuration includes:

(a) accessioning, specimen labeling, barcoding and chain-of-custody workflows for each Licensed Site;

(b) loading Licensee's test menu and panel definitions, including species-specific reference ranges for canine, feline, equine, bovine, porcine, avian and exotic species, as provided by Licensee;

(c) result entry, auto-verification rules and review and release workflows for clinical pathology, hematology, microbiology, antimicrobial susceptibility and molecular diagnostics;

(d) quality control rules, Westgard multi-rule configuration and reagent lot tracking;

(e) laboratory report templates, critical value notifications and client-specific report delivery preferences;

(f) user roles, security profiles and access rights consistent with the Quality Agreement; and

(g) operational dashboards in the Reporting and Analytics module.

2.4 **Instrument and System Interfaces.** Licensor shall develop, configure and test bidirectional interfaces between the Licensed Software and the following systems through the Instrument Integration Hub:

(a) chemistry and immunoassay analyzers at each Licensed Site;

(b) hematology analyzers and coagulation analyzers at each Licensed Site;

(c) microbiology identification and antimicrobial susceptibility testing systems;

(d) real-time PCR platforms and nucleic acid extraction instruments at Site 1;

(e) Licensee's enterprise billing and accounts receivable system, through the Billing and Invoicing Interface; and

(f) the practice management system integration gateways used by Licensee's veterinary practice clients for electronic test ordering and result delivery, as listed in Appendix 3.

A detailed interface inventory, including instrument make, model, quantity, location and communication protocol, is set out in Appendix 3. The interfaces listed in Appendix 3 are the interfaces that Licensor maintains under Section 4.6 of the License Agreement.

2.5 **Data Migration.** Licensor shall migrate the following historical data from Licensee's legacy laboratory system into the Licensed Software: (a) the client master file, including veterinary practice and billing account records; (b) the patient and animal owner master file; (c) test results and final reports for the thirty-six (36) months before the cutover; and (d) open accessions and pending orders as of cutover. Licensor shall prepare a data mapping specification for Licensee's approval and perform at least two (2) trial migrations in the validation environment before the production migration. Licensee is responsible for extracting data from the legacy system in the format specified by Licensor and for cleansing source data where Licensor identifies quality exceptions.

2.6 **Validation Support.** Licensor shall provide the validation support necessary for Licensee to meet the laboratory accreditation standards identified in Section 2.7, including:

(a) a validation plan template and traceability matrix linking functional requirements to test scripts;

(b) installation and operational qualification documentation for the validation and production environments;

(c) pre-executed test scripts for standard Licensed Software functions; and

(d) support for Licensee's execution of performance qualification and UAT test scripts.

Licensee remains responsible for approving the validation plan and for the final validation decision.

2.7 **Accreditation Standards.** For the purposes of Section 8.7 of the License Agreement, the applicable laboratory accreditation standards are: (a) the accreditation requirements of the American Association of Veterinary Laboratory Diagnosticians (AAVLD), as in effect from time to time; and (b) the record-keeping and quality management requirements of ISO/IEC 17025 as they apply to Licensee's testing activities.

2.8 **Training.** Licensor shall deliver: (a) administrator training for up to twelve (12) Licensee system administrators; (b) train-the-trainer sessions for up to thirty (30) Licensee super users across the Licensed Sites; and (c) end-user training materials, including quick reference guides and recorded training modules, tailored to Licensee's configured workflows. Training shall take place on site at each Licensed Site and remotely, as set out in the Project Plan.

2.9 **Cutover and Go-Live Support.** Licensor shall prepare a cutover plan for Licensee's approval, perform a dress rehearsal of the cutover in the validation environment, and carry out the production cutover. Licensor shall provide on-site support at each Licensed Site for at least five (5) consecutive days starting on the Go-Live Date, with at least two (2) Licensor consultants at Site 1 and one (1) Licensor consultant at Site 2.

2.10 **Hypercare.** During the Hypercare Period, Licensor shall provide dedicated post-Go-Live support through a named hypercare team. The team shall hold daily status calls with Licensee during the first two (2) weeks and twice-weekly calls after that. Issues raised during the Hypercare Period shall be logged and prioritized using the severity levels in Exhibit B to the License Agreement. At the end of the Hypercare Period, Licensor shall hand over all open items to the Support Services team with a written transition summary.

2.11 **Out of Scope.** The following are outside the scope of this SOW unless added by a change order under Section 2.4 of the License Agreement: (a) implementation at any laboratory facility other than the Licensed Sites listed in Section 2.1; (b) interfaces to systems not listed in Appendix 3; (c) migration of historical data older than thirty-six (36) months; (d) custom development of new modules or functionality not available in the generally released Licensed Software; and (e) hardware procurement, network cabling and installation of laboratory instruments.

## 3. DELIVERABLES AND TESTING

3.1 **Deliverables.** Licensor shall provide the Deliverables listed in Appendix 1, in the form and by the Milestones indicated there.

3.2 **Document Deliverables.** For each document Deliverable, Licensee shall review the draft and give Licensor written comments or approval within ten (10) Business Days after receiving it. Licensor shall address Licensee's comments and resubmit the document within five (5) Business Days. Licensee shall not unreasonably withhold approval of a document Deliverable that addresses its comments.

3.3 **System Testing.** Before releasing the configured Licensed Software to Licensee for UAT, Licensor shall perform unit, integration and system testing of the configuration, the interfaces and the data migration. It shall provide Licensee with a system test summary report showing test coverage, results and any open defects with their severity.

3.4 **Defect Thresholds for UAT Entry.** Licensor shall not release the configured Licensed Software for UAT while any Severity 1 or Severity 2 defect identified in system testing remains open, unless Licensee agrees in writing.

3.5 **User Acceptance Testing.** Licensee shall perform UAT in the validation environment using test scripts prepared by Licensee with Licensor's assistance. Licensee shall carry out UAT over the period set out in the Project Plan, which shall not be less than twenty (20) Business Days. Licensor shall provide on-call support during UAT and shall correct defects identified in UAT in accordance with their severity. Successful completion of UAT, as confirmed in a UAT sign-off signed by Licensee's Project Manager, is a condition to the scheduling of Go-Live. UAT sign-off does not constitute Acceptance of the Go-Live Deliverables.

## 4. PROJECT TIMELINE AND MILESTONES

4.1 **Project Plan.** Within fifteen (15) Business Days after the project kickoff meeting, Licensor shall deliver a draft Project Plan for Licensee's approval. The Project Plan shall set out the tasks, responsibilities, dependencies, resource allocations and target dates for each phase of the project. The Parties' Project Managers shall review the Project Plan at each status meeting and update it as needed through the governance process in Section 7.

4.2 **Milestones.** The project is organized into the following Milestones:

| Milestone | Description | Target Timing |
|---|---|---|
| Milestone 1 | Project kickoff completed; Project Plan approved; current-state assessment and future-state design approved | Week 8 after SOW Effective Date |
| Milestone 2 | Configuration, interfaces and trial data migrations complete; system test summary report delivered; UAT sign-off | Week 26 after SOW Effective Date |
| Milestone 3 | Go-Live at all Licensed Sites and Acceptance of the Go-Live Deliverables | Week 30 after SOW Effective Date |
| Milestone 4 | Completion of Hypercare Period and delivery of hypercare transition summary | End of Hypercare Period |

4.3 **Target Timing.** The target timing in Section 4.2 is an estimate based on the assumptions in Section 8. Licensor shall use commercially reasonable efforts to meet the target timing and shall notify Licensee promptly of any expected delay, its cause and the steps Licensor proposes to recover the schedule.

4.4 **Go-Live Certificate.** When Go-Live has occurred at all Licensed Sites, Licensor's Project Manager shall issue a Go-Live Certificate to Licensee's Project Manager. The Go-Live Certificate may be delivered by e-mail. The Go-Live Certificate shall attach: (a) the completed cutover checklist; (b) the reconciliation report for the production data migration; and (c) a list of any open defects known to Licensor as of the Go-Live Date, with their severity.

## 5. ACCEPTANCE

5.1 **Acceptance Criteria.** The Go-Live Deliverables shall be accepted if: (a) the production instance of the Licensed Software is available and operating at each Licensed Site; (b) accessioning, testing workflows, result review and release, and report delivery operate materially in accordance with the future-state design and the functional specifications in Appendix 2; (c) all interfaces listed in Appendix 3 transmit and receive data accurately; (d) the production data migration reconciles to the source data within the tolerances set out in Appendix 2; and (e) no Severity 1 or Severity 2 defect remains open.

5.2 **Rejection Notice.** If Licensee determines that any Go-Live Deliverable contains a Nonconformity, Licensee may reject it by delivering written notice to Licensor within ten (10) Business Days after the Go-Live Date (a "**Rejection Notice**"). A Rejection Notice must identify each Nonconformity in reasonable detail, including the affected Licensed Site, module or interface, and the Acceptance Criteria not met. Licensee may deliver a Rejection Notice by e-mail to Licensor's Project Manager, with a copy delivered to Licensor in accordance with Section 17.1 of the License Agreement. If Licensee does not deliver a Rejection Notice within ten (10) Business Days after the Go-Live Date, the Go-Live Deliverables shall be deemed accepted.

5.3 **Effect of Acceptance.** On Acceptance, whether by Licensee's written acceptance or because the Go-Live Deliverables are deemed accepted under Section 5.2: (a) Milestone 3 is achieved; (b) Licensor may invoice the Milestone 3 payment of $212,000 under Section 6.2, and that payment becomes due in accordance with Section 5.4 of the License Agreement; and (c) the Deliverables Warranty Period under Section 10.1 begins.

5.4 **Correction and Re-Testing.** If Licensee delivers a timely Rejection Notice, Licensor shall, at its own expense, correct each Nonconformity identified in it. Licensor shall correct Severity 1 and Severity 2 Nonconformities within the resolution times in Exhibit B to the License Agreement, and all other Nonconformities within fifteen (15) Business Days after receiving the Rejection Notice. Licensor shall then notify Licensee in writing that the corrections are complete. Licensee shall re-test the corrected Go-Live Deliverables within ten (10) Business Days after receiving that notice and shall either accept them in writing or deliver a further Rejection Notice identifying any Nonconformity that remains uncorrected. The procedure in this Section 5.4 shall be repeated as necessary.

5.5 **Repeated Failure.** If the Go-Live Deliverables fail to meet the Acceptance Criteria after Licensor's third attempt at correction under Section 5.4, Licensee may, at its option and in addition to any other remedies: (a) allow Licensor a further period to correct the Nonconformities, as agreed in writing; (b) accept the Go-Live Deliverables subject to an equitable reduction in the Fees for the Services, as agreed by the Parties; or (c) terminate this SOW under Section 13.2 of the License Agreement, as though the failure were a material breach that Licensor had failed to cure.

5.6 **Production Use.** Licensee's use of the production instance of the Licensed Software after the Go-Live Date to carry on its laboratory operations does not, by itself, constitute Acceptance.

## 6. FEES AND PAYMENT

6.1 **Fixed Fee.** The total fixed fee for the Services under this SOW is $530,000 (the "**Implementation Fee**"). The Implementation Fee is in addition to the Subscription Fees payable under Section 5.1 of the License Agreement.

6.2 **Milestone Payments.** The Implementation Fee is payable in the following installments, each of which Licensor may invoice on achievement of the related Milestone:

| Milestone | Payment |
|---|---|
| Milestone 1 | $106,000 |
| Milestone 2 | $159,000 |
| Milestone 3 | $212,000 |
| Milestone 4 | $53,000 |
| **Total** | **$530,000** |

6.3 **Payment Terms.** Licensee shall pay each invoice under this SOW in accordance with Sections 5.4 through 5.7 of the License Agreement. Each invoice shall identify the Milestone to which it relates and attach evidence of its achievement.

6.4 **Expenses.** For the purposes of Section 5.8 of the License Agreement, Licensee shall reimburse Licensor's reasonable, documented travel and lodging expenses for on-site work at the Licensed Sites, in accordance with Licensee's travel policy. Reimbursable expenses under this SOW shall not exceed $48,000 in total without Licensee's prior written approval. Licensor shall invoice expenses monthly in arrears with supporting receipts.

6.5 **Additional Services.** Services requested by Licensee that are outside the scope of this SOW shall be performed only under a change order executed under Section 2.4 of the License Agreement. Unless the change order states otherwise, additional Services shall be charged at the rates in Appendix 4.

## 7. PROJECT GOVERNANCE AND PERSONNEL

7.1 **Project Managers.** Each Party shall designate a Project Manager within five (5) Business Days after the SOW Effective Date. Each Project Manager shall be the primary point of contact for the project and shall have authority to make day-to-day decisions on behalf of their Party. A Party may change its Project Manager by written notice to the other Party.

7.2 **Status Meetings and Reports.** The Project Managers shall meet at least weekly, in person or by video conference. Licensor shall deliver a written status report before each meeting, covering progress against the Project Plan, upcoming activities, open risks and issues, defect counts by severity and any change requests.

7.3 **Steering Committee.** The Parties shall form a steering committee consisting of at least two (2) senior representatives of each Party. The steering committee shall meet at least monthly to review overall project status, approve material changes to the Project Plan and resolve issues escalated by the Project Managers. Matters that the steering committee cannot resolve shall be handled under the escalation procedure in Section 16.3 of the License Agreement.

7.4 **Key Personnel.** Licensor's Project Manager, lead solution architect and lead interface engineer are key personnel. Licensor shall not remove or replace key personnel before Milestone 3 except for death, disability, resignation, termination for cause or at Licensee's request. Any replacement of key personnel is subject to Section 8.8 of the License Agreement and to Licensee's reasonable approval.

7.5 **Site Access.** Licensee shall give Licensor's personnel reasonable access to the Licensed Sites, the relevant laboratory instruments and Licensee's systems as necessary to perform the Services. Licensor's personnel shall comply with Licensee's site, safety and biosafety policies, including any requirements relating to personal protective equipment and restricted laboratory areas.

## 8. ASSUMPTIONS AND LICENSEE RESPONSIBILITIES

8.1 **Assumptions.** The Implementation Fee and the target timing in Section 4.2 are based on the following assumptions:

(a) the scope of the Licensed Sites, modules, interfaces and data migration is as described in this SOW;

(b) Licensee's test menu at the SOW Effective Date does not exceed 1,400 orderable tests and panels across all Licensed Sites;

(c) the instruments listed in Appendix 3 support standard communication protocols (ASTM or HL7) and the instrument vendors cooperate with interface development;

(d) Licensee's legacy system data can be extracted in a structured, machine-readable format; and

(e) Licensee completes its responsibilities in Section 8.2 in accordance with the Project Plan.

8.2 **Licensee Responsibilities.** Licensee shall:

(a) provide a dedicated project team, including a Project Manager, subject matter experts for each laboratory discipline and IT personnel, available as reasonably required by the Project Plan;

(b) provide timely and accurate information, including test definitions, reference ranges, report templates and client billing data;

(c) ensure that its network infrastructure, workstations, label printers and barcode scanners at the Licensed Sites meet the minimum technical requirements in the Documentation;

(d) coordinate with its instrument and billing system vendors for interface connectivity;

(e) review and approve document Deliverables in accordance with Section 3.2;

(f) carry out UAT and performance qualification in accordance with the Project Plan; and

(g) make go and no-go decisions at the cutover readiness review set out in the Project Plan.

8.3 **Licensee Delays.** If Licensor's performance is delayed because Licensee fails to perform a responsibility in Section 8.2, Licensor shall promptly notify Licensee in writing of the failure and its expected effect. Licensor is entitled to a reasonable extension of the affected target timing. If the delay causes Licensor to incur additional costs, Licensor may request a change order under Section 2.4 of the License Agreement. Licensor shall use commercially reasonable efforts to mitigate the effect of any Licensee delay.

## 9. GOVERNING LAW AND FORUM

9.1 **Governing Law.** This SOW, and all claims and disputes arising out of or relating to it or to the Services and Deliverables provided under it, shall be governed by and construed in accordance with the laws of the State of Texas, without regard to any conflict of laws principles that would require the application of the laws of another jurisdiction.

9.2 **Forum.** Each Party irrevocably submits to the exclusive jurisdiction of the state courts located in Travis County, Texas for any action or proceeding arising out of or relating to this SOW or to the Services and Deliverables provided under it. Each Party agrees that all such actions and proceedings shall be brought only in those courts and waives any objection to venue in those courts, including any objection based on inconvenient forum.

## 10. DELIVERABLES WARRANTY

10.1 **Warranty Period.** In addition to the warranties in Section 10 of the License Agreement, Licensor warrants that, for ninety (90) days after Acceptance (the "**Deliverables Warranty Period**"), the Go-Live Deliverables will conform in all material respects to the future-state design, the functional specifications in Appendix 2 and the Acceptance Criteria.

10.2 **Warranty Remedy.** If Licensee notifies Licensor during the Deliverables Warranty Period of any failure of a Go-Live Deliverable to conform to the warranty in Section 10.1, Licensor shall correct the failure at its own expense within the resolution times in Exhibit B to the License Agreement that apply to the severity of the failure. This remedy is in addition to any other remedies available to Licensee under the License Agreement.

## 11. GENERAL

11.1 **Incorporation.** This SOW is a Statement of Work under, and is incorporated into, the License Agreement. Licensee's ownership of and license to the Deliverables are governed by Section 7.3 of the License Agreement.

11.2 **Notices.** Notices under this SOW shall be given in accordance with Section 17.1 of the License Agreement, except that Rejection Notices and other project communications may also be delivered by e-mail as provided in Section 5.2.

11.3 **Amendment.** This SOW may be amended only by a change order or other written instrument signed by authorized representatives of both Parties.

11.4 **Counterparts.** This SOW may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means are effective as original signatures.

## SIGNATURES

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**KOGEIN SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

**ZOVATH VETERINARY DIAGNOSTICS, INC.**

By: ______________________________
Name: Margaret L. Ostrander
Title: President and Chief Executive Officer
Date: March 2, 2026

## APPENDIX 1: DELIVERABLES

| No. | Deliverable | Type | Milestone |
|---|---|---|---|
| 1 | Project Plan | Document | Milestone 1 |
| 2 | Current-state assessment | Document | Milestone 1 |
| 3 | Future-state design document | Document | Milestone 1 |
| 4 | Data mapping specification | Document | Milestone 2 |
| 5 | Validation plan template and traceability matrix | Document | Milestone 2 |
| 6 | Installation and operational qualification documentation | Document | Milestone 2 |
| 7 | System test summary report | Document | Milestone 2 |
| 8 | Configured Licensed Software in validation environment | Go-Live Deliverable | Milestone 3 |
| 9 | Instrument and system interfaces listed in Appendix 3 | Go-Live Deliverable | Milestone 3 |
| 10 | Production data migration and reconciliation report | Go-Live Deliverable | Milestone 3 |
| 11 | Configured production instance at all Licensed Sites | Go-Live Deliverable | Milestone 3 |
| 12 | Training materials and completed training sessions | Go-Live Deliverable | Milestone 3 |
| 13 | Cutover plan and completed cutover checklist | Go-Live Deliverable | Milestone 3 |
| 14 | Hypercare transition summary | Document | Milestone 4 |

## APPENDIX 2: FUNCTIONAL SPECIFICATIONS AND ACCEPTANCE TOLERANCES

2.1 **Functional Specifications.** The functional specifications for the Go-Live Deliverables are those in the approved future-state design document, as supplemented by the Documentation for the licensed modules.

2.2 **Performance.** Average screen response time for accessioning and result entry transactions shall not exceed two (2) seconds under normal production load at each Licensed Site.

2.3 **Interface Accuracy.** Each interface shall transmit orders and receive results with 100% accuracy across a test set of at least two hundred (200) transactions per interface, without manual intervention.

2.4 **Data Migration Tolerances.** Migrated client and animal owner master records shall reconcile to the source data with 100% record count accuracy. Migrated historical results shall reconcile with at least 99.9% field-level accuracy on a statistically valid sample agreed by the Parties, and any discrepancies shall be documented and corrected.

## APPENDIX 3: INTERFACE INVENTORY

| Interface | Site | Protocol | Direction |
|---|---|---|---|
| Chemistry and immunoassay analyzers (6 units) | Sites 1 and 2 | ASTM | Bidirectional |
| Hematology analyzers (4 units) | Sites 1 and 2 | ASTM | Bidirectional |
| Coagulation analyzers (2 units) | Sites 1 and 2 | ASTM | Bidirectional |
| Microbiology identification and AST systems (3 units) | Sites 1 and 2 | ASTM | Bidirectional |
| Real-time PCR platforms and extraction instruments (4 units) | Site 1 | HL7 / file-based | Bidirectional |
| Enterprise billing and accounts receivable system | Enterprise | HL7 | Outbound |
| Practice management system integration gateways (up to 3) | Enterprise | HL7 / REST API | Bidirectional |

## APPENDIX 4: RATES FOR ADDITIONAL SERVICES

| Role | Hourly Rate |
|---|---|
| Project Manager | $225 |
| Solution Architect | $260 |
| Interface Engineer | $240 |
| Configuration Consultant | $195 |
| Trainer | $165 |