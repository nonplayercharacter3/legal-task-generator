# STATEMENT OF WORK NO. 1

## VetraLink Practice-Management Integration Module

This Statement of Work No. 1 (this "**SOW**") is entered into as of September 2, 2025 (the "**SOW Effective Date**") by and between **MINAV DIAGNOSTICS, INC.**, a Delaware corporation ("**Minav**"), and **DODAX ANIMAL HEALTH SUPPLY, LLC**, a Pennsylvania limited liability company ("**Distributor**"). It is a Statement of Work under Section 11.5 of the Exclusive Distribution Agreement dated as of April 1, 2024 between Minav and Distributor (the "**Agreement**").

## 1. BACKGROUND AND DEFINITIONS

**1.1 Background.** Customers in the Territory have asked that results produced on VetraScan Analyzers be transferred automatically into the practice-management information systems they use for patient records, invoicing and client communication. Distributor's technical services group has built interface tools that connect Customer laboratory equipment to those systems. Minav has asked Distributor to design, develop, test and deliver an integration module that connects VetraScan Connect software to the practice-management systems listed in Exhibit A. Distributor has agreed to do so on the terms of this SOW.

**1.2 Incorporation.** Under Section 11.5 of the Agreement, this SOW is governed by and incorporates the terms of the Agreement. In this SOW, Distributor is the Party performing the Services and Minav is the Party receiving the Services.

**1.3 Definitions.** Capitalized terms used but not defined in this SOW have the meanings given to them in the Agreement. The following terms have the following meanings:

"**Acceptance**" has the meaning given in Section 6.3.

"**Acceptance Criteria**" means the functional, performance and interoperability criteria for the Integration Module set out in Exhibit B.

"**Acceptance Test Period**" means the period of fifteen (15) Business Days beginning on the day Distributor delivers a Deliverable for acceptance testing under Section 6.1.

"**Deliverables**" means the Integration Module, the Integration Documentation and each other item that Distributor is required to deliver under Section 3.

"**Distributor Background Materials**" means the software libraries, interface templates, data-mapping tools, scripts and know-how that Distributor owned or developed before the SOW Effective Date, or develops independently of this SOW, and that Distributor incorporates into or uses to create a Deliverable, as listed in Exhibit C.

"**Integration Documentation**" means the installation guide, configuration guide, administrator guide, interface specification and release notes for the Integration Module.

"**Integration Module**" means the software module to be developed by Distributor under this SOW, known as "VetraLink," that runs as a service alongside VetraScan Connect software on a Customer's workstation or local server and exchanges patient demographic data, test orders and test results between VetraScan Connect software and each Supported PIMS, including all updates, corrections and new versions of it delivered by Distributor under this SOW.

"**Minav Materials**" means the VetraScan Connect software, its application programming interfaces, the VetraScan result message formats, the Minav Marks and any other software, data, specifications or materials that Minav provides to Distributor for use in performing the Services.

"**Project Managers**" has the meaning given in Section 10.1.

"**Supported PIMS**" means each practice-management information system listed in Part 2 of Exhibit A, in the versions stated there.

"**Warranty Period**" has the meaning given in Section 9.2.

## 2. SCOPE OF SERVICES

**2.1 Services.** Distributor shall perform the following Services:

(a) **Discovery and design.** Review the VetraScan Connect application programming interfaces and result message formats, and the published or licensed interface specifications of each Supported PIMS. Prepare a written functional design and data-mapping specification for the Integration Module.

(b) **Development.** Develop the Integration Module in accordance with the approved functional design. This includes bidirectional order and result messaging, patient matching logic, unit-of-measure and reference-interval mapping by species, error queuing and retry, and an administrator console for configuration and logging.

(c) **Testing.** Perform unit, integration and regression testing of the Integration Module against each Supported PIMS in a test environment. Perform interoperability testing with VS-C200, VS-C400 and VS-H100 Analyzers running VetraScan Connect software.

(d) **Beta deployment.** Install and support the Integration Module at not fewer than eight (8) and not more than twelve (12) Customer sites in the Territory selected jointly by the Project Managers (the "**Beta Sites**"). Collect and resolve defects reported during the beta period.

(e) **Documentation and training.** Prepare the Integration Documentation. Deliver two (2) remote training sessions for Minav's technical support staff on installation, configuration and troubleshooting of the Integration Module.

(f) **Release support.** Prepare the general availability release package for the Integration Module and support Minav during the first thirty (30) days after general availability under Section 4.2.

