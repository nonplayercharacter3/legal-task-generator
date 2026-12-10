# QUALITY AGREEMENT

This Quality Agreement (this "**Quality Agreement**") is entered into as of February 1, 2025 by and between **Baikeix Genomics Software, LLC**, a Delaware limited liability company ("**Licensor**"), and **Raigour Seed Genetics, Inc.**, a Delaware corporation ("**Licensee**"). It is entered into in connection with the Software License Agreement between Licensor and Licensee dated as of February 1, 2025 (the "**Agreement**").

This Quality Agreement is the "Quality Agreement" referred to in the Agreement. Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement.

## 1. PURPOSE AND SCOPE

1.1 **Purpose.** This Quality Agreement sets out the quality requirements that apply to the Validation Services, including:

(a) the specifications and the Call Accuracy Standard for Validation Batches;

(b) the processing and quality-control requirements Licensor shall follow;

(c) the form and content of the Validation Batch Certificate;

(d) the inspection, acceptance and rejection of Validation Batches;

(e) the re-processing of non-conforming Validation Batches; and

(f) the records, change control and quality review arrangements that support those requirements.

1.2 **Scope.** This Quality Agreement applies to every Validation Batch delivered by Licensor to Licensee under the Agreement and any Statement of Work, as provided in Section 4.2 of the Agreement.

1.3 **Excluded Matters.** This Quality Agreement does not govern:

(a) the availability, support or service credits for the Platform, which are governed by the Service Level Schedule;

(b) the volumes, turnaround times, marker panels, reference panels and fees for Validation Services, which are specified in the applicable Statement of Work; or

(c) laboratory genotyping, DNA extraction or tissue sampling performed by Licensee or its designated genotyping laboratory.

## 2. DEFINITIONS

2.1 In this Quality Agreement, the following terms have the meanings set out below.

"**Business Day**" means any day other than a Saturday, Sunday or a federal public holiday in the United States.

"**Call Accuracy Standard**" means the set of quality metrics and thresholds set out in Section 4.2 and Schedule 1.

"**Call Rate**" means, for a sample, the proportion of markers on the applicable marker panel for which a genotype call is made, and, for a marker, the proportion of samples in the Validation Batch for which a genotype call is made at that marker.

"**Concordance**" means the proportion of genotype calls in a Validation Batch that match the corresponding genotypes in the Reference Genotypes, calculated across all markers and samples for which a Reference Genotype exists.

"**Delivery**" of a Validation Batch Certificate has the meaning given in Section 6.3.

"**Deviation**" means any departure from the Processing Specification, this Quality Agreement or the applicable Statement of Work that occurs during the processing of a Validation Batch.

"**Non-Conforming Batch**" means a Validation Batch that does not meet the Call Accuracy Standard.

"**Processing Specification**" means the written description of the genotype-calling, cluster review, imputation and quality-control workflow that Licensor applies to Validation Batches, as established and maintained under Section 5.1.

"**Quality Contact**" means the individual designated by each Party under Section 3.3.

"**Reference Genotypes**" means the genotypes for control samples, check lines and reference materials designated by Licensee and provided to Licensor for use in quality control and in measuring Concordance.

"**Rejection Notice**" has the meaning given in Section 7.3.

"**Submission**" means a set of raw intensity files, genotype call files and a sample manifest delivered to Licensor by or on behalf of Licensee for processing as a Validation Batch.

## 3. RESPONSIBILITIES

3.1 **Licensor Responsibilities.** Licensor shall:

(a) process each Submission in accordance with the Processing Specification, this Quality Agreement and the applicable Statement of Work;

(b) apply the quality-control checks described in Section 5 to each Validation Batch before delivery;

(c) issue a complete and accurate Validation Batch Certificate for each Validation Batch;

(d) maintain the records required by Section 10; and

(e) investigate and document Deviations in accordance with Section 9.

3.2 **Licensee Responsibilities.** Licensee shall:

(a) cause its designated genotyping laboratory to deliver each Submission in the formats and through the secure transfer channel specified in the applicable Statement of Work, with a complete sample manifest;

(b) provide and maintain the Reference Genotypes and notify Licensor in writing of any change to them;

(c) identify in each sample manifest the germplasm type of each sample, including whether it is an inbred, doubled-haploid, hybrid or segregating line; and

(d) review Validation Batches and Validation Batch Certificates in accordance with Section 7.

3.3 **Quality Contacts.** Each Party shall designate a Quality Contact responsible for matters arising under this Quality Agreement and shall notify the other Party in writing of any change. The initial Quality Contacts are set out in Schedule 2.

