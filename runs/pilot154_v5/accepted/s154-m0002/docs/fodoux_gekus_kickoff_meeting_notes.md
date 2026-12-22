# FODOUX / GEKUS – DOSELOGIC DOSING OPTIMIZER IMPLEMENTATION

## Project Kickoff Meeting – Notes

| Item | Detail |
|---|---|
| Project | Statement of Work No. 1 – DoseLogic Dosing Optimizer Implementation |
| Meeting | Project kickoff (SOW Section 2.1(a)) |
| Date | Thursday, March 12, 2026 |
| Time | 9:00 a.m. – 3:30 p.m. Eastern Time |
| Location | Fodoux Water Chemistry, Inc., 2250 Riverbend Drive, Akron, Ohio (Conference Room 3B), with video link for remote attendees |
| Notes prepared by | Priya S. Lindqvist (Gekus Project Manager) |
| Notes reviewed by | Rafael D. Castellanos (Fodoux Project Lead) |
| Distribution | All attendees; Fodoux site coordinators (when designated); Gekus project team |
| Status | Final, circulated March 16, 2026 |

## 1. Attendees

1.1 **Fodoux Water Chemistry, Inc.**

| Name | Role | Attendance |
|---|---|---|
| Rafael D. Castellanos | Director of Process Automation; Fodoux Project Lead | In person |
| Margaret L. Ventris | Senior Vice President, Operations (morning session only) | In person |
| Denise A. Kowalczyk | Plant Manager, Cuyahoga Falls | In person |
| Marcus T. Oyelaran | Process Engineering Manager, Pasadena | Video |
| Geneviève R. Tremblay | Controls and Instrumentation Lead, Sarnia | Video |
| Wesley J. Broussard | Operations Superintendent, Geismar | Video |
| Karen M. Holtz | IT/OT Infrastructure Manager | In person |
| Samuel P. Achebe | Environmental, Health and Safety Manager | In person |
| Lauren E. Fitzgibbon | Procurement Manager | In person (Section 7 only) |

1.2 **Gekus Process Software, LLC**

| Name | Role | Attendance |
|---|---|---|
| Priya S. Lindqvist | Project Manager (key personnel) | In person |
| Tomasz J. Arrighi | Lead Process Engineer (key personnel) | In person |
| Hannah M. Ebuka | Controls Integration Lead (key personnel) | In person |
| Elena V. Marchetti | Director, Enterprise Accounts | Video |
| Oliver K. Sandoval | Data Scientist | Video |

1.3 **Apologies.** None.

## 2. Agenda

1. Welcome, introductions and project objectives
2. Contract documents and scope confirmation
3. Project schedule, deliverables and deployment sequence
4. Discovery visits and historical data collection
5. Infrastructure, deployment environment and remote access
6. Site safety, access and insurance
7. Commercial administration (invoicing, purchase orders, expenses)
8. Governance: status reporting, steering committee and change control
9. Training planning
10. Risks and open questions
11. Action items and next meetings

## 3. Welcome and Project Objectives

3.1 Ms. Ventris opened the meeting. She welcomed the Gekus team and summarized Fodoux's reasons for the Project. Fodoux wants consistent, data-driven chemical feed control across the four plants. It wants to reduce over-dosing of coagulant and corrosion inhibitor and to improve the record of operator decisions at each plant. She noted that plant operations remain Fodoux's responsibility throughout. The Licensed Module is a tool to support Fodoux's operators, not to replace them.

3.2 Mr. Castellanos was confirmed as Fodoux's project lead, with authority to make decisions for Fodoux on the Project, as required by SOW Section 4.1(a).

3.3 Ms. Lindqvist introduced the Gekus team. She confirmed that she, Mr. Arrighi and Ms. Ebuka are the key personnel named in SOW Section 7.1. Mr. Sandoval will support dosing model calibration under Mr. Arrighi. Ms. Marchetti remains the Gekus commercial contact under Order Form Section 10.1.

3.4 Ms. Lindqvist summarized the project objectives in SOW Section 1.3:

(a) install and configure the Dosing Optimizer module for the coagulant, corrosion inhibitor and biocide feed systems on the treatment trains listed in SOW Attachment B;

(b) integrate the module with the distributed control system at each Site;

(c) calibrate dosing models to each Site's historical Operational Data;

(d) train operators, process engineers and administrators; and

(e) bring each Site to Go-Live and complete the 30-day stabilization period.

## 4. Contract Documents and Scope Confirmation

4.1 Ms. Lindqvist noted that the Software License Agreement, the Order Form No. 1 (GPS-OF-2026-0147) and Statement of Work No. 1 were all signed on March 2, 2026. The project team will work from the SOW and the Order Form for scope and schedule. Questions about contract interpretation will go to each party's commercial and legal contacts. The project team will not resolve them.

4.2 The group confirmed the scope as recorded in the Order Form and SOW:

| Item | Confirmed Scope |
|---|---|
| Licensed Module | DoseLogic Dosing Optimizer module only |
| Licensed Sites | Fodoux plants in Cuyahoga Falls OH, Pasadena TX, Sarnia ON and Geismar LA |
| Treatment trains and feed points | As listed in SOW Attachment B (maximums) |
| Deployment model | Licensee-controlled environment (Order Form Section 6.1); Gekus will not host |
| Authorized Users | Up to 150 named Authorized Users across all Licensed Sites |

4.3 Mr. Broussard asked whether the Geismar plant's raw water intake screening system could be added to the scope. Ms. Lindqvist explained that the intake system is not a treatment train listed in Attachment B. Any addition would need a change request under SOW Section 10. Mr. Broussard will confirm internally whether Fodoux wishes to pursue it (Action Item 12). No change to scope was agreed at the meeting.

4.4 Ms. Tremblay asked whether the boiler feedwater train at Sarnia included oxygen scavenger feed. Mr. Arrighi confirmed that Attachment B lists coagulant (1), corrosion inhibitor (2) and biocide (1) feed points for Sarnia. Oxygen scavenger feed is not listed separately. The team will record during discovery whether any corrosion inhibitor feed point also covers scavenger chemistry. Any feed point beyond the Attachment B maximums would be handled as a change request under SOW Section 9.1(b).

4.5 Ms. Lindqvist reminded attendees of the items listed as out of scope in SOW Section 2.7. These include field equipment supply or repair, DCS programming beyond the interface points in the Solution Design, server and network procurement, and regulatory filings or permit modifications. Mr. Achebe confirmed that Fodoux's EHS group will handle any permit-related review internally.

## 5. Project Schedule, Deliverables and Deployment Sequence

5.1 Ms. Lindqvist presented the deliverable schedule from SOW Section 3.1. The group reviewed it and confirmed it without change:

| No. | Deliverable | Target Date |
|---|---|---|
| D-1 | Project management plan | March 27, 2026 |
| D-2 | Discovery report for all Sites | May 8, 2026 |
| D-3 | Solution Design | June 12, 2026 |
| D-4 | Factory acceptance test report | August 7, 2026 |
| D-5 | Site acceptance test report – Site 1 (Cuyahoga Falls) | September 11, 2026 |
| D-6 | Site acceptance test report – Site 2 (Pasadena) | October 23, 2026 |
| D-7 | Site acceptance test report – Site 3 (Sarnia) | December 4, 2026 |
| D-8 | Site acceptance test report – Site 4 (Geismar) | January 29, 2027 |
| D-9 | Training materials and attendance records | With each Site go-live |
| D-10 | Project close-out report | March 12, 2027 |

5.2 **Deployment sequence.** The sequence remains Site 1, Site 2, Site 3, Site 4, per SOW Section 3.2. Mr. Oyelaran noted that the Pasadena plant has a planned turnaround in the second half of October 2026. He asked whether Site 2 commissioning would conflict with it. Ms. Lindqvist noted that Fodoux may change the sequence by written notice at least 30 days before the scheduled start of Phase 4 at the affected Site. The team agreed to confirm the Pasadena turnaround dates before the project management plan is issued. If needed, Fodoux will consider swapping Sites 2 and 3 (Action Item 5). No sequence change was made at the meeting.

