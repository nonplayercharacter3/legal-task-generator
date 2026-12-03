# SERVICE LEVEL SCHEDULE

**to the Ticket Distribution Agreement dated 1 March 2025**

This SERVICE LEVEL SCHEDULE (this "**Schedule**" or the "**Service Level Schedule**") is entered into as of 1 March 2025

**BETWEEN:**

**(1) MANUND LIVE PRESENTS LLC**, a New York limited liability company having its principal office at 410 West 33rd Street, Suite 1200, New York, New York 10001 ("**Manund**"); and

**(2) GLAIMEIV TICKETING SYSTEMS, INC.**, a Delaware corporation having its principal office at 2200 Harborview Parkway, Suite 500, Jersey City, New Jersey 07302 ("**Glaimeiv**").

This Schedule is the Service Level Schedule referred to in the Ticket Distribution Agreement between Manund and Glaimeiv dated 1 March 2025 (the "**Distribution Agreement**"). It forms part of the Distribution Agreement under Section 1.3 of the Distribution Agreement.

---

## 1. DEFINITIONS AND INTERPRETATION

**1.1 Incorporated Definitions.** Capitalized terms used but not defined in this Schedule have the meanings given in the Distribution Agreement.

**1.2 Definitions.** In this Schedule, the following terms have the following meanings:

"**Availability**" means, for any measurement period, the percentage of minutes in that period during which the relevant component of the Glaimeiv Platform is Available. It is calculated as: ((Total Minutes − Excluded Minutes − Unavailable Minutes) ÷ (Total Minutes − Excluded Minutes)) × 100.

"**Available**" means that the relevant component of the Glaimeiv Platform is operational and responsive. For the consumer purchase path, this means a Ticket Purchaser can search for an Event, select Tickets, complete checkout and receive an order confirmation, in each case without error and within the response times set out in Section 3.

"**Call Center Hours**" means 9:00 a.m. to 9:00 p.m. New York time, seven days a week, excluding Thanksgiving Day and Christmas Day. On each Onsale Day the hours extend to 7:00 a.m. to 11:00 p.m. New York time.

"**Critical Period**" means (a) each Onsale Window and (b) the period beginning four hours before doors-open for an Event and ending at the close of the headline performance.

"**Excluded Minutes**" means minutes of unavailability or degraded performance that result from an Exclusion under Section 10.

"**Incident**" means any event that causes, or may cause, an interruption to or a reduction in the quality of the Services.

"**Measurement Month**" means each calendar month during the Term. If the Term begins or ends part way through a calendar month, the partial month counts as a Measurement Month.

"**Monitoring Tools**" means the synthetic transaction monitoring, application performance monitoring and logging tools described in Section 2.3.

"**Monthly Service Fees**" means the Service Fees earned by Glaimeiv in respect of all Events during the relevant Measurement Month.

"**Monthly Service Report**" has the meaning given in Section 8.1.

"**Onsale**" means the first public sale of Tickets for an Event, and each presale for that Event conducted under Section 2.3 of the Distribution Agreement.

"**Onsale Day**" means each day on which an Onsale begins.

"**Onsale Window**" means the period beginning 30 minutes before the scheduled start of an Onsale and ending four hours after that start. Where Manund has given notice of an Onsale as a High-Demand Onsale under Section 6.1, the period ends twelve hours after that start.

"**Planned Maintenance**" means maintenance of the Glaimeiv Platform that is carried out in accordance with Section 2.4.

"**Platform Commitment Period** means 60 months**, being the planning horizon over which Glaimeiv commits the platform capacity, infrastructure, technology roadmap and support resources described in Section 7. The first Platform Commitment Period begins on the Effective Date.

"**Root Cause Analysis**" means a written report that identifies the cause of an Incident, the timeline of detection, escalation and restoration, the impact on Events and Ticket Purchasers, and the corrective and preventive actions that Glaimeiv will take, with target completion dates.

