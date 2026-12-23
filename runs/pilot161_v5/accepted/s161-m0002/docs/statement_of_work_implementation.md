# STATEMENT OF WORK NO. 1 (IMPLEMENTATION)

This Statement of Work No. 1 (Implementation) (this "**SOW**") is entered into as of March 2, 2026 (the "**SOW Effective Date**") by and between **Mukourt Genomics Software, LLC**, a Delaware limited liability company with its principal place of business at 410 Research Park Boulevard, Suite 300, Durham, North Carolina 27709 ("**Licensor**"), and **Terask Seed Genetics, Inc.**, a Delaware corporation with its principal place of business at 2200 Prairie Gateway Drive, Ames, Iowa 50010 ("**Licensee**"). Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## 1. RELATIONSHIP TO THE LICENSE AGREEMENT; DEFINITIONS

**1.1 License Agreement.** This SOW is entered into under, references and is governed by the Software License Agreement between Licensor and Licensee dated March 2, 2026 (the "**License Agreement**"). This SOW is the "Statement of Work" referred to in the License Agreement and is an Order Document under the License Agreement. Licensor shall perform the services described in this SOW in accordance with Section 5 of the License Agreement.

**1.2 Defined Terms.** Capitalized terms used but not defined in this SOW have the meanings given to them in the License Agreement or, where applicable, in the Quality Agreement. In this SOW:

"**Acceptance Certificate**" means a written certificate, in the form set out in Attachment 2, signed by Licensee's Project Manager confirming that a Deliverable or Milestone has been accepted under Section 4.

"**Deliverable**" means each item of work product, configuration, report or other output identified as a Deliverable in Section 3 or Attachment 1.

"**Go-Live**" means, for each Licensed Crop, the date on which Licensee first uses the configured Platform in production for that Licensed Crop following acceptance of the applicable Production Readiness Milestone.

"**Implementation Services**" means the services described in Section 2.

"**LIMS**" means Licensee's laboratory information management systems used to manage genotyping samples, plates and results, as identified in the Discovery Report.

"**Milestone**" means each milestone identified in Section 3.2.

"**Project Manager**" means the individual designated by each Party under Section 7.1.

"**Project Plan**" means the detailed project plan prepared by Licensor and approved by Licensee under Section 3.3.

"**Steering Committee**" means the committee established under Section 7.3.

**1.3 Interpretation.** Section 1.2 (Interpretation) of the License Agreement applies to this SOW. References to Sections and Attachments are to sections of and attachments to this SOW unless otherwise stated.

## 2. SCOPE OF IMPLEMENTATION SERVICES

**2.1 Overview.** Licensor shall configure and deploy the Platform modules listed in Exhibit A of the License Agreement for Licensee's breeding programs for the Licensed Crops in the Territory, migrate Licensee's historical data into the Platform, integrate the Platform with Licensee's LIMS and field data collection tools, validate the configured Platform under the Quality Agreement, and train Licensee's Authorized Users, all as further described in this Section 2.

**2.2 Phase 1: Discovery and Design.** Licensor shall:

- (a) conduct discovery workshops with Licensee's breeding, data management, laboratory and information technology personnel at Licensee's Ames, Iowa facility and by video conference;
- (b) document Licensee's current breeding workflows for each Licensed Crop, including trial design, genotyping, selection and advancement processes;
- (c) inventory Licensee's existing genotypic, phenotypic and pedigree data sources, file formats and volumes;
- (d) document the interfaces, data structures and authentication methods of Licensee's LIMS and field data collection tools; and
- (e) prepare a written report of its findings and a solution design describing the configuration of each Platform module, the data migration approach and the integration architecture (together, the "**Discovery Report**").

**2.3 Phase 2: Platform Configuration.** Licensor shall configure the Platform in accordance with the approved Discovery Report, including:

- (a) provisioning Licensee's production, staging and test environments in data centers located in the Territory, in accordance with Section 3.1 of the License Agreement;
- (b) configuring the Genomic Prediction Engine with Licensee's trait definitions, training-population structures and model specifications for each Licensed Crop;
- (c) configuring the Marker-Assisted Selection Module with Licensee's marker panels and selection-index weights;
- (d) configuring the Phenotype Analytics Module with Licensee's trial designs, location and environment descriptors and spatial adjustment parameters;
- (e) configuring the Breeding Pipeline Dashboard with Licensee's pipeline stages, advancement criteria and reporting views; and
- (f) establishing user roles, permissions and single sign-on integration with Licensee's identity provider.

**2.4 Phase 3: Data Migration.** Licensor shall:

- (a) prepare a data migration plan covering mapping, transformation, sequencing and reconciliation of Licensee's historical data for each Licensed Crop;
- (b) migrate historical marker genotype data, pedigree records and field trial data for the corn program covering breeding cycles from 2019 through 2025, and for the soybean program covering breeding cycles from 2020 through 2025, in the volumes identified in the Discovery Report;
- (c) apply the Data Ingestion Checks to all migrated data in accordance with Section 4 of the Quality Agreement and provide data quality reports to Licensee; and
- (d) deliver a reconciliation report confirming record counts and checksums between source and migrated data, and identifying any records not migrated and the reason.

**2.5 Phase 4: Integration.** Licensor shall configure the Data Integration Services to provide:

- (a) automated, scheduled transfer of genotyping results from Licensee's LIMS to the Platform;
- (b) transfer of field observations from Licensee's field data collection tools to the Platform;
- (c) export of selection lists and advancement decisions from the Platform to Licensee's LIMS and breeding management systems; and
- (d) error logging and alerting for failed transfers.

Licensor shall perform integration testing in the test environment and document the results.

**2.6 Phase 5: Validation.** Licensor shall, in cooperation with Licensee:

- (a) agree with Licensee on the Reference Datasets for each Licensed Crop within the period set out in Section 5.2 of the Quality Agreement;
- (b) perform the pre-Go-Live Accuracy Tests required by Section 5.5(a) of the Quality Agreement for each Licensed Crop; and
- (c) deliver the corresponding test reports under Section 5.6 of the Quality Agreement.

**2.7 Phase 6: Training.** Licensor shall deliver the following training:

- (a) administrator training for up to six (6) Licensee system administrators;
- (b) breeder and analyst training for up to forty (40) Authorized Users, delivered in sessions of not more than twelve (12) participants, covering use of each licensed module;
- (c) data upload training for all Authorized Users who will upload data to the Platform, as contemplated by Section 3.3 of the Quality Agreement; and
- (d) recorded training modules and quick-reference guides that Licensee may reproduce for internal use by its Authorized Users.

Training shall be delivered on-site at Licensee's Ames, Iowa facility or by video conference, as agreed in the Project Plan.

**2.8 Phase 7: Go-Live and Hypercare.** For each Licensed Crop, Licensor shall support the production cut-over and provide enhanced post-Go-Live support for thirty (30) days ("**Hypercare**"), during which Licensor shall assign a named implementation consultant as first point of contact, hold daily status calls during the first ten (10) Business Days, and resolve issues in accordance with Exhibit B of the License Agreement. At the end of Hypercare, Licensor shall transition Licensee to standard support under Section 3.4 of the License Agreement.

**2.9 Out of Scope.** The following are outside the scope of this SOW unless added by a change order under Section 10: (a) configuration of the Platform for any crop other than the Licensed Crops; (b) migration of data from breeding cycles before those identified in Section 2.4(b); (c) development of custom Platform features not described in the Documentation; (d) integration with systems other than those identified in the Discovery Report; and (e) remediation of defects in Licensee's source systems.

## 3. DELIVERABLES, MILESTONES AND PROJECT PLAN

**3.1 Deliverables.** Licensor shall deliver the Deliverables listed in Attachment 1.

**3.2 Milestones.** The Parties shall use the following Milestones and target dates, as refined in the approved Project Plan:

| No. | Milestone | Target Date |
|---|---|---|
| M1 | Project Plan approved | March 30, 2026 |
| M2 | Discovery Report approved | May 1, 2026 |
| M3 | Platform configuration complete (both Licensed Crops) | June 26, 2026 |
| M4 | Data migration and integration complete | August 7, 2026 |
| M5 | Corn Production Readiness (validation and training complete) | September 4, 2026 |
| M6 | Soybean Production Readiness (validation and training complete) | October 2, 2026 |
| M7 | Completion of Hypercare for both Licensed Crops | November 6, 2026 |

**3.3 Project Plan.** Within twenty (20) Business Days after the SOW Effective Date, Licensor shall deliver to Licensee a draft Project Plan setting out tasks, dependencies, resource assignments, Licensee responsibilities and dates consistent with Section 3.2. Licensee shall review and approve the draft, or provide written comments, within ten (10) Business Days after receipt. Licensor shall address Licensee's reasonable comments and resubmit within five (5) Business Days.

**3.4 Schedule Adjustments.** If Licensor anticipates that a Milestone will be delayed, Licensor shall promptly notify Licensee's Project Manager in writing, describing the cause, the expected delay and the proposed recovery plan. To the extent a delay is caused by Licensee's failure to perform a Licensee responsibility under Section 8, the affected target dates shall be extended by a period reasonably corresponding to Licensee's delay.

