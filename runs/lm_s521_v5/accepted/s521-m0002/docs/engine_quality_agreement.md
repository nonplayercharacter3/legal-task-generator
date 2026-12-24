# ENGINE QUALITY AGREEMENT

This Engine Quality Agreement (this "**Quality Agreement**") is entered into and made effective as of January 15, 2025 (the "**Quality Agreement Effective Date**"), by and between:

**GLAIKOUX ENGINE TECHNOLOGIES LTD**, a private limited company incorporated in England and Wales, with its registered office at 4 Tanner's Yard, Guildford, Surrey GU1 3QT, United Kingdom ("**Licensor**"); and

**RIDUN INTERACTIVE, INC.**, a Delaware corporation with its principal place of business at 220 Plymouth Street, Brooklyn, New York 11201, United States ("**Licensee**").

Licensor and Licensee are each referred to as a "**party**" and together as the "**parties**."

## RECITALS

A. The parties have entered into a Software License Agreement dated January 15, 2025 (the "**License Agreement**"), under which Licensor licenses to Licensee the Glaikoux Forge Engine v6, including its online telemetry services (the "**Licensed Engine**").

B. Sections 3.3, 5.1 and 11.3 of the License Agreement provide that Licensor shall meet the build quality standards, bug-fix service levels and availability commitments set out in this Quality Agreement, and Section 15.5 of the License Agreement refers to the persistent service failure provisions of this Quality Agreement.

C. The parties wish to record those standards, service levels, commitments and related remedies in this Quality Agreement.

NOW, THEREFORE, the parties agree as follows:

## 1. RELATIONSHIP TO THE LICENSE AGREEMENT

1.1 **Part of the Agreement.** This Quality Agreement is the "Quality Agreement" referred to in the License Agreement and forms part of the "Agreement" as defined in Section 1.1 of the License Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this Quality Agreement have the meanings given to them in the License Agreement, including "Affiliate," "Build," "Business Day," "Contract Year," "Covered Titles," "Developer Portal," "Documentation," "Engine Online Services," "Term" and "Update."

1.3 **Incorporation of General Provisions.** Sections 9 (Confidentiality), 13 (Limitation of Liability) and 18 (General) of the License Agreement apply to this Quality Agreement as if set out in full in it, with references in those Sections to "this Agreement" read as including this Quality Agreement.

1.4 **Interpretation.** Section 1.2 of the License Agreement applies to the interpretation of this Quality Agreement, with references to Sections and Schedules being to sections of and schedules to this Quality Agreement unless stated otherwise.

## 2. DEFINITIONS

In this Quality Agreement, the following capitalized terms have the meanings set out below:

"**Acknowledgement Time**" means the period between Licensor's receipt of a Defect Report and Licensor's written acknowledgement to Licensee, through the Developer Portal or by email, that the Defect Report has been received, logged and assigned a tracking number and Severity Level.

"**Availability**" has the meaning given in Section 7.2.

"**Certification Defect**" means a Defect in the Licensed Engine that causes, or is reasonably likely to cause, a Covered Title to fail a technical certification or submission requirement of a platform holder, where the failure is attributable to the Licensed Engine rather than to Licensee Content.

"**Defect**" means any failure of a Build or of the Engine Online Services to perform materially in accordance with the Documentation or with the Release Quality Criteria, and includes any Certification Defect and any Security Vulnerability.

"**Defect Report**" means a report of a suspected Defect submitted by an authorized Licensee technical contact through the Developer Portal, by email to the support address set out in Schedule 3 or, for Severity 1 Defects, by telephone to the escalation line set out in Schedule 3 followed by a Developer Portal submission.

"**Downtime**" means any period during which the Engine Online Services are not Available, measured in minutes, excluding Excluded Downtime.

"**Excluded Downtime**" has the meaning given in Section 7.3.

"**Fix**" means a correction of a Defect delivered as an Update, hotfix, configuration change or server-side change, which, when implemented in accordance with Licensor's instructions, causes the affected Build or Engine Online Services to conform to the Documentation and the Release Quality Criteria in respect of that Defect.

