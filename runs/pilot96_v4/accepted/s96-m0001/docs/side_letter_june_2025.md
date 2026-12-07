**MEINAX PRACTICE SOFTWARE, INC.**
4100 Congress Avenue, Suite 900
Austin, Texas 78701

June 16, 2025

**BY EMAIL AND OVERNIGHT COURIER**

Gusux Dental Group, LLC
275 Madison Avenue, 14th Floor
New York, New York 10016
Attention: Chief Operating Officer
Email: contracts@gusuxdental.com

With a copy to:
Privacy Officer, Gusux Dental Group, LLC
Email: privacy@gusuxdental.com

**Re: Side Letter on Data Protection – Software License Agreement dated January 15, 2024**

Dear Dr. Varga:

This letter (this "**Side Letter**") is entered into by Meinax Practice Software, Inc. ("**Licensor**") and Gusux Dental Group, LLC ("**Licensee**"). It concerns the Software License Agreement between Licensor and Licensee dated January 15, 2024 (the "**Agreement**") and the Data Processing Addendum and Business Associate Agreement between the same parties dated January 15, 2024 (the "**Data Processing Addendum**"). It records the further data protection terms the Parties have agreed following Licensee's 2025 assessment of Licensor's security program. Capitalized terms used but not defined in this Side Letter have the meanings given in the Agreement or, where applicable, the Data Processing Addendum.

## 1. BACKGROUND AND PURPOSE

1.1 **Licensee Assessment.** In March and April 2025, Licensee conducted an assessment of Licensor's compliance with the Data Processing Addendum under Section 9.4 of the Data Processing Addendum. The assessment consisted of document review and interviews with Licensor's information security, engineering and support personnel. It was carried out by Licensee's compliance team with the assistance of an independent third-party assessor bound by confidentiality obligations.

1.2 **Assessment Findings.** The assessment did not identify any material breach of the Data Processing Addendum. Licensee's assessor made several recommendations relating to incident response readiness, backup resilience, security reporting and privileged access management. Licensor has reviewed those recommendations and has agreed to adopt the commitments set out in Sections 3 through 7 of this Side Letter.

1.3 **Commercial Discussions.** In the course of those discussions, the Parties also discussed the allocation of risk for claims relating to Licensee Data, given the expansion of Licensor's commitments under this Side Letter. They have agreed the liability terms set out in Section 2.

1.4 **Form of Instrument.** The Parties intend this Side Letter to be a written instrument that refers to the Agreement and is signed by authorized representatives of both Parties, as required by Section 16.3 of the Agreement. The Parties also intend this Side Letter to be an amendment to the Data Processing Addendum made in accordance with Section 12.2 of the Data Processing Addendum.

## 2. SUPPLEMENTAL CAP FOR DATA PROTECTION CLAIMS

2.1 **Supplemental Cap.** Licensor's aggregate liability for all claims arising out of or relating to the Data Processing Addendum, whether in contract, tort (including negligence), strict liability or otherwise, shall not exceed a supplemental cap of $750,000 (the "**Supplemental Cap**").

2.2 **Separate Amount.** The Supplemental Cap is separate from, and in addition to, the limitation in Section 11.2 of the Agreement. Amounts paid by Licensor for claims subject to the Supplemental Cap shall not reduce the amount available under Section 11.2 of the Agreement for other claims. Amounts paid by Licensor for other claims under Section 11.2 of the Agreement shall not reduce the Supplemental Cap.

2.3 **Aggregation.** The Supplemental Cap applies in the aggregate to all claims within Section 2.1 arising during the Term and the Data Retrieval Period, regardless of the number of claims, Security Incidents or Breaches. It does not reset or renew at the start of any contract year or Renewal Term.

2.4 **Calculation.** For purposes of the Supplemental Cap, amounts paid by Licensor include amounts paid directly to Licensee and amounts paid on Licensee's behalf at Licensee's written direction. Amounts paid by Licensor's insurers on Licensor's behalf count toward the Supplemental Cap to the same extent as if Licensor had paid them directly.

2.5 **Allocation of Risk.** The Parties acknowledge that the Fees and the commitments in this Side Letter reflect the allocation of risk in this Section 2, and that this Section 2 forms part of the bargain between them as described in Section 11.4 of the Agreement.

## 3. ENHANCED SECURITY COMMITMENTS

