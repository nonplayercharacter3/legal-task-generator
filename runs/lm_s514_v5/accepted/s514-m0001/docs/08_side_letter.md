**MIBEIR PRACTICE SYSTEMS, INC.**
500 Delaware Avenue, Suite 900
Wilmington, Delaware 19801

August 24, 2026

**VIA EMAIL AND OVERNIGHT COURIER**

Kimoul Dental Partners, LLC
1201 North Market Street, Suite 1400
Wilmington, Delaware 19801
Attention: General Counsel
Email: legal@kimouldental.com

With a copy to: Vice President, Clinical Systems (clinicalsystems@kimouldental.com)

# LETTER AGREEMENT

**Re: Chairside Subscription Services: Q2 2026 Availability, Additional Service Credits and Remediation Commitments**

**Master Services Agreement dated as of March 2, 2026, Order Form No. 001 and the Service Level Schedule**

Dear Counsel:

This letter agreement (this "**Letter**") sets out the arrangements agreed between **Mibeir Practice Systems, Inc.**, a Delaware corporation ("**Provider**"), and **Kimoul Dental Partners, LLC**, a Delaware limited liability company ("**Client**"). These arrangements follow the availability shortfalls in the Production Environment under Order Form No. 001 during the second calendar quarter of 2026 and the discussions between our teams at the steering committee meeting held on August 12, 2026.

This Letter is entered into under the Master Services Agreement between Client and Provider dated as of March 2, 2026 (the "**MSA**"), Order Form No. 001 between Client and Provider dated as of March 2, 2026 (the "**Order Form**"), and the Service Level Schedule between Client and Provider dated as of March 2, 2026 (the "**Service Level Schedule**"). Capitalized terms used but not defined in this Letter have the meanings given in the MSA or, if not defined there, in the Order Form or the Service Level Schedule.

## 1. BACKGROUND

**1.1 Availability Commitment.** Under Section 2.1 of the Service Level Schedule, Provider is required to ensure that the Production Environment achieves Availability of at least 99.9% in each calendar month during the subscription term of the Order Form.

**1.2 Service Level Reporting.** Under Section 6.3 of the MSA and Section 7.1 of the Service Level Schedule, Provider delivers a Service Level Report for each calendar month no later than the tenth (10th) Business Day of the following month. Each report goes to Client's operational / service level contact identified in Section 1.1 of the Order Form, with a copy to Client's contract contact as required by Section 8.3 of the Order Form.

**1.3 Implementation Context.** The Q2 2026 shortfalls occurred while Client was bringing the Covered Locations into live production in the Waves set out in Section 6.2 of Statement of Work No. 001. During April, May and June 2026, Covered Locations in Wave 0 through Wave 2B went live and moved onto the Production Environment. Each incident described in this Letter affected clinics in live production. Several of them also disrupted hypercare support for newly live Covered Locations.

**1.4 Purpose of this Letter.** Provider recognizes the operational effect of the Q2 2026 incidents on patient scheduling, charting and imaging at the affected Covered Locations. Provider also recognizes the additional workload they placed on Client's central systems team and clinic managers. This Letter records the parties' understanding of the Q2 2026 performance and sets out the additional credits Provider is granting. It also records the remediation, monitoring and governance commitments Provider is making for the remainder of the Initial Term.

## 2. Q2 2026 AVAILABILITY

**2.1 Monthly Results.** The Service Level Reports for April, May and June 2026 recorded the following Availability for the Production Environment under the Order Form, calculated under Section 2.2 of the Service Level Schedule:

| Month | Availability | Service Level Met | Downtime (minutes) | Principal Cause |
|---|---|---|---|---|
| April 2026 | 99.71% | No | 125 | Database failover failure in primary production region (April 21, 2026) |
| May 2026 | 99.42% | No | 259 | Chairside Imaging storage-tier degradation (May 7 and May 19, 2026) |
| June 2026 | 99.18% | No | 354 | Expired certificate on authentication service; delayed rollback of release 26.6.2 (June 15–16, 2026) |

