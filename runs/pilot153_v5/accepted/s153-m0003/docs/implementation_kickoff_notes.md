# IMPLEMENTATION KICKOFF MEETING NOTES

**Project:** Tikos Platform Implementation for Gavour Boutique Hotels, LLC
**Reference:** Implementation Statement of Work No. THS-SOW-2026-0417-01 (the "**SOW**"), issued under the Software License Agreement dated as of March 2, 2026 (the "**Agreement**") and relating to Order Form No. THS-OF-2026-0417 (the "**Order Form**")
**Meeting Date:** March 13, 2026
**Time:** 9:00 a.m. to 3:30 p.m. Eastern Time
**Location:** The Meeting Street House (GBH-001), 401 Meeting Street, Charleston, South Carolina 29401, Ashley Room; remote participants by videoconference
**Prepared by:** Renata V. Solano, Senior Implementation Manager, Tikos Hospitality Systems, Inc.
**Circulated:** March 17, 2026
**Status:** Final, incorporating comments from Jordan K. Whitfield received March 16, 2026

---

## 1. PURPOSE AND STATUS OF THESE NOTES

1.1 These notes record the discussion, decisions and action items from the implementation kickoff meeting held under Section 4.1(a) of the SOW. The meeting was held within ten (10) Business Days after the SOW Date, as the SOW requires. It also satisfies the "Kickoff" activity in Attachment 1 to the SOW.

1.2 Capitalized terms used but not defined in these notes have the meanings given to them in the Agreement or the SOW.

1.3 These notes are for administrative purposes. Consistent with Section 3.5 of the SOW, they do not amend the Agreement, the SOW or the Project Plan. Any change to scope, Milestone target dates, Phase composition or Implementation Fees will be handled through the change control procedure in Section 10 of the SOW.

1.4 These notes are Confidential Information of the Parties under Section 9 of the Agreement and Section 12.2 of the SOW. Please do not forward them outside the project team without checking with the project managers.

## 2. ATTENDEES

**2.1 Tikos Hospitality Systems, Inc. ("Tikos")**

| Name | Role | Attendance |
|---|---|---|
| Renata V. Solano | Senior Implementation Manager; Licensor Project Manager | In person |
| Graham T. Ellery | Vice President of Professional Services; Steering Committee | In person (morning session) |
| Daniel R. Okafor | Chief Revenue Officer; Account Executive | Remote (opening session only) |
| Wen-Li Haddad | Solution Architect | In person |
| Marcus D. Oyelaran | Implementation Consultant | In person |
| Bethany C. Quist | Implementation Consultant | In person |
| Tomasz R. Kowalczyk | Data Migration Specialist | Remote |
| Imani L. Prescott | Training Lead | Remote (afternoon session) |
| Sean P. Whitlock | Customer Support Onboarding Specialist | Remote (afternoon session) |

**2.2 Gavour Boutique Hotels, LLC ("Gavour")**

| Name | Role | Attendance |
|---|---|---|
| Jordan K. Whitfield | Senior Project Manager; Licensee Project Manager | In person |
| Priya N. Castellanos | Director of Hotel Technology; Steering Committee | In person |
| Celeste M. Gavour | Chief Executive Officer; Executive Sponsor | In person (opening session only) |
| Andrea S. Brightwater | Vice President, Finance | In person (morning session) |
| Raymond T. Halvorsen | Director of Information Security | Remote |
| Marguerite L. Osei | Privacy Officer | Remote (data migration session) |
| Delphine A. Mercer | Director of Rooms Operations | In person |
| Carlos E. Ventimiglia | Front Office Manager, The Meeting Street House (GBH-001) | In person |
| Hollis J. Raybourne | Executive Housekeeper, The Forsyth Gavour (GBH-004) | Remote |
| Natasha K. Imbert | Front Office Manager, Gavour Uptown Asheville (GBH-007) | Remote |
| Owen F. Laskaris | Corporate Controller | Remote (finance session) |

## 3. OPENING REMARKS

3.1 **Executive sponsor.** Celeste M. Gavour welcomed both teams. She said the project is one of Gavour's main operational priorities for 2026. Gavour expects the move to a single cloud platform across the portfolio to give corporate operations consistent reporting and to reduce the work of keeping several on-premises systems running at the properties. She asked both teams to protect the guest experience during cutovers, particularly at the properties that run near full occupancy on weekends.

