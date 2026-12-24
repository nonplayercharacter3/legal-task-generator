# QUALITY AGREEMENT

This **QUALITY AGREEMENT** (this "**Quality Agreement**") is entered into as of 1 March 2025 by and between:

**ZARUN SOFTWARE LTD**, a private limited company incorporated in England and Wales (company number 09418836), whose registered office is at 41 Clerkenwell Road, London EC1M 5RS, United Kingdom ("**Licensor**"); and

**BODUX IMAGING SYSTEMS, INC.**, a New York corporation, having its principal place of business at 600 Third Avenue, 22nd Floor, New York, New York 10016, United States ("**Licensee**").

Licensor and Licensee are each referred to as a "**party**" and together as the "**parties**."

## RECITALS

A. Licensor and Licensee have entered into a Software License Agreement dated as of 1 March 2025 (the "**License Agreement**"). Under it, Licensor licenses its LumaRecon image-reconstruction engine to Licensee for embedding in Licensee's magnetic resonance imaging systems distributed in the United States and Canada.

B. Licensee is the legal manufacturer of the Covered Scanners and holds the marketing clearances, approvals and licenses for them in the Territory. Licensor is a supplier to Licensee of software that forms part of a finished medical device.

C. Section 7.1 of the License Agreement requires the parties to comply with this Quality Agreement. This Quality Agreement sets out their respective responsibilities for software quality, design controls, change control, complaint handling, corrective and preventive action, and audits relating to the Licensed Software as incorporated in Covered Scanners.

NOW, THEREFORE, the parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the License Agreement. In addition, in this Quality Agreement:

"**Applicable Quality Requirements**" means, in each case to the extent applicable to the relevant party's activities under this Quality Agreement: (a) 21 C.F.R. Part 820; (b) 21 C.F.R. Part 803 and 21 C.F.R. Part 806; (c) the Medical Devices Regulations (SOR/98-282) made under the Food and Drugs Act (Canada); (d) ISO 13485:2016; (e) IEC 62304; (f) ISO 14971:2019; (g) IEC 82304-1 and IEC 81001-5-1, to the extent adopted by Licensee in its design controls for Covered Scanners; and (h) applicable FDA and Health Canada guidance on software in medical devices, artificial-intelligence-enabled device software functions and medical device cybersecurity, in each case as amended or replaced from time to time.

"**CAPA**" means a corrective and preventive action conducted in accordance with the relevant party's quality management system.

"**Change**" means any change to the Licensed Software, its trained reconstruction models, its training, tuning or validation datasets, its development tools or build environment, its third-party or open-source components, its Documentation, or the processes, sites or subcontractors used to design, develop, build, test, release or maintain it.

"**Complaint**" means any written, electronic or oral communication that alleges deficiencies related to the identity, quality, durability, reliability, safety, effectiveness or performance of a Covered Scanner, to the extent that the deficiency relates or may relate to the Licensed Software.

"**Design History File**" or "**DHF**" means the compilation of records describing the design history of the Licensed Software, including the records required by IEC 62304.

"**Major Change**" means a Change described in Section 5.2.

"**Minor Change**" means any Change that is not a Major Change.

"**Nonconformity**" means any failure of the Licensed Software, or of a process used to design, develop, build, test, release or maintain it, to meet the Specifications, the Documentation, this Quality Agreement or the Applicable Quality Requirements.

"**Potential Reportable Event**" means any Complaint or other information that reasonably suggests that the Licensed Software, as incorporated in a Covered Scanner, may have caused or contributed to a death or serious injury, or has malfunctioned in a way that would be likely to cause or contribute to a death or serious injury if the malfunction were to recur.

"**Quality Representative**" means the individual appointed by each party under Section 2.2.

"**Release**" means each version of the Licensed Software, including each Update and Upgrade, that Licensor delivers to Licensee for incorporation in Covered Scanners.

"**Release Package**" has the meaning given in Section 4.3.

**1.2 Interpretation.** Section 1.2 of the License Agreement applies to this Quality Agreement as if set out in full, with references to "this Agreement" read as references to this Quality Agreement. References to Sections are to sections of this Quality Agreement unless stated to be sections of the License Agreement. References to Appendices are to appendices to this Quality Agreement.