**2.2 Report Delivery.** Provider delivered the April 2026 Service Level Report on May 8, 2026 and the May 2026 Service Level Report on June 5, 2026. The June 2026 Service Level Report was delivered on July 6, 2026, by email to Client's operational / service level contact and through Provider's customer portal, with a copy to Client's contract contact. It showed the third month in 2026 in which Availability fell below the Service Level, being April, May and June 2026. Section 7.2(c) of the Service Level Schedule requires each report to list the months below the Service Level in the then-current rolling six (6) month period, and the June 2026 Service Level Report stated those three months in that section.

**2.3 Client's Position.** Client has told Provider that the Q2 2026 incidents materially disrupted clinic operations at the affected Covered Locations. Client points to the cancellation and rescheduling of patient appointments at the Wave 1 and Wave 2 Covered Locations on May 19 and June 16, 2026. Client also points to the temporary inability to retrieve prior radiographs for comparison during restorative and periodontal appointments. Client considers that the Service Credits under the Service Level Schedule do not fully compensate it for these effects. Client reserves all rights and remedies under the MSA, the Order Form and the Service Level Schedule in respect of the Q2 2026 Availability failures, including the right to terminate the Order Form under the Service Level Schedule, and its rights under Section 12.3 of the MSA. Nothing in this Letter is an acceptance by Client of the additional credits in Section 4 in full satisfaction of any claim.

**2.4 Provider's Position.** Provider accepts the Availability results stated in Section 2.1. Provider does not dispute the Service Credits stated in the April, May and June 2026 Service Level Reports. Provider grants the additional credits in Section 4 without prejudice to its position on any claim that Client may make in respect of the Q2 2026 incidents.

**2.5 Subsequent Performance.** Provider delivered the July 2026 Service Level Report on August 7, 2026. It recorded Availability of 99.94% for July 2026, with no Severity 1 Incidents. Provider will continue to report the rolling six (6) month history in each Service Level Report under Section 7.2(c) of the Service Level Schedule.

## 3. ROOT CAUSES

**3.1 April 21, 2026: Database Failover.** On April 21, 2026, a storage controller fault in Provider's primary production region at Northvale Cloud Services, Inc. in Ashburn, Virginia triggered an automated database failover. The failover did not complete because a configuration parameter on the standby database cluster had not been updated after a capacity change on April 2, 2026. Core Functions (a) through (e) were Unavailable at all live Covered Locations for 125 minutes, between 9:42 a.m. and 11:47 a.m. Eastern Time. Provider delivered its root cause analysis under Section 5.7 of the Service Level Schedule on April 28, 2026.

**3.2 May 7 and May 19, 2026: Imaging Storage Tier.** On May 7 and May 19, 2026, latency in the object storage tier serving Chairside Imaging caused image retrieval and acquisition to time out. The affected Core Function was clause (f) of the definition of Core Functions. Under Section 2.4(b) of the Service Level Schedule, those periods count as Downtime in full. The cause was a defect in the image caching service introduced in release 26.5.0. The defect produced excess read requests against the storage tier when standard full-mouth series were opened at high concurrency. Provider delivered its root cause analyses on May 14 and May 27, 2026.

**3.3 June 15–16, 2026: Authentication Service.** On the evening of June 15, 2026, Provider deployed release 26.6.2 to the Production Environment during the Maintenance Window. On the morning of June 16, 2026, an intermediate certificate used by the authentication service expired. The certificate was not on Provider's monitored certificate inventory. At about the same time, release 26.6.2 introduced a session-handling defect that prevented Authorized Users from re-establishing sessions. Diagnosis took longer than it should have because both events occurred together. The rollback of release 26.6.2 was delayed by a dependency on a database schema change. Core Function (a) was Unavailable at all live Covered Locations from 7:04 a.m. to 12:58 p.m. Eastern Time on June 16, 2026. Provider delivered its root cause analysis on June 23, 2026.

**3.4 Corrective Action Plans.** Provider delivered corrective action plans under Section 7.4 of the Service Level Schedule for each of April, May and June 2026. The status of each plan as of the date of this Letter is set out in Schedule 1. The commitments in Section 5 of this Letter add to those corrective action plans and do not replace them.

## 4. ADDITIONAL CREDITS

**4.1 Service Credits Under the Service Level Schedule.** The Service Credits due under Section 4.1 of the Service Level Schedule for the Q2 2026 months, as stated in the relevant Service Level Reports, are:

| Month | Availability | Credit Tier | Monthly Subscription Fees | Service Credit |
|---|---|---|---|---|
| April 2026 | 99.71% | 5% | $68,600 | $3,430 |
| May 2026 | 99.42% | 10% | $68,600 | $6,860 |
| June 2026 | 99.18% | 10% | $68,600 | $6,860 |
| **Total** | | | | **$17,150** |

These Service Credits will be applied in accordance with Section 4.4 of the Service Level Schedule and Section 5.8 of the MSA. Nothing in this Letter reduces or offsets them.

**4.2 Additional Goodwill Credit.** In addition to the Service Credits in Section 4.1, Provider grants Client a one-time additional credit of $34,300, equal to one-half of one month's Monthly Subscription Fees under the Order Form (the "**Additional Credit**"). The Additional Credit is granted without prejudice and is not conditional on any release, waiver or other undertaking by Client.

**4.3 Professional Services Credit.** Provider will also give Client a credit of $18,000 against Fees for Professional Services. This is equal to the hypercare and re-performance effort Client's central systems team estimated it spent on the Q2 2026 incidents, and is calculated at the blended rate in Section 8.6 of Statement of Work No. 001 for approximately 92 hours (the "**Professional Services Credit**"). Client may apply the Professional Services Credit against any invoice for out-of-scope work under Statement of Work No. 001, or against any change order or later Statement of Work under the MSA, at any time during the Initial Term. Any unused balance at the end of the Initial Term will be applied against the final subscription invoice under the Order Form or, if no further invoice is issued, paid to Client within thirty (30) days after the end of the Initial Term.

**4.4 Application of the Additional Credit.** The Additional Credit will be applied against the next subscription invoice issued under the Order Form. If no further subscription invoice is issued, it will be paid to Client within thirty (30) days after the end of the subscription term, in the same manner as Service Credits under Section 5.8 of the MSA. Each invoice to which the Additional Credit or Professional Services Credit is applied will show the credit as a separate line item referencing this Letter.

**4.5 Nature of Additional Credits.** The Additional Credit and the Professional Services Credit are not Service Credits. They do not count toward the maximum in Section 4.3 of the Service Level Schedule, and they do not reduce any Service Credit due for any month. They are not the implementation credit described in Section 5.4 of the Order Form.

**4.6 Taxes.** The Additional Credit and the Professional Services Credit reduce the Fees to which they are applied. Any sales or use tax on those Fees will be calculated on the reduced amount, to the extent permitted by applicable law.

## 5. REMEDIATION COMMITMENTS

**5.1 Database Resilience.** By October 31, 2026, Provider will:

(a) implement automated configuration drift detection between the primary and standby database clusters in the primary production region, with alerts to Provider's on-call engineers;

(b) perform a controlled database failover test in the Production Environment during a Maintenance Window, with at least five (5) Business Days' notice to Client under Section 3.3 of the Service Level Schedule; and

(c) deliver to Client a written report of the test results, including the actual failover time achieved.

**5.2 Imaging Performance.** By September 30, 2026, Provider will complete the replacement of the image caching service introduced in release 26.5.0. Provider will also deliver to Client the results of load testing at not less than two hundred percent (200%) of peak concurrent image retrievals recorded across all Covered Locations in the preceding ninety (90) days. Until the replacement is complete, Provider will maintain the read-request throttling and additional storage-tier capacity it deployed on May 20, 2026.

**5.3 Certificate Management.** By September 15, 2026, Provider will:

(a) complete a full inventory of all certificates used by the Production Environment, including intermediate and internal certificates;

(b) bring all inventoried certificates under automated expiry monitoring with alerts no later than thirty (30) days before expiry; and

(c) confirm completion to Client in writing.

**5.4 Release Management.** For the remainder of the Initial Term, Provider will:

(a) deploy each release that changes the authentication service or session handling to the non-production training environment at least ten (10) Business Days before deployment to the Production Environment, whether or not the release changes the user interface of Core Functions;

(b) not deploy any release to the Production Environment unless a tested rollback procedure that does not depend on reversing database schema changes is in place, or Client's operational / service level contact has approved the deployment in writing after being told that no such procedure exists; and

(c) include in the release notes delivered under Section 3.5 of the Service Level Schedule a statement of the rollback approach for each release.

