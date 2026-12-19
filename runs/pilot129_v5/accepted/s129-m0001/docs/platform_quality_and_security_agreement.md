# PLATFORM QUALITY AND SECURITY AGREEMENT

**KOGOULGATE TICKETING AND VENUE ACCESS-CONTROL PLATFORM**

This Platform Quality and Security Agreement (this "**Quality Agreement**") is entered into as of March 16, 2026 (the "**Quality Agreement Effective Date**") by and between:

**KOGOUL SYSTEMS, INC.**, a Delaware corporation with its principal place of business at 1180 Avenue of the Americas, Suite 2200, New York, New York 10036 ("**Licensor**"); and

**SOURETH LIVE ENTERTAINMENT, LLC**, a Delaware limited liability company with its principal place of business at 455 Commerce Street, Suite 900, Nashville, Tennessee 37219 ("**Licensee**").

Licensor and Licensee are each referred to in this Quality Agreement as a "**Party**" and together as the "**Parties**".

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated February 2, 2026 (the "**Agreement**"), under which Licensor makes its KogoulGate hosted ticketing, inventory management and venue access-control platform available to Licensee.

B. The Agreement contemplates that the Parties will enter into a quality agreement setting out the quality management, information security and incident-reporting standards applicable to the Platform.

C. The Parties wish to record those standards and the related responsibilities of each Party in this Quality Agreement.

NOW, THEREFORE, in consideration of the mutual covenants contained in this Quality Agreement and the Agreement, the Parties agree as follows.

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Agreement Definitions.** Capitalized terms used but not defined in this Quality Agreement have the meanings given to them in the Agreement or, where not defined in the Agreement, in the Service Level Schedule.

1.2 **Quality Agreement Definitions.** In this Quality Agreement, the following terms have the meanings set out below:

"**CAPA**" means a corrective and preventive action plan prepared in accordance with Section 9.

"**Change**" means any addition to, modification of or removal of any component of the Platform, its hosting infrastructure or its supporting processes that could affect the functionality, availability, performance or security of the Platform as made available to Licensee.

"**Critical Vulnerability**" means a Vulnerability rated 9.0 or higher under the Common Vulnerability Scoring System (CVSS) version 3.1 or any successor version, or a Vulnerability that is being actively exploited in the wild.

"**High Vulnerability**" means a Vulnerability rated from 7.0 to 8.9 under the Common Vulnerability Scoring System (CVSS) version 3.1 or any successor version.

"**Information Security Program**" means Licensor's written information security program described in Section 5.

"**Quality Management System**" means Licensor's documented system of policies, processes, procedures and records for the design, development, testing, release, operation and support of the Platform, described in Section 3.

"**Quality Representative**" means the individual appointed by each Party under Section 10.1.

"**Security Incident**" has the meaning given in Section 4.1.

"**Vulnerability**" means a weakness in the Platform, its hosting infrastructure or Licensor's supporting systems that could be exploited to compromise the confidentiality, integrity or availability of the Platform or the data processed by it.

1.3 **Interpretation.** Section 1.2 of the Agreement applies to this Quality Agreement as if set out in full. References in this Quality Agreement to Sections are to sections of this Quality Agreement unless otherwise stated.

## 2. PURPOSE AND SCOPE

2.1 **Purpose.** This Quality Agreement is the Quality Agreement referred to in the Agreement. It sets out the quality management, information security and incident-reporting standards that Licensor shall meet in providing the Platform, and the related cooperation obligations of Licensee.

2.2 **Scope.** This Quality Agreement applies to the Platform as made available to Licensee under the Agreement and each Statement of Work, including the Scanning Equipment software, the mobile applications and the application programming interfaces used by Licensee and its Authorized Users, and to the hosting infrastructure, personnel and processes Licensor uses to provide the Platform.

2.3 **Relationship to Other Contract Documents.** Service availability, support response targets, Service Credits, planned maintenance and the backup and recovery objectives for the Platform are addressed in the Service Level Schedule. Implementation Services and acceptance testing for each Licensed Venue are addressed in the applicable Statement of Work.

