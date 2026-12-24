# Implementation Email Thread: Knee Planning Module (Order Form No. 1)

**Export note:** Messages exported from the Nogon Orthopedics, Inc. mailbox of Kevin S. Albright on May 20, 2026. Messages appear in chronological order. Signature blocks are abbreviated after first appearance. Attachments are listed but not reproduced.

---

## Message 1

**From:** Priya N. Raman <praman@peipartsurgical.com>
**To:** Kevin S. Albright <kalbright@nogonortho.com>
**Cc:** Jordan K. Whitfield <jwhitfield@peipartsurgical.com>; Alicia M. Brandt <abrandt@peipartsurgical.com>; Margaret L. Hensley <mhensley@nogonortho.com>
**Date:** Friday, January 16, 2026, 9:12 AM ET
**Subject:** Nogon / Peipart – Knee Planning Module kickoff (Order Form PSS-NOG-2026-001)

Kevin,

Congratulations to both teams on getting Order Form No. 1 signed yesterday. I am Peipart's implementation project manager and will act as Peipart's project lead under Section 5.3 of the Order Form. Jordan Whitfield is your dedicated customer success manager and is copied here. He will stay with the account after go-live.

To meet milestone M1 (kickoff within 5 Business Days after execution), I suggest one of these slots for the joint kickoff:

- Tuesday, January 20, 2:00–3:30 PM ET
- Wednesday, January 21, 10:00–11:30 AM ET

Proposed agenda:

1. Introductions and confirmation of project leads on both sides
2. Walk-through of the Exhibit B target milestones (M1 through M8)
3. Site contacts and Site IT contacts for the eight Sites in Exhibit A
4. SSO (SAML 2.0) prerequisites and the identity provider administrator contacts
5. Imaging intake: which Sites want SFTP, which want DICOMweb, and which want neither for now
6. Implant Template formats and the M3 submission date of February 6
7. Governance: weekly status call cadence, status notes, RAID log
8. Next steps toward the implementation plan, which is due within 15 Business Days after execution (by February 5)

Before the call I will send our standard Site intake questionnaire and the Implant Template format specification from the Documentation.

Best regards,

Priya N. Raman
Implementation Project Manager
Peipart Surgical Systems, LLC
4100 Meridian Park Drive, Suite 600, Raleigh, NC 27617
+1 919 555 0187

---

## Message 2

**From:** Kevin S. Albright <kalbright@nogonortho.com>
**To:** Priya N. Raman <praman@peipartsurgical.com>
**Cc:** Jordan K. Whitfield; Alicia M. Brandt; Margaret L. Hensley; Sanjay Kulkarni <skulkarni@nogonortho.com>; Lauren E. Pratt <lpratt@nogonortho.com>
**Date:** Friday, January 16, 2026, 11:47 AM ET
**Subject:** RE: Nogon / Peipart – Knee Planning Module kickoff (Order Form PSS-NOG-2026-001)

Priya,

Thanks, and good to meet you. Tuesday, January 20 at 2:00 PM ET works for us. I will be Nogon's project lead. I am also copying:

- **Sanjay Kulkarni**, Manager, Identity and Access Management. He owns our Okta tenant and will lead SSO configuration on our side.
- **Lauren E. Pratt**, Senior Manager, Implant Data Engineering. Her team owns the CAD and sizing data for the Meridian and Arclight systems and will prepare the Implant Template submission.

Margaret has asked to attend the first fifteen minutes. Please send the questionnaire and format spec when ready. On imaging intake, I already know that Lakeview (Site 2) and Gulf Coast (Site 8) want DICOMweb. Great Plains (Site 3) and Cascade (Site 7) want SFTP. The other Sites will upload manually through the browser for now. The Surgeon Education Center in Warsaw (Site 1) will not need an imaging channel at all.

Kevin

Kevin S. Albright
Director, Digital Surgery Operations
Nogon Orthopedics, Inc.
2250 Lakeshore Industrial Parkway, Warsaw, IN 46580
+1 574 555 0163

---

