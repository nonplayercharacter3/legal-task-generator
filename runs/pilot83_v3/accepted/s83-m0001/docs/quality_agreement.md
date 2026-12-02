# DATA AND SOFTWARE QUALITY AGREEMENT

**ZisinRoute Fleet Voyage-Optimization Platform**

This Data and Software Quality Agreement (this "**Quality Agreement**") is entered into as of 1 September 2025 by and between:

**ZISIN MARITIME SYSTEMS, INC.**, a Delaware corporation with its principal place of business at 1200 Smith Street, Suite 2400, Houston, Texas 77002 ("**Licensor**"); and

**TRAIPOL BULK CARRIERS CORP.**, a Marshall Islands corporation with its fleet operations centre at 140 Broadway, 22nd Floor, New York, New York 10005 ("**Licensee**").

Licensor and Licensee are each referred to as a "**Party**" and together as the "**Parties**."

## RECITALS

A. The Parties have entered into a Software License Agreement dated as of 1 September 2025 (the "**Agreement**"). Under the Agreement, Licensor licenses the ZisinRoute fleet voyage-optimization platform to Licensee and provides related hosting, support and maintenance services.

B. Section 5.4 of the Agreement requires Licensor to comply with this Quality Agreement in respect of data quality, data validation, model calibration, software release management, testing and change control for the Licensed Software.

C. The Parties wish to set out the quality standards, processes, responsibilities and controls that apply to the Licensed Software, the Vessel Data and the Routing Outputs. They also wish to set out the information security and data protection practices that Licensor applies in operating the Licensed Software and the Hosting Environment.

The Parties therefore agree as follows:

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Agreement Definitions.** Capitalised terms used but not defined in this Quality Agreement have the meanings given to them in the Agreement.

**1.2 Additional Definitions.** In this Quality Agreement:

"**CAPA**" means a corrective and preventive action plan prepared under Section 10.4.

"**Change**" means any change to the Licensed Software, the Hosting Environment, the vessel performance models, the third-party data feeds or the processes described in this Quality Agreement that may affect the functionality, accuracy, availability or security of the Licensed Software or the integrity of Vessel Data.

"**Data Quality Exception**" means a Vessel Data record that fails one or more of the validation rules in Section 4.2.

"**Major Change**" means a Change classified as major under Section 8.2.

"**Quality Incident**" means any event, defect or deviation described in Section 10.1.

"**Quality Management System**" means the documented system of policies, procedures and controls maintained by Licensor under Section 3.

"**Quality Representative**" means the individual appointed by each Party under Section 3.4.

"**Quarterly Quality Review**" means the review meeting held under Section 11.2.

"**Release**" means any Update or Upgrade deployed to the production environment of the Licensed Software or to the onboard client application.

"**Security Controls**" means the administrative, physical and technical measures described in Section 9.

"**Validation Report**" means the report described in Section 6.4.

**1.3 Interpretation.** Section 1.2 of the Agreement applies to this Quality Agreement as if references to "this Agreement" were references to this Quality Agreement.

## 2. SCOPE AND PURPOSE

**2.1 Scope.** This Quality Agreement applies to:

(a) the Licensed Software, including each Licensed Module, the onboard client application, the shore-side web interface and the application programming interfaces;

(b) the Hosting Environment;

(c) the vessel performance models applied to the Covered Vessels;

(d) the third-party data feeds described in Section 3.6 of the Agreement;

(e) all Vessel Data and Personal Data that Licensor processes in connection with the Agreement; and

(f) the Routing Outputs.

**2.2 Purpose.** This Quality Agreement defines the responsibilities of each Party for the quality and integrity of the Licensed Software, the Vessel Data and the Routing Outputs. It also describes how the Parties identify, report, investigate and correct deficiencies.

**2.3 Relationship with Other Documents.** Service availability, incident severity classifications, response and resolution times, service credits and the content of the Monthly Service Report are governed by the Service Level Schedule. This Quality Agreement does not set availability targets or service credits.

