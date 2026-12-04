# CELLTRACE GO-LIVE ACCEPTANCE CERTIFICATE

**Production Environment Acceptance: Columbus Recovery Center and Gary Pre-Processing Facility**

**Certificate No.:** LBR-CT-ACC-PROD-01

**Date of Certificate:** 23 September 2024

**Issued by:** Lareith Battery Recovery, Inc., a Delaware corporation ("**Licensee**")

**Issued to:** Foumaiv Process Software, LLC, a Delaware limited liability company ("**Licensor**")

**Issued under:** Section 4.4 of the Software License Agreement dated as of 1 January 2024 between Licensor and Licensee (the "**Agreement**")

---

## 1. PURPOSE AND INTERPRETATION

**1.1 Purpose.** Licensee issues this certificate as the Acceptance Certificate for the Production Environment of the Licensed Software at each Facility listed in Part 3 of Schedule A to the Agreement. It records that the acceptance tests for each Production Environment were conducted, summarizes their results, identifies the components and quantities accepted, and confirms the Go-Live Date.

**1.2 Defined Terms.** Capitalized terms used but not defined in this certificate have the meanings given in the Agreement. In this certificate:

"**Acceptance Criteria**" means the acceptance criteria for Production Environment Acceptance set out in the Implementation Plan forming Part 4 of Schedule A, as updated by the Parties' Project Managers in accordance with Section 4.2 of the Agreement.

"**Observation**" means a deviation from the Specifications, the Documentation or the Acceptance Criteria identified during acceptance testing that the Parties' Project Managers have agreed is not a failure in any material respect, as listed in Section 6.

"**Readiness Notice**" means Licensor's notice under Section 4.4 of the Agreement that the Licensed Software is ready for acceptance testing at a Facility.

"**Test Period**" means, for each Facility, the period during which Licensee conducted acceptance testing following the Readiness Notice for that Facility, as stated in Section 3.

**1.3 References.** References in this certificate to Sections and Schedules are to sections of and schedules to the Agreement unless stated otherwise. References to numbered paragraphs of this certificate are to "Sections of this certificate."

## 2. SCOPE OF ACCEPTANCE

**2.1 Facilities.** This certificate covers the Production Environment at each of the following Facilities, being all of the Facilities listed in Part 3 of Schedule A as at the date of this certificate:

(a) Columbus Recovery Center, 8850 Industrial Parkway, Columbus, Ohio 43219 (the "**Columbus Facility**"); and

(b) Gary Pre-Processing Facility, 4100 Industrial Highway, Gary, Indiana 46406 (the "**Gary Facility**").

**2.2 Components Accepted.** The following components of the Licensed Software, as described in Part 1 of Schedule A, were installed, configured and tested in the Production Environment at the Facilities indicated:

| Module | Deployment | Columbus Facility | Gary Facility |
|---|---|---|---|
| CellTrace Plant Control | On-premises | Accepted | Accepted |
| CellTrace Custody Ledger | Cloud-hosted, with on-premises cache | Accepted | Accepted |
| CellTrace HazMat Manifest | Cloud-hosted | Accepted | Accepted |
| CellTrace Edge Gateway | On-premises (Licensee-supplied hardware) | Accepted | Accepted |
| CellTrace Analytics | Cloud-hosted | Accepted | Accepted |

**2.3 Release Accepted.** The release of the Licensed Software tested and accepted under this certificate is the release identified in Licensor's release notes delivered with the Readiness Notices, together with the maintenance releases installed during the Test Periods and listed in Annex A. Later Updates and Upgrades are provided as part of the Support Services under Section 5.1(c) and are not subject to acceptance testing under Section 4.4.

**2.4 Configured Quantities.** At the date of this certificate, the Production Environments are configured with the following quantities, each within the licensed quantities stated in Part 1 of Schedule A:

| Item | Columbus Facility | Gary Facility | Total configured | Licensed maximum (Schedule A, Part 1) |
|---|---|---|---|---|
| Named Authorized Users | 82 | 36 | 118 | 150 |
| Concurrent Authorized User sessions (peak observed during Test Period) | 31 | 14 | 45 | 60 |
| CellTrace Edge Gateway instances | 24 | 12 | 36 | 40 |

The configured quantities are recorded for reference only. They do not change the licensed quantities or the Fees, which remain as stated in Schedule A and as may be adjusted under Section 2.3 of the Agreement.

