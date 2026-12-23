# QUALITY AGREEMENT

**to the Software License Agreement dated March 16, 2026 between Noutor Systems, LLC and Kovound Orthopedics, Inc.**

| | |
|---|---|
| **Document Number** | KOV-SQ-QA-0147 |
| **Revision** | A |
| **Effective Date** | March 16, 2026 |
| **Supplier** | Noutor Systems, LLC, 1200 Commerce Parkway, Suite 400, Wilmington, Delaware 19801 |
| **Supplied Product** | Noutor TraceForge MES manufacturing execution and UDI traceability platform and related services |
| **Kovound Site** | Kovound Warsaw Knee Implant Facility, 3500 Lakeview Drive, Warsaw, Indiana 46580 |
| **Supplier Classification** | Critical supplier: software used in production, labeling and quality system records |

This Quality Agreement (this "**Quality Agreement**") is entered into as of March 16, 2026 by and between **Noutor Systems, LLC**, a Delaware limited liability company ("**Licensor**" or "**Noutor**"), and **Kovound Orthopedics, Inc.**, a Delaware corporation ("**Licensee**" or "**Kovound**"). Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## 1. PURPOSE AND SCOPE

**1.1 Purpose.** This Quality Agreement is the Quality Agreement referred to in Sections 1.1 and 16.1 of the Software License Agreement dated as of March 16, 2026 between the Parties (the "**Agreement**"). It defines the Parties' respective responsibilities for quality matters relating to the Software as used in Licensee's regulated manufacturing operations, including:

(a) supplier qualification and ongoing supplier monitoring;

(b) software development and release quality;

(c) validation support;

(d) change control;

(e) complaint, nonconformance and corrective and preventive action handling;

(f) audits and regulatory inspections; and

(g) records and record retention.

**1.2 Scope.** This Quality Agreement applies to the Software, the Documentation, the Updates, the Deliverables, the Hosted Environment and the Professional Services and Support Services provided by Licensor at or for the Licensed Facilities. It applies to the production, validation and test environments described in the Order Form.

**1.3 Regulatory Context.** Licensee is a manufacturer of finished medical devices and is subject to the Federal Food, Drug, and Cosmetic Act, 21 C.F.R. Part 820 (including the requirements of ISO 13485:2016 as incorporated by reference in that Part), 21 C.F.R. Part 11, 21 C.F.R. Part 801 and 21 C.F.R. Part 830. The Software is used by Licensee to create and maintain device history records, lot and serial genealogy, UDI data and labeling records. Licensee therefore treats the Software as computerized system software used in the production and quality system, subject to validation for its intended use, and treats Licensor as a supplier of a purchased product and service under Licensee's purchasing controls.

**1.4 Responsibility of Licensee.** Licensee retains ultimate responsibility, as the manufacturer, for the quality, safety and regulatory compliance of its medical devices and for the validation of the Software for its intended use within Licensee's quality system, consistent with Sections 5.8 and 9.5 of the Agreement. Licensor is responsible for the quality of the Software and services it provides and for performing the activities assigned to it in this Quality Agreement.

## 2. DEFINITIONS

**2.1 Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement or the Service Level Schedule. In this Quality Agreement:

"**CAPA**" means corrective and preventive action.

"**Change**" means any modification to the Software, the Hosted Environment, Licensor's software development lifecycle or quality management system, the location or identity of any Subprocessor or subcontractor performing services, or any other matter listed in Section 6.2, that could affect the form, fit, function, performance, data integrity or validated state of the Software as used by Licensee.

"**Critical Change**" means a Change described in Section 6.6 of the Agreement, being a change to the Software that removes or materially alters any functionality used by Licensee in its validated production environment.

"**Nonconformance**" means any failure of the Software, a Deliverable or a service provided by Licensor to meet the Documentation, an approved specification, the requirements of this Quality Agreement or Applicable Law.

"**Quality Contact**" means the individual designated by a Party under Section 3.1.

