**ZOVATH VETERINARY DIAGNOSTICS, INC.**
1200 Harmon Parkway, Suite 500
Columbus, Ohio 43215

November 20, 2026

**BY E-MAIL AND OVERNIGHT COURIER**

Kogein Systems, LLC
4410 Bee Cave Road, Suite 300
Austin, Texas 78746
Attention: General Counsel
E-mail: legal@kogeinsystems.com

With a copy by e-mail to:
Ms. Priya Venkataraman, Project Manager, Kogein Systems, LLC

**Re: Rejection Notice: Go-Live Deliverables under Statement of Work No. 1 (Implementation Services) to the Software License and Subscription Agreement dated as of March 2, 2026**

Dear Counsel:

## 1. Rejection of the Go-Live Deliverables

1.1 We refer to the Software License and Subscription Agreement between Kogein Systems, LLC ("**Kogein**" or "**Licensor**") and Zovath Veterinary Diagnostics, Inc. ("**Zovath**" or "**Licensee**") dated as of March 2, 2026 (the "**License Agreement**"), and to Statement of Work No. 1: Implementation Services between the same parties dated as of March 2, 2026 (the "**SOW**"). Capitalized terms used but not defined in this letter have the meanings given in the SOW or, if not defined there, in the License Agreement.

1.2 Kogein's Project Manager issued a Go-Live Certificate to Zovath's Project Manager under Section 4.4 of the SOW. The certificate states that Go-Live occurred at Site 1 (Primary Reference Laboratory, Columbus, Ohio) and Site 2 (Regional Reference Laboratory, Raleigh, North Carolina), and identifies the Go-Live Date as October 26, 2026.

1.3 Under Section 5.2 of the SOW, Zovath hereby rejects the Go-Live Deliverables identified in Section 2 of this letter. Each of them contains one or more Nonconformities, as described in Section 3. This letter is a Rejection Notice for the purposes of the SOW.

1.4 Zovath does not accept the Go-Live Deliverables, in whole or in part. Zovath's continued use of the production instance of the Licensed Software at the Licensed Sites since October 26, 2026 has been necessary to keep its laboratory operations running and to serve its veterinary practice clients. Under Section 5.6 of the SOW, that use does not constitute Acceptance.

## 2. Go-Live Deliverables Rejected

2.1 Zovath rejects the following Go-Live Deliverables listed in Appendix 1 to the SOW:

| Appendix 1 No. | Go-Live Deliverable | Licensed Sites Affected |
|---|---|---|
| 8 | Configured Licensed Software in validation environment | Sites 1 and 2 |
| 9 | Instrument and system interfaces listed in Appendix 3 | Sites 1 and 2; Enterprise |
| 10 | Production data migration and reconciliation report | Enterprise |
| 11 | Configured production instance at all Licensed Sites | Sites 1 and 2 |

2.2 Zovath does not reject Go-Live Deliverable No. 12 (training materials and completed training sessions) or Go-Live Deliverable No. 13 (cutover plan and completed cutover checklist) in this letter. Zovath reserves the right to raise any Nonconformity in either of them that becomes apparent when the Nonconformities described below are corrected.

2.3 Deliverable No. 8 is rejected because each configuration Nonconformity described in Section 3 is present in the validation environment as well as in production. Zovath's re-testing under Section 5.4 of the SOW will start in the validation environment.

## 3. Nonconformities

Each Nonconformity below identifies the affected Licensed Site, module or interface, and the Acceptance Criteria in Section 5.1 of the SOW (and, where relevant, Appendix 2 to the SOW) that are not met. Where a help desk ticket has been opened for the issue, the ticket reference is given for convenience. The severity shown is the severity Zovath has assigned under Section B.3 of Exhibit B to the License Agreement.

### 3.1 Nonconformity 1: Auto-Verification Releasing Results Against Incorrect Species Reference Ranges

**Licensed Sites:** Sites 1 and 2
**Module:** Clinical Pathology and Hematology
**Severity:** Severity 1
**Help desk reference:** KGN-INC-40417
**Acceptance Criteria not met:** Section 5.1(b) and Section 5.1(e); Appendix 2, Section 2.1

(a) The future-state design approved at Milestone 1 requires the auto-verification rules for chemistry and hematology results to compare each result with the reference range for the species recorded on the accession. In the production instance, when an accession is created through a practice management system integration gateway, and not through manual accessioning, the auto-verification engine applies the canine reference range regardless of the species recorded on the accession.