**1.3 Relationship with the License Agreement.** This Quality Agreement is one of the Agreement Documents. It sets out quality and regulatory responsibilities only and does not of itself create any commercial obligation, including any obligation to pay fees or to grant any license. The relationship of this Quality Agreement to the other Agreement Documents is governed by Section 1.3 of the License Agreement.

## 2. SCOPE AND ORGANIZATION

**2.1 Scope.** This Quality Agreement applies to all activities of Licensor and Licensee relating to the design, development, verification, validation, release, maintenance, change, post-market surveillance and support of the Licensed Software as incorporated in Covered Scanners, in each case during the Term and for the period during which Licensor supports any version of the Licensed Software under Section 8.5 of the License Agreement.

**2.2 Quality Representatives.** Each party shall appoint a Quality Representative with appropriate qualifications and authority to act as that party's principal point of contact for all matters under this Quality Agreement. The initial Quality Representatives are identified in Appendix B. A party may replace its Quality Representative by written notice to the other party's Quality Representative, which may be given by email.

**2.3 Responsibilities.** The allocation of responsibilities between the parties is set out in this Quality Agreement and summarized in the responsibilities matrix in Appendix A. Where Appendix A and the body of this Quality Agreement differ, the body of this Quality Agreement applies.

**2.4 Legal Manufacturer.** Licensee is the manufacturer of the Covered Scanners for the purposes of the Applicable Quality Requirements. Licensee is responsible for the overall safety and effectiveness of each Covered Scanner as a finished device, for its design controls at the system level and for its regulatory status in the Territory. Licensor is responsible for the quality of the Licensed Software as supplied, and for performing the activities allocated to it under this Quality Agreement in compliance with the Applicable Quality Requirements.

**2.5 Supplier Status.** Licensee shall maintain Licensor as an approved supplier in Licensee's supplier management system for so long as Licensor complies with this Quality Agreement. Licensor shall cooperate with Licensee's supplier evaluation and monitoring activities, including periodic supplier performance reviews.

## 3. QUALITY MANAGEMENT SYSTEMS

**3.1 Licensor Quality System.** Licensor shall establish, document, implement and maintain a quality management system that meets the requirements of Section 7.2 of the License Agreement. Licensor shall maintain its ISO 13485:2016 certification through an accredited certification body and shall provide Licensee with a copy of each certificate, and of any notice of suspension, withdrawal or material reduction in scope of that certificate, within ten (10) Business Days after receipt.

**3.2 Licensee Quality System.** Licensee shall maintain a quality management system for the design, manufacture, labeling, distribution, installation and servicing of Covered Scanners that complies with the Applicable Quality Requirements.

**3.3 Procedures.** Each party shall maintain written procedures sufficient to perform its responsibilities under this Quality Agreement. On request, each party shall provide the other with a list of the procedures relevant to this Quality Agreement and, subject to Section 10 of the License Agreement, shall make those procedures available for review during an audit under Section 9.

**3.4 Personnel and Training.** Each party shall ensure that personnel performing activities under this Quality Agreement are competent on the basis of appropriate education, training, skills and experience. Each party shall keep records of that training.

**3.5 Subcontractors.** Licensor shall control any subcontractor or supplier that performs design, development, testing, build, release or support activities for the Licensed Software in accordance with its supplier controls procedures. Licensor shall maintain a list of those subcontractors and suppliers and shall provide it to Licensee on request. Licensor's use of subcontractors for support services is subject to Section 15.5 of the License Agreement. Any change of a subcontractor performing design, development, testing, build or release activities is a Change subject to Section 5.

## 4. DESIGN CONTROLS, VERIFICATION AND RELEASE

**4.1 Software Development Lifecycle.** Licensor shall develop and maintain the Licensed Software under a documented software development lifecycle that complies with IEC 62304. The parties have agreed that the Licensed Software shall be developed and maintained to the requirements applicable to software safety class B under IEC 62304, unless Licensee's system-level risk analysis requires a higher class and Licensee notifies Licensor in writing. In that case, the parties shall agree in writing a reasonable plan for Licensor to meet the higher class.