3.2 **Tikos account executive.** Daniel R. Okafor thanked Gavour for selecting Tikos. He confirmed that the production tenant described in Section 3.6 of the Order Form would be provisioned before the Subscription Start Date of April 1, 2026. He said he would remain Gavour's commercial contact and that day-to-day project matters should go to the project managers.

3.3 **Vice President of Professional Services.** Graham T. Ellery described the Tikos core implementation team listed in Section 2.1 of these notes. He confirmed that the team meets the composition described in Section 11.1 of the SOW: a project manager, a solution architect, two implementation consultants and a data migration specialist. He said Tikos would use reasonable efforts to keep the core team in place throughout the project, as the SOW provides.

## 4. SCOPE REVIEW

4.1 Renata V. Solano walked through Section 2 of the SOW. The group confirmed the following understanding of scope:

(a) Configuration covers the Front Desk (THS-PMS-FD), Reservations (THS-PMS-RES) and Housekeeping (THS-PMS-HK) modules listed in Section 3.1 of the Order Form.

(b) The Implementation Services cover the Covered Properties, which are the 18 hotels listed in Order Form Schedule A.

(c) Integrations are limited to those listed in Section 4.4 of the SOW: the payment gateway, the electronic door lock systems, the telephone and call accounting systems, the general ledger export and the identity provider for single sign-on.

(d) Data migration covers the categories in Section 4.3 of the SOW, including guest profiles and stay history for the thirty-six (36) months before each migration date, all future reservations, in-house guest records and open folio balances at cutover, and the historical statistics to be identified in the Solution Design Document.

4.2 **Out-of-scope items raised.** Two possible items outside the SOW were raised. Neither was agreed, and both were recorded for follow-up:

(a) Delphine A. Mercer asked whether Tikos could build a custom "VIP arrival" dashboard beyond the standard reports. Wen-Li Haddad said this would likely fit within the twenty-five (25) custom report templates under Section 4.2(g) of the SOW and would not require custom development. To be confirmed during design.

(b) Owen F. Laskaris asked whether Tikos could migrate folio detail older than thirty-six (36) months for audit purposes. Renata V. Solano noted that this is outside scope under Section 2.2(e) of the SOW. If Gavour wants it, Gavour will submit a change request under Section 10.1 of the SOW, and Tikos will prepare an impact assessment under Section 10.2. Owen F. Laskaris said Gavour may instead keep read-only access to the legacy archives through its existing vendor arrangements. Gavour to decide.

4.3 No change requests were submitted at the meeting.

## 5. PHASING AND SCHEDULE

5.1 The group reviewed the Phase groupings in Section 5.1 of the SOW:

| Phase | Covered Properties (Property IDs) |
|---|---|
| Phase 1 | GBH-001, GBH-002, GBH-003, GBH-004, GBH-005, GBH-006 |
| Phase 2 | GBH-007, GBH-008, GBH-009, GBH-010, GBH-011, GBH-016 |
| Phase 3 | GBH-012, GBH-013, GBH-014, GBH-015, GBH-017, GBH-018 |

5.2 The group reviewed the target dates in Attachment 1 to the SOW:

| Milestone / Activity | Target Date |
|---|---|
| Kickoff | March 13, 2026 (completed) |
| M1: Design and Planning | April 24, 2026 |
| Phase 1 Configuration and Testing | June 26, 2026 |
| M2: Phase 1 Go-Live | July 2026 (per Project Plan) |
| Phase 2 Configuration and Testing | September 18, 2026 |
| M3: Phase 2 Go-Live | October 2026 (per Project Plan) |
| Phase 3 Configuration and Testing | January 22, 2027 |
| M4: Phase 3 Go-Live | February 2027 (per Project Plan) |
| M5: Project Close | March 2027 (per Project Plan) |

5.3 **Sequencing within Phase 1.** Carlos E. Ventimiglia and Delphine A. Mercer suggested starting Phase 1 Go-Lives with the smaller Charleston and Beaufort properties before The Meeting Street House and The Forsyth Gavour. The Tikos team agreed this was sensible and will reflect it as a proposal in the draft Project Plan. Individual Go-Live dates within each Phase will be set in the Project Plan under Section 5.2 of the SOW.