**5.5 Wave 4 Monitoring.** During the hypercare periods for Wave 4A and Wave 4B under Statement of Work No. 001, including the Wave 4B go-live of Covered Locations 28 through 31 on the date of this Letter, Provider will assign a dedicated site reliability engineer to monitor the Production Environment during Clinic Operating Hours. Provider will also give Client's project manager a daily written summary of Production Environment health.

**5.6 Executive Sponsor.** Provider's Chief Technology Officer will act as executive sponsor for the commitments in this Section 5. Provider's Chief Technology Officer, or a delegate at the level of Vice President or above, will attend the steering committee meetings under Section 4.3(b) of Statement of Work No. 001 through Final Acceptance. After that, the same executive will attend the quarterly business reviews under Section 8.4 of the Order Form through the end of June 2027.

**5.7 Status Reporting.** Provider will report on the status of each commitment in this Section 5 in each Service Level Report until the commitment is complete, in the same section as the corrective action plan reporting required by Section 7.4 of the Service Level Schedule.

**5.8 Costs.** Provider will perform the commitments in this Section 5 at its own cost. They will not be charged to Client as Professional Services or otherwise.

## 6. ENHANCED REPORTING

**6.1 Weekly Availability Summary.** From the date of this Letter until December 31, 2026, Provider will deliver to Client's operational / service level contact, each Monday, a written summary of Production Environment performance for the preceding week. Each summary will show daily Availability, any Downtime with its cause, any Emergency Maintenance and the performance measures in Section 2.5 of the Service Level Schedule. The weekly summaries are for information only and do not replace the Service Level Reports.

**6.2 Monitoring Data.** Within ten (10) Business Days after the date of this Letter, Provider will give Client the underlying synthetic monitoring data for April, May and June 2026 retained under Section 2.3 of the Service Level Schedule, in a delimited text format with a description of each field.

**6.3 Status Page.** Provider will add to the status page maintained under Section 7.6 of the Service Level Schedule a history of incidents affecting Core Functions for the preceding ninety (90) days. Each entry will link to a summary of the relevant root cause analysis, redacted as necessary to protect Provider's security information.

## 7. CLIENT COOPERATION

**7.1 Maintenance Scheduling.** Client will reasonably cooperate with Provider in scheduling the database failover test in Section 5.1(b) and any other maintenance needed to carry out Section 5. This cooperation includes considering in good faith any request for a Maintenance Window outside those listed in Section 3.2 of the Service Level Schedule, provided that the proposed window falls entirely outside Clinic Operating Hours.

**7.2 Incident Reporting.** Client will continue to report Incidents in accordance with Section 5.8 of the Service Level Schedule. During the period covered by Section 6.1, Client's central systems team will also give Provider's Customer Success Manager a weekly summary of any clinic-reported Platform issues that were not logged through the support portal.

**7.3 No Additional Obligations.** Except as stated in this Section 7, this Letter does not impose any obligation on Client beyond those in the MSA, the Order Form, the Service Level Schedule and Statement of Work No. 001.

## 8. CONFIDENTIALITY

**8.1 Confidential Information.** This Letter, its terms and the information exchanged in connection with it, including the root cause analyses, monitoring data and remediation reports, are Confidential Information of the disclosing party under Section 8 of the MSA. Provider's root cause analyses and security architecture information are Provider's Confidential Information. Information about the effect of the Q2 2026 incidents on clinic operations and patient care is Client's Confidential Information.

**8.2 Permitted Disclosure.** Client may disclose this Letter and the information described in Section 8.1 to its Affiliates, its professional advisers, its auditors and its lenders and financing sources, in each case under Section 8.3 of the MSA. Client may also disclose it to the dental practices operating at the Covered Locations to the extent needed to explain the incidents and their effect on those practices.

## 9. GENERAL

**9.1 Relationship to the Agreement.** This Letter is entered into under the MSA. Except as expressly set out in this Letter, the MSA, the Order Form, the Service Level Schedule, the DPA and Statement of Work No. 001 remain unchanged and in full force and effect.

**9.2 No Admission.** Provider's grant of the Additional Credit and the Professional Services Credit, and its commitments in Section 5, are not an admission of liability beyond the obligations stated in the MSA and the Service Level Schedule.

