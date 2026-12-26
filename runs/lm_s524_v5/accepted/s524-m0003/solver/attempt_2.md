# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Steipend Cold Chain Logistics, Inc. / Betil Thermal Systems, Inc. — Review of Contract Documents and Identified Issues

---

## Issue 1: Change of Control Consent Not Requested

**Documents:** Notice Letter ¶¶ 1.1–1.3, 2.1–2.4; SLA § 1.1 ("Change of Control"), § 15.2

**Issue.** Section 15.2 of the SLA provides that a Change of Control of Licensee "is deemed an assignment of this Agreement" and "requires Licensor's prior written consent." The defined term "Change of Control" (§ 1.1) captures the direct acquisition of more than 50% of Licensee's voting equity interests "by purchase of stock, membership or other equity interests." Norrwick's acquisition of 100% of Steipend's membership interests from Holdings (Notice Letter ¶ 2.1) is squarely within this definition.

The Notice Letter, however, is framed as a courtesy "delivered for information" (¶ 1.1) and expressly states it "does not amend, waive or modify any term of the License Agreement" (¶ 1.3). It does not request Betil's written consent, does not identify the transaction as requiring consent under § 15.2, and does not condition the Closing on receipt of that consent. The expected Closing date is February 26, 2027 (¶ 2.2).

**Why it matters.** If the Closing occurs without Betil's prior written consent, Betil may terminate the SLA on 30 days' written notice at any time within 12 months after it "first receives written notice of the Change of Control" (§ 15.2). The Notice Letter itself likely constitutes that "written notice," starting the 12-month window. Termination would end the license to the Warehouse Monitoring Module at all four sites, disrupt validated monitoring of pharmaceutical and biologic product, and trigger the data-export and transition-assistance provisions (§§ 13.4, 13.5). Given the 60-month Initial Term (Side Letter ¶ 2.1), losing the license 13 months into a 5-year commitment would be operationally and commercially severe.

**Recommendation.** Before the February 26, 2027 Closing, Steipend should send a supplemental letter to Betil that (a) expressly requests Betil's written consent to the Change of Control under § 15.2, (b) provides the information Betil would need to make that decision (Norrwick's identity, intended operations, continuity commitments already set out in the Notice Letter), and (c) requests that consent be delivered in writing prior to Closing. If Betil withholds or conditions consent, Steipend should negotiate a waiver or amendment before Closing. The Purchase Agreement's closing conditions should be reviewed to confirm whether receipt of Betil's consent is (or should be) a condition to Closing.

---

## Issue 2: Overly Broad Exclusivity Restriction

**Documents:** SLA § 3.4; § 1.1 ("Competing Product," "Licensee Facility")

**Issue.** Section 3.4 prohibits Steipend from using, licensing, or developing any "Competing Product" at any "Licensee Facility" during the Term. "Competing Product" means "any software or hardware, other than the Software and the Hardware, that monitors, records or reports the temperature, humidity or location of goods." "Licensee Facility" means "any warehouse, cross-dock, vehicle or other facility owned, leased or operated by Licensee or any of its Affiliates anywhere in the world."

The restriction is not limited to the four Licensed Sites. It applies to every facility Steipend or any Affiliate operates globally, including facilities where the ColdSentry software is not installed, and it covers any temperature, humidity, or location monitoring technology, not just direct competitors.

**Why it matters.** Steipend is a cold chain logistics operator. It likely uses (or will need to use) other monitoring systems in facilities not covered by this license—for example, in transit vehicles, in warehouses that store products outside the scope of the Warehouse Monitoring Module, or in facilities acquired through the Norrwick transaction or future growth. The exclusivity clause could prohibit even basic data loggers in a truck or a simple temperature monitor in an unlicensed warehouse. A breach of § 3.4 is a material breach of the SLA, exposing Steipend to termination (§ 13.2) and potentially to the indemnity in § 10.2(a) (breach of § 4.3, which incorporates compliance with the Agreement generally via § 4.3(a)).

**Recommendation.** Negotiate an amendment to § 3.4 that limits the exclusivity to the Licensed Sites only (i.e., the four warehouses in Schedule B), or at minimum to facilities where the Warehouse Monitoring Module is installed and in validated production use. If Betil resists, seek a carve-out for (a) transit and in-vehicle monitoring, (b) facilities not listed in Schedule B, and (c) monitoring systems that do not interface with or replace the Warehouse Monitoring Module. Given the 60-month term, this should be addressed before the next renewal or amendment cycle.

