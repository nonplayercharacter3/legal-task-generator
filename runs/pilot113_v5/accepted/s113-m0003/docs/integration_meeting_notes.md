# INTEGRATION PLANNING MEETING: NOTES

**Project Gavel: Acquisition of the Brousaiv Auto Auction Business**

| | |
|---|---|
| **Date** | March 26, 2026 |
| **Time** | 10:00 a.m. to 12:40 p.m. Eastern Time |
| **Location** | Auction Facility, New Castle, Delaware (second-floor conference room), with video link for remote attendees |
| **Prepared by** | Integration Management Office, Tomart Remarketing Group, Inc. |
| **Circulation** | Attendees listed in Section 1. Not for distribution to consignors, buyers or employees of the Business generally (see APA Section 6.7). |
| **Status** | Working notes. Draft for attendee comment by April 1, 2026. |

---

## 1. ATTENDEES

**For Tomart Remarketing Group, Inc. ("Buyer")**

- Integration Lead (chair)
- Vice President, Digital Remarketing
- Director of Auction Operations, Mid-Atlantic Region
- Director of Human Resources
- Manager, Title and Registration Services
- Corporate Counsel (Transactions)
- IT Infrastructure Manager (remote)
- Integration analyst (note-taker)

**For Brousaiv Auto Auction, LLC ("Seller")**

- Managing Member
- Director of Simulcast Operations
- Controller
- Settlement Manager
- Title Office Supervisor (attended for Item 6 only)

**Apologies:** Buyer's Vice President, Fleet and Lender Accounts (update to be provided separately on fleet account communications).

---

## 2. PURPOSE AND BACKGROUND

2.1 This was the first joint integration planning meeting since the Parties signed the Side Letter dated March 20, 2026. Its purpose was to:

(a) agree on workstreams, owners and target dates for the operational transition of the Business to Buyer at Closing;

(b) start preparing the Platform Transition Plan required by Section 4.1 of the Side Letter, which must be agreed in writing by April 10, 2026; and

(c) set up a regular reporting rhythm for the period before Closing.

2.2 Capitalized terms used in these notes have the meanings given in the Asset Purchase Agreement dated February 9, 2026 between Buyer and Seller (the "**APA**") or in the Side Letter.

2.3 The Integration Lead reminded attendees that these notes record operational planning only. Any matter that would require a change to the Transaction Documents goes to the Parties' respective counsel and is not decided in the integration workstreams. Corporate Counsel confirmed that no item on today's agenda calls for any such change.

2.4 The Integration Lead also reminded attendees that, until Closing, Seller continues to operate the Business in the ordinary course under APA Section 6.1. Buyer personnel attending the Auction Facility should comply with Seller's site rules and must not direct Seller staff.

---

## 3. TIMETABLE AND GOVERNANCE

3.1 **Working assumption on timing.** For planning purposes only, the workstreams will work toward a Closing in the second half of May 2026. Corporate Counsel noted that the actual Closing Date depends on satisfaction of the conditions in Article 7 of the APA, and that Closing takes place on the third Business Day after those conditions are satisfied or waived (APA Section 3.1). Workstream plans should therefore be written against "Closing Date" and "Closing Date minus X Business Days" rather than fixed calendar dates wherever possible.

3.2 **Key planning milestones** (all subject to the actual Closing Date):

| Milestone | Reference | Planning target |
|---|---|---|
| Platform Transition Plan agreed in writing | Side Letter §4.1 | April 10, 2026 |
| Two Scheduled Sales observed from simulcast control room | Side Letter §4.2 | Weeks of April 13 and April 20, 2026 |
| Integration test sale (outside a Scheduled Sale) | Side Letter §4.2 | Week of April 27, 2026 |
| Simulcast software freeze begins | Side Letter §4.3 | Closing Date minus 10 Business Days |
| Buyer employment offers issued | APA §6.5(a) | No later than Closing Date minus 10 Business Days |
| Joint dealer announcement distributed | Side Letter §5.1 | No earlier than Closing Date minus 10 Business Days |
| Names of Seller title personnel provided to Buyer | Side Letter §7.1 | No later than Closing Date minus 5 Business Days |
| Closing Statement delivered | APA §2.6(b) | No later than Closing Date minus 3 Business Days |
| Seller wire account designated | APA §2.7(c) | No later than Closing Date minus 2 Business Days |
| Simulcast Platform administrative credentials delivered | APA §6.12 | Closing Date |
| Seller name change filed | APA §11.2 | Within 30 days after Closing Date |
| Title office transition period ends | APA §11.3 / Side Letter §7.1 | No more than 90 days after Closing Date |