**2.2 Out of Scope.** The following are not included in the Services unless added by a Change Order under Section 11:

(a) integration with any practice-management system other than a Supported PIMS;

(b) integration with reference laboratory systems, imaging systems or any analyzer other than the Analyzers;

(c) hosting, cloud deployment or software-as-a-service operation of the Integration Module;

(d) first-line support of the Integration Module after the Warranty Period; and

(e) any modification to VetraScan Connect software itself.

**2.3 Minav Responsibilities.** Minav shall:

(a) give Distributor, within ten (10) Business Days after the SOW Effective Date, access to the VetraScan Connect software development kit, test licenses, application programming interface documentation and result message specifications;

(b) supply not fewer than two (2) VS-C200 Analyzers and one (1) VS-H100 Analyzer on loan for use in Distributor's test environment for the duration of the Services;

(c) make available a technical contact with knowledge of VetraScan Connect software for up to eight (8) hours per week during the development and testing phases;

(d) review and approve or reject each design document and Deliverable within the periods stated in this SOW; and

(e) obtain, or reimburse Distributor at cost for, any developer program membership or test-environment license that a Supported PIMS vendor requires for interface development, as listed in Part 3 of Exhibit A.

**2.4 Dependencies.** If Minav fails to perform a responsibility under Section 2.3 when due and the failure delays the Services, each affected date in Section 4 is extended by the period of the delay. Distributor shall notify Minav in writing promptly after it becomes aware of any such delay.

## 3. DELIVERABLES

**3.1 Deliverables.** Distributor shall deliver the following Deliverables:

| No. | Deliverable | Description |
|---|---|---|
| D-1 | Functional Design and Data-Mapping Specification | Written design describing the architecture, message flows, data mappings, error handling and security controls of the Integration Module |
| D-2 | Integration Module, Beta Release | Installable build of the Integration Module supporting all Supported PIMS, suitable for deployment at the Beta Sites |
| D-3 | Beta Report | Report on Beta Site deployments, defects found and resolved, and open items |
| D-4 | Integration Module, Release Candidate | Installable build incorporating all corrections from the beta period, submitted for final acceptance |
| D-5 | Integration Documentation | Installation, configuration and administrator guides, interface specification and release notes |
| D-6 | Source Code Package | Complete source code, build scripts and dependency list for the Integration Module, excluding Distributor Background Materials delivered in object code only |

**3.2 Form of Delivery.** Distributor shall deliver software Deliverables in installable form through a secure file-transfer site designated by Minav. It shall deliver document Deliverables in editable electronic format and in portable document format.

**3.3 Open-Source Components.** Distributor shall not include in any Deliverable any open-source software licensed on terms that would require Minav to disclose or license the source code of VetraScan Connect software or of the Integration Module to third parties. Distributor shall list each open-source component of the Integration Module, and its license, in Exhibit C as updated with each software Deliverable.

## 4. SCHEDULE AND MILESTONES

**4.1 Milestones.** Distributor shall use commercially reasonable efforts to achieve the following milestones by the target dates stated:

| Milestone | Description | Target Date |
|---|---|---|
| M-1 | Project kickoff and delivery of project plan | September 19, 2025 |
| M-2 | Acceptance of D-1 (Functional Design and Data-Mapping Specification) | November 14, 2025 |
| M-3 | Delivery of D-2 (Beta Release) and start of beta deployment | February 27, 2026 |
| M-4 | Delivery of D-3 (Beta Report) | May 15, 2026 |
| M-5 | Acceptance of D-4, D-5 and D-6 (Final Acceptance) | July 31, 2026 |

**4.2 General Availability.** Minav shall decide the date on which it makes the Integration Module generally available to Customers. Distributor's release support under Section 2.1(f) begins on that date, but not earlier than Final Acceptance.

**4.3 Project Plan.** Within the period stated for Milestone M-1, Distributor shall deliver a detailed project plan showing tasks, resources, dependencies and interim review points. The project plan is a management tool and does not amend this SOW.

**4.4 Status Reporting.** Distributor shall deliver a written status report every two (2) weeks during the Services. Each report shall show progress against the project plan, risks and issues, and any expected change to a milestone date.

## 5. FEES AND PAYMENT

