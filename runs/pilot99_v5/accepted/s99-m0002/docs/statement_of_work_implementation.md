# STATEMENT OF WORK NO. 1: RENTALOS IMPLEMENTATION SERVICES

This **STATEMENT OF WORK NO. 1** (this "**SOW**") is entered into as of **March 2, 2026** (the "**SOW Effective Date**") by and between:

**BRUREIL SOFTWARE CORP.**, a Delaware corporation with its principal place of business at 410 Harrow Street, Suite 1200, Wilmington, Delaware 19801 ("**Licensor**"); and

**GLEIKAS EVENT RENTALS, LLC**, a New York limited liability company with its principal place of business at 88 Terminal Road, Hauppauge, New York 11788 ("**Licensee**").

Licensor and Licensee are each referred to in this SOW as a "**Party**" and together as the "**Parties**."

---

## 1. BACKGROUND AND INCORPORATION

**1.1 Agreement.** This SOW is entered into under the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**"). This SOW is the implementation Statement of Work referred to in Section 5.2 of the Agreement. It is governed by and incorporated into the Agreement in accordance with Section 5.1 of the Agreement.

**1.2 Purpose.** Under this SOW, Licensor will configure the Software for Licensee's event rental operations, migrate Licensee's existing inventory, customer and reservation data into the Software, configure the Dispatch and Route Planning module and the RentalOS Driver mobile application, and train Licensee's Authorized Users. This will allow Licensee to retire its legacy reservation and inventory systems and run its operations on the Software.

**1.3 Defined Terms.** Capitalized terms used but not defined in this SOW have the meanings given in the Agreement.

---

## 2. DEFINITIONS

In this SOW, the following terms have the meanings given below:

"**Acceptance Criteria**" means, for each Milestone, the functional and technical criteria set out for that Milestone in Section 3 and in the Configuration Design Document approved under Milestone 1.

"**Acceptance Notice**" means a written notice from Licensee to Licensor confirming acceptance of a Milestone.

"**Configuration Design Document**" means the document that describes the configuration of each licensed module for Licensee's operations, prepared by Licensor and approved by Licensee as part of Milestone 1.

"**Deliverable**" means any configuration, data set, report, template, workflow document, training material or other item that Licensor is required to deliver under this SOW.

"**Delivery Notice**" means a written notice from Licensor to Licensee, given in accordance with Section 5.1, stating that a Milestone has been completed and is ready for acceptance testing.

"**Go-Live**" means the date on which Licensee first uses the Software in production for all of its operating locations as its system of record for reservations, inventory and dispatch.

"**Legacy Systems**" means Licensee's existing reservation and inventory database, its spreadsheet-based dispatch schedules and its customer contact files, as identified in Licensee's data inventory delivered under Section 7.1(b).

"**Milestone**" means each of the four implementation milestones described in Section 3.

"**Milestone Fee**" means the fee for a Milestone set out in Section 4.1.

"**Nonconformity**" means any failure of a Milestone or Deliverable to meet its Acceptance Criteria in any material respect.

"**Project Managers**" means the project managers designated by the Parties under Section 6.1.

"**Test Environment**" means the non-production instance of the Software that Licensor provisions for Licensee for configuration, data validation and acceptance testing.

---

## 3. SCOPE OF SERVICES AND MILESTONES

**3.1 Milestone 1: Discovery and Configuration Design.** Licensor shall:

(a) hold discovery workshops with Licensee personnel at Licensee's Hauppauge facility and remotely. The workshops will cover Licensee's reservation and quoting practices, inventory categories (including tables, chairs, tents, staging, linens and accessories), warehouse check-in and check-out processes, delivery and pickup routing, crew scheduling and reporting needs;

(b) review the structure and quality of the data held in the Legacy Systems and prepare a data mapping specification;

(c) provision the Test Environment; and

(d) prepare and deliver the Configuration Design Document for Licensee's review.

