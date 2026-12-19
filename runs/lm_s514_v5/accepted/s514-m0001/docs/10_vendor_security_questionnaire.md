# VENDOR SECURITY QUESTIONNAIRE: RESPONSE

**Respondent:** Mibeir Practice Systems, Inc.

**Requesting Organization:** Kimoul Dental Partners, LLC

**Product / Service Assessed:** Chairside cloud dental practice-management and dental-imaging platform, with related implementation, data-migration and support services

**Questionnaire Reference:** Kimoul Third-Party Risk Assessment, Healthcare SaaS (Version 3.2)

**Response Date:** December 12, 2025

**Classification:** Confidential Information of Mibeir Practice Systems, Inc., provided under the Mutual Non-Disclosure Agreement between Kimoul Dental Partners, LLC and Mibeir Practice Systems, Inc. dated as of October 27, 2025

## 1. INTRODUCTION AND BASIS OF RESPONSE

**1.1 Purpose.** Mibeir Practice Systems, Inc. ("**Mibeir**") provides this document in response to the vendor security questionnaire issued by Kimoul Dental Partners, LLC ("**Kimoul**") on November 17, 2025. Kimoul issued the questionnaire as part of its evaluation of the Chairside platform (the "**Platform**") for use at the dental clinics it operates or manages. Mibeir's responses describe the Platform, its hosting environment and Mibeir's information security program as they stand on the Response Date.

**1.2 Respondents.** Mibeir's Security Operations function prepared these responses, with input from Mibeir's Site Reliability, Database Engineering, Imaging Platform, Identity Services, Legal and Customer Operations teams. Mibeir's Chief Information Security Officer reviewed and approved them.

**1.3 Supporting Documents.** Mibeir has made the following documents available to Kimoul's Chief Information Security Officer in the parties' secure data room. Access is view-only, in accordance with Exhibit B of the Mutual Non-Disclosure Agreement:

(a) SOC 2 Type II report covering the Platform, for the period October 1, 2024 through September 30, 2025;

(b) executive summary of the most recent independent penetration test of the Platform, completed August 2025;

(c) information security policy index and table of contents;

(d) incident response plan summary;

(e) business continuity and disaster recovery plan summary and the summary results of the most recent annual failover test; and

(f) current subprocessor list.

**1.4 Status of Responses.** These responses are given for Kimoul's vendor security review only. Any security and data protection commitments between the parties will be those in the definitive agreements, if and when executed. Mibeir will notify Kimoul's security contact before those agreements are executed if any response in this document ceases to be accurate in a material respect.

**1.5 Response Key.** "Yes" means the control is in place across the Platform's production environment on the Response Date. "Partial" means the control is in place but not across all relevant systems, with the gap explained. "N/A" means the question does not apply to the Platform, with the reason given.

## 2. COMPANY AND GOVERNANCE

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 2.1 | Provide your legal name, entity type and jurisdiction of organization. | — | Mibeir Practice Systems, Inc., a Delaware corporation. Principal office: 500 Delaware Avenue, Suite 900, Wilmington, Delaware 19801. |
| 2.2 | Do you have a designated individual responsible for information security? | Yes | Mibeir's Chief Information Security Officer reports to the Chief Executive Officer and presents to the Board of Directors quarterly. |
| 2.3 | Do you have a designated HIPAA Privacy Officer and Security Officer? | Yes | The Vice President, Legal serves as Privacy Officer. The Chief Information Security Officer serves as Security Officer. |
| 2.4 | Do you maintain a written information security program approved by management? | Yes | The program comprises twenty-three (23) written policies mapped to the HIPAA Security Rule and the AICPA Trust Services Criteria. The policies are reviewed and approved annually, most recently in June 2025. |
| 2.5 | Do you act as a business associate to HIPAA covered entities? | Yes | Mibeir acts as a business associate, or subcontractor business associate, to dental practices, dental support organizations and dental service organizations. Mibeir enters into business associate terms with each customer that processes PHI on the Platform. |
| 2.6 | Have you been subject to any regulatory enforcement action, resolution agreement or civil monetary penalty relating to privacy or security in the past five years? | No | — |
| 2.7 | Do you maintain cyber liability insurance? | Yes | Mibeir carries cyber liability and network security and privacy insurance with limits of $10,000,000 per claim and in the aggregate, covering notification costs, regulatory fines and penalties where insurable, and data restoration. It also carries technology errors and omissions insurance with limits of $5,000,000. Certificates are available on request. |