**5.1 Fixed Fee.** In consideration of the Services and the Deliverables, Minav shall pay Distributor a fixed fee of $240,000 (the "**Fixed Fee**"). The Fixed Fee covers all Services and Deliverables described in Sections 2 and 3, including the Warranty Period services under Section 9.2.

**5.2 Milestone Payments.** Distributor may invoice the Fixed Fee in the following installments:

| Milestone | Payment | Amount |
|---|---|---|
| M-1 | Project kickoff | $48,000 |
| M-2 | Acceptance of D-1 | $48,000 |
| M-3 | Delivery of D-2 and start of beta deployment | $48,000 |
| M-5 | Final Acceptance | $96,000 |
| | **Total** | **$240,000** |

**5.3 Invoicing and Payment.** Distributor may issue each invoice on or after the date on which the applicable milestone is achieved. Minav shall pay each undisputed invoice within thirty (30) days after the invoice date by wire transfer or ACH to the account designated by Distributor in writing. Minav may withhold any amount disputed in good faith by written notice delivered before the due date, stating the basis of the dispute in reasonable detail, and shall pay the undisputed portion when due. Section 8.6 of the Agreement applies to late payment of undisputed amounts under this SOW, with references to Minav read as references to Distributor and references to shipments read as references to the Services.

**5.4 Expenses.** The Fixed Fee includes all of Distributor's labor and overhead. Minav shall reimburse Distributor at cost for (a) reasonable travel expenses for Beta Site visits outside the Commonwealth of Pennsylvania that Minav approves in advance in writing, and (b) the developer program and test-environment license fees listed in Part 3 of Exhibit A, to the extent Minav does not pay them directly. Distributor shall invoice reimbursable expenses monthly in arrears with receipts.

**5.5 Change Orders.** Fees for any additional services under a Change Order are payable as stated in that Change Order.

**5.6 Minimum Purchase Commitment.** Under Section 11.5 of the Agreement, the Fixed Fee and all other amounts payable under this SOW are not counted toward the Minimum Purchase Commitment.

**5.7 Taxes.** The Fixed Fee excludes sales, use and similar taxes. Minav shall pay any such taxes imposed on the Services or the Deliverables, other than taxes on Distributor's net income, unless Minav provides a valid exemption certificate.

## 6. ACCEPTANCE

**6.1 Delivery for Testing.** Distributor shall notify Minav in writing when a Deliverable is ready for acceptance testing. For software Deliverables, the notice shall include a summary of the test results obtained by Distributor.

**6.2 Testing.** During the Acceptance Test Period, Minav shall test the Deliverable against the Acceptance Criteria and, for document Deliverables, review it for completeness and accuracy. Distributor shall provide reasonable assistance during testing.

**6.3 Acceptance or Rejection.** Before the end of the Acceptance Test Period, Minav shall either (a) accept the Deliverable by written notice ("**Acceptance**"), or (b) reject it by written notice describing each failure to meet the Acceptance Criteria in reasonable detail. Minav may not reject a Deliverable for minor defects that do not materially affect its operation, and shall list those defects for correction in the next release.

**6.4 Correction and Retesting.** If Minav rejects a Deliverable, Distributor shall correct the failures described in the rejection notice and redeliver the Deliverable within fifteen (15) Business Days. A new Acceptance Test Period, limited to the corrected failures and any functions they affect, then begins.

**6.5 Repeated Failure.** If a software Deliverable fails to meet the Acceptance Criteria after its third delivery for testing, Minav may, by written notice, either (a) require Distributor to continue corrections on a schedule agreed by the Project Managers, or (b) terminate this SOW under Section 12.3.

**6.6 Deemed Acceptance.** A Deliverable is deemed accepted if Minav does not deliver an acceptance or rejection notice before the end of the Acceptance Test Period, or if Minav makes the Deliverable available to Customers other than the Beta Sites before Acceptance.

**6.7 Final Acceptance.** "**Final Acceptance**" means Acceptance of all of D-4, D-5 and D-6.

## 7. OWNERSHIP AND LICENSES

**7.1 Ownership of Deliverables.** Upon payment of the Fixed Fee in full, Minav will own all right, title and interest in and to the Deliverables, excluding the Distributor Background Materials, and all Intellectual Property Rights in them. Distributor assigns those rights to Minav effective upon that payment and shall sign any document that Minav reasonably requests to record the assignment.

