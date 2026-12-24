# Email Thread: Patient-Record Migration (Archway Platform to Gaisas Systems)

**Matter reference:** Project Sunrise, Post-Closing Integration
**Thread period:** November 10, 2026 to December 7, 2026
**Exported from:** Gaisas Dental Partners, LLC mail archive (Integration folder)

---

## 1. Kickoff and Proposed Approach

**From:** Owen Talbridge <otalbridge@gaisasdental.com>
**To:** Renata Szabo <rszabo@glameindhealth.com>
**Cc:** Priyanka Dhaliwal <pdhaliwal@gaisasdental.com>; Harlan Esposito <hesposito@gaisasdental.com>; Teresa Mulvaney <tmulvaney@gaisasdental.com>
**Date:** Tuesday, November 10, 2026, 9:14 AM
**Subject:** Patient-record migration: kickoff and Migration Plan draft

Renata,

Thanks for making time on Friday's coordinator call. As discussed, I am putting the migration workstream on email so that we have a running record for the Migration Plan under Section 5.4 of the A&R TSA.

Here is where we are on our side:

1. **Target platform.** We have finished vendor selection. The fourteen Clinics will move to Corvane Dental Cloud, the practice-management and imaging platform that Gaisas runs across its existing practices. Our contract with Corvane is in place, and Corvane has signed a business associate agreement with the Company. Priyanka Dhaliwal (Director of Clinical Systems) will lead the technical migration for us. She is copied here.

2. **Phasing.** We would like to move the Clinics in three geographic waves rather than in a single cutover. This lets us train front-office staff in manageable groups and keep a fallback position open if something goes wrong in the first wave. Our working proposal:
   - **Wave 1:** Downtown Brooklyn, Park Slope, Bay Ridge, Flatbush and Staten Island
   - **Wave 2:** Astoria, Jackson Heights, Forest Hills and Washington Heights
   - **Wave 3:** White Plains, Yonkers, New Rochelle, Hempstead and Hicksville

3. **What we need from Glameind to start.** To build the conversion mapping, Corvane needs:
   - the current Archway Platform data dictionary, or a schema export, for the patient, appointment, ledger, insurance, treatment-plan, clinical-notes and perio-charting tables;
   - a description of how the imaging repository stores radiographs and intraoral scans (native DICOM, or a proprietary wrapper), together with the file-naming and indexing conventions;
   - current record counts and storage volumes by Clinic; and
   - a list of any custom fields, templates or forms that Lumenrow configured on the Archway instance over the years.

4. **Test migrations.** We would like two full test migrations before Wave 1: one in late November on a de-identified or limited data set, and one in January on a full production copy.

I will circulate a first draft of the Migration Plan (v1.0) once we have the schema and volume information. Under the TSA the plan has to be agreed by the two Service Coordinators, so I will send it to you for comments before we treat it as final.

Best regards,
Owen

Owen Talbridge
Vice President, Integration
Gaisas Dental Partners, LLC

---

## 2. Re: Kickoff and Proposed Approach

**From:** Renata Szabo <rszabo@glameindhealth.com>
**To:** Owen Talbridge <otalbridge@gaisasdental.com>
**Cc:** Priyanka Dhaliwal; Harlan Esposito; Teresa Mulvaney; Marcus Feld <mfeld@glameindhealth.com>; Lena Odhiambo <lodhiambo@glameindhealth.com>
**Date:** Wednesday, November 11, 2026, 4:47 PM
**Subject:** RE: Patient-record migration: kickoff and Migration Plan draft

Owen,

Thanks. The three-wave approach works for us, and the groupings make sense from a support standpoint. I have copied Marcus Feld, our Archway Platform administrator, and Lena Odhiambo, who leads the patient-records repository. Both are on the key personnel list in Schedule B. They will handle the technical questions directly with Priyanka.

Responses to your item 3:

- **Schema.** Marcus can provide the Archway schema export for the Lumenrow instance. Archway treats the full data dictionary as its confidential information, so Marcus will share the field-level documentation through our secure portal rather than by email. We will provide it under the confidentiality terms of Section 6 of the TSA. If Corvane needs direct access, Archway has asked that Corvane sign Archway's standard data-conversion confidentiality acknowledgment. Marcus has the form.

