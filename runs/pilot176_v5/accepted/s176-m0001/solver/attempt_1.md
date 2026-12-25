# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Tanur Aerial Systems, Inc. / Breidour Robotics, Inc. Asset Purchase — Pre-Sign-Off Review of Transaction Documents

---

## I. CRITICAL ISSUES

### Issue 1: Inventory Claim Is Time-Barred Under the Survival Period

**Where:** Asset Purchase Agreement (APA) § 9.1(c); Tanur Board Consent (Dec. 3, 2026), Resolution 1 and Recitals.

**Explanation:** APA § 9.1(c) provides that "all other representations and warranties contained in this Agreement, including those set forth in … Section 4.11 (Inventory) … shall survive until the date that is six (6) months after the Closing Date." The Closing occurred on April 1, 2026 (APA § 3.1; Seller Officers Closing Certificate, date line). The survival period for the Inventory representation therefore expired on **October 1, 2026**.

The Board Consent is dated December 3, 2026, and Resolution 1 authorizes delivery of the Claim Notice "no later than December 10, 2026." The underlying Engineering Report is dated November 18, 2026. No document in the folder evidences that Tanur gave Breidour written notice of the Inventory Claim before October 1, 2026.

APA § 9.1 contains a savings clause: claims "asserted in good faith with reasonable specificity … and in writing by notice … prior to the expiration of the applicable survival period shall not thereafter be barred." Because no pre-October 1 notice appears in the record, the $1,140,000 Inventory Claim (Board Consent, Exhibit A, § A.4) appears to be **time-barred**.

**Why it matters:** This is Tanur's primary post-Closing indemnification claim. If the survival period has run, Tanur cannot recover the $1.14M in replacement, rework, testing, and disruption costs from Breidour under § 9.2(a). The set-off right in APA § 9.8 is also impaired because it applies only to "any amount to which any Buyer Indemnitee is entitled under this Article IX"—a time-barred claim is not an amount to which Tanur is "entitled."

**Recommendation:**
- Immediately determine whether any informal or formal notice was given to Breidour before October 1, 2026 (check email records, integration-team communications, and the Service Coordinator correspondence under TSA § 5.1). If any pre-expiration communication described the inventory issue with reasonable specificity, argue the savings clause applies.
- If no pre-expiration notice exists, evaluate whether the claim can be reframed under a representation with a longer survival period. For example, if the defective seals indicate that Seller lacked good title to conforming Inventory (i.e., the Inventory was not what it was represented to be), there may be an argument under § 4.8(a) (Title to Purchased Assets), which is a Fundamental Representation with survival until 60 days after the applicable statute of limitations (§ 9.1(a)). This is a stretch but worth analyzing.
- Consider whether Breidour's conduct (e.g., failure to disclose the material substitution during due diligence, or misrepresentation in the Closing Certificate) supports a Fraud claim, which is not subject to the survival period (APA § 9.1, last sentence; § 9.5(c)).
- Do **not** deliver the Claim Notice in the form authorized by the Board Consent without first resolving the timeliness issue, as a late notice could be construed as an admission that the claim is outside the survival period or could waive arguments about earlier informal notice.

---

### Issue 2: Venturo License Assignment Likely Void for Lack of Counterparty Consent

**Where:** IP Assignment Agreement § 2.2; APA § 1.1 (definition of "Venturo License"); APA Schedule 4.4 (Required Consents); APA § 7.2(c) (Closing condition).

**Explanation:** IP Assignment Agreement § 2.2 assigns the Venturo License to Tanur and expressly acknowledges that "Section 12.3 of the Venturo License provides that the licensee shall not assign … without the prior written consent of Venturo, and that any purported assignment or transfer made without such consent shall be void."

Schedule 4.4 to the APA lists only **one** Required Consent: the Ostrava Hangar Lease landlord consent. Venturo's consent is not listed. The Seller Officers Closing Certificate (¶ 5.1) confirms that "Seller has obtained each of the Required Consents set forth on Schedule 4.4"—meaning only the landlord consent. There is no document in the folder evidencing that Venturo consented to the assignment.

Because the Venturo License contains an express anti-assignment clause that renders unauthorized assignments void, and no consent has been obtained, the assignment in IP Assignment Agreement § 2.2 is likely **void ab initio**.