---

## Issue 3: Liability Cap Inadequate for Cold Chain Risk

**Documents:** SLA § 11.1; Side Letter ¶ 3.1

**Issue.** Section 11.1 caps each party's aggregate liability at "the fees paid or payable by Licensee under this Agreement in the 12 months preceding the claim." With the discounted Annual License Fee of $413,100 (Side Letter ¶ 3.1), the cap is approximately $413,100.

**Why it matters.** Steipend stores pharmaceutical, biologic, and food product for its customers. A software failure—such as a prolonged outage that prevents alarm generation (a Severity 1 Error under § 6.4)—could result in product excursions. A single lot of biologic product can be worth millions of dollars. Customer quality agreements typically require the warehouse operator to indemnify the customer for product loss caused by storage failures. If the root cause is a Betil software failure, Steipend's recovery from Betil is capped at ~$413,000, while its exposure to customers is uncapped. The consequential damages exclusion in § 11.2 further compounds this by excluding "loss of profits, revenue, business or goodwill," which could encompass lost customer contracts.

**Recommendation.** Seek to raise the cap for claims arising from (a) Betil's breach of § 7.4 (data security), (b) a Severity 1 Error that results in product loss, or (c) Betil's gross negligence or willful misconduct (the last is already carved out in § 11.3, but the first two are not). A reasonable ask is a super-cap of 2–3× the annual fee for data security and critical software failure claims. Alternatively, negotiate a specific indemnity from Betil for product loss caused by Software failure, subject to a higher cap. At minimum, ensure Steipend's warehouse legal liability insurance (required by § 14.3) is structured to cover the gap, and that customer agreements allocate risk appropriately.

---

## Issue 4: Consequential Damages Exclusion

**Documents:** SLA § 11.2; § 11.3 (exceptions)

**Issue.** Section 11.2 excludes all "indirect, incidental, consequential, special, exemplary or punitive damages, or for any loss of profits, revenue, business or goodwill." The exceptions in § 11.3 are limited to: indemnification obligations (§ 10), confidentiality breaches (§ 9), gross negligence/fraud/willful misconduct, and Steipend's fee-payment obligation.

**Why it matters.** The most likely scenario in which Steipend suffers significant loss is a software failure leading to undetected temperature excursions, product spoilage, and customer claims. Product spoilage could be characterized as "direct" damage (the product itself is destroyed), but the downstream costs—customer indemnity payments, lost contracts, regulatory fines, and reputational harm—are almost certainly "consequential" and excluded. The exclusion applies even if Betil was "advised of the possibility of those damages," which Steipend undoubtedly was, given the regulated nature of the operation.

