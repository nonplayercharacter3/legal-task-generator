# STATEMENT OF WORK NO. 3

**Statement of Work No. 3** (this "**SOW**") is entered into as of November 2, 2026 (the "**SOW Effective Date**") by and between **Baikeix Genomics Software, LLC**, a Delaware limited liability company ("**Licensor**"), and **Raigour Seed Genetics, Inc.**, a Delaware corporation ("**Licensee**"). It is issued under, and forms part of, the Software License Agreement between Licensor and Licensee dated as of February 1, 2025 (the "**Agreement**").

This SOW is governed by the Agreement. Capitalized terms used but not defined in this SOW have the meanings given in the Agreement or, where applicable, in the Quality Agreement or the Service Level Schedule.

## 1. BACKGROUND AND STATUS OF VALIDATION BATCHES

1.1 **Purpose.** This SOW describes the Licensed Field, the Platform configuration, the Validation Services and the related professional services that Licensor will provide to Licensee for the 2027 breeding cycle. It also records the status of certain Validation Batches delivered during the 2026 breeding cycle.

1.2 **2026 Validation Batches.** During the 2026 breeding cycle, Licensor delivered Validation Batches to Licensee for Licensee's corn and soybean genotyping programs. Except as stated in Section 1.3, the Parties confirm that those Validation Batches have been delivered and invoiced and that no further Validation Services remain outstanding for them.

1.3 **2026 Corn Diversity Panel.** Licensor processed genotype calls for Licensee's 2026 Corn Diversity Panel, comprising approximately 4,200 inbred and doubled-haploid lines genotyped on the Licensee-designated mid-density SNP array. Licensor delivered the Validation Batch Certificate for the 2026 Corn Diversity Panel Validation Batch on September 14, 2026. Licensee delivered its written rejection notice for that Validation Batch on October 9, 2026. In that notice, Licensee stated that the Validation Batch did not meet the Call Accuracy Standard. Licensee cited concordance with Licensee's internal reference genotypes, heterozygous-call rates for inbred material, and missing-data rates on chromosomes 2 and 7. Licensor has not agreed that the Validation Batch is non-conforming.

1.4 **Reservation.** Each Party reserves all of its rights, remedies and positions under the Agreement and the Quality Agreement with respect to the 2026 Corn Diversity Panel Validation Batch. Nothing in this SOW is an admission by either Party with respect to that Validation Batch. The Parties shall continue to discuss that Validation Batch through the governance process in Section 7.3. Any resolution shall be recorded in a written instrument executed by both Parties.

1.5 **Prior Statements of Work.** Statement of Work No. 1 and Statement of Work No. 2 were completed in accordance with their terms. As of the SOW Effective Date, this SOW is the only open Statement of Work under the Agreement.

## 2. LICENSED FIELD

2.1 **Licensed Field.** For purposes of the Agreement, including Section 2.1 of the Agreement, the Licensed Field is corn and soybean breeding programs conducted in the United States and Canada.

2.2 **Licensee Programs Within Scope.** The following Licensee programs fall within the Licensed Field and are supported under this SOW:

(a) the North American corn hybrid program, including inbred development, doubled-haploid production and hybrid testing, operated from Licensee's research stations in Ankeny, Iowa; Champaign, Illinois; York, Nebraska; and Chatham-Kent, Ontario;

(b) the soybean variety development program for maturity groups 00 through IV, operated from Licensee's research stations in Ankeny, Iowa; Fargo, North Dakota; and Guelph, Ontario; and

(c) the corn and soybean germplasm characterization and diversity panels maintained by Licensee's Germplasm Resources group in Ankeny, Iowa.

2.3 **Licensee Programs Outside Scope.** Licensee also operates wheat and sorghum breeding programs in Argentina from its research station in Pergamino, Buenos Aires Province. Those programs perform their genomic-selection and marker-analysis work on Licensee's MarkerForge pipeline. They are outside the scope of this SOW. Licensor will not provide any Platform access, Validation Services or professional services for those programs under this SOW, and no Licensee Data from those programs will be uploaded to the Platform under this SOW.

