# STATEMENT OF WORK NO. 1

**KOGOULGATE PLATFORM DEPLOYMENT: SOURETH-OWNED AMPHITHEATERS**

This Statement of Work No. 1 (this "**Statement of Work**" or "**SOW**") is entered into as of February 9, 2026 (the "**SOW Effective Date**") by and between **KOGOUL SYSTEMS, INC.**, a Delaware corporation with its principal place of business at 1180 Avenue of the Americas, Suite 2200, New York, New York 10036 ("**Licensor**"), and **SOURETH LIVE ENTERTAINMENT, LLC**, a Delaware limited liability company with its principal place of business at 455 Commerce Street, Suite 900, Nashville, Tennessee 37219 ("**Licensee**").

This Statement of Work is issued under, references and is governed by the Software License Agreement between Licensor and Licensee dated February 2, 2026 (the "**Agreement**"). Upon execution by both Parties, this Statement of Work forms part of the Agreement in accordance with Section 2.2 of the Agreement.

## 1. DEFINITIONS

1.1 **Agreement Definitions.** Capitalized terms used but not defined in this Statement of Work have the meanings given to them in the Agreement or, where not defined in the Agreement, in the Service Level Schedule.

1.2 **SOW Definitions.** In this Statement of Work, the following terms have the meanings set out below:

"**Acceptance Criteria**" means the criteria set out in Section 6.2.

"**Acceptance Date**" means, for each Licensed Venue, the date on which the Platform is accepted for that Licensed Venue in accordance with Section 6.

"**Annual Subscription Fee**" has the meaning given in Section 4.1.

"**Contract Year**" means each successive period of twelve (12) months during the Subscription Term, the first of which begins on the Go-Live Date.

"**Cutover**" means, for each Licensed Venue, the transition of ticketing and access-control operations for Events at that Licensed Venue from Licensee's prior ticketing system to the Platform.

"**Implementation Fees**" has the meaning given in Section 4.3.

"**Licensee Project Manager**" and "**Licensor Project Manager**" have the meanings given in Section 9.1.

"**Non-Renewal Window**" means the thirty (30) day period ending one hundred twenty (120) days before the expiry of the then-current Subscription Term.

"**Project Plan**" means the implementation project plan described in Section 3.1.

"**Purchaser Fees**" has the meaning given in Section 10.1.

"**Renewal Term**" means each period of thirty-six (36) months for which the Subscription Term is renewed under Section 5.2.

"**Settlement Period**" means each calendar week beginning at 12:00 a.m. Eastern Time on Monday and ending at 11:59 p.m. Eastern Time on the following Sunday.

"**Settlement Statement**" has the meaning given in Section 10.3.

"**Venue Configuration**" means, for each Licensed Venue, the seating maps, price levels, inventory holds, entry plaza and gate assignments, scanning rules, box-office terminal settings and user roles configured in the Platform for that Licensed Venue.

## 2. LICENSED VENUES AND SCOPE

2.1 **Licensed Venues.** The Licensed Venues under this Statement of Work are the following four Soureth-owned amphitheaters:

| Licensed Venue | Location | Approximate Capacity | Entry Plazas |
|---|---|---|---|
| Calderwood Ridge Amphitheater | Franklin, Tennessee | 20,000 | 6 |
| Harlan Bluff Amphitheater | Asheville, North Carolina | 14,500 | 4 |
| Lakemont Pavilion | Greenville, South Carolina | 12,000 | 4 |
| Silverbrook Amphitheater | Huntsville, Alabama | 16,000 | 5 |

2.2 **Platform Modules.** Licensor shall make the following modules of the Platform available to Licensee for Events at the Licensed Venues during the Subscription Term:

(a) event setup and inventory management, including reserved seating, general admission, tiered pricing, holds and allocations;

(b) the purchaser-facing storefront, including on-sale queueing and presale code management;

(c) mobile ticket delivery, including rotating barcodes and ticket transfer;

(d) box-office and will-call transaction processing;