**9.3 Notices.** Notices under this Letter will be given in accordance with Section 16.1 of the MSA. Weekly summaries, reports and other operational communications under Sections 5 and 6 may be delivered by email or through Provider's customer portal to the contacts designated in Section 1.1 of the Order Form.

**9.4 Governing Law and Forum.** This Letter is governed by Section 15 of the MSA.

**9.5 Counterparts and Electronic Signatures.** This Letter may be executed in counterparts and by electronic signature in accordance with Section 16.13 of the MSA.

**9.6 Effectiveness.** This Letter becomes effective when countersigned by Client.

Please confirm Client's agreement to the arrangements in this Letter by countersigning below and returning a copy to Provider's Legal Department at contracts@mibeir.com.

We regret the disruption the Q2 2026 incidents caused to Client's clinics and patients. We are committed to delivering the reliability the Covered Locations need for the rest of the subscription term.

Very truly yours,

**MIBEIR PRACTICE SYSTEMS, INC.**

By: ______________________________
Name: ____________________________
Title: _____________________________
Date: August 24, 2026

cc: Chief Technology Officer, Mibeir Practice Systems, Inc.
Vice President of Customer Operations, Mibeir Practice Systems, Inc.
Customer Success Manager (assigned to Client)

---

**ACKNOWLEDGED AND AGREED** as of the date first written above:

**KIMOUL DENTAL PARTNERS, LLC**

By: ______________________________
Name: ____________________________
Title: _____________________________
Date: _____________________________

---

## SCHEDULE 1: STATUS OF Q2 2026 CORRECTIVE ACTION PLANS AS OF AUGUST 24, 2026

| Ref. | Corrective Action Plan | Action | Responsible | Target Date | Status |
|---|---|---|---|---|---|
| CAP-2604-01 | April 2026 (database failover) | Update standby cluster configuration to match primary | Director, Database Engineering | April 24, 2026 | Complete |
| CAP-2604-02 | April 2026 (database failover) | Add capacity-change checklist step requiring standby validation | Director, Database Engineering | May 15, 2026 | Complete |
| CAP-2604-03 | April 2026 (database failover) | Automated configuration drift detection (see Section 5.1(a)) | Director, Database Engineering | October 31, 2026 | In progress |
| CAP-2605-01 | May 2026 (imaging storage tier) | Read-request throttling and additional storage-tier capacity | Director, Imaging Platform | May 20, 2026 | Complete |
| CAP-2605-02 | May 2026 (imaging storage tier) | Replace image caching service (see Section 5.2) | Director, Imaging Platform | September 30, 2026 | In progress |
| CAP-2605-03 | May 2026 (imaging storage tier) | Add high-concurrency image retrieval scenarios to release test suite | Director, Quality Engineering | July 31, 2026 | Complete |
| CAP-2606-01 | June 2026 (authentication service) | Renew expired intermediate certificate | Director, Site Reliability | June 16, 2026 | Complete |
| CAP-2606-02 | June 2026 (authentication service) | Full certificate inventory and automated expiry monitoring (see Section 5.3) | Director, Site Reliability | September 15, 2026 | In progress |
| CAP-2606-03 | June 2026 (authentication service) | Correct session-handling defect (release 26.6.3) | Director, Identity Services | June 30, 2026 | Complete |
| CAP-2606-04 | June 2026 (authentication service) | Rollback procedures independent of schema changes (see Section 5.4(b)) | Vice President, Engineering | October 15, 2026 | In progress |

## SCHEDULE 2: CREDIT SUMMARY

| Credit | Amount | Basis | Application |
|---|---|---|---|
| Service Credits: April 2026 | $3,430 | Section 4.1 of the Service Level Schedule (5% tier) | Section 5.8 of the MSA |
| Service Credits: May 2026 | $6,860 | Section 4.1 of the Service Level Schedule (10% tier) | Section 5.8 of the MSA |
| Service Credits: June 2026 | $6,860 | Section 4.1 of the Service Level Schedule (10% tier) | Section 5.8 of the MSA |
| Additional Credit | $34,300 | Section 4.2 of this Letter | Section 4.4 of this Letter |
| Professional Services Credit | $18,000 | Section 4.3 of this Letter | Section 4.3 of this Letter |
| **Total** | **$69,450** | | |