2.4 **Data Location.** Consistent with Section 6.8 of the Agreement, all Licensee Data processed under this SOW shall be hosted and stored in data centers located in the United States.

## 3. SCOPE OF SERVICES

3.1 **Platform Access.** Licensor shall continue to make the Platform available to Licensee's Authorized Users for the Licensed Field in accordance with the Agreement, the Documentation and the Service Level Schedule.

3.2 **Platform Configuration for the 2027 Breeding Cycle.** Licensor shall perform the following configuration activities:

(a) configure separate project workspaces for each program identified in Section 2.2, with role-based permissions aligned to Licensee's program structure as set out in the access matrix that Licensee will deliver under Section 8.1(a);

(b) load and configure the 2027 corn and soybean training populations designated by Licensee, including historical phenotypic data for the 2019 through 2026 seasons that Licensee provides in the formats specified in the Documentation;

(c) configure genomic prediction pipelines using the Models selected by Licensee in consultation with Licensor's technical lead, including GBLUP and BayesB models for grain yield, moisture, stalk lodging and root lodging in corn, and for yield, maturity, protein, oil and iron deficiency chlorosis in soybean;

(d) configure the multi-environment trial analysis module for Licensee's 2027 corn yield-trial network and soybean preliminary and advanced yield trials; and

(e) configure automated data imports from Licensee's field-book and laboratory information management systems using the Platform APIs, in accordance with the interface specification attached as Exhibit A.

3.3 **Validation Services.** Licensor shall perform Validation Services for genotyping data generated from Licensee's 2027 corn and soybean breeding materials. Those services consist of:

(a) receipt of raw intensity files and genotype call files from Licensee's designated genotyping laboratory under the chain-of-custody procedures in Section 4.3 of the Agreement;

(b) genotype calling, cluster review and quality control on the marker panels listed in Exhibit B;

(c) imputation to the Licensee reference panels designated in Exhibit B;

(d) quality-control reporting at the sample, marker and plate level; and

(e) issuance of a Validation Batch Certificate for each Validation Batch in the form specified in the Quality Agreement.

3.4 **Validation Batch Composition.** Unless Licensee directs otherwise in writing, each Validation Batch shall consist of the samples submitted by Licensee in a single submission. A single submission shall not exceed 9,600 samples. Licensee may designate a submission as priority. Priority submissions are subject to the turnaround times and fees stated in Exhibit B and Section 6.3.

3.5 **Quality Agreement.** The specifications, Call Accuracy Standard, certification, inspection, acceptance, rejection and re-processing of each Validation Batch delivered under this SOW are governed by the Quality Agreement, as provided in Section 4.2 of the Agreement.

3.6 **Training.** Licensor shall provide:

(a) two (2) on-site training sessions of up to one (1) day each, one at Licensee's Ankeny, Iowa facility and one at Licensee's Guelph, Ontario facility, covering the configured 2027 pipelines and the multi-environment trial analysis module; and

(b) up to six (6) remote training sessions of up to two (2) hours each, scheduled at Licensee's request during the SOW Term.

3.7 **Advisory Support.** Licensor's technical lead shall provide up to one hundred twenty (120) hours of quantitative genetics advisory support during the SOW Term. That support shall cover model selection, cross-validation design, training-population optimization and interpretation of Platform outputs. Hours not used during the SOW Term expire and do not carry over.

3.8 **Exclusions.** The following are not included in this SOW unless added by a change order under Section 11:

(a) laboratory genotyping, DNA extraction or tissue sampling;

(b) custom model development beyond configuration of the Models available through the Platform;

(c) integration with systems other than those identified in Exhibit A; and

(d) any Services for programs outside the Licensed Field.

## 4. DELIVERABLES AND MILESTONES

4.1 **Milestones.** Licensor shall use commercially reasonable efforts to complete the following milestones by the target dates shown. Target dates depend on Licensee's timely performance of its responsibilities under Section 8.

