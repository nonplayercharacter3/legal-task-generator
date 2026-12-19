**KOGOUV ENGINE TECHNOLOGIES, INC.**
1400 Bridge Parkway, Suite 300
San Mateo, California 94065

---

June 15, 2026

**BY EMAIL AND OVERNIGHT COURIER**

Movusk Interactive, Inc.
285 Fulton Street, 41st Floor
New York, New York 10007
Attention: Chief Legal Officer
Email: legalnotices@movusk.com

With a copy by email to:
Marguerite L. Osei, VP Technology Partnerships (m.osei@movusk.com)
Tobias J. Lindqvist, Chief Technology Officer (t.lindqvist@movusk.com)

**Re: Software License Agreement dated as of March 2, 2026 between Kogouv Engine Technologies, Inc. and Movusk Interactive, Inc., Order Form No. KET-MOV-2026-001 and Service Level Schedule KET-MOV-SLS-2026-001: Launch Support Services for First Licensed Game**

Dear Ms. Albrecht:

## 1. Background and Purpose

1.1 This letter (this "**Letter**") concerns the Software License Agreement between Kogouv Engine Technologies, Inc. ("**Kogouv**", "**Licensor**", "**we**" or "**us**") and Movusk Interactive, Inc. ("**Movusk**", "**Licensee**" or "**you**") dated as of March 2, 2026 (the "**Agreement**"). It also concerns Order Form No. KET-MOV-2026-001 (the "**Order Form**") and Service Level Schedule KET-MOV-SLS-2026-001 (the "**Service Level Schedule**"), each dated March 2, 2026. Capitalized terms used but not defined in this Letter have the meanings given in the Agreement, the Order Form or the Service Level Schedule, as applicable.

1.2 At the quarterly business review held on May 28, 2026, Movusk told Kogouv about its plans for the commercial release of its first Licensed Game built on the Licensed Engine. That title is currently in development under the internal codename "Project Halcyon" (the "**Designated Title**"). Movusk expects to release it on one or more console platforms and on Microsoft Windows in the first half of 2027. Movusk asked whether Kogouv could provide engineering support beyond the support services in the Service Level Schedule during the period before and around the release.

1.3 Kogouv wants the first Licensed Game released under the Agreement to succeed, as does Movusk. This Letter sets out the additional launch support services that Kogouv will provide for the Designated Title (the "**Launch Support Services**"), the related commercial terms and the Parties' respective responsibilities.

1.4 The Launch Support Services are professional services beyond those described in the Service Level Schedule. The Parties agree that this Letter, once countersigned by Movusk, is a statement of work executed by both Parties for the purposes of Section 4.5 of the Agreement and Section 7.2 of the Order Form.

## 2. Designated Title

2.1 **Identification.** The Designated Title is the Licensed Game known internally as "Project Halcyon". It includes any localized versions and the platform versions identified in Section 2.2. It also includes the day-one patch and any patches released during the Launch Support Period described in Section 3.

2.2 **Target Platforms.** As at the date of this Letter, Movusk has told Kogouv that the target platforms for the Designated Title are:

(a) current-generation home consoles from two platform holders, each listed as supported in the Documentation and within Section 2.5(a) of the Order Form; and

(b) Microsoft Windows (64-bit), within Section 2.5(b) of the Order Form.

2.3 **Changes to Platforms.** Movusk may add or remove a target platform for the Designated Title by written notice to Kogouv's technical account manager, provided that the platform is a supported platform under Section 2.5 of the Order Form. Where a platform is added less than ninety (90) days before the Target Release Date, the Parties' relationship managers shall agree in good faith any adjustment to the activities in Section 4 needed to cover the added platform. Any additional engineer days needed for the added platform shall be provided under Section 6.2.

2.4 **Target Release Date.** Movusk shall notify Kogouv's technical account manager in writing of the planned commercial release date of the Designated Title (the "**Target Release Date**") as soon as Movusk has confirmed it with the relevant platform holders. Movusk may update the Target Release Date by further written notice. Kogouv shall use reasonable efforts to re-plan the Launch Support Services around any updated date.

## 3. Launch Support Period

3.1 **Period.** The Launch Support Services shall be provided during the period starting one hundred and twenty (120) days before the Target Release Date and ending forty-five (45) days after the actual commercial release date of the Designated Title (the "**Launch Support Period**").