5.4 **Blackout periods.** Jordan K. Whitfield noted Section 5.3 of the SOW, which allows Gavour to identify up to three (3) blackout periods per Covered Property, each of not more than ten (10) days, on at least sixty (60) days' written notice. Gavour will compile the blackout periods for Phase 1 properties promptly so they can be reflected in the draft Project Plan. Known candidates mentioned at the meeting included:

(a) the Spoleto Festival period for the Charleston properties;

(b) the St. Patrick's Day period for the Savannah properties, which will already have passed before Phase 1 Go-Live but which Gavour asked to keep in mind for any future rescheduling; and

(c) graduation weekends for The Duke Mill Hotel (Phase 2).

5.5 **Service level commencement.** Sean P. Whitlock explained that under Section 2.2 of the Quality Agreement, the availability commitments and Service Credits apply to each Covered Property from the earlier of its Go-Live and the date one hundred twenty (120) days after the Subscription Start Date. Before that date, support is provided under Section 4 of the Quality Agreement and, during implementation, under the SOW. Priya N. Castellanos asked that the monthly reports under Section 8.1 of the Quality Agreement show clearly which Covered Properties are in scope for the availability commitment in each Measurement Period. Sean P. Whitlock agreed to raise this with the reporting team.

## 6. PROJECT GOVERNANCE

6.1 **Project managers.** The project managers are as stated in Section 3.1 of the SOW: Renata V. Solano for Tikos and Jordan K. Whitfield for Gavour.

6.2 **Steering committee.** The steering committee under Section 3.2 of the SOW will consist of:

(a) for Tikos: Renata V. Solano and Graham T. Ellery; and

(b) for Gavour: Jordan K. Whitfield, Priya N. Castellanos and, as the executive sponsor's delegate, Delphine A. Mercer. Celeste M. Gavour will attend steering committee meetings as her schedule permits.

6.3 **Meeting cadence.** The steering committee will meet monthly, on the second Thursday of each month at 2:00 p.m. Eastern Time, starting April 9, 2026. In line with Section 3.2 of the SOW, meetings will move to every two (2) weeks during the four (4) weeks before and the two (2) weeks after the first Go-Live in each Phase. Tikos will circulate minutes within three (3) Business Days after each meeting under Section 3.5 of the SOW.

6.4 **Weekly status.** Renata V. Solano will issue the weekly written status report under Section 3.3 of the SOW each Friday, starting March 20, 2026. A thirty-minute project manager call will take place each Tuesday at 10:00 a.m. Eastern Time.

6.5 **Issue log.** Tikos will maintain a shared issue and risk log in the project workspace. Defects found during user acceptance testing will be logged there, as Section 8.6 of the SOW contemplates. Issues not resolved by the project managers within five (5) Business Days will go to the steering committee under Section 3.4 of the SOW.

6.6 **Project workspace.** Tikos will provide access to its project collaboration workspace for Gavour's project team. Jordan K. Whitfield will send Tikos the list of Gavour users who need access. Raymond T. Halvorsen asked that workspace access for Gavour personnel be limited to named individuals and that no guest data be stored in the workspace. Tikos agreed. Legacy System extracts will be transferred only through the secure file transfer channel described in Section 9 of these notes.

## 7. DISCOVERY AND DESIGN

7.1 **Discovery workshops.** Wen-Li Haddad presented the proposed discovery workshop schedule under Section 4.1(b) of the SOW:

| Workshop | Proposed Dates | Gavour Participants |
|---|---|---|
| Front office and cashiering | March 23–24, 2026 | Delphine A. Mercer; front office managers from GBH-001, GBH-007 and GBH-012 |
| Reservations, rates and groups | March 25–26, 2026 | Corporate reservations lead; revenue and sales representatives as nominated by Gavour |
| Housekeeping and maintenance | March 27, 2026 | Hollis J. Raybourne; executive housekeepers from GBH-007 and GBH-012 |
| Finance, night audit and general ledger | March 30–31, 2026 | Andrea S. Brightwater; Owen F. Laskaris |
| Integrations and technical | April 1–2, 2026 | Priya N. Castellanos; Raymond T. Halvorsen |

