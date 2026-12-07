# FAPUN COLD CHAIN, INC. / LAMIR SYSTEMS, LLC

## ThermaTrack Steering Committee: Minutes of Quarterly Meeting (Q3 2026)

**Date:** Thursday, September 24, 2026
**Time:** 10:00 a.m. to 12:15 p.m. Eastern Time
**Location:** Edison Pharma Hub, 875 Harbor Logistics Drive, Edison, New Jersey (Conference Room B), with video link
**Meeting reference:** SC-2026-Q3
**Prepared by:** Marcus Delgado (Fapun), with review by Priya Natarajan (Lamir)
**Status:** Final, approved by e-mail circulation on October 2, 2026

## 1. ATTENDANCE

1.1 **Fapun Cold Chain, Inc. ("Fapun")**

- Teresa M. Valcourt, Chief Operating Officer (Chair)
- Marcus Delgado, Director of Quality Systems (Fapun project manager and Quality Contact)
- Renata Oyelaran, Vice President, Facilities and Engineering
- Gregory Thale, IT Infrastructure Manager (by video)

1.2 **Lamir Systems, LLC ("Lamir")**

- Priya Natarajan, Senior Customer Success Manager
- Elena Brightwater, Director of Quality and Regulatory Affairs (Lamir Quality Contact)
- Samuel Kirchner, Director of Field Operations, Eastern Region
- Hana Moriwaki, Principal Product Manager, ThermaTrack (by video, for item 8)

1.3 **Apologies.** Daniel R. Okafor, Chief Executive Officer of Lamir, sent apologies.

1.4 **Quorum.** At least two (2) senior representatives of each Party were present, as Section 9.2 of Statement of Work No. 1 ("SOW No. 1") requires.

## 2. OPENING AND PURPOSE

2.1 **Opening.** The Chair opened the meeting at 10:00 a.m. and confirmed that this was the regular quarterly meeting of the steering committee under Section 9.2 of SOW No. 1. Monthly meetings ended after the last Facility Go-Live, and the committee now meets quarterly.

2.2 **Agenda.** The committee adopted the agenda circulated by Ms. Natarajan on September 17, 2026:

1. Approval of minutes of the Q2 2026 meeting
2. Service performance for June, July and August 2026
3. Incidents and root cause analyses
4. Hardware, spares and calibration
5. Quarterly quality review
6. Security and business continuity
7. Data, reporting and integrations
8. Platform roadmap and releases
9. Facility operations and site matters
10. Action items and next meeting

2.3 **Nature of these minutes.** The minutes record the committee's discussion and agreed actions. Ms. Valcourt reminded attendees that, under Section 9.2 of SOW No. 1, the steering committee has no authority to amend the Agreement or SOW No. 1. Any amendment must comply with Section 19.4 of the Software License Agreement dated March 1, 2025 (the "Agreement"). Any scope change must go through the change process in Section 11 of SOW No. 1 and Section 2.4 of the Agreement.

## 3. APPROVAL OF PRIOR MINUTES

3.1 The minutes of the Q2 2026 meeting held on June 18, 2026 were approved without amendment.

3.2 **Open actions carried over from Q2 2026:**

| Ref. | Action | Owner | Status |
|---|---|---|---|
| Q2-01 | Provide updated escalation contact list under Section 5.5 of the Service Level Schedule | Lamir (Natarajan) | Closed. Delivered July 6, 2026 |
| Q2-02 | Confirm cellular signal survey at Kent Distribution Center loading dock | Lamir (Kirchner) | Closed. See item 9.2 |
| Q2-03 | Circulate draft scope for first periodic review of Validated State | Fapun (Delgado) | Closed. See item 5.5 |
| Q2-04 | Share current SOC 2 Type II report | Lamir (Brightwater) | Closed. Provided August 12, 2026 |
| Q2-05 | Review Alert delay settings for dock zones at Columbus Cross-Dock | Fapun (Oyelaran) | Closed. Configuration change recorded in audit trail on July 21, 2026 |