3.2 **Relationship with Launch Windows.** Nothing in this Letter replaces or reduces Movusk's right to notify Launch Windows under Section 8.3 of the Service Level Schedule. Movusk may notify a Launch Window for the Designated Title in the ordinary way. The commitments in Section 8.3 of the Service Level Schedule then apply during that Launch Window in addition to the Launch Support Services. A Launch Window notified for the Designated Title counts towards the annual number of Launch Windows in Section 8.3 of the Service Level Schedule in the usual way.

3.3 **Outside Date.** If the actual commercial release date of the Designated Title has not occurred by December 31, 2027, either Party may end the Launch Support Period by written notice to the other Party's relationship manager. Any Included Engineer Days (as defined in Section 6.1) not used by the end of the Launch Support Period then lapse, unless the Parties agree otherwise in writing.

## 4. Launch Support Services

Kogouv shall provide the following Launch Support Services during the Launch Support Period.

4.1 **Launch Readiness Assessment.** Within thirty (30) days after the start of the Launch Support Period, Kogouv shall carry out a launch readiness assessment of the Designated Title. The assessment shall consist of:

(a) a review of Movusk's use of the Licensed Engine and the Developer Tools in the Designated Title, covering engine configuration, rendering settings, memory budgets, streaming configuration and the Forge Build Pipeline (DT-2) set-up used for shipping builds;

(b) a review of the Engine Source Code branch used for the Designated Title, including any Licensee Modifications, to identify divergence from the current Supported Version and any Updates or maintenance releases that Kogouv recommends Movusk merge before release;

(c) a review of the Forge Platform Modules (DT-8) configuration for each console target platform against the platform holder certification requirements known to Kogouv at the time; and

(d) a written readiness report setting out Kogouv's findings, ranked by risk to the release, with recommended actions.

4.2 **Performance Optimization Sprint.** Kogouv shall make a team of not fewer than two (2) Senior Engine Engineers available for a performance optimization sprint of up to ten (10) consecutive Business Days. The sprint shall be scheduled at a time Movusk chooses between ninety (90) and forty-five (45) days before the Target Release Date. During the sprint the Kogouv engineers shall work with Movusk's engineering team to:

(a) profile the Designated Title on each target platform using the Forge Profiler (DT-3);

(b) identify engine-side causes of frame-time spikes, memory pressure, load-time regressions and shader compilation stalls; and

(c) recommend, and where Movusk agrees help implement, configuration changes and code changes to the Licensed Engine or Licensee Modifications.

The sprint may take place on site at Movusk's New York studio, remotely, or by a combination of both, as Movusk elects by notice given not less than fifteen (15) Business Days before it starts.

4.3 **Certification Readiness Reviews.** For each console target platform, Kogouv shall conduct one certification readiness review before Movusk's first certification submission for the Designated Title on that platform. Kogouv shall conduct a further review before any resubmission where the previous submission failed for a reason that Movusk reasonably believes is attributable to the Licensed Engine or the Forge Platform Modules. Each review shall be conducted remotely by an engineer with direct experience of that platform holder's certification requirements. Each review shall result in a short written checklist of open items. Section 8.1 of the Service Level Schedule continues to apply to any certification-related Incident.

4.4 **Dedicated Launch Engineer.** From sixty (60) days before the Target Release Date until the end of the Launch Support Period, Kogouv shall designate a named Senior Engine Engineer (the "**Launch Engineer**") as Movusk's primary engineering contact for the Designated Title. The Launch Engineer shall:

(a) be familiar with the findings of the readiness assessment under Section 4.1 and the optimization sprint under Section 4.2;

(b) attend Movusk's weekly launch coordination meeting by videoconference;

(c) monitor open Incidents relating to the Designated Title and coordinate with Kogouv's support team under the Service Level Schedule; and

(d) be available to Movusk's engineering leads during Business Hours for advisory questions that do not amount to an Incident.

Kogouv shall not replace the Launch Engineer during the Launch Support Period except for illness, departure from Kogouv or another reason outside Kogouv's reasonable control. Where a replacement is necessary, Kogouv shall give Movusk prompt notice and appoint a replacement of equivalent seniority and experience. Kogouv shall make reasonable handover arrangements at no charge to Movusk.

