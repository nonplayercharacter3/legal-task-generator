# QUALITY AGREEMENT

**DIGITAL CINEMA MASTERING, KEY DELIVERY, SUBTITLING AND SCREENER SERVICES**

This Quality Agreement (this "**Quality Agreement**") is entered into as of December 1, 2025 (the "**QA Effective Date**") by and between:

**Besund Cinema Labs, Inc.**, a Delaware corporation with its principal place of business at 2250 North Hollywood Way, Suite 400, Burbank, California 91505 ("**Supplier**"); and

**Seirous Releasing, LLC**, a Delaware limited liability company with its principal place of business at 6255 West Sunset Boulevard, Suite 1120, Los Angeles, California 90028 ("**Customer**").

## RECITALS

A. Supplier and Customer are parties to the Master Supply Agreement dated November 3, 2025 (the "**Agreement**"). Under the Agreement, Supplier provides digital cinema package mastering, key delivery message generation, subtitle file creation and forensically watermarked screener services to Customer.

B. The Agreement provides that technical specifications, quality control, delivery, acceptance, defect remediation, service levels and incident response for the Services are governed by a quality agreement between the parties.

C. This Quality Agreement is that quality agreement. It is incorporated into the Agreement by reference under Section 5.1 of the Agreement.

The parties therefore agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Definitions.** Capitalized terms used but not defined in this Quality Agreement have the meanings given in the Agreement. In this Quality Agreement:

"**Content Leak**" means the unauthorized public availability of a Screener that is traceable through the Forensic Watermark to Supplier Personnel.

"**Critical Defect**" means any defect in a Deliverable that prevents the Deliverable, or any reel or segment of it, from ingesting, validating, decrypting or playing on a DCI-compliant exhibition system, or that is visible or audible to an ordinary theatrical audience. Critical Defects include the defects listed as Critical in Annex B.

"**Defect Notice**" means a written notice from Customer to Supplier, given by email from Customer's primary technical contact to Supplier's Scheduling Desk and account management contacts, that identifies the Deliverable, the Title and version, and describes the defect in reasonable detail, including timecode or reel references where available.

"**Major Defect**" means any defect in a Deliverable, other than a Critical Defect, that causes the Deliverable not to conform to the Specifications in a way that would be apparent to a trained technical reviewer but not ordinarily to a theatrical audience. Major Defects include the defects listed as Major in Annex B.

"**Minor Defect**" means any non-conformity with the Specifications that is not a Critical Defect or a Major Defect, including metadata, naming and labeling errors that do not affect ingest or playback.

"**Primary Facility**" means Supplier's facility at 2250 North Hollywood Way, Suite 400, Burbank, California 91505.

"**QC Report**" means the quality control report described in Section 4.3.

"**Recovery Facility**" means Supplier's secondary facility at 3401 West Burbank Boulevard, Unit C, Burbank, California 91505, used for archival redundancy and business continuity.

"**Security Assessment**" means the independent content security assessment described in Section 3.3.

"**Standard Turnaround**" means the turnaround times for each category of Deliverable set out in Annex A.

"**Watermarking System**" means the forensic watermarking technology identified in Section 7.2.

**1.2 Interpretation.** Section 1.2 of the Agreement applies to this Quality Agreement as if set out in full. References in this Quality Agreement to Sections and Annexes are to sections of and annexes to this Quality Agreement unless otherwise stated.

## 2. SCOPE AND SPECIFICATIONS

**2.1 Scope.** This Quality Agreement applies to all Services performed and all Deliverables produced under the Agreement, the Order Form and each Order, from the QA Effective Date until the end of the Term.

**2.2 DCI Specification Version.** For the purposes of the Agreement, the DCI Specification is the Digital Cinema System Specification, Version 1.4.4, published by Digital Cinema Initiatives, LLC, together with the SMPTE standards for digital cinema packaging (ST 429 series), encryption (ST 430-1 and ST 430-2) and timed text (ST 428-7), in the versions current on the QA Effective Date. Any change to the version identified in this Section 2.2 must be agreed in writing under Section 10.