(e) access-control validation, including online validation and the offline validation mode described in Section 2.5 of the Service Level Schedule;

(f) credential management for artists, crew, staff, vendors and guests; and

(g) standard reporting and the reporting application programming interface described in the Documentation.

2.3 **Scope of Use.** Licensee shall use the Platform under this Statement of Work for ticketing and access control for Events at the Licensed Venues, in accordance with Section 3.1 of the Agreement.

2.4 **Additional Venues.** Licensee may request that additional venues be added as Licensed Venues by change order under Section 4.6 of the Agreement. Any additional venue, together with any associated Implementation Services and fees, shall be added only by a change order signed by both Parties.

## 3. IMPLEMENTATION SERVICES

3.1 **Project Plan.** Within ten (10) Business Days after the SOW Effective Date, Licensor shall deliver to Licensee a draft Project Plan setting out the tasks, dependencies, responsible persons and target dates for the Implementation Services. The Parties shall finalize the Project Plan within five (5) Business Days after delivery of the draft. The Project Plan shall be consistent with this Statement of Work, and the Licensor Project Manager shall keep it current and review it at each weekly project meeting under Section 4.2 of the Agreement.

3.2 **Go-Live Date.** The Go-Live Date under this Statement of Work is April 6, 2026. Licensor shall complete the Implementation Services so that the Platform is accepted for each Licensed Venue in accordance with Section 6 on or before the Go-Live Date.

3.3 **Implementation Services.** Licensor shall perform the following Implementation Services:

(a) **Discovery.** Conduct discovery workshops with Licensee's ticketing, box-office, venue operations and finance personnel to document Licensee's business requirements, existing ticketing processes and reporting needs.

(b) **Tenant Provisioning.** Provision a dedicated Licensee production tenant and a staging tenant on the Platform, and configure single sign-on integration with Licensee's identity provider.

(c) **Venue Configuration.** Build the Venue Configuration for each Licensed Venue, including digitizing seating maps from venue drawings supplied by Licensee and configuring entry plazas and gate assignments in accordance with the table in Section 2.1.

(d) **Data Migration.** Migrate from Licensee's prior ticketing system, in accordance with the data mapping agreed in the Project Plan: (i) all tickets sold for Events scheduled after the Cutover for each Licensed Venue; (ii) season ticket and subscription holder accounts; and (iii) purchaser account records for the thirty-six (36) months preceding the SOW Effective Date.

(e) **Integrations.** Configure integrations between the Platform and (i) Licensee's payment gateway and merchant accounts, (ii) Licensee's general ledger system, through a daily settlement file export, and (iii) Licensee's point-of-sale system for premium seating and parking add-ons, in each case as described in the Project Plan.

(f) **Scanning Equipment.** Supply, stage, configure and deliver the Scanning Equipment in accordance with Section 7.

(g) **Testing.** Conduct functional, integration and load testing of the Licensee production tenant and Venue Configurations, and support Licensee's acceptance testing under Section 6.

(h) **Training.** Deliver the training described in Section 3.4.

(i) **Cutover Support.** Provide on-site Cutover support at each Licensed Venue in accordance with Section 3.5.

3.4 **Training.** Licensor shall provide:

(a) four (4) administrator training sessions of not less than four (4) hours each for up to twelve (12) Licensee ticketing and box-office administrators, delivered by video conference;

(b) one (1) on-site gate and box-office training session at each Licensed Venue of not less than six (6) hours for Licensee's venue operations personnel and supervisors of third-party gate staff; and

(c) train-the-trainer materials, including quick-reference guides for gate staff, in electronic form that Licensee may reproduce for its internal training purposes.

3.5 **Cutover Support.** Licensor shall have not less than two (2) qualified implementation engineers on site at each Licensed Venue for the first Event held at that Licensed Venue on or after the Go-Live Date, from not less than three (3) hours before doors open until the end of ingress, and shall provide remote monitoring of the Licensee production tenant for the duration of that Event.