(b) This has caused feline, equine and exotic-species results that fall outside the correct species reference range to be auto-verified and released to clients without technologist review and without abnormal-value flags. Zovath's review identified at least 1,140 affected results across the two Licensed Sites, including feline creatinine, total thyroxine (T4) and potassium results and equine gamma-glutamyl transferase results. Zovath has had to switch off auto-verification for all gateway-originated accessions, review every released result manually, and issue amended reports to the affected practices.

(c) This defect stops results from being released correctly at each Licensed Site and is therefore a Severity 1 defect. It remains open.

### 3.2 Nonconformity 2: Critical Value Notifications Not Triggered

**Licensed Sites:** Sites 1 and 2
**Module:** Clinical Pathology and Hematology; Client Results Portal
**Severity:** Severity 2
**Help desk reference:** KGN-INC-40422
**Acceptance Criteria not met:** Section 5.1(b) and Section 5.1(e); Appendix 2, Section 2.1

(a) Section 2.3(e) of the SOW requires critical value notifications to be configured. Under the future-state design, a result that crosses a critical threshold must generate a task in the technologist call queue and an urgent notification through the Client Results Portal to the submitting practice.

(b) In production, critical value notifications fire only for results entered manually. They do not fire for results received through the instrument interfaces, which make up most of Zovath's chemistry and hematology volume. Zovath's technologists are currently checking all interfaced results manually against the critical value list. That workaround is not sustainable at production volume.

### 3.3 Nonconformity 3: Real-Time PCR Interface Misassigning Results

**Licensed Site:** Site 1
**Interface:** Real-time PCR platforms and extraction instruments (Appendix 3)
**Module:** Molecular Diagnostics; Instrument Integration Hub
**Severity:** Severity 1
**Help desk reference:** KGN-INC-40409
**Acceptance Criteria not met:** Section 5.1(c) and Section 5.1(e); Appendix 2, Section 2.3

(a) The file-based result import from the real-time PCR platforms at Site 1 maps results to accessions by plate well position. When a run contains a re-extracted sample or a repeated well, the import shifts every following result on the plate by one well position. As a result, PCR results have been posted to the wrong accessions.

(b) Zovath identified the problem on a canine respiratory disease panel run when a known-positive control appeared as negative and a patient sample showed the control's expected cycle threshold values. Zovath has since quarantined all PCR runs since cutover that contained a repeated well and has re-tested the affected samples where enough specimen remained. Results already released from affected runs have been withdrawn and amended.

(c) The interface does not achieve the 100% accuracy required by Appendix 2, Section 2.3. In Zovath's verification set of 240 transactions, which included runs with repeated wells, 31 results were posted to the wrong accession.

### 3.4 Nonconformity 4: Hematology Analyzer Interface Dropping Results

**Licensed Site:** Site 2
**Interface:** Hematology analyzers (Appendix 3)
**Module:** Instrument Integration Hub
**Severity:** Severity 2
**Help desk reference:** KGN-INC-40433
**Acceptance Criteria not met:** Section 5.1(c) and Section 5.1(e); Appendix 2, Section 2.3

(a) The two hematology analyzers at Site 2 intermittently lose their ASTM session with the Instrument Integration Hub during high-volume periods, usually between 6:00 a.m. and 10:00 a.m. Eastern Time. Results transmitted during a dropped session are not received or queued, and the analyzers do not receive any rejection message. The affected accessions stay in a "pending" status with no indication that a result was produced.

(b) Over a ten-day sampling period, Zovath found 87 complete blood count results that were produced by the analyzers but never received by the Licensed Software. Site 2 staff now reconcile the analyzer run logs against pending accessions by hand, twice per shift.

(c) Section 6.6 of the Quality Agreement requires Licensor to monitor the interfaces for transmission failures and to notify Licensee's Quality Contact of any interface failure that has caused or may cause results to be lost. Zovath has received no notice of these failures from Licensor's monitoring.

### 3.5 Nonconformity 5: Microbiology Susceptibility Interpretations

**Licensed Sites:** Sites 1 and 2
**Interface:** Microbiology identification and AST systems (Appendix 3)
**Module:** Microbiology and Antimicrobial Susceptibility
**Severity:** Severity 2
**Help desk reference:** KGN-INC-40438
**Acceptance Criteria not met:** Section 5.1(b), Section 5.1(c) and Section 5.1(e); Appendix 2, Section 2.1