**2.3 Picture Encoding.** Supplier will encode picture essence in JPEG 2000 at the following target bit rates, unless an Order specifies otherwise:

(a) 2K, 24 frames per second, 2D: 200 megabits per second, with a maximum of 250 megabits per second;

(b) 4K, 24 frames per second, 2D: 250 megabits per second;

(c) stereoscopic 3D: 250 megabits per second combined; and

(d) high-frame-rate versions: the maximum bit rate permitted by the DCI Specification for the relevant frame rate.

**2.4 Audio.** Supplier will map audio channels in accordance with SMPTE ST 428-12 and the channel configuration stated in the Order. Immersive (object-based) audio will be packaged in the format specified in the Order and validated using the manufacturer's verification tools.

**2.5 Subtitle Files.** Subtitle Files will be prepared in the format stated in the Order. Unless the Order specifies otherwise, Supplier will apply Customer's subtitle style guide as provided to Supplier from time to time. Reading speed will not exceed seventeen (17) characters per second, and line length will not exceed forty-two (42) characters.

**2.6 Screeners.** Screeners delivered by secure streaming will be encoded in H.264 or HEVC at adaptive bit rates up to 1080p resolution, unless the Order specifies a higher resolution. Each Screener will carry a Forensic Watermark applied using the Watermarking System, recipient-specific where the Order requires it.

**2.7 Customer Specifications.** Customer may provide Title-specific technical requirements in an Order. Those requirements form part of the Specifications for that Order.

## 3. FACILITIES AND CERTIFICATIONS

**3.1 Approved Facilities.** For the purposes of Section 3.4 of the Agreement, the approved facilities are the Primary Facility and the Recovery Facility. Supplier will not process Film Materials at any other location without Customer's prior written consent.

**3.2 Certifications.** For the purposes of Section 7.2(b) of the Agreement, Supplier will maintain throughout the Term:

(a) a current Trusted Partner Network (TPN) assessment of each approved facility at Gold Shield status or its equivalent under any successor TPN program; and

(b) ISO/IEC 27001 certification of its information security management system covering the content-processing systems used for the Services.

**3.3 Security Assessments.** The independent content security assessment required under Section 8.2 of the Agreement will be carried out by a TPN-qualified assessor or another independent assessor reasonably acceptable to Customer.

**3.4 Remediation of Findings.** For the purposes of Section 8.2 of the Agreement, Supplier will remediate each finding of a Security Assessment within the following timeframes after receiving the assessor's report:

(a) critical findings: thirty (30) days;

(b) high findings: sixty (60) days; and

(c) medium findings: one hundred twenty (120) days.

Supplier will notify Customer in writing when each critical or high finding has been remediated, and will provide reasonable supporting evidence on request.

## 4. PRODUCTION, QUALITY CONTROL AND DELIVERY

**4.1 Intake.** On receipt of Customer Materials for an Order, Supplier will verify the checksums of all files received, log the receipt in its asset management system, and confirm receipt to Customer's primary technical contact within one (1) Business Day. Supplier will notify Customer within two (2) Business Days of receipt if the Customer Materials are incomplete, corrupted or not in the formats specified in the Order.

**4.2 Quality Control Procedures.** Before delivering any DCP, Supplier will:

(a) validate the DCP with industry-standard verification software against the DCI Specification, including packing list, asset map, composition playlist and hash verification;

(b) ingest the DCP on at least one DCI-compliant server and conduct a full-length quality control playback on a DCI-compliant projector in one of Supplier's screening rooms, reviewed by a trained quality control operator;

(c) for encrypted DCPs, generate a test KDM and confirm successful decryption and playback;

(d) check reel breaks, audio sync, channel mapping, subtitle placement and timing, and the absence of picture and sound artifacts; and

(e) verify that the version, language, aspect ratio and naming of the DCP match the Order.

Before delivering any Subtitle File, Supplier will carry out a linguistic review and a technical timing check. Before releasing any Screener, Supplier will spot-check the Screener and confirm that the Forensic Watermark is present and decodable.