"**Quality Event**" means any Nonconformance, Incident classified as Priority 1 or Priority 2 under the Service Level Schedule, Security Incident, complaint, audit finding or other event that has or may have an effect on the integrity of Licensee Data, the accuracy of labeling, the validated state of the Software or Licensee's regulatory compliance.

"**SDLC**" means Licensor's documented software development lifecycle procedures.

**2.2 Interpretation.** Section 1.2 of the Agreement applies to this Quality Agreement.

## 3. QUALITY CONTACTS AND GOVERNANCE

**3.1 Quality Contacts.** Each Party shall designate a Quality Contact responsible for administering this Quality Agreement. The initial Quality Contacts are:

| Party | Quality Contact |
|---|---|
| Licensor | Director, Quality and Compliance |
| Licensee | Director, Supplier Quality |

Either Party may change its Quality Contact by written notice to the other Party's Quality Contact.

**3.2 Communication.** Routine quality communications may be exchanged between the Quality Contacts by email or through the support portal. Notifications of Quality Events, Critical Changes, regulatory inspections and audit findings shall be made in writing to the other Party's Quality Contact, and formal notices shall also be given in accordance with Section 18.1 of the Agreement where this Quality Agreement so requires.

**3.3 Quality Reviews.** The Quality Contacts, or their delegates, shall meet at least twice in each calendar year to review:

(a) open Quality Events, Nonconformances and CAPAs;

(b) Changes implemented or planned since the previous review;

(c) audit results and the status of any audit observations;

(d) trends in Incidents and root cause analyses delivered under Section 5.5 of the Service Level Schedule; and

(e) the status of Licensor's quality management system certifications.

Where practicable, quality reviews may be held together with a quarterly service review under Section 11.2 of the Service Level Schedule. Licensor shall prepare and circulate minutes within five (5) Business Days after each review.

**3.4 Responsibility Matrix.** The allocation of responsibilities between the Parties is summarized in Appendix A. Where Appendix A and the body of this Quality Agreement differ in detail, the body of this Quality Agreement shall be read as the more specific statement of the relevant responsibility.

## 4. SUPPLIER QUALIFICATION AND QUALITY SYSTEM

**4.1 Qualification.** Licensee has qualified Licensor as an approved supplier following an on-site and remote quality and security audit of Licensor and a review of Licensor's SOC 2 Type II report, as contemplated by the term sheet process preceding the Agreement. Licensee shall maintain Licensor on its approved supplier list in accordance with Licensee's supplier management procedures, subject to ongoing monitoring under this Section 4.

**4.2 Licensor Quality Management System.** Licensor shall establish, document, implement and maintain a quality management system for the design, development, testing, release, hosting and support of the Software. Licensor's quality management system shall be certified to ISO 9001:2015 by an accredited certification body, and Licensor's software development and maintenance processes shall be consistent with the principles of IEC 62304 and ISO/IEC/IEEE 12207 as applicable to non-device software used in medical device manufacturing. Licensor shall maintain its certification throughout the Term and shall notify Licensee in writing within ten (10) Business Days of any suspension, withdrawal, major nonconformity or material change in the scope of that certification.

**4.3 Information Security.** Licensor's information security program is governed by Section 13 of the Agreement and the DPA. Licensor shall provide Licensee with the reports and assessments referred to in Section 13.2 of the Agreement as part of Licensee's ongoing supplier monitoring.

**4.4 Supplier Monitoring.** Licensee may monitor Licensor's performance using criteria that include:

(a) service level performance reported under Section 11.1 of the Service Level Schedule;

(b) the number, severity and timeliness of closure of Nonconformances and CAPAs;

(c) audit outcomes; and

(d) the timeliness and completeness of change notifications under Section 6.

Licensee shall share its annual supplier scorecard for Licensor with Licensor's Quality Contact and the Parties shall discuss it at the next quality review.