3.6 **Implementation Timeline.** The target milestones for the Implementation Services are as follows:

| Milestone | Target Date |
|---|---|
| Project kickoff | February 16, 2026 |
| Project Plan finalized | March 2, 2026 |
| Tenant provisioning and single sign-on complete | March 6, 2026 |
| Venue Configurations complete for all Licensed Venues | March 13, 2026 |
| Data migration complete (trial run) | March 18, 2026 |
| Scanning Equipment delivered to all Licensed Venues | March 20, 2026 |
| Acceptance testing begins | March 23, 2026 |
| Final data migration and Cutover | April 3, 2026 |
| Go-Live Date | April 6, 2026 |

3.7 **Delays.** If Licensor becomes aware that any milestone is likely to be delayed, it shall promptly notify the Licensee Project Manager in writing, stating the cause of the delay and the measures Licensor will take to recover the schedule. To the extent a delay results from Licensee's failure to perform a Licensee responsibility under Section 8, the affected target dates shall be extended by a period reasonably reflecting the delay.

## 4. FEES AND INVOICING

4.1 **Annual Subscription Fee.** In consideration of access to and use of the Platform at the Licensed Venues, Licensee shall pay Licensor Subscription Fees of $420,000 for each Contract Year (the "**Annual Subscription Fee**"). The Annual Subscription Fee includes access to all modules listed in Section 2.2, all Updates, standard support and on-call engineering support in accordance with Section 6 of the Agreement and the Service Level Schedule, and unlimited ticket volume for Events at the Licensed Venues.

4.2 **Invoicing of Subscription Fees.** Licensor shall invoice the Annual Subscription Fee annually in advance, on or after the Go-Live Date for the first Contract Year and on or after the first day of each subsequent Contract Year. Each invoice shall be payable in accordance with Section 7.2 of the Agreement.

4.3 **Implementation Fees.** Licensee shall pay Licensor fixed implementation fees of $96,000 for the Implementation Services described in Section 3, excluding Scanning Equipment (the "**Implementation Fees**"). Licensor shall invoice the Implementation Fees on the following milestones:

| Milestone | Percentage | Amount |
|---|---|---|
| Finalization of the Project Plan | 25% | $24,000 |
| Completion of Venue Configurations for all Licensed Venues | 25% | $24,000 |
| Acceptance of the Platform for all Licensed Venues | 50% | $48,000 |

4.4 **Scanning Equipment Fees.** Licensee shall pay the purchase price for the Scanning Equipment set out in Section 7.1. Licensor shall invoice the purchase price upon delivery of the Scanning Equipment to the Licensed Venues.

4.5 **Additional Services.** Professional services requested by Licensee that are outside the scope of this Statement of Work, including configuration of additional integrations or custom reports, shall be performed only under a change order and charged at the following rates, unless otherwise agreed in the change order:

| Role | Hourly Rate |
|---|---|
| Solutions Architect | $275 |
| Implementation Engineer | $225 |
| Project Manager | $195 |
| Trainer | $165 |

4.6 **Expenses.** Travel and out-of-pocket expenses for on-site Implementation Services, including the on-site training under Section 3.4(b) and Cutover support under Section 3.5, shall be reimbursed in accordance with Section 7.6 of the Agreement.

4.7 **Taxes.** All Fees under this Statement of Work are subject to Section 7.5 of the Agreement.

## 5. SUBSCRIPTION TERM

5.1 **Initial Subscription Term.** The initial Subscription Term under this Statement of Work is 36 months from the Go-Live Date.

5.2 **Renewal.** Upon expiry of the initial Subscription Term, the Subscription Term shall renew automatically for successive Renewal Terms unless Licensee gives Licensor written notice of non-renewal during the Non-Renewal Window. The Annual Subscription Fee shall apply during each Renewal Term unless the Parties agree otherwise in a written amendment to this Statement of Work.

5.3 **Notice of Non-Renewal.** Any notice of non-renewal under Section 5.2 shall be given in accordance with Section 18.1 of the Agreement and shall identify this Statement of Work.

