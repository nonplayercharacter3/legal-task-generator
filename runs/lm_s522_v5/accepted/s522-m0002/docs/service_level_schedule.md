# SERVICE LEVEL SCHEDULE

This **SERVICE LEVEL SCHEDULE** (this "**Schedule**") is entered into as of 1 March 2025 by and between:

**ZARUN SOFTWARE LTD**, a private limited company incorporated in England and Wales (company number 09418836), whose registered office is at 41 Clerkenwell Road, London EC1M 5RS, United Kingdom ("**Licensor**"); and

**BODUX IMAGING SYSTEMS, INC.**, a New York corporation, having its principal place of business at 600 Third Avenue, 22nd Floor, New York, New York 10016, United States ("**Licensee**").

Licensor and Licensee are each referred to as a "**party**" and together as the "**parties**."

## RECITALS

A. Licensor and Licensee have entered into a Software License Agreement dated as of 1 March 2025 (the "**License Agreement**"). Under it, Licensor licenses its LumaRecon image-reconstruction engine to Licensee for embedding in Licensee's magnetic resonance imaging systems distributed in the United States and Canada.

B. Under Section 8.1 of the License Agreement, Licensor provides second- and third-line technical support for the Licensed Software as incorporated in Covered Scanners. Under Section 8.2, Licensor acknowledges, responds to and resolves Defects within the response and resolution times in this Schedule. Under Section 8.6, Licensee is entitled to the service credits in this Schedule.

C. This Schedule is the "Service Level Schedule" referred to in the License Agreement.

NOW, THEREFORE, the parties agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the License Agreement. In addition, in this Schedule:

"**Acknowledgment**" means Licensor's written confirmation, sent through the Support Portal or by email, that it has received a Support Case. The confirmation must state the Support Case reference number and the Severity Level that Licensor has assigned.

"**Critical Defect**" means a Defect that renders the Licensed Software inoperable across all Covered Scanners at more than one Customer Site and that Licensor can reproduce in its reference environment.

"**Initial Response**" means the first substantive communication from a qualified Licensor support engineer to Licensee about a Support Case. The communication must confirm that the engineer has started to investigate, and must request any further information Licensor needs.

"**Major Defect**" means any Defect that is not a Critical Defect.

"**Measurement Period**" means each calendar quarter during the Term.

"**Reference Environment**" means the test environment that Licensor maintains under Section 4.6. It replicates the reference hardware configuration described in the Documentation and each version of the Licensed Software that Licensee distributes in Covered Scanners.

"**Resolution**" means, for a Defect, the delivery to Licensee of either: (a) an Update that corrects the Defect; or (b) a Workaround, followed by an Update that corrects the Defect within the period stated in Section 5.4. "**Resolve**" and "**Resolved**" have corresponding meanings.

"**Resolution Time**" means the period within which Licensor must achieve Resolution of a Defect under Section 5.

"**Response Time**" means the period within which Licensor must provide an Acknowledgment and an Initial Response under Section 5.

"**Service Credit**" means a credit against the Royalty calculated under Section 10.

"**Service Request**" means a request from Licensee for information, guidance or assistance about the Licensed Software that does not concern a Defect. Examples include questions about configuration, integration, the Documentation or the interpretation of log files.

"**Severity Level**" means the classification of a Defect as a Critical Defect or a Major Defect.

"**Support Case**" means each Defect report or Service Request that Licensee logs under Section 4.

"**Support Hours**" means: (a) for Critical Defects, twenty-four (24) hours a day, seven (7) days a week, including public holidays; and (b) for Major Defects and Service Requests, 8:00 a.m. to 8:00 p.m. New York time on each Business Day.

"**Support Portal**" means Licensor's web-based support portal for the Licensed Software, hosted as described in Annex 3 to the Data Processing Addendum, or any successor system Licensor notifies to Licensee under Section 14.2.

"**Workaround**" means a temporary procedure, configuration change or patch that restores the affected functionality of the Licensed Software. A Workaround must not materially degrade image quality, diagnostic performance or reconstruction latency below the Specifications. It must not require any change that would affect the regulatory status of the Covered Scanner, and it must be documented sufficiently for Licensee to implement it and assess it under its quality management system.