| No. | Milestone | Target Date |
|---|---|---|
| M1 | Project kickoff and confirmation of project plan | November 16, 2026 |
| M2 | Project workspaces and access permissions configured (Section 3.2(a)) | December 7, 2026 |
| M3 | 2027 training populations and historical phenotypic data loaded (Section 3.2(b)) | January 15, 2027 |
| M4 | Genomic prediction pipelines configured and cross-validation report delivered (Section 3.2(c)) | February 12, 2027 |
| M5 | Multi-environment trial analysis module configured (Section 3.2(d)) | March 5, 2027 |
| M6 | API integrations live in production (Section 3.2(e)) | March 26, 2027 |
| M7 | On-site training completed (Section 3.6(a)) | April 16, 2027 |
| M8 | Close-out report delivered | December 17, 2027 |

4.2 **Configuration Deliverables.** On completion of milestones M2 through M6, Licensor shall notify Licensee in writing and provide a summary of the configuration performed, together with any applicable configuration files and test results. Licensee shall review each configuration deliverable and, within ten (10) business days after receipt, either confirm completion or identify in writing any material non-conformity with the requirements of this SOW. Licensor shall correct any identified non-conformity and resubmit the deliverable. This Section 4.2 does not apply to Validation Batches, which are governed by Section 3.5.

4.3 **Cross-Validation Report.** The cross-validation report under milestone M4 shall state, for each configured trait and Model, the prediction accuracy obtained using the cross-validation scheme agreed with Licensee. It shall also identify the training-population size, marker density and any data exclusions applied.

4.4 **Close-Out Report.** The close-out report under milestone M8 shall summarize:

(a) the Validation Batches delivered during the SOW Term, with certificate delivery dates;

(b) advisory hours used;

(c) Platform usage against the allocations in Section 5; and

(d) recommendations for the 2028 breeding cycle.

4.5 **Ownership.** Deliverables created specifically for Licensee under this SOW are subject to Section 7.3 of the Agreement.

## 5. AUTHORIZED USERS AND ALLOCATIONS

5.1 **Named-User Seats.** The Annual License Fee includes one hundred ten (110) named-user seats for Authorized Users. That number applies from the SOW Effective Date for the remainder of the SOW Term.

5.2 **Storage and Compute.** The Annual License Fee includes:

(a) a storage allocation of forty (40) terabytes of Licensee Data; and

(b) a compute allocation of 250,000 compute-hours per Contract Year, measured in accordance with the Documentation.

5.3 **Affiliates.** No Affiliates of Licensee are designated under Section 2.5 of the Agreement in this SOW. Licensee may designate Affiliates by a change order under Section 11.

5.4 **Usage Reporting.** Licensor shall provide Licensee with a monthly usage report through the Platform's administrative console. The report shall show named-user seats assigned, storage consumed and compute-hours used against the allocations in this Section 5.

## 6. FEES

6.1 **Annual License Fee.** The Annual License Fee is payable as provided in Sections 5.1 and 5.3 of the Agreement. This SOW does not change the Annual License Fee.

6.2 **Configuration and Training Fees.** Licensee shall pay Licensor a fixed fee of $186,000 for the configuration activities in Section 3.2 and the training in Section 3.6. This fee shall be invoiced as follows:

| Milestone | Amount |
|---|---|
| M1 | $37,200 |
| M4 | $55,800 |
| M6 | $55,800 |
| M7 | $37,200 |

6.3 **Validation Services Fees.** Licensee shall pay Licensor for Validation Services at the following rates:

| Service | Rate |
|---|---|
| Standard genotype calling, quality control and certification (per sample) | $3.40 |
| Imputation to designated reference panel (per sample) | $1.15 |
| Priority turnaround surcharge (per sample) | $1.25 |
| Re-processing requested by Licensee where no non-conformity is found (per sample) | $1.90 |

Licensor shall invoice Validation Services fees monthly in arrears, based on the Validation Batches for which a Validation Batch Certificate was delivered during the preceding calendar month.

6.4 **Advisory Support.** The advisory support hours in Section 3.7 are included in the fixed fee under Section 6.2. Additional advisory hours requested by Licensee in writing shall be charged at $285 per hour and invoiced monthly in arrears.

6.5 **Overage Rates.** For purposes of Section 5.2 of the Agreement, usage in excess of the allocations in Section 5 shall be charged at the following rates:

| Item | Rate |
|---|---|
| Additional named-user seat | $4,800 per seat per Contract Year, prorated monthly |
| Additional storage | $310 per terabyte per month |
| Additional compute | $0.42 per compute-hour |

6.6 **Expenses.** Travel and out-of-pocket expenses for the on-site training sessions in Section 3.6(a) are reimbursable under Section 5.9 of the Agreement. They shall not exceed $12,000 in total without Licensee's prior written approval.

6.7 **Payment.** All invoices under this SOW are payable in accordance with Sections 5.4 through 5.7 of the Agreement. Each invoice shall reference this SOW, Licensee's purchase order number and, for Validation Services, the Validation Batch identifiers to which the invoice relates.

6.8 **2026 Corn Diversity Panel.** Licensor has invoiced the Validation Services fees for the 2026 Corn Diversity Panel Validation Batch. Licensee has notified Licensor that it disputes that invoice under Section 5.5 of the Agreement. The status of that invoice is subject to Section 1.4.

## 7. PERSONNEL AND GOVERNANCE

7.1 **Licensor Personnel.** Licensor designates the following personnel for this SOW. Either may be replaced under Section 3.6 of the Agreement.

(a) Customer Success Manager: Delphine R. Asquith.

(b) Technical Lead (Quantitative Genetics): Dr. Rafael T. Moncrieff.

7.2 **Licensee Personnel.** Licensee designates the following personnel for this SOW. Either may be replaced on written notice to Licensor.

(a) Project Sponsor: Dr. Hannelore V. Sato, Vice President, Breeding Technology.

(b) Project Manager: Owen K. Brightwater, Senior Manager, Breeding Informatics.

7.3 **Governance.** The Parties shall hold:

(a) project status meetings every two weeks during the configuration phase (milestones M1 through M7), and monthly afterward; and

(b) quarterly business reviews attended by the Project Sponsor and a Licensor executive, at which Platform performance under the Service Level Schedule, Validation Batch quality metrics and open issues will be reviewed.

Disputes not resolved through governance shall be escalated under Section 16.2 of the Agreement.

7.4 **Status Reporting.** Before each status meeting, Licensor's Customer Success Manager shall circulate a written status report. The report shall cover progress against milestones, open risks and issues, Validation Batches received and certified, and any change requests.

## 8. LICENSEE RESPONSIBILITIES

8.1 **Specific Responsibilities.** In addition to its responsibilities under Section 3.8 of the Agreement, Licensee shall:

(a) deliver the program access matrix for Section 3.2(a) by November 23, 2026;

(b) deliver the historical phenotypic data and training-population definitions for Section 3.2(b) by December 18, 2026, in the formats specified in the Documentation;

(c) designate the Models and traits to be configured under Section 3.2(c) by January 8, 2027;

(d) provide Licensor with test credentials and sandbox access to Licensee's field-book and laboratory information management systems for Section 3.2(e) by January 22, 2027;

(e) cause its designated genotyping laboratory to deliver genotyping files to Licensor through the secure transfer channel specified by Licensor, together with a completed sample manifest for each submission; and

(f) make appropriate facilities, equipment and attendees available for the on-site training sessions.

8.2 **Dependencies.** If Licensee does not perform a responsibility in Section 8.1 by the stated date, Licensor shall promptly notify Licensee. The affected target dates in Section 4.1 shall be extended by a reasonable period reflecting the delay. Licensor shall not be responsible for any failure to meet a target date to the extent caused by that delay.

## 9. ASSUMPTIONS

9.1 This SOW is based on the following assumptions:

(a) Licensee's 2027 genotyping volume will be approximately 85,000 corn samples and 60,000 soybean samples. Submissions will be distributed across the SOW Term, with peak volumes between July and October 2027.

(b) Genotyping will be performed on the marker panels listed in Exhibit B. A change to a marker panel may require reconfiguration under a change order.

(c) Historical phenotypic data will be provided in clean, consistently formatted files with standardized trait ontologies. Data cleansing beyond the scope described in the Documentation is not included.

(d) Licensee's field-book and laboratory information management systems will support the API interactions described in Exhibit A without modification by Licensor.

