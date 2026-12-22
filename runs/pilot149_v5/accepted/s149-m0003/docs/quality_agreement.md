# QUALITY AGREEMENT

**Under the Software License Agreement dated March 2, 2026**

**Quality Agreement Reference:** VS-NTF-QA-001
**Quality Agreement Date:** March 2, 2026

This Quality Agreement (this "**Quality Agreement**") is made between **VOSAND SYSTEMS LLC**, a Delaware limited liability company ("**Licensor**"), and **NAILUS TECHNICAL FABRICS, INC.**, a South Carolina corporation ("**Licensee**"). It is made under the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**").

## 1. PURPOSE AND INTERPRETATION

### 1.1 Purpose

This Quality Agreement is the Quality Agreement referred to in the Agreement. It sets out how responsibility for the validation, calibration and performance of the vision defect inspection module of the Licensed Software at the Licensed Sites is divided between the parties. It also contains the validation procedures referred to in Section 3.6 of the Agreement and Special Term S-4 of Order Form No. 1, and the revalidation referred to in Section 8.4 of the Service Level Schedule.

### 1.2 Defined Terms

Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement, Order Form No. 1 or the Service Level Schedule, as applicable. References in this Quality Agreement to Sections are to sections of this Quality Agreement unless they expressly refer to another document.

### 1.3 Relationship with the Agreement

This Quality Agreement forms part of the Agreement. It describes quality responsibilities and procedures. The commercial terms, warranties, remedies and liabilities of the parties remain those set out in the Agreement and the Service Level Schedule.

### 1.4 Scope

This Quality Agreement applies to the vision defect inspection module and, to the extent they affect the capture, classification, flagging or reporting of fabric defects, to the line monitoring module, the operator log-in module and the reporting export described in Special Term S-2(c) of Order Form No. 1. It covers each inspection station at the Greenville, South Carolina plant and the Dalton, Georgia plant, within the deployment quantities set out in Item 8 of the Commercial Terms.

## 2. DEFINITIONS

In this Quality Agreement:

"**Acceptance Criteria**" means the performance criteria for an inspection station that are approved in the Validation Plan for each Product Family under Section 4.3.

"**Calibration**" means the set of procedures by which an inspection station's cameras, lenses, lighting, encoders and image processing settings are adjusted and verified against Reference Standards, so that the station captures images of the fabric web within the tolerances specified in the Validation Plan.

"**CAPA**" means a corrective and preventive action recorded and managed under Section 9.

"**Change**" means any change to the Licensed Software, a Defect Model, an inspection station's hardware or configuration, a Reference Standard, or a Product Family, that could affect defect detection, classification, false-reject performance or the content of defect reports.

"**Defect Catalogue**" means the list of defect types for each Product Family, with their definitions, severity grades, minimum detectable sizes and representative images, as approved by Licensee under Section 4.2.

"**Defect Model**" means each trained defect recognition model, classification scheme, inspection threshold and rule set configured for a Product Family at an inspection station. Defect Models created from Licensee Data form part of the Licensee Data under Section 2.8 of the Agreement.

"**Deviation**" means any departure from an approved procedure, the Validation Plan or the Acceptance Criteria, whether found during validation, Calibration, routine monitoring or production.

"**Detection Rate**" means, for a Product Family and an inspection station, the percentage of defects in the Challenge Set that the vision defect inspection module correctly detects and classifies as a defect of the relevant type and severity grade.

"**Challenge Set**" means a set of fabric samples, rolls or recorded image sequences that contain known defects and known defect-free sections, prepared and verified by Licensee's quality personnel under Section 4.4.

"**False-Reject Rate**" means, for a Product Family and an inspection station, the percentage of defect-free inspected area, or of defect-free rolls, as specified in the Validation Plan, that the vision defect inspection module wrongly flags as defective.

"**Installation Qualification**" or "**IQ**" means documented verification that an inspection station and the vision defect inspection module have been installed in accordance with the approved specification and the Implementation Plan.

"**Operational Qualification**" or "**OQ**" means documented verification that an inspection station and the vision defect inspection module operate as intended across their specified operating ranges, using Reference Standards.

"**Performance Qualification**" or "**PQ**" means documented verification, using Challenge Sets and live or simulated production runs, that an inspection station meets the Acceptance Criteria for each Product Family.

