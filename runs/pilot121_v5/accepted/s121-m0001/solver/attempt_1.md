# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Project Vesper – Tarin Therapeutics, Inc. / Peisath Holdings LLC: Issue Identification and Risk Assessment

---

## Summary

I have reviewed all eight documents in the matter folder. Below are the issues I identified, ordered by significance to Tarin. The three highest-priority items (Kestrel consent gap, TSA indemnification asymmetry, and TSA free-assignment right) represent material risks to the value Tarin is paying for and should be addressed before Closing.

---

## Priority 1 – Critical Issues

### 1. Kestrel API Supply Agreement: Missing Closing Condition and No Protective Covenant

**Where it appears:**
- *Disclosure Schedule*, Schedule 3.4, Item 3 (Kestrel Supply Agreement, Section 16.4 change-of-control termination right)
- *Disclosure Schedule*, Schedule 3.8, Item 2(a) and Item 10(a) (identified as a Material Contract whose termination would have a Material Adverse Effect)
- *Stock Purchase Agreement*, Section 7.2(d) (Required Consents – lists only Ostrander and Norvel)
- *Stock Purchase Agreement*, Section 5.4 (efforts to obtain Required Consents)
- *Deal Team Meeting Notes*, Section 4 (tracks only Ostrander and Norvel; Kestrel is not mentioned)

**Why it matters for Tarin:**
Kestrel API Sciences GmbH is the **sole source** of the active pharmaceutical ingredient for the Product, as named in the Regulatory Authorizations (Disclosure Schedule, Schedule 3.4, Item 3). Section 16.4 of the Kestrel Supply Agreement permits Kestrel to terminate on 30 days' notice upon any Change of Control of the Company effected without Kestrel's prior written consent. The acquisition of 100% of the Shares is squarely within the defined "Change of Control" (>50% of voting securities).

Critically, the SPA does **not** list Kestrel's consent as a Required Consent under Section 7.2(d), and there is no covenant requiring Seller to obtain it or to prevent Kestrel from exercising its termination right. The deal team's closing checklist (Meeting Notes, Section 4) tracks only Ostrander and Norvel. This means Tarin could close the transaction and, within 30 days, lose its sole API supply – a disruption that would threaten the Product's commercial viability, trigger potential FDA supply issues, and for which Tarin would have no indemnification claim against Seller (because Seller did not breach any representation or covenant; the risk was disclosed and the SPA simply does not protect against it).

The Disclosure Schedule identifies the Kestrel agreement as a contract whose termination would reasonably be expected to have a Material Adverse Effect (Schedule 3.8, Item 10(a)), confirming its criticality. Yet the SPA's closing conditions do not reflect that criticality.

**Recommended fix:**
Before Closing, negotiate an amendment to Section 7.2(d) to add Kestrel's written consent (or, at minimum, a written confirmation from Kestrel that it will not exercise its termination right under Section 16.4) as a third Required Consent. Alternatively, if Kestrel consent is not obtainable, add a specific covenant in Section 5.4 requiring Seller to use its best efforts to obtain Kestrel's consent or a waiver, and a specific indemnity in Article X for losses arising from Kestrel's termination of the supply agreement post-Closing. Given the sole-source nature of the API, this should be treated as a condition precedent, not a post-closing indemnity item.

---

### 2. Transition Services Agreement: Severely Asymmetric Indemnification

**Where it appears:**
- *Transition Services Agreement*, Section 8.1 (Provider indemnification – gross negligence / willful misconduct only)
- *Transition Services Agreement*, Section 8.2 (Recipient indemnification – "whether caused in whole or in part by the negligence of Provider")
- *Transition Services Agreement*, Section 5.1 (Recipient retains ultimate regulatory responsibility)
- *Stock Purchase Agreement*, Section 10.9 (exclusive remedy carves out Ancillary Agreements)

**Why it matters for Tarin:**
The indemnification structure in the TSA is dramatically one-sided against Tarin:

- **Section 8.1** requires Provider (Seller) to indemnify Recipient (Tarin) only for losses resulting from Provider's **gross negligence or willful misconduct**, or breach of the confidentiality article. Ordinary negligence by Seller in performing pharmacovigilance, regulatory affairs, or distribution services does **not** trigger Seller's indemnification obligation.

