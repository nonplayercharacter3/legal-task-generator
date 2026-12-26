# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Steipend Cold Chain Logistics, Inc. – Review of Betil Thermal Systems Software License Package: Identified Issues

---

## 1. Change of Control Consent Not Requested in Notice Letter

**Documents:** License Agreement § 15.2; Notice Letter ¶¶ 1.1–1.3, 2.1–2.4, 3.1

**Issue.** Section 15.2 of the License Agreement provides that a Change of Control of Licensee "is deemed an assignment of this Agreement" and "requires Licensor's prior written consent." The defined term "Change of Control" (§ 1.1) is triggered by "the direct or indirect acquisition … of beneficial ownership of more than 50% of the voting equity interests of Licensee." The Norrwick transaction described in the Notice Letter (¶ 2.1) involves acquisition of 100% of Steipend's membership interests—well over the 50% threshold.

The Notice Letter is structured purely as an informational courtesy. Paragraph 1.1 states it is "delivered for information under Section 17.3 (Notices)" and paragraph 1.3 confirms it "does not amend, waive or modify any term of the License Agreement." Nowhere does the letter request Betil's written consent to the Change of Control.

**Why it matters.** If the transaction closes on February 26, 2027 without Betil's prior written consent, Steipend will be in breach of § 15.2. Under that section, Betil may then terminate the Agreement on 30 days' written notice at any time within 12 months after it first receives written notice of the Change of Control. Given the letter is already in hand, Betil's 12-month termination window likely runs from the closing date (when the CoC "occurs"), giving Betil until approximately February 26, 2028 to terminate. Loss of the ColdSentry platform mid-term would disrupt validated monitoring at all four sites, with cascading regulatory and customer-quality-agreement consequences.

