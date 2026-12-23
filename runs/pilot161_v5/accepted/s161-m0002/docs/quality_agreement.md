# QUALITY AGREEMENT

This Quality Agreement (this "**Quality Agreement**") is entered into as of March 2, 2026 (the "**Effective Date**") by and between **Mukourt Genomics Software, LLC**, a Delaware limited liability company with its principal place of business at 410 Research Park Boulevard, Suite 300, Durham, North Carolina 27709 ("**Licensor**"), and **Terask Seed Genetics, Inc.**, a Delaware corporation with its principal place of business at 2200 Prairie Gateway Drive, Ames, Iowa 50010 ("**Licensee**"). Licensor and Licensee are each referred to in this Quality Agreement as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Concurrently with this Quality Agreement, the Parties are entering into a Software License Agreement dated as of the Effective Date (the "**License Agreement**"). Under the License Agreement, Licensor grants Licensee a license to access and use Licensor's genomic-selection and breeding-analytics platform for Licensee's corn and soybean breeding programs in the United States and Canada.

B. Section 5.4 of the License Agreement requires the Parties to comply with a quality agreement setting out the data validation procedures, accuracy testing protocols, quality metrics and corrective action processes that apply to data processed through the Platform.

C. The Parties wish to set out those procedures, protocols, metrics and processes in this Quality Agreement.

NOW, THEREFORE, in consideration of the mutual covenants set forth in this Quality Agreement and in the License Agreement, the Parties agree as follows:

## 1. PURPOSE, SCOPE AND DEFINITIONS

**1.1 Purpose.** This Quality Agreement sets out the respective responsibilities of the Parties for the following:
- the validation of data ingested into the Platform;
- the testing of the accuracy and reliability of the analytical results the Platform produces;
- the monitoring of quality metrics; and
- the identification, investigation and correction of quality deviations.

These responsibilities apply to Licensee's breeding programs for the Licensed Crops in the Territory.

**1.2 Scope.** This Quality Agreement applies to:
- all Licensee Data processed through the Platform;
- all Derived Outputs; and
- all Platform modules licensed to Licensee under Exhibit A of the License Agreement, including any modules added by an Order Document.

Capitalized terms used but not defined in this Quality Agreement have the meanings given to them in the License Agreement.

**1.3 Definitions.** In this Quality Agreement, the following terms have the meanings set forth below.

"**Accuracy Test**" means a test performed under Section 5 to measure the predictive ability, reliability or reproducibility of Derived Outputs.

"**Acceptance Criteria**" means the quantitative thresholds for data quality and analytical performance set forth in Schedule 1, as revised from time to time in accordance with Section 8.

"**CAPA**" means a corrective and preventive action plan prepared and implemented in accordance with Section 7.

"**Data Ingestion Check**" means the automated and manual validation checks applied to Licensee Data upon upload to the Platform, as described in Section 4 and Schedule 2.

"**Derived Outputs**" means the genomic estimated breeding values, predictions, selection indices, marker-trait association results and statistical or machine-learning models trained on Licensee Data that the Platform generates in the course of processing Licensee Data. Derived Outputs are subject to validation testing under Section 5.

"**Deviation**" means any failure of Licensee Data, a Derived Output or a Platform process to meet an applicable Acceptance Criterion, specification or procedure under this Quality Agreement.

"**Licensee Data**" means the raw genotypic and phenotypic data files uploaded by Licensee to the Platform, including marker genotype calls, sequencing-derived variant files, pedigree files, field trial observations and trait measurements in the formats described in the Documentation.

"**Quality Contact**" means the individual designated by each Party under Section 2.1.

"**Quality Review Meeting**" means a meeting of the Parties held under Section 9.2.

"**Reference Dataset**" means a dataset agreed by the Parties under Section 5.2 for use as a benchmark in Accuracy Tests.

"**Validated Release**" means a version of the Platform, or of a Platform module, that has completed the validation procedures under Section 6.

**1.4 Interpretation.** Section 1.2 (Interpretation) of the License Agreement applies to this Quality Agreement with any necessary changes. References to Sections and Schedules are to sections of and schedules to this Quality Agreement unless otherwise stated.

## 2. QUALITY ORGANIZATION AND RESPONSIBILITIES

**2.1 Quality Contacts.** Within ten (10) Business Days after the Effective Date, each Party shall designate in writing a Quality Contact. Each Quality Contact must have appropriate expertise in quantitative genetics, bioinformatics or breeding data management. The Quality Contact is responsible for:
- coordinating that Party's activities under this Quality Agreement; and
- receiving notices of Deviations.

Either Party may replace its Quality Contact by written notice to the other Party.

