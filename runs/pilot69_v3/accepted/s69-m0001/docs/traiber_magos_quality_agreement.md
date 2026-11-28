# QUALITY AGREEMENT

This Quality Agreement (this "**Quality Agreement**") is entered into as of July 1, 2026 (the "**Quality Agreement Effective Date**") by and between:

**Magos Controls, Inc.**, a Delaware corporation with its principal place of business at 2200 Meridian Park Drive, Suite 400, Wilmington, Delaware 19801 ("**Licensor**"); and

**Traiber Liquid Cooling Systems, Inc.**, a Delaware corporation with its principal place of business at 1475 Foundry Row, Allentown, Pennsylvania 18102 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## RECITALS

A. The Parties have entered into a Software License Agreement effective as of July 1, 2026 (the "**License Agreement**"), under which Licensor licenses its ThermaLogic Edge thermal-control software to Licensee for embedding in the controllers of Licensee Products.

B. Section 7.1 of the License Agreement provides that the Parties will enter into a quality agreement setting out their respective responsibilities for software quality management, release validation, change notification, defect tracking and corrective and preventive action.

C. This Quality Agreement is that quality agreement. The Parties enter into it to set out the operational quality procedures that support their obligations under the License Agreement.

NOW, THEREFORE, the Parties agree as follows.

## 1. PURPOSE AND SCOPE

1.1 **Purpose.** This Quality Agreement sets out the quality management responsibilities of each Party for the Licensed Software as integrated into Licensee Products. It covers the following activities:
- development and release of the Licensed Software and each Update;
- configuration and integration activities performed under a Statement of Work;
- change notification and control;
- defect reporting, tracking and resolution;
- corrective and preventive action;
- quality audits and records; and
- quality reviews between the Parties.

1.2 **Scope.** This Quality Agreement applies to each of the following:
- the Licensed Software, including each Update delivered during the Term;
- the deliverables Licensor provides under each Statement of Work; and
- Licensee's activities in loading, configuring, validating and shipping the Licensed Software in Licensee Products.

It does not apply to hardware components of Licensee Products, except as needed to describe the interfaces between that hardware and the Licensed Software.

1.3 **Relationship to the License Agreement.** This Quality Agreement forms part of the License Agreement and is governed by it. This Quality Agreement describes how the Parties will carry out the obligations in Sections 4, 6, 7 and 13 of the License Agreement. It does not create new commercial terms, fees or license rights.

## 2. DEFINITIONS

2.1 **Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the License Agreement. These include Affiliate, Documentation, Licensed Software, Licensee Data, Licensee Materials, Licensee Product, Service Level Schedule, Statement of Work, Term and Updates.

2.2 **Additional Definitions.** In this Quality Agreement:

(a) "**CAPA**" means a corrective and preventive action. This consists of a documented investigation of a Nonconformity, its root cause and the actions taken to correct it and to prevent it from recurring.

(b) "**Change**" means any modification to the Licensed Software, its build environment, its development toolchain, its supported controller platforms or its interfaces with Licensee Products. It also includes any modification to the processes Licensor uses to develop, test or release the Licensed Software.

(c) "**Defect**" means any failure of the Licensed Software to perform materially in accordance with the Documentation or the applicable specifications in a Statement of Work.

(d) "**Field Issue**" means a Defect or suspected Defect that is reported by a customer of Licensee, or that is observed in a Licensee Product after shipment.

(e) "**Nonconformity**" means any of the following:
- a Defect;
- a failure to follow a process required by this Quality Agreement; or
- a deviation from the release criteria in Section 5.

(f) "**Quality Representative**" means the individual each Party designates under Section 3.3.

(g) "**Release Package**" means the set of items Licensor delivers with each version or Update of the Licensed Software, as described in Section 5.4.

(h) "**Severity Level**" means the severity classification of a Defect under the Service Level Schedule.

## 3. QUALITY MANAGEMENT SYSTEMS

3.1 **Licensor Quality System.** Licensor shall maintain a documented quality management system covering the design, development, verification, release and maintenance of the Licensed Software. The system shall be consistent with ISO 9001 or an equivalent recognized standard.

Licensor's software lifecycle processes shall be consistent with IEC 62304 or ISO/IEC/IEEE 12207, as applicable to embedded control software. Licensor shall keep its quality system certification (if any) current and shall notify Licensee within thirty (30) days if any certification is suspended, withdrawn or not renewed.

