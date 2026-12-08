# AMENDMENT NO. 1 TO SOFTWARE LICENSE AGREEMENT

This **AMENDMENT NO. 1 TO SOFTWARE LICENSE AGREEMENT** (this "**Amendment**") is entered into as of **May 14, 2026** (the "**Amendment Effective Date**") by and between:

**BRUREIL SOFTWARE CORP.**, a Delaware corporation with its principal place of business at 410 Harrow Street, Suite 1200, Wilmington, Delaware 19801 ("**Licensor**"); and

**GLEIKAS EVENT RENTALS, LLC**, a New York limited liability company with its principal place of business at 88 Terminal Road, Hauppauge, New York 11788 ("**Licensee**").

Licensor and Licensee are each referred to in this Amendment as a "**Party**" and together as the "**Parties**."

## RECITALS

A. Licensor and Licensee are parties to a Software License Agreement dated as of March 2, 2026 (the "**Agreement**"). Under the Agreement, Licensor licenses to Licensee its hosted rental-management software platform known as "RentalOS" and provides related implementation, support and hosting services.

B. While implementation was under way, Licensee asked Licensor to commit in writing to specific backup, retention and restoration practices for Customer Data. Licensee relies on the Software to manage reservations, inventory allocations and dispatch for weddings and corporate events, and the loss of reservation or dispatch records close to an event date could disrupt delivery to its customers.

C. Licensor is willing to make those commitments, and the Parties wish to amend the Agreement on the terms set out in this Amendment, in accordance with Section 15.6 of the Agreement.

NOW, THEREFORE, in consideration of the mutual covenants set out below and other good and valuable consideration, the receipt and sufficiency of which are acknowledged, the Parties agree as follows:

---

## 1. DEFINITIONS

**1.1 Capitalized Terms.** Capitalized terms used but not defined in this Amendment have the meanings given to them in the Agreement.

**1.2 New Defined Terms.** Section 1.1 of the Agreement is amended by inserting the following definitions in the appropriate alphabetical order:

"**Backup**" means a complete and accurate copy of Customer Data, together with the configuration settings, user permissions, workflow rules and other Licensee-specific settings of the Software needed to restore the Software to its operational state for Licensee. Each Backup is made in accordance with Section 7.3.

"**Backup Report**" has the meaning given in Section 7.3(h).

"**Data Loss Event**" means any loss, corruption, deletion or unintended alteration of Customer Data, or of Licensee's configuration of the Software, that is not caused by an Authorized User acting through the ordinary functions of the Software. This includes any such event caused by hardware failure, software defect, operator error by Licensor personnel or its subcontractors, a failed Update, or a Security Incident.

"**Recovery Point Objective**" means the maximum period of Customer Data, measured backwards in time from the start of a Data Loss Event, that may be lost and not recoverable from Backups.

"**Restoration Request**" means a written request by Licensee, submitted through Licensor's online support portal or by email to Licensor's support desk, asking Licensor to restore specific Customer Data, records or configuration settings from a Backup.

"**Restoration Test**" has the meaning given in Section 7.3(g).

---

## 2. DATA BACKUP AND RESTORATION

**2.1 Insertion of New Section.** Section 7 of the Agreement is amended by inserting the following new Section 7.3 immediately after Section 7.2. Existing Sections 7.3, 7.4, 7.5 and 7.6 of the Agreement are renumbered as Sections 7.4 through 7.7, respectively, with their headings and text otherwise unchanged:

> **7.3 Data Backup and Restoration.**
>
> (a) *Backup Frequency.* Licensor shall perform: (i) a full Backup of all Customer Data and Licensee configuration settings at least once every twenty-four (24) hours; and (ii) incremental or transaction-log backups of Customer Data at intervals of not more than one (1) hour. Together these shall achieve a Recovery Point Objective of not more than one (1) hour for all Customer Data.
>
> (b) *Backup Storage.* Licensor shall store each Backup: (i) in at least two (2) geographically separate data centers located in the United States, at least two hundred fifty (250) miles apart, neither of which is the primary production data center for the Software; (ii) in encrypted form, using AES-256 or an equivalent standard; and (iii) logically segregated from the Backups of Licensor's other licensees, so that Licensee's Customer Data can be identified, restored and deleted independently. Licensor shall keep at least one copy of each daily full Backup in immutable or write-once storage that cannot be altered or deleted by any user account with routine access to the production environment.
>
> (c) *Retention.* Licensor shall retain: (i) hourly incremental backups for at least seven (7) days; (ii) daily full Backups for at least thirty-five (35) days; (iii) a weekly full Backup, taken on a day designated by Licensor, for at least thirteen (13) weeks; and (iv) a month-end full Backup for at least thirteen (13) months. Licensor shall not shorten these retention periods during the Term without Licensee's prior written consent.
>
> (d) *Backup Integrity.* Licensor shall use automated monitoring to verify that each scheduled Backup completes successfully. It shall run checksum or equivalent integrity checks on each full Backup. If a scheduled full Backup fails or fails an integrity check, Licensor shall investigate promptly and complete a successful replacement Backup within twelve (12) hours after the failure is detected. If two (2) or more consecutive scheduled full Backups fail, Licensor shall notify Licensee in writing within twenty-four (24) hours after the second failure. The notice shall describe the cause, to the extent known, and the steps taken to remedy it.
>
> (e) *Restoration on Request.* Upon receipt of a Restoration Request, Licensor shall restore the requested Customer Data, records or configuration settings from the most recent suitable Backup identified by Licensee. Licensor shall complete the restoration within twenty-four (24) hours after receipt of the Restoration Request, or within such longer period as Licensee may agree in writing for restorations of unusual size or complexity. Licensor shall carry out up to twelve (12) Restoration Requests in each contract year at no additional charge. Any further Restoration Requests in that contract year will be charged at Licensor's then-current professional services rates, unless the restoration is needed because of a Data Loss Event, which is never chargeable. Before overwriting current data, Licensor shall confirm with Licensee's designated contact the scope of each restoration and the point in time from which it will be made.
>
> (f) *Restoration following a Data Loss Event.* Upon becoming aware of a Data Loss Event, Licensor shall: (i) notify Licensee promptly, and in any event within twelve (12) hours, by telephone to Licensee's designated contact and by email; (ii) take all reasonable steps to stop further loss or corruption of Customer Data; (iii) restore the affected Customer Data and configuration settings from the most recent uncorrupted Backup, at Licensor's own cost; and (iv) help Licensee identify and re-enter any Customer Data created after that Backup that cannot be recovered, including by giving Licensee available system logs, audit trails and transaction records. Restoration under this Section 7.3(f) is in addition to, and does not limit, Licensor's obligations under the Service Level Schedule or any other provision of this Agreement.
>
> (g) *Restoration Testing.* At least once each calendar quarter, Licensor shall carry out a test restoration of a full Backup of Licensee's Customer Data and configuration settings into a non-production environment (a "**Restoration Test**"). The test shall confirm that the Backup is complete and readable, that the restored data is consistent with the source data, and that the Software can run in the restored environment. If a Restoration Test fails, Licensor shall correct the cause of the failure and repeat the Restoration Test within thirty (30) days. Licensee may ask, on not less than ten (10) days' prior written notice, that a representative attend or observe one Restoration Test in each contract year, remotely or in person, at Licensee's own expense.
>
> (h) *Reporting.* Within fifteen (15) days after the end of each calendar quarter, Licensor shall deliver to Licensee a written report (a "**Backup Report**") stating, for that quarter: (i) the number of scheduled full and incremental backups and the number completed successfully; (ii) any failed backups and the remedial action taken; (iii) the date and outcome of each Restoration Test; (iv) each Restoration Request received and the time taken to complete it; and (v) each Data Loss Event, its cause and its resolution. Licensor shall also give Licensee any additional backup or restoration information that Licensee reasonably requests in connection with an audit, insurance renewal or customer inquiry.
>
> (i) *Licensee Export.* In addition to its rights on expiration or termination, Licensee may, at any time during the Term and at no additional charge, use the reporting and export functions of the Software to export all or any part of the Customer Data in CSV or another commonly used, machine-readable format, for Licensee's own backup and archival purposes. Licensor shall not limit the frequency or volume of these exports, except as reasonably needed to protect the performance of the Software during peak usage periods. Any such limit must first be notified to Licensee in writing.
>
> (j) *Backup Personnel and Subcontractors.* Access to Backups shall be limited to Licensor personnel and approved subcontractors who need that access to perform backup, restoration or disaster recovery functions. All such access shall be logged and subject to multi-factor authentication. Licensor shall not use any third-party backup or storage provider that has not been disclosed to Licensee in writing before it is first used to store Backups. Licensor remains fully responsible for the performance of every such provider.

**2.2 Effect of Renumbering.** On and after the Amendment Effective Date, the renumbered provisions of Section 7 of the Agreement read as follows:

(a) Section 7.4 (Data Security);

(b) Section 7.5 (Security Incident Notification);

(c) Section 7.6 (Return and Deletion); and

(d) Section 7.7 (Security Assessments).

---

## 3. AMENDMENT TO SECTION 6.6 (BUSINESS CONTINUITY)

Section 6.6 of the Agreement is deleted and replaced in its entirety with the following:

> **6.6 Business Continuity.** Licensor shall maintain, and test not less than annually, a business continuity and disaster recovery plan for the Software consistent with industry standards for hosted software services of a similar nature. The plan shall, at a minimum: (a) provide for failover of the Software to a secondary hosting environment in the United States if the primary production data center becomes unavailable; (b) incorporate the backup, retention and restoration practices described in Section 7.3; (c) identify the Licensor personnel responsible for invoking and managing the plan; and (d) set out procedures for communicating with affected licensees during a disaster recovery event. Licensor shall provide a summary of the plan, and of the results of its most recent annual test, to Licensee upon request. Licensor shall promptly notify Licensee in writing of any material change to the plan that would reduce the protection it gives Licensee.

---

## 4. BACKUP CONTACTS AND COORDINATION

**4.1 Designated Contacts.** Within ten (10) days after the Amendment Effective Date, each Party shall designate in writing at least one primary contact and one alternate contact for matters arising under Section 7.3 of the Agreement. Each designation shall include telephone and email details. Licensor's designated contacts, or a duty manager with equivalent authority, shall be reachable twenty-four (24) hours a day, seven (7) days a week. Either Party may change its designated contacts by written notice to the other Party, and an email to the other Party's then-current designated contact is sufficient for this purpose.

**4.2 Event Calendar.** To help Licensor schedule Backups, Restoration Tests and maintenance activities so as to reduce disruption to Licensee's operations, Licensee may share with Licensor, from time to time, a calendar of periods of heavy operational activity, such as peak wedding-season weekends and major holiday periods. Licensor shall take that calendar into account in good faith when scheduling Restoration Tests and other non-emergency backup activities that may affect the performance of the Software. Any calendar provided under this Section 4.2 is Licensee's Confidential Information.

**4.3 Restoration Request Procedure.** Licensor shall update its online support portal within thirty (30) days after the Amendment Effective Date so that Licensee can submit Restoration Requests through a dedicated request category. Each submission shall automatically be time-stamped and acknowledged. Until that update is complete, Restoration Requests sent by email to Licensor's support desk with "Restoration Request" in the subject line are treated as received at the time the email is sent, provided that Licensee confirms the request by telephone to Licensor's designated contact if Licensor has not acknowledged it within two (2) hours.

---

## 5. FEES

**5.1 No Additional Fees.** Licensor's obligations under Section 7.3 of the Agreement and Section 6.6 of the Agreement, as amended by this Amendment, are included in the Annual License Fee. Licensee pays no additional fee for them, except for additional Restoration Requests chargeable under Section 7.3(e) of the Agreement.

**5.2 Invoicing of Chargeable Restorations.** Licensor shall invoice fees for chargeable Restoration Requests monthly in arrears, together with any other time-and-materials Professional Services Fees. Each invoice shall identify the Restoration Request concerned, the date it was received and the time spent. These invoices are payable in accordance with Section 3.4 of the Agreement and are subject to Section 3.5 of the Agreement.

---

## 6. REPRESENTATIONS AND WARRANTIES

**6.1 Mutual.** Each Party represents and warrants to the other Party that:

(a) it has full power and authority to enter into and perform this Amendment;

(b) its execution, delivery and performance of this Amendment have been duly authorized by all necessary corporate or limited liability company action; and

(c) this Amendment has been duly executed and delivered by it and is a legal, valid and binding obligation, enforceable against it in accordance with its terms, subject to applicable bankruptcy, insolvency and similar laws affecting creditors' rights generally and to general principles of equity.

**6.2 Licensor.** Licensor represents and warrants to Licensee that, as of the Amendment Effective Date:

(a) the backup infrastructure, storage locations and procedures it uses for the Software can meet the requirements of Section 7.3 of the Agreement; and

(b) Licensor has not experienced any Data Loss Event affecting Customer Data since the Effective Date of the Agreement.

---

## 7. EFFECT OF AMENDMENT

**7.1 Ratification.** Except as expressly amended by this Amendment, the Agreement remains unchanged and in full force and effect, and the Parties ratify and confirm it.

**7.2 References.** On and after the Amendment Effective Date, each reference in the Agreement to "this Agreement," "hereunder," "hereof" or words of similar import means the Agreement as amended by this Amendment. Each reference to the Agreement in the Service Level Schedule, any Statement of Work or any other document delivered in connection with the Agreement means the Agreement as amended by this Amendment.

**7.3 Integration.** This Amendment and the Agreement are to be read together as a single instrument.

**7.4 No Waiver.** The execution, delivery and effectiveness of this Amendment do not operate as a waiver of any right, power or remedy of either Party under the Agreement, except as expressly set out in this Amendment, and do not constitute a waiver of any provision of the Agreement.

---

## 8. GENERAL

**8.1 Governing Law.** This Amendment, and any dispute arising out of or relating to it, is governed by and construed in accordance with the laws of the State of New York, without regard to its conflict of laws principles that would require the application of the laws of another jurisdiction. Section 15.2 of the Agreement applies to this Amendment as if set out in full in it.

**8.2 Notices.** Notices under this Amendment shall be given in accordance with Section 15.4 of the Agreement, except as provided in Section 4 of this Amendment for operational communications between designated contacts.

**8.3 Severability.** If any provision of this Amendment is held invalid, illegal or unenforceable in any respect, that provision will be enforced to the maximum extent permissible, and the remaining provisions of this Amendment and the Agreement will continue in full force and effect.

**8.4 Headings.** The headings in this Amendment are for convenience only and do not affect its interpretation.

**8.5 Costs.** Each Party bears its own costs and expenses, including attorneys' fees, incurred in negotiating, preparing and executing this Amendment.

**8.6 Counterparts and Electronic Signatures.** This Amendment may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic signature platforms, are deemed original signatures for all purposes.

---

**IN WITNESS WHEREOF**, the Parties have caused this Amendment No. 1 to Software License Agreement to be executed by their duly authorized representatives as of the Amendment Effective Date.

**BRUREIL SOFTWARE CORP.**

By: ______________________________
Name: Marisol Okonkwo-Teague
Title: Chief Revenue Officer
Date: May 14, 2026

**GLEIKAS EVENT RENTALS, LLC**

By: ______________________________
Name: Dimitri Gleikas
Title: Chief Executive Officer
Date: May 14, 2026