**2.5 Integrations.** The Production Environments include the integrations with Licensee's plant controllers, scales and sensors described in the configuration and integration phase of the Implementation Plan, comprising, at the Columbus Facility, the discharge, dismantling, shredding and separation line controllers, the intake and outbound truck scales and the twelve bench scales on the dismantling floor, and, at the Gary Facility, the discharge and pre-processing line controllers, the intake truck scale and the six bench scales in the sorting area.

## 3. ACCEPTANCE TESTING

**3.1 Readiness Notices.** Licensor delivered a Readiness Notice for the Production Environment at each Facility as follows:

| Facility | Date of Readiness Notice | Test Period |
|---|---|---|
| Columbus Facility | 19 August 2024 | 20 August 2024 to 16 September 2024 |
| Gary Facility | 26 August 2024 | 27 August 2024 to 18 September 2024 |

Each Test Period fell within the twenty (20) Business Days allowed by Section 4.4 of the Agreement.

**3.2 Preceding Phases.** Before delivery of the Readiness Notices, the Parties completed the following phases of the Implementation Plan in accordance with Part 4 of Schedule A: discovery and design; configuration and integration with plant controllers and scales; data migration of legacy intake and manifest records; test environment Acceptance; operator and administrator training; and parallel run. The parallel run at each Facility was completed before the start of the Test Period for that Facility. Live operations processed during the parallel run do not count toward deemed Acceptance under Section 4.6 of the Agreement.

**3.3 Conduct of Testing.** Licensee conducted the acceptance tests at each Facility in accordance with the Acceptance Criteria, with Licensor personnel in attendance as described in Annex B. The tests were run on the Production Environment using live intake, processing and outbound shipment activity during normal operating shifts. Scripted test cases were also run for functions that did not arise in the ordinary course during the Test Period, including recall-battery intake, damaged-battery segregation and controller fail-over. All Licensor personnel attending the Facilities received Licensee's site safety induction, including in lithium-ion battery handling, storage and fire-suppression procedures, in accordance with Section 4.3(d) of the Agreement.

**3.4 Results by Test Area.** The results of the acceptance tests were as follows. Detailed test scripts, evidence logs and sign-off sheets are held by each Party's Project Manager.

| Ref. | Test Area | Summary of Acceptance Criteria | Columbus Facility | Gary Facility |
|---|---|---|---|---|
| T1 | Plant Control: line sequencing | Start, stop, interlock and emergency-stop sequences for each integrated line execute as specified; operator HMI reflects controller state within the specified refresh interval | Passed | Passed |
| T2 | Plant Control: alarm management | Alarm generation, acknowledgment, shelving and escalation operate as specified; alarm history is retained and retrievable | Passed | Passed (Observation O-4) |
| T3 | Custody Ledger: intake | Each inbound lot is created with source, chemistry classification, weight and state-of-charge, and is linked to the inbound shipping record | Passed | Passed |
| T4 | Custody Ledger: lot tracking and weight reconciliation | Lot genealogy is maintained through discharge, dismantling, shredding and separation; mass-balance reconciliation is within the tolerance stated in the Acceptance Criteria | Passed | Passed |
| T5 | Custody Ledger: certificate-of-recycling generation | Certificates of recycling are generated from completed lots, with correct customer, lot and weight data | Passed (Observation O-1) | Passed |
| T6 | Custody Ledger: local operation | On-premises cache supports intake recording and lot tracking during simulated loss of connectivity to the Hosted Environment, and synchronizes on restoration without loss or duplication | Passed | Passed |
| T7 | HazMat Manifest: shipping papers and manifests | Hazardous-materials shipping papers and hazardous-waste manifests are prepared, tracked and retained with correct proper shipping names, classes and quantities | Passed | Passed |
| T8 | HazMat Manifest: damaged, defective and recalled batteries | Handling records for damaged, defective and recalled batteries are created, segregated and linked to the relevant lots and shipments | Passed | Passed |
| T9 | Edge Gateway: data acquisition | Each Edge Gateway instance acquires and transmits controller, scale and sensor data at the specified intervals; buffered data is forwarded on restoration of connectivity | Passed | Passed (Observation O-5) |
| T10 | Analytics: dashboards and reports | Throughput, yield and regulatory reports reproduce source data accurately; scheduled reports run as configured | Passed (Observation O-2) | Passed |
| T11 | User administration and access control | Role-based access operates as configured; multi-factor authentication is enforced for administrative and remote access | Passed | Passed |
| T12 | Data protection | Encryption in transit and at rest is enabled as described in Section 8.2(b) of the Agreement; access logging is active | Passed | Passed |
| T13 | Performance | Screen response and transaction processing times meet the performance targets in the Specifications at the peak concurrent session counts observed | Passed (Observation O-3) | Passed |
| T14 | Backup and restoration | A restoration of a Production Environment dataset from backup to a non-production environment is completed and verified | Passed | Passed |