4.5 **Launch Week On-Site Support.** Kogouv shall provide one (1) Senior Engine Engineer on site at Movusk's New York studio for up to five (5) consecutive Business Days spanning the actual commercial release date of the Designated Title. The specific days shall be chosen by Movusk. The on-site engineer shall join Movusk's launch operations room, help diagnose any engine-related issues reported by players or platform holders, and coordinate any Severity 1 or Severity 2 Incidents with Kogouv's support team.

4.6 **Post-Launch Review.** Within thirty (30) days after the end of the Launch Support Period, Kogouv shall hold a post-launch review meeting with Movusk's technical contact and relationship manager. Kogouv shall deliver a short written summary covering:

(a) engine-related issues identified during the Launch Support Period and their status;

(b) recommended Updates or maintenance releases for the live operation of the Designated Title; and

(c) lessons learned that the Parties may apply to future Licensed Games.

4.7 **Excluded Activities.** The Launch Support Services do not include:

(a) the development of game features, gameplay code or Licensee Content;

(b) the porting of the Designated Title to platforms not listed in Section 2.2 or added under Section 2.3;

(c) quality assurance testing of the Designated Title as a whole;

(d) the preparation or submission of certification materials on Movusk's behalf; or

(e) any service that Kogouv is already required to provide under the Service Level Schedule.

Kogouv may provide any of the services in Sections 4.7(a) to (c) under a separate statement of work under Section 4.5 of the Agreement, if requested by Movusk.

## 5. Relationship with Support Services

5.1 **Support Continues.** The Launch Support Services are in addition to the support and maintenance services in the Service Level Schedule. Movusk shall continue to report Errors relating to the Designated Title as Incidents through the Portal or the priority escalation channel in accordance with the Service Level Schedule. The Launch Engineer and the on-site engineer under Section 4.5 shall make sure that any Error they identify is logged as an Incident, so that the targets and service credits in the Service Level Schedule apply to it.

5.2 **No Reduction.** Kogouv shall not reduce the resources it assigns to Movusk's Incidents under the Service Level Schedule because Launch Support Services are being provided. Engineer days used for handling Incidents under the Service Level Schedule do not count as Included Engineer Days or Additional Engineer Days.

5.3 **Technical Account Manager.** Kogouv's technical account manager under Section 6.3 of the Order Form shall remain responsible for the overall relationship and for the monthly review calls and quarterly business reviews. Kogouv's technical account manager shall coordinate the scheduling of the Launch Support Services with Movusk's technical contact.

## 6. Engineer Days, Fees and Expenses

6.1 **Included Engineer Days.** Kogouv shall provide up to thirty-five (35) engineer days of Launch Support Services at no additional charge to Movusk (the "**Included Engineer Days**"). The Included Engineer Days are allocated as follows:

| Activity | Section | Included Engineer Days |
|---|---|---|
| Launch readiness assessment | 4.1 | 5 |
| Performance optimization sprint (two engineers, up to 10 Business Days) | 4.2 | 20 |
| Certification readiness reviews (initial reviews) | 4.3 | 2 per console platform (4 in total for the platforms in Section 2.2) |
| Launch week on-site support | 4.5 | 5 |
| Post-launch review | 4.6 | 1 |
| **Total** | | **35** |

The Launch Engineer's activities under Section 4.4, other than time spent on activities listed in the table above, are provided at no charge and do not count against the Included Engineer Days.

6.2 **Additional Engineer Days.** If Movusk asks for engineer days beyond the Included Engineer Days, for example because the optimization sprint is extended, further certification reviews are needed under Section 4.3 or platforms are added under Section 2.3 ("**Additional Engineer Days**"), Kogouv shall provide them subject to the availability of suitably qualified personnel. Additional Engineer Days are charged at the daily rates in Section 7.1 of the Order Form for the relevant role. Kogouv shall not provide Additional Engineer Days without Movusk's prior written approval by email from Movusk's technical contact or relationship manager. That approval shall identify the activity and the maximum number of days approved.

6.3 **Reallocation.** Movusk may reallocate Included Engineer Days between the activities in Section 6.1 by written notice to Kogouv's technical account manager, provided that the total number of Included Engineer Days does not exceed thirty-five (35).