**4.2 Risk Management.** Licensor shall maintain a software risk management file for the Licensed Software in accordance with ISO 14971:2019, including hazards arising from the trained reconstruction models such as reconstruction artifacts, hallucinated or suppressed anatomical features, and performance degradation outside the validated operating conditions. Licensor shall provide its risk management file, or a summary in a form reasonably acceptable to Licensee, to support Licensee's system-level risk management for Covered Scanners. Licensee shall inform Licensor of any system-level hazard or risk control measure that Licensee allocates to the Licensed Software.

**4.3 Release Package.** With each Release, Licensor shall deliver to Licensee a release package (the "**Release Package**") containing at least:

(a) the release notes required under Section 8.3 of the License Agreement, identifying all Changes and the Defects resolved;

(b) a list of known residual anomalies, with Licensor's evaluation of each;

(c) a summary of software verification activities and results for the Release, including regression testing;

(d) for any Release that includes a change to the trained reconstruction models, a summary of model performance testing on Licensor's held-out test datasets, including image-quality metrics and the results of any reader studies performed by Licensor;

(e) an updated software bill of materials in SPDX or CycloneDX format;

(f) a cybersecurity assessment of the Release, including any newly identified vulnerabilities and their mitigations;

(g) the classification of each Change as a Major Change or Minor Change, with Licensor's rationale; and

(h) a release certificate signed by Licensor's Quality Representative or a delegate confirming that the Release was produced and released in accordance with Licensor's quality management system and this Quality Agreement.

**4.4 Licensee Integration and Validation.** Licensee is responsible for system-level design verification and validation of each Covered Scanner incorporating a Release, including verification of integration with Licensee's reconstruction pipeline and hardware, usability evaluation and clinical validation where required. Licensee shall decide whether, and when, to incorporate any Release in Covered Scanners, subject to Section 8.4 of the License Agreement. Licensee's acceptance of a Release under Section 3.3 of the License Agreement does not relieve Licensor of its responsibilities under this Quality Agreement.

**4.5 Validation of Updates.** Where Licensor makes available an Update intended to address a Nonconformity, an infringement claim or a cybersecurity vulnerability, Licensee shall use reasonable efforts to complete its validation of that Update within a period appropriate to the risk presented, as determined under Licensee's quality management system. Licensor shall provide prompt technical assistance to support that validation.

**4.6 Design History File.** Licensor shall establish and maintain the DHF for the Licensed Software. Licensor shall provide to Licensee, or to a Regulatory Authority by means of a device master file under Section 6.2 of the License Agreement, the portions of the DHF that Licensee reasonably requires for its own design history file, regulatory submissions and inspections.

**4.7 Training Data Governance.** Licensor shall maintain documented procedures for the acquisition, curation, annotation, partitioning and storage of datasets used to train, tune, test and validate the Licensed Software. These procedures shall be sufficient to show that test datasets are independent of training datasets and to describe the demographic, clinical and equipment characteristics of those datasets. Licensor's use of data obtained from Covered Scanners or Customers is subject to Sections 9.2 and 9.3 of the License Agreement and to the Data Processing Addendum.

## 5. CHANGE CONTROL

**5.1 General.** Licensor shall control all Changes under a documented change control procedure. That procedure shall include an assessment of the impact of each Change on the safety, effectiveness, performance and regulatory status of the Licensed Software as incorporated in Covered Scanners. This Section 5 sets out the change control procedures referred to in Section 6.5 of the License Agreement.

**5.2 Major Changes.** A Change is a Major Change if it:

(a) modifies, retrains or replaces any trained reconstruction model, or changes the datasets used to train or tune it;

(b) changes the intended use, indications, supported field strengths, supported sequences or any other functional element of the Specifications;

(c) could reasonably be expected to affect image quality, diagnostic performance, reconstruction latency or any risk control measure;

(d) changes the application programming interfaces, the DICOM output or the operating environment requirements in a way that requires a change to Licensee's integration;

(e) adds, removes or replaces a third-party or open-source component that performs a function relevant to safety or image reconstruction;

(f) changes the site, build environment or subcontractor used to design, develop, build, test or release the Licensed Software; or

(g) would reasonably be expected to require a new or amended regulatory submission, notification or license for Covered Scanners in the Territory.

