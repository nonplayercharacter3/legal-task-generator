# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Rilesk Linen Services, Inc. – Vamux Software Arrangement: Issue Identification and Recommended Fixes

---

## I. CRITICAL ISSUES

### 1. Change of Control – Pellacor Transaction Not Covered by Consent

**Where:** License Agreement § 15.2; Amendment No. 1, Recital C and § 5.

**Issue:** Amendment No. 1, Recital C acknowledges that Rilesk Holdings Corp. entered into a Stock Purchase Agreement dated September 21, 2026 with Pellacor Laundry Partners, L.P. However, Amendment No. 1 § 5 expressly states that nothing in the Amendment "constitutes a consent to any act or transaction, or a waiver of any right, remedy, power or condition of either Party under the License Agreement." License Agreement § 15.2 requires Licensor's prior written consent for any Change of Control and provides that, absent consent, Licensor may terminate and **all Subscription Fees for the remainder of the Term become immediately due and payable.**

**Why it matters:** If the Pellacor transaction closes without separate written consent from Vamux, Vamux can terminate the agreement and accelerate all remaining fees. Given the 5-year auto-renewal terms (see Issue 2), the "remainder of the Term" could encompass multiple renewal periods. At 7 facilities × $4,850/month, that is approximately $407,400/year, potentially accelerating over $2 million or more. The Parent Guaranty (see Issue 7) would make Rilesk Holdings liable for the accelerated amount.

**Recommended fix:** Obtain Vamux's written consent to the Pellacor Change of Control before closing, either as a standalone consent letter or as Amendment No. 2. Negotiate to remove or soften the fee-acceleration consequence (e.g., replace with a termination right only, or limit acceleration to the then-current term rather than all renewal terms).

---

### 2. Renewal Term Length – Material Deviation from Term Sheet

**Where:** Term Sheet § 15.2; License Agreement § 12.2.

**Issue:** The Term Sheet provided for "one-year renewal terms." The executed License Agreement provides for "successive five (5) year Renewal Terms." This is a five-fold increase in the commitment period per renewal cycle.

**Why it matters:** Combined with the narrow non-renewal window (Issue 3), Rilesk could be locked into the relationship for 5 years at a time with very limited opportunity to exit. If Vamux's service quality declines or pricing becomes unfavorable, Rilesk cannot walk away for up to 5 years.

**Recommended fix:** Negotiate an amendment reducing the Renewal Term to one year (as originally contemplated in the Term Sheet), or at minimum three years. Alternatively, add a termination-for-convenience right after the Initial Term with a reasonable notice period and pro-rata refund.

---

### 3. Asymmetric and Narrow Non-Renewal Notice Window

**Where:** License Agreement § 12.2.

**Issue:** Rilesk must deliver non-renewal notice "no earlier than one hundred twenty (120) days, and no later than ninety (90) days, before the expiration" of the then-current term. This creates a 30-day window. Vamux, by contrast, need only give 90 days' notice (no upper bound). If Rilesk misses the 120–90 day window, it is bound for another 5-year term.

**Why it matters:** The narrow window creates a significant administrative risk. A missed deadline (due to internal approval delays, key personnel turnover, or simply oversight) results in a 5-year lock-in. The asymmetry also means Vamux can signal non-renewal early (90 days out) while Rilesk is still deciding, giving Vamux leverage.

**Recommended fix:** Expand Rilesk's non-renewal window to "no earlier than 180 days and no later than 90 days before expiration," or make it a simple "at least 90 days" requirement (matching Vamux's obligation). Add a provision that Vamux must send a written reminder of the upcoming non-renewal deadline at least 150 days before the window opens.

---

### 4. Exclusivity Covenant – Scope Expanded Beyond Term Sheet

**Where:** Term Sheet § 6.2(a); License Agreement §§ 1.20, 4.5.

