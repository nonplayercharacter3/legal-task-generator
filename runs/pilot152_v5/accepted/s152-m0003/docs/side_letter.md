**VAPOUS SYSTEMS, LLC**
88 Harborview Drive, Suite 600
Boston, Massachusetts 02210

March 20, 2026

**BY EMAIL AND OVERNIGHT COURIER**

Seibourt Battery Recovery, Inc.
2150 Lithium Way
Sparks, Nevada 89437
Attention: Chief Legal Officer
Email: legal@seibourt.com

With a copy by email to:
Marisa Lenhart, Plant Systems Manager
m.lenhart@seibourt.com

**Re: Confirmation of Go-Live Date and Completion of Acceptance Testing: Software License Agreement dated February 2, 2026 between Vapous Systems, LLC and Seibourt Battery Recovery, Inc. and Order Form No. VS-SBR-2026-001**

Dear Ms. Varga:

We write about the Software License Agreement dated February 2, 2026 (the "**License Agreement**") between Vapous Systems, LLC ("**Vapous**" or "**Licensor**") and Seibourt Battery Recovery, Inc. ("**Seibourt**" or "**Licensee**"), and Order Form No. VS-SBR-2026-001 issued under it (the "**Order Form**"). This letter is the written confirmation of the Go-Live Date contemplated by Section 4.3 of the License Agreement and the definition of "Go-Live Date" in Section 1.1 of the Order Form. It also records the outcome of acceptance testing and the arrangements the Parties' project managers have agreed for the period immediately after go-live.

Capitalized terms used but not defined in this letter have the meanings given to them in the License Agreement or, where not defined there, in the Order Form.

## 1. Confirmation of Go-Live Date

**1.1 Go-Live Date.** The Parties confirm that the Go-Live Date is March 16, 2026.

**1.2 Basis of Confirmation.** The Go-Live Date is the date on which both of the following occurred:

(a) Licensee confirmed successful completion of acceptance testing under Section 4.3 of the License Agreement, as recorded in the acceptance sign-off described in Section 2.4 of this letter; and

(b) production use of the Software began on the Licensed Lines at the Deployment Site, being Licensee's black mass refining facility in Sparks, Nevada.

**1.3 Licensed Lines in Production Use.** Production use of the Software began on March 16, 2026 on each of the following Licensed Lines, identified by their designations under Section 3.2 of the Order Form:

| Line | Designation | Principal Unit Operations | First Production Lot Recorded |
|---|---|---|---|
| Line 1 | SPK-L1 | Black mass receipt, leaching and filtration | March 16, 2026, 06:14 PT |
| Line 2 | SPK-L2 | Black mass receipt, leaching and filtration | March 16, 2026, 06:41 PT |
| Line 3 | SPK-L3 | Impurity removal and purification | March 16, 2026, 09:02 PT |
| Line 4 | SPK-L4 | Solvent extraction (nickel and cobalt circuit) | March 16, 2026, 11:27 PT |
| Line 5 | SPK-L5 | Precipitation and crystallization (lithium circuit) | March 16, 2026, 14:55 PT |
| Line 6 | SPK-L6 | Product drying, packaging and dispatch | March 16, 2026, 16:10 PT |

**1.4 Cutover.** The cutover from Licensee's legacy spreadsheets and database to the Software was completed during the planned shutdown window from 22:00 PT on March 15, 2026 to 05:30 PT on March 16, 2026, in accordance with the cutover runbook approved by the Parties' project managers on March 9, 2026. From 05:30 PT on March 16, 2026, the Software has been the system of record for Chain-of-Custody Records at the Deployment Site.

## 2. Acceptance Testing

**2.1 Test Period.** Licensee conducted acceptance testing of the Software under Section 4.3 of the License Agreement between February 23, 2026 and March 13, 2026. Testing was performed in the non-production environment provided under Section 11.2 of the Order Form, followed by a production dry run on the Licensed Lines on March 12 and March 13, 2026.