*Acceptance Criteria:* The Configuration Design Document covers each licensed module listed in Section 2.2 of the Agreement and Licensee's four (4) operating locations, and it reflects the requirements recorded in the discovery workshops. The data mapping specification covers each data category in Licensee's data inventory, and the Test Environment is accessible to Licensee's designated testers.

**3.2 Milestone 2: Core Configuration and Data Migration.** Licensor shall:

(a) configure the Inventory Management, Reservations and Quoting, Warehouse Check-In/Check-Out and Reporting and Analytics modules in accordance with the approved Configuration Design Document;

(b) set up Licensee's item catalog, kit and package definitions (such as standard tent-and-flooring packages and banquet seating packages), pricing tables, deposit and damage-waiver rules and quote templates;

(c) extract, cleanse, transform and load the data from the Legacy Systems into the Test Environment, including active and future reservations, inventory records, customer records and at least thirty-six (36) months of historical reservation data. Licensor shall run up to two (2) trial migrations and one (1) final migration; and

(d) deliver reconciliation reports comparing record counts and key financial totals between the Legacy Systems and the migrated data.

*Acceptance Criteria:* The configured modules perform the workflows described in the Configuration Design Document. Migrated record counts reconcile to the Legacy Systems with no unexplained variance greater than one-half of one percent (0.5%) for any data category. Future reservation totals, deposits received and outstanding balances reconcile exactly.

**3.3 Milestone 3: Dispatch and Mobile Configuration.** Licensor shall:

(a) configure the Dispatch and Route Planning module for Licensee's fleet, crews, delivery zones and service time windows, including load-planning rules for tent and staging deliveries that require multiple vehicles or crews;

(b) configure and deploy the RentalOS Driver mobile application for Licensee's drivers and crew leads. This includes electronic delivery and pickup checklists, photo capture of set-up and condition at delivery and pickup, customer signature capture, and real-time status updates to Licensee's dispatch staff;

(c) configure integration between the Dispatch and Route Planning module and the Reservations and Quoting module, so that confirmed reservations generate delivery and pickup orders automatically; and

(d) set up the mobile application on up to sixty (60) Licensee-provided mobile devices, or provide Licensee with device enrollment instructions so that Licensee can do so itself.

*Acceptance Criteria:* Confirmed reservations in the Test Environment generate dispatch orders correctly. Routes are generated within the parameters set out in the Configuration Design Document. The RentalOS Driver mobile application performs the checklist, photo, signature and status functions described in Section 3.3(b) on the device models listed in the Configuration Design Document, and status updates from the mobile application appear in the dispatch console within sixty (60) seconds under normal network conditions.

**3.4 Milestone 4: Training, Cutover and Go-Live.** Licensor shall:

(a) deliver role-based training for Licensee's sales staff, warehouse staff, dispatchers, drivers, crew leads and administrators, consisting of not fewer than six (6) instructor-led sessions (on site or remote, as Licensee elects) and recorded training modules that Licensee may keep and reuse internally;

(b) deliver administrator guides and quick-reference materials tailored to Licensee's configuration;

(c) carry out the final data migration and cutover in accordance with a cutover plan agreed by the Project Managers, scheduled to avoid Licensee's peak event weekends;

(d) provide on-site or dedicated remote support during the first two (2) weeks after Go-Live (the "**Hypercare Period**"); and

(e) deliver a project close-out report.

*Acceptance Criteria:* Training has been delivered as described in Section 3.4(a). Go-Live has occurred for all of Licensee's operating locations. During the Hypercare Period no incident designated as Severity 1 under the Service Level Schedule has remained unresolved, and the close-out report has been delivered.

**3.5 Out of Scope.** Unless agreed under a change order in accordance with Section 9, the following are outside the scope of this SOW: (a) custom software development or modification of the Software's source code; (b) integrations with third-party systems other than those described in Section 3.3(c); (c) migration of data from sources other than the Legacy Systems; (d) cleansing of data beyond the transformation rules in the approved data mapping specification; and (e) the procurement of mobile devices, network equipment or connectivity.