**Issue:** The Term Sheet limited exclusivity to "Licensee only, at Exhibit A plants only." The License Agreement expands the restriction to "Licensee **and its Affiliates**" and applies "anywhere in the **Territory**" (defined in § 1.20 as "the entire world"). The restricted activities include not only licensing and using competing software but also "**develop**ing" it.

**Why it matters:** Rilesk Holdings Corp. and any of its other operating subsidiaries are "Affiliates" under § 1.2 (control = >50% ownership). If Rilesk Holdings owns or acquires any other laundry or textile-cleaning business, that entity is also barred from using or developing competing software anywhere in the world. The "develop" restriction could even impede internal R&D. The worldwide scope is particularly problematic if Rilesk expands internationally.

**Recommended fix:** Amend § 4.5 to (a) limit the restriction to Licensee (not Affiliates), or at minimum to Affiliates that operate industrial laundry plants; (b) limit the geographic scope to the United States or to the Mid-Atlantic region; and (c) carve out software that is used for a different line of business (e.g., a hotel management system that includes a linen module but is not primarily a laundry plant production tool).

---

### 5. Side Letter – Integration Claims Indemnity Is Overly Broad and Uncapped

**Where:** Side Letter §§ 1.6, 3.1, 3.2, 3.3; License Agreement §§ 10.2, 11.1, 11.3(a).

**Issue:** "Integration Claims" (Side Letter § 1.6) encompass any third-party claim alleging: (a) damage to or loss of linens; (b) chemical burns, bodily injury, or illness attributable to chemical residues; (c) failure of healthcare linens to meet hygienic or accreditation standards; or (d) violation of environmental, safety, or chemical handling law. Rilesk indemnifies Vamux for **all** such claims (Side Letter § 3.1). The exceptions (§ 3.3) are limited to (a) Vamux's failure to transmit Dosing Data in the form supplied, where caused by an uncorrected Dosing Integration defect, and (b) Vamux's gross negligence, fraud, or willful misconduct.

Because Side Letter § 3.2 characterizes these as "indemnification obligations under Section 10.2," and License Agreement § 11.3(a) excludes indemnification obligations from the liability cap, this indemnity is **uncapped**.

**Why it matters:** If a patient suffers a chemical burn from residual detergent on a hospital gown, or a hospital accredits body finds linens failed disinfection standards, the resulting claim (which could involve significant bodily injury damages or regulatory fines) flows to Vamux, and Rilesk must indemnify Vamux in full. The exceptions are narrow: ordinary negligence by Vamux in building or maintaining the Dosing Integration is not covered. Rilesk bears the risk of Vamux's ordinary-negligent errors in the integration.

**Recommended fix:** (a) Add an exception for Integration Claims to the extent caused by Vamux's negligence (not just gross negligence) in designing, developing, maintaining, or supporting the Dosing Integration; (b) cap the Integration Claims indemnity at a stated amount (e.g., 2× annual subscription fees) or at least subject it to the general liability cap in License Agreement § 11.1; and (c) clarify that where a claim is caused by the combined negligence of both parties, liability is allocated proportionally.

---

### 6. Order of Precedence Omits the Side Letter and Parent Guaranty

**Where:** License Agreement § 17.3.

**Issue:** The order of precedence is: "Amendments, then License Agreement, Service Level Schedule, Quality Agreement, Statements of Work." The Side Letter (dosing integration) and the Parent Guaranty are not listed.

**Why it matters:** If a conflict arises between the Side Letter and the License Agreement (e.g., on indemnification scope, data ownership, or support obligations), there is no agreed rule for resolution. The Side Letter § 12.1 says it "supplements" the License Agreement but does not address conflicts. In litigation, a court would have to apply general contract interpretation principles, creating uncertainty.

**Recommended fix:** Amend License Agreement § 17.3 to include the Side Letter and Parent Guaranty in the precedence order. A reasonable placement would be: Amendments, Side Letter, License Agreement, Service Level Schedule, Quality Agreement, Statements of Work, Parent Guaranty. (The Side Letter should rank above the License Agreement because it represents a later, more specific agreement on the dosing integration.)