**5.3 Notice of Major Changes.** Licensor shall notify Licensee's Quality Representative in writing of each proposed Major Change at least ninety (90) days before the planned delivery of the Release containing it. Each notice shall include a description of the Major Change, the reason for it, Licensor's impact assessment, the verification and validation Licensor plans to perform, and the proposed delivery date. Licensee may request additional information, and Licensor shall provide it promptly.

**5.4 Regulatory Assessment.** Licensee shall determine, in its sole discretion as manufacturer, whether a Major Change requires a new premarket notification, a letter to file, a license amendment application or any other regulatory action in the Territory. Licensor shall provide the information and assistance required under Section 6.2 of the License Agreement to support that determination and any resulting submission.

**5.5 No Imposition of Changes.** Licensor shall not require Licensee to implement any Release containing a Major Change in Covered Scanners. Licensor shall continue to support previously accepted versions in accordance with Section 8.5 of the License Agreement.

**5.6 Minor Changes.** Licensor may implement Minor Changes without prior notice to Licensee, provided that each Minor Change is documented in Licensor's change control records and identified in the release notes for the Release containing it.

**5.7 Urgent Changes.** Where a Change is required urgently to address a risk to patient safety or a high or critical cybersecurity vulnerability, Licensor may shorten the notice period in Section 5.3 to the extent reasonably necessary. Licensor shall notify Licensee's Quality Representative as early as practicable and shall complete the documentation required by this Section 5 promptly after delivery.

**5.8 Licensee Changes.** Licensee shall notify Licensor in writing of any change to the hardware platforms, operating environment or reconstruction pipeline of Covered Scanners that could reasonably be expected to affect the performance of the Licensed Software, a reasonable period before implementing that change.

## 6. NONCONFORMITIES AND CAPA

**6.1 Nonconformities.** Each party shall notify the other party's Quality Representative in writing within five (5) Business Days after confirming a Nonconformity that affects, or may affect, the Licensed Software as incorporated in Covered Scanners or any Release delivered to Licensee. The report of a Nonconformity under this Section 6.1 is in addition to the reporting of Defects under Section 8.2 of the License Agreement and the Service Level Schedule. Nothing in this Quality Agreement alters the response and resolution times for Defects under those provisions.

**6.2 Investigation.** Licensor shall investigate each Nonconformity in the Licensed Software, determine its root cause where reasonably possible, and evaluate whether it affects other Releases or other installed Covered Scanners. Licensor shall share the results of each investigation with Licensee in writing.

**6.3 CAPA.** Where an investigation shows that a CAPA is required, the party responsible for the Nonconformity shall open and implement the CAPA under its own quality management system. Licensor shall notify Licensee of each CAPA that relates to the Licensed Software and shall provide Licensee with the CAPA plan and evidence of effectiveness verification on request. Licensee may request that Licensor open a CAPA where Licensee reasonably considers one necessary, and Licensor shall not unreasonably decline that request.

## 7. COMPLAINTS, VIGILANCE AND POST-MARKET SURVEILLANCE

**7.1 Complaint Handling Responsibility.** Licensee is responsible for receiving, documenting, evaluating and closing all Complaints relating to Covered Scanners, and for determining whether any Complaint is reportable to a Regulatory Authority. Licensor shall support Licensee's complaint investigations as set out in this Section 7.

**7.2 Forwarding by Licensor.** If Licensor receives a Complaint or any other information relating to the performance of the Licensed Software in a Covered Scanner, Licensor shall forward it to Licensee's Quality Representative:

(a) within two (2) Business Days after receipt, if it is or may be a Potential Reportable Event; and

(b) within five (5) Business Days after receipt, in all other cases.

**7.3 Forwarding by Licensee.** Where Licensee requires Licensor's assistance in investigating a Complaint that relates or may relate to the Licensed Software, Licensee shall forward the Complaint, together with the information reasonably available to Licensee, to Licensor's Quality Representative:

(a) within two (2) Business Days after Licensee determines that the Complaint is or may be a Potential Reportable Event; and

(b) within ten (10) Business Days after Licensee determines that Licensor's assistance is required, in all other cases.