**4.5 Subcontractors.** Licensor shall ensure that any subcontractor or Subprocessor that performs Professional Services, Support Services or hosting activities affecting the Software is subject to controls appropriate to the activity performed, consistent with Section 15.1 of the Agreement and Section 6 of the DPA. Licensor remains responsible for the quality of work performed by its subcontractors.

**4.6 Personnel and Training.** Licensor shall ensure that its personnel who develop, test, release, support or host the Software, or who perform Professional Services for Licensee, are trained on Licensor's SDLC, on the quality and regulatory requirements relevant to their role and on good documentation practices. Licensor shall maintain training records for those personnel and make them available to Licensee during audits.

## 5. SOFTWARE DEVELOPMENT, RELEASE AND VALIDATION SUPPORT

**5.1 Development Controls.** Licensor shall develop and maintain the Software under its SDLC. The SDLC shall include, at a minimum:

(a) documented requirements and design specifications;

(b) risk assessment of functions that create, modify or maintain device history records, UDI data, labeling content, electronic signatures or audit trails;

(c) source code management and version control;

(d) code review and static analysis;

(e) documented unit, integration and system testing, with traceability from requirements to test results;

(f) defect tracking and resolution; and

(g) formal release approval by Licensor's quality function before any release is made available to Licensee.

**5.2 Part 11 Functions.** Licensor shall design, test and maintain the Software's electronic record, audit trail and electronic signature functions so that, when configured and used in accordance with the Documentation, they support Licensee's compliance with 21 C.F.R. Part 11, consistent with Section 9.5 of the Agreement. Licensor shall document in the validation documentation package how each applicable requirement of 21 C.F.R. Part 11 is addressed by the Software or is to be addressed by Licensee's procedural controls.

**5.3 Validation Documentation Package.** Licensor shall provide the validation documentation package required by Section 5.8 of the Agreement for the initial release deployed at each Licensed Facility and for each subsequent major release. The package shall include:

(a) the user and functional requirements specifications;

(b) the requirements traceability matrix;

(c) Licensor's system test protocols and executed test results, or a summary report with access to the full results during audit;

(d) installation and configuration specifications for the Hosted Environment;

(e) a list of known defects open at release, with risk assessment and any Workarounds; and

(f) the release certificate signed by Licensor's quality function.

**5.4 Validation Support.** Licensor shall support Licensee's installation, operational and performance qualification activities as described in Section 4.1(f) of the Order Form. Licensee shall be responsible for preparing, approving and executing its validation protocols, for approving its validation reports and for determining the validated state of the Software within its quality system. Licensor shall correct, in accordance with the Service Level Schedule, any deviation identified during qualification that is attributable to the Software.

**5.5 Configuration Management.** Licensor shall maintain a configuration record for each of Licensee's environments identifying the release, patch level, configuration settings and infrastructure components deployed. Licensor shall not change the configuration of Licensee's production or validation environment except in accordance with Section 6. Licensor shall provide Licensee with the current configuration record on request and following each deployment.

**5.6 Label and UDI Content.** Licensee is responsible for the content of all labels, label templates and UDI data configured in the Software, including the device identifiers, production identifiers and GUDID data elements, and for their approval under Licensee's labeling controls. Licensor is responsible for ensuring that the Software prints, encodes, verifies and records that content accurately as configured and in accordance with the Documentation.

## 6. CHANGE CONTROL

**6.1 Licensee Control of Production Deployment.** Consistent with Section 6.2 of the Agreement, Licensee controls when an Update is deployed in its validated production environment. Licensor shall not deploy any Update, patch or configuration change to Licensee's production environment without Licensee's prior written approval through Licensee's change control process, except for Emergency Maintenance under Section 6.4 of the Service Level Schedule, which shall be followed by a change record submitted to Licensee within two (2) Business Days.

**6.2 Changes Requiring Notification.** Licensor shall notify Licensee in writing of the following Changes before implementation:

(a) any Update intended for deployment in Licensee's validation or production environment;

(b) any change to the Hosted Environment infrastructure, operating system, database platform or hosting location;

(c) any change to the location from which Support Services or hosting are performed, subject to Section 10.1 of the DPA;

(d) any new or replacement Subprocessor, in accordance with Section 6.2 of the DPA;

(e) any material change to Licensor's SDLC, release procedures or quality management system; and

(f) any Critical Change.

**6.3 Notice Periods.** Licensor shall give the notice required by Section 6.2:

(a) for a Critical Change, at least ninety (90) days before the change takes effect, as required by Section 6.6 of the Agreement;

(b) for a major release, at least sixty (60) days before the release is made available for deployment;

(c) for changes under Section 6.2(b), (c) and (e), at least thirty (30) days before implementation; and

(d) for minor releases, maintenance releases and patches, at least ten (10) Business Days before the release is made available for deployment, or such shorter period as is reasonable for a patch that corrects a Priority 1 Incident or a security vulnerability.

**6.4 Content of Change Notifications.** Each change notification shall include the release notes and change impact assessment required by Section 6.2 of the Agreement and shall:

(a) describe the Change and the reason for it;

(b) identify the functions, data structures, interfaces and Documentation affected;

(c) identify any effect on electronic records, audit trails, electronic signatures, labeling or UDI functions;

(d) provide Licensor's risk assessment and recommended scope of regression testing; and

(e) identify any corresponding update to the validation documentation package.

**6.5 Licensee Assessment.** Licensee shall assess each Change under its change control and computer system validation procedures. Licensor shall respond within five (5) Business Days to reasonable questions from Licensee about a Change and shall make knowledgeable personnel available for that purpose.

**6.6 Licensee-Initiated Changes.** Changes to configuration, routings, work instructions, label templates, master data or interfaces requested by Licensee shall be raised under Licensee's change control process and, where they require Professional Services, under Section 4.6 of the Order Form. Licensor shall perform configuration changes in the validation environment first and shall not promote them to production without Licensee's written approval.

**6.7 Supported Releases.** Licensor's obligation to support the current release and the immediately preceding major release, and the notice to be given before a major release ceases to be supported, are set out in Section 6.2 of the Agreement and Section 2.3 of the Service Level Schedule.

## 7. QUALITY EVENTS, NONCONFORMANCES AND CAPA

**7.1 Notification of Quality Events.** Licensor shall notify Licensee's Quality Contact of any Quality Event of which Licensor becomes aware:

(a) for a Security Incident, within the time required by Section 13.4 of the Agreement and Section 5.1 of the DPA;

(b) for any Quality Event that has caused or may have caused inaccurate, incomplete or lost device history records, lot or serial data, UDI data or labeling records, or the printing or release of an incorrect label, within twenty-four (24) hours; and

(c) for any other Quality Event, within five (5) Business Days.

Incidents reported by Licensee to the Support Desk under Section 3 of the Service Level Schedule do not require separate notification by Licensor under this Section 7.1, but Licensor shall identify in the relevant ticket any Incident that Licensor considers to be a Quality Event.

**7.2 Defects Affecting Other Customers.** If Licensor identifies a defect in a release of the Software deployed for Licensee that affects data integrity, labeling, UDI, audit trail or electronic signature functions, Licensor shall notify Licensee within the time in Section 7.1(b), whether the defect was first reported by Licensee, another customer or Licensor's own testing, without disclosing the identity or Confidential Information of any other customer.

**7.3 Investigation.** Licensor shall investigate each Nonconformance and Quality Event attributable to the Software, the Hosted Environment or Licensor's services. For each Priority 1 Incident, the root cause analysis required by Section 5.5 of the Service Level Schedule satisfies the investigation report requirement of this Section 7.3. For other Quality Events, Licensor shall provide a written investigation summary within twenty (20) Business Days after notification, describing the cause, the Licensee Data and functions affected and the proposed corrective and preventive actions.