## 3. QUALITY MANAGEMENT SYSTEM

3.1 **Maintenance of Quality Management System.** Licensor shall establish, document, implement and maintain a Quality Management System for the Platform that is consistent with ISO 9001:2015 or any successor standard. Licensor shall maintain the Quality Management System throughout the Term and shall not materially reduce its scope or rigor without Licensee's prior written consent.

3.2 **Elements.** The Quality Management System shall include, at a minimum, documented procedures for:

(a) requirements management, including the capture and traceability of functional requirements for ticketing, inventory management, mobile ticket delivery, box-office transaction processing and access-control validation;

(b) secure software development, including peer code review, static and dynamic code analysis and dependency scanning for open-source and third-party components;

(c) testing, including unit, integration, regression, performance and load testing, as further described in Section 3.3;

(d) release management, consistent with Section 5.3 of the Service Level Schedule;

(e) defect management, including the logging, classification, prioritization and tracking to closure of all defects identified in testing or reported by licensees;

(f) document control, including version control of the Documentation; and

(g) internal audit and management review of the Quality Management System not less than once in each calendar year.

3.3 **Testing Standards.** Before deploying any Update to the production environment, Licensor shall:

(a) execute its automated regression test suite against the Update and resolve all failures affecting core ticketing or access-control functions;

(b) conduct load testing of each major version release at not less than one hundred fifty percent (150%) of the peak concurrent transaction volume observed on the Platform across all Licensor customers in the preceding twelve (12) months; and

(c) verify that the offline validation mode of the Scanning Equipment described in Section 2.5 of the Service Level Schedule continues to operate in accordance with the Documentation.

3.4 **Records.** Licensor shall retain test records, release records, defect records and internal audit records relating to the Platform for not less than three (3) years after their creation, and shall make summaries of such records available to Licensee on reasonable request.

3.5 **Defect Correction.** Licensor shall correct defects in the Platform reported by Licensee in accordance with the Severity Levels and Resolution targets set out in the Service Level Schedule. Defects identified by Licensor in its own testing that would, if reported by Licensee, constitute a Severity Level 1 or Severity Level 2 Incident shall be corrected before the affected Update is deployed to the production environment.

3.6 **Documentation Accuracy.** Licensor shall keep the Documentation accurate and current. Licensor shall update the Documentation to reflect each Update not later than the date on which the Update is deployed to the production environment.

## 4. SECURITY INCIDENTS

4.1 **Definition.** "**Security Incident**" means any unauthorized acquisition of Cardholder Data from the production environment of the Platform.

4.2 **Detection.** Licensor shall maintain logging, monitoring and intrusion-detection capabilities across the Platform designed to detect Security Incidents promptly, including centralized security event logging with log retention of not less than twelve (12) months, file-integrity monitoring on systems within the cardholder data environment, and continuous monitoring by a security operations function staffed twenty-four (24) hours a day, seven (7) days a week.

4.3 **Notification.** Licensor shall notify Licensee of any Security Incident without undue delay, and in any event within forty-eight (48) hours after Licensor becomes aware of it. Notification shall be given by telephone to Licensee's Quality Representative and by email to legal@soureth.com, followed by written confirmation in accordance with Section 18.1 of the Agreement.

4.4 **Content of Notification.** Licensor's notification under Section 4.3 shall include, to the extent then known, and Licensor shall supplement it promptly as further information becomes available:

(a) a description of the Security Incident, including the date and time of its occurrence and discovery;

(b) the categories and approximate volume of Cardholder Data affected and the Events and Licensed Venues to which it relates;

(c) the likely consequences of the Security Incident;

(d) the measures taken or proposed by Licensor to contain and remediate the Security Incident; and

(e) the name and contact details of Licensor's incident response lead.

4.5 **Investigation and Remediation.** Licensor shall, at its own expense:

(a) promptly investigate each Security Incident, contain it and take all reasonable steps to mitigate its effects;

(b) where required by the rules of the applicable card networks, engage a PCI Forensic Investigator to conduct a forensic investigation and provide Licensee with a copy of the final forensic report, subject to any redaction of information relating to other Licensor customers;

(c) preserve all relevant logs, images and other evidence relating to the Security Incident; and

(d) provide Licensee with a written incident report within thirty (30) days after containment of the Security Incident, describing its root cause and the remedial measures implemented or planned.

4.6 **Cooperation with Licensee.** Licensor shall cooperate with Licensee in connection with any notifications to affected individuals, card brands, acquiring banks, regulators or law enforcement that Licensee reasonably determines are required in respect of a Security Incident. Licensor shall not notify any affected individual or third party of a Security Incident by reference to Licensee, any Event or any Licensed Venue without Licensee's prior written approval, except to the extent required by Applicable Law or the rules of the card networks.

4.7 **Incident Response Plan.** Licensor shall maintain a written incident response plan addressing the identification, containment, eradication, recovery and post-incident review of Security Incidents. Licensor shall test the plan by tabletop exercise not less than once in each calendar year and shall provide Licensee, on request, with a summary of the results of the most recent exercise.

4.8 **Records of Security Incidents.** Licensor shall maintain a register of all Security Incidents affecting Licensee, including the actions taken in response, and shall review it with Licensee at the quarterly quality reviews described in Section 10.2.

## 5. INFORMATION SECURITY PROGRAM

5.1 **Program.** Licensor shall maintain a written Information Security Program containing administrative, physical and technical safeguards appropriate to the nature of the Platform and the Licensee Data processed by it. The Information Security Program shall be consistent with ISO/IEC 27001:2022 or the AICPA Trust Services Criteria for security, availability and confidentiality.

5.2 **Payment Card Security.** Licensor shall maintain compliance with the Payment Card Industry Data Security Standard as a Level 1 service provider for so long as the Platform processes, stores or transmits Cardholder Data. Licensor shall provide Licensee annually with its current attestation of compliance and shall notify Licensee within five (5) Business Days if it ceases to be compliant.

5.3 **Access Control.** Licensor shall:

(a) restrict access to the production environment and to Licensee Data to personnel who require access to perform their duties, on the principle of least privilege;

(b) require multi-factor authentication for all administrative access to the Platform and its hosting infrastructure;

(c) review access rights to the production environment not less than once in each calendar quarter and remove access promptly upon a change in role or termination of employment; and

(d) make available to Licensee single sign-on integration and role-based access controls for Authorized Users, as described in the Documentation.

5.4 **Encryption.** Licensor shall encrypt Licensee Data in transit over public networks using Transport Layer Security version 1.2 or higher, and at rest using AES-256 or an equivalent industry-standard algorithm. Licensor shall manage encryption keys using a dedicated key management service and shall rotate keys in accordance with its documented key management procedures.

5.5 **Network Security.** Licensor shall segregate the cardholder data environment from other components of its network, maintain firewalls and web application firewalls in front of all internet-facing components of the Platform, and implement distributed denial-of-service protection for the purchaser-facing storefront and on-sale queueing functions.

5.6 **Vulnerability Management.** Licensor shall scan the Platform and its hosting infrastructure for Vulnerabilities not less than weekly, and shall remediate:

(a) Critical Vulnerabilities within seven (7) days after identification;

(b) High Vulnerabilities within thirty (30) days after identification; and

(c) all other Vulnerabilities in accordance with Licensor's documented risk-based remediation timelines.

Where a Vulnerability cannot be remediated within the applicable period, Licensor shall implement compensating controls and notify Licensee's Quality Representative of the Vulnerability, the compensating controls and the expected remediation date.

5.7 **Penetration Testing.** Licensor shall engage an independent, qualified third party to perform penetration testing of the Platform, including the purchaser-facing storefront, the mobile applications and the application programming interfaces, not less than once in each calendar year and following any major version release. Licensor shall provide Licensee with an executive summary of the results and shall remediate findings in accordance with Section 5.6.