3.3 **Meeting cadence.** The full integration group will meet every other Thursday at 10:00 a.m. Eastern Time until Closing. Workstream leads will meet weekly. A daily 15-minute stand-up will run during the ten Business Days before Closing and the first ten Business Days after it.

3.4 **Workstream owners.**

| Workstream | Buyer lead | Seller lead |
|---|---|---|
| Simulcast Platform and IT | VP, Digital Remarketing | Director of Simulcast Operations |
| Lane operations and sale calendar | Director of Auction Operations | Managing Member |
| Settlement, accounting and Closing Statement | Integration Lead (with Buyer finance) | Controller / Settlement Manager |
| Title office | Manager, Title and Registration Services | Title Office Supervisor |
| People and HR | Director of Human Resources | Managing Member |
| Dealer communications | VP, Digital Remarketing (with Buyer marketing) | Managing Member |
| Facility, insurance and vendors | Integration Lead | Controller |

3.5 **Information requests.** All Buyer information requests will go through the Integration Lead to Seller's Managing Member, so that requests are tracked and Seller staff are not approached directly outside the agreed channels. The Managing Member confirmed that the Director of Simulcast Operations, the Controller and the Settlement Manager may deal directly with their Buyer counterparts on their workstreams.

---

## 4. SIMULCAST PLATFORM TRANSITION

4.1 **Overview.** The Director of Simulcast Operations gave an overview of the current platform architecture:

- the bidding application and bidder portal run on a single cloud hosting account, with a separate content delivery and streaming account for lane video;
- the mobile applications are published under Seller's developer accounts with the two major application stores;
- domain names, including the "Brousaiv Live" domain, are held at one registrar under Seller's account;
- in-lane camera, audio and streaming hardware is installed in all lanes, with encoders and two on-premises servers in the simulcast control room; and
- source code sits in a private repository under Seller's organization account. Deployment is handled by a small internal team supported by one outside contractor.

4.2 **Platform Transition Plan.** The group agreed an outline structure for the Platform Transition Plan, following the five headings in Side Letter Section 4.1:

(a) *Account transfers.* For the hosting, streaming, registrar and application store accounts, the Director of Simulcast Operations will prepare a list of each account, its current owner of record, the provider's transfer procedure and expected lead time. Application store transfers are expected to take the longest. The Buyer IT Infrastructure Manager will confirm that Buyer's receiving accounts are set up and verified with each provider by April 17, 2026. Corporate Counsel noted that any provider transfer fees for accounts included in the Purchased Assets fall to Seller under Side Letter Section 4.4. The Controller acknowledged this.

(b) *Credentials and documentation.* Seller will prepare a credentials register (in a format that does not show live passwords until Closing), the repository structure, build and deployment runbooks and network diagrams. Under APA Section 6.12, live administrative credentials will be delivered at Closing through a password manager transfer agreed between the two IT teams.

(c) *Bidder data migration.* Buyer's privacy team will review the bidder database fields and the existing bidder terms of use. They will confirm the lawful basis for the migration and whether any updated notice to registered bidders is required. The VP, Digital Remarketing asked that any notice be aligned with the joint dealer announcement (see Section 8) so that bidders do not receive two separate communications.

(d) *Integration testing.* Buyer's payment, settlement and title-tracking integrations will be tested in Buyer's integration environment. The test sale under Side Letter Section 4.2 will be the final end-to-end rehearsal.

(e) *Outage protocol.* The existing Seller outage protocol will be used as the base document. Buyer will add escalation contacts and a decision tree for moving a sale to lane-only if streaming is lost.

4.3 **Observation of Scheduled Sales.** The Managing Member confirmed that Buyer's technical personnel may observe two Scheduled Sales from the simulcast control room on dates to be agreed, with a maximum of three Buyer personnel present at a time. Buyer personnel will sign in at reception, wear visitor badges, and follow the control room instructions of the Director of Simulcast Operations. They will not interact with bidders, auctioneers or block clerks during the sale.

4.4 **Test sale.** The group discussed holding the test sale on a non-sale weekday afternoon, using a small set of dummy vehicle records and test bidder accounts set up by Buyer. No real vehicles or real bidder accounts will be used. The Director of Simulcast Operations will confirm a date once the integration environment is ready.

