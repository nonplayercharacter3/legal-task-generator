# STATEMENT OF WORK NO. 1

## Platform Implementation Services

| | |
|---|---|
| **SOW Number** | LSS-SOW-2026-001 |
| **SOW Date** | March 2, 2026 |
| **Licensor** | Laikoun Solar Software, Inc., 2200 Market Street, Suite 900, Philadelphia, Pennsylvania 19103 |
| **Customer** | Fousert Solar Installations, LLC, 418 Harbor Pointe Drive, Lewes, Delaware 19958 |
| **Governing Agreement** | Software License Agreement between Licensor and Customer dated as of March 2, 2026 (the "**Agreement**") |
| **Related Order Form** | Order Form No. LSS-2026-0117 dated March 2, 2026 (the "**Order Form**") |
| **Services Start Date** | March 9, 2026 |
| **Target Go-Live Date** | April 30, 2026 |

This Statement of Work (this "**SOW**") is entered into under the Agreement and describes the Professional Services that Licensor will perform to implement the Subscribed Modules for Customer. This SOW is a Statement of Work as defined in the Agreement and is governed by and incorporated into the Agreement.

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Defined Terms.** Capitalized terms used in this SOW and not defined in it have the meanings given in the Agreement or, where applicable, the Order Form. The following terms have the meanings set out below for purposes of this SOW.

1.2 "**Implementation Services**" means the Professional Services described in Section 2 and the activities described in Exhibit A.

1.3 "**Implementation Deliverables**" means the deliverables identified in Section 3.

1.4 "**Go-Live**" means the date on which Customer's Authorized Users begin using the Subscribed Modules in the Production Tenant to prepare designs and proposals for Homeowners in the ordinary course of Customer's business, following Customer's acceptance of the Go-Live Readiness Deliverable under Section 6.

1.5 "**Hypercare Period**" means the period of twenty (20) business days beginning on the first business day after Go-Live.

1.6 "**Legacy Systems**" means Customer's existing customer relationship management system, its shared-drive proposal template library and its current survey checklist spreadsheets, each as identified in the Discovery Report.

1.7 "**Milestone**" means each milestone described in Section 4.2.

1.8 "**Implementation Lead**" means the individual designated by a party under Section 7 as its principal point of contact for the Implementation Services.

1.9 **References.** References in this SOW to Sections of the Agreement are to Sections of the Agreement as in effect on the SOW Date. References to Sections of the Order Form are to Sections of the Order Form as in effect on the SOW Date. Unless otherwise stated, references to Sections are to sections of this SOW.

## 2. SCOPE OF SERVICES

2.1 **Overview.** Licensor shall perform the Implementation Services to configure, integrate and deploy the following Subscribed Modules for Customer's operations in Delaware, Maryland and New Jersey: Laikoun Design Studio, Laikoun ShadeSight, Laikoun ProposalPro and Laikoun Mobile Site Survey. The Implementation Services are organized into the five phases described in this Section 2 and further detailed in Exhibit A.

2.2 **Phase 1: Discovery and Planning.** Licensor shall:

(a) conduct a kickoff meeting with Customer's Implementation Lead and stakeholders from design, sales, field survey, project management and finance within five (5) business days after the Services Start Date;

(b) conduct up to six (6) discovery workshops, each of up to three (3) hours, to document Customer's current design, survey, proposal and sales workflows, including Customer's practices for each of its operating states;

(c) review Customer's Legacy Systems and identify the data sets to be migrated under Phase 3;

(d) prepare a written discovery report summarizing current-state workflows, the target configuration of the Subscribed Modules, data migration scope, integration requirements, identified risks and dependencies (the "**Discovery Report**"); and

(e) prepare a detailed implementation plan and schedule consistent with Exhibit B (the "**Implementation Plan**").

2.3 **Phase 2: Configuration.** Licensor shall, in the Sandbox Tenant and subsequently in the Production Tenant:

(a) configure Laikoun Design Studio with Customer's preferred module, inverter, optimizer, battery and racking selections from the equipment libraries, Customer's standard setback and fire-code pathway rule sets for the authorities having jurisdiction identified in the Discovery Report, string sizing preferences and single-line diagram title-block templates;

(b) configure Laikoun ShadeSight report templates, including the solar access, tilt and orientation factor and total solar resource fraction outputs required by the Delaware, Maryland and New Jersey incentive and interconnection programs identified in the Discovery Report;

