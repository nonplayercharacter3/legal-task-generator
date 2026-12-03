# STATEMENT OF WORK NO. 1

**Newark Distribution Center Sensor Integration**

**ColdTrace™ Cold-Chain Monitoring and Warehouse Management Platform**

This Statement of Work No. 1 (this "**SOW**") is entered into as of June 1, 2024 (the "**SOW Effective Date**") by and between **TAISEIL SOFTWARE, LLC**, a Delaware limited liability company ("**Taiseil**"), and **ZAIRASK COLD CHAIN LOGISTICS, INC.**, a Delaware corporation ("**Customer**"). Taiseil and Customer are each a "**Party**" and together the "**Parties**."

## 1. INTRODUCTION AND INCORPORATION

1.1 **Agreement.** This SOW is entered into under, and is governed by, the Software License and Subscription Agreement between Taiseil and Customer dated as of June 1, 2024 (the "**Agreement**"). This SOW is an "SOW" as defined in Section 1.21 of the Agreement. Taiseil will perform the Professional Services described in this SOW under Section 3.1 of the Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this SOW have the meanings given in the Agreement.

1.3 **Purpose.** Customer has subscribed to the Platform for the Newark Distribution Center at 1180 Doremus Avenue, Newark, New Jersey 07105 (the "**Newark Facility**"), as listed in Section A.2 of Schedule A to the Agreement. Through this SOW, Taiseil will:

(a) supply, install, and commission Sensor Equipment at the Newark Facility and on Customer's refrigerated trailer fleet based there;

(b) integrate that Sensor Equipment with the Platform;

(c) configure the ColdTrace Connect interfaces between the Platform and Customer's transportation management and ERP systems;

(d) migrate historical monitoring records from Customer's legacy monitoring system; and

(e) support Customer's validation of the Platform and train Customer's personnel.

## 2. DEFINITIONS

In this SOW:

2.1 "**Acceptance Criteria**" means the criteria for each Deliverable set out in Section 7.2.

2.2 "**Deliverable**" means each item listed as a deliverable in Section 6.1.

2.3 "**Final Acceptance**" means acceptance of Deliverable D-7 (Go-Live Readiness Report) under Section 7.

2.4 "**Go-Live**" means the date on which Customer begins using the Platform, with the Sensor Equipment installed under this SOW, as its system of record for temperature monitoring at the Newark Facility.

2.5 "**Hypercare Period**" means the thirty (30) day period beginning on Go-Live.

2.6 "**Legacy System**" means Customer's existing temperature-monitoring system at the Newark Facility, comprising wired probes, a local monitoring server, and associated chart-recorder exports, which the Platform will replace.

2.7 "**Project Plan**" means the detailed project plan prepared by Taiseil and approved by Customer under Section 3.2(c).

2.8 "**Storage Zone**" means each separately controlled temperature area at the Newark Facility, as identified in Section 3.3.

2.9 "**Trailer Fleet**" means the refrigerated trailers operated by or for Customer from the Newark Facility, identified by unit number in the trailer register Customer delivers under Section 8.1(b).

## 3. SCOPE OF SERVICES

3.1 **Overview.** Taiseil will perform the services described in this Section 3 (the "**Services**"). The Services are Professional Services under the Agreement.

3.2 **Phase 1: Project Initiation, Site Survey, and Design.**

(a) *Kickoff.* Taiseil will hold a project kickoff meeting at the Newark Facility with Customer's project team within ten (10) business days after the SOW Effective Date. At the meeting, Taiseil will confirm the project scope, schedule, governance, and communication arrangements.

(b) *Site Survey.* Taiseil's Field Sensor Technicians and Solution Architect will survey each Storage Zone, loading dock, and staging area at the Newark Facility. The survey will include:

- radio-frequency surveys to determine gateway placement and signal coverage, including in freezer areas with metal racking and insulated panels;
- identification of mounting locations for each probe and sensor;
- confirmation of available power and network drops for each ColdTrace Gateway; and
- review of the Legacy System's probe locations and alarm thresholds.

(c) *Design and Project Plan.* Based on the site survey, Taiseil will prepare and deliver:

- a sensor placement design showing the location and identifier of each item of Sensor Equipment;
- a network design for gateway connectivity, including the firewall rules and port requirements Customer must implement;
- an alarm configuration matrix proposing thresholds, delay settings, and escalation trees for each Storage Zone, based on the Legacy System settings and Customer's quality requirements; and
- a Project Plan setting out tasks, responsibilities, and dates consistent with Section 6.2.

3.3 **Storage Zones.** The Newark Facility's Storage Zones are as follows. The site survey may lead to refinements, which will be recorded in the approved sensor placement design.

| Zone Group | Zones | Temperature Class |
|---|---|---|
| Freezer | F-1 through F-8 | −25 °C to −18 °C |
| Chilled | C-1 through C-6 | +2 °C to +8 °C |
| Controlled Ambient | A-1 through A-4 | +15 °C to +25 °C |
| Dock and Staging | D-1 through D-3 (refrigerated dock vestibules) | +2 °C to +10 °C |

3.4 **Phase 2: Sensor Equipment Supply and Installation.**

(a) Taiseil will supply the Sensor Equipment listed in Section 5.1 and deliver it to the Newark Facility.

(b) Taiseil will install each item of fixed Sensor Equipment in accordance with the approved sensor placement design. Installation includes:

- mounting of probes and sensors;
- installation and power-up of ColdTrace Gateways on the power and network drops provided by Customer;
- firmware loading and device registration on the Platform; and
- labeling of each device with its Platform identifier.

(c) Taiseil will install trailer data loggers on each unit in the Trailer Fleet presented by Customer at the Newark Facility yard in accordance with the schedule agreed in the Project Plan. Installation includes mounting, connection to trailer refrigeration unit return-air and supply-air sensing points where specified in the design, and registration on the Platform.

(d) Taiseil will verify each installed device against a calibrated reference probe at at least one temperature point within the applicable temperature class. Taiseil will record the results in the installation and calibration records forming part of Deliverable D-3.

(e) Low-voltage cabling, if any, required to connect ColdTrace Gateways to Customer network drops will be performed by Taiseil within ten (10) meters of each gateway location. Electrical work, new network drops, and any work requiring a licensed electrician are Customer dependencies under Section 8.

3.5 **Phase 3: Platform Configuration and Integration.**

(a) *Configuration.* Taiseil will configure the ColdTrace Monitor, ColdTrace Transit, ColdTrace WMS, and ColdTrace Comply modules for the Newark Facility in accordance with the approved alarm configuration matrix. This includes:

- the Facility hierarchy, Storage Zones, and device assignments;
- alarm thresholds, delays, and escalation trees;
- user roles and Authorized User provisioning templates; and
- standard compliance report templates.

(b) *ColdTrace Connect Integrations.* Taiseil will configure and test the following interfaces using ColdTrace Connect:

| Interface | Direction | Method | Message Types |
|---|---|---|---|
| Transportation management system | Bidirectional | REST API | Shipment creation, trailer assignment, stop events, in-transit temperature summaries |
| ERP system | Bidirectional | EDI (X12 940, 943, 944, 945, 947) | Warehouse shipping orders, stock transfers, receipt advices, shipping advices, inventory adjustments |
| Customer portal | Outbound | REST API | Consignment temperature history and excursion notices for shippers and consignees |

Customer will be responsible for any configuration or development work required within its own transportation management, ERP, and portal systems, as described in Section 8.

(c) *Single Sign-On.* Taiseil will configure single sign-on for Customer's Authorized Users using Customer's identity provider. Customer will supply the identity-provider metadata.

3.6 **Phase 4: Legacy Data Migration.**

(a) Taiseil will migrate from the Legacy System into the Platform the temperature history, alarm history, and corrective-action records for the Newark Facility for the twenty-four (24) months preceding Go-Live. Customer will provide those records in the export formats supported by the Legacy System.

(b) Taiseil will map Legacy System probe identifiers to the corresponding Storage Zones in the Platform. Migrated records will be flagged in the Platform as legacy records, with their original time stamps preserved.

(c) Taiseil will deliver a migration reconciliation report showing, for each Storage Zone, the record counts extracted, loaded, and rejected, with reasons for each rejected record.

3.7 **Phase 5: Validation Support.**

(a) Taiseil will provide installation qualification (IQ) and operational qualification (OQ) protocols for the Platform configuration and the Sensor Equipment installed under this SOW. The protocols will be in a form suitable for incorporation into Customer's quality system.

(b) Taiseil will execute the IQ and OQ protocols jointly with Customer's quality personnel and deliver executed protocols with summary reports.

(c) Consistent with Section 4.3 of the Agreement, Customer is responsible for performance qualification (PQ), for approval of all validation documents within its quality system, and for any regulatory submissions. Taiseil will provide reasonable support for Customer's PQ activities, at the hourly rates in Section A.5 of Schedule A to the Agreement, if Customer requests that support.

3.8 **Phase 6: Training.**

(a) Taiseil will deliver the following training at the Newark Facility:

| Course | Audience | Sessions | Maximum Attendees per Session |
|---|---|---|---|
| Administrator training | Customer system administrators | 2 sessions of 1 day | 8 |
| Operator training (Monitor, WMS) | Warehouse supervisors and operators | 6 sessions of 4 hours, across all shifts | 15 |
| Dispatch training (Transit) | Dispatchers and fleet coordinators | 2 sessions of 4 hours | 12 |
| Quality and compliance training (Comply) | Quality assurance personnel | 2 sessions of 4 hours | 10 |
| Train-the-trainer | Customer-designated trainers | 1 session of 1 day | 6 |

(b) Taiseil will provide training materials in electronic form. Customer may copy and use them for its internal training under Section 2.4 of the Agreement.

3.9 **Phase 7: Go-Live and Hypercare.**

(a) Taiseil will provide on-site support at the Newark Facility on the Go-Live date and for the following two (2) business days.

(b) During the Hypercare Period, Taiseil will assign a named Integration Engineer to Customer's account. That engineer will conduct a daily review of alarm performance, device connectivity, and interface message logs, and will hold a daily stand-up call with Customer's project team for the first ten (10) business days after Go-Live and twice weekly thereafter.

(c) Incidents arising during the Hypercare Period are also subject to the Service Level Schedule.

(d) Before the Legacy System is decommissioned, Taiseil will support a parallel run of at least seven (7) days, during which the Legacy System and the Platform will both monitor the Storage Zones.

## 4. OUT-OF-SCOPE ITEMS

4.1 **Exclusions.** The following are not included in the Services or the Fees under this SOW:

(a) electrical work, new power circuits, new network cabling runs beyond the limit in Section 3.4(e), core drilling, or structural work;

(b) configuration or development within Customer's transportation management, ERP, or portal systems;

(c) Sensor Equipment for any facility other than the Newark Facility;

(d) decommissioning, removal, or disposal of the Legacy System hardware;

(e) migration of Legacy System records older than the period stated in Section 3.6(a);

(f) performance qualification and any validation activity beyond that described in Section 3.7; and

(g) installation on trailers not presented at the Newark Facility yard in accordance with the Project Plan.

4.2 **Additional Services.** Customer may request any out-of-scope item under the change order procedure in Section 13.

## 5. SENSOR EQUIPMENT

5.1 **Equipment List.** Taiseil will supply the following Sensor Equipment:

| Item | Model | Description | Quantity | Unit Price | Extended Price |
|---|---|---|---|---|---|
| 1 | ColdTrace TP-200F | Wireless freezer-rated temperature probe, −40 °C to +60 °C, with external sensing lead | 96 | $185 | $17,760 |
| 2 | ColdTrace TH-150 | Wireless temperature and humidity sensor for chilled and ambient zones | 72 | $165 | $11,880 |
| 3 | ColdTrace DS-20 | Wireless door-event sensor for cold room and dock doors | 38 | $60 | $2,280 |
| 4 | ColdTrace GW-4 | ColdTrace Gateway, Power-over-Ethernet, with cellular failover and 72-hour local buffering | 10 | $1,450 | $14,500 |
| 5 | ColdTrace TL-500 | In-transit trailer data logger with GPS, embedded cellular module, dual temperature channels, and door input | 48 | $395 | $18,960 |
| 6 | ColdTrace RK-1 | NIST-traceable reference calibration probe kit | 2 | $1,200 | $2,400 |
| | | | | **Total** | **$67,780** |

5.2 **Spares.** The quantities in Section 5.1 include spares of approximately five percent (5%) for Items 1 to 3. Taiseil will deliver the spares to Customer's designated storeroom at the Newark Facility.

5.3 **Cellular Connectivity.** The prices for Items 4 and 5 include activated cellular connectivity for each device for twelve (12) months after its installation. Connectivity after that period will be provided on terms agreed in an Order.

5.4 **Title and Risk.** Under Section 3.6 of the Agreement, title to the Sensor Equipment passes to Customer on delivery to the Newark Facility. Risk of loss passes to Customer on delivery, except for loss or damage caused by Taiseil personnel during installation.

5.5 **Warranty.** The Sensor Equipment is covered by the warranty in Section 3.6 of the Agreement for twelve (12) months after installation. Taiseil will provide on-site attendance for Sensor Equipment as described in Section 6.7 of the Service Level Schedule.

5.6 **Firmware.** Firmware for the Sensor Equipment and the ColdTrace Gateway firmware form part of the Platform and are licensed under Section 2.2 of the Agreement. Taiseil will deliver firmware updates in accordance with Sections 2.6 and 8.2(j) of the Agreement.

5.7 **Calibration Certificates.** Taiseil will deliver, with each probe and sensor, the manufacturer's calibration certificate traceable to national standards. Taiseil will also deliver a schedule of recommended recalibration intervals for each model.

## 6. DELIVERABLES AND SCHEDULE

6.1 **Deliverables.**

| No. | Deliverable | Phase |
|---|---|---|
| D-1 | Sensor placement design, network design, and alarm configuration matrix | Phase 1 |
| D-2 | Project Plan | Phase 1 |
| D-3 | Installation and calibration records for all Sensor Equipment | Phase 2 |
| D-4 | Configured Platform for the Newark Facility, with ColdTrace Connect interfaces tested end to end | Phase 3 |
| D-5 | Migration reconciliation report | Phase 4 |
| D-6 | Executed IQ and OQ protocols and summary reports | Phase 5 |
| D-7 | Go-Live Readiness Report, including training completion records and parallel-run results | Phases 6 and 7 |

6.2 **Target Schedule.**

| Milestone | Target Date |
|---|---|
| Project kickoff | June 12, 2024 |
| Delivery of D-1 and D-2 | June 28, 2024 |
| Sensor Equipment delivered to Newark Facility | July 12, 2024 |
| Installation complete; delivery of D-3 | August 9, 2024 |
| Configuration and integration complete; delivery of D-4 | August 30, 2024 |
| Delivery of D-5 and D-6 | September 6, 2024 |
| Parallel run begins | September 6, 2024 |
| Go-Live | September 16, 2024 |
| Delivery of D-7 | September 20, 2024 |
| End of Hypercare Period | October 16, 2024 |

6.3 **Schedule Adjustments.** The Project Plan may refine these dates. If either Party expects a delay to any milestone, it will promptly notify the other Party's project manager and give the reasons. A delay caused by a failure of Customer to meet a dependency under Section 8 will extend the affected dates by a reasonable period reflecting the delay. Any other change to the Go-Live date requires a change order under Section 13.

## 7. ACCEPTANCE

7.1 **Procedure.** Each Deliverable is subject to the acceptance procedure in Section 3.4 of the Agreement, using the Acceptance Criteria in Section 7.2.

7.2 **Acceptance Criteria.**

| Deliverable | Acceptance Criteria |
|---|---|
| D-1 | Covers all Storage Zones listed in Section 3.3. Demonstrates radio-frequency coverage with at least two gateway paths for each freezer and chilled zone. Approved by Customer's Director of Quality Assurance. |
| D-2 | Contains all tasks, owners, and dates necessary to achieve the schedule in Section 6.2. |
| D-3 | All Sensor Equipment in Section 5.1 installed (other than spares) and registered on the Platform. Each fixed probe and sensor reads within ±0.5 °C of the reference probe at the verification point. Each trailer data logger reports location and temperature to the Platform. |
| D-4 | All Storage Zones display live readings. Test excursions in at least one zone of each temperature class generate alarms delivered to configured recipients by SMS, voice, email, and push notification within five (5) minutes. All interfaces in Section 3.5(b) pass the agreed test scripts without Severity 1 or Severity 2 defects. |
| D-5 | At least 99.5% of extracted records loaded. All rejected records accounted for with reasons. Sample verification of fifty (50) records per Storage Zone group shows no discrepancies in values or time stamps. |
| D-6 | All IQ and OQ test steps executed with deviations documented and resolved or accepted by Customer's quality function. |
| D-7 | Parallel run of at least seven (7) days completed with no unexplained divergence greater than ±0.5 °C between Legacy System and Platform readings for corresponding locations. Training delivered as described in Section 3.8. No open Severity 1 or Severity 2 Incidents. |

7.3 **Final Acceptance.** Final Acceptance occurs on acceptance of Deliverable D-7. Acceptance of a Deliverable does not waive any warranty under Sections 3.6, 9.2, or 9.3 of the Agreement.

## 8. CUSTOMER DEPENDENCIES

8.1 **Customer Responsibilities.** Customer will:

(a) designate the project personnel listed in Section 9.2 and make them reasonably available;

(b) deliver to Taiseil, before the site survey, floor plans of the Newark Facility, the trailer register for the Trailer Fleet, and the Legacy System's current probe list and alarm settings;

(c) provide escorted access to the Newark Facility, including freezer and chilled zones, during the hours agreed in the Project Plan;

(d) provide the cold-weather personal protective equipment required by Customer's site rules for Taiseil personnel entering freezer zones, if Taiseil personnel do not have equivalent equipment of their own;

(e) install power and network drops at each gateway location identified in the approved network design, and implement the firewall rules and port openings specified in it, by July 19, 2024;

(f) present each trailer in the Trailer Fleet at the Newark Facility yard, cooled down and available for at least two (2) hours, in accordance with the Project Plan;

(g) provide Legacy System exports for data migration by August 2, 2024;

(h) complete configuration and development work in its transportation management, ERP, and portal systems needed for the interfaces in Section 3.5(b), and make test environments for those systems available, by August 16, 2024;

(i) provide identity-provider metadata for single sign-on;

(j) schedule training attendees and provide training rooms with projection equipment; and

(k) review and respond to Deliverables within the periods stated in Section 3.4 of the Agreement.

8.2 **Effect of Dependency Failures.** If Customer fails to perform a dependency in Section 8.1 and that failure delays the Services, Section 6.3 applies. If the delay causes Taiseil to incur additional time on site, Taiseil may charge the additional time at the hourly rates in Section A.5 of Schedule A to the Agreement. Taiseil may do so only if it has notified Customer of the failure in writing, and given an estimate of the additional time, before incurring that time.

## 9. PROJECT PERSONNEL AND GOVERNANCE

9.1 **Taiseil Personnel.**

| Role | Name |
|---|---|
| Project Manager | Lucinda Farrow-Ames |
| Solution Architect | Henrik Dalsgaard |
| Lead Integration Engineer | Priya Venkataraman-Holt |
| Lead Field Sensor Technician | Mateo Carrizales |
| Trainer | Assigned in the Project Plan |

9.2 **Customer Personnel.**

| Role | Name |
|---|---|
| Project Sponsor | Bertrand L. Nakashima-Fell, Chief Information Officer |
| Project Manager | Rafael T. Ostergaard, Director, Enterprise Applications |
| Newark Facility Lead | Facility General Manager, Newark Distribution Center |
| Quality Lead | Director of Quality Assurance |

9.3 **Replacement.** Section 3.2 of the Agreement applies to the replacement and removal of Taiseil personnel.

9.4 **Subcontractors.** Taiseil will not use subcontractors to perform the Services without Customer's prior written approval under Section 3.3 of the Agreement. No subcontractors are approved as of the SOW Effective Date.

9.5 **Status Reporting.** Taiseil's Project Manager will deliver a written weekly status report to Customer's Project Manager. The report will show progress against the Project Plan, open risks and issues, dependency status, and hours consumed against any time-and-materials items. The Parties' project managers will meet weekly, by videoconference or in person.

9.6 **Steering Committee.** The Project Sponsor, the Taiseil customer success manager designated under Section 15.1 of the Agreement, and both project managers will meet at least monthly until Final Acceptance to review overall progress and resolve escalated issues. Disputes not resolved by the steering committee will be handled under Section 16 of the Agreement.

## 10. FEES AND PAYMENT

10.1 **Professional Services Fees.** The Services in Section 3, other than any PQ support requested under Section 3.7(c), will be performed for a fixed fee of $148,500. The fixed fee is invoiced on acceptance of the following milestones:

| Milestone | Trigger | Percentage | Amount |
|---|---|---|---|
| M-1 | Acceptance of D-1 and D-2 | 15% | $22,275 |
| M-2 | Acceptance of D-3 | 35% | $51,975 |
| M-3 | Acceptance of D-4 | 25% | $37,125 |
| M-4 | Final Acceptance | 25% | $37,125 |
| | | **Total** | **$148,500** |

10.2 **Sensor Equipment Charges.** Taiseil will invoice the Sensor Equipment charges in Section 5.1, totaling $67,780, as follows:

- 50% on delivery of the Sensor Equipment to the Newark Facility; and
- 50% on acceptance of D-3.

10.3 **Time and Materials.** Services charged at hourly rates under Sections 3.7(c) or 8.2, or under any change order that does not state a fixed fee, will be charged at the rates in Section A.5 of Schedule A to the Agreement and invoiced monthly in arrears, with timesheets.

10.4 **Expenses.** Customer will reimburse Taiseil's reasonable travel and out-of-pocket expenses under Section 5.7 of the Agreement, up to a total of $12,000 for this SOW. Expenses above that amount require Customer's prior written approval. Shipping of the Sensor Equipment to the Newark Facility is included in the Sensor Equipment charges.

10.5 **Payment Terms and Taxes.** Sections 5.3 through 5.6 of the Agreement apply to all amounts invoiced under this SOW. Taiseil will state applicable New Jersey sales and use tax on the Sensor Equipment charges separately on each invoice.

10.6 **Fees Not Included.** The Fees under this SOW are in addition to the Subscription Fees under Schedule A to the Agreement.

## 11. SITE RULES AND SAFETY

11.1 **Compliance.** Taiseil personnel at the Newark Facility will comply with Customer's site safety, food-safety, pharmaceutical-handling, and security rules, as required by Section 3.2 of the Agreement. Customer will provide those rules to Taiseil before the project kickoff.

11.2 **Freezer Work.** Taiseil will limit continuous work periods by its personnel in freezer zones in accordance with Customer's cold-exposure rules. Taiseil will ensure that no individual works alone in a freezer zone.

11.3 **Product Protection.** Taiseil will coordinate all work in Storage Zones with the Newark Facility Lead so that door openings, racking access, and probe relocation do not compromise temperature control of stored product. Taiseil will not remove or disable any Legacy System probe unless the Newark Facility Lead has given written approval.

11.4 **Housekeeping.** Taiseil will remove all packaging and installation debris from the Newark Facility at the end of each work day.

## 12. OWNERSHIP OF DELIVERABLES

12.1 **Ownership.** Section 6.4 of the Agreement applies to the Deliverables. Accordingly:

(a) the installation and calibration records, migration reconciliation report, executed validation protocols, and Go-Live Readiness Report become the property of Customer upon payment in full of the applicable Fees; and

(b) the configuration templates, integration adapters, protocol templates, and training materials are owned by Taiseil and licensed to Customer as part of the Platform.

12.2 **Validation Records.** Customer may retain copies of the executed IQ and OQ protocols and related records in its quality system for as long as required by applicable regulations.

## 13. CHANGE ORDERS

13.1 **Procedure.** Changes to the scope, schedule, or Fees under this SOW are subject to Section 3.5 of the Agreement. Either Party's project manager may submit a written change request.

13.2 **Change Order Response.** Taiseil will respond to a Customer change request within five (5) business days with a written proposal. The proposal will describe the impact on scope, schedule, Deliverables, Acceptance Criteria, and Fees. No change is effective until a change order is signed by both Parties.

13.3 **Continued Performance.** Pending agreement of a change order, Taiseil will continue to perform the Services in accordance with this SOW as then in effect.

## 14. TERM AND TERMINATION

14.1 **Term.** This SOW begins on the SOW Effective Date and continues until the later of the end of the Hypercare Period and Final Acceptance, unless terminated earlier in accordance with the Agreement.

14.2 **Termination.** This SOW may be terminated in accordance with Sections 12.3 and 12.5 of the Agreement.

14.3 **Payment on Early Termination.** If this SOW terminates before Final Acceptance, Customer will pay:

(a) the milestone amounts for milestones accepted before termination;

(b) the Sensor Equipment charges for Sensor Equipment delivered before termination; and

(c) for work in progress on the milestone then underway, a pro rata portion of that milestone amount reflecting the work performed, as reasonably documented by Taiseil.

Section 14.3(c) does not apply where Customer terminates under Section 12.3 of the Agreement for Taiseil's breach.

14.4 **Survival.** Sections 5.4, 5.5, 12, and 14.3 of this SOW survive termination or completion of this SOW.

## 15. GENERAL

15.1 **Notices.** Notices under this SOW will be given in accordance with Section 17.3 of the Agreement. Routine project communications may be exchanged between the project managers by email.

15.2 **Governing Law and Disputes.** This SOW is governed by Section 17.9 of the Agreement. Disputes under this SOW will be resolved under Sections 16, 17.10, and 17.11 of the Agreement.

15.3 **Amendment.** This SOW may be amended only by a change order under Section 13 or by a written instrument signed by both Parties in accordance with Section 17.7 of the Agreement.

15.4 **Counterparts.** This SOW may be executed in counterparts and by electronic signature in accordance with Section 17.19 of the Agreement.

*[Signature page follows.]*

---

IN WITNESS WHEREOF, the Parties have caused this SOW to be executed by their duly authorized representatives as of the SOW Effective Date.

**TAISEIL SOFTWARE, LLC**

By: ______________________________
Name: Corwin A. Hallstrom
Title: Chief Executive Officer
Date: May 29, 2024

**ZAIRASK COLD CHAIN LOGISTICS, INC.**

By: ______________________________
Name: Delphine R. Okonkwo-Barr
Title: President and Chief Operating Officer
Date: May 30, 2024

---

## ATTACHMENT 1: FORM OF CHANGE ORDER

| Field | Entry |
|---|---|
| SOW | Statement of Work No. 1 – Newark Distribution Center Sensor Integration |
| Change Order No. | [●] |
| Requested by | [Taiseil / Customer] |
| Description of change | [●] |
| Impact on Deliverables and Acceptance Criteria | [●] |
| Impact on schedule | [●] |
| Impact on Fees | [Fixed fee of $[●] / time and materials at Schedule A rates, estimated at [●] hours] |
| Effective date | [●] |

**TAISEIL SOFTWARE, LLC**

By: ______________________ Name: ______________________ Date: __________

**ZAIRASK COLD CHAIN LOGISTICS, INC.**

By: ______________________ Name: ______________________ Date: __________