5.3 **Project management plan.** D-1 will include the project schedule, communication plan, risk register and RACI matrix required by SOW Section 2.1(b). Ms. Lindqvist will circulate a draft by March 23, 2026 for informal comment before formal submission on March 27, 2026. Mr. Castellanos noted that the formal review period for D-1 is 10 Business Days under SOW Section 6.1.

5.4 **Acceptance.** Ms. Lindqvist walked through the acceptance process in SOW Section 6. Document deliverables (D-1, D-2, D-3 and D-10) are reviewed within 10 Business Days. Test deliverables (D-4 through D-8) are accepted when the critical test cases pass with no open Severity 1 or Severity 2 issues, and Fodoux signs the test report within 5 Business Days. Mr. Castellanos asked that all deliverables be submitted to him by email, with a copy to the relevant site coordinator for site-specific deliverables. Gekus agreed.

5.5 **Advisory mode first.** Mr. Arrighi confirmed that, under SOW Section 2.4(d), each treatment train will run in advisory mode for an initial operation period of up to 10 days before any switch to closed-loop mode. Ms. Ventris confirmed that the decision to switch any train to closed-loop mode is Fodoux's, consistent with SOW Section 4.2. Fodoux intends to require sign-off by the plant manager at each Site before any closed-loop switch. That will be an internal Fodoux procedure.

## 6. Discovery Visits and Historical Data Collection

6.1 **Discovery visit dates.** The group agreed the following provisional discovery visit dates. Each visit is up to three days under SOW Section 2.1(c):

| Site | Provisional Dates | Fodoux Host |
|---|---|---|
| Site 1 – Cuyahoga Falls | March 31 – April 2, 2026 | Denise A. Kowalczyk |
| Site 2 – Pasadena | April 7 – April 9, 2026 | Marcus T. Oyelaran |
| Site 3 – Sarnia | April 14 – April 16, 2026 | Geneviève R. Tremblay |
| Site 4 – Geismar | April 21 – April 23, 2026 | Wesley J. Broussard |

6.2 **Visit scope.** Each visit will cover chemical feed equipment, instrumentation and analyzer locations, control system architecture, network topology and operating procedures. Ms. Ebuka asked each Site to have a control room engineer available on the first day to walk through the DCS architecture and the existing feed control loops. Mr. Arrighi asked to observe at least one shift handover at each Site to understand how dosing changes are communicated today.

6.3 **Site coordinators.** Under SOW Section 7.2, Fodoux will notify Gekus of the site coordinator for each Site before the discovery visit at that Site. Mr. Castellanos expects the four plant attendees to nominate coordinators by March 20, 2026 (Action Item 2).

6.4 **Historical data.** Mr. Sandoval explained the data requirements. Gekus needs at least 24 months of historical Operational Data for each Site. That data should include time-stamped readings at intervals of no more than five minutes, per SOW Section 9.1(c). The minimum data set is:

(a) chemical feed rates and pump stroke or speed signals for each feed point listed in Attachment B;

(b) influent and effluent flow;

(c) turbidity, pH, conductivity and oxidation-reduction potential, where measured;

(d) cooling tower and boiler chemistry measurements, including corrosion coupon or corrosion rate data where available;

(e) alarm and event logs for the feed systems; and

(f) laboratory results used for dosing decisions, with sample times.

6.5 Under SOW Section 4.1(c), Fodoux will provide the data within 15 Business Days after the discovery visit at each Site. Ms. Holtz confirmed that the Cuyahoga Falls, Pasadena and Geismar plants retain historian data at one-minute intervals for more than 24 months. Ms. Tremblay said Sarnia's historian was migrated in mid-2024. Data from before the migration may be held in an archive server at a 10-minute interval for some tags. Mr. Sandoval will review a sample extract before the Sarnia visit to see whether the archived data is usable. If it is not, he will propose an approach (Action Item 8). The team noted that any shortfall against the SOW Section 9.1(c) assumption would be addressed through the change request process in SOW Section 10, if it affects scope or schedule.