"**Product Family**" means a group of Licensee products, such as nonwoven geotextiles or industrial filtration media of a defined basis weight range, width, construction and finish, that are inspected using a common Defect Model and common Acceptance Criteria at an inspection station.

"**Quality Lead**" means the person appointed by each party under Section 3.1.

"**Reference Standard**" means a calibration target, test chart, reference fabric sample or other physical standard used to verify an inspection station's image capture, as identified in the Validation Plan.

"**Revalidation**" means repetition of all or part of the validation procedures in Section 5 following a Change, as required by Section 7.

"**Validation Plan**" means the written validation plan for each Licensed Site prepared and approved under Section 4.

"**Validation Report**" means the written report summarizing the results of IQ, OQ and PQ for an inspection station, prepared under Section 5.5.

## 3. ORGANIZATION AND RESPONSIBILITIES

### 3.1 Quality Leads

Each party shall appoint a Quality Lead who is responsible for the operation of this Quality Agreement. Licensee's Quality Lead on the Quality Agreement Date is the quality lead identified in Item 10 of the Commercial Terms. Licensor shall notify Licensee of its Quality Lead within five (5) Business Days after the Quality Agreement Date. Licensor's Quality Lead shall be an engineer with experience in the validation and tuning of machine vision inspection systems. Either party may replace its Quality Lead by written notice to the other party's Quality Lead.

### 3.2 Responsibility Matrix

The parties' responsibilities under this Quality Agreement are allocated as follows. "R" means the party responsible for performing the activity. "A" means the party that approves the output. "C" means a party that is consulted and shall provide reasonable input.

| Activity | Licensor | Licensee |
|---|---|---|
| Definition of Product Families | C | R, A |
| Defect Catalogue | C | R, A |
| Preparation and verification of Challenge Sets | C | R, A |
| Specification of inspection station hardware under Special Term S-1 | R | A |
| Procurement and installation of Licensee-supplied cameras, lighting and mounts | C | R |
| Validation Plan | R | A |
| Installation Qualification | R | A |
| Operational Qualification | R | A |
| Initial Defect Model configuration and training | R | C, A |
| Performance Qualification | R, jointly | R, jointly, A |
| Validation Reports | R | A |
| Routine Calibration checks (daily and weekly) | C | R |
| Periodic Calibration (quarterly) | R | A |
| Ongoing performance monitoring | C | R |
| Change assessment for Licensor Changes | R | A |
| Change assessment for Licensee Changes | C | R, A |
| Revalidation following Licensor Changes | R | A |
| Revalidation following Licensee Changes | C | R, A |
| Deviation investigation | R or jointly, as assigned under Section 9 | A |
| Release of product to customers | — | R, A |

### 3.3 Licensee Release Authority

Licensee retains sole responsibility for the disposition and release of its products to its customers, including decisions about rolls flagged by the vision defect inspection module. The vision defect inspection module is a tool that supports Licensee's quality management system. Nothing in this Quality Agreement transfers to Licensor any responsibility for product release decisions made by Licensee's quality personnel.

### 3.4 Licensor Personnel

Licensor shall ensure that the personnel who perform validation, Calibration and Defect Model work under this Quality Agreement are trained on the Licensed Software as configured for Licensee and on the procedures in this Quality Agreement. Licensor shall keep training records for those personnel and make them available to Licensee on request. Section 3.5 of the Agreement applies to Licensor personnel while they are at a Licensed Site.

### 3.5 Licensee Personnel

Licensee shall ensure that its quality personnel who operate, monitor or calibrate inspection stations have completed the training for quality personnel provided under Special Term S-6 of Order Form No. 1, or equivalent training given by a person who has completed the train-the-trainer program described in that Special Term.

## 4. VALIDATION PLANNING

### 4.1 Validation Plan

As part of the Implementation Plan for each Licensed Site, Licensor shall prepare and deliver to Licensee a draft Validation Plan. For the Greenville, South Carolina plant, the draft shall be delivered with the draft Implementation Plan under Section 3.2 of the Agreement. For the Dalton, Georgia plant, it shall be delivered no later than thirty (30) days before the scheduled start of installation at that plant under Phase 2. Each Validation Plan shall include:

(a) a list of the inspection stations at the Licensed Site, their locations on the production lines and the Product Families that each station will inspect;

