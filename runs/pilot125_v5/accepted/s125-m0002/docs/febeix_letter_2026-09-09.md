**FEBEIX MEDICAL IMAGING, INC.**
2250 Corporate Ridge Parkway
Waukesha, Wisconsin 53186

Office of the Chief Legal Officer

September 9, 2026

**BY EMAIL (legal@lousisk.com) AND OVERNIGHT COURIER**

Lousisk Analytics Corp.
410 Harborview Drive, Suite 1200
Boston, Massachusetts 02210
Attention: General Counsel

With copies by email to:
Thomas J. Brennan, Project Lead (t.brennan@lousisk.com)
Priya N. Varadarajan, Relationship Manager (p.varadarajan@lousisk.com)

**Re: Statement of Work No. 001 (LAC-FMI-SOW-001), Integration of Software with Febeix Products and Deployment of the Cloud Reconstruction Service, under the Software License Agreement dated March 2, 2026: Rejection of the Cloud Reconstruction Service Deployment**

Dear Counsel:

## 1. Background

1.1 We write on behalf of Febeix Medical Imaging, Inc. ("**Febeix**") about the Software License Agreement between Lousisk Analytics Corp. ("**Lousisk**") and Febeix dated March 2, 2026 (the "**Agreement**"), Order Form No. 001 (LAC-FMI-OF-001) (the "**Order Form**") and Statement of Work No. 001 (LAC-FMI-SOW-001) (the "**Statement of Work**"). Capitalized terms used but not defined in this letter have the meanings given in the Agreement, the Order Form or the Statement of Work, as applicable.

1.2 This letter responds to Lousisk's Go-Live Notice dated August 14, 2026, which Mr. Brennan delivered by email to Febeix's Project Lead, Elena M. Castellano, with a copy to Febeix's Relationship Manager, Gregory A. Lindqvist (the "**Go-Live Notice**"). The Go-Live Notice states that the Cloud Reconstruction Service Deployment is ready for production clinical use at the Pilot Sites. It attaches a validation summary report, version 1.3 (the "**Validation Summary Report**"), which reports that each Acceptance Criterion in Appendix A to the Statement of Work was met during the Validation Period at each of Lakeshore Regional Medical Center, Prairie Valley Imaging Associates and Saint Brendan University Hospital.

## 2. Rejection

2.1 Under Section 5.3 of the Statement of Work, Febeix rejects the Cloud Reconstruction Service Deployment that is the subject of the Go-Live Notice.

2.2 Febeix has reviewed the Validation Summary Report together with the test logs, latency measurements, availability records and image quality comparison data that Lousisk made available under Section 5.1(c) of the Statement of Work. It has also reviewed the results of its own observation of, and participation in, the testing. On that basis, Febeix considers that Acceptance Criteria A-1, A-3, A-5, A-7, A-9 and A-10 in Appendix A to the Statement of Work have not been met. Section 3 of this letter identifies each of these criteria and explains, in reasonable detail, why Febeix considers it unmet.

2.3 This letter is the rejection notice for purposes of Section 5.3 of the Statement of Work. A copy is also being delivered to the address for notices in Section 15.5 of the Agreement.

## 3. Acceptance Criteria Not Met

3.1 **Criterion A-1: Reconstruction latency (CT).** Criterion A-1 requires a 95th percentile end-to-end time of no more than 45 seconds, from transmission of raw data to receipt of the reconstructed series, for a standard chest/abdomen/pelvis protocol.

(a) The Validation Summary Report states a 95th percentile CT latency of 41.8 seconds across all Pilot Sites. That figure is calculated after excluding 312 requests that the report classifies as "network-attributable outliers." Neither the Validation Summary Report nor the underlying logs identify any network fault at a Pilot Site that would explain those requests. The excluded requests are concentrated in the late-afternoon peak period at Saint Brendan University Hospital, when all three connected Aurex units were transmitting at the same time.

(b) Febeix has recalculated the 95th percentile from Lousisk's own request logs without that exclusion. The result is 58.6 seconds across all Pilot Sites and 71.2 seconds at Saint Brendan University Hospital. Appendix A provides for the criterion to be measured across all Febeix Products connected at the Pilot Sites. It does not provide for the exclusion of requests that Lousisk considers to be outliers.

(c) The Aurex 256 Spectral units at Saint Brendan University Hospital also recorded a 95th percentile latency of 64.9 seconds for spectral chest/abdomen/pelvis series, even when the excluded requests are disregarded. The Validation Summary Report does not report spectral series separately.

3.2 **Criterion A-3: Request success rate.** Criterion A-3 requires at least 99.5% of reconstruction requests to be completed without error or timeout.