"**Measurement Period**" means each calendar month during the Term.

"**Release Quality Criteria**" means the criteria set out in Section 3.2.

"**Resolution Time**" means the period between Licensor's receipt of a Defect Report and Licensor's delivery of a Fix for the Defect.

"**Response Time**" means the period between Licensor's receipt of a Defect Report and the commencement of active diagnostic work on the Defect by a qualified Licensor engineer, communicated to Licensee in writing.

"**Scheduled Maintenance**" has the meaning given in Section 7.4.

"**Security Vulnerability**" means a weakness in a Build or in the Engine Online Services that could be exploited to gain unauthorized access to, or to alter, disrupt or exfiltrate, any system, code or data.

"**Service Credit**" means a credit calculated in accordance with Section 8 and Schedule 2.

"**Service Level**" means each of the Acknowledgement Time, Response Time, Resolution Time and Workaround Time commitments set out in Schedule 1 and the Availability commitment set out in Section 7.1.

"**Severity Level**" means the classification of a Defect as Severity 1, Severity 2, Severity 3 or Severity 4 in accordance with Section 5.

"**Workaround**" means a temporary measure, provided by Licensor and reasonably acceptable to Licensee, that materially mitigates the effect of a Defect pending delivery of a Fix without causing a material degradation of performance or functionality.

"**Workaround Time**" means the period between Licensor's receipt of a Defect Report and Licensor's delivery of a Workaround.

## 3. BUILD QUALITY STANDARDS

3.1 **General Standard.** Licensor shall develop, test and release each Build in accordance with recognized industry practices for commercial real-time game engine software and in accordance with the quality management processes described in Section 10.

3.2 **Release Quality Criteria.** Licensor shall not make a Build generally available to Licensee through the Developer Portal unless, at the time of release:

(a) the Build has passed Licensor's automated regression test suite across each Platform for which the Build is designated as supported in the release notes, with no unresolved test failures classified by Licensor as release-blocking;

(b) the Build contains no known Severity 1 Defect and no known Severity 2 Defect, other than a Severity 2 Defect disclosed in the release notes together with an available Workaround;

(c) the Build has been scanned using current industry-standard malware detection and software composition analysis tools, and no virus, malware, time bomb, back door or other harmful code has been detected;

(d) the Build has been tested for compatibility with the then-current platform holder software development kits for each supported console Platform, and any known incompatibility is disclosed in the release notes;

(e) the Build's performance on Licensor's standard benchmark scenes does not regress by more than five percent (5%) in frame time, memory footprint or load time against the immediately preceding Build of the same major version, unless the regression is disclosed in the release notes together with its cause; and

(f) the release notes accurately describe all material changes, deprecated features, known Defects and required migration steps.

3.3 **Release Notes and Versioning.** Each Build shall carry a unique version identifier and be accompanied by release notes published on the Developer Portal. Licensor shall maintain a public change log for each major and minor version of the Licensed Engine available to Licensee for the Term.

3.4 **Supported Builds.** Licensor shall provide Fixes under Section 6 for (a) the current Build; (b) each Build released within the preceding eighteen (18) months; and (c) any earlier Build that is embedded in a Covered Title that has been commercially released or is in certification with a platform holder, for so long as that Covered Title is supported by Licensee, to the extent reasonably practicable without re-architecting that Build. Where a Fix for an earlier Build is not reasonably practicable, Licensor shall provide a Workaround and reasonable technical assistance to migrate to a supported Build.

3.5 **Long-Term Stability Branches.** At Licensee's written request, Licensor shall designate a Build used for a Covered Title in final production as a stability branch, to which Licensor shall apply only Fixes for Severity 1, Severity 2 and Certification Defects and Security Vulnerabilities, so as to minimize integration risk during certification and launch.

## 4. RELEASE PROCESS AND CERTIFICATION SUPPORT

4.1 **Release Calendar.** Licensor shall publish on the Developer Portal, at least quarterly, a non-binding forward release calendar identifying planned major, minor and point releases for the following two (2) calendar quarters.

