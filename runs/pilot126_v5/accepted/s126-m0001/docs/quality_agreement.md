# QUALITY AGREEMENT

**Customer Data Handling, Record Integrity and Incident Response for the KogeinLab LIMS Laboratory Information Management Platform**

This Quality Agreement (this "**Quality Agreement**") is entered into as of June 15, 2026 (the "**QA Effective Date**") by and between **Kogein Systems, LLC**, a Texas limited liability company with its principal place of business at 4410 Bee Cave Road, Suite 300, Austin, Texas 78746 ("**Licensor**"), and **Zovath Veterinary Diagnostics, Inc.**, a Delaware corporation with its principal place of business at 1200 Harmon Parkway, Suite 500, Columbus, Ohio 43215 ("**Licensee**"). Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## RECITALS

A. Licensor and Licensee are parties to a Software License and Subscription Agreement dated as of March 2, 2026 (the "**License Agreement**"). Under it, Licensor licenses, hosts and supports the KogeinLab LIMS laboratory information management platform (the "**Licensed Software**") for use at Licensee's veterinary reference laboratories.

B. Section 2.2 of the License Agreement requires the Parties to enter into a quality agreement before Customer Data is loaded into the production instance of the Licensed Software.

C. This Quality Agreement is that quality agreement. It sets out the Parties' respective responsibilities for the handling, security, retention and integrity of Customer Data and for responding to incidents affecting Customer Data.

The Parties therefore agree as follows.

## 1. PURPOSE AND SCOPE

1.1 **Purpose.** This Quality Agreement allocates the Parties' quality-related responsibilities for the Licensed Software and Customer Data. Its aim is to keep laboratory records created, stored and reported through the Licensed Software accurate, complete, attributable and available. It is also intended to support Licensee in meeting the laboratory accreditation standards identified in Section 2.7 of Statement of Work No. 1 under the License Agreement.

1.2 **Scope.** This Quality Agreement applies to:

(a) the production, validation and training environments of the Licensed Software maintained by Licensor under Section 4.1 of the License Agreement;

(b) all Customer Data in the custody or control of Licensor or its Subcontractors, including backup copies;

(c) the Support Services, to the extent they involve access to or processing of Customer Data; and

(d) Updates, Upgrades, configuration changes and interface changes deployed to Licensee's environments.

1.3 **Relationship to the License Agreement.** This Quality Agreement is incorporated into and forms part of the License Agreement under Section 2.2 of the License Agreement. Licensee's ownership of Customer Data and the restrictions on Licensor's use of Customer Data are governed by Section 6 of the License Agreement.

## 2. DEFINITIONS

2.1 **License Agreement Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the License Agreement, including "Authorized User," "Business Day," "Customer Data," "Documentation," "Hosting Environment," "Licensed Sites," "Subcontractor," "Support Services," "Updates" and "Upgrades."

2.2 "**Audit Trail**" means a secure, computer-generated, time-stamped record that independently records the date and time of, and the identity of the user or system process responsible for, each creation, modification, verification, release, amendment or deletion of a record in the Licensed Software. It includes the prior value of any modified field and, where the Licensed Software requires one, the reason for the change.

2.3 "**CAPA**" means a corrective and preventive action plan that identifies the root cause of a Deviation, Security Event or Data Incident, the corrective actions taken or to be taken, the preventive actions designed to prevent recurrence, the responsible persons and the target completion dates.

2.4 "**Data Incident**" means any unauthorized access to, or acquisition, use, disclosure, alteration, corruption, loss or destruction of, Customer Data while in the custody or control of Licensor or its Subcontractors, solely to the extent caused by the gross negligence or willful misconduct of Licensor or its Subcontractors or their respective personnel.

2.5 "**Deviation**" means any departure from this Quality Agreement, the Documentation, an approved procedure or validated state, or the Service Levels, that affects or could reasonably affect the accuracy, completeness, integrity or availability of Customer Data.