"**Service Credits**" means the credits calculated under Section 4.2 for a Service Failure.

"**Service Failure**" means any failure by Glaimeiv to meet a Service Level in any measurement period.

"**Service Level**" means each performance standard set out in Section 3.

"**Severity Level**" means the classification of an Incident under Section 5.1.

"**Total Minutes**" means the total number of minutes in the relevant measurement period.

"**Unavailable Minutes**" means each minute in which the relevant component of the Glaimeiv Platform is not Available, as measured by the Monitoring Tools.

**1.3 Interpretation.** Section 1.2 of the Distribution Agreement applies to this Schedule. A reference to a Section in this Schedule is to a section of this Schedule unless it refers expressly to the Distribution Agreement.

---

## 2. SCOPE AND MEASUREMENT

**2.1 Scope.** This Schedule sets out the service levels that Glaimeiv shall meet in providing the Services under Section 4.3 of the Distribution Agreement. It also sets out the method for calculating, claiming and applying Service Credits, and the incident management, onsale readiness, platform commitment and reporting obligations that support those service levels.

**2.2 Application to Events.** The Service Levels apply to all Events and to all sales channels on the Glaimeiv Platform. These are the online and mobile channels, the call center, point-of-sale software and the Access Control Equipment that Glaimeiv supplies under Section 4.4 of the Distribution Agreement.

**2.3 Measurement.** Glaimeiv shall measure performance against each Service Level using industry-standard Monitoring Tools. As a minimum, those tools shall:

(a) execute synthetic purchase transactions against the consumer purchase path from at least three geographically separate locations in the United States at intervals of no more than one minute, and at intervals of no more than 15 seconds during each Onsale Window;

(b) record server-side response times for each step of the purchase path;

(c) log the operational status of the Access Control Equipment validation service during each Critical Period; and

(d) retain the underlying measurement data for at least 24 months.

A component is treated as not Available for a minute if two or more monitoring locations record a failure in that minute.

**2.4 Planned Maintenance.** Glaimeiv may carry out Planned Maintenance only between 2:00 a.m. and 6:00 a.m. New York time on a Tuesday or Wednesday. Glaimeiv shall give Manund at least five (5) Business Days' written notice of the maintenance and shall not exceed six hours of Planned Maintenance in any Measurement Month. No Planned Maintenance may be carried out during a Critical Period, or during the 72 hours before and after a scheduled Onsale, unless Manund agrees in writing.

**2.5 Emergency Maintenance.** Glaimeiv may carry out emergency maintenance outside the windows in Section 2.4 where reasonably necessary to address a Security Incident or an imminent threat to the integrity of the Glaimeiv Platform. Glaimeiv shall give Manund as much notice as is reasonably practicable. Emergency maintenance is not an Exclusion, and any resulting unavailability counts as Unavailable Minutes.

**2.6 Manund Access to Data.** On request, Glaimeiv shall give Manund read-only access to a dashboard showing real-time and historical Availability and response-time data for the Glaimeiv Platform, together with the underlying data for any Measurement Month in which a Service Failure occurred.

---

## 3. SERVICE LEVELS

**3.1 Service Level Table.** Glaimeiv shall meet or exceed the following Service Levels:

| No. | Service Level | Measurement Period | Target |
|---|---|---|---|
| SL1 | Availability of the consumer purchase path (online and mobile) | Measurement Month | 99.9% |
| SL2 | Availability of the consumer purchase path during each Onsale Window | Each Onsale Window | 99.95% |
| SL3 | Median checkout response time (from submission of payment to order confirmation) | Measurement Month | 3 seconds or less |
| SL4 | Checkout response time during each Onsale Window, at the 95th percentile | Each Onsale Window | 6 seconds or less |
| SL5 | Availability of the Access Control Equipment validation service during each Critical Period that relates to doors-open | Each Event | 99.99% |
| SL6 | Promoter dashboard and reporting availability | Measurement Month | 99.5% |
| SL7 | Delivery of Settlement Statements within the times required by Section 7.2 of the Distribution Agreement | Measurement Month | 100% |
| SL8 | Call center calls answered within 120 seconds during Call Center Hours | Measurement Month | 85% |
| SL9 | Call center call abandonment rate during Call Center Hours | Measurement Month | 5% or less |
| SL10 | Ticket Purchaser email enquiries answered within 24 hours | Measurement Month | 95% |
| SL11 | Incident response and restoration times under Section 5.2 | Each Incident | 100% |