---

## 4. MILESTONE FEES AND PAYMENT

**4.1 Milestone Fees.** Licensee shall pay Licensor the following fixed Professional Services Fees for the Milestones:

| Milestone | Description | Target Completion Date | Milestone Fee |
|---|---|---|---|
| Milestone 1 | Discovery and Configuration Design | April 24, 2026 | $46,000 |
| Milestone 2 | Core Configuration and Data Migration | July 10, 2026 | $118,000 |
| Milestone 3 | Dispatch and Mobile Configuration | August 28, 2026 | $84,000 |
| Milestone 4 | Training, Cutover and Go-Live | November 13, 2026 | $62,000 |
| **Total** | | | **$310,000** |

**4.2 Fixed Fees.** The Milestone Fees are fixed fees for the work described in Section 3. Licensor bears the risk of any time or cost overruns in completing that work, except as provided in Section 5.7 of the Agreement or in a change order under Section 9 of this SOW.

**4.3 Invoicing.** In accordance with Section 3.3 of the Agreement, Licensor may invoice each Milestone Fee upon acceptance of the applicable Milestone under Section 5. Each invoice shall identify the Milestone, the date of acceptance and the Milestone Fee.

**4.4 Payment.** Each invoice is payable in accordance with Section 3.4 of the Agreement and is subject to Section 3.5 of the Agreement.

**4.5 Expenses.** Travel and lodging expenses for on-site work under this SOW are reimbursable only in accordance with Section 3.9 of the Agreement. Licensor estimates that on-site expenses for the full project will not exceed $14,000. Licensor shall notify Licensee before incurring expenses that would cause that estimate to be exceeded.

**4.6 Taxes.** The Milestone Fees are subject to Section 3.7 of the Agreement.

---

## 5. DELIVERY AND ACCEPTANCE

**5.1 Delivery Notice.** When Licensor considers that a Milestone has been completed, it shall deliver a Delivery Notice to Licensee's Project Manager, with a copy to Licensee's notice address under Section 15.4 of the Agreement. Each Delivery Notice shall identify the Milestone, list the Deliverables delivered and describe how the Deliverables may be accessed in the Test Environment or otherwise. It shall also confirm that Licensor has completed its own internal testing against the Acceptance Criteria.

**5.2 Acceptance Testing and Rejection.** Licensee shall test the Milestone against its Acceptance Criteria. If Licensee determines that the Milestone contains a Nonconformity, Licensee shall deliver to Licensor a written rejection notice within fifteen (15) days after receipt of the Delivery Notice, describing each Nonconformity in reasonable detail. If Licensee does not deliver a written rejection notice within that period, the Milestone is deemed accepted on the last day of that period, and the Milestone Fee for that Milestone becomes due and is non-refundable. Licensee may accept a Milestone earlier by delivering an Acceptance Notice.

**5.3 Correction and Re-Delivery.** If Licensee delivers a timely rejection notice under Section 5.2, Licensor shall correct each Nonconformity described in it and re-deliver the Milestone with a new Delivery Notice within twenty (20) days after receipt of the rejection notice, or within such other period as the Project Managers may agree in writing. The procedure in Section 5.2 then applies again to the re-delivered Milestone, limited to the Nonconformities described in the rejection notice and any Nonconformities introduced by Licensor's corrections.

**5.4 Repeated Failure.** If a Milestone is rejected for a third time on account of the same Nonconformity, Licensee may, by written notice to Licensor, either: (a) require Licensor to continue correction efforts under a remediation plan agreed by the Project Managers; or (b) treat the failure as a material breach of the Agreement for the purposes of Section 12.3 of the Agreement.

**5.5 Production Use.** Licensee's use of any Deliverable in production to process live customer reservations or dispatch live deliveries, other than during a pilot agreed by the Project Managers in writing, constitutes acceptance of the Milestone to which that Deliverable relates.

**5.6 Minor Deviations.** Licensee shall not reject a Milestone on account of deviations from the Acceptance Criteria that are not material and do not prevent Licensee from using the Software for the relevant workflows. Licensor shall correct any such deviations identified by Licensee in writing within a reasonable period after acceptance and before Go-Live.

**5.7 Warranty Not Affected.** Acceptance of a Milestone does not limit Licensor's warranties under Sections 8.2 and 8.3 of the Agreement.

---

## 6. PROJECT GOVERNANCE

**6.1 Project Managers.** Within five (5) days after the SOW Effective Date, each Party shall designate a Project Manager in writing. Licensor's Project Manager is Licensee's primary point of contact under Section 5.4 of the Agreement. Each Party may replace its Project Manager by written notice to the other Party, subject, in Licensor's case, to Section 5.4 of the Agreement.

**6.2 Status Meetings.** The Project Managers shall meet, in person or by video conference, at least once each week from the SOW Effective Date until the end of the Hypercare Period. Licensor's Project Manager shall circulate a written status report before each meeting. The report shall describe progress against the project plan, open issues and risks, any Licensee dependencies due in the following two (2) weeks and any anticipated delays.

**6.3 Project Plan.** Within fifteen (15) days after the SOW Effective Date, Licensor shall deliver a detailed project plan consistent with the Target Completion Dates in Section 4.1. The project plan shall show the tasks, dependencies and resources for each Milestone, and the Project Managers shall update it as needed.

**6.4 Steering Committee.** The Parties shall establish a steering committee of at least one senior executive of each Party and the Project Managers. The steering committee shall meet monthly, and at any other time on the request of either Project Manager, to review overall progress and to resolve any issue the Project Managers have not resolved within five (5) days.

**6.5 Escalation.** Any issue that the steering committee does not resolve within ten (10) days after it is referred may be escalated by either Party to the Chief Executive Officer of Licensee and the Chief Revenue Officer of Licensor, who shall meet in good faith to resolve it. This Section 6.5 does not limit either Party's rights or remedies under the Agreement.

---

## 7. LICENSEE RESPONSIBILITIES

**7.1 Licensee Dependencies.** Licensee shall, in accordance with Section 4.3(d) of the Agreement:

(a) make knowledgeable personnel from its sales, warehouse, dispatch and finance functions available for discovery workshops and testing at mutually agreed times;

(b) within ten (10) days after the SOW Effective Date, deliver a data inventory identifying each Legacy System and each data category to be migrated, and provide Licensor with read access to, or extracts from, the Legacy Systems;

(c) review and comment on the draft Configuration Design Document and data mapping specification within ten (10) days after receipt;

(d) designate testers for each Milestone and make them available during acceptance testing;

(e) provide the mobile devices, mobile data plans and warehouse Wi-Fi coverage needed for the RentalOS Driver mobile application, meeting the minimum system requirements in the Documentation; and

(f) make decisions on configuration questions raised by Licensor's Project Manager within five (5) days after they are raised, or escalate them under Section 6.4.

**7.2 Data Quality.** Licensee is responsible for the accuracy of the source data in the Legacy Systems. Licensor shall identify to Licensee any data quality issues it discovers during migration, and Licensee shall decide how each issue is to be treated.

**7.3 Licensee Delays.** If Licensee fails to meet a dependency in Section 7.1 and this delays Licensor's performance, Section 5.7 of the Agreement applies.

---

## 8. ASSUMPTIONS

The Milestone Fees and Target Completion Dates are based on the following assumptions. If any assumption proves materially inaccurate, either Party may request a change order under Section 9:

(a) Licensee will implement the Software at four (4) operating locations, with up to one hundred fifty (150) named Authorized Users;

(b) the Legacy Systems hold no more than 25,000 customer records, 180,000 historical reservation records and 12,000 inventory item and kit records;

(c) the Legacy Systems can export data in CSV or another commonly used, machine-readable format;