## 3. SECURITY CERTIFICATIONS AND ASSESSMENTS

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 3.1 | Do you hold a current SOC 2 Type II report covering the in-scope service? | Yes | The current report covers the Security, Availability and Confidentiality Trust Services Criteria for the period October 1, 2024 through September 30, 2025. The auditor issued an unqualified opinion with no exceptions noted. Mibeir provides bridge letters for the periods between reports. |
| 3.2 | Do you hold ISO/IEC 27001 or HITRUST certification? | No | Mibeir relies on its SOC 2 Type II report. Mibeir's hosting provider holds both SOC 2 Type II and ISO/IEC 27001 attestations for the data centers used by the Platform (see Section 10). |
| 3.3 | Do you conduct independent penetration testing? | Yes | An independent third-party firm tests the Platform at least annually, and after any material change to the Platform's architecture. Testing covers the web application, APIs, authentication service, imaging services and external network perimeter. The most recent test was completed in August 2025, and all findings rated high or critical were remediated and retested before the report was finalized. |
| 3.4 | Do you conduct vulnerability scanning? | Yes | Authenticated vulnerability scans of production infrastructure run at least monthly. Container images and application dependencies are scanned on every build. |
| 3.5 | What are your remediation timeframes for vulnerabilities? | — | Critical: within fifteen (15) days. High: within thirty (30) days. Medium: within ninety (90) days. Low: in the ordinary release cycle. Exceptions require documented risk acceptance by the Chief Information Security Officer. |
| 3.6 | Do you conduct an annual HIPAA risk analysis? | Yes | Mibeir conducts a risk analysis of the Platform at least annually and after any material change to its architecture or hosting environment. The most recent analysis was completed in July 2025. A summary of results is available to customers on request. |

## 4. DATA HANDLING AND LOCATION

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 4.1 | Where is customer data stored and processed? | — | Only in the United States. The primary production region is hosted by Northvale Cloud Services, Inc. in Ashburn, Virginia. The secondary region and backups are hosted by Northvale Cloud Services, Inc. in Columbus, Ohio. |
| 4.2 | Can customer data be accessed from outside the United States? | No | Production access is restricted to Mibeir personnel located in the United States. Access is enforced through conditional access policies that block sign-in from non-U.S. locations. Mibeir does not use offshore support or development personnel with access to customer data. |
| 4.3 | Is customer data logically segregated from other customers' data? | Yes | Each customer is provisioned as a separate enterprise tenant with its own database schema and separate image storage containers. Multi-location customers may configure each clinic as a separate practice within their tenant, with separate patient ledgers, fee schedules, provider records and tax identifiers. |
| 4.4 | Do you use customer data for any purpose other than providing the service? | No | Mibeir does not sell customer data. It does not use customer data for marketing or advertising, or to train or develop machine-learning or artificial-intelligence models, without the customer's prior written consent. Mibeir compiles operational and performance statistics that do not identify customers, practices, users or patients. Where any such statistics derive from PHI, the PHI is de-identified under 45 C.F.R. § 164.514. |
| 4.5 | Is customer data used in non-production environments? | No | Development and test environments use only synthetic data. Each customer's non-production training environment contains only de-identified or synthetic data unless the customer agrees otherwise in writing. |
| 4.6 | Who owns customer data? | — | The customer. Mibeir processes customer data only on the customer's instructions and to provide the contracted services. |
| 4.7 | Can customers export all of their data? | Yes | Customers can export practice-management data in delimited text or SQL format with a data dictionary, and images in DICOM format with associated patient and study metadata. Exports are available throughout the subscription term and for a post-termination transition period. |

## 5. ENCRYPTION AND KEY MANAGEMENT

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 5.1 | Is data encrypted in transit? | Yes | TLS 1.2 or higher is used for all connections to the Platform and between Platform services. TLS 1.0 and 1.1 are disabled. HTTP Strict Transport Security is enforced. |
| 5.2 | Is data encrypted at rest? | Yes | AES-256 encryption is applied to all databases, image stores, file attachments and backups. |
| 5.3 | How are encryption keys managed? | — | Keys are held in a dedicated key management service with role separation between key administrators and data administrators. Keys are rotated annually, and immediately if compromise is suspected. Key usage is logged. |
| 5.4 | Are endpoint devices used by your personnel encrypted? | Yes | All Mibeir laptops and workstations are company-managed, with full-disk encryption, endpoint detection and response software, and automated patching. Personal devices cannot access production systems or customer data. |
| 5.5 | Are imaging files encrypted in the local cache on clinic workstations? | Yes | The Chairside Imaging workstation agent encrypts cached image files with AES-256 and purges the cache on a configurable schedule, which defaults to seventy-two (72) hours. |

