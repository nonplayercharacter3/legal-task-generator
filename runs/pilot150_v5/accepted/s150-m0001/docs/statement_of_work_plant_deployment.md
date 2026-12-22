# STATEMENT OF WORK NO. 1

**DoseIQ Plant Deployment – Initial Licensed Sites**

This Statement of Work No. 1 (this "**SOW**") is entered into as of March 2, 2026 (the "**SOW Effective Date**") by and between **Nalous Process Systems, LLC**, a Delaware limited liability company with its principal place of business at 4100 Brandywine Commerce Drive, Suite 300, Wilmington, Delaware 19803 ("**Licensor**"), and **Bratoul Aquachem, Inc.**, a Delaware corporation with its principal place of business at 2250 Riverside Industrial Parkway, Pittsburgh, Pennsylvania 15222 ("**Licensee**").

This SOW is the Statement of Work under the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**"). It is an Order Document under Section 1.3 of the Agreement.

## 1. BACKGROUND, PURPOSE AND DEFINITIONS

**1.1 Background.** Under the Agreement, Licensor licenses the DoseIQ dosing-control and residual-monitoring software to Licensee and provides related deployment, support and maintenance services. Licensee manufactures coagulants, corrosion inhibitors and biocides. It also operates chemical feed systems at its production facilities and at its in-house treatment and process water plants.

**1.2 Purpose.** This SOW describes the deployment Services that Licensor will perform to install, configure, integrate and commission the Licensed Software at the initial Licensed Sites. It identifies the Licensed Sites and sets out the following:

(a) the deployment phases, deliverables and timetable;

(b) the acceptance tests and criteria referred to in Section 4.5 of the Agreement;

(c) the local fail-safe dosing settings referred to in Section 5.5 of the Agreement;

(d) the migration timetable for existing dosing-control systems;

(e) the Services Fees and expenses; and

(f) the operations, security and support contacts of each Party.

**1.3 Definitions.** Capitalized terms used but not defined in this SOW have the meanings given in the Agreement. In this SOW:

"**Commissioning**" means the controlled transfer of dosing control at a Licensed Site from the Legacy System, or from manual control, to the Licensed Software. It follows successful completion of Site Acceptance Testing.

"**Deliverables**" means the deliverables listed in Section 3.6.

"**Factory Acceptance Testing**" or "**FAT**" means the testing described in Section 5.2.

"**Legacy System**" means a dosing-control or residual-monitoring system in use at a Licensed Site on the SOW Effective Date and identified in Annex A.

"**Parallel Operation**" means the period described in Section 5.4, during which the Licensed Software runs alongside the Legacy System or manual control without exercising dosing control.

"**Project Plan**" means the detailed project plan prepared by Licensor and approved by Licensee under Section 4.2.

"**Site Acceptance Testing**" or "**SAT**" means the testing described in Section 5.3.

"**Site Survey Report**" means the report described in Section 3.2(c).

## 2. LICENSED SITES

**2.1 Initial Licensed Sites.** The following Licensee facilities are the Licensed Sites for the purposes of the Agreement on the SOW Effective Date:

| Site No. | Licensed Site | Address | Principal Chemical Feed Systems |
|---|---|---|---|
| LS-01 | Pittsburgh Riverside Production Plant | 2250 Riverside Industrial Parkway, Pittsburgh, Pennsylvania 15222 | Process water treatment; ferric and aluminum coagulant blending; effluent neutralization |
| LS-02 | Baton Rouge Coagulants Plant | 7600 Scenic Highway, Baton Rouge, Louisiana 70807 | Polyaluminum chloride production; cooling water corrosion inhibitor and biocide feed |
| LS-03 | Gary Corrosion Inhibitor Plant | 1450 East Industrial Highway, Gary, Indiana 46406 | Phosphate and zinc inhibitor blending; boiler and cooling water feed |
| LS-04 | Houston Biocides Facility | 11200 Clinton Drive, Houston, Texas 77029 | Oxidizing and non-oxidizing biocide feed; wastewater pretreatment |
| LS-05 | Midlothian Applications and Pilot Center | 3900 Ashwood Parkway, Midlothian, Virginia 23112 | Pilot-scale coagulation and disinfection trains; residual analyzer test benches |