4.2 **Pre-Release Access.** Licensor shall give Licensee access to preview and release-candidate Builds of each minor and major version at least thirty (30) days before general release, to allow Licensee to evaluate compatibility with Covered Titles. Preview Builds are provided for evaluation only and are not subject to the Release Quality Criteria.

4.3 **Certification Support.** During any period in which a Covered Title is in submission or certification with a platform holder, Licensee may notify Licensor of the submission window. During that window, Licensor shall (a) treat any Certification Defect reported by Licensee as a Severity 1 Defect; and (b) make a named senior engineer available to Licensee during Licensee's business hours in the time zone of the relevant development team.

4.4 **Launch Support.** For the fourteen (14) days immediately before and after the commercial launch of a Covered Title, on not less than thirty (30) days' prior notice from Licensee, Licensor shall provide extended support coverage for the Engine Online Services and for Severity 1 and Severity 2 Defects on a twenty-four (24) hours a day, seven (7) days a week basis.

## 5. DEFECT CLASSIFICATION

5.1 **Severity Levels.** Each Defect shall be classified as follows:

(a) **Severity 1 (Critical):** a Defect that (i) causes a crash, hang or data corruption in a commercially released Covered Title affecting a material proportion of end users; (ii) renders the Engine Online Services unavailable or materially non-functional; (iii) is a Certification Defect during a notified submission window; (iv) is a Security Vulnerability that is being actively exploited or that Licensor rates as critical; or (v) prevents Licensee from producing a release build of a Covered Title, in each case with no Workaround available.

(b) **Severity 2 (High):** a Defect that materially impairs a core function of the Licensed Engine or the Engine Online Services, or materially impairs development or performance of a Covered Title, but for which a degraded mode of operation exists, or a Severity 1 Defect for which a Workaround has been provided.

(c) **Severity 3 (Medium):** a Defect that impairs non-core functionality, development tools or editor workflows, where a reasonable alternative is available and the Defect does not materially affect end users of Covered Titles.

(d) **Severity 4 (Low):** a cosmetic Defect, documentation error or minor issue with negligible operational effect, or a request for information.

5.2 **Initial Classification.** Licensee shall propose a Severity Level in each Defect Report. Licensor shall accept the proposed Severity Level unless it reasonably determines, based on information in the Defect Report or obtained during diagnosis, that a different Severity Level applies, in which case Licensor shall notify Licensee of the reclassification and its reasons in writing within the Response Time applicable to the originally proposed Severity Level.

5.3 **Disputed Classification.** If Licensee disagrees with a reclassification, either party may escalate the matter under Section 12. Pending resolution, the Severity Level proposed by Licensee applies for Service Level purposes.

5.4 **Reclassification on Workaround.** When Licensor delivers a Workaround for a Severity 1 Defect, the Defect is reclassified as Severity 2 for the purpose of the Resolution Time, measured from the original receipt of the Defect Report.

## 6. BUG-FIX SERVICE LEVELS

6.1 **Service Levels.** Licensor shall meet the Acknowledgement Time, Response Time, Workaround Time and Resolution Time Service Levels set out in Schedule 1 for each Defect reported in accordance with this Quality Agreement.

6.2 **Measurement.** Service Levels for Severity 1 Defects are measured on a continuous basis (24 hours a day, 7 days a week). Service Levels for Severity 2, Severity 3 and Severity 4 Defects are measured during Licensor's support hours, being 08:00 to 20:00 UK time on Business Days, except during any extended support period under Section 4.4.

6.3 **Continuous Effort.** For Severity 1 Defects, Licensor shall assign qualified engineers to work continuously on the Defect until a Workaround or Fix is delivered, and shall provide written status updates to Licensee at least every four (4) hours. For Severity 2 Defects, Licensor shall provide written status updates at least once each Business Day.