**2.2 Test Scripts.** Testing was carried out using the test scripts Licensor prepared under Section 8.1(e) of the Order Form for each functional requirement in Section 9.1 of the Order Form. Licensee's project manager approved those scripts on February 20, 2026.

**2.3 Results.** The results of acceptance testing are summarized below:

| Functional Requirement (Order Form Section 9.1) | Scripts Executed | Passed | Passed with Observation | Result |
|---|---|---|---|---|
| (a) Receipt and Identification | 14 | 14 | 0 | Accepted |
| (b) Custody Tracking | 22 | 21 | 1 | Accepted |
| (c) Mass Balance | 11 | 10 | 1 | Accepted |
| (d) Sampling and Assay | 12 | 12 | 0 | Accepted |
| (e) Process Control | 18 | 18 | 0 | Accepted |
| (f) Yield Reporting | 9 | 8 | 1 | Accepted |
| (g) Audit Trail | 8 | 8 | 0 | Accepted |
| (h) Local Operation | 6 | 6 | 0 | Accepted |
| (i) User Access | 7 | 7 | 0 | Accepted |

**2.4 Acceptance Sign-Off.** Licensee's project manager signed the acceptance certificate on March 13, 2026, confirming that the Software operates materially in accordance with the Documentation and the functional requirements in Section 9.1 of the Order Form. A copy of the signed acceptance certificate is held by each Party's project manager and is incorporated in the project file maintained under the implementation plan.

**2.5 Performance Testing.** During the production dry run, the Software recorded scale and DCS events within the time stated in Section 9.2 of the Order Form. Standard reports for a one-month report period generated in an average of eleven (11) seconds and a maximum of nineteen (19) seconds, within the thirty (30) second target in that Section.

**2.6 Regulatory Reports.** Licensee tested generation of each regulatory and compliance report listed in Section 10.1 of the Order Form using test data loaded in the non-production environment. Each report was generated in the required format. Licensee's environmental compliance team reviewed the universal waste and hazardous waste tracking records against the current Nevada Division of Environmental Protection formats and raised no exception.

## 3. Open Items

**3.1 Observations.** The three observations recorded during acceptance testing were classified by the Parties as Severity 3 or Severity 4 issues under Section A.2 of Exhibit A to the License Agreement. None of them prevented acceptance. They are listed below with the agreed target dates for correction:

| No. | Requirement | Description | Severity | Target Correction Date |
|---|---|---|---|---|
| OBS-01 | Order Form Section 9.1(b) | Genealogy view truncates the display of inbound lot identifiers where a refined lot derives from more than forty (40) inbound lots; full genealogy is available through the export function | Severity 3 | Next maintenance release, expected April 10, 2026 |
| OBS-02 | Order Form Section 9.1(c) | Mass balance exception alert email omits the Licensed Line designation in the subject line | Severity 4 | Next maintenance release, expected April 10, 2026 |
| OBS-03 | Order Form Section 9.1(f) | Period yield report for manganese rounds to one decimal place rather than the two decimal places specified in the configuration workbook | Severity 3 | Next maintenance release, expected April 10, 2026 |

**3.2 Tracking.** Licensor has logged each observation as a support ticket in the customer portal. Licensor shall report on their status in the monthly report under Section A.7 of Exhibit A to the License Agreement until each is closed.

**3.3 Verification.** Licensee may verify the correction of each observation in the non-production environment before the maintenance release is deployed to production. Licensor shall schedule the production deployment in consultation with Licensee's project manager so that it does not fall within a scheduled production campaign notified to Licensor in advance, consistent with Section A.8 of Exhibit A to the License Agreement.

## 4. Hypercare Support

**4.1 On-Site Hypercare.** Under Section 8.1(g) of the Order Form, Licensor's on-site engineer will provide hypercare support at the Deployment Site for the first ten (10) business days after the Go-Live Date, being Monday, March 16, 2026 through Friday, March 27, 2026. The on-site engineer is Priya Ramaswamy, Senior Implementation Engineer. She will be available at the Deployment Site from 06:00 PT to 18:00 PT on each of those business days.