3.4 **Personnel.** Licensor shall ensure that genotype calling, cluster review and certification of Validation Batches are performed or supervised by personnel with appropriate training in genotyping data analysis. Licensor shall maintain training records for those personnel and make them available to Licensee upon reasonable request.

## 4. SPECIFICATIONS AND CALL ACCURACY STANDARD

4.1 **Specifications.** Each Validation Batch shall:

(a) contain genotype calls for every sample in the corresponding Submission, other than samples excluded under Section 5.4;

(b) be delivered in the file formats specified in the applicable Statement of Work and the Documentation;

(c) where imputation is included in the Validation Services, contain imputed genotypes generated using the reference panel designated in the applicable Statement of Work; and

(d) meet the Call Accuracy Standard.

4.2 **Call Accuracy Standard.** A Validation Batch meets the Call Accuracy Standard if it meets each of the following metrics, measured in accordance with Schedule 1:

(a) **Concordance** with the Reference Genotypes of at least ninety-nine percent (99.0%);

(b) **sample Call Rate** of at least ninety-seven percent (97.0%) for at least ninety-eight percent (98.0%) of samples in the Validation Batch;

(c) **marker Call Rate** of at least ninety-five percent (95.0%) for at least ninety-five percent (95.0%) of markers on the applicable panel;

(d) **missing data** not exceeding five percent (5.0%) of expected calls on any single chromosome;

(e) **heterozygous-call rate** for samples identified in the sample manifest as inbred or doubled-haploid not exceeding two percent (2.0%) on average across those samples; and

(f) **imputation accuracy**, where imputation is included, of at least ninety-five percent (95.0%) as measured by the masking procedure in Schedule 1.

4.3 **Crop-Specific Thresholds.** A Statement of Work may specify additional or more stringent thresholds for a particular crop or marker panel. Any such thresholds form part of the Call Accuracy Standard for Validation Batches delivered under that Statement of Work.

4.4 **Submission Quality.** Licensor is not responsible for a failure to meet the Call Accuracy Standard to the extent the failure is caused by the poor quality of a Submission, including degraded DNA, failed array hybridization or manifest errors by Licensee or its genotyping laboratory, provided that Licensor identifies the Submission quality issue in the Validation Batch Certificate in accordance with Section 6.2(g).

## 5. PROCESSING AND QUALITY CONTROL

5.1 **Processing Specification.** Licensor shall establish, document and maintain a Processing Specification for each marker panel used in the Validation Services. The Processing Specification shall identify the calling software and version, cluster files, filtering parameters, imputation software and version, and quality-control thresholds applied. Licensor shall provide a copy of each current Processing Specification to Licensee upon request.

5.2 **Intake Checks.** On receipt of each Submission, Licensor shall verify:

(a) that the sample manifest is complete and matches the files received;

(b) that file integrity checks pass; and

(c) that the Submission is complete for purposes of the turnaround times in the applicable Statement of Work.

Licensor shall notify Licensee's Quality Contact within one (1) Business Day after receipt of any Submission that fails these checks.

5.3 **In-Process Controls.** Licensor shall apply the following in-process controls to each Validation Batch:

(a) review of cluster plots for markers flagged by automated quality metrics;

(b) identification of duplicate samples and sample swaps using genotype identity checks;

(c) verification of Reference Genotype controls included on each plate; and

(d) sex-chromosome or equivalent consistency checks where applicable to the crop.

5.4 **Sample Exclusions.** Licensor may exclude from a Validation Batch any sample that fails the sample Call Rate threshold due to a Submission quality issue within Section 4.4. Licensor shall list each excluded sample, and the reason for its exclusion, in the Validation Batch Certificate.

5.5 **Segregation.** Licensor shall process each Validation Batch in an environment segregated from the data of any other customer, consistent with Section 4.3 of the Agreement.

5.6 **Software Validation.** Licensor shall validate any new version of calling or imputation software before using it for Validation Batches, by processing a benchmark dataset agreed with Licensee and confirming that the results meet the Call Accuracy Standard. Licensor shall document each validation and make the documentation available to Licensee upon request.

## 6. VALIDATION BATCH CERTIFICATE

6.1 **Issuance.** Licensor shall issue a Validation Batch Certificate for each Validation Batch. No Validation Batch is delivered for purposes of this Quality Agreement until its Validation Batch Certificate has been delivered.

6.2 **Content.** Each Validation Batch Certificate shall be in the form set out in Schedule 3 and shall state:

(a) the Validation Batch identifier and the corresponding Submission identifier;

(b) the Statement of Work under which the Validation Batch is delivered;