**4.3 QC Report.** For each DCP, Subtitle File and Screener, Supplier will provide a QC Report with the Deliverable. The QC Report will state: the Title, version and Order number; the identity of the quality control operator; the date and room of the quality control playback; the verification tools and versions used; all defects observed, by timecode and classification; any defects that Supplier has not corrected before delivery, with the reason; and the checksums of the delivered files.

**4.4 Delivery Procedures.** Supplier will deliver Deliverables by the method stated in the Order and in accordance with this Section 4.4:

(a) electronic Deliverables will be delivered only through the secure, encrypted file transfer platforms approved by Customer in writing, using individually authenticated accounts and transfer links that expire within seven (7) days;

(b) physical DCP drives will be prepared, labeled and shipped in accordance with Section 4.4 of the Agreement, with a chain-of-custody record that accompanies each shipment;

(c) KDMs will be delivered in accordance with Section 3.2(b) and Exhibit A, Section A.2 of the Agreement; and

(d) Supplier will send a delivery confirmation email to Customer's primary technical contact on the Delivery Date, identifying the Deliverables delivered and attaching or linking to the QC Report.

**4.5 Standard Turnaround.** Supplier will deliver each Deliverable within the Standard Turnaround set out in Annex A, measured from the later of Supplier's acceptance of the Order and Supplier's receipt of complete Customer Materials, unless the Order states a later Delivery Date. Rush services are available at the surcharges set out in the Rate Card.

## 5. DEFECTS, ACCEPTANCE AND REMEDIATION

**5.1 Inspection.** Customer may inspect and test each Deliverable after its Delivery Date, including by quality control screening, ingest testing and test KDM decryption.

**5.2 Critical Defects.** Customer will notify Supplier of any Critical Defect in a Deliverable by Defect Notice within five (5) Business Days after the Delivery Date. If Customer gives a Defect Notice within that period, Supplier will correct the Critical Defect and re-master and re-deliver the affected Deliverable at no charge, within the remediation times set out in Section 5.5. Any Critical Defect for which Customer does not give a Defect Notice within that period is deemed accepted, and any re-mastering, correction or re-delivery that Customer requests in respect of it will be charged at the rates in the Rate Card.

**5.3 Major and Minor Defects.** Customer will notify Supplier of any Major Defect by Defect Notice within the same period that applies to Critical Defects under Section 5.2, and Supplier will correct it at no charge within the remediation times set out in Section 5.5. Supplier will correct any Minor Defect that Customer notifies to Supplier in the next version of the affected Deliverable, or sooner if Customer reasonably requests, at no charge.

**5.4 Acceptance.** A Deliverable is accepted on the earlier of: (a) the expiry of the period in Section 5.2 without a Defect Notice in respect of it; and (b) Customer's written confirmation of acceptance. Where Customer gives a Defect Notice, the corrected Deliverable is subject to the same inspection and notification procedure, running from its new Delivery Date.

**5.5 Remediation Times.** Supplier will re-deliver a corrected Deliverable within the following times after receiving a timely Defect Notice:

(a) Critical Defect in a DCP or KDM where the Title's first public exhibition is within five (5) Business Days: twenty-four (24) hours;

(b) any other Critical Defect: two (2) Business Days; and

(c) Major Defect: four (4) Business Days.

**5.6 Root-Cause Analysis.** For each Critical Defect notified under Section 5.2, Supplier will provide Customer with a written root-cause analysis and corrective action plan within ten (10) Business Days after re-delivery.

**5.7 KDM Defects.** A KDM that fails to decrypt the DCP on the device and in the play window for which it was generated is a Critical Defect. Supplier's KDM help-desk will re-issue it under Section 6.1, at no charge, on request by Customer, its booking agent or the exhibitor.

**5.8 Repeated Defects.** If three (3) or more Critical Defects are notified in respect of different Titles in any rolling ninety (90) day period, the parties will hold an escalation meeting within ten (10) Business Days. At that meeting Supplier will present a remediation plan for Customer's review.