(a) The future-state design requires the Licensed Software to keep the susceptible, intermediate and resistant interpretations produced by the AST systems, which apply the veterinary-specific breakpoints configured in those systems. The production instance instead re-interprets minimum inhibitory concentration values using a default breakpoint table held in the Licensed Software. That table does not separate species or body sites.

(b) Interpretations shown on final reports therefore differ from the AST system output for a material number of isolates, including canine urinary *Escherichia coli* isolates tested against enrofloxacin and amoxicillin-clavulanate, and equine *Streptococcus* isolates. The interface does not transmit the instrument interpretation accurately, and the reported interpretations do not match the approved design.

### 3.6 Nonconformity 6: Historical Results Migration Outside Tolerance

**Licensed Sites:** Enterprise (all Licensed Sites)
**Deliverable:** Production data migration and reconciliation report
**Severity:** Severity 2
**Help desk reference:** KGN-INC-40441
**Acceptance Criteria not met:** Section 5.1(d) and Section 5.1(e); Appendix 2, Section 2.4

(a) The reconciliation report attached to the Go-Live Certificate reports field-level accuracy of 99.94% for migrated historical results. That figure is based on a sample Kogein selected. It is not the statistically valid sample that Appendix 2, Section 2.4 requires the Parties to agree. Zovath did not agree the sample.

(b) Zovath's quality team sampled 4,000 migrated historical results, stratified by discipline and year. Field-level accuracy in that sample was 99.62%. The errors are concentrated in: (i) units of measure for chemistry results migrated from the earliest twelve months of the migration period, where SI units were stored against conventional-unit reference ranges; (ii) result comments longer than 255 characters, which were truncated; and (iii) microbiology organism names, which were mapped to a generic "organism identified" code where the legacy code had no direct equivalent.

(c) The animal owner master file does not reconcile to the source data with 100% record count accuracy. The legacy extract held 612,408 animal owner records; the production instance holds 611,977. Kogein has not documented or explained the difference of 431 records.

### 3.7 Nonconformity 7: Amended Reports Not Identified as Amended

**Licensed Sites:** Sites 1 and 2
**Module:** Client Results Portal; Reporting
**Interface:** Practice management system integration gateways (Appendix 3)
**Severity:** Severity 2
**Help desk reference:** KGN-INC-40446
**Acceptance Criteria not met:** Section 5.1(b), Section 5.1(c) and Section 5.1(e); Appendix 2, Section 2.1

(a) When a released result is amended, the Client Results Portal correctly marks the report as amended. However, the amended report sent to practices through the practice management system integration gateways carries the same report status code as an original final report. Practices that receive results through their practice management systems therefore cannot tell that a report has been amended. This matters especially given the volume of amendments that Nonconformities 1 and 3 have required.

(b) The approved future-state design, and Section 6.5 of the Quality Agreement, require the Licensed Software to identify amended reports as amended to the recipient.

### 3.8 Nonconformity 8: Billing Interface Generating Duplicate Charges

**Licensed Sites:** Enterprise (all Licensed Sites)
**Interface:** Enterprise billing and accounts receivable system (Appendix 3)
**Module:** Billing and Invoicing Interface
**Severity:** Severity 2
**Help desk reference:** KGN-INC-40450
**Acceptance Criteria not met:** Section 5.1(c) and Section 5.1(e); Appendix 2, Section 2.3

(a) The outbound billing interface sends a new charge message every time a result is amended or re-released, instead of only on first release of a billable test. Because of the amendments described above, Zovath's billing system received 2,316 duplicate charge messages in the first three weeks after cutover. Zovath has held its November client statements for manual review and correction, which has delayed its invoicing to veterinary practice clients.

### 3.9 Nonconformity 9: Screen Response Times at Site 2

**Licensed Site:** Site 2
**Module:** Core LIMS (accessioning); Clinical Pathology and Hematology (result entry)
**Severity:** Severity 3
**Help desk reference:** KGN-INC-40455
**Acceptance Criteria not met:** Section 5.1(b); Appendix 2, Section 2.2

(a) Appendix 2, Section 2.2 requires average screen response time for accessioning and result entry transactions not to exceed two (2) seconds under normal production load at each Licensed Site. Zovath measured response times at Site 2 using the transaction timing log in the Reporting and Analytics module over five consecutive Business Days at normal production load. Average response time was 4.1 seconds for accessioning and 3.6 seconds for result entry. Average response times at Site 1 over the same period were within the specified limit.

(b) Zovath has confirmed that the network infrastructure and workstations at Site 2 meet the minimum technical requirements in the Documentation, as required by Section 8.2(c) of the SOW. Zovath's IT team will make its network diagnostics available to Kogein on request.