## 6. IDENTITY AND ACCESS MANAGEMENT

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 6.1 | Is multi-factor authentication required for administrative access to production? | Yes | MFA is enforced for all Mibeir administrative and production access, using phishing-resistant hardware security keys. |
| 6.2 | How is privileged access to production granted? | — | Privileged access is granted just in time. Each grant is linked to an approved change or support ticket, is time-limited and is logged. No standing administrative access to customer databases exists. |
| 6.3 | How often are access rights reviewed? | — | Quarterly, by system owners, with results recorded and exceptions remediated. |
| 6.4 | How quickly is access removed after a personnel change? | — | Within twenty-four (24) hours after a termination or role change, triggered automatically from the human resources system. |
| 6.5 | Does the Platform support customer single sign-on? | Yes | SAML 2.0 single sign-on is supported through the Chairside Enterprise Administration module. Customers can enforce MFA through their own identity provider. |
| 6.6 | Does the Platform support role-based access control for customer users? | Yes | Role-based access templates are available for standard clinic roles, including dentist, hygienist, dental assistant, front office, billing and clinic manager. Access can be restricted by location so that each user sees only the records needed for that user's role and clinic. |
| 6.7 | Does the Platform enforce unique user credentials? | Yes | Each user receives a unique login. Concurrent sessions from geographically inconsistent locations are flagged for review. Shared or generic accounts are not supported for clinical users. |
| 6.8 | Are personnel background-checked? | Yes | Background checks are completed before any individual is granted access to customer data, to the extent permitted by law. |
| 6.9 | Do personnel receive security and HIPAA training? | Yes | Personnel complete training before access is granted and annually after that. Engineering personnel also complete secure coding training each year. Mibeir maintains a sanctions policy for non-compliance. |

## 7. LOGGING, MONITORING AND AUDIT

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 7.1 | Do you log access to customer data? | Yes | The Platform logs every view, creation, modification, export and deletion of patient records and images, with user, timestamp, source address and record identifier. Mibeir administrative actions are logged centrally. |
| 7.2 | How long are audit logs retained? | — | Six (6) years. Customers can review and export their tenant's audit logs through the Enterprise Administration module. |
| 7.3 | Do you operate continuous security monitoring? | Yes | Security event monitoring runs twenty-four (24) hours a day, seven (7) days a week, through a security information and event management platform with correlated alerting. Alerts are triaged by Mibeir's on-call security engineers. |
| 7.4 | Are logs protected against tampering? | Yes | Logs are written to immutable, append-only storage with access limited to the Security Operations team. |
| 7.5 | Will you permit customer audits? | Yes | Mibeir supports customer audits on reasonable notice. Routine audit requests are normally satisfied by the SOC 2 Type II report and written responses to customer questions. Mibeir also supports audits following a security incident. |

## 8. APPLICATION SECURITY AND CHANGE MANAGEMENT

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 8.1 | Do you follow a documented secure development lifecycle? | Yes | Requirements include threat modeling for new features, peer code review for every change, static application security testing, and software composition analysis of dependencies before release. |
| 8.2 | Are development, test and production environments segregated? | Yes | They are separated by network and by account, with distinct access controls. Developers have no access to production data. |
| 8.3 | How are changes to production controlled? | — | Changes require a ticket, peer approval and passing automated test suites. Deployment runs through an automated pipeline. Emergency changes require post-implementation review within two (2) Business Days. |
| 8.4 | Do you give customers advance notice of releases? | Yes | Release notes are published to customers before deployment to production, except for urgent security fixes. Releases that change the user interface of core functions are deployed to the customer's training environment before production. |
| 8.5 | When is maintenance performed? | — | Scheduled maintenance is performed in defined overnight and weekend windows outside clinic operating hours, with advance notice through the support portal and by email. |
| 8.6 | Do you protect against common web application attacks? | Yes | Mibeir uses a web application firewall, input validation and output encoding, parameterized database queries, CSRF protection, and content security policies. Rate limiting is applied to authentication and API endpoints. |

