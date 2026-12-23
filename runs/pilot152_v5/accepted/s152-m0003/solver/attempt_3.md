# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Seibourt Battery Recovery, Inc. – Vapous Systems, LLC Software License Agreement: Issue Identification and Recommended Fixes

---

## I. CRITICAL ISSUES

### 1. Reduction Notice Delivered After the Contractual Deadline

**Where:** Order Form § 4.3; Seibourt Notice Letter § 4.1; Side Letter § 1.1

**The issue.** Order Form § 4.3 permits Seibourt to reduce Licensed Lines by up to two "by written notice to Licensor delivered **no later than 60 days after the Go-Live Date**." The Go-Live Date is confirmed as **March 16, 2026** (Side Letter § 1.1). Sixty calendar days after March 16, 2026 is **May 15, 2026** (License Agreement § 1.4(f) provides that "days" means calendar days unless "business days" are specified). Seibourt's reduction notice is dated and delivered **June 1, 2026** (Notice Letter § 12.1)—**17 days after the deadline**.

**Why it matters.** The reduction of Licensed Lines from six to four (removing SPK-L2 and SPK-L6) is the mechanism by which Seibourt reduces its quarterly Line Subscription Fees from $144,000 to $96,000 (Notice Letter § 4.2; Schedule 2). If the notice is ineffective for lateness, Seibourt remains contractually obligated to pay for six lines through the end of the then-current Contract Year, and potentially beyond. Vapous could reject the notice, continue invoicing at the six-line rate, and assert that Seibourt is in default for any amounts Seibourt withholds. The Notice Letter § 3.4 states Seibourt "regards this letter as a notice duly given," but that unilateral characterization does not cure the missed deadline.

**Recommended fix.**

- **Immediately** seek Vapous's written confirmation or waiver of the timing requirement. The Notice Letter § 13.1 already requests confirmation within 10 business days (i.e., by approximately June 15, 2026). If Vapous confirms the reduction, that confirmation operates as a waiver of the § 4.3 deadline under License Agreement § 15.9 (no waiver is effective unless in writing and signed—so the confirmation must be in writing).
- If Vapous does not confirm or objects, consider executing a short amendment or side letter in which Vapous accepts the reduction as of July 1, 2026, in exchange for no other concession.
- In the interim, Seibourt should **not** unilaterally stop paying the six-line rate without Vapous's written agreement, to avoid creating a payment default that could trigger the suspension right in License Agreement § 13.5 (45 days past due + 15 days' further notice).
- If the reduction is ultimately upheld, ensure the July 1, 2026 invoice reflects four lines and request a credit note for any overpayment (Notice Letter § 4.4).

---

### 2. Amendment No. 1 Removed the Data Incident Carve-Out from the Liability Cap

**Where:** License Agreement § 11.3 (original); Amendment No. 1, Recital B and § 2.1; DPA § 9.1

**The issue.** The original License Agreement § 11.3 provided three exclusions from the indirect-damages exclusion (§ 11.1) and the liability cap (§ 11.2):

> (a) a Party's indemnification obligations under Section 10;
> (b) a Party's gross negligence, fraud or wilful misconduct; or
> **(c) any Data Incident.**

Amendment No. 1 § 2.1 **deletes and replaces** § 11.3 in its entirety with:

> (a) a Party's indemnification obligations under Section 10;
> (b) a Party's gross negligence, fraud or wilful misconduct; or
> (c) Licensor's liability for any infringement, misappropriation or other violation of the Intellectual Property Rights of a third party by the Software or the Documentation, or by Licensee's use of either in accordance with the Agreement.

The Data Incident carve-out is **gone**. Yet Amendment No. 1, Recital B states the Parties' intent was to "**expand** the exclusions… so that they **also extend** to claims of infringement of third-party intellectual property." The word "expand" and the phrase "also extend" indicate the intent was to **add** an IP infringement exclusion to the existing list, not to **replace** the list and thereby delete the Data Incident exclusion.

**Why it matters.** This is the most consequential drafting discrepancy in the folder.