(a) The Validation Summary Report states a success rate of 99.61%. It reaches that figure by treating as successful any request that was completed after one or more automatic retries by the Febeix Product connectivity module. The request logs show that 1.34% of initial requests ended in an HTTP 503 response or a gateway timeout. A further 0.21% of requests failed on every retry and were completed only by on-device reconstruction.

(b) Febeix does not accept that a request completed by on-device fallback was completed by the Cloud Reconstruction Service without error or timeout. On Lousisk's own data, excluding those fallback completions alone gives a success rate of 98.73% across all Pilot Sites. The failures are not evenly spread. Prairie Valley Imaging Associates recorded a success rate of 97.9% on the days between July 27 and July 31, 2026, when Lousisk's incident records show that the production environment was being re-scaled.

3.3 **Criterion A-5: Image fidelity.** Criterion A-5 requires that there be no reconstruction artifacts classified as clinically significant by the reviewing radiologists under Criterion A-4.

(a) Three board-certified radiologists designated by Febeix carried out the blinded review under Criterion A-4. They reviewed 62 paired CT studies and 54 paired MRI studies. In four of the MRI studies they identified artifacts in the cloud-reconstructed series that were not present in the matching on-device series, and classified them as clinically significant. All four were knee studies acquired on the Meridian 3.0T unit at Saint Brendan University Hospital using the accelerated proton-density fat-suppressed sequence:

(i) in two studies, a band-like signal discontinuity across the posterior horn of the medial meniscus that both reviewing radiologists considered could mimic or obscure a meniscal tear;

(ii) in one study, loss of the cartilage-bone interface over the lateral femoral condyle across four consecutive slices; and

(iii) in one study, a ghosting artifact overlying the anterior cruciate ligament.

(b) In addition, the reviewing radiologists identified, in two CT studies from Lakeshore Regional Medical Center, a smoothing effect at the margins of sub-centimeter hepatic lesions in the cloud-reconstructed series. In one of those studies a lesion visible on the on-device series could not be identified at all. One of the three reviewers classified this finding as clinically significant. The other two classified it as requiring further evaluation before a classification could be made.

(c) The Validation Summary Report states that "no clinically significant artifacts were reported." The radiologists' findings were posted to the shared project workspace on August 11, 2026. They do not appear in the list of known defects in the Go-Live Notice, which Section 5.2(c) of the Statement of Work requires.

(d) Febeix's analysis indicates that the cloud-reconstructed MRI series at Saint Brendan University Hospital were produced by MR Engine model version 3.1.4. The on-device series were produced by version 3.1.2, the version reflected in the integration design specification approved at Milestone 3. Febeix has received no notice under Section 4.2 of the Agreement, or under Section 5.2 or Section 5.3 of the Quality Agreement, of any change in the model version serving the Cloud Reconstruction Service, and it has not confirmed any such change. Please explain promptly why version 3.1.4 was serving Febeix Products in the production environment.

3.4 **Criterion A-7: Fallback.** Criterion A-7 requires automatic fallback to on-device reconstruction within 10 seconds when the Cloud Reconstruction Service is unreachable, verified by at least three induced-failure tests per Pilot Site.

(a) The Validation Summary Report records three induced-failure tests at each Pilot Site. It reports fallback times of between 4.2 and 8.9 seconds in every test.

(b) At Prairie Valley Imaging Associates, one of the three tests recorded in the report was a repeat of a test run on July 22, 2026, in which the Aurex 128 unit did not fall back. The examination queue on that unit stalled until a Febeix field service engineer restarted the reconstruction service on the console 3 minutes and 41 seconds later. The July 22 test is recorded in the project test log, but not in the Validation Summary Report. Febeix does not accept that a failed induced-failure test can be replaced by a later successful test without first identifying and correcting the cause of the failure.

(c) At Lakeshore Regional Medical Center, the induced-failure test on the Meridian 1.5T unit recorded a fallback time of 14.6 seconds in the console log. The Validation Summary Report records 8.9 seconds. Lousisk appears to have measured from the point at which the connectivity module recorded the connection failure, rather than from the point at which the Cloud Reconstruction Service became unreachable, which Criterion A-7 requires.

(d) No induced-failure test was performed on the Vantis Advanced Workstation at any Pilot Site. The Vantis Advanced Workstation is a Febeix Product platform listed in Appendix B to the Statement of Work and is connected to the Cloud Reconstruction Service at Saint Brendan University Hospital.

3.5 **Criterion A-9: Audit logging.** Criterion A-9 requires complete audit logs of reconstruction requests, user access and administrative actions, available to Febeix through the Hosted Services.

