# SERVICE LEVEL SCHEDULE

**Under the Software License Agreement dated March 2, 2026**

**Schedule Effective Date:** March 2, 2026

**Related Order Form:** Order Form No. 001 (LAC-FMI-OF-001)

This Service Level Schedule (this "**Schedule**") is entered into by **Lousisk Analytics Corp.**, a Delaware corporation with its principal place of business at 410 Harborview Drive, Suite 1200, Boston, Massachusetts 02210 ("**Lousisk**"), and **Febeix Medical Imaging, Inc.**, a Delaware corporation with its principal place of business at 2250 Corporate Ridge Parkway, Waukesha, Wisconsin 53186 ("**Febeix**"). It is entered into under the Software License Agreement between Lousisk and Febeix dated March 2, 2026 (the "**Agreement**").

---

## 1. INTERPRETATION AND SCOPE

1.1 **Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. If a term is not defined in the Agreement, it has the meaning given in Order Form No. 001 (the "**Order Form**"). References to Sections are to sections of this Schedule unless they expressly refer to the Agreement, the Order Form or another document.

1.2 **Status of this Schedule.** This Schedule is the "Service Level Schedule" referred to in Sections 1.16, 4.3, 5.1, 6.6, 11.5 and 12.5 of the Agreement and in Section 10 of the Order Form. It is incorporated into and governed by the Agreement.

1.3 **Additional Definitions.** In this Schedule:

(a) "**Availability**" has the meaning given in Section 2.2.

(b) "**Downtime**" has the meaning given in Section 2.3.

(c) "**Emergency Maintenance**" means maintenance that Lousisk performs on less than the notice required by Section 5.4 of the Agreement in order to address an imminent threat to the security, integrity or stability of the Services.

(d) "**Excluded Minutes**" means the minutes in a Measurement Month that fall within any of the exclusions in Section 3.

(e) "**Incident**" means any failure of the Software or any Service to operate in accordance with the Documentation, or any interruption or degradation of any Service, that Febeix reports to Lousisk support or that Lousisk detects through its monitoring.

(f) "**Measurement Month**" means each calendar month during the Subscription Term, except that the first Measurement Month begins on the Schedule Effective Date and ends on March 31, 2026.

(g) "**Monthly Fee**" means one-twelfth (1/12) of the Annual Subscription Fee then in effect under the Order Form.

(h) "**Resolution**" means that Lousisk has corrected the Incident or provided a workaround that restores the affected function without material loss of functionality or performance, and "**Resolve**" and "**Resolved**" have corresponding meanings. A workaround is a Resolution for purposes of Section 6 only until the permanent correction target in Section 6.3 applies.

(i) "**Response**" means acknowledgement of an Incident by a qualified Lousisk support engineer who has begun work on diagnosing it, communicated to the Febeix support contact who reported it by telephone or email.

(j) "**Scheduled Maintenance**" means maintenance on the Services that Lousisk performs in accordance with Section 5.4 of the Agreement and Section 3.2.

(k) "**Service Credit**" means a credit calculated under Section 4.

(l) "**Severity Level**" means the classification of an Incident under Section 7.

(m) "**Subscription Term**" has the meaning given in Section 2.2 of the Order Form.

(n) "**Total Minutes**" means the total number of minutes in a Measurement Month.

1.4 **Time.** Unless otherwise stated, times in this Schedule are Eastern Time. Response and Resolution periods for Severity 1 and Severity 2 Incidents run continuously. Response and Resolution periods for Severity 3 and Severity 4 Incidents run only during the support hours stated in Section 10.1 of the Order Form.

## 2. AVAILABILITY

2.1 **Availability Commitment.** Lousisk shall ensure that the Availability of the Hosted Services in each Measurement Month is at least 99.9% monthly availability (the "**Availability Commitment**").

2.2 **Calculation.** "**Availability**" for a Measurement Month is calculated as a percentage as follows:

Availability = ((Total Minutes − Excluded Minutes − Downtime) ÷ (Total Minutes − Excluded Minutes)) × 100

Availability is calculated to two decimal places, rounded down.

2.3 **Downtime.** "**Downtime**" means the total number of minutes in a Measurement Month, other than Excluded Minutes, during which the Hosted Services, or any material function of them, are unavailable to Febeix and its Authorized Users or are so degraded as to be unusable for their intended purpose. A minute counts as Downtime if:

(a) Lousisk's external monitoring probes, which shall test the Hosted Services at least once each minute from at least two geographically separate locations in the United States, register a failure in at least two consecutive tests from more than one location; or