## 3. QUALITY MANAGEMENT SYSTEM

**3.1 Certification.** Licensor shall maintain throughout the Term a Quality Management System certified to ISO 9001:2015, or an equivalent recognised standard, by an accredited certification body. The scope of certification shall include the development, hosting and support of the Licensed Software.

**3.2 Content.** The Quality Management System shall include documented procedures for at least the following:

(a) software requirements management and design control;

(b) software development, code review and testing;

(c) release management and deployment;

(d) change control;

(e) data ingestion, validation and correction;

(f) vessel performance model development, calibration and validation;

(g) management of third-party data-feed providers and subcontractors;

(h) handling of Quality Incidents and CAPAs;

(i) document control and record retention; and

(j) training and competence of personnel.

**3.3 Certificates and Changes.** Licensor shall provide Licensee with a copy of its current certificate on the date of this Quality Agreement and on each renewal. Licensor shall notify Licensee in writing within ten (10) Business Days if its certification is suspended, withdrawn or materially reduced in scope. Licensor shall also notify Licensee within the same period of any major non-conformity raised by its certification body that relates to the Licensed Software.

**3.4 Quality Representatives.** Each Party shall appoint a Quality Representative with appropriate seniority and technical knowledge. The Quality Representative is the primary point of contact for matters under this Quality Agreement. The initial Quality Representatives are identified in Schedule 1. Either Party may replace its Quality Representative by written notice to the other Party.

**3.5 Personnel.** Licensor shall ensure that all personnel engaged in the development, testing, calibration, hosting and support of the Licensed Software are appropriately qualified and trained. Personnel engaged in vessel performance modelling shall include individuals with qualifications or practical experience in naval architecture, marine engineering or ship operations.

## 4. VESSEL DATA QUALITY AND VALIDATION

**4.1 Responsibilities.** Licensee is responsible for the accuracy of noon reports and other Vessel Data entered manually by its Authorized Users. Licensor is responsible for:

(a) the accurate ingestion, transformation, storage and retrieval of all Vessel Data;

(b) the automated validation of Vessel Data in accordance with Section 4.2; and

(c) the accuracy of all Vessel Data received from sensor feeds, AIS feeds and integrations configured by Licensor.

**4.2 Validation Rules.** Licensor shall apply automated validation rules to all Vessel Data on ingestion. These rules shall include at least:

(a) range checks on speed, consumption, draught, displacement, position and engine parameters by reference to each Vessel's particulars;

(b) consistency checks between reported position, time and distance travelled;

(c) checks for duplicate, missing and out-of-sequence reports;

(d) cross-checks between noon-reported positions and AIS positions; and

(e) checks for unit and time-zone errors.

Licensor shall document the validation rules in the Documentation and shall notify Licensee of any material change to them under Section 8.

**4.3 Data Quality Exceptions.** The Licensed Software shall flag each Data Quality Exception to the relevant Authorized Users and to the master of the relevant Covered Vessel within one (1) hour of ingestion. Licensor shall not exclude, overwrite or correct any Vessel Data record without recording the original value, the corrected value, the reason for correction and the identity of the person or process that made the correction.

**4.4 Data Integrity.** Licensor shall maintain a complete audit trail of all Vessel Data, including the time of receipt, source, validation status and any subsequent amendment. Vessel Data shall not be deleted during the Term except on Licensee's written instruction or in accordance with the Agreement.

**4.5 Data Quality Metrics.** Licensor shall measure and report each month the data quality metrics set out in Part 1 of Schedule 2. Where any metric falls below its target level in two (2) consecutive months, Licensor shall investigate the cause and, where the cause lies within Licensor's responsibility, prepare a CAPA under Section 10.4.

## 5. THIRD-PARTY DATA FEEDS

**5.1 Monitoring.** Licensor shall continuously monitor each third-party data feed incorporated in the Licensed Software for completeness, timeliness and plausibility. Weather and sea-state forecast data shall be refreshed at least every six (6) hours, consistent with the description of the ZisinRoute Weather Routing module in Part 1 of Schedule A to the Agreement.

