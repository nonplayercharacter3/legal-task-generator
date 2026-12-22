**DRAFT v0.3: FOR DISCUSSION PURPOSES ONLY**
**Prepared by Puseirt Galley Systems, Inc. | Circulated February 6, 2026 | Not for signature**
**Subject to contract. This draft does not bind either Party.**

# STATEMENT OF WORK NO. 1
## GalleyPoint Implementation Services: Initial Licensed Sites

This Statement of Work No. 1 (this "**SOW**") is entered into as of [●], 2026 (the "**SOW Effective Date**") by and between **Puseirt Galley Systems, Inc.**, a Delaware corporation ("**Licensor**"), and **Zibel Inflight Provisions, LLC**, a Delaware limited liability company ("**Licensee**").

This SOW is issued under the Software License Agreement between Licensor and Licensee dated as of [March 2, 2026] (the "**Agreement**"). It is a Statement of Work for Implementation Services under Section 3.2 of the Agreement and is subject to and governed by the Agreement.

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Agreement Definitions.** Capitalized terms used but not defined in this SOW have the meanings given in the Agreement. References in this SOW to Sections are to sections of this SOW unless they expressly refer to the Agreement.

**1.2 SOW Definitions.** In this SOW:

(a) "**Acceptance**" means acceptance of a Deliverable or Milestone in accordance with Section 7, and "**Accepted**" has a corresponding meaning.

(b) "**Acceptance Criteria**" means, for each Deliverable or Milestone, the criteria set out in Exhibit 2.

(c) "**Cutover**" means the transition of a Licensed Site from Licensee's existing planning tools and spreadsheets to live production use of the Platform.

(d) "**Deliverables**" means the items listed as deliverables in Section 4 and Exhibit 1.

(e) "**Go-Live**" means, for each Initial Site, the date on which Cutover at that site is completed and the site begins live production use of the Platform.

(f) "**Hypercare Period**" means, for each Initial Site, the period of ten (10) Business Days beginning on its Go-Live.

(g) "**Initial Sites**" means the Charlotte Flight Kitchen, the Raleigh-Durham Flight Kitchen and the Richmond Flight Kitchen, each as listed in Exhibit A to the Agreement.

(h) "**Milestone**" means each milestone listed in Section 6.

(i) "**Project**" means the implementation of the Platform at the Initial Sites described in this SOW.

(j) "**Project Plan**" means the detailed project plan prepared under Section 4.1(b), as updated from time to time in accordance with Section 8.

(k) "**Steering Committee**" means the committee described in Section 9.3.

## 2. PURPOSE AND OVERVIEW

**2.1 Purpose.** The purpose of the Project is to configure the Platform for Licensee's operations at the Initial Sites, migrate Licensee's historical data, integrate the Platform with Licensee's order-intake channels, train Licensee's personnel, and bring each Initial Site into live production use.

**2.2 Rollout Sequence.** The Parties expect to implement the Project in the following sequence: (a) Charlotte Flight Kitchen; (b) Raleigh-Durham Flight Kitchen; and (c) Richmond Flight Kitchen. The configuration established for the Charlotte Flight Kitchen will serve as the baseline template for the later sites, adjusted for site-specific airline customers, equipment and volumes.

**2.3 Target Timeline.** The Parties currently expect Project kickoff in April 2026, Go-Live at the Charlotte Flight Kitchen in June 2026, and Go-Live at the remaining Initial Sites in the third quarter of 2026. The target dates for each Milestone are set out in Section 6. The Project Plan will set out the detailed schedule.

## 3. SCOPE OF SERVICES

**3.1 Project Mobilization.** Licensor shall:

(a) assign the Licensor personnel described in Section 9.1;

(b) conduct a kickoff workshop at the Charlotte Flight Kitchen with Licensee's Project Manager and site supervisors;

(c) review Licensee's current meal-count forecasting, galley load planning, special-meal handling and bonded-store processes at each Initial Site; and

(d) prepare the Project Plan and the Solution Design Document described in Section 4.1.

**3.2 Platform Configuration.** Licensor shall configure the Platform for each Initial Site. Configuration includes:

(a) the meal specifications, menu cycles and service classes used by each of Licensee's airline customers served from that site;

(b) airline customer service profiles, including flight schedules, galley configurations by aircraft type, uplift ratios and cut-off times for meal-count changes;

(c) galley equipment libraries, including trolley, drawer, oven insert and container types, and the label templates used for trolley and drawer labels;

(d) allergen and special-meal codes, mapping of Licensee's special-meal codes to the codes used by each airline customer, and the flagging rules that apply to each code;

(e) bonded-store item master data, storage locations and reporting formats; and

(f) user roles, permissions and Authorized User accounts for each site.

**3.3 Data Migration.** Licensor shall migrate the following data from Licensee's existing systems and files into the Platform:

(a) historical meal-count data for each Initial Site for the twenty-four (24) months before the applicable Cutover, for use in meal-count forecasting;

(b) current menu specifications and meal specifications;

(c) current bonded-store inventory balances and item master data; and

(d) current airline customer service profiles.

Licensor shall provide Licensee with data templates and field mapping specifications. Licensee shall extract its data and deliver it in accordance with those templates. Licensor shall cleanse, transform, validate and load the data and shall provide a reconciliation report for each data set. Migration and handling of Licensee Data shall be carried out in accordance with the Agreement.

**3.4 Integration.** Licensor shall configure integration between the Platform and Licensee's existing order-intake channels. These are:

(a) the email-based meal order and meal-count revision process used by Licensee's airline customers, through the Platform's inbound order parsing function; and

(b) structured file transfers (CSV) from those airline customers that provide meal orders in file form, through secure file transfer.

Integration with any other system, including Licensee's accounting or payroll systems, is outside the scope of this SOW. It may be added only through the change control procedure in Section 8.

**3.5 Testing.** Licensor shall carry out system testing of the configured Platform before making it available to Licensee for user acceptance testing. Licensor shall support Licensee's user acceptance testing at each Initial Site in accordance with the test scripts agreed under Section 4.1(d). Testing at each site shall include end-to-end validation that special-meal and allergen records entered or received for that site display, flag and print correctly on galley load plans, trolley labels and special-meal manifests.

**3.6 Training.** Licensor shall provide the following training:

(a) on-site, instructor-led training for site supervisors at each Initial Site, comprising up to three (3) sessions of four (4) hours each per site, for up to twelve (12) participants per session;

(b) train-the-trainer sessions for up to six (6) Licensee super-users, delivered at the Charlotte Flight Kitchen;

(c) remote administrator training for Licensee's IT and Security Contact and up to three (3) other designated administrators; and

(d) training materials in electronic form. Licensee may reproduce these for its internal use in accordance with Section 2.5 of the Agreement.

**3.7 Cutover and Go-Live Support.** For each Initial Site, Licensor shall:

(a) prepare a Cutover plan;

(b) perform the final data load;

(c) provide on-site support at the site during the first three (3) days of live production use, including during the peak production periods for that site; and

(d) provide remote support throughout the Hypercare Period, with a named Licensor consultant available to Licensee by telephone during the peak production periods.

**3.8 Project Closure.** At the end of the Hypercare Period for the Richmond Flight Kitchen, Licensor shall deliver a Project closure report. The report shall summarize the Deliverables completed, open issues and their planned resolution, and the transition of Licensee to Support Services under the Service Level Schedule.

## 4. DELIVERABLES

**4.1 Deliverables.** Licensor shall provide the following Deliverables:

(a) **Kickoff Workshop Summary.** A written summary of the kickoff workshop and the current-state process review for each Initial Site.

(b) **Project Plan.** A detailed project plan setting out tasks, responsibilities, dependencies and dates for each Milestone.

(c) **Solution Design Document.** A document describing the configuration of the Platform for the Initial Sites, including meal specifications, service profiles, galley equipment libraries, special-meal and allergen code mapping, bonded-store set-up, user roles and integration design.

(d) **Test Strategy and Test Scripts.** A test strategy and test scripts for system testing and user acceptance testing, including test scripts for special-meal and allergen handling.

(e) **Data Migration Reconciliation Reports.** A reconciliation report for each migrated data set at each Initial Site.

(f) **Training Materials.** Training materials for each audience described in Section 3.6.

(g) **Cutover Plans.** A Cutover plan for each Initial Site.

(h) **Custom Report Templates.** The custom output templates and data extracts listed in Exhibit 1, Part B.

(i) **Project Closure Report.** The report described in Section 3.8.

**4.2 Ownership of Deliverables.** The custom report templates and data extracts listed in Exhibit 1, Part B are identified as Licensee deliverables for purposes of Section 7.3 of the Agreement. Ownership of those Deliverables, and the license to any underlying Licensor materials, is governed by Section 7.3 of the Agreement. All other Deliverables are provided to Licensee for its use in connection with the Platform in accordance with the Agreement.

## 5. LICENSEE RESPONSIBILITIES

**5.1 General.** In addition to its responsibilities under Section 4.1 of the Agreement, Licensee shall:

(a) make its Project Manager available for not less than twenty (20) hours per week during the Project;

(b) make the site manager and at least two (2) site supervisors at each Initial Site available for configuration workshops, testing and training, as scheduled in the Project Plan;

(c) deliver extracted data in accordance with the data templates within ten (10) Business Days after Licensor provides them, and review each reconciliation report within five (5) Business Days after receipt;

(d) provide current menu cycles, meal specifications and special-meal code lists for each airline customer served from each Initial Site;

(e) coordinate with its airline customers for any changes to their order submission processes required by the integration described in Section 3.4;

(f) provide Licensor personnel with workspace, network access, security badges and site escorts at each Initial Site as reasonably required, in accordance with Section 3.7 of the Agreement;

(g) install and test, before the scheduled start of user acceptance testing at each Initial Site, the workstations, tablets and label printers required under Section 4.1(c) of the Agreement; and

(h) carry out user acceptance testing in accordance with the agreed test scripts and within the time periods set out in the Project Plan.

**5.2 Dependencies.** If Licensee does not perform a responsibility in Section 5.1 on time, and the failure delays Licensor's performance, Licensor shall notify Licensee promptly in writing. The affected dates in the Project Plan shall be extended by a period reasonably reflecting the delay. Any resulting change to the Implementation Fees shall be handled under Section 8.

## 6. MILESTONES AND TARGET DATES

The Milestones and target dates for the Project are as follows. The target dates are subject to the Project Plan and to Section 5.2.

| No. | Milestone | Key Deliverables | Target Date |
|---|---|---|---|
| M1 | Project mobilization complete | Kickoff Workshop Summary; Project Plan | April 24, 2026 |
| M2 | Solution design approved | Solution Design Document; Test Strategy and Test Scripts | May 15, 2026 |
| M3 | Charlotte Flight Kitchen configured and tested | Data Migration Reconciliation Reports (Charlotte); Training Materials; Cutover Plan (Charlotte) | June 12, 2026 |
| M4 | Go-Live: Charlotte Flight Kitchen | Completion of Hypercare Period (Charlotte) | June 22, 2026 |
| M5 | Go-Live: Raleigh-Durham Flight Kitchen | Data Migration Reconciliation Reports and Cutover Plan (Raleigh-Durham); completion of Hypercare Period | August 10, 2026 |
| M6 | Go-Live: Richmond Flight Kitchen | Data Migration Reconciliation Reports and Cutover Plan (Richmond); completion of Hypercare Period | September 21, 2026 |
| M7 | Project closure | Custom Report Templates; Project Closure Report | October 9, 2026 |

*[Draft note: Target dates to be revisited once signing date of the Agreement is confirmed.]*

## 7. ACCEPTANCE

**7.1 Document Deliverables.** For each Deliverable that is a document, Licensee shall, within five (5) Business Days after receipt, either accept it in writing or notify Licensor in writing of any respects in which it does not meet the applicable Acceptance Criteria. Licensor shall correct the identified non-conformities and resubmit the Deliverable within five (5) Business Days. The review process shall then repeat.

**7.2 Site Readiness and Go-Live.** For each Initial Site, Licensee shall perform user acceptance testing in accordance with the agreed test scripts. Licensee shall notify Licensor in writing of any test failures, classified as follows:

(a) **Critical:** prevents the use of a Core Function at the site, or causes special-meal or allergen records to be displayed, flagged or printed incorrectly;

(b) **Major:** materially impairs the use of a Core Function, but a reasonable workaround is available; and

(c) **Minor:** any other failure.

Go-Live shall not occur at a site while any Critical test failure remains open. Go-Live may occur with Major test failures open only with Licensee's written approval. Licensor shall correct all open test failures in accordance with the Project Plan.

**7.3 Milestone Acceptance.** A Milestone is Accepted when all Deliverables for that Milestone have been Accepted. For Milestones M4, M5 and M6, the Hypercare Period for the relevant site must also have ended with no open Critical or Major test failure. Licensee shall confirm Acceptance of each Milestone in writing within five (5) Business Days after the conditions in this Section 7.3 are met. Licensee shall not unreasonably withhold or delay that confirmation.

**7.4 Use Not Acceptance.** Live production use of the Platform at an Initial Site does not by itself constitute Acceptance of any Deliverable or Milestone.

**7.5 Subscription Start Date.** Licensor shall confirm the Subscription Start Date to Licensee in writing in accordance with the definition of that term in Section 1.1(u) of the Agreement. The Parties expect the Subscription Start Date to occur on Go-Live at the Charlotte Flight Kitchen.

## 8. CHANGE CONTROL

**8.1 Change Requests.** Either Party may request a change to the scope, Deliverables, Milestones or Implementation Fees under this SOW by submitting a written change request to the other Party's Project Manager. The request shall describe the proposed change and the reasons for it.

**8.2 Change Proposals.** Within five (5) Business Days after receiving or submitting a change request, Licensor shall prepare a written change proposal. The proposal shall describe the impact of the change on the scope, Deliverables, Project Plan and Implementation Fees, together with any assumptions.

**8.3 Change Orders.** No change shall be effective unless it is set out in a written change order that refers to this SOW and is signed by authorized representatives of both Parties. Until a change order is signed, each Party shall continue to perform this SOW without the requested change.

**8.4 Minor Adjustments.** The Parties' Project Managers may agree by email to adjustments to the dates in the Project Plan of up to ten (10) Business Days that do not change any Milestone target date in Section 6 or the Implementation Fees.

## 9. PROJECT GOVERNANCE AND PERSONNEL

**9.1 Licensor Personnel.** Licensor shall assign the following personnel to the Project, in accordance with Section 3.7 of the Agreement:

| Role | Responsibilities | Expected Allocation |
|---|---|---|
| Implementation Lead | Overall delivery; Licensor's primary contact | 50% |
| Solution Consultant | Configuration workshops; Solution Design Document; configuration | 100% during M2 and M3; 50% thereafter |
| Data Migration Specialist | Data templates; transformation; reconciliation | As required by the Project Plan |
| Integration Engineer | Order-intake integration | As required by the Project Plan |
| Training Consultant | Training delivery and materials | As required by the Project Plan |

**9.2 Licensee Personnel.** Licensee's Project Manager is Darnell O. Fitch. Licensee's IT and Security Contact is Priya Ramaswami-Hart. Licensee may change these individuals by notice to Licensor.

**9.3 Steering Committee.** The Steering Committee shall consist of Licensor's Implementation Lead and Vice President of Customer Operations and Licensee's Project Manager and Executive Sponsor. It shall meet by videoconference at least every two (2) weeks during the Project to review progress against the Project Plan, risks, issues and change requests.

**9.4 Status Reporting.** Licensor's Implementation Lead shall deliver a written status report to Licensee's Project Manager each week. The report shall cover progress against the Project Plan, completed and upcoming tasks, open issues and risks, and the status of any change requests.

**9.5 Issue Escalation.** Issues that the Project Managers cannot resolve within five (5) Business Days shall be escalated to the Steering Committee. Issues that the Steering Committee cannot resolve within a further five (5) Business Days shall be escalated to the Chief Executive Officer of each Party.

## 10. IMPLEMENTATION FEES AND PAYMENT

**10.1 Implementation Fees.** The Implementation Fees for the Services described in this SOW are a fixed fee of $148,500, payable by milestone as follows:

| Milestone | Percentage of Fixed Fee | Amount |
|---|---|---|
| M1: Project mobilization complete | 10% | $14,850 |
| M2: Solution design approved | 15% | $22,275 |
| M3: Charlotte Flight Kitchen configured and tested | 15% | $22,275 |
| M4: Go-Live, Charlotte Flight Kitchen | 20% | $29,700 |
| M5: Go-Live, Raleigh-Durham Flight Kitchen | 15% | $22,275 |
| M6: Go-Live, Richmond Flight Kitchen | 15% | $22,275 |
| M7: Project closure | 10% | $14,850 |
| **Total** | **100%** | **$148,500** |

**10.2 Invoicing.** Licensor may invoice the Implementation Fees for each Milestone after Licensee's confirmation of Acceptance of that Milestone under Section 7.3. Invoices shall comply with Section 5.3 of the Agreement and are payable in accordance with Section 5.4 of the Agreement. Section 5.5 of the Agreement applies to any disputed amount.

**10.3 Expenses.** Travel and lodging expenses of Licensor personnel performing on-site Services at the Initial Sites are reimbursable in accordance with Section 5.10 of the Agreement. Licensor shall submit an estimate of such expenses for each on-site visit to Licensee's Project Manager for approval before the visit.

**10.4 Taxes.** The Implementation Fees are exclusive of taxes. Section 5.7 of the Agreement applies.

**10.5 Additional Services.** Any services outside the scope of this SOW shall be performed only under a change order signed in accordance with Section 8.3 or a separate Statement of Work.

## 11. ASSUMPTIONS

The Implementation Fees and the Milestone target dates are based on the following assumptions. If any assumption proves incorrect, either Party may submit a change request under Section 8.

(a) Licensee serves no more than eight (8) airline customers in aggregate from the Initial Sites as of the SOW Effective Date.

(b) Historical meal-count data is available in electronic form for the full twenty-four (24) month period described in Section 3.3(a).

(c) No more than two (2) inbound order formats per airline customer require configuration.

(d) Licensee's special-meal code lists for each airline customer are complete and current at the start of the configuration workshops.

(e) Each Initial Site has stable wired or wireless network coverage in its assembly, dispatch and bonded-store areas, meeting the minimum technical requirements in the Documentation.

(f) Licensee personnel are available for training sessions during the hours scheduled in the Project Plan, outside the peak production periods notified by Licensee.

## 12. GENERAL

**12.1 Relationship to the Agreement.** This SOW is subject to and governed by the Agreement. Each Party's rights and obligations in connection with the Services under this SOW are as set out in the Agreement and this SOW.

**12.2 Notices.** Notices under this SOW shall be given in accordance with Section 16.1 of the Agreement. Status reports, change proposals and routine Project communications may be delivered by email between the Parties' Project Managers.

**12.3 Term of SOW.** This SOW commences on the SOW Effective Date and continues until Acceptance of Milestone M7, unless it is terminated earlier in accordance with the Agreement.

**12.4 Amendment.** This SOW may be amended only by a change order signed in accordance with Section 8.3 or by a written instrument that refers to this SOW and is signed by authorized representatives of both Parties.

**12.5 Counterparts and Electronic Signatures.** This SOW may be executed in counterparts and by electronic signature in the manner described in Section 16.15 of the Agreement.

*[Signature page follows.]*

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**PUSEIRT GALLEY SYSTEMS, INC.**

By: _______________________________
Name: [●]
Title: [●]
Date: [●]

**ZIBEL INFLIGHT PROVISIONS, LLC**

By: _______________________________
Name: [●]
Title: [●]
Date: [●]

---

## EXHIBIT 1: DELIVERABLES DETAIL

**Part A: Project Deliverables**

| Ref. | Deliverable | Format | Milestone |
|---|---|---|---|
| A1 | Kickoff Workshop Summary | PDF | M1 |
| A2 | Project Plan | Project schedule file and PDF | M1 |
| A3 | Solution Design Document | PDF | M2 |
| A4 | Test Strategy and Test Scripts | PDF and spreadsheet | M2 |
| A5 | Data Migration Reconciliation Reports (one per site per data set) | Spreadsheet | M3, M5, M6 |
| A6 | Training Materials | PDF and video | M3 |
| A7 | Cutover Plans (one per site) | PDF | M3, M5, M6 |
| A8 | Project Closure Report | PDF | M7 |

**Part B: Custom Report Templates and Data Extracts (Licensee deliverables)**

| Ref. | Item | Description |
|---|---|---|
| B1 | Daily Uplift Variance Report | Comparison of forecast and final meal counts by flight, airline customer and service class |
| B2 | Special-Meal Exception Report | Daily listing of special-meal orders received after cut-off, by flight and site |
| B3 | Bonded-Store Reconciliation Extract | Monthly extract of bonded-store movements and balances, in Licensee's specified CSV layout |
| B4 | Airline Customer Monthly Summary | Monthly meal volume and on-time uplift summary per airline customer |

## EXHIBIT 2: ACCEPTANCE CRITERIA

| Deliverable or Milestone | Acceptance Criteria |
|---|---|
| Kickoff Workshop Summary | Accurately records the workshop and the current-state processes at each Initial Site, as confirmed by Licensee's Project Manager |
| Project Plan | Covers all tasks, dependencies and Milestones in this SOW, with named owners and dates consistent with Section 6 |
| Solution Design Document | Addresses each configuration area in Section 3.2 and the integration design in Section 3.4; consistent with the Documentation |
| Test Strategy and Test Scripts | Covers each Core Function at each Initial Site, including end-to-end special-meal and allergen scenarios for each airline customer |
| Data Migration Reconciliation Reports | Record counts and control totals reconcile to source data; no unexplained variance; all exceptions identified and resolved or accepted by Licensee |
| Training Materials | Cover each Core Function for the relevant audience; consistent with the configured Platform |
| Cutover Plans | Identify sequencing, responsibilities, rollback steps and timing outside peak production periods |
| Go-Live (each site) | All user acceptance test scripts executed; no open Critical test failure; Major test failures open only with Licensee's written approval |
| Hypercare completion (each site) | Hypercare Period ended with no open Critical or Major test failure |
| Custom Report Templates | Each template produces the specified output accurately from production data at each Initial Site |
| Project Closure Report | Accurately summarizes completed Deliverables, open issues and transition to Support Services |

*[End of draft SOW v0.3.]*