---

### 7. Parent Guaranty – No Liability Cap, Auto-Covers Amendments, Different Governing Law

**Where:** Parent Guaranty §§ 2.1, 4.1(a), 9.1; License Agreement § 16.1.

**Issue:** Three compounding problems:

- **No cap.** The Guaranty covers "all present and future obligations" (§ 2.1), including indemnification and the accelerated fees under § 15.2 of the License Agreement. There is no limitation of liability in the Guaranty itself.
- **Auto-covers amendments.** § 4.1(a) provides that the Guaranty is not affected by "any amendment, supplement, extension, renewal, restatement or other modification of any Licensee Document, **including any increase in the Fees, any change to the Facilities listed in Exhibit A, and any extension of the Term**." Rilesk Holdings cannot be surprised by increased obligations.
- **Different governing law.** The Guaranty is governed by New York law (§ 9.1) and subject to New York courts (§ 9.2), while the License Agreement is governed by Delaware law (§ 16.1) and subject to Delaware courts (§ 16.2).

**Why it matters:** Rilesk Holdings' exposure is unlimited and automatically expands with any amendment. If Vamux and Rilesk amend the License Agreement to add facilities, increase fees, or extend the term, the Guaranty covers the delta without Rilesk Holdings' fresh consent. The split governing law creates the risk of inconsistent interpretations and forces Rilesk Holdings to litigate in New York while the underlying contract is litigated in Delaware.

**Recommended fix:** (a) Add a cap to the Guaranty (e.g., the greater of 12 months of fees or a stated dollar amount); (b) require Rilesk Holdings' written consent to any amendment that increases Guaranteed Obligations by more than a de minimis threshold; and (c) conform the governing law and forum to Delaware to match the License Agreement.

---

## II. SIGNIFICANT ISSUES

### 8. Dosing Integration Not a "Core Function" Under the Service Level Schedule

**Where:** Service Level Schedule § 2.4; Side Letter § 6.2.

**Issue:** The "Core Function" definition in the Service Level Schedule lists five specific functions (plant production recording, linen tracking, route planning, driver mobile, and authentication). The Dosing Integration is not included. Side Letter § 6.2 classifies a failure of outbound Dosing Data transmission as Severity 2 (12-hour resolution time), "unless it qualifies as Severity 1." However, because the Dosing Integration is not a Core Function, its complete failure would not trigger the Severity 1 classification based on "a Core Function is inoperable" (Service Level Schedule § 6.1).

**Why it matters:** If the Dosing Integration goes down entirely, Rilesk's wash aisles lose automated formula selection. Rilesk must fall back to manual operation (Side Letter § 4.6). The 12-hour resolution target for Severity 2 is long for a system that directly affects chemical dosing in healthcare linen processing. A complete outage that should intuitively be "Critical" is treated as "High."

**Recommended fix:** Amend Side Letter § 6.2 to classify a complete failure of the Dosing Integration (both inbound and outbound) at any Facility as Severity 1, or add the Dosing Integration to the Core Function definition in Service Level Schedule § 2.4.

---

### 9. Deemed Acceptance Provisions in SOW and Side Letter

**Where:** SOW No. 1 § 5.2(d)–(e); Side Letter § 5.2.

**Issue:** In both the SOW and the Side Letter, if Rilesk does not respond within 10 business days to a deliverable or acceptance notice, the item is **deemed accepted**. Additionally, SOW § 5.2(e) provides that Rilesk's "production use" of the Software at a facility (outside a supervised go-live) constitutes acceptance of the go-live milestone.

**Why it matters:** In a fast-paced industrial laundry operation, it is easy to miss a 10-business-day deadline. Once deemed accepted, Rilesk loses the ability to later claim the deliverable was nonconforming. The "production use equals acceptance" rule is particularly dangerous: if Rilesk begins using the software at a plant to keep operations running (which it must, as a daily processor of healthcare linens), it may inadvertently accept a go-live milestone with known defects.