## 4. Summary of Open Severity 1 and Severity 2 Defects

4.1 For the purposes of Section 5.1(e) of the SOW, the following Severity 1 and Severity 2 defects remain open on the date of this letter:

| Ref. | Nonconformity | Severity | Licensed Sites |
|---|---|---|---|
| KGN-INC-40409 | PCR interface misassigning results | Severity 1 | Site 1 |
| KGN-INC-40417 | Auto-verification against incorrect species reference ranges | Severity 1 | Sites 1 and 2 |
| KGN-INC-40422 | Critical value notifications not triggered for interfaced results | Severity 2 | Sites 1 and 2 |
| KGN-INC-40433 | Hematology analyzer interface dropping results | Severity 2 | Site 2 |
| KGN-INC-40438 | AST interpretations overwritten by default breakpoints | Severity 2 | Sites 1 and 2 |
| KGN-INC-40441 | Historical results migration outside tolerance | Severity 2 | Enterprise |
| KGN-INC-40446 | Amended reports not identified as amended through gateways | Severity 2 | Sites 1 and 2 |
| KGN-INC-40450 | Billing interface generating duplicate charges | Severity 2 | Enterprise |

4.2 None of the Severity 1 or Severity 2 defects listed above has been resolved, or provided with a workaround, within the target resolution times in Section B.3 of Exhibit B to the License Agreement. Status updates for the Severity 1 defects have not been provided at the hourly intervals that Section B.3 requires.

## 5. Required Corrective Action

5.1 Under Section 5.4 of the SOW, Zovath requires Kogein, at its own expense, to:

(a) correct Nonconformities 1 and 3 (Severity 1) within the resolution times in Exhibit B to the License Agreement, and correct Nonconformities 2, 4, 5, 6, 7 and 8 (Severity 2) within the resolution times in Exhibit B to the License Agreement;

(b) correct Nonconformity 9 within fifteen (15) Business Days after receiving this Rejection Notice;

(c) for Nonconformity 6, re-run the affected parts of the historical results migration with corrected unit-of-measure mapping, full-length result comments and corrected organism code mapping; account for each of the 431 missing animal owner records and migrate them; and agree a statistically valid sampling plan with Zovath's Quality Contact before delivering a revised reconciliation report;

(d) for Nonconformities 1 and 3, give Zovath a written root cause analysis and a list of every accession that Kogein's own records show may have been affected, so that Zovath can confirm that its review and amendments are complete;

(e) deploy each correction first to Zovath's validation environment, with release notes and a summary of Kogein's testing, and treat each correction as a GxP-Relevant Change under Section 8 of the Quality Agreement, including the emergency change procedure in Section 8.5 of the Quality Agreement where that applies; and

(f) notify Zovath in writing when the corrections are complete, so that Zovath can re-test the corrected Go-Live Deliverables under Section 5.4 of the SOW.

5.2 Until the Severity 1 Nonconformities are resolved, Zovath asks that Kogein keep at least one (1) Licensor consultant on site at Site 1 and one (1) at Site 2. Zovath also asks Kogein to extend the daily status calls held under Section 2.10 of the SOW so that they continue until Nonconformities 1 through 8 are corrected.

5.3 Zovath asks Kogein to confirm, within five (5) Business Days after the date of this letter, the name of the Kogein personnel responsible for each Nonconformity and the target date for delivering each correction to the validation environment. Zovath proposes that the steering committee formed under Section 7.3 of the SOW meet in the week of November 30, 2026 to review the correction plan.

## 6. Quality Agreement Matters

6.1 Several of the Nonconformities described above affect the accuracy and integrity of laboratory results and of Customer Data. Zovath has recorded them as Deviations under Section 10.4 of the Quality Agreement. Zovath's Quality Contact will contact Kogein's Quality Contact separately to arrange a quality review meeting under Section 3.4 of the Quality Agreement.

6.2 Zovath asks Kogein to provide, within the timeframes in Section 10.4 of the Quality Agreement, its own Deviation records and CAPAs for each Nonconformity within Kogein's area of responsibility.

6.3 Zovath also asks Kogein to explain in writing why the interface monitoring required by Section 6.6 of the Quality Agreement did not detect or report the transmission failures described in Nonconformity 4.

## 7. Fees

