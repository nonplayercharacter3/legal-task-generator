**GLORON​D CONTROLS, INC.**
4100 Meridian Park Drive, Suite 300
Wilmington, Delaware 19803

March 1, 2024

**Draigair Thermal Services, LLC**
1850 Cascade Commerce Way
Reston, Virginia 20190
Attention: Chief Legal Officer
Email: contracts@draigairthermal.com

**Re: Side Letter – Commissioning Support for ThermaGrid Orchestrator at the Licensed Sites**

Ladies and Gentlemen:

This letter (this "**Side Letter**") is delivered under the Software License Agreement dated March 1, 2024 (the "**Agreement**") between Glorond Controls, Inc. ("**Glorond**" or "**Licensor**") and Draigair Thermal Services, LLC ("**Draigair**" or "**Licensee**"). During negotiation of the Agreement, Draigair asked Glorond to confirm the commissioning support it will provide while ThermaGrid Orchestrator is brought into service at the Licensed Sites. Draigair noted that the cooling infrastructure at each Licensed Site supports live or soon-to-be-live data center operations, and that its customers and their commissioning agents will expect Glorond's direct participation in functional and integrated systems testing.

This Side Letter records the Parties' agreement on that support. It supplements the Agreement and is a written instrument that expressly refers to the Agreement, signed by authorized representatives of both Parties in accordance with Section 15.9 of the Agreement. Capitalized terms used but not defined in this Side Letter have the meanings given in the Agreement.

## 1. Definitions and Interpretation

**1.1 Definitions.** In this Side Letter:

"**Commissioning Agent**" means any independent commissioning authority, commissioning agent or owner's representative engaged by Licensee or by the owner or operator of a Licensed Site to plan, witness or verify the commissioning of the cooling infrastructure at that Licensed Site.

"**Commissioning Engineer**" means an engineer employed or engaged by Glorond who meets the qualifications described in Section 3.1 and is assigned to provide Commissioning Support Services.

"**Commissioning Plan**" means the written plan for commissioning the cooling infrastructure at a Licensed Site, as prepared by Licensee or the Commissioning Agent and updated from time to time. It includes the commissioning schedule, test scripts, sequences of operation and witness requirements.

"**Commissioning Support Period**" means, for each Licensed Site, the period starting on the date Licensee first asks Glorond in writing for Commissioning Support Services at that Licensed Site and ending on the earlier of:
(a) the date Glorond delivers the Commissioning Report for that Licensed Site under Section 7.2; and
(b) eighteen (18) months after the Effective Date.
The Commissioning Support Period may be extended under Section 10.2.

"**Commissioning Report**" means the site-specific commissioning documentation described in Section 7.1.

"**Commissioning Support Services**" means the services described in Section 2.

"**Engineer-Day**" means one Commissioning Engineer working for up to ten (10) hours on a single calendar day, on site or remotely, in performing Commissioning Support Services.

"**Included Allowance**" has the meaning given in Section 5.1.

"**Readiness Conditions**" has the meaning given in Section 6.2.

**1.2 Interpretation.** Section 1.2 of the Agreement applies to this Side Letter as if set out in full. References in this Side Letter to Sections are to sections of this Side Letter unless they refer expressly to the Agreement.

## 2. Commissioning Support Services

**2.1 General.** During the Commissioning Support Period for each Licensed Site, Glorond shall provide the Commissioning Support Services described in this Section 2. These services support Licensee's commissioning of the cooling infrastructure controlled by the Licensed Software at that Licensed Site. They are in addition to the Support Services under Section 7 of the Agreement and to any implementation services under a Statement of Work. They do not replace either.

**2.2 Pre-Commissioning Review.** At Licensee's request, Glorond shall review the following materials for compatibility with the Licensed Software and the Documentation:
(a) the draft Commissioning Plan;
(b) the sequences of operation;
(c) the controls points list; and
(d) the building management system integration design for the Licensed Site.

Glorond shall deliver written comments within ten (10) Business Days after receiving a complete set of materials. Its comments shall identify any:
(i) control sequences the Licensed Software cannot execute as written;
(ii) points or protocols that are not supported; and
(iii) configuration settings Licensee should adopt to meet the Commissioning Plan.

**2.3 Configuration Verification.** Before functional testing starts at a Licensed Site, Glorond shall verify that the Licensed Software is installed and configured at that site in accordance with the following:
(a) the Documentation;
(b) any applicable Statement of Work; and
(c) the agreed sequences of operation.

This verification covers alarm thresholds, setpoint limits, control loop tuning parameters, failover settings and communication settings with connected cooling equipment. Glorond shall record the verified configuration in a baseline configuration record and give a copy to Licensee.

