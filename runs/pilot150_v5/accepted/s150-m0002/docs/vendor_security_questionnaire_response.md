**PUSEIRT GALLEY SYSTEMS, INC.**
**Vendor Security Questionnaire Response: GalleyPoint Hosted Platform**

**Prepared for:** Zibel Inflight Provisions, LLC
**Questionnaire issued by:** Priya Ramaswami-Hart, IT and Security Contact, Zibel Inflight Provisions, LLC
**Response prepared by:** Puseirt Galley Systems, Inc., Information Security and Compliance Team
**Response date:** February 13, 2026
**Classification:** Confidential. Provided for information purposes only.

---

# 1. INTRODUCTION AND STATUS OF THIS RESPONSE

**1.1 Purpose.** Puseirt Galley Systems, Inc. ("**Puseirt**") provides this document in response to the vendor security questionnaire issued by Zibel Inflight Provisions, LLC ("**Zibel**") in January 2026. The questionnaire relates to Zibel's evaluation of the GalleyPoint hosted galley planning and meal-tracking platform (the "**Platform**"). Puseirt is delivering this response at the same time as its most recent SOC 2 Type II report, as contemplated by the indicative timetable in the January 12, 2026 term sheet between the parties.

**1.2 Informational Nature.** This response describes Puseirt's information security program, controls and practices as of the response date. It is provided for information purposes only to support Zibel's due diligence. It is not an offer, does not create any contractual commitment, warranty or representation, and does not amend or supplement any agreement between Puseirt and Zibel. Puseirt may change its practices from time to time as part of the ordinary evolution of its security program.

**1.3 Scope.** This response covers the production environment of the Platform, the secondary (recovery) environment, the non-production test environment made available to customers, the corporate systems and personnel that support those environments, and Puseirt's subcontractors with access to customer data. It does not cover Zibel's own networks, workstations, tablets, label printers or other equipment at its flight kitchen sites.

**1.4 Confidentiality.** This response and its attachments contain non-public information about Puseirt's security architecture. Puseirt asks that Zibel restrict access to those of its personnel and advisers who need to review it for evaluation of the Platform.

**1.5 Format.** Each section below reproduces the question numbers used in Zibel's questionnaire, followed by Puseirt's response. Where a question has been answered by reference to an attachment, the attachment is listed in Section 14.

# 2. COMPANY AND PROGRAM OVERVIEW

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 2.1 | Provide the legal name, jurisdiction and principal address of the vendor. | Puseirt Galley Systems, Inc., a Delaware corporation, 4410 Meridian Park Drive, Suite 300, Austin, Texas 78759. |
| 2.2 | Describe the service under evaluation. | GalleyPoint is a multi-tenant, hosted software platform for inflight caterers and airline catering operations. It provides meal-count forecasting, galley load planning, allergen and special-meal tracking, and bonded-store inventory functionality, accessed by authorized users through a web browser or tablet application. |
| 2.3 | Who is responsible for information security? | Puseirt's Director of Information Security reports to the Chief Technology Officer and leads a dedicated security and compliance team. The Chief Technology Officer reports on security matters to Puseirt's Chief Executive Officer and to its board of directors at least quarterly. |
| 2.4 | Does the vendor maintain a written information security program? | Yes. Puseirt maintains a written information security program comprising administrative, technical and physical safeguards. The program is aligned with ISO/IEC 27001 and mapped to the NIST Cybersecurity Framework. |
| 2.5 | How often is the program reviewed? | The program and its supporting policies are reviewed at least annually, after any significant security event, and when material changes are made to the systems used to provide the Platform. The most recent full review was completed in November 2025. |
| 2.6 | List the security policies in place. | Information Security Policy; Acceptable Use Policy; Access Control Policy; Cryptography and Key Management Standard; Data Classification and Handling Policy; Secure Development Policy; Change Management Policy; Vulnerability Management Standard; Logging and Monitoring Standard; Incident Response Plan; Business Continuity and Disaster Recovery Plan; Vendor Risk Management Policy; Data Retention and Disposal Policy; Personnel Security Policy. A policy index is provided as Attachment C. |
| 2.7 | Has the vendor experienced a security breach affecting customer data in the last three years? | No. Puseirt has not experienced any incident involving unauthorized access to, or acquisition, disclosure or loss of, customer data in the last three years. |