**2.2 Additional Sites.** Licensee may add Licensed Sites by executing a further statement of work or order form under Section 1.3 of the Agreement. No facility becomes a Licensed Site except as stated in Section 2.1 or in such a document.

**2.3 Site Information.** Annex A records, for each Licensed Site, the Legacy System in use, the number of chemical feed points, the analyzers and sensors to be integrated, and the plant control system interface. Licensee has provided that information. It shall notify Licensor promptly of any material change before the site survey for the relevant Licensed Site.

## 3. DEPLOYMENT SERVICES

**3.1 Overview.** Licensor shall perform the deployment Services in the phases described in this Section 3, in accordance with Section 4.2 of the Agreement and the Project Plan.

**3.2 Phase 1 – Mobilization and Site Survey.** Licensor shall:

(a) assign the project team described in Section 8.1 and hold a project kick-off meeting with Licensee within ten (10) Business Days after the SOW Effective Date;

(b) conduct an on-site survey of each Licensed Site. The survey shall cover the existing chemical feed equipment, metering pumps, flow meters, residual and water-quality analyzers, programmable logic controllers, distributed control systems, network architecture and Legacy Systems; and

(c) deliver a Site Survey Report for each Licensed Site within ten (10) Business Days after completing the survey. Each report shall identify:

   (i) the integration points;

   (ii) any hardware or network remediation required from Licensee;

   (iii) the proposed edge controller locations; and

   (iv) any risk to the timetable.

**3.3 Phase 2 – Design and Configuration.** Licensor shall:

(a) prepare a functional design specification for each Licensed Site. The specification shall cover the dosing control loops, set-point management, alarm philosophy, residual monitoring logic, operator interface screens, regulatory reports and data flows to and from the hosted components;

(b) prepare a network and security architecture for each Licensed Site. The architecture shall be consistent with Section 7.4 of the Agreement, including segmentation between the hosted components and Licensee's operational technology networks;

(c) configure the Licensed Software, including site-specific dosing logic, in accordance with the approved functional design specifications; and

(d) prepare the fail-safe settings register described in Section 6.1 for Licensee's review.

Licensee shall review and approve or comment on each functional design specification within ten (10) Business Days after receipt. Licensor shall not proceed to Factory Acceptance Testing for a Licensed Site until Licensee has approved the relevant specification.

**3.4 Phase 3 – Installation and Integration.** Licensor shall:

(a) deliver and install the edge controller hardware specified in the Order Form at each Licensed Site;

(b) install the edge controller firmware and on-site components of the Licensed Software;

(c) integrate the Licensed Software with the metering pumps, analyzers, sensors and plant control systems identified in the Site Survey Report;

(d) establish secure connectivity between each Licensed Site and the hosted components; and

(e) perform point-to-point checks of every integrated input and output.

Licensor's personnel shall comply with Section 4.4 of the Agreement throughout. They shall not operate any Licensee chemical feed equipment except under the supervision of Licensee's site operations personnel.

**3.5 Phase 4 – Testing, Training, Commissioning and Go-Live Support.** Licensor shall:

(a) conduct FAT, SAT and Parallel Operation in accordance with Section 5;

(b) deliver the training described in Section 3.7;

(c) carry out Commissioning at each Licensed Site in coordination with Licensee's operations personnel; and

(d) provide on-site go-live support at each Licensed Site for at least five (5) consecutive days after Commissioning, followed by remote hypercare support for thirty (30) days.

**3.6 Deliverables.** Licensor shall deliver the following Deliverables. Each Deliverable shall be subject to Section 8.3 of the Agreement.

| No. | Deliverable | Due |
|---|---|---|
| D-1 | Project Plan | Within 15 Business Days after kick-off |
| D-2 | Site Survey Report for each Licensed Site | Within 10 Business Days after the relevant survey |
| D-3 | Functional design specification for each Licensed Site | Per Project Plan |
| D-4 | Network and security architecture for each Licensed Site | Per Project Plan |
| D-5 | Fail-safe settings register | Before FAT for the first Licensed Site |
| D-6 | Site-specific configuration files and dosing logic | At SAT for each Licensed Site |
| D-7 | FAT and SAT test scripts and signed test reports | Per Section 5 |
| D-8 | Training materials and operator quick-reference guides | At least 10 Business Days before the first training session |
| D-9 | As-built documentation, including I/O lists and network drawings | Within 15 Business Days after Commissioning at each Licensed Site |
| D-10 | Legacy System decommissioning report for each Licensed Site | Within 15 Business Days after Legacy System retirement |