**5.2 Feed Failures.** If a third-party data feed becomes unavailable, stale or materially degraded, Licensor shall:

(a) display a clear warning in the Licensed Software to all affected Authorized Users identifying the affected data and the time of the last valid update;

(b) switch to a backup source, where one is available; and

(c) record the event as a Quality Incident under Section 10.

**5.3 Provider Qualification.** Before introducing a new third-party data-feed provider, or replacing an existing provider, Licensor shall assess the provider's data accuracy, coverage, resolution, update frequency and reliability. Any replacement of a meteorological or oceanographic data provider is a Major Change.

## 6. MODEL CALIBRATION AND ROUTING OUTPUT ACCURACY

**6.1 Initial Calibration.** Licensor shall calibrate the vessel performance profile for each Covered Vessel in accordance with Part 3 of Schedule A to the Agreement and the side letter on fleet expansion pricing, as applicable.

**6.2 Ongoing Calibration.** Licensor shall recalibrate the vessel performance profile of each Covered Vessel:

(a) at least once in each Contract Year;

(b) within thirty (30) days after Licensee notifies Licensor of a drydocking, hull cleaning, propeller polishing, engine overhaul, energy-saving device installation or other event likely to affect the Vessel's performance; and

(c) whenever the deviation between predicted and actual fuel consumption for a Vessel exceeds the threshold in Part 2 of Schedule 2 for thirty (30) consecutive days at sea.

**6.3 Accuracy Monitoring.** Licensor shall monitor, for each Covered Vessel, the deviation between:

(a) predicted and actual fuel consumption;

(b) predicted and actual speed through water under comparable conditions; and

(c) estimated and actual time of arrival.

Licensor shall report these deviations each month in accordance with Section 11.1.

**6.4 Validation of Model Changes.** Before deploying any change to a vessel performance model, a routing algorithm or an optimisation engine, Licensor shall validate the change against historical voyage data of representative Covered Vessels. Licensor shall document the results in a Validation Report. The Validation Report shall describe the change, the data sets used, the accuracy achieved before and after the change and any known limitations. Licensor shall provide each Validation Report to Licensee's Quality Representative at least ten (10) Business Days before deployment.

**6.5 Charter Party Performance Support.** Where Licensee uses Routing Outputs or performance analyses produced by the ZisinRoute Charter Party Compliance module in support of a performance claim or defence, Licensor shall on request provide, within ten (10) Business Days, a written description of the methodology, data sources, weather data and good-weather-day criteria applied. Licensor shall make appropriately qualified personnel available to answer reasonable technical questions from Licensee or its advisers.

## 7. SOFTWARE DEVELOPMENT, TESTING AND RELEASE MANAGEMENT

**7.1 Secure Development.** Licensor shall develop the Licensed Software in accordance with a documented secure software development lifecycle. The lifecycle shall include threat modelling for new features, peer code review, static and dynamic application security testing, and software composition analysis of third-party and open-source components.

**7.2 Testing.** Before deploying any Release, Licensor shall complete:

(a) unit, integration and regression testing;

(b) performance and load testing proportionate to the Release;

(c) testing of the onboard client application under representative low-bandwidth and intermittent satellite connectivity conditions; and

(d) security testing in accordance with Section 7.1.

Licensor shall not deploy a Release with any known defect that would constitute a Severity 1 Incident or a Severity 2 Incident under the Service Level Schedule.

**7.3 Release Notes.** Licensor shall provide release notes for each Release no later than the date of deployment. Release notes shall describe the changes made, the Errors corrected, any known issues and any action required from Licensee or the Covered Vessels. For Upgrades, Licensor shall give advance notice in accordance with Section 3.5 of the Agreement.

