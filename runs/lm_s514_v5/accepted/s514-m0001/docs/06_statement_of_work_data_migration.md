# STATEMENT OF WORK NO. 001

**Data Migration and Implementation Services: Chairside Platform**

This Statement of Work No. 001 (this "**SOW**") is entered into as of March 2, 2026 (the "**SOW Effective Date**") by and between **Kimoul Dental Partners, LLC**, a Delaware limited liability company ("**Client**"), and **Mibeir Practice Systems, Inc.**, a Delaware corporation ("**Provider**"). It is issued under the Master Services Agreement between Client and Provider dated as of March 2, 2026 (the "**MSA**"), which governs it and is incorporated into it. This SOW is the data-migration Statement of Work referred to in Order Form No. 001 between Client and Provider dated as of March 2, 2026 (the "**Order Form**").

Capitalized terms used but not defined in this SOW have the meanings given in the MSA or, if not defined there, in the Order Form.

## 1. PURPOSE AND OVERVIEW

**1.1 Purpose.** Client is replacing its legacy practice-management and dental-imaging systems at the Covered Locations with the Chairside Platform under the Order Form. Under this SOW, Provider will perform the Professional Services needed to extract, map, cleanse, convert, test and load Client's legacy data into Client's Chairside production enterprise tenant. Provider will also support the clinic-by-clinic go-live of the Covered Locations.

**1.2 Covered Locations.** This SOW applies to the thirty-one (31) Covered Locations listed in Section 4.3 of the Order Form, identified in this SOW by the numbering used there.

**1.3 Relationship to the Order Form.** As provided in Section 7.1 of the Order Form, Provider's provisioning of the Subscription Services under the Order Form is not conditioned on completion of this SOW. The onboarding commitments in Section 7.2 of the Order Form, including environment provisioning, single sign-on configuration and up to forty (40) hours of remote administrator training, are provided under the Order Form and are not duplicated or charged under this SOW.

## 2. DEFINITIONS

In this SOW:

"**Cutover**" means, for a Covered Location, the period starting when Client freezes data entry in the Legacy Systems for that Covered Location and ending when that Covered Location begins live production on the Platform.

"**Delta Load**" means the load of legacy records created or changed between the full production extract and the start of Cutover for a Covered Location.

"**Final Acceptance**" means Client's acceptance, or deemed acceptance under Section 2.4 of the MSA, of the Final Migration Report described in Section 5.10.

"**Go-Live Date**" means, for a Covered Location, the date on which that Covered Location begins live production on the Platform, being the date in Section 6.2 or such other date as the parties agree under Section 6.4.

"**Legacy Imaging System**" means the ClearView Imaging Server, version 7, and its locally attached image stores at each Covered Location, together with any archived image volumes identified in the Migration Plan.

"**Legacy PM System**" means the DentaTrak practice-management system, version 9.4, hosted on Client-managed servers at the Covered Locations and at Client's central data center, together with any archived databases identified in the Migration Plan.

"**Legacy Systems**" means the Legacy PM System and the Legacy Imaging System.

"**Migration Plan**" means the Deliverable described in Section 5.1.

"**Milestone**" means each milestone listed in Section 8.1.

"**Mock Migration**" means a full trial extraction, conversion and load of Legacy System data into the non-production training environment, followed by reconciliation, performed without disrupting clinic operations.

"**Reconciliation Criteria**" means the acceptance criteria in Section 7.2.

"**Wave**" means each group of Covered Locations scheduled to go live together under Section 6.2.

## 3. SCOPE OF SERVICES

**3.1 Project Initiation.** Provider will hold a project kickoff with Client within ten (10) Business Days after the SOW Effective Date. Provider will confirm the project team, the governance cadence and the communication plan, and will complete a technical discovery of the Legacy Systems at Client's central data center and at a representative sample of at least four (4) Covered Locations chosen by Client.