(c) the crop, marker panel and, where applicable, imputation reference panel and version;

(d) the number of samples submitted, processed and excluded;

(e) the measured value of each metric in the Call Accuracy Standard;

(f) the calling and imputation software versions used;

(g) any Submission quality issues identified under Section 4.4;

(h) any Deviations and their disposition; and

(i) the name and signature of the Licensor personnel certifying the Validation Batch.

6.3 **Delivery.** Licensor shall deliver each Validation Batch Certificate, together with the Validation Batch data files, by posting them to Licensee's project workspace on the Platform and sending notice of the posting by email to Licensee's Quality Contact. A Validation Batch Certificate is delivered ("**Delivery**") on the date on which both the posting and the email notice have occurred.

6.4 **Corrected Certificates.** If Licensor identifies an error in a Validation Batch Certificate after Delivery, Licensor shall promptly issue a corrected Validation Batch Certificate identifying the correction. A corrected Validation Batch Certificate that does not change the genotype data in the Validation Batch does not constitute a new Delivery.

## 7. INSPECTION, ACCEPTANCE AND REJECTION

7.1 **Inspection.** Licensee may inspect and test each Validation Batch to determine whether it meets the Call Accuracy Standard, using the measurement methods in Schedule 1 and any internal reference data Licensee considers appropriate.

7.2 **Acceptance.** Licensee may accept a Validation Batch at any time by written notice to Licensor, which may be given through the Platform or by email from Licensee's Quality Contact.

7.3 **Rejection.** Licensee may reject a Validation Batch that does not meet the Call Accuracy Standard by written notice to Licensor (a "**Rejection Notice**") delivered within fifteen (15) calendar days after delivery of the Validation Batch Certificate. The rejection period for each Validation Batch is accordingly 15 calendar days after delivery of the Validation Batch Certificate. Each Rejection Notice shall identify the Validation Batch, the metric or metrics in the Call Accuracy Standard that Licensee asserts have not been met and the basis for that assertion in reasonable detail. Any Validation Batch for which Licensor has not received a Rejection Notice within that period is deemed conforming and accepted by Licensee, and Licensor shall have no obligation under Section 8 to re-process that Validation Batch.

7.4 **Method of Rejection Notice.** A Rejection Notice shall be given in accordance with Section 15 of the Agreement, with a copy to Licensor's Quality Contact.

7.5 **Licensor Review.** Within five (5) Business Days after receipt of a Rejection Notice, Licensor shall review the matters identified in it and notify Licensee in writing whether Licensor agrees that the Validation Batch is a Non-Conforming Batch. If Licensor agrees, Licensor shall re-process the Validation Batch under Section 8.

7.6 **Disputed Rejection.** If Licensor does not agree that a rejected Validation Batch is a Non-Conforming Batch, the Parties' Quality Contacts shall meet within five (5) Business Days to review the data. If they cannot agree, either Party may require that a sample of not less than five percent (5%) of the samples in the Validation Batch be re-analyzed by an independent genotyping laboratory mutually agreed by the Parties, using the measurement methods in Schedule 1. The results of that re-analysis shall be binding on the Parties as to whether the Validation Batch meets the Call Accuracy Standard. The costs of the re-analysis shall be borne by Licensor if the Validation Batch is found to be a Non-Conforming Batch, and otherwise by Licensee. Any dispute not resolved under this Section 7.6 shall be resolved under Section 16.2 of the Agreement.

7.7 **Use Pending Resolution.** Licensee's use of a Validation Batch on the Platform for analysis or planning while a rejection is under review does not by itself constitute acceptance of that Validation Batch.

## 8. RE-PROCESSING

8.1 **Obligation.** For each Validation Batch that is a Non-Conforming Batch and that has been rejected in accordance with Section 7.3, Licensor shall, at its own cost, re-process the Validation Batch and deliver a new Validation Batch Certificate within ten (10) Business Days after the earlier of Licensor's notice under Section 7.5 agreeing that the Validation Batch is non-conforming or the determination under Section 7.6 that it is non-conforming.

8.2 **Re-Processing Steps.** Re-processing may include re-clustering, re-calling, re-imputation or the correction of any Deviation. Where the non-conformity results from a Submission quality issue within Section 4.4, Licensor shall advise Licensee of the samples that require re-genotyping, and Licensee shall be responsible for arranging any re-genotyping.

8.3 **Re-Processed Batches.** A re-processed Validation Batch is a new Validation Batch for purposes of Section 7, and Delivery of its Validation Batch Certificate starts a new rejection period under Section 7.3.