**Recommended fix:** (a) Extend the deemed-acceptance period to 15 or 20 business days; (b) delete or narrow SOW § 5.2(e) so that production use does not constitute acceptance unless Rilesk's project manager has confirmed in writing that go-live criteria are met; and (c) add a provision that deemed acceptance does not waive Rilesk's rights under the warranty (License Agreement § 9.5) or service levels.

---

### 10. Customer Portal Terms Controlled by Vamux

**Where:** License Agreement § 2.3.

**Issue:** Rilesk must require its hospital and hotel customers to "accept Licensor's standard portal terms of use, which are posted within the customer portal." Vamux can unilaterally change those terms (they are "posted" and not attached to the agreement).

**Why it matters:** Rilesk's customer contracts with hospitals and hotels may contain data protection, confidentiality, or service-level obligations that conflict with Vamux's portal terms. If Vamux changes its portal terms to, for example, permit broader data use or limit its liability to end-users, Rilesk could be in breach of its customer contracts without having agreed to the change. Rilesk has no approval right over the portal terms.

**Recommended fix:** Amend § 2.3 to require that (a) Vamux's portal terms be attached as an exhibit to the License Agreement; (b) Vamux give Rilesk 30 days' prior notice of any material change to the portal terms; and (c) Rilesk have the right to object to changes that would conflict with Rilesk's obligations to its customers, with a good-faith resolution process.

---

### 11. Intellectual Property in Configurations Owned by Vamux

**Where:** License Agreement § 9.2; SOW No. 1 § 4.2.

**Issue:** "Any deliverables created under a Statement of Work that consist of configurations of, or extensions to, the Software are owned by Licensor and are licensed to Licensee as part of the Software." Rilesk pays $186,000 (SOW § 7.1) for implementation, which includes extensive configuration (plant structures, linen categories, customer accounts, routes, par levels, user roles, dashboards). All of that configuration IP belongs to Vamux.

**Why it matters:** If the relationship ends, Rilesk loses ownership of the configurations it paid to have built. While § 14.3 provides 90 days of transition access, Rilesk cannot take the configurations with it to a new vendor. The configuration knowledge (encoded in the system) is a significant sunk cost.

**Recommended fix:** Negotiate a provision in § 9.2 that grants Rilesk a perpetual, irrevocable, royalty-free license to use the configurations (as documented in the Configuration Specifications) for the purpose of migrating to a replacement system, or alternatively that Rilesk co-owns the configurations to the extent they encode Rilesk's proprietary business data and processes.

---

### 12. Service Level Schedule Contacts Not Updated for Added Plants

**Where:** Service Level Schedule, Attachment 2, Part 4; Amendment No. 1 § 1.1.

**Issue:** Attachment 2, Part 4 lists authorized support contacts for the original four facilities. Three of those entries are "to be designated." The Amendment added three more facilities (Harrisburg, Trenton, Richmond) on October 6, 2026, but the Service Level Schedule has not been amended to add contacts for those plants. Service Level Schedule § 5.4 requires "at least one" authorized support contact at each Facility.

**Why it matters:** Without designated contacts at the Added Plants, there is a gap in compliance with the SLS. In a Severity 1 incident at a new plant, Vamux could argue that no authorized contact was available to report the issue, potentially affecting Response Time measurement.

**Recommended fix:** Issue a written notice under Service Level Schedule § 13.2 (which permits contact updates by exchange of written notices) designating the support contacts for the three Added Plants. Confirm that the "to be designated" contacts for the original plants have been filled.

---

### 13. Detergent Supply Agreement May Not Cover Added Plants

**Where:** Detergent Supply Agreement, Effective Date (January 12, 2026) and § 3.4; Amendment No. 1 § 1.1 (Added Plants effective October 6, 2026).

