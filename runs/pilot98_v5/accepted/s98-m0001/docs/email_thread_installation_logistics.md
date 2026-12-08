# Email Thread: Analyzer Installation Logistics, Initial Rollout

**Thread subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling
**Participants:** Ginind Veterinary Reference Laboratories, Inc.; Drivuth Diagnostics, Inc.
**Period covered:** March 3, 2026 to March 19, 2026
**Messages:** 10, in chronological order

---

## 1. Message from Ginind: kick-off and contacts

**From:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>
**To:** Gregory Hollins <ghollins@drivuthdx.com>
**Cc:** Dr. Helena J. Forsgate <quality@ginindvetlabs.com>; Marcus Reyes <mreyes@ginindvetlabs.com>
**Date:** Tuesday, March 3, 2026, 9:14 a.m. EST
**Subject:** Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Greg,

Now that the paperwork is signed, I'd like to get the installation project moving. I'm the Project Manager for Ginind under the Statement of Work. Marcus Reyes, our LIS Manager, will lead our side of the interface work. Helena is copied for quality and will want to see the IQ/OQ protocols before we start.

Here are the Site Leads for the five labs. Each of them can sign the Acceptance Certificate for their site:

| Customer Laboratory | Site Lead | Email |
|---|---|---|
| Central Reference Laboratory, Columbus | Daniel Okafor, Laboratory Manager | dokafor@ginindvetlabs.com |
| Southeast Laboratory, Norcross | Renata Alvarez, Laboratory Manager | ralvarez@ginindvetlabs.com |
| Mountain West Laboratory, Centennial | Joel Haverkamp, Operations Supervisor | jhaverkamp@ginindvetlabs.com |
| Pacific Laboratory, Salem | Mei-Lin Castellanos, Laboratory Manager | mcastellanos@ginindvetlabs.com |
| Northeast Laboratory, Marlborough | Sean Kilbride, Operations Supervisor | skilbride@ginindvetlabs.com |

My understanding of the plan, based on Annex 1 of the SOW:

- Columbus: two ChemPro 900s (purchase) and two ImmunoStation 4s (reagent rental), March 23 to April 3.
- Norcross: one of each, April 6 to April 17.
- Centennial: one of each, April 13 to April 24.
- Salem and Marlborough: one of each at each site, April 20 to May 1.

Columbus is the tight one. I know Raj from your team did a video walk-through of the Columbus chemistry room with Daniel on February 19, while we were still negotiating, and sent over a draft Site Readiness Checklist afterward. Can you confirm that Drivuth treats that walk-through as the site survey for Columbus, and send the final version of the checklist? If it needs a second look, Daniel can make himself available this week.

Could we also set up a standing project call every other week? Thursdays at 1:00 p.m. Eastern work well for us.

Thanks,
Priya

Priya Venkataraman
Director, Laboratory Operations
Ginind Veterinary Reference Laboratories, Inc.
4400 Arlington Commerce Parkway, Columbus, Ohio 43219

---

## 2. Message from Drivuth: confirmation of Columbus survey and team

**From:** Gregory Hollins <ghollins@drivuthdx.com>
**To:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>
**Cc:** Dr. Helena J. Forsgate <quality@ginindvetlabs.com>; Marcus Reyes <mreyes@ginindvetlabs.com>; Raj Subramaniam <rsubramaniam@drivuthdx.com>; Raymond P. Ostrander <qa.customers@drivuthdx.com>
**Date:** Tuesday, March 3, 2026, 2:47 p.m. CST
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Priya,

Thanks for getting this started. I'm the Project Manager on our side. Raj Subramaniam, our Regional Installation Coordinator for the Midwest and East, will run day-to-day scheduling with your Site Leads.

**Columbus survey.** Yes, we treat the February 19 video walk-through as the site survey for Columbus. Raj has made two small changes since the draft, and the final checklist is attached (*Columbus_Site_Readiness_Checklist_v2.pdf*). The changes are:

1. Each ChemPro 900 needs a dedicated 20-amp circuit. The draft said 15-amp, which was a typo carried over from the ImmunoStation template.
2. We added the outbound port and firewall rules for the remote diagnostic gateway. These apply only if you decide to enable the remote connection. Section 9.1 of the SOW leaves that to you.

**Remaining surveys.** We'd like to do the other four as video walk-throughs, followed by an in-person visit only if something looks marginal. Proposed dates, all at least 30 days before each window:

| Customer Laboratory | Proposed survey date | Format |
|---|---|---|
| Norcross | Thursday, March 5 | Video |
| Centennial | Friday, March 6 | Video |
| Salem | Tuesday, March 10 | Video |
| Marlborough | Wednesday, March 11 | In person (Raj will be in the Boston area that week) |

For Marlborough, the in-person visit is mostly about the freight route. Sean mentioned during negotiations that the loading dock is shared with the neighboring tenant and that the lab is on the second floor.

**Standing call.** Thursdays at 1:00 p.m. Eastern works. I'll send a recurring invite starting March 5. I'll circulate the written status report the day before each call, every two weeks, as Section 3.4 requires.

**Protocols.** Ray Ostrander's team will send Helena the current approved IQ and OQ protocols for both models by the end of this week.

Best,
Greg

Gregory Hollins
Manager, Installation Services
Drivuth Diagnostics, Inc.
1250 Lakeshore Technology Drive, Eden Prairie, Minnesota 55344

*Attachment: Columbus_Site_Readiness_Checklist_v2.pdf*

---

## 3. Message from Ginind: Columbus checklist questions

**From:** Daniel Okafor <dokafor@ginindvetlabs.com>
**To:** Raj Subramaniam <rsubramaniam@drivuthdx.com>
**Cc:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>; Gregory Hollins <ghollins@drivuthdx.com>; Marcus Reyes <mreyes@ginindvetlabs.com>
**Date:** Wednesday, March 4, 2026, 8:22 a.m. EST
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Raj,

Thanks for the v2 checklist. I've been through it with our facilities lead, Tom Brady (no relation, he insists). Some questions and status points:

1. **Electrical.** Facilities can run two new 20-amp dedicated circuits to the chemistry bench. They're booked for Monday, March 9. The ImmunoStations will go on the existing circuits along the east wall. Can you confirm those are fine at 15-amp?

2. **UPS.** The checklist says a UPS of at least 3 kVA per ChemPro. We already have two 3 kVA online units from the instruments being retired. They're about four years old. Is that acceptable, or do you need new units?

3. **Water.** Our Type II water system feeds the current chemistry analyzers. Its last conductivity check read 0.8 µS/cm. I believe that's inside your spec, but please confirm. We'll need a second feed line run to the new bench position. Who supplies the line and fittings from our polishing unit to the analyzer inlet?

4. **Drainage.** Both ChemPro positions are within 2 meters of the existing floor drain, so we're fine there.

5. **Bench.** The bench we picked for the ChemPros is rated at 450 kg per section. The checklist asks for 250 kg per instrument, so we have headroom.

6. **Delivery.** Our dock is open from 6:00 a.m. to 10:00 p.m., seven days a week. Freight must be booked into a dock slot at least 24 hours ahead through our receiving desk, receiving@ginindvetlabs.com.

7. **Old instruments.** We're decommissioning two analyzers from another manufacturer. That vendor is collecting them on March 19. We'll decontaminate them ourselves beforehand, so the bench space should be clear by Friday, March 20.

Daniel

Daniel Okafor
Laboratory Manager, Central Reference Laboratory
Ginind Veterinary Reference Laboratories, Inc.

---

## 4. Message from Drivuth: answers to Columbus questions

**From:** Raj Subramaniam <rsubramaniam@drivuthdx.com>
**To:** Daniel Okafor <dokafor@ginindvetlabs.com>
**Cc:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>; Gregory Hollins <ghollins@drivuthdx.com>; Marcus Reyes <mreyes@ginindvetlabs.com>
**Date:** Wednesday, March 4, 2026, 4:05 p.m. EST
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Daniel,

Thanks. All very helpful. Taking your points in order:

1. **Electrical.** Yes. The ImmunoStation 4 draws well under 15 amps, and the existing east-wall circuits are fine as long as nothing else heavy shares them. Please keep the plate washer for your manual ELISA line off those circuits.

2. **UPS.** Your existing 3 kVA online units are fine provided they pass a battery test. Our engineer will check the runtime during IQ. If either unit can't hold the ChemPro through a controlled shutdown, we'll flag it on the IQ record and you can decide whether to replace it.

3. **Water.** 0.8 µS/cm is inside spec. The ChemPro needs Type II water at or below 1.0 µS/cm, and we'd like to see it consistently below that. We supply the inlet hose, the inline 0.2 µm filter and the fittings at the analyzer end, as part of the installation kit. Your facilities team handles the run from your polishing unit to a valve within 1.5 meters of the analyzer. The checklist has been updated to say so (v3 attached).

4. and 5. Noted. Nothing more needed.

6. **Delivery.** Understood. Under the SOW, the Analyzers can't arrive more than five Business Days before the window opens, so the earliest Columbus delivery would be Monday, March 16. Because you're clearing the bench on March 19 and 20, I suggest we deliver on **Wednesday, March 18**. You'd store the crates in your secure area until the install on the 23rd. I'll book the dock slot through receiving once the freight carrier gives me a time. That should be early next week.

   Crate details for your receiving team:

   | Item | Crates | Approx. crate dimensions (L × W × H) | Approx. gross weight |
   |---|---|---|---|
   | DRX ChemPro 900 | 1 main crate + 1 accessory carton per unit | 168 × 112 × 152 cm | 310 kg |
   | DRX ImmunoStation 4 | 1 crate per unit | 132 × 96 × 118 cm | 145 kg |

   The ChemPro crates need a pallet jack rated for at least 1,000 kg, or a forklift. Our rigging subcontractor will bring one to move the crates from storage to the bench on install day.

7. That timing works. Our engineers won't need the space until the morning of the 23rd.

Our team will need a secure storage area at 10 to 35 °C, dry and away from direct sunlight, for the crates during March 18 to 23. Can you confirm you have one?

Raj

Raj Subramaniam
Regional Installation Coordinator
Drivuth Diagnostics, Inc.

*Attachment: Columbus_Site_Readiness_Checklist_v3.pdf*

---

## 5. Message from Ginind: LIS interface and remote connection

**From:** Marcus Reyes <mreyes@ginindvetlabs.com>
**To:** Gregory Hollins <ghollins@drivuthdx.com>
**Cc:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>; Raj Subramaniam <rsubramaniam@drivuthdx.com>; Daniel Okafor <dokafor@ginindvetlabs.com>
**Date:** Friday, March 6, 2026, 10:31 a.m. EST
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Greg,

Some interface points from my side before the first project call:

**Interface specification.** We need the interface specs for the ChemPro 900 and the ImmunoStation 4 as early as possible. Our middleware vendor has to build the instrument drivers, and they quote ten Business Days for that. If we get the specs by around March 13, we can have the drivers in our test environment before the Columbus install. I know the SOW gives you until 15 Business Days after signing, but anything sooner helps.

**Transport.** We'd prefer HL7 over TCP/IP for both models, with host query enabled. Our middleware supports ASTM as well, so if HL7 host query isn't available for the ImmunoStation, tell us and we'll plan for ASTM on that model.

**Test records.** For interface testing we'd like to use our standard synthetic test patients. These are a set of about 60 dummy accounts in our LIS test environment, with fictional owner and animal names and no real contact details. That keeps interface testing clear of real owner data. Can your engineers work from the test environment, or do they need production access at any point?

**Remote connection.** We plan to enable the remote diagnostic connection at Columbus, at least to start with, and will decide for the other sites after we see how it works. Our security team will need:

- the gateway hostnames and IP ranges;
- confirmation that sessions are initiated from the Analyzer side, outbound only, with no inbound ports opened on our firewall; and
- the MFA method your engineers use for remote sessions.

I've put a network change request in our queue for March 16. That's the deadline for any firewall changes to go through our weekly change window ahead of the Columbus install.

Marcus

Marcus Reyes
LIS Manager
Ginind Veterinary Reference Laboratories, Inc.

---

## 6. Message from Drivuth: interface specification, remote access and team names

**From:** Gregory Hollins <ghollins@drivuthdx.com>
**To:** Marcus Reyes <mreyes@ginindvetlabs.com>
**Cc:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>; Raj Subramaniam <rsubramaniam@drivuthdx.com>; Daniel Okafor <dokafor@ginindvetlabs.com>; Anika Brenner <abrenner@drivuthdx.com>
**Date:** Friday, March 6, 2026, 3:58 p.m. CST
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Marcus,

I've copied Anika Brenner, our Senior Interface Engineer. She'll be your technical contact for interface questions.

**Interface specification.** Anika will send both specifications by Friday, March 13. The ChemPro 900 supports HL7 v2.5.1 over TCP/IP with host query. The ImmunoStation 4 also supports HL7 host query on software version 3.2, which is the version we'll install. So you can plan on HL7 for both models.

**Test environment.** Our engineers can do all interface testing against your LIS test environment using your synthetic test patients. We don't need production access to run the test script. The only time we'd touch production is the final connection switch at go-live. For that, your team would point the middleware at production and we'd watch from the Analyzer side. We would only confirm that orders and results flow, without opening patient records.

**Remote connection.** Anika will send your security team the gateway technical sheet next week. To your three points:

- Hostnames and IP ranges are in the sheet.
- Connections are outbound only, from the Analyzer to our gateway over TLS 1.2 or higher on port 443. No inbound ports are needed.
- Our engineers authenticate to the gateway with MFA using hardware tokens. Each session also needs a one-time approval at the Analyzer console if you configure it that way, and we recommend you do for Columbus.

**Columbus installation team.** Here are the names, as the SOW requires at least five Business Days ahead:

| Name | Role | Certification |
|---|---|---|
| Kyle Brandvold | Lead Field Service Engineer | ChemPro 900, ImmunoStation 4 |
| Darnell Whitfield | Field Service Engineer | ChemPro 900 |
| Teresa Lindqvist | Applications Specialist (Chemistry) | ChemPro 900 |
| Oksana Petrenko | Applications Specialist (Immunoassay) | ImmunoStation 4, Reagent Kits |
| Anika Brenner | Senior Interface Engineer | Interface (on site March 25 and 26) |

Our rigging subcontractor for Columbus is Buckeye Precision Rigging. They'll handle uncrating and moving equipment inside the lab only, on March 23. I'll send Daniel the crew names on Monday so security can pre-register them.

Kyle and Darnell will arrive at 7:00 a.m. on Monday, March 23. Daniel, can someone meet them at the front desk for sign-in and the biosafety briefing? Could you also send me your site rules and PPE requirements, so I can brief the team ahead of time?

Greg

---

## 7. Message from Ginind: training plan and site rules

**From:** Daniel Okafor <dokafor@ginindvetlabs.com>
**To:** Gregory Hollins <ghollins@drivuthdx.com>
**Cc:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>; Raj Subramaniam <rsubramaniam@drivuthdx.com>; Dr. Helena J. Forsgate <quality@ginindvetlabs.com>
**Date:** Monday, March 9, 2026, 11:16 a.m. EST
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Greg,

Attached are our *Visitor and Contractor Site Rules (Rev. 7)* and our *Biosafety Level 2 Laboratory Entry Procedure*. Main points for your team:

- Sign in at the front desk and wear a visitor badge at all times.
- Lab coat, safety glasses and nitrile gloves inside the testing areas. We provide coats and glasses. Gloves are at every bench.
- No food or drink past the red line.
- Before touching any existing instrument, check with the bench lead that it has been decontaminated and tagged.
- Hot work and drilling need a facilities permit 24 hours in advance. I don't expect either for this job.

Someone from my team will meet Kyle and Darnell at 7:00 a.m. on the 23rd.

**Training.** Here's our proposed Columbus plan, built to finish operator training before PQ starts:

| Date | Session | Trainees |
|---|---|---|
| Wed, March 25 | ImmunoStation 4 operator training (day 1 of 2) | 8 technologists (immunoassay bench) |
| Thu, March 26 | ImmunoStation 4 operator training (day 2 of 2) | Same 8 |
| Wed, March 25 | ChemPro 900 operator training (day 1 of 2) | 8 technologists (chemistry bench) |
| Thu, March 26 | ChemPro 900 operator training (day 2 of 2) | Same 8 |
| Fri, March 27 to Wed, April 1 | PQ and verification, with applications specialists on site March 27, 30 and 31 | Bench leads |

We'll take the key operator training (two people per model) at your Eden Prairie facility rather than on site. Please send us dates in May. We'll cover our own travel.

Helena has asked that the PQ protocol templates for precision, method comparison and analytical range arrive by March 18, so she can approve our verification plan before the 27th.

Daniel

*Attachments: Ginind_Visitor_Contractor_Site_Rules_Rev7.pdf; Ginind_BSL2_Entry_Procedure.pdf*

---

## 8. Message from Drivuth: remaining surveys and Marlborough freight route

**From:** Raj Subramaniam <rsubramaniam@drivuthdx.com>
**To:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>
**Cc:** Gregory Hollins <ghollins@drivuthdx.com>; Renata Alvarez <ralvarez@ginindvetlabs.com>; Joel Haverkamp <jhaverkamp@ginindvetlabs.com>; Mei-Lin Castellanos <mcastellanos@ginindvetlabs.com>; Sean Kilbride <skilbride@ginindvetlabs.com>
**Date:** Thursday, March 12, 2026, 5:40 p.m. EDT
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Priya and all,

All four remaining surveys are done. Final Site Readiness Checklists for Norcross, Centennial, Salem and Marlborough are attached. Summary of the open items:

**Norcross (survey March 5).** The ChemPro position needs a new water line from the polishing unit, about 6 meters. The checklist lists it as Ginind's item. Renata says facilities can do it the week of March 23. No other issues.

**Centennial (survey March 6).** The building is at about 1,780 meters elevation. That doesn't affect the ChemPro, but we'll set the ImmunoStation incubator altitude parameter during OQ, as we do at all high-elevation sites. Joel confirmed the network drop for the ImmunoStation is already live.

**Salem (survey March 10).** No issues. Mei-Lin's team had already prepared both positions from the template checklist we sent in February.

**Marlborough (survey March 11, in person).** Two points:

1. **Freight route.** The shared dock has a 2.4-meter door, which is fine. The freight elevator is 140 × 210 cm inside, rated at 1,600 kg. The ChemPro crate (168 × 112 cm) fits, but it can't be tilted, so it has to go up flat on a pallet jack. That works, with about 20 cm to spare. We'll send a smaller jack for that site.
2. **Dock booking.** The neighbor has the dock booked every weekday morning until 11:00 a.m. Sean says our deliveries should arrive between 11:30 a.m. and 5:30 p.m. That falls within your Marlborough receiving hours, and I'll tell the carrier.

**Proposed delivery dates.** All are within five Business Days before each window opens:

| Customer Laboratory | Installation Window | Proposed delivery date |
|---|---|---|
| Columbus | March 23 to April 3 | Wednesday, March 18 (confirmed with receiving) |
| Norcross | April 6 to April 17 | Wednesday, April 1 |
| Centennial | April 13 to April 24 | Wednesday, April 8 |
| Salem | April 20 to May 1 | Thursday, April 16 |
| Marlborough | April 20 to May 1 | Thursday, April 16, afternoon slot |

Salem and Marlborough share a window. We'll staff them with separate teams: Kyle's team moves from Centennial to Salem, and a team from our Northeast service group covers Marlborough. Greg will send those names at least five Business Days before each install.

Raj

*Attachments: Site_Readiness_Checklists_Norcross_Centennial_Salem_Marlborough.zip*

---

## 9. Message from Ginind: Columbus readiness confirmation

**From:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>
**To:** Gregory Hollins <ghollins@drivuthdx.com>
**Cc:** Raj Subramaniam <rsubramaniam@drivuthdx.com>; Daniel Okafor <dokafor@ginindvetlabs.com>; Marcus Reyes <mreyes@ginindvetlabs.com>; Dr. Helena J. Forsgate <quality@ginindvetlabs.com>
**Date:** Monday, March 16, 2026, 8:05 a.m. EDT
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Greg,

This is Ginind's written confirmation under Section 4.2 of the SOW that we have completed the Customer items on the Columbus Site Readiness Checklist (v3). Specifically:

- [x] Two dedicated 20-amp circuits installed at the chemistry bench (completed March 9; facilities sign-off attached).
- [x] Existing 3 kVA online UPS units in place at both ChemPro positions. Battery runtime to be verified during IQ, as agreed.
- [x] Type II water feed run to valves within 1.5 m of both ChemPro positions. Conductivity on March 12 was 0.7 µS/cm.
- [x] Floor drain access confirmed at both ChemPro positions.
- [x] Bench positions cleared and marked. The two retired instruments will be removed on March 19, after decontamination.
- [x] Network drops live at all four positions, on the instrument VLAN.
- [x] Firewall change approved for outbound traffic to the Drivuth remote diagnostic gateway. It goes live in tonight's change window.
- [x] Secure crate storage in the Building B receiving cage (climate-controlled, 18 to 24 °C) reserved March 18 to 23.
- [x] Dock slot booked for March 18, 9:00 to 11:00 a.m.

Marcus confirms that Anika's interface specifications came in on Friday the 13th as promised. The middleware vendor has started the drivers and expects them in our test environment by March 24. That's in time for interface testing on March 25 and 26.

Helena says she received the IQ and OQ protocols on March 6 and has no comments.

Two small requests:

1. Please add Daniel and Marcus to the distribution list for the biweekly status reports.
2. For the ImmunoStations, we'll want to verify both the heartworm and FeLV/FIV kits during PQ. Please make sure Oksana brings the kit control lot information for the lots we'll be using. Our receiving team says those lots arrive on March 20.

Thanks to you and Raj for the fast turnaround on all of this.

Priya

*Attachment: Columbus_Facilities_SignOff_2026-03-09.pdf*

---

## 10. Message from Drivuth: delivery tracking and first status report

**From:** Gregory Hollins <ghollins@drivuthdx.com>
**To:** Priya Venkataraman <pvenkataraman@ginindvetlabs.com>
**Cc:** Raj Subramaniam <rsubramaniam@drivuthdx.com>; Daniel Okafor <dokafor@ginindvetlabs.com>; Marcus Reyes <mreyes@ginindvetlabs.com>; Dr. Helena J. Forsgate <quality@ginindvetlabs.com>; Oksana Petrenko <opetrenko@drivuthdx.com>; Teresa Lindqvist <tlindqvist@drivuthdx.com>
**Date:** Thursday, March 19, 2026, 9:42 a.m. CDT
**Subject:** RE: Ginind / Drivuth: Analyzer rollout, site readiness and scheduling

Priya,

Thanks for the readiness confirmation. Updates ahead of the install:

**Delivery.** All four Columbus crates and two accessory cartons arrived yesterday at 9:35 a.m. Your receiving team signed for them, and Daniel's team moved them to the Building B cage. The serial numbers on the bills of lading match the units allocated to Ginind:

| Model | Serial number | Software version |
|---|---|---|
| DRX ChemPro 900 | CP9-26-01147 | 5.4.1 |
| DRX ChemPro 900 | CP9-26-01152 | 5.4.1 |
| DRX ImmunoStation 4 | IS4-25-00883 | 3.2.0 |
| DRX ImmunoStation 4 | IS4-26-00019 | 3.2.0 |

The tilt and shock indicators on all crates were intact on arrival. Kyle will record them again at uncrating.

**Distribution list.** Daniel and Marcus are now on the status report list.

**PQ support.** Oksana will bring the kit control certificates of analysis for the heartworm and FeLV/FIV lots shipping on March 20. She'll have the lot-specific control ranges loaded on the ImmunoStations before PQ. Teresa will cover the ChemPro PQ. Both will be on site March 27, 30 and 31, and remote after that until Acceptance.

**PQ templates.** Teresa sent Helena the precision, method comparison and analytical measurement range templates on March 17, plus the positive and negative percent agreement template for the Reagent Kits. Helena, please tell Teresa if anything needs changing to fit your verification plan.

**Key operator training.** Our Eden Prairie training center has two-person seats open for both models on May 12 to 14 and May 19 to 21. Let me know which week suits you.

**Status report.** The first biweekly status report is attached. Summary:

- **Columbus:** On track. Installation starts Monday, March 23 at 7:00 a.m. IQ/OQ March 23 and 24. Interface testing March 25 and 26. Operator training March 25 and 26. PQ from March 27.
- **Norcross:** On track. Survey complete. Customer water line due the week of March 23. Delivery planned for April 1.
- **Centennial:** On track. Survey complete. Delivery planned for April 8.
- **Salem:** On track. Survey complete. Delivery planned for April 16.
- **Marlborough:** On track. Survey complete. Freight route confirmed with a smaller pallet jack. Afternoon delivery slot on April 16.
- **Open risks:** (1) Middleware driver delivery on March 24 is on the critical path for Columbus interface testing. If it slips, we'll start interface testing on the ChemPros first and do the ImmunoStations on March 27. (2) We'll record the UPS battery runtime check in IQ.
- **No changes proposed to any Installation Window.**

Talk to you at 1:00 p.m. Eastern today.

Greg

Gregory Hollins
Manager, Installation Services
Drivuth Diagnostics, Inc.
1250 Lakeshore Technology Drive, Eden Prairie, Minnesota 55344
Tel: (952) 555-0148

*Attachment: Ginind_Rollout_Status_Report_01_2026-03-19.pdf*

---

*End of thread.*