## 4. ACCEPTANCE

**4.1 Acceptance Testing.** Upon completion of each Deliverable or Milestone, Licensor shall notify Licensee in writing and, where applicable, make the Deliverable available in the test or staging environment. Licensee shall have ten (10) Business Days after receipt of that notice (the "**Acceptance Period**") to review and test the Deliverable or Milestone against the acceptance criteria set out in Attachment 1, the approved Discovery Report and, where applicable, the Acceptance Criteria under the Quality Agreement.

**4.2 Acceptance or Rejection.** Before the end of the Acceptance Period, Licensee shall either (a) issue an Acceptance Certificate, or (b) notify Licensor in writing of each material nonconformity, describing it in reasonable detail.

**4.3 Correction.** Licensor shall correct each notified nonconformity and resubmit the Deliverable within ten (10) Business Days, or such longer period as the Parties agree in writing, after which a new Acceptance Period shall apply to the corrected elements. If a Deliverable fails acceptance for a third time, Licensee may, by written notice, (a) require Licensor to continue correction at no additional charge, (b) accept the Deliverable subject to an equitable reduction of the Implementation Fees attributable to it, or (c) exercise its rights under Section 10.6 of the License Agreement.

**4.4 Deemed Acceptance.** If Licensee does not issue an Acceptance Certificate or a notice of nonconformity before the end of the Acceptance Period, and does not do so within five (5) Business Days after receiving a written reminder from Licensor referring to this Section 4.4, the Deliverable shall be deemed accepted. Production use of a Deliverable for a Licensed Crop after Go-Live, other than for testing or Hypercare, shall also constitute acceptance of that Deliverable.

**4.5 Effect of Acceptance.** Acceptance does not waive Licensee's rights under the warranties in Section 10 of the License Agreement or its rights under the Quality Agreement.

## 5. SUBSCRIPTION TERM

**5.1 Subscription Term.** The Subscription Term for Licensee's subscription to the Platform under this SOW and the License Agreement is five (5) years from the Software License Agreement Effective Date.

**5.2 Subscription Scope.** During the Subscription Term, Licensee's subscription covers the Platform modules listed in Exhibit A of the License Agreement, for the Licensed Crops in the Territory, for up to sixty (60) named Authorized Users. Licensee may add Authorized Users above that number by an Order Document executed by both Parties.

**5.3 Subscription Fees.** The Annual License Fee for the Subscription Term is set out in Section 6.1 of the License Agreement and is invoiced in accordance with that Section. The Implementation Fees under Section 6 of this SOW are separate from and in addition to the Annual License Fee.

**5.4 Implementation Period.** The performance of the Implementation Services does not extend or delay the start of the Subscription Term. Licensee's access to the test and staging environments during the implementation period forms part of its subscription.

## 6. IMPLEMENTATION FEES AND PAYMENT

**6.1 Implementation Fees.** In consideration of the Implementation Services, Licensee shall pay Licensor fixed Implementation Fees totaling Two Hundred Eighty-Five Thousand U.S. Dollars ($285,000), payable on acceptance of the following Milestones:

| Milestone | Percentage | Amount |
|---|---|---|
| M1 – Project Plan approved | 10% | $28,500 |
| M2 – Discovery Report approved | 15% | $42,750 |
| M3 – Platform configuration complete | 20% | $57,000 |
| M4 – Data migration and integration complete | 20% | $57,000 |
| M5 – Corn Production Readiness | 15% | $42,750 |
| M6 – Soybean Production Readiness | 10% | $28,500 |
| M7 – Completion of Hypercare | 10% | $28,500 |
| **Total** | **100%** | **$285,000** |

**6.2 Invoicing.** Licensor shall invoice each Milestone payment upon acceptance of the corresponding Milestone under Section 4. Each invoice shall reference this SOW and the Milestone, and shall be payable in accordance with Sections 6.3 and 6.4 of the License Agreement.

**6.3 Fixed Fee.** The Implementation Fees are fixed and include all labor, tools and Licensor overhead required to perform the Implementation Services as described in this SOW. Licensor shall not charge additional fees for the Implementation Services except under a change order executed under Section 10.

**6.4 Expenses.** Licensee shall reimburse Licensor's reasonable, pre-approved travel and out-of-pocket expenses for on-site work in accordance with Section 6.7 of the License Agreement. Total reimbursable expenses under this SOW shall not exceed Thirty Thousand U.S. Dollars ($30,000) without Licensee's prior written approval.