2.6 "**GxP-Relevant Change**" means any change to the Licensed Software, the Hosting Environment, a configuration or an interface that affects or could reasonably affect: the way laboratory results are calculated, verified, stored, reported or transmitted; Audit Trail functionality; user access controls; or the integrity of Customer Data.

2.7 "**Quality Contact**" means the individual designated by each Party under Section 3.3.

2.8 "**Retention Period**" has the meaning given in Section 7.2.

2.9 "**Security Event**" means any actual or reasonably suspected event that compromises or threatens the confidentiality, integrity or availability of Customer Data or of the Hosting Environment, whether or not it is later determined to be a Data Incident.

2.10 "**Validated State**" means the configuration of the Licensed Software and the Hosting Environment as documented in Licensee's approved validation package, as maintained through change control under Section 8.

## 3. RESPONSIBILITIES AND GOVERNANCE

3.1 **General Allocation.** Licensor is responsible for the design, development, hosting, security, maintenance and operational qualification of the Licensed Software and the Hosting Environment. Licensee is responsible for its laboratory procedures, its use of the Licensed Software by Authorized Users, its final validation decisions and the content of results released to its clients. The responsibility matrix in Appendix A sets out the allocation in more detail.

3.2 **Quality Systems.** Each Party shall maintain a documented quality management system appropriate to its responsibilities under this Quality Agreement. Licensor's quality management system shall include written procedures for software development life cycle management, configuration management, change control, release management, incident management, problem management, backup and recovery, and personnel training.

3.3 **Quality Contacts.** Within five (5) Business Days after the QA Effective Date, each Party shall designate in writing a Quality Contact with sufficient authority and knowledge to administer this Quality Agreement, and a deputy who shall act when the Quality Contact is unavailable. A Party may change its Quality Contact or deputy by written notice to the other Party.

3.4 **Quality Review Meetings.** The Quality Contacts shall meet at least quarterly. They may meet more often by agreement or following any Data Incident. At each meeting they shall review open Deviations and CAPAs, Security Events, change control activity, audit findings, backup and restoration test results and any proposed amendments to this Quality Agreement. Licensor shall prepare written minutes and circulate them within five (5) Business Days after each meeting.

3.5 **Training.** Licensor shall ensure that all personnel and Subcontractor personnel with access to Customer Data or to Licensee's environments are trained in the procedures relevant to their role, in data integrity principles and in Licensor's information security policies, before they are granted access and at least annually after that. Licensor shall keep training records and make them available to Licensee on request.

## 4. DATA HANDLING AND SEGREGATION

4.1 **Logical Segregation.** Licensor shall logically segregate Customer Data from the data of Licensor's other customers in each environment, so that no other customer of Licensor can access Customer Data. Licensor shall use tenant-level access controls and unique encryption keys for Licensee's production database.

4.2 **Environment Separation.** Licensor shall keep the production, validation and training environments separate. Licensor shall not copy production Customer Data into the validation or training environment without Licensee's prior written approval. Where Licensee approves such a copy, Licensor shall apply the masking or de-identification measures that Licensee specifies to client and animal owner information before the copy is made available.

4.3 **Data Location.** Licensor shall store and process Customer Data only within the continental United States, in accordance with Section 4.1 of the License Agreement and Section B.5 of Exhibit B to the License Agreement.

4.4 **Encryption.** Licensor shall encrypt Customer Data in transit using Transport Layer Security version 1.2 or higher. It shall encrypt Customer Data at rest, including in backup copies, using AES with a key length of at least 256 bits or an equivalent industry-standard algorithm. Licensor shall manage encryption keys through a dedicated key management service, rotate keys at least annually and restrict access to keys to named personnel with a documented need.

4.5 **Data Minimization by Licensor Personnel.** Licensor personnel shall access production Customer Data only to the extent necessary to provide the Support Services or to perform an activity authorized under this Quality Agreement. Wherever practicable, Licensor shall diagnose and resolve support issues using metadata, logs or the validation environment rather than production Customer Data.