**7.4 Deployment Windows.** Licensor shall deploy Releases to the production environment within the maintenance windows provided for in the Service Level Schedule. Licensor shall deploy updates to the onboard client application in a manner that does not interrupt the Routing Outputs available to a Covered Vessel on passage. The master shall be able to defer installation of an onboard update until the Vessel is in port or otherwise in a safe condition.

**7.5 Staging Environment.** Licensor shall maintain a staging environment that is functionally representative of the production environment. On request, Licensor shall give Licensee access to the staging environment for at least five (5) Business Days before an Upgrade is deployed, so that Licensee can test the Upgrade against its own integrations.

**7.6 Rollback.** Licensor shall maintain the ability to roll back each Release to the immediately preceding version. If a Release causes a Severity 1 Incident, or a material degradation in the accuracy of the Routing Outputs, Licensor shall roll back the Release promptly unless a fix can be deployed more quickly.

## 8. CHANGE CONTROL

**8.1 Change Records.** Licensor shall record every Change in a change log that identifies the Change, its classification, the approval given, the testing performed and the date of implementation. Licensor shall make the change log available to Licensee on request.

**8.2 Classification.** Licensor shall classify each Change as minor or major. A Change is a Major Change if it:

(a) alters a routing, weather-routing or optimisation algorithm in a way that may materially change the Routing Outputs;

(b) alters the methodology for calculating speed, consumption, emissions or charter party performance;

(c) replaces a meteorological, oceanographic or other third-party data-feed provider;

(d) changes the location of the Hosting Environment or of any backup facility;

(e) changes the validation rules in Section 4.2 in a way that may materially affect the treatment of Vessel Data; or

(f) materially changes any of the Security Controls.

**8.3 Notice of Major Changes.** Licensor shall give Licensee at least thirty (30) days' prior written notice of each Major Change, together with a description of the Change, its expected effect on Licensee and, where applicable, the Validation Report. If Licensee raises reasonable concerns within fifteen (15) Business Days after receipt of the notice, the Quality Representatives shall meet to discuss those concerns in good faith before the Change is implemented.

**8.4 Emergency Changes.** Licensor may implement a Change without prior notice where it is reasonably necessary to correct a Severity 1 Incident or to address an imminent security threat. Licensor shall notify Licensee of the Change within one (1) Business Day after implementation and shall complete the change record retrospectively.

**8.5 No Reduction in Functionality.** No Change shall reduce the functionality of any Licensed Module in breach of Section 3.5 of the Agreement.

## 9. INFORMATION SECURITY AND DATA PROTECTION

**9.1 Security Programme.** Licensor shall establish, implement and maintain a written information security programme covering the Licensed Software, the Hosting Environment, the Vessel Data and the Personal Data. The programme shall:

(a) be aligned with ISO/IEC 27001 or an equivalent recognised industry standard;

(b) take into account the IMO Guidelines on Maritime Cyber Risk Management and the BIMCO Guidelines on Cyber Security Onboard Ships, to the extent applicable to Licensor's role; and

(c) be reviewed and updated at least annually and following any Security Incident.

**9.2 Technical Controls.** Licensor shall at a minimum:

(a) encrypt Vessel Data and Personal Data in transit and at rest using industry-standard encryption;

(b) maintain logical segregation of Vessel Data from the data of Licensor's other customers;

(c) enforce multi-factor authentication for all administrative access to the Hosting Environment and for remote access by Licensor personnel;

(d) apply role-based access controls and the principle of least privilege;

(e) maintain centralised logging and monitoring of security events, with logs retained for at least twelve (12) months;

(f) apply critical security patches to the Hosting Environment within fourteen (14) days after release, and other security patches within a reasonable time; and

(g) maintain endpoint protection and vulnerability scanning across the Hosting Environment.

**9.3 Onboard Client Security.** Licensor shall design the onboard client application so that it does not require inbound network connections to the Vessel's systems. It shall communicate with the Hosting Environment only through authenticated and encrypted channels and shall not have write access to navigation, propulsion or other operational technology systems aboard the Vessel.