3.2 **Licensee Quality System.** Licensee shall maintain a documented quality management system covering the integration, configuration, production loading, validation and field support of the Licensed Software in Licensee Products. The system shall be consistent with ISO 9001 or an equivalent recognized standard.

3.3 **Quality Representatives.** Each Party shall designate a Quality Representative and notify the other Party of the representative's name and contact details. Each Quality Representative shall:
- serve as the primary point of contact for quality matters under this Quality Agreement; and
- have authority to coordinate the Party's quality activities.

A Party may replace its Quality Representative by written notice to the other Party. The initial Quality Representatives are identified in Schedule A.

3.4 **Qualified Personnel.** Each Party shall ensure that personnel performing quality-related activities under this Quality Agreement are appropriately trained and qualified. Each Party shall maintain training records for those personnel.

## 4. ALLOCATION OF RESPONSIBILITIES

4.1 **Responsibilities Matrix.** The primary allocation of quality responsibilities between the Parties is set out below. "L" indicates Licensor, "T" indicates Licensee and "S" indicates a shared responsibility.

| Activity | Responsible |
|---|---|
| Software requirements, architecture and design of the Licensed Software | L |
| Source code development, code review and unit testing | L |
| Static analysis, vulnerability scanning and penetration testing | L |
| System-level verification of the Licensed Software on supported controller platforms | L |
| Preparation and delivery of Release Packages | L |
| Integration testing of the Licensed Software with Licensee Product hardware | S |
| Configuration of parameters and setpoints for Licensee Products | T |
| Production loading and end-of-line verification of the Licensed Software | T |
| Product safety certification testing of Licensee Products | T |
| Technical support for certification of Licensee Products | L |
| First-line customer support | T |
| Second-line and third-line support for the Licensed Software | L |
| Defect root-cause analysis for the Licensed Software | L |
| Field Issue triage and reporting to Licensor | T |
| CAPA for Nonconformities in the Licensed Software | L |
| CAPA for Nonconformities in Licensee integration or production processes | T |
| Quarterly quality reviews | S |

4.2 **Statements of Work.** A Statement of Work may assign quality responsibilities for specific integration activities in more detail. Where it does, the Parties shall perform those activities as described in the Statement of Work.

## 5. SOFTWARE DEVELOPMENT AND RELEASE VALIDATION

5.1 **Development Practices.** Licensor shall develop the Licensed Software and each Update in accordance with the secure software development practices described in Section 13.3 of the License Agreement. Those practices include:
- documented requirements;
- design review;
- peer code review;
- static and dynamic analysis;
- vulnerability scanning; and
- penetration testing of each major release.

5.2 **Verification.** Before releasing any version or Update, Licensor shall verify that the release meets its documented requirements. Verification shall include:
- regression testing of control functions;
- testing on each supported controller platform identified in the Documentation; and
- testing of the interfaces between the Licensed Software and Licensee Products, using the interface specifications that Licensee provides to Licensor.

5.3 **Release Criteria.** Licensor shall not release a version or Update to Licensee unless:
- all planned verification activities have been completed;
- no open Defect classified at the highest Severity Level remains unresolved, unless the Parties agree in writing on a documented workaround;
- all known open Defects are listed in the release notes; and
- Licensor's Quality Representative, or a designee, has approved the release in writing.

5.4 **Release Package.** Each Release Package shall include:
- the object code;
- release notes identifying all changes from the previous release, all resolved Defects and all known open Defects;
- a verification summary report;
- a software bill of materials identifying third-party and open source components and their versions;
- cryptographic hash values for the delivered files; and
- any updated Documentation.

5.5 **Licensee Validation.** Licensee may validate each Release Package on Licensee Product hardware before deploying it in production or in the field. Licensee shall notify Licensor promptly of any Defect identified during validation. If a Statement of Work includes acceptance procedures for a deliverable, those procedures apply in accordance with Section 3.4 of the License Agreement.

5.6 **Build Reproducibility.** Licensor shall maintain its build environment and toolchain under configuration control. Licensor shall be able to reproduce any released version of the Licensed Software for the period set out in Section 12.2.

## 6. CHANGE NOTIFICATION AND CONTROL

6.1 **Change Control.** Licensor shall evaluate, document and approve each Change under a documented change control procedure before implementing it. For each Change, the procedure shall include an assessment of its effect on:
- control behavior;
- safety functions;
- supported hardware platforms; and
- interfaces with Licensee Products.