(b) the hardware and configuration specification for each inspection station, consistent with the specification delivered under Special Term S-1 of Order Form No. 1;

(c) the Reference Standards to be used and the Calibration tolerances;

(d) the IQ, OQ and PQ protocols, with test steps, expected results and pass criteria;

(e) the Acceptance Criteria for each Product Family, determined under Section 4.3;

(f) the Challenge Sets to be used for PQ and the method for their verification;

(g) the method for calculating Detection Rate and False-Reject Rate, including the sample sizes and confidence levels; and

(h) the format and content of the Validation Reports.

### 4.2 Product Families and Defect Catalogue

Licensee shall identify the Product Families to be inspected at each inspection station and shall provide a draft Defect Catalogue for each Product Family. Licensor shall review the draft and advise Licensee in writing on the defect types and minimum sizes that the vision defect inspection module can reliably detect with the specified hardware. Licensee shall approve the final Defect Catalogue, taking that advice into account.

### 4.3 Acceptance Criteria

For each Product Family at each inspection station, the Validation Plan shall set:

(a) a minimum Detection Rate for each defect severity grade in the Defect Catalogue;

(b) a maximum False-Reject Rate;

(c) a maximum permitted deviation between defect positions recorded by the module and their actual positions on the roll, in both the machine direction and the cross direction; and

(d) any further criteria Licensee reasonably requires for the roll-level defect maps and certificates of analysis exported under Special Term S-2(c) of Order Form No. 1.

The parties shall agree the Acceptance Criteria in good faith, on the basis of Licensee's customer quality requirements, the advice given by Licensor under Section 4.2 and the results of any pre-installation feasibility trials. Licensee's approval of the Validation Plan constitutes approval of the Acceptance Criteria.

### 4.4 Challenge Sets

Licensee shall prepare a Challenge Set for each Product Family. Each Challenge Set shall contain a sufficient number of defects of each type and severity grade, and a sufficient defect-free area, to support the sample sizes and confidence levels set in the Validation Plan. Licensee's quality personnel shall verify and record the location, type and severity grade of each defect in a Challenge Set before it is used. Licensor may inspect a Challenge Set and may raise reasonable objections to its composition within five (5) Business Days after it is made available. Challenge Sets remain Licensee's property and form part of Licensee's Confidential Information.

### 4.5 Approval

Licensee shall review each draft Validation Plan and provide comments within fifteen (15) Business Days after receipt. Licensor shall address those comments and resubmit the draft. No IQ, OQ or PQ activity shall begin at a Licensed Site until Licensee's Quality Lead has approved the Validation Plan in writing.

## 5. VALIDATION PROCEDURES

### 5.1 Sequence

For each inspection station, validation shall be performed in the following sequence: IQ, then OQ, then PQ. Each stage shall begin only after the previous stage has been completed and its results have been approved by Licensee's Quality Lead, unless the Validation Plan expressly permits stages to overlap.

### 5.2 Installation Qualification

Licensor shall perform IQ for each inspection station and shall verify and record:

(a) the version and build of the Licensed Software installed, and the configuration files applied;

(b) the make, model and serial number of each camera, lens, light source, encoder and processing unit;

(c) the mounting positions, working distances and angles of cameras and lights, against the specification;

(d) the network connections between the station, the line monitoring module and the operator log-in module; and

(e) the connection of the station to the reporting export described in Special Term S-2(c) of Order Form No. 1.

Licensee shall provide evidence of the installation of any equipment it supplied under Section 3.4(b) of the Agreement.

### 5.3 Operational Qualification

Licensor shall perform OQ for each inspection station using the Reference Standards. OQ shall verify, at a minimum:

(a) image resolution, focus and uniformity across the full web width;

(b) illumination intensity and uniformity within the Calibration tolerances;

(c) correct synchronization of image capture with line speed across the range of line speeds specified for each Product Family;

(d) correct recording of defect position against roll identifiers received from the line monitoring module;

(e) correct association of inspection results with the operator and shift recorded by the operator log-in module; and

(f) correct generation and transmission of roll-level defect maps to Licensee's quality management system.

### 5.4 Performance Qualification

The parties shall perform PQ jointly for each Product Family at each inspection station. PQ shall consist of:

(a) a challenge run, in which the Challenge Set is passed through the inspection station at the nominal line speed and at the maximum line speed specified for the Product Family, and the module's results are compared with the verified record of the Challenge Set; and