6.4 **Engineer Day.** An engineer day is eight (8) hours of work by one Kogouv engineer, consistent with Section 7.1 of the Order Form. Work of less than a full day shall be recorded in half-day units. Travel time is not counted as engineer days.

6.5 **Travel Expenses.** Movusk shall reimburse Kogouv at cost for reasonable travel and accommodation expenses incurred by Kogouv personnel in providing on-site Launch Support Services, provided that Movusk has approved them in advance in writing. Kogouv shall invoice approved expenses monthly in arrears with supporting receipts, on the same basis as travel expenses for onboarding services under Section 5.4 of the Order Form.

6.6 **Invoicing.** Kogouv shall invoice Additional Engineer Days monthly in arrears. Each invoice shall show the activity, the engineer role, the dates worked and the applicable daily rate. Invoices are payable in accordance with Section 5.2 of the Agreement and Section 3.3 of the Order Form. Section 5.3 of the Agreement applies to any disputed amount, and Section 5.5 of the Agreement applies to taxes.

6.7 **Timesheets.** Kogouv shall keep a record of all engineer days used under this Letter, whether Included Engineer Days or Additional Engineer Days. Kogouv shall make that record available to Movusk through the Portal or by email to Movusk's technical contact within ten (10) Business Days after the end of each calendar month in the Launch Support Period.

## 7. Movusk Responsibilities

7.1 **Contacts.** Movusk shall designate a launch technical lead for the Designated Title and notify Kogouv of that person's name and contact details within ten (10) Business Days after the date of Movusk's countersignature of this Letter. The launch technical lead shall coordinate Movusk's participation in the Launch Support Services.

7.2 **Access.** Movusk shall give Kogouv personnel reasonable access to the information, personnel and facilities reasonably necessary for the Launch Support Services, as scheduled by the Parties. Movusk decides what form of access to give. This may include screen-sharing sessions controlled by Movusk under Section 3.6 of the Service Level Schedule, supervised access at Movusk's premises, or access to Movusk-provided workstations.

7.3 **Development Kits.** Movusk shall make console development kits for the target platforms available at its premises for use by Kogouv personnel during on-site activities. Kogouv personnel shall use those development kits only for the Launch Support Services and in accordance with Movusk's instructions and the applicable platform holder requirements.

7.4 **Scheduling Notice.** Movusk shall give Kogouv not less than fifteen (15) Business Days' notice of the dates for the optimization sprint under Section 4.2 and the launch week on-site support under Section 4.5, and not less than five (5) Business Days' notice of each certification readiness review under Section 4.3.

7.5 **Dependencies.** Kogouv is not responsible for any delay in providing the Launch Support Services, or for any failure to meet a timeframe in Section 4, to the extent caused by Movusk's failure to perform its responsibilities under this Section 7. Kogouv shall notify Movusk promptly of any such failure.

## 8. Rescheduling and Cancellation

8.1 **Rescheduling by Movusk.** Movusk may reschedule any scheduled Launch Support Service activity by written notice to Kogouv's technical account manager. If Movusk gives notice less than five (5) Business Days before a scheduled on-site activity, Movusk shall reimburse any non-refundable travel costs that Kogouv has already incurred with Movusk's prior approval. The rescheduled activity shall be provided at the next date that is reasonably convenient to both Parties.

8.2 **Rescheduling by Kogouv.** Kogouv shall not reschedule any activity that Movusk has scheduled under Section 7.4 except for reasons outside Kogouv's reasonable control. If Kogouv must reschedule an activity, it shall give Movusk as much notice as reasonably practicable and offer alternative dates as close as possible to the original dates. Kogouv shall bear any resulting travel cost changes.

8.3 **Cancellation of the Designated Title.** If Movusk cancels the Designated Title or decides not to release it during the Launch Support Period, Movusk may end the Launch Support Services by written notice to Kogouv's relationship manager. Movusk shall pay for any Additional Engineer Days provided and any approved expenses incurred before the notice. No other amount is payable by Movusk because of the cancellation.

8.4 **Substitution of Title.** If the Designated Title is cancelled or its release is postponed beyond December 31, 2027, the Parties' relationship managers shall discuss in good faith whether any unused Included Engineer Days may be applied to another Licensed Game. Any such substitution shall be recorded in writing signed by both Parties.

## 9. Personnel and Conduct