6.2 **Notifiable Changes.** In accordance with Section 7.2 of the License Agreement, Licensor shall notify Licensee in writing not less than ninety (90) days before making any Change that would materially alter the control behavior, supported hardware platforms or interfaces of the Licensed Software with Licensee Products. Security fixes that must be released sooner to address an active vulnerability are an exception, and Licensor shall notify them as early as practicable.

Each notice shall describe:
- the Change;
- the reason for it;
- its expected effect on Licensee Products;
- the planned release date; and
- any validation Licensor recommends that Licensee perform.

6.3 **Process and Site Changes.** Licensor shall notify Licensee in writing not less than sixty (60) days before any of the following, to the extent they could affect the quality of the Licensed Software:
- relocating the principal development or build site for the Licensed Software;
- replacing a principal development toolchain or compiler; or
- engaging a new subcontractor to perform core development or verification of the Licensed Software.

6.4 **Licensee Changes.** Licensee shall notify Licensor in writing not less than sixty (60) days before any change to the controller hardware, communication interfaces or sensor configurations of Licensee Products that could affect the operation of the Licensed Software. This allows Licensor to assess the change and, where applicable, to confirm whether the modified platform will be supported.

6.5 **End-of-Support Notices.** Licensor shall notify Licensee of the planned end of support for any minor release in a manner consistent with Section 4.3 of the License Agreement.

## 7. DEFECT MANAGEMENT

7.1 **Defect Reporting.** Licensee shall report Defects and Field Issues to Licensor through the support channels described in the Service Level Schedule. Each report shall include, to the extent available:
- the affected version of the Licensed Software;
- the Licensee Product model and controller platform;
- a description of the observed behavior;
- relevant log and alarm data; and
- the conditions under which the Defect occurred.

7.2 **Severity Classification.** Each Defect shall be assigned a Severity Level in accordance with the Service Level Schedule. Licensor shall respond to and resolve Defects within the times stated in the Service Level Schedule for the applicable Severity Level.

7.3 **Defect Tracking.** Licensor shall maintain a defect tracking system that records each reported Defect. For each Defect, the system shall record:
- its Severity Level;
- its status;
- the assigned owner;
- the root cause once determined; and
- the release in which it is resolved.

Licensor shall provide Licensee with access to a report of all open and recently closed Defects relating to Licensee Products, updated at least weekly.

7.4 **Safety-Related Defects.** If either Party becomes aware of a Defect that has caused, or could reasonably cause, any of the outcomes listed below, that Party shall notify the other Party's Quality Representative within twenty-four (24) hours by telephone and email:
- loss of coolant flow;
- uncontrolled temperature excursion;
- failure of leak detection; or
- any other condition that could damage equipment served by a Licensee Product.

The Parties shall then cooperate in good faith to contain the issue and to determine whether field action is required.

7.5 **Vulnerabilities.** Licensor shall notify Licensee of vulnerabilities in the Licensed Software in accordance with Section 13.5 of the License Agreement. Licensor shall track each such vulnerability in the defect tracking system until it is resolved.

## 8. CORRECTIVE AND PREVENTIVE ACTION

8.1 **CAPA Trigger.** Licensor shall open a CAPA for each of the following:
- any Defect classified at either of the two highest Severity Levels;
- any safety-related Defect under Section 7.4;
- any recurring Defect; and
- any Nonconformity identified in an audit under Section 11.

Licensee may request that Licensor open a CAPA for any other Nonconformity in the Licensed Software. Licensor shall not unreasonably refuse that request.

8.2 **CAPA Content.** Each CAPA shall document:
- the Nonconformity;
- the investigation performed;
- the root cause;
- containment actions;
- corrective actions;
- preventive actions;
- responsible persons;
- target completion dates; and
- verification of effectiveness.

8.3 **CAPA Reports.** Licensor shall deliver to Licensee an initial CAPA report within ten (10) business days after opening a CAPA. Licensor shall then deliver status updates at least every thirty (30) days until the CAPA is closed. A CAPA may be closed only after its effectiveness has been verified.

8.4 **Licensee CAPA.** Licensee shall open and manage a CAPA under its own quality system for any Nonconformity attributable to Licensee's integration, configuration, production loading or field support processes. Licensee shall share a summary with Licensor where the Nonconformity relates to the Licensed Software.