**2.2 Licensor Responsibilities.** Licensor is responsible for:
- (a) designing, maintaining and operating the Data Ingestion Checks;
- (b) performing the Accuracy Tests described in Section 5;
- (c) maintaining documented standard operating procedures for each analytical pipeline in the Platform;
- (d) validating each Platform release under Section 6 before deploying it to Licensee's environment;
- (e) investigating and correcting Deviations attributable to the Platform or to Licensor's processing; and
- (f) maintaining the records described in Section 10.

**2.3 Licensee Responsibilities.** Licensee is responsible for:
- (a) uploading Licensee Data in the formats specified in the Documentation and Schedule 2;
- (b) providing accurate metadata, including sample identifiers, pedigree information, trial design and environment descriptors;
- (c) reviewing and responding to data quality flags raised by the Data Ingestion Checks within the timeframes set forth in Schedule 2;
- (d) cooperating in the selection of Reference Datasets; and
- (e) investigating and correcting Deviations attributable to Licensee Data or Licensee's laboratory or field processes.

**2.4 Responsibility Matrix.** Schedule 3 sets out the allocation of responsibility for quality activities between the Parties. Each Party shall perform the activities assigned to it in Schedule 3.

**2.5 Subcontractors.** If Licensor engages a subcontractor to perform any activity under this Quality Agreement, Licensor shall:
- ensure that the subcontractor performs that activity in accordance with this Quality Agreement; and
- comply with Section 5.6 of the License Agreement in respect of the subcontractor.

## 3. QUALITY SYSTEM

**3.1 Quality Management System.** Licensor shall maintain a documented quality management system for the development, validation, operation and support of the Platform. The system shall include:
- document control;
- change control;
- training records;
- deviation management;
- corrective and preventive action processes; and
- periodic internal review.

**3.2 Standard Operating Procedures.** Licensor shall maintain written standard operating procedures covering:
- data ingestion and validation;
- genotype imputation;
- phenotype quality control and spatial adjustment;
- model training and cross-validation;
- breeding value estimation; and
- release management.

On request, Licensor shall make summaries of these procedures available to Licensee's Quality Contact.

**3.3 Training.** Licensor shall ensure that personnel performing activities under this Quality Agreement are trained on the applicable standard operating procedures, and shall maintain records of that training. Licensee shall ensure that its Authorized Users who upload data to the Platform have completed the data upload training provided under the Statement of Work.

**3.4 Internal Review.** At least once in each twelve (12) month period, Licensor shall conduct an internal review of its compliance with this Quality Agreement. Licensor shall provide Licensee with a written summary of material findings and of the corrective actions taken.

## 4. DATA INGESTION AND VALIDATION

**4.1 Data Formats.** Licensee shall upload Licensee Data using the file formats, field definitions and naming conventions specified in the Documentation and Schedule 2. Licensor shall give Licensee at least thirty (30) days' prior notice of any change to supported file formats, consistent with Section 3.3 of the License Agreement.

**4.2 Data Ingestion Checks.** Upon each upload of Licensee Data, the Platform shall perform the Data Ingestion Checks described in Schedule 2. These include:
- (a) file integrity and format conformance checks;
- (b) sample identifier and duplicate detection;
- (c) marker call rate, minor allele frequency and heterozygosity screening;
- (d) pedigree consistency checks against genotype data;
- (e) phenotype range, outlier and missing-value screening; and
- (f) trial design and environment metadata completeness checks.

**4.3 Quality Flags.** If a Data Ingestion Check identifies a record or file that does not meet the applicable Acceptance Criteria, the Platform shall:
- flag the record or file; and
- generate a data quality report accessible to Licensee's Authorized Users.

Flagged records shall not be used in model training or breeding value estimation until Licensee has done one of the following:
- corrected the record;
- excluded the record; or
- approved its use in writing through the Platform's approval workflow.

**4.4 Data Corrections.** Licensee may correct or replace Licensee Data at any time by uploading a corrected file. Licensor shall maintain version history for each file of Licensee Data, so that prior versions can be identified for audit and reproducibility purposes during the Term.

**4.5 Ingestion Reporting.** Licensor shall provide Licensee with a monthly summary of Data Ingestion Check results, including:
- the volume of records processed;
- flag rates by category; and
- the turnaround time for flag resolution.

## 5. ACCURACY TESTING OF DERIVED OUTPUTS

**5.1 General.** Licensor shall perform Accuracy Tests on Derived Outputs in accordance with this Section 5 and Schedule 1. The purpose of the Accuracy Tests is to confirm that the Platform's genomic prediction, marker-assisted selection and phenotype analysis functions produce Derived Outputs that are reliable and reproducible for the Licensed Crops.