**6.5 Rates for Additional Services.** Any additional professional services agreed by change order shall be charged at the following rates unless the change order specifies a fixed fee:

| Role | Hourly Rate |
|---|---|
| Engagement Director | $295 |
| Senior Quantitative Geneticist | $265 |
| Solutions Architect | $245 |
| Data Engineer | $210 |
| Implementation Consultant | $185 |
| Trainer | $160 |

These rates are fixed for the first two (2) years after the SOW Effective Date.

**6.6 Taxes.** Section 6.6 of the License Agreement applies to the Implementation Fees and expenses.

## 7. PERSONNEL AND PROJECT GOVERNANCE

**7.1 Project Managers.** Each Party shall designate a Project Manager within five (5) Business Days after the SOW Effective Date. Each Project Manager is the primary point of contact for day-to-day project matters and has authority to approve Project Plan updates and issue or receive acceptance notices. Licensee's Project Manager is the individual authorized to sign Acceptance Certificates.

**7.2 Key Personnel.** The following Licensor personnel are key personnel for purposes of Section 5.5 of the License Agreement:

| Name | Role |
|---|---|
| Priya Venkataraman | Engagement Director |
| Thomas J. Albrecht | Licensor Project Manager |
| Dr. Hannah Ostrowski | Senior Quantitative Geneticist (Genomic Prediction) |
| Luis Ferreira | Solutions Architect (Integration) |

Licensor shall not reassign key personnel during their assigned phases without Licensee's prior written consent, not to be unreasonably withheld, except in cases of resignation, termination for cause, illness, leave or death. Licensor shall propose a replacement of comparable qualifications within ten (10) Business Days and shall provide knowledge transfer at no additional charge.

**7.3 Steering Committee.** The Parties shall establish a Steering Committee consisting of Licensee's Vice President of Breeding Technology, Licensee's Project Manager, Licensor's Engagement Director and Licensor's Project Manager. The Steering Committee shall meet at least monthly during the implementation to review progress against the Project Plan, approve material changes to the Project Plan, review risks and issues, and resolve escalated matters. Matters the Steering Committee cannot resolve within ten (10) Business Days may be escalated under Section 18.3 of the License Agreement.

**7.4 Status Reporting.** Licensor's Project Manager shall deliver a written status report to Licensee's Project Manager every two weeks, covering progress against Milestones, tasks completed and planned, risks and issues, open action items and pending Licensee responsibilities. The Project Managers shall hold a weekly status call.

**7.5 Site Rules.** While on Licensee's premises, Licensor personnel shall comply with Licensee's reasonable safety, security, biosecurity and site access policies as notified to Licensor in advance, including restrictions on access to greenhouses, laboratories and germplasm storage areas.

## 8. LICENSEE RESPONSIBILITIES

**8.1 General.** In addition to its obligations under Section 8 of the License Agreement and Section 2.3 of the Quality Agreement, Licensee shall:

- (a) make its breeding, data management, laboratory and information technology personnel reasonably available for workshops, reviews and testing as scheduled in the Project Plan;
- (b) provide Licensor with extracts of historical data in the formats and on the dates agreed in the data migration plan;
- (c) provide access credentials, test accounts and technical documentation for its LIMS, field data collection tools and identity provider;
- (d) engage, at its own cost, any third-party vendor of its source systems whose cooperation is required for integration;
- (e) review and respond to Deliverables within the Acceptance Period;
- (f) provide training rooms, equipment and network access for on-site training; and
- (g) make decisions on configuration options within five (5) Business Days after Licensor's written request, or such other period as the Project Plan specifies.

**8.2 Data Preparation.** Licensee is responsible for resolving data quality flags raised on migrated data within the response times set out in Schedule 2 of the Quality Agreement.

## 9. ASSUMPTIONS

The Implementation Fees and Milestone dates are based on the following assumptions. If an assumption proves materially inaccurate, either Party may request a change order under Section 10:

- (a) the historical corn data to be migrated does not exceed approximately 1.2 million genotyped samples and 85,000 field trial plots per year, and the historical soybean data does not exceed approximately 650,000 genotyped samples and 60,000 field trial plots per year;
- (b) Licensee uses no more than two (2) LIMS instances and two (2) field data collection tools, each with a documented application programming interface or file export capability;
- (c) historical data is provided in VCF, HapMap, CSV or other formats supported under Schedule 2 of the Quality Agreement, or in a format that can be converted to those formats with standard tools;
- (d) Licensee's identity provider supports SAML 2.0 or OpenID Connect; and
- (e) up to sixty percent (60%) of the Implementation Services may be performed remotely.

