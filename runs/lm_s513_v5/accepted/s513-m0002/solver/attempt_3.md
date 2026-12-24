# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Draigair Thermal Services, LLC – Glorond Controls Software License: Issue Identification

---

## 1. Price Adjustment Rejection Is Late – Deemed Acceptance Risk

**Where:** Amendment No. 1, §2.3; Draigair Letter, §1.1 and §2.4.

**Issue:** Amendment No. 1 §2.3 provides that if Draigair does not deliver a Rejection Notice "within thirty (30) days after receipt of the Price Adjustment Notice," the adjustment is **deemed accepted**. The Price Adjustment Notice was received May 4, 2026 (Draigair Letter §2.4). The 30-day deadline expired **June 3, 2026**. Draigair's rejection letter is dated **June 20, 2026** — 17 days late.

**Why it matters:** On a plain reading, the 18% increase (to $1,463,200) is now effective. The Adjustment Effective Date would be March 1, 2027 (Amendment No. 1 §2.2(c); Schedule C). If Draigair continues to pay only $1,240,000, Glorond can argue non-payment of the difference and terminate under Agreement §12.3 — which would also deny Draigair transition assistance under Agreement §12.7 (see Issue 7).

**Recommended fix:** Immediately (a) confirm the exact delivery date and method of the Price Adjustment Notice to test whether "receipt" under §15.5 could be argued to be later than May 4; (b) if the deadline was missed, engage Glorond commercially to seek a written waiver or a new Price Adjustment Notice in the next Contract Year (Amendment No. 1 §2.5 permits a further notice in a later year); (c) continue paying $1,240,000 and formally dispute any invoice above that amount under Agreement §5.3 to preserve the good-faith-withholding protection; (d) do not treat the late letter as a valid Rejection Notice but as a dispute of the invoice, which is independently protected.

---

## 2. Severity 1 Defect Definition Conflict – Quality Agreement Narrows the Definition

**Where:** Agreement §1.1 ("Severity 1 Defect"); Quality Agreement §3.1; Agreement §15.4 (order of precedence).

**Issue:** The Agreement defines a Severity 1 Defect as loss of automated cooling control **at any single Licensed Site**. The Quality Agreement defines it as the Licensed Software being **simultaneously unavailable across all Licensed Sites**. Under Agreement §15.4, the Quality Agreement prevails "as to defect classification." Amendment No. 1 §5.4 confirms it does not amend the severity definitions.

**Why it matters:** A complete loss of cooling control at one data center carrying live IT load — the exact scenario the Agreement was drafted to address — is reclassified as a **Severity 2** Defect under the controlling definition. Consequences:

- Initial response drops from 4 hours to 1 Business Day (Agreement §7.3).
- Target workaround drops from 12 hours to 5 Business Days.
- No obligation for 24/7 dedicated engineering or 2-hour status updates (Agreement §7.3, second paragraph).
- No Service Credits (Agreement §7.4 applies only to Severity 1).
- The termination right in Agreement §12.5 (three Severity 1 Defects at a site in 90 days) is effectively untriggerable for single-site outages.

**Recommended fix:** Negotiate an amendment to the Quality Agreement to conform §3.1 to the Agreement's single-site definition, or add a proviso that a Defect causing total loss of automated cooling control at any single Licensed Site is classified as Severity 1 regardless of the multi-site language. In the interim, document all single-site outages as Severity 1 under the Agreement and raise the classification disagreement under Quality Agreement §3.5 to build a record.

---

## 3. SOW Site Indemnity Is Uncapped and Covers Damage Caused by the Licensed Software

**Where:** SOW §6.1; Agreement §10.4(b); Agreement §1.1 ("Control Outputs").

**Issue:** SOW §6.1 requires Draigair to indemnify Glorond for all Site Claims "arising out of or relating to the operation, performance or failure of the Cooling Infrastructure at that Licensed Site, **including the operation of the Cooling Infrastructure in response to Control Outputs**." Control Outputs are the commands the Licensed Software sends to the cooling equipment (Agreement §1.1). If the software sends a faulty setpoint or sequence that damages IT equipment or causes downtime, Draigair must indemnify Glorond.

Critically, Agreement §10.4(b) excludes "any indemnity set out in a Statement of Work" from both the consequential-damages waiver (§10.1) and the liability cap (§10.3). This indemnity is therefore **uncapped** and exposes Draigair to full third-party damages (including lost profits of site operators) for events caused by Glorond's own software.

**Why it matters:** A single bad Control Output during a peak-load event could cause multi-million-dollar IT equipment damage or tenant SLA claims. Draigair would owe Glorond the full amount, with no cap, while its own recovery from Glorond is limited by the 12-month-fee cap (≈$1.24M) and the consequential-damages waiver.

