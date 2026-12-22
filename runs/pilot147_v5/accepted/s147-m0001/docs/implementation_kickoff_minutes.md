# MINUTES OF MEETING

## FoguvTrace Implementation Kickoff Meeting

**Project:** FoguvTrace Platform Implementation, Mekeis Organic Dairy Cooperative, Inc.
**Meeting type:** Implementation kickoff (Milestone M1, project initiation)
**Date:** Thursday, July 11, 2024
**Time:** 9:00 a.m. to 3:30 p.m. Eastern Time
**Location:** Mekeis Organic Dairy Cooperative, Inc., Board Room, 1480 Creamery Road, Dover, Delaware 19904, with video conference link for remote attendees
**Minutes prepared by:** Jordan M. Pellegrino, Project Coordinator, Mekeis Organic Dairy Cooperative, Inc.
**Status:** Final. Approved at the weekly implementation status meeting of July 18, 2024.

---

## 1. Attendance

**1.1 Mekeis Organic Dairy Cooperative, Inc. ("Mekeis")**

| Name | Title | Attendance |
|---|---|---|
| Margaret L. Henning | Chief Executive Officer | In person (opening session only) |
| Priya N. Castellano | Director of Information Systems; Mekeis Project Manager | In person |
| Sandra K. Lindqvist | Plant Operations Manager | In person |
| Helen R. Marsh | Quality Assurance Manager | In person |
| Raymond T. Oduya | Plant Manager, Dover | In person |
| Luis M. Ferreira | Plant Manager, Smyrna | Video |
| Carla J. Benedetto | Route and Fleet Coordinator | In person |
| Nathan E. Sorensen | Organic Compliance Lead | In person |
| Gregory P. Whitcombe | Controller | In person (Item 9 only) |
| Jordan M. Pellegrino | Project Coordinator (minutes) | In person |

**1.2 Foguv Systems, LLC ("Foguv")**

| Name | Title | Attendance |
|---|---|---|
| Daniel R. Okafor | Chief Executive Officer | Video (opening session only) |
| Elena V. Marchetti | Senior Implementation Manager | In person |
| Marcus J. Bellweather | Customer Success Manager | In person |
| Anjali R. Deshmukh | Lead Integration Engineer | In person |
| Owen T. Kaczmarek | Data Migration Specialist | Video |
| Rebecca S. Navarro | Training and Enablement Lead | Video |

**1.3 Apologies.** Thomas A. Reyes, General Counsel (Mekeis); Derek J. Albright, Maintenance and Reliability Lead (Mekeis).

---

## 2. Opening and Purpose of the Meeting

**2.1 Welcome.** Ms. Henning opened the meeting at 9:05 a.m. She welcomed the Foguv team to Dover and thanked both project teams for their work in the period leading up to signature of the Software License Agreement dated as of July 1, 2024 (the "Agreement"). She said the cooperative's board views the FoguvTrace platform as a central part of its plan to modernize collection routing and strengthen organic traceability across its member farms. She asked the project teams to raise problems early and openly.

**2.2 Foguv remarks.** Mr. Okafor joined by video. He thanked Mekeis for selecting FoguvTrace and confirmed that Foguv had assigned an experienced team to the project. He noted that Mekeis is one of Foguv's first cooperative customers to combine routing, herd-health monitoring and organic-certification traceability in a single deployment, and that Foguv considers the project a priority.

**2.3 Purpose.** Ms. Castellano stated the purposes of the meeting:

(a) introduce the project teams and confirm roles and responsibilities;

(b) walk through the implementation milestones and target completion dates set out in Exhibit A to the Agreement;

(c) begin work on the detailed implementation plan to be agreed under Section 3.2 of the Agreement;

(d) identify Mekeis dependencies under Section 4.1 of the Agreement and paragraph A.6 of Exhibit A;

(e) agree working arrangements, meeting cadence and project communications; and

(f) record initial risks and action items.

**2.4 Scope of these minutes.** These minutes record the discussion and agreed actions. Ms. Castellano reminded attendees that the minutes are a working record of the project and do not amend the Agreement, which may be amended only as provided in Section 14.2 of the Agreement. Ms. Marchetti agreed.

**2.5 Departures.** Ms. Henning and Mr. Okafor left the meeting at 9:40 a.m.

---

## 3. Roles and Responsibilities

**3.1 Mekeis Project Manager.** Ms. Castellano confirmed that Mekeis has designated her as its project manager under Section 4.1(b) of the Agreement, with authority to make decisions on Mekeis's behalf in connection with implementation. Mr. Pellegrino will support her as project coordinator and will maintain the project log, the action register and these minutes.

**3.2 Foguv implementation team.** Ms. Marchetti confirmed that she will lead the implementation for Foguv and will coordinate Foguv's integration, data migration and training personnel. Mr. Bellweather introduced himself as the customer success manager designated under Section 3.7 of the Agreement. He will be Mekeis's primary point of contact for commercial and account matters and for support matters after go-live. During implementation, day-to-day implementation questions should go to Ms. Marchetti.

**3.3 Workstream leads.** The meeting agreed the following workstream leads:

| Workstream | Mekeis Lead | Foguv Lead |
|---|---|---|
| Milk-collection routing and driver application | Carla J. Benedetto | Elena V. Marchetti |
| Milk Route Integration | Priya N. Castellano | Anjali R. Deshmukh |
| Plant receiving and laboratory interfaces | Raymond T. Oduya (Dover); Luis M. Ferreira (Smyrna) | Anjali R. Deshmukh |
| Herd-health monitoring | Helen R. Marsh | Elena V. Marchetti |
| Organic-certification traceability | Nathan E. Sorensen | Elena V. Marchetti |
| Historical data migration | Priya N. Castellano | Owen T. Kaczmarek |
| Training and change management | Sandra K. Lindqvist | Rebecca S. Navarro |

**3.4 Escalation within the project.** Issues that cannot be resolved at workstream level will be raised first with Ms. Castellano and Ms. Marchetti. Issues they cannot resolve will be referred to Ms. Lindqvist and Mr. Bellweather. The meeting noted that formal disputes, if any, are handled under the escalation procedure in Section 15.3 of the Agreement. No one expected to use it.

---

## 4. Overview of Platform Scope

**4.1 Modules.** Ms. Marchetti presented an overview of the three FoguvTrace modules described in paragraph A.1 of Exhibit A:

(a) the milk-collection routing module, including route planning and optimization, dynamic pickup scheduling, stop sequencing, the driver mobile application, tank pickup volume and temperature capture, and plant receiving reconciliation;

(b) the herd-health monitoring module, including member-farm herd records, animal health event logging, veterinary treatment records, withdrawal-period tracking, somatic cell count and milk-quality trending, and configurable alerts; and

(c) the organic-certification traceability module, including lot-level traceability from member farm to processing plant, organic system plan recordkeeping, input and treatment logs, audit trail reports, and certification packages for accredited certifying agents.

**4.2 Milk Route Integration.** Ms. Deshmukh described the Milk Route Integration under paragraph A.2 of Exhibit A. It will connect the Platform with Mekeis's tanker telematics devices, on-farm bulk-tank monitoring equipment at participating member farms, plant receiving and laboratory systems, and Mekeis's member-farm master records system. She explained that data from these sources flows into the Platform automatically without manual entry. Detailed integration specifications are to be agreed as part of the implementation plan.

**4.3 Mekeis operational context.** Ms. Benedetto gave an overview of current collection operations. Mekeis currently runs twenty-two (22) collection routes served by a fleet of owned and contracted tankers, with deliveries to the Dover and Smyrna plants. Route planning today relies on a combination of spreadsheets, a legacy dispatch tool and paper pickup tickets. Seasonal intake rises sharply during spring flush, and route adjustments during that period are largely manual. Ms. Benedetto said that reliable stop sequencing and live pickup-volume visibility were the routing team's highest priorities.

**4.4 Plant context.** Mr. Oduya and Mr. Ferreira described receiving operations at their plants. Dover has three receiving bays and Smyrna has two. Each plant reconciles tanker loads against pickup tickets and laboratory results at the end of each receiving shift. Both plant managers asked that reconciliation in the Platform be designed around the existing shift structure so that receiving personnel are not asked to change working hours.

**4.5 Certification context.** Mr. Sorensen described Mekeis's organic system plans and the annual inspection cycle with its accredited certifying agent. He explained that certification records are currently held in a mix of paper binders and scanned files, organized by member farm. He noted that the next annual inspection is expected in the second quarter of 2025, after the target go-live date, and asked that the traceability module be in production use in time for that inspection.

---

## 5. Implementation Milestones and Timeline

**5.1 Exhibit A milestones.** Ms. Marchetti walked through the milestones in paragraph A.3 of Exhibit A. Based on the Effective Date of July 1, 2024, the target completion dates are as follows:

| Milestone | Description | Exhibit A Target | Calendar Target Date |
|---|---|---|---|
| M1 | Project initiation, environment provisioning and implementation plan | 30 days after Effective Date | July 31, 2024 |
| M2 | Configuration of milk-collection routing module and driver application | 90 days after Effective Date | September 29, 2024 |
| M3 | Milk Route Integration build and integration testing | 150 days after Effective Date | November 28, 2024 |
| M4 | Herd-health monitoring and organic-certification traceability configuration; historical data migration | 180 days after Effective Date | December 28, 2024 |
| M5 | User acceptance testing, administrator and plant personnel training, and go-live | 210 days after Effective Date | January 27, 2025 |

**5.2 Calendar observations.** Ms. Castellano observed that the M3 target date falls on Thanksgiving Day and the M4 target date falls in the holiday period. She asked whether Foguv intended to plan delivery for those exact dates. Ms. Marchetti said that Foguv would plan to submit M3 for acceptance testing in the week before Thanksgiving and M4 by mid-December, ahead of the Exhibit A targets, so that acceptance testing under Section 3.3 of the Agreement could begin before the holidays. The meeting agreed that the Exhibit A targets themselves remain unchanged.

**5.3 Go-live timing.** Ms. Lindqvist noted that a late January go-live falls well outside spring flush, which suits Mekeis. She asked that go-live be scheduled for a mid-week day, not a Monday, so that weekend collection volumes are not the first live load on the Platform. Ms. Marchetti agreed to reflect this in the implementation plan.

**5.4 Phased cut-over.** The meeting discussed whether all twenty-two routes should move to the Platform at once. Ms. Benedetto proposed a pilot of four routes, two delivering to each plant, for approximately two weeks before go-live under M5, followed by cut-over of the remaining routes. Ms. Marchetti said the pilot could be treated as part of user acceptance testing within M5. Foguv will propose pilot criteria in the implementation plan.

**5.5 Acceptance process.** Ms. Castellano summarized the acceptance process in Section 3.3 of the Agreement. Foguv will notify Mekeis in writing when each milestone is complete. Mekeis will then have fifteen (15) Business Days to test the relevant functionality against the acceptance criteria in paragraph A.4 of Exhibit A and to notify Foguv in writing of any material non-conformity. Ms. Castellano asked that Foguv send milestone completion notices to her by email, with a copy to Mr. Pellegrino, in addition to any formal notice. Ms. Marchetti agreed. The meeting agreed that Mekeis's acceptance testers for each milestone will be named in the implementation plan so that testing can start promptly on receipt of each completion notice.

---

## 6. Implementation Plan

**6.1 Timing.** Ms. Marchetti confirmed that Section 3.2 of the Agreement requires the parties to cooperate in good faith to agree a detailed implementation plan within thirty (30) days after the Effective Date. Foguv will circulate a first draft by July 19, 2024. The meeting agreed to target sign-off at the weekly status meeting of July 25, 2024, leaving time for any final changes before July 31, 2024.

**6.2 Contents.** The meeting agreed that the implementation plan should include at least:

(a) a detailed schedule of tasks for each milestone, with owners and dates;

(b) the integration specifications for the Milk Route Integration, including data formats, transmission frequency, error handling and test cases for each connected system;

(c) the data migration approach for historical herd and certification records, including source systems, field mapping, cleansing responsibilities and reconciliation checks;

(d) the configuration decisions needed for each module, with the Mekeis decision-maker for each;

(e) a training plan for administrators and designated plant personnel;

(f) the Mekeis dependencies, with dates, as contemplated by paragraph A.6 of Exhibit A;

(g) the acceptance test approach for each milestone and the named Mekeis testers;

(h) the pilot criteria and cut-over plan for go-live; and

(i) a risk register.

**6.3 Format.** Foguv will maintain the plan in its project-management workspace and grant read access to Mekeis workstream leads. Signed-off versions will also be saved as PDF in Mekeis's project document library.

---

## 7. Milk Route Integration Workstream

**7.1 Connected systems.** Ms. Deshmukh reviewed each source system to be connected:

(a) **Tanker telematics devices.** Mekeis's owned tankers carry telematics units from a single manufacturer. Ms. Benedetto confirmed that contracted haulers' tankers carry a mix of units. Ms. Deshmukh asked for a list of device makes, models and firmware versions for every tanker that will run on Mekeis routes.

(b) **On-farm bulk-tank monitoring equipment.** Ms. Benedetto said that monitoring equipment is installed on a portion of participating member farms and that the installed base is growing. Ms. Deshmukh asked for an inventory by farm, including equipment model and communications method.

(c) **Plant receiving and laboratory systems.** Mr. Oduya confirmed that both plants use the same receiving software, although Smyrna runs an older version. Ms. Castellano will confirm whether an upgrade at Smyrna is needed before integration testing.

(d) **Member-farm master records system.** Ms. Castellano confirmed that Mekeis's member-farm master records system is the system of record for farm identifiers and producer numbers. She asked that the integration treat that system as authoritative for those fields. Ms. Deshmukh agreed.

**7.2 Responsibilities for devices.** The meeting noted that, under Section 4.2 of the Agreement, Mekeis is responsible for its own connectivity, tanker telematics devices and on-farm equipment, except to the extent Exhibit A provides that Foguv will supply them. Ms. Castellano asked Foguv to confirm in the implementation plan whether Foguv will supply any gateway or adapter hardware for older telematics units. Ms. Deshmukh will confirm after reviewing the device inventory.

**7.3 Test environment.** Ms. Deshmukh confirmed that Foguv will provision a dedicated test environment, separate from production, hosted in the United States, for integration build and testing. Environment provisioning forms part of M1.

**7.4 Network access.** Ms. Castellano said that any connection from Foguv's environment to Mekeis's plant receiving systems must go through Mekeis's existing secure gateway and must not require inbound connections to the plant networks. Ms. Deshmukh said that Foguv's standard integration pattern uses outbound connections from Mekeis systems to Foguv's integration endpoint, which should meet that requirement. The detailed design will be set out in the integration specifications.

**7.5 Specification changes.** Ms. Castellano noted the notice requirement in Section 3.5 of the Agreement for changes to the Milk Route Integration specifications that would require changes to Mekeis's systems. She asked that the same discipline apply informally during implementation, so that Mekeis's IS team is not surprised by changes mid-build. Ms. Deshmukh agreed to raise any proposed change at the weekly status meeting before making it.

---

## 8. Data Migration Workstream

**8.1 Source records.** Mr. Kaczmarek reviewed the scope of the historical data migration under Section 3.2(c) of the Agreement: Mekeis's historical herd records and certification records. Ms. Marsh confirmed that herd records are held in a legacy herd-management database and in member-farm spreadsheets submitted to QA. Mr. Sorensen confirmed that certification records exist partly as scanned documents and partly in a records spreadsheet maintained by the compliance team.

**8.2 Look-back period.** The meeting discussed how many years of history to migrate. Mr. Sorensen recommended at least five (5) years of certification records, so that full histories are available in the Platform for inspections. Ms. Marsh recommended three (3) years of herd-health events. Mr. Kaczmarek said both were feasible and would be reflected in the migration approach. Older records will remain in Mekeis's archive.

**8.3 Data cleansing.** Mr. Kaczmarek explained that Foguv will provide field-mapping templates. He said that cleansing of source data, such as correcting duplicate farm entries, is normally the customer's responsibility. Ms. Castellano accepted this in principle, subject to the scale of the work becoming clearer once the templates are completed. She asked Foguv to flag any data-quality issues it sees early so that Mekeis can allocate staff.

**8.4 Trial migrations.** Mr. Kaczmarek proposed at least one trial migration into the test environment before the production migration. The exact number will be set out in the implementation plan.

---

## 9. Commercial and Administrative Matters

**9.1 Attendance.** Mr. Whitcombe joined the meeting for this item at 1:15 p.m.

**9.2 Implementation Fee.** Mr. Whitcombe confirmed his understanding that, under paragraph A.5 of Exhibit A, the Implementation Fee is $96,000, payable in five equal installments of $19,200 on acceptance of milestones M1 through M5. Mr. Bellweather confirmed. Mr. Whitcombe asked that each installment invoice refer to the milestone and the date of acceptance, to support Mekeis's approval process.

**9.3 Annual License Fee invoice.** Mr. Whitcombe confirmed that Mekeis has received Foguv's invoice for the first annual period of the Annual License Fee of $412,000 and that it is being processed for payment within the forty-five (45) day payment period in Section 5.4 of the Agreement.

**9.4 Expenses.** Mr. Whitcombe reminded Foguv that, under Section 5.3 of the Agreement, travel and lodging expenses for on-site Implementation Services must be approved in advance in writing and must follow Mekeis's travel and expense policy. He will send the current policy to Mr. Bellweather. Mr. Bellweather asked whether a single advance approval could cover a planned series of visits. Mr. Whitcombe said that would be acceptable if the approval request lists the expected visits and estimated costs.

**9.5 Insurance certificates.** Mr. Whitcombe noted that Mekeis's records do not yet include Foguv's certificates of insurance under Section 13.2 of the Agreement. Mr. Bellweather said the certificates had been requested from Foguv's broker and would be sent the following week.

**9.6 Departure.** Mr. Whitcombe left the meeting at 1:40 p.m.

---

## 10. Training and Change Management

**10.1 Training plan.** Ms. Navarro outlined Foguv's standard training approach for administrators and designated plant personnel, which forms part of M5 under Exhibit A. It combines instructor-led sessions with short role-based guides and recorded walkthroughs.

**10.2 Audiences.** Ms. Lindqvist identified the main Mekeis audiences: Platform administrators in IS, route coordinators and dispatchers, tanker drivers, plant receiving and laboratory personnel, QA staff, and organic compliance staff. She noted that member-farm operators will also use the farm-portal and mobile functionality as Authorized Users, as contemplated by Section 2.2 of the Agreement, and asked Foguv to consider how they will be onboarded. Ms. Navarro said Foguv would come back with a proposal.

**10.3 Driver application.** Ms. Benedetto said that many drivers work early shifts and are rarely at the plants during office hours. She asked that driver training be offered at the start of early shifts and that a short printed quick-reference card be kept in each tanker cab. Ms. Navarro agreed to include this in the training plan.

**10.4 Communications.** Ms. Lindqvist will prepare internal communications to plant and route staff explaining the project and the timeline. Mr. Pellegrino will set up a project page on Mekeis's intranet.

---

## 11. Site Access and Safety

**11.1 Site rules.** Mr. Oduya reminded the Foguv team that, under Section 3.7 of the Agreement, Foguv personnel visiting Mekeis's plants or member farms must comply with Mekeis's biosecurity, food-safety, organic-handling and site-safety rules. He will send the current plant visitor rules and the member-farm biosecurity protocol to Ms. Marchetti.

**11.2 Contractor orientation.** Foguv personnel who will work in plant receiving areas must complete Mekeis's contractor safety orientation, which takes about two hours. Mr. Oduya will schedule sessions at Dover as needed. Mr. Ferreira will do the same at Smyrna.

**11.3 Farm visits.** Ms. Benedetto said that any Foguv visit to a member farm must be arranged through the route and fleet coordinator's office at least five (5) Business Days in advance, so that the farm can be notified and biosecurity arrangements made.

---

## 12. Project Governance and Communications

**12.1 Weekly status meeting.** The meeting agreed to hold a weekly implementation status meeting every Thursday at 10:00 a.m. Eastern Time by video conference, chaired by Ms. Castellano and Ms. Marchetti. Standing agenda: progress against plan, upcoming tasks, open action items, risks and dependencies, and decisions needed.

**12.2 Workstream meetings.** Workstream leads will agree their own working sessions as needed.

**12.3 Status reporting.** Foguv will circulate a written status report by close of business each Wednesday, ahead of the Thursday meeting. The report will show milestone status in a red-amber-green format, key accomplishments, upcoming tasks and open risks.

**12.4 Decision log.** Mr. Pellegrino will maintain a decision log recording configuration and design decisions, the date, and the decision-maker. Decisions recorded in the log are operational project decisions and do not amend the Agreement.

**12.5 Document library.** Mekeis will host the project document library on its collaboration platform. Foguv team members will receive guest access with permissions limited to the project library.

**12.6 Communications protocol.** Project communications will be by email and the shared library. Formal notices under the Agreement must continue to be given in accordance with Section 16.1 of the Agreement.

**12.7 Wider governance.** Ms. Lindqvist asked whether there should be a forum above the weekly meeting for more senior oversight during implementation. Mr. Bellweather said Foguv was open to that and would discuss options with Ms. Castellano.

---

## 13. Service Levels After Go-Live

**13.1 Summary.** At Ms. Castellano's request, Mr. Bellweather gave a brief overview of how support will work after go-live. He noted that the Service Level Schedule applies the Availability Commitment and the Service Credit regime from go-live under milestone M5, and that before go-live Foguv will use commercially reasonable efforts to keep the production and test environments available for implementation activities, as set out in Section 1.3 of the Service Level Schedule.

**13.2 Support contacts.** Mr. Bellweather asked Mekeis to begin preparing its list of designated support contacts under Section 10.4 of the Service Level Schedule, including plant and route personnel authorized to report Incidents. Ms. Castellano will prepare the list before user acceptance testing begins.

**13.3 Monitoring.** Ms. Castellano asked that Foguv give Mekeis access to the status page described in Section 8.3 of the Service Level Schedule during user acceptance testing, so that administrators become familiar with it before go-live. Mr. Bellweather agreed.

---

## 14. Initial Risk Register

The meeting identified the following initial risks. Foguv will carry them into the risk register in the implementation plan.

| No. | Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Mixed telematics devices on contracted haulers' tankers may delay integration build | Medium | High | Early device inventory; Foguv to assess adapter needs | Castellano / Deshmukh |
| R2 | Smyrna receiving software version may need upgrade before integration testing | Medium | Medium | IS to confirm version requirements by July 26 | Castellano |
| R3 | Data-quality issues in historical herd records may increase cleansing effort | High | Medium | Early template completion; Foguv to flag issues | Marsh / Kaczmarek |
| R4 | Holiday period may compress acceptance testing for M3 and M4 | Medium | Medium | Early submission for acceptance; named testers | Castellano / Marchetti |
| R5 | Driver adoption of the mobile application | Medium | High | Shift-start training; cab reference cards; pilot routes | Benedetto / Navarro |
| R6 | Availability of plant staff during receiving peaks | Low | Medium | Schedule plant workshops and testing outside receiving peaks | Oduya / Ferreira |
| R7 | Member-farm onboarding to the farm portal | Medium | Medium | Foguv to propose onboarding approach | Lindqvist / Navarro |

---

## 15. Action Items

| No. | Action | Owner | Due Date |
|---|---|---|---|
| A1 | Circulate first draft of the implementation plan | Marchetti | July 19, 2024 |
| A2 | Provide inventory of tanker telematics devices (make, model, firmware) for all tankers on Mekeis routes | Benedetto | July 24, 2024 |
| A3 | Provide inventory of on-farm bulk-tank monitoring equipment by farm | Benedetto | July 24, 2024 |
| A4 | Confirm whether Smyrna receiving software requires upgrade before integration testing | Castellano | July 26, 2024 |
| A5 | Provision dedicated test environment and confirm access details | Deshmukh | July 26, 2024 |
| A6 | Send field-mapping templates for historical herd and certification records | Kaczmarek | July 22, 2024 |
| A7 | Send Mekeis travel and expense policy to Foguv | Whitcombe | July 15, 2024 |
| A8 | Provide certificates of insurance under Section 13.2 of the Agreement | Bellweather | July 19, 2024 |
| A9 | Send plant visitor rules and member-farm biosecurity protocol to Foguv | Oduya | July 15, 2024 |
| A10 | Schedule contractor safety orientation sessions at Dover and Smyrna | Oduya / Ferreira | July 26, 2024 |
| A11 | Propose pilot route criteria and cut-over approach | Marchetti / Benedetto | Draft plan (A1) |
| A12 | Propose member-farm onboarding approach | Navarro | August 1, 2024 |
| A13 | Prepare internal project communications and intranet page | Lindqvist / Pellegrino | July 26, 2024 |
| A14 | Set up project document library and Foguv guest access | Pellegrino | July 16, 2024 |
| A15 | Confirm whether Foguv will supply gateway or adapter hardware for older telematics units | Deshmukh | After A2 |
| A16 | Discuss options for senior oversight forum during implementation | Bellweather / Castellano | July 25, 2024 |
| A17 | Prepare initial list of designated support contacts | Castellano | Before M5 user acceptance testing |

---

## 16. Next Meeting and Close

**16.1 Next meeting.** The first weekly implementation status meeting will be held on Thursday, July 18, 2024, at 10:00 a.m. Eastern Time by video conference. Approval of these minutes will be the first agenda item.

**16.2 Close.** Ms. Castellano thanked all attendees and closed the meeting at 3:25 p.m.

---

**Approved:**

| **For Mekeis Organic Dairy Cooperative, Inc.** | **For Foguv Systems, LLC** |
|---|---|
| Priya N. Castellano, Director of Information Systems; Mekeis Project Manager | Elena V. Marchetti, Senior Implementation Manager |
| Approved at status meeting of July 18, 2024 | Approved at status meeting of July 18, 2024 |

*Distribution: All attendees; Thomas A. Reyes, General Counsel (Mekeis); Derek J. Albright, Maintenance and Reliability Lead (Mekeis); Mekeis project document library.*