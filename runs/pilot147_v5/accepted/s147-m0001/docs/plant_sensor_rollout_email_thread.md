# Email Thread: Plant Sensor Rollout – Dover and Smyrna (Phase 1)

**Exported from:** Mekeis Organic Dairy Cooperative, Inc. corporate email system
**Thread subject:** Plant sensor rollout – Dover and Smyrna (Phase 1)
**Date range:** March 3, 2025 – April 11, 2025
**Participants:**

- Sandra K. Lindqvist, Plant Operations Manager
- Priya N. Castellano, Director of Information Systems
- Raymond T. Oduya, Plant Manager, Dover
- Luis M. Ferreira, Plant Manager, Smyrna
- Helen R. Marsh, Quality Assurance Manager
- Gregory P. Whitcombe, Controller
- Derek J. Albright, Maintenance and Reliability Lead

---

## 1. Message 1: Initial proposal

**From:** Sandra K. Lindqvist
**To:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright
**Cc:** Gregory P. Whitcombe
**Date:** Monday, March 3, 2025, 7:42 a.m.
**Subject:** Plant sensor rollout – Dover and Smyrna (Phase 1)

All,

As discussed at last month's operations review, I'd like to get Phase 1 of the plant sensor project moving so we can install before the summer heat. This email sets out the proposed scope. I'd ask each of you to come back with comments from your area by Friday, March 14.

**1.1 Why we're doing this.** Today, raw-milk silo temperatures and levels at both plants are read from local panel displays and logged by hand on the shift sheets every two hours. Clean-in-place (CIP) return temperatures and conductivity are recorded on the circular chart recorders, which Helen's team pulls and files weekly. We had two near-misses last summer: one Smyrna silo agitator failure that nobody caught for most of a shift, and one CIP cycle at Dover that ran short on caustic concentration. In both cases the paper record showed the problem after the fact, but nobody was alerted in time.

**1.2 Proposed Phase 1 scope.**

(a) **Raw-milk silos.** Continuous temperature probes and radar level transmitters on all raw-milk silos: four at Dover, three at Smyrna.

(b) **Receiving bays.** Inline temperature probes at each receiving bay's unload line, to capture milk temperature at the point of unload. Dover has three bays and Smyrna has two.

(c) **CIP circuits.** Return-line temperature, conductivity and flow sensors on each CIP circuit serving raw-milk receiving and storage. Dover has three circuits and Smyrna has two.

(d) **Agitator and refrigeration status.** Run-status contacts on silo agitators and on the glycol chiller compressors serving the silos.

(e) **Gateways and historian.** Wireless gateways at each plant feeding a plant data historian, with dashboards in the control rooms and alerting by text and email to shift supervisors.

**1.3 What's out of scope for Phase 1.** Pasteurizer instrumentation (the HTST recorder-controllers stay exactly as they are), finished-product cold storage, wastewater, and anything on member farms or tankers. Phase 2 would look at cold storage and the boiler room.

**1.4 Vendor.** Derek and I have had two site walks with Calderon Instruments, Inc., who did the sensor work at the Harrington feed mill for the grain cooperative. Their budgetary quote for hardware, installation labor and commissioning is $186,400 for both plants combined. The historian software would be a separate line, discussed below.

**1.5 Timing.** Spring flush peaks in our area in April and May, and I don't want contractors in the receiving area while we're running at maximum intake. My preference is to do the mechanical and electrical rough-in at both plants in late March and early April, before the peak, then do final terminations and commissioning in June once volumes settle.

Please send me your comments by March 14.

Thanks,
Sandra

---

## 2. Message 2: Network and systems comments

**From:** Priya N. Castellano
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Luis M. Ferreira; Helen R. Marsh; Derek J. Albright; Gregory P. Whitcombe
**Date:** Tuesday, March 4, 2025, 10:15 a.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

Thanks for pulling this together. IS supports the project. A few points from our side:

**2.1 Network segregation.** The sensors and gateways must sit on a separate operational technology (OT) network segment at each plant. They should not sit on the office LAN or the plant Wi-Fi that drivers and office staff use. We already have a spare VLAN reserved at Dover from the boiler controls project. Smyrna will need a new managed switch in the electrical room, which I've estimated at about $3,800 installed. I'll ask Calderon to confirm that their gateways support certificate-based authentication and can be configured without any inbound internet connection.

**2.2 Historian.** I'd recommend we host the historian on-premises on the existing virtual server cluster at Dover, with a replicated read-only copy at Smyrna. We have the capacity. Licensing for the historian product Calderon normally deploys is about $14,500 for the first year, including both plants, and about $4,200 a year after that for support. That is an IT operating expense and would come out of my budget, not Sandra's capital request.

**2.3 Relationship to FoguvTrace.** To be clear for everyone on the thread, the Phase 1 sensors will not connect to FoguvTrace. Plant receiving reconciliation continues to run exactly as it does today. The silo, CIP and equipment-status data stays inside our own plant network and the historian. If we later want receiving-bay temperatures to appear alongside pickup records, we'd treat that as a separate project and raise it through the normal channels with Foguv. I don't see a need for it in Phase 1.

**2.4 Alerting.** Text and email alerts would go out through our existing paging service, which we already use for the boiler alarms. I'll need the list of shift supervisors and their mobile numbers from Raymond and Luis, plus the escalation order, before commissioning.

**2.5 User access.** Dashboard access will be limited to plant control rooms, QA, maintenance and plant management. Read-only accounts can be set up for others on request. We'll use the existing directory groups so access is removed automatically when someone leaves.

I can have a network design ready for review by March 21.

Priya

---

## 3. Message 3: Dover plant comments

**From:** Raymond T. Oduya
**To:** Sandra K. Lindqvist
**Cc:** Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright; Gregory P. Whitcombe
**Date:** Wednesday, March 5, 2025, 6:58 a.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

Dover is in favor. Comments below.

**3.1 Rough-in schedule.** Late March is workable for the silo room and the CIP skids. The receiving bays are tighter. We're already seeing intake climb, and Bay 2 is down for its door seal replacement the week of March 24. I'd suggest Calderon do Bay 2's unload-line probe that week while the bay is out of service anyway. Bays 1 and 3 can follow the week of March 31, one bay per day, between the morning and afternoon receiving peaks.

**3.2 Silo access.** Silo 4 is scheduled for its annual internal inspection on April 2. If Calderon can mount the level transmitter on the top flange that day, we avoid a second confined-space entry permit. Derek, can you coordinate with them?

**3.3 Hot work.** Some of the transmitter brackets may need welding on the silo platforms. All hot work in the silo room needs a permit from my maintenance supervisor and a fire watch. Calderon's crew also needs to go through our contractor safety orientation before day one. The orientation takes about two hours.

**3.4 Food safety.** All probes in product contact need to be 3-A sanitary design with the certification on file before installation. Helen will have more to say on this.

**3.5 Training.** My shift supervisors are keen on the alerting. Some of the older hands are less keen on another screen. I'd like Calderon to run two short training sessions per shift on the dashboards before go-live, not one long one.

Ray

---

## 4. Message 4: Quality assurance comments

**From:** Helen R. Marsh
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Derek J. Albright; Gregory P. Whitcombe
**Date:** Thursday, March 6, 2025, 2:31 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

QA strongly supports this, especially the CIP monitoring. My comments:

**4.1 Grade A requirements.** Our silos and CIP systems are subject to the Pasteurized Milk Ordinance (PMO) requirements as enforced by the state regulatory agency during routine plant inspections. The circular chart recorders on the CIP circuits are the official records today. We cannot simply remove them when the new sensors go in. Until the state rating officer has reviewed and accepted electronic records from the historian, the chart recorders stay in place and remain the official record. The new sensors will run in parallel.

**4.2 Electronic records.** For the regulator to accept historian records in place of charts, we'll need to show at a minimum: (a) records are tamper-evident and cannot be altered without an audit trail; (b) each record is time-stamped and identifies the equipment; (c) the system alarms on sensor failure or loss of data; and (d) records are retained for at least the period the regulations require and can be printed on request during an inspection. Priya, I'll send you the checklist I got from the state dairy program last year so we can confirm the historian configuration meets it.

**4.3 Sanitary design and installation.** Agreeing with Ray on 3-A certification for all product-contact probes. I'll also need:

(a) material certificates for wetted parts;

(b) confirmation that the probe fittings will not create dead legs in the unload lines or CIP return lines; and

(c) a post-installation swab and visual inspection by QA before each line returns to service.

**4.4 Calibration.** Each temperature probe should be checked against our NIST-traceable reference thermometer at installation and then on a quarterly schedule. That's the same frequency we use for the indicating thermometers today. Conductivity sensors should be verified against standard solutions at installation and monthly thereafter. I'll add these to the calibration master schedule once Calderon gives us the instrument list.

**4.5 Organic handling.** I've reviewed this against our organic system plan for both plants. The sensors don't change any product-contact material in a way that affects organic status, and they don't introduce any new cleaning chemical or sanitizer. I'll note the equipment change in the next annual update to the handler plan. No separate notice to our certifier is needed before installation.

**4.6 Alarm limits.** I'd like QA to own the alarm set points for silo temperature and CIP parameters. Starting proposal:

- silo high-temperature alert at 42°F;
- silo high-temperature alarm at 45°F;
- CIP return-temperature low alarm at 5°F below the validated set point for each circuit; and
- CIP conductivity low alarm at the validated minimum for each circuit.

We'll refine these during commissioning.

Helen

---

## 5. Message 5: Finance comments

**From:** Gregory P. Whitcombe
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright
**Date:** Friday, March 7, 2025, 11:04 a.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

From the finance side:

**5.1 Capital approval.** The Calderon quote of $186,400, plus Priya's Smyrna switch at about $3,800, comes to roughly $190,200. With a 10% contingency, which I'd recommend for a two-site installation in working plants, the request would be about $209,200. That's within the CEO's capital approval authority under the board's delegation policy, which is up to $250,000 for a single project. It does not need to go to the full board. It does need to be on the capital projects register reported to the Finance Committee at its next quarterly meeting.

**5.2 Budget.** We have $240,000 unallocated in the FY2025 plant capital budget, so this fits. If Phase 2 comes in this year as well, we'll need to revisit.

**5.3 Historian licensing.** Agree with Priya that the historian license should be booked as an IT operating expense, not capitalized.

**5.4 Purchasing.** Because the Calderon quote is over $100,000, our purchasing policy requires either a second competitive quote or a written sole-source justification. Derek, do we have a second bidder? If not, please draft the justification. The Harrington reference and their familiarity with the 3-A requirements would be reasonable grounds.

**5.5 Payment structure.** I'd prefer we not pay more than 30% up front. Suggested milestones:

- 30% on order;
- 40% on completion of rough-in at both plants; and
- 30% on commissioning and QA sign-off.

Our standard purchase order terms and conditions apply to the order, as with any equipment vendor.

**5.6 Insurance.** Please make sure Calderon provides a certificate of insurance naming the cooperative as additional insured before their crew comes on site. Our risk manager can confirm the required limits.

Greg

---

## 6. Message 6: Smyrna plant comments

**From:** Luis M. Ferreira
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Priya N. Castellano; Helen R. Marsh; Derek J. Albright; Gregory P. Whitcombe
**Date:** Monday, March 10, 2025, 8:20 a.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

Smyrna supports the project. A couple of practical concerns:

**6.1 Power and conduit.** The silo room at Smyrna doesn't have spare circuits near the platforms. Our electrician estimates two new 120V circuits from Panel 3 and about 180 feet of conduit to reach the gateway location and the silo-top transmitters. I'm not sure that's in Calderon's quote. Derek, can you check? If it isn't, our in-house electrician can do it. It would take about four days.

**6.2 Wireless coverage.** The Smyrna receiving area has a lot of stainless steel and concrete. I'd like Calderon to do a wireless site survey before we commit to the gateway locations. They may need a repeater near the receiving office.

**6.3 Schedule.** Smyrna's intake usually peaks a week or so after Dover. I'd prefer rough-in at Smyrna the weeks of March 17 and March 24, ahead of Dover, if Calderon can staff it. That way we're out of the receiving area before our peak.

**6.4 Agitator contacts.** After last summer's agitator failure on Silo 2, I'd like the agitator run-status contacts to go in first. Even if nothing else is commissioned, I'd like those alarms live by the end of March. Is that possible?

Luis

---

## 7. Message 7: Maintenance follow-up

**From:** Derek J. Albright
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Gregory P. Whitcombe
**Date:** Tuesday, March 11, 2025, 4:47 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

All,

Responses to the open points addressed to me:

**7.1 Smyrna power and conduit (Luis, 6.1).** I checked with Calderon. Their quote includes conduit and wiring from the gateways to the sensors, but not new branch circuits from the panel. I'd suggest our electrician does the two circuits from Panel 3 the week of March 17, and Calderon's crew picks up from there. That keeps the cost off the purchase order and our electrician knows the panel.

**7.2 Wireless survey (Luis, 6.2).** Calderon will do a site survey at both plants on March 13 at no charge. They agree Smyrna may need a repeater. If so, it adds about $1,100, which is well within the contingency.

**7.3 Early agitator alarms (Luis, 6.4).** Calderon can install the agitator and chiller run-status contacts at Smyrna during the first rough-in week. The alarms could run through a temporary local alarm panel until the historian is live, which they can provide on loan. Priya, the temporary panel would be standalone, with no network connection. It would only sound a local horn and light a beacon in the control room.

**7.4 Silo 4 inspection at Dover (Ray, 3.2).** Confirmed with Calderon for April 2. They'll mount the transmitter while the silo is already open and the entry permit is in place.

**7.5 Second quote (Greg, 5.4).** We asked Brightwater Process Controls for a quote in January. They declined to bid because they couldn't staff a two-site installation before summer. I'll attach their email to the sole-source justification. I'll have the justification to you by March 14.

**7.6 3-A certificates (Ray and Helen).** Calderon has sent certificates for the temperature probes and conductivity sensors. The flow meters are on order and the certificates will follow. I've forwarded everything to Helen.

Derek

---

## 8. Message 8: Revised schedule

**From:** Sandra K. Lindqvist
**To:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright
**Cc:** Gregory P. Whitcombe
**Date:** Friday, March 14, 2025, 3:10 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

All,

Thanks for the quick and thorough responses. Taking everything into account, here's the revised Phase 1 schedule:

| Week of | Dover | Smyrna |
|---|---|---|
| March 17 | Contractor safety orientation | In-house electrician: Panel 3 circuits; Calderon: agitator and chiller contacts, temporary alarm panel |
| March 24 | Bay 2 unload probe (bay out of service for door seals); CIP skid rough-in | Silo room rough-in; receiving bay probes; gateway and repeater |
| March 31 | Bays 1 and 3 unload probes (one per day, between peaks); silo room rough-in | CIP skid rough-in |
| April 7 | Silo 4 transmitter (installed April 2 during inspection); gateway installation | Punch list |
| April 14 – May 31 | No contractor work in receiving areas (spring flush) | No contractor work in receiving areas (spring flush) |
| June 2 – June 13 | Final terminations; historian connection; commissioning | Final terminations; historian connection; commissioning |
| June 16 – June 27 | QA swab and sign-off; calibration; training | QA swab and sign-off; calibration; training |
| June 30 | Alerting live | Alerting live |

**8.1 Parallel running.** Per Helen's note, the chart recorders and the shift-sheet silo readings will continue during and after commissioning. We'll stop the hand-logged silo readings only after QA confirms the historian data is reliable. We'll retire the chart recorders only after the state regulator has accepted the electronic records.

**8.2 Capital request.** I'll submit the capital request for $209,200, including contingency, to Greg on Monday along with Derek's sole-source justification.

**8.3 Communication to plant staff.** Ray and Luis, please brief your supervisors before March 17 so nobody is surprised when contractors appear in the silo rooms.

Sandra

---

## 9. Message 9: Capital approval

**From:** Gregory P. Whitcombe
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright
**Date:** Wednesday, March 19, 2025, 9:36 a.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

The capital request for $209,200 was approved by Margaret yesterday afternoon. The sole-source justification has been accepted and filed with purchasing.

Purchasing will issue the purchase order to Calderon today on our standard terms, with the 30/40/30 milestone payments. Calderon's certificate of insurance came in this morning and our risk manager has confirmed it meets our requirements.

I've added the project to the capital projects register for the Finance Committee's next quarterly meeting.

Greg

---

## 10. Message 10: Network design and gateway testing

**From:** Priya N. Castellano
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Luis M. Ferreira; Helen R. Marsh; Derek J. Albright; Gregory P. Whitcombe
**Date:** Friday, March 21, 2025, 1:52 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

The network design is attached for review. Highlights:

**10.1 Segmentation.** Each plant's sensors and gateways sit on a dedicated OT VLAN. A firewall rule set allows traffic only from the gateways to the historian server, on the specific ports the historian uses. No inbound connections from the internet are permitted, and the gateways have no internet access.

**10.2 Bench testing.** We bench-tested one of Calderon's gateways in the IS lab this week. It supports certificate-based authentication and encrypted transport to the historian. We changed the default administrator credentials, disabled the unused cloud-connect feature, and documented the configuration as the standard build for all gateways.

**10.3 Historian access.** Control room dashboards will run on dedicated thin clients. Remote access for maintenance and QA will go through our existing VPN, with multi-factor authentication.

**10.4 Calderon remote support.** Calderon has asked about remote access for troubleshooting during commissioning. I'm comfortable with a time-limited VPN account for named Calderon engineers, enabled only on request and logged. I'll disable it after commissioning sign-off.

**10.5 Backups.** The historian will be backed up nightly with the rest of the Dover server cluster. Retention follows our standard schedule, unless Helen's records requirements call for longer. Helen, please confirm the retention period you need once the regulator's checklist is reviewed.

**10.6 Contact list.** Ray and Luis, thanks for the supervisor contact lists. We've loaded them into the paging service in test mode.

Priya

---

## 11. Message 11: Records retention

**From:** Helen R. Marsh
**To:** Priya N. Castellano
**Cc:** Sandra K. Lindqvist; Raymond T. Oduya; Luis M. Ferreira; Derek J. Albright; Gregory P. Whitcombe
**Date:** Monday, March 24, 2025, 10:09 a.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Priya,

Thanks. On retention:

**11.1 Retention period.** For silo and CIP records, please configure the historian to retain the raw data for at least three (3) years. That covers our current regulatory retention requirements with margin, and it matches what we keep for the paper charts today. After three years the data can roll off, unless QA has placed a hold on a particular period because of an investigation.

**11.2 Printable reports.** I'd like a standard daily report per silo and per CIP circuit that an inspector can print or view in the control room. It should show the temperature trace, the alarm events and acknowledgments, and the operator who acknowledged each alarm.

**11.3 Regulator review.** I've contacted the state dairy program to ask about a pre-acceptance review of the electronic records. They suggested we run in parallel for at least ninety (90) days after go-live and then submit a comparison of chart records and historian records for each CIP circuit. Based on a June 30 go-live, that puts our submission around early October 2025.

**11.4 SOP updates.** I'll update the following standard operating procedures to cover the new alarms and the parallel recording period, and circulate drafts by May 9:

- receiving temperature checks;
- silo monitoring;
- CIP verification; and
- alarm response and escalation.

Helen

---

## 12. Message 12: Smyrna rough-in progress

**From:** Luis M. Ferreira
**To:** Sandra K. Lindqvist
**Cc:** Raymond T. Oduya; Priya N. Castellano; Helen R. Marsh; Derek J. Albright; Gregory P. Whitcombe
**Date:** Friday, March 28, 2025, 5:14 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

Update from Smyrna:

**12.1 Agitator alarms.** The agitator and chiller run-status contacts went in on March 19. The temporary alarm panel has been live since March 20. We had one genuine alarm on March 25, when a chiller compressor tripped on high head pressure overnight. The night supervisor responded within ten minutes and we switched to the standby compressor. That alone has made the case for the project as far as my team is concerned.

**12.2 Silo room and receiving bays.** Silo room rough-in is complete. Both receiving bay probes are installed. QA swabbed and inspected both unload lines before they returned to service, and both passed.

**12.3 Wireless coverage.** The repeater near the receiving office went in on March 26. Calderon's post-installation survey shows good signal at every sensor location.

**12.4 CIP skids.** CIP skid rough-in is on track for next week.

Luis

---

## 13. Message 13: Dover rough-in progress

**From:** Raymond T. Oduya
**To:** Sandra K. Lindqvist
**Cc:** Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright; Gregory P. Whitcombe
**Date:** Thursday, April 3, 2025, 4:02 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

Sandra,

Update from Dover:

**13.1 Receiving bays.** The Bay 2 probe went in during the door seal outage as planned. Bays 1 and 3 were completed on March 31 and April 1, between receiving peaks. Receiving was not delayed on either day. QA has signed off on all three unload lines.

**13.2 Silo 4.** The Silo 4 transmitter was mounted yesterday during the internal inspection, and the confined-space entry went smoothly.

**13.3 Hot work.** We had one hot-work permit for bracket welding on the silo platform. It was closed out with no issues.

**13.4 CIP skids and gateway.** CIP skid rough-in is about 80% complete. The gateway goes in next week.

**13.5 Training format.** Calderon has agreed to the split training format: two 45-minute sessions per shift in late June.

Ray

---

## 14. Message 14: Phase 1 rough-in wrap-up

**From:** Sandra K. Lindqvist
**To:** Raymond T. Oduya; Luis M. Ferreira; Priya N. Castellano; Helen R. Marsh; Derek J. Albright
**Cc:** Gregory P. Whitcombe
**Date:** Friday, April 11, 2025, 2:25 p.m.
**Subject:** RE: Plant sensor rollout – Dover and Smyrna (Phase 1)

All,

Rough-in at both plants is now complete, on schedule and within budget. Many thanks to everyone. Here's where we stand going into spring flush:

**14.1 Contractor work.** Calderon is demobilized from both sites until June 2. Neither plant's receiving area will have contractor work during the April 14 – May 31 peak period.

**14.2 Spend to date.** Greg confirms that we've used $1,100 of contingency, for the Smyrna repeater. The 40% rough-in milestone payment to Calderon has been approved for processing following Derek's sign-off of both sites.

**14.3 Smyrna temporary alarm panel.** The temporary agitator and chiller alarm panel stays in service at Smyrna until the historian alerting replaces it on June 30. Calderon will collect the loan panel after that.

**14.4 Open items before commissioning.**

(a) Helen to circulate draft SOPs by May 9.

(b) Priya to complete historian server build and standard daily reports by May 23.

(c) Derek to confirm receipt of flow meter 3-A certificates and forward them to Helen.

(d) Helen to finalize alarm set points with Ray and Luis by May 30.

(e) Ray and Luis to confirm training attendance lists by June 13.

**14.5 Next check-in.** We'll hold a commissioning readiness call on Thursday, May 29. I'll send an invite.

**14.6 Phase 2.** I'll start scoping Phase 2 (finished-product cold storage and boiler room) in July. That will give us a few weeks of Phase 1 operating experience to learn from first.

Thanks again, everyone.

Sandra

---

*End of thread.*