**3.5 Overall Result.** The Licensed Software passed the acceptance tests for the Production Environment at each Facility in all material respects on its first submission. No failure in any material respect was identified, and no resubmission under Section 4.4 of the Agreement was required.

## 4. DATA MIGRATION

**4.1 Migrated Records.** As part of the data migration phase of the Implementation Plan, Licensor migrated legacy intake and manifest records from Licensee's prior systems into the CellTrace Custody Ledger and CellTrace HazMat Manifest modules. The migrated records comprise:

(a) intake and lot records for the period from 1 January 2021 to the cutover date at each Facility;

(b) hazardous-materials shipping papers and hazardous-waste manifests for the same period, together with associated scanned documents; and

(c) customer and supplier master records current at the cutover date.

**4.2 Reconciliation.** Licensee's Project Manager verified the migration by:

(a) comparing record counts by year and record type between the source systems and the Licensed Software;

(b) comparing control totals of inbound and outbound weights by month;

(c) inspecting a sample of not less than two hundred (200) migrated manifest records per Facility against the source records and scanned documents; and

(d) confirming that each migrated record carries a migration flag and retains its original creation date and identifier.

All record counts and control totals reconciled. No sample record contained a material discrepancy.

**4.3 Source Systems.** Licensee will retain read-only access to its prior systems in accordance with its own records retention policies. The Licensee Data migrated into the Licensed Software is Licensee Data for all purposes of the Agreement, including Sections 2.6, 8 and 14.3.

## 5. CERTIFICATION OF ACCEPTANCE AND GO-LIVE DATE

**5.1 Certification.** Licensee certifies that the Licensed Software has passed the acceptance tests for the Production Environment at each of the Columbus Facility and the Gary Facility in all material respects, in accordance with the Acceptance Criteria. Licensee accordingly issues this certificate as its Acceptance Certificate for those Production Environments under Section 4.4 of the Agreement.

**5.2 Date of Acceptance.** Acceptance of the Production Environment at each Facility occurs on the date of this certificate, 23 September 2024.

**5.3 Go-Live Date.** The Go-Live Date, being the date on which Licensee issues an Acceptance Certificate for the Production Environment in accordance with Section 4.4 of the Agreement, is 23 September 2024 for each of the Columbus Facility and the Gary Facility.

**5.4 Observations.** Acceptance is given with the Observations listed in Section 6, none of which is a failure in any material respect. The Observations are to be addressed as described in Section 6.

## 6. OBSERVATIONS

**6.1 Observations Recorded.** The Parties' Project Managers agreed the following Observations during the Test Periods:

| Ref. | Facility | Test Area | Description | Agreed Treatment |
|---|---|---|---|---|
| O-1 | Columbus | T5 | Certificate-of-recycling template prints the customer's billing address rather than the generator site address for customers with more than one site. Data is correct in the underlying record. | Licensor to correct template in the next scheduled Update. Interim: Licensee to select site address manually. |
| O-2 | Columbus | T10 | Monthly yield report rounds black-mass output to the nearest kilogram instead of one decimal place as stated in the report specification. | Licensor to correct report definition in the next scheduled Update. |
| O-3 | Columbus | T13 | Lot genealogy screen exceeded the target response time on four of two hundred and ten (210) measured loads, each during the overnight batch window. All other loads met the target. | Licensor to investigate and report findings at the first post-go-live service review. |
| O-4 | Gary | T2 | Alarm shelving reason codes list includes two Columbus-specific codes. | Licensor to remove codes by configuration change within ten (10) Business Days. |
| O-5 | Gary | T9 | One Edge Gateway instance on the sorting-area bench scales showed intermittent timestamp drift of up to three seconds, corrected at each synchronization. No data loss. | Licensor to supply firmware configuration update; Licensee to schedule installation in accordance with Section 5.3 of the Agreement. |

**6.2 Handling.** Each Observation has been logged in Licensor's support portal as a Support Request and will be handled as part of the Support Services in accordance with Section 5 of the Agreement and the Service Level Schedule. Licensor's Project Manager will report on the status of each Observation until it is closed. An Observation that is not corrected as agreed above remains an Error for the purposes of the Agreement.

## 7. IMPLEMENTATION FEES

**7.1 Milestone.** Under Part 2 of Schedule A, thirty percent (30%) of the Implementation Fees is payable upon the Go-Live Date for the last Facility listed in Part 3 of Schedule A. The Gary Facility is the last Facility listed in Part 3, and its Go-Live Date is stated in Section 5.3 of this certificate.