6.6 **Data transfer.** Ms. Holtz asked that historical data be transferred through Fodoux's managed secure file transfer service rather than by email or removable media. Gekus agreed. Ms. Holtz will issue Gekus accounts for the transfer service (Action Item 7). Ms. Lindqvist confirmed that Operational Data provided for the Project will be handled in accordance with Sections 7 and 8 of the Agreement.

## 7. Commercial Administration

7.1 Ms. Marchetti and Ms. Fitzgibbon joined for this item.

7.2 **Subscription invoice.** Ms. Marchetti confirmed that Gekus issued the invoice for the first Subscription Year of the Annual Subscription Fee (USD 412,000) on March 2, 2026, per Order Form Section 5.1. Ms. Fitzgibbon confirmed that Fodoux's purchase order for the first Subscription Year was raised on March 10, 2026. That falls within the 10 Business Days required by Order Form Section 5.4. She will send the purchase order number to Gekus's billing contact, and Gekus will reissue the invoice with the purchase order reference so that it meets Order Form Section 5.3(a) (Action Items 3 and 4).

7.3 **Implementation milestones.** Ms. Marchetti confirmed that the M-1 milestone invoice for execution of the SOW (USD 27,975, being 15% of the USD 186,500 Implementation Fee) will be issued this week. Ms. Fitzgibbon asked that the M-1 invoice reference a separate purchase order for the SOW. Fodoux will raise one purchase order for the full Implementation Fee and draw it down as each milestone in SOW Section 5.2 is invoiced.

7.4 **Tax details.** Ms. Fitzgibbon will review the tax jurisdiction details in Schedule 1 to the Order Form. She will notify Gekus's billing contact of any correction within the 30-day period in that Schedule (Action Item 6). Ms. Marchetti noted that Gekus will show the allocation by Licensed Site on each invoice, with sales and use tax stated separately. For Site 3, any applicable Canadian GST/HST will be shown with Gekus's registration number, per Order Form Section 4.8.

7.5 **Expenses.** Ms. Lindqvist confirmed that travel and out-of-pocket expenses for on-site work will be invoiced monthly in arrears with receipts, per SOW Section 5.4. Expenses will be capped at USD 38,000 in total for the Project unless Fodoux gives prior written approval. Ms. Fitzgibbon will send Gekus a copy of Fodoux's current travel expense policy, as contemplated by Section 5.7 of the Agreement (Action Item 9). Ms. Lindqvist will include a running expense total in each bi-weekly status report.

## 8. Infrastructure, Deployment Environment and Remote Access

8.1 **Deployment environment.** Ms. Holtz presented Fodoux's preferred deployment approach. She proposed a Fodoux-managed private cloud environment for the application and database tiers, with a lightweight data collector at each Site inside the plant demilitarized zone. Ms. Ebuka said this matches Gekus's reference architecture for multi-site deployments and fits the Licensee-controlled deployment model in Order Form Section 6.1. The final architecture will be set in the Solution Design (D-3).

8.2 **Server hardware lead times.** Under SOW Section 4.1(d) and assumption 9.1(f), Fodoux's server hardware and network infrastructure need to be ready at least 10 Business Days before the scheduled start of Phase 3. Ms. Holtz said the current lead time for the collector appliances is about eight weeks. She asked Gekus to provide preliminary sizing for the collector appliances and the private cloud virtual machines by April 10, 2026. That will let Fodoux order before the Solution Design is final (Action Item 10). Ms. Ebuka agreed and will base the preliminary sizing on Gekus's reference architecture.

8.3 **DCS integration.** Ms. Ebuka reviewed the DCS platforms recorded in SOW Section 1.2:

| Site | DCS Platform |
|---|---|
| Site 1 – Cuyahoga Falls | Emerson DeltaV v14.3 |
| Site 2 – Pasadena | Honeywell Experion PKS R520 |
| Site 3 – Sarnia | Yokogawa CENTUM VP R6.09 |
| Site 4 – Geismar | Emerson DeltaV v14.3 |