# 3. COMPLIANCE AND ASSURANCE

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 3.1 | Does the vendor hold any third-party security attestations or certifications? | Puseirt obtains an annual SOC 2 Type II report covering the Security, Availability and Confidentiality trust services criteria for the systems used to provide the Platform. |
| 3.2 | Provide the period and opinion of the most recent report. | The most recent SOC 2 Type II report covers the twelve-month period ended September 30, 2025. The independent service auditor issued an unqualified opinion. Two exceptions were noted in testing, relating to the timeliness of quarterly access reviews for two internal support tools; both have been remediated, as described in management's response in the report. The report is provided as Attachment A. |
| 3.3 | Is a bridge letter available? | Yes. A bridge letter covering the period from October 1, 2025 to December 31, 2025 is provided as Attachment B. |
| 3.4 | Will the vendor respond to periodic customer security questionnaires? | Yes. Puseirt responds to reasonable written security questionnaires from its customers and expects to do so on an annual basis, and additionally following any security incident affecting the customer. |
| 3.5 | Does the vendor process payment card data? | No. The Platform is not designed to store or process payment card data, and customers are instructed not to enter it. |
| 3.6 | Does the vendor comply with applicable U.S. state data breach notification and data security laws? | Puseirt's incident response plan and data handling procedures are designed to support compliance with applicable U.S. federal and state data security and breach notification laws, including by supporting customers in meeting their own notification obligations. |

# 4. DATA CLASSIFICATION, LOCATION AND USE

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 4.1 | What categories of Zibel data would be stored in the Platform? | Based on the expected scope, the Platform would hold passenger manifest data, crew data, special-meal and allergen records, meal-count and load data, menu specifications and costing, bonded-store and inventory records, and airline customer data, together with reports and outputs derived from that data. |
| 4.2 | How is customer data classified? | All customer data is classified as "Restricted" under Puseirt's Data Classification and Handling Policy, which is the highest classification and attracts the most stringent access, encryption and handling requirements. Passenger, crew and allergen data are additionally tagged as sensitive for purposes of access logging and incident triage. |
| 4.3 | Where is customer data stored and processed? | Customer data is stored and processed only in data centers located in the United States. The production environment is hosted in one U.S. region of Puseirt's third-party infrastructure provider, and the secondary recovery environment is hosted in a different U.S. geographic region of the same provider. |
| 4.4 | Is customer data ever transferred or accessed outside the United States? | No. Puseirt does not store, process or replicate customer data outside the United States, and administrative access to production systems is restricted to Puseirt personnel located in the United States. Puseirt would not move customer data to another location without the customer's prior written consent. |
| 4.5 | How is customer data segregated from other tenants? | Each customer is provisioned as a separate logical tenant. Tenant identifiers are enforced at the application and database layers, and automated tests for cross-tenant access are run as part of each release. Encryption keys for data at rest are managed per environment, and backups are tagged by tenant to support customer-specific restoration and deletion. |
| 4.6 | Does the vendor use customer data for any purpose other than providing the service? | No. Puseirt uses customer data only to provide the Platform and related implementation and support services to that customer, to comply with applicable law, and as instructed by the customer. Puseirt does not sell customer data, use it for the benefit of other customers, or disclose it to third parties other than its subcontractors or as required by law. |
| 4.7 | Does the vendor create aggregated or de-identified data? | Puseirt compiles statistical and performance information about the operation of the Platform (for example, response times and error rates) in aggregated form that does not identify any customer, site, airline customer, passenger, crew member or other individual. This information is used to operate, support and improve the Platform. |

# 5. ACCESS CONTROL AND IDENTITY MANAGEMENT

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 5.1 | How is access to customer data restricted within the vendor? | Access is granted on a least-privilege, role-based basis only to personnel and subcontractors who require it to provide the Platform or related services. Production data access requires a documented business justification and approval by the personnel member's manager and the security team. |
| 5.2 | Is multi-factor authentication required for administrative access? | Yes. Multi-factor authentication is required for all administrative access to systems that store or process customer data, including the cloud management console, bastion hosts, database administration tools and the source code repository. Hardware security keys are required for production administrators. |
| 5.3 | How are privileged accounts managed? | Privileged access is provided through a privileged access management tool on a just-in-time basis, with sessions limited in duration and recorded. Standing privileged access to production databases is not permitted. |
| 5.4 | How frequently are access rights reviewed? | Access to production systems is reviewed quarterly by system owners and the security team. Access is revoked within one business day of termination of employment, and within the same day where termination is involuntary. |
| 5.5 | What authentication options are available to customer users? | Customer users authenticate with unique credentials. The Platform supports multi-factor authentication for customer users and single sign-on through SAML 2.0 with the customer's identity provider. Password complexity, lockout thresholds and session timeouts are configurable by the customer administrator within Puseirt's minimum standards. |
| 5.6 | Can customer administrators manage user roles? | Yes. Customer administrators can create and disable user accounts, assign roles and permissions by site, and provision read-only accounts for designated airline customer personnel. |
| 5.7 | Is customer user activity logged? | Yes. User logins, failed login attempts, permission changes and changes to special-meal and allergen records are logged and available to customer administrators through an audit report in the Platform. |