5.4 **Effect of Expiry.** Upon expiry of the Subscription Term, Section 14.5 and Section 14.6 of the Agreement shall apply.

## 6. ACCEPTANCE

6.1 **Acceptance Testing.** Following Licensor's notice under Section 4.4 of the Agreement that the Platform is ready for acceptance testing for a Licensed Venue, Licensee shall conduct acceptance testing for that Licensed Venue in the staging tenant and, for the gate and box-office tests described in Section 6.2(d) through (f), on site at the Licensed Venue using the Scanning Equipment. Licensee shall complete its acceptance testing within ten (10) Business Days after receipt of Licensor's notice.

6.2 **Acceptance Criteria.** The Platform shall be accepted for a Licensed Venue when it satisfies each of the following criteria in all material respects:

(a) the Venue Configuration accurately reflects the seating map, price levels and entry plaza assignments for the Licensed Venue approved by Licensee;

(b) a test Event can be created, placed on sale through the storefront, sold through the storefront and box office, and settled through the daily settlement file export without error;

(c) migrated tickets, season ticket accounts and purchaser records reconcile to the data extract from Licensee's prior ticketing system, with an error rate not exceeding 0.1% of records, and all identified errors have been corrected;

(d) each unit of Scanning Equipment delivered to the Licensed Venue validates test tickets, including mobile tickets, transferred tickets and credentials, in online validation mode with a median validation time not exceeding one (1) second;

(e) the Scanning Equipment validates test tickets in offline validation mode against a locally cached manifest, and scan records captured in offline validation mode reconcile to the Platform upon reconnection;

(f) box-office terminals at the Licensed Venue complete sale, will-call release, exchange and refund transactions through Licensee's payment gateway; and

(g) the Licensee production tenant sustains a load test, conducted by Licensor and observed by Licensee, simulating an on-sale of not less than twenty-five thousand (25,000) concurrent purchasers without Downtime.

6.3 **Acceptance Notice.** Licensee shall notify Licensor in writing upon acceptance of the Platform for each Licensed Venue. If Licensee identifies a failure to satisfy the Acceptance Criteria, it shall notify Licensor in accordance with Section 4.4 of the Agreement, and Licensor shall correct the failure and resubmit the Platform for acceptance testing within five (5) Business Days after receipt of that notice. The acceptance procedure in this Section 6 shall then apply again to the resubmitted Platform.

6.4 **Use in Live Events.** Use of the Platform by Licensee for a live Event before the Acceptance Date for a Licensed Venue shall not by itself constitute acceptance.

## 7. SCANNING EQUIPMENT

7.1 **Equipment Supplied.** Licensor shall supply the following Scanning Equipment, which Licensee shall purchase:

| Item | Quantity | Unit Price | Total |
|---|---|---|---|
| Handheld scanner (rugged, Wi-Fi and LTE, with charging cradle) | 180 | $640 | $115,200 |
| Pedestal reader (mounted, with weatherproof housing) | 48 | $1,150 | $55,200 |
| Turnstile reader module | 24 | $1,400 | $33,600 |
| Box-office barcode and card terminal kit | 20 | $890 | $17,800 |
| Spare battery packs | 360 | $45 | $16,200 |
| **Total** | | | **$238,000** |

7.2 **Allocation.** Licensor shall deliver the Scanning Equipment to the Licensed Venues in the allocations set out in the Project Plan, in proportion to the number of entry plazas and box-office windows at each Licensed Venue.

7.3 **Configuration and Delivery.** Licensor shall deliver the Scanning Equipment configured for use with the Platform and the Licensee production tenant, with device-level encryption, remote lock and wipe capability and centrally managed software updates enabled in accordance with Section 5.10 of the Quality Agreement. Title to and risk in the Scanning Equipment shall pass in accordance with Section 4.5 of the Agreement.