**3.2 Queue Performance.** During each Onsale Window, any virtual queue or waiting room in use shall admit Ticket Purchasers to the purchase path in order of arrival, subject to any presale access controls that Manund has approved. Any period during which the queue admits no Ticket Purchasers to the purchase path for more than three consecutive minutes, other than because the relevant Tickets have sold out, counts as Unavailable Minutes for SL2.

**3.3 Inventory Integrity.** Glaimeiv shall ensure that no seat is sold more than once and that the inventory displayed to Ticket Purchasers reflects the seating manifest approved by Manund under Section 5.1 of the Distribution Agreement. Each instance of duplicate seat sales affecting more than 25 Tickets for an Event is a Service Failure under SL1 for the relevant Measurement Month.

**3.4 Continuous Improvement.** At each annual review under Section 8.3, the Parties shall review the Service Levels in good faith, having regard to improvements in the Glaimeiv Platform and good industry practice. Any change to the Service Levels takes effect only by amendment under Section 11.1.

---

## 4. SERVICE CREDITS

**4.1 Accrual.** If a Service Failure occurs, Manund is entitled to Service Credits calculated under Section 4.2, subject to the claims procedure in Section 4.3.

**4.2 Calculation.** Service Credits are calculated as a percentage of the Monthly Service Fees for the Measurement Month in which the Service Failure occurred, as follows:

| Service Level | Performance | Service Credit |
|---|---|---|
| SL1 | Below 99.9% but at or above 99.5% | 5% |
| SL1 | Below 99.5% but at or above 99.0% | 10% |
| SL1 | Below 99.0% | 20% |
| SL2 | Below 99.95% in any Onsale Window | 10% for each affected Onsale Window, plus 2% for each full 15 minutes of Unavailable Minutes in that Onsale Window |
| SL3 and SL4 | Target missed | 3% for each Service Level missed |
| SL5 | Target missed at any Event | 5% for each affected Event |
| SL6 | Target missed | 2% |
| SL7 | Target missed | 2% for each late Settlement Statement, up to 10% |
| SL8, SL9 and SL10 | Target missed | 2% for each Service Level missed |
| SL11 | Target missed for a Severity 1 Incident | 5% for each Incident |

**4.3 Claims.** To receive Service Credits, Manund shall submit a written claim to Glaimeiv within 30 days after the end of the calendar month in which the Service Failure occurred. The claim shall identify the Service Level concerned, the approximate date and time of the Service Failure and, where known, the Events affected. Manund may rely on the Monthly Service Report and the data made available under Section 2.6 in preparing its claim, but is not required to provide measurement data that Glaimeiv holds. Any claim for Service Credits not submitted within that period shall be deemed waived.

**4.4 Verification.** Within ten (10) Business Days after receiving a claim, Glaimeiv shall confirm the Service Credits due, or give Manund a written explanation, with supporting measurement data, of any part of the claim that it disputes. Any dispute about a claim shall be resolved under Section 17.2 of the Distribution Agreement.

**4.5 Application.** Glaimeiv shall apply confirmed Service Credits by adding the amount to the next remittance of Net Ticket Proceeds due to Manund under Section 7.4 of the Distribution Agreement, and shall show the credit as a separate line item in the relevant Settlement Statement. If no further remittance is due, Glaimeiv shall pay the Service Credits to Manund by wire transfer within 30 days after confirming them.