(b) Febeix reports to Lousisk support an unavailability or degradation of the Hosted Services that Lousisk confirms, acting reasonably, from its logs or monitoring data. In that case Downtime runs from the earlier of the time the unavailability or degradation began, as shown in those logs or data, and the time of Febeix's report.

Downtime ends when the Hosted Services are fully restored and Lousisk's monitoring probes register successful tests from all monitoring locations.

2.4 **Partial Unavailability.** If the Hosted Services are unavailable to some but not all Authorized Users or connected sites, the affected minutes count as Downtime in proportion to the number of affected Authorized Users or sites, as applicable, unless the unavailability affects more than twenty-five percent (25%) of them, in which case each affected minute counts as a full minute of Downtime.

2.5 **Monitoring.** Lousisk shall maintain the monitoring described in Section 2.3(a) throughout the Subscription Term and shall retain the monitoring data for at least twenty-four (24) months. Lousisk shall give Febeix read-only access to a real-time status page through the Hosted Services showing the current status of the Hosted Services and the history of Incidents and maintenance for at least the preceding ninety (90) days.

## 3. EXCLUSIONS

3.1 **Excluded Minutes.** The following minutes are Excluded Minutes and do not count as Downtime:

(a) Scheduled Maintenance, up to the limit in Section 3.2;

(b) unavailability caused by a force majeure event under Section 15.9 of the Agreement, other than an event that Lousisk's business continuity and disaster recovery plan under Section 5.7 of the Agreement was designed to address or should reasonably have addressed;

(c) unavailability caused by a failure of Febeix's network connectivity, Febeix Products or on-premises equipment that Febeix is responsible for under Section 5.6 of the Agreement, other than a failure caused by the Software, an Update or any act or omission of Lousisk or its subcontractors;

(d) unavailability caused by use of the Services by Febeix or an Authorized User in breach of Section 3.2 of the Agreement or other than in accordance with the Documentation; and

(e) a suspension properly made under Section 5.5 of the Agreement, for the period permitted by that Section.

3.2 **Scheduled Maintenance.** Scheduled Maintenance shall not exceed eight (8) hours in any Measurement Month or two (2) hours in any single maintenance window. Scheduled Maintenance in excess of those limits counts as Downtime. Lousisk shall publish a schedule of planned maintenance windows for each calendar quarter at least thirty (30) days before the start of that quarter. Each notice of Scheduled Maintenance under Section 5.4 of the Agreement shall state the expected start time, duration and impact.

3.3 **Emergency Maintenance.** Emergency Maintenance counts as Downtime unless it is required to address a vulnerability or threat that did not arise from Lousisk's failure to comply with the Agreement or the Data Processing Addendum, and Lousisk gives Febeix as much notice as is reasonably practicable. Excluded Emergency Maintenance shall not exceed four (4) hours in any Measurement Month. Any excess counts as Downtime.

3.4 **Burden.** Lousisk bears the burden of showing that any minute of unavailability is an Excluded Minute.

## 4. SERVICE CREDITS

4.1 **Availability Credits.** If Availability in any Measurement Month is less than the Availability Commitment, Lousisk shall credit Febeix the following percentage of the Monthly Fee:

| Availability in the Measurement Month | Service Credit (percentage of Monthly Fee) |
|---|---|
| Less than 99.9% but at least 99.5% | 5% |
| Less than 99.5% but at least 99.0% | 10% |
| Less than 99.0% but at least 98.0% | 20% |
| Less than 98.0% but at least 95.0% | 30% |
| Less than 95.0% | 50% |

4.2 **Support Credits.** If Lousisk fails to meet the Response target in Section 6.2 for a Severity 1 Incident, or the Resolution target in Section 6.2 for a Severity 1 Incident, Lousisk shall credit Febeix two percent (2%) of the Monthly Fee for each such failure. If Lousisk fails to meet the Response or Resolution target for a Severity 2 Incident, Lousisk shall credit Febeix one percent (1%) of the Monthly Fee for each such failure. Support credits for any Measurement Month shall not exceed fifteen percent (15%) of the Monthly Fee.

4.3 **Maximum Monthly Credit.** The total Service Credits under Sections 4.1 and 4.2 for any Measurement Month shall not exceed fifty percent (50%) of the Monthly Fee.

4.4 **Calculation and Application.** Lousisk shall calculate the Service Credits for each Measurement Month and state them in the monthly report under Section 8.1. Febeix is not required to request a Service Credit. Service Credits shall be applied and, where applicable, paid as provided in Section 6.6 of the Agreement, and shall be shown on the relevant invoice as required by Section 9.4 of the Order Form.