7.4 **Hardware Warranty.** Licensor warrants that the Scanning Equipment will be free from material defects in materials and workmanship for twenty-four (24) months after delivery. During that period, Licensor shall ship a replacement unit within two (2) Business Days after receipt of a report of a defective unit through the Support Portal, and Licensee shall return the defective unit using the prepaid shipping label provided by Licensor. This warranty does not apply to damage caused by misuse, accident, unauthorized modification or exposure to conditions outside the operating specifications in the Documentation.

7.5 **Spare Pool.** Licensor shall maintain at its regional depot a pool of not less than ten (10) configured handheld scanners available for overnight shipment to any Licensed Venue to replace defective units during the warranty period.

## 8. LICENSEE RESPONSIBILITIES

8.1 **General.** In addition to its obligations under Section 5 of the Agreement, Licensee shall:

(a) provide venue drawings, seating charts and price structures for each Licensed Venue by the dates set out in the Project Plan;

(b) provide a complete data extract from its prior ticketing system in the format agreed in the Project Plan, and make available personnel with knowledge of that system to answer data mapping questions;

(c) provide credentials and technical contacts for its payment gateway, merchant accounts, identity provider, general ledger system and point-of-sale system as required for the integrations in Section 3.3(e);

(d) make each Licensed Venue available to Licensor personnel on reasonable notice for site surveys, Scanning Equipment installation, on-site training and acceptance testing;

(e) ensure that the network connectivity, electrical power, wireless infrastructure and physical gate configuration at each Licensed Venue meet the minimum specifications in the Documentation before acceptance testing begins at that Licensed Venue;

(f) review and approve or comment on Venue Configurations within five (5) Business Days after Licensor submits them for review; and

(g) make decisions reasonably required for the progress of the Implementation Services in a timely manner.

8.2 **Prior System.** Licensee shall be responsible for its contractual relationship with the provider of its prior ticketing system, including the timing of any termination of that relationship and any data export required from that provider.

8.3 **Gate Staffing.** Licensee shall be responsible for staffing the gates and box offices at the Licensed Venues and for ensuring that its personnel and the personnel of any third party engaged to staff gate or box-office functions are trained in the use of the Platform and the Scanning Equipment.

## 9. PROJECT GOVERNANCE

9.1 **Project Managers.** Each Party appoints the following as its project manager for this Statement of Work under Section 4.2 of the Agreement:

(a) for Licensor: its Senior Implementation Manager, Venue Solutions (the "**Licensor Project Manager**"); and

(b) for Licensee: its Director of Ticketing Operations (the "**Licensee Project Manager**").

Each Party may replace its project manager on written notice to the other, subject, in the case of Licensor, to Section 4.3 of the Agreement.

9.2 **Status Reporting.** During the implementation period, the Licensor Project Manager shall circulate a written status report not later than one (1) Business Day before each weekly project meeting, covering progress against the Project Plan, completed and upcoming tasks, open issues and risks, and any pending change requests.

9.3 **Post-Go-Live Governance.** After the Go-Live Date, the project managers shall meet monthly in accordance with Section 4.2 of the Agreement and Section 7.3 of the Service Level Schedule. Before the start of each outdoor season, the project managers shall jointly review the schedule of Events and major events at the Licensed Venues for the season.

9.4 **Lead Implementation Engineer.** Licensor shall designate a lead implementation engineer for this Statement of Work, whose identity shall be stated in the Project Plan, and Section 4.3 of the Agreement shall apply to any replacement of that individual.

## 10. PURCHASER FEES AND SETTLEMENT

10.1 **Purchaser Fees.** Licensee shall determine, in its sole discretion, the amount and structure of all service fees, facility fees, order processing fees and delivery fees charged to ticket purchasers for Events at the Licensed Venues ("**Purchaser Fees**"), and shall configure them in the Platform. Licensor shall not charge or add any fee or charge to ticket purchasers for Events at the Licensed Venues. All Purchaser Fees belong to Licensee.