**5.2 Reference Datasets.** Within sixty (60) days after the Effective Date, the Parties shall agree on at least one Reference Dataset for each Licensed Crop. Each Reference Dataset shall consist of:
- a defined training population; and
- a validation population with observed phenotypes.

The Parties may add or replace Reference Datasets by mutual written agreement.

**5.3 Cross-Validation.** For each genomic prediction model deployed for Licensee, Licensor shall perform k-fold cross-validation using the methodology described in Schedule 1. Licensor shall report the following:
- the predictive ability, measured as the correlation between predicted and observed values; and
- the bias, measured as the regression slope of observed on predicted values.

**5.4 Reproducibility.** Licensor shall confirm that Derived Outputs are reproducible. Repeated runs on identical inputs, model configurations and random seeds must produce identical outputs, within the numerical tolerances set forth in Schedule 1.

**5.5 Frequency.** Licensor shall perform Accuracy Tests:
- (a) before the go-live of each Licensed Crop under the Statement of Work;
- (b) before deploying each Validated Release that changes a prediction methodology;
- (c) upon each retraining of a production prediction model; and
- (d) at least once per calendar quarter for each production prediction model.

**5.6 Test Reports.** Within ten (10) Business Days after completing an Accuracy Test, Licensor shall deliver to Licensee's Quality Contact a written report. The report shall set out:
- the test performed;
- the datasets and model configurations used;
- the results against the Acceptance Criteria; and
- any Deviations identified.

**5.7 Licensee Verification.** Licensee may independently verify any Accuracy Test using exports of the relevant Derived Outputs, and Licensor shall provide reasonable technical assistance with that verification. If Licensee's verification produces results materially different from Licensor's report, the Parties shall jointly investigate the difference as a Deviation under Section 7.

## 6. RELEASE VALIDATION

**6.1 Validation Before Deployment.** Before deploying any Update to Licensee's production environment, Licensor shall validate the Update. Validation shall include:
- (a) regression testing of all licensed modules;
- (b) Accuracy Tests on the Reference Datasets where the Update affects prediction or analysis methodology; and
- (c) confirmation that Derived Outputs generated by the prior release can be reproduced, or that differences are documented and explained.

**6.2 Release Notes.** For each Validated Release, Licensor shall provide release notes describing:
- functional changes;
- methodology changes;
- known issues; and
- a summary of validation results.

**6.3 Staging Environment.** Licensor shall make each Validated Release that materially changes data formats, interfaces or prediction methodologies available in a staging environment for at least fifteen (15) Business Days before production deployment. During that period Licensee may perform its own acceptance review.

**6.4 Rollback.** If a Validated Release causes a Deviation classified as Critical under Schedule 1, Licensor shall promptly roll back Licensee's production environment to the prior Validated Release, unless the Parties agree on an alternative remediation.

## 7. DEVIATIONS AND CORRECTIVE ACTION

**7.1 Notification.** Each Party shall notify the other Party's Quality Contact of any Deviation it identifies. Notice is due within the following periods after identification:
- one (1) Business Day for a Deviation classified as Critical;
- three (3) Business Days for a Deviation classified as Major; and
- ten (10) Business Days for a Deviation classified as Minor.

Deviations are classified in accordance with Schedule 1.

**7.2 Investigation.** The Party responsible for the affected activity under Schedule 3 shall investigate each Deviation. The investigation shall determine:
- the root cause;
- the scope of affected Licensee Data and Derived Outputs; and
- any impact on selection or advancement decisions already made by Licensee.

The other Party shall cooperate in the investigation.

**7.3 CAPA.** For each Critical or Major Deviation, the responsible Party shall prepare a CAPA within ten (10) Business Days after completing its investigation. Each CAPA shall identify:
- the corrective actions to remedy the Deviation;
- the preventive actions to avoid recurrence;
- the responsible individuals; and
- the target completion dates.

The other Party's Quality Contact shall review and approve the CAPA. That approval shall not be unreasonably withheld.

**7.4 Regeneration of Derived Outputs.** If a Deviation attributable to the Platform or to Licensor's processing affects Derived Outputs, Licensor shall, at no additional charge:
- regenerate the affected Derived Outputs once the Deviation has been corrected; and
- notify Licensee of the breeding lines and selection candidates affected.

**7.5 Effectiveness Check.** The responsible Party shall verify the effectiveness of each completed CAPA and document that verification. Repeated Deviations with the same root cause shall be escalated to the Quality Review Meeting.