**7.4 Data Impact Assessment.** Where a Quality Event may have affected Licensee Data, Licensor shall assist Licensee in identifying the affected records, lots, serial numbers and time period, including by providing database queries, audit trail extracts and system logs reasonably requested by Licensee. Licensee shall determine whether any product, record or labeling action is required under its quality system, including any correction or removal reportable under 21 C.F.R. Part 806.

**7.5 CAPA.** Licensor shall implement corrective and preventive actions for Nonconformances and Quality Events attributable to Licensor under its own CAPA procedures. Where a Quality Event results in a CAPA opened in Licensee's quality system, Licensor shall cooperate with that CAPA, provide the information reasonably required to complete it and confirm in writing the implementation and verification of the actions assigned to Licensor. Licensor shall track each CAPA to closure and report its status at each quality review under Section 3.3.

**7.6 Complaints.** Licensor shall forward to Licensee within two (2) Business Days any complaint or report that Licensor receives relating to a Kovound medical device, including any report from a hospital, surgeon, distributor or patient that identifies a Kovound product. Licensor shall not investigate or respond to such a complaint other than to acknowledge receipt and refer the complainant to Licensee. Licensee is solely responsible for complaint handling, medical device reporting and any field action relating to its devices.

## 8. AUDITS AND REGULATORY INSPECTIONS

**8.1 Licensee Audits.** In accordance with Section 16.2 of the Agreement, Licensee, or a qualified third-party auditor appointed by Licensee and bound by confidentiality obligations, may audit Licensor's development, quality and security practices relating to the Software:

(a) once in any twelve (12) month period, on at least thirty (30) days' prior written notice;

(b) on reasonable notice following a Quality Event described in Section 7.1(b) or a Critical Change; and

(c) at any time a Governmental Authority requires it.

**8.2 Conduct of Audits.** Audits shall be conducted during normal business hours and in a manner that does not unreasonably interfere with Licensor's operations. Licensor shall provide access to its relevant facilities, personnel, procedures, records, SDLC documentation, test records, training records and CAPA records. Licensor may require that Licensee review source code and confidential information of other customers only in redacted form or under supervision. Where possible, the Parties shall coordinate audits under this Section 8 with audits under Section 8.2 of the DPA so that a single audit covers both.

**8.3 Audit Findings.** Licensee shall provide Licensor with a written audit report within thirty (30) days after the close of the audit. Licensor shall respond in writing within thirty (30) days after receipt of the report with a corrective action plan for each observation, including responsible persons and target dates. Licensor shall implement the plan and report progress at each quality review until all observations are closed.

**8.4 Regulatory Inspections of Licensee.** Licensee shall notify Licensor promptly of any inspection, inquiry or request by a Governmental Authority that relates to the Software, in accordance with Section 16.2 of the Agreement. On Licensee's request, Licensor shall:

(a) make knowledgeable personnel available, in person or remotely, during the inspection;

(b) provide copies of relevant procedures, validation documentation, test records, change records and CAPA records within the time reasonably required by the inspection; and

(c) assist Licensee in preparing responses to any inspectional observations or warning letter relating to the Software.

**8.5 Regulatory Contact with Licensor.** If a Governmental Authority contacts Licensor about the Software as used by Licensee, or seeks to inspect Licensor in connection with Licensee's devices, Licensor shall notify Licensee within one (1) Business Day, unless prohibited by law, and shall permit Licensee to participate to the extent permitted by the Governmental Authority. Licensor shall not make any statement to a Governmental Authority about Licensee's devices or regulatory compliance without first consulting Licensee, except as required by law.

## 9. RECORDS AND DOCUMENTATION

**9.1 Licensee Data.** Licensor acknowledges that Licensee Data includes device history records and traceability records that Licensee must maintain for the design and expected life of its devices, as stated in Section 13.5 of the Agreement. Licensor shall maintain the integrity, completeness, legibility and retrievability of Licensee Data, including the associated audit trails and metadata, for so long as Licensor holds it, and shall make it available for export in accordance with Section 13.6 of the Agreement.