**Why it matters:** The Licensed Algorithm (variable-rate spray algorithm) is "incorporated in the flight-control and payload-management software of the Products" (APA § 1.1, definition of "Venturo License"). IP Assignment Agreement Schedule 3, Item 3 expressly carves the Licensed Algorithm out of the Assigned Copyrights: "excluding the Licensed Algorithm and any portion of the Licensed Algorithm incorporated therein, which is conveyed only to the extent provided in Section 2.2." If § 2.2 is void, Tanur has **no contractual right** to use the Licensed Algorithm in its products. This undermines the core technology of the AX-40 and AX-60 flight-control software and could expose Tanur to infringement or breach-of-license claims by Venturo.

Additionally, APA § 4.8(b) represents that the Purchased Assets "are sufficient for the continued conduct of the Business." Without the Licensed Algorithm, that representation is inaccurate.

**Recommendation:**
- Urgently request that Breidour obtain Venturo's written consent to the assignment, or that Breidour and Venturo enter into a new license directly with Tanur. This should be treated as a post-Closing corrective action under APA § 6.11 (Further Assurances) and IP Assignment Agreement § 4.1.
- Assess whether Tanur has a viable indemnification claim. The strongest hook is **APA § 4.9(b)** ("Seller owns, or has the valid and enforceable right to use, all Intellectual Property used or held for use in or necessary for the conduct of the Business"), which carries a **36-month survival period** (APA § 9.1(b))—well within the limitations. The claim would be that Seller represented it had the valid right to use the Licensed Algorithm but in fact could not assign that right without third-party consent that was never obtained.
- Note that the "IP Representations" (IP Assignment Agreement § 3, covering only title and authority) have only a 6-month survival period under § 9.1(c) by incorporation (IP Assignment Agreement § 7.1). Frame the claim under APA § 4.9(b) rather than IP Assignment Agreement § 3 to preserve the 36-month window.
- The cap (§ 9.5(a): $2,880,000) and basket (§ 9.5(b): $240,000) would apply to a § 4.9(b) claim because it is neither a Fundamental Representation nor an "IP Representation" as defined in APA § 1.1. Quantify potential losses (loss of algorithm functionality, cost of alternative licensing, potential Venturo damages) to confirm they exceed the basket.
- Consider whether the absence of Venturo's consent from Schedule 4.4 constitutes a breach of the Closing condition in § 7.2(c) or of the representation in § 4.4 (Consents). Section 4.4 is a general representation with 6-month survival (§ 9.1(c)), so this angle may also be time-barred, but it supports a Fraud argument if Seller knew or should have known the consent was required and omitted it from the schedule.

---

## II. MAJOR ISSUES

### Issue 3: Side Letter Amendment of "Products" Shifts AX-20 Battery Recall Liability to Tanur

**Where:** Side Letter ¶ 2.1 (amending APA § 1.1); APA § 2.3(b) (Assumed Liabilities); APA § 2.4(d) (Excluded Liabilities); APA § 4.13(c) (battery recall disclosure).

**Explanation:** The original APA defined "Products" as "all drones, spray payloads, batteries and ground-control units of the Business, including AX-20, AX-40, AX-60 series." Side Letter ¶ 2.1 replaces this with: "all drones, spray payloads, batteries and ground-control units of the Business **in the AX-40 and AX-60 series**"—deliberately omitting AX-20.

The Side Letter states this amendment applies "for all purposes of the Purchase Agreement" (¶ 2.2). The consequences are:

- **APA § 2.4(d)** excludes from Excluded Liabilities only "all product liability, recall and warranty Liabilities relating to **Products** sold prior to the Closing." With AX-20 removed from "Products," the remaining AX-20 battery recall liabilities (approximately 38% of ~1,140 units, or ~433 units, still to be replaced per APA § 4.13(c)) are **no longer Excluded Liabilities**.
- **APA § 2.3(b)** provides that Buyer assumes "all Liabilities for warranty, service and product liability in respect of **drones and equipment** sold by the Business before the Closing, except to the extent such Liabilities constitute Excluded Liabilities." Because AX-20 recall liabilities are no longer Excluded, they fall within this Assumed Liability.
- **APA § 4.13(a)–(d)** (product warranty and recall representations) now apply only to AX-40 and AX-60 "Products." Tanur loses the benefit of these representations for AX-20, meaning it cannot claim indemnification under § 9.2(a) for a breach of § 4.13 with respect to AX-20.

The net effect: **Tanur assumes the cost of completing the AX-20 battery recall but has no corresponding representation to support an indemnification claim if the recall proves more costly than expected or if additional thermal events occur.**

**Why it matters:** The recall involves lithium-polymer battery packs with 11 prior thermal events. The Bill of Sale (Schedule A, Part 2(4)) confirms that replacement battery packs and battery management modules for the campaign were transferred to Tanur as Inventory. Tanur now owns both the physical replacement stock and the liability to install it in ~433 remaining units, with no contractual protection from Breidour.

**Recommendation:**
- Determine the business reason for the Side Letter amendment. If the intent was to exclude AX-20 from the Business entirely, the amendment is insufficient because the "Business" definition (APA § 1.1) was not changed and still encompasses all agricultural spraying drone operations. If the intent was something else (e.g., to limit the scope of the non-compete or the product warranty rep), the drafting has created an unintended liability shift.
- Seek a clarifying amendment or side letter from Breidour that either (a) restores AX-20 to the definition of "Products" for purposes of § 2.4(d) only, or (b) expressly provides that the remaining AX-20 battery recall costs are Excluded Liabilities to be borne by Seller.
- If Breidour refuses, quantify the remaining recall cost (433 units × cost per replacement pack and labor) and evaluate whether it can be offset against the Seller Note under APA § 9.8, even if not technically an indemnification "Loss." The set-off right in § 9.8 covers "any amount to which any Buyer Indemnitee is entitled under … any other provision of this Agreement or any Ancillary Agreement," which could include a direct contractual claim for breach of § 2.4 (Seller's obligation to pay Excluded Liabilities) if the parties' intent was that AX-20 recall costs remain Seller's responsibility.
- Note the inconsistency with the Press Release (§ 2: "The family covers the AX-20, AX-40 and AX-60 series"), which publicly represents that all three series are part of the acquisition. This could create customer and regulatory expectations that Tanur stands behind AX-20 products.

---

### Issue 4: Transition Services Agreement Indemnity Is One-Way and Uncapped

**Where:** TSA § 8.1 (Recipient indemnity to Provider); TSA § 8.2 (Provider indemnity to Recipient); TSA § 9.2 (cap); TSA § 9.3 (exceptions to cap).

**Explanation:** TSA § 8.1 requires Tanur (Recipient) to indemnify Breidour (Provider) for "any and all Losses arising out of or relating to Recipient's operation of AX-series drones after the Closing, including Losses for crop damage, chemical drift, damage to property, bodily injury and violations of airspace restrictions or Federal Aviation Administration requirements, **whether or not caused by the Services**."

TSA § 8.2 limits Breidour's indemnity to Tanur to Losses "arising out of the gross negligence or willful misconduct of Provider."

TSA § 9.2 caps each Party's aggregate liability at "the total Service Fees paid by Recipient to Provider." At the Schedule A rates ($124,500/month × 9 months ≈ $1,120,500), Breidour's maximum exposure is roughly $1.1M. However, TSA § 9.3 excludes "a Party's indemnification obligations under Article VIII" from the cap. This means:

- **Tanur's indemnity to Breidour (§ 8.1) is uncapped.**
- **Breidour's indemnity to Tanur (§ 8.2) is also uncapped** (but limited to gross negligence/willful misconduct, a very high threshold).

The practical asymmetry: Tanur bears unlimited financial risk for any drone operation loss during the 9-month transition (crop damage, chemical drift, bodily injury, FAA violations), regardless of fault or causation, while Breidour's exposure is limited to its own gross negligence or willful misconduct.

**Why it matters:** Agricultural spraying operations carry inherent risks—chemical drift onto adjacent crops, battery failures (cf. the AX-20 thermal events), and airspace incursions. A single significant incident (e.g., chemical contamination of a neighboring farm, or a drone strike on property or persons) could generate liabilities well in excess of the $1.1M service-fee cap. Tanur is effectively providing Breidour with an unlimited liability shield for the entire transition period.

**Recommendation:**
- Negotiate a revision to TSA § 8.1 to limit Tanur's indemnity to Losses "to the extent arising from or relating to the Services" or "to the extent caused by the fault of Recipient." The current "whether or not caused by the Services" language is indefensible from Tanur's perspective.
- Alternatively, if the indemnity is intended to protect Breidour from being named as a system-host in third-party claims, limit it to claims "in which Provider is named as a party solely by reason of its provision of the Services" and require that Tanur control the defense.
- If the TSA is already signed (it appears to have been executed at Closing per the Closing Certificate, Annex A, Item 3), evaluate whether the asymmetry is a material breach of the "good faith" standard or whether it can be addressed through a post-Closing amendment under TSA § 10.6.
- Ensure Tanur's product liability and aviation liability insurance policies (referenced in APA § 4.19) are in place and provide adequate coverage for the transition period. The Excluded Assets in APA § 2.2(e) mean Seller's existing insurance policies do **not** transfer to Tanur.

---

## III. MODERATE ISSUES

### Issue 5: Press Release Inconsistency With Side Letter

**Where:** Press Release § 2 ("The family covers the AX-20, AX-40 and AX-60 series"); Side Letter ¶ 2.1 (Products limited to AX-40 and AX-60).

**Explanation:** The press release, issued at signing on February 10, 2026, publicly states that Tanur is acquiring all three AX series. The Side Letter, dated March 27, 2026 (after the press release), contractually limits "Products" to AX-40 and AX-60. Customers, dealers, and regulators who read the press release may reasonably believe Tanur has assumed full responsibility for AX-20 products, including warranty and safety obligations.

**Why it matters:** Beyond the liability shift analyzed in Issue 3, the public statement creates expectations that could be difficult to walk back. If an AX-20 customer experiences a battery thermal event after Closing and contacts Tanur (relying on the press release), Tanur faces a reputational and potential legal dilemma: it contractually disclaimed AX-20 from "Products" but publicly represented it was acquiring the full AX family.

**Recommendation:**
- Issue a corrected or supplemental public statement clarifying the scope of the acquisition, or at minimum ensure that customer-facing communications (Side Letter ¶ 5.1, Annex A) do not reference AX-20 as part of the transferred business.
- Review the form of joint notice in Side Letter Annex A: it references "AX-series drones" generically. Confirm with the client whether this should be limited to "AX-40 and AX-60 series drones" to avoid creating implied representations about AX-20.

---

### Issue 6: IP Assignment Agreement Contains Only Minimal Representations

**Where:** IP Assignment Agreement § 3; APA § 1.1 (definition of "IP Representations"); APA § 9.5(c).

**Explanation:** IP Assignment Agreement § 3 provides: "Assignor represents and warrants **solely** that it owns good title to the Assigned IP free and clear of Liens and is authorized to assign it to Assignee under this Agreement." This is a bare title-and-authority representation. It does not cover non-infringement, absence of third-party claims, validity of patents, or enforceability of trademarks.

These "IP Representations" are defined in APA § 1.1 and receive favorable treatment under APA § 9.5(c) (exempt from the cap and basket). However, their scope is so narrow that the uncapped treatment provides limited practical benefit. The broader IP protections (non-infringement under § 4.9(c), no pending claims under § 4.9(c), trade secret protection under § 4.9(d)) are in APA § 4.9 and carry a 36-month survival period but are subject to the $2.88M cap and $240K basket.

**Why it matters:** If a third party asserts that the Assigned Patents or software infringe its rights, Tanur's claim would be under APA § 4.9(c) (subject to cap/basket), not under IP Assignment Agreement § 3 (which covers only title/authority). The "solely" language in § 3 forecloses any argument that additional implied representations were made in the IP Assignment.

**Recommendation:**
- This is a structural limitation that is now baked into the signed documents. Ensure that Tanur's diligence file thoroughly documents the IP landscape (patent search, freedom-to-operate analysis) so that any post-Closing infringement claim can be assessed against the § 4.9(c) representation within the 36-month window.
- For the Venturo License issue (Issue 2), the claim should be framed under APA § 4.9(b) (right to use) rather than IP Assignment Agreement § 3 (authority to assign), to benefit from the 36-month survival period.

---

### Issue 7: TSA Additional Services Window Is Only 60 Days Post-Closing

**Where:** TSA § 2.4.

**Explanation:** TSA § 2.4 allows Tanur to request Additional Services only "within sixty (60) days after the Closing Date." The Closing was April 1, 2026, so this window closed on **June 1, 2026**. If Tanur discovers after June 1 that it needs a service that Breidour previously provided but that is not in Schedule A, it has no contractual right to request it under the TSA.

**Why it matters:** Integration complexities often surface gradually. If, for example, Tanur discovers in August that it needs Breidour's assistance with a specific regulatory filing or data migration task not covered in Schedule A, it has no contractual lever to compel Breidour's cooperation (beyond the general further-assurances obligation in APA § 6.11, which is weaker).

**Recommendation:**
- Confirm with the integration team (Tomasz Reyes) whether all needed services were identified within the 60-day window. If any were missed, document the gap and seek a voluntary accommodation from Breidour under APA § 6.11 or the Migration Plan (TSA § 5.3).
- For future transactions, negotiate a 90- or 120-day window for Additional Services, or tie the window to completion of the Migration Plan rather than a fixed post-Closing date.

---

## IV. MINOR / DRAFTING ISSUES

### Issue 8: Seller Note Title and Governing Law

**Where:** Seller Promissory Note, title ("SECURED SUBORDINATED PROMISSORY NOTE — NOT A SECURITY"); Note § 9.1 (New York governing law); APA § 11.9 (Delaware governing law); APA § 11.4 (Order of Precedence).

**Explanation:** The Note's title refers to it as "SECURED SUBORDINATED," but no security interest is created anywhere in the Note or the APA. The "subordinated" designation is also unexplained—subordinated to what? There is no senior debt identified. This appears to be a form-heading error carried over from a template.

The Note is governed by New York law (§ 9.1) while the APA is governed by Delaware law (§ 11.9(a)). APA § 11.4 expressly permits this: "the Seller Note shall govern its own payment, default and enforcement terms." So the split is intentional and enforceable, but it means any dispute over the Note (e.g., whether a set-off under APA § 9.8 constitutes a payment default under Note § 6.1(a)) could involve conflicting bodies of law.

**Why it matters:** The "SECURED SUBORDINATED" title could confuse a court or a third-party lender evaluating Tanur's capital structure. The split governing law creates a minor but real risk of inconsistent interpretation, particularly around the interaction between the APA § 9.8 set-off right and the Note's payment default provisions.

**Recommendation:**
- If the Note has not yet been delivered in original form (Side Letter ¶ 3.3 requires the manually executed original to follow the electronic signature), request a corrected title reading "SUBORDINATED PROMISSORY NOTE — NOT A SECURITY" or simply "PROMISSORY NOTE — NOT A SECURITY."
- Confirm that the APA § 9.8 set-off right is expressly stated to override any conflicting provision of the Note. APA § 9.8 already provides that exercise of set-off "shall not constitute a breach of this Agreement or an event of default under the Seller Note," which should be sufficient, but the split governing law makes this cross-reference more important.

---

### Issue 9: Closing Certificate Does Not Address Venturo License

**Where:** Seller Officers Closing Certificate, ¶¶ 3.1–3.4, 5.1–5.3, Annex A.

**Explanation:** The Closing Certificate confirms that all Required Consents (Schedule 4.4) have been obtained. Because Schedule 4.4 omits Venturo's consent, the Certificate is technically accurate but materially incomplete in its practical effect—it gives Tanur no assurance that the Venturo License can be validly assigned. The Certificate's "Specific Confirmations" (¶ 3.4) address organization, authority, title, taxes, brokers, legal proceedings, and absence of changes, but do not mention the Venturo License or any third-party license consents.

**Why it matters:** Tanur's closing condition under APA § 7.2(c) was satisfied on paper (all listed Required Consents obtained), but the condition did not actually protect Tanur against the Venturo License assignment risk. This is a diligence/structuring gap rather than a breach by Seller, but it limits Tanur's ability to argue that the Closing was conditioned on valid IP transfer.

**Recommendation:**
- Fold into the remedy for Issue 2. In any claim or negotiation with Breidour regarding the Venturo License, note that the omission from Schedule 4.4 was a structural defect that Tanur's counsel should have caught pre-signing. This does not create a claim against Breidour (Tanur approved the schedule), but it is relevant to any internal post-mortem and to the allocation of responsibility for the gap.

---

### Issue 10: Bill of Sale Transfers AX-20 Recall Replacement Inventory to Tanur

**Where:** Bill of Sale, Schedule A, Part 2(4); APA § 4.13(c).

**Explanation:** The Bill of Sale expressly includes in the transferred Inventory "replacement battery packs and battery management modules held for the field-replacement campaign described in Section 4.13(c) of the Purchase Agreement." As of signing, 62% of the ~1,140 affected AX-20 units had been replaced, leaving ~433 units. The physical replacement stock for those remaining units is now Tanur's property.

**Why it matters:** Combined with Issue 3 (the Side Letter's narrowing of "Products"), Tanur has received the replacement inventory but also assumed the liability to complete the recall. The replacement stock has value (it was included in the $24M Purchase Price), but so is the obligation to use it. If the recall costs exceed the value of the stock (e.g., if additional thermal events require expanding the recall population), Tanur bears the excess.

**Recommendation:**
- Quantify the fair market value of the replacement battery packs and BMS modules included in the Inventory and confirm it was reflected in the purchase price allocation (APA § 2.6). If the stock was valued at or above the cost to complete the recall, the economic impact is neutral. If it was undervalued, Tanur has effectively paid for the liability through the Purchase Price.
- Track completion of the recall and document all costs for potential inclusion in any claim against Breidour (see Issues 1 and 3).

---

## V. SUMMARY TABLE

| # | Issue | Severity | Key Documents | Status / Deadline |
|---|---|---|---|---|
| 1 | Inventory Claim time-barred (6-mo survival expired Oct 1, 2026) | **Critical** | APA § 9.1(c); Board Consent Res. 1 | Immediate — assess for pre-expiration notice or Fraud theory |
| 2 | Venturo License assignment void (no consent) | **Critical** | IP Assignment § 2.2; APA Sched. 4.4 | Immediate — obtain Venturo consent; assert claim under APA § 4.9(b) (36-mo survival) |
| 3 | Side Letter shifts AX-20 recall liability to Tanur | **Major** | Side Letter ¶ 2.1; APA §§ 2.3(b), 2.4(d) | Negotiate corrective amendment or quantify for set-off |
| 4 | TSA § 8.1 uncapped one-way indemnity | **Major** | TSA §§ 8.1, 8.2, 9.2, 9.3 | Negotiate amendment; confirm insurance coverage |
| 5 | Press release inconsistent with Side Letter | Moderate | Press Release § 2; Side Letter ¶ 2.1 | Issue corrected statement or adjust customer communications |
| 6 | IP Assignment § 3 reps are minimal | Moderate | IP Assignment § 3; APA § 9.5(c) | Frame IP claims under APA § 4.9 (36-mo survival) |
| 7 | TSA Additional Services window closed (June 1, 2026) | Moderate | TSA § 2.4 | Confirm all needs identified; seek voluntary cooperation |
| 8 | Note title error; split governing law | Minor | Note title, § 9.1; APA § 11.4, § 11.9 | Correct title if original not yet delivered |
| 9 | Closing Certificate omits Venturo License | Minor | Closing Certificate ¶¶ 3.4, 5.1 | Note for internal file; supports Issue 2 narrative |
| 10 | AX-20 recall replacement stock transferred to Tanur | Minor | Bill of Sale Sched. A Part 2(4) | Quantify FMV; track recall completion costs |

---

## VI. IMMEDIATE ACTION ITEMS

1. **Do not deliver the Inventory Claim Notice** in the form authorized by the Board Consent until the survival-period issue (Issue 1) is resolved. Engage outside counsel to assess whether any pre-October 1, 2026 communication satisfies the § 9.1 savings clause, and whether a Fraud or Fundamental Representation theory is viable.

2. **Open a dialogue with Breidour regarding the Venturo License** (Issue 2). Request written confirmation of whether Venturo's consent was sought or obtained. If not, demand that Breidour use its Further Assurances obligation (IP Assignment § 4.1; APA § 6.11) to obtain consent immediately. Preserve the claim under APA § 4.9(b) (36-month survival).

3. **Quantify the AX-20 battery recall exposure** (Issues 3 and 10). Determine the cost to complete replacement of the remaining ~433 units and compare to the value of replacement stock received. Assess whether a set-off against the Seller Note is appropriate and, if so, obtain Board authorization before exercising it (Board Consent Res. 5 requires this).

4. **Review Tanur's insurance program** to confirm that product liability, aviation liability, and chemical-contamination coverage are in place for the transition period and beyond, given that Seller's policies are Excluded Assets (APA § 2.2(e)) and the TSA indemnity (Issue 4) is uncapped.

5. **Confirm the status of the Seller Note original.** Side Letter ¶ 3.3 requires the manually executed original to be delivered to Breidour within the period in the Note (Note § 10.10: 5 Business Days after issuance). If this has not been done, it is a technical default under the Note.