## 9. INCIDENT RESPONSE AND BREACH NOTIFICATION

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 9.1 | Do you maintain a documented incident response plan? | Yes | The plan defines roles, severity classifications, escalation paths, evidence preservation, containment and recovery procedures, and customer communication steps. It is tested at least annually by tabletop exercise, most recently in September 2025. |
| 9.2 | Within what time will you notify customers of a security incident affecting their data? | — | Without undue delay and in any event within forty-eight (48) hours after discovery. Notice is given by telephone and email to the customer's designated security contact. |
| 9.3 | What information will your notification include? | — | To the extent then known, and supplemented as information becomes available: a description of the incident and the dates of the incident and its discovery; the categories and approximate volume of data affected; the affected individuals and locations; the likely consequences; containment and remediation measures; and a point of contact. |
| 9.4 | Will you notify patients or regulators directly? | No | The customer decides on notifications to individuals, regulators and the media. Mibeir will prepare and send customer-approved notifications on request. Mibeir makes direct notification only where it is itself required by law to do so, and then after consulting the customer where legally permitted. |
| 9.5 | Will you preserve forensic evidence? | Yes | Mibeir preserves relevant logs, forensic images and other evidence, and supports the customer's breach risk assessment. |
| 9.6 | Have you experienced a breach of unsecured PHI requiring notification under HIPAA in the past five years? | No | — |
| 9.7 | Do you carry out post-incident reviews? | Yes | Each significant incident receives a written root cause analysis covering timeline, cause, affected functions and locations, remediation and preventive measures with target dates. |

## 10. HOSTING, INFRASTRUCTURE AND SUBPROCESSORS

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 10.1 | Identify your hosting provider and data center locations. | — | Northvale Cloud Services, Inc. Primary production region: Ashburn, Virginia. Secondary region and backups: Columbus, Ohio. |
| 10.2 | Do your data centers hold independent security attestations? | Yes | Both facilities hold SOC 2 Type II and ISO/IEC 27001 attestations. Physical controls include controlled access, video surveillance and environmental protections. |
| 10.3 | List all subprocessors that may process customer data. | — | See Table 10.3 below. |
| 10.4 | Do you flow down data protection obligations to subprocessors? | Yes | Each subprocessor is bound by a written agreement with security and confidentiality obligations no less protective than those Mibeir accepts with its customers. The agreements meet the HIPAA subcontractor business associate requirements and restrict processing to the United States. |
| 10.5 | Will you notify customers of new subprocessors? | Yes | Mibeir gives customers advance written notice before engaging a new or replacement subprocessor, with the opportunity to object on reasonable data protection or security grounds. |
| 10.6 | Do you assess subprocessor security? | Yes | Mibeir reviews each subprocessor's attestation reports annually and assesses new subprocessors before engagement. |

**Table 10.3: Current Subprocessors**

| Subprocessor | Service | Location | Data Processed |
|---|---|---|---|
| Northvale Cloud Services, Inc. | Infrastructure hosting, primary production region | Ashburn, Virginia | All categories |
| Northvale Cloud Services, Inc. | Infrastructure hosting, secondary region and backups | Columbus, Ohio | All categories |
| Corvane Messaging, LLC | Patient appointment reminders by SMS and email | United States | Patient names, contact details, appointment dates and times |
| Halbrook Support Systems, Inc. | Support ticketing platform | United States | Customer user contact details; limited PHI where included in support tickets |

## 11. AVAILABILITY, BUSINESS CONTINUITY AND BACKUP

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 11.1 | What availability do you commit to? | — | Mibeir's standard enterprise service level is monthly availability of 99.9% for the production environment, measured by automated synthetic monitoring of core functions from multiple United States locations, with service credits for shortfalls. Mibeir's proposed service level terms for Kimoul are addressed in the commercial negotiations. |
| 11.2 | Do you maintain a business continuity and disaster recovery plan? | Yes | The plan is tested at least annually, including a full failover of the production environment to the secondary region. The most recent test was completed in May 2025. |
| 11.3 | What are your recovery time and recovery point objectives? | — | Recovery time objective: four (4) hours from declaration of a disaster to restoration of core functions in the secondary region. Recovery point objective: fifteen (15) minutes. |
| 11.4 | Describe your backup regime. | — | Continuous replication from the primary to the secondary region. Full encrypted backups at least daily, and incremental backups at least hourly. Daily backups are retained for thirty-five (35) days and monthly backups for twelve (12) months. |
| 11.5 | Are backups protected against ransomware? | Yes | Backups are held in a geographically separate United States location, with logical separation and immutability controls that protect them from malicious encryption or deletion originating in the production environment. |
| 11.6 | Are backup restorations tested? | Yes | At least quarterly. |
| 11.7 | Do you provide downtime procedures for clinics? | Yes | Documented downtime procedures include a daily read-only extract of the next two (2) Business Days' appointment schedules and associated patient medical alerts for each location, so clinics can continue to see scheduled patients during an outage. |
| 11.8 | Do you publish a service status page? | Yes | A status page shows real-time operational status of core functions and posts regular updates during critical incidents. |