**9.4 Personnel and Access.** Licensor shall restrict access to Vessel Data and Personal Data to those personnel and subcontractors who need access to perform the Agreement and who are bound by written confidentiality obligations no less protective than those in Section 12 of the Agreement. Licensor shall carry out background screening of personnel with administrative access to the Hosting Environment, to the extent permitted by applicable law. Licensor shall revoke access promptly on any change of role or termination of engagement.

**9.5 Testing and Assurance.** Licensor shall:

(a) conduct penetration testing of the Licensed Software and the Hosting Environment by a qualified independent tester at least annually, remediate all critical and high findings within a reasonable time, and provide Licensee on request with a summary of the results and remediation status; and

(b) maintain a current SOC 2 Type II report, or equivalent independent assurance report, covering the Hosting Environment, and provide a copy to Licensee on request.

**9.6 Security Incidents.** Licensor shall:

(a) notify Licensee in writing without undue delay, and in any event within forty-eight (48) hours, after becoming aware of a Security Incident. The notice shall include, to the extent then known, the nature and scope of the Security Incident, the categories of Vessel Data and Personal Data affected, the Covered Vessels affected, and the measures taken or proposed to contain and remediate it. Licensor shall supplement the notice as further information becomes available;

(b) promptly investigate, contain and remediate each Security Incident, cooperate with Licensee and its insurers, and provide Licensee with all information it reasonably requires to meet its own notification and reporting obligations to regulators, flag administrations, charterers, insurers and affected individuals;

(c) bear all reasonable costs of investigating, containing and remediating any Security Incident that arises from Licensor's failure to comply with this Section 9. These include forensic investigation, restoration of Vessel Data, notifications to affected persons, and credit or identity monitoring where required by law; and

(d) within thirty (30) days after containment of a Security Incident, provide Licensee with a written root-cause analysis and a CAPA under Section 10.4.

**9.7 Personal Data.** Licensor shall process Personal Data in accordance with Section 7.4 of the Agreement. Licensor shall host Vessel Data and Personal Data only in the locations identified in Part 4 of Schedule A to the Agreement and shall engage subprocessors only in accordance with Section 7.5 of the Agreement.

**9.8 Backup and Recovery.** Licensor shall back up all Vessel Data at least daily to a geographically separate facility. Licensor shall test restoration from backup at least twice in each Contract Year. Backup and recovery shall form part of the business continuity and disaster recovery plan maintained under Section 16.3 of the Agreement.

**9.9 Security Audit.** Licensee, or an independent auditor appointed by Licensee and bound by confidentiality obligations, may audit Licensor's compliance with this Section 9 once in each Contract Year, and additionally following any Security Incident, on at least fifteen (15) Business Days' notice and during normal business hours. Section 12.3 applies to the conduct of any such audit.

## 10. QUALITY INCIDENTS AND CORRECTIVE ACTION

**10.1 Quality Incidents.** A Quality Incident is:

(a) any Error that causes, or is reasonably likely to cause, a materially inaccurate Routing Output;

(b) any loss, corruption or unauthorised alteration of Vessel Data;

(c) any failure or material degradation of a third-party data feed under Section 5.2;

(d) any failure of a vessel performance model to meet the accuracy thresholds in Part 2 of Schedule 2;

(e) any Release deployed in breach of Section 7; and

(f) any Security Incident.

**10.2 Reporting.** Each Party shall report a Quality Incident to the other Party's Quality Representative promptly after becoming aware of it. Where a Quality Incident also constitutes an incident under the Service Level Schedule, it shall be logged and classified in accordance with the Service Level Schedule. Reporting under this Section 10.2 is in addition to that classification.

**10.3 Investigation.** Licensor shall investigate each Quality Incident within its responsibility and determine its root cause. Where a Quality Incident may have affected the Routing Outputs provided to a Covered Vessel on passage, Licensor shall notify Licensee's fleet operations centre immediately by telephone and in writing, identifying the affected Vessels and outputs.