- **Imaging.** Radiographs (bitewings, periapicals, panoramics and the CBCT volumes from the six Clinics with cone-beam units) are stored as native DICOM. Intraoral scans are stored as STL files with a JPEG thumbnail, linked to the patient chart by an Archway image index. Lena will send the index specification.

- **Volumes.** Approximate figures as of October 31:
  - Active patient charts (seen within the last 36 months): approximately 186,400
  - Inactive charts retained in the database: approximately 97,800
  - Imaging repository: approximately 41.2 TB, of which roughly 29 TB is CBCT data
  - Scanned documents (consent forms, medical histories, referral letters, EOBs): approximately 3.6 million files

  Lena will break these down by Clinic in the spreadsheet she sends.

- **Custom configuration.** There is a fair amount. Lumenrow Pediatric had several custom templates built in 2021 and 2022 for behavior-management documentation, nitrous oxide consent and caries-risk assessment, and there are around forty custom fields on the patient demographics screen. Marcus will inventory them.

On test migrations: the late-November test is feasible if we use a limited data set from one Clinic. We suggest Park Slope, which has a manageable chart count and both general and pediatric patients. A full production copy in January is also feasible. Because a full extract takes roughly four days to run, we will want to schedule it over a weekend.

One practical point. Migration assistance hours are billed at the Part 3 rates in Schedule A. Marcus and Lena will log time against the migration workstream separately from the monthly Hosting Services, so that it is broken out clearly on the invoices.

Happy to review v1.0 of the Migration Plan when it is ready.

Renata

Renata Szabo
Director, Shared Services
Glameind Health Holdings, Inc.

---

## 3. Technical Questions on Data Scope

**From:** Priyanka Dhaliwal <pdhaliwal@gaisasdental.com>
**To:** Marcus Feld <mfeld@glameindhealth.com>; Lena Odhiambo <lodhiambo@glameindhealth.com>
**Cc:** Owen Talbridge; Renata Szabo
**Date:** Friday, November 13, 2026, 11:02 AM
**Subject:** RE: Patient-record migration: data scope questions

Marcus, Lena,

Good to meet you both by email. I am leading the Corvane side of the conversion. Before Corvane builds the mapping, I have a set of scoping questions. Answers in line are fine.

1. **Ledger and balances.** Does Archway store patient ledger history at the transaction level, back to account inception, or does it roll prior years into a balance-forward entry? Corvane can import either, but we need to know which we are dealing with.

2. **Insurance aging.** Can open insurance claims be exported with their claim status, date of submission, payer claim number and any attachments (narratives, X-rays sent with the claim)? We want open claims to carry over so the revenue cycle team can keep working them in Corvane.

3. **Future appointments.** For each wave, we need an export of every future appointment with provider, operatory, procedure codes and appointment notes. We will freeze new bookings in Archway for that wave's Clinics at a set time on the cutover weekend.

4. **Perio charting.** Is perio charting stored as structured data (six-point pocket depths, bleeding points, recession, mobility, furcation) or only as an image or PDF of the chart?

5. **Tooth numbering.** Corvane uses Universal numbering with letters A through T for primary teeth. Does Archway store primary teeth the same way, or does it use an internal code that we will need to translate?

6. **Treatment plans.** Do proposed treatment plans export with their phase sequencing and the fee schedule in effect when the plan was presented?

7. **Clinical notes.** Are clinical notes plain text or rich text? Are there signature and lock attributes we need to preserve so that signed notes stay locked in Corvane?

8. **Audit trail.** Can Archway export the access and modification audit logs for patient charts? We do not intend to load them into Corvane. Harlan wants them archived as part of the Company's records.

Thanks in advance. I know this is a lot.

Priyanka

Priyanka Dhaliwal
Director of Clinical Systems
Gaisas Dental Partners, LLC

---

## 4. Re: Technical Questions on Data Scope

