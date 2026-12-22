# LOOMSIGHT IMPLEMENTATION PROJECT: KICKOFF MEETING MINUTES

**Project:** LoomSight Implementation at Nailus Technical Fabrics, Inc.
**Meeting:** Implementation Kickoff (Phase 1 and overall program)
**Date and Time:** March 10, 2026, 9:00 a.m. to 3:30 p.m. Eastern Time
**Location:** Nailus Technical Fabrics, Inc., Greenville, South Carolina plant, Training Room B, 1180 Pelham Industrial Drive, Greenville, South Carolina 29615 (with video conference link for remote attendees)
**Minutes Reference:** VS-NTF-MIN-001
**Prepared by:** Tobias N. Whitcombe, Implementation Project Lead, Vosand Systems LLC
**Reviewed by:** Garrett L. Ostrander, Project Manager, Nailus Technical Fabrics, Inc.
**Circulated:** March 12, 2026

---

## 1. ATTENDEES

### 1.1 Nailus Technical Fabrics, Inc. ("Nailus")

| Name | Role | Attendance |
|---|---|---|
| Garrett L. Ostrander | Project Manager | In person |
| Celeste M. Vandiver | Greenville, South Carolina plant site contact | In person |
| Rafael J. Okonkwo | Dalton, Georgia plant site contact | Video |
| Hannah P. Steinmetz | Quality Lead | In person |
| Wesley T. Albrecht | Information Security contact | In person (morning session) |
| Derek A. Mullins | Manufacturing Engineering Manager, Greenville | In person |
| Joanna F. Reyes | ERP Systems Analyst, Information Technology | Video |

### 1.2 Vosand Systems LLC ("Vosand")

| Name | Role | Attendance |
|---|---|---|
| Tobias N. Whitcombe | Implementation Project Lead | In person |
| Priya S. Ramanathan | Technical Lead | In person |
| Dana R. Kowalczyk | Account Executive | In person (morning session) |
| Martin E. Solberg | Quality Lead (vision inspection) | In person |
| Lorraine A. Beckett | Finance Contact | Video (item 9 only) |

### 1.3 Apologies

None.

---

## 2. PURPOSE OF MEETING AND OPENING REMARKS

2.1 Mr. Ostrander opened the meeting and welcomed the Vosand team to the Greenville, South Carolina plant. He explained that the meeting had three aims. The first was to confirm the scope, phasing and governance of the Implementation Services under the Software License Agreement dated as of March 2, 2026 (the "Agreement") and Order Form No. 1 (Reference VS-NTF-OF-001). The second was to agree the near-term deliverables that lead to the final Implementation Plan. The third was to identify early dependencies and risks for Phase 1.

2.2 Ms. Kowalczyk thanked Nailus on behalf of Vosand and confirmed that the Vosand implementation team named in Item 10 of the Commercial Terms was in place. She noted that Mr. Whitcombe and Ms. Ramanathan are the project lead and technical lead designated under Section 15.4 of the Agreement.

2.3 The attendees agreed that capitalized terms in these minutes have the meanings given in the Agreement, Order Form No. 1, the Service Level Schedule, the Data Processing Addendum and the Quality Agreement.

2.4 These minutes record the discussions and actions agreed at the meeting. They are a working project record. They do not amend the Agreement or any document forming part of it. Any amendment must be made in accordance with Section 17.4 of the Agreement, and any change to the scope of the Implementation Services must be made by change request under Section 3.7 of the Agreement.

---

## 3. CONTRACT SCOPE OVERVIEW

3.1 Mr. Whitcombe gave a short overview of the contracted scope, which the attendees confirmed:

(a) **Licensed Software:** LoomSight manufacturing execution suite (line monitoring, operator log-in, vision defect inspection modules).

(b) **Licensed Sites:** Greenville, South Carolina plant and Dalton, Georgia plant.

(c) **Deployment quantities (Item 8):**

| Module | Greenville, South Carolina plant | Dalton, Georgia plant |
|---|---|---|
| Line monitoring | Up to 14 production lines | Up to 9 production lines |
| Operator log-in | Up to 120 operator log-in terminals | Up to 80 operator log-in terminals |
| Vision defect inspection | Up to 10 inspection stations | Up to 6 inspection stations |