6.4 **Delivery of Fixes.** Fixes shall be delivered through the Developer Portal as an Update or hotfix, or applied server-side in the case of the Engine Online Services. Each Fix shall be accompanied by notes describing the Defect, the correction and any integration steps. Fixes are subject to the Release Quality Criteria in Section 3.2(a), (c) and (f).

6.5 **Closure.** A Defect is closed when Licensee confirms in writing that the Fix resolves the Defect or, if Licensee does not respond, ten (10) Business Days after delivery of the Fix, unless within that period Licensee notifies Licensor that the Fix does not resolve the Defect, in which case the Defect remains open and the Resolution Time continues to run.

6.6 **Defects Not Attributable to Licensor.** Service Levels do not apply to the extent a reported issue is caused by (a) Licensee Content or modifications to the Licensed Engine not made by or for Licensor; (b) use of the Licensed Engine in a manner not described in the Documentation; (c) third-party hardware, platform firmware or software not supplied by Licensor; or (d) Licensee's failure to integrate an Update provided under Section 3.2 of the License Agreement that would have prevented the issue, where Licensee was given reasonable notice and time to integrate it. Licensor shall notify Licensee promptly once it determines that any such cause applies and shall in any event provide reasonable diagnostic assistance.

## 7. ENGINE ONLINE SERVICES AVAILABILITY

7.1 **Availability Commitment.** Licensor shall ensure that the Engine Online Services achieve Availability of at least 99.9% in each Measurement Period.

7.2 **Calculation.** "**Availability**" for a Measurement Period is calculated as: ((total minutes in the Measurement Period − Downtime) ÷ total minutes in the Measurement Period) × 100. The Engine Online Services are "Available" when the telemetry ingestion endpoints and associated application programming interfaces accept and process requests from Covered Titles in accordance with the Documentation, with a server-side error rate below one percent (1%) measured over any five (5) minute interval.

7.3 **Excluded Downtime.** "**Excluded Downtime**" means unavailability resulting from: (a) Scheduled Maintenance conducted in accordance with Section 7.4; (b) a suspension under Section 5.4 of the License Agreement that complies with that Section, except to the extent the security threat giving rise to the suspension was caused by Licensor's breach of the License Agreement; (c) a Force Majeure Event under Section 18.5 of the License Agreement; or (d) the acts or omissions of Licensee, its Sublicensees or Covered Titles, including traffic exceeding the volumes Licensee has notified to Licensor by more than fifty percent (50%) without reasonable prior notice.

7.4 **Scheduled Maintenance.** Licensor may perform scheduled maintenance of the Engine Online Services ("**Scheduled Maintenance**") provided that (a) Licensor gives Licensee at least five (5) Business Days' prior notice through the Developer Portal and by email; (b) Scheduled Maintenance takes place between 02:00 and 06:00 UTC; (c) Scheduled Maintenance does not exceed eight (8) hours in any Measurement Period; and (d) no Scheduled Maintenance takes place during any extended support period under Section 4.4 without Licensee's prior written consent. Maintenance not meeting these conditions counts as Downtime.

7.5 **Monitoring.** Licensor shall monitor the Engine Online Services continuously using automated tools and shall make a real-time status page available to Licensee through the Developer Portal. Licensor shall notify Licensee of any unplanned Downtime exceeding fifteen (15) minutes without undue delay and in any event within thirty (30) minutes of detection.

7.6 **Telemetry Data Integrity.** Licensor shall implement buffering and retry mechanisms in the Engine Online Services designed so that telemetry submitted by Covered Titles during Downtime is retained on the client side and transmitted once the Engine Online Services become Available, as described in the Documentation. Any Personal Data comprised in telemetry is Processed in accordance with the Data Processing Addendum.

7.7 **Disaster Recovery.** Licensor shall maintain and test at least annually a business continuity and disaster recovery plan for the Engine Online Services with a recovery time objective of not more than four (4) hours and a recovery point objective of not more than one (1) hour, and shall provide Licensee with a summary of the most recent test results on written request.

## 8. SERVICE CREDITS