**4.2 Remote Hypercare.** Remote hypercare support will follow for a further twenty (20) business days, being Monday, March 30, 2026 through Friday, April 24, 2026. During remote hypercare, Ms. Ramaswamy and a second implementation engineer will be available by telephone, video conference and the customer portal from 06:00 PT to 18:00 PT on business days.

**4.3 Daily Stand-Up.** During on-site hypercare, the Parties' project managers or their delegates will hold a daily stand-up meeting at 07:00 PT in the plant systems office at the Deployment Site. During remote hypercare, the stand-up will be held by video conference on Monday, Wednesday and Friday of each week.

**4.4 Hypercare Log.** Licensor shall maintain a hypercare log recording each question, issue and request raised during hypercare, its classification and its resolution. Licensor shall circulate the log to Licensee's project manager at the end of each business day during on-site hypercare and at the end of each week during remote hypercare.

**4.5 Site Attendance.** Ms. Ramaswamy completed Licensee's site induction on February 18, 2026, as required by Section 2.3 of the Order Form. She will be escorted while in the black mass refining hall and the assay laboratory and will comply with Licensee's site rules under Section 4.7 of the License Agreement.

**4.6 Transition to Support Services.** At the end of remote hypercare, any open hypercare log item will be transferred to Licensor's support desk as a support ticket and handled under Section 4.4 of and Exhibit A to the License Agreement. The Support Services under those provisions apply in full from the Go-Live Date and run alongside hypercare.

## 5. Data Migration

**5.1 Completion.** Licensor completed migration of Licensee's chain-of-custody and batch records for the twenty-four (24) months preceding the Effective Date under Section 8.1(d) of the Order Form. The migration was performed in accordance with the data mapping approved by Licensee's project manager on February 11, 2026.

**5.2 Reconciliation.** The Parties reconciled the migrated records against the legacy sources on the basis set out in the data mapping. The results are as follows:

| Record Type | Legacy Records | Migrated Records | Reconciled |
|---|---|---|---|
| Inbound consignment and lot records | 18,412 | 18,412 | Yes |
| Custody transfer and storage movement records | 96,730 | 96,730 | Yes |
| Batch and processing stage records | 41,215 | 41,215 | Yes |
| Assay result records | 63,908 | 63,908 | Yes |
| Shipment and dispatch records | 7,684 | 7,684 | Yes |
| Certificates of recycling and destruction | 2,951 | 2,951 | Yes |

**5.3 Legacy Records.** Migrated records are identified in the Software with the source flag "LEGACY-MIG" and the date of migration. Licensee will retain its legacy spreadsheets and database in read-only form under its own records retention policy. Licensor has no responsibility for the legacy sources after migration.

**5.4 Audit Trail.** The migration of each record was written to the audit trail described in Section 6.7 of the License Agreement under the migration service account approved by Licensee. Any later change to a migrated record will be recorded in the audit trail in the ordinary way.

## 6. Integrations

**6.1 Status.** Licensor has built, tested and deployed each interface described in Section 8.2 of the Order Form. Each interface was in production use on the Go-Live Date:

| System | Interface | Tested | In Production from |
|---|---|---|---|
| Scales | Real-time weight capture via serial-to-Ethernet gateway | Yes | March 16, 2026 |
| Laboratory information management system (LIMS) | Bidirectional exchange of sample registration and assay results | Yes | March 16, 2026 |
| Distributed control system (DCS) | OPC UA connection for process data and setpoint management | Yes | March 16, 2026 |
| Enterprise resource planning (ERP) system | Batch, inventory and shipment data exchange through REST API | Yes | March 16, 2026 |

**6.2 DCS Setpoint Approvals.** The role-based approval workflow for setpoint changes under Section 9.1(e) of the Order Form has been configured with the approver roles set out in Licensee's configuration workbook. Licensee's process engineering manager confirmed on March 13, 2026 that the approver matrix is correct. Any change to the approver matrix will be made by Licensee's system administrator in accordance with the Documentation.

