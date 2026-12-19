# STATEMENT OF WORK NO. 1

**ThermaGrid Orchestrator: Licensed Sites, Fees, Implementation Services and Site Responsibilities**

This Statement of Work No. 1 (this "**SOW**") is entered into as of March 1, 2024 (the "**SOW Effective Date**") by and between **Glorond Controls, Inc.**, a Delaware corporation with its principal place of business at 4100 Meridian Park Drive, Suite 300, Wilmington, Delaware 19803 ("**Licensor**" or "**Glorond**"), and **Draigair Thermal Services, LLC**, a Delaware limited liability company with its principal place of business at 1850 Cascade Commerce Way, Reston, Virginia 20190 ("**Licensee**" or "**Draigair**"). Licensor and Licensee are each a "**Party**" and together the "**Parties**."

## 1. INTRODUCTION AND DEFINITIONS

**1.1 Agreement.** This SOW is entered into under, references and is governed by the Software License Agreement between the Parties dated March 1, 2024 (as amended from time to time, the "**Agreement**"). Under Section 4.2 of the Agreement, this SOW is incorporated into the Agreement. It describes the Licensed Sites, the Fees, the implementation services, the deliverables, the project schedule and the respective site responsibilities of the Parties.

**1.2 Definitions.** Capitalized terms used but not defined in this SOW have the meanings given in the Agreement. In this SOW:

"**Cooling Infrastructure**" means the liquid-cooling and air-cooling equipment and systems installed at a Licensed Site, including chillers, cooling towers, dry coolers, cooling distribution units, computer room air handlers and air conditioners, rear-door heat exchangers, in-row coolers, pumps, valves, piping, sensors, controllers and the interfaces between that equipment and the Licensed Software or any building management system.

"**Go-Live Date**" means, for each Licensed Site, the date on which the Licensed Software first controls production Cooling Infrastructure at that Licensed Site carrying live IT load.

"**Implementation Services**" means the services described in Section 3.

"**IT Equipment**" means servers, storage arrays, network switches, routers, power distribution units within IT racks and other information technology hardware housed at a Licensed Site, whether owned by Licensee, the owner or operator of the Licensed Site, or any tenant, customer or other occupant of the Licensed Site.

"**Milestone**" means each project milestone set out in Section 4.2.

"**Project Manager**" means the individual designated by a Party under Section 8.1.

"**Site Acceptance Test**" or "**SAT**" means the site acceptance testing described in Section 7.1.

"**Site Claims**" has the meaning given in Section 6.1.

"**Site Operator**" means, for each Licensed Site, the owner, operator, colocation provider or other person that owns or operates the data center at that Licensed Site, and any tenant or customer of that person occupying space at the Licensed Site.

**1.3 Interpretation.** Section 1.2 of the Agreement applies to this SOW as if set out in full. References in this SOW to Sections are to sections of this SOW unless they refer expressly to the Agreement or another document.

## 2. LICENSED SITES AND LICENSED COMPONENTS

**2.1 Licensed Sites.** The following data center sites are the Licensed Sites for the purposes of the Agreement as of the SOW Effective Date: Ashburn, VA; Hillsboro, OR; Phoenix, AZ; Columbus, OH.

| No. | Licensed Site | Primary Cooling Architecture | Target Go-Live Date |
|---|---|---|---|
| 1 | Ashburn, VA | Chilled water with direct-to-chip liquid cooling | July 31, 2024 |
| 2 | Hillsboro, OR | Air-side economization with rear-door heat exchangers | September 30, 2024 |
| 3 | Phoenix, AZ | Chilled water with adiabatic dry coolers and in-row cooling | November 30, 2024 |
| 4 | Columbus, OH | Chilled water with cooling distribution units and CRAH units | January 31, 2025 |

Target Go-Live Dates are planning dates only and may be adjusted in accordance with Section 8.4.

**2.2 Licensed Components.** For each Licensed Site, the Licensed Software comprises the following components of ThermaGrid Orchestrator:

(a) the ThermaGrid Orchestrator server components, deployed in a redundant active-standby configuration;

(b) edge controller firmware for the number of edge controllers reasonably required to control the Cooling Infrastructure at that Licensed Site, as confirmed in the site design review under Section 3.2;

(c) the operator console, with concurrent access for Authorized Users and for Site Operator personnel permitted under Section 2.4 of the Agreement;

(d) the BACnet/IP, Modbus TCP and OPC UA integration adapters and the building management system integration adapter applicable to that Licensed Site; and

(e) the thermal analytics and optimization module, including predictive setpoint optimization.