## 6. SERVICE LEVELS AND SERVICE CREDITS

**6.1 KDM Help-Desk.** Supplier's KDM help-desk will be staffed:

(a) from 7:00 a.m. to 11:00 p.m. Pacific Time, seven days a week, throughout the year; and

(b) twenty-four (24) hours a day, seven days a week, during the awards season period of October 1 through February 28.

The help-desk will acknowledge each exhibitor or Customer request within fifteen (15) minutes and will deliver a re-issued or extended KDM within one (1) hour of a complete request during staffed hours. Outside staffed hours, the on-call arrangements in the Order Form apply.

**6.2 On-Time Delivery.** Supplier will deliver at least ninety-eight percent (98%) of Deliverables in each calendar quarter on or before their Delivery Dates.

**6.3 Screener Platform Availability.** The secure streaming platform used for Screeners will be available at least 99.5% of each calendar month, excluding scheduled maintenance notified to Customer at least forty-eight (48) hours in advance and carried out between 1:00 a.m. and 5:00 a.m. Pacific Time.

**6.4 Service Credits.** If Supplier fails to meet a service level, Customer will be entitled to the following service credits:

(a) late delivery of a DCP or Screener: five percent (5%) of the Fees for the late Deliverable for each Business Day of delay, up to a maximum of twenty-five percent (25%) of those Fees;

(b) KDM re-issue later than the time stated in Section 6.1: the KDM generation Fees for the affected booking; and

(c) Screener platform availability below 99.5% in a calendar month: ten percent (10%) of the secure streaming Fees for that month, or twenty-five percent (25%) if availability falls below 98%.

Service credits will be applied against the next invoice. They are not Customer's exclusive remedy for a failure that is also a breach of the Agreement.

**6.5 Service Level Reporting.** Supplier will provide Customer with a service level report within ten (10) Business Days after the end of each calendar quarter, for review at the quarterly quality review under Section 5.4 of the Agreement.

## 7. CONTENT SECURITY OPERATIONS

**7.1 Security Program.** Supplier will operate the content security program required by Section 8.1 of the Agreement at each approved facility. Supplier will provide Customer with a current summary of that program on request.

**7.2 Watermarking System.** Supplier will apply Forensic Watermarks using a session-based and recipient-based forensic watermarking system licensed from a recognized vendor of studio-grade watermarking technology. The system must be capable of extracting the watermark from a camcorded, screen-captured or re-encoded copy of at least five (5) minutes' duration. Supplier will notify Customer in writing at least thirty (30) days before it changes its watermarking vendor or system.

**7.3 Watermark Records.** For each Screener campaign, Supplier will maintain a record linking each watermark identifier to the recipient, the recipient's access credentials, the delivery method and the dates of access. Supplier will keep those records for at least three (3) years after the end of the campaign.

**7.4 Screener Access Controls.** Supplier will issue individual credentials to each Screener recipient, enforce the device and concurrent-stream limits stated in the Order, disable download and screen capture where the platform supports it, and terminate access at the end of the screening window or on Customer's request within four (4) hours.

**7.5 Screener Reporting.** Supplier will provide recipient access and viewing reports at the frequency stated in the Order Form. Where the Order Form does not state a frequency, reports will be provided weekly.

**7.6 Personnel.** Supplier will keep a current list of all Supplier Personnel who have access to Film Materials, including the facility and systems they may access. Supplier will provide that list to Customer on request.

## 8. INCIDENT RESPONSE

**8.1 Incident-Response Protocol.** This Section 8 sets out the incident-response protocol referred to in Section 8.3 of the Agreement. It applies to any Content Leak and any Security Incident.

**8.2 Initial Notice.** Supplier will give the notice required by Section 8.3 of the Agreement by telephone and email to Customer's anti-piracy contact and Head of Distribution Operations listed in the Order Form.

**8.3 Containment.** Within four (4) hours after becoming aware of a Content Leak or Security Incident, Supplier will:

(a) suspend all access credentials and transfer links that may be involved;