**1.2 Interpretation.** Section 1.2 of the License Agreement applies to this Schedule as if set out in full, with references to "this Agreement" read as references to this Schedule. References to Sections are to sections of this Schedule unless stated to be sections of the License Agreement. References to Appendices are to appendices to this Schedule.

**1.3 Time.** Response Times and Resolution Times expressed in hours run continuously within Support Hours for the relevant Severity Level. Response Times and Resolution Times expressed in Business Days are counted in Business Days. All times are measured from the time at which the Support Case is logged under Section 4.2.

## 2. SCOPE AND RELATIONSHIP WITH THE LICENSE AGREEMENT

**2.1 Scope.** This Schedule applies to support services for the Licensed Software as incorporated in Covered Scanners, including each version of the Licensed Software that Licensor supports under Section 8.5 of the License Agreement. It applies during the Term and, where Licensor provides support under Section 12.6(d) of the License Agreement, during that support period.

**2.2 Support Tiers.** Licensee provides first-line support to Customers and Licensee Distributors under Section 8.1 of the License Agreement. Licensee's first-line support includes initial triage, collection of diagnostic information, verification that the reported issue is not caused by Covered Scanner hardware or Licensee software, and application of known Workarounds. Licensor provides:

(a) second-line support, consisting of analysis of Support Cases, identification of known Defects and Workarounds, and technical guidance to Licensee's support engineers; and

(b) third-line support, consisting of engineering investigation of Defects in the Licensed Software, development of Workarounds and Updates, and root-cause analysis.

**2.3 Relationship.** This Schedule is one of the Agreement Documents. Its relationship to the other Agreement Documents is governed by Section 1.3 of the License Agreement.

**2.4 Quality Agreement.** The reporting of Nonconformities, Complaints and Potential Reportable Events under the Quality Agreement is separate from, and in addition to, the logging of Support Cases under this Schedule. Where a Support Case also involves a Complaint or a Potential Reportable Event, each party shall comply with both this Schedule and the Quality Agreement.

## 3. SUPPORT CHANNELS AND PERSONNEL

**3.1 Support Portal.** Licensor shall make the Support Portal available to Licensee's authorized support personnel. Licensee may designate up to fifty (50) named users, and may replace named users at any time through the Support Portal.

**3.2 Telephone Hotline.** Licensor shall maintain a telephone hotline, staffed by qualified support engineers during Support Hours for Critical Defects. Licensee may use the hotline to report a suspected Critical Defect and to escalate any open Support Case. The hotline number is set out in Appendix 1.

**3.3 Email.** Licensee may log a Support Case by email to the support address in Appendix 1 if the Support Portal is unavailable. Licensor shall enter each Support Case received by email into the Support Portal promptly after receipt.

**3.4 Support Personnel.** Licensor shall ensure that its support engineers are trained on the Licensed Software and on its integration with Covered Scanners, are able to communicate fluently in English, and have access to Licensor's engineering personnel responsible for the trained reconstruction models and runtime libraries.

**3.5 Technical Account Manager.** Licensor shall appoint a named technical account manager for Licensee. The technical account manager shall act as Licensee's principal point of contact for support matters, shall coordinate Licensor's handling of open Support Cases, and shall attend the service reviews under Section 11.2. Licensor shall give Licensee at least thirty (30) days' notice of any change of technical account manager, except where the change results from the individual's departure from Licensor.

## 4. LOGGING AND CLASSIFICATION OF SUPPORT CASES

**4.1 Information.** When logging a Support Case, Licensee shall provide the information reasonably available to it, including:

(a) the model, serial number and Customer Site of each affected Covered Scanner;

(b) the version of the Licensed Software installed;

(c) a description of the Defect or request, including the sequences and acquisition parameters in use and any error messages;

(d) the number of Covered Scanners and Customer Sites known to be affected;

(e) relevant log files and diagnostic files, collected in accordance with Section 2.4 of the Data Processing Addendum; and

(f) Licensee's proposed Severity Level.

**4.2 Time of Logging.** A Support Case is logged at the time it is submitted through the Support Portal. A Support Case reported by telephone under Section 3.2 is logged at the time of the call, provided that Licensee confirms it through the Support Portal or by email within four (4) hours. A Support Case submitted by email under Section 3.3 is logged at the time the email is received.