10.2 **Payment Processing.** Ticket sales and Purchaser Fees for Events at the Licensed Venues shall be processed through Licensee's payment gateway and merchant accounts, and settlement funds shall be deposited directly by Licensee's acquiring bank to Licensee's designated accounts. Licensor shall not hold or receive ticket sale proceeds or Purchaser Fees.

10.3 **Settlement Statements.** Within two (2) Business Days after the end of each Settlement Period, the Platform shall make available to Licensee a settlement statement for each Licensed Venue showing, for that Settlement Period, gross ticket sales, Purchaser Fees, refunds, exchanges, chargebacks reported through the Platform and net sales, by Event and by sales channel (each, a "**Settlement Statement**"). Each Settlement Statement shall reconcile to the daily settlement file exports for the same period.

10.4 **Discrepancies.** If Licensee identifies a discrepancy between a Settlement Statement and its payment gateway or merchant account records, it may report the discrepancy through the Support Portal, and Licensor shall investigate and, where the discrepancy results from an error in the Platform, correct the Settlement Statement and the underlying records within five (5) Business Days.

10.5 **Event Settlement Reports.** Within one (1) Business Day after the scheduled end of each Event, the Platform shall make available an event settlement report showing tickets sold, comps issued, credentials issued, scans by entry plaza and no-show counts, in the format described in the Documentation.

## 11. GENERAL

11.1 **Governing Terms.** This Statement of Work is governed by the Agreement. Section 2.3 of the Agreement applies to any conflict or inconsistency between this Statement of Work and the other Contract Documents.

11.2 **Change Orders.** This Statement of Work may be amended only by a change order or amendment signed by authorized representatives of both Parties in accordance with Section 2.2 and Section 4.6 of the Agreement.

11.3 **Notices.** Notices under this Statement of Work shall be given in accordance with Section 18.1 of the Agreement. Operational communications between the project managers may be given by email.

11.4 **Confidentiality.** The pricing and commercial terms of this Statement of Work are Confidential Information of both Parties under Section 9 of the Agreement.

11.5 **Counterparts.** This Statement of Work may be executed in counterparts, each of which shall be deemed an original and all of which together shall constitute one instrument. Signatures delivered by electronic means shall be deemed original signatures for all purposes.

IN WITNESS WHEREOF, the Parties have caused this Statement of Work to be executed by their duly authorized representatives as of the SOW Effective Date.

**KOGOUL SYSTEMS, INC.**

By: ______________________________
Name: Danielle M. Varkoni
Title: Chief Revenue Officer
Date: February 9, 2026

**SOURETH LIVE ENTERTAINMENT, LLC**

By: ______________________________
Name: Marcus T. Ellery
Title: Chief Operating Officer
Date: February 9, 2026

---

## Annex A: Summary of Commercial Terms

| Item | Section | Term |
|---|---|---|
| Licensed Venues | 2.1 | Four Soureth-owned amphitheaters |
| Go-Live Date | 3.2 | April 6, 2026 |
| Annual Subscription Fee | 4.1 | $420,000 per Contract Year, invoiced annually in advance |
| Implementation Fees | 4.3 | $96,000, invoiced on milestones |
| Scanning Equipment | 7.1 | $238,000, invoiced on delivery |
| Initial Subscription Term | 5.1 | 36 months from the Go-Live Date |
| Renewal | 5.2 | Automatic, for successive Renewal Terms |
| Purchaser Fees | 10.1 | Set by and payable to Licensee |

## Annex B: Licensee Venue Operations Contacts

| Licensed Venue | Contact Role | Operational Email |
|---|---|---|
| Calderwood Ridge Amphitheater | General Manager | venueops@soureth.com |
| Harlan Bluff Amphitheater | General Manager | venueops@soureth.com |
| Lakemont Pavilion | General Manager | venueops@soureth.com |
| Silverbrook Amphitheater | General Manager | venueops@soureth.com |

Licensee may update these contacts through the Support Portal in accordance with Section 3.5 of the Service Level Schedule.