9.2 If any assumption proves materially incorrect, either Party may request a change order under Section 11.

## 10. SOW TERM

10.1 **SOW Term.** This SOW commences on the SOW Effective Date and continues until December 31, 2027 (the "**SOW Term**"), unless terminated earlier under Section 10.4 of the Agreement.

10.2 **Post-Term Batches.** Licensor shall complete processing and certification of any Validation Batch that it received before the end of the SOW Term. The rates in Section 6.3 shall apply.

10.3 **Platform Configuration.** Configurations performed under this SOW remain available to Licensee on the Platform for the remainder of the Term of the Agreement, subject to the Agreement.

## 11. CHANGE ORDERS

11.1 Changes to this SOW are governed by Section 3.3 of the Agreement. Each change order shall be numbered sequentially, shall reference this SOW and shall describe the change in scope, any adjustment to fees and any adjustment to target dates. No change order is binding unless executed by authorized representatives of both Parties.

## 12. GENERAL

12.1 **Incorporation.** This SOW, including its Exhibits, is a Statement of Work under the Agreement.

12.2 **Notices.** Notices under this SOW shall be given in accordance with Section 15 of the Agreement. Routine operational communications, including Validation Batch submissions and status reports, may be exchanged by email between the personnel designated in Section 7 or through the Platform's support portal.

12.3 **Confidentiality.** This SOW and its contents are Confidential Information subject to Section 8 of the Agreement.

12.4 **Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

---

## EXHIBIT A — INTERFACE SPECIFICATION

A.1 **Systems in Scope.** The following systems are in scope:

(a) Licensee's field-book data collection system, used for plot-level phenotypic data capture at Licensee's North American research stations; and

(b) Licensee's laboratory information management system, used for sample tracking and genotyping manifests.

A.2 **Integration Pattern.** Licensor shall configure scheduled imports using the Platform's REST API. The imports shall run:

(a) nightly, for phenotypic data from the field-book system; and

(b) on submission, for sample manifests from the laboratory information management system.

All transfers shall use TLS 1.2 or higher and service-account credentials issued by Licensor.

A.3 **Data Mapping.** The Parties shall agree a field-level data mapping document before milestone M6. Trait identifiers shall conform to the Crop Ontology identifiers for maize and soybean where available.

A.4 **Error Handling.** Failed imports shall generate an alert to the Licensee Project Manager and Licensor's support queue. Licensor shall triage import failures caused by the Platform under the support terms in the Service Level Schedule.

## EXHIBIT B — MARKER PANELS, REFERENCE PANELS AND TURNAROUND

B.1 **Marker Panels.**

| Crop | Panel | Approximate Markers |
|---|---|---|
| Corn | Licensee-designated mid-density SNP array | 25,000 |
| Corn | Licensee-designated low-density targeted genotyping panel | 3,000 |
| Soybean | Licensee-designated mid-density SNP array | 20,000 |
| Soybean | Licensee-designated low-density targeted genotyping panel | 2,500 |

B.2 **Imputation Reference Panels.**

(a) Corn: Licensee proprietary corn reference panel, version 2026.2, comprising whole-genome resequenced founders and key inbreds.

(b) Soybean: Licensee proprietary soybean reference panel, version 2026.1.

Licensee may update a reference panel on thirty (30) days' written notice to Licensor.

B.3 **Turnaround.** Licensor shall deliver the Validation Batch Certificate within the following periods after Licensor receives a complete submission, including a conforming sample manifest:

(a) standard submissions: ten (10) business days; and

(b) priority submissions: five (5) business days.

Submissions received after 3:00 p.m. Eastern Time are deemed received on the next business day.

---

IN WITNESS WHEREOF, the Parties have caused this Statement of Work No. 3 to be executed by their duly authorized representatives as of the SOW Effective Date.

**BAIKEIX GENOMICS SOFTWARE, LLC**

By: ______________________________
Name: Ingrid L. Vasquez-Tolland
Title: Director, Professional Services
Date: November 2, 2026

**RAIGOUR SEED GENETICS, INC.**

By: ______________________________
Name: Matthias J. Okonkwo-Reyes
Title: Chief Operating Officer
Date: November 2, 2026