(b) a production run, of the length set in the Validation Plan, in which rolls produced in normal operation are inspected by the module and the results are checked by Licensee's quality personnel by the reference inspection method specified in the Validation Plan.

PQ is passed for a Product Family when the results of both runs meet the Acceptance Criteria.

### 5.5 Validation Reports

Within ten (10) Business Days after completion of PQ at an inspection station, Licensor shall deliver to Licensee a Validation Report for that station. The report shall include the results of IQ, OQ and PQ, all Deviations and their resolution, the Detection Rate and False-Reject Rate achieved for each Product Family, and the version of each Defect Model validated. Licensee's Quality Lead shall approve the report, or notify Licensor of any objection with reasons, within ten (10) Business Days after receipt.

### 5.6 Failure of Validation

If an inspection station fails IQ, OQ or PQ, Licensor shall investigate the cause, correct it, and repeat the failed stage. Where the cause lies in Licensee-supplied equipment that Licensor did not confirm under Special Term S-1 of Order Form No. 1, or in a Challenge Set that does not conform to Section 4.4, Licensee shall correct the cause. A failure of validation is a failure to meet the acceptance criteria for the purposes of Section 3.6 of the Agreement.

### 5.7 Link to Acceptance

As provided in Special Term S-4 of Order Form No. 1, satisfactory completion of the validation procedures in this Section 5 for each inspection station at a Licensed Site forms part of the acceptance criteria for that Licensed Site under Section 3.6 of the Agreement. Go-Live of the vision defect inspection module at an inspection station shall not occur until Licensee's Quality Lead has approved the Validation Report for that station.

## 6. CALIBRATION AND ONGOING PERFORMANCE

### 6.1 Routine Calibration Checks

After Go-Live, Licensee's quality personnel shall perform the daily and weekly Calibration checks specified in the Validation Plan, using the Reference Standards and the verification routines built into the vision defect inspection module. Licensor shall provide written work instructions for those checks as part of the Documentation for Licensee's configuration.

### 6.2 Periodic Calibration

Licensor shall perform a full Calibration of each inspection station once in each calendar quarter, and after any repair or replacement of a camera, lens or light source. Periodic Calibration shall be scheduled in accordance with Section 8.1 of the Service Level Schedule and, where it requires downtime of a Critical Function, shall be treated as Planned Maintenance. Licensor shall record the results of each periodic Calibration and provide a copy to Licensee's Quality Lead within five (5) Business Days.

### 6.3 Reference Standards

Licensee shall store the Reference Standards at each Licensed Site under the conditions specified in the Validation Plan. Licensor shall verify the condition of the Reference Standards at each periodic Calibration and shall advise Licensee if any Reference Standard requires replacement. Replacement Reference Standards shall be verified against the original specification before use.

### 6.4 Out-of-Tolerance Results

If a Calibration check shows that an inspection station is outside the Calibration tolerances, Licensee's quality personnel shall follow the out-of-tolerance procedure in the Validation Plan. This includes determining which rolls were inspected since the last satisfactory check. Licensee may log an Incident under Section 6.1 of the Service Level Schedule, and the Severity Level shall be assigned in accordance with Section 4 of the Service Level Schedule. Licensor shall assist Licensee in assessing the effect of the out-of-tolerance condition on the inspection results.

### 6.5 Performance Monitoring

Licensee shall monitor the performance of each inspection station during production, including the rate at which rolls are flagged, the distribution of defect types and the results of any manual re-inspection. Licensee's Quality Lead may provide monitoring data to Licensor's Quality Lead at any time. If monitoring indicates that the Detection Rate or False-Reject Rate for a Product Family may no longer meet the Acceptance Criteria, the parties shall investigate under Section 9.

### 6.6 Annual Performance Verification

Once in each year of the Term, the parties shall repeat the challenge run described in Section 5.4(a) for each Product Family at each inspection station, at a time agreed by the Quality Leads. The results shall be recorded in a short performance verification report prepared by Licensor.

## 7. CHANGE CONTROL AND REVALIDATION

### 7.1 Notice of Licensor Changes