8.1 **Entitlement.** If Licensor fails to meet the Availability commitment in Section 7.1 in any Measurement Period, or fails to meet a Resolution Time Service Level for a Severity 1 or Severity 2 Defect, Licensee is entitled to the Service Credits set out in Schedule 2.

8.2 **Claiming Credits.** Licensor shall report each Service Level failure in its monthly report under Section 11.1 and shall calculate the applicable Service Credit. If Licensee believes a Service Credit is due that has not been reported, it may notify Licensor in writing within sixty (60) days after the end of the relevant Measurement Period, and the parties shall resolve the matter under Section 12.

8.3 **Application.** Service Credits shall be applied as a credit against the next invoice for the Annual License Fee. Any Service Credits outstanding at the end of the Term shall be paid by Licensor to Licensee within thirty (30) days.

8.4 **Maximum Credits.** The total Service Credits payable in any Contract Year shall not exceed fifteen percent (15%) of the Annual License Fee for that Contract Year.

8.5 **Nature of Credits.** The parties agree that Service Credits are a price adjustment reflecting the reduced value of the services provided and are not a penalty. Service Credits are without prejudice to Licensee's other rights and remedies under the Agreement, including under Section 9 of this Quality Agreement and Section 15 of the License Agreement, except that any damages recovered by Licensee in respect of a Service Level failure shall be reduced by the amount of Service Credits paid or credited for that failure.

## 9. PERSISTENT SERVICE FAILURE

9.1 **Definition.** A "**persistent service failure**" occurs if any of the following occurs:

(a) Availability falls below 99.9% in any three (3) Measurement Periods within any rolling period of six (6) consecutive Measurement Periods;

(b) Availability falls below 99.0% in any single Measurement Period;

(c) Licensor fails to meet the Resolution Time Service Level for Severity 1 Defects on three (3) or more occasions within any rolling period of six (6) consecutive Measurement Periods; or

(d) Licensor fails to deliver a Fix or Workaround for a Severity 1 Defect within ten (10) days after receipt of the Defect Report.

9.2 **Remediation Plan.** Within ten (10) Business Days after the occurrence of an event described in Section 9.1, Licensor shall deliver to Licensee a written remediation plan identifying the root cause of the failure, the corrective actions to be taken and the timetable for those actions, and shall implement that plan diligently. Delivery or implementation of a remediation plan does not limit Licensee's rights under Section 9.3.

9.3 **Termination Right.** A persistent service failure entitles Licensee to terminate the License Agreement under Section 15.5 of the License Agreement by written notice to Licensor given within ninety (90) days after the end of the Measurement Period in which the persistent service failure occurred. The termination takes effect on the date specified in the notice, which shall be no earlier than thirty (30) days after the date of the notice.

9.4 **Effects.** Section 16 of the License Agreement applies to any termination under Section 9.3.

## 10. QUALITY MANAGEMENT AND TESTING

10.1 **Quality Management System.** Licensor shall maintain a documented quality management system covering software requirements management, code review, automated and manual testing, release management, configuration management and Defect tracking, and shall keep it under regular review.

10.2 **Code Review and Testing.** Licensor shall ensure that each change to the Licensed Engine's source code is peer-reviewed before being merged into a release branch, and that its continuous integration system runs unit, integration and regression tests against each release branch at least daily.

10.3 **Platform Compatibility.** Licensor shall maintain the Licensed Engine's compatibility with each Platform identified as supported in the Documentation and shall use commercially reasonable efforts to support new platform holder software development kit versions within sixty (60) days after their general release to developers.

10.4 **Root Cause Analysis.** For each Severity 1 Defect and each incident of unplanned Downtime exceeding one (1) hour, Licensor shall deliver to Licensee within ten (10) Business Days after closure a written root cause analysis describing the cause, the impact, the corrective actions taken and the preventive measures to be implemented.

10.5 **Quality Review.** Upon thirty (30) days' prior written notice, not more than once per Contract Year, Licensee or an independent reviewer bound by confidentiality obligations no less protective than Section 9 of the License Agreement may review Licensor's quality management documentation, test results and Defect tracking records relating to the Licensed Engine, during Licensor's normal business hours and in a manner that does not unreasonably disrupt Licensor's operations. Licensor is not required to disclose information relating to its other licensees.