**Recommended fix:** Negotiate a carve-out from SOW §6.1 for Site Claims to the extent caused by a Defect in the Licensed Software or by Glorond's negligence. Alternatively, add language making the indemnity subject to the liability cap in Agreement §10.3. At minimum, ensure Draigair's downstream contracts with site operators allocate back to Draigair any amounts it must pay Glorond under this indemnity.

---

## 4. Amendment No. 1 Narrowed the DPA Breach Exclusion from the Liability Cap

**Where:** Agreement §10.4(c) (original); Amendment No. 1 §3.1 (replacement).

**Issue:** Originally, §10.4(c) excluded "Licensor's breach of the Data Processing Addendum" (the entire DPA) from the liability cap. Amendment No. 1 §3.1 replaced this with "Licensor's breach of **Section 6** of the Data Processing Addendum" — which covers only **Sub-processors**.

**Why it matters:** Breaches of the DPA's security obligations (§5), breach-notification duties (§5.5–5.9), data-subject assistance (§7), or return/deletion (§10) are now subject to the 12-month-fee cap. If Glorond suffers a data breach at a Licensed Site and fails to notify within 48 hours (DPA §5.5), Draigair's recovery is capped at ≈$1.24M regardless of actual harm (regulatory fines, customer notifications, credit monitoring, etc.).

**Recommended fix:** Negotiate to restore the broader exclusion, or at minimum add DPA §5 (Security and Personal Data Breaches) to the list of excluded provisions. If Glorond will not agree, ensure Draigair's downstream contracts with site operators do not flow down uncapped data-breach indemnities to Draigair that it cannot recover from Glorond.

---

## 5. Exclusive Use Restriction Covers All Draigair Facilities Worldwide

**Where:** Agreement §2.6; Agreement §1.1 ("Licensee Facilities").

**Issue:** "Licensee shall exclusively use the Licensed Software for cooling control at **all Licensee Facilities**." "Licensee Facilities" means "any data center facility owned, operated, managed or serviced by Licensee or any Affiliate, **anywhere in the world**." This is not limited to the four Licensed Sites.