(c) configure up to eight (8) branded Laikoun ProposalPro templates, incorporating Customer's logos and branding materials, cash, loan and lease scenario layouts, the utility rate and tariff data described in Section 2.3 of the Order Form, Customer's standard disclosures and the electronic signature workflow;

(d) configure up to four (4) Laikoun Mobile Site Survey checklists, including electrical panel capture fields, roof measurement fields and photograph requirements;

(e) configure user roles, permissions and the Authorized User structure described in Section 6 of the Order Form; and

(f) configure single sign-on with Customer's identity provider using SAML 2.0 and, at Customer's election, enforcement of multi-factor authentication, in accordance with Section 9.3 of the Order Form.

2.4 **Phase 3: Data Migration and Integration.** Licensor shall:

(a) prepare a data mapping document identifying, for each data set to be migrated from the Legacy Systems, the source fields, target fields, transformation rules and validation checks (the "**Data Mapping Document**");

(b) migrate up to two (2) test loads of Homeowner contact records, lead and opportunity records and associated site addresses from Customer's customer relationship management system into the Sandbox Tenant for Customer's validation;

(c) following Customer's written approval of the second test load, perform one (1) production load of those records into the Production Tenant;

(d) convert Customer's existing proposal disclosure language and survey checklist spreadsheets into the formats used by Laikoun ProposalPro and Laikoun Mobile Site Survey;

(e) configure and test Licensor's standard connector between the Platform and Customer's customer relationship management system, as listed in the Documentation, so that lead and opportunity status updates synchronize in both directions; and

(f) prepare a data migration reconciliation report showing record counts by data set, exception records and their resolution (the "**Migration Reconciliation Report**").

2.5 **Phase 4: Testing and Training.** Licensor shall:

(a) prepare user acceptance test scripts covering the principal design, shade analysis, proposal and site survey workflows documented in the Discovery Report (the "**UAT Scripts**");

(b) support Customer's user acceptance testing in the Sandbox Tenant over a period of up to ten (10) business days, including daily triage calls and correction of configuration defects identified by Customer;

(c) deliver up to six (6) live, instructor-led virtual training sessions, each of up to two (2) hours, organized by user role (Administrator, Designer, Sales Consultant and Surveyor);

(d) deliver one (1) on-site, full-day train-the-trainer session at Customer's Lewes, Delaware office for up to twelve (12) Customer personnel; and

(e) provide role-specific quick-reference guides and recorded copies of the virtual training sessions for Customer's internal use during the Subscription Term.

2.6 **Phase 5: Go-Live and Hypercare.** Licensor shall:

(a) prepare a go-live readiness checklist and cutover plan, and confirm in writing that all configuration, migration and integration activities required for Go-Live have been completed (the "**Go-Live Readiness Deliverable**");

(b) support Customer's cutover to the Production Tenant, including availability of Licensor's implementation team during Customer's business hours on the Go-Live date;

(c) during the Hypercare Period, provide a dedicated implementation consultant available during 8:00 a.m. to 6:00 p.m. Eastern Time on business days, hold twice-weekly status calls and prioritize resolution of configuration defects reported by Customer; and

(d) at the end of the Hypercare Period, conduct a transition meeting with Customer and Customer's named customer success manager under Section 8.3 of the Order Form, and deliver a closure report summarizing completed activities, open items and recommended next steps (the "**Closure Report**").

2.7 **Out of Scope.** The following are outside the scope of this SOW and, if requested by Customer, shall be performed only under a change order under Section 8 or a separate Statement of Work: (a) custom software development or extensions to the Platform beyond configuration of standard features; (b) integrations with systems other than Customer's customer relationship management system through Licensor's standard connector; (c) migration of data from sources other than the Legacy Systems; (d) more than two (2) test loads or one (1) production load of migrated data; (e) training sessions in excess of those described in Section 2.5; (f) configuration of Platform modules other than the Subscribed Modules; (g) remediation of the quality or accuracy of Customer's source data, other than flagging exception records in the Migration Reconciliation Report; and (h) ongoing support after the Hypercare Period, which is provided under Section 6.3 of the Agreement and Section 8 of the Order Form.

## 3. DELIVERABLES