- The liability cap in § 11.2 is "the Fees paid by Licensee in the 12 months preceding the claim." With four Licensed Lines at $96,000 each, that is approximately **$384,000**. With six lines (if the reduction fails), it is approximately **$576,000**.
- A Data Incident at a facility handling Chain-of-Custody Records for hazardous materials, universal waste, and battery stewardship compliance could result in regulatory fines, customer contract claims, loss of chain-of-custody integrity, and operational shutdown—losses that would almost certainly exceed $576,000 in consequential damages.
- Under the original § 11.3(c), all damages (including consequential) arising from a Data Incident were **uncapped**. Under the amended § 11.3, they are **capped** at 12 months of fees, and **consequential damages are excluded** by § 11.1.
- DPA § 9.1 expressly subjects DPA liability to "the limitations and exclusions of liability set out in Section 11 of the License Agreement." So a data-protection breach is also capped.
- The Parent Guaranty § 2.5 provides that "any limitation or exclusion of liability in the Agreement that applies to the Licensor applies to the Guarantor on the same terms." So the Guarantor is subject to the same reduced protection.

**Recommended fix.**

- Execute a **further amendment** (Amendment No. 2 or a corrective side letter) that restores "any Data Incident" as a separate exclusion in § 11.3, in addition to the IP infringement exclusion. The corrected § 11.3 should read:

  > (a) a Party's indemnification obligations under Section 10;
  > (b) a Party's gross negligence, fraud or wilful misconduct;
  > (c) any Data Incident; and
  > (d) Licensor's liability for any infringement, misappropriation or other violation of the Intellectual Property Rights of a third party by the Software or the Documentation, or by Licensee's use of either in accordance with the Agreement.

- In the amendment negotiation, cite Recital B of Amendment No. 1 as evidence that the Parties' intent was to expand, not replace, the exclusions. If Vapous resists, consider whether a **super-cap** (e.g., 3× or 5× the 12-month fee cap) for Data Incidents is an acceptable compromise.
- Until the fix is in place, Seibourt should ensure its own cyber/data liability insurance (if any) covers the gap, and should factor the reduced recovery into its risk assessment for the Hosted Environment.

---

## II. SIGNIFICANT ISSUES

### 3. Exclusivity / Non-Compete Extends to All Covered Facilities Worldwide

**Where:** License Agreement § 2.4; Order Form § 1.1 (definition of "Covered Facility")

**The issue.** License Agreement § 2.4 provides: "During the Term, Licensee shall not, directly or through any Affiliate or third party, license, deploy or use any **Competing Product** at any **Covered Facility**."

"Covered Facility" is defined in Order Form § 1.1 as "each battery recycling, black mass production, hydrometallurgical refining or materials recovery facility **owned, operated or managed by Licensee or any of its Affiliates anywhere in the world, as such facilities exist from time to time during the Term**."

The license grant in § 2.1 is limited to "the Deployment Site for the Licensed Lines" (i.e., the Sparks, Nevada facility). But the non-compete extends to **every facility Seibourt or its Affiliates own, operate, or manage, anywhere in the world, including facilities that do not yet exist**.

"Competing Product" (§ 1.1) is broadly defined as "any software, platform or software-as-a-service offering… that provides chain-of-custody tracking, materials traceability or hydrometallurgical process control functionality that is **substantially similar** to the core functionality of the Software."

**Why it matters.** If Seibourt opens a new recycling facility in another state or country, or acquires another battery recycler, it cannot deploy any alternative chain-of-custody or process-control software at that facility for the entire Term (36 months + any Renewal Terms). This could:

- Restrict Seibourt's M&A due diligence and integration planning (an acquired target may already use a competing system).
- Force Seibourt to deploy FluxTrace at facilities where it is not technically or economically appropriate, or to pay Vapous for Additional Facility onboarding (Order Form § 5; Rate Card § 6.2: $185,000 one-time + $92,000 per line per year).
- Create a breach if Seibourt inadvertently uses a competing tool at a new or acquired facility.

**Recommended fix.**

- Negotiate a limitation of § 2.4 to the **Deployment Site** only, or to facilities where the Software is actually deployed under the Agreement.
- If Vapous insists on a broader non-compete, at minimum exclude facilities that (a) did not exist as of the Effective Date and (b) are not the subject of a written extension under Order Form § 5.
- Add a carve-out for facilities acquired in a bona fide M&A transaction where the target's existing software is retained for a transition period (e.g., 12 months).