- **Section 8.2** requires Recipient (Tarin) to indemnify Provider (Seller) for "any and all Losses arising out of or relating to the Services or Recipient's or the Company's receipt or use of the Services, **whether caused in whole or in part by the negligence of Provider**," except for fraud. In other words, if Seller's ordinary negligence in processing an adverse event report leads to a third-party claim (e.g., a patient injury suit or an FDA enforcement action), Tarin must indemnify Seller for that claim – even though Seller's negligence contributed to it.

- **Section 5.1** confirms that Tarin (through the Company) "retains ultimate responsibility for the Product under Healthcare Laws." The FDA will regulate the NDA holder, not the service provider.

The practical effect: if Seller's ordinary negligence in the 12-month transition period causes a regulatory failure, product liability event, or distribution error, (a) the FDA or a third party comes after Tarin/Company, (b) Tarin has no indemnification claim against Seller under § 8.1 (because the standard is gross negligence), and (c) Tarin may actually owe Seller money under § 8.2 if the third-party claim is framed as arising from "the Company's receipt or use of the Services."

This is compounded by the SPA's exclusive remedy provision (Section 10.9(d)), which routes all Ancillary Agreement claims to the TSA's own terms – meaning Tarin cannot fall back on the SPA's broader indemnification for TSA-related losses.

**Recommended fix:**
Renegotiate TSA Section 8.1 to lower the Provider indemnification trigger from "gross negligence or willful misconduct" to "negligence or willful misconduct," consistent with the Service Standard in Section 3.2 (which requires compliance with Healthcare Laws). At minimum, add a specific carve-out: Provider shall indemnify Recipient for all Losses arising from any Regulatory Failure in Provider's performance of the Services, regardless of the negligence standard. Correspondingly, narrow Section 8.2 to exclude Losses "to the extent caused by the negligence or willful misconduct of Provider." Given that the TSA is attached as Exhibit B to the SPA and the SPA is already signed, this will require an amendment or a side letter – but it should be done before Closing while Tarin still has leverage.

---

### 3. Transition Services Agreement: Provider May Assign or Subcontract Without Consent

**Where it appears:**
- *Transition Services Agreement*, Section 14.3 (Assignment and Subcontracting)

**Why it matters for Tarin:**
Section 14.3 provides: "Provider may assign this Agreement, in whole or in part, or delegate or subcontract the performance of any of the Services, to any Person **without Recipient's consent**." The same section prohibits Recipient from assigning without Provider's consent.

For a pharmaceutical product under active FDA regulation, this is a significant risk. The Pharmacovigilance Services (Schedule A) include operating the safety database, processing adverse events, preparing 15-day alert reports, and performing signal detection. The Regulatory Affairs Services (Schedule B) include maintaining the NDA file and preparing CMC supplements. If Seller can hand these functions to an unknown third party without Tarin's approval, Tarin loses control over:

- Who has access to the safety database and Recipient Data (a data protection and confidentiality risk);
- The quality and timeliness of FDA submissions (a regulatory risk);
- Continuity of the personnel who know the Product's history (an operational risk).

Section 3.7 (Personnel) requires Seller to use "commercially reasonable efforts to keep continuity among the key personnel," but this is a soft obligation that does not prevent a full subcontract to a new vendor.

**Recommended fix:**
Amend Section 14.3 to require Recipient's prior written consent (not to be unreasonably withheld) for any assignment or subcontracting of the Pharmacovigilance Services or Regulatory Affairs Services. For Distribution Services, a lower standard (notice and opportunity to object) may be acceptable. Alternatively, add a requirement that any subcontractor meet the same Service Standard, be bound by the same confidentiality and data protection obligations, and be identified to Recipient in advance.

---

## Priority 2 – Significant Issues

### 4. Escrow Release at 18 Months vs. Regulatory Rep Survival at 36 Months

**Where it appears:**
- *Stock Purchase Agreement*, Section 2.3 (Escrow Release Date = 18 months post-Closing)
- *Stock Purchase Agreement*, Section 10.1 (Section 3.11 Regulatory Matters reps survive 36 months)
- *Stock Purchase Agreement*, Section 10.7 (recovery first from Escrow Fund, then directly from Seller)
- *Stock Purchase Agreement*, Section 12.13 (Non-Recourse – limits enforcement to the Parties)

**Why it matters for Tarin:**
The escrow ($20.6M) is released to Seller at 18 months. However, the regulatory representations (Section 3.11) survive for 36 months. For the 18-month window between escrow release and expiration of the regulatory survival period, Tarin's sole practical remedy for a regulatory rep breach is a direct claim against Seller.