**Recommendation.** Negotiate a carve-out from § 11.2 for (a) product loss or spoilage directly caused by a Software failure (i.e., the Software's failure to monitor, record, or alarm), and (b) regulatory fines or penalties imposed on Steipend as a result of a Software failure. This is a standard ask in pharma/food technology contracts. If Betil resists a full carve-out, seek a separate super-cap (e.g., 5× the annual fee) for these specific loss types.

---

## Issue 5: 60-Month Lock-In with No Termination for Convenience

**Documents:** Side Letter ¶ 2.1; SLA § 13.1, § 12.2

**Issue.** The Side Letter extends the Initial Term to 60 months (¶ 2.1), overriding the 12-month term in SLA § 12.1 (per the order of precedence in § 17.6). Section 13.1 prohibits termination for convenience by either party. Section 12.2 provides for automatic renewal for successive 12-month terms unless either party gives 90–120 days' notice of non-renewal.

**Why it matters.** Steipend is committed for at least 5 years with no exit right. If Betil's product quality deteriorates, if Steipend's business needs change (e.g., the Norrwick transaction leads to consolidation of warehouses), or if a superior competing product emerges, Steipend cannot walk away. The only termination rights are for material breach (§ 13.2), insolvency (§ 13.3), or the narrow circumstances in §§ 8.2 and 10.4. After the 60-month Initial Term, the agreement auto-renews annually, and the 15% discount (Side Letter ¶ 3.1) expires, creating a significant price step-up.

**Recommendation.** While the term is likely already agreed, Steipend should (a) calendar the non-renewal notice window (90–120 days before January 14, 2031) well in advance, (b) negotiate a termination-for-convenience right with a break fee (e.g., 6 months' fees) as part of any future amendment, and (c) assess whether the Norrwick transaction provides an opportunity to renegotiate the term or add a termination right tied to facility consolidation.

---

## Issue 6: ColdSentry 6.0 Upgrade — Notice and Revalidation Timing

**Documents:** Press Release (entire); SLA § 6.5; QA § 7.3; Side Letter ¶ 5.2, ¶ 9.3

**Issue.** The press release (dated October 13, 2026) announces ColdSentry 6.0 with general availability on November 2, 2026. Key points:

- SLA § 6.5 requires Betil to give Steipend "at least 30 days' prior written notice of any Update that requires revalidation by Licensee or that removes material functionality." The press release is a public announcement, not a targeted written notice to Steipend. There is no evidence in the folder that Betil sent a separate § 6.5 notice to Steipend's Quality Contact.
- QA § 7.3 requires 30 days' notice of any change to the "hosting environment, data center location, sub-processor or subcontractor with access to Licensee Data, or Hardware design or component that could affect the accuracy, reliability or validated state of the monitoring system." The press release states that a firmware update to the GW-50 gateway "increases local data buffering" (Press Release § 3). This is a change to Hardware firmware that could affect the validated state.
- The release includes new features (alarm analytics, audit-trail review workspace, SSO support) that will require Steipend to assess impact under its change control procedures (QA § 6.5) and potentially revalidate.
- Side Letter ¶ 9.3 entitles Steipend to an updated validation package and up to 2 days of remote validation support at no charge for major version releases requiring revalidation.

**Why it matters.** If Betil has not provided the required 30-day notice, Steipend may have a claim for breach of § 6.5 and QA § 7.3. More practically, Steipend needs to plan its revalidation activity around its inspection calendar and customer audit schedule. The 15-minute alarm acknowledgment requirement (QA § 4.2) and 90-day calibration cycle (QA § 5.1) must continue uninterrupted during any upgrade. The firmware update to the gateways, if it changes buffering behavior, could affect data integrity during network outages—a validated parameter.

**Recommendation.** (a) Confirm whether Betil sent a targeted written notice to Steipend's Quality Contact (quality@steipendcoldchain.com) at least 30 days before November 2, 2026. If not, document the shortfall and raise it at the next business review. (b) Initiate Steipend's change control assessment for ColdSentry 6.0 immediately, using the validation package and risk-based testing guide Betil will provide (Press Release § 4.2). (c) Request the Side Letter ¶ 9.3 validation support (2 days remote) and confirm the scope. (d) Specifically assess the GW-50 firmware update's impact on the validated state, including the local buffering parameter. (e) Do not deploy version 6.0 to production until Steipend's revalidation is complete and documented; Betil must continue to support 5.x for 18 months (SLA § 6.5; Press Release § 9.4).

---

## Issue 7: Steipend Not an Additional Insured Under Technology E&O Policy

**Documents:** Certificate of Insurance § 5.2 (row for Insurer B); SLA § 14.2

**Issue.** The Certificate of Insurance shows that Steipend is an additional insured under the Commercial General Liability policy (Insurer A) and the Umbrella policy (Insurer D, follow-form), but the Technology E&O / Network Security and Privacy Liability policy (Insurer B) shows "Addl Insd: N." Section 14.2 of the SLA only requires Steipend to be named as an additional insured on the CGL policy (§ 14.1(a)), so this is technically compliant.

**Why it matters.** The Technology E&O policy is the one that would respond to a data breach, software failure, or security incident—precisely the risks most relevant to Steipend. Because Steipend is not an additional insured under that policy, it has no direct right to make a claim against the insurer. If a Security Incident occurs and a third party (e.g., Steipend's customer whose product data was breached) sues, Steipend must rely on Betil's indemnification obligation under SLA § 10.1(a) (Security Incident caused by Betil's breach of § 7.4). That indemnity is subject to the § 11.1 cap (~$413,000) unless the incident involves gross negligence or willful misconduct (§ 11.3). The insurance is Betil's asset, not Steipend's.

**Recommendation.** Request that Betil add Steipend as an additional insured under the Technology E&O / Cyber policy, at least for liability arising out of a Security Incident affecting Licensee Data. If Betil refuses, negotiate a higher liability cap or a specific super-cap for data security claims (see Issue 3). As a practical matter, also confirm that Betil's policy includes "breach response costs" coverage (the Certificate § 5.7 lists it as an insuring agreement), since Steipend will need to fund its own customer and regulatory notifications under § 7.5 and will want Betil to contribute.

---

## Issue 8: Cancellation Notice Period Discrepancy

**Documents:** Certificate of Insurance § 8.2; SLA § 14.2

**Issue.** SLA § 14.2 requires Betil to give Steipend "at least 30 days' prior written notice of any cancellation or material reduction in coverage." The Certificate of Insurance § 8.2 provides that the insurer will give 30 days' notice for cancellations other than for non-payment of premium, but only **10 days' notice** for cancellation for non-payment of premium.

**Why it matters.** If Betil fails to pay its insurance premium, the insurer could cancel the policy with only 10 days' notice to Steipend. During that 10-day window, Steipend would have reduced or no insurance protection from Betil, yet the SLA requires 30 days. This is a gap between the contractual protection Steipend negotiated and the actual insurance mechanics.

**Recommendation.** Request that Betil's insurance producer add an endorsement extending the notice period for non-payment cancellations to 30 days for the benefit of the certificate holder. Alternatively, add a provision to the SLA (or a side letter amendment) requiring Betil to maintain a premium escrow or to provide Steipend with 30 days' notice of any premium payment difficulty. At minimum, flag this in Steipend's vendor risk file and monitor for renewal.

---

## Issue 9: Quality Agreement Breaches Are Also SLA Breaches

**Documents:** QA § 8.1; SLA § 4.3(e), § 13.2

**Issue.** QA § 8.1 designates every obligation of Steipend under QA §§ 4 through 6 (alarm monitoring, calibration, records, data integrity, change control) as a "Section 4.3 requirement" under the SLA. SLA § 4.3(e) makes compliance with designated Section 4.3 requirements an obligation of Steipend. A breach of § 4.3 is a breach of the SLA, and if material, gives Betil the right to terminate under § 13.2 (30-day cure period).

**Why it matters.** This means that a missed 15-minute alarm acknowledgment (QA § 4.2), a late sensor calibration (QA § 5.1), a missed quarterly user access review (QA § 6.3), or a failure to upload a calibration certificate within 5 Business Days (QA § 5.4) is not just a quality agreement issue—it is a potential SLA breach that could support termination. For a 24/7/365 operation with 760 sensors on a 90-day calibration cycle, the volume of small compliance obligations creates a meaningful risk of inadvertent material breach.

**Recommendation.** (a) Implement robust internal tracking and alerting for all QA obligations (calibration due dates, review cycles, certificate uploads). (b) Negotiate an amendment to QA § 8.1 that either (i) limits the designation to "material" breaches of QA §§ 4–6, or (ii) provides a longer cure period (e.g., 60 days) for QA-derived breaches, or (iii) requires Betil to give specific notice identifying the QA provision breached before treating it as an SLA breach. (c) In the interim, ensure that the project manager and quality team understand that QA compliance is a contractual obligation with termination consequences, not merely a best-practice guideline.

---

## Issue 10: 15-Minute Alarm Acknowledgment with No Software-Failure Carve-Out

**Documents:** QA § 4.2; SLA § 6.4 (Severity 1 definition)

**Issue.** QA § 4.2 requires Steipend to acknowledge every Excursion Alarm within 15 minutes, 24/7/365. A Severity 1 Error under SLA § 6.4 is defined as the Software being unavailable or alarm notifications not being generated or delivered. If the Software fails to deliver an alarm, Steipend cannot acknowledge it within 15 minutes because it never received it. Yet the alarm's non-delivery is a Deviation under QA § 2.2 (a "failure to respond to an Excursion Alarm within the time required by Section 4.2"), and the underlying cause is a Betil Severity 1 Error.

**Why it matters.** In a scenario where Betil's software fails to deliver alarms for, say, 4 hours (within the 4-hour target resolution for Severity 1), Steipend is technically in breach of QA § 4.2 for every alarm that should have been delivered during that period. Because QA § 8.1 makes this a Section 4.3 requirement, it is also an SLA breach. Steipend could be argued to be in material breach while simultaneously being the victim of Betil's Severity 1 Error.

**Recommendation.** Negotiate an amendment to QA § 4.2 (or a clarifying side letter) that provides: "Where an Excursion Alarm is not delivered to the On-Call Responder due to a Severity 1 Error or other failure of the Software or Hardware for which Licensor is responsible, the 15-minute acknowledgment requirement is suspended for the duration of that failure, and Licensee shall acknowledge the alarm within 15 minutes of actual delivery." This is a reasonable and practical fix that aligns the QA with the SLA's allocation of responsibility.

---

## Issue 11: Availability Credit Cap Is Nominal

**Documents:** SLA § 6.6

**Issue.** If monthly availability falls below 99.9%, Steipend is entitled to a credit of 2% of one-twelfth of the Annual License Fee for each 0.1% (or part) shortfall, capped at 20% of one-twelfth of the Annual License Fee for that month. Using the discounted fee of $413,100: one-twelfth = $34,425; maximum monthly credit = 20% × $34,425 = **$6,885**.

**Why it matters.** Even a complete monthly outage (0% availability) yields a maximum credit of $6,885. For a pharmaceutical cold chain operator, a single day of monitoring failure could result in product loss exceeding $100,000. The credit remedy is effectively a token gesture and does not compensate for real-world harm. It also does not trigger the termination right in § 13.2 unless the failure rises to a "material breach," which a single month of sub-99.9% availability may not.

**Recommendation.** (a) Negotiate a higher credit cap (e.g., 100% of one-twelfth of the Annual License Fee for a complete outage) or a tiered structure that increases credits for prolonged outages. (b) Add a provision that three or more months of sub-99.9% availability in a 12-month period constitutes a material breach giving rise to termination rights under § 13.2. (c) Ensure that the availability SLA and credit mechanism are discussed at each quarterly/twice-yearly business review (Side Letter ¶ 7.2) so that patterns are visible before they become critical.

---

## Issue 12: Surplus Lines Umbrella Insurer

**Documents:** Certificate of Insurance § 4 (Insurer D), § 11.6

**Issue.** The $5,000,000 Umbrella Liability policy is issued by Calderon Excess and Surplus Insurance Company, identified in § 11.6 as "a non-admitted insurer in certain jurisdictions" placed through a surplus lines broker. The notice states: "Non-admitted insurers are not protected by the insurance guaranty funds of the states in which they are not admitted."

**Why it matters.** If Calderon becomes financially unable to pay a claim, Steipend (as additional insured under the umbrella on a follow-form basis) has no state guaranty fund backstop. The SLA requires insurers rated "A- VII or better by A.M. Best" (§ 14.1), and Calderon is rated A+ XIV, so it meets the rating threshold. But the non-admitted status is a structural credit risk that the rating alone does not capture.

**Recommendation.** Accept the risk for now given the A+ XIV rating, but (a) note it in Steipend's vendor risk assessment, (b) request that Betil provide notice if the umbrella carrier changes at renewal, and (c) if the relationship continues beyond the current policy period, consider requesting that Betil place the umbrella with an admitted carrier or provide a letter of credit as additional security.

---

## Issue 13: Technology E&O Policy — Claims-Made Form, Retention, and Defense Cost Erosion

**Documents:** Certificate of Insurance § 5.7, § 11.3, § 11.4

**Issue.** The Technology E&O / Cyber policy (Insurer B, Harborgate Specialty) has three features that reduce its practical value:

1. **Claims-made form** (§ 5.7, § 11.3): Coverage applies only to claims first made during the policy period (or extended reporting period) for wrongful acts on or after the retroactive date (03/01/2014). If Betil lets the policy lapse or fails to renew with the same retroactive date, prior acts lose coverage.
2. **$100,000 retention per claim** (§ 5.7): The first $100,000 of any claim is Betil's (and effectively Steipend's, via the indemnity) to absorb before the insurer responds.
3. **Defense costs erode limits** (§ 11.4): Unlike the CGL policy (where defense is outside limits), the tech E&O policy's $5,000,000 limit is reduced by defense costs. In a complex data breach or product liability case, defense costs can consume a significant portion of the limit before any indemnity payment is made.

**Why it matters.** These features mean the effective coverage available to respond to a claim on Steipend's behalf is less than the $5,000,000 headline limit. The $100,000 retention is a gap that falls within the SLA's liability cap but is not covered by insurance. The claims-made form creates a renewal risk: if Betil changes carriers or lets the policy lapse, Steipend's protection for prior acts disappears.

**Recommendation.** (a) Request that Betil confirm in writing at each renewal that the tech E&O policy is renewed with the same (or earlier) retroactive date, and that Steipend receives the updated certificate (as required by § 14.2). (b) Negotiate a reduction or elimination of the $100,000 retention for claims involving Licensee Data. (c) If possible, request that defense costs be written outside the limit for the tech E&O policy, or at minimum that the limit be increased to account for expected defense costs.

---

## Issue 14: 90-Day Calibration Cycle — Operational Burden

**Documents:** QA § 5.1; SLA Schedule A.2 (760 sensors); Side Letter ¶ 4.3, ¶ 4.4

**Issue.** QA § 5.1 requires recalibration (or replacement with a currently calibrated sensor) of every sensor at least once every 90 days. With 760 sensors across four sites, this requires approximately 3,040 recalibrations per year, or roughly 8–9 per business day. The obligation is on Steipend ("Licensee shall ensure"), though Betil offers recalibration services at its then-current rates (QA § 7.5) and must maintain a pool of swap sensors.

**Why it matters.** This is a significant recurring operational cost and logistical burden. Each recalibration must be performed against NIST-traceable standards by an ISO/IEC 17025-accredited provider (QA § 5.2), cover at least three points spanning the alarm range, and generate a certificate that must be uploaded to the Software's asset register within 5 Business Days (QA § 5.4). Missing any of these steps creates a Deviation (QA § 2.2) and, via QA § 8.1, a potential SLA breach. The Side Letter's hardware price hold (¶ 4.3) covers replacement sensor costs but not the labor and logistics of the calibration program itself.

**Recommendation.** (a) Determine whether Betil's recalibration service (QA § 7.5) is the most cost-effective path versus in-house or third-party calibration, and formalize the arrangement in a services order under the SLA. (b) Build the 90-day cycle into Steipend's CMMS (computerized maintenance management system) with automated alerts at day 75 to allow for logistics lead time. (c) At the next periodic review of the QA (QA § 11.2, due every 2 years), assess whether the 90-day interval is supported by sensor accuracy data or whether a risk-based extension is justified for certain sensor types or zones. (d) Confirm that the swap sensor pool (QA § 7.5) is sized adequately for all four sites simultaneously.

---

## Issue 15: Post-Initial-Term Price Step-Up

**Documents:** Side Letter ¶ 3.1, ¶ 3.4; SLA § 5.3, § 12.3

**Issue.** The 15% discount (reducing the Annual License Fee from $486,000 to $413,100) applies only "for each Contract Year of the Initial Term" (Side Letter ¶ 3.1). After the 60-month Initial Term ends on January 14, 2031, the agreement renews at the then-current fees (SLA § 12.3), which would be the list price of $486,000 subject to § 5.3 adjustments. The fee freeze in Side Letter ¶ 3.3 (no increase before January 15, 2028) also expires after the Initial Term.

**Why it matters.** At renewal, Steipend faces an immediate ~17.7% price increase (from $413,100 to $486,000) before any CPI adjustments. Over a 5-year renewal period, this represents approximately $364,500 in additional annual cost compared to the Initial Term pricing. Combined with the no-termination-for-convenience provision (SLA § 13.1), Steipend has limited leverage at the renewal point.

**Recommendation.** (a) Begin renewal negotiations no later than 180 days before the end of the Initial Term (i.e., by mid-2030), well ahead of the 90–120 day non-renewal notice window. (b) Use the 5-year relationship, reference-call obligations (Side Letter ¶ 8), and the fact that Steipend is a multi-site, multi-year customer as leverage to negotiate a continued discount or a capped increase at renewal. (c) If Steipend is not satisfied with the renewal terms, the non-renewal notice (SLA § 12.2) must be given between 90 and 120 days before January 14, 2031—i.e., between approximately September 16, 2030 and October 16, 2030. Calendar this date now.

---

## Issue 16: Post-Termination Data Export Window

**Documents:** SLA § 7.6, § 13.4(a); Schedule A.6

**Issue.** Upon expiration or termination, Betil must make Licensee Data available for export within 30 days of Steipend's written request. If Steipend does not request export, Betil may delete the data 90 days after termination. Schedule A.6 requires retention of records for not less than 7 years from creation.

**Why it matters.** There is a tension: the 7-year retention obligation in Schedule A.6 applies during the Term, but post-termination, Betil can delete data 90 days after termination if Steipend does not act. If Steipend needs historical data for a regulatory inspection or customer audit that occurs 2 years after termination, the data may no longer be in Betil's possession. Steipend must export all data within the 90-day post-termination window to preserve its own records.

**Recommendation.** (a) Build data export into Steipend's termination/off-boarding checklist: upon any termination or non-renewal, issue the written export request under § 7.6 immediately (day 1), not at day 30. (b) Verify the completeness of the export (all temperature, humidity, alarm, and audit-trail records for the full retention period) before acknowledging receipt. (c) Store the exported data in Steipend's own records management system in a format that supports regulatory retrieval for the full 7-year period. (d) If the Change of Control (Issue 1) leads to termination by Betil, this process becomes urgent—ensure the transition assistance in § 13.5 (up to 90 days) is used to complete the export.

---

## Issue 17: Press Release References to Steipend's Sector

**Documents:** Press Release (entire, particularly § 1, § 8); SLA § 17.10; Notice Letter ¶ 6.4

**Issue.** The press release does not name Steipend and is therefore compliant with SLA § 17.10. However, it describes the product in terms that closely match Steipend's use case: "operators of temperature-controlled warehouses that store pharmaceutical, biologic and food products" (§ 1), with specific reference to "cold rooms, freezers, ultra-low-temperature units and ambient storage areas" (§ 1) and the WS-210 ultra-low-temperature probe sensor (§ 3). A reasonable reader in the life sciences logistics sector could identify Steipend as a customer, particularly given the limited number of operators using all three sensor types at multi-site scale.

Notice Letter ¶ 6.4 asks Betil not to "make any public statement about the Transaction or mention it in any customer list, marketing material or press release." The press release predates the notice letter (October 13 vs. December 4, 2026) and does not reference the Transaction, so it does not violate ¶ 6.4. But it does implicate the broader confidentiality expectations.

**Why it matters.** While not a direct breach, the press release's specificity could make Steipend identifiable to its customers and competitors. In the pharmaceutical cold chain sector, customer relationships are sensitive, and being publicly identifiable as a ColdSentry user could affect Steipend's competitive positioning or customer negotiations.

**Recommendation.** Raise this with Betil at the next business review (Side Letter ¶ 7.2). Request that future press releases and marketing materials about the Warehouse Monitoring Module avoid referencing specific sensor combinations, ultra-low-temperature capabilities, or multi-site pharmaceutical deployments that would make Steipend readily identifiable. This is consistent with SLA § 17.10's requirement that Betil not "disclose the terms of this Agreement or any Licensee Data" in customer lists.

---

## Summary Table

| # | Issue | Severity | Primary Document(s) |
|---|---|---|---|
| 1 | Change of Control consent not requested | **Critical** | Notice Letter; SLA § 15.2 |
| 2 | Exclusivity too broad (all facilities, all monitoring) | **High** | SLA § 3.4 |
| 3 | Liability cap (~$413K) inadequate for product loss risk | **High** | SLA § 11.1 |
| 4 | Consequential damages exclusion | **High** | SLA § 11.2 |
| 5 | 60-month lock-in, no convenience termination | **High** | Side Letter ¶ 2.1; SLA § 13.1 |
| 6 | ColdSentry 6.0 upgrade notice/revalidation timing | **High** | Press Release; SLA § 6.5; QA § 7.3 |
| 7 | Not an additional insured under Tech E&O / Cyber | **Medium** | Certificate § 5.2 |
| 8 | 10-day vs. 30-day cancellation notice gap | **Medium** | Certificate § 8.2; SLA § 14.2 |
| 9 | QA breaches = SLA breaches (termination risk) | **Medium** | QA § 8.1; SLA § 4.3(e) |
| 10 | 15-min alarm ack, no software-failure carve-out | **Medium** | QA § 4.2; SLA § 6.4 |
| 11 | Availability credit cap nominal ($6,885/mo max) | **Medium** | SLA § 6.6 |
| 12 | Surplus lines umbrella insurer (no guaranty fund) | **Low** | Certificate § 11.6 |
| 13 | Tech E&O: claims-made, $100K retention, defense erodes limits | **Medium** | Certificate §§ 5.7, 11.3, 11.4 |
| 14 | 90-day calibration cycle (3,040 events/yr) | **Medium** | QA § 5.1 |
| 15 | ~17.7% price step-up at end of Initial Term | **Medium** | Side Letter ¶ 3.1; SLA § 12.3 |
| 16 | 90-day post-termination data export window | **Medium** | SLA § 7.6 |
| 17 | Press release makes Steipend sector-identifiable | **Low** | Press Release; SLA § 17.10 |

---

*Prepared for internal use in advising Steipend Cold Chain Logistics, Inc. All references are to the documents in the matter folder as provided.*