**Issue:** The Detergent Supply Agreement with Ostrand Chemical Supply Co. became effective January 12, 2026. The three Added Plants were not added to the Vamux arrangement until October 6, 2026. Schedule B to the Detergent Supply Agreement (which I have not seen in full, but which lists Delivery Locations) was likely populated as of January 2026 and would not include the Added Plants.

**Why it matters:** If the Added Plants are not in Schedule B, Ostrand has no contractual obligation to deliver chemicals to them. Rilesk would need to add them under § 3.4 (written notice, 30-day lead time, site review). Until that is done, the Added Plants may be operating without a contractual chemical supply, or Rilesk may be purchasing from Ostrand on informal terms.

**Recommended fix:** Confirm whether the Added Plants are in Schedule B. If not, issue written notice under § 3.4 to add them and complete the site review process.

---

### 14. Liability Cap Is Low Relative to Business Risk

**Where:** License Agreement § 11.1.

**Issue:** The cap is "the fees paid by Licensee under this Agreement in the 12 months preceding the claim." At 7 facilities × $4,850/month, that is approximately $407,400. The consequential damages waiver (§ 11.2) further limits recovery.

**Why it matters:** The Software is mission-critical for daily processing of healthcare linens. A prolonged outage or data loss could cause Rilesk to miss hospital delivery windows, breach customer SLAs, face regulatory action (for healthcare linen disinfection failures), or lose customers. The actual damages from such events could easily exceed $407,400, but Rilesk's recovery would be capped at that amount (and consequential damages like lost profits are excluded entirely).

**Recommended fix:** Negotiate to increase the cap to at least 24 months of fees, or add a super-cap (e.g., 2× the general cap) for data loss or security incidents. At minimum, carve out data restoration costs from the consequential damages waiver.

---

## III. MODERATE ISSUES

### 15. Broadened "Facility" Definition in Amendment No. 1

**Where:** License Agreement § 1.9 (original); Amendment No. 1 § 2.1 (restated).

**Issue:** The original definition limited "Facility" to "each industrial laundry plant listed in Exhibit A." The Amendment restates it as "any premises at which Licensee or **any Affiliate** processes, stores or dispatches linens, **including** each industrial laundry plant listed in Exhibit A."

**Why it matters:** The word "including" signals a non-exclusive list. Any warehouse, staging area, or dispatch center used by Rilesk or an Affiliate could be a "Facility." This could expand the scope of the license (and the exclusivity covenant in § 4.5) to premises that the parties did not specifically contemplate. It could also create ambiguity about whether subscription fees are owed for such additional premises (though § 6.1 ties fees to provisioning, so the practical fee impact is limited).

**Recommended fix:** Clarify that "Facility" for purposes of fees and the license grant means only the plants listed in Exhibit A, while the broader definition applies only to the exclusivity and compliance verification provisions if that is the intent. Alternatively, revert to the original narrower definition.

---

### 16. SOW No. 1 Milestones for Added Plants Are "Indicative Only"

**Where:** Amendment No. 1, Schedule 2; SOW No. 1 § 3.1(e).

**Issue:** SOW No. 1 expressly excludes "implementation of the Software at any plant other than the Implementation Facilities" (the original four). Amendment No. 1, Schedule 2 provides "indicative" milestones for the Added Plants but states that "the definitive schedule, deliverables and acceptance criteria for each Added Plant will be set out in the applicable Statement of Work." No such SOW has been executed.

**Why it matters:** The three Added Plants have no binding implementation schedule, deliverables, or acceptance criteria. Vamux's provisioning obligation under Amendment § 3.1 (10 business days) is limited to configuration; all other implementation services require a SOW. If Vamux delays or declines to execute a SOW for the Added Plants, Rilesk has no contractual lever to compel implementation.