7.1 Milestone 3 under Section 4.2 of the SOW has not been achieved, because Acceptance of the Go-Live Deliverables has not occurred. Zovath will review any invoice for the Milestone 3 payment, or for any later Milestone, in light of this letter. Zovath will treat any such invoice as disputed under Section 5.5 of the License Agreement and will notify Kogein of the disputed amount and the basis of the dispute in accordance with that Section.

7.2 Under Section 5.5 of the License Agreement, Kogein may not suspend the Licensed Software or the Services because of any amount Zovath disputes. Zovath will continue to pay all undisputed amounts when due, including the Subscription Fees.

7.3 Zovath reserves its rights in relation to service credits for the period from October 26, 2026 onward. It will review Kogein's monthly report under Section B.7 of Exhibit B to the License Agreement when it is delivered.

## 8. Reservation of Rights

8.1 This letter is without prejudice to, and Zovath expressly reserves, all of its rights and remedies under the License Agreement, the SOW, the Quality Agreement and applicable law. These include its rights under Sections 5.4 and 5.5 of the SOW, its warranty rights under Section 10 of the License Agreement and Section 10 of the SOW, and its rights to recover the costs it has incurred in reviewing, withdrawing, re-testing and amending results, notifying clients and correcting billing records as a result of the Nonconformities.

8.2 Nothing in this letter, and no continued use of the Licensed Software, payment of any amount, participation in any meeting or re-testing activity, or other act or omission of Zovath, is an acceptance of any Go-Live Deliverable or a waiver of any right or remedy. Under Section 17.7 of the License Agreement, no waiver is effective unless it is in writing and signed by Zovath.

8.3 The descriptions of the Nonconformities in Section 3 are based on the information available to Zovath on the date of this letter. Zovath's investigation is continuing. Zovath reserves the right to supplement this letter by identifying further Nonconformities, or further detail on the Nonconformities described above, as its testing and review continue.

## 9. Delivery and Contacts

9.1 This letter is delivered by e-mail to Kogein's Project Manager and to the e-mail address for notices to Licensor under Section 17.1 of the License Agreement. A confirmation copy is being sent today by nationally recognized overnight courier to Kogein's address for notices.

9.2 Please direct technical correspondence about the Nonconformities to Zovath's Project Manager, Mr. Gareth Lindqvist (glindqvist@zovathdx.com). Please direct correspondence about Section 6 of this letter to Zovath's Quality Contact through security@zovathdx.com until Zovath's designation under Section 3.3 of the Quality Agreement is updated. Please direct all other correspondence about this letter to Zovath's Chief Legal Officer at legal@zovathdx.com.

9.3 Zovath remains committed to a successful implementation of the KogeinLab LIMS laboratory information management platform at the Licensed Sites and looks forward to Kogein's prompt correction of the Nonconformities.

Very truly yours,

**ZOVATH VETERINARY DIAGNOSTICS, INC.**

By: ______________________________
Name: Margaret L. Ostrander
Title: President and Chief Executive Officer

cc: Chief Legal Officer, Zovath Veterinary Diagnostics, Inc.
Gareth Lindqvist, Project Manager, Zovath Veterinary Diagnostics, Inc.
Daniel R. Okafor, Chief Executive Officer, Kogein Systems, LLC

## Attachments

**Attachment A: Nonconformity Evidence Index**

| Nonconformity | Evidence Provided |
|---|---|
| 1 | Extract of auto-verified results with species, applied range and correct range (1,140 rows); screen captures of auto-verification rule configuration in production and validation |
| 2 | Sample of interfaced results crossing critical thresholds with no technologist task or portal notification generated |
| 3 | PCR run files and import logs for affected plates; verification set results (240 transactions, 31 misassigned) |
| 4 | Site 2 hematology analyzer run logs reconciled against pending accessions (87 unmatched results); Instrument Integration Hub connection logs for the same period |
| 5 | Side-by-side comparison of AST system interpretations and final report interpretations for affected isolates |
| 6 | Zovath stratified sampling methodology and results (4,000 records; 99.62% field-level accuracy); animal owner record count reconciliation (612,408 source; 611,977 production) |
| 7 | Sample amended reports as received by practice management systems, showing the report status code transmitted |
| 8 | Billing system duplicate charge report (2,316 messages) |
| 9 | Transaction timing log extracts for Sites 1 and 2 over five consecutive Business Days; Site 2 network diagnostics summary |

**Attachment B: Help Desk Ticket Status Report**

Export from the Licensor help desk web portal, run on the date of this letter, showing the current status, assigned severity and most recent Licensor update for each ticket listed in Section 4.1 of this letter.