## 4. SERVICE PERFORMANCE: JUNE TO AUGUST 2026

4.1 **Reports reviewed.** The committee reviewed Lamir's monthly service reports for June, July and August 2026. Lamir delivered each report under Section 9.3 of SOW No. 1 and Section 10.1 of the Service Level Schedule. The reports were delivered on July 14, August 13 and September 14, 2026, each within ten (10) Business Days after month-end. Mr. Delgado confirmed that each report covered the items listed in Section 9.3 of SOW No. 1 and Section 10.1 of the Service Level Schedule.

4.2 **Platform Availability.** Measured Availability against the Availability Commitment of 99.9% per calendar month in Section 2.1 of the Service Level Schedule:

| Month | Scheduled Minutes | Excluded Downtime (min) | Downtime (min) | Availability | Commitment Met |
|---|---|---|---|---|---|
| June 2026 | 43,200 | 180 | 11 | 99.97% | Yes |
| July 2026 | 44,640 | 360 | 22 | 99.95% | Yes |
| August 2026 | 44,640 | 180 | 9 | 99.98% | Yes |

Excluded Downtime in each month consisted only of Scheduled Maintenance in the standard weekly Maintenance Window. The July figure includes one extended window of three (3) hours on Sunday, July 19, 2026, which Lamir notified on June 25, 2026. Total Scheduled Maintenance did not exceed eight (8) hours in any month.

4.3 **Downtime detail.** The July Downtime of twenty-two (22) minutes arose from a degraded database node in the primary hosting region on July 9, 2026. During the event, web application logins were intermittently refused. Alert generation and dispatch continued throughout, and gateway heartbeat monitoring showed no loss of reading ingestion. Lamir classified the event as a Severity 2 Incident. Mr. Thale confirmed that Fapun's own monitoring was consistent with Lamir's itemization.

4.4 **Alert delivery.** Alert delivery performance against Section 3.1 of the Service Level Schedule:

| Month | Alerts Dispatched | Delivered Within 2 Minutes (All Channels) | Any Alert Later Than 15 Minutes |
|---|---|---|---|
| June 2026 | 3,412 | 99.82% | None |
| July 2026 | 4,105 | 99.76% | None |
| August 2026 | 3,987 | 99.85% | None |

July volumes were higher because of seasonal dock-door Alerts at the Lakeland Food Cold Storage and Atlanta Distribution Center facilities during the heat period of July 13 to 24, 2026. Ms. Oyelaran noted that most of these were controlled room temperature staging Alerts cleared within the configured delay settings. Fapun will review them separately (see item 9.1).

4.5 **Support Response and Resolution.** All Severity 1 and Severity 2 Incidents in the period met the Response and Resolution times in Section 5.3 of the Service Level Schedule. For Severity 3 Incidents, 96.4% met their Resolution time in June, 97.1% in July and 100% in August.

4.6 **Service Credits.** No Service Credits were payable for June, July or August 2026. Mr. Delgado confirmed that Fapun had checked the calculations in each monthly service report and did not dispute them.

4.7 **Remediation plans.** No remediation plan under Section 9.3 of the Service Level Schedule was required in the period, and none is open.

4.8 **Chronic Service Level Failure.** The committee noted that no event in the period, or in the rolling twelve (12) months to August 31, 2026, met any limb of the definition in Section 9.1 of the Service Level Schedule.

## 5. INCIDENTS AND ROOT CAUSE ANALYSES

5.1 **Severity 1 Incident: Memphis Regional Hub (Ticket TT-26-04418).**

On August 3, 2026 at 2:47 a.m. Central Time, gateway TT-G200 serial G2-11873 at the Memphis Regional Hub (Annex A, Facility 6) stopped responding following a power supply fault. The gateway served frozen storage zones F2 and F3. Lamir's monitoring detected the Incident at 2:49 a.m., and Lamir responded to Fapun's night shift supervisor at 2:58 a.m., within the fifteen (15) minute Response time.

