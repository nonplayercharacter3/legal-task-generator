# SERVICE LEVEL SCHEDULE

This Service Level Schedule (this "**Schedule**") is attached to and forms part of the Master Services Agreement dated as of July 1, 2025 (the "**Agreement**") between **Mebos Student Transportation, Inc.** ("**Client**") and **Brolur Fleet Systems LLC** ("**Provider**").

## 1. INTRODUCTION AND DEFINITIONS

**1.1 Purpose.** This Schedule sets out:

(a) the service levels that Provider must meet in providing the Services;

(b) how those service levels are measured and reported;

(c) the service credits that apply to service level failures;

(d) the performance standards, reporting obligations and remedies that apply during the Pilot Period; and

(e) the grounds on which Client may terminate the Agreement, in whole or in respect of any affected Depot, under Section 12.5 of the Agreement.

**1.2 Defined Terms.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. In this Schedule the following terms have the following meanings:

"**Chronic Failure**" has the meaning given in Section 9.1.

"**Critical Service Level**" means each service level identified as critical in the table in Section 2.2.

"**Data Latency**" means the time between the capture of a Vehicle location data point by the Equipment and the display of that data point on the Platform's dispatcher console.

"**Fleet Uptime**" means, for any Measurement Period and any Depot, the percentage of Scheduled Vehicle Minutes during which the Equipment in each in-service Vehicle at that Depot transmits valid location data to the Platform at intervals of not more than thirty (30) seconds. It is calculated under Section 3.2.

"**Incident**" means any failure, malfunction, degradation or interruption of the Equipment, the Platform or any other part of the Services.

"**Measurement Period**" means each calendar month during the Term, except that during the Pilot Period it also means the Pilot Period taken as a whole for the purposes of Section 5.

"**Monthly Performance Report**" has the meaning given in Section 3.4.

"**Monthly Recurring Fees**" means the recurring service fees payable under Section A.1 of Exhibit A for the relevant Measurement Period. Where this Schedule refers to Monthly Recurring Fees for a Depot, it means the fees attributable to Vehicles assigned to that Depot.

"**Pilot Depots**" means the Depots listed in Annex 1.

"**Pilot Fleet Uptime Target**" has the meaning given in Section 5.2.

"**Pilot Performance Report**" has the meaning given in Section 5.1.

"**Pilot Period**" means the period beginning on the earliest Go-Live Date at any Pilot Depot and ending on June 30, 2026.

"**Platform Availability**" means, for any Measurement Period, the percentage of minutes during which the Platform's dispatcher console, route-optimization engine, parent notification tools and application programming interfaces are available and functioning materially in accordance with the Documentation. It is calculated under Section 3.3.

"**Route Hours**" means, for each Depot, the periods on each School Day between 5:00 a.m. and 9:30 a.m. and between 1:30 p.m. and 6:30 p.m., local time, together with any other periods that Client notifies to Provider in writing for extracurricular, summer school, special education or late-run service.

"**Scheduled Maintenance**" means maintenance of the Platform that Provider carries out under Section 3.3(b).

"**Scheduled Vehicle Minutes**" means, for any Measurement Period and any Depot, the total number of minutes during Route Hours in which each Vehicle at that Depot was dispatched on a route, as recorded in Client's dispatch records or the Platform.

"**School Day**" means any day on which any District Customer served from the relevant Depot holds classes or otherwise requires Client to provide student transportation.

"**Service Credit**" means a credit calculated under Section 4.

"**Severity Level**" means the classification of an Incident under Section 6.2.

## 2. SERVICE LEVELS

**2.1 General.** Provider shall meet or exceed each service level in Section 2.2 in each Measurement Period, at each Depot where the relevant Services have reached their Go-Live Date.

**2.2 Service Level Table.**

| No. | Service Level | Target | Measurement Basis | Critical |
|---|---|---|---|---|
| SL-1 | Fleet Uptime | 98.5% | Per Depot, per Measurement Period | Yes |
| SL-2 | Platform Availability (Route Hours) | 99.9% | All Depots, per Measurement Period | Yes |
| SL-3 | Platform Availability (all other times) | 99.5% | All Depots, per Measurement Period | No |
| SL-4 | Data Latency | 95% of data points displayed within 10 seconds; 99% within 30 seconds | All Depots, per Measurement Period | Yes |
| SL-5 | Help Desk Response, Severity 1 | 15 minutes, 24 hours a day, 7 days a week | Per Incident | Yes |
| SL-6 | Help Desk Response, Severity 2 | 1 hour during Route Hours; 4 hours otherwise | Per Incident | No |
| SL-7 | Help Desk Response, Severity 3 and 4 | 1 Business Day | Per Incident | No |
| SL-8 | Equipment Repair or Replacement | Within 2 Business Days after notification (within 1 Business Day where 5% or more of a Depot's Vehicles are affected) | Per Incident | No |
| SL-9 | Installation in Added Vehicles | Within 15 Business Days after Client's notice under Section 2.5 of the Agreement | Per notice | No |
| SL-10 | Monthly Performance Report Delivery | Within 10 Business Days after the end of each Measurement Period | Per Measurement Period | No |

**2.3 Achievement Measurement.** For per-Incident service levels (SL-5 through SL-8), Provider meets the service level for a Measurement Period only if it meets the target for at least ninety-five percent (95%) of the Incidents of the relevant type in that Measurement Period, and in no case misses the target for any single Incident by more than double the target time.

## 3. MEASUREMENT AND REPORTING

**3.1 Measurement Tools.** Provider shall measure performance against each service level using automated monitoring tools that record the relevant data at a granularity of not more than one (1) minute. Provider shall give Client read-only access to the underlying monitoring data through the Platform's reporting tools. If Provider fails to measure or record performance for any service level in any Measurement Period, Provider is deemed to have failed that service level for that Measurement Period, unless the failure to measure was caused by Client.

**3.2 Fleet Uptime Calculation.** Fleet Uptime for each Depot is calculated as follows:

Fleet Uptime (%) = ((Scheduled Vehicle Minutes − Non-Reporting Vehicle Minutes) ÷ Scheduled Vehicle Minutes) × 100

where "**Non-Reporting Vehicle Minutes**" means the total number of Scheduled Vehicle Minutes during which a Vehicle's Equipment failed to transmit valid location data to the Platform at the required interval. Minutes are excluded from Non-Reporting Vehicle Minutes only to the extent the failure resulted from: (a) physical damage to the Equipment caused by Client's misuse, accident, vandalism or unauthorized modification; (b) a Vehicle's ignition being switched off while the Vehicle was not in motion; or (c) a Force Majeure Event, subject to Section 17.7 of the Agreement. A loss of cellular coverage is not excluded unless it results from a widespread network failure that qualifies as a Force Majeure Event.

**3.3 Platform Availability Calculation.**

(a) Platform Availability is calculated as follows:

Platform Availability (%) = ((Total Minutes − Unavailable Minutes) ÷ Total Minutes) × 100

where "Total Minutes" means the total minutes in the relevant Measurement Period (or, for SL-2, the total minutes of Route Hours across all Depots in that Measurement Period), and "Unavailable Minutes" means minutes during which any material function of the Platform was unavailable or materially degraded, excluding Scheduled Maintenance.

(b) Provider may carry out Scheduled Maintenance only between 11:00 p.m. and 4:00 a.m. Eastern Time, on not less than five (5) Business Days' notice to Client, and for not more than eight (8) hours in any Measurement Period. Provider shall not carry out Scheduled Maintenance during Route Hours, during the first ten (10) School Days of any school year, or on any day that Client notifies to Provider as a day of significant route changes. Maintenance carried out in breach of this Section 3.3(b) is not Scheduled Maintenance.

**3.4 Monthly Performance Report.** Within ten (10) Business Days after the end of each Measurement Period, Provider shall deliver to Client a written report (each, a "**Monthly Performance Report**") containing the information listed in Annex 2. Each Monthly Performance Report shall be certified as accurate by Provider's account manager.

**3.5 Report Review.** Client may review and query any Monthly Performance Report and the underlying data. Provider shall respond to any query within five (5) Business Days. Client's acceptance of, or failure to query, a Monthly Performance Report does not waive any of Client's rights.

**3.6 Discrepancies.** If Client's dispatch records or other reasonable evidence show that a Monthly Performance Report overstates Provider's performance, the Parties shall reconcile the data in good faith. Any Service Credit found to be due as a result shall be applied to the next invoice. Disputes that the Parties cannot reconcile are subject to Section 17.3 of the Agreement.

## 4. SERVICE CREDITS

**4.1 Entitlement.** If Provider fails to meet a service level in any Measurement Period, Provider shall credit Client the applicable Service Credit set out in Section 4.2. Service Credits are subject to Section 6.2 of the Agreement.

**4.2 Service Credit Amounts.**

| Service Level | Performance | Service Credit |
|---|---|---|
| SL-1 Fleet Uptime | Below 98.5% but at or above 97.0% | 5% of Monthly Recurring Fees for the affected Depot |
| | Below 97.0% but at or above 95.0% | 10% of Monthly Recurring Fees for the affected Depot |
| | Below 95.0% | 20% of Monthly Recurring Fees for the affected Depot |
| SL-2 Platform Availability (Route Hours) | Below 99.9% but at or above 99.5% | 5% of total Monthly Recurring Fees |
| | Below 99.5% but at or above 99.0% | 10% of total Monthly Recurring Fees |
| | Below 99.0% | 15% of total Monthly Recurring Fees |
| SL-3 Platform Availability (other times) | Below 99.5% | 3% of total Monthly Recurring Fees |
| SL-4 Data Latency | Either threshold not met | 5% of total Monthly Recurring Fees |
| SL-5 Help Desk Response, Severity 1 | Not met | 5% of total Monthly Recurring Fees |
| SL-6 and SL-7 Help Desk Response | Not met | 2% of total Monthly Recurring Fees |
| SL-8 Equipment Repair or Replacement | Not met | 3% of Monthly Recurring Fees for the affected Depot |
| SL-9 Installation in Added Vehicles | Not met | One month's Monthly Recurring Fees for each affected Vehicle |
| SL-10 Monthly Performance Report | Not met | 1% of total Monthly Recurring Fees |

**4.3 Cap.** The total Service Credits payable for any Measurement Period shall not exceed twenty-five percent (25%) of the total Monthly Recurring Fees for that Measurement Period. Service Credits that would have been payable but for this cap count toward the thresholds in Section 9.

**4.4 Application.** Provider shall apply Service Credits against the invoice issued for the Measurement Period following the Measurement Period in which the failure occurred. Where no further invoice will be issued, Provider shall pay the Service Credit to Client within thirty (30) days. Service Credits for Services provided in Canada shall be calculated and applied in Canadian dollars.

**4.5 Pilot Depots During Fee-Free Period.** Where no recurring fees are payable for Vehicles at a Pilot Depot under Section A.8 of Exhibit A, Service Credits for that Pilot Depot shall be calculated as if the fees set out in Section A.1 of Exhibit A were payable. They shall be applied against the first invoice on which recurring fees for that Pilot Depot are charged.

## 5. PILOT PERIOD

**5.1 Pilot Performance Report.** Within forty-five (45) days after the last day of the Pilot Period, Provider shall deliver to Client a written report (the "**Pilot Performance Report**") setting out, for each Pilot Depot and for the Pilot Depots taken together:

(a) Fleet Uptime for the Pilot Period as a whole and for each month in the Pilot Period, calculated in accordance with Section 3.2;

(b) Platform Availability and Data Latency for the Pilot Period;

(c) a list of all Severity 1 and Severity 2 Incidents during the Pilot Period, with response and resolution times;

(d) the number of Vehicles in which Equipment was installed, the dates of installation and the Go-Live Date at each Pilot Depot;

(e) a summary of Equipment repairs and replacements, including the number of units replaced and the causes of failure;

(f) any exclusions applied under Section 3.2 or Section 3.3, with supporting detail; and

(g) any root cause analyses and remediation plans delivered under Section 6.4 of the Agreement during the Pilot Period.

The Pilot Performance Report shall include, or give Client access through the Platform to, the underlying monitoring data on which each calculation is based.

**5.2 Pilot Fleet Uptime Target.** Provider shall achieve Fleet Uptime of at least ninety-eight percent (98.0%) at each Pilot Depot, measured over the Pilot Period as a whole (the "**Pilot Fleet Uptime Target**"). The Pilot Fleet Uptime Target applies in addition to SL-1, which continues to apply to each Pilot Depot for each monthly Measurement Period during the Pilot Period.

**5.3 Pilot Performance Termination Right.** If Fleet Uptime at any Pilot Depot fell below the Pilot Fleet Uptime Target, Client may terminate the Agreement, in whole or in respect of any one or more Depots, by written notice to Provider given within thirty (30) days after the date Provider delivers the Pilot Performance Report. Termination under this Section 5.3 takes effect on the date stated in Client's notice, which may not be earlier than the date of the notice, and is subject to Section 12.9 of the Agreement.

**5.4 Effect of Pilot Termination.** If Client terminates under Section 5.3:

(a) Client is liable only for undisputed Fees accrued up to the effective date of termination, and no termination fee, early termination charge or other penalty is payable;

(b) Section 3.1 of the Agreement ceases to apply to the terminated Services or Depots from the effective date of termination;

(c) Provider shall remove the Equipment from the affected Vehicles without charge, in accordance with Section 4.7 of the Agreement and Section A.5 of Exhibit A; and

(d) Provider shall refund any prepaid Fees for Services not provided after the effective date of termination.

**5.5 Pilot Remediation.** Whether or not Client exercises its rights under Section 5.3, Provider shall deliver, together with the Pilot Performance Report, a remediation plan for any Pilot Depot at which Fleet Uptime fell below the Pilot Fleet Uptime Target. The remediation plan shall identify the causes of the shortfall and the corrective actions Provider will take before deploying the Services at further Depots.

**5.6 Deployment Following Pilot.** Provider shall not begin installation at Depots other than the Pilot Depots, except as Client requests in writing, until Provider has delivered the Pilot Performance Report.

## 6. SUPPORT AND INCIDENT MANAGEMENT

**6.1 Help Desk.** Provider shall operate a help desk staffed by trained English-speaking support personnel, with French-language support available for Client's Ontario operations during Route Hours. The help desk shall be available by telephone 24 hours a day, 7 days a week for Severity 1 and Severity 2 Incidents, and by telephone, email and the Platform's support portal from 6:00 a.m. to 8:00 p.m. Eastern Time on Business Days for all other Incidents.

**6.2 Severity Levels.** Client shall reasonably assign the Severity Level of each Incident when reporting it, as follows. Provider may propose a reclassification, but Client's reasonable classification governs.

(a) **Severity 1:** The Platform is unavailable or real-time Vehicle location is unavailable for all Vehicles at any Depot, or any Incident prevents Client from locating Vehicles carrying students, communicating with drivers or responding to an emergency.

(b) **Severity 2:** A material function of the Platform, such as route optimization, stop-arrival notifications or ridership scanning, is unavailable or materially degraded, or Equipment failures affect five percent (5%) or more of the Vehicles at any Depot.

(c) **Severity 3:** A non-material function is unavailable or degraded, or Equipment failures affect individual Vehicles, without a material effect on Client's operations.

(d) **Severity 4:** General questions, documentation requests and requests for enhancements.

**6.3 Resolution Targets.** Provider shall use all reasonable efforts to resolve, or provide a workaround acceptable to Client for, each Incident within the following times after it is reported or detected: Severity 1, four (4) hours; Severity 2, one (1) Business Day; Severity 3, five (5) Business Days; Severity 4, as agreed. For Severity 1 Incidents, Provider shall provide status updates to Client's designated contacts at least every thirty (30) minutes until resolution.

**6.4 Proactive Monitoring.** Provider shall monitor the Platform and the Equipment continuously and shall notify Client of any Severity 1 or Severity 2 Incident detected by Provider within fifteen (15) minutes after detection, whether or not Client has reported it.

**6.5 Critical Failures.** Each failure to meet a Critical Service Level is a critical service level failure for the purposes of Section 6.4 of the Agreement.

**6.6 Escalation.** Provider shall maintain an escalation matrix identifying, for each Severity Level, the Provider personnel to whom unresolved Incidents will be escalated and the times at which escalation will occur. Provider shall deliver the escalation matrix to Client before the first Go-Live Date and keep it current.

## 7. INSTALLATION AND FIELD SERVICE

**7.1 Installation Timeframes.** Provider shall complete installation in Vehicles added under Section 2.5 of the Agreement within the timeframe in SL-9. For new Depots, Provider shall complete installation in accordance with the approved deployment plan under Section 2.3 of the Agreement.

**7.2 Field Technicians.** Provider shall maintain enough qualified field technicians in each region where Client operates to meet SL-8 and SL-9. Field technicians shall carry spare Equipment sufficient to complete most repairs in a single visit.

**7.3 Installation Quality.** Provider shall repair any installation defect identified within ninety (90) days after the Go-Live Date for the affected Vehicle within the timeframe in SL-8, at no charge, whether or not the defect has caused a service level failure.

**7.4 Out-of-Hours Work.** Provider shall perform repairs, replacements and installations outside Route Hours unless Client agrees otherwise. Where a Vehicle cannot be repaired outside Route Hours without taking it out of service, Provider shall coordinate with Client's Depot manager to minimize disruption to routes.

## 8. BUSINESS CONTINUITY AND DISASTER RECOVERY

**8.1 Recovery Objectives.** For the purposes of Section 17.8 of the Agreement, Provider's business continuity and disaster recovery plan shall provide for:

(a) a recovery time objective of not more than four (4) hours for real-time Vehicle location, dispatcher console and emergency communication functions, and not more than twenty-four (24) hours for all other Platform functions; and

(b) a recovery point objective of not more than fifteen (15) minutes for Vehicle Data and Student Data, and not more than twenty-four (24) hours for all other Client Data.

**8.2 Redundancy.** Provider shall host the Platform in at least two geographically separate data centers in the United States, and at least two geographically separate data centers in Canada, consistent with Section 9.6 of the Agreement. Each data center shall be capable of supporting full production operation for Client.

**8.3 Equipment Buffering.** The Equipment shall store not less than seventy-two (72) hours of Vehicle Data locally in the event of a loss of connectivity and shall upload buffered data automatically when connectivity is restored.

**8.4 Testing.** Provider shall test its business continuity and disaster recovery plan at least annually, outside Route Hours and outside the first and last thirty (30) days of each school year, and shall give Client a summary of the results under Section 17.8 of the Agreement.

## 9. CHRONIC FAILURE AND TERMINATION

**9.1 Chronic Failure.** A "**Chronic Failure**" occurs if:

(a) Provider fails to meet the same Critical Service Level in any three (3) Measurement Periods within any six (6) consecutive Measurement Periods;

(b) Provider fails to meet SL-1 at the same Depot in any two (2) consecutive Measurement Periods, with Fleet Uptime below 95.0% in at least one of them;

(c) Platform Availability during Route Hours falls below 98.0% in any Measurement Period; or

(d) the Service Credits for any three (3) Measurement Periods within any twelve (12) consecutive Measurement Periods reach the cap in Section 4.3.

**9.2 Termination for Chronic Failure.** On the occurrence of a Chronic Failure, Client may terminate the Agreement by written notice to Provider given within ninety (90) days after Client receives the Monthly Performance Report for the Measurement Period in which the Chronic Failure occurred. Where a Chronic Failure under Section 9.1(b) relates to a single Depot, Client may instead terminate the Agreement in respect of that Depot only. Section 5.4 applies to any termination under this Section 9.2 as if it were a termination under Section 5.3.

**9.3 Step-In and Third-Party Procurement.** Following a Chronic Failure, and without limiting Section 9.2, Client may procure the affected Covered Services for the affected Depot from a third party under Section 3.2 of the Agreement, as if Provider had failed to supply them for more than thirty (30) consecutive days.

**9.4 Other Remedies.** Client's rights under this Section 9 are in addition to its rights under Sections 12.3 to 12.7 of the Agreement.

## 10. GOVERNANCE AND CHANGES

**10.1 Service Reviews.** At each quarterly service review under Section 6.5 of the Agreement, the Parties shall review the Monthly Performance Reports for the preceding quarter, open Incidents, root cause analyses, remediation plans, installation progress and any proposed changes to this Schedule.

**10.2 Continuous Improvement.** At the first quarterly service review after each anniversary of the Effective Date, the Parties shall review in good faith whether any service level target should be increased to reflect improvements in Provider's performance or in industry practice. No service level target may be reduced.

**10.3 Amendments.** This Schedule may be amended only in accordance with Section 17.13 of the Agreement.

**10.4 Contacts.** Each Party shall designate in writing a service level manager responsible for the day-to-day administration of this Schedule. Provider's service level manager may be its account manager under Section 2.9 of the Agreement.

## ANNEX 1: PILOT DEPOTS

| Depot | Address | Approximate Vehicles |
|---|---|---|
| Albany Central Depot | 1180 Central Avenue, Albany, New York 12205 | 64 |
| Colonie Depot | 22 Railroad Avenue, Colonie, New York 12205 | 41 |
| Schenectady Depot | 315 Maxon Road Extension, Schenectady, New York 12308 | 38 |

Vehicle counts are approximate and are subject to change under Section 2.5 of the Agreement.

## ANNEX 2: MONTHLY PERFORMANCE REPORT CONTENTS

Each Monthly Performance Report shall include:

1. performance against each service level in Section 2.2 for the Measurement Period, by Depot where applicable, with the trend for the preceding six (6) Measurement Periods;
2. Fleet Uptime by Depot, with the number of Scheduled Vehicle Minutes, Non-Reporting Vehicle Minutes and any exclusions applied under Section 3.2, with supporting detail;
3. Platform Availability, with a log of each period of unavailability or material degradation and of all Scheduled Maintenance;
4. Data Latency statistics;
5. a log of all Incidents by Severity Level, with report, response and resolution times;
6. Equipment repairs and replacements by Depot, with causes of failure;
7. installation progress against the deployment plan and SL-9;
8. the Service Credits payable, with calculations;
9. the status of any root cause analyses and remediation plans;
10. any Chronic Failure or circumstances likely to lead to a Chronic Failure in the following Measurement Period; and
11. planned Platform updates and Scheduled Maintenance for the following Measurement Period.

*[End of Service Level Schedule]*