7.2 Section 4.1(b) of the SOW requires at least one Covered Property from each Phase to take part in discovery. The proposed participants include GBH-001 (Phase 1), GBH-007 (Phase 2) and GBH-012 (Phase 3).

7.3 **Attachment 2.** Under Attachment 2 to the SOW, Gavour will complete the list of Legacy Systems, electronic door lock systems, telephone and call accounting systems and general ledger code structure for each Covered Property during discovery. Priya N. Castellanos said that most properties use one of two legacy property management systems. Several properties acquired more recently still run older versions. She expects to have the draft Attachment 2 ready before the integrations workshop. Tikos will confirm the completed Attachment 2 in the Solution Design Document.

7.4 **Solution Design Document.** Wen-Li Haddad confirmed that the Solution Design Document will address the configuration approach, the data migration approach, the integration approach and the cutover approach under Section 4.1(d) of the SOW. Tikos plans to deliver a draft by April 10, 2026, so that Gavour has time to review it and Acceptance can be achieved by the M1 target date.

7.5 **Rate and tax configuration.** Andrea S. Brightwater noted that the Covered Properties are in six states and that occupancy and lodging taxes vary by city and county. Wen-Li Haddad confirmed that tax configuration for each Covered Property's jurisdiction is in scope under Section 4.2(b) of the SOW. Gavour will provide its current tax tables for each property during the finance workshop.

7.6 **Role profiles.** Delphine A. Mercer described Gavour's current job structure at the properties. Marcus D. Oyelaran said that most roles map to the standard role profiles in the Documentation, and the SOW allows up to ten (10) custom role profiles. The group agreed to finalize the role mapping in the front office workshop.

## 8. PROJECT PLAN

8.1 Under Section 6.1 of the SOW, Tikos will deliver the detailed Project Plan within fifteen (15) Business Days after the kickoff meeting, that is, by April 3, 2026.

8.2 The Project Plan will identify tasks, owners, dependencies, target dates, the Go-Live date for each Covered Property and the Gavour resources required for each task. It will also include Tikos's estimate of travel expenses for each Phase, as required by Section 9.4 of the SOW, and will identify any subcontractor that will perform on-site services, as required by Section 11.3 of the SOW. Renata V. Solano said Tikos does not currently plan to use subcontractors for on-site work.

8.3 Jordan K. Whitfield reminded the group that the Project Plan and the Solution Design Document together form Milestone M1. Andrea S. Brightwater asked that the M1 invoice reference the SOW number, the Order Form number and the Agreement, and be sent to ap@gavourhotels.com, as Section 9.2 of the SOW provides. Tikos confirmed.

## 9. DATA MIGRATION

9.1 **Approach.** Tomasz R. Kowalczyk described Tikos's standard migration approach. It includes at least two (2) trial migrations for each Phase before production migration, with a reconciliation report for each trial and production migration comparing record counts and financial totals, as Section 4.3 of the SOW requires.

9.2 **Extracts.** Gavour will obtain Legacy System extracts and any vendor cooperation under Section 8.4 of the SOW. Priya N. Castellanos said one legacy vendor normally needs four to six weeks' notice to produce full extracts. Gavour will contact that vendor next week. This was logged as risk R-02 (see Section 13).

9.3 **Secure transfer.** Legacy System extracts will be transferred to Tikos only through Tikos's encrypted secure file transfer service, using named accounts. Raymond T. Halvorsen will be copied on the access list. Tomasz R. Kowalczyk confirmed that extracts will be processed in data centers in the United States, consistent with Section 4.4 of the Agreement and Section 6.4 of the DPA.

9.4 **Privacy.** Marguerite L. Osei asked how government-issued identification numbers recorded at check-in will be handled during migration. Tomasz R. Kowalczyk said the migration will map those fields to the designated identification fields in the Platform. Annex 1 to the DPA lists them as Sensitive Data. Marguerite L. Osei asked that Gavour review the field mapping for identification data before the first trial migration. Tikos agreed to provide the mapping for review as part of the Solution Design Document.

9.5 **Payment card data.** Raymond T. Halvorsen confirmed that no full payment card numbers will be included in the extracts. Payment card information will move only as tokenized references through the payment gateway integration described in Section 4.4(a) of the SOW. Tikos confirmed this approach.