4.5 **Disputes.** If Febeix disputes Lousisk's calculation of Availability or of any Service Credit, Febeix shall notify Lousisk in writing within sixty (60) days after receipt of the monthly report, stating the basis of the dispute. Lousisk shall then provide the underlying monitoring data and logs within ten (10) Business Days, and the Parties' relationship managers shall try in good faith to resolve the dispute. Unresolved disputes may be escalated under Section 4.4 of the Agreement and Section 15.3 of the Agreement.

4.6 **Nature of Service Credits.** Service Credits have the nature and effect stated in Section 11.5 of the Agreement.

4.7 **Credits after Expiry.** Service Credits earned in the final Measurement Months of the Subscription Term, or during any transition period under Section 12.9 of the Agreement, shall be paid to Febeix within thirty (30) days after the end of the Measurement Month in which they are earned, as provided in Section 6.6 of the Agreement.

## 5. TERMINATION FOR SERVICE LEVEL FAILURE

5.1 **Chronic Failure.** A "**Chronic Service Level Failure**" occurs if:

(a) Availability is less than the Availability Commitment in any three (3) consecutive Measurement Months;

(b) Availability is less than the Availability Commitment in any four (4) Measurement Months within any rolling period of twelve (12) Measurement Months;

(c) Availability is less than 98.0% in any single Measurement Month; or

(d) Lousisk fails to meet the Resolution target for Severity 1 Incidents on three (3) or more occasions within any rolling period of six (6) Measurement Months.

5.2 **Termination Right.** On a Chronic Service Level Failure, Febeix may terminate the Order Form by written notice to Lousisk given within ninety (90) days after Febeix receives the monthly report for the Measurement Month in which the Chronic Service Level Failure occurs. The termination takes effect on the date stated in the notice, which shall be no earlier than the date of the notice and no later than one hundred eighty (180) days after it. This Section 5.2 is the termination right referred to in Section 12.5 of the Agreement.

5.3 **Effect.** If Febeix terminates the Order Form under Section 5.2:

(a) Lousisk shall refund to Febeix, within thirty (30) days after the effective date of termination, all prepaid Fees under the Order Form relating to the period after that date, together with any Service Credits accrued but not yet applied;

(b) Febeix may request transition assistance under Section 12.9 of the Agreement; and

(c) Section 12.8 of the Agreement applies.

5.4 **Other Rights.** The termination right in Section 5.2 is in addition to Febeix's rights under Section 12.3 of the Agreement. A Chronic Service Level Failure is a material breach for purposes of Section 12.3 of the Agreement only if it otherwise meets the requirements of that Section.

## 6. SUPPORT SERVICES

6.1 **Scope.** Lousisk shall provide the Support Services described in Section 4.3 of the Agreement through the support channels in Section 10.3 of the Order Form, during the support hours stated in Section 10.1 of the Order Form. Support Services cover the Software, all versions supported under Section 4.2 of the Agreement, and the Services.

6.2 **Response and Resolution Targets.** Lousisk shall meet the following targets for each Incident, measured from the time Febeix reports the Incident to Lousisk support, or from the time Lousisk detects the Incident through its monitoring, whichever is earlier:

| Severity Level | Response Target | Status Updates | Resolution Target |
|---|---|---|---|
| Severity 1 | 15 minutes | Every 30 minutes until Resolution | 4 hours |
| Severity 2 | 1 hour | Every 2 hours until Resolution | 12 hours |
| Severity 3 | 4 support hours | Daily | 5 Business Days |
| Severity 4 | 1 Business Day | Weekly | Next scheduled maintenance release, and in any event within 90 days |

6.3 **Permanent Correction.** Where Lousisk Resolves a Severity 1 or Severity 2 Incident by a workaround, Lousisk shall deliver a permanent correction within thirty (30) days after the Resolution for a Severity 1 Incident, and within sixty (60) days after the Resolution for a Severity 2 Incident, unless Febeix agrees in writing to a longer period. If the permanent correction requires an Update that changes the reconstruction model or intended use, Section 4.2 of the Agreement applies to that Update, and the permanent correction period is extended by the advance notice period required by that Section.

6.4 **Reporting an Incident.** Febeix's designated support contacts under Section 4.3 of the Agreement and Section 10.2 of the Order Form may report Incidents. Severity 1 and Severity 2 Incidents shall be reported by telephone, followed by a support portal ticket or email. Severity 3 and Severity 4 Incidents may be reported by support portal ticket or email. Each report shall include, to the extent known, a description of the Incident, the affected Febeix Products, sites and Software versions, and any error messages or logs available to Febeix.