**7.4 Investigation Support.** Licensor shall provide a written technical assessment of each Complaint forwarded to it under Section 7.3. That assessment shall include whether the Licensed Software contributed to the event and the likely root cause. Licensor shall provide its assessment within five (5) Business Days for a Potential Reportable Event and within twenty (20) Business Days in all other cases, or within such longer period as Licensee agrees in writing. Licensor shall provide interim information sooner where Licensee requires it to meet a regulatory reporting deadline.

**7.5 Regulatory Reporting.** Licensee shall submit all medical device reports, mandatory problem reports and other vigilance reports required in the Territory in respect of Covered Scanners. Licensor shall not submit any such report about Covered Scanners to a Regulatory Authority in the Territory except as required by law. Where Licensor is so required, it shall, to the extent legally permitted, notify Licensee before submitting the report and provide Licensee with a copy.

**7.6 Trend Analysis.** Licensor shall analyze Complaints, Defect reports and field performance data relating to the Licensed Software at least once every six (6) months, and shall provide Licensee with a written summary of the analysis. The summary shall identify any adverse trends and any drift in model performance observed in the field data available to Licensor.

**7.7 Post-Market Surveillance.** Licensee shall maintain a post-market surveillance plan for Covered Scanners. Licensor shall provide the inputs reasonably requested by Licensee for that plan and for any periodic summary reports required by Regulatory Authorities.

## 8. FIELD ACTIONS AND CYBERSECURITY

**8.1 Field Actions.** Licensee shall decide whether to conduct any recall, field correction or other field action relating to Covered Scanners and shall conduct any such action. Licensor shall notify Licensee's Quality Representative within one (1) Business Day after Licensor determines that information in its possession may warrant a field action relating to Covered Scanners. Licensor shall provide the cooperation required under Section 6.4 of the License Agreement, including the timely supply of any corrective Release and supporting documentation. Cost allocation for field actions is governed by Section 6.4 of the License Agreement.

**8.2 Traceability.** Licensee shall maintain records that identify the version of the Licensed Software installed in each Covered Scanner by serial number and Customer Site, so that any Covered Scanner affected by a Nonconformity or field action can be identified promptly. Licensor shall maintain records that identify the build, components and trained model versions included in each Release.

**8.3 Cybersecurity.** Licensor shall notify Licensee of vulnerabilities in the Licensed Software in accordance with Section 8.7 of the License Agreement. In addition to that notice, Licensor shall:

(a) maintain a threat model and security risk assessment for the Licensed Software and provide them to Licensee on request;

(b) monitor public vulnerability sources for vulnerabilities in the third-party and open-source components identified in the software bill of materials; and

(c) provide Licensee with the information reasonably required for Licensee's cybersecurity labeling, premarket cybersecurity documentation and post-market cybersecurity management for Covered Scanners.

## 9. AUDITS AND INSPECTIONS

**9.1 Licensee Audits.** Licensee and its designees may audit Licensor's quality management system, facilities, processes and records relating to the Licensed Software, as contemplated by Section 7.3 of the License Agreement, as follows:

(a) a routine audit, not more than once in any calendar year, on at least thirty (30) days' prior written notice; and

(b) a for-cause audit, on at least five (5) Business Days' prior written notice, where Licensee reasonably considers that a Nonconformity, Complaint, field action, regulatory finding or other event raises a material concern about the Licensed Software or Licensor's compliance with this Quality Agreement.

Audits shall take place during Licensor's normal business hours and shall not unreasonably disrupt Licensor's operations. Licensee may conduct an audit remotely where the parties agree. Each party shall bear its own costs of an audit. Any designee of Licensee that is not a professional quality auditor engaged for that purpose shall be bound by written confidentiality obligations no less protective than those in Section 10 of the License Agreement.

**9.2 Audit Findings.** Licensee shall provide Licensor with a written report of its audit findings within thirty (30) days after the audit. Licensor shall respond within thirty (30) days after receiving the report with a corrective action plan for each finding, and shall implement that plan in accordance with its agreed timetable.