Under Lamir's remote guidance, Fapun personnel installed the on-site spare gateway. The new unit was configured and reporting at 4:31 a.m., within the four (4) hour gateway replacement time in Section 6.1 of the Service Level Schedule. The Incident was Resolved at 4:52 a.m. after confirmation that buffered readings had uploaded.

Sensors in zones F2 and F3 automatically re-routed through neighboring gateway G2-11870 within six (6) minutes of the failure. Lamir's data integrity statement confirmed that no Monitoring Gap occurred. Two (2) readings from zone F3 arrived about four (4) minutes late but were time-stamped correctly at source. Fapun's quality team has reviewed the readings and confirmed that no Temperature Excursion occurred in either zone during the Incident.

5.2 **Root cause analysis.** Lamir delivered the written root cause analysis on August 7, 2026, within five (5) Business Days after Resolution, as Section 5.6 of the Service Level Schedule requires. The analysis identified a defective power supply component from a single supplier lot. Lamir's corrective and preventive actions are:

(a) to identify all gateways in Fapun's fleet containing components from the affected lot (eleven (11) units across five (5) Covered Facilities);
(b) to replace the power supply module in each identified unit during the next preventive maintenance visit, and in any event by November 30, 2026; and
(c) to add incoming inspection of the component to Lamir's supplier qualification procedure.

Under Section 10.1 of the Quality Agreement, the root cause analysis also serves as Lamir's deviation report. Ms. Brightwater confirmed that it contains all the information required by that Section.

5.3 **Replenishment of spares.** Lamir replenished the Memphis Regional Hub's on-site spare gateway on August 11, 2026, within the ten (10) Business Day period in Section 3.5 of SOW No. 1.

5.4 **Severity 2 Incidents.** Four (4) Severity 2 Incidents were opened in the period:

| Ticket | Date | Description | Resolved Within 24 Hours |
|---|---|---|---|
| TT-26-03902 | June 22, 2026 | Voice-call Alert channel degraded for one carrier region | Yes (6 h 40 min) |
| TT-26-04107 | July 9, 2026 | Intermittent login refusals (see item 4.3) | Yes (1 h 15 min) |
| TT-26-04233 | July 16, 2026 | Scheduled PDF reports failed for Chicago O'Hare Facility | Yes (9 h 05 min) |
| TT-26-04590 | August 19, 2026 | Electronic signature prompt not displayed on iOS app version 4.12.0 | Yes (14 h 30 min) |

None of the Severity 2 Incidents recurred within thirty (30) days, so no root cause analysis was required. Lamir nevertheless provided a short written summary for TT-26-04590 because it affected 21 C.F.R. Part 11 functions. Fapun confirmed that no electronic signatures were applied incorrectly while the defect was present, because the Platform blocked signature completion until the prompt was shown.

## 6. HARDWARE, SPARES AND CALIBRATION

6.1 **Installed base.** Mr. Kirchner confirmed that the installed base across the fourteen (14) Covered Facilities is consistent with Annex A of SOW No. 1:

- 1,860 sensors;
- 64 gateways;
- 118 repeaters; and
- 352 product-simulation probes.

The repeater and probe quantities are those determined in the site surveys and recorded in the Project Plan, within the maximum quantities in Section 3.1 of SOW No. 1.

6.2 **Hardware replacements.** In the period, Lamir replaced the following under the Hardware warranty in Section 5.4 of the Agreement:

- thirty-one (31) sensors;
- two (2) gateways, including the Memphis unit in item 5.1; and
- three (3) repeaters.

All replacements met the times in Section 6.1 of the Service Level Schedule. Fapun incurred no additional Hardware Charges, consistent with Section 5.2 of SOW No. 1.

6.3 **Spare stock.** Facility spare stock met the five percent (5%) sensor requirement and the one (1) gateway requirement in Section 3.5 of SOW No. 1 at every Covered Facility at each month-end. Stock at the Edison, Memphis and Reno regional depots was reported as adequate.

6.4 **Calibration status.**