---

### 4. Technology E&O / Cyber Policy Is Claims-Made; Coverage Continuity Risk

**Where:** Insurance Certificate Cover Letter §§ 5.1, 5.4, 5.5; License Agreement § 12.1

**The issue.** The $5,000,000 technology errors and omissions / network security and privacy liability policy (Meridian Specialty, policy no. MSI-TEO-2260183) is written on a **claims-made and reported basis** (Cover Letter § 5.1). The retroactive date is January 1, 2019, carried forward at each annual renewal (§§ 5.4–5.5). The current policy period is January 1, 2026 to January 1, 2027 (§ 3.2).

License Agreement § 12.1 requires Vapous to maintain this coverage "during the Term, and for **not less than two (2) years after** its expiry or termination." The Initial Term ends February 2, 2029, so the required tail runs to at least February 2, 2031.

**Why it matters.** A claims-made policy only covers claims that are **made and reported** during the policy period (or during an extended reporting period / tail). If Vapous:

- allows the policy to lapse for non-payment (the notice-of-cancellation endorsement provides only **10 days'** notice for non-payment, Cover Letter § 10.2 and Schedule B, items 2–5);
- is acquired or reorganized and the policy is not properly assigned; or
- simply fails to renew,

then claims made after the policy period ends—even for a Data Incident that occurred during the policy period—would be **uninsured**. The two-year post-termination tail required by § 12.1 is precisely the period during which latent data incidents or IP claims might surface.

The Parent Guaranty helps (it guarantees Vapous's obligation to maintain insurance), but the Guarantor's liability is subject to the same cap as Vapous's (Guaranty § 2.5), and if both Vapous and the Guarantor are in financial distress, the guaranty may be of limited practical value.

**Recommended fix.**

- Request that Vapous purchase a **permanent extended reporting period (tail) endorsement** at the end of the Term (or upon any cancellation), at Vapous's cost, covering the full two-year post-termination period required by § 12.1.
- Alternatively, require Vapous to provide evidence of renewal (not just a certificate) at least 60 days before each policy anniversary, so Seibourt can detect a lapse before it occurs.
- Confirm that the 10-day non-payment cancellation notice in the insurer's endorsement does not override Vapous's contractual obligation under § 12.2 to give Seibourt 30 days' notice. The Cover Letter § 10.3 confirms Vapous will give its own 30-day notice "whether or not the insurer issues notice," but this is a broker-letter undertaking, not a term of the License Agreement. Consider adding an express obligation in the Agreement that Vapous will maintain continuous claims-made coverage (or a tail) for the full § 12.1 period.

---

### 5. OBS-01: Genealogy View Truncates at 40 Inbound Lots

**Where:** Side Letter § 3.1 (OBS-01); Order Form § 9.1(b)

**The issue.** Acceptance testing identified that the genealogy view "truncates the display of inbound lot identifiers where a refined lot derives from more than forty (40) inbound lots; full genealogy is available through the export function" (Side Letter § 3.1, OBS-01). This was classified as Severity 3 and accepted. The target correction date is the "next maintenance release, expected April 10, 2026."

**Why it matters.** In black mass refining, it is common for a single refined product lot to be derived from multiple inbound feedstock streams (end-of-life batteries, manufacturing scrap, black mass from different suppliers). If Seibourt's process routinely combines more than 40 inbound lots into a single refined batch:

- Operators viewing genealogy on-screen will see an incomplete picture.
- Regulatory reports (Order Form § 10.1(c): certificates of recycling and destruction) and customer traceability requests (Order Form § 10.1(d): recycled-content and material-provenance reports) require **full** provenance. If an operator generates a report from the truncated view rather than the export, the report may be incomplete.
- The Battery Traceability Data Set (Amendment No. 1 § 3.2(a)) requires "the lot identifiers of **each** inbound lot… from which the dispatched lot was derived." If the underlying genealogy data is complete but the display is truncated, the data set should be unaffected—but this needs verification.
- The truncation threshold of 40 may not match Seibourt's actual batch composition.

**Recommended fix.**

- Confirm with Seibourt's process engineering team whether 40 inbound lots per refined batch is a realistic upper bound. If batches routinely exceed 40, this is a **functional gap in production**, not a cosmetic issue.
- Verify that the April 10, 2026 maintenance release actually corrected OBS-01 (check the monthly report under Exhibit A § A.7 for April 2026).
- If the correction is not deployed or the threshold is still inadequate, escalate under the Support Services (License Agreement § 4.4) and request a revised Severity classification.
- In the interim, add a procedural control: require operators to use the export function (not the on-screen view) when generating any regulatory report or customer traceability document that includes genealogy.

---

### 6. Regulatory Report Format Changes: No Firm Deadline for Short-Notice Changes

**Where:** Order Form § 10.2; Amendment No. 1 § 3.5

**The issue.** Order Form § 10.2 provides: "Where a regulator changes a required format for a report listed in Section 10.1, Licensor shall make an Update addressing the change available to Licensee **before the change becomes mandatory**, or, where the regulator gives less than ninety (90) days' notice of the change, **as soon as reasonably practicable**."

**Why it matters.** If a regulator (e.g., the Nevada Division of Environmental Protection, DOT, or a customer's battery traceability program) changes a report format on less than 90 days' notice, Vapous's obligation is only to deliver the update "as soon as reasonably practicable"—there is **no deadline**. If the update is not ready when the new format becomes mandatory, Seibourt cannot generate compliant reports and may be in regulatory non-compliance through no fault of its own.

Amendment No. 1 § 3.5 extends a similar "good faith" standard to the Battery Traceability Data Set: if a new industry or regulatory standard is published, Vapous must "meet with Licensee within thirty (30) days to **agree in good faith** on the changes required… and the timetable for their release." Again, no firm deadline for delivery.

**Recommended fix.**

- Negotiate a firm outer deadline in § 10.2: e.g., "in no event later than the date on which the change becomes mandatory." If Vapous cannot meet that deadline, Seibourt should have the right to (a) generate the report in the new format using its own tools (with Vapous providing data export support), or (b) claim a service credit or fee abatement for the period of non-compliance.
- Add a corresponding provision to Amendment No. 1 § 3.5 for the Battery Traceability Data Set.
- Document Seibourt's regulatory calendar (known upcoming format changes) and share it with Vapous's project manager to enable proactive planning.

---

### 7. Parent Guaranty Is Subject to the Same Liability Cap as the Licensor

**Where:** Parent Guaranty § 2.5; License Agreement § 11.2

**The issue.** Guaranty § 2.5: "The Guarantor's liability under this Guaranty is the same as the liability of the Licensor under the Agreement in respect of the Guaranteed Obligations. **Any limitation or exclusion of liability in the Agreement that applies to the Licensor applies to the Guarantor on the same terms.**"

**Why it matters.** The primary value of a parent guaranty is credit enhancement: if Vapous Systems (a subsidiary LLC) cannot pay, the parent (Vapous Group Holdings, Inc.) will. But here, the parent's exposure is **capped at the same amount as the subsidiary's**—approximately $384,000 to $576,000 (12 months of fees). For a Data Incident or a major IP infringement claim, the actual losses could be multiples of that amount. The guaranty does not provide **additional** financial protection beyond what the cap already allows; it only ensures that the capped amount is collectible from a deeper pocket.

This is compounded by Issue 2 above: if the Data Incident carve-out is not restored, the cap applies to Data Incidents, and the guaranty follows.

**Recommended fix.**

- If the Data Incident carve-out is restored (per Issue 2), the guaranty will automatically follow (Guaranty § 2.5), and the uncapped Data Incident exposure will be guaranteed by the parent. This is the most important fix.
- Separately, consider whether the guaranty should include an **uncapped** guarantee for (a) Data Incidents, (b) IP infringement, and (c) the Guarantor's own costs of enforcement (Guaranty § 10.1). The current § 2.5 last sentence preserves the Guarantor's own enforcement costs and its own breach of the Guaranty, but not the underlying uncapped obligations.
- Monitor the Guarantor's financial condition via the annual audited financial statements and quarterly unaudited statements required by Guaranty § 7.1.

---

## III. MODERATE ISSUES

### 8. Auto-Renewal at List Price with No Escalation Cap

**Where:** License Agreement § 3.2

**The issue.** At the end of the Initial Term (February 2, 2029), the Agreement auto-renews for successive 36-month terms "unless either Party gives… written notice of non-renewal at least one hundred eighty (180) days before expiry." Renewal fees are "Licensor's then-current list prices… in effect at the commencement of that Renewal Term." There is no cap, no escalation limit, and no negotiation right.

**Why it matters.** If Seibourt misses the 180-day non-renewal deadline (i.e., **August 7, 2028** for the first renewal), it is locked in for another 36 months at whatever Vapous's list price is then. Given inflation, feature additions, and market dynamics, list prices could increase significantly. The per-line rate could rise from $96,000 to an unknown amount.

**Recommended fix.**

- **Calendar the non-renewal deadline** (August 7, 2028, and 180 days before each subsequent renewal) in Seibourt's contract management system with multiple internal reminders (e.g., 270 days, 200 days, 150 days before expiry).
- Negotiate a price cap or escalation limit (e.g., CPI + 2%) for Renewal Terms, either now or as a condition of the auto-renewal.
- If Seibourt intends to renew, begin negotiations with Vapous at least 12 months before the expiry to secure favorable renewal pricing.

---

### 9. "Business Day" Defined by Reference to New York Holidays

**Where:** License Agreement § 1.4(f)

**The issue.** "Business day" means "a day other than a Saturday, Sunday or public holiday **in the State of New York**." The Deployment Site is in **Nevada**. Support hours are in **Pacific Time** (Exhibit A § A.1). The governing law is New York (§ 14.1).

**Why it matters.** New York and Nevada do not observe exactly the same holidays. For example, New York observes Lincoln's Birthday (February 12) as a state holiday (though it is not a federal holiday and many private sectors do not observe it); Nevada observes Discovery Day (the third Friday in October) as a state holiday. If a deadline is expressed in "business days" and the calculation crosses a date that is a holiday in one jurisdiction but not the other, the deadline could shift by a day.

In practice, this is unlikely to be material for most deadlines (which are expressed in calendar days or are long enough that a one-day shift is immaterial). But for short deadlines—e.g., the 5-business-day election period in Guaranty § 2.3, or the 10-business-day confirmation request in Notice Letter § 13.1—a holiday discrepancy could matter.

**Recommended fix.**

- Low priority. If Seibourt wants precision, negotiate a change to define "business day" by reference to the **federal** holiday calendar, or to the holidays in the state where the Deployment Site is located (Nevada). Alternatively, define it as "a day other than a Saturday, Sunday or a day on which commercial banks in New York, Nevada and Massachusetts are all authorized or required by law to close."
- For now, ensure that internal deadline calculations use the most conservative interpretation (i.e., treat both NY and NV holidays as non-business days).

---

### 10. Source Code Escrow Covers On-Premises Components Only

**Where:** License Agreement § 15.8; Amendment No. 1 § 6.2

**The issue.** The escrow deposit includes "the source code for the **on-premises components** of the Software, the build instructions, the list of third-party components and their versions, and such other materials as are reasonably necessary to enable a reasonably skilled programmer to compile, maintain and support the **on-premises components**" (Amendment No. 1 § 6.2). The **hosted components** are not included.

**Why it matters.** If Vapous becomes insolvent and the Hosted Environment is shut down, Seibourt would have the on-premises source code (sufficient to continue capturing Chain-of-Custody Records locally, per Exhibit A § A.5 and Order Form § 9.1(h)) but not the source code for the hosted components (the cloud infrastructure, databases, synchronization engine, reporting back-end, etc.). Seibourt would need to either (a) rebuild the hosted components from the on-premises code and the Documentation, or (b) migrate to a different platform.

The on-premises components are designed to operate independently for Chain-of-Custody capture (Exhibit A § A.5: "Licensor shall design the on-premises components so that the Licensed Lines can continue to operate and capture Chain-of-Custody Records locally during scheduled maintenance, with automatic synchronization when the hosted components are restored"). So the most critical regulatory function is preserved. But the full hosted functionality (advanced reporting, genealogy across lines, regulatory report generation, Battery Traceability Data Set) would be lost.

**Recommended fix.**

- Acceptable as drafted, given the local-operation fallback. But consider requesting that the escrow deposit also include the **API specifications, database schemas, and configuration files** for the hosted components, even if not the full source code. This would facilitate a faster migration if needed.
- Ensure the escrow agent's release conditions include Vapous insolvency (a standard condition) and that the release process is tested (e.g., a dry-run release procedure agreed with the escrow agent).
- Track the escrow deposit deadline: Amendment No. 1 § 6.2 requires the escrow agreement within 45 days of the Amendment Effective Date and the initial deposit within 30 days after the escrow agreement is signed. **Flag: cannot confirm from the documents whether this has been completed** (see Section V below).

---

## IV. ADDITIONAL OBSERVATIONS

### 11. DPA Data Protection Laws Limited to US and State Law

**Where:** DPA § 1.1

**The issue.** "Data Protection Laws" is defined as "all laws and regulations **of the United States and its states** that apply to the processing of Personal Data under the Agreement." The DPA does not reference GDPR, UK GDPR, or any other non-US data protection regime.

**Why it matters.** Annex 1 identifies Data Subjects including "personnel of Licensee's feedstock suppliers, customers and logistics providers, including truck drivers and carrier personnel." If any of these individuals are non-US persons (e.g., cross-border truck drivers, foreign-based supplier personnel), their personal data may be subject to non-US data protection laws that the DPA does not address. DPA § 11.2 prohibits remote access to Personal Data from outside the US without Seibourt's consent, which mitigates the risk but does not eliminate it.

**Recommended fix.**

- Confirm with Seibourt's operations team whether any Data Subjects in the system are non-US persons. If not, the current scope is adequate.
- If Seibourt plans to extend the Software to facilities outside the US (Order Form § 5), the DPA will need to be expanded to cover applicable foreign data protection laws before Personal Data is processed at those facilities.

---

### 12. Side Letter Does Not Address the WMS Integration Timeline

**Where:** Side Letter (entire); Amendment No. 1 § 4.3

**The issue.** The Side Letter (dated March 20, 2026) confirms Go-Live, acceptance testing, hypercare, data migration, and the four original integrations (scales, LIMS, DCS, ERP). It does not mention the WMS Integration Services added by Amendment No. 1 § 4. The Amendment requires Vapous to deliver a project plan for the WMS Integration "within fifteen (15) business days after the Amendment Effective Date" (§ 4.3).

**Why it matters.** The WMS integration is a new workstream with its own project plan, requirements workshop, build, test, and deployment. It is not covered by the original implementation plan or the hypercare period. Seibourt needs to track this separately to ensure it is resourced and scheduled.

**Recommended fix.**

- Confirm the Amendment Effective Date (see Section V) and calculate the 15-business-day deadline for the WMS project plan.
- Add the WMS Integration to the quarterly service review agenda (Amendment No. 1 § 5.2, new Exhibit A § A.10) to ensure ongoing visibility.
- Ensure the WMS integration deployment date is coordinated with Seibourt's production campaign calendar (Amendment No. 1 § 4.2(e); Side Letter § 8.5).

---

### 13. Insurance: CGL Policy Is Occurrence-Based; Tech E&O Is Claims-Made

**Where:** Insurance Certificate Cover Letter §§ 4.1, 5.1

**The issue.** The commercial general liability policy (Granite Harbor, GHC-CGL-7741025) is written on an **occurrence basis** (§ 4.1). The technology E&O / cyber policy (Meridian Specialty, MSI-TEO-2260183) is written on a **claims-made and reported basis** (§ 5.1).

**Why it matters.** The occurrence-based CGL policy covers bodily injury and property damage that **occurs** during the policy period, regardless of when the claim is made. This is favorable—there is no claims-made gap for CGL. The claims-made Tech E&O policy is the one with the continuity risk discussed in Issue 4 above.

No additional fix needed beyond what is recommended in Issue 4.

---

### 14. Remittance Instructions: $1 Test Payment Option

**Where:** Remittance Instructions Letter § 6.4

**The issue.** Vapous offers Seibourt the option to make a $1 test payment to verify the Designated Account before the first invoice payment. The test payment "will be credited against the next invoice paid."

**Why it matters.** This is a useful fraud-prevention step. Seibourt should use it. The first Implementation Fee invoice ($102,000, 30% milestone) was due upon approval of the implementation plan on February 13, 2026 (Side Letter § 9.2). If the test payment was not made before that invoice was paid, it should be made before the next payment (the Go-Live milestone invoice of $102,000, or the April 1, 2026 quarterly Line Subscription Fee invoice).

**Recommended fix.**

- Confirm whether the $1 test payment was made. If not, make it before the next scheduled payment and verify receipt.
- Ensure Seibourt's Accounts Payable team has the verification contacts (Remittance Letter § 6.2) in their records for any future account change notices.

---

## V. FLAG ITEMS – CANNOT RESOLVE FROM THE DOCUMENTS ALONE

The following items require information outside the folder:

| # | Item | Why It Matters | Suggested Next Step |
|---|---|---|---|
| F1 | **Amendment Effective Date.** The signature blocks in Amendment No. 1 are blank. The Amendment Effective Date is "the later of the dates set out beneath the Parties' signatures" (§ 1.2). Without the signed dates, I cannot calculate: (a) the 45-day deadline for the source code escrow agreement (§ 6.2); (b) the 30-day deadline for the initial escrow deposit (§ 6.2); (c) the 120-day deadline for the Battery Traceability Data Set update (§ 3.4); (d) the 15-business-day deadline for the WMS project plan (§ 4.3); or (e) whether the amended § 11.3 applies to any pending or recent claims (§ 2.3). | Multiple deadlines are running from this date. If the Amendment was signed in, e.g., April 2026, the Battery Traceability Data Set would be due by late July/early August 2026. | Request the fully executed Amendment No. 1 with signature dates. |
| F2 | **Source code escrow status.** Amendment No. 1 § 6 requires the escrow agreement within 45 days of the Amendment Effective Date and the initial deposit within 30 days after the escrow agreement is signed. No escrow agreement or deposit confirmation is in the folder. | If the escrow is not in place, Seibourt has no protection against Vapous insolvency for the on-premises components. | Request confirmation from Vapous that the escrow agreement is signed and the initial deposit is made. If not, send a formal notice under § 6.2. |
| F3 | **Parent Guaranty secretary's certificate.** Guaranty § 13.6 requires the Guarantor to deliver a secretary's certificate (with board resolutions and specimen signatures) "on or before the date of this Guaranty." No such certificate is in the folder. | If not delivered, the Guarantor is in breach of § 13.6. This does not invalidate the Guaranty but is a technical default. | Request the certificate from Vapous Group Holdings. |
| F4 | **Vapous's response to the reduction notice.** The Notice Letter § 13.1 requests written confirmation within 10 business days (by approximately June 15, 2026). No response is in the folder. | Critical to Issue 1 above. If Vapous confirms, the late notice may be treated as waived. If Vapous objects or is silent, Seibourt's position is weakened. | Follow up with Vapous's General Counsel if no response received by June 16, 2026. |
| F5 | **Battery Traceability Data Set delivery.** Amendment No. 1 § 3.4 requires the functionality to be available as an Update within 120 days of the Amendment Effective Date, with a test version in the non-production environment at least 30 days before production release. No evidence of delivery is in the folder. | If the 120-day deadline has passed and the update is not delivered, this is a breach of the Amendment and potentially a material nonconformity under License Agreement § 9.2. | Confirm the Amendment Effective Date (F1) and check whether the update has been delivered. If not, issue a notice of nonconformity under § 9.2. |
| F6 | **WMS Integration project plan.** Amendment No. 1 § 4.3 requires Vapous to deliver a written project plan within 15 business days of the Amendment Effective Date. No project plan is in the folder. | If not delivered, the WMS Integration workstream has not formally commenced. | Confirm the Amendment Effective Date (F1) and request the project plan. |
| F7 | **OBS-01, OBS-02, OBS-03 closure.** The Side Letter § 3.1 sets target correction dates of "next maintenance release, expected April 10, 2026." No evidence of closure is in the folder. | If the maintenance release was not deployed on April 10, or if the observations were not corrected, they remain open. OBS-01 in particular has operational and compliance implications (Issue 5). | Request the April 2026 monthly report (Exhibit A § A.7) and the maintenance release notes. Confirm closure of all three observations. |
| F8 | **Nevada sales tax exemption certificate.** Order Form § 6.5 requires Seibourt to provide "any applicable Nevada sales tax exemption certificate for qualifying components **before the first invoice is issued**." The first invoice was issued on the Effective Date (February 2, 2026) per Order Form § 7.2. No certificate is in the folder. | If the certificate was not provided before the first invoice, tax may have been erroneously charged on the Implementation Fee and the first quarterly Line Subscription Fee. | Confirm whether the certificate was provided. If not, provide it immediately and request a credit note for any tax erroneously charged (Remittance Letter § 9.2). |
| F9 | **Go-Live milestone invoice ($102,000).** Side Letter § 9.1 confirms this invoice is "invoiceable on the Go-Live Date" and "will be issued on or after the date of this letter" (March 20, 2026). No invoice is in the folder. | Seibourt needs to ensure this invoice is received, reviewed, and paid within 30 days to avoid late payment interest (§ 5.5). | Confirm receipt of the invoice. If not received by mid-April 2026, follow up with Vapous Accounts Receivable. |
| F10 | **Seibourt's countersignature on the Side Letter.** Side Letter § 12.6 requests Seibourt to "confirm Seibourt's agreement… by countersigning below and returning a copy." The signature block is blank in the folder. | If Seibourt did not countersign, the Side Letter may not be fully effective as a bilateral confirmation. However, the Go-Live Date is also established by the factual record (production use began March 16, 2026), so the practical risk is low. | Confirm whether Seibourt countersigned and returned the Side Letter. If not, execute a brief confirmation letter. |

---

## VI. SUMMARY TABLE

| # | Issue | Document / Section | Severity | Status |
|---|---|---|---|---|
| 1 | Reduction notice 17 days past § 4.3 deadline | Order Form § 4.3; Notice Letter; Side Letter § 1.1 | **Critical** | Open – Vapous response pending |
| 2 | Data Incident removed from § 11.3 carve-outs | Amendment No. 1 Recital B, § 2.1; License Agreement § 11.3 | **Critical** | Open – corrective amendment needed |
| 3 | Non-compete covers all Covered Facilities worldwide | License Agreement § 2.4; Order Form § 1.1 | Significant | Open – negotiate limitation |
| 4 | Claims-made Tech E&O policy; continuity risk | Cover Letter §§ 5.1, 10.2; License Agreement § 12.1 | Significant | Open – request tail endorsement |
| 5 | Genealogy truncation at 40 inbound lots (OBS-01) | Side Letter § 3.1; Order Form § 9.1(b) | Significant | Open – verify closure; assess operational impact |
| 6 | No firm deadline for regulatory report format updates | Order Form § 10.2; Amendment No. 1 § 3.5 | Significant | Open – negotiate deadline |
| 7 | Guaranty subject to same liability cap as Licensor | Guaranty § 2.5; License Agreement § 11.2 | Significant | Open – address via fix to Issue 2 |
| 8 | Auto-renewal at list price, no cap | License Agreement § 3.2 | Moderate | Open – calendar deadline; negotiate cap |
| 9 | "Business day" defined by NY holidays | License Agreement § 1.4(f) | Moderate | Low risk – monitor |
| 10 | Escrow covers on-premises only | License Agreement § 15.8; Amendment No. 1 § 6.2 | Moderate | Acceptable – consider requesting API specs |
| 11 | DPA limited to US data protection laws | DPA § 1.1 | Moderate | Confirm no non-US Data Subjects |
| 12 | WMS Integration not addressed in Side Letter | Side Letter; Amendment No. 1 § 4 | Moderate | Track as separate workstream |
| 13 | CGL occurrence-based vs. Tech E&O claims-made | Cover Letter §§ 4.1, 5.1 | Informational | No action beyond Issue 4 |
| 14 | $1 test payment not confirmed | Remittance Letter § 6.4 | Low | Confirm whether made |
| F1–F10 | Flag items (see Section V) | Various | Varies | Information needed |

---

*This memo is based solely on the nine documents in the matter folder. It does not constitute legal advice to Seibourt and is prepared for internal firm use in connection with the partner's review.*