**4.3 Classification.** Licensor shall assign a Severity Level to each Defect in accordance with the definitions in Section 1.1, taking into account Licensee's proposed Severity Level and the information provided under Section 4.1. Licensor shall state the assigned Severity Level in its Acknowledgment. If Licensor assigns a Severity Level different from that proposed by Licensee, it shall give its reasons in the Acknowledgment.

**4.4 Reclassification.** Either party may propose the reclassification of a Support Case if new information becomes available. Where a Defect is reclassified, the Response Time and Resolution Time for the new Severity Level apply from the time the Support Case was first logged. If the parties do not agree on a Severity Level, either party may escalate the matter under Section 6.2. Licensor shall continue to work on the Support Case at the Severity Level proposed by Licensee while the escalation is pending.

**4.5 Service Requests.** Licensor shall answer each Service Request within five (5) Business Days after it is logged. Where a Service Request reveals a Defect, Licensor shall convert it to a Defect report and classify it under Section 4.3.

**4.6 Reference Environment.** Licensor shall maintain the Reference Environment for the purpose of investigating and reproducing Defects. Licensor shall keep in the Reference Environment each version of the Licensed Software that Licensee distributes in Covered Scanners, and shall update it within thirty (30) days after Licensee notifies Licensor of any change to the hardware platforms, operating environment or reconstruction pipeline of Covered Scanners under Section 5.8 of the Quality Agreement. Processing of Support Data in the Reference Environment is subject to the Data Processing Addendum.

## 5. RESPONSE AND RESOLUTION TIMES

**5.1 Service Levels.** Licensor shall meet the following Response Times and Resolution Times:

| Severity Level | Acknowledgment | Initial Response | Workaround | Resolution Time |
|---|---|---|---|---|
| Critical Defect | 30 minutes | 1 hour | 8 hours | 24 hours |
| Major Defect | 4 Support Hours | 1 Business Day | 5 Business Days | 10 Business Days |
| Service Request | 1 Business Day | Not applicable | Not applicable | 5 Business Days (answer) |

**5.2 Continuous Effort.** For each Critical Defect, Licensor shall work continuously, using appropriately qualified engineers, until Resolution. For each Major Defect, Licensor shall work diligently during Support Hours until Resolution.

**5.3 Workarounds.** Licensor shall provide a Workaround for each Defect within the time stated in Section 5.1 where one is reasonably available, in accordance with Section 8.2 of the License Agreement. Delivery of a Workaround does not stop the Resolution Time for the delivery of a correcting Update except as set out in Section 5.4.

**5.4 Permanent Correction.** Where Licensor achieves Resolution of a Defect by a Workaround, Licensor shall deliver an Update that corrects the Defect:

(a) for a Critical Defect, within thirty (30) days after delivery of the Workaround; and

(b) for a Major Defect, in the next scheduled maintenance release, and in any event within ninety (90) days after delivery of the Workaround.

**5.5 Licensee Delays.** The Response Time and Resolution Time for a Support Case are suspended for any period during which:

(a) Licensor has requested, in writing through the Support Portal, information or access that is reasonably necessary to investigate the Defect and that Licensee has not provided; or

(b) Licensor is unable to access an affected Covered Scanner through the Remote Service Platform because of a failure of the Remote Service Platform or a lack of Customer authorization.

The suspension ends when Licensee provides the requested information or access. Licensor shall record each suspension in the Support Portal.

**5.6 Exclusions.** Licensor is not responsible for failing to meet a service level to the extent the failure results from:

(a) a fault in Covered Scanner hardware or Licensee software that is not caused by the Licensed Software;

(b) a modification of the Licensed Software not made or authorized by Licensor;

(c) use of the Licensed Software outside the operating environment described in the Documentation; or

(d) a Force Majeure Event, subject to Section 12.

**5.7 Closure.** Licensor may propose closure of a Support Case once it has achieved Resolution. Licensee shall confirm or reject closure through the Support Portal within ten (10) Business Days. If Licensee does not respond within that period, the Support Case is closed. Licensee may reopen a closed Support Case within thirty (30) days after closure if the Defect recurs.

## 6. PROGRESS UPDATES AND ESCALATION

**6.1 Progress Updates.** Licensor shall keep Licensee informed of its progress on each open Defect, in accordance with Section 8.2 of the License Agreement, at the following intervals:

(a) for a Critical Defect, every two (2) hours until a Workaround is delivered, and every Business Day after that until Resolution; and

(b) for a Major Defect, every two (2) Business Days until Resolution.

Each update shall describe the work performed, the current assessment of the cause, the next steps and the expected time of delivery of a Workaround or Update.

**6.2 Escalation.** If Licensor fails to meet a Response Time or Resolution Time, or if the parties disagree about the Severity Level or the handling of a Support Case, Licensee may escalate the matter through the escalation levels in Appendix 2. Each escalation level shall respond within the time stated in Appendix 2. Escalation under this Section 6.2 does not limit Licensee's right to refer a dispute under Section 17.3 of the License Agreement.

**6.3 Root-Cause Analysis.** Within ten (10) Business Days after Resolution of each Critical Defect, Licensor shall deliver to Licensee a written root-cause analysis. The analysis shall describe the cause of the Defect, the Releases and Covered Scanners affected, the corrective action taken, and any preventive action Licensor proposes. Where the root-cause analysis identifies a Nonconformity, Section 6 of the Quality Agreement also applies.

## 7. UPDATES AND SECURITY VULNERABILITIES

**7.1 Maintenance Releases.** Licensor shall provide maintenance releases of the Licensed Software containing accumulated Updates at least twice in each Contract Year. Each maintenance release shall be accompanied by the Release Package required under Section 4.3 of the Quality Agreement.

**7.2 Vulnerability Remediation.** Licensor shall notify Licensee of vulnerabilities in the Licensed Software in accordance with Section 8.7 of the License Agreement. Licensor shall deliver an Update, or a documented mitigation acceptable to Licensee pending an Update, addressing each vulnerability within the following periods after Licensor becomes aware of it:

| CVSS rating | Mitigation | Update |
|---|---|---|
| Critical (9.0–10.0) | 72 hours | 15 days |
| High (7.0–8.9) | 7 days | 30 days |
| Medium (4.0–6.9) | Not applicable | Next maintenance release, and in any event 90 days |
| Low (0.1–3.9) | Not applicable | Next maintenance release |

**7.3 Known Exploitation.** Where a vulnerability is known to be actively exploited, Licensor shall treat it as rated critical for the purposes of Section 7.2, whatever its score.

**7.4 Third-Party Components.** Section 7.2 applies to vulnerabilities in third-party and open-source components identified in the software bill of materials for the Licensed Software. Where a fix depends on a third-party supplier, Licensor shall provide a mitigation within the period in Section 7.2 and shall use diligent efforts to obtain and deliver the fix.

## 8. REMOTE ACCESS

**8.1 Remote Diagnostics.** Where Licensor requires access to an installed Covered Scanner to investigate a Support Case, Licensee shall arrange that access through the Remote Service Platform, subject to Customer authorization.

**8.2 Conditions.** Licensor's remote access is subject to Section 6.4 of the Data Processing Addendum and to the access policies Licensee notifies to Licensor for the Remote Service Platform. Licensor shall record each remote session in the Support Portal against the relevant Support Case.

**8.3 On-Site Assistance.** Where a Critical Defect cannot be investigated remotely, Licensor shall, at Licensee's request, send a qualified engineer to the affected Customer Site, or to Licensee's facilities in the United States, within forty-eight (48) hours after the request. On-site assistance for Critical Defects is included in the Royalty. On-site assistance for Major Defects is provided at Licensor's then-current professional services rates as agreed in writing by the parties, unless the Defect is caused by the Licensed Software.

## 9. SUPPORT PORTAL AVAILABILITY

**9.1 Availability Target.** Licensor shall ensure that the Support Portal is available at least 99.5% of the time in each Measurement Period, excluding scheduled maintenance.

**9.2 Scheduled Maintenance.** Licensor shall schedule maintenance of the Support Portal outside 8:00 a.m. to 8:00 p.m. New York time on Business Days, shall give Licensee at least five (5) Business Days' notice of it, and shall limit it to eight (8) hours in any calendar month.

**9.3 Alternative Channels.** During any unavailability of the Support Portal, Licensee may log Support Cases under Sections 3.2 and 3.3, and the service levels in Section 5 continue to apply.