**7.2 Invoice.** Licensor may invoice the final Implementation Fees milestone of Forty-Five Thousand U.S. Dollars (US$45,000), being thirty percent (30%) of the total Implementation Fees of One Hundred Fifty Thousand U.S. Dollars (US$150,000), on or after the date of this certificate. The invoice is payable in accordance with Section 6.4 of the Agreement and is subject to Sections 6.5 and 6.9 of the Agreement.

**7.3 Prior Milestones.** Licensee confirms that the Implementation Fees milestones under paragraphs 2(a) and 2(b) of Part 2 of Schedule A have been invoiced by Licensor in accordance with Section 6.2(b) of the Agreement.

**7.4 Expenses.** Travel and out-of-pocket expenses incurred by Licensor in connection with on-site attendance during the Test Periods are reimbursable only in accordance with Section 6.8 of the Agreement.

## 8. TRANSITION TO SUPPORT SERVICES

**8.1 Handover.** With effect from the date of this certificate, responsibility for the Production Environments passes from Licensor's implementation team to Licensor's support organization. Licensee will submit all new requests concerning the Production Environments through the support channels described in the Service Level Schedule.

**8.2 Hypercare.** For thirty (30) days after the date of this certificate, Licensor's implementation lead and the Controls Engineer named in Annex B will remain available to Licensor's support organization to assist with any Support Request concerning the configuration or integrations delivered under the Implementation Services. This arrangement is provided within the Implementation Services and the Support Services, at no additional charge to Licensee.

**8.3 Service Levels.** The Service Levels apply to each Production Environment from its Go-Live Date in accordance with the Service Level Schedule.

**8.4 Operating Contacts.** The Parties' operating contacts from the date of this certificate are:

| Role | Licensee | Licensor |
|---|---|---|
| Project Manager | Renata Szabo, Director of Plant Systems | Priya N. Castellanos, Implementation Program Manager |
| Columbus Facility operations contact | Columbus Facility Operations Manager | Assigned Customer Success Manager |
| Gary Facility operations contact | Gary Facility Operations Manager | Assigned Customer Success Manager |
| Escalation | Vice President of Operations | Director of Customer Support |

Each Party may replace its contacts by written notice to the other Party's Project Manager in accordance with Section 4.2 of the Agreement.

## 9. DELIVERABLES AND DOCUMENTATION

**9.1 Items Delivered.** Licensee confirms receipt of the following from Licensor:

(a) the Documentation for the release identified in Section 2.3 of this certificate, including administrator guides, user manuals and the list of Third-Party Components required by Section 2.4 of the Agreement;

(b) as-built configuration records for each Production Environment, including controller tag maps, scale interface settings and Edge Gateway instance registers;

(c) the network segmentation design for the Edge Gateway instances at each Facility, consistent with Section 8.2(c) of the Agreement;

(d) the data migration reconciliation report described in Section 4.2 of this certificate;

(e) training attendance records and training materials for operators and administrators; and

(f) the completed acceptance test scripts, evidence logs and sign-off sheets for each Facility.

**9.2 Status of Deliverables.** Items (b), (d) and (f) in Section 9.1 of this certificate were prepared specifically for Licensee and are Licensee's Confidential Information to the extent they contain Licensee Data or information about the Facilities. The Documentation and any Licensor tools, code or know-how embodied in the deliverables remain subject to Sections 2.5 and 2.7 of the Agreement.

## 10. EFFECT OF THIS CERTIFICATE

**10.1 Scope of Certificate.** This certificate is issued under and for the purposes of Section 4.4 of the Agreement. It records Acceptance of the Production Environments and the Go-Live Date and does not amend, supplement or waive any provision of the Agreement. Any amendment to the Agreement may be made only in accordance with Section 17.6 of the Agreement.

**10.2 Continuing Obligations.** Acceptance does not relieve Licensor of its warranties under Sections 9.2, 9.3 and 9.4 of the Agreement, its Support Services obligations under Section 5 of the Agreement, or its obligations under the Service Level Schedule, each of which continues in accordance with its terms. Acceptance does not relieve Licensee of its obligations under the Agreement, including its payment obligations under Section 6.

**10.3 Confidentiality.** This certificate and its Annexes are Confidential Information of each Party to the extent provided in Section 7 of the Agreement.

## 11. EXECUTION

**11.1 Counterparts.** This certificate may be signed in counterparts and by electronic signature in accordance with Section 17.13 of the Agreement.