**9.3 Regulatory Inspections.** Licensor shall notify Licensee in accordance with Section 6.3 of the License Agreement of any inspection or request for information by a Regulatory Authority that relates to the Licensed Software. Licensor shall permit inspections by Regulatory Authorities as required by Section 7.3 of the License Agreement. Where reasonably practicable and legally permitted, Licensor shall permit a Licensee representative to attend those parts of an inspection that relate to the Licensed Software. Licensor shall provide Licensee with copies of any inspection observations, and of Licensor's responses, to the extent they relate to the Licensed Software.

**9.4 Licensee Inspections.** Licensee shall promptly inform Licensor of any inspection observation by a Regulatory Authority that relates to the Licensed Software or requires Licensor's assistance to address. Licensor shall provide that assistance in a timely manner.

## 10. DOCUMENTATION AND RECORDS

**10.1 Records.** Each party shall create and maintain the records required by the Applicable Quality Requirements for its activities under this Quality Agreement, including design, change control, verification and validation, release, Nonconformity, CAPA, Complaint, training and supplier records.

**10.2 Retention.** Each party shall retain the records described in Section 10.1 for at least the design and expected life of the Covered Scanners incorporating the relevant Release, and in any event for no less than the longer of: (a) seven (7) years after Licensee's last commercial shipment of a Covered Scanner incorporating that Release; and (b) the period required by the Applicable Quality Requirements. Section 10.5 of the License Agreement permits the retention of records required by a party's quality system.

**10.3 Access.** Each party shall make records relating to the Licensed Software available to the other party within ten (10) Business Days after a reasonable written request, or within such shorter period as a Regulatory Authority requires.

**10.4 Language and Format.** All documents and records provided under this Quality Agreement shall be in the English language. Electronic records and signatures shall comply with 21 C.F.R. Part 11 to the extent applicable.

**10.5 Confidentiality.** All information exchanged under this Quality Agreement is subject to Section 10 of the License Agreement.

## 11. LABELING

**11.1 Labeling Responsibility.** Licensee is responsible for the content and approval of all labeling for Covered Scanners, including instructions for use, operator manuals and on-screen information relating to the Licensed Software.

**11.2 Labeling Inputs.** Licensor shall provide Licensee with accurate labeling inputs for the Licensed Software as part of the Documentation, including a description of the reconstruction function, its validated operating conditions, known limitations and any user-facing warnings arising from Licensor's risk management. Licensor shall notify Licensee promptly if any labeling input provided by Licensor becomes inaccurate or incomplete. Attribution of the Licensed Software in labeling is governed by Section 5.4 of the License Agreement.

## 12. QUALITY REVIEWS AND METRICS

**12.1 Quality Review Meetings.** The Quality Representatives shall meet, in person or by video conference, at least once every six (6) months to review the performance of the Licensed Software and compliance with this Quality Agreement.

**12.2 Agenda.** The review shall cover at least: open Nonconformities and CAPAs; Complaint and trend data under Section 7.6; planned Releases and Major Changes; audit and inspection findings; cybersecurity matters; and any proposed changes to this Quality Agreement.

**12.3 Minutes.** Licensee shall prepare minutes of each review meeting and circulate them to Licensor within ten (10) Business Days after the meeting. Each party shall track the actions assigned to it to completion.

**12.4 Escalation.** If the Quality Representatives cannot resolve a quality matter within fifteen (15) Business Days after either of them identifies it in writing, either party may refer the matter for resolution under Section 17.3 of the License Agreement. Pending resolution, each party shall continue to perform its obligations under this Quality Agreement. Where the matter concerns a risk to patient safety, Licensee's decision as manufacturer shall apply in the interim.

## 13. TERM, AMENDMENT AND REVIEW

**13.1 Term.** This Quality Agreement takes effect on 1 March 2025 and continues for the Term of the License Agreement. The obligations in Sections 7, 8, 9.3, 9.4, 10 and 11.2 shall continue after expiry or termination of the License Agreement for so long as Licensor supports any version of the Licensed Software under Sections 8.5 or 12.6(d) of the License Agreement, and for the retention periods in Section 10.2.

**13.2 Periodic Review.** The parties shall review this Quality Agreement at least once every two (2) years, and promptly following any material change to the Applicable Quality Requirements, to confirm that it remains accurate and complete.