**4.6 Monthly Maximum.** The total Service Credits payable for any Measurement Month shall not exceed 35% of the Monthly Service Fees for that Measurement Month.

**4.7 Multiple Failures.** If a single Incident causes more than one Service Failure, Manund is entitled to the Service Credits for each Service Level missed, subject to Section 4.6.

**4.8 Relationship with the Distribution Agreement.** Service Credits are a price adjustment as described in Section 4.3 of the Distribution Agreement. Section 11.4 of the Distribution Agreement applies to Service Credits.

---

## 5. INCIDENT MANAGEMENT

**5.1 Severity Levels.** Glaimeiv shall classify each Incident as follows:

(a) **Severity 1:** the consumer purchase path, the Access Control Equipment validation service or the call center is unavailable or materially impaired during a Critical Period, or a Security Incident is suspected.

(b) **Severity 2:** the consumer purchase path is unavailable or materially impaired outside a Critical Period, or a material function of the Glaimeiv Platform (including presale access codes, accessible seating sales or reporting) is impaired during a Critical Period.

(c) **Severity 3:** a non-critical function is impaired and a reasonable workaround is available.

(d) **Severity 4:** a minor defect, cosmetic issue or request for information.

Manund may ask Glaimeiv to reclassify an Incident, and Glaimeiv shall not unreasonably refuse.

**5.2 Response and Restoration Times.** Glaimeiv shall meet the following times, measured from the earlier of its detection of the Incident and Manund's report of it:

| Severity Level | Acknowledgement | Engineer Engaged | Status Updates | Target Restoration |
|---|---|---|---|---|
| Severity 1 | 5 minutes | 15 minutes | Every 15 minutes | 1 hour |
| Severity 2 | 15 minutes | 1 hour | Every hour | 4 hours |
| Severity 3 | 4 hours | 1 Business Day | Daily | 5 Business Days |
| Severity 4 | 1 Business Day | As scheduled | Weekly | Next scheduled release |

**5.3 Escalation.** Glaimeiv shall maintain a 24-hour, seven-day incident hotline and escalation path for Manund. For each Severity 1 Incident, Glaimeiv shall promptly engage the client services manager and technical contact named under Section 4.7 of the Distribution Agreement and a vice president or more senior officer of Glaimeiv's technology function, and shall open a conference bridge that Manund's representatives may join.

**5.4 Root Cause Analysis.** Within five (5) Business Days after restoring service following any Severity 1 or Severity 2 Incident, Glaimeiv shall deliver a Root Cause Analysis to Manund. Glaimeiv shall implement the corrective and preventive actions identified in the Root Cause Analysis by the target dates set out in it, and shall report on progress in each Monthly Service Report until they are complete.

**5.5 Customer Communications.** During any Severity 1 Incident affecting an Onsale or an Event, Glaimeiv shall work with Manund on messaging to Ticket Purchasers. Glaimeiv shall not publish any public statement that names Manund, an Event or a performer without Manund's prior approval, which may be given by email.

---

## 6. ONSALE READINESS

**6.1 High-Demand Onsales.** Manund may designate any Onsale as a high-demand Onsale (a "**High-Demand Onsale**") by written notice to Glaimeiv at least ten (10) Business Days before the Onsale. The notice shall include Manund's reasonable estimate of expected peak traffic or queue volume, if available.

**6.2 Load Testing.** For each High-Demand Onsale, Glaimeiv shall:

(a) carry out load testing at no less than 150% of the expected peak traffic, or of the highest peak traffic recorded on the Glaimeiv Platform in the previous 12 months, whichever is greater;

(b) share a summary of the test results with Manund at least three (3) Business Days before the Onsale; and

(c) correct any material deficiency identified in testing before the Onsale, or notify Manund promptly if it cannot do so.