6.5 **Continuous Effort.** For Severity 1 Incidents, Lousisk shall work continuously, twenty-four (24) hours a day, until Resolution, and shall assign engineers with the skills needed to diagnose and correct the Incident. For Severity 2 Incidents, Lousisk shall work continuously during the support hours applicable to them and shall use commercially reasonable efforts outside those hours.

6.6 **Escalation.** If a Severity 1 Incident is not Resolved within two (2) hours, or a Severity 2 Incident is not Resolved within eight (8) hours, Lousisk shall escalate it internally to its Vice President of Engineering and shall notify Febeix's relationship manager. Febeix may escalate any Incident under Section 4.4 of the Agreement once the applicable Resolution target has passed.

6.7 **Root Cause Analysis.** Within five (5) Business Days after Resolution of a Severity 1 Incident, and within ten (10) Business Days after Resolution of a Severity 2 Incident, Lousisk shall deliver to Febeix a written root cause analysis describing the Incident, its cause, its impact, the actions taken to Resolve it and the measures Lousisk will take to prevent recurrence. Where an Incident is also a Security Incident under the Data Processing Addendum, the Data Processing Addendum governs Lousisk's notification and reporting obligations for that Security Incident, and the root cause analysis under this Section 6.7 may be combined with any report required under the Data Processing Addendum.

6.8 **Regulatory Matters.** Where an Incident may relate to a complaint, adverse event or malfunction, Section 13.4 of the Agreement and the Quality Agreement apply in addition to this Schedule. Lousisk shall make available to Febeix any Incident records that Febeix reasonably requires for its complaint handling and reporting obligations.

## 7. SEVERITY LEVELS

7.1 **Classification.** Febeix shall assign an initial Severity Level when it reports an Incident, using the following definitions:

| Severity Level | Definition |
|---|---|
| Severity 1 (Critical) | The Software or a Service is unavailable or is producing incorrect, corrupted or clinically unreliable output at one or more sites, or an Incident prevents Febeix Products from completing patient examinations, or an Incident involves an actual or suspected compromise of the security of the Services, in each case with no workaround available |
| Severity 2 (High) | A material function of the Software or a Service is unavailable or seriously degraded, or a Severity 1 Incident for which a temporary workaround is available, where the workaround materially affects clinical workflow or throughput |
| Severity 3 (Medium) | A non-critical function of the Software or a Service is impaired, or performance is degraded, with limited impact on clinical workflow, or a workaround is available that does not materially affect clinical workflow |
| Severity 4 (Low) | A minor Incident, cosmetic defect, documentation error, or request for information or enhancement, with no material impact on use |

7.2 **Reclassification.** Lousisk may propose a different Severity Level, acting reasonably and with reasons, after its initial Response. The Severity Level assigned by Febeix applies unless Febeix agrees to the change. If the Parties cannot agree, the matter shall be escalated under Section 6.6, and the Severity Level assigned by Febeix applies in the meantime.

7.3 **Change in Circumstances.** Either Party may propose reclassification of an Incident if its impact changes. An Incident reclassified to a higher Severity Level is subject to the targets for the higher level from the time of reclassification, but the Response and Resolution time already elapsed counts toward those targets.

## 8. REPORTING AND REVIEW

8.1 **Monthly Reports.** Within ten (10) Business Days after the end of each Measurement Month, Lousisk shall deliver to Febeix's relationship manager a written service level report showing for that Measurement Month:

(a) Availability, with the calculation under Section 2.2, including total Downtime and each category of Excluded Minutes;

(b) each Incident of Severity 1 or Severity 2, with its Response and Resolution times and status;

(c) the number of Incidents of each Severity Level opened, Resolved and outstanding;

(d) each failure to meet a target in this Schedule;

(e) the Service Credits earned; and

(f) Scheduled Maintenance and Emergency Maintenance performed.

8.2 **Quarterly Business Reviews.** The written service performance report that Lousisk circulates under Section 10.6 of the Order Form shall summarize the information in the monthly reports for the quarter, identify trends, and describe any service improvement measures Lousisk has implemented or proposes. The relationship managers shall review that report at the quarterly business review.

8.3 **Service Improvement Plan.** If Lousisk fails to meet the Availability Commitment in any two (2) Measurement Months within any rolling period of six (6) Measurement Months, Lousisk shall, within fifteen (15) Business Days after Febeix's request, deliver a written service improvement plan describing the causes of the failures and the measures and timetable Lousisk will implement to prevent recurrence. Lousisk shall implement the plan and report on its progress at each subsequent quarterly business review until the Availability Commitment has been met for three (3) consecutive Measurement Months. Delivery or implementation of a service improvement plan does not affect Febeix's rights under Section 5.