**Recommended fix:** Execute a SOW No. 2 for the Added Plants with binding milestones, deliverables, acceptance criteria, and a fixed fee. Include a provision that Vamux shall execute the SOW within a stated period (e.g., 30 days) after Rilesk delivers the configuration information under Amendment Schedule 1.

---

### 17. Force Majeure Does Not Excuse Disaster Recovery Obligations

**Where:** License Agreement § 17.5; Service Level Schedule § 3.3(e), § 10.

**Issue:** License Agreement § 17.5 provides that a Force Majeure Event "does not excuse Licensor's obligations under its business continuity and disaster recovery plan." Service Level Schedule § 3.3(e) excludes from Downtime only unavailability caused by Force Majeure "except to the extent the unavailability would have been avoided or reduced had Licensor complied with its business continuity and disaster recovery plan."

**Why it matters:** This is actually favorable to Rilesk (Vamux cannot hide behind force majeure for a data center outage if its DR plan should have prevented it). However, it creates a high bar: Rilesk must show that Vamux's DR plan, if properly followed, would have avoided or reduced the outage. The DR plan's recovery time objective is 8 hours (SLS § 10.1), so any outage beyond 8 hours during a force majeure event is likely Vamux's responsibility.

**Recommended fix:** No change needed; this is favorable. Ensure that Vamux's annual DR test summary (SLS § 10.3) is reviewed to confirm the 8-hour RTO is actually achievable.

---

### 18. Parent Guaranty – Subordination of Intercompany Debt

**Where:** Parent Guaranty § 7.1.

**Issue:** Any indebtedness of Rilesk (the Licensee) to Rilesk Holdings (the Guarantor) is subordinated to the Guaranteed Obligations. If Rilesk owes its parent money (e.g., intercompany loans), it cannot collect while Vamux's fees are unpaid.

**Why it matters:** This is a standard provision in parent guaranties and limits Rilesk Holdings' ability to extract value from Rilesk while Vamux's obligations are outstanding. It could affect internal treasury operations if Rilesk Holdings relies on upstream payments from Rilesk.

**Recommended fix:** Acceptable as drafted, but ensure the finance team is aware of the constraint. The carve-out in § 7.3 (ordinary course payments when no Guaranteed Obligation is due and unpaid) provides some flexibility.

---

### 19. Vamux May Assign to a Successor Without Rilesk's Consent

**Where:** License Agreement § 15.1.

**Issue:** "Licensor may assign this Agreement without Licensee's consent to a successor to all or substantially all of the business or assets of Licensor to which this Agreement relates, provided that the successor assumes in writing all of Licensor's obligations."

**Why it matters:** If Vamux is acquired or sells its laundry software business, the agreement transfers to the buyer automatically. Rilesk has no approval right. The successor could be a less experienced provider, a direct competitor of Rilesk's customers, or an entity with weaker financials.

**Recommended fix:** Add a requirement that the successor (a) has net worth or credit support no less than Vamux's at the time of assignment, and (b) Rilesk may terminate within 90 days after notice of assignment if the successor's SOC 2 report or security posture is materially inferior, with a pro-rata refund of prepaid fees.

---

### 20. NDA Purpose May Be Too Narrow Post-Signing

**Where:** Mutual NDA § 1.4 ("Purpose").

**Issue:** The NDA's Purpose is defined as "the Parties' evaluation, discussion and negotiation of a possible license of VamuxRoute." Once the License Agreement is signed, the NDA's Purpose has been fulfilled. Information exchanged during the negotiation (e.g., Rilesk's production data used in the proof-of-concept, Vamux's architecture details) may fall outside the NDA's scope going forward, unless captured by License Agreement § 8.

**Why it matters:** License Agreement § 8.1 defines Confidential Information broadly (any non-public information disclosed "by or on behalf of one Party to the other"), so most negotiation-phase information should be covered. However, if any information was shared before the NDA Effective Date (January 20, 2025) or outside the "Purpose," there could be a gap. The proof-of-concept data (Term Sheet § 3.3) was likely shared during the evaluation phase and should be covered.