**2.3 License Keys.** Licensor shall issue a separate license key for each Licensed Site in accordance with Section 4.1 of the Agreement. Each license key shall be valid for the Term and any transition period under Section 12.7 of the Agreement.

**2.4 Staging Environment.** Licensee may install one non-production instance of the Licensed Software at its Reston, Virginia offices for testing, staging and training purposes in accordance with Section 2.2 of the Agreement. The staging instance shall not be used to control production Cooling Infrastructure.

## 3. IMPLEMENTATION SERVICES

**3.1 General.** Licensor shall perform the Implementation Services at each Licensed Site in accordance with this SOW, the Agreement and the Documentation. The Implementation Services are separate from, and in addition to, the Support Services under Section 7 of the Agreement and the Commissioning Support Services under the Side Letter on commissioning support dated March 1, 2024.

**3.2 Site Design Review.** For each Licensed Site, Licensor shall:

(a) review the mechanical drawings, controls drawings, points list and sequences of operation for the Cooling Infrastructure provided by Licensee;

(b) confirm the number and location of edge controllers, the server hosting requirements and the network architecture required for the Licensed Software;

(c) identify any Cooling Infrastructure, protocol or interface not supported by the Licensed Software; and

(d) deliver a written site design memorandum to Licensee within fifteen (15) Business Days after receiving a complete set of materials.

**3.3 Installation.** Licensor shall install the server components of the Licensed Software on the servers provided by Licensee under Section 5.1, load edge controller firmware onto the edge controllers, and confirm communication between the server components, the edge controllers and the operator console.

**3.4 Configuration.** Licensor shall configure the Licensed Software for each Licensed Site in accordance with the site design memorandum and the agreed sequences of operation, including:

(a) the points database and the mapping of points to Cooling Infrastructure;

(b) control loops, setpoints, setpoint limits and tuning parameters;

(c) alarm thresholds, alarm priorities and notification routing;

(d) failover settings between redundant server components and between edge controllers; and

(e) dashboards, trend logs and standard reports.

**3.5 Integration.** Licensor shall configure the integration adapters to exchange data with the building management system, the electrical power monitoring system and any data center infrastructure management system at each Licensed Site, to the extent those systems are identified in the site design memorandum and support a protocol listed in Section 2.2(d).

**3.6 Migration from Legacy Controls.** Where the Cooling Infrastructure at a Licensed Site is controlled by an existing control system at the time of implementation, Licensor shall prepare a written cutover plan for transferring control to the Licensed Software. The cutover plan shall set out the sequence of cutover by system or zone, the manual control arrangements during cutover, the rollback procedure and the personnel of each Party required. Licensee shall obtain the Site Operator's approval of the cutover plan. Licensor shall perform its tasks under the approved cutover plan in accordance with the Site Operator's method-of-procedure requirements.

**3.7 Deliverables.** For each Licensed Site, Licensor shall deliver the following Site Deliverables:

(a) the site design memorandum;

(b) the as-built configuration export of the Licensed Software;

(c) the points list and sequence-of-operation documentation as implemented in the Licensed Software;

(d) the cutover plan, where applicable; and

(e) the SAT report described in Section 7.3.

Ownership of the Site Deliverables is governed by Section 13.3 of the Agreement.

**3.8 Out of Scope.** The Implementation Services do not include:

(a) design, supply, installation, calibration, maintenance or repair of Cooling Infrastructure, servers, network infrastructure or other hardware;

(b) mechanical, electrical or structural engineering of the Licensed Sites;

(c) custom development or modification of the Licensed Software;

(d) integration with any system or protocol not identified in the site design memorandum; or

(e) Commissioning Support Services, which are provided under the Side Letter on commissioning support.

Any out-of-scope service may be added by a change order under Section 4.3 of the Agreement.

## 4. FEES

**4.1 Annual License Fee.** The Annual License Fee for the Licensed Software at all Licensed Sites is $1,240,000 per contract year. The Annual License Fee includes the Support Services described in Section 7 of the Agreement for all Licensed Sites, as provided in Section 5.1 of the Agreement. The Annual License Fee is payable annually in advance and shall be invoiced in accordance with Section 5.2 of the Agreement. The first Annual License Fee shall be invoiced on or after the SOW Effective Date. The Annual License Fee is not allocated among the Licensed Sites except as provided in Section 4.6.

**4.2 Implementation Fees.** In consideration of the Implementation Services, Licensee shall pay Licensor a fixed implementation fee of $185,000 for each Licensed Site, for a total of $740,000. Notwithstanding Section 5.2 of the Agreement, the implementation fee for each Licensed Site shall be invoiced on completion of the following Milestones at that Licensed Site:

| Milestone | Percentage of Site Implementation Fee | Amount per Licensed Site |
|---|---|---|
| M1 – Delivery of site design memorandum | 20% | $37,000 |
| M2 – Completion of installation and configuration | 30% | $55,500 |
| M3 – Go-Live Date | 30% | $55,500 |
| M4 – Acceptance under Section 7 | 20% | $37,000 |

**4.3 Milestone Completion.** Licensor shall notify Licensee in writing when it considers a Milestone complete, with reasonable supporting evidence. Licensee shall confirm completion, or identify in reasonable detail any reason why the Milestone is not complete, within ten (10) Business Days after that notice. Licensor may invoice the Milestone upon Licensee's confirmation or, if Licensee does not respond within that period, upon its expiry.

**4.4 Additional Services.** Services outside the scope of the Implementation Services that are requested by Licensee and approved in a change order shall be charged at the following time-and-materials rates, unless the change order provides otherwise:

| Role | Hourly Rate |
|---|---|
| Principal Controls Architect | $285 |
| Senior Controls Engineer | $235 |
| Controls Engineer | $195 |
| Project Manager | $210 |

These rates apply until the end of the second contract year and are invoiced monthly in arrears.

**4.5 Expenses.** Licensee shall reimburse Licensor's reasonable, documented travel and out-of-pocket expenses for on-site Implementation Services in accordance with Section 5.6 of the Agreement. Air travel shall be in economy class. Licensor shall obtain Licensee's prior written approval for any single trip whose estimated expenses exceed $7,500.

**4.6 Allocation for Refunds.** Where the Agreement requires a refund of prepaid Annual License Fees attributable to a single Licensed Site, the portion of the Annual License Fee attributable to each Licensed Site is one quarter (25%) of the Annual License Fee, pro-rated for the unexpired portion of the then-current contract year.

**4.7 Taxes.** Section 5.5 of the Agreement applies to all Fees under this SOW.

## 5. SITE RESPONSIBILITIES

**5.1 Licensee Responsibilities.** In accordance with Section 3.2 of the Agreement, Licensee shall, for each Licensed Site:

(a) procure, install and maintain the servers, operating systems, virtualization platforms and network infrastructure required to host the server components of the Licensed Software, meeting the minimum system requirements in the Documentation;

(b) procure, install, wire and maintain the edge controllers, sensors, instruments and field devices identified in the site design memorandum;

(c) install, operate and maintain the Cooling Infrastructure in accordance with the manufacturers' specifications and applicable codes;

(d) provide the mechanical drawings, controls drawings, points lists and sequences of operation required for the site design review;

(e) establish the secure remote access connections required under Section 6.5 of the Agreement;

(f) arrange site access for Licensor personnel in accordance with Section 3.3 of the Agreement;

(g) obtain all Site Operator approvals required for installation, configuration, cutover and testing; and

(h) maintain manual and local control capability for the Cooling Infrastructure that can be engaged independently of the Licensed Software.

**5.2 Licensor Responsibilities.** Licensor shall, for each Licensed Site:

(a) perform the Implementation Services with suitably qualified personnel in accordance with Section 4.5 of the Agreement;

(b) comply with the Site Operator's safety, security, access, change-management and method-of-procedure requirements notified to Licensor in advance;

(c) make no change to any Control Output, setpoint or configuration of production Cooling Infrastructure carrying live IT load except under an approved method of procedure and with the authorization of Licensee's on-site representative;

(d) keep Licensee informed of any issue that may affect the project schedule or the operation of the Cooling Infrastructure; and

(e) maintain a current configuration backup of the Licensed Software at each Licensed Site and provide it to Licensee on request.

**5.3 Site Operator Relationships.** Licensee is responsible for its contractual relationship with each Site Operator. Licensor is not a party to any contract between Licensee and a Site Operator. Licensor shall cooperate reasonably with Licensee's requests to provide technical information to a Site Operator about the Licensed Software, subject to Section 9 of the Agreement.

**5.4 Dependencies.** Licensor's performance of the Implementation Services at a Licensed Site depends on Licensee's timely performance of its responsibilities under Section 5.1. If a failure by Licensee to perform those responsibilities delays the Implementation Services, the affected dates in the project schedule shall be extended by a reasonable period, and Licensor may charge, under a change order, for additional time reasonably incurred as a result of the delay.

## 6. SITE INDEMNITY

**6.1 Indemnity by Licensee.** Licensee shall defend, indemnify and hold harmless Glorond, its Affiliates and their respective officers, directors, employees and agents from and against any and all claims, suits, actions or proceedings brought by any third party, including any Site Operator, for damage to or destruction of IT Equipment, loss or corruption of data, or downtime, service interruption or loss of availability of IT Equipment or IT services, in each case at a Licensed Site and arising out of or relating to the operation, performance or failure of the Cooling Infrastructure at that Licensed Site, including the operation of the Cooling Infrastructure in response to Control Outputs (collectively, "**Site Claims**"), and from and against all damages, losses, liabilities, judgments, settlements, fines, costs and expenses (including reasonable attorneys' fees and expert fees) arising from Site Claims.

**6.2 Procedure.** Section 11.5 of the Agreement applies to Site Claims, with Licensee as the indemnifying Party and Glorond as the indemnified Party.

**6.3 Cooperation.** Licensor shall provide Licensee with the event logs, trend logs, alarm histories, configuration records and remote access logs for the Licensed Software at the affected Licensed Site that Licensee reasonably requests in connection with the defense of a Site Claim, and shall make knowledgeable personnel available to assist with the defense, at Licensee's expense.

## 7. ACCEPTANCE

**7.1 Site Acceptance Test.** For each Licensed Site, Licensor shall prepare, and Licensee shall approve (such approval not to be unreasonably withheld), a Site Acceptance Test plan that verifies that the Licensed Software, as installed and configured at that Licensed Site:

(a) communicates reliably with all edge controllers and integrated systems identified in the site design memorandum;

(b) executes the agreed sequences of operation;

(c) generates and routes alarms in accordance with the configured alarm thresholds and priorities;

(d) fails over between redundant server components and between edge controllers without loss of automated cooling control; and

(e) produces the configured dashboards, trend logs and reports.

**7.2 Conduct of SAT.** The SAT shall be conducted by Licensor with Licensee's participation, and may be witnessed by the Site Operator and any Commissioning Agent. The SAT may be conducted before or after the Go-Live Date, as the Parties agree for each Licensed Site.

**7.3 SAT Report.** Within five (5) Business Days after completing the SAT at a Licensed Site, Licensor shall deliver an SAT report recording the results of each test, any failures and the corrective actions taken or proposed.

**7.4 Acceptance.** Licensee shall confirm in writing that the Licensed Software has successfully completed the SAT at a Licensed Site, or identify in reasonable detail each test it considers to have failed, within ten (10) Business Days after receiving the SAT report. Licensor shall correct any failure and repeat the affected tests at no additional charge. Acceptance at each Licensed Site occurs in accordance with Section 4.4 of the Agreement.

## 8. PROJECT GOVERNANCE

**8.1 Project Managers.** Each Party shall designate a Project Manager within five (5) Business Days after the SOW Effective Date. Each Project Manager is the primary contact for the day-to-day management of the Implementation Services. A Party may replace its Project Manager on written notice to the other Party.

**8.2 Status Reporting.** Licensor's Project Manager shall provide Licensee's Project Manager with a written status report every two (2) weeks during the Implementation Services. Each report shall cover progress against the project schedule for each Licensed Site, Milestones completed and forthcoming, open issues and risks, and any action required from Licensee.

**8.3 Steering Meetings.** The Project Managers, together with a senior representative of each Party, shall meet monthly, in person or by video conference, to review progress, resolve issues and agree any adjustments to the project schedule.

**8.4 Project Schedule.** Within fifteen (15) Business Days after the SOW Effective Date, Licensor shall deliver a detailed project schedule for all Licensed Sites consistent with the Target Go-Live Dates in Section 2.1. The project schedule may be updated by agreement of the Project Managers in writing, provided that any change affecting the Fees or the scope of the Implementation Services must be made by a change order under Section 4.3 of the Agreement.

**8.5 Escalation.** Any issue that the Project Managers cannot resolve within ten (10) Business Days shall be referred to the steering meeting. Any issue the steering meeting cannot resolve may be escalated under Section 15.2 of the Agreement.

## 9. PERSONNEL AND SUBCONTRACTORS

**9.1 Key Personnel.** Licensor shall assign a Principal Controls Architect to lead the site design review and configuration across all Licensed Sites. Licensor shall not reassign that individual from the project before the Go-Live Date at the last Licensed Site except in accordance with Section 4.5 of the Agreement.

**9.2 Site Credentials.** Licensor shall ensure that each person attending a Licensed Site has completed any site-specific safety training, background screening and credentialing that the Site Operator requires and has notified to Licensor in advance.

**9.3 Subcontractors.** Licensor shall not subcontract any part of the Implementation Services without Licensee's prior written consent in accordance with Section 15.7 of the Agreement.

## 10. TERM OF THIS SOW

**10.1 Duration.** This SOW takes effect on the SOW Effective Date and continues for the Term of the Agreement and any transition period under Section 12.7 of the Agreement. The Implementation Services at each Licensed Site end upon acceptance at that Licensed Site under Section 7.4, but Sections 2, 4.1, 4.6, 4.7, 5 and 6 continue to apply for the Term.

**10.2 Termination.** This SOW may be terminated only in accordance with the Agreement. Termination of the Agreement as to a Licensed Site under Section 8.2 or Section 12.5 of the Agreement removes that Licensed Site from Section 2.1 from the effective date of that termination.

**10.3 Additional Licensed Sites.** Any additional Licensed Site under Section 2.5 of the Agreement shall be added by a separate Statement of Work or an amendment to this SOW executed by both Parties.

## 11. GENERAL

**11.1 Relationship to the Agreement.** The Implementation Services are services provided under the Agreement, and the terms of the Agreement apply to this SOW.

**11.2 Warranties.** The services warranty in Section 8.4 of the Agreement applies to the Implementation Services.

**11.3 Insurance.** Each Party shall maintain the insurance required of it by Section 14 of the Agreement. Licensor shall provide certificates of insurance to a Site Operator where the Site Operator requires them as a condition of site access.

**11.4 Confidentiality.** This SOW, the site drawings, points lists, sequences of operation, cutover plans and all other information about the Licensed Sites that Licensee provides under this SOW are Licensee's Confidential Information under Section 9 of the Agreement.

**11.5 Notices.** Notices under this SOW, other than day-to-day project communications between the Project Managers, shall be given in accordance with Section 15.5 of the Agreement.

**11.6 Governing Law and Jurisdiction.** This SOW is governed by the laws of the State of Delaware, without regard to its conflict-of-laws principles. Sections 15.2 and 15.3 of the Agreement apply to any dispute arising out of or relating to this SOW.

**11.7 Amendment and Waiver.** This SOW may be amended or waived only in accordance with Section 15.9 of the Agreement.

**11.8 Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 15.17 of the Agreement.

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**GLOROND CONTROLS, INC.**

By: ______________________________
Name: Theodora V. Marchetti
Title: Chief Executive Officer
Date: March 1, 2024

**DRAIGAIR THERMAL SERVICES, LLC**

By: ______________________________
Name: Callum R. Ashdown
Title: President and Chief Operating Officer
Date: March 1, 2024

---

## SCHEDULE 1 – SUMMARY OF FEES

| Item | Basis | Amount |
|---|---|---|
| Annual License Fee (all Licensed Sites, including Support Services) | Per contract year, annually in advance | $1,240,000 |
| Implementation fee – Ashburn, VA | Fixed, by Milestone | $185,000 |
| Implementation fee – Hillsboro, OR | Fixed, by Milestone | $185,000 |
| Implementation fee – Phoenix, AZ | Fixed, by Milestone | $185,000 |
| Implementation fee – Columbus, OH | Fixed, by Milestone | $185,000 |
| Total implementation fees | | $740,000 |
| Additional services | Time and materials, Section 4.4 | As incurred |
| Expenses | Section 4.5 | As incurred |

## SCHEDULE 2 – MINIMUM HOSTING REQUIREMENTS PER LICENSED SITE

| Component | Minimum Requirement |
|---|---|
| Server components (each of two redundant nodes) | 16 vCPU, 64 GB RAM, 1 TB SSD storage, supported 64-bit Linux distribution as listed in the Documentation |
| Network | Dedicated operational technology VLAN, segregated from corporate and tenant networks; 1 Gbps between server nodes and edge controller network |
| Time synchronization | Site NTP source accessible to all server nodes and edge controllers |
| Remote access | Connection through Licensee-approved jump host with multi-factor authentication, consistent with Section 6.5 of the Agreement |
| Operator console | Supported current version of Chrome, Edge or Firefox |

## SCHEDULE 3 – PROJECT CONTACTS

| Role | Licensor | Licensee |
|---|---|---|
| Project Manager | To be designated under Section 8.1 | To be designated under Section 8.1 |
| Notices | General Counsel, legal@glorondcontrols.com | Chief Legal Officer, contracts@draigairthermal.com |
| Support center | Per Section 7.1(a) of the Agreement | Director of Operations – Licensed Sites |