**From:** Marcus Feld <mfeld@glameindhealth.com>
**To:** Priyanka Dhaliwal <pdhaliwal@gaisasdental.com>
**Cc:** Lena Odhiambo; Owen Talbridge; Renata Szabo
**Date:** Monday, November 16, 2026, 3:21 PM
**Subject:** RE: Patient-record migration: data scope questions

Priyanka,

Answers below. Lena has added the imaging and document items.

1. **Ledger.** Transaction-level back to 2017. Charts that came over from the legacy system Lumenrow used before 2017 have a single balance-forward entry dated the original Archway go-live date. About 11% of active charts have that legacy entry.

2. **Insurance aging.** Yes. The open-claims export includes status, submission date, payer claim number, clearinghouse batch ID and links to attachments. Attachments export as separate files with a cross-reference table. One caution: claims that are in a "pending resubmission" status at the moment of extract will export with the original claim's data, not the corrected data, until they are resubmitted. We suggest Teresa's team clear the pending-resubmission queue for each wave before the freeze.

3. **Future appointments.** Yes, with all of the fields you listed. Appointment notes are capped at 2,000 characters in Archway, so nothing should be truncated if Corvane's limit is higher.

4. **Perio charting.** Structured data, with all six points per tooth plus bleeding, suppuration, recession, mobility and furcation. Charts from before 2019 that were scanned in from paper are PDFs only.

5. **Tooth numbering.** Archway displays A through T for primary teeth but stores them internally as codes 51 through 70. The export can render either. We recommend the display letters so that Corvane does not have to translate.

6. **Treatment plans.** Phases and sequencing export. The fee shown on each line is the fee captured when the plan was created. The export does not carry a link to the underlying fee schedule version.

7. **Clinical notes.** Rich text, stored as HTML fragments. Each note has a signed-by field, a signed timestamp and a lock flag. These all export.

8. **Audit trail.** Yes. Archway can produce chart-level audit logs as CSV. For the full history this is a very large export. We estimate roughly 600 GB uncompressed for the Lumenrow instance. We can run it as a separate job.

From Lena:

- **Imaging index.** The index specification is on the secure portal. Each image record carries patient ID, acquisition date, modality, tooth or region, Clinic, acquiring device and the DICOM study instance UID. CBCT volumes are multi-file studies, so they need to be moved as complete study folders.

- **Scanned documents.** These are stored as PDF or TIFF, each with a document-type tag. Lumenrow used 23 document-type tags. The list is in the custom configuration inventory.

- **Transfer method.** For the bulk imaging data, we think shipping encrypted drives will be faster than a network transfer. Archway's export throughput tops out at about 1.5 TB per day over SFTP. Encrypted drives with chain-of-custody documentation would cut the CBCT transfer from roughly three weeks to a few days. We would like Harlan's view on whether that is acceptable.

Marcus

Marcus Feld
Archway Platform Administrator
Glameind Health Holdings, Inc.

---

## 5. Privacy and Security Requirements

**From:** Harlan Esposito <hesposito@gaisasdental.com>
**To:** Lena Odhiambo <lodhiambo@glameindhealth.com>; Marcus Feld <mfeld@glameindhealth.com>
**Cc:** Priyanka Dhaliwal; Owen Talbridge; Renata Szabo
**Date:** Wednesday, November 18, 2026, 10:36 AM
**Subject:** RE: Patient-record migration: privacy and security requirements

Lena, Marcus,

Thanks for raising the transfer question early. Here are the Company's requirements for the transfers. I would like these written into the Migration Plan.

**Transfer of electronic data.**
- All network transfers must use SFTP with key-based authentication. Gaisas will provision dedicated credentials for the Glameind migration team and revoke them at the end of the project.
- Every extract file must be encrypted at rest with AES-256 before transfer.
- Corvane will send file-level checksums back after each load so that both sides can reconcile.

**Encrypted drives for imaging.** Acceptable, on these conditions:
- FIPS 140-2 validated, hardware-encrypted drives;
- the decryption key is never sent in the same package or channel as the drive;
- drives are carried by a bonded courier with signed chain-of-custody forms at every handoff, or hand-delivered by named Glameind or Gaisas staff;
- Glameind keeps a manifest of the contents of each drive (study counts by Clinic, not patient-level detail), and Corvane confirms receipt against the manifest; and
- once Corvane confirms a successful load, drives are wiped, with a certificate of sanitization.