3.1 **HITRUST Certification.** Licensor shall use commercially reasonable efforts to achieve HITRUST CSF r2 certification for the systems used to provide the Platform by December 31, 2026. Licensor shall report its progress toward certification to Licensee at each semi-annual Data Protection Review under Section 8.2. Once certification is achieved, Licensor shall maintain it, or an equivalent certification reasonably acceptable to Licensee, for the remainder of the Term. Licensor shall provide the certification letter to Licensee on request, subject to Section 9 of the Agreement. This certification is in addition to the SOC 2 Type II report that Licensor maintains under Section 8.5 of the Agreement.

3.2 **Penetration Testing.** As part of the vulnerability management required by Section 8.3(d) of the Agreement, Licensor shall engage an independent third party to perform a penetration test of the Platform's external-facing applications and APIs at least annually. Within thirty (30) days after receiving the final report, Licensor shall provide Licensee with an executive summary of the findings. The summary shall state the number of findings by severity and the status of remediation.

3.3 **Remediation Timelines.** Licensor shall remediate vulnerabilities identified by penetration testing, internal scanning or responsible disclosure that affect systems storing or processing Licensee Data within the following periods, measured from the date Licensor validates the vulnerability:

| Severity (CVSS v3.1 Base Score) | Remediation Period |
|---|---|
| Critical (9.0–10.0) | 15 days |
| High (7.0–8.9) | 30 days |
| Medium (4.0–6.9) | 90 days |
| Low (0.1–3.9) | Next scheduled release cycle, and in any event within 180 days |

Where a remediation cannot reasonably be completed within the applicable period, Licensor shall implement compensating controls within that period. Licensor shall notify Licensee's Privacy Officer of the vulnerability, the compensating controls and the expected remediation date.

3.4 **Endpoint Protection.** Licensor shall maintain endpoint detection and response tooling on all Licensor-managed workstations and servers that can access Licensee Data. Alerts from that tooling shall be monitored twenty-four (24) hours a day, seven (7) days a week by Licensor's security operations function or a managed security service provider engaged as a Subprocessor where it has access to PHI.

3.5 **Secure Configuration.** Licensor shall maintain documented secure configuration baselines, aligned with CIS Benchmarks or an equivalent industry standard, for the operating systems, databases and cloud services used to provide the Platform. Licensor shall review those baselines at least annually.

3.6 **Email Security.** Licensor shall maintain SPF, DKIM and DMARC records with an enforcement policy of "quarantine" or "reject" for all domains used to send email to Licensee, its Authorized Users or patients of Licensee. This includes appointment reminders sent through the Patient Communications module.

## 4. SECURITY INCIDENT RESPONSE READINESS

4.1 **Incident Response Plan.** Licensor shall maintain a written incident response plan covering the identification, containment, eradication, recovery and post-incident review of Security Incidents. Licensor shall review and update the plan at least annually and after any Security Incident involving Licensee Data. On request, Licensor shall provide Licensee with a summary of the plan describing its structure, roles and escalation paths.

4.2 **Tabletop Exercises.** Licensor shall conduct at least one tabletop exercise of its incident response plan each calendar year. At least one exercise every two years shall use a ransomware scenario affecting the Platform's production environment. Licensor shall invite Licensee's Privacy Officer and up to two other Licensee representatives to observe or take part in one exercise each calendar year. Within thirty (30) days after each exercise, Licensor shall share with Licensee a summary of the lessons learned and any resulting changes to the plan.

4.3 **Designated Incident Contacts.** Each Party shall designate a primary and a secondary incident contact who can be reached twenty-four (24) hours a day, seven (7) days a week. Each Party shall keep its designations current by written notice to the other. Licensor's initial designations are its Chief Information Security Officer (primary) and its Director of Security Operations (secondary). Licensee's initial designations are its Privacy Officer (primary) and its Director of Information Technology (secondary).

4.4 **Status Updates.** After notifying Licensee of a Security Incident or Breach under Section 6 of the Data Processing Addendum, Licensor shall give Licensee's incident contacts status updates at least once every twenty-four (24) hours until containment, and at least weekly afterward until Licensor completes its investigation. Licensor shall promptly supplement its notice as further information becomes available, as contemplated by Section 6.3 of the Data Processing Addendum.

4.5 **Post-Incident Report.** Within thirty (30) days after containment of any Security Incident or Breach that affects Licensee Data, Licensor shall provide Licensee with a written post-incident report. The report shall describe the root cause, the timeline of events, the Licensee Data and Licensed Locations affected, and the corrective and preventive actions Licensor has taken or will take. Corrective and preventive actions affecting the Platform shall also be tracked under the procedures in the Quality Agreement.

## 5. BACKUP AND RANSOMWARE RESILIENCE