(d) **Integrations (Special Term S-2):** the ERP interface, the PLC data acquisition interfaces for line monitoring, and the reporting export from the vision defect inspection module to Nailus's quality management system.

(e) **Rollout Phases (Item 11):** Phase 1 (Greenville, target September 30, 2026), Phase 2 (Dalton, target March 31, 2027) and Phase 3 (stabilization and knowledge transfer across both Licensed Sites, target June 30, 2027).

3.2 Mr. Mullins asked whether the line count at Greenville included the two needle-punch lines that are being recommissioned in the second quarter. Mr. Whitcombe confirmed that the 14-line allowance covers all lines currently identified on the Greenville line list, including the two recommissioned lines. Ms. Vandiver will send the current line list so that it can be attached to the draft Implementation Plan.

3.3 Mr. Okonkwo confirmed that the Dalton line list is stable at nine production lines and six inspection positions, and that no change is planned before Phase 2.

---

## 4. DELIVERY OF LICENSED SOFTWARE AND ENVIRONMENTS

4.1 Ms. Ramanathan reported that Vosand delivered the Licensed Software, the Documentation and the license keys for the Greenville test environment electronically on March 9, 2026, within the ten (10) Business Day period in Section 3.1 of the Agreement. Ms. Reyes confirmed receipt of the download credentials.

4.2 License keys for the Dalton, Georgia plant were included in the same delivery. They will not be activated until the Phase 2 installation begins.

4.3 The parties discussed the environments to be maintained at each Licensed Site:

(a) a test environment at Greenville, to be used for configuration, integration testing and testing of Updates before installation in Live Production, consistent with Section 8.4 of the Service Level Schedule;

(b) a production environment at Greenville; and

(c) a production environment at Dalton, with Dalton testing to be carried out in the Greenville test environment unless the Implementation Plan provides otherwise.

4.4 Ms. Ramanathan noted that the operator log-in server will be installed on premises at each Licensed Site, so that fingerprint templates are generated and stored locally, as described in Annex 2 to the Data Processing Addendum.

---

## 5. IMPLEMENTATION PLAN AND VALIDATION PLAN

### 5.1 Timetable

5.1.1 Mr. Whitcombe confirmed that Vosand will deliver the draft Implementation Plan for each Licensed Site no later than April 1, 2026, being thirty (30) days after the Effective Date under Section 3.2 of the Agreement. Nailus will then have fifteen (15) Business Days to provide comments.

5.1.2 Ms. Steinmetz noted that, under Section 4.1 of the Quality Agreement, the draft Validation Plan for the Greenville, South Carolina plant must be delivered together with the draft Implementation Plan. Mr. Solberg confirmed that Vosand will deliver both documents on the same date. The Dalton Validation Plan will follow no later than thirty (30) days before the scheduled start of installation at Dalton under Phase 2.

5.1.3 Mr. Ostrander reminded the meeting that Milestone M1 (agreement of the final Implementation Plan for both Licensed Sites) is the first payment milestone under Item 6 of the Commercial Terms. Both parties wish to reach M1 by the end of April 2026, if review cycles permit.

### 5.2 Expected Content

5.2.1 The attendees agreed that the draft Implementation Plan should contain, at a minimum:

(a) a task list and Gantt chart for each Phase, with milestones aligned to M1 through M6;

(b) a responsibility assignment for each task, identifying Vosand, Nailus or joint responsibility;

(c) the hardware and environment responsibilities of Nailus under Section 3.4(b) of the Agreement, cross-referenced to the specification to be delivered under Special Term S-1;

(d) acceptance criteria for each module at each Licensed Site, with the vision defect inspection criteria to be drawn from the Validation Plan;

(e) the training schedule under Special Term S-6;

(f) the cutover approach for each production line, including fallback to current manual procedures during Go-Live; and

(g) a risk and dependency register.

5.2.2 Mr. Mullins asked that cutover be sequenced by line, with no more than two lines cut over in any single shift at Greenville. Mr. Whitcombe agreed to reflect this in the draft.

### 5.3 Hardware Specification

5.3.1 Ms. Ramanathan confirmed that Vosand will deliver the written hardware and environment specification required by Special Term S-1 no later than March 30, 2026, being twenty (20) Business Days after the Order Form Date. The specification will cover servers, network, cameras, lighting and terminals for each module at each Licensed Site.