8.4 **Records and Audit.** Lousisk shall keep accurate records of monitoring data, Incidents, maintenance and Service Credits for at least twenty-four (24) months. Not more than once in any twelve (12) month period, or at any time after a Chronic Service Level Failure, Febeix or an independent auditor appointed by Febeix and bound by confidentiality obligations may inspect those records on at least fifteen (15) Business Days' written notice, during normal business hours. If an inspection shows that Lousisk has understated Downtime or Service Credits, Lousisk shall promptly credit or pay the shortfall and, if the shortfall exceeds five percent (5%) of the Service Credits due for the period inspected, reimburse Febeix's reasonable costs of the inspection.

## 9. BUSINESS CONTINUITY

9.1 **Recovery Objectives.** The business continuity and disaster recovery plan maintained by Lousisk under Section 5.7 of the Agreement shall provide, for the Hosted Services, a recovery time objective of not more than four (4) hours and a recovery point objective of not more than one (1) hour, using the secondary facility identified in Section 6.4 of the Order Form.

9.2 **Testing.** Lousisk shall test failover to the secondary facility at least annually and shall give Febeix a written summary of the results, including any failure to meet the recovery objectives in Section 9.1 and the corrective measures taken, within thirty (30) days after each test. Failover tests shall be performed as Scheduled Maintenance.

9.3 **Invocation.** Lousisk shall notify Febeix within one (1) hour after invoking its disaster recovery plan, and shall provide status updates at least every two (2) hours until normal operations have been restored at the primary facility or a replacement facility meeting the requirements of Section 6.4 of the Order Form.

## 10. FEBEIX OBLIGATIONS

10.1 **Cooperation.** Febeix shall provide reasonable cooperation in the diagnosis and Resolution of Incidents, including access to relevant logs and Febeix Products, and shall make its designated support contacts reasonably available. Where Lousisk is delayed in meeting a Resolution target because Febeix has failed to provide cooperation that Lousisk has requested in writing and that is reasonably necessary for Resolution, the period of delay is excluded from the Resolution time for that Incident.

10.2 **First-Tier Support.** Febeix shall provide first-tier support to its healthcare provider customers as provided in Section 4.3 of the Agreement and shall carry out reasonable initial triage before reporting an Incident, except that Febeix may report a suspected Severity 1 Incident immediately.

## 11. CHANGES TO THIS SCHEDULE

11.1 **No Reduction.** Lousisk shall not change its monitoring methods, support processes or support channels in a manner that reduces the service levels, Service Credits or other protections in this Schedule.

11.2 **Annual Review.** At the quarterly business review held closest to each anniversary of the Schedule Effective Date, the Parties shall review this Schedule in good faith to consider whether any change is appropriate in light of Febeix's use of the Services and Lousisk's operating experience.

11.3 **Amendment.** This Schedule may be amended only by a written instrument that references this Schedule and is signed by authorized representatives of both Parties.

## 12. GENERAL

12.1 **Governing Terms.** The terms of the Agreement, including Sections 8 (Confidentiality), 11 (Limitation of Liability), 12 (Term and Termination) and 15 (General), apply to this Schedule.

12.2 **Term.** This Schedule begins on the Schedule Effective Date and remains in effect for the Subscription Term of the Order Form and during any period in which Lousisk provides Services under Section 12.8 or Section 12.9 of the Agreement.

12.3 **Notices.** Operational communications under this Schedule, including Incident reports, status updates and monthly reports, may be given through the support channels and contacts identified in Sections 10.3 and 12 of the Order Form. Notices of termination under Section 5.2 and notices of dispute under Section 4.5 shall be given in accordance with Section 15.5 of the Agreement.

12.4 **Confidentiality.** Monthly reports, root cause analyses, service improvement plans and business continuity test results provided under this Schedule are Confidential Information of Lousisk, except that Febeix may disclose them to its healthcare provider customers and regulatory authorities to the extent reasonably necessary for patient safety, complaint handling or regulatory compliance.

12.5 **Counterparts; Electronic Signatures.** This Schedule may be executed in counterparts, each of which is an original and all of which together constitute one instrument. Signatures delivered by electronic means, including PDF and recognized electronic-signature platforms, are binding as originals.

12.6 **Authority.** Each individual signing this Schedule represents that he or she is authorized to sign it on behalf of the Party for which he or she signs.

---

IN WITNESS WHEREOF, the Parties have caused this Schedule to be executed by their duly authorized representatives as of the Schedule Effective Date.

**LOUSISK ANALYTICS CORP.**

By: ______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 2, 2026

**FEBEIX MEDICAL IMAGING, INC.**

By: ______________________________
Name: Margaret L. Hensley
Title: President and Chief Executive Officer
Date: March 2, 2026