5.8 **Personnel Security.** Licensor shall conduct background checks, to the extent permitted by Applicable Law, on all personnel with access to the production environment or Licensee Data, shall require such personnel to complete security and privacy awareness training upon hire and annually thereafter, and shall bind them to written confidentiality obligations.

5.9 **Secure Development.** Licensor shall train its developers in secure coding practices consistent with the OWASP Top Ten and shall address the risks identified in it in the design and testing of the Platform.

5.10 **Scanning Equipment.** Licensor shall configure Scanning Equipment supplied under a Statement of Work with device-level encryption, remote lock and wipe capability and centrally managed software updates, and shall ensure that locally cached manifests used in offline validation mode are encrypted at rest.

5.11 **Physical Security.** Licensor shall host the Platform only in data centers that hold current SOC 2 Type II or ISO/IEC 27001 certifications and that maintain controlled physical access, video surveillance and environmental protections appropriate for the hosting of payment systems.

## 6. BUSINESS CONTINUITY AND DISASTER RECOVERY

6.1 **Plans.** Licensor shall maintain a written business continuity plan and a written disaster recovery plan for the Platform designed to enable Licensor to continue to provide the Platform, or to restore it promptly, following a disruption to its hosting infrastructure, facilities, personnel or key suppliers.

6.2 **Content.** The plans shall, at a minimum:

(a) identify the critical functions of the Platform, including ticket validation, gate scanning, mobile ticket delivery and box-office transaction processing;

(b) provide for automated failover of production databases and application services to a secondary hosting region within the United States;

(c) meet the recovery time objective and recovery point objective set out in Section 6.2 of the Service Level Schedule; and

(d) designate the personnel responsible for activating and executing the plans and their alternates.

6.3 **Testing.** Licensor shall test its disaster recovery plan in accordance with Section 6.3 of the Service Level Schedule and shall test its business continuity plan not less than once in each calendar year. Licensor shall correct any material deficiency identified in a test within ninety (90) days after the test.

6.4 **Activation.** Licensor shall activate its business continuity and disaster recovery plans promptly upon the occurrence of any event that is likely to cause the Platform to be unavailable for more than thirty (30) minutes, including any Force Majeure Event, and shall keep Licensee informed of the status of recovery through the status page described in Section 7.2 of the Service Level Schedule.

6.5 **Event Season Readiness.** Not later than March 31 of each calendar year during the Term, Licensor shall confirm in writing to Licensee's Quality Representative that the business continuity and disaster recovery plans have been reviewed and tested within the preceding twelve (12) months and remain current.

## 7. CHANGE CONTROL

7.1 **Change Management Process.** Licensor shall manage all Changes through a documented change management process that requires, for each Change, a description of the Change, a risk assessment, a test plan, a rollback plan and approval by an authorized change approver independent of the developer of the Change.

7.2 **Notification of Significant Changes.** Licensor shall give Licensee not less than thirty (30) days' prior written notice of any Change that would:

(a) relocate the primary or secondary hosting region of the Platform;

(b) replace a sub-processor that hosts or processes Licensee Data;

(c) alter the encryption, authentication or access-control architecture of the Platform; or

(d) require Licensee to modify its venue infrastructure, Scanning Equipment configuration or integrations with the Platform.

7.3 **Change Freezes.** Licensor shall observe the change freezes requested by Licensee under Section 5.4 of the Service Level Schedule.

7.4 **Emergency Changes.** Licensor may implement a Change without following the notice period in Section 7.2 where the Change is required to remediate a Critical Vulnerability or a Security Incident, provided that Licensor shall notify Licensee's Quality Representative as soon as reasonably practicable and in any event within twenty-four (24) hours after implementation.

## 8. AUDITS AND ASSESSMENTS