**3.2 Data Discovery and Profiling.** Provider will profile the data in the Legacy Systems for every Covered Location. Profiling will identify record volumes, data quality defects, duplicate patient records, orphaned records, non-standard codes and custom fields. Provider will report its findings to Client with recommended cleansing actions.

**3.3 Data in Scope.** Provider will migrate the following categories of data from the Legacy Systems for each Covered Location:

(a) patient demographics, contact information, guarantor and responsible-party relationships, and patient alerts, allergies and medical history;

(b) appointment history for at least the seven (7) years preceding Cutover, and all future scheduled appointments;

(c) clinical charts, including existing conditions, completed procedures, clinical notes and signed treatment consents stored as attachments;

(d) periodontal charts and perio exam history;

(e) treatment plans, including proposed, accepted and declined procedures and their status;

(f) patient ledgers, including charges, payments, adjustments, open balances and payment plans;

(g) insurance carrier, plan, subscriber and benefit information, and open and historical claims with their statuses;

(h) provider records, including the license, NPI and credentialing information described in Section 10.2 of the Order Form, as supplied by Client;

(i) recall and continuing-care schedules;

(j) scanned documents and attachments linked to patient records; and

(k) all patient images held in the Legacy Imaging System, including intraoral radiographs, panoramic and cephalometric images, intraoral camera images and CBCT volumes, with their associated patient, study, date and tooth-number metadata.

**3.4 Data Out of Scope.** The following are out of scope unless added by change order under Section 9: (a) data from systems other than the Legacy Systems, including legacy accounting, payroll and human resources systems; (b) appointment history more than seven (7) years before Cutover, which Provider will deliver in the Legacy Archive under Section 5.9 instead of loading it; (c) audit logs and user activity history from the Legacy Systems; and (d) reconstruction of data that is corrupt or missing in the Legacy Systems and cannot be recovered by reasonable technical means.

**3.5 Data Mapping.** Provider will prepare field-level data maps showing, for each in-scope data category, the source tables and fields in the Legacy Systems, the target objects and fields in the Platform, and all transformation rules, default values and code crosswalks. These cover procedure codes, fee schedules, adjustment types, payment types, appointment types and image types.

**3.6 Data Cleansing.** Provider will carry out the cleansing actions that Client approves in writing following the profiling in Section 3.2, including merging duplicate patient records under rules approved by Client. Client will be responsible for decisions on the clinical or financial accuracy of individual records. Provider will not alter the clinical content of any record except as set out in an approved transformation rule.

**3.7 Conversion Tooling.** Provider will configure and operate its proprietary conversion tools to extract, transform and load the in-scope data. Provider will run the conversion tools only within its United States hosting environment or on Client-managed servers at Client's central data center, in accordance with Section 7.6 of the MSA and the DPA.

**3.8 Mock Migrations.** Provider will perform at least two (2) Mock Migrations of the complete data set for all Covered Locations, and an additional Mock Migration for each Wave if the preceding Mock Migration did not meet the Reconciliation Criteria. Each Mock Migration will be reconciled against the Reconciliation Criteria and reported under Section 5.4.

**3.9 Production Migration and Cutover.** For each Covered Location, Provider will perform the full production extract and load, then the Delta Load during Cutover, and will reconcile the production load against the Reconciliation Criteria before the Go-Live Date. Provider will schedule each Cutover so that it falls outside the Clinic Operating Hours stated in Section 8.2 of the Order Form, and will plan for Cutover to begin no earlier than the close of clinic operations on the Friday or Saturday before the Go-Live Date.

**3.10 Configuration Support.** Provider will configure the practice-level settings of each Covered Location within Client's enterprise tenant in line with Section 10.1 of the Order Form. This covers chair and operatory setup using the operatory counts in Section 4.3 of the Order Form, fee schedules, appointment types, provider schedules, clearinghouse payer mappings and imaging device configurations for the supported devices identified under Section 3.5 of the Order Form.