(d) Licensee operates no more than forty (40) delivery vehicles and sixty (60) drivers and crew leads using the RentalOS Driver mobile application; and

(e) Go-Live will occur in a single cutover for all operating locations rather than in phases.

---

## 9. CHANGE CONTROL

**9.1 Change Requests.** Either Party may request a change to the scope, Deliverables, Acceptance Criteria, Target Completion Dates or Milestone Fees by submitting a written change request to the other Party's Project Manager.

**9.2 Impact Assessment.** Within five (5) days after receiving or submitting a change request, Licensor shall provide a written assessment of the impact of the requested change on the scope, schedule and fees. The assessment shall be based on Licensor's then-current professional services rates for any time-and-materials work.

**9.3 Change Orders.** No change is effective unless it is set out in a written change order signed by authorized representatives of both Parties, in accordance with Section 5.1 of the Agreement. Until a change order is signed, each Party shall continue to perform this SOW as written.

---

## 10. PERSONNEL AND SUBCONTRACTORS

**10.1 Licensor Team.** Licensor shall staff the project with a Project Manager, a lead solution consultant, a data migration specialist, a dispatch and mobile configuration specialist and a training lead, each with experience implementing the Software for businesses that rent equipment and goods. Section 5.4 of the Agreement applies to all Licensor personnel assigned to this SOW.

**10.2 Site Rules.** Licensor personnel working at Licensee's premises shall comply with Section 5.5 of the Agreement. Licensee shall provide workspace, network access and parking for Licensor personnel while on site.

**10.3 Subcontractors.** Licensor does not intend to use subcontractors to perform this SOW. Any proposed use of subcontractors is subject to Section 5.6 of the Agreement.

---

## 11. DELIVERABLES AND OWNERSHIP

**11.1 Ownership.** Ownership of and license rights in the Deliverables are governed by Section 13.3 of the Agreement. Training materials, administrator guides and quick-reference materials prepared specifically for Licensee are materials specific to Licensee's business for the purposes of that Section.

**11.2 Licensee Materials.** All data, documents and other materials provided by Licensee for use in performing this SOW remain Licensee's property under Section 13.2 of the Agreement. Customer Data migrated under this SOW is subject to Section 7 of the Agreement.

---

## 12. TERM OF SOW

**12.1 Term.** This SOW takes effect on the SOW Effective Date. It continues until all Milestones have been accepted and the Hypercare Period has ended, unless terminated earlier together with the Agreement.

**12.2 Effect of Termination.** If the Agreement is terminated before this SOW is completed, Section 12.6 of the Agreement applies. Licensee shall pay the Milestone Fees for Milestones accepted before the effective date of termination, and no Milestone Fee is payable for any Milestone not accepted by that date.

---

## 13. GENERAL

**13.1 Notices.** Delivery Notices, rejection notices and Acceptance Notices shall be given in writing to the other Party's Project Manager by email, with a copy to the other Party's notice address in accordance with Section 15.4 of the Agreement. Operational communications between the Project Managers may be given by email alone.

**13.2 Governing Law.** This SOW is governed by Section 15.1 of the Agreement, and Section 15.2 of the Agreement applies to any dispute arising out of or relating to it.

**13.3 Amendment.** This SOW may be amended only by a change order under Section 9 or otherwise by a written instrument signed by authorized representatives of both Parties.

**13.4 Counterparts and Electronic Signatures.** This SOW may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are deemed original signatures for all purposes.

---

**IN WITNESS WHEREOF**, the Parties have caused this Statement of Work No. 1 to be executed by their duly authorized representatives as of the SOW Effective Date.

**BRUREIL SOFTWARE CORP.**

By: ______________________________
Name: Marisol Okonkwo-Teague
Title: Chief Revenue Officer
Date: March 2, 2026

**GLEIKAS EVENT RENTALS, LLC**

By: ______________________________
Name: Dimitri Gleikas
Title: Chief Executive Officer
Date: March 2, 2026