3.1 **Implementation Deliverables.** Licensor shall provide the following Implementation Deliverables:

| No. | Implementation Deliverable | Phase | Subject to Acceptance |
|---|---|---|---|
| D-1 | Discovery Report | 1 | Yes |
| D-2 | Implementation Plan | 1 | Yes |
| D-3 | Configured Sandbox Tenant (Design Studio, ShadeSight, ProposalPro, Mobile Site Survey) | 2 | Yes |
| D-4 | Data Mapping Document | 3 | Yes |
| D-5 | Migration Reconciliation Report (production load) | 3 | Yes |
| D-6 | Configured and tested CRM connector | 3 | Yes |
| D-7 | UAT Scripts | 4 | No |
| D-8 | Training sessions, quick-reference guides and recordings | 4 | No |
| D-9 | Go-Live Readiness Deliverable | 5 | Yes |
| D-10 | Closure Report | 5 | No |

3.2 **Form of Deliverables.** Written Implementation Deliverables shall be delivered in electronic form, in Microsoft Word, Microsoft Excel or PDF format as appropriate. Configured tenants and connectors shall be delivered by written notice from Licensor's Implementation Lead to Customer's Implementation Lead stating that the configuration is complete and available for testing.

3.3 **Ownership.** Ownership of Implementation Deliverables is as provided in Section 9.3 of the Agreement. Without limiting Section 9.3 of the Agreement, the Data Mapping Document and the Migration Reconciliation Report consist primarily of Customer Data and are owned by Customer upon payment in full of the fees for those deliverables, and the configurations, templates and checklists delivered under Phase 2 are licensed to Customer as part of the Platform during the applicable Subscription Term. Customer's logos, branding materials and proposal disclosure language incorporated into any template remain the property of Customer under Section 9.2 of the Agreement.

## 4. FEES

4.1 **Implementation Fee.** In consideration of the Implementation Services, Customer shall pay Licensor a fixed fee of $64,000 (the "**Implementation Fee**"). The Implementation Fee covers all Implementation Services and Implementation Deliverables described in Sections 2 and 3, including all labor of Licensor's personnel and subcontractors, and is not subject to increase except by a change order signed by both parties under Section 8.

4.2 **Milestone Invoicing.** Licensor shall invoice the Implementation Fee in the following installments upon achievement of the corresponding Milestone:

| Milestone | Milestone Event | Amount |
|---|---|---|
| M1 | Customer's acceptance of the Discovery Report and Implementation Plan (D-1 and D-2) | $16,000 |
| M2 | Customer's acceptance of the configured Sandbox Tenant (D-3) | $19,200 |
| M3 | Customer's acceptance of the Migration Reconciliation Report and CRM connector (D-5 and D-6) | $12,800 |
| M4 | Customer's acceptance of the Go-Live Readiness Deliverable (D-9) and completion of the Hypercare Period | $16,000 |
| | **Total Implementation Fee** | **$64,000** |

4.3 **Payment.** Customer shall pay each undisputed invoice under this SOW within thirty (30) days after the invoice date, in accordance with Section 4.5 of the Agreement. Any good-faith dispute shall be handled in accordance with Section 4.6 of the Agreement. Invoices shall reference this SOW number and the applicable Milestone and shall be delivered to the Customer Billing Contact identified in the Order Form, with a copy to contracts@fousertsolar.com.

4.4 **Travel and Expenses.** Customer shall reimburse Licensor for reasonable, pre-approved, documented travel and out-of-pocket expenses incurred in performing the on-site train-the-trainer session described in Section 2.5(d) and any other on-site services that Customer requests in writing, in accordance with Section 4.4 of the Agreement and Customer's travel policy as provided to Licensor in writing. Total reimbursable expenses under this SOW shall not exceed $3,500 without Customer's prior written approval. Expenses shall be invoiced monthly in arrears with supporting receipts.

4.5 **Taxes.** The Implementation Fee and reimbursable expenses are exclusive of Taxes, which shall be invoiced and paid in accordance with Section 4.9 of the Agreement.

4.6 **No Other Fees.** No fees are payable for the Implementation Services other than the Implementation Fee, reimbursable expenses under Section 4.4 and fees agreed in a change order under Section 8. Subscription fees for the Subscribed Modules are payable only under the Order Form.

## 5. SCHEDULE