## Message 3

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Alicia M. Brandt; Margaret L. Hensley; Sanjay Kulkarni; Lauren E. Pratt; Marcus D. Feld <mfeld@peipartsurgical.com>
**Date:** Friday, January 16, 2026, 3:05 PM ET
**Subject:** RE: Nogon / Peipart – Knee Planning Module kickoff (Order Form PSS-NOG-2026-001)
**Attachments:** Peipart_Site_Intake_Questionnaire_v4.xlsx; KPM_Implant_Template_Format_Spec_v2.3.pdf; Peipart_SSO_SAML_Setup_Guide.pdf

Kevin,

Invitation for Tuesday is on its way. I have added Marcus Feld, our lead Template Engineer, so Lauren's team has a direct contact for template questions.

Attached:

1. **Site intake questionnaire.** One tab per Site. Please complete Site name, address, surgical schedule start times, Site IT contact, preferred imaging intake method, and the initial list of Authorized Users. There is no cap on Authorized Users under Section 1.3 of the Order Form, so the list is only for provisioning convenience.
2. **Implant Template format specification v2.3.** This is the current Documentation for template submissions under Section 4.2 of the Agreement. Section 4 covers the STEP/STL geometry requirements, and Section 6 covers the sizing matrix.
3. **SSO setup guide.** It covers SAML 2.0 metadata exchange, attribute mapping and testing against the non-production tenant.

I have also noted the intake channel split: DICOMweb for Sites 2 and 8, SFTP for Sites 3 and 7, browser upload elsewhere. We will configure the channels as part of the implementation services under Section 1.5 of the Order Form.

Priya

---

## Message 4

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Alicia M. Brandt; Margaret L. Hensley; Sanjay Kulkarni; Lauren E. Pratt; Marcus D. Feld
**Date:** Tuesday, January 20, 2026, 5:22 PM ET
**Subject:** Kickoff summary and actions – Nogon Knee Planning Module

All,

Thank you for a productive kickoff. With this meeting, M1 is complete. Summary below.

**Project leads.** Priya Raman (Peipart) and Kevin Albright (Nogon), as required by Section 5.3 of the Order Form. Weekly status calls will be on Thursdays at 11:00 AM ET until Go-Live at all initial Sites. Peipart will circulate a written status note after each call.

**Milestones.** The Exhibit B targets are confirmed as the baseline for the implementation plan:

| Milestone | Target |
|---|---|
| M2 – Tenant Provisioning | January 30, 2026 |
| M3 – Template Submission | February 6, 2026 |
| M4 – Template Validation | February 27, 2026 |
| M5 – Training | March 6, 2026 |
| M6 – Go-Live, Wave 1 (Sites 1–4) | March 16, 2026 |
| M7 – Go-Live, Wave 2 (Sites 5–8) | April 13, 2026 |
| M8 – Hypercare Exit | May 13, 2026 |

**Actions**

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Return Site intake questionnaire for all eight Sites | K. Albright | Jan 27 |
| 2 | Provide Okta SAML metadata and test user accounts | S. Kulkarni | Jan 26 |
| 3 | Provision non-production tenant; send SP metadata | Peipart (M. Feld / platform team) | Jan 23 |
| 4 | Confirm template submission package scope (Meridian TKS CR/PS, Meridian Revision, Arclight Partial) | L. Pratt | Jan 23 |
| 5 | Circulate draft implementation plan | P. Raman | Jan 30 |
| 6 | Confirm train-the-trainer attendees (up to four sessions) | K. Albright | Feb 6 |

**Other points**

- Margaret confirmed that Nogon's purchase order will be issued before the first invoice, as Section 4.5 of the Order Form requires. Alicia will hold the first Implementation Fee installment invoice until she receives the PO number.
- Jordan confirmed that the non-production environment is for configuration, template validation and training only. Under Section 2.3 of the Order Form, no Per-Case Fees accrue for case files created there.
- Sanjay asked whether Peipart supports SP-initiated and IdP-initiated SSO. We do, and both will be tested in non-production.

Priya

---

## Message 5

**From:** Lauren E. Pratt <lpratt@nogonortho.com>
**To:** Marcus D. Feld <mfeld@peipartsurgical.com>
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Thursday, January 22, 2026, 4:40 PM ET
**Subject:** Template submission scope – Meridian and Arclight

Marcus,

Confirming scope for the M3 submission:

- **Nogon Meridian Total Knee System.** Cruciate-retaining and posterior-stabilized femoral components, sizes 1–10. Tibial baseplates, sizes 1–9. CR and PS polyethylene inserts, 9–19 mm. Patellar buttons, 26–41 mm.
- **Nogon Meridian Revision Knee System.** Revision femoral and tibial components with stem extensions and augments.
- **Nogon Arclight Partial Knee System.** Medial and lateral femoral and tibial components.

One question on spec v2.3, Section 6.2. Our sizing matrix for the Meridian Revision augments is published in 2 mm increments, but the spec example shows 1 mm. Do you need interpolated data, or can we submit as published?

Lauren

Lauren E. Pratt
Senior Manager, Implant Data Engineering
Nogon Orthopedics, Inc.

---

## Message 6

**From:** Marcus D. Feld <mfeld@peipartsurgical.com>
**To:** Lauren E. Pratt
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Friday, January 23, 2026, 10:15 AM ET
**Subject:** RE: Template submission scope – Meridian and Arclight

Lauren,

Submit as published. The 1 mm example is only illustrative. The templating engine snaps to whatever increments the sizing matrix defines, so 2 mm augments will display correctly in the planner. Please do not interpolate. Under Section 4.2 of the Agreement we load templates as provided and do not modify them unless you direct us to in writing.

Scope confirmed as listed. I will expect the package by February 6.

Marcus

Marcus D. Feld
Lead Template Engineer
Peipart Surgical Systems, LLC

---

## Message 7

**From:** Sanjay Kulkarni <skulkarni@nogonortho.com>
**To:** Priya N. Raman
**Cc:** Kevin S. Albright; Marcus D. Feld
**Date:** Monday, January 26, 2026, 8:58 AM ET
**Subject:** Okta SAML metadata – Peipart non-production
**Attachments:** nogon_okta_idp_metadata_nonprod.xml

Priya,

Attached is our IdP metadata for the non-production integration. Attribute mapping:

- `email` → user principal name
- `givenName`, `sn`
- `nogonRole` → one of `clinical_specialist`, `surgeon`, `site_admin`, `account_admin`
- `nogonSite` → Site code (S01–S08, matching the Exhibit A numbering)

I have created five test accounts. I will send credentials through your secure share, not by email.

Sanjay

---

## Message 8

**From:** Priya N. Raman
**To:** Sanjay Kulkarni
**Cc:** Kevin S. Albright; Marcus D. Feld; Jordan K. Whitfield
**Date:** Friday, January 30, 2026, 6:10 PM ET
**Subject:** RE: Okta SAML metadata – Peipart non-production – M2 complete

Sanjay, Kevin,

M2 is complete today, on target:

- Nogon tenant created (tenant ID: NOG-PROD-01; non-production mirror NOG-NP-01)
- Non-production environment available at the Nogon-specific URL sent separately
- SSO configured in non-production. Both SP-initiated and IdP-initiated flows tested successfully with three of the five test accounts. The remaining two accounts have the `nogonSite` attribute blank, so they land on the "no Site assigned" screen. That is expected behavior, but please populate the attribute when convenient.
- The `nogonRole` values are mapped to Peipart permission sets. The mapping table is in the draft implementation plan.

The draft implementation plan was circulated to Kevin this morning (action 5).

Priya

---

## Message 9

**From:** Kevin S. Albright
**To:** Priya N. Raman
**Cc:** Jordan K. Whitfield; Margaret L. Hensley
**Date:** Tuesday, February 3, 2026, 2:31 PM ET
**Subject:** Implementation plan – Nogon comments
**Attachments:** Nogon_KPM_Implementation_Plan_v0.9_NogonComments.docx

Priya,

Our comments on the draft plan are attached. The main points:

1. **Wave 1 sequencing.** Please move St. Ambrose (Site 4) to the second day of the Wave 1 go-live week. Their surgical schedule is heaviest on Mondays.
2. **Go-live support days.** The Order Form includes one on-site go-live support day per initial Site. We would like Gulf Coast (Site 8) to have its day on April 14, not April 13, because of a credentialing visit on the 13th.
3. **Train-the-trainer.** Nogon will use all four sessions. Two will be in Warsaw (February 25 and March 4) and two remote (February 27 and March 5).
4. **RAID log.** Please add a line for vendor credentialing at each hospital Site. Some Sites take two to three weeks to clear new vendor personnel.