**7.2 Distributor Background Materials.** Distributor retains all right, title and interest in and to the Distributor Background Materials. Distributor grants Minav and its Affiliates a non-exclusive, perpetual, irrevocable, royalty-free, worldwide license to use, copy, modify and distribute the Distributor Background Materials solely as part of, or to support, the Integration Module, and to sublicense those rights to Customers and to Minav's distributors of the Products.

**7.3 Minav Materials.** As between the Parties, Minav owns the Minav Materials under Section 11.1 of the Agreement. Minav grants Distributor a non-exclusive, non-transferable, royalty-free license during the term of this SOW to use the Minav Materials solely to perform the Services. Distributor shall not use the VetraScan Connect software development kit for any other purpose. Section 11.3 of the Agreement otherwise continues to apply to VetraScan Connect software.

**7.4 License to Distributor.** Following Final Acceptance, Minav grants Distributor, during the Term of the Agreement, a non-exclusive, royalty-free license to install, configure and support the Integration Module for Customers in the Territory and to provide copies of it to Customers under the end-user terms that Minav provides for VetraScan Connect software.

**7.5 Customer Data.** Data processed by the Integration Module at Customer sites remains the property of the Customer. Section 11.4 of the Agreement applies to any Customer information that Distributor provides to Minav in connection with the Beta Sites.

## 8. INTELLECTUAL PROPERTY INDEMNITY

**8.1 Indemnification by Distributor.** Distributor shall defend, indemnify and hold harmless Minav and its Indemnified Persons from and against all Losses arising out of any Third-Party IP Claim alleging that the Integration Module, the Integration Documentation or any Distributor Background Materials, or their use, reproduction or distribution by Minav, its Affiliates, its distributors or Customers in accordance with this SOW and the Integration Documentation, infringes, misappropriates or otherwise violates the Intellectual Property Rights of a third party.

**8.2 Exclusions.** Distributor has no obligation under Section 8.1 to the extent a Third-Party IP Claim arises from:

(a) the Minav Materials, or Distributor's compliance with a specification or instruction given by Minav in writing that required the alleged infringement;

(b) any modification of the Integration Module made by any person other than Distributor or its subcontractors, where the claim would not have arisen but for that modification;

(c) the combination of the Integration Module with any software, hardware or data not supplied by Distributor and not identified in the Integration Documentation or Exhibit A as required or supported, where the claim would not have arisen but for that combination; or

(d) the use of any version of the Integration Module other than the most recent version Distributor has made available, if the most recent version would have avoided the alleged infringement and Distributor gave Minav notice of it.

**8.3 Mitigation.** If the Integration Module becomes, or in Distributor's reasonable opinion is likely to become, the subject of a Third-Party IP Claim, Distributor shall, at its option and expense:

(a) procure for Minav, its distributors and Customers the right to continue using and distributing the Integration Module;

(b) modify the Integration Module so that it is non-infringing without materially reducing its functionality; or

(c) replace the Integration Module with non-infringing software of substantially equivalent functionality.

If none of these options is commercially reasonable, Distributor may require Minav to stop distributing the affected Integration Module, in which case Distributor shall refund to Minav the Fixed Fee paid, less one-sixtieth (1/60) of that amount for each full month elapsed since Final Acceptance. Distributor's obligations under this Section 8.3 are in addition to its obligations under Section 8.1.

**8.4 Procedure.** Section 10.4 of the Agreement applies to each claim under Section 8.1, with Minav as the Indemnified Party and Distributor as the Indemnifying Party.

**8.5 Minav Materials.** Section 10.3 of the Agreement does not apply to the Integration Module. Any Third-Party IP Claim relating to the Minav Materials, to the extent of those materials, remains subject to Section 10.3 of the Agreement.

## 9. WARRANTIES

**9.1 Performance.** Distributor warrants that it will perform the Services in a professional and workmanlike manner, using personnel with the skills and experience reasonably required, and in accordance with generally accepted software development practices.

**9.2 Conformity.** Distributor warrants that, for ninety (90) days after Final Acceptance (the "**Warranty Period**"), the Integration Module will conform in all material respects to the Acceptance Criteria and the Integration Documentation when installed and operated in accordance with the Integration Documentation. Distributor shall correct, at no additional charge, any non-conformity reported by Minav in writing during the Warranty Period. It shall respond to a severity-one defect (loss of result transfer at a Customer site) within four (4) business hours and use commercially reasonable efforts to provide a fix or workaround within two (2) Business Days.

**9.3 Malicious Code.** Distributor warrants that no Deliverable, when delivered, will contain any virus, malicious code, time bomb, back door or disabling device.