4.6 **Removable Media and End-User Devices.** Licensor shall not store Customer Data on removable media, personal devices or unencrypted end-user devices.

## 5. ACCESS CONTROLS

5.1 **Licensee User Administration.** Licensee is responsible for creating, modifying and deactivating Authorized User accounts and assigning roles within the Licensed Software. Licensee shall deactivate the account of any Authorized User who no longer requires access within one (1) Business Day after that person's departure or change in role.

5.2 **Licensor Administrative Access.** Licensor shall restrict administrative and privileged access to Licensee's environments to named Licensor personnel whose roles require it. All such access must use unique credentials and multi-factor authentication. Licensor shall maintain a current list of personnel with privileged access to Licensee's production environment and shall provide it to Licensee on request.

5.3 **Access Reviews.** Licensor shall review privileged access to Licensee's environments at least quarterly and shall remove any access that is no longer required. Licensor shall provide Licensee with a reconciliation of the list of user accounts in the Licensed Software at least quarterly, so that Licensee can perform its own periodic review of Authorized User access.

5.4 **Authentication Settings.** The Licensed Software shall enforce the password complexity, lockout, session timeout and multi-factor authentication settings configured by Licensee within the parameters supported by the Documentation. Licensor shall not change those settings without Licensee's prior written approval.

5.5 **Electronic Signatures.** Where the Licensed Software applies an electronic signature to verify or release a laboratory result, the signature shall be uniquely linked to the signing Authorized User, shall record the date, time and meaning of the signature, and shall not be capable of being excised, copied or otherwise transferred to falsify a record.

## 6. AUDIT TRAILS AND RECORD INTEGRITY

6.1 **Audit Trail Functionality.** Licensor shall ensure that Audit Trail functionality is enabled for all records in the Licensed Software that relate to accessioning, test orders, results, result verification and release, report amendments, quality control data, reagent lot records and user administration. Licensor shall not provide any means for Authorized Users or Licensor personnel to disable, modify or delete Audit Trail entries.

6.2 **Audit Trail Retention.** Audit Trail entries form part of the Customer Data to which they relate. They shall be retained for at least as long as that Customer Data and shall be reviewable and exportable by Licensee in human-readable form.

6.3 **Data Integrity Principles.** Each Party shall manage the records within its responsibility so that they are attributable, legible, contemporaneous, original and accurate, and are also complete, consistent, enduring and available.

6.4 **Time Synchronization.** Licensor shall synchronize all servers in the Hosting Environment with an authoritative time source. Time stamps in Audit Trails and reports shall reflect the local time of the Licensed Site concerned or, where they reflect Coordinated Universal Time, shall identify the offset.

6.5 **Result Amendments.** The Licensed Software shall retain the original version of any released result or report that is later amended. It shall identify the amended report as amended to the recipient and record the reason for amendment entered by the Authorized User.

6.6 **Interface Integrity.** Licensor shall monitor the interfaces maintained under Section 4.6 of the License Agreement for transmission failures, rejected messages and queue backlogs. Licensor shall notify Licensee's Quality Contact within four (4) hours after detecting any interface failure that has caused or may cause results to be lost, duplicated, misassigned or not transmitted.

## 7. BACKUP, RETENTION AND DESTRUCTION

7.1 **Backup.** Licensor shall back up Customer Data in accordance with Section B.5 of Exhibit B to the License Agreement. Licensor shall monitor every backup job and shall promptly investigate and remediate any failed backup.

7.2 **Retention Period.** Licensor shall retain Customer Data in the production instance for the duration of the Term, or for any longer period Licensee specifies in writing to meet its record retention obligations under applicable law or accreditation standards (the "**Retention Period**"). Licensor shall not purge or archive Customer Data from the production instance except on Licensee's written instruction.

7.3 **Restoration Testing.** Licensor shall test the restoration of Customer Data from backup at least semi-annually, and shall provide Licensee with a written summary of each test. The summary shall confirm whether the recovery point objective and recovery time objective in Section B.5 of Exhibit B to the License Agreement were met.