## 12. DATA RETENTION AND DISPOSAL

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 12.1 | What happens to customer data at the end of the contract? | — | Customer data remains available for export during a post-termination transition period. After that period, Mibeir deletes the data from production systems and those of its subprocessors, and from backups in the ordinary course of backup rotation. |
| 12.2 | What deletion standard do you follow? | — | NIST Special Publication 800-88. |
| 12.3 | Do you certify deletion? | Yes | An officer of Mibeir certifies deletion in writing on completion. |
| 12.4 | How do you handle data that cannot be returned or deleted? | — | Mibeir notifies the customer of the reason, extends contractual protections to the retained data and limits its further use to the purpose that requires retention. |
| 12.5 | How do you handle legacy data extracted during migration? | — | Working copies created during data migration are held only within Mibeir's United States hosting environment or on customer-managed servers. They are deleted, with written certification, after the migration project completes. |

## 13. PRIVACY AND INDIVIDUAL RIGHTS

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 13.1 | Can you support patient access requests under 45 C.F.R. § 164.524? | Yes | Patient records, including images in DICOM format, can be produced electronically through the Platform or by Mibeir on the customer's request. |
| 13.2 | Can you support amendment of records? | Yes | Authorized users can amend charts directly, and the Platform preserves the audit trail of each amendment. |
| 13.3 | Can you support accountings of disclosures? | Yes | Mibeir documents disclosures that require an accounting and provides the information on the customer's request. |
| 13.4 | How do you handle requests received directly from patients or third parties? | — | Mibeir forwards them to the customer and does not respond except as the customer directs. |
| 13.5 | How do you handle subpoenas and legal process? | — | Where legally permitted, Mibeir notifies the customer promptly and before responding, so that the customer can seek a protective order. |
| 13.6 | Does the Platform support state health privacy requirements? | Yes | The Platform supports record-retention settings by state and data export and deletion functions that help customers respond to requests under state consumer health data and privacy laws. |

## 14. PLATFORM-SPECIFIC CONTROLS

| Ref. | Question | Response | Detail |
|---|---|---|---|
| 14.1 | How do imaging devices connect to the Platform? | — | Supported sensors, panoramic units, cephalometric units, CBCT units and intraoral cameras connect through the Chairside Imaging workstation agent. The agent authenticates with device-bound certificates and transmits images over TLS. A current list of supported devices is maintained in the Platform documentation. |
| 14.2 | How are clearinghouse and payer integrations secured? | — | Claims and eligibility transactions are transmitted to the customer's connected clearinghouse over encrypted channels, using HIPAA standard transaction formats. Credentials are stored in the key management service. |
| 14.3 | How are customer APIs secured? | — | Mibeir uses OAuth 2.0 client credentials scoped by customer tenant, per-client rate limits and full request logging. API credentials can be issued and revoked by customer administrators. |
| 14.4 | Are any Platform functions regulated as medical devices? | N/A | The Platform's imaging functions are used for image acquisition, storage, display and annotation. Any software function that requires FDA clearance or registration is cleared or registered as required. Mibeir maintains a regulatory register available on request. |
| 14.5 | Is malicious code scanning applied to uploaded files? | Yes | Documents and attachments uploaded to patient records are scanned for malware before storage. Executable file types are blocked. |

## 15. ATTACHMENTS AND CLARIFICATIONS

**15.1 Data Room Index.** The supporting documents listed in Section 1.3 are in the "Security Review" folder of the parties' secure data room. They are available on a view-only basis to the Kimoul personnel within information security, information technology and legal who are directly involved in the vendor security review.

**15.2 Follow-Up Session.** Mibeir's Chief Information Security Officer and Director, Solutions Engineering are available for a follow-up session with Kimoul's Chief Information Security Officer to discuss these responses, the SOC 2 Type II report and the penetration test summary. Requests may be sent to Mibeir's Security Operations contact at secops@mibeir.com.

**15.3 Clarification Questions.** Mibeir will respond to written clarification questions on these responses within ten (10) Business Days after receipt.

**15.4 Updates.** Mibeir will update this response on request at each annual renewal of Kimoul's vendor risk assessment, and on issuance of each new SOC 2 Type II report.

## 16. ATTESTATION

Mibeir Practice Systems, Inc. confirms that, to the best of its knowledge after reasonable inquiry, the responses in this document are accurate and complete as of the Response Date. These responses are provided as Confidential Information under the Mutual Non-Disclosure Agreement between the parties dated as of October 27, 2025.

**MIBEIR PRACTICE SYSTEMS, INC.**

By: ______________________________
Name: ____________________________
Title: Chief Information Security Officer
Date: December 12, 2025

**Received for Kimoul Dental Partners, LLC:**

By: ______________________________
Name: ____________________________
Title: Chief Information Security Officer
Date: _____________________________