## 10. SERVICE CREDITS

**10.1 Measurement.** Licensor shall measure its performance against the service levels in Sections 5.1, 6.1 and 9.1 for each Measurement Period and report it under Section 11.1.

**10.2 Service Credits.** If Licensor fails to meet a service level in a Measurement Period, Licensee is entitled to the following Service Credits, expressed as a percentage of the Royalty invoiced for that Measurement Period:

| Service level failure | Service Credit |
|---|---|
| Each Critical Defect not Resolved within the Resolution Time | 5% |
| Each additional full 24-hour period by which Resolution of a Critical Defect is late | 2% |
| Each Major Defect not Resolved within the Resolution Time | 1% |
| Fewer than 95% of Acknowledgments and Initial Responses for all Support Cases delivered within the Response Time | 2% |
| Progress updates under Section 6.1 missed for more than 10% of open Defects | 1% |
| Support Portal availability below the target in Section 9.1 | 1% |

**10.3 Cap.** The total Service Credits for any Measurement Period shall not exceed twenty percent (20%) of the Royalty invoiced for that Measurement Period.

**10.4 Application.** Licensor shall apply Service Credits as a credit against the next Royalty invoice issued after the report under Section 11.1. If no further Royalty invoice will be issued, Licensor shall pay the amount of the Service Credits to Licensee within forty-five (45) days after the end of the Term.

**10.5 Remedies.** In accordance with Section 8.6 of the License Agreement, Service Credits are without prejudice to Licensee's other rights and remedies under the License Agreement.

**10.6 Persistent Failure.** If Licensor fails to meet the Resolution Time for Critical Defects in any two (2) consecutive Measurement Periods, or in any three (3) Measurement Periods within a period of four (4) consecutive Measurement Periods, the failure is a material breach of the License Agreement for the purposes of Section 12.3 of the License Agreement.

## 11. REPORTING AND SERVICE REVIEWS

**11.1 Quarterly Report.** Within fifteen (15) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a service report setting out:

(a) the number of Support Cases logged, open and closed, by Severity Level and by version of the Licensed Software;

(b) Licensor's performance against each service level in Sections 5.1, 6.1 and 9.1;

(c) each service level failure, with its cause and the corrective action taken;

(d) the Service Credits due;

(e) each period of suspension under Section 5.5;

(f) the status of vulnerabilities under Section 7.2; and

(g) any trends in Defects that Licensor has identified.

**11.2 Service Reviews.** The parties' technical account manager and support leads shall meet, in person or by video conference, within thirty (30) days after delivery of each quarterly report to review it. The parties may combine the service review with the quality review meeting under Section 12.1 of the Quality Agreement.

**11.3 Records.** Licensor shall keep complete records of all Support Cases, including the time of each Acknowledgment, Initial Response, Workaround, Resolution and progress update. Licensor shall make those records available to Licensee through the Support Portal and shall retain them for the period required by Section 10.2 of the Quality Agreement.

## 12. BUSINESS CONTINUITY AND DISASTER RECOVERY

**12.1 Plan.** Licensor shall maintain a written business continuity and disaster recovery plan covering its support operations, the Support Portal, the Reference Environment, the build environment for the Licensed Software and its source code repositories. Licensor shall provide a summary of the plan to Licensee on request.

**12.2 Recovery Objectives.** The plan shall provide for:

(a) restoration of the telephone hotline for Critical Defects within four (4) hours after a disruption;

(b) restoration of the Support Portal within twenty-four (24) hours, with a recovery point objective of no more than four (4) hours; and

(c) restoration of the Reference Environment and the build environment within seventy-two (72) hours, so that Licensor can continue to reproduce Defects and produce Updates.

**12.3 Geographic Resilience.** Licensor shall ensure that its support operations for Critical Defects can be performed from at least two (2) separate locations, and that a disruption at one location does not prevent the performance of those operations from the other.

**12.4 Testing.** Licensor shall test the plan at least once in each Contract Year and shall provide Licensee with a summary of the results and of any remedial actions.

**12.5 Force Majeure.** In accordance with Section 18.2 of the License Agreement, Licensor's obligations under this Section 12 continue to apply during a Force Majeure Event.

## 13. LICENSEE RESPONSIBILITIES