4.5 **Freeze period.** The group noted the freeze on new software releases, hosting or registrar changes and changes to bidder authentication or payment settlement during the ten Business Days before the anticipated Closing Date (Side Letter Section 4.3). Security patches remain permitted. The Director of Simulcast Operations confirmed that the next planned feature release (an updated condition report viewer) is scheduled for the week of April 20, 2026, well before the freeze. No other releases are planned before Closing.

4.6 **Lane hardware inventory.** The Buyer IT Infrastructure Manager asked for an asset-tagged inventory of the in-lane camera, audio and streaming hardware and the control room servers, to tie into Schedule 2.1(a) to the APA. The Director of Simulcast Operations will provide it from Seller's fixed asset register.

4.7 **Outside contractor.** The Director of Simulcast Operations raised the possibility that Buyer may want continued support from Seller's outside development contractor for a period after Closing. The VP, Digital Remarketing said Buyer will decide this as part of its own vendor review and will, if appropriate, contract directly with the contractor. No commitment was made at the meeting.

---

## 5. LANE OPERATIONS AND SALE CALENDAR

5.1 **Sale calendar.** The Managing Member circulated the published sale calendar through June 2026. It shows the regular weekly dealer consignment sale, the bi-weekly fleet and lease sale, and the monthly specialty sale (heavy-duty and commercial vehicles). Online-only sales run on the days between them. The group agreed that the Closing Date should, if possible, not fall on a regular weekly sale day. Corporate Counsel will flag this to deal counsel so it can be considered when the Closing Date is fixed.

5.2 **No change to sale formats before Closing.** Buyer confirmed it does not intend to propose any change to sale formats, fee schedules or the published arbitration policy before Closing. Changes after Closing will be phased in and announced to consignors and buyers with reasonable notice.

5.3 **Reconditioning bays.** The Director of Auction Operations toured the reconditioning bays after the meeting. He asked for:

(a) the current reconditioning menu and pricing;

(b) the paint booth maintenance log and the most recent inspection report;

(c) the hazardous materials storage and disposal procedures and the waste hauler's contact details; and

(d) the parts inventory listing.

The Controller will provide items (a) to (d) through the data room.

5.4 **Transport and lot services.** The Managing Member confirmed that the vehicle transport and lot-services agreements listed in folder 4.6 of the data room are current. He is not aware of any vendor planning to change terms because of the transaction. Buyer's procurement team will introduce itself to these vendors only after the joint announcement, and only in coordination with the Managing Member.

5.5 **Weekly operating data.** Under APA Section 6.2, Seller will keep providing the weekly sale volume and conversion report each Monday, by sale channel. The Director of Auction Operations asked that the report also show the number of no-sales re-run at the next sale. The Managing Member agreed.

---

## 6. TITLE OFFICE TRANSITION

6.1 **Current process.** The Title Office Supervisor described the current process. Titles are received from consignors and floor-plan lenders and logged against the vehicle record in the Simulcast Platform. They are then checked for reassignment space and lien release, and released to buyers on receipt of payment. Most out-of-state titles involve an electronic lien and title process, with paper titles for the rest.

6.2 **Segregation of records.** Under Side Letter Section 7.2, Seller will separate the title files for vehicles sold before Closing from those for vehicles held on consignment for future sales, and will label them clearly. The Title Office Supervisor proposed using the existing color-coded folder system, with a separate locked cabinet for pre-Closing sales. Buyer's Manager, Title and Registration Services agreed. The electronic files will be separated by a flag in the platform. The Director of Simulcast Operations will confirm whether this can be done without a code change. If a code change is needed, it must be deployed before the freeze period.

6.3 **Undelivered titles index.** Seller will provide the index of undelivered titles required by Side Letter Section 7.2 as of the Business Day before the Closing Date. A trial index will be run as of April 30, 2026 so that both teams can check the format.

6.4 **Post-Closing Seller access.** Under APA Section 11.3, Seller remains responsible for delivering titles for vehicles sold before Closing and may use the title office for a transition period of not more than 90 days after the Closing Date. The Managing Member expects to designate two of the current title clerks under Side Letter Section 7.1. He will provide their names no later than five Business Days before the Closing Date. Buyer's Manager, Title and Registration Services will arrange desk space, building access cards limited to the title office and common areas, and read-only platform access limited to pre-Closing sale records.