(a) **Wave 1 and Wave 2.** The second annual recalibration cycle for Wave 1 facilities (Facilities 1 to 4) was completed in April and May 2026. The cycle for Wave 2 facilities (Facilities 5 to 9) was completed between July 6 and August 28, 2026. Updated certificates have been uploaded to ThermaTrack Calibration Manager.

(b) **Wave 3.** The annual recalibration cycle for Wave 3 facilities (Facilities 10 to 14) is scheduled for October 19 to December 4, 2026. Lamir gave the sixty (60) days' notice required by Section 6.4 of the Service Level Schedule on August 14, 2026.

(c) **Expired certificates.** No sensor or probe in service was past the expiry of its calibration certificate at any time during the period.

6.5 **Out-of-tolerance findings.** Recalibration of returned Wave 2 devices produced one (1) out-of-tolerance finding. Probe TT-PB10 serial PB-04421 at the Louisville Biologics Center (Facility 5, zone R4, 2°C to 8°C) read 0.6°C high as found, against a tolerance of ±0.5°C. Lamir gave notice on August 20, 2026, within five (5) Business Days, with the information required by Section 6.5 of the Service Level Schedule.

Fapun's impact assessment under Section 7.3 of the Quality Agreement concluded that no product in zone R4 was affected. The bias would have caused readings to appear warmer than actual, and corrected values remained within range for the entire period. Two co-located sensors also showed readings consistent with the corrected values. The assessment was closed on September 10, 2026.

6.6 **Battery replacement.** Lamir completed the first of the two calendar-year 2026 preventive maintenance visits under Section 3.6 of SOW No. 1 at all Covered Facilities by June 30, 2026. The second round of visits will be combined with the Wave 3 recalibration visits where practicable, and will be completed at Facilities 1 to 9 by December 15, 2026. Low-battery Alerts were generated at least thirty (30) days before projected depletion in every case reviewed.

## 7. QUARTERLY QUALITY REVIEW

7.1 **Format.** The Quality Contacts conducted the quarterly quality review as part of this meeting, as Section 10.6 of the Quality Agreement permits.

7.2 **Deviations.** Lamir opened two (2) Deviations within its responsibility in the period:

(a) DEV-L-2026-017, which corresponds to the Memphis gateway Incident in item 5.1; and
(b) DEV-L-2026-019, concerning the iOS electronic signature defect in item 5.4.

Lamir delivered both deviation reports within ten (10) Business Days after detection. Fapun opened one (1) internal deviation for the Louisville out-of-tolerance probe (item 6.5), now closed.

7.3 **CAPAs.** Open CAPAs:

| CAPA | Description | Owner | Target Date | Status |
|---|---|---|---|---|
| CAPA-L-2026-011 | Gateway power supply module replacement (11 units) | Lamir | November 30, 2026 | 4 of 11 complete |
| CAPA-L-2026-012 | Incoming inspection for power supply component | Lamir | October 31, 2026 | Procedure in draft |
| CAPA-L-2026-013 | Additional iOS regression test for signature prompts | Lamir | September 30, 2026 | Implemented; effectiveness check pending |

Ms. Brightwater confirmed that Lamir will continue to report progress on open CAPAs in the monthly service report until each is closed and verified, as Section 10.2 of the Quality Agreement requires.

7.4 **Changes.** Lamir summarized the Changes deployed in the period. Release 4.12 (July 12, 2026) and release 4.12.1 (August 21, 2026) were classified as minor and reported in the release notes. Release 4.13 is classified as major. Its notification and impact assessment were delivered to Mr. Delgado on September 8, 2026, more than thirty (30) days before the planned deployment date of October 18, 2026, under Section 9.2(b) of the Quality Agreement and Section 7.2 of the Agreement. No critical Changes have been notified or deployed. Fapun has no comments on the release 4.13 impact assessment beyond those recorded in item 8.3.

7.5 **Complaints.** Neither Party received any customer or regulatory complaint about the accuracy of temperature data, the delivery of Alerts or the integrity of Platform records during the period.