**3.7 Training.** Licensor shall provide the following training at no additional charge beyond the Services Fees:

(a) two (2) on-site operator training sessions of up to one (1) day each at each Licensed Site;

(b) one (1) administrator training course of up to three (3) days for up to twelve (12) Licensee personnel, held at the Pittsburgh Riverside Production Plant or by video conference; and

(c) one (1) regulatory reporting workshop of up to one (1) day for Licensee's environmental compliance staff.

Licensee may record training sessions for internal use.

## 4. TIMETABLE AND MILESTONES

**4.1 Target Milestones.** Licensor shall use all reasonable efforts to achieve the following target milestones:

| Milestone | Target Date |
|---|---|
| M1 – Project kick-off | March 16, 2026 |
| M2 – Site surveys complete (all Licensed Sites) | April 24, 2026 |
| M3 – Functional design specifications approved (all Licensed Sites) | June 5, 2026 |
| M4 – Commissioning at LS-05 (Midlothian) | July 31, 2026 |
| M5 – Commissioning at LS-01 (Pittsburgh) | September 18, 2026 |
| M6 – Commissioning at LS-03 (Gary) | November 13, 2026 |
| M7 – Commissioning at LS-02 (Baton Rouge) | January 29, 2027 |
| M8 – Commissioning at LS-04 (Houston) | March 26, 2027 |
| M9 – Legacy System retirement complete (all Licensed Sites) | May 28, 2027 |

**4.2 Project Plan.** Licensor shall deliver a Project Plan consistent with Section 4.1 within fifteen (15) Business Days after kick-off. The Project Plan shall show the tasks, dependencies, resources and Licensee responsibilities for each phase and Licensed Site. Licensee shall approve the Project Plan or provide reasonable comments within ten (10) Business Days. Licensor shall update the Project Plan at least monthly and present it at the governance meetings under Section 8.3.

**4.3 Delay.** Licensor shall notify Licensee promptly if it expects any milestone to be delayed, stating the cause and the proposed recovery measures. A milestone date shall be extended only to the extent the delay is caused by the matters set out below, and only if Licensor has given notice under this Section 4.3:

(a) Licensee's failure to perform a responsibility under Section 7.6 or Annex B;

(b) a change order under Section 4.6 of the Agreement; or

(c) a force majeure event under Section 19.2 of the Agreement.

**4.4 Operational Constraints.** Licensee may require Licensor to reschedule installation or Commissioning activities at a Licensed Site to avoid peak production campaigns, regulatory sampling events or planned plant shutdowns. Licensee shall give reasonable notice of any such requirement. Any resulting extension shall be handled under Section 4.3.

## 5. ACCEPTANCE TESTING

**5.1 Test Documentation.** For each Licensed Site, Licensor shall prepare FAT and SAT test scripts. The scripts shall be based on the approved functional design specification, the Documentation and the acceptance criteria in Section 5.5. Licensor shall submit them for Licensee's approval at least ten (10) Business Days before the relevant test.

**5.2 Factory Acceptance Testing.** Licensor shall conduct FAT for each Licensed Site in its test environment. The FAT shall use simulated field inputs reflecting the I/O lists for that Licensed Site. Licensee may witness FAT in person or by video conference. Licensor shall correct all defects identified in FAT before installation at the Licensed Site.

**5.3 Site Acceptance Testing.** After installation and integration at a Licensed Site, Licensor shall notify Licensee that the Licensed Software is ready for testing at that Licensed Site. Licensor shall then conduct SAT jointly with Licensee's operations personnel. SAT shall include:

(a) verification of every integrated input and output;

(b) loop tests of each dosing control loop;

(c) alarm and interlock tests;

(d) verification of residual monitoring against laboratory grab samples;

(e) verification of reporting outputs; and

(f) the fail-safe tests described in Section 6.3.

**5.4 Parallel Operation.** Following successful SAT, the Licensed Software shall run in Parallel Operation for at least fourteen (14) consecutive days. During that period it shall calculate dose rates without exercising dosing control. Its calculated dose rates shall be compared against the Legacy System or manual control.

**5.5 Acceptance Criteria.** The Licensed Software at a Licensed Site shall meet the acceptance criteria if:

(a) all SAT scripts have been executed with no Severity 1 or Severity 2 defects outstanding. Severity Levels shall have the meanings given in the Service Level Schedule;

(b) calculated dose rates during Parallel Operation fall within ±5% of the target dose rates in the functional design specification for at least 98% of measured intervals;

(c) residual readings reported by the Licensed Software agree with laboratory grab samples within the tolerances stated for each analyzer in the functional design specification;

(d) all fail-safe tests under Section 6.3 have been passed; and

(e) the as-built configuration conforms to the approved network and security architecture.

**5.6 Acceptance Procedure.** Acceptance at each Licensed Site shall follow Section 4.5 of the Agreement. The fifteen (15) Business Day period in that Section shall begin on the later of Licensor's notice of readiness and the end of Parallel Operation. Commissioning at a Licensed Site shall not occur until Licensee has confirmed acceptance in writing.

## 6. FAIL-SAFE DOSING SETTINGS AND LEGACY MIGRATION

**6.1 Fail-Safe Settings Register.** Licensor shall prepare a fail-safe settings register for each chemical feed point at each Licensed Site. Licensee's process engineering team shall approve the register, which constitutes the local fail-safe dosing settings agreed for the purposes of Section 5.5 of the Agreement. The register shall be updated only by written change order. Unless Licensee specifies otherwise in the register, the fail-safe settings shall be as follows:

(a) **Coagulant feed:** hold the last validated flow-paced dose rate for up to four (4) hours. After that, revert to the fixed fallback dose rate specified in the register.

(b) **Corrosion inhibitor feed:** revert to the fixed fallback dose rate specified in the register.

(c) **Oxidizing biocide feed:** revert to residual-trim control from the local analyzer, within the minimum and maximum feed limits specified in the register. If the analyzer signal is lost, revert to the fixed fallback dose rate.

(d) **Non-oxidizing biocide feed:** suspend scheduled slug doses and raise a local alarm.

(e) **pH and neutralization feed:** revert to local proportional control from the plant control system.

**6.2 Alarms.** Each reversion to fail-safe settings shall generate a local alarm at the operator interface and in the plant control system, independent of the hosted components.

**6.3 Fail-Safe Testing.** As part of SAT at each Licensed Site, Licensor shall demonstrate correct reversion to the fail-safe settings on each of the following:

(a) simulated loss of connectivity to the hosted components;

(b) loss of power to and restart of each edge controller;

(c) loss of each analyzer signal; and

(d) a forced fault in the Licensed Software.

**6.4 Legacy Systems.** Annex A identifies the Legacy Systems in use at the Licensed Sites. For each Licensed Site, Licensor shall:

(a) export, map and import the historical dosing, residual and alarm records from the Legacy System required by Licensee for regulatory recordkeeping, for the retention periods stated in Annex A;

(b) keep the Legacy System available as a standby for at least thirty (30) days after Commissioning; and

(c) assist Licensee to decommission the Legacy System and deliver the decommissioning report described in Deliverable D-10.

Licensee remains responsible for any notices to, or consents from, the vendors of Legacy Systems.

## 7. FEES, EXPENSES AND LICENSEE RESPONSIBILITIES

**7.1 License and Support Fees.** The annual license and support Fees are stated in the Order Form. They are not affected by this SOW.

**7.2 Services Fees.** Licensor shall perform the deployment Services on a time-and-materials basis at the following rates:

| Role | Hourly Rate |
|---|---|
| Project Manager | $235 |
| Solutions Architect | $275 |
| Controls Integration Engineer | $210 |
| Field Engineer | $185 |
| OT Security Engineer | $260 |
| Trainer | $165 |

**7.3 Not-to-Exceed Amount.** The Services Fees for the Services described in this SOW shall not exceed $1,085,000 in aggregate. This amount excludes expenses under Section 7.5 and any change orders. Licensor shall track Services Fees against this amount and report on it monthly. Licensor shall complete the Services described in this SOW without charge for any time in excess of the not-to-exceed amount, unless the excess results from a change order or from a delay for which a milestone extension is available under Section 4.3(a).

**7.4 Invoicing.** Licensor shall invoice Services Fees monthly in arrears in accordance with Section 6.2 of the Agreement. Each invoice shall be accompanied by timesheets showing, by individual, role, Licensed Site and task, the hours worked in the preceding month. Payment shall be made in accordance with Sections 6.3 and 6.4 of the Agreement.

**7.5 Holdback.** Licensee may withhold ten percent (10%) of the Services Fees invoiced for each Licensed Site. Licensor shall invoice the withheld amount for a Licensed Site upon Licensee's written confirmation of acceptance at that Licensed Site. Licensee shall pay it in accordance with Section 6.3 of the Agreement.

**7.6 Expenses.** Licensee shall reimburse Licensor's reasonable, documented travel and out-of-pocket expenses for on-site Services at the Licensed Sites in accordance with Section 6.7 of the Agreement and Licensee's travel policy. Travel time shall not be billed. Expenses shall not exceed $145,000 in aggregate without Licensee's prior written approval.

**7.7 Licensee Responsibilities.** Licensee shall perform the responsibilities set out in Annex B, including:

(a) providing site access, escorts and safety inductions;

(b) providing network connectivity and control-system interfaces; and

(c) making operations and process engineering personnel available for design reviews, testing and Commissioning.

## 8. PROJECT GOVERNANCE AND CONTACTS

**8.1 Project Team.** Licensor shall assign a dedicated project manager, a solutions architect, at least two (2) controls integration engineers, field engineers and an OT security engineer to the Services. Licensor shall not replace its project manager or solutions architect except in accordance with Section 4.3 of the Agreement. Licensee shall designate a project manager with authority to make day-to-day decisions on its behalf.

**8.2 Operations Contacts.** The operations contacts of each Party for the purposes of the Agreement and the Service Level Schedule are:

**Licensor:**
- Project Manager: Owen K. Pratley – o.pratley@nalousprocess.com – (302) 555-0183
- Vice President, Operations: Marcus T. Ellery – m.ellery@nalousprocess.com – (302) 555-0162

**Licensee:**
- Project Manager, Digital Operations: Hannah J. Brierley – h.brierley@bratoulaquachem.com – (412) 555-0128
- Director, Plant Process Engineering: Victor A. Lindqvist – v.lindqvist@bratoulaquachem.com – (412) 555-0136

**8.3 Security Contacts.** The security contacts of each Party for the purposes of Sections 7.4 and 7.5 of the Agreement are:

**Licensor:**
- Director, Product Security: Imogen R. Salter – security@nalousprocess.com – (302) 555-0191

**Licensee:**
- Manager, OT Security: Darius M. Okafor – otsecurity@bratoulaquachem.com – (412) 555-0144

**8.4 Support Channels.** For the purposes of Section 6.1 of the Service Level Schedule, the following support channels apply:

(a) **Support line:** DoseIQ 24x7 Support Line, (888) 555-0190.

(b) **Support portal:** https://support.doseiq.nalousprocess.com.

(c) **Support email address:** doseiq.support@nalousprocess.com.

**8.5 Changes to Contacts.** Either Party may change its contacts under this Section 8 by notice under Section 17.2 of the Agreement.

**8.6 Governance Meetings.** The Parties' project managers shall meet weekly during the deployment, by video conference or in person, to review the following:

(a) progress against the Project Plan;

(b) risks and issues;

(c) Licensee responsibilities due; and

(d) Services Fees against the not-to-exceed amount.

A steering committee comprising Licensor's Vice President, Operations and Licensee's Director, Plant Process Engineering, together with one further senior representative of each Party, shall meet monthly until Commissioning at the final Licensed Site. Matters not resolved at the steering committee may be referred to escalation under Section 18.2 of the Agreement.

**8.7 Status Reports.** Licensor shall deliver a written status report each week. The report shall cover progress, upcoming activities, milestone status, open defects, risks and Licensee actions required.

**8.8 Change Control.** Changes to the scope of the Services, the Licensed Sites or the timetable shall be made only by change order under Section 4.6 of the Agreement. Licensor shall respond to each written change request within ten (10) Business Days with an impact assessment covering scope, Fees and timetable.

## 9. GOVERNING LAW AND JURISDICTION

**9.1 Governing Law.** This SOW, and any dispute, claim or controversy arising out of or relating to the Services or the deployment of the Licensed Software, shall be governed by and construed in accordance with the laws of the State of New York, without regard to its conflict of laws principles.