(b) isolate the affected systems and preserve all logs, images and evidence; and

(c) appoint an incident lead who will be Customer's single point of contact until the incident is closed.

**8.4 Watermark Extraction.** For any Content Leak, Supplier will extract and decode the Forensic Watermark from the samples provided by Customer or its anti-piracy vendor within twenty-four (24) hours after receiving them. Supplier will report the results to Customer in writing, together with the related recipient and access records under Section 7.3.

**8.5 Investigation and Report.** Supplier will complete its investigation and deliver a written incident report to Customer within ten (10) Business Days after the initial notice. The report will describe the cause, the Film Materials and Titles affected, the Supplier Personnel involved, the containment and remediation measures taken, and the corrective actions Supplier will implement to prevent recurrence.

**8.6 Takedown Support.** Supplier will cooperate with Customer and its anti-piracy vendors in takedown and enforcement efforts in accordance with Section 8.4 of the Agreement.

**8.7 Closure.** An incident is closed when Customer confirms in writing that it is satisfied with Supplier's incident report and corrective action plan. Customer will not unreasonably withhold that confirmation.

## 9. BUSINESS CONTINUITY AND DISASTER RECOVERY

**9.1 Plan.** Supplier will maintain a written business continuity and disaster recovery plan for the Services. The plan will provide for:

(a) redundant, geographically separate storage of all archived Film Materials, with at least one copy held at the Recovery Facility;

(b) restoration of KDM generation capability within four (4) hours after any outage at the Primary Facility;

(c) restoration of DCP mastering capability within forty-eight (48) hours after any outage at the Primary Facility; and

(d) restoration of the Screener platform within four (4) hours after any outage.

**9.2 Testing.** Supplier will test the plan at least once in each calendar year. It will provide Customer with a summary of the results within thirty (30) days after each test, and will correct any material deficiency identified.

**9.3 Key Escrow.** Supplier will hold backup copies of all content keys and KDM signing certificates used for Customer's Titles in a secure key store at the Recovery Facility, so that KDMs can continue to be generated for confirmed bookings if the Primary Facility is unavailable.

## 10. CHANGE CONTROL

**10.1 Proposed Changes.** Either party may propose a change to the Specifications, the DCI Specification version identified in Section 2.2, the Watermarking System or any procedure in this Quality Agreement by written notice to the other party's operational contacts.

**10.2 Evaluation.** Supplier will assess the effect of any proposed change on the Deliverables, the service levels and the Fees, and will report its assessment to Customer within ten (10) Business Days. The parties will discuss the proposed change at the next quarterly quality review, or earlier if either party reasonably requests.

**10.3 Implementation.** A change takes effect only when both parties have agreed it in writing. Supplier will not change any process that affects the Deliverables without Customer's prior written approval.

## 11. RECORDS AND AUDIT

**11.1 Quality Records.** Supplier will keep complete and accurate records of all quality control checks, QC Reports, Defect Notices, root-cause analyses, delivery confirmations, KDM records and incident reports for at least three (3) years after the Delivery Date of the Deliverable to which they relate.

**11.2 Audit.** Customer may audit Supplier's compliance with this Quality Agreement in accordance with Section 5.5 of the Agreement. Supplier will make the records described in Section 11.1 available to Customer or its auditor during any such audit.

**11.3 Audit Findings.** Supplier will provide a written plan to correct any non-compliance identified in an audit within fifteen (15) Business Days after receiving the audit findings. Supplier will implement that plan within the timeframe the parties agree.

## 12. CONTACTS AND GOVERNANCE

**12.1 Quality Contacts.** Each party will designate a quality contact responsible for the operation of this Quality Agreement. Until changed by notice, the quality contacts are Supplier's account management contact and Customer's primary technical contact, as listed in the Order Form.

**12.2 Quarterly Reviews.** The quarterly quality reviews under Section 5.4 of the Agreement will include a review of: open Defect Notices; root-cause analyses and corrective actions; service level performance and service credits; Security Assessment findings and remediation status; and any proposed changes under Section 10.