(a) The audit log export available to Febeix through the image archive portal does not include any administrative actions taken in the production environment between July 14 and July 31, 2026. Lousisk's incident records show that its personnel made configuration changes to the production environment during that period, including the re-scaling described in paragraph 3.2(b) and, it appears, the model version change described in paragraph 3.3(d).

(b) The reconstruction request log does not record the model version or inference engine version used for each request. Without that information Febeix cannot trace any individual cloud-reconstructed series to the model that produced it, as Section 12.3 of the Quality Agreement requires.

3.6 **Criterion A-10: Documentation.** Criterion A-10 requires delivery of updated Documentation for the deployed configuration, including the site configuration record for each Pilot Site.

(a) Febeix has received site configuration records for Prairie Valley Imaging Associates and Saint Brendan University Hospital. It has not received a site configuration record for Lakeshore Regional Medical Center.

(b) The site configuration record for Saint Brendan University Hospital identifies MR Engine model version 3.1.2 as the deployed version. As set out in paragraph 3.3(d), the cloud-reconstructed series at that site were produced by version 3.1.4.

(c) The updated integration guide delivered with the Go-Live Notice does not describe the retry behavior of the Febeix Product connectivity module discussed in paragraph 3.2(a), or the conditions under which that module triggers fallback.

3.7 **Other criteria.** Febeix does not reject the Cloud Reconstruction Service Deployment on the basis of Criteria A-2, A-4 (other than as it relates to A-5), A-6 or A-8. Febeix reserves the right to rely on any non-conformity with those criteria that appears from information not yet made available to it, including information requested in Section 6 of this letter.

## 4. Correction and Resubmission

4.1 Under Section 5.4(a) of the Statement of Work, Febeix requests that Lousisk deliver a written correction plan addressing each non-conformity identified in Section 3 within five (5) Business Days after receipt of this letter. The correction plan should, at a minimum:

(a) identify the root cause of each non-conformity;

(b) describe the corrective action proposed, including any change to the production environment capacity, the connectivity module or the model version serving Febeix Products;

(c) identify the portion of the Validation Period that Lousisk proposes to repeat at each Pilot Site to demonstrate the correction, under Section 5.4(b) of the Statement of Work; and

(d) state the date on which Lousisk expects to deliver a new Go-Live Notice under Section 5.4(c) of the Statement of Work.

4.2 Febeix expects the repeated validation to include, at a minimum:

(a) latency and success-rate measurement across all reconstruction requests from all connected Febeix Products, without exclusions other than those Febeix agrees in writing in advance;

(b) a further blinded radiologist review of not less than 50 paired MRI knee studies from the Meridian 3.0T unit at Saint Brendan University Hospital, using the model version that Lousisk proposes to deploy in production; and

(c) induced-failure tests on every Febeix Product platform connected at each Pilot Site, including the Vantis Advanced Workstation, with fallback time measured from the point at which the Cloud Reconstruction Service becomes unreachable.

4.3 Febeix's Project Lead and quality personnel will be available to meet with Mr. Brennan and Lousisk's Key Personnel to review the correction plan. Febeix asks that the steering committee under Section 7.3 of the Statement of Work convene within ten (10) Business Days after Lousisk delivers the correction plan.

## 5. Interim Clinical Use

5.1 Pending correction, Febeix has instructed each Pilot Site to continue using on-device reconstruction for all clinical diagnosis. Cloud-reconstructed MRI knee series from the Meridian 3.0T unit at Saint Brendan University Hospital must not be used for clinical purposes under any circumstances. The Pilot Sites may continue to send reconstruction requests to the Cloud Reconstruction Service in parallel, so that further performance data can be collected.

5.2 As Section 5.6 of the Statement of Work provides, any use of the Cloud Reconstruction Service in production by Febeix or the Pilot Sites pending correction does not constitute Acceptance. In particular, the transmission of reconstruction requests by Febeix Products at the Pilot Sites since the date of the Go-Live Notice does not constitute Acceptance.

5.3 Febeix is treating the artifacts described in paragraph 3.3 as a matter that may relate to the Software for purposes of Section 13.4 of the Agreement and Section 7 of the Quality Agreement. Febeix's Manager, Complaint Handling and Vigilance, Mei-Lin Ostrowski, will send a separate notice and investigation request to Lousisk's Quality Contacts under Sections 7.2 and 7.4 of the Quality Agreement. Febeix also asks Lousisk to confirm whether it has identified a Nonconformance in the Cloud Reconstruction Service that it is required to notify under Section 10.1 of the Quality Agreement.