5.1 **Immutable Backups.** In addition to the backups required by Section 8.7 of the Agreement, Licensor shall keep at least one copy of each daily backup of Licensee Data in immutable storage. That copy shall be logically separated from the production environment and protected against deletion or modification for at least thirty (30) days, including by Licensor administrators.

5.2 **Backup Restoration Testing.** Licensor shall test restoration of Licensee Data from backup at least quarterly. At least one test each year shall consist of a full restoration of a representative production database and associated image store to an isolated environment. On request, Licensor shall confirm to Licensee in writing the date and outcome of the most recent restoration test.

5.3 **Clinical Continuity Access.** Licensor shall maintain a read-only continuity capability that would allow Authorized Users at each Licensed Location to view each patient's schedule for the current and following business day, medical history alerts, allergy and medication lists, and most recent treatment notes during an extended outage of the production environment. Licensor shall describe the continuity capability in the Documentation and shall demonstrate it to Licensee at least once each calendar year.

5.4 **Separation of Administrative Credentials.** Licensor shall ensure that administrative credentials for its backup systems are separate from administrative credentials for the production environment. Licensor shall require phishing-resistant multi-factor authentication for all administrative access to backup systems.

## 6. SECURITY REPORTING AND TRANSPARENCY

6.1 **Quarterly Security Summary.** Within thirty (30) days after the end of each calendar quarter, Licensor shall provide Licensee's Privacy Officer with a written security summary for that quarter. Each summary shall include:

(a) the number of Security Incidents affecting Licensee Data, other than the unsuccessful attempts described in Section 6.1 of the Data Processing Addendum, and their status;

(b) the number of open vulnerabilities affecting systems that store or process Licensee Data, by severity, and any that have exceeded the remediation periods in Section 3.3;

(c) the results of the quarterly access reviews required by Section 4.5 of the Data Processing Addendum, including the number of access rights revoked;

(d) the dates and outcomes of backup restoration tests performed during the quarter; and

(e) any material changes to Licensor's information security program, hosting architecture or Subprocessors during the quarter.

6.2 **Audit Log Exports.** At Licensee's request, made no more than once per calendar month, Licensor shall provide Licensee with an export of the audit logs maintained under Section 4.7 of the Data Processing Addendum for a specified Licensed Location or period. The export shall be in CSV or another machine-readable format reasonably requested by Licensee, at no additional charge.

6.3 **Regulatory Change Updates.** Licensor shall inform Licensee in writing, at least annually, of any change in HIPAA or State Privacy Laws that Licensor has identified as requiring a material change to the Platform or to Licensor's processing of Licensee Data. The update shall state the steps Licensor plans to take in response. This Section 6.3 does not affect the Parties' obligation under Section 12.2 of the Data Processing Addendum to negotiate in good faith any amendment required by changes in law.

6.4 **Confidentiality of Reports.** All reports, summaries and other materials that Licensor provides under this Side Letter are Licensor's Confidential Information and are subject to Section 9 of the Agreement. Licensee may share them with its auditors, regulators, insurers and professional advisers who need to know them and who are bound by confidentiality obligations at least as protective as those in Section 9 of the Agreement.

## 7. PERSONNEL AND PRIVILEGED ACCESS

7.1 **Privileged Access Management.** Licensor shall manage all privileged access to production systems that store or process Licensee Data through a privileged access management solution. That solution shall provide just-in-time access, session recording for production database access and automatic credential rotation.

7.2 **Support Access to Licensee Data.** Licensor's Support Services personnel may access Licensee Data within the Platform only in response to a support ticket opened by an Authorized User, or as necessary to investigate a Security Incident or Platform defect. Each access event shall be associated with the relevant ticket or investigation reference and shall be recorded in the audit logs maintained under Section 4.7 of the Data Processing Addendum.

7.3 **Annual Training Content.** The annual HIPAA privacy and security training required by Section 4.4(c) of the Data Processing Addendum shall include modules on phishing and social engineering, the handling of diagnostic images and radiographs, and the reporting of suspected Security Incidents. Licensor shall maintain records of completion for each person with access to PHI and shall confirm completion rates to Licensee on request.

7.4 **Offboarding.** Licensor shall revoke all access to Licensee Data for any employee or contractor no later than the end of that person's last day of engagement, or immediately on any involuntary termination.

## 8. DATA PROTECTION GOVERNANCE

8.1 **Data Protection Leads.** Each Party shall designate a data protection lead responsible for coordinating its performance of this Side Letter and the Data Processing Addendum. Licensor's initial data protection lead is its Chief Information Security Officer. Licensee's initial data protection lead is its Privacy Officer.