**9.2 Data Integrity Principles.** Licensor shall design and operate the Software and the Hosted Environment so that Licensee Data remains attributable, legible, contemporaneous, original and accurate, and complete, consistent, enduring and available. Licensor shall not provide its personnel with any means to alter or delete Licensee Data in the production environment outside the audit-trailed functions of the Software, except under a documented, Licensee-approved data correction procedure.

**9.3 Licensor Quality Records.** Licensor shall retain the following records relating to the Software as deployed for Licensee:

(a) release records, validation documentation packages and release certificates for each release deployed for Licensee;

(b) change records and change impact assessments;

(c) Nonconformance, investigation and CAPA records relating to Licensee;

(d) configuration records under Section 5.5; and

(e) audit reports and responses under Section 8.

Licensor shall retain the records in clauses (a) and (b) for the Term plus two (2) years, and shall offer Licensee a copy of those records before destruction so that Licensee may retain them for as long as it requires. Licensor shall retain the records in clauses (c) through (e) for at least the Term plus two (2) years, consistent with Section 14.3 of the Service Level Schedule.

**9.4 Good Documentation Practices.** Records created by Licensor under this Quality Agreement shall be controlled under Licensor's document control procedures, shall be dated and approved by authorized personnel and, where kept electronically, shall be protected by access controls and audit trails.

**9.5 Language and Format.** All records and documentation provided under this Quality Agreement shall be in English and in a format that can be read and retained by Licensee without proprietary tools other than the Software.

## 10. BUSINESS CONTINUITY AND OUTAGES

**10.1 Continuity.** Licensor's business continuity and disaster recovery obligations are set out in Section 10 of the Service Level Schedule. Licensor shall include the local operation mode or contingency procedure required by Section 10.5 of the Service Level Schedule in the validation documentation package so that Licensee can validate it.

**10.2 Reconciliation.** Following any outage during which Licensee records production or traceability data under the local operation mode or contingency procedure, Licensor shall support Licensee in reconciling that data into the Software and in verifying the completeness of the resulting records.

## 11. TERM, REVIEW AND AMENDMENT

**11.1 Term.** This Quality Agreement takes effect on the Effective Date set out above and continues for the Term of the Agreement and any transition period under Section 14.6 of the Agreement. Sections 7.4, 8.4, 9 and 10.2 continue after that period for so long as Licensor holds any Licensee Data or records described in Section 9.3.

**11.2 Periodic Review.** The Quality Contacts shall review this Quality Agreement at least every two (2) years, and earlier upon a material change in Applicable Law, the Software or the Licensed Facilities, to confirm that it remains accurate and current.

**11.3 Amendment.** This Quality Agreement may be amended only in accordance with Section 18.5 of the Agreement. Changes to the Quality Contacts under Section 3.1 or to the contact details in Appendix B may be made by written notice and do not require an amendment. Each amendment shall be issued as a new revision under Licensee's document control.

**11.4 Additional Licensed Facilities.** When a facility is added as a Licensed Facility under an additional Order Form, this Quality Agreement applies to the Software as used at that facility from the effective date of that Order Form. The Parties shall update Appendix B to identify the site quality contact for that facility.

## 12. GENERAL

**12.1 Relationship to the Agreement.** This Quality Agreement forms part of the Agreement in accordance with Section 2.1 of the Agreement and is subject to Section 2.3 of the Agreement.

**12.2 Governing Law and Forum.** Sections 17.1 and 17.2 of the Agreement apply to this Quality Agreement.

**12.3 Disputes.** Any disagreement between the Quality Contacts concerning a matter under this Quality Agreement that they cannot resolve within ten (10) Business Days shall be escalated in accordance with Section 17.3 of the Agreement. Pending resolution, Licensor shall continue to perform its obligations under this Quality Agreement and shall not deploy a disputed Change to Licensee's production environment.