5.4 To Febeix's knowledge, no patient has been diagnosed or treated on the basis of a cloud-reconstructed series showing the artifacts described in paragraph 3.3. Febeix is confirming this with each Pilot Site and will inform Lousisk's Quality Contacts if it learns otherwise.

## 6. Information Requested

6.1 To allow Febeix to evaluate the correction plan, and in accordance with Section 5.1(c) of the Statement of Work and Sections 7.4 and 12.4 of the Quality Agreement, Febeix requests that Lousisk provide the following within ten (10) Business Days after receipt of this letter:

(a) the complete request-level logs for all reconstruction requests from Febeix Products during the Validation Period and since the date of the Go-Live Notice, including timestamps, response codes, retry counts, model version and inference engine version for each request;

(b) Lousisk's criteria for classifying any request as a "network-attributable outlier," and the data on which Lousisk relied in classifying the 312 requests described in paragraph 3.1(a);

(c) the change control records for every change made to the production environment of the Cloud Reconstruction Service between June 1, 2026 and the date of this letter, including any change in the model version serving Febeix Products;

(d) Lousisk's records of the July 22, 2026 induced-failure test at Prairie Valley Imaging Associates, including any root cause analysis;

(e) the verification and validation records for MR Engine model version 3.1.4, including the test data sets used and their acquisition characteristics, to the extent required by Section 4.3 of the Quality Agreement; and

(f) the missing site configuration record for Lakeshore Regional Medical Center.

6.2 Any of the information requested in this Section 6 that includes PHI should be provided in accordance with the Data Processing Addendum. Where reasonably practicable, it should be provided in de-identified form.

## 7. Acceptance Milestone Fee

7.1 Acceptance of the Cloud Reconstruction Service Deployment has not occurred. Febeix has not confirmed Acceptance in writing and does not do so. Under Section 6.1 of the Statement of Work, the Acceptance Milestone Fee of $640,000 is earned on Acceptance and has therefore not been earned. Under Section 6.2 of the Statement of Work, Lousisk may not invoice the Acceptance Milestone Fee before the date of Acceptance.

7.2 If Lousisk issues an invoice for the Acceptance Milestone Fee, Febeix will dispute it under Section 6.4 of the Agreement and will not pay it until Acceptance has occurred under the Statement of Work. As provided in Section 5.5 of the Agreement and Section 7.5 of the term sheet arrangements reflected in it, Lousisk may not suspend any Service because of an amount Febeix disputes in good faith.

7.3 Until the Acceptance Milestone Fee is paid, Febeix continues to have the license to the deliverables under Section 11.2 of the Statement of Work.

## 8. Key Personnel and Hypercare

8.1 Under Section 4.5 of the Statement of Work, hypercare begins on Acceptance. Febeix nonetheless asks that Lousisk keep the Key Personnel identified in Section 9.1 of the Statement of Work assigned to the project, and in particular Sunita R. Malhotra and Andrei V. Kostecki, until the corrections described in Section 4 of this letter have been completed and a new Go-Live Notice has been delivered.

8.2 Please also confirm that Rachel E. Dunmore will remain available to coordinate with the reviewing radiologists on the repeated image quality review described in paragraph 4.2(b).

## 9. Preservation

9.1 Please ensure that Lousisk preserves, and causes Stratacore Cloud Services, Inc., Northgate Security Operations, Inc. and its other Subprocessors to preserve, all logs, reconstruction requests, model version records, monitoring data, configuration records, incident records and communications relating to the Cloud Reconstruction Service Deployment. This includes all records relating to the matters described in Section 3 of this letter. Section 7.5 of the Quality Agreement requires those records to be preserved while any investigation relating to them remains open.

9.2 Febeix is preserving its own corresponding records, including the console logs from each connected Febeix Product at the Pilot Sites and the radiologist review worksheets.

## 10. Reservation of Rights

10.1 This letter is without prejudice to Febeix's rights and remedies under the Agreement, the Order Form, the Statement of Work, the Service Level Schedule, the Data Processing Addendum, the Quality Agreement and the Parent Guaranty, and at law and in equity. Without limitation, Febeix reserves:

(a) its rights under Section 5.5 of the Statement of Work in the event of a further rejection;

(b) its rights under Sections 9.2, 9.3 and 9.6 of the Agreement in respect of the non-conformities described in this letter, which Section 5.7 of the Statement of Work preserves whether or not Acceptance occurs;

(c) its rights under Sections 12.3 and 12.7 of the Agreement;