# 6. ENCRYPTION AND KEY MANAGEMENT

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 6.1 | Is customer data encrypted in transit? | Yes. All connections to the Platform over public networks use TLS 1.2 or higher with modern cipher suites. Older protocols are disabled. Secure file transfer used for customer order-intake files uses SFTP with key-based authentication. |
| 6.2 | Is customer data encrypted at rest? | Yes. Customer data in production databases, file storage and backups is encrypted at rest using AES-256. |
| 6.3 | How are encryption keys managed? | Keys are managed through the infrastructure provider's managed key management service, with access restricted to a limited number of named administrators. Keys are rotated at least annually, and key usage is logged. |
| 6.4 | Is data encrypted within the vendor's internal network? | Yes. Traffic between application services and databases within the hosting environment is encrypted using TLS. |

# 7. INFRASTRUCTURE AND NETWORK SECURITY

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 7.1 | Describe the hosting arrangements. | The Platform is hosted with a major U.S. infrastructure-as-a-service provider that holds its own SOC 2 Type II and ISO/IEC 27001 attestations, covering the physical security and environmental controls of its data centers. Puseirt reviews the provider's attestation reports annually. |
| 7.2 | How is the network segmented? | Production, recovery, test and corporate environments are logically separated in distinct accounts and virtual networks. Production databases are not reachable from the internet and accept connections only from designated application tiers. |
| 7.3 | What perimeter protections are in place? | A web application firewall and distributed denial-of-service protection are deployed in front of the Platform. Security groups and network access control lists restrict inbound and outbound traffic to defined ports and services. |
| 7.4 | How are servers hardened and patched? | Servers are built from hardened, version-controlled images based on CIS benchmarks. Operating system and dependency patches are applied on a regular cycle, and critical security patches are prioritized for expedited deployment. |
| 7.5 | Is endpoint protection used? | Yes. All Puseirt-managed laptops and servers run endpoint detection and response software, full-disk encryption and centrally managed configuration. |

# 8. VULNERABILITY MANAGEMENT AND SECURE DEVELOPMENT

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 8.1 | How often is vulnerability scanning performed? | Authenticated vulnerability scanning of production infrastructure and the application is performed at least monthly, and continuously for container images and software dependencies. |
| 8.2 | Is independent penetration testing performed? | Yes. An independent third-party firm performs a penetration test of the Platform at least annually. The most recent test was completed in October 2025. An executive summary is provided as Attachment D. |
| 8.3 | What are the remediation targets for identified vulnerabilities? | Puseirt's internal targets are: critical, 7 days; high, 30 days; medium, 90 days; low, at the next scheduled release. Critical and high findings from the October 2025 penetration test have been remediated and retested. |
| 8.4 | Describe the secure development lifecycle. | Puseirt follows a documented secure development policy that includes threat modeling for significant features, mandatory peer code review, static application security testing and dependency scanning in the build pipeline, and annual secure coding training for engineers. |
| 8.5 | How are changes deployed to production? | All production changes follow Puseirt's change management process, including testing in non-production environments, approval and scheduled deployment. Customers receive release notes before updates are deployed, and changes to allergen and special-meal tracking functionality are made available in the customer test environment before production deployment. Each deployment can be rolled back. |
| 8.6 | Is production data used in development or test? | No. Customer production data is not used in Puseirt's internal development environments. The customer-facing test instance contains a copy of the customer's own configuration and is subject to the same access controls as production. |