9.1 **Qualifications.** Kogouv shall staff the Launch Support Services with engineers who are trained on the Licensed Engine and the Developer Tools and who have relevant experience of shipping titles on the target platforms. On request, Kogouv shall provide Movusk with a short summary of the relevant experience of each engineer assigned to the Launch Support Services.

9.2 **Site Rules.** While at Movusk's premises, Kogouv personnel shall comply with Movusk's reasonable site, health and safety, information security and visitor policies notified to Kogouv in advance. Movusk may require any Kogouv individual who does not comply with those policies to leave its premises. Kogouv shall then provide a suitable replacement as soon as reasonably practicable.

9.3 **Confidentiality.** Information Kogouv personnel obtain from Movusk in the course of the Launch Support Services is subject to Section 8 of the Agreement. Kogouv shall ensure that each individual it assigns to the Launch Support Services is bound by written obligations of confidentiality consistent with Section 8.4 of the Agreement. Kogouv personnel shall not remove any Movusk materials from Movusk's premises or systems without Movusk's prior written consent.

9.4 **Engine Source Code.** Where the Launch Support Services involve the Engine Source Code branch used for the Designated Title, Kogouv personnel shall work within Movusk's repositories in accordance with Movusk's access controls under Exhibit B to the Agreement. Kogouv personnel shall be provided with access credentials only for the period needed. Movusk shall revoke those credentials promptly at the end of each activity.

9.5 **Independent Contractors.** Kogouv personnel providing the Launch Support Services remain Kogouv's employees or contractors. Section 16.5 of the Agreement applies. Kogouv is responsible for the compensation, benefits and employment taxes of its personnel.

## 10. Ownership of Work Product

10.1 **Reports.** The written readiness report, certification checklists and post-launch review summary delivered under Section 4 are provided for Movusk's internal use. To the extent they contain Licensee Confidential Information, they are Movusk's Confidential Information. To the extent they contain general know-how about the Licensed Engine, Kogouv retains its rights in that know-how under Section 6.1 of the Agreement.

10.2 **Code Changes.** Any changes to the Licensed Engine made by or with Kogouv personnel within the Designated Title's Engine Source Code branch during the Launch Support Services are Licensee Modifications. Section 6.3 of the Agreement applies to them. Any fix that Kogouv decides to include in a general maintenance release or Update is provided to Movusk as an Update under Section 4.2 of the Agreement and the Service Level Schedule.

10.3 **Licensee Content.** Kogouv acquires no right in the Designated Title or any Licensee Content by reason of the Launch Support Services. Section 6.2 of the Agreement applies.

## 11. Publicity

11.1 **No Announcement.** Kogouv shall not refer to the Designated Title, its codename, its target platforms, its Target Release Date or the Launch Support Services in any press release, case study, customer communication or other publicity without Movusk's prior written approval, in accordance with Section 6.5 of the Agreement.

11.2 **Release Announcement.** After the Designated Title has been publicly announced by Movusk, the Parties may discuss a joint announcement of its release on the Licensed Engine. Any such announcement shall be subject to Movusk's prior written approval of its text and timing.

## 12. Term of this Letter

12.1 **Effect.** This Letter takes effect on the date of Movusk's countersignature below. It continues until the end of the Launch Support Period, the completion of the post-launch review under Section 4.6 and the payment of all amounts due under Section 6, whichever is latest, unless it ends earlier under Section 8.3 or Section 12.2.

12.2 **Termination of the Agreement.** If the Agreement terminates or expires before the end of the Launch Support Period, this Letter ends at the same time. Section 13.5 of the Agreement applies to the consequences of that termination or expiration.

## 13. General

13.1 **Status of this Letter.** This Letter is a statement of work under Section 4.5 of the Agreement. It is issued under, and is subject to, the terms of the Agreement. It does not amend the Agreement, the Order Form or the Service Level Schedule, and it is not an Amendment for the purposes of Section 16.7 of the Agreement.

13.2 **Changes.** Any change to this Letter must be in writing and signed by authorized representatives of both Parties. The following do not require a signed change: scheduling notices, platform changes under Section 2.3, reallocations of Included Engineer Days under Section 6.3, and approvals of Additional Engineer Days under Section 6.2. Each of those may be given in the manner described in the relevant Section.