**6.3 Interface Monitoring.** Licensor has enabled interface health monitoring in the Software for each interface listed in Section 6.1. Interface failure alerts will be sent to Licensee's authorized support contacts and to Licensor's support desk. An interface failure that prevents chain-of-custody capture on a Licensed Line will be handled as a Severity 1 issue under Section A.2 of Exhibit A to the License Agreement.

**6.4 Licensee Systems.** As recorded in Section 8.5 of the Order Form, the hardware, network infrastructure, third-party software licenses for Licensee's own systems, and Licensee's DCS control logic remain Licensee's responsibility.

## 7. Training

**7.1 Sessions Delivered.** Licensor delivered the four (4) on-site training sessions provided for in Section 8.4 of the Order Form at the Deployment Site:

| Session | Date | Topic | Attendees |
|---|---|---|---|
| 1 | February 25, 2026 | Operator use | 12 |
| 2 | February 26, 2026 | Laboratory use | 9 |
| 3 | March 3, 2026 | Supervisor and reporting functions | 11 |
| 4 | March 4, 2026 | System administration | 6 |

**7.2 Online Training Library.** All Users have access to Licensor's online training library for the Term, under Section 8.4 of the Order Form. Licensor has enabled single sign-on access to the library through Licensee's identity provider.

**7.3 Additional Training.** Any additional on-site training session requested by Licensee will be charged at the rate in Section 6.1 of the Order Form. Licensee's project manager has indicated that Licensee may request one additional operator session in the second quarter of 2026 for operators joining after go-live. Licensor will propose dates on request.

## 8. Support Arrangements

**8.1 Emergency Telephone Line.** Licensor notified Licensee of the emergency telephone line for Severity 1 issues on March 10, 2026, before the Go-Live Date, as required by Section 12.3 of the Order Form. The line is staffed twenty-four hours a day, seven days a week.

**8.2 Authorized Support Contacts.** Licensee has designated the following authorized support contacts under Section 11.5 of the Order Form:

| Name | Role |
|---|---|
| Marisa Lenhart | Plant Systems Manager |
| Tomas Ibarra | Process Control Engineer |
| Gwen Holloway | Laboratory Systems Lead |
| Rafael Duquesne | Shift Supervisor, Refining Hall |
| Anika Sorensen | Shift Supervisor, Receiving and Dispatch |
| Curtis Yamada | IT Infrastructure Lead |

Licensee may designate further authorized support contacts up to the number permitted by Section 11.5 of the Order Form by written notice to Licensor's support desk.

**8.3 Monthly Reporting.** The first monthly report under Section A.7 of Exhibit A to the License Agreement will cover the period from the Go-Live Date to March 31, 2026 and will be delivered within ten (10) business days after the end of March 2026.

**8.4 Scheduled Maintenance.** Licensor confirms that no scheduled maintenance of the Hosted Environment will be performed during on-site hypercare. Scheduled maintenance after that period will be performed only in the maintenance window and on the notice set out in Section A.5 of Exhibit A to the License Agreement.

**8.5 Production Campaign Calendar.** Licensee's project manager has provided Licensor with Licensee's production campaign calendar for the second quarter of 2026. Licensor will take that calendar into account when proposing dates for maintenance releases and Updates under Section A.8 of Exhibit A to the License Agreement.

## 9. Invoicing

**9.1 Go-Live Milestone.** Under Section 7.1 of the Order Form, the third installment of the Implementation Fee, being thirty percent (30%) or $102,000, is invoiceable on the Go-Live Date. Licensor will issue that invoice on or after the date of this letter. The invoice will reference the Order Form number and the License Agreement and will be submitted under Section 7.4 of the Order Form.

**9.2 Earlier Milestones.** The Parties confirm that the first two installments of the Implementation Fee were invoiced on the following milestones:

| Milestone | Date Achieved | Amount (USD) |
|---|---|---|
| Approval of the implementation plan under Section 4.2 of the License Agreement | February 13, 2026 | $102,000 |
| Completion of installation and integrations at the Deployment Site | March 6, 2026 | $136,000 |

