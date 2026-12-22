# ZOUVIRT VERTICAL SERVICES, LLC

## Glairain Integration: Weekly Service Coordinator Meeting No. 6

**Meeting Notes**

| | |
|---|---|
| **Date** | Thursday, November 12, 2026 |
| **Time** | 9:00 a.m. – 10:40 a.m. Eastern Time |
| **Location** | Conference Room B, 410 River Street, Hackensack, New Jersey (Hackensack Facility), with video link to 1200 Summer Street, Stamford, Connecticut |
| **Meeting type** | Weekly Service Coordinator meeting under Section 6.1 of the Transition Services Agreement |
| **Prepared by** | Integration Management Office (IMO), Zouvirt Vertical Services, LLC |
| **Circulation** | Attendees; Celeste Vardanian (CEO); Integration workstream leads |
| **Status** | Final, incorporating comments from M. Glairain received November 13, 2026 |

---

## 1. Attendees

**Zouvirt Vertical Services, LLC ("Zouvirt" or "Buyer")**

- Renata Okonkwo-Hale, Vice President of Field Operations (Buyer Service Coordinator; chair)
- Tomas R. Achterberg, Chief Financial Officer (joined for Items 5 and 6)
- Desmond Ferreira, Director of Information Technology
- Alana Brightman-Ruiz, Dispatch Manager
- Kevin Osei, Fleet and Facilities Manager
- Priscilla Dunmore, Integration Program Manager (IMO; note-taker)

**Glairain Elevator Company, Inc. ("Glairain" or "Seller")**