5.1 **Implementation Schedule.** Licensor shall perform the Implementation Services in accordance with the indicative schedule set out in Exhibit B, as refined in the Implementation Plan accepted by Customer. Licensor shall use commercially reasonable efforts to achieve Go-Live on or before the Target Go-Live Date.

5.2 **Sandbox and Production Tenants.** Licensor shall provision the Sandbox Tenant on or before the Services Start Date for use in Phases 2 through 4. Licensor shall make the Subscribed Modules available in the Production Tenant on the Subscription Start Date stated in the Order Form, and Production Tenant configuration, data loading and cutover activities shall be performed in accordance with the Implementation Plan.

5.3 **Delays.** Each party shall promptly notify the other in writing of any event or circumstance that it reasonably expects to delay achievement of a Milestone or the Target Go-Live Date, together with a description of the cause and proposed mitigation. Licensor is not responsible for any delay to the extent caused by Customer's failure to perform its responsibilities under Section 9, in accordance with Section 5.5 of the Agreement, and the affected dates in the Implementation Plan shall be extended by a period reasonably corresponding to the delay. Where a delay is caused by Licensor, Licensor shall assign such additional qualified personnel as are reasonably necessary to recover the schedule, at no additional charge to Customer.

## 6. ACCEPTANCE

6.1 **Acceptance Process.** Each Implementation Deliverable identified in Section 3.1 as subject to acceptance shall be tested and accepted in accordance with Section 6.6 of the Agreement and the acceptance criteria in this Section 6.

6.2 **Acceptance Criteria.** The acceptance criteria for each Implementation Deliverable subject to acceptance are as follows:

(a) **Discovery Report and Implementation Plan (D-1, D-2):** the documents address each of the elements described in Section 2.2 and accurately reflect the workflows and requirements communicated by Customer during the discovery workshops;

(b) **Configured Sandbox Tenant (D-3):** the configuration conforms in all material respects to the target configuration described in the accepted Discovery Report, and the UAT Scripts applicable to Phase 2 execute without any Severity 1 or Severity 2 defect, as those severities are described in Section 6.3 of the Agreement;

(c) **Data Mapping Document (D-4):** the document identifies source fields, target fields, transformation rules and validation checks for each data set within the migration scope identified in the accepted Discovery Report;

(d) **Migration Reconciliation Report (D-5):** at least ninety-nine percent (99%) of in-scope records have been loaded into the Production Tenant in accordance with the accepted Data Mapping Document, and each exception record is identified with its reason for exception;

(e) **CRM Connector (D-6):** lead and opportunity status updates synchronize in both directions between the Platform and Customer's customer relationship management system in accordance with the Documentation for the standard connector, as demonstrated by execution of the applicable UAT Scripts; and

(f) **Go-Live Readiness Deliverable (D-9):** each item on the go-live readiness checklist is complete, and no open Severity 1 or Severity 2 defect remains in the Production Tenant configuration.

6.3 **Partial Acceptance.** Customer may accept an Implementation Deliverable subject to the correction of identified minor nonconformities that do not prevent the Implementation Deliverable from substantially meeting its acceptance criteria. Licensor shall correct those nonconformities within a reasonable period agreed by the Implementation Leads.

## 7. PERSONNEL AND GOVERNANCE

7.1 **Licensor Personnel.** Licensor shall staff the Implementation Services with appropriately qualified and experienced personnel in accordance with Section 6.4 of the Agreement. Licensor's team shall include an Implementation Lead, a solutions architect, a data migration specialist and a training specialist. Licensor's Implementation Lead as of the SOW Date is Elena Marchetti, implementation@laikounsolar.com.

7.2 **Customer Personnel.** Customer's Implementation Lead as of the SOW Date is Thomas Achebe, Director of Design Operations, tachebe@fousertsolar.com. Customer shall also make available a system administrator, at least one representative of each of its design, sales and field survey teams, and a representative of its finance team for review of proposal financing scenarios.

7.3 **Replacement of Personnel.** Licensor may replace its Implementation Lead or other key personnel on reasonable notice to Customer, provided the replacement has comparable qualifications, in accordance with Section 6.4 of the Agreement. Licensor shall ensure an orderly handover to any replacement at no additional charge to Customer. Customer may, acting reasonably and on written notice describing its grounds, request the replacement of any Licensor personnel assigned to the Implementation Services, and Licensor shall consider the request in good faith.

7.4 **Subcontractors.** Licensor may use subcontractors to perform the Implementation Services in accordance with Section 6.4 of the Agreement. Licensor shall identify any subcontractor that will have access to Customer Data in the Implementation Plan, and the provisions of Section 7.5 of the Agreement apply to any such subcontractor acting as a subprocessor.

7.5 **Status Reporting.** Licensor's Implementation Lead shall hold a weekly status meeting with Customer's Implementation Lead and shall circulate a written status report before each meeting covering activities completed, activities planned, Milestone status, open risks and issues, and any decisions required from Customer.

7.6 **Steering Committee.** The parties shall form a steering committee comprising Customer's Managing Member and Implementation Lead and Licensor's Account Executive and Implementation Lead. The steering committee shall meet at least every two (2) weeks during Phases 1 through 4 and as needed during Phase 5 to review progress, resolve escalated issues and approve changes to the Implementation Plan that do not require a change order. Disputes not resolved by the steering committee shall be addressed in accordance with Section 16.3 of the Agreement.

## 8. CHANGE CONTROL

8.1 **Change Requests.** Either party may request a change to the scope, Implementation Deliverables, schedule or Implementation Fee under this SOW by written change request in accordance with Section 6.5 of the Agreement.

8.2 **Impact Assessment.** Within five (5) business days after receiving or submitting a change request, Licensor shall provide Customer with a written assessment describing the effect of the requested change on the scope, Implementation Deliverables, schedule and fees. Unless otherwise agreed, any additional services under a change order shall be charged at the rates in Section 8.3.

8.3 **Change Order Rates.** Additional Implementation Services agreed in a change order shall be charged at the following hourly rates, which are fixed through December 31, 2026:

| Role | Hourly Rate |
|---|---|
| Implementation Lead | $210 |
| Solutions Architect | $225 |
| Data Migration Specialist | $185 |
| Training Specialist | $160 |

8.4 **Binding Changes.** No change is binding unless documented in a written change order signed by both parties, in accordance with Section 6.5 of the Agreement. Until a change order is signed, Licensor shall continue to perform the Implementation Services in accordance with this SOW as then in effect.

## 9. CUSTOMER RESPONSIBILITIES

9.1 **Cooperation.** In accordance with Section 5.5 of the Agreement, Customer shall:

(a) make its personnel identified in Section 7.2 available for the discovery workshops, testing, training and status meetings described in this SOW on reasonable notice;

(b) provide Licensor with timely access to the Legacy Systems, or exports from them in a format reasonably requested by Licensor, and with Customer's branding materials, proposal disclosure language and survey checklist spreadsheets;

(c) identify the authorities having jurisdiction, utilities and incentive programs for which configuration is required, and provide any jurisdiction-specific requirements that are not reflected in the Documentation;

(d) provide decisions, approvals and feedback on Implementation Deliverables within the time frames stated in the Implementation Plan or, where none is stated, within five (5) business days after request;

(e) perform user acceptance testing in accordance with the UAT Scripts during the period set out in the Implementation Plan;

(f) arrange for configuration of Customer's identity provider and customer relationship management system as needed to support single sign-on and the standard connector; and

(g) provide a suitable training room and equipment at its Lewes, Delaware office for the on-site session described in Section 2.5(d).

9.2 **Data Rights and Accuracy.** Customer's obligations under Sections 5.2 and 5.3 of the Agreement apply to all Customer Data provided for migration under this SOW. Customer remains responsible for professional review of the setback, fire-code pathway and other rule sets configured under Phase 2 before their use in designs presented to Homeowners or submitted to authorities having jurisdiction or utilities.

## 10. DATA SECURITY AND CONFIDENTIALITY

10.1 **Customer Data.** Licensor shall handle all Customer Data received or accessed in performing the Implementation Services, including data exports from the Legacy Systems, in accordance with Section 7 of the Agreement. Licensor shall transfer migration files only through encrypted channels meeting the requirements of Section 7.3 of the Agreement, shall store working copies of migration files only in systems covered by its information security program, and shall delete working copies of migration files held outside the Platform within thirty (30) days after Customer's acceptance of the Migration Reconciliation Report, certifying deletion in writing on request.