Licensor shall give Licensee written notice of every Change it proposes to make. For Updates, the release notes required by Section 8.4 of the Service Level Schedule shall identify any change that affects the vision defect inspection module, any Defect Model, or the reporting export described in Special Term S-2(c) of Order Form No. 1. For Changes other than Updates, notice shall be given at least ten (10) Business Days before the Change is made, except for emergency maintenance under Section 8.3 of the Service Level Schedule.

### 7.2 Change Assessment

For each Licensor Change, Licensor shall prepare a written change assessment. The assessment shall describe the Change, its expected effect on detection, classification, false-reject performance and defect reporting, and the extent of Revalidation that Licensor recommends. Licensee's Quality Lead shall approve the assessment or require additional Revalidation within five (5) Business Days after receipt.

### 7.3 Licensee Changes

Licensee shall assess each Change it proposes to make, including the introduction of a new Product Family, a change to the construction or finish of an existing Product Family, or a change to an inspection station's hardware or position. Licensee may consult Licensor's Quality Lead on the assessment. Where a Licensee Change requires work by Licensor, such as training a new Defect Model or reconfiguring an inspection station, that work shall be agreed as a change request under Section 3.7 of the Agreement, unless it falls within the Support Services.

### 7.4 Revalidation

The extent of Revalidation shall be determined by the approved change assessment. It may range from a challenge run for the affected Product Families to a full repetition of IQ, OQ and PQ. No Change that requires Revalidation shall be used in Live Production at an inspection station until the Revalidation has been completed and the results approved by Licensee's Quality Lead.

### 7.5 Testing Environment

Licensor shall make each Update available in Licensee's test environment as provided in Section 8.4 of the Service Level Schedule, so that Revalidation can be carried out before installation in Live Production. Licensee's right to defer installation of a non-security Update under that Section applies to any period needed for Revalidation.

### 7.6 Defect Model Versions

Licensor shall maintain version control over each Defect Model, and shall record for each version the training data used, the date it was created, the person who approved it and the Validation Report or Revalidation results that support it. Licensee may require that a prior validated version of a Defect Model be restored at any time. Following the transfer of administration of the Defect Models to Licensee's quality team in Phase 3, as described in Item 11 of the Commercial Terms, Licensee shall maintain that version control and Licensor shall support it as part of the Support Services.

## 8. RECORDS AND DOCUMENTATION

### 8.1 Validation Records

Licensor shall keep complete records of all validation, Calibration, change assessment and Revalidation activities it performs under this Quality Agreement, including raw test data, images and signed protocols. Licensor shall provide copies of those records to Licensee on completion of each activity, in a commonly used electronic format.

### 8.2 Retention

Each party shall retain the records it holds under this Quality Agreement for the Term and for at least five (5) years afterwards, or any longer period required by Licensee's customer quality requirements and notified to Licensor in writing. Records held by Licensor that contain Licensee Data shall be returned and deleted in accordance with Section 6.5 of the Agreement at the end of the retention period, or earlier at Licensee's request once Licensee has received a copy.

### 8.3 Electronic Records

The vision defect inspection module shall maintain an audit trail of all changes to Defect Models, inspection thresholds, Calibration settings and user permissions. The audit trail shall record the user, the date and time, and the previous and new values. Users shall not be able to edit or delete the audit trail. User identity for these purposes shall be established through the operator log-in module.

### 8.4 Traceability

For each roll inspected, the vision defect inspection module shall record the inspection station, the Product Family, the version of the Defect Model applied, the date and time of the most recent satisfactory Calibration check, and the defects detected. Those records shall be retrievable by roll identifier.

## 9. DEVIATIONS AND CAPA

### 9.1 Reporting Deviations

Each party shall report to the other party's Quality Lead any Deviation it identifies that affects, or may affect, an inspection station or a Defect Model. Deviations that indicate a Critical Function is producing materially incorrect results in Live Production shall also be logged as Incidents under the Service Level Schedule.

### 9.2 Investigation

The Quality Leads shall agree, within two (2) Business Days after a Deviation is reported, which party is responsible for investigating it, or whether the investigation will be joint. Investigations of Deviations that arise from the Licensed Software, a Licensor Change or a Defect Model configured by Licensor shall be led by Licensor. The investigating party shall document the Deviation, its root cause and its effect on inspection results already produced.

### 9.3 Corrective and Preventive Actions

