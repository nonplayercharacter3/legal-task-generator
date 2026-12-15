# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Banusk Biologics Distribution, Inc. / Drourev Cold Chain Logistics, LLC – Review of Deal Documents

---

## SUMMARY

I have reviewed all six documents in the matter folder. I identify ten issues, three of which require your immediate attention. The most urgent is a likely time-bar on Banusk's active product loss claim (DR-2026-014), which appears to have been noticed six days outside the contractual deadline. A structural conflict between the MSA and the Quality Agreement on the definition of "Temperature Excursion" undermines the basis of all excursion-based claims. And Banusk carries an uncapped indemnity to Drourev for product-related claims that is excluded from the liability cap.

I do not need additional time at this stage, but I would welcome a call to discuss the DR-2026-014 claim strategy before we communicate further with Drourev.

---

## ISSUES REQUIRING IMMEDIATE ATTENTION

### 1. Active Claim DR-2026-014 Likely Time-Barred Under MSA § 9.3

**Where:** MSA § 9.3 (Claim Notice); Quality Agreement Annex C (Excursion Register, row DR-2026-014)

**Facts:** The Excursion Register in the A&R Quality Agreement (Annex C) records the following for DR-2026-014:

| Field | Entry |
|---|---|
| Event date | 1 August 2026 |
| Location | Hub, Zone R-1 cold room |
| Products affected | Inactivated vaccines, 6 lots, 18,240 doses |
| Excursion Report delivered | 4 August 2026 |
| Customer disposition | Destroyed per Customer instruction |
| Customer claim notice | 9 September 2026 |
| Status | Open – Customer claim disputed by Provider; Customer maintains claim |

MSA § 9.3 provides: *"Customer shall give Provider written notice of any claim for Product Loss arising from a Temperature Excursion within thirty (30) days after Provider delivers the related Excursion Report… Any claim for such Product Loss for which notice is not given within that period shall be deemed waived."*

MSA § 1.2(f) confirms that "days" means calendar days unless "Business Days" is specified. The Excursion Report was delivered on 4 August 2026. Thirty calendar days from 4 August is 3 September 2026. Banusk's claim notice was given on 9 September 2026 – **six days late**.

**Why it matters:** Drourev is already disputing the claim (per the register status). The most likely basis for the dispute is the § 9.3 waiver. If the waiver applies, Banusk has no contractual right to recover the replacement cost of 18,240 doses of inactivated vaccines, which were destroyed at Drourev's facility following a compressor failure in Zone R-1. The products were destroyed per Banusk's own disposition instruction (QA § 8.1), so they cannot be recovered in kind.

Additionally, Guaranty § 2.6 permits Drourev Holdings to assert any defense that Drourev could raise under the Contract Documents. The time-bar defense would therefore be available against the parent guarantor as well.

**Recommended fix / next steps:**

- **Immediate:** Determine whether there is any factual or legal basis to argue the notice was timely. Possible angles: (a) whether the "related Excursion Report" is the initial report (4 August) or the supplemental report (QA § 7.4 allows up to 20 Business Days for a supplemental report, which would push the deadline to approximately 29 August + 30 days = ~28 September, making the 9 September notice timely); (b) whether Drourev's dispute letter or conduct constitutes a waiver of the deadline or an estoppel; (c) whether the provision is unenforceable as a penalty or contrary to public policy given the products were already destroyed at Banusk's instruction.
- **If the supplemental report angle is viable:** QA § 7.4 states the supplemental report is due "within twenty (20) Business Days after delivery of the Excursion Report." If Drourev delivered a supplemental report for DR-2026-014 after 4 August, the 30-day clock in MSA § 9.3 may arguably run from the supplemental report rather than the initial report, since the supplemental report completes the "related Excursion Report." We need to confirm whether and when a supplemental report was delivered.
- **In any event:** Preserve all communications regarding this claim. Do not concede the time-bar in any correspondence.

---

### 2. Direct Conflict on "Temperature Excursion" Definition – MSA vs. Quality Agreement

**Where:** MSA § 1.1 (definition of "Temperature Excursion"); A&R Quality Agreement § 2.4 (definition of "Temperature Excursion"); MSA § 2.3(a) (order of precedence)

**The conflict:**

- **MSA § 1.1:** *"Temperature Excursion" means any deviation of Product temperature outside the Labeled Storage Range, for any duration.*
- **QA § 2.4:** *"Temperature Excursion" means any deviation of Product temperature outside the Labeled Storage Range lasting more than sixty (60) consecutive minutes, as recorded by Provider's data logger.*

These are irreconcilable. The MSA captures any deviation regardless of duration; the QA requires (i) a minimum duration of 60 consecutive minutes and (ii) that the deviation be "as recorded by Provider's data logger."

**How it resolves:** MSA § 2.3(a) provides that the Quality Agreement "shall control as to the definition of any temperature-control term." The QA's 60-minute, data-logger-dependent definition therefore prevails.

**Why it matters for Banusk:**

- **Narrower trigger.** Under the controlling QA definition, a 30-minute excursion outside the Labeled Storage Range is *not* a Temperature Excursion. It does not trigger the notification obligation (QA § 7.1), the quarantine obligation (QA § 7.2), the Excursion Report obligation (QA § 7.3), or the product loss remedy (MSA § 9.1). Yet a 30-minute excursion could still compromise product integrity, particularly for biologics.
- **Data-logger dependency.** The QA definition requires the deviation to be "as recorded by Provider's data logger." If the data logger has a gap, fails, or is miscalibrated, a real temperature deviation may not be "recorded" and thus may not constitute a Temperature Excursion. This places the detection risk on Banusk rather than Drourev.
- **Impact on the DR-2026-014 claim.** If Drourev argues that the Zone R-1 compressor failure produced deviations under 60 minutes (or that the data logger did not capture the full extent of the deviation), it could resist the claim on definitional grounds even if the notice timing issue were resolved.
- **Impact on KPI-8 and service credits.** SOW § 6.1 KPI-8 measures "temperature alarms acknowledged… within fifteen (15) minutes." A Temperature Alarm (QA § 2.2) is triggered at the alarm set points (2.5°C / 7.5°C per QA § 6.3), which are *inside* the Labeled Storage Range. So KPI-8 captures pre-excursion events. But if a product actually exceeds the Labeled Storage Range for, say, 45 minutes and the data logger records it, it is a Temperature Alarm but *not* a Temperature Excursion under the QA. The product may be compromised without triggering the excursion remedy.

**Recommended fix:**

- Amend QA § 2.4 to conform to the MSA definition ("for any duration") or, at minimum, reduce the threshold to a duration that aligns with the stability data for the Products in Annex A (e.g., 15 or 30 minutes). The 60-minute threshold appears arbitrary and is not supported by any product stability data in the folder.
- Delete or qualify the "as recorded by Provider's data logger" language. If the data logger fails, that is a Deviation (QA § 2.2) and should not shield Drourev from excursion liability.
- If Drourev resists, consider adding a provision that any deviation outside the Labeled Storage Range of less than 60 minutes still requires notification and investigation, even if it does not constitute a "Temperature Excursion" for purposes of the § 9.1 remedy.
- **Until amended:** Banusk should treat any deviation outside the Labeled Storage Range as a potential excursion and ensure its QA team is reviewing raw temperature data (not just Drourev's excursion reports) to identify sub-60-minute events that may affect product quality.

---

### 3. Banusk's Uncapped Indemnity to Drourev for Product-Related Claims

**Where:** MSA § 10.2 (Customer Indemnification); MSA § 11.3(c) (exclusion from liability cap)

**The provision:** MSA § 10.2 requires Banusk to *"defend, indemnify and hold harmless Provider… from and against all Losses arising out of or relating to the Products, including any recall, market withdrawal or field correction of any Product and any product liability claim relating to any Product, regardless of cause, except to the extent such Losses are caused by the gross negligence or wilful misconduct of Provider."*

MSA § 11.3(c) expressly excludes "Customer's obligations under Section 10.2" from both the liability cap (§ 11.1) and the consequential damages waiver (§ 11.2).

**Why it matters:**

- **Uncapped exposure.** Banusk's indemnity to Drourev has no monetary limit. A major vaccine recall or a product liability verdict could expose Banusk to tens or hundreds of millions of dollars, all of which it must pass through to Drourev as indemnified losses (e.g., Drourev's defense costs, its share of a settlement, lost business).
- **"Regardless of cause."** The indemnity applies even where the product defect is purely a manufacturing issue with zero connection to Drourev's handling. Drourev is indemnified for the mere fact that the product passed through its facility.
- **Asymmetry.** Drourev's indemnity to Banusk (MSA § 10.1) is limited to third-party claims arising from Drourev's breach, negligence, legal violations, or its personnel's employment claims. It does not cover product liability "regardless of cause." And Drourev's indemnity is subject to the § 11.1 cap (since § 11.3 does not carve out Provider's § 10.1 obligations).
- **Practical scenario.** If a batch of monoclonal antibody therapeutics has a manufacturing defect that causes patient harm, and the product was stored at Drourev's Hub, Banusk must indemnify Drourev for any claim Drourev faces (even if Drourev did nothing wrong), with no cap. Banusk's own product liability insurer would respond, but the indemnity to Drourev sits on top.

**Recommended fix:**

- Negotiate a cap on Banusk's § 10.2 indemnity, or at minimum exclude from the indemnity any losses to the extent caused by Drourev's negligence (not just gross negligence or wilful misconduct). The current "except to the extent caused by gross negligence or wilful misconduct" carve-out is too narrow – ordinary negligence in storage or handling that contributes to a product claim should reduce or eliminate Banusk's indemnity obligation.
- Alternatively, require Drourev to maintain product liability insurance (currently not required under MSA § 12.1) with Banusk named as additional insured, so that the insurance responds before Banusk's indemnity is triggered.
- Confirm with Banusk's own product liability carrier how the § 10.2 indemnity interacts with the policy (e.g., whether the carrier will defend Drourev as an additional insured or whether Banusk is advancing costs).

---

## OTHER ISSUES

### 4. Asymmetric Assignment Rights

**Where:** MSA § 15.2

**The provision:** *"Customer may not assign or transfer this Agreement or any Statement of Work, in whole or in part, whether by operation of law, change of control or otherwise, without Provider's prior written consent. Provider may assign this Agreement, in whole or in part, to any person upon written notice to Customer and without Customer's consent."*

**Why it matters:**

- If Banusk is acquired or merges, it cannot assign the MSA (or any SOW) to the surviving entity without Drourev's consent. Drourev could leverage this to extract better terms or block a transaction.
- Drourev can assign to *any person* on notice alone. There is no requirement that the assignee be creditworthy, capable, or agreeable to the Quality Agreement terms. Banusk could find its cold chain services being performed by an unknown entity with no contractual privity.
- The only mitigation is MSA § 15.3 (subcontracting requires Banusk's approval), but an assignment of the entire agreement is not a "subcontract" and is not subject to § 15.3.

**Recommended fix:**

- Amend § 15.2 to (a) permit Banusk to assign to an Affiliate or in connection with a merger, acquisition, or sale of substantially all assets without consent; and (b) require that any assignment by Drourev be to an entity that assumes all obligations in writing, maintains equivalent insurance, and is qualified under the Quality Agreement, with Banusk's consent (not to be unreasonably withheld) required.

---

### 5. Guaranty Governed by Different Law and Forum Than the MSA

**Where:** MSA §§ 16.1–16.2 (Delaware law; Delaware forum); Guaranty §§ 8.1–8.2 (New York law; New York forum)

**Why it matters:**

- If Banusk needs to enforce the guaranty (e.g., after Drourev fails to pay a product loss claim), it must do so in New York under New York law, while any parallel claim against Drourev under the MSA must be brought in Delaware under Delaware law.
- This creates the risk of inconsistent outcomes (e.g., a Delaware court finds Drourev liable but a New York court finds the guaranty unenforceable or interprets a key term differently).
- It increases Banusk's cost and complexity of enforcement.
- The Guaranty § 2.6 defense provision (Guarantor may raise any defense Provider could raise) means the New York court will need to apply Delaware contract principles to determine whether Provider has a valid defense, creating a choice-of-law complication within the New York proceeding.

**Recommended fix:**

- Amend Guaranty § 8.1 to provide for Delaware law (conforming to the MSA) and § 8.2 to provide for the Delaware forum. If Drourev Holdings resists (it is a Delaware corporation, so this should not be a significant ask), at minimum add a provision that the New York court shall apply Delaware law to any question regarding the interpretation or enforceability of the underlying Contract Documents.

---

### 6. Guaranty Effectively Limited by the MSA Liability Cap

**Where:** Guaranty § 3.6; MSA § 11.1

**The provision:** Guaranty § 3.6: *"The Guarantor's aggregate liability under this Guaranty… shall not exceed the aggregate liability of the Provider in respect of the Guaranteed Obligations under the Contract Documents, as limited by Section 11 of the Agreement, together with any amounts payable under Sections 2.7 and 2.8 of this Guaranty."*

**Why it matters:**

- MSA § 11.1 caps each party's aggregate liability at the total fees paid or payable in the 12 months before the event. For the Mid-Atlantic Hub, annual fees (storage + handling + transportation) are likely in the low-to-mid seven figures based on the Annex 2 rates and the volumes reported in the hypercare close-out (312 inbound pallets, 2,746 orders, 3,104 deliveries in one month).
- The guaranty therefore provides no credit enhancement above the MSA cap for capped claims (e.g., ordinary product loss, service failures, breach of contract). It only adds value for the uncapped items in MSA § 11.3 (fraud, gross negligence, wilful misconduct, confidentiality breach, and Banusk's § 10.2 indemnity – the last of which runs in Banusk's favor, not Drourev's).
- In a Drourev insolvency scenario, Banusk's recovery for product loss is limited to the 12-month fee cap whether it pursues Drourev or Drourev Holdings. The "parent guaranty" does not meaningfully increase Banusk's credit protection for the claims most likely to arise (product loss, service failure).

**Recommended fix:**

- If the purpose of the guaranty is to provide credit support, amend § 3.6 to remove the reference to "as limited by Section 11 of the Agreement" so that the guaranty covers the full uncapped amount of the Guaranteed Obligations. Alternatively, increase the MSA § 11.1 cap or add a super-cap for product loss claims (e.g., 2x or 3x the 12-month fees).
- At a minimum, confirm with Banusk's treasury/risk team that the current guaranty provides the level of comfort they expected when they agreed to the MSA.

---

### 7. Excused Performance Based on Forecast Variance

**Where:** SOW § 6.6(b); MSA § 5.2

**The provision:** SOW § 6.6(b) excuses a service level failure *"to the extent directly caused by… inbound or Order volumes exceeding one hundred twenty percent (120%) of the most recent forecast for the relevant month, where Provider has notified Customer of the excess and its expected impact within one (1) Business Day."*

MSA § 5.2 states forecasts are "non-binding" and "for planning purposes only and do not create any purchase or volume commitment."

**Why it matters:**

- Although the forecast is "non-binding" as a purchase commitment, it operates as a de facto performance benchmark. If Banusk's planners under-forecast by 20% (common in growing businesses or during outbreak responses), Drourev can excuse KPI misses and Banusk loses service credits.
- The "directly caused by" language provides some protection, but in a warehouse environment, volume overruns are almost always a contributing factor to accuracy and timeliness misses. Drourev will have significant latitude to argue causation.
- The 1-Business-Day notice requirement is easy for Drourev to satisfy (it receives the orders and can immediately compare to the forecast).

**Recommended fix:**

- Raise the threshold from 120% to 150% (or higher), or require that the forecast variance be both the *sole* cause and *materially* contribute to the failure.
- Add a requirement that Drourev use commercially reasonable efforts to mitigate the impact of volume overruns (e.g., by extending staffing or adjusting schedules) before excusing performance.
- Clarify that the forecast used is the one submitted under SOW § 3.10 (monthly, by the 5th Business Day), not any interim or verbal forecast.

---

### 8. Cyber Insurance Is Claims-Made with Only an Optional Extended Reporting Period

**Where:** COI § 5.2 (Line F – "Claims-Made"); COI § 6.7(e)

**The provision:** The cyber policy (Insurer F, Meridian Cyber Underwriters) is a claims-made form with a policy period of 1 April 2026 to 1 April 2027. COI § 6.7(e) states: *"An extended reporting period of not less than thirty-six (36) months may be purchased on cancellation or non-renewal."*

**Why it matters:**

- A claims-made policy only covers claims *made* during the policy period (or during an extended reporting period if purchased). If a data breach occurs in March 2027 but is not discovered or reported until June 2027 (after the policy expires on 1 April 2027), the claim is not covered unless Drourev purchases the ERP.
- The ERP is optional ("may be purchased"), not mandatory. There is no covenant in the MSA or the COI requiring Drourev to maintain the ERP.
- MSA § 12.1(g) requires cyber insurance but does not specify occurrence form or require an ERP. MSA § 12.4 states insurance does not limit Drourev's liability, so Banusk can still pursue Drourev directly – but if Drourev is insolvent, the absence of cyber insurance coverage means Banusk's recovery for a data breach (which could involve regulatory fines, notification costs, and customer claims) is limited to Drourev's assets.

**Recommended fix:**

- Require in the MSA (or a side letter) that the cyber policy be an occurrence form, or if claims-made, that Drourev is obligated to purchase the extended reporting period on any non-renewal or cancellation and to evidence the same to Banusk.
- Add to MSA § 12.2 a requirement that the cyber policy include a retroactive date of "full prior acts" (which the current policy does per COI § 6.7(c)) and that this be maintained on renewal.

---

### 9. Auto-Renewal with Narrow Opt-Out Window

**Where:** SOW § 4.1; SOW § 1.1 (definition of "Opt-Out Window")

**The provision:** The SOW renews automatically for successive 36-month terms unless either party gives notice of non-renewal during the Opt-Out Window, defined as *"the fifteen (15) day period ending one hundred twenty (120) days before the last day of the then-current term."*

For the Initial Term ending 31 March 2028, the Opt-Out Window is approximately **17–31 November 2027** (15 days ending 120 days before 31 March 2028).

**Why it matters:**

- If Banusk misses the 15-day window, it is locked in for another 36 months (to March 2031) with no termination right other than for cause.
- The window is narrow and falls in November, a busy period for year-end planning.
- There is no requirement that Drourev remind Banusk of the approaching window.

**Recommended fix:**

- Widen the Opt-Out Window to 30 days, or move it earlier (e.g., 180 days before term end).
- Add a provision requiring Drourev to send a written reminder to Banusk no later than 150 days before the end of the then-current term, flagging the Opt-Out Window dates.
- Internally: calendar the Opt-Out Window now (17–31 November 2027) with multiple reminders starting in September 2027.

---

### 10. Initial COI Delivered One Day After the Effective Date

**Where:** MSA § 12.3; COI § 1.2; Email Thread, Messages 1 and 3

**Facts:** MSA § 12.3 requires Provider to deliver certificates of insurance *"on or before the Effective Date"* (1 April 2025). The renewal COI (§ 1.2) states the prior certificate (CRP-DCCL-2025-0331) *"was delivered to the Certificate Holder on 2 April 2025."* The email thread confirms Marcus said on 1 April that the broker was "issuing" the COI "today" and attached it on 2 April.

**Why it matters:** This is a technical breach of § 12.3 on day one. It is unlikely to be material (coverage was in effect from 1 April; only the certificate was one day late), but it sets a precedent and could be relevant if a dispute arises about Drourev's compliance with administrative obligations. It also confirms that Drourev's process for meeting MSA deadlines is not airtight.

**Recommended fix:** No contractual fix needed. Note for the file. If a pattern of late administrative deliverables emerges, raise it in a quarterly business review.

---

## ADDITIONAL OBSERVATIONS (NO ACTION REQUIRED BUT NOTED FOR AWARENESS)

- **MSA § 9.3 "deemed waived" language** is unusually harsh. Combined with Issue 1, it creates significant risk. If Banusk wishes to negotiate a renewal or amendment, this is a provision to revisit (e.g., extend to 60 days, or make the consequence "reduction of claim" rather than full waiver).

- **SOW § 3.8 (zero shrinkage allowance)** is favorable to Banusk. Any net inventory shortage is fully compensated at acquisition cost under MSA § 9.6. No issue.

- **QA § 5.6 (15-minute staging time)** is protective of product quality and aligns with USP <1079> expectations. No issue.

- **COI § 6.2(c) (deletion of mechanical/electrical breakdown exclusion for refrigeration)** is important and favorable – it confirms the WLL policy responds to the exact failure mode (compressor failure) that produced DR-2026-014.

- **Email Thread, Message 21 (Hypercare Close-Out):** Four Temperature Alarms were recorded during hypercare, all door-open events in Zone R-1, all acknowledged within the KPI-8 window, none resulting in an Excursion Report. This is consistent with the QA's 60-minute threshold (door-open events of less than 60 minutes would not be excursions under the QA but would be under the MSA). This further illustrates the practical significance of Issue 2.

---

## RECOMMENDED PRIORITY OF ACTION

| Priority | Issue | Action |
|---|---|---|
| 1 | DR-2026-014 time-bar | Confirm whether a supplemental report was delivered; if so, argue the 30-day clock runs from the supplemental. Prepare position paper before further engagement with Drourev. |
| 2 | Temperature Excursion definition | Draft amendment to QA § 2.4. Raise at next QBR or via written request under MSA § 17.11 (further assurances). |
| 3 | Uncapped indemnity (§ 10.2) | Review with Banusk's product liability carrier. Consider whether to raise in next amendment cycle. |
| 4 | Assignment (§ 15.2) | Raise in next amendment or renewal negotiation. |
| 5 | Guaranty law/forum (§ 8) | Raise with Drourev Holdings' counsel. |
| 6 | Guaranty cap (§ 3.6) | Assess with Banusk treasury whether current credit support is adequate. |
| 7 | Forecast excusal (SOW § 6.6(b)) | Raise in next SOW amendment or renewal. |
| 8 | Cyber claims-made | Add ERP covenant to MSA § 12 at next renewal. |
| 9 | Opt-Out Window | Calendar internally for November 2027. Consider raising in next SOW negotiation. |
| 10 | Initial COI timing | Note for file. |

---

Please let me know if you would like me to (a) draft the supplemental report timing analysis for Issue 1, (b) prepare a redline of QA § 2.4 for Issue 2, or (c) circulate a summary to Banusk's GC. I am available to discuss at your convenience.