**10.4 CAPA.** For each Quality Incident within Licensor's responsibility that is a Severity 1 Incident or Severity 2 Incident, a Security Incident, or a recurrence of a previous Quality Incident, Licensor shall prepare a CAPA within fifteen (15) Business Days after the root cause is determined. The CAPA shall identify the root cause, the corrective actions taken, the preventive actions proposed, the persons responsible and the target completion dates. Licensor shall implement each CAPA in accordance with its terms and report progress at each Quarterly Quality Review.

**10.5 Licensee Cooperation.** Licensee shall provide reasonable information and access to Authorized Users and Covered Vessels to assist Licensor in investigating Quality Incidents.

## 11. QUALITY REPORTING AND REVIEWS

**11.1 Monthly Quality Data.** Licensor shall include in, or deliver with, each Monthly Service Report:

(a) the data quality metrics under Section 4.5;

(b) the model accuracy deviations under Section 6.3 for each Covered Vessel;

(c) a list of the Releases and Major Changes deployed during the month;

(d) a list of Quality Incidents opened and closed during the month; and

(e) the status of each open CAPA.

**11.2 Quarterly Quality Review.** The Quality Representatives, together with such other personnel as each Party considers appropriate, shall meet within twenty (20) Business Days after the end of each calendar quarter, in person or by video conference. The Quarterly Quality Review shall consider the monthly quality data, trends in Quality Incidents, open CAPAs, planned Major Changes and any proposed improvements to the processes in this Quality Agreement.

**11.3 Annual Quality Report.** Within forty-five (45) days after the end of each Contract Year, Licensor shall deliver to Licensee an annual quality report. The report shall summarise performance against this Quality Agreement for the Contract Year, the results of certification and assurance audits, the outcome of penetration testing, and the improvement plan for the following Contract Year.

## 12. AUDITS

**12.1 Quality Audit.** In addition to the security audit under Section 9.9, Licensee may audit Licensor's compliance with Sections 3 to 8 and Sections 10 and 11 once in each Contract Year, on at least fifteen (15) Business Days' notice. Licensee may carry out an additional audit following any Severity 1 Incident or any Quality Incident affecting the Routing Outputs of more than one Covered Vessel.

**12.2 Scope.** Audits may include review of documents and records, interviews with relevant personnel and, where reasonably required, inspection of Licensor's facilities. Licensor shall procure equivalent access to its subcontractors to the extent reasonably practicable. Where a subcontractor is a public cloud infrastructure provider, Licensor may satisfy this obligation by providing that provider's current independent assurance reports.

**12.3 Conduct.** Audits shall be conducted during normal business hours, in a manner that minimises disruption to Licensor's business, and subject to the confidentiality obligations in Section 12 of the Agreement. Each Party shall bear its own costs of an audit.

**12.4 Findings.** Licensee shall provide Licensor with a written summary of audit findings. Licensor shall respond within twenty (20) Business Days. Licensor shall address any finding of material non-compliance through a CAPA under Section 10.4.

## 13. RECORDS AND RETENTION

**13.1 Records.** Licensor shall maintain complete and accurate records of all activities under this Quality Agreement, including validation rules, change logs, Validation Reports, release notes, test results, calibration records, Quality Incident records, CAPAs and audit reports.

**13.2 Retention.** Licensor shall retain those records for the Term and for at least three (3) years afterwards, or for any longer period required by applicable law. Records that relate to a Routing Output used for a voyage that is the subject of a claim notified to Licensor shall be retained until Licensee confirms in writing that the claim has been finally resolved.

**13.3 Return of Vessel Data.** On termination or expiry of the Agreement, Vessel Data and Personal Data shall be returned and deleted in accordance with Section 11.6 of the Agreement.

## 14. TERM AND GENERAL

**14.1 Term.** This Quality Agreement takes effect on the date stated at its head and continues for the Term of the Agreement, including any period of continued provision under Section 11.7 of the Agreement. It terminates automatically on the termination or expiry of the Agreement. Sections 13 and 14 survive termination.