7.4 **Archiving.** If Licensee instructs Licensor to archive Customer Data, Licensor shall keep archived Customer Data retrievable by Licensee within five (5) Business Days after Licensee's request, in a form that preserves the associated Audit Trail.

7.5 **Destruction.** When Customer Data is to be destroyed under Section 6.5 of the License Agreement, or on Licensee's written instruction, Licensor shall destroy it, and cause its Subcontractors to destroy it, using methods consistent with NIST Special Publication 800-88 (or its successor) so that it cannot be recovered. Customer Data in backup copies shall be destroyed no later than the end of the normal backup rotation cycle, which shall not exceed ninety (90) days. Licensor shall provide a written certificate of destruction signed by an officer of Licensor that identifies the data destroyed, the method used and the date of destruction.

7.6 **Legal Holds.** Licensor shall suspend destruction of any Customer Data that Licensee identifies in writing as subject to a legal hold until Licensee notifies Licensor that the hold has been released.

## 8. VALIDATION AND CHANGE CONTROL

8.1 **Validation Responsibilities.** Licensor shall provide the validation support described in Section 2.6 of Statement of Work No. 1 under the License Agreement. Licensee is responsible for approving its validation plan and for deciding whether the Licensed Software is fit for its intended use at each Licensed Site.

8.2 **Change Classification.** Licensor shall classify every proposed change to the Licensed Software, the Hosting Environment, a configuration or an interface affecting Licensee's environments as either a GxP-Relevant Change or another change. It shall document the classification and the basis for it in its change control records.

8.3 **Notice of GxP-Relevant Changes.** Licensor shall give Licensee written notice of each GxP-Relevant Change at least thirty (30) days before deploying it to Licensee's production environment. The notice shall include release notes, an impact assessment and a summary of Licensor's testing. This Section 8.3 is in addition to Section 3.5 of the License Agreement.

8.4 **Validation Window.** On Licensee's request, Licensor shall deploy each GxP-Relevant Change to Licensee's validation environment at least thirty (30) days before production deployment, so that Licensee may perform any regression testing or validation activities it considers necessary. Licensor shall correct any defect identified by Licensee during that testing before production deployment, or shall agree with Licensee in writing on a remediation plan.

8.5 **Emergency Changes.** Licensor may deploy a change to the production environment on shorter notice where reasonably necessary to address a Severity 1 issue or a Security Event. In that case Licensor shall notify Licensee's Quality Contact before deployment, or as soon as practicable afterwards, and shall provide the documentation described in Section 8.3 within five (5) Business Days after deployment.

8.6 **Configuration Records.** Licensor shall maintain a configuration baseline for Licensee's production environment reflecting the Validated State, and shall update it following each change. Licensor shall provide Licensee with a copy of the current configuration baseline on request.

8.7 **Licensee Configuration Changes.** Licensee is responsible for its own change control over configuration changes made by its Authorized Users within the Licensed Software, such as changes to test definitions, reference ranges and report templates.

## 9. SECURITY EVENTS AND DATA INCIDENTS

9.1 **Detection and Monitoring.** Licensor shall continuously monitor the Hosting Environment and the Licensed Software for Security Events. It shall maintain intrusion detection, endpoint protection and centralized logging, and shall retain security logs for at least twelve (12) months.

9.2 **Notification of Security Events.** Licensor shall notify Licensee's Quality Contact and Licensee's designated security contact of any Security Event affecting Licensee's environments or Customer Data without undue delay, and in any event within twenty-four (24) hours after Licensor becomes aware of it. The initial notice may be given by telephone or e-mail and shall be confirmed in writing.

9.3 **Notification of Data Incidents.** Licensor shall notify Licensee of any Data Incident in accordance with Section 8.4 of the License Agreement. The notice shall be given without undue delay, and in any event within forty-eight (48) hours after Licensor becomes aware of the Data Incident.