7.6 **Customer audits and inspections.** On August 25 and 26, 2026, one of Fapun's biologics customers audited the Louisville Biologics Center. Lamir provided the Platform validation records and calibration certificates the customer requested within two (2) Business Days, in accordance with Section 3.4(a) of the Quality Agreement. The audit produced no findings concerning the Platform. A state board of pharmacy inspection at the Atlanta Distribution Center on July 30, 2026 likewise produced no observations concerning temperature monitoring.

7.7 **Periodic review of Validated State.** Mr. Delgado circulated the draft scope for the first periodic review of the Validated State under Section 5.4 of the Quality Agreement. Fapun intends to complete the review for Wave 1 facilities in the second quarter of 2027, within twenty-four (24) months after their Facility Go-Live dates. Reviews for Waves 2 and 3 will follow in line with their respective Facility Go-Live dates. Lamir will provide the information listed in Section 5.4 of the Quality Agreement by March 31, 2027 for Wave 1.

7.8 **Review of the Quality Agreement.** The Quality Contacts noted that the first biennial review of the Quality Agreement under Section 13.1 falls due by March 1, 2027. They will meet in January 2027 to prepare for it. Neither Quality Contact has identified any change in the Applicable Quality Requirements requiring earlier review.

## 8. PLATFORM ROADMAP AND RELEASES

8.1 **Presentation.** Ms. Moriwaki presented the ThermaTrack product roadmap for the next twelve (12) months.

8.2 **Release 4.13 (planned October 18, 2026).** Release 4.13 includes:

(a) configurable Alert acknowledgment reason codes;
(b) improved mean kinetic temperature reporting by lot and by zone;
(c) a redesigned calibration due-date dashboard; and
(d) performance improvements to the reporting application programming interface.

Lamir confirmed that release 4.13 does not remove or materially degrade any functionality that Fapun is using. It also does not require Fapun to revalidate the Platform beyond the supplier validation package and the affected OQ test scripts, which Lamir will execute under Section 5.5 of the Quality Agreement.

8.3 **Fapun comments on release 4.13.** Mr. Delgado asked that the new acknowledgment reason codes be disabled by default until Fapun has updated its Alert response standard operating procedure. Ms. Moriwaki confirmed that the feature is delivered disabled and is enabled by tenant configuration. Any change Fapun makes to enable it will be recorded in the audit trail under Section 6.2 of the Quality Agreement.

8.4 **Release 5.0 (indicative, second quarter of 2027).** Ms. Moriwaki described the planned major version release 5.0, including a new web user interface and updated user role model. Lamir has not yet classified release 5.0 under its change control procedure. Ms. Brightwater undertook to confirm the classification as soon as the design is frozen. Ms. Natarajan noted that Lamir will give notice of release 5.0 in accordance with Section 7.2 of the Agreement and Section 9.2 of the Quality Agreement once the classification is confirmed.

8.5 **Hardware roadmap.** Ms. Moriwaki advised that Lamir is developing a next-generation sensor model for introduction in 2027. Lamir has no current plan to discontinue support for the TT-S400, TT-S400P, TT-G200, TT-R50 or TT-PB10 models. If Lamir later decides to discontinue support for any deployed model, it will give notice and offer a replacement in accordance with Section 5.7 of the Agreement. Any new model would be deployed at a Covered Facility only after qualification and Fapun's approval under Section 7.5 of the Quality Agreement.

## 9. FACILITY OPERATIONS AND SITE MATTERS

9.1 **Dock-door Alert volumes.** Ms. Oyelaran reported that Fapun is reviewing the delay settings for controlled room temperature staging zones at the Lakeland Food Cold Storage and Atlanta Distribution Center facilities. The aim is to reduce nuisance Alerts during peak summer loading without weakening excursion detection. Any changes will be made by Fapun under its own change control system, in accordance with Section 9.4 of the Quality Agreement and Section 4.3 of the Agreement. Lamir will provide historical Alert data for the two facilities to support the review.