13.3 **Notices.** Formal notices under this Letter shall be given in accordance with Section 16.3 of the Agreement. Operational communications, including scheduling notices and approvals of Additional Engineer Days, may be given by email between the Parties' technical contacts, relationship managers and Kogouv's technical account manager.

13.4 **Confidentiality of this Letter.** The terms of this Letter are the Confidential Information of both Parties under Section 8.1 of the Agreement.

13.5 **Counterparts.** This Letter may be executed in counterparts and by electronic signature in accordance with Section 16.15 of the Agreement.

If these terms reflect your understanding, please sign and return a copy of this Letter to me. We look forward to working with your teams on the release of the Designated Title.

Very truly yours,

**KOGOUV ENGINE TECHNOLOGIES, INC.**

By: ______________________________
Name: Daniela R. Whitcombe
Title: Chief Executive Officer
Date: June 15, 2026

cc:
Priya N. Halvorsen, VP Strategic Accounts, Kogouv Engine Technologies, Inc.
General Counsel, Kogouv Engine Technologies, Inc.

---

**ACKNOWLEDGED AND AGREED:**

**MOVUSK INTERACTIVE, INC.**

By: ______________________________
Name: Elias T. Varga
Title: President and Chief Operating Officer
Date: ______________________________

---

## ANNEX 1: INDICATIVE LAUNCH SUPPORT TIMELINE

The following timeline is indicative only and is measured against the Target Release Date ("**T**"). It will be updated by the Parties' technical contacts once the Target Release Date is notified under Section 2.4.

| Milestone | Indicative Timing | Responsible Party | Reference |
|---|---|---|---|
| Launch Support Period begins | T − 120 days | — | Section 3.1 |
| Movusk launch technical lead notified | Within 10 Business Days after countersignature | Movusk | Section 7.1 |
| Launch readiness assessment completed and report delivered | T − 90 days at latest | Kogouv | Section 4.1 |
| Performance optimization sprint | Between T − 90 and T − 45 days | Both Parties | Section 4.2 |
| Certification readiness review (each console platform) | Before first certification submission | Kogouv | Section 4.3 |
| Launch Engineer designated | T − 60 days | Kogouv | Section 4.4 |
| Launch Window notified (optional) | Not less than 30 days before release date | Movusk | Service Level Schedule §8.3 |
| Launch week on-site support | Five Business Days spanning release date | Kogouv | Section 4.5 |
| Commercial release of Designated Title | T | Movusk | — |
| Launch Support Period ends | Actual release date + 45 days | — | Section 3.1 |
| Post-launch review and summary | Within 30 days after end of Launch Support Period | Both Parties | Section 4.6 |

## ANNEX 2: ENGINEER DAY RECORD FORMAT

Kogouv shall provide the monthly record required under Section 6.7 substantially in the following form:

**Designated Title:** Project Halcyon
**Reporting Month:** [__]
**Prepared by:** [Technical Account Manager]

| Date | Engineer (Role) | Activity | Section | Days | Included / Additional | Approval Reference (if Additional) |
|---|---|---|---|---|---|---|
| | | | | | | |

**Summary**

| Item | Days |
|---|---|
| Included Engineer Days allocated | 35 |
| Included Engineer Days used to date | |
| Included Engineer Days remaining | |
| Additional Engineer Days approved to date | |
| Additional Engineer Days used to date | |

## ANNEX 3: CONTACTS FOR LAUNCH SUPPORT SERVICES

| Role | Kogouv | Movusk |
|---|---|---|
| Relationship Manager | Priya N. Halvorsen, VP Strategic Accounts: p.halvorsen@kogouv.com | Marguerite L. Osei, VP Technology Partnerships: m.osei@movusk.com |
| Technical Contact / Technical Account Manager | Technical account manager assigned under Order Form §6.3 | Tobias J. Lindqvist, Chief Technology Officer: t.lindqvist@movusk.com |
| Launch Engineer / Launch Technical Lead | To be designated under Section 4.4 | To be designated under Section 7.1 |
| Billing | Accounts Receivable: ar@kogouv.com | Accounts Payable: ap@movusk.com |
| Legal Notices | As set out in Section 16.3 of the Agreement | As set out in Section 16.3 of the Agreement |

Either Party may change its contacts in this Annex 3 by email notice to the other Party's relationship manager.