**Recommended fix:** Low risk. Confirm that all information shared during the proof-of-concept and security review (Term Sheet § 19.1(a)) was shared after the NDA Effective Date and within the Purpose. If any was shared earlier, document that it is covered by License Agreement § 8.

---

## IV. SUMMARY TABLE

| # | Issue | Document(s) | Severity |
|---|---|---|---|
| 1 | Change of Control consent not obtained; fee acceleration risk | License Agmt § 15.2; Amend. No. 1 Recital C, § 5 | **Critical** |
| 2 | Renewal term 5 years vs. 1 year in Term Sheet | Term Sheet § 15.2; License Agmt § 12.2 | **Critical** |
| 3 | Narrow, asymmetric non-renewal window | License Agmt § 12.2 | **Critical** |
| 4 | Exclusivity expanded to Affiliates, worldwide | Term Sheet § 6.2; License Agmt §§ 1.20, 4.5 | **Critical** |
| 5 | Integration Claims indemnity broad and uncapped | Side Letter §§ 1.6, 3.1–3.3; License Agmt §§ 10.2, 11.3(a) | **Critical** |
| 6 | Order of precedence omits Side Letter and Guaranty | License Agmt § 17.3 | **Critical** |
| 7 | Parent Guaranty: no cap, auto-covers amendments, NY law | Parent Guaranty §§ 2.1, 4.1(a), 9.1 | **Critical** |
| 8 | Dosing Integration not a Core Function (Sev 2, not Sev 1) | SLS § 2.4; Side Letter § 6.2 | Significant |
| 9 | Deemed acceptance on inaction; production use = acceptance | SOW § 5.2(d)–(e); Side Letter § 5.2 | Significant |
| 10 | Customer portal terms unilaterally controlled by Vamux | License Agmt § 2.3 | Significant |
| 11 | Configuration IP owned by Vamux | License Agmt § 9.2; SOW § 4.2 | Significant |
| 12 | SLS contacts not updated for Added Plants | SLS Att. 2 Pt. 4; Amend. No. 1 § 1.1 | Significant |
| 13 | Detergent Supply Agreement may not cover Added Plants | Detergent Agmt eff. date, § 3.4; Amend. No. 1 § 1.1 | Significant |
| 14 | Liability cap (~$407K) low for mission-critical system | License Agmt § 11.1 | Significant |
| 15 | "Facility" definition broadened to any Affiliate premises | Amend. No. 1 § 2.1 | Moderate |
| 16 | No binding SOW for Added Plants | Amend. No. 1 Sch. 2; SOW No. 1 § 3.1(e) | Moderate |
| 17 | Force majeure / DR interplay (favorable to Rilesk) | License Agmt § 17.5; SLS §§ 3.3(e), 10 | Moderate |
| 18 | Intercompany debt subordination | Parent Guaranty § 7.1 | Moderate |
| 19 | Vamux assignment right without Rilesk consent | License Agmt § 15.1 | Moderate |
| 20 | NDA Purpose may be exhausted post-signing | Mutual NDA § 1.4 | Low |

---

## V. IMMEDIATE ACTION ITEMS

1. **Before the Pellacor closing:** Obtain Vamux's written consent to the Change of Control (Issue 1). This is time-sensitive and should be the top priority.
2. **Calendar the non-renewal window:** Set internal reminders for 150 days before each term expiration to ensure the 120–90 day window is not missed (Issue 3).
3. **Execute SOW No. 2** for the three Added Plants with binding milestones (Issue 16).
4. **Update SLS contacts** for the Added Plants via written notice (Issue 12).
5. **Confirm Ostrand delivery locations** include the Added Plants (Issue 13).
6. **Begin renegotiation** of the critical issues (2, 4, 5, 6, 7) ahead of the first renewal date, using the Term Sheet discrepancies as leverage to show the executed terms deviated from the agreed commercial framework.