9.4 **Content of Notices.** Each notice under Section 9.2 or 9.3 shall describe, to the extent known at the time: (a) the nature of the event; (b) the categories and approximate volume of Customer Data and the Licensed Sites affected; (c) the time of the event and of its discovery; (d) the measures taken or proposed to contain it; and (e) a Licensor contact who can provide further information. Licensor shall supplement the notice as further information becomes available.

9.5 **Investigation and Containment.** Licensor shall promptly investigate each Security Event, take all reasonable steps to contain it and mitigate its effects, and preserve all relevant logs, records and other evidence. Licensor shall give Licensee written status updates at least daily until the Security Event is contained, and at reasonable intervals after that.

9.6 **Incident Report and CAPA.** Within fifteen (15) Business Days after containment of a Security Event, Licensor shall give Licensee a written incident report describing the root cause, the Customer Data affected, the actions taken and any remaining risk, together with a CAPA. Licensor shall implement the CAPA by its target dates and report progress at each quality review meeting until it is closed.

9.7 **Cooperation with Notifications.** Licensor shall cooperate with Licensee in connection with any notice to clients, animal owners, regulators, accreditation bodies or other persons under Section 8.4 of the License Agreement. Licensor shall not notify any of Licensee's clients or animal owners of a Security Event without Licensee's prior written approval, except where Licensor is required by law to do so.

9.8 **Restoration of Customer Data.** Where a Security Event results in the loss, corruption or alteration of Customer Data, Licensor shall restore the affected Customer Data from the most recent unaffected backup and shall assist Licensee in reconciling and re-entering any data created after that backup.

## 10. AUDITS, INSPECTIONS AND DEVIATIONS

10.1 **Quality Audits.** In addition to its audit rights under Section 8.2 of the License Agreement, Licensee or its designee may conduct a quality audit of Licensor's procedures, records and facilities relevant to this Quality Agreement. Licensee shall give at least thirty (30) days' notice and may audit not more than once in any twelve (12) month period, except following a Data Incident or a material Deviation, or where requested by an accreditation body. Licensor shall make relevant personnel, procedures and records available during the audit.

10.2 **Audit Findings.** Licensee shall provide Licensor with a written summary of audit findings within thirty (30) days after the audit. Licensor shall respond within thirty (30) days after receiving the findings with a CAPA addressing each finding, and shall implement the CAPA by the agreed dates.

10.3 **Accreditation Body Inspections.** If an accreditation body or regulator requests information about the Licensed Software or Licensor's processes in connection with an inspection or assessment of Licensee, Licensor shall provide reasonable assistance. This includes supplying documentation and, where requested, making knowledgeable personnel available by video conference.

10.4 **Deviations.** Each Party shall document each Deviation within its area of responsibility. Licensor shall notify Licensee's Quality Contact of any Deviation by Licensor that affects or may affect Customer Data within two (2) Business Days after identifying it. The responsible Party shall investigate the Deviation, assess its impact on laboratory results, and prepare a CAPA where appropriate.

10.5 **Complaints.** If Licensee receives a complaint from a client that may relate to the performance of the Licensed Software, Licensee may refer it to Licensor through the help desk. Licensor shall investigate and report its findings to Licensee within the resolution times in Exhibit B to the License Agreement that apply to the severity assigned.

## 11. SUBCONTRACTORS

11.1 **Flow-Down.** Licensor shall impose on each Subcontractor with access to Customer Data written obligations no less protective of Customer Data than those in this Quality Agreement, as required by Section 8.6 of the License Agreement.

11.2 **Oversight.** Licensor shall assess each such Subcontractor's security and quality controls before engagement and at least annually after that, including by reviewing available independent assurance reports. Licensor shall provide Licensee with a summary of each assessment on request.

11.3 **Subcontractor Events.** Security Events and Deviations occurring at or caused by a Subcontractor shall be handled under this Quality Agreement as if they had occurred at or been caused by Licensor.

## 12. QUALITY RECORDS