**13.1 Cooperation.** Licensee shall:

(a) provide first-line support in accordance with Section 2.2;

(b) provide the information described in Section 4.1 and respond to Licensor's reasonable requests for further information;

(c) arrange access through the Remote Service Platform in accordance with Section 8.1;

(d) implement Workarounds and Updates in accordance with its quality management system, subject to Section 4.5 of the Quality Agreement; and

(e) keep its named users of the Support Portal up to date.

**13.2 Customer Communications.** Licensee is responsible for all communications with Customers and Licensee Distributors about Support Cases. Licensor shall not contact a Customer about a Support Case except at Licensee's request or with Licensee's prior approval.

## 14. CHANGES

**14.1 Amendment.** No amendment of this Schedule is effective unless it is in writing and signed by authorized representatives of both parties in accordance with Section 18.7 of the License Agreement.

**14.2 Operational Changes.** Either party may update its contact details in Appendix 1 or its escalation contacts in Appendix 2 by written notice to the other. Licensor may replace the Support Portal with a successor system on at least sixty (60) days' written notice, provided that the successor system offers at least equivalent functionality and that Licensor migrates all Support Case records to it.

**14.3 Annual Review.** The parties shall review this Schedule at least once in each Contract Year to confirm that the service levels remain appropriate to the installed base of Covered Scanners.

## 15. GENERAL

**15.1 Term.** This Schedule takes effect on 1 March 2025 and continues for the Term of the License Agreement, and for any period during which Licensor provides support under Section 8.5 or 12.6(d) of the License Agreement.

**15.2 Notices.** Operational communications under this Schedule shall be sent to the contacts in Appendix 1. Formal notices shall be given in accordance with Section 18.1 of the License Agreement.

**15.3 Governing Law and Disputes.** Sections 17 and 18 of the License Agreement apply to this Schedule as if set out in full, with references to "this Agreement" read as references to this Schedule.

**15.4 Confidentiality.** Information exchanged under this Schedule, including service reports and root-cause analyses, is subject to Section 10 of the License Agreement. Support Data is also subject to the Data Processing Addendum.

**15.5 Counterparts and Electronic Signature.** This Schedule may be executed in any number of counterparts. Each counterpart is an original, and all of them together constitute one instrument. Signatures delivered by email in PDF form or by a recognized electronic signature service shall be deemed original signatures.

---

IN WITNESS WHEREOF, the parties have caused this Schedule to be executed by their duly authorized representatives as of 1 March 2025.

**ZARUN SOFTWARE LTD**

By: ______________________________
Name: Oliver Penhallow
Title: Chief Executive Officer
Date: 1 March 2025

**BODUX IMAGING SYSTEMS, INC.**

By: ______________________________
Name: Marisa T. Okafor
Title: President and Chief Executive Officer
Date: 1 March 2025

---

## APPENDIX 1
## SUPPORT CONTACTS

**Licensor**

Support Portal: https://support.zarunsoftware.co.uk
Critical Defect hotline (24/7): +44 20 3870 4410; United States toll-free: +1 (888) 555-0147
Support email: lumarecon-support@zarunsoftware.co.uk
Technical account manager: as notified by Licensor under Section 3.5

**Licensee**

Global Service Support Desk
Bodux Imaging Systems, Inc.
600 Third Avenue, 22nd Floor
New York, New York 10016
United States
Email: servicesupport@bodux.com
Telephone: +1 (212) 555-0192

## APPENDIX 2
## ESCALATION LEVELS

| Level | Licensor | Licensee | Response time |
|---|---|---|---|
| 1 | Support Team Lead | Service Support Desk Manager | 2 hours (Critical Defect); 1 Business Day (other) |
| 2 | Technical Account Manager and Head of Customer Support | Director, Global Service Engineering | 4 hours (Critical Defect); 2 Business Days (other) |
| 3 | Chief Technology Officer | Vice President, Service and Support | 8 hours (Critical Defect); 3 Business Days (other) |
| 4 | Chief Executive Officer | Chief Operating Officer | 1 Business Day (Critical Defect); 5 Business Days (other) |

Licensee may escalate a Critical Defect directly to Level 2 if the Initial Response is not received within the Response Time, and directly to Level 3 if a Workaround is not delivered within the time stated in Section 5.1.