For each Deviation that has a confirmed root cause, the responsible party shall propose a CAPA, with target dates, for approval by Licensee's Quality Lead. Where a Deviation is also a Severity 1 Incident, or a recurring Severity 2 Incident, the root cause analysis delivered under Section 6.5 of the Service Level Schedule may serve as the investigation report, provided it contains the information required by Section 9.2.

### 9.4 Effectiveness Checks

The responsible party shall verify the effectiveness of each CAPA after it has been implemented, by the method stated in the CAPA. Licensee's Quality Lead shall close the CAPA once effectiveness has been confirmed.

### 9.5 Customer Complaints

If Licensee receives a customer complaint about a defect that the vision defect inspection module failed to detect or wrongly classified, Licensee may refer the complaint to Licensor's Quality Lead. Licensor shall assist Licensee in investigating the complaint, including by reviewing the images and inspection records for the affected rolls, and shall provide its findings within ten (10) Business Days after referral.

## 10. AUDITS AND CUSTOMER REQUIREMENTS

### 10.1 Quality Audits

Licensee, its auditors and its customers' quality auditors may review Licensor's compliance with this Quality Agreement. Licensor shall cooperate with those reviews in accordance with Section 14.3 of the Agreement. On-site reviews of Licensor's facilities shall take place no more than once in any twelve-month period, on at least thirty (30) days' prior written notice, during normal business hours, except where a review is reasonably required to investigate a Deviation that has affected product delivered to a Licensee customer.

### 10.2 Customer Certifications

Licensor shall provide Licensee with the information, records and statements reasonably required for Licensee to maintain its quality management system certifications and to meet its customers' quality requirements relating to automated inspection, including information about the validation status and change history of each inspection station.

### 10.3 Findings

Licensor shall respond in writing to any finding of a review under Section 10.1 that relates to its obligations under this Quality Agreement within twenty (20) Business Days, and shall implement any resulting CAPA in accordance with Section 9.

## 11. QUALITY REVIEWS

### 11.1 Quality Review Meetings

The Quality Leads shall meet quarterly, by video conference or in person, to review the validation status of each inspection station, the results of Calibration, open Deviations and CAPAs, pending Changes and Revalidation, and any customer complaints referred under Section 9.5. The Quality Leads may combine these meetings with the service review meetings held under Section 13.2 of the Service Level Schedule.

### 11.2 Annual Quality Review

Once in each year of the Term, at a quarterly quality review meeting, the parties shall review this Quality Agreement, the Acceptance Criteria and the Defect Catalogues in light of production experience, customer requirements and any changes to the Licensed Software or the Licensed Sites. Any agreed change to the Acceptance Criteria or a Defect Catalogue shall be made by updating the Validation Plan in accordance with Section 4.5. Any other change to this Quality Agreement shall be made in accordance with Section 12.1.

### 11.3 Escalation

Any disagreement between the Quality Leads that they cannot resolve within ten (10) Business Days may be escalated by either party under Section 16.2 of the Agreement.

## 12. GENERAL

### 12.1 Amendment

This Quality Agreement may be amended only in accordance with Section 17.4 of the Agreement. Updates to a Validation Plan approved under Section 4.5 do not require an amendment to this Quality Agreement.

### 12.2 Confidentiality

Validation Plans, Validation Reports, Challenge Sets, Defect Catalogues, Defect Models, Calibration records and all other records prepared under this Quality Agreement that contain or are derived from Licensee Data are Licensee's Confidential Information and are subject to Section 8 of the Agreement. Licensor's use of them is subject to Section 6.1 of the Agreement.

### 12.3 Notices

Operational communications under this Quality Agreement, including Validation Plans, Validation Reports, change assessments, Deviation reports and approvals, may be given by email between the Quality Leads. Notices of objection to a Validation Report and notices of escalation shall also be given in accordance with Section 17.1 of the Agreement.

### 12.4 Counterparts

This Quality Agreement may be executed in counterparts and signed electronically, in accordance with Section 17.14 of the Agreement.

## 13. SIGNATURES

The parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Date.

**VOSAND SYSTEMS LLC**

By: ______________________________
Name: Marcus D. Ellery
Title: Chief Executive Officer
Date: March 2, 2026

**NAILUS TECHNICAL FABRICS, INC.**

By: ______________________________
Name: Renata K. Whitlow
Title: Chief Operating Officer
Date: March 2, 2026