8.2 **Semi-Annual Data Protection Review.** The data protection leads, together with other personnel each Party considers appropriate, shall meet at least twice each calendar year, in person or by video conference (each, a "**Data Protection Review**"). Each Data Protection Review shall cover the quarterly security summaries delivered since the previous review, the status of HITRUST certification under Section 3.1, open remediation items, planned changes to the Platform's hosting or security architecture, and any concerns raised by either Party. Data Protection Reviews are separate from, and do not replace, the quality reviews required by the Quality Agreement or the customer success reviews described in the Order Form.

8.3 **Minutes.** Licensor shall prepare written minutes of each Data Protection Review and circulate them to Licensee within ten (10) business days after the meeting. The minutes shall record the action items agreed and the persons responsible for them.

8.4 **Licensee Cooperation.** Licensee shall give Licensor reasonable cooperation in connection with this Side Letter. This includes timely designation of its contacts, attendance at Data Protection Reviews and participation in tabletop exercises to which it is invited.

## 9. INSURANCE CONFIRMATION

9.1 **Confirmation of Coverage.** Licensor confirms that, as of the date of this Side Letter, it maintains the cyber liability and network security and privacy liability insurance required by Section 15.1(c) of the Agreement, with limits of at least $5,000,000 per claim and in the aggregate. Licensor further confirms that it maintains the technology errors and omissions liability insurance required by Section 15.1(b) of the Agreement, with limits of at least $5,000,000 per claim and in the aggregate.

9.2 **Updated Certificate.** Within fifteen (15) business days after the date of this Side Letter, Licensor shall deliver to Licensee an updated certificate of insurance evidencing the coverage required by Section 15.1 of the Agreement, as provided in Section 15.2 of the Agreement.

9.3 **Renewal Notice.** Within fifteen (15) business days after each renewal of the policies described in Section 9.1, Licensor shall provide Licensee with an updated certificate of insurance evidencing the renewed coverage.

## 10. COSTS

10.1 **No Additional Fees.** Licensor shall perform its obligations under Sections 3 through 9 of this Side Letter at no additional charge to Licensee. Those obligations are covered by the Annual License Fee set out in the Order Form.

10.2 **Licensee Costs.** Each Party shall bear its own costs of participating in Data Protection Reviews and tabletop exercises, including any travel costs.

## 11. EFFECT OF SIDE LETTER

11.1 **Amendment.** This Side Letter forms part of and amends the Agreement, and is incorporated into the Agreement, with effect from the date of countersignature by Licensee set out below. To the extent this Side Letter relates to the processing of Licensee Data, it also forms part of and amends the Data Processing Addendum.

11.2 **Continuation.** Except as expressly amended by this Side Letter, the Agreement and the Data Processing Addendum remain unchanged and in full force and effect. References in the Agreement to "this Agreement," and in the Data Processing Addendum to "this DPA," shall be read as references to those documents as amended by this Side Letter.

11.3 **Term.** The commitments in Sections 3 through 9 of this Side Letter apply for the remainder of the Term and, to the extent they relate to Licensee Data that Licensor continues to hold, for the Data Retrieval Period.

11.4 **Notices.** Notices under this Side Letter shall be given in accordance with Section 16.2 of the Agreement. Communications under Sections 4.3 and 4.4 of this Side Letter may also be given by telephone and email to the designated incident contacts.

11.5 **Counterparts; Electronic Signatures.** This Side Letter may be executed in counterparts and by electronic signature in accordance with Section 16.13 of the Agreement.

11.6 **Confidentiality.** The terms of this Side Letter are the Confidential Information of both Parties and are subject to Section 9 of the Agreement.

11.7 **Authority.** Each individual signing this Side Letter represents that he or she is authorized to sign it on behalf of the Party for which he or she signs.

If this Side Letter accurately records our agreement, please countersign it where indicated below and return a fully executed copy to legal@meinax.com.

We appreciate the constructive approach Licensee's compliance team took during the 2025 assessment. We look forward to continuing to work with you.

Sincerely,

**MEINAX PRACTICE SOFTWARE, INC.**

By: ______________________________
Name: Marcus D. Hale
Title: Chief Financial Officer
Date: June 16, 2025

---

**ACKNOWLEDGED AND AGREED:**

**GUSUX DENTAL GROUP, LLC**

By: ______________________________
Name: Dr. Elena R. Varga
Title: Chief Executive Officer
Date: June 20, 2025