(d) its rights under Section 4.2 of the Agreement and Section 5 of the Quality Agreement in respect of the model version change described in paragraph 3.3(d); and

(e) its rights against Lousisk Group Holdings Ltd. under the Parent Guaranty.

10.2 No failure or delay by Febeix in exercising any right operates as a waiver of it, as provided in Section 15.14 of the Agreement. Nothing in this letter, and no course of dealing between the Parties, waives or amends any term of the Agreement, the Order Form or the Statement of Work.

10.3 Febeix's identification of particular non-conformities in this letter does not limit its right to rely on other non-conformities, whether they appear from information not yet provided by Lousisk, from the repeated validation, or otherwise.

## 11. Contacts

11.1 Operational matters relating to the correction plan and repeated validation should be directed to Febeix's Project Lead, Elena M. Castellano (e.castellano@febeix.com; +1 (262) 555-0193), with a copy to Gregory A. Lindqvist (g.lindqvist@febeix.com; +1 (262) 555-0187).

11.2 Quality matters, including the matters described in Section 5.3 of this letter, should be directed to Febeix's Quality Contacts identified in Section 14.1 of the Quality Agreement, Daniel P. Rourke and Mei-Lin Ostrowski.

11.3 Legal correspondence relating to this letter should be directed to the undersigned at legalnotices@febeix.com, with a copy to the address for notices in Section 15.5 of the Agreement.

11.4 Febeix remains committed to the success of the Cloud Reconstruction Service Deployment and to the wider collaboration under the Agreement. We look forward to receiving Lousisk's correction plan and to working with your team to complete the deployment at the Pilot Sites.

Very truly yours,

**FEBEIX MEDICAL IMAGING, INC.**

By: ______________________________
Name: Catherine A. Delahunt
Title: Chief Legal Officer

cc: Margaret L. Hensley, President and Chief Executive Officer, Febeix Medical Imaging, Inc.
Elena M. Castellano, Project Lead, Febeix Medical Imaging, Inc.
Gregory A. Lindqvist, Relationship Manager, Febeix Medical Imaging, Inc.
Daniel P. Rourke, Director, Supplier Quality, Febeix Medical Imaging, Inc.
Daniel R. Okafor, Chief Executive Officer, Lousisk Analytics Corp.
Helena S. Moravec, Vice President, Quality and Regulatory Affairs, Lousisk Analytics Corp.

---

**Schedule 1: Summary of Non-Conformities**

| Criterion | Requirement (Appendix A) | Validation Summary Report | Febeix Finding | Letter Reference |
|---|---|---|---|---|
| A-1 | 95th percentile CT latency ≤ 45 seconds | 41.8 seconds (after exclusions) | 58.6 seconds overall; 71.2 seconds at Saint Brendan University Hospital | Paragraph 3.1 |
| A-3 | ≥ 99.5% of requests completed without error or timeout | 99.61% (retries and fallback counted as success) | 98.73% overall; 97.9% at Prairie Valley Imaging Associates, July 27–31, 2026 | Paragraph 3.2 |
| A-5 | No clinically significant reconstruction artifacts | None reported | Four MRI knee studies with clinically significant artifacts; two CT studies under further evaluation | Paragraph 3.3 |
| A-7 | Fallback within 10 seconds; at least three induced-failure tests per Pilot Site | All tests 4.2–8.9 seconds | Failed fallback on July 22, 2026 not reported; 14.6 seconds on Meridian 1.5T; no test on Vantis Advanced Workstation | Paragraph 3.4 |
| A-9 | Complete audit logs available through the Hosted Services | Met | Administrative actions missing for July 14–31, 2026; no model version recorded per request | Paragraph 3.5 |
| A-10 | Updated Documentation, including site configuration record for each Pilot Site | Met | No record for Lakeshore Regional Medical Center; incorrect model version in Saint Brendan record; retry and fallback behavior undocumented | Paragraph 3.6 |

**Schedule 2: Pilot Site Configuration Reviewed**

| Pilot Site | Location | Febeix Products Connected | Criteria Affected |
|---|---|---|---|
| Lakeshore Regional Medical Center | Milwaukee, Wisconsin | Aurex CT (3); Meridian 1.5T MRI (1) | A-5 (CT, under evaluation), A-7, A-10 |
| Prairie Valley Imaging Associates | Naperville, Illinois | Aurex CT (2); Meridian MRI (1) | A-3, A-7 |
| Saint Brendan University Hospital | Columbus, Ohio | Aurex CT, including Aurex 256 Spectral (3); Meridian 3.0T MRI (2); Vantis Advanced Workstation | A-1, A-5, A-7, A-9, A-10 |