**7.6 Relationship to Service Levels.** This Section 7 does not replace or limit the Service Levels, the support obligations in Exhibit B of the License Agreement, or Licensee's rights under Section 10.6 of the License Agreement.

## 8. CHANGE CONTROL

**8.1 Changes to Acceptance Criteria.** Changes to the Acceptance Criteria, the Reference Datasets or the Accuracy Test methodology in Schedule 1 are effective only if both Quality Contacts agree in writing.

**8.2 Changes to Procedures.** Licensor shall document any material change to a standard operating procedure that affects the processing of Licensee Data or the generation of Derived Outputs. Licensor shall notify Licensee's Quality Contact of the change at least thirty (30) days before it takes effect, unless the change is required to address an urgent security or integrity issue. In that case, Licensor shall notify Licensee as soon as practicable.

**8.3 Licensee Process Changes.** Licensee shall notify Licensor's Quality Contact of any material change in the following, to the extent the change may affect Data Ingestion Checks or Accuracy Tests:
- Licensee's genotyping platforms or marker panels;
- Licensee's laboratory vendors; or
- Licensee's phenotyping protocols.

## 9. REPORTING AND REVIEW

**9.1 Quarterly Quality Report.** Within fifteen (15) Business Days after the end of each calendar quarter, Licensor shall deliver to Licensee a quality report summarizing:
- Data Ingestion Check results;
- Accuracy Test results;
- Deviations opened and closed;
- CAPA status; and
- Validated Releases deployed during the quarter.

**9.2 Quality Review Meetings.** The Quality Contacts, together with other appropriate personnel, shall meet at least once per calendar quarter to review the quarterly quality report, open Deviations and CAPAs, and any proposed changes under Section 8. Meetings may be held in person or by video conference.

**9.3 Escalation.** The Quality Contacts shall attempt in good faith to resolve any disagreement under this Quality Agreement. Any disagreement they cannot resolve within fifteen (15) Business Days may be escalated by either Party under Section 18.3 of the License Agreement.

## 10. RECORDS AND AUDIT

**10.1 Records.** Licensor shall maintain complete and accurate records of all activities under this Quality Agreement, including:
- Data Ingestion Check logs;
- Accuracy Test protocols and results;
- release validation records;
- Deviation investigations; and
- CAPAs.

Licensor shall keep these records for the Term and for two (2) years thereafter.

**10.2 Model Documentation.** For each production prediction model, Licensor shall maintain documentation sufficient to permit reproduction of the model during the Term. That documentation shall identify:
- the training population;
- the marker set;
- the model type and hyperparameters;
- the software version; and
- the date of training.

**10.3 Quality Audits.** Not more than once in any twelve (12) month period, and additionally following any Critical Deviation, Licensee or its independent auditor bound by confidentiality obligations may audit Licensor's compliance with this Quality Agreement. Licensee shall give at least thirty (30) days' prior written notice of any audit. Audits shall be conducted during normal business hours and in a manner that does not unreasonably interfere with Licensor's operations. To the extent practicable, Licensee may conduct a quality audit together with a security assessment under Section 9.8 of the License Agreement.

**10.4 Audit Findings.** Licensor shall respond in writing to any audit findings within thirty (30) days after receiving them. Licensor shall address material findings through a CAPA under Section 7.

## 11. CONFIDENTIALITY

Information exchanged under this Quality Agreement is subject to Section 9 (Confidentiality and Data Security) of the License Agreement.

## 12. TERM AND TERMINATION

**12.1 Term.** This Quality Agreement takes effect on the Effective Date and remains in effect for so long as the License Agreement remains in effect.

**12.2 Termination.** This Quality Agreement terminates automatically upon the expiration or termination of the License Agreement. Neither Party may terminate this Quality Agreement separately from the License Agreement.

**12.3 Survival.** Sections 10.1, 10.4, 11 and 13 survive the expiration or termination of this Quality Agreement.

## 13. GENERAL

**13.1 Relationship to License Agreement.** This Quality Agreement is entered into under Section 5.4 of the License Agreement. Sections 17 (Notices) and 18.1 (Governing Law) and 18.2 (Jurisdiction) of the License Agreement apply to this Quality Agreement as if set out in full in it. Accordingly, this Quality Agreement is governed by the laws of the State of Delaware.

**13.2 Amendment.** No amendment to this Quality Agreement is effective unless it is in writing and signed by authorized representatives of both Parties. The Schedules may be revised in accordance with Section 8.

**13.3 Waiver.** No waiver of any provision of this Quality Agreement is effective unless it is in writing and signed by the Party against which the waiver is sought to be enforced.

**13.4 Severability.** If any provision of this Quality Agreement is held invalid or unenforceable, the remaining provisions continue in full force and effect.