5.3.2 Mr. Mullins noted that Nailus procurement lead times for line-scan cameras and LED line lights are currently eight to ten weeks. He asked whether Vosand could provide the camera and lighting portion of the specification earlier. Ms. Ramanathan agreed to provide a preliminary camera and lighting specification for the Greenville inspection stations by March 20, 2026, on the understanding that it may be refined in the full specification.

5.3.3 Vosand confirmed that it will review Nailus's proposed equipment selections within ten (10) Business Days of receipt, as provided in Special Term S-1.

---

## 6. QUALITY AND VISION INSPECTION VALIDATION

6.1 Ms. Steinmetz and Mr. Solberg led this item. Mr. Solberg confirmed that Vosand notified Nailus of his appointment as Vosand's Quality Lead by email on March 6, 2026, in accordance with Section 3.1 of the Quality Agreement.

6.2 The Quality Leads reviewed the responsibility matrix in Section 3.2 of the Quality Agreement. No changes were proposed.

6.3 **Product Families.** Ms. Steinmetz presented a preliminary list of Product Families for the Greenville inspection stations:

(a) woven and nonwoven geotextiles, heavy basis weight (above 400 g/m²);

(b) nonwoven geotextiles, light and medium basis weight;

(c) needle-punched industrial filtration media, standard finish; and

(d) needle-punched industrial filtration media, singed and calendered finish.

Mr. Solberg advised that groups (c) and (d) may require separate Defect Models because of the different surface appearance after singeing and calendering. The Quality Leads agreed to treat them as separate Product Families for planning purposes.

6.4 **Defect Catalogue.** Ms. Steinmetz will provide the draft Defect Catalogue for each Product Family by March 27, 2026. Mr. Solberg will advise in writing on detectable defect types and minimum sizes under Section 4.2 of the Quality Agreement within ten (10) Business Days of receipt.

6.5 **Challenge Sets.** Nailus quality personnel will begin assembling Challenge Sets from retained defect samples and production rolls set aside in recent quarters. Ms. Steinmetz noted that thin spots and needle lines are under-represented in the retained samples, and that Nailus may need to produce deliberate defect samples on a pilot line. Mr. Solberg agreed to provide guidance on the minimum number of defects of each type needed to support the sample sizes in the Validation Plan.

6.6 **Feasibility trials.** The Quality Leads agreed that Vosand will run a pre-installation feasibility trial on recorded image sequences from one Greenville line during April 2026, to inform the Acceptance Criteria under Section 4.3 of the Quality Agreement. Ms. Vandiver will arrange temporary camera access on Line G-07 for the image capture.

6.7 **Link to acceptance.** The attendees noted that, under Special Term S-4 and Section 5.7 of the Quality Agreement, Go-Live of the vision defect inspection module at each inspection station will not occur until Nailus's Quality Lead has approved the Validation Report for that station.

---

## 7. INTEGRATIONS

7.1 **ERP interface.** Ms. Reyes described Nailus's enterprise resource planning environment and the current flow of production orders, material consumption and finished-roll reporting. Ms. Ramanathan confirmed that the bidirectional interface under Special Term S-2(a) will use Vosand's standard ERP connector, configured for Nailus's order and roll identifier formats. Ms. Reyes will provide sample production order and roll label data, scrubbed of customer names, by March 20, 2026.

7.2 **PLC data acquisition.** Mr. Mullins confirmed that most Greenville lines use a common PLC platform, but that two older carding lines use a legacy controller. Ms. Ramanathan noted that the legacy controllers may require a protocol gateway. She will confirm in the hardware specification whether the gateway is a Nailus or Vosand item. Mr. Okonkwo will provide an inventory of Dalton PLCs by April 10, 2026, so that the Phase 2 approach can be planned early.

7.3 **Quality reporting export.** Ms. Steinmetz explained the format Nailus uses for roll-level defect maps and certificates of analysis for its major geotextile customers. The export format under Special Term S-2(c) will be agreed in the Implementation Plan. Ms. Steinmetz will provide two customer-specific templates.

7.4 Ms. Ramanathan confirmed that each integration will be delivered, tested and documented as part of the relevant Phase. Nailus will give Vosand reasonable notice of any change to its own systems that affects an integration, as Special Term S-2 requires. Ms. Reyes noted that a minor ERP upgrade is scheduled for July 2026 and will be added to the dependency register.

---

## 8. INFORMATION SECURITY AND DATA PROTECTION

8.1 **Remote access.** Mr. Albrecht described Nailus's approved remote access method for vendors: a brokered, multi-factor authenticated session through Nailus's privileged access gateway, with session recording. Ms. Ramanathan confirmed that Vosand's support engineers will use only that method, consistent with Section 4.6 of the Agreement and Section 6.3 of the Service Level Schedule. Mr. Albrecht will provision named accounts for the Vosand implementation team within five (5) Business Days of receiving the list of names.

8.2 **24x7 availability.** Mr. Albrecht confirmed that the gateway is available on a 24x7 basis, so that Vosand can access systems for Severity 1 Incidents outside Business Hours.

8.3 **Data location.** Ms. Ramanathan confirmed that any Licensee Data held by Vosand, including support ticket attachments in the Support Portal, will be stored only in data centers in the United States, as required by Special Term S-5 and Section 8 of the Data Processing Addendum.

8.4 **Subprocessors.** Ms. Ramanathan referred to the authorized Subprocessors listed in Annex 3 to the Data Processing Addendum. She noted that Carrow Field Services, Inc. will provide on-site installation and hypercare support at the Licensed Sites under Vosand's supervision. Ms. Vandiver asked that Carrow personnel complete Nailus's contractor safety induction before arriving on site. Mr. Whitcombe agreed, and confirmed that Carrow personnel will be bound by Nailus's site rules under Section 3.5 of the Agreement in the same way as Vosand personnel.

8.5 **Operator log-in configuration.** The parties discussed the operator log-in module:

(a) Ms. Ramanathan confirmed that the module supports badge and PIN log-in at every terminal, as well as fingerprint log-in, as required by Section 5.4 of the Data Processing Addendum. Nailus will decide which log-in methods will be enabled at each terminal.

(b) Under Section 5.3 of the Data Processing Addendum, Nailus will notify Vosand in writing of its retention periods for Operator Biometric Data before Go-Live of the operator log-in module at each Licensed Site. Mr. Ostrander will coordinate this with Nailus Human Resources and Legal.

(c) Ms. Ramanathan confirmed that raw fingerprint images are discarded once enrolment is complete, and that templates are not transmitted to Vosand's support environment.

(d) Mr. Ostrander noted that Nailus Human Resources will manage employee communications about the new log-in terminals. Vosand will provide a short, non-technical description of how the operator log-in module works for use in those communications.

8.6 **Security documentation.** Mr. Albrecht requested Vosand's most recent independent security audit report under Section 6.6 of the Agreement. Ms. Kowalczyk will arrange for it to be provided under the confidentiality terms of Section 8 of the Agreement.

---

## 9. COMMERCIAL AND ADMINISTRATIVE MATTERS

9.1 Ms. Beckett joined by video for this item.

9.2 **Purchase order.** Mr. Ostrander confirmed that Nailus will issue its purchase order number for Order Form No. 1 by March 16, 2026, within ten (10) Business Days after the Order Form Date, as Item 7(d) of the Commercial Terms requires.

9.3 **Remittance details.** Ms. Beckett confirmed that Vosand will send its remittance account designation on letterhead, signed by an authorized officer, under Item 7(e). Nailus Accounts Payable will verify the account by telephone with Ms. Beckett at (919) 555-0110 before the first payment.

9.4 **First Annual License Fee invoice.** Ms. Beckett confirmed that the invoice for the first year's Annual License Fee of $412,000 was issued on March 2, 2026, in accordance with Section 5.2 of the Agreement and Item 7(a). It will be reissued with Nailus's purchase order number once received, so that it meets the invoice requirements in Item 7(d). Payment terms are forty-five (45) days after receipt of the compliant invoice, under Section 5.3 of the Agreement.

9.5 **Implementation Fees.** The attendees noted that the Implementation Fees of $286,500 are fixed and payable on completion of milestones M1 to M6. Each milestone invoice requires prior written confirmation of completion from Nailus's project manager.

9.6 **Expenses.** Mr. Ostrander reminded Vosand that reimbursable travel and out-of-pocket expenses are capped at $38,000 across both Licensed Sites under Item 12, and must be pre-approved under Section 5.8 of the Agreement and incurred in accordance with Nailus's travel and expense policy. Mr. Ostrander will send the policy to Mr. Whitcombe. Mr. Whitcombe will provide a monthly expense forecast with each status report.

9.7 **Parent guaranty.** Ms. Kowalczyk confirmed that the guaranty to be delivered by Vosand Group Holdings, Inc. under Section 14.4 of the Agreement is in final form and is expected to be signed and delivered within the period that Section requires. Mr. Ostrander noted this for follow-up by Nailus Legal.

---

## 10. TRAINING PLAN

10.1 Mr. Whitcombe presented the minimum training allocation set out in Special Term S-6:

| Audience | Greenville, South Carolina plant | Dalton, Georgia plant |
|---|---|---|
| Line operators (shift-based sessions) | 12 sessions | 8 sessions |
| Line supervisors | 4 sessions | 3 sessions |
| Quality personnel (vision defect inspection) | 4 sessions | 3 sessions |
| System administrators | 2 sessions | 2 sessions |

10.2 Ms. Vandiver asked that Greenville operator sessions be split evenly across the four rotating shift crews, and held during the first two hours of each shift where possible. Mr. Whitcombe agreed to schedule them accordingly in the Implementation Plan.

10.3 Ms. Steinmetz asked that quality personnel training be completed before Performance Qualification begins, so that Nailus quality technicians can take part in the PQ production runs as Section 3.5 of the Quality Agreement contemplates.

10.4 Vosand will run one train-the-trainer program at each Licensed Site. Nailus will nominate two trainers per site by May 15, 2026.

10.5 Written training materials will be provided for each session. Nailus may copy them internally under Section 2.3 of the Agreement.

---

## 11. SUPPORT, HYPERCARE AND SERVICE MANAGEMENT

11.1 **Support coverage.** Ms. Ramanathan summarized the support arrangements under the Service Level Schedule, including 24x7 telephone support for Severity 1 Incidents affecting Live Production at either Licensed Site, on the dedicated line (919) 555-0199.

11.2 **Pre-Go-Live Incidents.** The attendees noted that, under Section 4.4 of the Service Level Schedule, Incidents arising before Go-Live are handled under the Implementation Plan and Section 3.6 of the Agreement. Service Credits do not accrue for them, but the Response Times and Resolution Times still apply.

11.3 **Hypercare.** Mr. Whitcombe confirmed that Vosand will provide on-site hypercare at each Licensed Site for the ten (10) production days immediately following Go-Live, with at least one qualified engineer on site for each production shift, under Item 13 and Section 7 of the Service Level Schedule. Ms. Vandiver asked that the vision inspection hypercare engineer be the same person who carried out Defect Model tuning during PQ, if possible. Mr. Solberg will try to arrange this.

11.4 **Authorized support contacts.** Nailus will designate up to twelve (12) authorized support contacts at each Licensed Site and at its Greenville head office under Section 3.5 of the Service Level Schedule. Mr. Ostrander will provide the initial list before the first Go-Live.

11.5 **Service managers.** Each party will appoint a service manager under Section 13.1 of the Service Level Schedule before the first Go-Live. Monthly service review meetings will begin after the first Go-Live, as provided in Section 13.2 of the Service Level Schedule.

11.6 **Escalation contacts.** Ms. Kowalczyk will provide the names and contact details of Vosand's Level 1 to Level 3 escalation contacts under Section 6.4 of the Service Level Schedule.

---

## 12. PROJECT GOVERNANCE

12.1 **Weekly project meeting.** The project managers will hold a weekly project meeting by video conference every Tuesday at 10:00 a.m. Eastern Time, starting March 17, 2026. Standing attendees will be Mr. Ostrander, Mr. Whitcombe, Ms. Ramanathan and the site contact for the Licensed Site in the active Phase.

12.2 **Status reports.** Mr. Whitcombe will circulate a written status report by close of business each Monday. Each report will cover progress against the Implementation Plan, upcoming tasks, open risks and issues, decisions required, and the expense forecast.

12.3 **Steering committee.** A steering committee will meet monthly during Phase 1 and Phase 2. Members will include Renata K. Whitlow (Chief Operating Officer, Nailus), Mr. Ostrander, Ms. Steinmetz, Ms. Kowalczyk and Mr. Whitcombe. The first steering committee meeting is proposed for April 14, 2026, after delivery of the draft Implementation Plan.

12.4 **Change requests.** The attendees confirmed that any change to the scope, timeline or Fees for the Implementation Services must be raised by written change request and agreed in writing by both parties under Section 3.7 of the Agreement. Vosand will use a standard change request form, which Mr. Whitcombe will circulate with the first status report.

12.5 **Quality reviews.** The Quality Leads will hold quality review meetings under Section 11.1 of the Quality Agreement. During implementation, they will meet every two weeks in addition to the quarterly meetings the Quality Agreement requires.

12.6 **Phase 2 approval.** Mr. Ostrander noted that Phase 2 at the Dalton, Georgia plant will begin only on Nailus's written approval, which Nailus may give once acceptance at Greenville is complete, as provided in Item 11. Mr. Okonkwo asked that Dalton be kept informed of Phase 1 lessons learned so that the Phase 2 configuration templates can be prepared in good time.

---

## 13. RISKS AND DEPENDENCIES

13.1 The attendees identified the following initial risks and dependencies, which Mr. Whitcombe will enter in the project risk register:

| No. | Risk or dependency | Owner | Mitigation |
|---|---|---|---|
| R1 | Lead times of eight to ten weeks for cameras and line lights at Greenville could delay installation | Nailus (D. Mullins) | Preliminary camera and lighting specification by March 20, 2026 (item 5.3.2) |
| R2 | Legacy PLCs on two Greenville carding lines may need a protocol gateway | Vosand (P. Ramanathan) | Confirm approach and responsibility in the S-1 specification |
| R3 | Challenge Sets may lack enough examples of thin spots and needle lines | Nailus (H. Steinmetz) | Pilot line production of deliberate defect samples; Vosand guidance on sample sizes |
| R4 | July 2026 ERP upgrade could affect the ERP interface during Phase 1 testing | Nailus (J. Reyes) | Add to Implementation Plan; regression test interface after upgrade |
| R5 | Shift-based operator training could compete with peak production in the third quarter | Nailus (C. Vandiver) | Schedule training early in each shift; complete before cutover of each line |
| R6 | Different surface appearance of singed and calendered filtration media may lengthen Defect Model tuning | Vosand (M. Solberg) | Separate Product Families; feasibility trial in April 2026 |
| R7 | Contractor safety induction for Carrow Field Services personnel must be completed before site access | Vosand (T. Whitcombe) | Submit names to Greenville safety office at least five Business Days before arrival |

13.2 No risk was rated high at this stage. The register will be reviewed at each weekly project meeting.

---

## 14. SITE WALK

14.1 Between 1:00 p.m. and 2:30 p.m., Ms. Vandiver and Mr. Mullins led a walk of the Greenville production floor for the Vosand attendees. They visited:

(a) the carding and needle-punch lines G-01 to G-08, including the proposed terminal positions for operator log-in;

(b) the calender and finishing area, including the proposed positions of inspection stations at the winders of Lines G-05, G-06 and G-07;

(c) the server room in the main plant building, where the on-premises operator log-in server and LoomSight application servers will be installed; and

(d) the quality laboratory, where reference inspection is performed and where Reference Standards will be stored under Section 6.3 of the Quality Agreement.

14.2 Observations from the walk:

(a) Ms. Ramanathan noted that ambient light from the skylights above Lines G-05 and G-06 may affect image capture at the proposed inspection positions. Shrouding of the inspection stations will be considered in the S-1 specification.

(b) Mr. Solberg noted that the winder vibration at Line G-07 should be measured before camera mounts are specified. Mr. Mullins will arrange a vibration measurement.

(c) Ms. Vandiver confirmed that the server room has spare rack capacity and redundant power for the LoomSight servers.

(d) Ms. Ramanathan noted that terminals in the carding area will need dust-rated enclosures. This will be reflected in the S-1 specification.

---

## 15. ACTION ITEMS

| No. | Action | Owner | Due date |
|---|---|---|---|
| A1 | Send current Greenville line list, including recommissioned needle-punch lines | C. Vandiver | March 13, 2026 |
| A2 | Issue Nailus purchase order number for Order Form No. 1 | G. Ostrander | March 16, 2026 |
| A3 | Provide list of Vosand implementation personnel for remote access accounts | P. Ramanathan | March 13, 2026 |
| A4 | Provision named remote access accounts for Vosand team | W. Albrecht | Five Business Days after receipt of A3 |
| A5 | Send remittance account designation on letterhead | L. Beckett | March 13, 2026 |
| A6 | Provide preliminary camera and lighting specification for Greenville inspection stations | P. Ramanathan | March 20, 2026 |
| A7 | Provide scrubbed sample production order and roll label data | J. Reyes | March 20, 2026 |
| A8 | Provide draft Defect Catalogue for each Greenville Product Family | H. Steinmetz | March 27, 2026 |
| A9 | Deliver full hardware and environment specification under Special Term S-1 | P. Ramanathan | March 30, 2026 |
| A10 | Deliver draft Implementation Plan for each Licensed Site and draft Greenville Validation Plan | T. Whitcombe / M. Solberg | April 1, 2026 |
| A11 | Provide inventory of Dalton PLCs | R. Okonkwo | April 10, 2026 |
| A12 | Provide guidance on minimum Challenge Set composition | M. Solberg | March 27, 2026 |
| A13 | Arrange camera access on Line G-07 for feasibility image capture | C. Vandiver | March 31, 2026 |
| A14 | Arrange vibration measurement at Line G-07 winder | D. Mullins | March 31, 2026 |
| A15 | Provide most recent independent security audit report | D. Kowalczyk | March 20, 2026 |
| A16 | Provide non-technical description of the operator log-in module for employee communications | P. Ramanathan | April 3, 2026 |
| A17 | Send Nailus travel and expense policy to Vosand | G. Ostrander | March 13, 2026 |
| A18 | Provide two customer-specific defect map and certificate of analysis templates | H. Steinmetz | March 27, 2026 |
| A19 | Provide Vosand Level 1 to Level 3 escalation contacts | D. Kowalczyk | March 20, 2026 |
| A20 | Circulate standard change request form | T. Whitcombe | March 16, 2026 |
| A21 | Enter initial risks R1 to R7 in project risk register | T. Whitcombe | March 16, 2026 |
| A22 | Coordinate with Nailus Human Resources and Legal on Operator Biometric Data retention periods to be notified under DPA Section 5.3 | G. Ostrander | Before Go-Live of operator log-in module at Greenville |
| A23 | Nominate two train-the-trainer candidates per Licensed Site | C. Vandiver / R. Okonkwo | May 15, 2026 |

---

## 16. NEXT MEETINGS

16.1 First weekly project meeting: Tuesday, March 17, 2026, 10:00 a.m. Eastern Time, by video conference.

16.2 First Quality Lead working session: Wednesday, March 25, 2026, 1:00 p.m. Eastern Time, by video conference.

16.3 Draft Implementation Plan walkthrough: week of April 6, 2026, at the Greenville, South Carolina plant (date to be confirmed).

16.4 First steering committee meeting: Tuesday, April 14, 2026 (proposed).

---

## 17. APPROVAL OF MINUTES

17.1 Attendees are asked to send any corrections to these minutes to Mr. Whitcombe (twhitcombe@vosandsystems.com) and Mr. Ostrander (gostrander@nailusfabrics.com) by March 17, 2026. If no corrections are received by that date, the minutes will be treated as an accurate record of the meeting and filed in the project document repository.

17.2 The minutes will be formally approved as the first item of business at the weekly project meeting on March 17, 2026.

**Prepared by:**

Tobias N. Whitcombe
Implementation Project Lead, Vosand Systems LLC
March 12, 2026

**Reviewed by:**

Garrett L. Ostrander
Project Manager, Nailus Technical Fabrics, Inc.
March 12, 2026

**Distribution:** All attendees; Renata K. Whitlow (Chief Operating Officer, Nailus Technical Fabrics, Inc.); project document repository.