- Martin D. Glairain, President (Seller Service Coordinator)
- Joanna Glairain-Price, Treasurer (for Item 5)
- Hal Stuyvesant, Senior Engineer, Corvane Software Group, LLC (Seller's IT contractor, for Item 4)

**Apologies:** Celeste Vardanian (sent comments in advance on Item 8)

---

## 2. Purpose and Format

2.1 This is the sixth weekly Service Coordinator meeting since the Closing on September 30, 2026. Section 6.1 of the Transition Services Agreement (the "**TSA**") requires the Service Coordinators to meet at least weekly during the first sixty (60) days of the Term and at least every two weeks after that. The meeting reviews the performance of the Services and progress against the Migration Plan.

2.2 The IMO noted that the weekly cadence ends with the meeting scheduled for November 26, 2026. R. Okonkwo-Hale and M. Glairain agreed to move to a fortnightly schedule after that date, with the first fortnightly meeting on Thursday, December 10, 2026. Either Service Coordinator may call an additional meeting on one Business Day's notice if a cutover issue arises.

2.3 Capitalized terms used in these notes and not defined have the meanings given in the Asset Purchase Agreement dated as of September 30, 2026 (the "**APA**") or in the TSA, as applicable.

---

## 3. Review of Prior Action Items

| Ref. | Action item (from Meeting No. 5, November 5, 2026) | Owner | Status |
|---|---|---|---|
| 5-01 | Confirm carrier port date for the main service line and the toll-free line | D. Ferreira / M. Glairain | **Closed.** Both lines ported November 10, 2026. See Item 4.2. |
| 5-02 | Provide Corvane database export schedule for the LiftLog production database | H. Stuyvesant | **Closed.** Schedule circulated November 9, 2026. |
| 5-03 | Deliver replacement data plate for Edison Lift L-2 | R. Okonkwo-Hale | **Open.** Plate received November 11; installation scheduled November 13. See Item 7.2. |
| 5-04 | Circulate updated list of outstanding customer consents (Annex 4.3) | M. Glairain | **Closed.** List circulated November 10, 2026. See Item 8. |
| 5-05 | Obtain second quote for Vehicle re-marking | K. Osei | **Closed.** See Item 6.3. |
| 5-06 | Confirm floor-load rating for north warehouse bay racking removal | K. Osei / M. Glairain | **Open.** Glairain's landlord contact has been asked; response expected by November 18. |

---

## 4. Customer Lines, Call Routing and Dispatch Systems

### 4.1 Emergency and entrapment call routing

4.1.1 A. Brightman-Ruiz reported that all entrapment and emergency calls on the Customer Lines continue to route to Buyer's on-call dispatcher 24 hours a day, seven days a week, using the routing protocol in Part 1 of Schedule A to the TSA. In the week ended November 8, 2026 there were 11 entrapment calls. The average time from call answer to mechanic dispatch was 6 minutes, against a pre-Closing average of 7 minutes on Glairain's historical reports. No call was dropped or misrouted.

4.1.2 M. Glairain confirmed that Glairain has made no change to the Tellona Communications, Inc. routing and IVR configuration since the Effective Date. Section 3.2 of the TSA requires Buyer's prior written consent to any such change.

4.1.3 There were no service interruptions in the period requiring notice under Section 3.3 of the TSA.

### 4.2 Porting of Customer Lines

4.2.1 D. Ferreira reported the following porting status under the Migration Plan adopted by the Service Coordinators on October 20, 2026:

| Customer Line | Number | Status |
|---|---|---|
| Main service line | (201) 555-0140 | Ported to Zouvirt carrier account November 10, 2026 |
| Toll-free service line | (800) 555-0177 | Ported to Zouvirt carrier account November 10, 2026 |
| 24-hour emergency and entrapment line | (201) 555-0141 | Port scheduled for 2:00 a.m., Wednesday, November 18, 2026 |
| Fax | (201) 555-0149 | Deferred. See 4.2.3. |

4.2.2 For the emergency line, the carrier will keep call forwarding to Buyer's on-call dispatcher in place during the port window. D. Ferreira and A. Brightman-Ruiz will run test calls immediately after the port and before 3:00 a.m. M. Glairain agreed that a Glairain administrator will be available by mobile telephone during the window to execute any further letter of authorization the carrier requests.

4.2.3 Approximately 30 customers, mainly property managers and municipal accounts, still send work authorizations and inspection reports by fax. Buyer will keep the fax line on Glairain's carrier account for the time being. Glairain will forward incoming faxes to the dispatch inbox under the existing arrangement. The port of the fax line will be revisited at the December 10 meeting.

### 4.3 Dispatch Systems migration

4.3.1 H. Stuyvesant and D. Ferreira reviewed progress on the Migration of the LiftLog platform, the Glairain Customer Portal and the Technician Mobile Application back end to Buyer's hosted environment:

- **Environment build.** Buyer's hosted environment (production and staging) is built and patched. Network connectivity between the Hackensack Facility server room and the hosted environment was established on November 6, 2026.
- **Database exports.** Corvane completed a full trial export of the LiftLog production and staging databases on November 9, 2026. A full restore into Buyer's staging environment completed on November 10, 2026. Record counts reconcile for the equipment history tables and the maintenance control program records for all 1,447 units under the Assigned Service Contracts.
- **Source code.** Glairain transferred administrative ownership of the "glairain-eng" GitHub organization to Buyer's engineering account on October 14, 2026. Corvane continues to have contributor access for hosting support.
- **Customer Portal.** The portal will remain at portal.glairainelevator.com until cutover. After cutover the domain will redirect to Buyer's customer portal. M. Glairain confirmed that the portal domain registration was transferred to Buyer as part of the Dispatch Systems and that Glairain has no objection to the redirect.
- **Mobile application.** All 42 Samsung Galaxy XCover handsets have been enrolled in Buyer's account with Fieldkey MDM, Inc. The licensor consent to assignment of the Fieldkey subscription was obtained before the Closing.

4.3.2 **Test schedule.** User acceptance testing in Buyer's staging environment will run from December 1 to December 18, 2026. A full dress rehearsal of the cutover is planned for the weekend of December 12–13, 2026. Cutover remains scheduled for the weekend of January 9–10, 2027.

4.3.3 **Hardware.** After cutover, the two Dell PowerEdge R750 servers, the PowerVault ME5024 storage array and the APC Smart-UPS will remain powered in read-only mode for two weeks as a fallback. They will then be decommissioned and removed from the Hackensack Facility under Section 7.4 of the TSA. K. Osei will book a removal date in the week of January 25, 2027, after confirming loading dock availability with M. Glairain.

4.3.4 **RouteWise.** D. Ferreira confirmed that Buyer gave the RouteWise Technologies, LLC licensor notice on October 6, 2026, within the ten (10) days required. RouteWise has acknowledged the assignment of the Enterprise License Agreement and reissued license keys in Buyer's name.

4.3.5 **Data security.** H. Stuyvesant confirmed that daily backups of the Dispatch Systems ran successfully every day in the period. No unauthorized access to, or loss or disclosure of, Recipient Data has been identified. Corvane's privileged access logs for October were provided to D. Ferreira on November 3, 2026.

---

## 5. Billing and Collections Support

5.1 J. Glairain-Price reported on the billing Service under Part 2 of Schedule A to the TSA:

- Glairain's accounting staff issued 418 invoices in Buyer's name in October 2026 for services Buyer performed under the Assigned Service Contracts after the Closing. All invoices carry Buyer's remittance instructions.
- Customer payments that reached Glairain's lockbox for post-Closing services have been remitted to Buyer weekly, within the five (5) Business Days required by Section 6.4 of the APA. The most recent remittance was $187,412.60 on November 10, 2026.
- Glairain's pre-Closing receivables are tracked in a separate ledger. Weekly aging reports for Buyer's receivables continue to be delivered each Monday.

5.2 T. Achterberg noted that a small number of customers paid post-Closing invoices together with pre-Closing balances in a single check. Glairain and Buyer will continue to split those payments by invoice number. Each party will remit the other's share within five (5) Business Days of receipt, consistent with Section 6.4 of the APA. No disagreement on any split has arisen.

5.3 **Billing cutover.** Buyer remains on track to issue invoices from its own billing system for all invoices dated on or after January 1, 2027. Glairain will issue the December 2026 invoices in Buyer's name under the TSA. J. Glairain-Price will deliver the full billing history extract for each Assigned Service Contract, including billing frequency and next scheduled billing date, by November 30, 2026. Buyer's finance team will load it into the new system.

5.4 **TSA invoice.** J. Glairain-Price confirmed that Glairain's invoice for October Services will be delivered by Friday, November 13, 2026, within the ten (10) Business Days required by Section 4.2 of the TSA. It will be supported by timesheets for the accounting and administrative staff and by third-party invoices from Tellona and Corvane. T. Achterberg asked that the Corvane pass-through be broken out between routine hosting support and Migration support hours. J. Glairain-Price agreed.

5.5 Customer billing enquiries received by Glairain about post-Closing services continue to be forwarded to Buyer's customer care inbox on the day received.

---

## 6. Vehicles and Fleet

6.1 **Titles and registration.** K. Osei reported that all thirty-one (31) Vehicles listed in Section 2.1(b) of the Disclosure Schedule have been re-titled and registered in Buyer's name with the New Jersey Motor Vehicle Commission. The last two registrations (GE-3005 and GE-3006) were completed on November 4, 2026. Buyer's business automobile policy has covered all Vehicles since the Closing.

6.2 **Condition.** Buyer's fleet vendor completed post-Closing inspections of all Vehicles in October. Routine items only were noted (tires on four vans, brake pads on two). Those items are being handled under Buyer's normal fleet maintenance program.

6.3 **Re-marking.** K. Osei presented two quotes for removing Glairain decals and applying Buyer's livery:

| Vendor | Scope | Price | Lead time |
|---|---|---|---|
| Northgate Fleet Graphics, LLC | All 31 Vehicles; removal and full re-wrap of vans | $36,900 | 6 weeks |
| Palisade Sign & Wrap Co. | All 31 Vehicles; removal and partial wrap (doors and rear) | $28,400 | 4 weeks |

R. Okonkwo-Hale will recommend the Northgate quote to management for approval. If approved, Buyer will give Glairain written notice under Section 6.6 of the APA, and the work will be scheduled in rotating batches of four Vehicles to avoid reducing route coverage. M. Glairain confirmed that Glairain has no objection to the vendor removing the decals on Glairain's behalf at Buyer's expense, as Section 6.6 provides.

6.4 **Parking.** Twelve Vehicles continue to park overnight at the Hackensack Facility under Part 4 of Schedule A to the TSA. The rest park at mechanics' homes under Buyer's take-home vehicle policy. After the move to Carlstadt (Item 9), overnight parking will move there.

---

## 7. Field Operations and Code Compliance

7.1 **Field workforce.** R. Okonkwo-Hale reported that the route structure in place before the Closing has been kept without change. All route mechanics, repair crews, the modernization crew and the inspection and testing team are working from Buyer's dispatch. The second full payroll cycle for Transferred Employees ran on November 6, 2026 without exceptions.

7.2 **Inspection deficiencies.** Status of the units listed in Section 4.10 of the Disclosure Schedule:

| Building | Unit | Deficiency | Correction due | Status |
|---|---|---|---|---|
| 1100 Maxwell Ln., Hoboken | Car 1 (traction) | Emergency communication device fails two-way test | October 10, 2026 | Corrected October 7, 2026. Re-test passed. Certificate filed. |
| 10 Park Pl., Morristown | Car 3 (hydraulic) | Pit stop switch inoperative | October 26, 2026 | Corrected October 21, 2026. Accepted by subcode official. |
| 400 Allwood Rd., Clifton | Car 2 (hydraulic) | Car door restrictor out of adjustment | November 2, 2026 | Corrected October 29, 2026. Accepted by NJ DCA. |
| 1500 Raritan Center Pkwy., Edison | Lift L-2 (platform) | Missing data plate | November 15, 2026 | Plate received November 11. Installation scheduled November 13. |

R. Okonkwo-Hale will confirm the Edison installation by email to the attendees and file the correction with the Township of Edison Elevator Subcode Official before the November 15 due date.

7.3 **Fixed-price rider work.** Work under the fixed-price riders described in Section 4.9 of the Disclosure Schedule is proceeding on the schedules shown there:

- Saint Clare Senior Living (hydraulic cylinder replacement, Cars 2 and 3) will start November 16, 2026. Materials are on site.
- Fort Lee Tower Cooperative (hoist rope replacement, Cars 4–6) is booked for the first three weeks of December 2026.
- Riverbend Condominium Association (door equipment, Cars 3–4) remains scheduled for Q1 2027.

7.4 **Contractor registrations.** Buyer is operating under its own New Jersey elevator contractor registration. M. Glairain agreed to provide, within ten (10) Business Days, a letter to the New York City Department of Buildings describing Glairain's inspection and testing history for the New York units, to support Buyer's application. Glairain is providing this cooperation under Section 10.4 of the APA.

7.5 **Category 1 and Category 5 testing.** The annual and five-year test calendars carried over from the LiftLog platform have been loaded into Buyer's scheduling. Testing due in November and December 2026 is fully crewed.

---

## 8. Customer Notices and Consents

8.1 **Customer notices.** The joint notices of assignment under Section 6.3 of the APA were sent to all customers under the Assigned Service Contracts on October 2, 2026. The notices required under contracts on Seller's Form GE-FM-2023 were given within thirty (30) days after the assignment.

8.2 **Outstanding consents.** Thirty-six (36) Assigned Service Contracts identified in Annex 4.3 to the Disclosure Schedule required customer consent that was not a required consent at the Closing. M. Glairain's updated list (circulated November 10) shows:

| Status | Number of Contracts |
|---|---|
| Consent received | 22 |
| Consent requested; customer has acknowledged; awaiting signature | 9 |
| Consent requested; no response yet | 5 |
| **Total** | **36** |

8.3 For the fourteen contracts without signed consent, Buyer continues to perform the services as Glairain's subcontractor under Section 2.9 of the APA. Glairain remits the related customer payments to Buyer. No customer has objected to the arrangement. M. Glairain and R. Okonkwo-Hale will make joint follow-up calls to the five non-responding customers in the week of November 16. C. Vardanian asked in her advance comments that the IMO track this list until every consent is received.

8.4 **Customer feedback.** A. Brightman-Ruiz reported that customer care logged no complaints about the change of service provider. Three property managers asked for updated certificates of insurance naming Buyer. Those were issued on November 9, 2026.

---

## 9. Inventory and Warehouse

9.1 **Physical count.** The physical count of the Inventory at the Hackensack Facility and in the Vehicles was carried out between October 12 and October 16, 2026. The count files are held by Buyer's finance team. They were not discussed further at this meeting.

9.2 **Warehouse Service.** Buyer continues to use the north warehouse bay and the parts stock room under Part 4 of Schedule A to the TSA. Access hours under Section 7.1 of the TSA have worked without issue. After-hours access for emergency calls was used twice in the period, each time with telephone notice to M. Glairain.

9.3 **Carlstadt facility.** K. Osei reported that the lease for approximately 9,200 square feet of warehouse and office space at 85 Commerce Way, Carlstadt, New Jersey is in final form with the landlord, Meadowview Industrial Holdings, LLC. Execution is expected later this month, subject to internal approvals. Racking installation would follow execution.

9.4 **Relocation plan.** The relocation of the Inventory from the Hackensack Facility to Carlstadt is targeted for completion by January 15, 2027, in three phases:

- **Phase 1:** slow-moving and bulk stock (cables, ropes, sheaves, hydraulic fluid drums). Target: weeks of December 14 and December 21, 2026.
- **Phase 2:** controllers, door operators and boards. Target: week of January 4, 2027.
- **Phase 3:** fast-moving route stock, cut over over the weekend of January 9–10, 2027, together with the Dispatch Systems cutover so that parts locations in LiftLog are updated once.

9.5 Used hydraulic oil held at the Hackensack Facility will be collected by Glairain's licensed waste hauler before Phase 1. Buyer will arrange its own hauler for Carlstadt. M. Glairain agreed to provide the latest manifests for Buyer's environmental file.

9.6 **Removal and termination of Services.** After Phase 3 and the removal of the Dispatch Systems hardware, Buyer expects to terminate the warehouse Service and the hosting Service. Under Section 5.2 of the TSA, each termination requires at least fifteen (15) days' prior written notice. The TSA Term runs until 120 days after the Closing Date, which is January 28, 2027. R. Okonkwo-Hale noted that the current schedule leaves a margin of about two weeks before the end of the Term for the warehouse Service and about one week for the hosting Service. M. Glairain will confirm with the landlord's property manager the condition requirements for the north bay floor after the racking is removed (see action 5-06).

---

## 10. Risks and Issues Log

| Ref. | Risk / issue | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| R-04 | Emergency line port fails during the November 18 window | Low | High | Carrier forwarding stays in place; test calls before 3:00 a.m.; Glairain administrator on call | D. Ferreira |
| R-07 | Dispatch Systems cutover slips past January 10, 2027 | Medium | High | Dress rehearsal December 12–13; fallback weekend January 16–17 identified | D. Ferreira / H. Stuyvesant |
| R-09 | Carlstadt racking delayed, compressing the relocation schedule | Medium | Medium | Racking vendor pre-booked subject to lease signature; Phase 1 can use floor storage | K. Osei |
| R-11 | Year-end billing cutover produces duplicate invoices | Low | Medium | Billing extract by November 30; reconciliation of December invoices before go-live | T. Achterberg / J. Glairain-Price |
| R-12 | Winter weather affecting route coverage during re-marking | Low | Low | Re-marking in batches of four Vehicles; pause during weather events | K. Osei |

No new risks were added this week. R-02 (RouteWise license keys) was closed.

---

## 11. Action Items

| Ref. | Action | Owner | Due |
|---|---|---|---|
| 6-01 | Confirm installation of Edison Lift L-2 data plate and file correction with subcode official | R. Okonkwo-Hale | November 13, 2026 |
| 6-02 | Deliver October TSA invoice, with Corvane hours split between hosting and Migration support | J. Glairain-Price | November 13, 2026 |
| 6-03 | Execute emergency line port; run and record test calls | D. Ferreira / A. Brightman-Ruiz | November 18, 2026 |
| 6-04 | Glairain administrator available by mobile during port window | M. Glairain | November 18, 2026 |
| 6-05 | Joint follow-up calls to five non-responding consent customers | M. Glairain / R. Okonkwo-Hale | November 20, 2026 |
| 6-06 | Recommend Vehicle re-marking vendor to management | R. Okonkwo-Hale / K. Osei | November 19, 2026 |
| 6-07 | Deliver full billing history extract for each Assigned Service Contract | J. Glairain-Price | November 30, 2026 |
| 6-08 | Provide letter to NYC Department of Buildings supporting Buyer's registration | M. Glairain | November 27, 2026 |
| 6-09 | Provide latest used hydraulic oil manifests | M. Glairain | November 25, 2026 |
| 6-10 | Circulate UAT test scripts and dress rehearsal runbook | D. Ferreira / H. Stuyvesant | November 25, 2026 |
| 5-03 | (Carried) Edison data plate — see 6-01 | R. Okonkwo-Hale | November 13, 2026 |
| 5-06 | (Carried) Floor-load and floor condition confirmation for north warehouse bay | K. Osei / M. Glairain | November 18, 2026 |

---

## 12. Next Meetings

12.1 **Meeting No. 7:** Thursday, November 19, 2026, 9:00 a.m., by video conference.

12.2 **Meeting No. 8 (final weekly meeting):** Thursday, November 26, 2026 falls on Thanksgiving Day. The Service Coordinators agreed to hold Meeting No. 8 on Wednesday, November 25, 2026 at 9:00 a.m., by video conference.

12.3 **First fortnightly meeting:** Thursday, December 10, 2026, 9:00 a.m., at the Hackensack Facility.

---

*These notes record the operational discussion at the meeting. They do not amend the APA, the TSA or any other agreement between Buyer and Seller. Under Section 11.9 of the TSA, any amendment to the TSA or its Schedules requires a written instrument signed by both Parties. Corrections should be sent to the IMO (P. Dunmore) within two Business Days of circulation.*

Prepared by: Priscilla Dunmore, Integration Program Manager

Reviewed by: Renata Okonkwo-Hale, Vice President of Field Operations (Buyer Service Coordinator)

Comments received from: Martin D. Glairain, President, Glairain Elevator Company, Inc. (Seller Service Coordinator), November 13, 2026