**12.3 Escalation.** Disputes about the operation of this Quality Agreement will be escalated and resolved in accordance with Section 16.5 of the Agreement.

## 13. GENERAL

**13.1 Term.** This Quality Agreement takes effect on the QA Effective Date and continues for the Term of the Agreement. Section 11 survives for the retention periods stated in it.

**13.2 Amendment.** This Quality Agreement may be amended only by a written instrument that refers to it and is signed by an authorized representative of each party.

**13.3 Governing Law.** This Quality Agreement is governed by the laws of the State of Delaware, as provided in Section 16.4 of the Agreement. Section 16.6 of the Agreement applies to any action arising out of or relating to this Quality Agreement.

**13.4 Notices.** Formal notices under this Quality Agreement are given in accordance with Section 16.1 of the Agreement. Defect Notices, delivery confirmations and other operational communications are given by email between the parties' designated contacts, as provided in this Quality Agreement.

**13.5 Counterparts; Electronic Signatures.** This Quality Agreement may be executed in counterparts, each of which is an original and all of which together form one instrument. Signatures delivered by electronic transmission, including PDF and recognized electronic signature platforms, are as effective as original signatures.

## SIGNATURES

IN WITNESS WHEREOF, the parties have executed this Quality Agreement as of the QA Effective Date.

**BESUND CINEMA LABS, INC.**

By: ______________________________
Name: Marit Halvorsen
Title: Chief Executive Officer
Date: December 1, 2025

**SEIROUS RELEASING, LLC**

By: ______________________________
Name: Daniel Okonkwo-Reyes
Title: President
Date: December 1, 2025

## ANNEX A — STANDARD TURNAROUND

Turnaround is measured in Business Days from the later of Supplier's acceptance of the Order and Supplier's receipt of complete Customer Materials.

| Deliverable | Standard Turnaround |
|---|---|
| Feature DCP, original version, 2D | 5 Business Days |
| Feature DCP, stereoscopic 3D or premium large format variant | 7 Business Days |
| Feature DCP, localized or subtitled version (from existing master) | 3 Business Days |
| Accessibility version | 3 Business Days |
| Trailer or teaser DCP | 2 Business Days |
| Feature re-master (partial or full), at Customer's request | 3 Business Days |
| KDMs for confirmed bookings | 1 Business Day (help-desk re-issues per Section 6.1) |
| Subtitle File, English transcription and spotting | 5 Business Days |
| Subtitle File, translation (per language) | 7 Business Days |
| Screener preparation, streaming | 4 Business Days |
| Screener, physical media | 5 Business Days, plus courier transit |
| Watermark extraction, per sample | 1 Business Day (24 hours for a Content Leak under Section 8.4) |

## ANNEX B — DEFECT CLASSIFICATION

**B.1 Critical Defects.** The following are Critical Defects:

(a) failure to ingest, validate or play on a DCI-compliant server;

(b) failure of a correctly generated KDM to decrypt the DCP;

(c) hash mismatch, missing or corrupted reels or track files;

(d) visible picture artifacts, including macroblocking, pixelation, dropped or frozen frames, banding and compression artifacts;

(e) color-space errors, including incorrect X'Y'Z' conversion and visible color or luminance shifts;

(f) audio dropouts, distortion, loss of sync exceeding one (1) frame, or incorrect channel mapping;

(g) missing, mistimed or illegible subtitles, or subtitles in the wrong language; and

(h) incorrect version, aspect ratio or Title content.

**B.2 Major Defects.** The following are Major Defects:

(a) subtitle timing errors within one (1) frame that do not affect legibility;

(b) non-conforming composition playlist metadata that does not prevent ingest or playback;

(c) translation errors that do not change meaning; and

(d) non-conforming reel-break placement that does not cause a visible or audible defect.

**B.3 Minor Defects.** The following are Minor Defects:

(a) naming convention errors in file or package names;

(b) labeling errors on physical media; and

(c) clerical errors in QC Reports that do not misstate the results of quality control.