8.4 **Repeated Failure.** If a Validation Batch fails to meet the Call Accuracy Standard after two (2) re-processing attempts, Licensee may, by written notice, require Licensor to credit or refund the Validation Services fees paid or payable for that Validation Batch, in addition to any other remedies available to Licensee under the Agreement.

8.5 **Fees.** No fees are payable for re-processing of a Non-Conforming Batch under this Section 8. Re-processing requested by Licensee where no non-conformity is found is chargeable at the rate specified in the applicable Statement of Work.

## 9. DEVIATIONS AND CHANGE CONTROL

9.1 **Deviation Handling.** Licensor shall document each Deviation, assess its impact on the affected Validation Batch, and record the Deviation and its disposition in the Validation Batch Certificate. Licensor shall notify Licensee's Quality Contact within two (2) Business Days after identifying any Deviation that Licensor reasonably considers may affect whether a Validation Batch meets the Call Accuracy Standard.

9.2 **Corrective and Preventive Action.** For any Deviation affecting the Call Accuracy Standard, and for any Validation Batch that Licensor agrees or that is determined to be a Non-Conforming Batch, Licensor shall conduct a root-cause investigation and implement appropriate corrective and preventive actions. Licensor shall provide Licensee with a written summary of the investigation and the actions taken within twenty (20) Business Days after completing the re-processing of the affected Validation Batch.

9.3 **Change Control.** Licensor shall give Licensee at least thirty (30) days' prior written notice of any material change to a Processing Specification, including a change in calling or imputation software, cluster files or quality-control thresholds. Licensor shall not implement any change that is reasonably likely to reduce the accuracy of Validation Batches without Licensee's prior written consent.

9.4 **Licensee Changes.** Changes by Licensee to marker panels, reference panels or Reference Genotypes shall be made in accordance with the applicable Statement of Work. Licensor shall update the Processing Specification to reflect any such change before processing the next Submission affected by it.

## 10. RECORDS

10.1 **Records to Be Maintained.** Licensor shall maintain, for each Validation Batch:

(a) the Submission files and sample manifest as received;

(b) processing logs, including software versions, parameters, cluster files and reference panels used;

(c) quality-control metrics and cluster review records;

(d) the Validation Batch Certificate and any corrected certificates;

(e) all Rejection Notices, Licensor responses and re-processing records; and

(f) Deviation and corrective and preventive action records.

10.2 **Retention Period.** For purposes of Section 4.4 of the Agreement, Licensor shall retain the records described in Section 10.1 for the longer of (a) five (5) years after Delivery of the relevant Validation Batch Certificate and (b) the Term, subject to Section 10.6 of the Agreement.

10.3 **Access.** Licensor shall make the records described in Section 10.1 available to Licensee within ten (10) Business Days after a reasonable written request.

10.4 **Data Integrity.** Licensor shall maintain the records in a manner that ensures their integrity, including audit trails for any change to processing records and access controls consistent with Section 6.5 of the Agreement.

## 11. AUDITS

11.1 **Quality Audits.** Licensee or its designated auditor, bound by confidentiality obligations consistent with Section 8 of the Agreement, may audit Licensor's compliance with this Quality Agreement once per Contract Year upon at least thirty (30) days' prior written notice, and at any other time following a Validation Batch that Licensor agrees or that is determined to be a Non-Conforming Batch.

11.2 **Conduct.** Audits shall be conducted during normal business hours, may be performed on-site or remotely, and shall be conducted in a manner that does not unreasonably interfere with Licensor's operations or compromise the confidentiality of other customers' data.

11.3 **Findings.** Licensor shall respond in writing to any audit findings within twenty (20) Business Days after receipt, with a corrective action plan and target completion dates, and shall implement that plan diligently.

11.4 **Costs.** Each Party shall bear its own costs of an audit, unless the audit reveals a material failure by Licensor to comply with this Quality Agreement, in which case Licensor shall reimburse Licensee's reasonable audit costs.

## 12. QUALITY REVIEWS

12.1 **Quarterly Metrics.** Licensor shall provide Licensee with a quarterly quality report stating, for the preceding quarter:

(a) the number of Validation Batches delivered, by crop and marker panel;

(b) average measured values for each metric in the Call Accuracy Standard;

(c) the number of Rejection Notices received and their outcomes;

(d) Deviations and corrective and preventive actions opened and closed; and

(e) any planned changes under Section 9.3.

12.2 **Review Meetings.** The Parties' Quality Contacts shall review each quarterly quality report. That review may be held as part of any quarterly business review provided for in a Statement of Work.