## 10. CHANGE ORDERS

**10.1 Change Requests.** Either Party may request a change to the scope, Deliverables, Milestones or fees under this SOW by written change request to the other Party's Project Manager.

**10.2 Impact Assessment.** Within ten (10) Business Days after receipt or submission of a change request, Licensor shall provide a written assessment of the impact of the requested change on scope, schedule, resources and fees. Licensor shall not charge for preparing an impact assessment unless the assessment requires more than eight (8) hours of effort and Licensee has approved the charge in advance.

**10.3 Execution.** No change is effective unless documented in a written change order executed by both Parties in accordance with Section 5.3 of the License Agreement. Pending execution of a change order, each Party shall continue to perform its obligations under this SOW as then in effect.

## 11. GENERAL

**11.1 Incorporation.** The terms of the License Agreement, including Sections 9 (Confidentiality and Data Security), 10 (Warranties), 11 (Indemnification) and 12 (Limitation of Liability), apply to the Implementation Services and Deliverables.

**11.2 Licensee Data.** All Licensee Data handled in the course of the Implementation Services, including during data migration and testing, is subject to Sections 4.1, 4.2 and 4.3 of the License Agreement. Licensor shall delete any copies of Licensee Data held in temporary migration or staging repositories outside the Platform within thirty (30) days after completion of Milestone M4.

**11.3 Ownership of Deliverables.** Ownership of the Deliverables is governed by Section 7 of the License Agreement. Configuration documents and reports describing Licensee's breeding workflows constitute Licensee's Confidential Information.

**11.4 Notices.** Notices under this SOW shall be given in accordance with Section 17 of the License Agreement. Routine project communications may be exchanged between the Project Managers by email.

**11.5 Amendment.** This SOW may be amended only by a written change order or amendment executed by authorized representatives of both Parties.

**11.6 Counterparts; Electronic Signatures.** This SOW may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by email in PDF format or by a recognized electronic signature service are deemed original signatures.

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**MUKOURT GENOMICS SOFTWARE, LLC**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer

**TERASK SEED GENETICS, INC.**

By: ______________________________
Name: Margaret L. Hensley
Title: President and Chief Executive Officer

---

## ATTACHMENT 1 — DELIVERABLES AND ACCEPTANCE CRITERIA

| No. | Deliverable | Milestone | Acceptance Criteria |
|---|---|---|---|
| D-1 | Project Plan | M1 | Consistent with Section 3.2; identifies tasks, owners, dependencies and Licensee responsibilities |
| D-2 | Discovery Report (workflows, data inventory, solution design) | M2 | Covers all items in Section 2.2; approved by Licensee's breeding and IT leads |
| D-3 | Configured production, staging and test environments | M3 | Environments hosted in the Territory; modules configured per approved Discovery Report; user roles and single sign-on operational |
| D-4 | Data migration plan | M4 | Mapping, transformation and reconciliation approach for each data source |
| D-5 | Migrated historical data and reconciliation report | M4 | Record counts and checksums reconciled; unmigrated records identified with reasons; Data Ingestion Checks applied |
| D-6 | Integration build and integration test report | M4 | Scheduled transfers operating per Section 2.5; test cases passed with no open Severity 1 or Severity 2 defects |
| D-7 | Corn pre-Go-Live Accuracy Test report | M5 | Results meet Schedule 1 of the Quality Agreement for corn |
| D-8 | Soybean pre-Go-Live Accuracy Test report | M6 | Results meet Schedule 1 of the Quality Agreement for soybean |
| D-9 | Training delivery and training materials | M5 and M6 | Sessions delivered per Section 2.7; attendance records and materials provided |
| D-10 | Hypercare close-out report | M7 | No open Severity 1 or Severity 2 issues; handover to standard support documented |

## ATTACHMENT 2 — FORM OF ACCEPTANCE CERTIFICATE

**ACCEPTANCE CERTIFICATE**

Statement of Work No. 1 (Implementation) dated March 2, 2026 between Mukourt Genomics Software, LLC and Terask Seed Genetics, Inc.

Deliverable / Milestone: ______________________________

Date submitted by Licensor: ______________________________

Licensee confirms that the Deliverable or Milestone identified above has been reviewed and meets the applicable acceptance criteria under Section 4 of the SOW, subject to the following minor items (if any), which Licensor shall correct within the period noted:

______________________________________________________________

**TERASK SEED GENETICS, INC.**

By: ______________________________
Name:
Title: Project Manager
Date: