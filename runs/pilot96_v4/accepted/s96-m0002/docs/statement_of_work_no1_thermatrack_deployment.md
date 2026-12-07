# STATEMENT OF WORK NO. 1

## Lamir ThermaTrack Deployment: Temperature Monitoring Program

This Statement of Work No. 1 (this "**Statement of Work**" or "**SOW No. 1**") is entered into as of March 1, 2025 (the "**SOW Effective Date**") by and between **Lamir Systems, LLC**, a Delaware limited liability company ("**Lamir**"), and **Fapun Cold Chain, Inc.**, a Delaware corporation ("**Licensee**"). It is issued under the Software License Agreement between Lamir and Licensee dated March 1, 2025 (the "**Agreement**").

## 1. INCORPORATION AND INTERPRETATION

1.1 **Incorporation.** This Statement of Work is a "Statement of Work" for the purposes of the Agreement. It is incorporated into and governed by the Agreement. Lamir shall license the Platform, supply Hardware and perform Professional Services under this Statement of Work in accordance with the Agreement, the Service Level Schedule and the Quality Agreement.

1.2 **Defined Terms.** Capitalized terms used but not defined in this Statement of Work have the meanings given in the Agreement. In this Statement of Work:

"**Covered Facilities**" means the fourteen (14) facilities of Licensee listed in Annex A, as that list may be modified under Section 11.

"**Deployment Wave**" means each of the three groups of Covered Facilities identified in Annex A for phased installation under Section 6.2.

"**Facility Go-Live**" means, for each Covered Facility, the date on which the Go-Live criteria in Section 7.1 have been satisfied for that Covered Facility.

"**Go-Live**" means the first Facility Go-Live to occur under this Statement of Work.

"**Hardware Charges**" means the charges for Hardware described in Section 5.2.

"**Implementation Fees**" means the fees for Professional Services described in Section 5.3.

"**Project Plan**" means the detailed implementation plan prepared and maintained under Section 6.1.

1.3 **Sections of the Agreement.** References in this Statement of Work to Sections of the Agreement are to Sections of the Agreement as in effect on the SOW Effective Date. This Statement of Work does not vary any provision of the Agreement.

## 2. LICENSED SCOPE

2.1 **Licensed Scope.** The licensed scope under this Statement of Work is temperature monitoring at 14 Covered Facilities in the United States. Within that scope, Licensee and its Authorized Users may use the Platform to:

(a) collect, record and store continuous temperature readings, and humidity readings where humidity sensors are deployed, from the Hardware installed at each Covered Facility;

(b) configure Alert thresholds, escalation contacts, notification routing and acknowledgment workflows for each monitored zone;

(c) receive and acknowledge Alerts by SMS, e-mail, voice call, push notification and dashboard display;

(d) generate and export temperature reports, excursion reports, certificates of temperature conformance, calibration records and audit trails for each Covered Facility; and

(e) access the Platform through the ThermaTrack web application, mobile applications and the read-only reporting application programming interface described in the Documentation.

2.2 **Platform Modules.** The following Platform modules are included in the licensed scope at no additional charge: (a) ThermaTrack Core Monitoring; (b) ThermaTrack Alert Manager; (c) ThermaTrack Compliance Reporting, including the 21 C.F.R. Part 11 electronic signature and audit trail features; (d) ThermaTrack Calibration Manager; and (e) ThermaTrack Mobile for iOS and Android.

2.3 **Authorized Users.** Licensee may designate up to six hundred (600) named Authorized Users across all Covered Facilities. Licensee may reassign named Authorized User credentials at any time by deactivating a departing user and activating a replacement. Read-only report recipients who receive exports or scheduled reports from the Platform without logging in do not count toward this limit.

2.4 **Monitored Zones.** At each Covered Facility, the Platform shall monitor the zones identified in the facility site survey completed under Section 6.3. These typically include frozen storage (-25°C to -15°C), refrigerated storage (2°C to 8°C), controlled room temperature storage (15°C to 25°C), staging and dock areas, and ultra-low freezers where present. The final zone configuration for each Covered Facility shall be recorded in the Project Plan.

## 3. HARDWARE

3.1 **Hardware to be Supplied.** Lamir shall supply and install the following Hardware across the Covered Facilities, allocated by facility as shown in Annex A:

| Item | Lamir Model | Quantity |
|---|---|---|
| Wireless temperature sensors (internal thermistor), including probe-capable variants | TT-S400 / TT-S400P | 1,860 |
| Cellular/Ethernet gateways with 72-hour battery backup | TT-G200 | 64 |
| Repeaters | TT-R50 | As determined in site surveys, up to 140 |
| Glycol-buffered product-simulation probes | TT-PB10 | As determined in site surveys, up to 400 |
| Mounting kits, enclosures and cabling | Various | As required |

3.2 **Calibration.** Lamir shall deliver each sensor and probe with a NIST-traceable calibration certificate issued within the ninety (90) days before delivery, in accordance with Section 5.3 of the Agreement. Lamir shall perform recalibration or swap-out of sensors and probes every twelve (12) months from each item's initial calibration date and shall upload updated certificates to ThermaTrack Calibration Manager.

3.3 **Delivery.** Lamir shall deliver Hardware to each Covered Facility DDP (Incoterms 2020) no later than ten (10) Business Days before the scheduled installation start date for that Covered Facility in the Project Plan.

3.4 **Title.** Title to each item of Hardware passes to Licensee when Licensee has paid in full the Hardware Charges allocable to that item under Section 5.2. Until title passes, Licensee shall keep the Hardware free of liens created by Licensee and shall not remove it from the Covered Facility where it is installed except for return to Lamir or relocation agreed under Section 11.

3.5 **Spares.** Lamir shall maintain: (a) at each Covered Facility, a stock of spare sensors equal to five percent (5%) of the sensors installed at that Covered Facility (rounded up) and one (1) spare gateway; and (b) at its regional depots in Edison, New Jersey; Memphis, Tennessee; and Reno, Nevada, additional spare sensors, gateways and repeaters sufficient to meet the replacement time frames in the Service Level Schedule. Lamir shall replenish facility spare stock within ten (10) Business Days after any spare is placed into service.

3.6 **Batteries.** Sensor batteries shall be replaced under Section 5.6 of the Agreement. Lamir shall perform battery replacement during its scheduled preventive maintenance visits to each Covered Facility, which shall occur at least twice per calendar year, and in response to low-battery Alerts.

## 4. TERM, GO-LIVE AND COMMITTED PERIOD

4.1 **Term of this Statement of Work.** This Statement of Work commences on the SOW Effective Date and continues in accordance with Section 12.3 of the Agreement.

4.2 **Target Go-Live Dates.** The Parties shall use commercially reasonable efforts to achieve Facility Go-Live in accordance with the following target schedule. The Project Plan shall set out detailed dates for each Covered Facility.

| Deployment Wave | Covered Facilities (Annex A) | Target Facility Go-Live |
|---|---|---|
| Wave 1 | Facilities 1 to 4 | On or before June 30, 2025 |
| Wave 2 | Facilities 5 to 9 | On or before September 30, 2025 |
| Wave 3 | Facilities 10 to 14 | On or before December 31, 2025 |

4.3 **Committed Period.** The "**Committed Period**" for this Statement of Work is sixty (60) months from Go-Live. The Committed Period is the period over which the Hardware Charges are amortized under Section 5.2, and over which the Parties have priced the Hardware supplied under this Statement of Work. Lamir shall maintain, support, recalibrate and replace the Hardware in accordance with the Agreement, this Statement of Work and the Service Level Schedule throughout the Committed Period.

4.4 **Delay.** If Lamir fails to achieve Facility Go-Live for any Covered Facility within thirty (30) days after the target date in Section 4.2 (as adjusted for any delay caused by Licensee or by a Force Majeure Event), Lamir shall credit Licensee one percent (1%) of the Implementation Fees allocable to the affected Deployment Wave for each full week of delay, up to a maximum of ten percent (10%) of those Implementation Fees. Lamir shall apply the credit against the next invoice for Implementation Fees or, if none remains, against the next invoice for the Annual Subscription Fee.

## 5. FEES AND INVOICING

5.1 **Annual Subscription Fee.** The Annual Subscription Fee is $1,260,000 for the licensed scope described in Section 2, covering all fourteen (14) Covered Facilities and up to the number of Authorized Users in Section 2.3. The Annual Subscription Fee includes hosting, Updates, technical support, preventive maintenance visits, calibration and recalibration, battery replacement and Hardware warranty repair or replacement in accordance with the Agreement and the Service Level Schedule. Lamir shall invoice the Annual Subscription Fee annually in advance, with the first invoice issued on Go-Live and each subsequent invoice issued on the anniversary of Go-Live. For the period from Go-Live until the last Facility Go-Live, Lamir shall invoice the Annual Subscription Fee pro rata by reference to the number of Covered Facilities that have achieved Facility Go-Live. Lamir shall issue a true-up invoice at each later Facility Go-Live for the balance of the then-current subscription year.

5.2 **Hardware Charges.** The total Hardware Charges for the Hardware described in Section 3.1 are $2,100,000. The Hardware Charges are amortized in equal monthly installments of $35,000 over the Committed Period. Lamir shall invoice each installment monthly in arrears, beginning in the month following Go-Live. Replacement Hardware supplied under the Hardware warranty in Section 5.4 of the Agreement, spares under Section 3.5 and replacement batteries are included in the Annual Subscription Fee and do not give rise to additional Hardware Charges. Additional Hardware that Licensee orders for new zones or Covered Facilities shall be priced under Section 11.

5.3 **Implementation Fees.** The Implementation Fees for the Professional Services described in Section 6 are $385,000, invoiced on achievement of the following milestones:

| Milestone | Description | Fee |
|---|---|---|
| M1 | Approval of the Project Plan and validation master plan addendum | $38,500 |
| M2 | Completion of site surveys for all Covered Facilities | $38,500 |
| M3 | Facility Go-Live for all Wave 1 Covered Facilities | $96,250 |
| M4 | Facility Go-Live for all Wave 2 Covered Facilities | $96,250 |
| M5 | Facility Go-Live for all Wave 3 Covered Facilities | $96,250 |
| M6 | Delivery of final validation summary reports for all Covered Facilities | $19,250 |
| **Total** | | **$385,000** |

5.4 **Expenses.** The Fees under this Statement of Work include all travel, lodging and out-of-pocket expenses of Lamir personnel and subcontractors. Lamir shall not invoice expenses under Section 8.6 of the Agreement for work within the scope of this Statement of Work.

5.5 **Payment, Taxes and Adjustments.** Payment terms, disputed invoices, taxes and fee adjustments are governed by Sections 8.2, 8.3, 8.5 and 8.7 of the Agreement.

5.6 **Invoicing Details.** Lamir shall address invoices to Fapun Cold Chain, Inc., Accounts Payable, 875 Harbor Logistics Drive, Edison, New Jersey 08837, and deliver them by e-mail to ap@fapuncoldchain.com. Each invoice shall reference this Statement of Work, the purchase order number Licensee provides, the applicable milestone or billing period, and, for Annual Subscription Fee invoices, the Covered Facilities included.

## 6. PROFESSIONAL SERVICES

6.1 **Project Plan.** Within twenty (20) Business Days after the SOW Effective Date, Lamir shall prepare and deliver to Licensee for approval a Project Plan that sets out, for each Covered Facility: (a) site survey dates; (b) Hardware delivery and installation dates; (c) network and power readiness requirements; (d) configuration and Alert routing workshops; (e) validation activities; (f) training sessions; and (g) the target Facility Go-Live date. Licensee shall approve the Project Plan or provide reasonable comments within ten (10) Business Days after receipt. Lamir shall update the Project Plan at least every two weeks until the last Facility Go-Live.

6.2 **Phased Deployment.** Lamir shall deploy the Platform in the three Deployment Waves set out in Annex A. Lamir may begin work on a Deployment Wave before the preceding Deployment Wave has been completed if the Project Plan provides for it.

6.3 **Site Surveys.** For each Covered Facility, Lamir shall conduct an on-site survey to: (a) confirm the monitored zones and their temperature ranges; (b) determine sensor and probe placement, taking account of the most recent temperature mapping study for each zone; (c) assess wireless coverage and determine repeater and gateway placement; (d) confirm power and network connection points; and (e) identify any site-specific health, safety or access constraints. Lamir shall deliver a written site survey report for Licensee's approval within five (5) Business Days after each survey.

6.4 **Installation and Configuration.** Lamir shall install, commission and configure the Hardware and the Platform at each Covered Facility in accordance with the approved site survey report and the Documentation. This includes: (a) mounting sensors, probes, repeaters and gateways; (b) registering each device in the Platform and associating it with its monitored zone; (c) configuring Alert thresholds, delay settings and escalation contacts as specified by Licensee; (d) configuring user roles, permissions and electronic signature settings; and (e) configuring scheduled reports.

6.5 **Validation.** Lamir shall provide the following validation deliverables and support for each Covered Facility, with each Party's responsibilities allocated as further described in the Quality Agreement:

(a) a validation master plan addendum for the Platform, prepared on Lamir's standard template and adapted to Licensee's validation master plan;

(b) installation qualification (IQ) and operational qualification (OQ) protocols for the Platform and Hardware, executed by Lamir personnel with Licensee witnessing;

(c) Alert verification testing, demonstrating delivery of Alerts through each configured channel for each monitored zone;

(d) support for Licensee's performance qualification (PQ), including data extracts and on-site technical support during PQ execution; and

(e) a validation summary report for each Covered Facility.

6.6 **Parallel Running.** For each Covered Facility that is transitioning from a legacy monitoring system, Lamir shall support a parallel running period of at least fourteen (14) days. During that period both systems record readings and the Parties compare the results. Licensee shall not be required to decommission any legacy system until Facility Go-Live has occurred.

6.7 **Training.** Lamir shall provide: (a) on-site administrator training at each Covered Facility for up to ten (10) Licensee personnel; (b) live virtual end-user training sessions, recorded for Licensee's later use, sufficient to train all Authorized Users; (c) Alert response training for designated responders at each Covered Facility; and (d) training materials in electronic form that Licensee may incorporate into its standard operating procedures under Section 3.3 of the Agreement.

6.8 **Personnel.** Lamir shall assign a named project manager for the deployment who remains assigned until the last Facility Go-Live, subject to Section 6.2 of the Agreement. Lamir's initial project manager is Priya Natarajan. Licensee's initial project manager is Marcus Delgado, Director of Quality Systems.

## 7. GO-LIVE CRITERIA

7.1 **Facility Go-Live Criteria.** Facility Go-Live occurs for a Covered Facility when all of the following have been completed and Licensee has confirmed completion in writing, which confirmation Licensee shall not unreasonably withhold or delay:

(a) all Hardware identified in the approved site survey report has been installed, registered in the Platform and is reporting readings;

(b) the IQ and OQ protocols for that Covered Facility have been executed with no open critical or major deviations;

(c) Alert verification testing has been completed successfully for every monitored zone and every configured notification channel;

(d) each sensor and probe has a current NIST-traceable calibration certificate uploaded to the Platform;

(e) where Section 6.6 applies, the parallel running period has been completed and the readings from the Platform are within the accuracy tolerances in the Documentation;

(f) administrator and Alert response training for that Covered Facility has been delivered; and

(g) the Platform has operated at that Covered Facility for seven (7) consecutive days without any data gap exceeding fifteen (15) minutes, other than gaps caused by Licensee's network or power failures.

7.2 **Nonconformities.** If any Go-Live criterion is not met, Section 6.6 of the Agreement applies.

## 8. LICENSEE RESPONSIBILITIES

8.1 **Site Readiness.** For each Covered Facility, Licensee shall, by the dates set out in the Project Plan: (a) provide access to all monitored zones, including escort where required by Licensee's site rules; (b) provide 110V power outlets at the approved gateway locations; (c) provide at least one wired Ethernet connection with outbound internet access at each gateway location, or confirm that cellular backhaul is to be used; and (d) open the network ports and allow the domains specified in the Documentation.

8.2 **Connectivity.** Under Section 4.4 of the Agreement, Licensee is responsible for its local network infrastructure and internet connectivity. Lamir shall supply and pay for cellular backhaul service for every gateway as a failover path, so that each gateway can transmit readings and Alerts if Licensee's wired connectivity is lost.

8.3 **Information.** Licensee shall provide Lamir with: (a) its most recent temperature mapping studies for each monitored zone; (b) its Alert threshold, delay and escalation requirements for each monitored zone; (c) lists of Authorized Users and their roles; and (d) applicable site safety, security, gowning and sanitation procedures.

8.4 **Licensee Delay.** If Licensee fails to perform any responsibility under this Section 8 by the date set out in the Project Plan and the failure delays Lamir's performance, the affected dates in the Project Plan and Section 4.2 shall be extended by a period equal to the delay caused. Lamir shall notify Licensee in writing promptly after it becomes aware of any such delay.

## 9. PROJECT GOVERNANCE

9.1 **Project Meetings.** Until the last Facility Go-Live, the Parties' project managers shall meet weekly, by video conference or in person, to review progress against the Project Plan, open issues, risks and upcoming activities. Lamir shall circulate a written status report at least one (1) Business Day before each meeting.

9.2 **Steering Committee.** The Parties shall establish a steering committee comprising at least two (2) senior representatives of each Party. During deployment, the steering committee shall meet monthly, and after the last Facility Go-Live, at least quarterly. The steering committee shall review project and service performance, Service Level Schedule reporting, calibration status, the product roadmap and any matters escalated by the project managers. The steering committee has no authority to amend the Agreement or this Statement of Work. Any amendment must comply with Section 19.4 of the Agreement, and any change must comply with Section 11.

9.3 **Service Reviews.** After the last Facility Go-Live, Lamir shall provide Licensee with a monthly service report covering: (a) Platform availability; (b) Alert delivery performance; (c) support incidents and their resolution; (d) Hardware replacements and spare stock levels; (e) calibration status by Covered Facility; and (f) any Security Incidents.

## 10. DATA, RETENTION AND DELIVERABLES

10.1 **Retention.** Lamir shall retain Licensee Data for each Covered Facility for the Term and for any longer retention period stated in the Quality Agreement, in accordance with Section 9.3 of the Agreement.

10.2 **Legacy Data.** Where Licensee provides historical temperature data from a legacy monitoring system in a format supported by the Documentation, Lamir shall import up to twenty-four (24) months of historical data per Covered Facility into the Platform as read-only archive records. These records shall be labeled as imported legacy data and shall include the source system identifier.

10.3 **Deliverables.** The site survey reports, Project Plan, validation master plan addendum, executed IQ and OQ protocols, Alert verification test records, validation summary reports and training materials prepared under this Statement of Work are Deliverables for the purposes of Section 11.3 of the Agreement.

## 11. CHANGES TO SCOPE

11.1 **Change Requests.** Section 2.4 of the Agreement governs changes to this Statement of Work, including the addition, removal or relocation of Covered Facilities and the addition of monitored zones or Hardware.

11.2 **Pricing for Additional Scope.** For any additional Covered Facility, monitored zone or Hardware agreed under Section 11.1, Lamir shall price its change assessment on a basis consistent with the pricing in Section 5. This includes a per-facility subscription component derived from the Annual Subscription Fee and Hardware pricing at unit rates no higher than those reflected in the Hardware Charges.

11.3 **Relocation.** If Licensee relocates operations from one Covered Facility to a replacement facility in the United States, Lamir shall, at Licensee's request, decommission the Hardware at the original facility and reinstall it at the replacement facility. The replacement facility shall then be a Covered Facility in substitution for the original facility. Lamir shall perform the decommissioning and reinstallation at its then-current professional services rates, and shall supply any additional Hardware needed at the replacement facility under Section 11.2.

## 12. GENERAL

12.1 **Notices.** Notices under this Statement of Work shall be given in accordance with Section 19.1 of the Agreement. Operational communications between project managers may be given by e-mail.

12.2 **Counterparts.** This Statement of Work may be executed in counterparts and by electronic signature in accordance with Section 19.13 of the Agreement.

IN WITNESS WHEREOF, the Parties have executed this Statement of Work No. 1 as of the SOW Effective Date.

**LAMIR SYSTEMS, LLC**

By: _______________________________
Name: Daniel R. Okafor
Title: Chief Executive Officer
Date: March 1, 2025

**FAPUN COLD CHAIN, INC.**

By: _______________________________
Name: Teresa M. Valcourt
Title: Chief Operating Officer
Date: March 1, 2025

## ANNEX A: COVERED FACILITIES

| No. | Facility | Address | Facility Type | Wave | Sensors | Gateways |
|---|---|---|---|---|---|---|
| 1 | Edison Pharma Hub | 875 Harbor Logistics Drive, Edison, NJ 08837 | Pharmaceutical warehouse (2°C to 8°C, CRT, frozen) | 1 | 180 | 6 |
| 2 | Allentown Distribution Center | 6400 Industrial Boulevard, Allentown, PA 18106 | Pharmaceutical and food warehouse | 1 | 140 | 5 |
| 3 | Columbus Cross-Dock | 2150 Rickenbacker Parkway, Columbus, OH 43217 | Cross-dock | 1 | 120 | 4 |
| 4 | Indianapolis Cold Storage | 5800 West Airport Road, Indianapolis, IN 46241 | Frozen and refrigerated food warehouse | 1 | 150 | 5 |
| 5 | Louisville Biologics Center | 4100 Air Commerce Drive, Louisville, KY 40209 | Biologics warehouse (including ultra-low freezers) | 2 | 110 | 4 |
| 6 | Memphis Regional Hub | 3900 Tchulahoma Road, Memphis, TN 38118 | Pharmaceutical and food warehouse | 2 | 200 | 7 |
| 7 | Atlanta Distribution Center | 1200 Southpark Boulevard, Forest Park, GA 30297 | Pharmaceutical warehouse | 2 | 130 | 4 |
| 8 | Lakeland Food Cold Storage | 3300 County Line Road, Lakeland, FL 33811 | Frozen food warehouse | 2 | 100 | 4 |
| 9 | Charlotte Cross-Dock | 9100 Westinghouse Boulevard, Charlotte, NC 28273 | Cross-dock | 2 | 90 | 3 |
| 10 | Dallas Distribution Center | 2700 Freeport Parkway, Coppell, TX 75019 | Pharmaceutical and food warehouse | 3 | 160 | 5 |
| 11 | Chicago O'Hare Facility | 1500 Busse Road, Elk Grove Village, IL 60007 | Pharmaceutical warehouse and cross-dock | 3 | 140 | 5 |
| 12 | Reno Cold Storage | 400 Lear Boulevard, Reno, NV 89506 | Frozen and refrigerated food warehouse | 3 | 80 | 3 |
| 13 | Inland Empire Hub | 4500 East Airport Drive, Ontario, CA 91761 | Pharmaceutical and food warehouse | 3 | 170 | 6 |
| 14 | Kent Distribution Center | 22000 84th Avenue South, Kent, WA 98032 | Food warehouse and cross-dock | 3 | 90 | 3 |
| | **Total** | | | | **1,860** | **64** |

Sensor counts include probe-capable sensors. The quantities of repeaters and product-simulation probes at each Covered Facility shall be determined in the site surveys under Section 6.3, within the maximum quantities in Section 3.1, and recorded in the Project Plan.