**2.4 Point-to-Point Verification Support.** Glorond shall support Licensee's point-to-point verification of the signals exchanged between the Licensed Software and connected devices, as Licensee reasonably requests. Connected devices include:
(a) chillers and cooling distribution units;
(b) computer room air handlers;
(c) rear-door heat exchangers;
(d) pumps and valves;
(e) sensors; and
(f) building management system interfaces.

As part of this support, Glorond shall:
(i) confirm correct mapping of points within the Licensed Software;
(ii) diagnose communication failures attributable to the Licensed Software; and
(iii) correct configuration errors within the Licensed Software.

**2.5 Functional Performance Testing.** Glorond shall provide one or more Commissioning Engineers to attend functional performance testing of the cooling control sequences at each Licensed Site, on site or remotely as agreed under Section 8. During testing, Glorond shall:
(a) operate the Licensed Software as the test scripts require;
(b) explain control behavior to Licensee and the Commissioning Agent;
(c) record observations; and
(d) make configuration adjustments within the scope of the Documentation as needed to achieve the specified sequences.

**2.6 Integrated Systems Testing.** Glorond shall provide at least one Commissioning Engineer on site at each Licensed Site for integrated systems testing. This includes load bank testing and failure-scenario testing such as:
(a) simulated utility power loss;
(b) generator transfer;
(c) chiller or pump failure;
(d) loss of communications to a controller; and
(e) failover between redundant server components of the Licensed Software.

The Commissioning Engineer shall monitor the Licensed Software throughout each test, capture the relevant event and trend logs, and give Licensee a preliminary summary of the Licensed Software's performance within two (2) Business Days after testing is completed.

**2.7 Witness Testing.** Where the owner, operator or Commissioning Agent of a Licensed Site requires witnessed testing of the Licensed Software, Glorond shall:
(a) make Commissioning Engineers available for the witness sessions;
(b) answer technical questions about the Licensed Software from witnesses; and
(c) cooperate with any reasonable request to repeat a test.

Repeated tests count against the Included Allowance.

**2.8 Operator Training.** For each Licensed Site, Glorond shall provide up to two (2) sessions of operator training on the Licensed Software, of up to four (4) hours each, for Licensee's Authorized Users. With Licensee's consent, personnel of the site owner or operator may also attend, consistent with Section 2.4 of the Agreement. Training shall be delivered in English, on site or remotely as Licensee elects. It shall cover:
(a) dashboard navigation;
(b) alarm acknowledgement and response;
(c) manual override procedures;
(d) setpoint management within the limits configured for the Licensed Site; and
(e) escalation to Glorond's support center.

Training materials provided by Glorond form part of the Documentation.

**2.9 Exclusions.** Commissioning Support Services do not include:
(a) design, supply, installation, calibration or repair of cooling equipment, sensors, controllers, network infrastructure or other hardware;
(b) performance of the Commissioning Agent's functions;
(c) development of new features or custom modifications to the Licensed Software; or
(d) services at any site other than a Licensed Site.

Any of these services may be provided under a Statement of Work or a change order under Section 4.3 of the Agreement.

## 3. Commissioning Engineers

**3.1 Qualifications.** Each Commissioning Engineer shall:
(a) have completed Glorond's internal certification for the Licensed Software;
(b) have at least three (3) years' experience in the commissioning or controls engineering of mission-critical cooling systems; and
(c) hold any site-specific safety training or credentials that the owner or operator of the Licensed Site requires and has notified to Glorond in advance.

**3.2 Lead Commissioning Engineer.** Within ten (10) Business Days after the date of this Side Letter, Glorond shall designate a lead Commissioning Engineer. The lead Commissioning Engineer shall:
(a) coordinate the Commissioning Support Services across all Licensed Sites;
(b) attend commissioning coordination meetings Licensee reasonably requests; and
(c) act as Licensee's primary contact for Commissioning Support Services.

Glorond may replace the lead Commissioning Engineer in accordance with Section 4.5 of the Agreement.

**3.3 Continuity.** Glorond shall use commercially reasonable efforts to assign the same Commissioning Engineers to a Licensed Site for the whole of that site's functional performance testing and integrated systems testing.

**3.4 Site Rules.** While at a Licensed Site, Commissioning Engineers shall comply with Section 3.3 of the Agreement and with:
(a) the site's safety, security, access, change-management and method-of-procedure requirements; and
(b) all lock-out/tag-out and permit-to-work procedures applicable to the cooling infrastructure.