6.5 **Site policies.** Buyer will provide its visitor safety, security and confidentiality policies to the Managing Member two weeks before Closing so that the designated title personnel can review them before they start working on site after Closing (Side Letter Section 7.3).

---

## 7. ARBITRATION CLAIM REPORTING

7.1 **Weekly report.** The Settlement Manager confirmed that the first weekly Arbitration Claim report under Side Letter Section 6.1 was delivered on March 24, 2026, covering the week ended March 22, 2026. Reports will continue to be delivered no later than the second Business Day of each week.

7.2 **Format.** The Integration Lead asked for the report to be delivered as a spreadsheet as well as a PDF, so that Buyer can track claims over time. The Settlement Manager agreed. The report will keep the fields listed in Side Letter Section 6.1: VIN, sale date, claimant, nature of claim, amount claimed, status, and any amount paid, credited or charged back.

7.3 **Material claim notices.** The group noted the two-Business-Day notice requirement in Side Letter Section 6.2 for claims over $10,000, odometer discrepancy claims, and Governmental Authority inquiries about title delivery or odometer disclosure. Notices will go to Buyer's Corporate Counsel by email, with a copy to the Integration Lead. The Settlement Manager confirmed that no notice-triggering claim has been received since March 20, 2026.

7.4 **Policy unchanged.** The Managing Member confirmed that the published arbitration policy will not be amended before Closing (Side Letter Section 6.3).

---

## 8. DEALER AND BUYER COMMUNICATIONS

8.1 **Joint announcement.** The VP, Digital Remarketing reported that Buyer's marketing team has prepared a first draft of the joint announcement to registered consignors and buyers. The draft will go to the Managing Member by March 31, 2026 for comment. Under APA Section 6.7 and Side Letter Section 5.1, no announcement will be distributed without both Parties' prior written approval. The current plan is to distribute it no earlier than ten Business Days before the anticipated Closing Date.

8.2 **Content principles.** The group agreed the following principles for the announcement and related materials:

- emphasize continuity: same facility, same sale days, same staff, same simulcast access during the transition;
- make no statements about fees, sale formats or policy changes after Closing;
- make no statements about any individual employee's future role beyond what has been agreed with that employee and approved by both Parties;
- direct questions to a single shared mailbox that both Parties monitor until Closing; and
- refer to the Business as "Brousaiv Auto Auction, a Tomart Remarketing company" for the post-Closing period. Buyer acquires the trade names under APA Section 2.1(d).

8.3 **Key account meetings.** Under Side Letter Section 5.2, Buyer would like to attend meetings, arranged by Seller, with up to ten consignors from Schedule 4.7(a) to the APA before the announcement. The Managing Member agreed in principle and will propose a list and dates. A Seller representative will attend each meeting, and discussion will be limited to the continuity of the Auction's services after Closing. Buyer will put each request in writing so that Seller's consent is recorded.

8.4 **Bidder notice.** See Section 4.2(c). Any bidder notice about the platform will be coordinated with the announcement.

8.5 **Website and social media.** No changes to Seller's website, social media accounts or mobile application listings will be made before Closing. Buyer will prepare updated website footer text and application store listing text, to go live on the Closing Date after Closing has occurred.

---

## 9. PEOPLE AND HR

9.1 **Process.** The Director of Human Resources outlined the employee transition process under APA Section 6.5. Buyer will issue offers of employment, effective as of Closing, to the employees on Schedule 4.8 whom it elects to employ. Offers will be issued no later than ten Business Days before the Closing Date. Buyer expects to make offers to substantially all employees of the Business.

9.2 **Joint communications.** Under Side Letter Section 5.3, communications to employees about the transaction and the offer process will be made jointly, in a form agreed in writing. The Director of Human Resources and the Managing Member will prepare:

(a) a short all-staff briefing script, to be delivered on the day of the joint announcement;

(b) a frequently asked questions document covering pay dates, benefits enrollment, paid time off and the first day of employment with Buyer; and

(c) a schedule of small-group sessions by department (lanes, reconditioning, title office, simulcast and administration).

9.3 **Payroll and benefits.** The Director of Human Resources confirmed that Buyer will onboard Transferred Employees to its own payroll and benefit plans from the Closing Date. Under APA Section 6.5(b), Seller will pay all wages, commissions, bonuses and accrued but unused paid time off earned through the Closing Date. The Controller asked for Buyer's onboarding document checklist (I-9, tax withholding forms and direct deposit forms) so that Seller can help collect forms during the offer period. Buyer will provide it.

