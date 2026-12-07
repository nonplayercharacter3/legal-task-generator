# STATEMENT OF WORK NO. 1: CLINIC MIGRATION SERVICES

**SOW No.:** MPS-SOW-2026-0042
**SOW Effective Date:** November 16, 2026

This Statement of Work (this "**SOW**") is entered into by and between **Meinax Practice Software, Inc.**, a Texas corporation with its principal place of business at 4100 Congress Avenue, Suite 900, Austin, Texas 78701 ("**Licensor**"), and **Gusux Dental Group, LLC**, a New York limited liability company with its principal place of business at 275 Madison Avenue, 14th Floor, New York, New York 10016 ("**Licensee**"). Licensor and Licensee are each a "**Party**" and together the "**Parties**."

This SOW is issued under, and references, the Software License Agreement between the Parties dated January 15, 2024 (the "**Agreement**"). Capitalized terms used but not defined in this SOW have the meanings given in the Agreement, the Order Form No. MPS-2024-0117 dated January 15, 2024 (the "**Order Form**") or the Quality Agreement, as applicable.

## 1. BACKGROUND AND PURPOSE

1.1 **The Agreement.** Under the Agreement and the Order Form, Licensee subscribes to the Platform for eight (8) Licensed Locations in New York. The subscription covers the Practice Management and Scheduling, Clinical Charting and Treatment Planning, Diagnostic Imaging, Billing and Claims, and Patient Communications modules, with one hundred sixty (160) Authorized User seats.

1.2 **Purpose of this SOW.** Licensee has asked Licensor to plan and carry out the migration of four (4) additional dental clinics onto the Platform. Licensor will also prepare the Platform configuration so that it supports the larger, combined clinic network. This SOW describes the Professional Services that Licensor will perform for that purpose. It sets out the scope, deliverables, assumptions, milestones, Licensee responsibilities and applicable Fees, as required by Section 4.2 of the Agreement.

1.3 **Northlake Transaction.** Licensee has informed Licensor that Northlake Dental Holdings, LLC ("**Northlake**") has agreed to acquire all of the outstanding membership interests of Licensee (the "**Northlake Transaction**"). The closing of the Northlake Transaction is expected to occur on February 1, 2027 (the date on which the closing actually occurs, the "**Closing Date**"). After the Closing Date, the four dental clinics currently operated by Northlake and listed in Section 2.2 (the "**Northlake Clinics**") will be operated by Licensee as part of its clinic network. Phases 1 and 2 of this SOW are to be performed before the Closing Date. Phase 3, which migrates the Northlake Clinics onto the Platform, will begin after the Closing Date, as described in Section 3.

1.4 **Incorporation.** Under Section 4.2 of the Agreement, this SOW is incorporated into and forms part of the Agreement once executed by both Parties.

## 2. SCOPE OF SERVICES

2.1 **Overview.** Licensor shall perform the following Professional Services (the "**Services**"):

(a) discovery and migration planning for the Northlake Clinics, including assessment of the legacy practice management and imaging systems used at those clinics;

(b) configuration of the Platform to support an expanded, multi-region clinic network, including enterprise reporting, fee schedules and provider templates;

(c) data mapping, test migration and production migration of patient, scheduling, clinical, financial and imaging records from the legacy systems of the Northlake Clinics into the Platform;

(d) imaging device integration at the Northlake Clinics;

(e) training of Authorized Users at the Northlake Clinics; and

(f) go-live and post-go-live support for each Northlake Clinic.

2.2 **Northlake Clinics.** The Northlake Clinics are:

| No. | Clinic | Address |
|---|---|---|
| 1 | Northlake Dental – Yonkers | 1 Larkin Plaza, Suite 400, Yonkers, New York 10701 |
| 2 | Northlake Dental – New Rochelle | 145 Huguenot Street, Suite 210, New Rochelle, New York 10801 |
| 3 | Northlake Dental – Huntington | 230 New York Avenue, Suite 2, Huntington, New York 11743 |
| 4 | Northlake Dental – Staten Island | 2955 Veterans Road West, Suite 120, Staten Island, New York 10309 |