A Commissioning Engineer shall not change any production Control Output, setpoint or configuration at a Licensed Site carrying live IT load except under an approved method of procedure and with the authorization of Licensee's on-site representative.

**3.5 Background Screening.** Where the owner or operator of a Licensed Site requires background screening of personnel attending that site, Glorond shall ensure that each Commissioning Engineer assigned to that site has completed the screening before attending, at Glorond's cost.

**3.6 Removal.** Licensee may require Glorond to remove a Commissioning Engineer from a Licensed Site, on written notice stating its reasons, if:
(a) that Commissioning Engineer has breached the site rules described in Section 3.4; or
(b) the owner or operator of the Licensed Site has refused that Commissioning Engineer access.

Glorond shall provide a suitably qualified replacement as soon as reasonably practicable and in any event within five (5) Business Days.

## 4. Scheduling

**4.1 Commissioning Schedule.** Licensee shall give Glorond the current Commissioning Plan schedule for each Licensed Site as soon as it is available. Licensee shall also give Glorond prompt written notice of any material change to that schedule.

**4.2 Requests for Attendance.** Licensee shall request on-site attendance by Commissioning Engineers by written notice to the lead Commissioning Engineer, by email, at least fifteen (15) Business Days before the first day of attendance. The notice shall state the Licensed Site, the activities to be supported, the expected duration and the number of Commissioning Engineers required. Glorond shall confirm attendance within three (3) Business Days.

**4.3 Short-Notice Requests.** Glorond shall use commercially reasonable efforts to meet requests made on less than fifteen (15) Business Days' notice. It is not in breach of this Side Letter if it cannot meet a short-notice request despite those efforts.

**4.4 Rescheduling and Cancellation.** Licensee may reschedule or cancel confirmed attendance without charge on at least five (5) Business Days' written notice. If Licensee gives less notice, or if Commissioning Engineers arrive at a Licensed Site and cannot perform the scheduled activities because the Readiness Conditions have not been met, then:
(a) each affected Engineer-Day, up to a maximum of two (2) Engineer-Days per rescheduled or cancelled attendance, counts against the Included Allowance; and
(b) Licensee shall reimburse Glorond's non-refundable travel costs already incurred, in accordance with Section 5.5.

**4.5 Delays Attributable to Glorond.** If Glorond fails to provide confirmed Commissioning Engineers on the confirmed dates, it shall at no additional charge:
(a) provide replacement attendance on the earliest dates Licensee reasonably requests; and
(b) bear its own travel and related expenses for the replacement attendance.

Engineer-Days used to make up for Glorond's failure do not count against the Included Allowance.

## 5. Included Allowance and Charges

**5.1 Included Allowance.** For each Licensed Site, Glorond shall provide up to thirty (30) Engineer-Days of Commissioning Support Services at no charge beyond the Fees payable under the Agreement and the applicable Statement of Work (the "**Included Allowance**"). The Included Allowance applies separately to each Licensed Site and may not be transferred between Licensed Sites, except that up to ten (10) unused Engineer-Days at one Licensed Site may be applied to another Licensed Site with the lead Commissioning Engineer's written agreement, which shall not be unreasonably withheld.

**5.2 Activities Covered.** The following count against the Included Allowance:
(a) the pre-commissioning review under Section 2.2;
(b) the configuration verification under Section 2.3; and
(c) operator training under Section 2.8.

Each of these is recorded at the actual time spent, rounded up to the nearest half Engineer-Day.

**5.3 Additional Engineer-Days.** Once the Included Allowance for a Licensed Site is used, Glorond shall provide further Commissioning Support Services at that Licensed Site on Licensee's written request at the following rates:

| Service | Rate |
|---|---|
| Engineer-Day, Business Days (on site or remote) | $1,950 |
| Engineer-Day, Saturdays, Sundays and U.S. federal holidays | $2,925 |
| Hours in excess of ten (10) on any Engineer-Day | $295 per hour |

These rates are fixed until the end of the Commissioning Support Period. Glorond shall notify Licensee in writing when no more than five (5) Engineer-Days of the Included Allowance remain for a Licensed Site. It shall not charge for additional Engineer-Days at a Licensed Site unless Licensee has authorized them in writing after that notice.

**5.4 Invoicing.** Glorond shall invoice charges for additional Engineer-Days monthly in arrears, in accordance with Section 5.2 of the Agreement. Each invoice shall be supported by timesheets showing, for each Commissioning Engineer, the Licensed Site, the dates, the hours worked and the activities performed. Section 5.3 of the Agreement applies to any invoice Licensee disputes in good faith.