## 9. FIELD ACTIONS AND ESCALATION

9.1 **Field Action Decisions.** Licensee is responsible for deciding whether to undertake any field action for Licensee Products. Field actions include:
- customer advisories;
- mandatory software updates; and
- product retrievals.

Licensor shall provide Licensee with timely technical information and analysis to support that decision.

9.2 **Support for Field Actions.** Where a field action relates to a Defect in the Licensed Software, Licensor shall cooperate with Licensee by doing the following:
- preparing and validating a corrective Update;
- providing technical content for customer communications; and
- making engineering personnel available to Licensee's support teams, as reasonably required.

9.3 **Escalation.** If either Party's Quality Representative considers that a quality matter is not being addressed adequately, that representative may escalate it to the Parties' program managers. If the matter remains unresolved, either Party may refer it for resolution under the dispute escalation procedure in Section 16.3 of the License Agreement.

## 10. CONFIGURATION MANAGEMENT AND TRACEABILITY

10.1 **Version Identification.** Licensor shall assign a unique version identifier to each release of the Licensed Software. The identifier shall be readable from the controller through the diagnostic interfaces described in the Documentation.

10.2 **Licensee Traceability.** Licensee shall maintain records that link each Licensee Product to the following:
- its serial number;
- the version of the Licensed Software loaded on it;
- the configuration file version applied; and
- the date of production loading.

Licensee shall also record each subsequent field update applied by or for Licensee.

10.3 **Configuration Files.** Licensee shall maintain each Licensee Product configuration file under version control and shall retain the records of its approval. If Licensor prepares or reviews a configuration file under a Statement of Work, Licensor shall record the file version it delivered or reviewed.

10.4 **Integrity Verification.** Licensee shall verify the cryptographic hash values supplied in each Release Package before loading the Licensed Software into production. Licensee shall not load any file whose hash value does not match.

## 11. AUDITS

11.1 **Quality Audits by Licensee.** Licensee may audit Licensor's quality management system, development processes and records relating to the Licensed Software, subject to the following conditions:
- the audit takes place not more than once in any twelve (12) month period;
- Licensee gives not less than thirty (30) days' written notice;
- the audit takes place during Licensor's normal business hours; and
- the audit lasts no more than two (2) consecutive business days.

Licensee may conduct an additional audit for cause following any of the following:
- a safety-related Defect under Section 7.4;
- repeated failure to meet release criteria; or
- a CAPA that is not closed by its target date.

For an audit for cause, Licensee shall give not less than ten (10) business days' notice.

11.2 **Conduct of Audits.** Audits may be performed by Licensee personnel or by an independent auditor engaged by Licensee. Any auditor shall be bound by confidentiality obligations consistent with Section 12 of the License Agreement. Licensor may require that source code be reviewed only at Licensor's premises and in the presence of Licensor personnel.

11.3 **Audit Findings.** Licensee shall provide Licensor with a written audit report within thirty (30) days after an audit. Licensor shall respond with a CAPA plan for each finding within thirty (30) days after receiving the report.

11.4 **Subcontractor Audits.** Licensor shall audit, or obtain audit reports for, each subcontractor that performs core development or verification of the Licensed Software. Licensor shall make audit summaries available to Licensee on request.

11.5 **Costs.** Each Party bears its own costs in connection with audits under this Section 11.

## 12. RECORDS AND DOCUMENTATION

12.1 **Quality Records.** Each Party shall maintain complete and accurate records of the quality activities it performs under this Quality Agreement. These include:
- verification and validation records;
- release approvals;
- change control records;
- defect and CAPA records;
- training records; and
- audit reports.

12.2 **Retention.** Each Party shall retain its quality records relating to the Licensed Software for the longer of:
- the Term plus seven (7) years; and
- any longer period required by applicable law or by a certification body for Licensee Products.

Licensor shall retain the source code, build environment and verification records for each released version for the same period.

12.3 **Access.** Each Party shall make relevant quality records available to the other Party on reasonable request. Such records may be needed to support Defect investigations, CAPA, audits, certification activities or regulatory inquiries relating to Licensee Products.

12.4 **Confidentiality.** All records, reports and information exchanged under this Quality Agreement are Confidential Information of the disclosing Party under Section 12 of the License Agreement. Licensee Data included in any record is subject to Section 13 of the License Agreement.