**Why it matters:** Draigair cannot deploy any competing or alternative cooling-control software at any facility it services globally for the duration of the Term (3-year initial + automatic 5-year renewals). If Draigair wins a new data center project that requires a different control platform (or if Glorond's software is unsuitable for a particular architecture), Draigair is contractually barred from using it.

**Recommended fix:** Negotiate to limit §2.6 to the Licensed Sites only, or add an exception for facilities where the Licensed Software is technically unsuitable (as determined by Draigair in good faith) or where Draigair's customer contractually requires a specified alternative platform. Calendar the non-renewal window (see Issue 6) as a fallback exit.

---

## 6. Auto-Renewal Window Is Narrow and Approaching

**Where:** Agreement §12.2.

**Issue:** The Agreement auto-renews for successive **5-year** terms unless either party gives non-renewal notice during a **30-day window ending 180 days before** expiration. The Initial Term expires March 1, 2027. The non-renewal window is therefore **August 3, 2026 through September 2, 2026** (30 days ending 180 days before March 1, 2027).

**Why it matters:** If Draigair misses this window, it is locked in until at least March 1, 2032 — including the exclusive-use restriction (Issue 5) and the current fee level (or the increased fee if Issue 1 is not resolved). Given the active price dispute, Draigair may want the option to exit.

**Recommended fix:** Calendar the August 3, 2026 opening of the window immediately. Decide by early August whether to serve non-renewal notice. If Draigair wishes to remain but renegotiate, it can use the approaching window as leverage. Note that the window is identical for each subsequent Renewal Term.

---

## 7. Transition Assistance Denied If Glorond Terminates for Non-Payment

**Where:** Agreement §12.7; Agreement §12.3.

**Issue:** §12.7 provides transition assistance (up to 180 days of continued licensing and support) upon "expiration or any termination of this Agreement **other than termination by Licensor under Section 12.3 for Licensee's non-payment**."

**Why it matters:** If the deemed-acceptance issue (Issue 1) results in Glorond invoicing $1,463,200 and Draigair paying only $1,240,000, Glorond could argue the $223,200 difference is undisputed (because the adjustment was deemed accepted) and terminate for non-payment under §12.3. Draigair would then lose the 180-day transition period. For cooling infrastructure supporting live data centers, an abrupt loss of software and support is operationally catastrophic.

**Recommended fix:** This is primarily mitigated by resolving Issue 1. Additionally, consider negotiating a proviso to §12.7 that transition assistance is available even in a non-payment termination where the non-payment is the subject of a good-faith dispute under §5.3.

---

## 8. Service Credits Count Toward the Liability Cap

**Where:** Agreement §10.5.

**Issue:** "Service Credits paid or credited under Section 7.4 shall count toward, and shall not be excluded from, the cap in Section 10.3."

**Why it matters:** If Draigair accumulates Service Credits in a given month (e.g., $51,667, the monthly maximum), that amount reduces the available cap for all other claims arising in the preceding 12-month period. In a year with multiple support failures, Draigair could exhaust its cap through Service Credits alone, leaving no recovery for a subsequent serious incident (e.g., a data breach or a Severity 1 Defect causing property damage).

**Recommended fix:** Negotiate to exclude Service Credits from the cap (i.e., make them a separate remedy that does not erode the cap). Alternatively, increase the cap or add Service Credits to the list of exclusions in §10.4.

---

## 9. Technology E&O Policy Is Claims-Made and Written on a Surplus Lines Basis

**Where:** Certificate of Insurance §8.1, §8.6, §13.4; Agreement §14.1.

**Issue:** The $10M Technology E&O / Cyber policy is (a) **claims-made and reported** — coverage applies only to claims first made and reported during the policy period (or an extended reporting period); and (b) written by an insurer on a **surplus lines** basis, meaning it is not backed by the Delaware Insurance Guaranty Association.

**Why it matters:** The Agreement requires Glorond to maintain this coverage "during the Term and for two (2) years thereafter" (§14.1). If the Agreement terminates in, say, 2029, Glorond must maintain the claims-made policy through 2031. If it lapses or is non-renewed, claims reported after the lapse are uncovered even if the underlying event occurred during the policy period. The surplus lines status means there is no state guaranty fund backstop if the insurer becomes insolvent. The certificate's §8.10 states Glorond "intends" to maintain coverage or purchase an extended reporting period, but this is an undertaking to the producer, not a contractual obligation to Draigair.

**Recommended fix:** Add a requirement in the next amendment that Glorond (a) provide 60 days' prior notice of any non-renewal or material change to the Tech E&O policy, and (b) if the policy is not renewed, purchase and maintain an extended reporting period at its own cost for the full 2-year post-term period. Consider requiring the policy to be written by an admitted insurer or to include a guaranty fund equivalent.

---

## 10. ThermaGrid Orchestrator 6 Upgrade – Confirm Delivery

**Where:** Glorond Press Release (October 14, 2025), §§1.3, 7.3; Agreement §7.1(c); Draigair Letter §3.5.

**Issue:** ThermaGrid Orchestrator 6 has been generally available since October 14, 2025. Agreement §7.1(c) requires Glorond to provide "all Updates and Upgrades promptly after they are made generally available." Draigair is current on support. The Draigair letter (June 2026) notes that Draigair "has also waited for a number of Updates that Glorond indicated would be available earlier."

**Why it matters:** If Draigair has not received ThermaGrid Orchestrator 6 approximately 8 months after GA, Glorond may be in breach of §7.1(c). The new release includes significant capabilities (predictive thermal control, redesigned liquid-cooling engine, hybrid-cooling sequences) that are directly relevant to Draigair's Licensed Sites (particularly Ashburn with direct-to-chip liquid cooling). Note that two modules (fleet-analytics dashboard, water-usage reporting) are separately priced and excluded from the "Upgrades" definition (Agreement §1.1; Press Release §7.5).

**Recommended fix:** Send a formal request under Agreement §7.1(c) for immediate delivery of ThermaGrid Orchestrator 6, including Release Notes, validation protocol, and installation instructions (consistent with Press Release §7.3 and Quality Agreement §6.3, §8.2). Document the delay as a support performance issue to support Draigair's position in the price adjustment dispute (Draigair Letter §3.5).

---

## 11. Commissioning Support Period May Have Expired

**Where:** Side Letter §1.1 ("Commissioning Support Period"); SOW §2.1 (Target Go-Live Dates).

**Issue:** The Commissioning Support Period for each Licensed Site ends on the earlier of (a) delivery of the Commissioning Report or (b) **18 months after the Effective Date** (March 1, 2024 + 18 months = **September 1, 2025**). Columbus, OH had a Target Go-Live Date of January 31, 2025. If integrated systems testing at any site had not been completed by September 1, 2025, the support period lapsed unless extended under Side Letter §10.2.

**Why it matters:** If the period has expired and no extension was agreed, Draigair may no longer be entitled to Commissioning Support Services (witness testing, integrated systems testing support, operator training) at no charge beyond the Included Allowance. Any ongoing or future commissioning activities would be billable at the additional Engineer-Day rates (Side Letter §5.3: $1,950/day).

**Recommended fix:** Confirm with the project team whether Commissioning Reports were delivered for all four sites before September 1, 2025, and whether any extension was agreed in writing under Side Letter §10.2. If not, and if commissioning is still ongoing, negotiate a retroactive extension or a new SOW for remaining commissioning work.

---

## 12. Joint Developments and Modifications Are Owned by Glorond

**Where:** Agreement §13.1.

**Issue:** "Licensor retains all right, title and interest in and to... all modifications, enhancements and derivative works of any of them, **whether made by Licensor alone or jointly with Licensee**."

**Why it matters:** If Draigair's engineers collaborate with Glorond on site-specific logic, custom sequences, or configuration enhancements that modify the Licensed Software, Glorond owns the IP. Draigair gets no ownership or even a perpetual license to the result. The Site Deliverable protection in §13.3 covers only "site-specific configuration files, sequences of operation, reports and documentation" — not code modifications.

**Recommended fix:** In future SOWs or change orders that involve Draigair personnel contributing to software modifications, include an IP assignment or license-back to Draigair for the specific contributions. At minimum, ensure Draigair receives a perpetual, irrevocable license to any jointly developed work product for use at its facilities.

---

## 13. Emergency Changes Require Only Verbal or Email Approval

**Where:** Quality Agreement §7.4.

**Issue:** "Licensor may implement an Emergency Change with the **verbal or email approval** of Licensee's on-site representative or designated support contact." A retrospective Change Request is due within 2 Business Days after implementation.

**Why it matters:** An Emergency Change is defined to include workarounds for Severity 1 Defects or critical security vulnerabilities. Given that the software controls live cooling infrastructure, a change implemented on the basis of a phone call — without a documented risk assessment, test plan, or rollback procedure in advance — introduces operational risk. The SOW requires an "approved method of procedure" for changes to production Control Outputs (SOW §5.2(c)), but the Quality Agreement's Emergency Change provision may be read to override that for Severity 1 situations.

**Recommended fix:** Negotiate to require at minimum email approval (not verbal) for Emergency Changes, and to require that the retrospective Change Request include the pre-implementation risk assessment and rollback confirmation. Clarify the interplay between Quality Agreement §7.4 and SOW §5.2(c) to ensure the method-of-procedure requirement is not bypassed.

---

## 14. Additional Insured Status on Tech E&O Is Vicarious Liability Only

**Where:** Certificate of Insurance §8.9, §9.4; Annex A, endorsement 15.

**Issue:** Draigair is an additional insured on the Technology E&O policy "for **vicarious liability only**" (endorsement HSI-TPL 214). This means Draigair can make a direct claim under Glorond's Tech E&O policy only if Draigair is held liable *because of* Glorond's wrongful act (e.g., a site operator sues both Draigair and Glorond, and Draigair is found vicariously liable for Glorond's negligence). Draigair cannot make a direct claim for its own losses caused by Glorond's technology error.

**Why it matters:** In a scenario where Glorond's software defect causes IT equipment damage at a Licensed Site, the site operator will likely sue Draigair (as the cooling contractor). Draigair's recourse against Glorond is contractual (warranty, indemnity under Agreement §11), not a direct insurance claim. The Tech E&O policy protects Glorond, not Draigair, except in the narrow vicarious-liability scenario.

**Recommended fix:** This is a structural feature of E&O policies and difficult to change. Mitigate by (a) ensuring the SOW §6.1 indemnity issue (Issue 3) is resolved so Draigair is not indemnifying Glorond for Glorond's own software failures; and (b) confirming that Draigair's own technology E&O / professional liability insurance covers its defense costs in Site Claims, since the Glorond policy will not respond to Draigair's direct losses.

---

## Summary of Priority Actions

| Priority | Issue | Action | Deadline |
|----------|-------|--------|----------|
| **Urgent** | #1 – Late rejection / deemed acceptance | Assess arguments; engage Glorond; dispute any increased invoice under §5.3 | Immediately |
| **Urgent** | #6 – Auto-renewal window opens | Calendar and decide on non-renewal | August 3, 2026 |
| **High** | #2 – Severity 1 definition conflict | Raise with Glorond; document all single-site outages as Sev 1 | Next Quality Review |
| **High** | #3 – Uncapped SOW indemnity | Negotiate carve-out for software-caused damage | Next amendment cycle |
| **High** | #4 – Narrowed DPA exclusion | Negotiate restoration or add DPA §5 to exclusions | Next amendment cycle |
| **Medium** | #5 – Exclusive use scope | Negotiate limitation to Licensed Sites | Next amendment cycle |
| **Medium** | #10 – TGO 6 delivery | Formal request under §7.1(c) | Immediately |
| **Medium** | #11 – Commissioning period | Confirm status; negotiate extension if needed | Immediately |
| **Lower** | #7, #8, #9, #12, #13, #14 | Address in next comprehensive amendment | As opportunity arises |