**3.11 End-User Training.** Provider will provide role-based end-user training for clinic staff at each Covered Location, as follows:

(a) for each Wave, up to four (4) live remote training sessions of up to two (2) hours each, one each for front-office, clinical, billing and clinic-manager roles, recorded and made available to Client;

(b) for the pilot Covered Location in Wave 0 and for one (1) Covered Location in each later Wave selected by Client, two (2) Provider trainers onsite for the two (2) Business Days before the Go-Live Date and the Go-Live Date itself; and

(c) quick-reference guides for each standard clinic role, which Client may adapt for its internal use.

**3.12 Go-Live Support and Hypercare.** Provider will provide remote hypercare support for each Covered Location during its first five (5) Business Days of live production, as described in Section 7.3 of the Order Form and Section 5.6 of the Service Level Schedule. During hypercare, Provider will also hold a daily stand-up with Client's project manager and the clinic manager of the affected Covered Location to review open issues.

**3.13 Legacy Decommissioning Support.** After each Wave's hypercare period ends, Provider will give Client a written confirmation that the production load for each Covered Location in that Wave is complete and reconciled. Client can then place the Legacy Systems for that Covered Location into read-only mode. Provider will not decommission, wipe or alter any Legacy System. Client remains responsible for decommissioning its Legacy Systems and for any obligations owed to the vendors of those systems.

## 4. PROJECT ORGANIZATION AND GOVERNANCE

**4.1 Provider Personnel.** Provider will assign the following key personnel to this SOW, in accordance with Section 2.8 of the MSA:

| Role | Responsibilities |
|---|---|
| Implementation Project Manager | Overall delivery of this SOW; project plan; status reporting; risk and issue management; change control |
| Data Migration Lead | Data profiling, mapping, conversion tooling, Mock Migrations, production loads and reconciliation |
| Imaging Migration Specialist | Extraction and conversion of image data and metadata; imaging device configuration |
| Practice Configuration Consultant | Practice-level configuration of each Covered Location |
| Training Lead | End-user training plan, materials and delivery |

Provider will not replace the Implementation Project Manager or the Data Migration Lead before Final Acceptance without at least ten (10) Business Days' notice to Client, except where the replacement results from resignation, leave or removal under Section 2.8 of the MSA. Provider will ensure that any replacement has equivalent qualifications and receives a documented handover at no charge to Client.

**4.2 Client Personnel.** Client will designate:

(a) a project manager with authority to make decisions on Client's behalf for this SOW, as required by Section 4.1(b) of the MSA;

(b) a data owner for practice-management data and a data owner for imaging data, to approve data maps, cleansing actions and reconciliation results;

(c) a clinic-level go-live coordinator for each Covered Location; and

(d) a technical contact for the Legacy Systems and Client's central data center.

**4.3 Governance.** The parties will hold:

(a) a weekly project status meeting between the parties' project managers and leads, for which Provider will circulate a written status report at least one (1) Business Day in advance, covering progress against the project plan, upcoming activities, risks, issues, decisions needed and the status of any change requests; and

(b) a monthly steering committee meeting attended by Client's Vice President, Clinical Systems and Provider's Vice President of Customer Operations or their delegates, to review overall progress, Milestone status and escalated issues.

**4.4 Escalation.** Either project manager may escalate an issue that is not resolved at the weekly status meeting to the steering committee. Disputes that the steering committee does not resolve are handled under Section 15.3 of the MSA.

**4.5 Onsite Work.** Provider personnel working at any Covered Location or other Client facility will comply with Section 2.9 of the MSA. Provider will coordinate all onsite visits with the clinic-level go-live coordinator at least five (5) Business Days in advance and will avoid disrupting patient care.

## 5. DELIVERABLES

Provider will deliver the following Deliverables under this SOW:

**5.1 Migration Plan.** A detailed project plan and migration approach, covering the project schedule, Wave composition, Cutover approach, rollback procedures, risk register, communication plan and the respective responsibilities of the parties.

**5.2 Data Profiling Report.** A report of the findings of the profiling under Section 3.2 for each Covered Location, with recommended cleansing actions.

**5.3 Data Maps.** The field-level data maps and transformation rules described in Section 3.5, including all code crosswalks.

**5.4 Mock Migration Reports.** For each Mock Migration, a report showing record counts by category and Covered Location, the results of each Reconciliation Criteria test, all exceptions with their root causes, and the remediation Provider has taken or proposes.

**5.5 Cutover Runbook.** A step-by-step runbook for the Cutover of each Wave. It sets out timing, responsibilities, verification checkpoints, go/no-go criteria and rollback steps.

**5.6 Production Reconciliation Reports.** For each Covered Location, a report of the production load and Delta Load against the Reconciliation Criteria, delivered before the Go-Live Date.

**5.7 Training Materials.** The recordings and quick-reference guides described in Section 3.11.

**5.8 Hypercare Close-Out Reports.** For each Wave, a report of the issues raised during hypercare, their resolution and any items transferred to Provider's standard support process under the Service Level Schedule.

**5.9 Legacy Archive.** A read-only, searchable export of all Legacy PM System data for each Covered Location, including data outside the in-scope history period in Section 3.3(b), in a non-proprietary format with a data dictionary. Provider will deliver it to Client's designated secure storage location and will not host it on the Platform.

**5.10 Final Migration Report.** A consolidated report confirming completion of the production migration for all Covered Locations, summarizing reconciliation results, listing any accepted exceptions and confirming transfer of the project to Provider's standard support.

**5.11 Ownership of Deliverables.** For purposes of Section 8.8 of the MSA, the Deliverables in Sections 5.2, 5.3, 5.4, 5.6, 5.9 and 5.10 are specifically identified as Client-owned Deliverables. Provider's conversion tools, templates and methods, and any Provider pre-existing materials incorporated in any Deliverable, remain Provider's property. They are licensed to Client as provided in Section 8.8 of the MSA. All other Deliverables are licensed to Client as provided in Section 8.8 of the MSA.

## 6. SCHEDULE AND WAVES

**6.1 Project Schedule.** Provider will perform the Professional Services in line with the Migration Plan, which will be consistent with the Waves and target Go-Live Dates in Section 6.2. Provider will deliver the Migration Plan within fifteen (15) Business Days after the SOW Effective Date. It will deliver the Data Maps for Client review no later than April 3, 2026.

**6.2 Waves and Target Go-Live Dates.**

| Wave | Covered Locations | Target Go-Live Date |
|---|---|---|
| Wave 0 (Pilot) | 1 | April 13, 2026 |
| Wave 1A | 2, 5, 6 | May 4, 2026 |
| Wave 1B | 3, 4, 7 | May 18, 2026 |
| Wave 2A | 8, 9, 10, 12 | June 8, 2026 |
| Wave 2B | 11, 13, 14, 15 | June 22, 2026 |
| Wave 3A | 16, 17, 18, 20 | July 13, 2026 |
| Wave 3B | 19, 21, 22 | July 27, 2026 |
| Wave 4A | 23, 24, 25, 26, 27 | August 10, 2026 |
| Wave 4B | 28, 29, 30, 31 | August 24, 2026 |

The parties will target Final Acceptance no later than September 30, 2026.

**6.3 Go/No-Go Decision.** No later than two (2) Business Days before each Go-Live Date, the parties' project managers will hold a go/no-go meeting. Provider will present the Production Reconciliation Report for each Covered Location in the Wave, and Client will decide whether to proceed. Client will not unreasonably refuse a "go" decision where the production load meets the Reconciliation Criteria.