**Recommendation.** Before the February 26, 2027 closing, send Betil a formal written request for consent under § 15.2, accompanied by the information Betil would reasonably need (Norrwick's identity, business, and intent to operate Steipend as a standalone). The Notice Letter already provides much of this, but it must be reframed as a consent request. If Betil conditions consent on commercial concessions (e.g., fee increase, shortened term), the client should be prepared to negotiate. Document any consent in a signed amendment or side letter to avoid later disputes about whether consent was given.

---

## 2. Exclusivity Clause Extends to All Licensee Facilities Worldwide

**Documents:** License Agreement § 3.4; § 1.1 (definitions of "Competing Product," "Licensee Facility")

**Issue.** Section 3.4 provides: "During the Term, Licensee shall not use, license or develop any Competing Product at any Licensee Facility, and shall not engage a third party to provide temperature, humidity or location monitoring of goods at any Licensee Facility." "Licensee Facility" is defined as "any warehouse, cross-dock, vehicle or other facility owned, leased or operated by Licensee or any of its Affiliates anywhere in the world." "Competing Product" is defined as "any software or hardware, other than the Software and the Hardware, that monitors, records or reports the temperature, humidity or location of goods."

The license grant in § 2.1 is limited to four specific Licensed Sites (Schedule B). But the exclusivity restriction in § 3.4 applies to every facility Steipend or any Affiliate operates, globally, for the entire Term (now 60 months per Side Letter ¶ 2.1, plus any renewal terms).

**Why it matters.** Steipend likely operates additional warehouses, cross-docks, or vehicles beyond the four Licensed Sites. It cannot deploy any alternative temperature-monitoring solution at those other facilities—even if the alternative is for a different product type, a different customer, or a different regulatory regime—without breaching § 3.4. A breach of § 3.4 is a material breach that could support termination under § 13.2 and, because § 3.4 is not carved out of the exclusivity-of-remedy clause in § 10.6, may also limit Steipend's ability to claim other remedies. Additionally, if Steipend's parent or an Affiliate operates a facility, the restriction reaches there too.

**Recommendation.** Negotiate an amendment narrowing § 3.4 to the Licensed Sites only, or at minimum to facilities where Steipend stores pharmaceutical or biologic products subject to the same regulatory requirements as the Licensed Sites. If Betil resists, seek at least a carve-out for (a) facilities not storing regulated products, (b) vehicle-based monitoring (which is a different use case), and (c) Affiliates that are not in the cold-chain logistics business. Given the pending Norrwick transaction, this is also a good point to raise, as Norrwick's portfolio companies operate "freight forwarding, contract logistics and distribution businesses" (Notice Letter ¶ 2.3) that may already use competing monitoring.

---

## 3. Liability Cap and Consequential Damages Exclusion Are Inadequate for the Risk Profile

**Documents:** License Agreement § 11.1 (cap), § 11.2 (consequential damages exclusion), § 11.3 (exceptions); Side Letter ¶ 3.1 (discounted fee)

**Issue.** Section 11.1 caps each party's aggregate liability at "the fees paid or payable by Licensee under this Agreement in the 12 months preceding the claim." With the discounted Annual License Fee of $413,100 (Side Letter ¶ 3.1) plus the Implementation Fee amortized, the practical cap is approximately $413,000–$530,000. Section 11.2 excludes all indirect, consequential, special, exemplary or punitive damages, including "loss of profits, revenue, business or goodwill." The exceptions in § 11.3 (indemnification, confidentiality breach, gross negligence/fraud/willful misconduct, and fee payment) do not cover the most likely serious scenario: a software failure or Security Incident that causes product excursions.

**Why it matters.** Steipend stores pharmaceutical, biologic and food products for customers. A Severity 1 Error (software unavailable or alarms not delivered) that goes undetected for hours could result in destruction of high-value biologics or rejection of a pharmaceutical shipment. The cost of spoiled product, customer claims, regulatory action, and lost business relationships could easily reach seven or eight figures. Under the current structure, Steipend's recovery from Betil is capped at roughly $413,000 and excludes the product-loss damages that would constitute the bulk of the actual harm. The TEO insurance (see Issue 9 below) has a $100,000 retention, further reducing effective coverage.

**Recommendation.** At a minimum, seek to (a) raise the cap to two or three times the annual fees, or add a super-cap for Security Incidents and data loss; (b) carve out of the consequential damages exclusion any damages arising from a Security Incident caused by Betil's breach of § 7.4 (data security) or a Severity 1 Error that Betil fails to resolve within the § 6.4 target time; and (c) confirm that the TEO insurance policy's coverage (including breach response costs) is sufficient to bridge the gap. If Betil will not move on the cap, ensure the client's own product liability and warehouse legal liability insurance (required by § 14.3) explicitly covers losses caused by third-party software failure, and that the customer quality agreements allocate excursion risk appropriately.

---

## 4. ColdSentry 6.0 Revalidation Timeline Is Operationally Unworkable

**Documents:** License Agreement § 6.5 (30-day notice of updates requiring revalidation); Quality Agreement § 6.6 (revalidation within the 30-day notice period); Press Release (GA date November 2, 2026); Side Letter ¶ 9.3 (revalidation support)

**Issue.** The press release (dated October 13, 2026) announces ColdSentry 6.0 as a major release with general availability on November 2, 2026. Under § 6.5 of the License Agreement, Betil must give Steipend "at least 30 days' prior written notice of any Update that requires revalidation." Quality Agreement § 6.6 then requires Steipend to "complete its impact assessment and any revalidation within the 30-day notice period or such longer period as the parties agree in writing."

The press release is a public announcement, not a targeted written notice to Steipend under § 6.5. Even if it were treated as notice, 30 days to (a) perform an impact assessment, (b) plan and execute performance qualification across four sites, (c) document the results under Steipend's change control procedures, and (d) update SOPs and training is extremely tight for a regulated operation. The Side Letter (¶ 9.3) provides only "up to two days of remote validation support" for major version revalidation.

**Why it matters.** If Steipend cannot complete revalidation within the 30-day window, it faces a dilemma: either delay the upgrade and remain on 5.x (supported for only 18 months per Press Release § 4.3 and License Agreement § 6.5), or deploy 6.0 without completed revalidation, which would be a Deviation under the Quality Agreement (§ 2.2) and a potential breach of § 4.3(d) of the License Agreement (using the Software in accordance with the Documentation). A Deviation triggers the CAPA process and could be cited in a customer audit or FDA inspection.

**Recommendation.** Immediately confirm with Betil whether it has sent (or will send) the specific 30-day written notice required by § 6.5, along with the updated validation package, release notes with risk classifications, and the risk-based testing guide referenced in the press release (§ 4.2). If the 30-day period is already running from the press release date, request a written extension under the "such longer period as the parties agree in writing" language in QA § 6.6. Given four sites and the depth of revalidation needed for a major version in a Part 11 environment, request at least 60–90 days. Also confirm that the two days of remote support under Side Letter ¶ 9.3 are sufficient or negotiate additional on-site support.

---

## 5. Data Retention Conflict: Seven-Year Requirement vs. 90-Day Post-Termination Deletion

**Documents:** License Agreement § 7.6 (retention and return); Schedule A ¶ A.6 (7-year retention); Side Letter ¶ 2.1 (60-month Initial Term)

**Issue.** Schedule A ¶ A.6 requires Betil to retain temperature, humidity, alarm and audit-trail records "for not less than seven years from the date of their creation." Section 7.6 confirms that during the Term, Betil retains records for "the longer of (a) the Term and (b) the retention period stated in Schedule A." However, the second part of § 7.6 provides that after expiration or termination, Betil must make data available for export within 30 days, and "After that export, or 90 days after expiration or termination if Licensee does not request export, Licensor shall securely delete the Licensee Data, except for copies required to be retained by Applicable Law."

The Initial Term is 60 months (5 years) per Side Letter ¶ 2.1. Records created in Contract Year 1 must be retained for 7 years from creation, meaning they remain within their retention window for 2 years after the Term ends. If the agreement expires or is terminated at the end of the 5-year term, § 7.6 authorizes Betil to delete those records 90 days post-termination unless they are "required to be retained by Applicable Law."

**Why it matters.** For pharmaceutical and biologic products, 21 C.F.R. Parts 210/211 and USP <1079> support long-term record retention, and Steipend's customer quality agreements likely impose 7-year or longer retention obligations. However, the "Applicable Law" exception in § 7.6 may not clearly cover records retained pursuant to customer contractual obligations rather than direct legal mandates. If Betil deletes records at day 90 post-termination and Steipend later needs them for a customer audit, regulatory inspection, or product liability defense, the records will be gone.

**Recommendation.** Amend § 7.6 to provide that the 90-day post-termination deletion does not apply to records still within their Schedule A ¶ A.6 retention period. Alternatively, require Betil to retain all Licensee Data for the full 7-year period from creation regardless of termination, with deletion only after that period expires. At minimum, add language clarifying that "Applicable Law" includes retention obligations imposed by Steipend's customer quality agreements to the extent those agreements incorporate regulatory requirements. Also ensure Steipend exports all data well before any anticipated termination date.

---

## 6. Auto-Renewal for 60-Month Terms with a Narrow 30-Day Notice Window

**Documents:** License Agreement § 12.2 (auto-renewal); Side Letter ¶ 2.1 (60-month Initial Term)

**Issue.** Section 12.2 provides that the Agreement "shall automatically renew for successive renewal terms, each equal in length to the Initial Term." Because the Side Letter extends the Initial Term to 60 months, each renewal term is also 60 months. Either party must give written notice of non-renewal "not more than 120 days and not less than 90 days before the end of the then-current term"—a 30-day window.

**Why it matters.** If Steipend misses the 30-day window (between 120 and 90 days before the end of a 5-year term), it is locked into another 5-year commitment. Over the life of the relationship, this could mean a 10-, 15- or 20-year lock-in. Given that the technology landscape in cold-chain monitoring is evolving rapidly, and that Steipend is undergoing a Change of Control (Norrwick), the new ownership may want flexibility to reassess vendor relationships. The fee-adjustment provision (§ 5.3, as modified by Side Letter ¶ 3.3) allows increases after January 15, 2028, compounding the cost of a locked-in renewal.

**Recommendation.** Calendar the non-renewal notice deadline immediately: for the current 60-month term ending January 14, 2031, the window opens September 16, 2030 (120 days prior) and closes October 16, 2030 (90 days prior). Set internal reminders for both dates. In any renegotiation (e.g., when seeking CoC consent), consider requesting that renewal terms be 12 months rather than 60 months, or that the non-renewal notice window be extended to 180 days. At minimum, ensure the client's contract management system flags this deadline.

---

## 7. Quality Agreement Obligations Designated as Section 4.3 Requirements Trigger Indemnification

**Documents:** Quality Agreement § 8.1; License Agreement § 4.3(e), § 10.2(a)

**Issue.** Quality Agreement § 8.1 provides: "For purposes of Section 4.3(e) of the License Agreement, each obligation of Licensee under Sections 4 through 6 of this Quality Agreement is designated a Section 4.3 requirement." Sections 4–6 of the QA cover alarm monitoring and response (including 15-minute acknowledgment, 24/7/365), calibration (90-day interval), records, data integrity, and change control.

Under License Agreement § 10.2(a), Steipend must indemnify Betil for Third-Party Claims "to the extent arising out of … Licensee's breach of Section 4.3." Because every QA obligation in §§ 4–6 is now a § 4.3 requirement, a breach of any of them—such as a missed calibration, a late alarm acknowledgment, or a failure to perform a quarterly alarm test—potentially triggers Steipend's indemnification obligation to Betil.

**Why it matters.** The QA obligations are numerous and operationally demanding. A single missed 90-day calibration on one of 760 sensors, or a 16-minute alarm acknowledgment on a Sunday night, constitutes a breach. If that breach coincides with a product excursion that leads to a customer claim or regulatory action, and the customer or regulator brings a Third-Party Claim that names Betil (e.g., alleging Betil's system was inadequately maintained), Steipend could be on the hook to indemnify Betil. The indemnity is not subject to the § 11.1 cap because § 11.3 carves out "either party's obligations under Section 10."

**Recommendation.** Negotiate a materiality threshold or safe harbor: the § 8.1 designation should apply only to breaches that are material and that actually cause or contribute to a Third-Party Claim. Alternatively, limit the indemnification trigger to breaches of QA obligations that are within Steipend's sole control (e.g., alarm acknowledgment) rather than obligations that depend on Betil's performance (e.g., calibration services under QA § 7.5). At minimum, ensure Steipend's quality team has robust internal controls and alerting for the 90-day calibration cycle and 15-minute alarm acknowledgment, and that deviations are documented and closed promptly to limit exposure.

---

## 8. Hardware Becomes Useless if Software License Terminates (Firmware Dependency)

**Documents:** License Agreement § 2.2 (title to Hardware; firmware is "licensed, not sold, and forms part of the Software"); § 13.4(a) (license terminates on expiration)

**Issue.** Section 2.2 provides that "Title to the Hardware passes to Licensee on delivery" but immediately adds: "Any firmware embedded in the Hardware is licensed, not sold, and forms part of the Software for purposes of this Agreement." When the license terminates under § 13.4(a), "the license in Section 2.1 terminates, and Licensee shall cease using the Software." Because the firmware is part of the Software, the sensors and gateways that Steipend owns become inoperable the moment the license ends.

**Why it matters.** Steipend has invested $159,280 in Hardware (Schedule A ¶ A.2) plus the cost of spares (Side Letter ¶ 4.5: 16 WS-200 sensors and 4 WS-210 sensors). If the agreement is terminated—whether by Betil exercising its CoC termination right under § 15.2, by mutual agreement, or by expiration—Steipend is left with $159,280+ of bricked hardware and only 90 days of read-only access to export data (§ 13.4(a)). The transition assistance in § 13.5 is available for up to 90 days at Betil's "then-current professional services rates," which per Side Letter ¶ 5.4 are $145–$245/hour. Replacing all sensors and gateways at four sites on an emergency basis would be costly and time-consuming, with significant risk to the validated state.

**Recommendation.** Seek an amendment providing that, on termination, the firmware license continues for a transition period (e.g., 12 months) sufficient for Steipend to deploy a replacement system, or that Betil will provide the Hardware in a mode that allows local data logging and export without the full Software license. Alternatively, negotiate a buyout price for the firmware that would allow Steipend to continue using the Hardware standalone. At minimum, ensure the § 13.5 transition assistance period is extended from 90 days to 180 days and that the rates are capped at the Side Letter ¶ 5.4 rate card.

---

## 9. Technology E&O Insurance: Claims-Made Structure, $100,000 Retention, and No Additional-Insured Status

**Documents:** Certificate of Insurance §§ 5.7, 6.2, 11.3, 11.4; License Agreement § 14.1(b)

**Issue.** The TEO policy (Insurer B, Harborgate Specialty) has three features that warrant attention:

- **Claims-made form** (§ 5.7): Coverage applies only to claims "first made against the named insured during the policy period, or any applicable extended reporting period." If the policy is not renewed, or is renewed with a later retroactive date or different terms, claims for wrongful acts committed during the prior policy period but first made after expiration would be uncovered.
- **$100,000 retention per claim** (§ 5.7): The first $100,000 of any TEO claim is Betil's (and effectively Steipend's, since Steipend would be the claimant) responsibility before insurance responds.
- **No additional insured status** (§ 5.2, row B: "Addl Insd" = N): Steipend is not named as an additional insured under the TEO policy. It is only an additional insured under the CGL and Umbrella policies. This means Steipend cannot directly make a claim under the TEO policy; it must seek recovery from Betil contractually and rely on Betil to tender the claim to its insurer.

**Why it matters.** The most likely serious claim scenario—a Security Incident causing data breach or a software failure causing product loss—would fall under the TEO policy. Steipend is not an additional insured, so it has no direct right to the $5M coverage. If Betil is slow to tender, disputes the claim, or becomes insolvent, Steipend's recovery depends on its contractual rights against Betil, which are subject to the § 11.1 cap (~$413,000) and the § 11.2 consequential damages exclusion. The $100,000 retention means that even if Betil cooperates fully, the first $100,000 of the loss is not covered by insurance and must come from Betil's pocket—reducing the effective insurance protection.

**Recommendation.** Request that Steipend be named as an additional insured (or at least a "covered person") under the TEO policy, or that the License Agreement include a provision requiring Betil to maintain the TEO policy on a claims-made basis with a retroactive date no later than the Effective Date (January 15, 2026) for the duration of the Term plus the 7-year data retention period. Also request that the retention be reduced or that Betil be contractually obligated to advance the $100,000 retention amount to Steipend promptly upon a covered claim. Confirm at each renewal that the retroactive date has not been moved forward.

---

## 10. Umbrella Policy Issued by Non-Admitted (Surplus Lines) Insurer

**Documents:** Certificate of Insurance § 11.6; § 4 (Insurer D: Calderon Excess and Surplus Insurance Company, A+ XIV)

**Issue.** Section 11.6 of the certificate states: "The Umbrella Liability policy is issued by Calderon Excess and Surplus Insurance Company, a non-admitted insurer in certain jurisdictions. It is placed through a licensed surplus lines broker. Non-admitted insurers are not protected by the insurance guaranty funds of the states in which they are not admitted."

**Why it matters.** The $5M umbrella is the top layer of protection for catastrophic losses. If Calderon becomes insolvent, Steipend (as additional insured) and Betil would have no guaranty fund backstop in the states where Calderon is non-admitted. Given that the Licensed Sites are in New Jersey and Pennsylvania, the practical impact depends on whether Calderon is admitted in those states. The A+ XIV rating is strong, but the structural risk remains.

**Recommendation.** Ask Betil to confirm whether Calderon is admitted in New Jersey and Pennsylvania. If not, request that the umbrella be placed with an admitted insurer, or that Betil provide a letter of credit or other financial guarantee backing the umbrella layer. At minimum, note this in the client's vendor risk file and monitor Calderon's financial ratings at each renewal.

---

## 11. 90-Day Sensor Calibration Interval Is Aggressively Burdensome

**Documents:** Quality Agreement § 5.1; License Agreement Schedule A ¶ A.2 (760 sensors); Side Letter ¶ 4.3 (hardware price hold)

**Issue.** Quality Agreement § 5.1 requires each of the 760 sensors to be "recalibrated, or replaced with a sensor bearing a current calibration certificate, at least once every ninety (90) days." This means approximately 200 sensors per month must be removed, recalibrated (or replaced), and returned. Section 5.2 requires calibration against NIST-traceable reference standards by Betil or an ISO/IEC 17025-accredited provider, at three points spanning the alarm range. Section 5.4 requires uploading each calibration certificate to the Software's asset register within 5 Business Days.

**Why it matters.** The operational burden is significant: 760 sensors × 4 recalibrations per year = 3,040 calibration events annually. Each event involves removing a sensor from a validated zone (a change control event under QA § 6.5), sending it for calibration or swapping it with a spare, and documenting the process. The Side Letter (¶ 4.5) provides only 20 spare sensors initially. QA § 7.5 requires Betil to "maintain a pool of calibrated swap sensors sufficient to permit like-for-like exchange at each Licensed Site," but does not specify the size of that pool. If the swap pool is inadequate, Steipend will have gaps in monitoring during the calibration cycle, creating Deviations.

**Recommendation.** Confirm the size and location of Betil's swap sensor pool and whether it is sufficient to cover the 90-day cycle without monitoring gaps. If not, negotiate a larger spare inventory or on-site calibration capability. Also assess whether the 90-day interval is truly necessary for the sensor types and storage conditions involved, or whether a risk-based approach (e.g., 180 days for stable ambient zones, 90 days for ultra-low-temperature zones) could be agreed. Any change would require a written amendment to the QA.

---

## 12. 15-Minute Alarm Acknowledgment Requirement (24/7/365)

**Documents:** Quality Agreement § 4.2; § 4.1 (on-call coverage); License Agreement § 6.4 (Severity 1 response time: 30 minutes)

**Issue.** Quality Agreement § 4.2 requires "every Excursion Alarm" to be acknowledged "within fifteen (15) minutes after the Software first delivers the alarm notification. This applies 24 hours a day, 7 days a week, 365 days a year, including weekends and public holidays." Section 4.1 requires at least one primary and one secondary On-Call Responder for every hour of every day at each of the four Licensed Sites.

**Why it matters.** A 15-minute acknowledgment window, around the clock, at four sites, is a significant staffing commitment. If an On-Call Responder fails to acknowledge within 15 minutes, that is a Deviation (QA § 2.2) and, because QA § 4.2 is designated a § 4.3 requirement (QA § 8.1), a breach of the License Agreement that could trigger indemnification (see Issue 7). The alarm testing requirement (QA § 4.6, quarterly) adds further burden. While the License Agreement gives Betil 30 minutes to respond to a Severity 1 Error (§ 6.4), Steipend's own acknowledgment clock starts when the alarm is delivered to its personnel—meaning if Betil's system takes 29 minutes to deliver the alarm, Steipend has only 1 minute to acknowledge.

**Recommendation.** Clarify in writing (via a side letter or QA amendment) that the 15-minute acknowledgment clock starts when the alarm is successfully delivered to the On-Call Responder's device, not when the Software generates the alarm. If delivery is delayed due to a Betil system issue, the clock should be tolled. Also confirm that the escalation tree (primary → secondary → site operations manager) provides sufficient backup to meet the 15-minute target during periods when the primary is unavailable. Document the on-call scheduling process and test it quarterly as required.

---

## 13. Press Release May Constitute Impermissible Publicity

**Documents:** License Agreement § 17.10; Side Letter ¶ 8.3; Press Release (entire)

**Issue.** Section 17.10 of the License Agreement provides: "Neither party may issue any press release or public announcement that names the other party in connection with this Agreement without the other party's prior written approval. Licensor may, however, identify Licensee by name as a customer of the ColdSentry Platform in customer lists, provided that Licensor does not disclose the terms of this Agreement or any Licensee Data."

The ColdSentry 6.0 press release does not name Steipend specifically. However, it describes in detail the regulated warehouse use case ("operators of temperature-controlled warehouses that store pharmaceutical, biologic and food products"), quotes the CEO discussing "warehouse operators in the life sciences and food sectors," and describes features (customer portal, alarm analytics, audit-trail review) that are specific to Steipend's deployment. While not a direct naming, the release is clearly targeted at Steipend's customer segment and could be reasonably understood to reference Steipend's relationship with Betil.

Side Letter ¶ 8.3 states: "Nothing in this paragraph 8 permits either party to issue any press release, case study or public announcement that names the other party. Section 17.10 of the License Agreement continues to govern those matters."

**Why it matters.** This is a lower-severity issue, but it sets a tone. If Betil's marketing increasingly targets Steipend's specific use case without consent, it could create competitive concerns (particularly if Norrwick's portfolio includes competitors) and erode the confidentiality expectations. The Notice Letter (¶ 6.4) specifically asks Betil not to make public statements about the Transaction, which is a related but distinct point.

**Recommendation.** No immediate action required, but monitor Betil's marketing. If future releases or case studies become specific enough to identify Steipend or its customers, raise the issue under § 17.10 and request prior written approval before publication.

---

## 14. Notice Letter Does Not Address Betil's Right to Terminate for CoC

**Documents:** Notice Letter ¶¶ 1.1–1.3, 3.1–3.4; License Agreement § 15.2

**Issue.** Related to Issue 1, but a distinct drafting concern: the Notice Letter goes to great lengths to assure Betil of operational continuity (¶¶ 3–10) but is silent on the legal effect of the transaction under § 15.2. It does not acknowledge that the transaction constitutes a Change of Control requiring consent, does not request consent, and does not address what happens if Betil withholds consent or exercises its termination right.

Paragraph 1.3 states the letter "does not amend, waive or modify any term of the License Agreement." This is correct as a matter of law (a unilateral letter cannot amend a bilateral agreement), but it also means the letter does not create any estoppel or waiver of Betil's § 15.2 rights. Betil is free to ignore the continuity assurances and terminate if it chooses.

**Why it matters.** The letter gives a false sense of security. The client may believe that because it notified Betil in detail and Betil did not object, the transaction is effectively approved. In reality, silence is not consent. Betil's termination right under § 15.2 is express and does not require Betil to show harm or justify its decision.

**Recommendation.** As noted in Issue 1, send a formal consent request before closing. In that request, explicitly state that Steipend is seeking Betil's written consent under § 15.2 and that, absent consent, Steipend would consider the transaction a breach of § 15.2 by Steipend for which Betil's sole remedy is the termination right in § 15.2 (i.e., no damages). This frames the negotiation and makes clear that Steipend understands the legal dynamic.

---

## 15. Side Letter Rate Card Expires After Three Contract Years Without Automatic Extension

**Documents:** Side Letter ¶ 5.4

**Issue.** Paragraph 5.4 provides a fixed professional services rate card for "the first three Contract Years." After that, "those rates may be adjusted by Licensor on 60 days' written notice. Each adjustment shall not exceed 5% of the rate in effect immediately before it."

**Why it matters.** The Initial Term is 60 months (5 years). The rate card protection expires at month 36, leaving 2 years of the term during which Betil can increase rates by up to 5% per adjustment (on 60 days' notice). If Betil adjusts at month 36 and again at month 48, rates could be up to ~10% higher than the negotiated card. For services like validation support (critical for the 6.0 upgrade and any future major releases) or field technician visits (needed for hardware issues), this represents unbudgeted cost growth.

**Recommendation.** In any renegotiation (e.g., when seeking CoC consent), request that the rate card be extended for the full Initial Term or that the 5% annual adjustment cap be reduced to 3%. At minimum, calendar the month-36 date (January 15, 2029) to prepare for potential rate increases and budget accordingly.

---

## Summary of Priority Actions

| Priority | Issue | Deadline / Trigger |
|---|---|---|
| **Urgent** | Request CoC consent from Betil (§ 15.2) | Before February 26, 2027 closing |
| **Urgent** | Confirm 6.0 revalidation notice and request extension of 30-day window | Immediately (GA was November 2, 2026) |
| **High** | Negotiate data retention fix for post-termination period (§ 7.6 / Sch. A ¶ A.6) | Before any termination scenario; ideally in CoC consent negotiation |
| **High** | Address liability cap / consequential damages gap (§§ 11.1–11.3) | In next amendment cycle |
| **High** | Confirm TEO insurance: additional insured status, retroactive date, retention | At each policy renewal (next: ~December 2027) |
| **Medium** | Narrow exclusivity clause (§ 3.4) to Licensed Sites | In CoC consent negotiation |
| **Medium** | Address hardware firmware dependency on termination (§ 2.2) | In next amendment cycle |
| **Medium** | Calendar auto-renewal non-renewal window (Sept–Oct 2030) | Set reminder now |
| **Medium** | Confirm swap sensor pool adequacy for 90-day calibration cycle | Before next calibration quarter |
| **Low** | Monitor Betil marketing for § 17.10 issues | Ongoing |
| **Low** | Calendar Side Letter rate card expiration (January 15, 2029) | Set reminder now |