Seller is Peisath Holdings LLC, a holding company. The Non-Recourse provision (Section 12.13) prevents recourse to Seller's members, managers, or affiliates. If Seller distributes the escrow proceeds to its parent (Peisath Capital Partners, L.P., identified in Disclosure Schedule 3.15, Item 1) or otherwise depletes its assets, Tarin's 18–36 month regulatory claims may be uncollectible.

Given that the Product is an FDA-approved injectable with ongoing post-marketing obligations (including the OLV-PM-301 study, per Disclosure Schedule 3.11, Item 3), the risk of a regulatory rep breach surfacing in months 18–36 is not hypothetical.

**Recommended fix:**
Options, in order of preference: (a) extend the Escrow Release Date for regulatory rep claims to 36 months (i.e., bifurcate the escrow into a general portion released at 18 months and a regulatory portion released at 36 months); (b) if Seller resists, require Seller to maintain a letter of credit or other credit support for the 18–36 month period in an amount equal to the regulatory rep cap; (c) at minimum, add a representation that Seller will not distribute the escrow proceeds to its parent or affiliates for 36 months post-Closing.

---

### 5. TSA Liability Cap Is Inadequate for Regulated Services

**Where it appears:**
- *Transition Services Agreement*, Section 9.1 (cap = "total fees paid under the TSA in the 6 months preceding the claim")
- *Transition Services Agreement*, Section 9.2(b) (exclusion from cap for Regulatory Failures in PV Services)
- *Transition Services Agreement*, Section 8.1 (indemnification trigger = gross negligence)

**Why it matters for Tarin:**
The cap in Section 9.1 is tied to 6 months of fees. On a cost-plus basis for three service lines (pharmacovigilance, regulatory affairs, distribution), this could be on the order of $1–3 million (depending on the fully loaded cost base). If a Pharmacovigilance failure (e.g., missed 15-day alert report leading to FDA enforcement action or a patient harm claim) results in $10M+ in losses, the cap exclusion in Section 9.2(b) technically removes the cap – but only if the loss qualifies as a "Regulatory Failure in Provider's performance of the Pharmacovigilance Services."

The problem is the interaction with Section 8.1: even if the cap doesn't apply (because it's a Regulatory Failure in PV), Tarin still needs to prove **gross negligence** to trigger the indemnification. If the failure resulted from ordinary negligence (e.g., a processing error in the safety database), the cap exclusion is irrelevant because the indemnification never triggers in the first place. Tarin would be left with a direct tort claim subject to the cap.

**Recommended fix:**
This is best addressed as part of the fix for Issue 2 above. If Section 8.1 is amended to cover ordinary negligence (or at minimum, any Regulatory Failure), then the cap exclusion in Section 9.2(b) will function as intended. Additionally, consider raising the cap in Section 9.1 to 12 months of fees (the full Term) or a fixed dollar amount (e.g., $5M), given the regulated nature of the services.

---

### 6. TSA Service Standard Uses "Substantially the Same" – A Lower Threshold Than Ideal for Regulated Activities

**Where it appears:**
- *Transition Services Agreement*, Section 3.2 (Service Standard)
- *Letter of Intent*, Section 5.3 (Tarin proposed "substantially the same scope, quality and level of care")

**Why it matters for Tarin:**
The Service Standard requires Provider to perform services "with substantially the same scope, priority, quality, timeliness and level of care with which those services were performed for the Company in the twelve (12) months before the Closing Date." The word "substantially" creates a materiality buffer that could allow Seller to reduce staffing, change processes, or degrade service quality without technically breaching the standard.

For pharmacovigilance, where FDA regulations prescribe specific timelines (e.g., 15-day alert reports under 21 C.F.R. § 314.80), even a minor reduction in "timeliness" could constitute a regulatory violation for which Tarin/Company is ultimately responsible (TSA § 5.1).

**Recommended fix:**
For the Pharmacovigilance Services and Regulatory Affairs Services specifically, replace "substantially the same" with "the same" or add a specific requirement that all services be performed in compliance with applicable deadlines under Healthcare Laws (which is partially addressed by clause (c) of the Service Standard, but the "in all material respects" qualifier weakens it). Consider adding service-level indicators (SLIs) to Schedule A and Schedule B with specific response times and quality metrics.

---

### 7. Seller's Non-Compete Is Narrowly Scoped to Same-API Extended-Release Injectables

**Where it appears:**
- *Stock Purchase Agreement*, Section 5.8(a) (Restricted Period: 3 years; scope: "any extended-release injectable product containing the same active pharmaceutical ingredient as the Product")
- *Letter of Intent*, Section 7.2 (same scope)

**Why it matters for Tarin:**
The non-compete prohibits Seller from developing, manufacturing, marketing, or selling an "extended-release injectable product containing the same active pharmaceutical ingredient." This does **not** restrict Seller from:

- Developing or commercializing the same API in a different formulation (e.g., immediate-release injection, oral solid dose, subcutaneous formulation);
- Developing a different API in an extended-release injectable formulation;
- Licensing the same API to a third party for use in a different formulation.

If Seller's parent (Peisath Capital Partners, L.P.) has a pipeline that includes other formulations of the same compound, or if Seller retains rights to the underlying chemistry, Tarin could face competition from the Seller side within the 3-year restriction period.

**Recommended fix:**
Broaden Section 5.8(a) to cover "any pharmaceutical product containing the same active pharmaceutical ingredient as the Product" (removing the "extended-release injectable" limitation), or at minimum add "or any product for which the same active pharmaceutical ingredient is the principal active moiety." If Seller resists, consider adding a non-solicitation of the Company's suppliers and contract manufacturers (beyond the employee non-solicitation in § 5.8(b)).

---

## Priority 3 – Moderate Issues

### 8. TSA Additional Services Window Closes 90 Days Post-Closing

**Where it appears:**
- *Transition Services Agreement*, Section 3.6 (90-day window to identify Additional Services)

**Why it matters for Tarin:**
If Tarin discovers after day 90 that Seller was providing a service to the Company (e.g., a back-office function, a specific IT support service, or a vendor management function) that is not in Schedules A, B, or C, Tarin loses the contractual right to require Seller to provide it. The Company has been operating under Seller's Administrative and Shared Services Agreement since 2018 (Disclosure Schedule, Schedule 3.8, Item 9), which covered "pharmacovigilance, regulatory affairs, distribution support, finance, human resources and information technology services." The TSA covers only the first three. Finance, HR, and IT are not in the TSA.

If the Company was relying on Seller for any finance, HR, or IT functions beyond what is captured in the TSA Schedules, Tarin could find itself with a gap at day 91.

**Recommended fix:**
Before Closing, conduct a thorough inventory of all services currently provided under the Administrative and Shared Services Agreement (which is being terminated at Closing per SPA § 5.11). Confirm that all services the Company needs are either (a) in the TSA Schedules, (b) within the 90-day Additional Services window, or (c) independently operable by Tarin/Company at Closing. The deal team should request the full text of the Administrative and Shared Services Agreement from the Data Room and map each service line.

---

### 9. TSA Cost-Plus Fees Reference "Provider's Past Allocation Practices" – Ambiguous Baseline

**Where it appears:**
- *Transition Services Agreement*, Section 4.1 (definition of "fully loaded cost")
- *Deal Team Meeting Notes*, Section 7.6 (M. Castellanos requesting Seller's fee estimate)

**Why it matters for Tarin:**
"Fully loaded cost" includes "allocated overhead consistent with Provider's past allocation practices to the Company." If Seller's historical allocation methodology was not transparent or was favorable to Seller (e.g., allocating a disproportionate share of overhead to the Company), Tarin could end up paying inflated transition fees. The 5% mark-up is applied to this potentially inflated base.

**Recommended fix:**
Before Closing, require Seller to provide its historical cost allocation methodology and the actual fully loaded costs incurred for the Company in the trailing 12 months. Use this as the baseline for the TSA fee schedule. If the allocation methodology is not reasonable, negotiate a fixed-fee schedule for each Service line in lieu of cost-plus.

---

### 10. Key Employee Agreement: CTO Non-Compete Is Only 12 Months Post-Termination

**Where it appears:**
- *Key Employee Agreement*, Section 1.1 (definition of "Restricted Period" = employment + 12 months post-termination)
- *Key Employee Agreement*, Section 9.1 (non-compete during Restricted Period)
- *Stock Purchase Agreement*, Section 5.8(a) (Seller non-compete = 3 years)

**Why it matters for Tarin:**
Dr. Ashby is the CTO responsible for the Product's manufacturing process, CMC, technology transfer, and supply chain (Key Employee Agreement, Recital A; Section 3.2). His non-compete runs only 12 months after he leaves. If he departs at month 13 of his 24-month Initial Term and joins a competitor, he is free to work on a competing extended-release injectable product after 12 months – well within the 3-year period during which Seller itself is restricted.

The CTO's knowledge of the microsphere encapsulation process, the Halvorsen fill-finish relationship, and the Kestrel API supply dynamics is a significant competitive asset. A 12-month tail may be insufficient to protect that knowledge.

**Recommended fix:**
Extend the CTO's non-compete to 24 months post-termination, aligning more closely with the Seller non-compete. If Dr. Ashby resists, consider adding a non-solicitation of the Company's suppliers and contract manufacturers (which is already in § 9.3 but could be strengthened) and a broader definition of "Competing Business" that covers any extended-release injectable product (not just same-API).

---

### 11. Escrow Release Requires Joint Written Instructions – No Unilateral Mechanism

**Where it appears:**
- *Escrow Agreement*, Section 4.3 (release on Escrow Release Date requires Joint Written Instructions)
- *Escrow Agreement*, Section 9.3 (good faith covenant – "shall not unreasonably withhold")
- *Escrow Agreement*, Section 6.5 (interpleader as fallback)

**Why it matters for Tarin:**
On the Escrow Release Date, both parties must sign Joint Written Instructions to release the remaining balance to Seller. If Seller has a pending claim that Tarin disputes, or if Tarin has a pending claim that Seller disputes, the "Joint" requirement could create a standoff. Section 9.3 imposes a good faith obligation, but there is no specific remedy (e.g., deemed consent after a specified period) if one party unreasonably refuses to sign.

The fallback is interpleader by the Escrow Agent (Section 6.5), which is expensive and time-consuming, or litigation by Tarin to compel Seller to sign.

**Recommended fix:**
Add a provision to Section 4.3: if either Party fails to deliver its signature on the Joint Written Instructions within ten (10) Business Days after the Escrow Release Date, the non-delivering Party shall be deemed to have consented to the release of the then-remaining balance less the Pending Claim Amount. Alternatively, provide that the Escrow Agent may release the undisputed portion on the written instruction of one Party alone, after notice to the other.

---

### 12. D&O Tail Policy – Confirm Binding Before Closing

**Where it appears:**
- *Stock Purchase Agreement*, Section 5.10 (6-year tail at Seller's expense, to be obtained prior to Closing)
- *Disclosure Schedule*, Schedule 3.17 (current D&O policy: Ashford, $10M, expires April 1, 2027)
- *Deal Team Meeting Notes*, Section 6.2 (quote obtained from incumbent carrier; binder to be provided before Closing)

**Why it matters for Tarin:**
The D&O tail protects pre-Closing directors and officers (including Seller-designated directors who will resign at Closing) for acts occurring before Closing. If the tail is not bound before Closing, there is a gap in coverage between the expiration of the current policy (April 1, 2027) and the tail period. More immediately, if the tail is not in place at Closing, Tarin could face a claim that it failed to satisfy a condition to Closing (though this is not expressly listed in Section 7.2).

The current policy expires April 1, 2027 – only about 4–5 months after the expected November 2026 Closing. The tail must be bound to pick up from that date.

**Recommended fix:**
Add the D&O tail binder to Seller's closing deliverables in Section 2.6 (or confirm it is covered by the Section 2.6(h) officer's certificate). Confirm at the next deal team call that the binder has been issued. If it has not, make it a condition to Closing.

---

## Priority 4 – Lower-Priority / Housekeeping Items

### 13. SPA Section 5.1(b)(iii) – Dividend Carve-Out Language Is Ambiguous

**Where it appears:**
- *Stock Purchase Agreement*, Section 5.1(b)(iii) ("declare or pay any dividend or distribution other than cash dividends paid in full before the Closing")
- *Disclosure Schedule*, Schedule 3.7, Item 1 ($6.5M dividend paid July 31, 2026)

**Why it matters for Tarin:**
The carve-out permits "cash dividends paid in full before the Closing." The $6.5M dividend was paid July 31, 2026 – after the Balance Sheet Date (June 30, 2026) but before Closing. It is disclosed in Schedule 3.7. The purchase price adjustment (Cash at Closing) will reflect the reduced cash balance, so Tarin is economically protected. However, the language could be read to permit additional dividends between now and Closing (since they would be "paid in full before the Closing"). If Seller declares another dividend before Closing, the language may permit it.

**Recommended fix:**
Confirm with Seller's counsel that no further dividends will be declared. If needed, add a specific provision that the $6.5M dividend disclosed in Schedule 3.7 is the only permitted dividend and no additional dividends may be declared or paid between the date of the SPA and Closing.

---

### 14. SPA Section 1.1 – "Knowledge of Seller" Tied to Four Named Roles

**Where it appears:**
- *Stock Purchase Agreement*, Section 1.1 (definition of "Knowledge of Seller": CEO, CFO, CTO, and head of regulatory affairs)

**Why it matters for Tarin:**
Several Seller representations are qualified by "Knowledge of Seller" (e.g., Sections 3.8(b), 3.9(b), 3.11(b)–(e), 3.13, 3.14(b)). If any of the four individuals departs before Closing, the scope of "Knowledge" could be argued to shrink, potentially narrowing the representations. The CTO is protected by the Key Employee Agreement and the Closing condition in Section 7.2(f), but the CFO and head of regulatory affairs are not.

**Recommended fix:**
Add a provision that if any individual covered by the "Knowledge of Seller" definition ceases to hold that position before Closing, Seller shall designate a successor whose knowledge shall be imputed for purposes of the definition. Alternatively, expand the definition to include "any officer of the Company with direct responsibility for the subject matter of the applicable representation."

---

### 15. TSA Section 12.3 – Continued Performance During Disputes (One-Way Practical Effect)

**Where it appears:**
- *Transition Services Agreement*, Section 12.3 ("Provider shall not suspend any Pharmacovigigilance Services or Regulatory Affairs Services while a dispute is pending")

**Why it matters for Tarin:**
This is actually favorable to Tarin – it prevents Seller from using a fee dispute as leverage to shut off critical services. However, note that it does not require Provider to continue Distribution Services during a dispute. If a dispute arises over distribution fees, Seller could theoretically suspend order processing or chargeback activities.

**Recommended fix:**
Extend the continued-performance obligation in Section 12.3 to all Services (including Distribution Services), or at minimum to any Service whose suspension would interrupt the Product's availability to patients.

---

### 16. Board Consent – Amendment Authority Thresholds

**Where it appears:**
- *Tarin Board Consent*, Section 6.2 (proviso requiring Board/Transaction Committee approval for amendments that (a) increase Purchase Price or Escrow Amount, (b) waive conditions in § 7.1 or § 7.2, or (c) extend Outside Date beyond March 31, 2027)

**Why it matters for Tarin:**
The Authorized Officers (CEO, CFO, CLO, Treasurer) have broad authority to amend the SPA and Ancillary Documents, subject to the three carve-outs in the proviso. Notably, the fixes recommended above (adding Kestrel consent as a closing condition, amending the TSA indemnification, extending the escrow release for regulatory claims) would likely fall within the Authorized Officers' existing authority because they do not increase the Purchase Price, waive existing conditions, or extend the Outside Date. However, adding a new closing condition (Kestrel) could be argued to fall within clause (b) if characterized as a modification of Section 7.2. Confirm with the General Counsel whether Transaction Committee approval is needed before negotiating these amendments.

**Recommended fix:**
If any of the recommended fixes could be characterized as waiving or modifying a condition in Section 7.2, obtain Transaction Committee approval in advance to avoid a governance issue at Closing.

---

## Closing Checklist Additions

Based on the above, I recommend adding the following to the closing checklist (currently at version 4 per Meeting Notes, Section 6.1):

| # | Item | Owner | Deadline |
|---|---|---|---|
| A | Kestrel consent or waiver (or amendment to SPA § 7.2(d)) | M&A senior associate / Seller's counsel | Before Closing |
| B | TSA amendment: § 8.1 indemnification standard; § 14.3 assignment consent | M&A partner | Before Closing |
| C | D&O tail binder from Seller | M&A associate | Before Closing |
| D | Inventory of all services under Admin & Shared Services Agreement; confirm coverage in TSA or Additional Services request | Head of Corporate Development | Before day 90 post-Closing |
| E | Seller's historical cost allocation methodology for TSA fee baseline | Financial advisor / M. Castellanos | Before Closing |
| F | Confirm no further dividends declared (SPA § 5.1(b)(iii)) | M&A associate | Before Closing |
| G | Transaction Committee approval if Kestrel condition amendment required | G. Lindqvist | Before negotiation with Seller |

---

*This memorandum is based solely on the eight documents in the matter folder. It does not address issues that may have been identified in the due diligence summary report, the financial analysis, or the fairness opinion (referenced in the Board Consent, Annex B, but not included in the folder).*