8.1 **Third-Party Reports.** Licensor shall obtain, not less than once in each calendar year, a SOC 2 Type II report covering the Platform and its hosting infrastructure and addressing the security, availability and confidentiality criteria, and shall provide it to Licensee in accordance with Section 8.9 of the Agreement.

8.2 **Questionnaires.** Licensor shall complete Licensee's reasonable written security and quality questionnaires within thirty (30) days after receipt, not more than once in any twelve (12) month period except following a Security Incident or as required by a regulator or the card networks.

8.3 **On-Site Assessment.** Following a Security Incident, or where a third-party report under Section 8.1 identifies a qualified opinion or a material exception, Licensee or an independent assessor appointed by Licensee and bound by written confidentiality obligations may, on not less than fifteen (15) Business Days' prior written notice, conduct an assessment of Licensor's compliance with this Quality Agreement. Any assessment shall be conducted during normal business hours, in a manner that minimizes disruption to Licensor's operations and does not compromise the security of other Licensor customers' data. Each Party shall bear its own costs of any assessment.

8.4 **Regulatory Inquiries.** Licensor shall provide reasonable assistance to Licensee in responding to any inquiry from a regulator, card network or acquiring bank relating to the Platform or Licensee's use of it.

8.5 **Findings.** Licensor shall address any material finding arising from a report under Section 8.1 or an assessment under Section 8.3 through a CAPA in accordance with Section 9.

## 9. CORRECTIVE AND PREVENTIVE ACTION

9.1 **Triggers.** Licensor shall prepare a CAPA:

(a) following any Security Incident;

(b) following any Severity Level 1 Incident for which a root cause analysis is delivered under Section 3.7 of the Service Level Schedule;

(c) where a test under Section 6.3 identifies a material deficiency; and

(d) where a material finding arises from a report or assessment under Section 8.

9.2 **Content.** Each CAPA shall identify the issue, its root cause, the corrective actions to address the issue, the preventive actions to prevent its recurrence, the persons responsible for each action and target completion dates.

9.3 **Delivery and Tracking.** Licensor shall deliver each CAPA to Licensee's Quality Representative within fifteen (15) Business Days after the triggering event or, where the trigger is a root cause analysis or incident report, within fifteen (15) Business Days after delivery of that analysis or report. Licensor shall report on the status of all open CAPAs at each quarterly quality review and shall notify Licensee promptly if any target completion date is likely to be missed.

9.4 **Licensee Input.** Licensee may provide comments on any CAPA within ten (10) Business Days after receipt, and Licensor shall consider those comments in good faith.

## 10. GOVERNANCE

10.1 **Quality Representatives.** Each Party shall appoint a Quality Representative with appropriate seniority and expertise to serve as its principal point of contact for matters under this Quality Agreement, and shall notify the other Party in writing of the name and contact details of its Quality Representative within ten (10) Business Days after the Quality Agreement Effective Date and promptly upon any change.

10.2 **Quarterly Quality Reviews.** The Quality Representatives, together with such other personnel as either Party considers appropriate, shall meet not less than once in each calendar quarter to review:

(a) the register of Security Incidents maintained under Section 4.8;

(b) the status of Vulnerability remediation under Section 5.6 and penetration test findings under Section 5.7;

(c) significant Changes completed or planned under Section 7;

(d) the status of open CAPAs under Section 9; and

(e) any other matter relating to the quality or security of the Platform that either Party wishes to raise.

10.3 **Relationship to Project Meetings.** Quarterly quality reviews may be held together with the monthly meetings of the Parties' project managers described in Section 4.2 of the Agreement, provided that the matters listed in Section 10.2 are specifically addressed.

10.4 **Escalation.** Any disagreement between the Quality Representatives concerning compliance with this Quality Agreement that is not resolved within ten (10) Business Days may be escalated by either Party in accordance with Section 17.2 of the Agreement.

## 11. LICENSEE RESPONSIBILITIES

11.1 **Licensee Cooperation.** Licensee shall:

(a) comply with the obligations relating to Authorized User credentials in Sections 3.2 and 5.4 of the Agreement;

(b) configure and use the Platform's role-based access controls in accordance with the Documentation;

(c) notify Licensor promptly upon becoming aware of any suspected compromise of the Platform, any Scanning Equipment or any Authorized User credential;

(d) maintain the venue infrastructure for which it is responsible under Section 5.2 of the Agreement in accordance with the minimum specifications in the Documentation, including network segmentation of the Scanning Equipment from guest wireless networks at each Licensed Venue; and

(e) provide reasonable cooperation in the investigation of any Security Incident.

11.2 **Lost or Stolen Equipment.** Licensee shall report any lost or stolen Scanning Equipment to Licensor through the Support Portal within twenty-four (24) hours after Licensee becomes aware of the loss, so that Licensor may remotely lock or wipe the device.

## 12. TERM

12.1 **Duration.** This Quality Agreement takes effect on the Quality Agreement Effective Date and shall remain in force for so long as the Agreement remains in force.

12.2 **Survival.** Sections 3.4, 4.5, 4.6 and 4.8 shall survive expiry or termination of this Quality Agreement for so long as Licensor retains any Licensee Data or records relating to the Platform.

## 13. GENERAL

13.1 **Incorporation.** This Quality Agreement forms part of the Contract Documents and is incorporated into the Agreement by reference.

13.2 **Notices.** Notices under this Quality Agreement shall be given in accordance with Section 18.1 of the Agreement, except that operational communications between the Quality Representatives may be given by email.

13.3 **Governing Law.** This Quality Agreement shall be governed by the law governing the Agreement under Section 17.1 of the Agreement, and Sections 17.2 through 17.4 of the Agreement shall apply to any dispute arising out of or relating to this Quality Agreement.

13.4 **Amendment.** This Quality Agreement may be amended only by a written instrument signed by authorized representatives of both Parties.

13.5 **Waiver.** Section 18.8 of the Agreement applies to this Quality Agreement as if set out in full.

13.6 **Severability.** If any provision of this Quality Agreement is held invalid, illegal or unenforceable in any respect, that provision shall be enforced to the maximum extent permissible and the remaining provisions shall continue in full force and effect.

13.7 **Counterparts.** This Quality Agreement may be executed in counterparts, each of which shall be deemed an original and all of which together shall constitute one instrument. Signatures delivered by electronic means shall be deemed original signatures for all purposes.

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Effective Date.

**KOGOUL SYSTEMS, INC.**

By: ______________________________
Name: Danielle M. Varkoni
Title: Chief Revenue Officer
Date: March 16, 2026

**SOURETH LIVE ENTERTAINMENT, LLC**

By: ______________________________
Name: Marcus T. Ellery
Title: Chief Operating Officer
Date: March 16, 2026

---

## Annex 1: Quality Representatives and Security Contacts

| Role | Licensor | Licensee |
|---|---|---|
| Quality Representative | Director of Platform Quality | Vice President of Venue Operations |
| Security incident notification contact | Chief Information Security Officer | Chief Legal Officer (legal@soureth.com) |
| Escalation contact | Vice President of Customer Success | Chief Operating Officer |
| Operational email | quality@kogoulsystems.com | venueops@soureth.com |

Each Party may update its contacts by written notice to the other Party's Quality Representative in accordance with Section 10.1.

## Annex 2: Minimum Annual Deliverables

| Deliverable | Section | Frequency |
|---|---|---|
| SOC 2 Type II report | 8.1 | Annually |
| PCI DSS attestation of compliance | 5.2 | Annually |
| Penetration test executive summary | 5.7 | Annually and after each major version release |
| Incident response plan tabletop exercise summary | 4.7 | Annually, on request |
| Business continuity and disaster recovery readiness confirmation | 6.5 | By March 31 each year |
| Quality Management System internal audit and management review | 3.2(g) | Annually |
| Quarterly quality review | 10.2 | Quarterly |