## 11. REPORTING AND GOVERNANCE

11.1 **Monthly Reports.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall make available to Licensee through the Developer Portal a written report setting out (a) Availability for the Measurement Period; (b) all Downtime and Excluded Downtime, with reasons; (c) all Defects reported by Licensee, their Severity Level, status and performance against each Service Level; (d) Service Credits due; (e) Builds and Updates released; and (f) any open root cause analyses or remediation plans.

11.2 **Quarterly Reviews.** The parties' relationship managers identified in Schedule 3 shall meet, in person or by video conference, at least once each calendar quarter to review performance under this Quality Agreement, the release calendar, Licensee's upcoming Covered Title milestones and any proposed improvements to the Service Levels or processes.

11.3 **Annual Review.** Within sixty (60) days before each anniversary of the Quality Agreement Effective Date, the parties shall review in good faith whether the Service Levels and Release Quality Criteria remain appropriate. Any change to this Quality Agreement shall be made only in accordance with Section 18.6 of the License Agreement.

## 12. ESCALATION

12.1 **Escalation Path.** Any dispute or concern relating to the performance of this Quality Agreement, including a disputed Severity Level or Service Credit, shall first be referred to the parties' relationship managers. If the matter is not resolved within five (5) Business Days (or one (1) Business Day for a Severity 1 Defect), either party may escalate it to the parties' heads of engineering identified in Schedule 3, and if not resolved within a further ten (10) Business Days, to their respective Chief Executive Officers.

12.2 **No Bar to Other Remedies.** The escalation process in this Section 12 does not prevent either party from exercising any right of termination under the License Agreement, or from seeking interim injunctive relief under Section 18.9 of the License Agreement.

12.3 **Continued Performance.** Each party shall continue to perform its obligations under this Quality Agreement pending resolution of any matter under this Section 12.

## 13. LICENSEE RESPONSIBILITIES

13.1 **Defect Reports.** Licensee shall submit Defect Reports through authorized technical contacts designated under Section 3.4 of the License Agreement, and shall include in each Defect Report, to the extent available, the Build version, affected Platform, reproduction steps, logs, crash dumps and a description of the impact on Covered Titles.

13.2 **Cooperation.** Licensee shall provide the cooperation described in Section 3.5 of the License Agreement and shall make appropriate technical personnel reasonably available to assist Licensor in diagnosing and verifying Fixes for Severity 1 and Severity 2 Defects. Service Level periods are suspended for any period during which Licensor is awaiting information reasonably requested from Licensee that is necessary to progress the Defect, provided that Licensor has promptly requested that information in writing.

13.3 **Traffic Forecasts.** Licensee shall give Licensor at least thirty (30) days' notice of any anticipated launch, event or promotion of a Covered Title reasonably expected to increase traffic to the Engine Online Services by more than fifty percent (50%) above the previous Measurement Period's peak.

## 14. TERM

14.1 **Duration.** This Quality Agreement commences on the Quality Agreement Effective Date and continues for the Term of the License Agreement, and thereafter for so long as Licensor provides the Engine Online Services or Fixes in respect of Covered Titles under Section 16.3 of the License Agreement.

14.2 **Post-Term Services.** During any period in which Licensor continues to provide the Engine Online Services under Section 16.3(d) of the License Agreement, Sections 6, 7, 8 and 11 of this Quality Agreement continue to apply to those services and to Fixes for the Builds embedded in the relevant Covered Titles.

14.3 **Survival.** Section 8.3 (as to outstanding Service Credits) and any other provision of this Quality Agreement which by its nature is intended to survive survives expiration or termination of the License Agreement.

## 15. GENERAL

15.1 **Notices.** Notices under this Quality Agreement shall be given in accordance with Section 18.4 of the License Agreement. Operational communications, including Defect Reports, status updates and monthly reports, may be given through the Developer Portal or by email to the contacts in Schedule 3.