**12.4 Confidentiality.** Information exchanged under this Quality Agreement, including audit reports, validation documentation and investigation records, is Confidential Information of the disclosing Party under Section 12 of the Agreement. Nothing in Section 12 of the Agreement prevents Licensee from providing such information to a Governmental Authority during an inspection or in a regulatory submission, in accordance with Section 12.4 of the Agreement.

**12.5 Notices.** Formal notices under this Quality Agreement shall be given in accordance with Section 18.1 of the Agreement, with a copy to the other Party's Quality Contact.

**12.6 Counterparts.** This Quality Agreement may be executed in counterparts and by electronic signature in accordance with Section 18.13 of the Agreement.

---

## APPENDIX A — RESPONSIBILITY MATRIX

L = Licensor responsible; K = Licensee responsible; S = supporting role.

| Activity | Licensor | Licensee |
|---|---|---|
| Supplier qualification and approved supplier list | S | L/K: K |
| Maintain ISO 9001 certified quality management system | L | — |
| Software requirements, design, coding and system testing | L | — |
| Release approval and release certificate | L | — |
| Validation documentation package | L | — |
| Validation plan, IQ/OQ/PQ protocols and validation report approval | S | K |
| Determination of validated state of the Software | — | K |
| Configuration of routings, work instructions and inspection plans | L (as Professional Services) | K (approval) |
| Label content, label templates and UDI data | S | K |
| Accurate printing, encoding and verification of configured label content | L | — |
| Change notification and change impact assessment | L | — |
| Change assessment and approval for production deployment | S | K |
| Hosted Environment operation, backups and disaster recovery | L | — |
| Local operation mode validation | S | K |
| Incident response and root cause analysis | L | S |
| Quality Event notification and investigation (Software-related) | L | S |
| Product impact assessment and field action decisions | S | K |
| Complaint handling and medical device reporting | S (forwarding only) | K |
| CAPA for Software-related nonconformances | L | S |
| Supplier audits | S | K |
| Regulatory inspection support | S | K |
| Retention of device history and traceability records | S (integrity and availability while hosted) | K |
| Retention of Licensor quality records | L | — |

For the first row, Licensee is responsible for supplier qualification and maintenance of its approved supplier list, and Licensor's role is supporting.

## APPENDIX B — QUALITY CONTACTS

| Role | Licensor | Licensee |
|---|---|---|
| Quality Contact | Director, Quality and Compliance, Noutor Systems, LLC, 1200 Commerce Parkway, Suite 400, Wilmington, Delaware 19801 | Director, Supplier Quality, Kovound Orthopedics, Inc., 3500 Lakeview Drive, Warsaw, Indiana 46580 |
| Site quality contact (Warsaw Knee Implant Facility) | — | Site Quality Manager, Kovound Orthopedics, Inc., at the Warsaw address |
| Validation lead | Validation Specialist assigned under the Order Form | Computer System Validation Manager, Kovound Orthopedics, Inc. |
| Regulatory inspections | Director, Quality and Compliance | Vice President, Regulatory Affairs |
| Security Incidents | Data Protection Lead (per Annex 1 of the DPA) | Privacy Officer (per Annex 1 of the DPA) |

Telephone and email details for each contact are maintained by the Quality Contacts and exchanged separately.

---

## SIGNATURE PAGE

IN WITNESS WHEREOF, the Parties have executed this Quality Agreement as of March 16, 2026.

**NOUTOR SYSTEMS, LLC**

By: ______________________________

Name: Daniel R. Hathaway

Title: Chief Executive Officer

Quality approval: ______________________________

Title: Director, Quality and Compliance

**KOVOUND ORTHOPEDICS, INC.**

By: ______________________________

Name: Margaret L. Osterholt

Title: Chief Operating Officer

Quality approval: ______________________________

Title: Director, Supplier Quality