**13.3 Amendment.** No amendment of this Quality Agreement shall be effective unless it is in writing and signed by authorized representatives of both parties in accordance with Section 18.7 of the License Agreement. The parties may update Appendix B by written notice under Section 2.2.

## 14. GENERAL

**14.1 Notices.** Routine quality communications under this Quality Agreement, including Complaint forwarding, Nonconformity reports, Change notices and Release Packages, shall be sent to the Quality Representatives at the contact details in Appendix B. Notices of Major Changes under Section 5.3 shall also be copied to Licensee's Chief Legal Officer in accordance with Section 18.1 of the License Agreement.

**14.2 Governing Law and Disputes.** Sections 17 and 18 of the License Agreement apply to this Quality Agreement as if set out in full, with references to "this Agreement" read as references to this Quality Agreement.

**14.3 Counterparts and Electronic Signature.** This Quality Agreement may be executed in any number of counterparts. Each counterpart is an original, and all of them together constitute one instrument. Signatures delivered by email in PDF form or by a recognized electronic signature service shall be deemed original signatures.

---

IN WITNESS WHEREOF, the parties have caused this Quality Agreement to be executed by their duly authorized representatives as of 1 March 2025.

**ZARUN SOFTWARE LTD**

By: ______________________________
Name: Oliver Penhallow
Title: Chief Executive Officer
Date: 1 March 2025

By: ______________________________
Name: Dr. Hannah C. Lowther
Title: Head of Quality and Regulatory Affairs
Date: 1 March 2025

**BODUX IMAGING SYSTEMS, INC.**

By: ______________________________
Name: Marisa T. Okafor
Title: President and Chief Executive Officer
Date: 1 March 2025

By: ______________________________
Name: Daniel R. Castellano
Title: Vice President, Quality Assurance and Regulatory Affairs
Date: 1 March 2025

---

## APPENDIX A
## RESPONSIBILITIES MATRIX

R = responsible; S = supports; I = informed.

| Activity | Licensor | Licensee | Reference |
|---|---|---|---|
| Legal manufacturer of Covered Scanners | – | R | 2.4 |
| ISO 13485 certification of software QMS | R | I | 3.1 |
| QMS for Covered Scanners | – | R | 3.2 |
| IEC 62304 lifecycle for Licensed Software | R | I | 4.1 |
| Software risk management file | R | S | 4.2 |
| System-level risk management | S | R | 4.2 |
| Release Package and release certificate | R | I | 4.3 |
| System-level verification and validation | S | R | 4.4 |
| Design History File for Licensed Software | R | I | 4.6 |
| Training data governance | R | I | 4.7 |
| Change control and classification | R | I | 5.1–5.2 |
| Regulatory assessment of Major Changes | S | R | 5.4 |
| Regulatory submissions in the Territory | S | R | 5.4; License Agreement 6.1–6.2 |
| Nonconformity investigation (Licensed Software) | R | S | 6.2 |
| CAPA (own processes) | R | R | 6.3 |
| Complaint handling and closure | S | R | 7.1 |
| Technical assessment of Complaints | R | I | 7.4 |
| Vigilance reporting in the Territory | S | R | 7.5 |
| Trend analysis of Licensed Software | R | I | 7.6 |
| Post-market surveillance plan | S | R | 7.7 |
| Field action decision and execution | S | R | 8.1 |
| Installed-base traceability | S | R | 8.2 |
| Vulnerability monitoring and notification | R | I | 8.3 |
| Supplier audits | S | R | 9.1 |
| Labeling content and approval | S | R | 11.1 |
| Labeling inputs for Licensed Software | R | I | 11.2 |

## APPENDIX B
## QUALITY REPRESENTATIVES

**Licensor**
Dr. Hannah C. Lowther
Head of Quality and Regulatory Affairs
Zarun Software Ltd
41 Clerkenwell Road
London EC1M 5RS
United Kingdom
Email: quality@zarunsoftware.co.uk

**Licensee**
Daniel R. Castellano
Vice President, Quality Assurance and Regulatory Affairs
Bodux Imaging Systems, Inc.
600 Third Avenue, 22nd Floor
New York, New York 10016
United States
Email: supplierquality@bodux.com