9.4 **Licensed auctioneers.** The Director of Auction Operations asked for a list of all licensed auctioneers and ringmen who work Seller's sales, including independent contractor auctioneers, with license numbers and expiry dates. The Managing Member will provide it. Buyer will separately review its own arrangements for any independent contractor auctioneers it wishes to engage after Closing.

9.5 **No contact.** The Integration Lead reminded Buyer attendees not to discuss individual terms of employment with any Seller employee before offers are issued through the agreed process.

---

## 10. SETTLEMENT, ACCOUNTING AND CLOSING MECHANICS

10.1 **Closing Statement preparation.** The Controller walked through how Seller plans to prepare the Closing Statement under APA Section 2.6(b). The statement will be produced from the settlement module of the Simulcast Platform by VIN, consignor, sale date and gross sale price, with the sell fees and other charges deducted under the applicable consignor agreements. The Integration Lead asked for a dry run using a recent five-Business-Day period so that Buyer finance can become familiar with the output before the live statement is delivered. The Controller agreed to provide a dry run for the five Business Days ending April 17, 2026.

10.2 **Access.** Under APA Section 2.6(b) and Side Letter Section 3.5, Seller will make the Controller and the Settlement Manager reasonably available to Buyer finance. A standing 30-minute call will be held each Wednesday from mid-April.

10.3 **Funds flow.** Corporate Counsel noted that deal counsel will prepare the funds flow memorandum. It will cover the deposit to the Escrow Agent, payoff amounts under Section 2.7(b), and the payment to Seller under Section 2.7(c). Integration workstreams do not need to take any action on the funds flow, other than finance confirming Buyer's internal wire approvals.

10.4 **Bank accounts and receipts after Closing.** Buyer's treasury team will open a new operating account and a new consignor settlement account for the Business before Closing. Seller's existing accounts, including the consignor trust or custodial account, are Excluded Assets (APA Section 2.2(a)). The Controller confirmed Seller will keep its accounts open after Closing to collect pre-Closing receivables and complete pre-Closing settlements. Under APA Section 6.11, each Party will promptly remit any misdirected receipts to the other. The group agreed on a weekly reconciliation call for the first eight weeks after Closing to identify and return misdirected payments.

10.5 **Buyer-side settlement terms.** Buyer's settlement terms for vehicles sold after Closing will follow the Auction's published settlement terms. Buyer will notify consignors and buyers of any change separately, with reasonable advance notice.

---

## 11. FACILITY, INSURANCE AND VENDORS

11.1 **Facility Lease.** Corporate Counsel reported that the landlord consent to assignment and the estoppel certificate (APA Sections 3.2(d) and 7.2(g)) are being handled by deal counsel. The integration group needs only to make sure the facilities team has the landlord's property management contacts for post-Closing maintenance requests. The Controller will provide them.

11.2 **Insurance.** The Controller confirmed that Seller's property, garage-keepers, general liability and cyber liability policies remain in force and will be maintained until Closing (Side Letter Section 8.1). Buyer's risk management team is arranging Buyer's own coverage for the Business to bind from the Closing Date. A copy of the current garage-keepers policy declarations page was requested to help Buyer set coverage limits. Under Side Letter Section 8.2, Seller will notify Buyer within two Business Days of any casualty or any simulcast outage lasting more than four hours. None has occurred since March 20, 2026.

11.3 **Utilities and services.** Buyer will arrange for utilities, telecommunications, waste hauling and security services to be transferred into Buyer's name or replaced effective as of the Closing Date. The Controller will provide a list of current providers, account numbers and billing cycles by April 3, 2026 so that meter readings and final bills can be arranged.

11.4 **Supply agreements.** The reconditioning parts and paint materials supply agreements listed in folder 4.5 of the data room are Assigned Contracts. Buyer's procurement team will confirm the delivery and invoicing contacts with each supplier after the joint announcement.

---

## 12. BRANDING AND NAME CHANGE

12.1 Buyer will continue to operate under the "Brousaiv Auto Auction" and "Brousaiv Live" names after Closing, with the "a Tomart Remarketing company" descriptor (see Section 8.2). Lane signage, staff uniforms and printed forms will be updated over the six months after Closing.