**11.2 Acknowledgment.** Licensor's signature below acknowledges receipt of this certificate and confirms the accuracy of the records of testing, Observations and deliverables set out in it.

---

**ISSUED BY LICENSEE:**

**LAREITH BATTERY RECOVERY, INC.**

By: ______________________________
Name: Miriam K. Halvorsen
Title: Chief Executive Officer
Date: 23 September 2024

By: ______________________________
Name: Renata Szabo
Title: Director of Plant Systems (Licensee Project Manager)
Date: 23 September 2024

**RECEIPT ACKNOWLEDGED BY LICENSOR:**

**FOUMAIV PROCESS SOFTWARE, LLC**

By: ______________________________
Name: Priya N. Castellanos
Title: Implementation Program Manager (Licensor Project Manager)
Date: ______________________________

---

## ANNEX A — RELEASE AND MAINTENANCE RECORD

**A.1 Release Identification.** The release accepted under this certificate is the release of each module identified in Licensor's release notes delivered with the Readiness Notices dated 19 August 2024 (Columbus Facility) and 26 August 2024 (Gary Facility). The same release was deployed to both Facilities.

**A.2 Maintenance Releases Installed During the Test Periods.**

| No. | Date Installed | Modules Affected | Purpose | Installation Window |
|---|---|---|---|---|
| 1 | 25 August 2024 | CellTrace Custody Ledger, CellTrace Analytics | Correction of a date-filter defect identified during the parallel run; performance tuning of lot genealogy queries | Hosted Environment scheduled maintenance window |
| 2 | 8 September 2024 | CellTrace HazMat Manifest | Update to hazardous-materials table reference data | Hosted Environment scheduled maintenance window |
| 3 | 10 September 2024 | CellTrace Edge Gateway (Gary Facility only) | Firmware configuration to support the sorting-area bench scale protocol | Coordinated with the Gary Facility operations schedule under Section 5.3 of the Agreement |

**A.3 Regression Testing.** Licensee re-ran the test cases affected by each maintenance release listed in paragraph A.2 after its installation. All affected test cases passed, and the results are reflected in Section 3.4 of this certificate.

**A.4 Hosted Environment.** The cloud-hosted modules are operated from the Licensor data centers located in the United States identified in the Documentation, in accordance with Section 8.6 of the Agreement. Backups are held in a geographically separate location in accordance with Section 8.7 of the Agreement. The restoration test recorded at T14 in Section 3.4 of this certificate was performed from that backup location.

## ANNEX B — ATTENDANCE AND SIGN-OFF RECORD

**B.1 Licensee Test Team.**

| Name / Role | Facility | Responsibility |
|---|---|---|
| Renata Szabo, Director of Plant Systems | Both | Test lead and Licensee Project Manager |
| Columbus Facility Operations Manager | Columbus | Line operation tests (T1, T2, T13) |
| Gary Facility Operations Manager | Gary | Line operation tests (T1, T2) |
| Compliance and Transportation Manager | Both | Manifest and shipping tests (T7, T8) |
| Materials Accounting Lead | Both | Custody, reconciliation and reporting tests (T3, T4, T5, T10); data migration verification |
| IT Infrastructure Lead | Both | Access control, data protection, connectivity and backup tests (T6, T9, T11, T12, T14) |
| Site Safety Coordinators | Each Facility | Site inductions and safety supervision during scripted tests |

**B.2 Licensor Attendees.**

| Name / Role | Facility | Responsibility |
|---|---|---|
| Priya N. Castellanos, Implementation Program Manager | Both | Licensor Project Manager; coordination of corrections and maintenance releases |
| Solution Architect (as identified in the Implementation Plan) | Both | Configuration and integration support |
| Controls Engineer (as identified in the Implementation Plan) | Both, on site | Controller and Edge Gateway support during line tests |
| Implementation Consultant (as identified in the Implementation Plan) | Both, remote | Custody Ledger, HazMat Manifest and Analytics support |

**B.3 Sign-Off Sheets.** A sign-off sheet was completed for each test area at each Facility on the date its testing concluded. Each sheet was signed by the Licensee team member responsible for that test area and countersigned by the Licensor attendee present. The final sign-off sheets were signed on 16 September 2024 for the Columbus Facility and on 18 September 2024 for the Gary Facility.

**B.4 Closing Meeting.** The Parties' Project Managers held a closing meeting by video conference on 20 September 2024. At that meeting they reviewed the results recorded in Section 3.4 of this certificate, agreed the Observations and their treatment in Section 6, and confirmed the deliverables listed in Section 9.1. Licensee's Project Manager then recommended issue of this certificate to Licensee's Chief Executive Officer.