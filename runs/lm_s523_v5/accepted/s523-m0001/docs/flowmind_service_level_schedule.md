# SCHEDULE 1: SERVICE LEVEL SCHEDULE

**to the Software License Agreement dated as of March 2, 2026 between Mabind Controls, Inc. ("Licensor") and Trasur Thermal Operations, LLC ("Licensee")**

This Service Level Schedule (this "**Schedule**") is Schedule 1 to the Software License Agreement between Licensor and Licensee dated as of March 2, 2026 (the "**Agreement**"). It sets out:

- the service levels for the Software and the Support Services;
- the service credits that apply if Licensor fails to meet those service levels; and
- the termination threshold referred to in Section 13.3 of the Agreement.

## 1. DEFINITIONS AND INTERPRETATION

1.1 **Agreement Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Agreement. The interpretation rules in Section 1.2 of the Agreement apply to this Schedule.

1.2 **Covered Facility.** "**Covered Facility**" means each data center, cooling plant or other facility, wherever located, that is owned, leased or operated by Licensee or any of its Affiliates and at which the Software, or any component of it, is installed, accessed or used.

1.3 **Other Definitions.** In this Schedule:

"**Availability**" means, for any Measurement Period, the percentage calculated under Section 3.3.

"**Critical Control Functions**" means the following functions of the FlowMind CDU Control module and the FlowMind Telemetry Gateway module:

- supervisory control of CDU pumps, valves and heat exchangers;
- the issuing and holding of secondary-loop temperature, pressure and flow setpoints;
- the execution of safety interlocks and failover logic; and
- the acquisition and local alarming of Telemetry needed for those functions.

"**Downtime**" means any period during which a Service Component is not available or not operating materially in accordance with the Documentation. Section 3.4 sets out the periods that are excluded from Downtime.

"**Emergency Maintenance**" means maintenance that Licensor must perform on the Hosted Platform at short notice to address an actual or imminent Severity 1 Incident or a critical security vulnerability.

"**Hosted Platform**" means the hosted components of the Software, including the FlowMind Analytics Portal and the hosted analytics environment to which the FlowMind Telemetry Gateway forwards Telemetry.

"**Incident**" means any Error, Downtime, degradation of performance, or other failure of the Software or the Support Services reported by Licensee or detected by Licensor.

"**Measurement Period**" means each calendar month during the Term. The first Measurement Period begins on the date on which commissioning of the Software at the first data hall at the Ashburn Campus is completed under Exhibit B to the Agreement and ends on the last day of that calendar month.

"**Monthly Fee**" means one-twelfth (1/12) of the Annual License Fee in effect during the relevant Measurement Period.

"**On-Premises Components**" means the components of the Software installed at a Covered Facility, including the FlowMind CDU Control module, the on-premises elements of the FlowMind Thermal Optimizer module, and the FlowMind Telemetry Gateway.

"**Resolution**" means one of the following:

- the permanent correction of an Incident; or
- the delivery of a Workaround that restores the affected functionality to material conformity with the Documentation, followed by a permanent correction within the period stated in Section 5.4.

"**Resolved**" has a corresponding meaning.

"**Response**" means acknowledgment of an Incident by a qualified Licensor support engineer, by telephone or through the FlowMind support portal, together with the start of active diagnosis.

"**Scheduled Maintenance**" means maintenance of the Hosted Platform that Licensor performs in accordance with Section 4.

"**Service Component**" means each of the Hosted Platform and the On-Premises Components.

"**Service Credit**" means a credit against the Fees calculated under Section 8.

"**Service Level**" means each service level set out in Sections 3 and 5.

"**Severity Level**" means the severity classification of an Incident under Section 5.1.

"**Workaround**" means a temporary procedure or fix that is reasonably acceptable to Licensee and that restores the affected functionality without creating a new Incident of equal or higher Severity Level.

## 2. SCOPE AND GENERAL OBLIGATIONS

2.1 **Application.** The Service Levels apply to the Software and the Support Services as provided to each Covered Facility from the start of the first Measurement Period until the end of the Term. During any Transition Period under Section 14.2 of the Agreement, they continue to apply.

2.2 **Implementation Period.** Before the first Measurement Period begins, Licensor shall provide Support Services for the Software deployed in accordance with Exhibit B to the Agreement, including support during factory and site acceptance testing, using the Response Times in Section 5.2. Service Credits do not accrue for that period.

2.3 **Monitoring.** Licensor shall continuously monitor the Hosted Platform and the health of the FlowMind Telemetry Gateway at each Covered Facility. It shall do so from its network operations center using automated tools that detect loss of connectivity, loss of Telemetry, processing delays and failures of Critical Control Functions that are reported to the Hosted Platform. If its monitoring detects an Incident, Licensor shall open an Incident ticket and notify Licensee's designated technical contact within fifteen (15) minutes after detection, without waiting for a report from Licensee.

2.4 **Local Autonomy.** Licensor shall maintain the On-Premises Components so that the Critical Control Functions continue to operate at each Covered Facility without connectivity to the Hosted Platform. Any outage of the Hosted Platform, of the public internet or of Licensee's wide-area network shall not cause any Critical Control Function to stop, revert to an unsafe state or release control of cooling equipment.

2.5 **Licensee Contacts.** Licensee shall designate up to ten (10) authorized support contacts. It may change those designations by notice through the FlowMind support portal. Licensor shall accept Incident reports from any authorized support contact and from Licensee's on-site operations lead at any Covered Facility.

## 3. AVAILABILITY SERVICE LEVELS

3.1 **Availability Targets.** Licensor shall ensure that each Service Component achieves at least the following Availability in each Measurement Period:

| Service Component | Availability Target |
|---|---|
| Critical Control Functions of the On-Premises Components | 99.99% |
| On-Premises Components (other functions) | 99.9% |
| Hosted Platform | 99.9% |

3.2 **Measurement.** Licensor shall measure Availability using its automated monitoring tools at intervals of not more than one (1) minute. A Service Component is treated as unavailable for any interval in which a monitoring check fails. Licensee may provide evidence of Downtime from its own building management system logs, alarm histories or monitoring records. Where Licensee's evidence shows Downtime that Licensor's tools did not record, the parties shall consider that evidence in good faith. If the records conflict, the parties shall treat as Downtime any period that either party's records reasonably establish as Downtime.

3.3 **Calculation.** Availability for each Service Component in a Measurement Period is calculated as follows:

> Availability (%) = ((Total Minutes − Excluded Minutes − Downtime Minutes) ÷ (Total Minutes − Excluded Minutes)) × 100

In this formula:

- "Total Minutes" means the total number of minutes in the Measurement Period;
- "Excluded Minutes" means the minutes excluded under Section 3.4; and
- "Downtime Minutes" means the minutes of Downtime of that Service Component.

Where a Service Component is deployed at more than one Covered Facility, Licensor shall calculate Availability separately for each Covered Facility. The Service Credit for each Covered Facility is determined by the Availability at that Covered Facility.

3.4 **Exclusions.** The following periods are not Downtime, to the extent they are not caused or contributed to by Licensor, its subcontractors or its Sub-processors:

(a) Scheduled Maintenance performed in accordance with Section 4;

(b) unavailability caused by Licensee's breach of the Agreement, or by Licensee's failure to perform the responsibilities in Section 3.7 of the Agreement;

(c) unavailability caused by hardware, networks or third-party systems that Licensee is responsible for maintaining under the Documentation or Exhibit B to the Agreement;

(d) unavailability caused by Licensee's deferral of an Update that Licensor had identified in writing as necessary to correct the relevant Incident. This exclusion applies only after the end of a reasonable deployment window agreed under Section 3.5 of the Agreement; and

(e) a force majeure event under Section 16.4 of the Agreement, except to the extent Licensor's business continuity and disaster recovery obligations under Section 10 of this Schedule would have prevented or reduced the unavailability.

Emergency Maintenance is not excluded from Downtime.

## 4. SCHEDULED MAINTENANCE

4.1 **Maintenance Windows.** Licensor may perform Scheduled Maintenance on the Hosted Platform only between 01:00 and 05:00 Eastern Time on Sundays. Scheduled Maintenance shall not exceed eight (8) hours in total in any Measurement Period.

4.2 **Notice.** Licensor shall give Licensee at least seven (7) days' prior written notice of each Scheduled Maintenance. The notice shall describe the work to be performed, its expected duration and its expected effect on the Hosted Platform.

4.3 **On-Premises Components.** Licensor shall not perform maintenance on the On-Premises Components at any Covered Facility except under a change ticket approved by Licensee in accordance with Sections 3.6 and 9.6 of the Agreement. Maintenance windows for the On-Premises Components are set by Licensee's change-management process. Downtime of the On-Premises Components during an approved change window counts as Downtime only to the extent it exceeds the duration stated in the approved change ticket.

4.4 **Freeze Periods.** Licensee may designate up to four (4) change-freeze periods in each Contract Year, each of up to fourteen (14) days, by notice at least thirty (30) days in advance. Licensor shall not perform Scheduled Maintenance during a change-freeze period, except Emergency Maintenance or with Licensee's written consent.

## 5. INCIDENT MANAGEMENT

5.1 **Severity Levels.** Licensee shall reasonably assign the initial Severity Level of each Incident it reports. Licensor shall assign the initial Severity Level of each Incident it detects. Licensor may propose a change in Severity Level, but a change takes effect only if Licensee agrees, which it shall not unreasonably refuse.

| Severity Level | Description |
|---|---|
| Severity 1 (Critical) | Any of the following: loss or failure of any Critical Control Function at a Covered Facility; any Incident that causes or creates an imminent risk of a Thermal Event; loss of Telemetry from an entire data hall; or a Security Incident affecting the On-Premises Components. |
| Severity 2 (High) | Any of the following: material degradation of a Critical Control Function that has a Workaround in place; complete unavailability of the Hosted Platform; failure of the FlowMind Thermal Optimizer that forces manual setpoint management; or loss of alarm forwarding to the Hosted Platform. |
| Severity 3 (Medium) | Any of the following: partial loss of non-critical functionality; degradation of the FlowMind Analytics Portal; or reporting or trending errors, in each case without material operational impact. |
| Severity 4 (Low) | Any of the following: cosmetic defects; Documentation errors; general questions; or requests for enhancements. |

5.2 **Response and Resolution Times.** Licensor shall meet the following Response and Resolution times. They are measured from the earlier of (a) Licensee's report of the Incident through any channel described in Section 3.3(a) of the Agreement and (b) Licensor's detection of the Incident.

| Severity Level | Response Time | Target Resolution Time | Update Frequency |
|---|---|---|---|
| Severity 1 | 15 minutes, 24x7x365 | 4 hours | Every 30 minutes until Resolved |
| Severity 2 | 30 minutes, 24x7x365 | 12 hours | Every 2 hours until Resolved |
| Severity 3 | 4 hours, Business Days | 10 Business Days | Every 2 Business Days |
| Severity 4 | 2 Business Days | Next scheduled maintenance release | On request |

5.3 **Severity 1 Obligations.** For each Severity 1 Incident, Licensor shall:

(a) assign a senior controls engineer to work on the Incident continuously, 24 hours a day, until it is Resolved;

(b) open a dedicated conference bridge within thirty (30) minutes after Response;

(c) where remote Resolution is not possible within two (2) hours after Response, and Licensee so requests, dispatch qualified personnel to the affected Covered Facility. Those personnel shall arrive within the time stated in Section 5.5; and

(d) coordinate with Licensee's on-site operations lead on any manual or fallback control measures needed to maintain cooling.

5.4 **Permanent Correction.** Where Licensor Resolves an Incident by Workaround, it shall deliver a permanent correction within the following periods after the Workaround is delivered:

- for a Severity 1 Incident, thirty (30) days; and
- for a Severity 2 Incident, sixty (60) days.

5.5 **On-Site Attendance.** For Covered Facilities in the Washington, D.C. metropolitan area, Licensor shall ensure that qualified personnel arrive on site within four (4) hours after Licensee's request under Section 5.3(c). For all other Covered Facilities, they shall arrive within twenty-four (24) hours after the request. While on site, Licensor's personnel shall comply with Section 3.6 of the Agreement.

5.6 **Ticketing.** Licensor shall record each Incident in the FlowMind support portal. The record shall show:

- the Severity Level;
- the time of report or detection;
- the time of Response;
- the actions taken;
- the time of Resolution; and
- the Covered Facility affected.

Licensee shall have read access to all Incident records for its Covered Facilities.

## 6. ESCALATION

6.1 **Escalation Path.** If a Severity 1 or Severity 2 Incident is not Resolved within the Target Resolution Time, it escalates automatically as follows:

| Level | Licensor Contact | Escalation Point for Severity 1 | Escalation Point for Severity 2 |
|---|---|---|---|
| 1 | Support Duty Manager | At Response | At Response |
| 2 | Director of Customer Operations | 2 hours after Response | 8 hours after Response |
| 3 | Vice President, Engineering | At Target Resolution Time | At Target Resolution Time |
| 4 | Chief Executive Officer | 12 hours after Target Resolution Time | 48 hours after Target Resolution Time |

6.2 **Contact Details.** Licensor shall give Licensee current names, telephone numbers and email addresses for each escalation level. It shall update them within five (5) Business Days after any change.

6.3 **Licensee Escalation.** Licensee may escalate any Incident to a higher level at any time if it reasonably considers that Licensor is not making adequate progress.

## 7. REPORTING AND SERVICE REVIEWS

7.1 **Monthly Report.** Within ten (10) Business Days after the end of each Measurement Period, Licensor shall deliver to Licensee a written service level report. For each Covered Facility, the report shall state:

(a) the Availability achieved by each Service Component, with supporting monitoring data;

(b) the number of Incidents by Severity Level, and Licensor's performance against each Response and Resolution time;

(c) all Downtime and Excluded Minutes, with the reason for each exclusion claimed;

(d) all Service Credits that have accrued; and

(e) any open Incidents and corrective actions, with target completion dates.

7.2 **Root Cause Analysis.** Within five (5) Business Days after Resolution of each Severity 1 Incident, and within ten (10) Business Days after Resolution of each Severity 2 Incident, Licensor shall deliver a written root cause analysis. The analysis shall cover:

- the timeline of the Incident;
- its root cause;
- its effect on each affected Covered Facility;
- the corrective and preventive actions taken or planned; and
- the dates for completing those actions.

7.3 **Quarterly Reviews.** Senior representatives of the parties shall meet at least once each calendar quarter, in person or by video conference, to review:

- service level performance;
- Incident trends;
- the Update roadmap;
- security matters; and
- any proposed changes to this Schedule.

7.4 **Accuracy.** Licensor shall keep the monitoring data and records underlying each report for at least two (2) years. It shall make them available to Licensee on reasonable request, including as part of an audit under Section 4.9 of the Agreement.

## 8. SERVICE CREDITS

8.1 **Availability Credits.** If a Service Component at a Covered Facility fails to meet its Availability Target in a Measurement Period, Licensor shall issue a Service Credit equal to the following percentage of the Monthly Fee:

**Critical Control Functions**

| Availability Achieved | Service Credit |
|---|---|
| Below 99.99% but at or above 99.95% | 5% |
| Below 99.95% but at or above 99.9% | 10% |
| Below 99.9% | 20% |

**On-Premises Components (other functions) and Hosted Platform** (each measured separately)

| Availability Achieved | Service Credit |
|---|---|
| Below 99.9% but at or above 99.5% | 3% |
| Below 99.5% but at or above 99.0% | 7% |
| Below 99.0% | 12% |

8.2 **Resolution Credits.** In addition to any Availability credit, Licensor shall issue a Service Credit equal to the following percentage of the Monthly Fee for each Incident not Resolved within its Target Resolution Time:

- for a Severity 1 Incident, 5% of the Monthly Fee; and
- for a Severity 2 Incident, 2% of the Monthly Fee.

For each Severity 1 Incident not Resolved within twice its Target Resolution Time, Licensor shall issue a further Service Credit of 5% of the Monthly Fee.

8.3 **Multi-Facility Allocation.** Where the Software is deployed at more than one Covered Facility, the Monthly Fee used to calculate Service Credits for a Covered Facility is that Covered Facility's share of the Monthly Fee. For a Licensed Site, that share is the per-site allocation stated in Exhibit A to the Agreement. For any other Covered Facility, it is the share the parties agree in writing when the Software is first deployed there.

8.4 **Monthly Maximum.** The total Service Credits for any Measurement Period shall not exceed thirty-five percent (35%) of the Monthly Fee.

8.5 **Issuing Credits.** Licensor shall issue each Service Credit without any claim by Licensee. It shall show the Service Credit in the monthly report under Section 7.1 and apply it against the next invoice issued under Section 4.2 of the Agreement. Licensee may notify Licensor of any Service Credit that it believes has accrued but was not reported, within ninety (90) days after receiving the relevant monthly report. Any dispute about such a Service Credit shall be resolved under Section 4.4 of the Agreement.

8.6 **Credits After Term.** If any Service Credit remains unapplied when the Agreement expires or terminates, Licensor shall pay its amount to Licensee within thirty (30) days.

8.7 **Relationship to Other Remedies.** Section 3.4 of the Agreement governs the relationship between Service Credits and Licensee's other rights and remedies. Section 11.4 of the Agreement governs the treatment of Service Credits under the liability cap. The parties agree that Service Credits are a price adjustment reflecting the reduced value of the Software and Support Services. They are not a penalty.

## 9. CHRONIC FAILURE AND TERMINATION THRESHOLD

9.1 **Termination Threshold.** A "**Chronic Failure**" occurs if any of the following happens:

(a) the Critical Control Functions at any Covered Facility fail to meet their Availability Target in two (2) consecutive Measurement Periods, or in any three (3) Measurement Periods within a rolling period of twelve (12) Measurement Periods;

(b) the Hosted Platform fails to meet its Availability Target in three (3) consecutive Measurement Periods, or in any four (4) Measurement Periods within a rolling period of twelve (12) Measurement Periods;