**6.3 Readiness Review.** At least two (2) Business Days before each High-Demand Onsale, the Parties' account representatives shall hold a readiness review to confirm the Event listing, presale configuration, queue settings, Ticket limits, bot mitigation settings and staffing.

**6.4 Onsale Staffing.** During each Onsale Window for a High-Demand Onsale, Glaimeiv shall have engineering, operations and fraud-screening personnel monitoring the Onsale in real time, and the technical contact named under Section 4.7 of the Distribution Agreement shall be available to Manund.

**6.5 Change Freeze.** The change restrictions in Section 4.5 of the Distribution Agreement apply to every Onsale. During those periods, Glaimeiv shall also refrain from making configuration changes to its hosting environment, content delivery network or payment routing unless the change is needed to resolve an Incident.

---

## 7. PLATFORM COMMITMENT

**7.1 Capacity.** Throughout each Platform Commitment Period, Glaimeiv shall maintain hosting capacity, content delivery network capacity and payment processing throughput for the Glaimeiv Platform that is sufficient to meet the Service Levels for all Events. This includes capacity for concurrent High-Demand Onsales across all Events.

**7.2 Infrastructure Redundancy.** Glaimeiv shall host the Glaimeiv Platform in at least two geographically separate data centers or cloud availability regions in the United States. Each shall be capable of supporting the full production load, with automated failover designed to restore the consumer purchase path within 15 minutes after a regional failure.

**7.3 Technology Roadmap.** Within 60 days after the start of each Platform Commitment Period, and then once each year, Glaimeiv shall give Manund a written summary of its planned enhancements to the Glaimeiv Platform for the remainder of that Platform Commitment Period. The summary shall address mobile ticketing, anti-fraud and bot mitigation, accessibility and access control. The summary is for planning purposes, and Glaimeiv may revise it subject to Section 4.5 of the Distribution Agreement.

**7.4 Access Control Equipment Refresh.** Glaimeiv shall keep the Access Control Equipment supplied under Section 4.4 of the Distribution Agreement in good working order. It shall replace any unit that fails or becomes unsupported by its manufacturer. Glaimeiv shall also refresh all handheld scanners at least once in each Platform Commitment Period, at no additional charge to Manund.

**7.5 Supported Devices and Browsers.** Glaimeiv shall support purchases on the Glaimeiv Platform using the current and immediately preceding major versions of the principal desktop and mobile browsers and mobile operating systems. Glaimeiv shall give Manund at least 90 days' written notice before ending support for any browser or operating system version used by more than 2% of Ticket Purchasers in the preceding Measurement Month.

**7.6 Accessibility.** Glaimeiv shall maintain conformance of the consumer purchase path with the Web Content Accessibility Guidelines version 2.1, Level AA, or any successor standard that becomes generally adopted in the ticketing industry. Glaimeiv shall remediate any material non-conformance within 30 days after becoming aware of it.

---

## 8. REPORTING AND REVIEWS

**8.1 Monthly Service Report.** Within ten (10) Business Days after the end of each Measurement Month, Glaimeiv shall give Manund a report (the "**Monthly Service Report**") setting out:

(a) Glaimeiv's performance against each Service Level for that Measurement Month and for each Onsale Window and Critical Period in it;

(b) a list of all Severity 1 and Severity 2 Incidents, with their duration and impact;

(c) the status of corrective and preventive actions under Section 5.4;

(d) the Planned Maintenance and emergency maintenance carried out;

(e) call center volumes, answer times, abandonment rates and principal contact reasons for Events; and

(f) the Service Credits confirmed and applied in that Measurement Month.

**8.2 Quarterly Reviews.** The Monthly Service Reports for each calendar quarter shall be reviewed at the quarterly meeting held under Section 4.7 of the Distribution Agreement. Glaimeiv shall prepare a performance summary and trend analysis for that meeting.