12.2 The Managing Member confirmed that Seller is aware of its obligation under APA Section 11.2 to change its legal name within 30 days after the Closing Date. Seller's counsel will prepare the certificate of amendment before Closing so it can be filed promptly.

12.3 Seller's existing email addresses on the Business domain will be preserved and transferred with the domain. The Director of Simulcast Operations and the Buyer IT Infrastructure Manager will agree on an approach for Seller's post-Closing correspondence, for example a forwarding arrangement for the Managing Member's and the Controller's mailboxes, for a limited period.

---

## 13. ACTION ITEMS

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Circulate draft notes for comment | Integration analyst (Buyer) | March 27, 2026 |
| 2 | List of platform accounts, owners of record and transfer procedures | Director of Simulcast Operations (Seller) | April 2, 2026 |
| 3 | Set up and verify Buyer receiving accounts with each provider | IT Infrastructure Manager (Buyer) | April 17, 2026 |
| 4 | First full draft of Platform Transition Plan | VP, Digital Remarketing (Buyer) with Director of Simulcast Operations (Seller) | April 6, 2026 |
| 5 | Platform Transition Plan agreed in writing | Both Parties | April 10, 2026 |
| 6 | Asset-tagged inventory of lane and control room hardware | Director of Simulcast Operations (Seller) | April 3, 2026 |
| 7 | Propose dates for two observed Scheduled Sales and the test sale | Director of Simulcast Operations (Seller) | April 2, 2026 |
| 8 | Privacy review of bidder data migration | VP, Digital Remarketing (Buyer) | April 8, 2026 |
| 9 | Reconditioning menu, paint booth log, hazmat procedures and parts listing to data room | Controller (Seller) | April 3, 2026 |
| 10 | Add re-run no-sales to weekly volume report | Managing Member (Seller) | From report of April 6, 2026 |
| 11 | Confirm whether pre-Closing title flag requires a code change | Director of Simulcast Operations (Seller) | April 2, 2026 |
| 12 | Trial undelivered titles index as of April 30, 2026 | Title Office Supervisor (Seller) | May 4, 2026 |
| 13 | Arbitration Claim report also delivered in spreadsheet format | Settlement Manager (Seller) | From next weekly report |
| 14 | First draft joint announcement to Managing Member | VP, Digital Remarketing (Buyer) | March 31, 2026 |
| 15 | Proposed list and dates for key account meetings | Managing Member (Seller) | April 9, 2026 |
| 16 | Employee briefing script, FAQ and session schedule | Director of Human Resources (Buyer) with Managing Member (Seller) | April 16, 2026 |
| 17 | Onboarding document checklist to Controller | Director of Human Resources (Buyer) | April 2, 2026 |
| 18 | List of licensed auctioneers and ringmen with license details | Managing Member (Seller) | April 3, 2026 |
| 19 | Dry run of Closing Statement output (five Business Days ending April 17, 2026) | Controller (Seller) | April 22, 2026 |
| 20 | Open Buyer operating and settlement accounts for the Business | Buyer treasury | May 1, 2026 |
| 21 | Landlord property management contacts to Buyer facilities team | Controller (Seller) | April 3, 2026 |
| 22 | Garage-keepers policy declarations page to Buyer risk management | Controller (Seller) | April 3, 2026 |
| 23 | Utilities and service provider list with account numbers | Controller (Seller) | April 3, 2026 |
| 24 | Flag preferred non-sale-day Closing to deal counsel | Corporate Counsel (Buyer) | March 27, 2026 |
| 25 | Buyer site policies to Managing Member for title personnel | Manager, Title and Registration Services (Buyer) | Closing Date minus 10 Business Days |

---

## 14. NEXT MEETING

14.1 The next full integration meeting will be held on **Thursday, April 9, 2026 at 10:00 a.m. Eastern Time**, at the Auction Facility with video link. The agenda will include:

(a) review of the final draft Platform Transition Plan before sign-off on April 10, 2026;

(b) comments on the draft joint announcement;

(c) people workstream update; and

(d) status of open action items.

14.2 Attendees should send any comments on these notes to the Integration Lead by April 1, 2026. If none are received, the notes will be treated as final for workstream tracking purposes.

---

*Prepared by the Integration Management Office, Tomart Remarketing Group, Inc. Confidential. Subject to the confidentiality obligations in APA Section 6.6 and Side Letter Section 9.2.*