# 9. LOGGING, MONITORING AND THREAT DETECTION

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 9.1 | Is access to customer data logged and monitored? | Yes. Administrative actions, access to customer data, authentication events and security-relevant system events are logged centrally in a security information and event management system. |
| 9.2 | How long are logs retained? | Security and access logs are retained for at least twelve (12) months, with the most recent ninety (90) days immediately searchable. |
| 9.3 | Is there 24x7 monitoring? | Yes. Security alerts are monitored 24 hours a day, 7 days a week by Puseirt's on-call security engineers, supported by a managed detection and response provider. |
| 9.4 | How is service availability monitored? | Puseirt uses automated synthetic transaction monitoring of the Platform's core functions from at least two geographically separate external monitoring locations at intervals of not more than one minute. Monitoring data is retained for at least twelve (12) months. |
| 9.5 | Are logs protected from tampering? | Yes. Logs are written to a separate, access-restricted logging account with write-once storage, and access to log data is itself logged. |

# 10. INCIDENT RESPONSE

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 10.1 | Does the vendor maintain a documented incident response plan? | Yes. Puseirt's incident response plan defines roles, escalation paths, classification criteria, evidence preservation steps and customer communication procedures. |
| 10.2 | How quickly would Zibel be notified of a security incident affecting its data? | Puseirt's standard practice is to notify affected customers in writing without undue delay, and in any event within forty-eight (48) hours, after becoming aware of a security incident affecting their data. The notice describes, to the extent then known, the nature of the incident, the categories and approximate volume of data affected, and the containment and remediation measures taken or proposed. |
| 10.3 | How are suspected security incidents reported by customers handled? | A suspected security incident reported by a customer is handled at the highest support severity level, with 24x7 help desk coverage and continuous engagement until containment. |
| 10.4 | Will the vendor support customer notification obligations? | Yes. Puseirt cooperates with affected customers in meeting notification obligations to airline customers, regulators, passengers, crew members or other individuals, and keeps customers informed of material developments in the investigation. |
| 10.5 | How often is the incident response plan tested? | The plan is tested at least annually through a tabletop exercise involving engineering, security, customer operations, legal and executive participants. The most recent exercise was held in December 2025 and simulated unauthorized access to special-meal and allergen records. |

# 11. BUSINESS CONTINUITY, BACKUP AND DISASTER RECOVERY

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 11.1 | Does the vendor maintain business continuity and disaster recovery plans? | Yes. Puseirt maintains documented business continuity and disaster recovery plans for the Platform, reviewed and tested at least annually. |
| 11.2 | What are the recovery point and recovery time objectives? | The Platform is designed to achieve a recovery point objective of not more than fifteen (15) minutes and a recovery time objective of not more than four (4) hours for the core functions. |
| 11.3 | Describe the backup arrangements. | Customer data is continuously replicated to the secondary hosting environment in a different U.S. geographic region. In addition, full backups are taken at least daily. Daily backups are retained for at least thirty-five (35) days and monthly backups for at least twelve (12) months. Backups are encrypted and stored in an access-restricted account separate from production. |
| 11.4 | How often are restorations tested? | Restoration of customer data from backups is tested at least quarterly. Failover to the secondary environment is tested at least annually as part of the disaster recovery test. The most recent failover test, conducted in August 2025, achieved recovery within the stated objectives. |
| 11.5 | Can sites continue operating during an outage? | Yes. The Platform includes a function that allows each site to download, at intervals selected by the customer, the current and following day's galley load plans, meal-count confirmations and special-meal and allergen manifests in printable form. |
| 11.6 | Would Zibel be informed if the disaster recovery plan were invoked? | Yes. Puseirt's procedure is to notify affected customers promptly after invocation and to provide regular progress updates until the core functions are restored. |

# 12. SUBCONTRACTORS AND VENDOR RISK MANAGEMENT

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 12.1 | List subcontractors with access to customer data. | (a) Infrastructure-as-a-service hosting provider: hosting of production, recovery and test environments in the United States. (b) Managed detection and response provider: security monitoring with access limited to log and alert data. (c) Help desk ticketing platform provider: storage of support tickets, which may include limited customer data submitted by users. A current subcontractor list with names and locations is provided as Attachment E. |
| 12.2 | How are subcontractors assessed? | Each subcontractor with access to customer data is assessed before engagement and at least annually, including review of security attestations, questionnaire responses and contractual terms. |
| 12.3 | Are security obligations flowed down to subcontractors? | Yes. Each subcontractor with access to customer data is bound by written obligations no less protective of customer data than those Puseirt undertakes to its customers, including confidentiality, data use restrictions, security controls and incident notification. |
| 12.4 | Will the vendor notify customers of new subcontractors? | Puseirt maintains its subcontractor list in Attachment E and will provide an updated list on request. Puseirt does not engage subcontractors that would store or process customer data outside the United States. |

# 13. PERSONNEL SECURITY, PRIVACY AND DATA LIFECYCLE

| Q. No. | Question | Puseirt Response |
|---|---|---|
| 13.1 | Are personnel subject to background screening? | Yes. Where permitted by applicable law, all employees and contractors with access to customer data undergo background screening before access is granted, including identity verification, employment verification and criminal history checks appropriate to the role. |
| 13.2 | Are personnel bound by confidentiality obligations? | Yes. All employees and contractors sign written confidentiality agreements as a condition of engagement. |
| 13.3 | Is security and privacy training provided? | Yes. All personnel complete security and privacy awareness training on hire and annually, and are subject to periodic phishing simulations. Personnel with production access complete additional role-based training. |
| 13.4 | Are on-site personnel subject to customer site rules? | Yes. Puseirt personnel attending customer flight kitchens comply with the customer's notified site rules, including food safety, hygiene, security badge and airside access requirements. |
| 13.5 | How is customer data returned at the end of the relationship? | Puseirt's standard offering provides a transition period of up to ninety (90) days after termination or expiration during which the customer may continue to access the Platform and export all of its data in a commonly used, machine-readable format (such as CSV or JSON), together with a data dictionary. |
| 13.6 | How is customer data deleted? | Within thirty (30) days after the end of the transition period, Puseirt securely deletes customer data from its systems and those of its subcontractors. Copies held in routine backups are deleted in the ordinary course within ninety (90) days. Puseirt provides written certification of deletion on request. Deletion follows NIST SP 800-88 guidelines for media sanitization, as supported by the hosting provider's cryptographic erasure processes. |
| 13.7 | Does the vendor maintain insurance covering security incidents? | Yes. Puseirt currently maintains technology errors and omissions insurance and cyber liability and network security insurance, including coverage for privacy breach response costs, each with limits of $5,000,000 per claim and in the aggregate, with insurers rated A- VII or better by A.M. Best. Certificates of insurance are available on request. |

# 14. ATTACHMENTS

The following attachments are delivered with this response through Puseirt's secure document portal. Access credentials have been sent separately to Zibel's IT and Security Contact.

| Attachment | Description |
|---|---|
| A | SOC 2 Type II report for the period ended September 30, 2025 |
| B | Bridge letter for the period October 1, 2025 to December 31, 2025 |
| C | Information security policy index |
| D | Executive summary of independent penetration test, October 2025 |
| E | Current subcontractor list |
| F | High-level Platform architecture and data flow diagram |

# 15. CLARIFICATIONS AND FOLLOW-UP

**15.1 Questions Marked "Not Applicable."** Questions 9.6 (on-premises server rooms) and 12.5 (offshore support centers) in Zibel's questionnaire have not been answered above because Puseirt does not operate on-premises server rooms for the Platform and does not use offshore support centers.

**15.2 Follow-Up Session.** Puseirt's Director of Information Security is available for a follow-up videoconference with Zibel's IT and Security Contact to walk through this response, the architecture diagram in Attachment F and the SOC 2 Type II report. Requests may be sent to Puseirt's General Counsel at legal@puseirt.com, who will coordinate scheduling.

**15.3 Updates.** If any response in this document becomes materially inaccurate before the parties complete their negotiations, Puseirt will endeavor to provide Zibel with an updated response.

**15.4 Contacts.**

| Party | Role | Contact |
|---|---|---|
| Puseirt | Director of Information Security | Through legal@puseirt.com |
| Puseirt | General Counsel | legal@puseirt.com |
| Zibel | IT and Security Contact | Priya Ramaswami-Hart (pramaswami@zibelinflight.com) |
| Zibel | Project Manager | Darnell O. Fitch (dfitch@zibelinflight.com) |

---

**Submitted on behalf of Puseirt Galley Systems, Inc.**

Information Security and Compliance Team
Puseirt Galley Systems, Inc.
4410 Meridian Park Drive, Suite 300
Austin, Texas 78759

February 13, 2026

*[End of questionnaire response.]*