10.2 **Confidential Information.** Each party's Confidential Information disclosed in connection with this SOW, including Customer's workflows, pricing practices and sales processes documented in the Discovery Report and Licensor's configuration methodologies, shall be protected in accordance with Section 8 of the Agreement.

## 11. WARRANTY

11.1 **Services Warranty.** The Implementation Services are subject to the warranty in Section 12.3 of the Agreement. For purposes of that Section, configuration defects in a deliverable subject to acceptance that Customer notifies to Licensor within thirty (30) days after the end of the Hypercare Period shall be treated as notified within the warranty period.

## 12. TERM AND TERMINATION

12.1 **Term.** This SOW commences on the SOW Date and continues until Customer's acceptance of the final Implementation Deliverable subject to acceptance and delivery of the Closure Report, unless terminated earlier in accordance with the Agreement.

12.2 **Termination.** This SOW may be terminated only in accordance with Section 13 of the Agreement. If this SOW is terminated before completion, Customer shall pay the installments of the Implementation Fee for Milestones achieved before the effective date of termination and reimbursable expenses properly incurred under Section 4.4 before that date, and Licensor shall deliver to Customer all completed or partially completed Implementation Deliverables that consist primarily of Customer Data. Where Customer terminates for Licensor's uncured material breach under Section 13.3 of the Agreement, Customer shall have no obligation to pay any installment for a Milestone not achieved before the effective date of termination.

## 13. GENERAL

13.1 **Incorporation.** This SOW is governed by the Agreement. Nothing in this SOW amends the Agreement or the Order Form.

13.2 **Notices.** Formal notices under this SOW shall be given in accordance with Section 16.5 of the Agreement. Day-to-day communications may be exchanged between the Implementation Leads by email.

13.3 **Modification.** This SOW may be modified only by a change order under Section 8 or a written amendment signed by authorized representatives of both parties, in accordance with Section 16.9 of the Agreement.

13.4 **Counterparts and Electronic Signature.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

---

## EXHIBIT A: DETAILED ACTIVITY SUMMARY

| Phase | Principal Licensor Activities | Principal Customer Activities |
|---|---|---|
| 1. Discovery and Planning | Kickoff; up to six discovery workshops; Legacy Systems review; Discovery Report; Implementation Plan | Stakeholder attendance; Legacy Systems access; review and acceptance of D-1 and D-2 |
| 2. Configuration | Equipment, rule-set, report, proposal template, survey checklist, role and single sign-on configuration in the Sandbox Tenant | Provision branding and disclosure materials; confirm jurisdictional requirements; identity provider setup; review of D-3 |
| 3. Data Migration and Integration | Data Mapping Document; two test loads; one production load; CRM connector setup; Migration Reconciliation Report | Provide data exports; validate test loads; approve production load; CRM configuration; review of D-4 to D-6 |
| 4. Testing and Training | UAT Scripts; UAT support and defect correction; six virtual training sessions; one on-site train-the-trainer session; quick-reference guides | Execute UAT; schedule trainees; provide training facility |
| 5. Go-Live and Hypercare | Go-Live Readiness Deliverable; cutover support; twenty business days of hypercare; transition meeting; Closure Report | Approve cutover; report defects during hypercare; attend transition meeting |

## EXHIBIT B: INDICATIVE SCHEDULE

| Activity | Indicative Dates (2026) |
|---|---|
| Services Start Date; Sandbox Tenant provisioned | March 9 |
| Kickoff meeting | By March 13 |
| Discovery workshops | March 10 to March 20 |
| Delivery of Discovery Report and Implementation Plan | March 24 |
| Sandbox configuration | March 23 to April 10 |
| Subscription Start Date; Production Tenant available | April 1 |
| Data mapping and test loads | March 30 to April 15 |
| User acceptance testing | April 13 to April 24 |
| Training sessions | April 20 to April 29 |
| Production load and cutover | April 27 to April 29 |
| Target Go-Live Date | April 30 |
| Hypercare Period | May 1 to May 29 |
| Closure Report | By June 5 |

---

IN WITNESS WHEREOF, the parties have caused this Statement of Work to be executed by their duly authorized representatives as of the SOW Date.

**LAIKOUN SOLAR SOFTWARE, INC.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

**FOUSERT SOLAR INSTALLATIONS, LLC**

By: ______________________________
Name: Margaret L. Fousert
Title: Managing Member
Date: March 2, 2026