12.3 **Annual Review.** Once per Contract Year, the Parties shall review the Call Accuracy Standard in good faith to consider whether any thresholds should be updated to reflect changes in marker panels, reference panels or Licensee's breeding programs. Any update is effective only if made in accordance with Section 13.2.

## 13. GENERAL

13.1 **Term.** This Quality Agreement takes effect on the Effective Date of the Agreement and continues for so long as the Agreement remains in effect. Sections 7, 8 and 10 continue to apply to any Validation Batch delivered before termination or expiration of the Agreement, and to any Validation Batch completed under a Statement of Work after the end of its term.

13.2 **Amendment.** This Quality Agreement may be amended only by a written instrument executed by authorized representatives of both Parties, in accordance with Section 16.9 of the Agreement.

13.3 **Notices.** Formal notices under this Quality Agreement shall be given in accordance with Section 15 of the Agreement. Operational communications, including intake notifications, Deviation notifications and quarterly quality reports, may be given by email between the Parties' Quality Contacts or through the Platform.

13.4 **Confidentiality.** This Quality Agreement, the Processing Specifications and all records and reports under it are Confidential Information subject to Section 8 of the Agreement.

13.5 **Governing Law.** This Quality Agreement is governed by the governing law provision in Section 16.1 of the Agreement.

13.6 **Counterparts.** This Quality Agreement may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

---

## SCHEDULE 1 — MEASUREMENT METHODS

S1.1 **Concordance.** Concordance is calculated as the number of genotype calls in the Validation Batch that match the Reference Genotype at the same marker and sample, divided by the number of genotype calls for which a Reference Genotype exists. Missing calls are excluded from both numerator and denominator. Concordance is reported for the Validation Batch as a whole and for each plate.

S1.2 **Call Rates.** Sample Call Rate and marker Call Rate are calculated before imputation, using the markers on the applicable panel that are designated as scorable in the Processing Specification.

S1.3 **Missing Data by Chromosome.** Missing data is calculated for each chromosome as the number of expected calls not made, divided by the number of expected calls on that chromosome across all non-excluded samples, before imputation.

S1.4 **Heterozygous-Call Rate.** Heterozygous-call rate is calculated for each sample identified in the sample manifest as inbred or doubled-haploid as the number of heterozygous calls divided by the number of non-missing calls, and averaged across those samples.

S1.5 **Imputation Accuracy.** Imputation accuracy is measured by masking at least two percent (2%) of observed genotypes selected at random across samples and markers, imputing them using the designated reference panel, and calculating the proportion of masked genotypes correctly imputed.

S1.6 **Rounding.** All metrics are reported to two decimal places and compared with the applicable threshold without further rounding.

## SCHEDULE 2 — QUALITY CONTACTS

| Party | Name | Title | Email |
|---|---|---|---|
| Licensor | Priya N. Castellane | Director, Genotyping Quality | quality@baikeix.com |
| Licensee | Dr. Tobias E. Lindqvist | Manager, Molecular Breeding Quality | genoquality@raigour.com |

## SCHEDULE 3 — FORM OF VALIDATION BATCH CERTIFICATE

**BAIKEIX GENOMICS SOFTWARE, LLC — VALIDATION BATCH CERTIFICATE**

1. Validation Batch identifier: ____________
2. Submission identifier: ____________
3. Statement of Work: ____________
4. Crop / marker panel / imputation reference panel and version: ____________
5. Samples submitted / processed / excluded (attach exclusion list): ____________
6. Call Accuracy Standard results:

| Metric | Threshold | Measured Value | Pass/Fail |
|---|---|---|---|
| Concordance | ≥ 99.0% | | |
| Sample Call Rate (≥ 97.0%) | ≥ 98.0% of samples | | |
| Marker Call Rate (≥ 95.0%) | ≥ 95.0% of markers | | |
| Maximum missing data on any chromosome | ≤ 5.0% | | |
| Heterozygous-call rate (inbred/DH) | ≤ 2.0% | | |
| Imputation accuracy (if applicable) | ≥ 95.0% | | |

7. Calling and imputation software versions: ____________
8. Submission quality issues: ____________
9. Deviations and disposition: ____________
10. Certified by (name, title, signature, date): ____________

---

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the date first written above.

**BAIKEIX GENOMICS SOFTWARE, LLC**

By: ______________________________
Name: Corrine A. Haldane
Title: Vice President, Commercial Operations
Date: February 1, 2025

**RAIGOUR SEED GENETICS, INC.**

By: ______________________________
Name: Matthias J. Okonkwo-Reyes
Title: Chief Operating Officer
Date: February 1, 2025