She asked each Site to confirm during discovery that the installed OPC UA or OPC DA server components are licensed and enabled. This is the SOW Section 9.1(a) assumption. Ms. Tremblay believes Sarnia's OPC UA server is licensed but not yet enabled. She will confirm with the Yokogawa service representative before the Sarnia visit (Action Item 11).

8.4 **Third-party vendors.** Mr. Castellanos confirmed that Fodoux will coordinate attendance by its DCS vendors at the loop check and site acceptance test stages, per SOW Section 4.3. Ms. Lindqvist will include vendor attendance dates in the project management plan.

8.5 **Remote access.** Ms. Holtz explained Fodoux's approved remote-access method for third-party support. Access is through Fodoux's privileged access management gateway, with multi-factor authentication and session recording, and only within approved maintenance windows. Ms. Ebuka confirmed that Gekus will use only the method approved by Fodoux in writing, consistent with Section 14.2 of the Agreement. The remote-access design will be documented in the Solution Design under SOW Section 2.2(e). Ms. Holtz will provide Fodoux's third-party remote access standard to Gekus (Action Item 13).

8.6 **Security documentation.** Ms. Holtz asked for Gekus's most recent SOC 2 Type II report for Fodoux's vendor security file. Ms. Marchetti will provide it under Section 14.4 of the Agreement (Action Item 14).

8.7 **License keys and software delivery.** Ms. Ebuka confirmed that Gekus will issue license keys for each production and non-production environment within 5 Business Days of Fodoux's written request, per Order Form Section 6.3. Installation packages will be available on the Gekus customer portal with published cryptographic hashes. Ms. Holtz will request portal access for two Fodoux administrators.

## 9. Site Safety, Access and Insurance

9.1 **Site policies.** Mr. Achebe will send Gekus Fodoux's corporate site safety, security, environmental and health policies, together with the induction requirements for each Site. Under Section 4.6 of the Agreement and SOW Section 4.1(f), these will be provided in writing before the first discovery visit (Action Item 15). Each Site requires a safety induction on the first day of the first visit. Inductions take about two hours at Cuyahoga Falls and Sarnia and about half a day at Pasadena and Geismar.

9.2 **PPE.** Mr. Achebe confirmed the minimum PPE at all four Sites: flame-resistant clothing, safety glasses, hard hat, steel-toe boots and hearing protection in posted areas. Chemical splash goggles and gloves are required in chemical feed areas. Visitors without their own flame-resistant clothing will be issued it at the gatehouse.

9.3 **Escorted access.** Until background screening is confirmed, Gekus personnel will have escorted access only, per SOW Section 4.1(b). Mr. Oyelaran and Mr. Broussard noted that the Pasadena and Geismar plants are subject to maritime facility security requirements. Unescorted access at those Sites requires a Transportation Worker Identification Credential. Under SOW Section 7.6, Fodoux will notify Gekus in writing of the screening and credential requirements for each Site (Action Item 16). Gekus will confirm completion in writing before any of its personnel receive unescorted access. Ms. Lindqvist said escorted access is expected to be enough for the discovery visits.

9.4 **Conduct in plant areas.** Ms. Lindqvist reminded the Gekus team of SOW Section 7.5. Gekus personnel will not operate valves, pumps, feed equipment or control system faceplates. During testing, they will act only through the Licensed Module interfaces and under the supervision of Fodoux's operators. Mr. Achebe asked that this point be repeated in the project management plan. Gekus agreed.

9.5 **Incident reporting.** Mr. Achebe and Ms. Lindqvist confirmed the incident reporting requirement in SOW Section 8.5. Any safety incident, near miss, chemical release or environmental event at a Site that involves Gekus personnel or the Licensed Module must be reported to the other party within 24 hours. Each Site's shift supervisor will be the first point of contact on site. Mr. Achebe will be copied on all reports.

9.6 **Certificate of insurance.** Mr. Castellanos noted that, under SOW Section 8.4 and Section 13.2 of the Agreement, Gekus must deliver its certificate of insurance before the first discovery visit. The certificate must show Fodoux as additional insured on the commercial general liability policy for Professional Services at the Licensed Sites. Ms. Marchetti confirmed that Gekus has asked its broker to issue the certificate. Gekus will deliver it to Mr. Castellanos and Mr. Achebe by March 24, 2026 (Action Item 1).