## 13. CERTIFICATION AND REGULATORY SUPPORT

13.1 **Certification Support.** In accordance with Section 7.3 of the License Agreement, Licensor shall provide technical documentation, test evidence and declarations reasonably required by certification bodies in connection with product safety certifications and listings for Licensee Products that incorporate the Licensed Software. These may include, as applicable, certifications under UL 60730-1 and the IEC 61508 series.

13.2 **Certification Changes.** Licensor shall notify Licensee promptly if a Change could affect the validity of any certification of Licensee Products that Licensee has identified to Licensor in writing. Licensor shall cooperate with Licensee in any recertification activities required as a result.

13.3 **Regulatory Inquiries.** Each Party shall notify the other Party promptly of any inquiry from a governmental authority or certification body that concerns the quality or safety of the Licensed Software as integrated in Licensee Products. The Parties shall cooperate in responding to the inquiry.

## 14. QUALITY REVIEWS AND METRICS

14.1 **Quarterly Reviews.** In accordance with Section 7.4 of the License Agreement, the Quality Representatives shall meet at least quarterly, in person or by video conference. At each meeting they shall review:
- defect trends;
- field performance;
- open CAPAs;
- upcoming Changes;
- audit findings; and
- the metrics in Section 14.2.

The Party hosting each meeting shall circulate written minutes within ten (10) business days after the meeting.

14.2 **Quality Metrics.** Licensor shall report the following metrics for each quarter at each quarterly review:
- the number of Defects reported, by Severity Level;
- the number of Defects resolved;
- the number of open Defects and their age;
- the number of CAPAs opened and closed;
- the number of releases delivered; and
- the number of releases rejected or withdrawn after delivery.

Licensee shall report, for the same quarter:
- the number of Field Issues reported by its customers that relate to the Licensed Software; and
- any production loading failures.

14.3 **Relationship to Service Levels.** The service level reporting under Section 6.3 of the License Agreement and the Service Level Schedule continues to apply. The quality metrics in this Section 14 are for quality management purposes and are in addition to that service level reporting.

14.4 **Annual Review of this Quality Agreement.** The Parties shall review this Quality Agreement at least once in each contract year to determine whether any updates are required. Any update shall be made in accordance with Section 15.3.

## 15. TERM AND AMENDMENT

15.1 **Term.** This Quality Agreement commences on the Quality Agreement Effective Date. It continues for so long as the License Agreement remains in effect, including during any Wind-Down Period under Section 14.7 of the License Agreement.

15.2 **Survival.** Sections 12.2, 12.3 and 12.4 survive termination or expiration of this Quality Agreement for the retention period stated in Section 12.2.

15.3 **Amendment.** This Quality Agreement may be amended only by a written instrument signed by authorized representatives of both Parties. The Quality Representatives may update Schedule A by exchanging written notices.

## 16. GENERAL

16.1 **Governing Law and Disputes.** This Quality Agreement is governed by the laws of the State of Delaware, in accordance with Section 16.1 of the License Agreement. Disputes under this Quality Agreement shall be resolved in accordance with Sections 16.2 and 16.3 of the License Agreement.

16.2 **Notices.** Routine quality communications may be exchanged between the Quality Representatives by email. Formal notices under this Quality Agreement shall be given in accordance with Section 16.5 of the License Agreement, with a copy to the other Party's Quality Representative.

16.3 **Counterparts.** This Quality Agreement may be executed in counterparts and by electronic signature. Each counterpart is deemed an original, and all counterparts together constitute one instrument.

---

## SCHEDULE A: QUALITY REPRESENTATIVES

**Licensor Quality Representative**
Name: Priya N. Valdrane
Title: Director, Software Quality Assurance
Email: quality@magoscontrols.com
Telephone: (302) 555-0148

**Licensee Quality Representative**
Name: Marcus T. Hollowell
Title: Senior Manager, Supplier Quality
Email: supplierquality@traiber.com
Telephone: (610) 555-0193

---

## SIGNATURE PAGE

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Effective Date.

**MAGOS CONTROLS, INC.**

By: ______________________________
Name: Daniel R. Ostrander
Title: Chief Executive Officer
Date: June 26, 2026

**TRAIBER LIQUID COOLING SYSTEMS, INC.**

By: ______________________________
Name: Helena V. Marcotte
Title: President and Chief Executive Officer
Date: June 29, 2026