9.6 **Retention settings.** Marguerite L. Osei said Gavour will provide its intended data retention settings for guest profiles before Phase 1 configuration is complete, so they can be configured in the Platform from Go-Live.

## 10. INTEGRATIONS

10.1 Wen-Li Haddad walked through each integration in Section 4.4 of the SOW.

10.2 **Payment gateway.** Gavour uses one gateway across the portfolio. Tikos confirmed that the gateway is supported through the standard interfaces described in the Documentation. Gavour will arrange the gateway credentials and any merchant account configuration.

10.3 **Door locks.** Priya N. Castellanos said at least two door lock systems are in use across the portfolio. Several properties have older encoders that may need firmware updates. Under Section 4.4 of the SOW, Gavour is responsible for getting any cooperation, credentials or licenses it needs from its lock vendors. Any hardware or firmware updates are Gavour's responsibility under Section 2.2(f) of the SOW and Section 5.2 of the Agreement. Logged as risk R-03.

10.4 **Telephone and call accounting.** To be confirmed in Attachment 2. No concerns were raised.

10.5 **General ledger export.** Owen F. Laskaris will provide the chart of accounts and the general ledger code structure during the finance workshop. The export file format will be agreed in the Solution Design Document.

10.6 **Single sign-on.** Raymond T. Halvorsen confirmed that Gavour wants single sign-on for Authorized Users through its identity provider, which Section 4.4(e) of the SOW allows at Gavour's election. Wen-Li Haddad will send the configuration guide from the Documentation. Raymond T. Halvorsen asked that administrator accounts used by Tikos implementation staff during configuration be reviewed and disabled once each Phase is complete. Tikos agreed to include this in the cutover checklist.

## 11. TESTING AND ENVIRONMENTS

11.1 Marcus D. Oyelaran confirmed that Tikos will provide a temporary implementation environment for testing and training during the Implementation Services, as described in Section 4.5 of the SOW. The environment will be decommissioned after the final Hypercare Period.

11.2 Tikos will carry out system testing before making the configured Platform available for user acceptance testing. Tikos will prepare the user acceptance test scripts from the accepted Solution Design Document. Gavour will execute them according to the Project Plan.

11.3 Raymond T. Halvorsen asked that only de-identified or synthetic guest data be used in the implementation environment unless Gavour's information security team agrees otherwise in writing. Tomasz R. Kowalczyk said trial migrations are normally run into the implementation environment and use real extracts so that the reconciliation is meaningful. After discussion, the group agreed that Tikos will describe the security controls for the implementation environment in the Solution Design Document, and Raymond T. Halvorsen will confirm whether real extracts may be used there. Logged as decision pending D-03.

## 12. TRAINING AND GO-LIVE SUPPORT

12.1 Imani L. Prescott summarized the training plan under Section 4.6 of the SOW:

(a) administrator training for up to twelve (12) Gavour corporate and property administrators, delivered remotely in up to four (4) sessions;

(b) train-the-trainer sessions in person at one (1) Covered Property in each Phase. The group provisionally proposed GBH-001 for Phase 1, GBH-009 for Phase 2 and GBH-017 for Phase 3;

(c) on-site end-user training at each Covered Property during the five (5) days before its Go-Live; and

(d) access to Tikos's online training library and role-based materials, which Gavour may copy and adapt for internal training.

12.2 Delphine A. Mercer asked that end-user training be scheduled around shift patterns so that overnight front desk and night audit staff can attend. Imani L. Prescott agreed to offer at least one early-morning session at each property.

12.3 **Go-Live support.** Renata V. Solano confirmed the Go-Live support described in Section 4.7 of the SOW. This includes on-site support by at least one implementation consultant for the first two (2) days after each Go-Live, remote support for the following three (3) days, and hypercare for fourteen (14) days after the last Go-Live in each Phase.

12.4 **Night audit.** Carlos E. Ventimiglia asked that the first night audit at each property be supported live by a Tikos consultant. Renata V. Solano confirmed that the on-site Go-Live support period covers the first night audits. Tikos will schedule its on-site consultant accordingly.

12.5 **Support handover.** Sean P. Whitlock described the support channels in Section 4.1 of the Quality Agreement and explained that Severity 1 and Severity 2 Incidents must be reported by telephone. Gavour will designate named support contacts under Section 7.3 of the Order Form before the first Phase 1 Go-Live.