**5.5 Expenses.** Licensee shall reimburse Glorond's reasonable, documented travel and out-of-pocket expenses for on-site attendance by Commissioning Engineers, in accordance with Section 5.6 of the Agreement. This includes attendance within the Included Allowance, except as provided in Section 4.5. Air travel shall be in economy class. Lodging and meals shall be in accordance with Licensee's travel policy as provided to Glorond in writing.

**5.6 Record of Usage.** The lead Commissioning Engineer shall give Licensee a monthly statement showing, for each Licensed Site, the Engineer-Days used and the Included Allowance remaining.

## 6. Licensee Responsibilities

**6.1 Coordination.** Licensee shall coordinate the participation of Glorond, the Commissioning Agent, the owner or operator of the Licensed Site, equipment vendors and other contractors in the commissioning activities. Licensee shall make the Commissioning Plan, test scripts and sequences of operation available to Glorond in time for Glorond to perform the Commissioning Support Services.

**6.2 Readiness Conditions.** Before Commissioning Engineers attend a Licensed Site for functional performance testing or integrated systems testing, Licensee shall ensure that the following conditions (the "**Readiness Conditions**") are met:
(a) the servers, network infrastructure, controllers and other hardware described in Section 3.2 of the Agreement are installed, energized and operational at that Licensed Site;
(b) the cooling equipment to be tested has completed factory witness testing, installation verification and start-up as required by the Commissioning Plan;
(c) the sensors and instruments connected to the Licensed Software have been calibrated;
(d) secure remote access for Glorond has been established in accordance with Section 6.5 of the Agreement; and
(e) site access for the Commissioning Engineers has been arranged in accordance with Section 3.3 of the Agreement.

**6.3 Licensee Representative.** For each day of on-site attendance, Licensee shall designate a representative who is present at the Licensed Site and authorized to approve the matters described in Section 3.4.

**6.4 Information from Site Owners.** Where information or approvals Glorond needs must come from the owner or operator of a Licensed Site, Licensee shall use commercially reasonable efforts to obtain them in a timely manner.

## 7. Commissioning Records and Deliverables

**7.1 Commissioning Report.** For each Licensed Site, Glorond shall prepare a Commissioning Report covering the Licensed Software. It shall include:
(a) the baseline configuration record described in Section 2.3;
(b) the as-commissioned configuration of the Licensed Software, including final setpoints, alarm thresholds, control loop tuning parameters and failover settings;
(c) a summary of the functional performance tests and integrated systems tests the Commissioning Engineers attended, and the observed behavior of the Licensed Software in each;
(d) a log of the configuration changes made during commissioning, with the reason for each change and the approval obtained;
(e) a list of open items affecting the Licensed Software, each with a proposed action and owner; and
(f) the relevant event and trend logs, in electronic form.

**7.2 Delivery.** Glorond shall deliver a draft Commissioning Report within ten (10) Business Days after the end of integrated systems testing at the Licensed Site. Licensee may give written comments within ten (10) Business Days after receiving the draft. Glorond shall deliver a final Commissioning Report within five (5) Business Days after receiving those comments, or after the comment period ends if Licensee gives no comments. Glorond shall address Licensee's comments reasonably.

**7.3 Ownership.** Each Commissioning Report is a Site Deliverable for the purposes of Section 13.3 of the Agreement.

**7.4 Use by Site Owners and Commissioning Agents.** Licensee may provide copies of a Commissioning Report to the owner or operator of the relevant Licensed Site and to the Commissioning Agent for their commissioning, operation and maintenance records. Each recipient must be bound by confidentiality obligations consistent with Section 9 of the Agreement for any Licensor Confidential Information contained in the Commissioning Report.

## 8. Remote Commissioning Support

**8.1 Remote Attendance.** With Licensee's agreement, Commissioning Support Services other than those under Section 2.6 may be provided remotely. Remote attendance is subject to Section 6.5 of the Agreement and to the access controls of the relevant Licensed Site.

**8.2 Availability During Testing Windows.** During integrated systems testing scheduled outside Glorond's standard support hours, Glorond shall keep a Commissioning Engineer familiar with the Licensed Site available by telephone and remote connection, in addition to the on-site Commissioning Engineer, for the full scheduled testing window. That availability counts against the Included Allowance only for time actually spent assisting the testing.

## 9. Defects Identified During Commissioning

**9.1 Reporting.** If Commissioning Engineers or Licensee find a Defect during commissioning, it shall be reported to Glorond's support center in accordance with Section 7.2 of the Agreement. It shall then be handled under Section 7 of the Agreement and the Quality Agreement. The lead Commissioning Engineer shall track each such Defect in the open-items list described in Section 7.1(e) until it is resolved.