**9.3 Line Subscription Fees.** Line Subscription Fees continue to be invoiced under Section 7.2 of the Order Form. The Go-Live Date does not change the invoicing schedule for Line Subscription Fees. The next quarterly invoice will be issued on April 1, 2026.

**9.4 Expenses.** Licensor's travel and out-of-pocket expenses for on-site hypercare will be invoiced under Section 5.7 of the License Agreement. Ms. Ramaswamy's travel and accommodation for the on-site hypercare period were approved in advance by Licensee's project manager on March 2, 2026, in accordance with Licensee's travel and expense policy.

**9.5 Payment.** Payment terms are as set out in Sections 5.3 to 5.5 of the License Agreement.

## 10. Project Deliverables

**10.1 Deliverables Provided.** Licensor has delivered the following to Licensee's project manager:

(a) the as-built configuration workbook for each Licensed Line, covering material master data, process stages, sampling points, assay methods, custody transfer points and user roles under Section 8.1(b) of the Order Form;

(b) the interface specifications and as-built interface documentation for each interface listed in Section 6.1 of this letter;

(c) the data mapping and migration reconciliation report described in Section 5 of this letter;

(d) the executed acceptance test scripts and acceptance certificate described in Section 2 of this letter;

(e) the cutover runbook and cutover completion report; and

(f) the system administration guide for Licensee's configuration of the Software.

**10.2 Updates to Deliverables.** Licensor will update the as-built configuration workbook to reflect any configuration change made during hypercare and will deliver the updated workbook to Licensee's project manager within five (5) business days after the end of remote hypercare.

**10.3 Confidentiality.** The deliverables listed in Section 10.1 that embody Licensee's Confidential Information or process know-how, including the configuration workbook, are subject to Section 7.3 and Section 8 of the License Agreement.

## 11. Project Close-Out

**11.1 Close-Out Meeting.** The Parties' project managers will hold a project close-out meeting at the Deployment Site or by video conference in the week beginning April 27, 2026, after the end of remote hypercare. The agenda will include the status of the observations listed in Section 3.1, the hypercare log, the updated configuration workbook and lessons learned.

**11.2 Close-Out Report.** Licensor will circulate a written close-out report within five (5) business days after the close-out meeting.

## 12. General

**12.1 Agreement Documents.** This letter is given under Section 4.3 of the License Agreement. It is entered into by the Parties with respect to the Software and forms part of the Agreement as defined in Section 1.1 of the License Agreement.

**12.2 Notices.** This letter is delivered in accordance with Section 15.1 of the License Agreement.

**12.3 Confidentiality.** This letter refers to the terms of the Agreement. Those terms are Confidential Information of both Parties under Section 8.1 of the License Agreement, and this letter should be treated accordingly.

**12.4 Governing Law.** This letter is governed by the laws of the State of New York, in accordance with Section 14.1 of the License Agreement.

**12.5 Counterparts.** This letter may be countersigned in counterparts and by electronic signature in accordance with Section 15.14 of the License Agreement.

**12.6 Countersignature.** Please confirm Seibourt's agreement with the matters set out in this letter, including the Go-Live Date in Section 1.1, by countersigning below and returning a copy to the undersigned and to Daniel Okafor at d.okafor@vapoussystems.com.

We thank Seibourt and its project team for their work in bringing the Software into production at the Sparks facility, and we look forward to continuing to support Seibourt's operations.

Yours sincerely,

**VAPOUS SYSTEMS, LLC**

By: ______________________________
Name:
Title:

cc: Daniel Okafor, Director, Customer Implementations, Vapous Systems, LLC
Marisa Lenhart, Plant Systems Manager, Seibourt Battery Recovery, Inc.

---

**ACKNOWLEDGED AND AGREED:**

Seibourt Battery Recovery, Inc. confirms its agreement with the matters set out in this letter, including that the Go-Live Date is March 16, 2026.

**SEIBOURT BATTERY RECOVERY, INC.**

By: ______________________________
Name:
Title:
Date: