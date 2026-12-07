# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Fapun Cold Chain, Inc. / Lamir Systems, LLC — Review of Software License Arrangement: Identified Issues and Recommended Actions

---

## 1. Change of Control: Merger Consent Not Yet Granted

**Where:** Software License Agreement § 16.2; Amendment No. 1, Recital C, § 2.1, and § 6.

**Issue.** Section 16.2 of the SLA provides that no Change of Control of Licensee may occur without Lamir's prior written consent, which Lamir may grant or withhold in its sole discretion. An unconsented CoC is a material breach that is *not capable of cure*, entitling Lamir to (a) terminate the Agreement and all SOWs with immediate effect and (b) accelerate all Fees for the remainder of the Term, including any Committed Period.

Fapun entered into a Merger Agreement with Norvessa Cold Logistics Group on September 8, 2026 (Amendment No. 1, Recital C). Fapun gave the required notice under § 16.2 in Amendment § 2.1. However, Amendment § 6 expressly states that nothing in the Amendment constitutes a consent or waiver under the Agreement, and that Lamir's execution of the Amendment and continued performance do not limit any right or remedy under § 16.2.

The Merger has not yet closed as of the September 24, 2026 steering committee meeting. If it closes without Lamir's written consent, Lamir holds an immediate termination right plus a fee acceleration claim spanning the remainder of the Initial Term (through February 28, 2028) and, if the auto-renewal in § 12.2 has triggered, the 60-month Committed Period.

**Why it matters.** This is the single most acute risk in the file. Acceleration of all remaining fees (subscription + hardware installments) could exceed $5 million, and immediate termination would leave Fapun without temperature monitoring at 14 facilities handling pharmaceutical and biologic product, creating regulatory exposure under GDP and 21 C.F.R. Part 11.

**Recommended fix.** Before the Merger closes, obtain Lamir's written consent to the CoC under § 16.2. The negotiation leverage is mutual: Lamir has already agreed to the exclusive use commitment and the 10% discount in exchange for the consent (or at least in the same transaction). If Lamir conditions consent on additional terms, document them in a further amendment. If consent is withheld, Fapun should seek a standalone transition-services agreement to bridge monitoring continuity and negotiate a release from the Committed Period in exchange for a buyout payment.

---

## 2. Split Governing Law and Forum: Quality Agreement vs. SLA and Amendment

**Where:** Quality Agreement §§ 11.1–11.2 (New York law; Manhattan forum); SLA §§ 18.1–18.2 (Delaware law; New Castle County forum); Amendment § 9.1 (Delaware law; New Castle County forum); SLA § 2.3 (order of precedence).

**Issue.** The Quality Agreement selects New York law and exclusive jurisdiction in Manhattan for all disputes "arising out of or relating to" the Quality Agreement, expressly including "any dispute concerning a Temperature Excursion, a Monitoring Gap, the accuracy of temperature data or the delivery of Alerts, and any resulting product loss" (QA § 11.2). The SLA and the Amendment both select Delaware law and New Castle County.

Under the SLA's order of precedence (§ 2.3(b)), the Quality Agreement controls "with respect to quality matters." The boundary between "quality matters" (New York) and "non-quality matters" (Delaware) is not defined. A single platform failure that causes a temperature excursion, product loss, and a breach of the SLA's warranty (§ 13.2) or service level commitments would implicate both regimes.

**Why it matters.** Fapun could face parallel or sequential proceedings in two different forums under two different bodies of law. A product-loss claim from a shipper (indemnified under SLA § 14.1(b)) that is causally linked to a Monitoring Gap (governed by the QA) creates a risk that the New York court takes the lead on causation while the Delaware court decides the contractual remedy, or vice versa. This increases litigation cost, creates inconsistent-outcome risk, and complicates insurance claims (the TEO and Cyber policies are claims-made; a split forum could complicate notice and defense obligations).

**Recommended fix.** In the next amendment (or as a condition of the CoC consent), conform the Quality Agreement's governing law and forum to Delaware and New Castle County, or at minimum add a provision that a dispute involving both quality and non-quality elements is resolved in a single forum. If Lamir resists, negotiate a carve-out: the QA forum applies only to disputes that are *solely* about quality (e.g., calibration methodology, validation protocol content), while any claim for damages, product loss, or service-level failure is consolidated in the SLA forum.

---

## 3. Exclusive Use Commitment Is Far Broader Than the Licensed Scope

**Where:** Amendment No. 1, §§ 1.1 (definitions of "Facility" and "Exclusive Functions"), 3.1–3.2, 3.4, 3.6; SLA § 3.1 (licensed scope limited to Covered Facilities in the SOW).

**Issue.** The "Exclusive Functions" are defined as "temperature monitoring, warehouse management, transportation management and route optimization functions" (Amendment § 3.1). The "Facility" definition covers "any warehouse, cold storage facility, cross-dock, distribution center, transportation depot, yard or other site, whether or not temperature controlled" (Amendment § 1.1). The commitment applies to all facilities "owned, operated or managed by Licensee or any of its Affiliates anywhere in the world" (Amendment § 3.1).

The actual licensed scope under SOW No. 1 is temperature monitoring at 14 specific U.S. facilities (SOW § 2.1). Lamir's platform is a temperature-monitoring product; there is no indication in the file that it provides WMS, TMS, or route-optimization functionality. Section 3.4 requires Fapun to submit a change request if it needs an Exclusive Function at a non-Covered Facility or outside the licensed scope, but the *prohibition* in § 3.2 applies regardless of whether Lamir actually offers the function.

**Why it matters.** Fapun (and post-merger, the Norvessa group) is contractually barred from using *any* third-party WMS, TMS, or route-optimization tool at *any* facility worldwide for the entire Term. If Lamir does not offer those functions, Fapun is locked out of the market for them. The remedy for breach (§ 3.6) includes a clawback of *all* prior Subscription Discounts, not just forfeiture of future discounts.

**Recommended fix.** Narrow the Exclusive Functions to "temperature monitoring and related alerting functions performed by the Platform." Delete "warehouse management, transportation management and route optimization" unless Lamir actually delivers those modules and Fapun has evaluated them. Limit the geographic and entity scope to "Covered Facilities under a Statement of Work" rather than all facilities of all Affiliates worldwide. If Lamir insists on breadth, cap the clawback in § 3.6 at the discount for the Subscription Year in which the breach occurs, not all prior years.

---

## 4. Auto-Renewal for 60-Month Committed Period; Non-Renewal Deadline

**Where:** SLA § 12.1 (Initial Term: 36 months from March 1, 2025, i.e., through February 28, 2028); SLA § 12.2 (auto-renewal for a period equal to the Committed Period); SOW No. 1 § 4.3 (Committed Period: 60 months from Go-Live).

**Issue.** The Initial Term expires on or about February 28, 2028. Under § 12.2, the Agreement and each SOW then in effect renew automatically for a further 60 months (the Committed Period). To prevent renewal, Fapun must give written notice of non-renewal at least 90 days before the expiry of the Initial Term — i.e., by approximately **November 30, 2027**.

The Committed Period also drives hardware amortization (SOW § 5.2: $35,000/month × 60 months = $2,100,000). If Fapun exits at the end of the Initial Term (36 months), it has paid only 36 of 60 hardware installments ($1,260,000 of $2,100,000), leaving $840,000 unamortized. The Agreement does not address whether Fapun must pay the remaining hardware installments on early exit.

**Why it matters.** Post-merger, Norvessa may want to consolidate its cold chain monitoring on a single platform (possibly Lamir, possibly not). The 60-month auto-renewal, combined with the CoC consent issue, creates a strategic trap: Fapun either (a) gets consent and is locked in for another 5+ years, or (b) doesn't get consent and faces termination plus acceleration. The non-renewal deadline is a hard date that, if missed, commits Fapun to another 60 months.

**Recommended fix.** Calendar the November 30, 2027 non-renewal deadline immediately and assign ownership. In the CoC consent negotiation, seek either (a) a mutual right to terminate the auto-renewal on reasonable notice (e.g., 180 days) following the Merger, or (b) a provision that the Committed Period does not extend beyond the first Renewal Term unless Fapun affirmatively re-commits. Clarify the treatment of unamortized Hardware Charges on exit: Fapun should not be required to pay installments for hardware it no longer uses, but it should be able to retain the hardware (title passes on full payment per SOW § 3.4, so Fapun should confirm it can keep the hardware if it pays the balance or negotiates a buyout).

---

## 5. Data Integrity Obligations Do Not Survive Termination

**Where:** SLA § 12.10 (Survival clause lists § 9.9 but not § 9.2 or § 9.3); SLA § 9.2 (Data Integrity / ALCOA+); SLA § 9.3 (Retention during Term); Quality Agreement § 6.1–6.5 (ALCOA+, audit trails, time sync, e-signatures, access control); QA § 12.2 (survival limited to §§ 3.4, 6.6, 8.3, 10.5, 11).

**Issue.** The SLA's survival clause (§ 12.10) preserves § 9.9 (Return of Data) but does *not* preserve § 9.2 (Data Integrity) or § 9.3 (Retention). The Quality Agreement's survival clause (§ 12.2) preserves § 6.6 (Retention of archive copy for 12 months post-term) but does *not* preserve §§ 6.1–6.5 (ALCOA+ principles, audit trail integrity, time synchronization, electronic signature compliance, access control).

After termination, if a regulatory inspector or customer auditor questions the integrity of historical temperature data that was in the Platform during the Term, Fapun has no surviving contractual basis to require Lamir to demonstrate that audit trails were not altered, that time stamps were accurate, or that access controls were maintained. Lamir's only surviving obligation is to make the data available for export (SLA § 9.9) and to retain an archive copy for 12 months (QA § 6.6).

**Why it matters.** Fapun handles pharmaceutical and biologic product. FDA and state board of pharmacy inspections can reach back years. A data integrity question about historical records could trigger a Form 483 observation or a customer audit failure, with product-recall and revenue consequences. The contractual gap leaves Fapun without a clear remedy against Lamir for post-termination data integrity issues.

**Recommended fix.** Amend SLA § 12.10 to add §§ 9.2 and 9.3 to the survival list. Amend QA § 12.2 to add §§ 6.1–6.5 (or at minimum 6.2 and 6.3) to the survival list, with a survival period matching the applicable regulatory record-retention requirement (e.g., 6 years for FDA records). Alternatively, add a standalone provision: "Lamir warrants that the Licensee Data exported under Section 9.9 is complete and unaltered from its state in the Platform as of the export date, and this warranty survives for [X] years."

---

## 6. Liability Cap May Be Inadequate for Product-Loss Scenarios

**Where:** SLA § 15.2 (cap: total Fees paid/payable in 24 months before the event); § 15.3 (carve-outs); § 15.4 (data liability: 3× the § 15.2 cap); § 14.1 (indemnification carved out from cap by § 15.3(a)).

**Issue.** The general cap is approximately $3.36 million (24 months of subscription fees at $1,260,000/year + hardware installments at $35,000/month = $2,520,000 + $840,000). The data liability cap (§ 15.4) is 3× that, or ~$10 million. The indemnification obligations (§ 14) are uncapped (§ 15.3(a)).

For a cold chain operator, a single platform failure causing undetected temperature excursions across multiple facilities could result in product loss (spoilage of pharmaceuticals, biologics, or perishable food) well in excess of $3.36 million. However, product loss is a *consequential* damage, which is excluded by § 15.1. Fapun's recovery for product loss would need to be framed as either (a) a direct damage under the warranty (§ 13.2) or (b) a third-party claim indemnified under § 14.1(b) (bodily injury, death, or damage to tangible property caused by defective Hardware or Lamir's negligence).

If the product loss is caused by a *software* failure (e.g., an Alert not generated), it is harder to fit within § 14.1(b) (which covers "defective Hardware" and "negligence or willful misconduct of Lamir or its personnel"). The warranty remedy (§ 13.5) is limited to correction or termination + refund of prepaid fees. Service credits (§ 15.5) are a price adjustment, not damages.

**Why it matters.** Fapun's primary commercial risk — undetected temperature excursion leading to product loss and shipper claims — may fall in a gap between the consequential damages exclusion, the general cap, and the indemnification triggers. The shipper's claim against Fapun would be a third-party claim, but Fapun's recourse against Lamir depends on whether the claim "arises from" one of the § 14.1 triggers.

**Recommended fix.** Seek to add product loss caused by a Platform failure (undetected Temperature Excursion due to Alert non-delivery or data inaccuracy) as an express indemnity trigger under § 14.1, or as a direct (non-consequential) damage recoverable within the § 15.4 data liability cap. At minimum, clarify in the next amendment that "damage to tangible property" in § 14.1(b) includes product stored at a Covered Facility that is rendered unusable due to a Temperature Excursion caused by a Platform or Hardware failure.

---

## 7. Order of Precedence Places SOW Below the Master Agreement

**Where:** SLA § 2.3 (precedence: Amendment > QA (quality) > SLA > SOW > SLS); SLS § 12.2 (SOW may set "additional or more stringent" service levels).

**Issue.** The SOW is fifth in the precedence order, below the SLA itself. This means that if a SOW provision conflicts with a general SLA provision, the SLA prevails. For example, if a future SOW specified a higher availability commitment or a longer transition period, the SLA's general terms would override it unless the SOW expressly identified the SLA section being varied (SLA § 2.3, last sentence).

SLS § 12.2 attempts to address this for service levels by allowing a SOW to set "additional or more stringent" levels that "apply in addition to" the SLS. But "in addition to" is not the same as "in lieu of" — if the SOW's more stringent level conflicts with the SLS (e.g., a shorter resolution time), the precedence rule would give the SLS (fifth) no advantage over the SOW (fourth), but the SLA (third) would still control over both.

**Why it matters.** In practice, this is unlikely to cause a dispute for the current SOW No. 1, which is broadly consistent with the SLA and SLS. But it creates a structural risk for future SOWs: if Fapun negotiates favorable scope-specific terms in a new SOW (e.g., extended transition, higher service levels, specific validation requirements), those terms could be overridden by the general SLA if they are in conflict rather than merely additive.

**Recommended fix.** In the next amendment, modify SLA § 2.3 to elevate the SOW above the SLA for matters within the SOW's scope (licensed scope, hardware, professional services, fees, Go-Live criteria), while retaining the SLA's control over general terms (confidentiality, IP, liability, termination). Alternatively, add a sentence to each future SOW: "To the extent this Statement of Work is more specific than the Agreement, this Statement of Work controls for the Covered Facilities identified herein."

---

## 8. Release 5.0 Not Yet Classified Under Change Control

**Where:** Steering Committee Meeting Notes (Q3 2026), item 8.4; Quality Agreement § 9.2 (change classification and approval); SLA § 7.2 (notice of major releases).

**Issue.** Release 5.0 (indicative Q2 2027) includes a "new web user interface and updated user role model." Lamir has not yet classified it under its change control procedure. If classified as "critical," it requires 90 days' advance notice and Fapun's written approval before deployment (QA § 9.2(c)). If "major," 30 days' notice (QA § 9.2(b)). If "minor," it can be deployed with notice in release notes only (QA § 9.2(a)).

A new user role model could affect access controls (QA § 6.5), electronic signature workflows (QA § 6.4), and the validated state. If Lamir classifies it as "major" or "minor" when it should be "critical," Fapun could be deployed a change that requires revalidation without the 90-day notice and approval right.

**Why it matters.** Fapun's first periodic review of the Validated State is planned for Q2 2027 (Meeting Notes item 7.7). If Release 5.0 deploys in Q2 2027 and is misclassified, it could undermine the periodic review and create a validation gap.

**Recommended fix.** Require Lamir to deliver the change control classification for Release 5.0 by a date certain (e.g., 120 days before the planned deployment) so Fapun can assess the validation impact. Add this as a condition in the Q4 2026 steering committee action items (currently Q3-09 says "as soon as available; status at Q4 2026 meeting," which is too open-ended). Fapun should also reserve the right to require reclassification if the scope of Release 5.0 expands during design.

---

## 9. Transition Assistance Unavailable If Lamir Terminates for Non-Payment

**Where:** SLA § 12.9 (Transition Assistance); § 12.4 (Termination for Material Breach, including non-payment with 15-day cure).

**Issue.** Section 12.9 provides up to 6 months of Transition Assistance on expiry or termination "for any reason, other than termination by Lamir under Section 12.4 for Licensee's non-payment." If Lamir terminates for non-payment, Fapun loses the transition period and must immediately find alternative monitoring.

**Why it matters.** For a cold chain operator, an abrupt loss of monitoring (even if caused by a payment dispute) creates immediate GDP compliance risk. The 15-day cure period for non-payment (§ 12.4) is short, and if Fapun is in the middle of a merger transition with disrupted AP processes, a missed invoice could trigger termination without transition.

**Recommended fix.** Delete the non-payment carve-out from § 12.9, or replace it with a shorter transition (e.g., 30 days) that still allows Fapun to export data and stand up interim monitoring. At minimum, add a provision that Lamir shall not terminate for non-payment while a good-faith dispute is pending under § 8.3 (which already prohibits suspension for disputed amounts but does not expressly prohibit termination).

---

## 10. Data Export Window Is Only 60 Days Post-Termination

**Where:** SLA § 9.9 (Return of Data); QA § 6.6 (archive retention for 12 months if export not confirmed).

**Issue.** On termination, Fapun has 60 days to make a written request for data export. After that, Lamir "shall securely delete Licensee Data" (subject to QA retention). The QA adds a 12-month archive if Fapun has not *confirmed* completion of export, but this is a backstop, not a replacement for the 60-day request window.

**Why it matters.** In a contested termination (e.g., Lamir terminates for the CoC breach under § 16.2), Fapun may be focused on the legal dispute and miss the 60-day window. Once data is deleted, Fapun loses historical temperature records, audit trails, and calibration certificates that may be needed for regulatory defense, customer audits, or product traceability.

**Recommended fix.** Extend the export request window to 180 days. Add a provision that in the case of termination by Lamir (as opposed to expiry or Fapun-initiated termination), the window extends to the later of 60 days or the date on which the termination becomes final and non-appealable. Confirm in writing at each annual review that Fapun's data export procedures are tested and ready.

---

## 11. Insurance: Post-Merger Additional Insured Status and Renewal

**Where:** Certificate of Insurance § 13.1 (additional insured: Fapun and entities controlling/controlled by/common control); SLA § 17.2 (additional insured requirement); SLA § 1.1 ("Affiliate" definition); Amendment § 2.1 (Merger notice).

**Issue.** The current certificate (issued February 26, 2026; policy period March 1, 2026 – March 1, 2027) names Fapun and its current Affiliates as additional insureds. After the Merger closes, Norvessa will be Fapun's parent. The "Affiliate" definition in the SLA (§ 1.1) uses a control test that would capture Norvessa. However, the insurance endorsement (ISO CG 20 26) names specific entities; it does not automatically expand to include a new parent that did not exist as an Affiliate at the time the policy was bound.

The next policy renewal is March 1, 2027. If the Merger closes before then, Fapun should ensure the renewal certificate reflects the new corporate structure.

**Why it matters.** If a claim arises post-merger and Norvessa (as parent) is not an additional insured, Norvessa's subsidiaries that operate facilities (potentially becoming Covered Facilities under the exclusive use commitment) may not have the benefit of Lamir's CGL, auto, and umbrella policies. This could leave the Norvessa group exposed for liability that would otherwise be covered.

**Recommended fix.** As a condition of the CoC consent, require Lamir to confirm in writing that the additional insured endorsements will be updated at the March 1, 2027 renewal to include Norvessa and its Affiliates. Request an endorsement or rider effective on the Merger close date if the close occurs before March 2027. Track the renewal certificate delivery (required within 30 days of renewal per SLA § 17.3 and Certificate § 20.4).

---

## 12. Vague Pricing Formula for Additional Facilities

**Where:** SOW No. 1 § 11.2 ("per-facility subscription component derived from the Annual Subscription Fee"); Amendment § 4.6 (additional scope not subject to discount).

**Issue.** Section 11.2 provides that additional facilities will be priced with a "per-facility subscription component derived from the Annual Subscription Fee." The derivation method is not specified. It could be $1,260,000 ÷ 14 = $90,000/facility, or it could be a different formula (e.g., weighted by sensor count, zone complexity, or product type). Combined with Amendment § 4.6 (no discount on additional scope), any new facility is at full, undisclosed pricing.

Under the exclusive use commitment (Amendment § 3.1), if Fapun or its Affiliates (post-merger, the Norvessa group) operate additional facilities, Fapun is required to use Lamir for the Exclusive Functions there. Section 3.4 requires a change request, but the pricing for that change is governed by the ambiguous § 11.2.

**Why it matters.** Post-merger, the Norvessa group likely operates more than 14 facilities. If Fapun is contractually required to bring them onto the Lamir platform (under the exclusive use commitment) but the pricing is not fixed, Lamir has significant leverage to price new facilities at a premium.

**Recommended fix.** In the CoC consent negotiation or a side letter, fix the per-facility subscription component as a specific dollar amount or formula (e.g., not to exceed $90,000 per facility per year, adjusted annually under § 8.7). Extend the 10% Subscription Discount to additional facilities, or at minimum cap the per-facility fee at the SOW No. 1 implied rate.

---

## 13. Limited Remedy for Late Go-Live

**Where:** SOW No. 1 § 4.4 (delay credit: 1% of Implementation Fees per week, max 10%).

**Issue.** If Lamir misses a target Go-Live date by more than 30 days, Fapun's only remedy is a credit of 1% of the Implementation Fees allocable to the affected wave per week of delay, capped at 10%. There is no right to terminate for chronic delay, no liquidated damages for the business impact of unmonitored facilities, and no interest on the delayed period.

**Why it matters.** This issue is less acute now because all 14 facilities have achieved Go-Live (confirmed by the meeting notes: all Implementation Fee milestones invoiced and paid, item 12.1(c)). However, the same structure would apply to any future SOW for additional facilities (which the exclusive use commitment may require). A new facility that is not monitored is a GDP compliance gap.

**Recommended fix.** For any future SOW, negotiate (a) a higher delay credit (e.g., 2% per week, no cap), (b) a right to terminate the affected SOW if Go-Live is delayed by more than 60 days, and (c) an obligation on Lamir to provide interim monitoring (e.g., data loggers) at Fapun's cost during the delay to maintain GDP compliance.

---

## 14. Chronic Service Level Failure: 120-Day Notice Window

**Where:** Service Level Schedule § 9.2 (termination notice within 120 days after end of the calendar month in which the Chronic SLF occurs).

**Issue.** If a Chronic Service Level Failure occurs (e.g., availability below 99.9% in 3 consecutive months), Fapun must give termination notice within 120 days after the *end of the calendar month* in which the failure occurs. If the failure occurs in, say, March, the window closes approximately July 30. Missing this deadline forfeits the termination right under § 12.6.

**Why it matters.** The 120-day window is reasonable but requires active monitoring. Fapun's monthly service reports (SLS § 10.1) and steering committee reviews (SOW § 9.2) should surface the issue, but if the reports are not carefully tracked against the § 9.1 definition, the deadline could be missed.

**Recommended fix.** Implement an internal tracking procedure: each monthly service report should be reviewed against the Chronic SLF definition within 10 business days of receipt. If any limb of § 9.1 is met or approaching (e.g., 2 of 3 months below commitment), escalate to legal immediately to preserve the termination option. Add a standing agenda item to the quarterly steering committee: "Chronic SLF status — confirm no limb of SLS § 9.1 is met or approaching."

---

## 15. Quality Agreement Post-Term Survival Does Not Cover Change Control or Deviation Obligations

**Where:** QA § 12.2 (survival: §§ 3.4, 6.6, 8.3, 10.5, 11 only).

**Issue.** The QA's survival clause preserves regulatory inspection support (§ 3.4), data retention (§ 6.6), excursion data integrity statements (§ 8.3), complaints (§ 10.5), and governing law/forum (§ 11). It does *not* preserve change control (§ 9), deviation/CAPA obligations (§ 10.1–10.2), or the data integrity principles (§ 6.1–6.5).

If a deviation or CAPA is open at the time of termination, Lamir has no surviving contractual obligation to complete it. If a change is deployed in the final days of the Term and its impact is not fully understood until after termination, Fapun has no surviving right to require a retrospective impact assessment.

**Why it matters.** The meeting notes show open CAPAs (Q3-01 through Q3-03) with target dates in Q4 2026. If the relationship terminates before those CAPAs are closed and verified, Fapun loses the contractual lever to enforce completion.

**Recommended fix.** Add to QA § 12.2: "Sections 9 and 10.1–10.2 survive until all open Changes, Deviations and CAPAs identified as of the date of termination are closed and their effectiveness verified." This ensures that in-flight quality obligations are completed even if the contract ends.

---

## Summary of Priority Actions

| Priority | Issue | Deadline / Trigger |
|---|---|---|
| **Critical** | Obtain Lamir's written CoC consent before Merger close | Before Merger closing date |
| **High** | Calendar non-renewal notice deadline | **November 30, 2027** |
| **High** | Negotiate data integrity survival and product-loss indemnity | Next amendment (tie to CoC consent) |
| **High** | Narrow exclusive use commitment or cap clawback | Next amendment |
| **Medium** | Conform QA governing law/forum to SLA | Next amendment |
| **Medium** | Require Release 5.0 classification by a fixed date | Q4 2026 steering committee (December 10, 2026) |
| **Medium** | Confirm insurance additional insured update for Norvessa | Before March 1, 2027 renewal |
| **Medium** | Fix per-facility pricing formula for additional scope | Next amendment or side letter |
| **Low** | Implement Chronic SLF tracking procedure | Immediate (internal) |
| **Low** | Negotiate improved delay remedy for future SOWs | Before any new SOW is signed |