With those changes we can sign off by Thursday, which keeps us within the February 5 date.

Kevin

---

## Message 10

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Margaret L. Hensley
**Date:** Wednesday, February 4, 2026, 1:18 PM ET
**Subject:** RE: Implementation plan – Nogon comments
**Attachments:** Nogon_KPM_Implementation_Plan_v1.0.pdf

Kevin,

All four comments are accepted and reflected in v1.0, attached.

- Site 4 is now on day two of the Wave 1 week (Tuesday, March 17). Sites 1–3 are on Monday, March 16. The Wave 1 milestone date of March 16 remains the target for the first three Sites, and Site 4 follows the next day. I have recorded that in the plan as a refinement of M6 under Exhibit B, Section B.2. It is not a slippage.
- Site 8's on-site day is moved to April 14.
- Train-the-trainer dates are scheduled as you proposed.
- Vendor credentialing has been added to the RAID log as risk R-07. Our field team will submit packets to each hospital Site this week.

If v1.0 works for you, please reply "approved" and we will treat the plan as agreed under Section 5.2 of the Order Form and Section 4.1 of the Agreement.

Priya

---

## Message 11

**From:** Kevin S. Albright
**To:** Priya N. Raman
**Cc:** Jordan K. Whitfield; Margaret L. Hensley
**Date:** Thursday, February 5, 2026, 9:02 AM ET
**Subject:** RE: Implementation plan – Nogon comments

Approved. Thanks for the quick turnaround.

Kevin

---

## Message 12

**From:** Lauren E. Pratt
**To:** Marcus D. Feld
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Friday, February 6, 2026, 3:47 PM ET
**Subject:** M3 – Implant Template submission package
**Attachments:** [Secure transfer link – NOG_KPM_Templates_20260206.zip, 4.2 GB]

Marcus,

The M3 submission package is uploaded through the secure transfer link. Contents:

- Meridian TKS CR and PS: geometry (STEP and STL), sizing matrix, compatibility table
- Meridian Revision: geometry, sizing matrix including 2 mm augments, stem compatibility table
- Arclight Partial: geometry, sizing matrix
- Manifest with SHA-256 checksums for each file

Please confirm receipt and checksum validation.

Lauren

---

## Message 13

**From:** Marcus D. Feld
**To:** Lauren E. Pratt
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Monday, February 9, 2026, 10:26 AM ET
**Subject:** RE: M3 – Implant Template submission package

Lauren,

Received. All 1,284 files validated against the manifest checksums. M3 is complete.

We are starting validation and loading now and will notify Kevin when each system is ready for Nogon's review under Section 5.4 of the Order Form. We expect the Arclight Partial system first, followed by Meridian TKS and then Meridian Revision.

Marcus

---

## Message 14

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Margaret L. Hensley; Alicia M. Brandt
**Date:** Thursday, February 12, 2026, 12:40 PM ET
**Subject:** Weekly status note – Week 4

Kevin,

Status note following today's call.

**Overall status: Green**

- M1, M2, M3 complete. Implementation plan v1.0 agreed February 5.
- **Templates.** Arclight Partial is loaded in non-production and ready for Nogon review. Notification sent to Lauren today. Meridian TKS is expected February 18, and Meridian Revision February 24. Both are within the M4 target of February 27.
- **SSO.** All five test accounts are working. Production SSO cut-over is scheduled for the week of March 9.
- **Imaging intake.** The DICOMweb endpoint for Lakeview (Site 2) passed connectivity testing. Gulf Coast (Site 8) IT has asked for a firewall change window on February 20. SFTP credentials have been issued to Great Plains (Site 3) and Cascade (Site 7).
- **Credentialing (R-07).** Packets have been submitted to Sites 2, 4, 7 and 8. Site 4 has confirmed clearance. The others are pending.
- **Commercial.** Alicia confirms Nogon's PO number 4500-118327 was received on February 2. The first Implementation Fee installment invoice was issued on February 3 against that PO.

**Next week:** Meridian TKS loading; Site 8 firewall window; Arclight review by Nogon.

Priya

---

## Message 15

**From:** Lauren E. Pratt
**To:** Marcus D. Feld
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Wednesday, February 18, 2026, 5:55 PM ET
**Subject:** Arclight review – one nonconformity

Marcus,

We have reviewed Arclight Partial in non-production. All lateral components are correct. On the medial side, the size 4 tibial component is displaying the size 3 posterior slope geometry. It looks like a file-mapping error on load, not a problem with our source data. The manifest shows the correct file for size 4.

Everything else in Arclight is approved. Please correct the size 4 medial tibial component and resubmit it for review.

Lauren

---

## Message 16

**From:** Marcus D. Feld
**To:** Lauren E. Pratt
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Friday, February 20, 2026, 11:30 AM ET
**Subject:** RE: Arclight review – one nonconformity

Lauren,

Confirmed. The load script mapped the size 3 slope file to both sizes 3 and 4 on the medial side. We have corrected the mapping and reloaded size 4 from your original file without modification. It is ready for re-review in non-production now, within the five Business Days allowed under Section 5.4 of the Order Form.

We also re-ran the mapping check across Meridian TKS before it was released to you this week, and found no similar issues.

Marcus

---

## Message 17

**From:** Lauren E. Pratt
**To:** Marcus D. Feld
**Cc:** Kevin S. Albright; Priya N. Raman
**Date:** Monday, February 23, 2026, 9:14 AM ET
**Subject:** RE: Arclight review – one nonconformity

Marcus,

Size 4 medial is now correct. Arclight Partial is approved in full.

Lauren

---

## Message 18

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Margaret L. Hensley; Lauren E. Pratt; Marcus D. Feld
**Date:** Friday, February 27, 2026, 4:20 PM ET
**Subject:** M4 complete – all templates loaded

Kevin,

M4 is complete today. All three systems in Section 1.4 of the Order Form are validated and loaded in non-production:

| System | Loaded | Nogon review status |
|---|---|---|
| Arclight Partial Knee | Feb 12 | Approved Feb 23 |
| Meridian Total Knee (CR/PS) | Feb 18 | Under review (due Mar 4) |
| Meridian Revision Knee | Feb 24 | Under review (due Mar 10) |

Under Exhibit B, Section B.3, all three must be approved by Nogon before Go-Live, so Meridian Revision approval by March 10 is on the critical path for Wave 1. Lauren has told me her team expects to finish well before that date.

The first train-the-trainer session ran in Warsaw on February 25, and the remote session took place this morning. Attendance records are in the shared folder.

Priya

---

## Message 19

**From:** Lauren E. Pratt
**To:** Priya N. Raman; Marcus D. Feld
**Cc:** Kevin S. Albright
**Date:** Wednesday, March 4, 2026, 2:02 PM ET
**Subject:** Meridian TKS and Meridian Revision – approved

Priya, Marcus,

Both Meridian systems are approved with no nonconformities. All Implant Templates listed in Section 1.4 are now approved by Nogon.

Lauren

---

## Message 20

**From:** Jordan K. Whitfield <jwhitfield@peipartsurgical.com>
**To:** Kevin S. Albright
**Cc:** Priya N. Raman; Margaret L. Hensley
**Date:** Friday, March 6, 2026, 3:36 PM ET
**Subject:** M5 complete and Wave 1 readiness

Kevin,

The final train-the-trainer session (remote) ran yesterday, so all four sessions are delivered and M5 is complete. Nogon now has eleven clinical specialists certified as internal trainers.

Wave 1 readiness checklist (Exhibit B, Section B.3 criteria):

| Site | Production provisioned | SSO tested | Imaging intake tested | Templates approved | Trained user can create/sign off plan |
|---|---|---|---|---|---|
| 1 – Surgeon Education Center | Yes | Yes | N/A (not requested) | Yes | Scheduled Mar 16 |
| 2 – Lakeview Regional | Yes | Yes | Yes (DICOMweb) | Yes | Scheduled Mar 16 |
| 3 – Great Plains | Yes | Yes | Yes (SFTP) | Yes | Scheduled Mar 16 |
| 4 – St. Ambrose | Yes | Yes | N/A (browser upload) | Yes | Scheduled Mar 17 |

Production SSO cut-over is set for Tuesday, March 10, 7:00 PM ET. Sanjay has confirmed.

I will be on site at Lakeview on March 16, and our clinical applications specialist, Dana Ortiz, will be at Great Plains. Remote coverage for Site 1 and Site 4 support is in the plan.

Jordan

Jordan K. Whitfield
Customer Success Manager
Peipart Surgical Systems, LLC

---

## Message 21

**From:** Jordan K. Whitfield
**To:** Kevin S. Albright
**Cc:** Priya N. Raman; Margaret L. Hensley; Alicia M. Brandt
**Date:** Tuesday, March 17, 2026, 6:48 PM ET
**Subject:** Wave 1 Go-Live – complete

Kevin,

Wave 1 is live.

- Sites 1, 2 and 3 went live on Monday, March 16. At each Site, an Authorized User created and signed off a surgical plan in production.
- Site 4 (St. Ambrose) went live today, March 17. Dr. Halvorsen signed off the first plan at 7:42 AM.
- Hypercare for Wave 1 runs from today through April 16. Dana Ortiz is the named clinical applications specialist during Site surgical hours, and we will run daily triage of tickets raised by Sites 1–4, as described in Exhibit B, Section B.4.

Alicia has asked me to note that the second Implementation Fee installment falls due on Go-Live at the first Site listed in Exhibit A, which occurred on March 16. She will issue that invoice against PO 4500-118327.

Two minor tickets were raised today, both Severity 4. One was a request to add Site logos to the PDF plan export header. The other was a question about default alignment settings. Both are logged in the portal.

Jordan

---

## Message 22

**From:** Margaret L. Hensley <mhensley@nogonortho.com>
**To:** Jordan K. Whitfield; Priya N. Raman
**Cc:** Kevin S. Albright; Alicia M. Brandt
**Date:** Wednesday, March 18, 2026, 8:05 AM ET
**Subject:** RE: Wave 1 Go-Live – complete

Jordan, Priya,

Well done to both teams. The surgeons at Lakeview have been very positive. Please include the Site logo request in the surgeon feedback summary for our first executive business review.

Margaret

Margaret L. Hensley
Senior Vice President, Digital Surgery
Nogon Orthopedics, Inc.

---

## Message 23

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Margaret L. Hensley
**Date:** Thursday, April 2, 2026, 12:15 PM ET
**Subject:** Weekly status note – Week 11 – Wave 2 readiness

Kevin,

**Overall status: Green**

- **Wave 1 hypercare.** 23 tickets in total: 0 Severity 1, 2 Severity 2 (both resolved within target), 9 Severity 3, 12 Severity 4. The Site logo enhancement is scheduled for the April Update. Under Section 2.4 of the Agreement it does not change workflows or clinical outputs, so no advance notice period applies, but release notes will be posted.
- **Wave 2 Sites:**
  - Site 5 (Desert Valley) and Site 6 (Piedmont): provisioned in production; SSO tested; browser upload confirmed.
  - Site 7 (Cascade): SFTP tested successfully on March 30. Credentialing cleared.
  - Site 8 (Gulf Coast): DICOMweb tested successfully after the February firewall change. Credentialing cleared March 27 (R-07 closed).
- **Go-Live.** Sites 5, 6 and 7 on Monday, April 13. Site 8's go-live date is also April 13, with on-site support on April 14, as agreed in the plan.

Priya

---

## Message 24

**From:** Jordan K. Whitfield
**To:** Kevin S. Albright
**Cc:** Priya N. Raman; Margaret L. Hensley
**Date:** Tuesday, April 14, 2026, 7:22 PM ET
**Subject:** Wave 2 Go-Live – complete

Kevin,

Wave 2 is live. Sites 5, 6, 7 and 8 all met the Go-Live criteria on April 13, and the first production plans were signed off at each Site that day. Dana and I were on site at Gulf Coast today for the go-live support day, and the orthopedic team there ran four cases through the planner.

M7 is complete on target. Wave 2 hypercare runs through May 13, which is also the M8 target.

Jordan

---

## Message 25

**From:** Jordan K. Whitfield
**To:** Kevin S. Albright
**Cc:** Priya N. Raman; Margaret L. Hensley; Lauren E. Pratt
**Date:** Friday, April 17, 2026, 3:10 PM ET
**Subject:** Wave 1 hypercare close-out report
**Attachments:** Nogon_KPM_Wave1_Hypercare_Closeout.pdf

Kevin,

The Wave 1 hypercare close-out report is attached, as required by Exhibit B, Section B.4. Highlights:

- 31 tickets raised by Sites 1–4 over the 30-day period, all resolved or scheduled for a named Update
- No Severity 1 Incidents
- Average Severity 2 Resolution time: 3 hours 40 minutes
- Surgeon adoption: 27 surgeons across Sites 2–4 have signed off at least one plan

Open item: Site 3 asked whether the long-leg X-ray import can accept a second calibration marker type. This is logged as a feature request through the surgeon advisory channel and will be covered in the next product roadmap review.

Jordan

---

## Message 26

**From:** Kevin S. Albright
**To:** Jordan K. Whitfield
**Cc:** Priya N. Raman; Margaret L. Hensley
**Date:** Monday, April 20, 2026, 10:44 AM ET
**Subject:** RE: Wave 1 hypercare close-out report

Jordan,

Thanks. The report is received and accepted. Please put the calibration marker request on the agenda for the first roadmap review. Margaret's office will send dates for that review and for the Q2 executive business review.

Separately, I spoke with Sanjay this morning. He wants to set up quarterly access reviews of Authorized User accounts with your support team, alongside our own deactivation process under Section 5.1 of the Agreement. Could you suggest a format?

Kevin

---

## Message 27

**From:** Jordan K. Whitfield
**To:** Kevin S. Albright
**Cc:** Priya N. Raman; Sanjay Kulkarni; Margaret L. Hensley
**Date:** Tuesday, April 21, 2026, 9:30 AM ET
**Subject:** RE: Wave 1 hypercare close-out report

Kevin,

Happy to set that up. I suggest we export an Authorized User list by Site, with last-login date and role, in the first week of each calendar quarter. Sanjay's team can reconcile it against Okta and send back any accounts to deactivate. Your account administrators keep control of deactivation, and we will flag any account with no log-in for 90 days. I will bring a sample export to the Q2 business review.

Jordan

---

## Message 28

**From:** Jordan K. Whitfield
**To:** Kevin S. Albright
**Cc:** Priya N. Raman; Margaret L. Hensley; Alicia M. Brandt
**Date:** Wednesday, May 13, 2026, 5:58 PM ET
**Subject:** M8 – Hypercare exit and Wave 2 close-out report
**Attachments:** Nogon_KPM_Wave2_Hypercare_Closeout.pdf

Kevin,

Wave 2 hypercare ended today, so M8 is complete and all Exhibit B milestones have been met. The Wave 2 close-out report is attached:

- 26 tickets raised by Sites 5–8, all resolved or scheduled
- No Severity 1 Incidents
- The Site 8 DICOMweb channel has run without interruption since the go-live week

With implementation complete, Priya will hand over to me as your day-to-day contact, and the weekly status calls will end. From June, Monthly Service Reports will go to Margaret and to the operational contacts you have designated, in line with Section 7.2 of the Order Form. Quarterly business reviews and the twice-yearly roadmap reviews continue under Sections 6.3 and 6.4 of the Order Form.

Thank you to everyone on the Nogon team.

Jordan

---

## Message 29

**From:** Priya N. Raman
**To:** Kevin S. Albright
**Cc:** Jordan K. Whitfield; Margaret L. Hensley; Lauren E. Pratt; Sanjay Kulkarni; Marcus D. Feld
**Date:** Thursday, May 14, 2026, 11:02 AM ET
**Subject:** RE: M8 – Hypercare exit and Wave 2 close-out report

All,

It has been a pleasure working with you. The final implementation plan (v1.0 with actuals), RAID log and both hypercare close-out reports are filed in the shared project folder. Jordan has full access. Marcus remains your contact for any additional template submissions under Section 1.4 of the Order Form.

Best regards,
Priya

---

## Message 30

**From:** Kevin S. Albright
**To:** Priya N. Raman; Jordan K. Whitfield
**Cc:** Margaret L. Hensley; Lauren E. Pratt; Sanjay Kulkarni; Marcus D. Feld
**Date:** Wednesday, May 20, 2026, 8:37 AM ET
**Subject:** RE: M8 – Hypercare exit and Wave 2 close-out report

Priya, Jordan,

Thank you. On Nogon's side we confirm that implementation is closed out. Lauren's team will start preparing the next template submission once the new Meridian sizes are released.

Kevin

---

*[End of exported thread]*