**6.4 Rescheduling.** Either party may propose rescheduling a Go-Live Date by written notice to the other party's project manager at least ten (10) Business Days before it. Client may reschedule a Go-Live Date with less notice where an emergency at the Covered Location, a failed go/no-go decision or a clinic staffing shortage makes go-live impracticable. Provider will use commercially reasonable efforts to accommodate any rescheduling. A rescheduling that does not increase Provider's total effort does not require a change order. Any rescheduling that does increase Provider's effort will be handled under Section 9.

**6.5 Rollback.** If a Cutover cannot be completed or the production load fails the go/no-go criteria in the Cutover Runbook, Provider will carry out the rollback steps in the Cutover Runbook. The affected Covered Location will then continue operating on the Legacy Systems until a rescheduled Go-Live Date. Where the rollback results from Provider's failure to perform this SOW, the re-performance of the Cutover is at no additional charge.

## 7. ACCEPTANCE

**7.1 Acceptance Procedure.** Each Deliverable is subject to acceptance under Section 2.4 of the MSA. Client will have fifteen (15) Business Days after delivery to test each Deliverable against the acceptance criteria in this Section 7 and to notify Provider in writing of any material nonconformity. A further acceptance period of ten (10) Business Days applies after redelivery. For Production Reconciliation Reports, the parties will compress the acceptance period by agreement where needed to meet a Go-Live Date. A "go" decision under Section 6.3 is acceptance of the Production Reconciliation Report for the Covered Locations concerned.

**7.2 Reconciliation Criteria.** A Mock Migration or production load meets the Reconciliation Criteria for a Covered Location if:

(a) record counts for patients, appointments, procedures, treatment plans, perio exams, insurance plans, claims and attachments in the Platform match the corresponding counts in the Legacy Systems, after adjustment for approved cleansing actions, with no unexplained variance;

(b) the total of patient account balances, insurance estimates and outstanding claim amounts in the Platform matches the corresponding totals in the Legacy PM System as of the extract date to the cent, and each of a sample of one hundred (100) patient ledgers selected by Client matches line by line;

(c) the number of images, by image type, in the Platform matches the number in the Legacy Imaging System, every image in a sample of two hundred (200) images selected by Client opens in the Platform, is linked to the correct patient and has the correct date and tooth-number metadata, and no image has lost resolution or diagnostic content;

(d) a sample of fifty (50) clinical charts and fifty (50) perio charts selected by Client shows clinical content, dates and providers identical to the Legacy Systems; and

(e) all future appointments from the Legacy PM System appear in the Platform with the correct patient, provider, operatory, date, time and appointment type.

**7.3 Exceptions.** Client may accept a Deliverable subject to a list of exceptions that Provider will correct by an agreed date. Acceptance subject to exceptions does not waive Client's rights under Section 9.3 of the MSA.

**7.4 Other Deliverables.** The Migration Plan, Data Profiling Report, Data Maps, Cutover Runbooks, Training Materials, Hypercare Close-Out Reports and Legacy Archive will be accepted if they conform in all material respects to their descriptions in Sections 3 and 5. The Final Migration Report will be accepted if it accurately reports completion of the production migration for all Covered Locations against the Reconciliation Criteria.

## 8. FEES AND PAYMENT

**8.1 Fixed Fees by Milestone.** The Professional Services under this SOW are provided for the fixed fees below. Provider will invoice each Milestone fee on completion of the Milestone:

| No. | Milestone | Completion Criteria | Fee |
|---|---|---|---|
| M1 | Project Initiation | Acceptance of the Migration Plan | $41,200 |
| M2 | Data Mapping | Acceptance of the Data Profiling Report and Data Maps | $61,800 |
| M3 | Mock Migrations | Acceptance of the Mock Migration Report for the final Mock Migration covering all Covered Locations | $82,400 |
| M4 | Wave 0 Go-Live | Go-live of Covered Location 1 and end of its hypercare period | $41,200 |
| M5 | Wave 1 Go-Live | Go-live of Covered Locations 2 through 7 and end of their hypercare periods | $41,200 |
| M6 | Wave 2 Go-Live | Go-live of Covered Locations 8 through 15 and end of their hypercare periods | $51,500 |
| M7 | Wave 3 Go-Live | Go-live of Covered Locations 16 through 22 and end of their hypercare periods | $41,200 |
| M8 | Wave 4 Go-Live | Go-live of Covered Locations 23 through 31 and end of their hypercare periods | $51,500 |
| | **Total** | | **$412,000** |

**8.2 Holdback.** Client will withhold ten percent (10%) of each Milestone fee, totaling $41,200. Provider will invoice the aggregate holdback on Final Acceptance, and Client will pay it in accordance with Section 8.4.

**8.3 Invoicing.** This Section 8 governs the timing of invoices under this SOW, as permitted by Section 5.2 of the MSA. Each invoice will reference "Statement of Work No. 001," identify the Milestone, show the holdback and be sent to the billing contact identified in Section 1.1 of the Order Form.

**8.4 Payment.** Client will pay each undisputed invoice within thirty (30) days after receipt, in accordance with Section 5.2 of the MSA. Sections 5.3, 5.4 and 5.5 of the MSA apply to invoices under this SOW.

**8.5 Expenses.** Client will reimburse Provider's reasonable, pre-approved, receipted travel and out-of-pocket expenses for onsite work under Section 3.11(b) and any other onsite work Client approves in advance, in accordance with Section 5.6 of the MSA. Provider will invoice expenses monthly in arrears. Total expenses under this SOW will not exceed $38,000 without Client's prior written approval.

**8.6 Out-of-Scope Work.** Professional Services added by change order under Section 9 will be charged at a blended rate of $195 per hour, or for a fixed fee stated in the change order, and invoiced monthly in arrears unless the change order provides otherwise.

**8.7 Fees for Re-Performance.** Provider will not charge for correcting nonconforming Deliverables, for additional Mock Migrations needed under Section 3.8, or for re-performance under Section 6.5 where the rollback results from Provider's failure to perform this SOW.

## 9. CHANGE CONTROL

**9.1 Change Requests.** Changes to the scope, Deliverables, schedule or fees of this SOW will be handled under Section 2.5 of the MSA. Provider will provide its written estimate of the effect of a Client change request within ten (10) Business Days after receiving it.

**9.2 Change Orders.** No change is effective until documented in a written change order executed by both parties' authorized representatives. Each change order will state the change in scope, any new or modified Deliverables and Milestones, the effect on the schedule and the resulting fees.

**9.3 Continued Performance.** Pending agreement on a change order, Provider will continue to perform this SOW as written.

## 10. CLIENT RESPONSIBILITIES

**10.1 Specific Responsibilities.** In addition to its responsibilities under Section 4 of the MSA, Client will:

(a) give Provider timely access, including secure remote access, to the Legacy Systems, Client's central data center and the servers and image stores at the Covered Locations, as reasonably required to perform this SOW;

(b) obtain any consents, licenses or cooperation needed from the vendors of the Legacy Systems for Provider to access, extract and export data from them, including database access credentials and schema documentation;

(c) review and approve or comment on the Data Maps, cleansing recommendations and Cutover Runbooks within ten (10) Business Days after delivery;

(d) validate the samples of mapped and loaded data described in Section 7.2 through its data owners;

(e) freeze data entry in the Legacy Systems for each Covered Location during Cutover as set out in the Cutover Runbook;

(f) ensure that clinic staff attend the scheduled training sessions;

(g) confirm, before each Go-Live Date, that workstations, browsers, network connectivity and imaging devices at the Covered Locations in that Wave meet the minimum requirements in the Documentation; and

(h) supply the provider credentialing information described in Section 10.2 of the Order Form.