**Access during migration.** Only the people on the migration team roster in the Migration Plan may run or handle extracts. Please send me the Glameind names so they can go on the roster.

**Audit logs.** We do want the full chart-level audit log export Marcus described. It can be a single job near the end of the project, as long as it covers the period through the final cutover.

**Retention and deletion.** After the final cutover, we will look for Glameind to follow the return-and-deletion process in Section 5.5 of the TSA, including the written certification of deletion. If Glameind has to keep any copy of Company data for a legal reason, please identify it so that I can document it in the Company's records. I understand from the TSA that the Business Associate Agreement continues to apply to anything retained.

**Incident handling.** Any lost drive, misdirected file or unauthorized access during migration should be reported to me under the notice provisions of the Business Associate Agreement. Please also copy Priyanka so that she can pause transfers if needed.

Thanks. None of this should be unusual, but I would rather have it written down.

Harlan

Harlan Esposito
Compliance Officer
Gaisas Dental Partners, LLC (Lumenrow Clinics)

---

## 6. Re: Privacy and Security Requirements

**From:** Renata Szabo <rszabo@glameindhealth.com>
**To:** Harlan Esposito <hesposito@gaisasdental.com>
**Cc:** Lena Odhiambo; Marcus Feld; Priyanka Dhaliwal; Owen Talbridge
**Date:** Thursday, November 19, 2026, 2:10 PM
**Subject:** RE: Patient-record migration: privacy and security requirements

Harlan,

We accept all of the requirements in your note. Lena will put them into the security section of the Migration Plan. Specifically:

- The Glameind migration team roster is Marcus Feld, Lena Odhiambo, Daniel Okonkwo (database administrator) and Sophie Laurent (application analyst). Any change will be notified to you and Priyanka in advance.
- We will use FIPS 140-2 drives from our existing stock. Our usual bonded courier already handles PHI shipments for our clinics. Keys will go to Priyanka by phone, separately from the drives.
- We will run the chart-level audit log export after the Wave 3 cutover so that it covers the full period.

On retention: we do not expect to keep any Company data after the Section 5.5 deletion apart from our own backups, which roll off on a 35-day cycle. Lena will confirm in writing when the last backup containing Company data has expired, and that confirmation will form part of the deletion certification. If anything else comes up, we will flag it to you directly.

Renata

---

## 7. Results of Test Migration 1 (Park Slope Limited Data Set)

**From:** Priyanka Dhaliwal <pdhaliwal@gaisasdental.com>
**To:** Marcus Feld; Lena Odhiambo
**Cc:** Owen Talbridge; Renata Szabo; Harlan Esposito; Teresa Mulvaney
**Date:** Monday, November 30, 2026, 5:58 PM
**Subject:** Test Migration 1: results and open items

All,

Corvane finished loading the Park Slope limited data set over the holiday weekend. The data set was 2,000 charts, chosen to include a mix of general and pediatric patients, and the transfer went through the SFTP process in Harlan's requirements. Overall the results are good. Summary:

**What worked**
- Patient demographics: 100% of records loaded. All 41 custom demographic fields mapped to Corvane fields or to Corvane custom fields.
- Ledger: transaction-level history reconciled to the penny for all charts. Legacy balance-forward entries came across as expected.
- Future appointments: 100% loaded with correct provider and operatory.
- Perio charts: structured data loaded and displays correctly in Corvane's perio module.
- Clinical notes: formatting preserved. Signed and locked notes remain locked.