15.2 **Changes to Contacts.** Either party may change its contacts in Schedule 3 by written notice to the other party, which need not be signed as an amendment.

15.3 **Counterparts and Electronic Signature.** This Quality Agreement may be executed in counterparts, each of which is deemed an original and all of which together constitute one instrument. Signatures delivered by PDF or by a recognized electronic signature service are effective as originals.

*[Signature page follows]*

---

IN WITNESS WHEREOF, the parties have caused this Engine Quality Agreement to be executed by their duly authorized representatives as of the Quality Agreement Effective Date.

**GLAIKOUX ENGINE TECHNOLOGIES LTD**

By: ______________________________
Name: Imogen Halberd
Title: Chief Executive Officer
Date: January 15, 2025

**RIDUN INTERACTIVE, INC.**

By: ______________________________
Name: Theodora Vance
Title: Chief Executive Officer
Date: January 15, 2025

---

## SCHEDULE 1 — BUG-FIX SERVICE LEVELS

| Severity Level | Acknowledgement Time | Response Time | Workaround Time | Resolution Time |
|---|---|---|---|---|
| Severity 1 (Critical) | 30 minutes | 1 hour | 24 hours | 5 days |
| Severity 2 (High) | 2 support hours | 4 support hours | 3 Business Days | 15 Business Days |
| Severity 3 (Medium) | 1 Business Day | 2 Business Days | Not applicable | Next scheduled minor release, and in any event within 90 days |
| Severity 4 (Low) | 2 Business Days | 5 Business Days | Not applicable | Next scheduled minor release, where reasonably practicable |

**Notes:**

1. Times for Severity 1 Defects run continuously. Times for other Severity Levels run during Licensor's support hours under Section 6.2, except during an extended support period under Section 4.4, when Severity 2 times also run continuously.
2. Security Vulnerabilities rated by Licensor as critical are treated as Severity 1 Defects. Other Security Vulnerabilities are treated as Severity 2 Defects unless the parties agree otherwise.
3. For Defects in the Engine Online Services that can be corrected server-side, the Resolution Time for Severity 1 is reduced to 24 hours.

## SCHEDULE 2 — SERVICE CREDITS

**Part A — Availability**

| Availability in Measurement Period | Service Credit (as a percentage of one-twelfth of the Annual License Fee for the Contract Year) |
|---|---|
| 99.9% or above | 0% |
| At least 99.5% but below 99.9% | 5% |
| At least 99.0% but below 99.5% | 10% |
| Below 99.0% | 20% |

**Part B — Resolution Time**

| Failure | Service Credit (as a percentage of one-twelfth of the Annual License Fee for the Contract Year) |
|---|---|
| Each Severity 1 Defect not resolved within the Resolution Time | 5%, plus a further 2% for each additional full day of delay, up to 15% per Defect |
| Each Severity 2 Defect not resolved within the Resolution Time | 2%, plus a further 1% for each additional five Business Days of delay, up to 6% per Defect |

**Notes:**

1. Service Credits under Parts A and B are cumulative, subject to Section 8.4.
2. Service Credits are calculated by Licensor in its monthly report under Section 11.1 and verified by Licensee.

## SCHEDULE 3 — OPERATIONAL CONTACTS

**Licensor:**

| Role | Contact |
|---|---|
| Support (Developer Portal and email) | support@glaikoux.co.uk |
| Severity 1 escalation line (24/7) | +44 1483 000 911 |
| Relationship Manager | Head of Licensee Success, accounts@glaikoux.co.uk |
| Head of Engineering | Vice President, Engine Engineering, engineering@glaikoux.co.uk |
| Chief Executive Officer | Imogen Halberd |

**Licensee:**

| Role | Contact |
|---|---|
| Technical contacts | As designated under Section 3.4 of the License Agreement |
| Relationship Manager | Director, Technology Partnerships, partners@ridun.com |
| Head of Engineering | Chief Technology Officer, cto@ridun.com |
| Chief Executive Officer | Theodora Vance |