(c) Licensor fails to Resolve three (3) or more Severity 1 Incidents within their Target Resolution Time in any rolling period of six (6) Measurement Periods; or

(d) Service Credits reach the monthly maximum in Section 8.4 in any two (2) Measurement Periods within a rolling period of six (6) Measurement Periods.

9.2 **Termination Right.** On a Chronic Failure, Licensee may terminate the Agreement under Section 13.3 of the Agreement, either in whole or as to the affected Licensed Sites. To do so, Licensee shall give written notice to Licensor within ninety (90) days after it receives the monthly report that shows the Chronic Failure. Termination under this Section 9.2 takes effect on the date stated in the notice. That date shall not be earlier than thirty (30) days after the notice. Sections 13.4 and 14 of the Agreement apply.

9.3 **Remediation Plan.** Within ten (10) Business Days after the end of any Measurement Period in which any Availability Target is missed, Licensor shall deliver a written remediation plan. The plan shall set out the steps Licensor will take to restore compliance and the dates for taking them. Licensee may comment on the plan, and Licensor shall consider those comments in good faith. Licensor's delivery or performance of a remediation plan does not affect Licensee's rights under Section 9.2.

## 10. BUSINESS CONTINUITY AND DISASTER RECOVERY

10.1 **Plan.** Licensor shall maintain a written business continuity and disaster recovery plan for the Hosted Platform and its network operations center. The plan shall be consistent with industry standards for operational-technology software providers. Licensor shall provide a summary of the plan to Licensee on request.

10.2 **Recovery Objectives.** If the Hosted Platform suffers a disaster or major outage, Licensor shall:

(a) restore the Hosted Platform within a recovery time objective of four (4) hours; and

(b) limit loss of Telemetry and other Licensee Data held in the Hosted Platform to a recovery point objective of fifteen (15) minutes.

The FlowMind Telemetry Gateway shall buffer Telemetry locally for at least seventy-two (72) hours. Buffered Telemetry shall be forwarded to the Hosted Platform when connectivity is restored.

10.3 **Redundancy.** Licensor shall host the Hosted Platform in at least two (2) geographically separate data center regions within the United States, consistent with Section 9.7 of the Agreement. The secondary region shall be capable of assuming the full production workload.

10.4 **Testing.** Licensor shall test its business continuity and disaster recovery plan at least once each Contract Year. Within thirty (30) days after each test, Licensor shall provide Licensee with a written summary of the results and any remediation actions.

## 11. SUPPORT SERVICES DETAILS

11.1 **Support Channels.** Licensor shall provide the following channels on a 24x7x365 basis, as described in Section 3.3(a) of the Agreement:

- a dedicated toll-free support telephone line staffed by qualified support engineers;
- a monitored support email address; and
- the FlowMind support portal.

Severity 1 and Severity 2 Incidents may be reported by any of these channels. Licensor shall treat a telephone report as received when the call is answered or a voicemail is left.

11.2 **Language and Personnel.** All Support Services shall be provided in English. They shall be provided by personnel trained on the version of the Software deployed at the relevant Covered Facility and on the integrated equipment identified in Exhibit B to the Agreement.

11.3 **Supported Versions.** Licensor shall support the then-current major version of the Software and the immediately preceding major version. It shall continue that support for at least eighteen (18) months after the general release of the next major version.

11.4 **Named Technical Account Manager.** Licensor shall assign a named technical account manager to Licensee. The technical account manager shall:

- act as Licensee's primary point of contact for non-urgent matters;
- coordinate the quarterly reviews under Section 7.3; and
- track the resolution of open Incidents and remediation plans.

## 12. CHANGES TO THIS SCHEDULE

12.1 **Amendment.** This Schedule may be amended only in accordance with Section 16.7 of the Agreement.

12.2 **Annual Review.** At the quarterly review held nearest to each anniversary of the Effective Date, the parties shall review the Service Levels in good faith to confirm that they remain appropriate to the operation of the Software. The parties may agree to revise the Service Levels. Neither party is obliged to agree to any revision, and any revision takes effect only by written amendment under Section 12.1.

12.3 **No Reduction by Update.** No Update, change to Licensor's support processes or change to the Documentation shall reduce any Service Level or Licensor's obligations under this Schedule.

---

*Acknowledged as Schedule 1 to the Software License Agreement dated as of March 2, 2026.*

**MABIND CONTROLS, INC.**

By: ______________________________
Name: Delia R. Okonkwo-Hart
Title: Chief Executive Officer

**TRASUR THERMAL OPERATIONS, LLC**

By: ______________________________
Name: Graham T. Vellacourt
Title: President and Chief Operating Officer