## 13. RISKS

13.1 The following initial risks were logged:

| ID | Risk | Owner | Mitigation |
|---|---|---|---|
| R-01 | Availability of property staff for discovery workshops during spring occupancy | Gavour (J. Whitfield) | Confirm workshop participants by March 18; offer remote attendance where possible |
| R-02 | Lead time for Legacy System extracts from one legacy vendor | Gavour (P. Castellanos) | Contact vendor week of March 16; reflect lead time in Project Plan |
| R-03 | Older door lock encoders at certain properties may need firmware updates | Gavour (P. Castellanos) | Confirm versions in Attachment 2; schedule any updates well before Go-Live |
| R-04 | Variation in local tax structures across six states | Tikos (W. Haddad) | Collect tax tables in finance workshop; include tax test cases in user acceptance testing |
| R-05 | Go-Live dates in Phase 3 falling close to the year-end holiday period | Tikos (R. Solano) | Plan Phase 3 Go-Lives for February 2027, consistent with Attachment 1 |

## 14. DECISIONS

14.1 **Decisions made.**

(a) D-01: Weekly status reports will be issued each Friday, starting March 20, 2026.

(b) D-02: Steering committee meetings will be held on the second Thursday of each month, starting April 9, 2026.

14.2 **Decisions pending.**

(a) D-03: Whether real Legacy System extracts may be loaded into the implementation environment for trial migrations (owner: R. Halvorsen; due: on review of the Solution Design Document).

(b) D-04: Whether Gavour will request migration of folio detail older than thirty-six (36) months through a change request, or keep legacy archive access instead (owner: O. Laskaris; due: April 3, 2026).

(c) D-05: Order of Go-Lives within Phase 1 (owner: D. Mercer; due: with Gavour's comments on the draft Project Plan).

## 15. ACTION ITEMS

| No. | Action | Owner | Due |
|---|---|---|---|
| 1 | Circulate kickoff notes | R. Solano | March 17, 2026 |
| 2 | Send list of Gavour users for project workspace access | J. Whitfield | March 18, 2026 |
| 3 | Confirm discovery workshop participants and attendance mode | J. Whitfield | March 18, 2026 |
| 4 | Contact legacy vendor about extract lead times | P. Castellanos | March 20, 2026 |
| 5 | Provide draft Attachment 2 (Legacy Systems and third-party systems) | P. Castellanos | March 31, 2026 |
| 6 | Provide tax tables for each Covered Property | A. Brightwater | March 30, 2026 |
| 7 | Provide chart of accounts and general ledger code structure | O. Laskaris | March 30, 2026 |
| 8 | Provide blackout periods for Phase 1 Covered Properties | D. Mercer | March 27, 2026 |
| 9 | Send single sign-on configuration guide | W. Haddad | March 20, 2026 |
| 10 | Confirm provisioning of the production tenant before the Subscription Start Date | D. Okafor / R. Solano | March 31, 2026 |
| 11 | Deliver Project Plan | R. Solano | April 3, 2026 |
| 12 | Deliver draft Solution Design Document, including identification data field mapping and implementation environment security controls | W. Haddad | April 10, 2026 |
| 13 | Provide intended guest profile data retention settings | M. Osei | Before completion of Phase 1 configuration |
| 14 | Designate named support contacts under Section 7.3 of the Order Form | P. Castellanos | Before first Phase 1 Go-Live |
| 15 | Raise per-property service level scope reporting with Tikos reporting team | S. Whitlock | March 27, 2026 |

## 16. NEXT MEETINGS

16.1 Project manager call: Tuesday, March 17, 2026, 10:00 a.m. Eastern Time.

16.2 First discovery workshop (front office and cashiering): Monday, March 23, 2026, at The Meeting Street House.

16.3 First steering committee meeting: Thursday, April 9, 2026, 2:00 p.m. Eastern Time, by videoconference.

## 17. CORRECTIONS

17.1 Please send any corrections to these notes to Renata V. Solano (rsolano@tikoshospitality.com), with a copy to Jordan K. Whitfield (jwhitfield@gavourhotels.com). Corrections received after circulation will be recorded in the minutes of the next steering committee meeting.

*End of notes.*