**9.2 Coordination with Commissioning Schedule.** Where a Defect affects the commissioning schedule at a Licensed Site, Glorond shall:
(a) give Licensee and the Commissioning Agent a written estimate of when a correction or workaround will be available; and
(b) cooperate with Licensee in re-sequencing the affected tests.

Commissioning Engineer time spent re-performing tests that are needed only because of a Defect in the Licensed Software does not count against the Included Allowance.

**9.3 Acceptance.** Commissioning Support Services, and delivery of a Commissioning Report, are separate from acceptance of the Licensed Software at a Licensed Site. Completing them does not in itself constitute acceptance under Section 4.4 of the Agreement or under any Statement of Work.

## 10. Term

**10.1 Duration.** This Side Letter takes effect on the Effective Date. It remains in effect for each Licensed Site until the end of that site's Commissioning Support Period. Sections 5.4, 5.5, 7.3, 7.4 and 11 survive for so long as any amount remains payable under this Side Letter or any Commissioning Report remains in use.

**10.2 Extension.** If integrated systems testing at a Licensed Site has not finished by the date eighteen (18) months after the Effective Date, the Commissioning Support Period for that Licensed Site may be extended by written agreement of the Parties. Any extension may be on the same terms or on other terms the Parties agree. Glorond shall not unreasonably withhold its agreement to an extension where the delay results from:
(a) the construction or equipment delivery schedule of the Licensed Site; or
(b) a Force Majeure Event.

**10.3 Additional Licensed Sites.** Commissioning support for any site added as a Licensed Site under Section 2.5 of the Agreement shall be provided on the terms of this Side Letter if the Statement of Work or amendment adding that site says so. If it does not, that support shall be provided on the terms set out in that Statement of Work or amendment.

**10.4 Termination of the Agreement.** If the Agreement expires or is terminated, this Side Letter ends at the same time, except as provided in Section 10.1. Commissioning Support Services may continue during any transition period under Section 12.7 of the Agreement if Licensee requests them in writing.

## 11. General

**11.1 Relationship to the Agreement.** The Commissioning Support Services are services provided under the Agreement, and the terms of the Agreement apply to them. Except as set out in this Side Letter, the Agreement remains unchanged and in full force and effect.

**11.2 Warranties.** The services warranty in Section 8.4 of the Agreement applies to the Commissioning Support Services. The notice period in that Section runs from the date the relevant Commissioning Report is delivered.

**11.3 Insurance.** Commissioning Engineers attending a Licensed Site are covered by the insurance Glorond maintains under Section 14.1 of the Agreement. Glorond shall provide certificates of insurance to the owner or operator of a Licensed Site where that owner or operator requires them as a condition of site access.

**11.4 Confidentiality.** This Side Letter, the Commissioning Plans, test scripts, sequences of operation, site drawings and all other information about the Licensed Sites that Licensee provides under this Side Letter are Licensee's Confidential Information. They are subject to Section 9 of the Agreement.

**11.5 Subcontracting.** Glorond shall not use subcontractors to provide Commissioning Engineers without Licensee's prior written consent under Section 15.7 of the Agreement. Glorond remains responsible for the performance of any approved subcontractor.

**11.6 Notices.** Notices under this Side Letter, other than scheduling communications under Section 4 (which may be sent by email to the lead Commissioning Engineer and to Licensee's designated project manager), shall be given in accordance with Section 15.5 of the Agreement.

**11.7 Governing Law and Jurisdiction.** This Side Letter is governed by the laws of the State of Delaware, without regard to its conflict-of-laws principles. Sections 15.2 and 15.3 of the Agreement apply to any dispute arising out of or relating to it.

**11.8 Amendment and Waiver.** This Side Letter may be amended or waived only in accordance with Section 15.9 of the Agreement.

**11.9 Counterparts.** This Side Letter may be signed in counterparts and by electronic signature in accordance with Section 15.17 of the Agreement.

Please confirm Draigair's agreement to the terms of this Side Letter by signing below and returning a copy to the undersigned.

Very truly yours,

**GLORON​D CONTROLS, INC.**

By: ______________________________
Name: Theodora V. Marchetti
Title: Chief Executive Officer
Date: March 1, 2024

**Acknowledged and agreed:**

**DRAIGAIR THERMAL SERVICES, LLC**

By: ______________________________
Name: Callum R. Ashdown
Title: President and Chief Operating Officer
Date: March 1, 2024

cc: General Counsel, Glorond Controls, Inc. (legal@glorondcontrols.com)