**13.5 Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by email in PDF format or by a recognized electronic signature service are deemed original signatures.

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the Effective Date.

**MUKOURT GENOMICS SOFTWARE, LLC**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer

**TERASK SEED GENETICS, INC.**

By: ______________________________
Name: Margaret L. Hensley
Title: President and Chief Executive Officer

---

## SCHEDULE 1 — ACCEPTANCE CRITERIA AND ACCURACY TEST METHODOLOGY

**1. Data Quality Acceptance Criteria.**

| Parameter | Acceptance Criterion |
|---|---|
| Sample call rate | ≥ 90% of markers called per sample |
| Marker call rate | ≥ 85% of samples called per marker |
| Minor allele frequency (for model training) | ≥ 0.02 |
| Heterozygosity (inbred lines) | ≤ 5% per sample |
| Pedigree-genotype concordance | ≥ 95% for declared parent-offspring pairs |
| Phenotype completeness (primary traits) | ≥ 80% of plots per trial |
| Duplicate sample identifiers | 0 unresolved |

**2. Analytical Performance Acceptance Criteria.**

| Parameter | Corn | Soybean |
|---|---|---|
| Minimum predictive ability, grain yield (cross-validation) | 0.35 | 0.30 |
| Regression slope (bias), observed on predicted | 0.85 – 1.15 | 0.85 – 1.15 |
| Reproducibility tolerance (repeated runs, fixed seed) | ≤ 1 × 10⁻⁶ absolute difference | ≤ 1 × 10⁻⁶ absolute difference |
| Imputation accuracy (masked genotypes) | ≥ 95% concordance | ≥ 95% concordance |

**3. Cross-Validation Method.** Five-fold cross-validation shall be performed, repeated ten (10) times with random partitioning stratified by breeding cycle. Predictive ability shall be reported as the mean Pearson correlation between predicted values and adjusted phenotypic means, together with its standard deviation. Licensor shall also report forward validation results, in which the model is trained on prior breeding cycles and validated on the most recent cycle, whenever sufficient data are available.

**4. Deviation Classification.**
- **Critical:** a Deviation that results in incorrect Derived Outputs being presented to Licensee for selection or advancement decisions, or that renders a core prediction function inoperable.
- **Major:** a failure to meet an analytical performance Acceptance Criterion, or a systematic data quality failure affecting more than one trial or genotyping batch.
- **Minor:** an isolated failure to meet a data quality Acceptance Criterion, or a documentation or procedural lapse with no impact on Derived Outputs.

## SCHEDULE 2 — DATA INGESTION CHECKS AND LICENSEE RESPONSE TIMES

**1. Supported Inputs.** Supported inputs are:
- genotype files in VCF, HapMap or Licensor's documented matrix format;
- pedigree files in Licensor's documented pedigree format; and
- phenotype files in CSV format conforming to the field definitions in the Documentation.

**2. Automated Checks.** The Platform shall apply the checks listed in Section 4.2 to each upload. It shall complete processing and issue a data quality report within four (4) hours for files of up to five hundred thousand (500,000) records, and within twenty-four (24) hours for larger files.

**3. Licensee Response Times.** Licensee shall review flags and respond through the Platform approval workflow within the following periods after the data quality report is issued:
- five (5) Business Days for flags affecting a scheduled model retraining; and
- ten (10) Business Days for other flags.

If Licensee does not respond within the applicable period, the flagged records shall remain excluded from model training until Licensee responds.

**4. Manual Review.** Where automated checks indicate a possible sample swap or contamination affecting more than two percent (2%) of a genotyping batch, Licensor's data management team shall perform a manual review. Licensor shall notify Licensee's Quality Contact of the findings within three (3) Business Days.

## SCHEDULE 3 — RESPONSIBILITY MATRIX

| Activity | Licensor | Licensee |
|---|---|---|
| Upload of data in specified formats | Support | Responsible |
| Operation of Data Ingestion Checks | Responsible | Informed |
| Resolution of data quality flags | Support | Responsible |
| Selection of Reference Datasets | Responsible (jointly) | Responsible (jointly) |
| Model training and cross-validation | Responsible | Informed |
| Accuracy Test reporting | Responsible | Reviews |
| Release validation | Responsible | Reviews (staging) |
| Investigation of Platform-related Deviations | Responsible | Support |
| Investigation of data-related Deviations | Support | Responsible |
| CAPA approval | Approves Licensee CAPAs | Approves Licensor CAPAs |
| Quarterly quality report | Responsible | Reviews |
| Maintenance of quality records | Responsible | Maintains own records |