9.2 **Kent Distribution Center cellular coverage.** Mr. Kirchner reported on the cellular signal survey at the loading dock of the Kent Distribution Center (Facility 14). Signal strength on the primary carrier was marginal at gateway G2-12034. Lamir installed an external antenna on September 2, 2026, at its own cost, as part of the cellular backhaul it supplies under Section 8.2 of SOW No. 1. The device health Alert for wired-to-cellular switchover, required by Section 3.3(c) of the Service Level Schedule, was tested successfully after the installation.

9.3 **Network maintenance at Allentown.** Mr. Thale advised that Fapun will replace the core network switch at the Allentown Distribution Center (Facility 2) on Saturday, October 10, 2026. Fapun consulted Lamir in advance under Section 9.4 of the Quality Agreement. Lamir confirmed that the gateways at the facility will fail over to cellular backhaul during the switch replacement and that local logging will continue. Lamir will monitor the facility during the work.

9.4 **Legacy system decommissioning.** Ms. Oyelaran confirmed that Fapun has decommissioned the legacy monitoring systems at all fourteen (14) Covered Facilities. The imported legacy archive records described in Section 10.2 of SOW No. 1 remain accessible in the Platform as read-only records.

9.5 **Training.** Lamir delivered two refresher Alert response training sessions by video in August 2026 for new Fapun night shift responders at the Dallas Distribution Center and the Inland Empire Hub. Recordings have been added to Fapun's training library. Fapun reported 512 active named Authorized Users, within the limit of six hundred (600) in Section 2.3 of SOW No. 1.

## 10. SECURITY AND BUSINESS CONTINUITY

10.1 **Security Incidents.** Lamir reported no Security Incidents affecting Licensee Data during the period. Mr. Thale confirmed that Fapun had not detected any either.

10.2 **SOC 2 report and penetration test.**

(a) Fapun's IT team has reviewed Lamir's current SOC 2 Type II report, provided under Section 9.5 of the Agreement on August 12, 2026. The report covered the period from July 1, 2025 to June 30, 2026 and contained no exceptions relevant to the hosted Platform.
(b) Lamir's annual third-party penetration test was completed in June 2026. All findings rated high have been remediated. Lamir offered to share the executive summary under Section 10 of the Agreement. Mr. Thale accepted.

10.3 **Disaster recovery test.** Lamir proposed the annual failover test to the secondary hosting region, under Section 7.5 of the Agreement and Section 7.3 of the Service Level Schedule. The proposed date is Sunday, November 8, 2026, within an extended Maintenance Window from 12:00 a.m. to 5:00 a.m. Eastern Time. The committee noted the proposal. Lamir will give formal written notice of the extended window in accordance with Section 4.2(b) of the Service Level Schedule and of the test in accordance with Section 7.3 of the Service Level Schedule. Lamir confirmed that gateway local alarms and local logging will remain active throughout. It expects Alert dispatch to continue from the redundant environment during the test. If that changes, Lamir will say so in its notice under Section 4.4 of the Service Level Schedule. Lamir will provide a summary of the test results within thirty (30) days after the test.

10.4 **Backup restoration.** Lamir's quarterly restoration test from backup, required by Section 7.4 of the Service Level Schedule, was completed on August 30, 2026 and verified record counts and audit trail completeness for a sample of three (3) Covered Facilities. The test was successful.

## 11. DATA, REPORTING AND INTEGRATIONS

11.1 **Reporting API usage.** Mr. Thale reported that Fapun's quality data warehouse now draws daily extracts through the read-only reporting application programming interface described in Section 2.1(e) of SOW No. 1. He asked whether the performance improvements in release 4.13 will change the response format. Ms. Moriwaki confirmed that the response schema is unchanged and that the release notes will document any new optional fields.

11.2 **Customer certificates.** Ms. Oyelaran noted strong customer take-up of the certificates of temperature conformance generated from the Platform and supplied to shippers under Section 3.4 of the Agreement. Fapun requested that Lamir consider, for a future release, a shipper-specific certificate template. Ms. Moriwaki recorded the request as an enhancement for roadmap consideration. Fapun will not raise a change request at this stage.