**9.4 Security.** Distributor warrants that the Integration Module will transmit data over encrypted connections where the Supported PIMS supports them, will store credentials only in encrypted form, and will not transmit Customer data to any destination other than the configured VetraScan Connect instance and the configured Supported PIMS.

**9.5 Disclaimer.** EXCEPT AS EXPRESSLY STATED IN THIS SOW, DISTRIBUTOR MAKES NO OTHER WARRANTY, EXPRESS OR IMPLIED, WITH RESPECT TO THE SERVICES OR THE DELIVERABLES, AND DISCLAIMS ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE.

## 10. PERSONNEL AND GOVERNANCE

**10.1 Project Managers.** Each Party shall appoint a project manager with authority to make day-to-day decisions about the Services (each, a "**Project Manager**"). The initial Project Managers are:

- For Minav: Director, Connected Diagnostics, Minav Diagnostics, Inc.
- For Distributor: Manager, Technical Services, Dodax Animal Health Supply, LLC

Either Party may replace its Project Manager by written notice to the other.

**10.2 Key Personnel.** Distributor shall assign a lead developer and a test lead to the Services for their duration and shall not reassign either of them without at least ten (10) Business Days' prior notice to Minav, except for illness, resignation or termination of employment.

**10.3 Subcontractors.** Distributor may use subcontractors to perform parts of the Services with Minav's prior written consent, not to be unreasonably withheld. Distributor remains responsible for the performance of its subcontractors and shall ensure that each subcontractor assigns to Distributor all Intellectual Property Rights in its work product so that Distributor can perform Section 7.1.

**10.4 Steering Meetings.** The Project Managers shall meet at least monthly, by video conference or in person, to review progress, risks and Change Order requests.

**10.5 Independent Contractor.** Section 3.6 of the Agreement applies to the Services. Distributor's personnel are not employees or agents of Minav.

**10.6 Site Rules.** When on Customer premises at Beta Sites, Distributor's personnel shall follow the Customer's reasonable safety, biosecurity and confidentiality rules.

## 11. CHANGE CONTROL

**11.1 Change Requests.** Either Party may request a change to the scope, Deliverables, schedule or Acceptance Criteria by written request to the other Party's Project Manager.

**11.2 Change Proposal.** Within ten (10) Business Days after receiving or making a change request, Distributor shall provide a written proposal describing the effect of the change on the Services, the schedule and the fees.

**11.3 Change Orders.** A change takes effect only when the Parties sign a written change order that refers to this SOW (a "**Change Order**"). Neither Party is obliged to agree to a Change Order. Until a Change Order is signed, Distributor shall continue to perform the Services without the requested change.

## 12. TERM AND TERMINATION

**12.1 Term.** This SOW begins on the SOW Effective Date and continues until the end of the Warranty Period, unless terminated earlier under this Section 12.

**12.2 Termination for Convenience.** Minav may terminate this SOW for convenience on thirty (30) days' written notice to Distributor. On that termination, Minav shall pay Distributor (a) each milestone payment for a milestone achieved before the termination date, (b) for work performed toward the next milestone, a proportionate part of that milestone payment based on the work completed, as reasonably documented by Distributor, and (c) reimbursable expenses incurred before the termination date.

**12.3 Termination for Breach.** Either Party may terminate this SOW by written notice if the other Party materially breaches this SOW and fails to cure the breach within thirty (30) days after receiving written notice describing it in reasonable detail. Minav may also terminate this SOW under Section 6.5(b). If Minav terminates under this Section 12.3 for Distributor's breach, Minav is not required to pay any milestone payment that had not become payable before the termination date.

**12.4 Effect on Agreement.** Termination of this SOW does not terminate the Agreement. Termination or expiration of the Agreement terminates this SOW on the same date, and Section 12.2 then applies as if Minav had terminated this SOW for convenience, unless the Agreement is terminated by Minav for Distributor's breach.

**12.5 Delivery on Termination.** Within ten (10) Business Days after any termination of this SOW, Distributor shall deliver to Minav all work in progress on the Deliverables, including source code, in its then-current form, and shall return the loaned Analyzers and the VetraScan Connect software development kit.

**12.6 Survival.** Sections 5.3, 7, 8, 9.3, 9.5, 12.4 through 12.6 and 13 survive the expiration or termination of this SOW.

## 13. GENERAL