**14.2 Review.** The Parties shall review this Quality Agreement at the Quarterly Quality Review following the end of each Contract Year. Either Party may propose changes, which take effect only in accordance with Section 14.3.

**14.3 Amendment.** This Quality Agreement may be amended only by a written instrument that expressly refers to this Quality Agreement and is signed by an authorised representative of each Party.

**14.4 Notices.** Notices under this Quality Agreement shall be given in accordance with Section 16.1 of the Agreement. Routine operational communications between the Quality Representatives, including monthly quality data and CAPA updates, may be given by email to the addresses set out in Schedule 1.

**14.5 Governing Law and Jurisdiction.** This Quality Agreement, and any dispute or claim arising out of or in connection with it, is governed by and shall be construed in accordance with the laws of the State of New York. Sections 15.2 through 15.5 of the Agreement apply to this Quality Agreement as if set out in full, with references to "this Agreement" read as references to this Quality Agreement.

**14.6 Severability and Waiver.** Sections 16.7 (Waiver) and 16.8 (Severability) of the Agreement apply to this Quality Agreement.

**14.7 Counterparts and Electronic Signature.** This Quality Agreement may be executed in counterparts. Signatures delivered by email in PDF format or by a recognised electronic signature platform are as effective as original signatures.

IN WITNESS WHEREOF, the Parties have caused this Quality Agreement to be executed by their duly authorised representatives as of the date stated at its head.

**ZISIN MARITIME SYSTEMS, INC.**

By: ______________________________
Name:
Title:
Date:

**TRAIPOL BULK CARRIERS CORP.**

By: ______________________________
Name:
Title:
Date:

---

## SCHEDULE 1: QUALITY REPRESENTATIVES

| Party | Role | Contact |
|---|---|---|
| Licensor | Director, Quality and Compliance | quality@zisinmaritime.com |
| Licensor | Chief Information Security Officer (for Section 9 matters) | security@zisinmaritime.com |
| Licensee | Fleet Performance Manager | fleetperformance@traipolbulk.com |
| Licensee | Head of IT and Cyber Security (for Section 9 matters) | itsecurity@traipolbulk.com |

Each Party shall confirm the name of each individual holding the roles listed above within five (5) Business Days after the date of this Quality Agreement, and shall notify any change under Section 3.4.

## SCHEDULE 2: QUALITY METRICS

### Part 1: Data Quality Metrics

| No. | Metric | Measurement | Target |
|---|---|---|---|
| 1 | Ingestion completeness | Percentage of noon reports and sensor batches transmitted by Covered Vessels that are ingested into the Hosting Environment within one (1) hour of receipt | ≥ 99.5% |
| 2 | Validation coverage | Percentage of ingested Vessel Data records processed through all applicable validation rules in Section 4.2 | 100% |
| 3 | Exception notification | Percentage of Data Quality Exceptions flagged to Authorized Users within one (1) hour of ingestion | ≥ 99% |
| 4 | AIS cross-check availability | Percentage of noon reports for which an AIS cross-check under Section 4.2(d) was performed | ≥ 97% |
| 5 | Correction audit trail | Percentage of corrected Vessel Data records with a complete audit trail under Section 4.3 | 100% |

### Part 2: Model Accuracy Thresholds

| No. | Measure | Threshold |
|---|---|---|
| 1 | Deviation between predicted and actual daily fuel consumption at sea, averaged over thirty (30) days | Not more than ±5% |
| 2 | Deviation between predicted and actual speed through water in good-weather conditions, averaged over thirty (30) days | Not more than ±0.3 knots |
| 3 | Deviation between estimated time of arrival given seventy-two (72) hours before arrival and actual time of arrival, for passages of more than five (5) days | Not more than ±6 hours, in at least 90% of passages |

Thresholds apply to each Covered Vessel once its vessel performance profile has been calibrated with at least ninety (90) days of operating data. Passages affected by deviation, instructions of charterers, port congestion, or orders of port or governmental authorities are excluded from measure 3.