**10.2 Client Delay.** Section 4.4 of the MSA applies to any delay in Provider's performance caused by Client's failure to perform its responsibilities under this SOW.

## 11. ASSUMPTIONS

The fees and schedule in this SOW are based on the following assumptions. If any assumption proves materially inaccurate, either party may request a change order under Section 9.

(a) The Legacy PM System is a single database schema across all Covered Locations, with no more than twenty (20) custom fields per Covered Location.

(b) The total volume of images in the Legacy Imaging System for all Covered Locations does not exceed forty-two (42) terabytes, and image files are in DICOM or standard JPEG or TIFF formats readable without proprietary decryption.

(c) The total number of active and inactive patient records across all Covered Locations does not exceed six hundred thousand (600,000) before de-duplication.

(d) Client's network bandwidth from its central data center and the Covered Locations allows image transfer to Provider's United States hosting environment at a sustained rate of at least five hundred (500) megabits per second, or Client agrees to the encrypted physical media transfer described in the Migration Plan.

(e) Each Covered Location will use the standard Platform configuration templates for its clinic type, with configuration differences limited to the practice-level settings described in Section 3.10.

## 12. DATA PROTECTION

**12.1 Applicable Terms.** Provider's access to and processing of Client Data under this SOW, including data extracted from the Legacy Systems, any working copies created during conversion and the Legacy Archive, is subject to Section 7 of the MSA and the DPA.

**12.2 Working Copies.** Provider will keep any working copies of Legacy System data only for as long as reasonably needed to perform this SOW. Within thirty (30) days after Final Acceptance, Provider will delete all working copies held outside Client's production enterprise tenant and will certify the deletion to Client in writing, in accordance with the DPA.

**12.3 Non-Production Use.** Mock Migrations will be loaded into the non-production training environment only with Client's prior written approval of that use of Client Data under Section 3.3 of the Order Form. Provider will purge each Mock Migration data set from the training environment before the next Mock Migration and, in any event, before the go-live of Wave 0, unless Client directs otherwise in writing.

## 13. WARRANTY

The Professional Services and Deliverables under this SOW are subject to the warranties in Section 9.3 of the MSA. Without limiting Section 9.3 of the MSA, if within ninety (90) days after acceptance of a Production Reconciliation Report Client identifies data that was not migrated or was migrated incorrectly in breach of this SOW, Provider will correct it at no additional charge.

## 14. TERM AND TERMINATION

**14.1 Term.** This SOW begins on the SOW Effective Date and continues until Final Acceptance and the completion of Provider's obligations under Section 12.2, unless terminated earlier in accordance with the MSA.

**14.2 Effect of Termination.** On termination of this SOW, Section 12.7 of the MSA applies. Provider will deliver to Client all completed Deliverables and all work in progress on Client-owned Deliverables. Client will pay the fees for Milestones completed before the effective date of termination. Where Client terminates under Section 12.3 of the MSA, any holdback relating to completed Milestones remains payable only on correction of the breach or as the parties otherwise agree in writing.

## 15. GENERAL

**15.1 Incorporation.** This SOW is governed by and incorporates the MSA, and it is a Statement of Work for purposes of the MSA.

**15.2 Notices.** Notices under this SOW will be given in accordance with Section 16.1 of the MSA. Day-to-day project communications may be exchanged between the parties' project managers by email.

**15.3 Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 16.13 of the MSA.

**15.4 Effectiveness.** This SOW is binding when executed by authorized representatives of both parties.

**IN WITNESS WHEREOF**, the parties have executed this Statement of Work No. 001 as of the SOW Effective Date.

| **KIMOUL DENTAL PARTNERS, LLC** | **MIBEIR PRACTICE SYSTEMS, INC.** |
|---|---|
| By: ______________________________ | By: ______________________________ |
| Name: ____________________________ | Name: ____________________________ |
| Title: _____________________________ | Title: _____________________________ |
| Date: _____________________________ | Date: _____________________________ |