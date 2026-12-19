# Glorond Controls Launches ThermaGrid Orchestrator 6, Bringing Predictive Liquid-Cooling Control to High-Density AI Data Halls

**FOR IMMEDIATE RELEASE**

**WILMINGTON, Del., October 14, 2025.** Glorond Controls, Inc. ("Glorond"), a developer of cooling-control software for mission-critical facilities, today announced the general availability of **ThermaGrid Orchestrator 6**. This is the sixth major release of its software platform for monitoring and controlling liquid-cooling and air-cooling infrastructure in data center environments.

The new release is built for the thermal loads now arriving in data halls designed for artificial intelligence training and inference. Rack densities in those halls can exceed 100 kilowatts, and direct-to-chip liquid cooling increasingly runs alongside legacy air-side systems in the same facility.

---

## 1. Announcement Summary

1.1 ThermaGrid Orchestrator 6 introduces the following:

- **predictive thermal control**, which anticipates load changes from IT workload telemetry;
- a redesigned **liquid-cooling control engine** for cooling distribution units (CDUs) and secondary fluid networks;
- **coordinated hybrid-cooling sequences**, which balance liquid and air systems within a single hall; and
- an expanded set of **integration adapters** for building management, electrical power monitoring and data center infrastructure management (DCIM) systems.

1.2 The release also strengthens the platform's security architecture. It is aligned with the IEC 62443 series of standards for industrial automation and control systems. It adds new tooling for operators who must document configuration changes for commissioning agents and facility owners.

1.3 ThermaGrid Orchestrator 6 is available now to new customers. Existing licensees who are current on support can obtain it as an Upgrade under their license and support terms.

## 2. Executive Commentary

2.1 "Cooling is now the constraint on how fast the industry can bring AI capacity online," said **Theodora V. Marchetti, Chief Executive Officer of Glorond Controls**. "Operators are putting liquid-cooled racks into buildings that were designed around air, and they cannot afford a control system that reacts after the temperature has already moved. ThermaGrid Orchestrator 6 is designed to see the load coming and to coordinate every part of the cooling plant before it arrives. We built it with the controls engineers, installers and service teams who live with these systems every day."

2.2 "The liquid-cooling engine in this release is the biggest piece of engineering work we have done since the platform was first released," said **Dr. Anselm Okafor-Reyes, Chief Technology Officer of Glorond Controls**. "We rebuilt the control loops for cooling distribution units from the ground up. We validated them on our hardware-in-the-loop test environment against chilled-water, adiabatic and economizer architectures. Then we stress-tested failure scenarios: pump loss, communications loss, sensor drift. We were not willing to ship a predictive feature that could not fail safe."

## 3. Industry Context

3.1 Independent industry surveys published over the past two years report sharp growth in planned deployments of direct-to-chip and immersion liquid cooling. Much of that growth is concentrated in facilities supporting graphics processing unit (GPU) clusters. At the same time, most operators continue to run significant air-cooled capacity for storage, networking and general-purpose compute. The result is a growing population of **hybrid** facilities. In these facilities, a single data hall may contain:

(a) cooling distribution units serving cold plates on high-density racks;

(b) rear-door heat exchangers on mid-density rows;

(c) computer room air handlers or in-row coolers serving conventional racks; and

(d) a shared chilled-water or condenser-water plant serving all of them.

3.2 Traditional control strategies treat each of these subsystems separately. Each one reacts to its own local sensors. In a hybrid hall, that can lead to the following:

- **Oscillation**, where subsystems compete against each other.
- **Overcooling**, which wastes energy and water.
- **Slow response** to the rapid load swings that characterize AI training jobs. A synchronized training workload can move a row's heat output by tens of kilowatts in seconds.

3.3 "The control problem has changed in kind, not just in degree," said **Priya Vandermolen, principal analyst at Halcrest Infrastructure Research**, an independent research firm covering data center infrastructure. "Facility teams are asking for supervisory control that understands the whole thermal system and coordinates across vendors' equipment. Platforms that can do that safely, with strong cybersecurity and auditable change control, are going to be in demand as AI capacity scales."

## 4. Key Capabilities of ThermaGrid Orchestrator 6

### 4.1 Predictive Thermal Control

4.1.1 ThermaGrid Orchestrator 6 can ingest load signals from three sources, where the facility owner chooses to make them available:

- rack power distribution units;
- electrical power monitoring systems; and
- DCIM platforms.

The software uses those signals to forecast the thermal load on each cooling zone over a short horizon. It then pre-positions setpoints for pumps, valves, fans and chillers, rather than waiting for supply or return temperatures to drift.

4.1.2 Predictive actions are always bounded by the setpoint limits and rate-of-change limits configured for each facility. If load signals are lost or out of range, the platform automatically falls back to conventional feedback control. Operators can enable or disable predictive control zone by zone from the operator console.

4.1.3 In Glorond's internal testing on its reference environment, predictive control reduced peak supply-temperature excursions during simulated synchronized load steps by up to 60 percent compared with feedback-only control. Results in production facilities will vary with equipment, sensor placement and configuration.

### 4.2 Redesigned Liquid-Cooling Control Engine

4.2.1 The new liquid-cooling engine supports the following:

(a) cooling distribution units from a broad range of manufacturers, through native integrations and standard protocols;

(b) secondary-loop differential-pressure control, flow balancing across manifolds and rack-level flow monitoring;

(c) approach-temperature management between facility water and technology cooling system water; and

(d) leak-detection integration, with configurable isolation sequences that operators can enable after site-specific review.

4.2.2 The engine supports redundant CDU configurations with automatic lead-lag rotation and failover. It also adds diagnostics that flag degraded pump performance and filter loading before they affect cooling capacity.

### 4.3 Coordinated Hybrid-Cooling Sequences

4.3.1 New supervisory sequences coordinate liquid and air systems that share a data hall or a central plant. They include:

- **Plant-level optimization.** This resets chilled-water supply temperature based on the combined demand of liquid and air loads.
- **Economizer coordination.** This maximizes free-cooling hours while protecting liquid-cooling approach temperatures.
- **Residual-heat management.** This adjusts air-side capacity to remove heat rejected to the room by liquid-cooled racks.

4.3.2 Each sequence can be configured to match the facility's approved sequences of operation. Each sequence can also be disabled independently.

### 4.4 Expanded Integration Adapters

4.4.1 ThermaGrid Orchestrator 6 continues to support BACnet/IP, Modbus TCP and OPC UA. The release adds:

- updated adapters for widely deployed building management systems;
- a new adapter for electrical power monitoring systems; and
- a REST-based interface for DCIM platforms.

4.4.2 The new adapters let operators bring IT power data into thermal control decisions without custom integration work. The adapters are read-only toward IT systems by default.

### 4.5 Operator Console and Alarm Management

4.5.1 The operator console has been redesigned around the following:

(a) zone-level thermal maps showing supply and return conditions, liquid-cooling loop status and predicted load;

(b) alarm rationalization tools that group related alarms and suppress nuisance alarms during planned maintenance windows;

(c) manual override workflows that require confirmation and record the operator, time and reason for each override; and

(d) role-based views for facility engineers, service technicians and site owners. View-only dashboards are available for personnel who should see conditions but not change them.

### 4.6 Commissioning and Change-Control Tooling

4.6.1 Glorond developed new tooling in response to feedback from installers and commissioning agents. The tooling:

- exports the as-built configuration and as-commissioned setpoints as a structured, human-readable record;
- compares a running configuration against an approved baseline and highlights any differences;
- records each configuration change, the approver and the associated change request; and
- generates trend and event-log packages for functional performance tests and integrated systems tests.

4.6.2 These tools are designed to support the method-of-procedure and change-management requirements that data center owners commonly impose on contractors working on live cooling infrastructure.

## 5. Reliability and Fail-Safe Design

5.1 ThermaGrid Orchestrator 6 retains the redundant active-standby server architecture of earlier releases. It also extends edge-controller autonomy. If communication between the server tier and an edge controller is lost, the edge controller continues to run its local control loops at the last validated setpoints. It also raises an alarm.

5.2 Each release includes a documented rollback procedure that restores the previously installed version and configuration.

5.3 Glorond does not push Releases automatically to production systems. Customers decide when to install each Release. They can validate it first in a non-production staging environment.

5.4 Before general availability, ThermaGrid Orchestrator 6 completed Glorond's verification program, which included:

(a) full regression testing of control sequences, alarm functions, failover functions and integration adapters;

(b) testing of Control Output limits and fail-safe behavior on loss of sensor input and loss of communications;

(c) hardware-in-the-loop testing against simulated chilled-water, adiabatic, economizer and liquid-cooling architectures; and

(d) performance and load testing at the scale of large multi-hall facilities.

## 6. Security

6.1 Control software for operational technology is a growing target for cyber attack. Glorond's security program is aligned with ISO/IEC 27001 and with the IEC 62443 series of standards. Release 6 adds the following security features:

- **Signed releases and firmware.** All server components and edge controller firmware are digitally signed. Glorond provides checksums and signing certificates so that customers can verify integrity before installation.
- **Hardened authentication.** Multi-factor authentication is supported for all administrative access and can be enforced for all operator accounts.
- **Granular role-based access control.** Least-privilege roles can be assigned separately for viewing, alarm acknowledgement, setpoint changes and configuration changes.
- **Software bill of materials.** A current software bill of materials is published with each Release.
- **Network segmentation support.** Updated reference architectures cover deployment on segregated operational technology networks and remote support through customer-approved jump hosts.

6.2 ThermaGrid Orchestrator 6 is deployed on infrastructure that the customer hosts and controls. The control functions of the platform do not depend on any Glorond-hosted cloud service.

## 7. Availability, Licensing and Upgrade Path

7.1 **General availability.** ThermaGrid Orchestrator 6 is generally available as of October 14, 2025.

7.2 **New customers.** New customers can license the platform per facility through Glorond's direct sales team. Implementation services are available from Glorond and from certified integration partners.

7.3 **Existing licensees.** Licensees who are current on support can obtain Release 6 as an Upgrade in accordance with their license and support terms. Glorond will provide the following to support planning, validation and installation:

(a) release notes, including corrected and known defects;

(b) a standard validation protocol; and

(c) installation, rollback and configuration-migration instructions.

7.4 **Version support.** Glorond will continue to support the immediately preceding major release in accordance with its published version support policy and the terms of each customer's agreement.

7.5 **Separately priced capabilities.** Two optional capabilities are offered as separately priced add-on modules:

- an advanced fleet-analytics dashboard for operators managing multiple facilities; and
- a water-usage reporting package designed to support sustainability disclosures.

Both modules are available to new and existing customers. Glorond's sales representatives can provide further details.

7.6 **Hardware requirements.** Minimum system requirements for the server tier and edge controllers are set out in the ThermaGrid Orchestrator 6 documentation. Release 6 continues to support the 64-bit Linux distributions supported by the preceding major release, and adds support for newer distributions.

## 8. Implementation, Commissioning and Support Services

8.1 Glorond's professional services organization offers:

- site design review;
- installation and configuration;
- integration with building management and power monitoring systems;
- migration from legacy controls; and
- support for functional performance testing and integrated systems testing.

8.2 Glorond commissioning engineers complete Glorond's internal certification program for the platform. They are experienced in commissioning mission-critical cooling systems.

8.3 Glorond's technical support center is available 24 hours a day, seven days a week for urgent incidents affecting automated cooling control. Standard support is available during business hours. Support is delivered under the service levels in each customer's agreement.

8.4 To accompany Release 6, Glorond is expanding its training curriculum. The curriculum now includes the following:

(a) a new operator course on predictive control and hybrid-cooling sequences;

(b) an advanced course for controls engineers on liquid-cooling loop tuning; and

(c) a course for commissioning agents on using the new change-control and evidence-export tools.

Courses are available in person at Glorond's Wilmington, Delaware training center and by live virtual instruction.

## 9. Partner Ecosystem

9.1 Glorond works with a range of equipment manufacturers, integrators and service contractors to deliver ThermaGrid Orchestrator in the field. With Release 6, Glorond is expanding its **Certified Integration Partner** program. The program gives partners access to the following:

- early-access builds;
- the hardware-in-the-loop reference environment for joint testing;
- technical certification for partner engineers; and
- co-development of equipment-specific integration profiles.

9.2 Glorond is also publishing an updated **Equipment Compatibility Guide**. The guide lists the CDUs, air handlers, in-row coolers, rear-door heat exchangers, chillers and controllers that have been tested with Release 6. It is available on Glorond's website and will be updated as further equipment is validated.

9.3 Glorond does not identify its licensees or partners publicly without their consent.

## 10. Sustainability

10.1 Data center operators face growing pressure to reduce energy and water consumption. Many are also preparing for new disclosure requirements in several jurisdictions. ThermaGrid Orchestrator 6 supports these efforts in three ways:

- **Optimization routines.** These reduce overcooling and extend economizer hours.
- **Plant-level coordination.** This lets chilled-water supply temperatures be raised safely where liquid-cooled loads permit.
- **Reporting tools.** These track cooling energy, estimated power usage effectiveness contributions and, with the optional water-usage package, water consumption at the cooling-zone and plant level.

10.2 Savings depend on facility design, climate, equipment and operating practices. Glorond's engineers can help customers develop a measurement and verification plan for optimization projects.

## 11. Launch Events

11.1 Glorond will host a series of technical launch webinars for facility engineers, controls engineers and commissioning professionals during the weeks of October 20 and October 27, 2025. Topics will include:

- predictive control design and fail-safe behavior;
- liquid-cooling loop tuning;
- hybrid-cooling sequences; and
- cybersecurity architecture for cooling control.

11.2 Glorond will also demonstrate ThermaGrid Orchestrator 6, including a live hardware-in-the-loop simulation of a hybrid-cooled AI data hall, at industry conferences during the fourth quarter of 2025. Registration details and demonstration schedules are available on Glorond's website.

## 12. Frequently Asked Questions

12.1 **Is ThermaGrid Orchestrator 6 a cloud service?**
No. The platform is installed on servers and edge controllers that the customer hosts and controls. Cooling control does not depend on any Glorond-hosted service.

12.2 **Can predictive control be switched off?**
Yes. Operators can enable or disable predictive control for each cooling zone. When predictive control is disabled or load signals are unavailable, the platform uses conventional feedback control.

12.3 **Will Release 6 be installed automatically?**
No. Customers decide when to install each Release. They can validate it in a staging environment first, and each Release includes a rollback procedure.

12.4 **Does Release 6 require new hardware?**
Most existing deployments can install Release 6 on their current server and edge controller hardware, subject to the minimum requirements in the documentation. Glorond recommends a pre-upgrade review for facilities adding liquid-cooling capacity.

12.5 **How do existing customers obtain the Upgrade?**
Existing licensees should contact their Glorond account manager or the technical support center. Availability for each licensee is governed by that licensee's agreement with Glorond.

## 13. About ThermaGrid Orchestrator

13.1 ThermaGrid Orchestrator is Glorond's cooling-control software platform for data center environments. It monitors thermal conditions across a facility. It directs the operation of liquid-cooling and air-cooling infrastructure through Control Outputs to chillers, pumps, valves, cooling distribution units, air handlers and other equipment.

13.2 The platform consists of the following:

- redundant server components;
- edge controller firmware;
- an operator console;
- integration adapters for building management and related systems; and
- a thermal analytics and optimization module.

13.3 ThermaGrid Orchestrator is used in colocation, hyperscale and enterprise data centers in North America.

## 14. About Glorond Controls, Inc.

14.1 Glorond Controls, Inc. develops, licenses and supports software for monitoring and controlling cooling infrastructure in data centers and other mission-critical facilities. The company is headquartered at 4100 Meridian Park Drive, Suite 300, Wilmington, Delaware 19803. Its engineering team combines expertise in controls engineering, thermal systems, software development and industrial cybersecurity.

14.2 Glorond maintains a quality management system certified to ISO 9001. It operates a hardware-in-the-loop reference test environment for validating control software against representative cooling architectures.

14.3 For more information, visit Glorond's website or contact the company at the address below.

## 15. Forward-Looking Statements

15.1 This press release contains forward-looking statements, including statements about the following:

(a) the expected features, performance, benefits and availability of ThermaGrid Orchestrator 6 and related modules;

(b) Glorond's product roadmap, partner programs, training offerings and launch events; and

(c) trends in the data center and cooling industries.

15.2 Words such as "anticipate," "expect," "intend," "plan," "will," "designed to" and similar expressions identify forward-looking statements. These statements are based on Glorond's current expectations and assumptions. They are subject to risks and uncertainties that could cause actual results to differ materially, including:

- changes in customer demand;
- the pace of adoption of liquid-cooling technologies;
- competition;
- the performance of third-party equipment and systems;
- cybersecurity threats;
- supply-chain conditions; and
- general economic conditions.

15.3 Performance figures in this release are based on Glorond's internal testing in its reference environment. They are not a guarantee of results in any particular facility.

15.4 Nothing in this press release modifies the terms of any agreement between Glorond and any customer or partner. Those terms are governed solely by the applicable agreement.

15.5 Glorond undertakes no obligation to update any forward-looking statement, except as required by law.

## 16. Trademarks

16.1 ThermaGrid and ThermaGrid Orchestrator are trademarks of Glorond Controls, Inc. All other trademarks are the property of their respective owners. BACnet is a registered trademark of ASHRAE. Modbus is a registered trademark of Schneider Electric USA, Inc. OPC UA is a specification of the OPC Foundation.

## 17. Media and Investor Contacts

**Media Contact**
Marisol T. Brennick
Director of Corporate Communications
Glorond Controls, Inc.
4100 Meridian Park Drive, Suite 300
Wilmington, Delaware 19803
Email: media@glorondcontrols.com

**Sales Inquiries**
Glorond Controls, Inc. – Sales
Email: sales@glorondcontrols.com

**Partner Program Inquiries**
Glorond Controls, Inc. – Partner Programs
Email: partners@glorondcontrols.com

###