11.3 **Usage Data.** In response to a question from Mr. Delgado, Ms. Natarajan confirmed that Lamir uses Usage Data only in aggregated and de-identified form, as Section 9.7 of the Agreement requires. She also confirmed that Lamir's published benchmarking materials do not identify Fapun, its customers or any Covered Facility.

## 12. COMMERCIAL AND ADMINISTRATIVE

12.1 **Invoicing.** Ms. Natarajan confirmed the following:

(a) the Annual Subscription Fee invoice for the subscription year beginning on the second anniversary of Go-Live was issued in accordance with Section 5.1 of SOW No. 1;
(b) the monthly Hardware Charges installments of $35,000 continue to be invoiced in arrears under Section 5.2 of SOW No. 1; and
(c) all Implementation Fees milestones under Section 5.3 of SOW No. 1 have been invoiced and paid.

Fapun confirmed that no invoices are under dispute.

12.2 **Contacts.** No changes to the Parties' designated contacts were reported at the meeting. Mr. Delgado remains Fapun's project manager and Quality Contact. Ms. Natarajan remains Lamir's day-to-day account lead, and Ms. Brightwater remains Lamir's Quality Contact.

## 13. ACTION ITEMS

| Ref. | Action | Owner | Due |
|---|---|---|---|
| Q3-01 | Complete power supply module replacement in remaining 7 affected gateways (CAPA-L-2026-011) | Lamir (Kirchner) | November 30, 2026 |
| Q3-02 | Issue approved incoming inspection procedure (CAPA-L-2026-012) and confirm closure | Lamir (Brightwater) | October 31, 2026 |
| Q3-03 | Report effectiveness check for CAPA-L-2026-013 | Lamir (Brightwater) | Q4 2026 meeting |
| Q3-04 | Provide 12 months of historical Alert data for Lakeland and Atlanta staging zones | Lamir (Natarajan) | October 9, 2026 |
| Q3-05 | Complete review of staging zone delay settings and report outcome | Fapun (Oyelaran) | Q4 2026 meeting |
| Q3-06 | Issue formal notice of extended Maintenance Window and failover test for November 8, 2026 | Lamir (Natarajan) | October 9, 2026 |
| Q3-07 | Monitor Allentown gateways during October 10, 2026 switch replacement and confirm no Monitoring Gap | Lamir (Kirchner) / Fapun (Thale) | October 13, 2026 |
| Q3-08 | Share penetration test executive summary | Lamir (Brightwater) | October 16, 2026 |
| Q3-09 | Confirm change control classification of release 5.0 once design is frozen | Lamir (Brightwater) | As soon as available; status at Q4 2026 meeting |
| Q3-10 | Update Alert response SOP before enabling acknowledgment reason codes | Fapun (Delgado) | December 31, 2026 |
| Q3-11 | Schedule January 2027 Quality Contacts meeting to prepare biennial review of the Quality Agreement | Fapun (Delgado) / Lamir (Brightwater) | November 30, 2026 |
| Q3-12 | Complete Wave 3 recalibration and second-round preventive maintenance visits | Lamir (Kirchner) | December 4, 2026 (recalibration); December 15, 2026 (Facilities 1 to 9 maintenance visits) |

## 14. NEXT MEETING

14.1 The next quarterly steering committee meeting will be held on **Thursday, December 10, 2026**, at 10:00 a.m. Eastern Time, by video conference, with the option to attend in person at the Edison Pharma Hub.

14.2 Ms. Natarajan will circulate the agenda and the October and November 2026 monthly service reports at least five (5) Business Days before the meeting. The agenda will include the results of the November 8, 2026 failover test, the outcome of the Wave 3 recalibration cycle and the release 4.13 deployment.

14.3 The Chair closed the meeting at 12:15 p.m.

**Approved:**

Teresa M. Valcourt, Chief Operating Officer, Fapun Cold Chain, Inc. (Chair)
Approved by e-mail, October 2, 2026

Priya Natarajan, Senior Customer Success Manager, Lamir Systems, LLC
Approved by e-mail, October 1, 2026