**13.1 Confidentiality.** Under Section 13.1 of the Agreement, this SOW is Confidential Information of both Parties. The Minav Materials and the source code of the Integration Module are Minav's Confidential Information. The Distributor Background Materials are Distributor's Confidential Information.

**13.2 Notices.** Notices under this SOW shall be given in accordance with Section 16.7 of the Agreement, with a copy to the other Party's Project Manager. Routine project communications, including status reports and acceptance and rejection notices, may be given by electronic mail between the Project Managers.

**13.3 Disputes.** Section 16.2 of the Agreement applies to any dispute under this SOW. The Project Managers shall first try to resolve the dispute for ten (10) Business Days before it is escalated to senior executives.

**13.4 Amendment.** This SOW may be amended only by a Change Order or by another written instrument that refers to this SOW and is signed by authorized representatives of both Parties.

**13.5 Counterparts; Electronic Signatures.** This SOW may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic mail in portable document format or by a recognized electronic signature service are effective as originals.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**MINAV DIAGNOSTICS, INC.**

By: ______________________________
Name: Laurel K. Abernathy
Title: Chief Commercial Officer
Date: August 29, 2025

**DODAX ANIMAL HEALTH SUPPLY, LLC**

By: ______________________________
Name: Gregory T. Hollis
Title: President
Date: September 2, 2025

---

## EXHIBIT A — TECHNICAL ENVIRONMENT

### Part 1. Analyzers and VetraScan Connect

| Item | Version |
|---|---|
| VS-C200 Chemistry Analyzer | Firmware 3.8 or later |
| VS-C400 Chemistry Analyzer | Firmware 3.8 or later |
| VS-H100 Hematology Analyzer | Firmware 2.5 or later |
| VetraScan Connect software | Version 4.0 or later |
| Workstation operating system | Windows 10 (64-bit) or Windows 11 (64-bit) |

### Part 2. Supported PIMS

| Supported PIMS | Deployment | Supported Versions |
|---|---|---|
| ClinicTrack Pro | On-premises | 11.x and 12.x |
| PawLedger | Cloud | Current production release |
| VetCore Cloud | Cloud | Current production release |
| HarborVet Practice Manager | On-premises | 8.2 and later |

### Part 3. Developer Programs and Test Licenses

| Supported PIMS | Program or License | Estimated Annual Cost |
|---|---|---|
| ClinicTrack Pro | Integration Partner Program | $6,000 |
| PawLedger | API Partner Sandbox | $4,500 |
| VetCore Cloud | Developer Access | No charge |
| HarborVet Practice Manager | Interface Test License | $3,000 |

## EXHIBIT B — ACCEPTANCE CRITERIA

1. **Order transfer.** Test orders created in each Supported PIMS appear in the VetraScan Connect worklist within thirty (30) seconds, with correct patient identifier, species, test code and requesting veterinarian, in at least 99.5% of 1,000 test transactions per Supported PIMS.
2. **Result transfer.** Completed results from each Analyzer post to the correct patient record in each Supported PIMS within sixty (60) seconds after result release, with correct values, units, reference intervals and flags, in at least 99.5% of 1,000 test transactions per Supported PIMS.
3. **Patient matching.** Results that cannot be matched to a single patient record are held in the error queue for manual matching and are never posted to an incorrect record.
4. **Resilience.** No transaction is lost when the network connection to the Supported PIMS is interrupted for up to twenty-four (24) hours. Queued transactions are delivered in order when the connection is restored.
5. **Administration.** The administrator console allows configuration of each Supported PIMS connection, test-code mapping and logging level without editing configuration files.
6. **Documentation.** The Integration Documentation allows a certified field service technician to install and configure the Integration Module at a single-workstation site in not more than two (2) hours.

## EXHIBIT C — DISTRIBUTOR BACKGROUND MATERIALS AND OPEN-SOURCE COMPONENTS

### Part 1. Distributor Background Materials

1. Dodax LabBridge HL7 message parsing library (object code).
2. Dodax interface template set for ClinicTrack Pro and HarborVet Practice Manager.
3. Dodax species reference-interval mapping tables (data files).
4. Dodax site-deployment and configuration scripts.

### Part 2. Open-Source Components

| Component | License |
|---|---|
| Newtonsoft.Json | MIT License |
| Serilog | Apache License 2.0 |
| SQLite | Public domain |
| Polly | BSD 3-Clause License |

This Exhibit C will be updated with each software Deliverable under Section 3.3.