2.3 **Licensed Locations and Seats.** Each Northlake Clinic will become a Licensed Location, and any additional Authorized User seats needed at the Northlake Clinics will be added, by an additional Order Form or an amendment to the Order Form executed by both Parties under Section 4.3 of the Agreement. The Fees for added Licensed Locations and seats are set out in that Order Form or amendment and are not part of the Fees under this SOW. Licensor will not begin production migration for a Northlake Clinic under Phase 3 until that Order Form or amendment has been executed.

2.4 **Legacy Systems.** Licensee has informed Licensor that, as of the SOW Effective Date, the Northlake Clinics use the following systems (the "**Legacy Systems**"):

(a) a server-based practice management and charting system hosted on premises at each Northlake Clinic, with a shared database for scheduling, patient ledgers and treatment plans; and

(b) a standalone imaging application storing intraoral radiographs, panoramic images and intraoral camera images, with cone-beam CT volumes stored separately in DICOM format at the Huntington clinic.

Licensee will confirm the versions, database platforms and export capabilities of the Legacy Systems during Phase 1.

2.5 **Out of Scope.** The following are outside the scope of this SOW unless added by a change order under Section 4.4 of the Agreement:

(a) migration of data from any system not listed in Section 2.4;

(b) migration of records relating to patients whose last date of service is more than ten (10) years before the start of Phase 3, except as required by applicable record-retention law and identified by Licensee during Phase 1;

(c) procurement, installation or replacement of workstations, network equipment or imaging hardware at the Northlake Clinics;

(d) decommissioning, archiving or destruction of the Legacy Systems or their hardware;

(e) custom report development beyond the enterprise reports listed in Section 4.2(b), which Licensee may order as an optional service under Section 3.5 of the Order Form; and

(f) changes to the Platform configuration at the existing Licensed Locations, other than the enterprise-level configuration described in Phase 2.

## 3. PHASES, ACTIVITIES AND DELIVERABLES

3.1 **Phase 1 – Discovery and Migration Planning.** Phase 1 begins on the SOW Effective Date and is targeted for completion by December 18, 2026. During Phase 1, Licensor shall:

(a) hold a kick-off meeting with Licensee's project team to confirm objectives, governance, timelines and communication protocols;

(b) review documentation describing the Legacy Systems, including data dictionaries, database schemas, export formats and imaging storage structures, as provided by Licensee;

(c) conduct workflow interviews with Licensee's designated operations and clinical leads to identify differences between the workflows of the Northlake Clinics and those used at the existing Licensed Locations;

(d) review the imaging device inventory for the Northlake Clinics provided by Licensee, and confirm which device models are listed as supported in the Documentation; and

(e) prepare the Phase 1 deliverables.

Phase 1 deliverables:

| Deliverable | Description |
|---|---|
| D1.1 Project Plan | Detailed project plan with tasks, owners, dependencies and target dates for all Phases |
| D1.2 Legacy System Assessment | Written assessment of the Legacy Systems, data volumes, data quality risks and export approach |
| D1.3 Imaging Device Compatibility Report | List of imaging devices at each Northlake Clinic, showing supported and unsupported models and recommended actions |
| D1.4 Draft Data Mapping and Migration Plan | Draft of the written data mapping and migration plan required by Section 13.2(a) of the Quality Agreement |

3.2 **Phase 2 – Enterprise Configuration and Readiness.** Phase 2 begins on Licensee's acceptance of the Phase 1 deliverables and is targeted for completion by January 29, 2027. During Phase 2, Licensor shall:

(a) design and configure an enterprise structure within the Platform that supports regional groupings of Licensed Locations, consolidated reporting and location-level permissions;

(b) configure fee schedules, provider profiles, operatory templates, clinical note templates and recall rules for the Northlake Clinics in a non-production environment, based on information supplied by Licensee;

(c) configure the enterprise reports listed in Section 4.2(b);

(d) finalize the data mapping and migration plan, incorporating Licensee's comments on Deliverable D1.4;

(e) prepare migration scripts and validation routines; and

(f) prepare a training plan and a go-live cutover plan for each Northlake Clinic.

Phase 2 deliverables:

| Deliverable | Description |
|---|---|
| D2.1 Enterprise Configuration Workbook | Documented configuration of the enterprise structure, fee schedules, templates and permissions |
| D2.2 Final Data Mapping and Migration Plan | Final plan for Licensee's written approval under Section 13.2(a) of the Quality Agreement |
| D2.3 Enterprise Reports | Configured reports listed in Section 4.2(b), demonstrated in the non-production environment |
| D2.4 Training Plan | Role-based training curriculum and schedule for Authorized Users at the Northlake Clinics |
| D2.5 Cutover Plans | Go-live cutover plan for each Northlake Clinic, including the clinical continuity arrangements for the cutover period |

3.3 **Phase 3 – Migration and Go-Live.** Phase 3 begins on the later of (a) the Closing Date and (b) execution of the Order Form or amendment described in Section 2.3. Phase 3 is targeted for completion within fourteen (14) weeks after it begins. During Phase 3, Licensor shall:

(a) receive extracts of data from the Legacy Systems through a secure transfer method agreed in the Final Data Mapping and Migration Plan;

(b) perform at least one test migration for each Northlake Clinic and deliver reconciliation reports as required by Section 13.2(b) of the Quality Agreement;

(c) correct any migration errors identified by Licensee and repeat the test migration where needed;

(d) obtain Licensee's written sign-off of the test migration results before the production migration, as required by Section 13.2(c) of the Quality Agreement;

(e) integrate the supported imaging devices at each Northlake Clinic with the Diagnostic Imaging module;

(f) deliver training under Section 5;

(g) perform the production migration and cutover for each Northlake Clinic in accordance with the approved cutover plan; and

(h) provide go-live and post-go-live support under Section 6.

Phase 3 deliverables:

| Deliverable | Description |
|---|---|
| D3.1 Test Migration Reconciliation Reports | One report per Northlake Clinic per test migration |
| D3.2 Production Migration | Completed migration of in-scope data for each Northlake Clinic |
| D3.3 Production Reconciliation Report | Final record counts and sample record comparisons for each Northlake Clinic |
| D3.4 Imaging Integration Confirmation | Written confirmation that each supported imaging device at each Northlake Clinic captures to the Platform |
| D3.5 Go-Live Completion Report | Report for each Northlake Clinic summarizing go-live, open Incidents and remaining actions |

3.4 **Migration Sequence.** Unless the Parties agree otherwise in the cutover plans, the Northlake Clinics will go live in the following order: Staten Island, Huntington, New Rochelle and Yonkers. Licensor will schedule each production cutover to begin after Clinic Operating Hours on a Saturday, so that the clinic can open on the Platform on the following Monday.

## 4. DATA MIGRATION SCOPE

4.1 **Data in Scope.** Subject to Section 2.5(b), the following data from the Legacy Systems is in scope for migration:

(a) patient demographics, responsible party, guarantor and insurance subscriber information;

(b) appointment history and future scheduled appointments;

(c) medical history, medical alerts, allergies and medication lists;

(d) periodontal and restorative charting, completed procedures and clinical notes;

(e) treatment plans, including accepted, pending and completed items;

(f) patient ledgers, account balances, insurance claims history and outstanding claims;

(g) recall schedules; and

(h) diagnostic images, including intraoral radiographs, panoramic and cephalometric images, intraoral camera images and cone-beam CT volumes, with associated metadata and links to the patient record.

4.2 **Configuration Inputs.**

(a) Licensee shall provide fee schedules, provider lists, operatory lists and clinic hours for each Northlake Clinic by the dates stated in the Project Plan.

(b) Licensor shall configure the following enterprise reports: consolidated production and collections by Licensed Location and region; provider productivity; accounts receivable aging by payer; scheduled versus available chair time; and recall compliance.

4.3 **Data Quality.** Licensor will migrate data as it exists in the Legacy Systems. Licensor will identify duplicate patient records, missing required fields and orphaned images during test migration and report them to Licensee. Licensee is responsible for deciding how data quality exceptions are resolved. Licensor will apply Licensee's decisions in later test migrations and in the production migration.

4.4 **Data Handling.** All Licensee Data received or processed under this SOW is subject to Section 8 of the Agreement and the Data Processing Addendum. Licensor shall host migrated data, and any interim copies of extracts, only in the United States as required by Section 8.4 of the Agreement. Licensor shall securely delete interim extract copies within thirty (30) days after Licensee signs off the Production Reconciliation Report for the relevant Northlake Clinic, and shall confirm the deletion in writing.

4.5 **Pre-Closing Materials.** For Phases 1 and 2, Licensee will provide Legacy System documentation, schemas and configuration information. Licensee will not provide, and Licensor will not request, patient records from the Legacy Systems before Phase 3 begins. Where sample data is needed to validate mapping during Phase 2, Licensee will provide synthetic or de-identified data.

## 5. TRAINING

5.1 **Training Delivery.** Licensor shall deliver role-based training to Authorized Users at the Northlake Clinics in accordance with the Training Plan. Training will include:

(a) one (1) half-day remote session for each of the front-office, clinical and billing roles, held at least one week before each go-live;

(b) one (1) day of on-site training at each Northlake Clinic in the week before go-live; and

(c) access to on-demand training content through the Platform, as provided in Section 7.6 of the Agreement.

5.2 **Train-the-Trainer.** Licensor shall deliver one (1) train-the-trainer session for up to eight (8) Licensee super-users drawn from the existing Licensed Locations and the Northlake Clinics.

5.3 **Training Materials.** Licensor will provide training guides tailored to the configuration of the Northlake Clinics. Licensee may copy and use those materials internally during the Term.

## 6. GO-LIVE SUPPORT

6.1 **On-Site Support.** Licensor shall provide one (1) implementation consultant on site at each Northlake Clinic for the first two (2) clinic days after go-live, and remote support for the remainder of the first ten (10) business days after go-live.

6.2 **Hypercare.** During the first ten (10) business days after each go-live, Section 13.3 of the Quality Agreement applies to Incidents at the relevant Northlake Clinic.

6.3 **Go-Live Readiness.** Before each go-live, the Parties will hold a go/no-go meeting. Licensor will confirm completion of the production migration rehearsal, imaging device testing and Authorized User account setup. Licensee will confirm completion of training and readiness of its clinic staff. Either Party may postpone a go-live if a readiness criterion in the cutover plan has not been met. The Parties shall then agree a revised date.

## 7. ACCEPTANCE

7.1 **Deliverable Review.** Licensor will submit each deliverable to Licensee's Project Manager. Licensee will review each deliverable within ten (10) business days after receipt and will either accept it in writing or give written notice of the respects in which it does not conform to this SOW.

7.2 **Correction.** If Licensee gives notice of non-conformity, Licensor shall correct the deliverable and resubmit it within ten (10) business days, or another period the Parties agree. The review process in Section 7.1 then applies to the resubmitted deliverable. Non-conformities are also subject to Section 13.4 of the Quality Agreement and Section 10.6 of the Agreement.

7.3 **Migration Sign-Off.** Test migration and production migration results are accepted only by Licensee's written sign-off under Section 13.2(c) of the Quality Agreement. No deemed acceptance applies to migration deliverables.

7.4 **Other Deliverables.** If Licensee does not respond to the submission of a deliverable other than a migration deliverable within the period in Section 7.1, Licensor may give Licensee written notice of that failure. If Licensee does not respond within five (5) business days after that notice, the deliverable is accepted.

## 8. PROJECT GOVERNANCE AND PERSONNEL

8.1 **Licensor Personnel.** Licensor shall assign the following roles to the project, in accordance with Section 4.5 of the Agreement:

(a) an engagement manager, who will serve as Licensor's single point of contact and lead project governance;

(b) one or more implementation consultants;

(c) a data migration engineer;

(d) an imaging integration specialist; and

(e) one or more clinical workflow trainers.

8.2 **Licensee Personnel.** Licensee shall designate:

(a) a project manager with authority to make day-to-day project decisions and approve deliverables (the "**Project Manager**");

(b) a clinical lead and an operations lead for the Northlake Clinics;

(c) an information technology contact responsible for Legacy System access, network readiness and imaging hardware; and

(d) super-users for the train-the-trainer session.

8.3 **Status Reporting.** Licensor's engagement manager shall deliver a written status report every two weeks. Each report will show progress against the Project Plan, open risks and issues, decisions required and hours used by role against the estimates in Section 9.2.

8.4 **Steering Committee.** A steering committee made up of Licensee's Chief Operating Officer and Director of Information Technology, and Licensor's engagement manager and Regional Sales Director, Northeast, will meet monthly to review progress and resolve escalated issues.

8.5 **Site Policies.** Licensor personnel working at the Northlake Clinics shall follow Licensee's site, infection-control and patient-privacy policies communicated to Licensor in writing, as required by Section 4.5 of the Agreement.

## 9. FEES AND PAYMENT

9.1 **Basis of Fees.** The Services will be charged on a time-and-materials basis at the hourly and daily rates in Section 3.4 of the Order Form, which apply to all Services under this SOW, as follows:

| Role | Hourly Rate | Daily Rate (on site, up to 8 hours) |
|---|---|---|
| Engagement manager | $250 | $1,900 |
| Implementation consultant | $195 | $1,480 |
| Data migration engineer | $210 | $1,600 |
| Imaging integration specialist | $210 | $1,600 |
| Clinical workflow trainer | $175 | $1,320 |

9.2 **Estimate.** Licensor's good-faith estimate of the Fees for the Services is as follows:

| Role | Estimated Hours | Rate | Estimated Amount |
|---|---|---|---|
| Engagement manager | 120 | $250 | $30,000 |
| Implementation consultant | 280 | $195 | $54,600 |
| Data migration engineer | 240 | $210 | $50,400 |
| Imaging integration specialist | 80 | $210 | $16,800 |
| Clinical workflow trainer | 96 | $175 | $16,800 |
| **Total estimate** | **816** | | **$168,600** |

On-site days are billed at the daily rate in place of the hourly rate for that day.

9.3 **Estimate Threshold.** Licensor shall notify Licensee in writing when it has billed seventy-five percent (75%) of the total estimate. Licensor shall not bill more than the total estimate unless the Parties execute a change order under Section 4.4 of the Agreement that increases it.

9.4 **Invoicing.** Licensor will invoice the Services monthly in arrears. Each invoice will show hours by role and by Phase. Licensee shall pay each undisputed invoice within thirty (30) days after receipt, as provided in Section 5.2 of the Agreement. Disputed amounts are subject to Section 5.3 of the Agreement.

9.5 **Expenses.** Licensee shall reimburse Licensor's reasonable, documented travel and out-of-pocket expenses for on-site work at the Northlake Clinics, in accordance with Section 5.7 of the Agreement and Licensee's travel policy. Expenses are not expected to exceed $9,500 in total. Licensor shall obtain Licensee's prior written approval for any expenses above that amount.

9.6 **Taxes.** The Fees exclude Taxes, which will be invoiced and paid as provided in Section 5.6 of the Agreement.

## 10. ASSUMPTIONS AND DEPENDENCIES

10.1 **Assumptions.** The schedule and estimate in this SOW assume that:

(a) the Legacy Systems can produce complete extracts of the data listed in Section 4.1 in a documented, readable format;

(b) the combined data volume for the Northlake Clinics does not exceed approximately 60,000 active and inactive patient records and 4 terabytes of image data;

(c) Licensee provides decisions, approvals and configuration inputs within the periods stated in the Project Plan;

(d) workstations, network connectivity and imaging hardware at the Northlake Clinics meet the requirements in the Documentation by the start of Phase 3, as required by Section 6.3 of the Agreement; and

(e) each Northlake Clinic is migrated in a single production cutover.

10.2 **Effect of Changes.** If an assumption proves incorrect, or a Licensee dependency is not met, and this materially affects the schedule or effort, either Party may request a change order under Section 4.4 of the Agreement. Licensor shall promptly notify Licensee of any such circumstance it becomes aware of and shall use reasonable efforts to minimize its impact.

10.3 **Schedule Adjustment.** If the Closing Date occurs later than February 1, 2027, the start of Phase 3 and the target dates for Phase 3 deliverables move by the same number of days. Hours already estimated for Phase 3 are not affected by that adjustment alone.

## 11. LICENSEE RESPONSIBILITIES

In addition to its obligations under Section 6 of the Agreement, Licensee shall:

(a) provide timely access to Legacy System documentation and, from the start of Phase 3, to the Legacy Systems for data extraction;

(b) arrange any cooperation needed from the vendors of the Legacy Systems, including extraction tools or support, at Licensee's cost;

(c) make the personnel listed in Section 8.2 available as reasonably required;

(d) ensure that staff at the Northlake Clinics attend the scheduled training;

(e) review and test migrated data within the periods stated in the Project Plan; and

(f) give Licensor personnel reasonable access to the Northlake Clinics for on-site work.

## 12. INTELLECTUAL PROPERTY

12.1 **Ownership.** Section 10 of the Agreement applies to the deliverables under this SOW. Licensee will own the data mappings, reconciliation reports and other deliverables prepared specifically for Licensee that contain Licensee Data, once Licensee has paid the applicable Fees in full, as provided in Section 10.2 of the Agreement.

12.2 **Licensor Materials.** Licensor retains ownership of its migration tools, scripts of general application, configuration templates and methods. The Enterprise Configuration Workbook and enterprise reports configured under this SOW form part of the Platform configuration that Licensee may use during the Term under Section 10.2 of the Agreement.

## 13. CONFIDENTIALITY

13.1 **Confidential Information.** Information exchanged under this SOW is subject to Section 9 of the Agreement. Information about the Northlake Transaction that Licensee provides to Licensor is Licensee's Confidential Information.

13.2 **Personnel Access.** Licensor shall limit access to information about the Northlake Transaction and the Legacy Systems to the personnel assigned under Section 8.1 and others who need to know it to perform the Services.

## 14. TERM AND TERMINATION

14.1 **Term.** This SOW takes effect on the SOW Effective Date and continues until Licensee accepts the final Go-Live Completion Report, unless terminated earlier. Under Section 3.4 of the Agreement, the term of this SOW runs concurrently with the Term of the Agreement.

14.2 **Termination for Convenience.** Licensee may terminate this SOW for convenience on fifteen (15) days' written notice to Licensor. On such termination, Licensee shall pay for Services performed and approved expenses incurred up to the effective date of termination. Licensor shall deliver all work in progress to Licensee.

14.3 **Closing Not Occurring.** If Licensee notifies Licensor in writing that the Northlake Transaction will not close, either Party may terminate Phase 3 on written notice. Licensee shall pay for Services performed through the date of that notice.

14.4 **Other Termination Rights.** This SOW may also be terminated as provided in Section 13 of the Agreement.

## 15. GENERAL

15.1 **Change Orders.** Changes to this SOW are subject to Section 4.4 of the Agreement.

15.2 **Amendment.** This SOW may be amended only by a written instrument that complies with Section 16.3 of the Agreement.

15.3 **Notices.** Notices under this SOW shall be given in accordance with Section 16.2 of the Agreement. Routine project communications, including status reports and deliverable submissions, may be given by email to the Parties' designated project contacts.

15.4 **Counterparts; Electronic Signatures.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 16.13 of the Agreement.

15.5 **Authority.** Each individual signing this SOW represents that he or she is authorized to sign it on behalf of the Party for which he or she signs.

---

IN WITNESS WHEREOF, the Parties have caused this Statement of Work to be executed by their duly authorized representatives as of the SOW Effective Date.

**MEINAX PRACTICE SOFTWARE, INC.**

By: ______________________________
Name: Marcus D. Hale
Title: Chief Financial Officer
Date: November 16, 2026

**GUSUX DENTAL GROUP, LLC**

By: ______________________________
Name: Dr. Elena R. Varga
Title: Chief Executive Officer
Date: November 16, 2026