## 10. Governance: Status Reporting, Steering Committee and Change Control

10.1 **Status reports.** Ms. Lindqvist will send a written status report to Mr. Castellanos every two weeks, per SOW Section 7.3. The first report is due March 27, 2026, the same date as D-1. Each report will cover progress against schedule, upcoming activities, open risks and issues, decisions needed from Fodoux, and expenses incurred.

10.2 **Weekly working call.** In addition to the status reports, the core project team will hold a one-hour working call every Tuesday at 10:00 a.m. Eastern Time. Site coordinators are invited, and plant attendees may join as needed.

10.3 **Steering committee.** The steering committee under SOW Section 7.4 will consist of:

| Party | Member |
|---|---|
| Fodoux | Rafael D. Castellanos (Project Lead) |
| Fodoux | Margaret L. Ventris (senior representative) |
| Gekus | Priya S. Lindqvist (Project Manager) |
| Gekus | Elena V. Marchetti (senior representative) |

The steering committee will meet monthly, normally on the second Thursday of each month. The first meeting is set for April 9, 2026. Disputes the steering committee cannot resolve will be handled under Section 16.3 of the Agreement.

10.4 **Customer success manager.** Ms. Marchetti said Gekus will name its customer success manager for the Fodoux account by the end of March 2026. The customer success manager will attend steering committee meetings once the first Site reaches Go-Live.

10.5 **Change control.** Ms. Lindqvist summarized SOW Section 10. Either party may submit a written change request to the other party's project lead. Gekus will provide a written impact assessment within 10 Business Days. No change takes effect until a change order is signed by authorized representatives of both parties, per Section 4.4 of the Agreement. Mr. Castellanos asked that all change requests be logged in a register attached to each status report. Gekus agreed.

## 11. Training Planning

11.1 Mr. Arrighi outlined the training included in the Implementation Fee under SOW Section 2.5:

(a) a two-day operator course at each Site, delivered up to three times per Site to cover shift patterns;

(b) a three-day process engineer course, delivered once remotely for all Sites;

(c) a two-day administrator course, delivered once remotely; and

(d) electronic copies of all training materials.

11.2 The training assumption in SOW Section 9.1(g) is no more than 12 participants per session. Ms. Kowalczyk estimated that Cuyahoga Falls has about 30 operators across four shifts. Mr. Arrighi said three sessions of up to 12 participants would cover that number. Each plant representative will send an estimated trainee count by role before that Site's discovery visit (Action Item 17).

11.3 Operator training at each Site will be scheduled within the two weeks before that Site's Go-Live, so that skills are fresh during the advisory-mode period. The process engineer course is provisionally planned for the week of August 17, 2026, after factory acceptance testing. The administrator course is provisionally planned for the same month, with dates to be confirmed in the project management plan.

11.4 Ms. Tremblay asked whether operator training materials at Sarnia could be provided in French. Mr. Arrighi said the SOW training materials are in English. He will confirm what French-language material Gekus can provide and report back through the weekly working call (Action Item 18).

## 12. Risks and Open Questions

12.1 The following initial risks were identified for the risk register:

| No. | Risk | Owner | Initial Mitigation |
|---|---|---|---|
| R-1 | Server hardware lead time delays the start of Phase 3 | Karen M. Holtz | Preliminary sizing by April 10, 2026; early order |
| R-2 | Sarnia pre-migration historian data does not meet the five-minute interval assumption | Oliver K. Sandoval | Sample extract review before Sarnia visit |
| R-3 | Pasadena turnaround overlaps Site 2 commissioning window | Marcus T. Oyelaran | Confirm turnaround dates; consider sequence change under SOW Section 3.2 |
| R-4 | OPC UA server not enabled at Sarnia | Geneviève R. Tremblay | Confirm with Yokogawa before discovery visit |
| R-5 | Instrument calibration not complete before site acceptance testing | Site coordinators | Calibration check list to be included in discovery report |
| R-6 | Operator availability for training conflicts with production schedules | Plant managers | Schedule training around shift rotations; up to three sessions per Site |