**9.2 Jurisdiction.** Each Party irrevocably submits to the exclusive jurisdiction of the state and federal courts located in New York County, New York for any action arising out of or relating to this SOW, the Services or the deployment of the Licensed Software. Each Party waives any objection to venue in those courts and any claim of inconvenient forum with respect to them.

## 10. GENERAL

**10.1 Site Safety.** Licensor shall ensure that its personnel and subcontractors complete Licensee's site safety induction before first entry to any Licensed Site. They shall wear the personal protective equipment required by Licensee's site rules. They shall comply with Licensee's permit-to-work, lockout/tagout and chemical handling procedures. Licensor shall report any safety incident or near miss at a Licensed Site to Licensee's site contact immediately.

**10.2 Background Checks.** Licensor shall ensure that each individual who will have unescorted access to a Licensed Site, or administrative access to Licensee's control systems, has passed a background check consistent with applicable law and Licensor's standard practice before such access is granted.

**10.3 Subcontractors.** Licensor shall not subcontract any on-site Services under this SOW without first notifying Licensee of the identity of the subcontractor. Section 16.3 of the Agreement applies to any subcontracting.

**10.4 Notices.** Notices under this SOW shall be given in accordance with Section 17.1 of the Agreement. Operational communications shall be given in accordance with Section 17.2 of the Agreement and Section 8 of this SOW.

**10.5 Amendment.** This SOW may be amended only by a written instrument signed by authorized representatives of both Parties in accordance with Section 19.8 of the Agreement, or by a change order under Section 4.6 of the Agreement.

**10.6 Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 19.15 of the Agreement.

---

## ANNEX A – SITE INFORMATION AND LEGACY SYSTEMS

| Site No. | Legacy System | Feed Points | Analyzers / Sensors | Plant Control Interface | Historical Records to Migrate |
|---|---|---|---|---|---|
| LS-01 | Plant DCS dosing blocks with standalone chlorine residual controller | 14 | 6 residual, 4 pH, 3 turbidity, 9 flow | DCS via OPC UA | 5 years |
| LS-02 | Third-party PLC-based dosing panel | 11 | 5 residual, 3 pH, 2 conductivity, 7 flow | PLC via Modbus TCP | 5 years |
| LS-03 | Manual set-point control with chart recorders | 9 | 2 phosphate, 3 pH, 2 conductivity, 6 flow | PLC via EtherNet/IP | 3 years (digitized records only) |
| LS-04 | Third-party hosted dosing controller | 12 | 6 residual, 2 ORP, 3 pH, 8 flow | DCS via OPC UA | 5 years |
| LS-05 | Bench-scale control software | 8 | 4 residual, 2 pH, 2 turbidity, 4 flow | Local PLC via Modbus TCP | 2 years |

## ANNEX B – LICENSEE RESPONSIBILITIES

Licensee shall:

1. provide access to each Licensed Site during normal operating hours, and at other times reasonably required for Commissioning, with escorts where Licensee's site rules require;

2. provide site safety inductions and copies of applicable site rules at least five (5) Business Days before first entry;

3. provide network connectivity, firewall rules and remote access arrangements in accordance with the approved network and security architecture;

4. provide access to plant control systems, I/O lists, piping and instrumentation diagrams and existing control narratives;

5. ensure that analyzers and sensors to be integrated are calibrated and in working order before SAT;

6. make operations, process engineering and environmental compliance personnel available for design reviews, testing, training and Commissioning;

7. collect and analyze laboratory grab samples during SAT and Parallel Operation;

8. review Deliverables within the periods stated in this SOW, or within ten (10) Business Days where no period is stated; and

9. procure any notices to or consents from vendors of Legacy Systems.

---

## SIGNATURES

IN WITNESS WHEREOF, the Parties have caused this Statement of Work No. 1 to be executed by their duly authorized representatives as of the SOW Effective Date.

**NALOUS PROCESS SYSTEMS, LLC**

By: ______________________________
Name: Daniel R. Whitcombe
Title: Chief Executive Officer
Date: March 2, 2026

**BRATOUL AQUACHEM, INC.**

By: ______________________________
Name: Elena M. Castellano
Title: Executive Vice President and Chief Operating Officer
Date: March 2, 2026