**8.3 Annual Review.** Once in each year of the Term, the Parties shall hold an annual review of the operation of this Schedule. The review shall cover the Service Levels, the Severity Levels, reporting formats and the technology roadmap delivered under Section 7.3.

**8.4 Accuracy of Reports.** Glaimeiv shall ensure that each Monthly Service Report is accurate and complete in all material respects and is prepared from the data generated by the Monitoring Tools. Manund may verify any Monthly Service Report as part of an audit under Section 7.7 of the Distribution Agreement.

---

## 9. PERSISTENT SERVICE FAILURE

**9.1 Remediation Plan.** If Glaimeiv fails to meet the same Service Level in any two Measurement Months within a period of six consecutive Measurement Months, Glaimeiv shall, within 15 Business Days after Manund's request, deliver a written remediation plan. The plan shall set out the steps that Glaimeiv will take to restore performance and the timetable for those steps. Glaimeiv shall carry out the plan at its own cost.

**9.2 Material Breach.** Each of the following is a material breach of the Distribution Agreement for the purposes of Section 15.2 of the Distribution Agreement:

(a) failure to meet SL1 in any three Measurement Months within a period of six consecutive Measurement Months;

(b) failure to meet SL2 in three or more Onsale Windows within a period of 12 consecutive Measurement Months; or

(c) Availability of the consumer purchase path below 97% in any single Measurement Month.

---

## 10. EXCLUSIONS

**10.1 Exclusions.** A Service Failure does not arise, and minutes are treated as Excluded Minutes, to the extent that the failure is caused by any of the following (each an "**Exclusion**"):

(a) Planned Maintenance carried out in accordance with Section 2.4;

(b) a force majeure event under Section 17.8 of the Distribution Agreement;

(c) Manund's failure to provide accurate and complete Event Information within the times set out in Section 5.1 of the Distribution Agreement, or any change to Event Information that Manund requests during an Onsale Window;

(d) failure of equipment, networks or systems that Manund or a venue operator supplies or controls, other than the Access Control Equipment and any systems that Glaimeiv supplies, hosts or manages; or

(e) suspension of the Services at Manund's written request.

**10.2 Burden.** Glaimeiv bears the burden of showing that an Exclusion applies. Glaimeiv shall identify any Exclusion on which it relies in the relevant Monthly Service Report, with reasonable supporting detail.

**10.3 Mitigation.** Where an Exclusion applies, Glaimeiv shall still use commercially reasonable efforts to keep the Services running and to restore normal performance as soon as practicable.

---

## 11. GENERAL

**11.1 Amendment.** This Schedule may be amended only by a written instrument that refers to this Schedule and is signed by authorized representatives of both Parties.

**11.2 Notices.** Notices under this Schedule shall be given in accordance with Section 17.3 of the Distribution Agreement. Notices of Planned Maintenance, readiness information and Monthly Service Reports may also be sent by email to the account representatives designated under Section 4.7 of the Distribution Agreement.

**11.3 Term.** This Schedule takes effect on the Effective Date and continues for as long as the Distribution Agreement remains in force, and afterward for any period during which Glaimeiv continues to provide Services under Section 3.3 or Section 15.6 of the Distribution Agreement.

**11.4 Governing Law and Disputes.** Sections 17.1 and 17.2 of the Distribution Agreement apply to this Schedule.

**11.5 Counterparts.** This Schedule may be executed in counterparts and by electronic signature in accordance with Section 17.14 of the Distribution Agreement.

---

IN WITNESS WHEREOF, the Parties have caused this Schedule to be executed by their duly authorized representatives as of 1 March 2025.

**MANUND LIVE PRESENTS LLC**

By: ______________________________
Name: Corinna Vashteld
Title: Chief Executive Officer
Date: 1 March 2025

**GLAIMEIV TICKETING SYSTEMS, INC.**

By: ______________________________
Name: Teodor Ralsbecke
Title: President and Chief Operating Officer
Date: 1 March 2025