12.2 **Open questions.** None remained open at the close of the meeting, other than those captured as action items.

## 13. Action Items

| No. | Action | Owner | Due |
|---|---|---|---|
| 1 | Deliver certificate of insurance per SOW Section 8.4 and Agreement Section 13.2 | Elena V. Marchetti (Gekus) | March 24, 2026 |
| 2 | Nominate site coordinators for all four Sites | Rafael D. Castellanos (Fodoux) | March 20, 2026 |
| 3 | Send first Subscription Year purchase order number to Gekus billing contact | Lauren E. Fitzgibbon (Fodoux) | March 16, 2026 |
| 4 | Reissue first Subscription Year invoice with purchase order reference | Elena V. Marchetti (Gekus) | March 20, 2026 |
| 5 | Confirm Pasadena turnaround dates | Marcus T. Oyelaran (Fodoux) | March 23, 2026 |
| 6 | Review Order Form Schedule 1 tax jurisdiction details and notify any correction | Lauren E. Fitzgibbon (Fodoux) | March 27, 2026 |
| 7 | Issue Gekus accounts for Fodoux secure file transfer service | Karen M. Holtz (Fodoux) | March 25, 2026 |
| 8 | Review Sarnia archived historian sample and propose approach | Oliver K. Sandoval (Gekus) | April 10, 2026 |
| 9 | Provide Fodoux travel expense policy | Lauren E. Fitzgibbon (Fodoux) | March 20, 2026 |
| 10 | Provide preliminary sizing for collector appliances and private cloud VMs | Hannah M. Ebuka (Gekus) | April 10, 2026 |
| 11 | Confirm OPC UA server licensing and status at Sarnia | Geneviève R. Tremblay (Fodoux) | April 7, 2026 |
| 12 | Confirm whether Fodoux will submit a change request for the Geismar intake screening system | Wesley J. Broussard (Fodoux) | April 21, 2026 |
| 13 | Provide Fodoux third-party remote access standard | Karen M. Holtz (Fodoux) | March 27, 2026 |
| 14 | Provide most recent SOC 2 Type II report | Elena V. Marchetti (Gekus) | March 27, 2026 |
| 15 | Provide site safety, security, environmental and health policies and induction requirements | Samuel P. Achebe (Fodoux) | March 24, 2026 |
| 16 | Notify Gekus in writing of background screening and TWIC requirements per Site | Samuel P. Achebe (Fodoux) | March 27, 2026 |
| 17 | Provide estimated trainee counts by role for each Site | Plant representatives (Fodoux) | Before each discovery visit |
| 18 | Confirm availability of French-language training material for Sarnia | Tomasz J. Arrighi (Gekus) | April 7, 2026 |
| 19 | Circulate draft project management plan for informal comment | Priya S. Lindqvist (Gekus) | March 23, 2026 |
| 20 | Submit project management plan (D-1) and first status report | Priya S. Lindqvist (Gekus) | March 27, 2026 |

## 14. Next Meetings

14.1 **Weekly working call.** Every Tuesday at 10:00 a.m. Eastern Time, starting March 17, 2026.

14.2 **Steering committee.** First meeting Thursday, April 9, 2026 at 1:00 p.m. Eastern Time, by video conference.

14.3 **Discovery visit kickoff.** Cuyahoga Falls plant, Tuesday, March 31, 2026 at 7:30 a.m. Eastern Time, starting with the site safety induction.

## 15. Approval of Notes

15.1 Mr. Castellanos reviewed these notes on behalf of Fodoux on March 16, 2026. Ms. Lindqvist will file the final version in the project document repository. Corrections to these notes should be sent to Ms. Lindqvist (Gekus Project Manager) and Mr. Castellanos (Fodoux Project Lead).

*Prepared by: Priya S. Lindqvist, Project Manager, Gekus Process Software, LLC*
*Reviewed by: Rafael D. Castellanos, Director of Process Automation, Fodoux Water Chemistry, Inc.*