**Open items**
1. **Imaging metadata.** About 3% of the radiograph records (61 of 2,034 studies) loaded without a tooth or region attribute. They are attached to the correct patient, but they do not appear in the correct position on Corvane's mount view. They all seem to be periapicals taken on one sensor model between 2019 and 2020.
2. **Primary teeth.** Despite the plan to use display letters, roughly 140 pediatric treatment-plan lines came across with numeric codes 51 to 70 rather than letters A to T. The completed-procedure history used letters correctly. It looks like the treatment-plan export follows a different setting.
3. **Scanned document tags.** Two of the 23 document-type tags ("Ortho Referral" and "Ortho Referral – External") seem to have been used interchangeably. Corvane would like to merge them into one tag. This is a Company decision rather than a Glameind one, and I am flagging it here so it can be recorded in the Migration Plan.
4. **Open claims.** Claim attachments came across, but the cross-reference table lists a few attachments under the claim's original submission date rather than the resubmission date. Teresa, please have someone check whether this matters for appeals.

None of this is a blocker. Before the January full-production test, I would like items 1 and 2 fixed at the export level rather than patched in Corvane.

Priyanka

---

## 8. Re: Test Migration 1 Results

**From:** Lena Odhiambo <lodhiambo@glameindhealth.com>
**To:** Priyanka Dhaliwal <pdhaliwal@gaisasdental.com>
**Cc:** Marcus Feld; Owen Talbridge; Renata Szabo; Harlan Esposito; Teresa Mulvaney
**Date:** Wednesday, December 2, 2026, 12:44 PM
**Subject:** RE: Test Migration 1: results and open items

Priyanka,

Thanks for the detailed write-up.

**Item 1 (imaging metadata).** We found the cause. That sensor model was installed at several Clinics in 2019. During that period it wrote the tooth or region value into a private DICOM tag rather than the standard tag that the Archway image index reads. The values are still there in the DICOM headers. Daniel has written a script that reads the private tag and fills in the index field for the export. We will run it across all Clinics, not only Park Slope. Our preliminary scan shows about 48,000 affected studies across the repository.

**Item 2 (primary teeth).** Marcus confirmed that the treatment-plan export module has its own tooth-notation setting, separate from the main export. It was still set to internal codes. He has changed it, and a re-export of the Park Slope treatment plans is on the portal.

**Item 4 (claim attachments).** This is how Archway's attachment table is built. It keys on the first submission date. We can add a column with the most recent submission date. Marcus estimates two to three hours of work.

**Effort estimate.** For your planning, the work on items 1, 2 and 4, together with re-running the Park Slope extract, comes to approximately:
- database administrator (Daniel): 14 hours
- application analyst (Sophie): 6 hours
- systems architect (Marcus): 4 hours

This will appear on the December invoice as migration assistance at the Part 3 rates.

We will be ready for the full-production test the weekend of January 16–17, 2027, if that suits Corvane.

Lena

Lena Odhiambo
Patient-Records Repository Lead
Glameind Health Holdings, Inc.

---

## 9. Revenue Cycle Considerations for Cutover

**From:** Teresa Mulvaney <tmulvaney@gaisasdental.com>
**To:** Owen Talbridge; Priyanka Dhaliwal
**Cc:** Renata Szabo; Marcus Feld; Lena Odhiambo
**Date:** Thursday, December 3, 2026, 8:27 AM
**Subject:** RE: Test Migration 1: revenue cycle considerations

Owen, Priyanka,

On item 4: the original-date issue would have caused problems with two of our larger PPO payers, which require the most recent submission date on appeals. Lena's added column fixes it. Thank you, Lena.

More broadly, here is what the revenue cycle team needs built into the cutover plan for each wave:

1. **Clearinghouse enrollment.** Corvane submits claims through a different clearinghouse from the one connected to Archway under Service 1.3 of the TSA. Each Professional Entity will need to complete EDI enrollment with the new clearinghouse for every payer listed in Section 3.10(a) of the Disclosure Schedule. ERA enrollment in particular can take 30 to 45 days with some payers. We will start these enrollments in December so that they are in place before Wave 1.

2. **Claims in flight.** Claims submitted through Archway before a wave's cutover should be worked to completion through Archway's interfaces. The remittances for those claims will keep posting to the Archway clearinghouse for several weeks. This is why we need the claims-submission interface under Service 1.3 to stay live for all Clinics until the end of the Hosting Services period, even after a Clinic has cut over.

3. **Pending resubmissions.** As Marcus suggested, my team will clear the pending-resubmission queue for each wave's Clinics in the week before that wave's freeze.

4. **Eligibility verification.** Front-office staff will run eligibility in Corvane from the first day after cutover. For appointments booked within the first week, we will run eligibility in Archway beforehand and carry the results over in the appointment notes.

5. **Month-end alignment.** Wherever possible, I would like cutovers to fall on or just after a month-end so that each Clinic's month closes in a single system.

Renata, could you confirm that keeping the Archway clearinghouse connection active through June for Clinics that have already cut over is within the current scope of Service 1.3? I do not expect it to be an issue. I just want to be sure.

Teresa

Teresa Mulvaney
Vice President, Revenue Cycle Management
Gaisas Dental Partners, LLC (Lumenrow Clinics)

---

## 10. Proposed Cutover Calendar

**From:** Renata Szabo <rszabo@glameindhealth.com>
**To:** Owen Talbridge <otalbridge@gaisasdental.com>
**Cc:** Priyanka Dhaliwal; Teresa Mulvaney; Harlan Esposito; Marcus Feld; Lena Odhiambo
**Date:** Friday, December 4, 2026, 3:52 PM
**Subject:** RE: Patient-record migration: proposed cutover calendar

Owen,

Teresa: yes. Service 1.3 covers the clearinghouse connection for all fourteen Clinics through the end of its Service Period, and that does not change when an individual Clinic cuts over. Marcus will keep the connection live for posting remittances until June 30, 2027.

Taking Teresa's month-end point and Lena's January test date into account, here is the calendar we suggest putting into the Migration Plan:

| Milestone | Target Date | Responsible |
|---|---|---|
| Migration Plan v1.0 circulated | December 11, 2026 | Gaisas (Owen) |
| Migration Plan agreed by Service Coordinators | December 18, 2026 | Both |
| Imaging metadata remediation script run (all Clinics) | December 21, 2026 – January 8, 2027 | Glameind (Daniel) |
| Test Migration 2 (full production copy) | January 16–17, 2027 | Both |
| Test Migration 2 reconciliation sign-off | January 29, 2027 | Gaisas (Priyanka) |
| Bulk imaging transfer by encrypted drive, Waves 1–3 | February 1–12, 2027 | Glameind (Lena) |
| **Wave 1 cutover** (Downtown Brooklyn, Park Slope, Bay Ridge, Flatbush, Staten Island) | Weekend of February 27–28, 2027; live March 1, 2027 | Both |
| **Wave 2 cutover** (Astoria, Jackson Heights, Forest Hills, Washington Heights) | Weekend of March 27–28, 2027; live April 1, 2027 | Both |
| **Wave 3 cutover** (White Plains, Yonkers, New Rochelle, Hempstead, Hicksville) | Weekend of May 1–2, 2027; live May 3, 2027 | Both |
| Delta imaging sync (studies acquired after the bulk transfer) | Each cutover weekend | Glameind (Lena) |
| Chart-level audit log export | May 10–14, 2027 | Glameind (Marcus) |
| Archway read-only access for historical lookups | Through June 30, 2027 | Glameind (Marcus) |
| End of Hosting Services | June 30, 2027 | n/a |
| Delivery of complete Recipient Data copy under Section 5.5 | By July 30, 2027 | Glameind (Lena) |
| Deletion and certification following Gaisas's confirmation of receipt | Per Section 5.5 | Glameind (Lena) |

Some notes:

- **Service 1.4 (network and endpoint monitoring)** ends on March 31, 2027 under Schedule A. Each Clinic's workstations move onto Gaisas's network monitoring when that Clinic cuts over. For Wave 3 Clinics, which go live after March 31, Priyanka's team will need Gaisas monitoring in place at those sites by April 1, ahead of the clinical cutover. Marcus will coordinate the handoff with Priyanka's network lead.
- **No extension appears necessary.** On this calendar, the last clinical cutover is about eight weeks before the Hosting Services period ends. If the plan slips, the extension mechanism in Section 3.3 requires notice 60 days before the scheduled expiration. In practice, that means we would need to know by May 1, 2027. I am raising it only so it goes on the calendar, not because I expect it to be needed.
- **Read-only period.** Between each wave's cutover and June 30, those Clinics will keep read-only Archway logins for a small number of named users (office managers and billing staff). This is for looking up historical items that did not convert, such as pre-2019 perio PDFs that staff prefer to view in their original context. We will turn off write access for each wave at the freeze.
- **Help desk.** Tier 1 and Tier 2 help desk under Service 1.1 will cover each Clinic's read-only Archway access until June 30. Corvane support takes over first-line support for the new platform from go-live.

If this works for Gaisas, please build it into v1.0 and we will comment from there.

Renata

---

## 11. Confirmation and Action Items

**From:** Owen Talbridge <otalbridge@gaisasdental.com>
**To:** Renata Szabo <rszabo@glameindhealth.com>
**Cc:** Priyanka Dhaliwal; Teresa Mulvaney; Harlan Esposito; Marcus Feld; Lena Odhiambo
**Date:** Monday, December 7, 2026, 10:19 AM
**Subject:** RE: Patient-record migration: proposed cutover calendar

Renata,

Thank you. This works for Gaisas. I will build the calendar into Migration Plan v1.0 and circulate it by Friday, December 11. To summarize where we have landed, and for the record:

**Agreed**
1. Three cutover waves as listed in your December 4 table, with Wave 1 going live March 1, 2027, Wave 2 April 1, 2027 and Wave 3 May 3, 2027.
2. Test Migration 2 on a full production copy the weekend of January 16–17, 2027.
3. Bulk imaging by encrypted drive under the security conditions in Harlan's November 18 note, which Glameind accepted on November 19.
4. Export-level fixes for the imaging metadata (private DICOM tag remediation across all Clinics), primary-tooth notation in treatment plans, and the most-recent-submission-date column for claim attachments.
5. The Archway clearinghouse connection stays live for all Clinics through June 30, 2027 so that remittances for in-flight claims can post.
6. Read-only Archway access for named users through June 30, 2027.
7. Return of data and deletion certification under Section 5.5 after the Hosting Services period ends, including Lena's confirmation that the 35-day backup cycle has expired.

**Action items**

| # | Action | Owner | Due |
|---|---|---|---|
| 1 | Circulate Migration Plan v1.0 | Owen | December 11 |
| 2 | Send Archway data-conversion confidentiality acknowledgment to Corvane; Corvane to return it signed | Marcus / Priyanka | December 11 |
| 3 | Decide on merging the two Ortho Referral document tags and record the decision in the Migration Plan | Harlan / Priyanka | December 11 |
| 4 | Begin EDI and ERA enrollment with the new clearinghouse for each Professional Entity and each payer | Teresa | December 14 |
| 5 | Provide Clinic-level volume breakdown spreadsheet | Lena | December 11 |
| 6 | Provide custom configuration inventory (templates, custom fields, document tags) | Marcus | December 14 |
| 7 | Run imaging metadata remediation script; report affected-study count by Clinic | Daniel (via Lena) | January 8 |
| 8 | Build Wave 1 training schedule for front-office and clinical staff | Priyanka | January 15 |
| 9 | Confirm Gaisas network monitoring in place at Wave 3 sites before Service 1.4 ends | Priyanka | March 24 |
| 10 | Add migration milestones as a standing item on the biweekly Service Coordinator agenda | Owen / Renata | Ongoing |

Our next coordinator call is Friday, December 18. I suggest we use it to walk through comments on v1.0 so that we can sign off on the plan that day, before the holidays.

Thanks again to Marcus, Lena and the team for turning around the Test Migration 1 fixes so quickly.

Best regards,
Owen

Owen Talbridge
Vice President, Integration
Gaisas Dental Partners, LLC
1180 Avenue of the Americas, 22nd Floor
New York, New York 10036

---

*CONFIDENTIALITY NOTICE: This email and any attachments may contain confidential information, including protected health information subject to HIPAA. If you are not the intended recipient, please notify the sender immediately and delete this message. Any review, use, disclosure or distribution by anyone other than the intended recipient is prohibited.*