12.1 **Records.** Licensor shall maintain complete and accurate records of its activities under this Quality Agreement. These include change control records, validation and test records, configuration baselines, access reviews, backup and restoration test records, training records, Security Event records, incident reports, Deviation records and CAPAs.

12.2 **Retention.** Licensor shall retain the records described in Section 12.1 for the Term and for at least three (3) years after expiration or termination of the License Agreement, or for any longer period Licensee notifies to Licensor as required by applicable law or accreditation standards.

12.3 **Access.** Licensor shall make the records described in Section 12.1 available to Licensee within ten (10) Business Days after a written request, or sooner where an accreditation body or regulator has requested them.

## 13. TERM AND REVIEW

13.1 **Term.** This Quality Agreement takes effect on the QA Effective Date and continues for so long as the License Agreement remains in effect. It also continues during any Transition Period under Section 13.6 of the License Agreement and for as long as Licensor or any Subcontractor retains any Customer Data.

13.2 **Periodic Review.** The Quality Contacts shall review this Quality Agreement at least every two (2) years, and also following any material change to the Licensed Software, the Hosting Environment, applicable accreditation standards or the Licensed Sites. They shall propose any amendments they consider necessary. No amendment is effective until made under Section 14.3.

## 14. GENERAL

14.1 **Notices.** Formal notices under this Quality Agreement shall be given in accordance with Section 17.1 of the License Agreement. Operational communications between the Quality Contacts, including notices under Sections 6.6, 9.2 and 10.4, may be given by e-mail or telephone as provided in those Sections.

14.2 **Confidentiality.** Audit reports, incident reports, CAPAs, configuration baselines and other records exchanged under this Quality Agreement are Confidential Information of the disclosing Party and are subject to Section 9 of the License Agreement.

14.3 **Amendment.** This Quality Agreement may be amended only by a written instrument signed by authorized representatives of both Parties. Changes to the Quality Contacts under Section 3.3 do not require an amendment.

14.4 **Headings.** Headings are for convenience only and do not affect interpretation.

14.5 **Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means are effective as original signatures.

## SIGNATURES

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorized representatives as of the QA Effective Date.

**KOGEIN SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: June 15, 2026

**ZOVATH VETERINARY DIAGNOSTICS, INC.**

By: ______________________________
Name: Margaret L. Ostrander
Title: President and Chief Executive Officer
Date: June 15, 2026

## APPENDIX A: RESPONSIBILITY MATRIX

R = responsible; A = approves; S = supports; I = informed.

| Activity | Licensor | Licensee |
|---|---|---|
| Hosting Environment security and operation | R | I |
| Logical segregation and encryption of Customer Data | R | I |
| Authorized User account creation and deactivation | S | R |
| Privileged access management for Licensor personnel | R | I |
| Quarterly access reviews | R (privileged) | R (Authorized Users) |
| Audit Trail functionality and protection | R | I |
| Review of Audit Trails for laboratory records | S | R |
| Backup and restoration testing | R | I |
| Retention Period instructions and legal holds | S | R |
| Destruction of Customer Data and certification | R | A |
| Installation and operational qualification | R | A |
| Performance qualification and UAT | S | R |
| Final validation decision | S | R |
| Classification and notice of GxP-Relevant Changes | R | I |
| Regression testing of GxP-Relevant Changes | S | R |
| Licensee configuration changes (test definitions, reference ranges, report templates) | S | R |
| Interface monitoring | R | I |
| Security Event detection, notification and investigation | R | I |
| Notices to clients, animal owners, regulators and accreditation bodies | S | R |
| Incident reports and CAPAs for Licensor-side events | R | A |
| Subcontractor oversight | R | I |
| Support for accreditation body inspections | S | R |

## APPENDIX B: QUALITY CONTACTS

| | Licensor | Licensee |
|---|---|---|
| Quality Contact | To be designated under Section 3.3 | To be designated under Section 3.3 |
| Deputy | To be designated under Section 3.3 | To be designated under Section 3.3 |
| Security contact for Section 9.2 notices | security@kogeinsystems.com | security@zovathdx.com |