# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Terask Seed Genetics, Inc. / Mukourt Genomics Software, LLC – Review of Software License Agreement Package: Issues and Recommendations

---

## Summary

I have reviewed all seven documents in the matter folder. I identify **twenty-three issues** ranging from critical to moderate. The most urgent items are: (1) the pending Pellworth merger has not been accompanied by a request for change-of-control consent under Section 15.3 of the License Agreement; (2) the side letter amendment carving Data Incidents out of uncapped Section 9 liability materially reduces Terask's protection against the most likely and most damaging breach scenario; and (3) Section 4.4 of the License Agreement appears to give Mukourt ownership of and broad commercial rights in the Derived Outputs (GEBVs, selection indices, trained models) generated from Terask's proprietary germplasm data.

---

## Issue 1 – Change of Control Consent Not Sought (CRITICAL)

**Where:** License Agreement § 15.3; Terask Notice Letter § 1 and § 10.

**Issue:** Section 15.3 provides that any Change of Control of Licensee "shall be deemed an assignment of this Agreement by Licensee requiring Licensor's prior written consent, which Licensor may grant or withhold in its sole discretion." If a Change of Control occurs without consent, Mukourt may terminate on ten (10) days' written notice.

The Notice Letter (Nov. 30, 2026) discloses the pending merger with Pellworth Agronomics, Inc. (anticipated closing Jan. 15, 2027) but does **not** request consent under § 15.3. Section 10 of the Notice Letter expressly states: "Nothing in this letter amends the Agreement." The letter is structured as a notification of updated notice details, not as a consent request.

**Why it matters:** If the merger closes on January 15, 2027 without prior written consent from Mukourt, Mukourt can terminate the entire agreement (License Agreement, Quality Agreement, SOW, and side letter) on ten days' notice. Terask would lose access to the Platform mid-breeding-cycle, with only the export rights in § 4.5 (30-day request window) and transition assistance in § 13.6 (90 days at Mukourt's then-current rates). Given that the Platform is configured for Terask's corn and soybean programs and holds migrated historical data from 2019/2020 forward, the operational disruption would be severe.

Furthermore, because consent is in Mukourt's "sole discretion," Mukourt has leverage to extract concessions (e.g., higher fees, expanded license scope, waiver of the exclusivity clause) as a condition of consent.

**Recommended fix:**
- Immediately send a formal request for consent under § 15.3, referencing the Notice Letter, well before the anticipated Closing Date.
- In the request, emphasize that Terask's corporate identity, location, personnel, and operations remain unchanged (as stated in Notice Letter § 1.3), and that Pellworth is a reputable agricultural company.
- Prepare a fallback: if Mukourt withholds or conditions consent, evaluate whether Terask can (a) negotiate acceptable conditions, (b) structure the transaction to avoid triggering § 15.3 (unlikely given the definition of Change of Control in § 1.1, which captures any acquisition of >50% voting securities), or (c) accept the termination risk and plan for data export and transition.
- Calendar the 10-day termination window post-closing as a hard deadline for any emergency response.

---

## Issue 2 – Side Letter Carves Data Incidents Out of Uncapped Liability (CRITICAL)

**Where:** Side Letter §§ 1.1 ("Data Incident"), 3.1–3.4; License Agreement § 12.4(a) (as amended); License Agreement § 18.4 (precedence).

**Issue:** Original § 12.4(a) provided that the liability cap (§ 12.3) and the indirect-damages exclusion (§ 12.1) do **not** apply to "breach of Section 9 (Confidentiality and Data Security)." The Side Letter amends § 12.4(a) to read: "breach of Section 9 (Confidentiality and Data Security), **other than a Data Incident**."

"Data Incident" is defined as "any unauthorized access to, use, disclosure, alteration or loss of Licensee Data, **howsoever caused**" (Side Letter § 1.1). The phrase "howsoever caused" sweeps in incidents caused by Mukourt's own negligence, its subcontractors, or even force majeure.

Under § 18.4 of the License Agreement, the side letter has the highest order of precedence. The amendment is effective for claims first asserted in writing on or after the Letter Effective Date (Side Letter § 3.4).

**Why it matters:** A data breach of Terask's genomic data (GEBVs, pedigree records, trial data, marker genotypes) is the single most likely and most damaging category of Section 9 breach. Before the amendment, Terask would have had uncapped direct and consequential damages for such a breach. After the amendment, Terask's recovery for a Data Incident is capped at the § 12.3 limit (Fees paid or payable in the 12 months preceding the claim — approximately $640,000 plus any Implementation Fees in that period) and excludes all indirect, consequential, and lost-profits damages.

For a seed company, the value of proprietary germplasm data to competitors far exceeds $640,000. A breach exposing Terask's breeding pipelines could compromise years of investment. The "howsoever caused" language means even a grossly negligent failure by Mukourt (e.g., leaving a database unpatched) would be subject to the cap, because § 12.4(c) (gross negligence/willful misconduct) is a separate carve-out that the side letter does not amend — but the Data Incident is now excluded from § 12.4(a), so the question becomes whether § 12.4(c) still applies. The side letter's § 3.3 states "Except for clause (a), Section 12.4 of the Agreement is unchanged. This includes clauses (b) and (c)." So § 12.4(c) (gross negligence/willful misconduct) remains an uncapped exception. However, most data breaches involve ordinary negligence or security failures that would not rise to gross negligence, meaning the cap would apply in the most common scenarios.

**Additional concern – Execution status:** In the document as provided, Terask's signature block on the Side Letter is blank (no signature, no date). However, the Notice Letter (Nov. 30, 2026) refers to "the side letter dated May 18, 2026" as part of the Agreement, implying it was in effect. **I cannot confirm from the documents alone whether a fully executed copy exists.** If Terask never countersigned, the amendment may not be binding, and original § 12.4(a) would still apply.

**Recommended fix:**
- Confirm whether a fully executed copy of the Side Letter exists in Terask's records. If not, determine whether Terask's conduct (referencing it in the Notice Letter, accepting the Credit Invoice) constitutes acceptance by performance.
- If the Side Letter is in effect, negotiate a reversion or modification: at minimum, exclude from the "Data Incident" carve-out any Data Incident resulting from Licensor's failure to comply with Exhibit C (Data Security Requirements) or § 9.5–9.7. Alternatively, seek a super-cap (e.g., 3× or 5× the § 12.3 cap) for Data Incidents rather than full subjection to the base cap.
- Ensure the cyber insurance policy (Issue 12 below) provides adequate coverage to bridge the gap between the capped contractual recovery and actual losses.

---

## Issue 3 – Licensor Ownership of and Commercial Rights in Derived Outputs (HIGH)

**Where:** License Agreement § 4.4; Quality Agreement § 1.3 (definition of "Derived Outputs"); License Agreement § 4.1; License Agreement § 7.2.

**Issue:** Section 4.4 provides:

> "Licensor owns all right, title and interest in and to the Platform and to all data, models, outputs and insights generated by the Platform, **other than Licensee Data**, and may use, reproduce, modify, commercialize and otherwise exploit the same for any purpose, **including to develop, train, improve and validate Licensor's prediction models and algorithms and to offer products and services to other customers**."

"Licensee Data" is defined (by cross-reference to Quality Agreement § 1.3) as "the raw genotypic and phenotypic data files uploaded by Licensee to the Platform." "Derived Outputs" (Quality Agreement § 1.3) are "the genomic estimated breeding values, predictions, selection indices, marker-trait association results and statistical or machine-learning models trained on Licensee Data that the Platform generates."

The structure is: Terask owns the inputs (Licensee Data). Mukourt owns the outputs (Derived Outputs) and can use them to train its models and serve other customers.

**Why it matters:** GEBVs and selection indices are derived from Terask's proprietary germplasm. While they are not the raw genotype data itself, they encode information about the predicted performance of Terask's specific breeding lines. If Mukourt uses these outputs to improve its prediction models, those improvements benefit all of Mukourt's customers — potentially including Terask's competitors. If Mukourt offers "products and services" to other customers using insights derived from Terask's data, competitive sensitivity is high.

The Quality Agreement's entire validation framework (accuracy testing, deviation management, CAPA) is designed to protect the integrity of Derived Outputs **for Terask's breeding decisions**. But nothing in the Quality Agreement restricts Mukourt's use of Derived Outputs for its own purposes or for other customers. There is no de-identification requirement, no aggregation threshold, and no prohibition on using Terask-specific model parameters or training-population structures to benefit other clients.

**Recommended fix:**
- Negotiate an amendment to § 4.4 to either: (a) give Terask ownership of Derived Outputs that are specific to its breeding lines (GEBVs, selection indices for its lines), with Mukourt retaining ownership only of generalized model improvements; or (b) at minimum, prohibit Mukourt from using Terask-specific Derived Outputs (i.e., outputs that identify or are attributable to Terask's specific lines) to train models offered to Terask's competitors.
- Add a requirement that any model training using Licensee Data or Derived Outputs be performed in a manner that does not allow reconstruction of Terask-specific information (a "no re-identification" or "differential privacy" standard).
- Clarify in the Quality Agreement that the validation and accuracy obligations apply equally whether the Derived Outputs are being generated for Terask or for Mukourt's own model training.

---

## Issue 4 – Overly Broad Exclusivity / Non-Compete (HIGH)

**Where:** License Agreement § 2.4; § 1.1 (definition of "Competing Product").

**Issue:** Section 2.4 prohibits Terask (and its Affiliates) from using, developing, or licensing any "Competing Product" during the Term **and for 24 months thereafter**. "Competing Product" is defined as "any software, software-as-a-service offering, analytical service or method, whether commercially available, developed internally or obtained from a third party, that performs or supports genomic prediction, marker-assisted selection or phenotype analysis of **any plant species anywhere in the world**."

**Why it matters:**
- **Wheat and canola:** Terask runs wheat and canola breeding programs (Recital B; Notice Letter § 1.3). The license covers only corn and soybean ("Licensed Crops"). Yet the non-compete prevents Terask from using *any* genomic prediction or marker-assisted selection tool for *any* plant species, including wheat and canola, for 24 months post-termination. If Terask exits the agreement, it cannot use alternative tools for its wheat and canola programs for two years.
- **Internal development:** The definition captures tools "developed internally." Terask cannot build its own genomic prediction capability, even for non-Licensed Crops, during the 24-month tail.
- **"Any plant species anywhere in the world":** This global, all-species scope is far broader than the license grant (corn and soybean, US and Canada only).

**Recommended fix:**
- Narrow "Competing Product" to tools used for the Licensed Crops (corn and soybean) in the Territory.
- Exclude internal development of tools for non-Licensed Crops.
- Reduce the post-term tail from 24 months to 12 months, or tie it to the actual Subscription Term rather than a fixed period.
- If Mukourt resists, at minimum carve out wheat and canola explicitly.

---

## Issue 5 – Asymmetric Assignment Rights (HIGH)

**Where:** License Agreement §§ 15.1, 15.2, 15.3.

**Issue:** Section 15.1 allows Mukourt to assign the agreement **without Terask's consent** to any Affiliate or successor/acquirer. Section 15.2 prohibits Terask from assigning without Mukourt's consent. Section 15.3 deems a Change of Control of Terask to be an assignment requiring Mukourt's consent, which may be withheld in its "sole discretion."

**Why it matters:** If Mukourt is acquired by a competitor of Terask (or by a private equity firm that strips services), Terask has no consent right and no termination right. Terask would be locked into a 5-year subscription (with auto-renewal) with a new owner it did not choose. Meanwhile, Terask's own corporate transactions (like the Pellworth merger) require Mukourt's consent, giving Mukourt leverage.

**Recommended fix:**
- Amend § 15.1 to require Terask's consent (not to be unreasonably withheld) for assignments to entities that are direct competitors of Terask in seed genetics.
- Alternatively, add a termination right for Terask if Mukourt assigns to a competitor.
- At minimum, ensure that the Pellworth merger consent request (Issue 1) is coupled with a negotiation of § 15.1 to restore some symmetry.

---

## Issue 6 – Deemed Acceptance Through Production Use (MODERATE-HIGH)

**Where:** SOW § 4.4.

**Issue:** Section 4.4 provides two deemed-acceptance triggers:
1. Failure to respond within the Acceptance Period (10 Business Days) plus 5 Business Days after a reminder.
2. **"Production use of a Deliverable for a Licensed Crop after Go-Live, other than for testing or Hypercare, shall also constitute acceptance of that Deliverable."**

**Why it matters:** The second trigger is particularly dangerous. Once Terask's breeders use the Platform in production (which is the entire point of the license), *all* Deliverables are deemed accepted. This could waive Terask's ability to later identify and raise defects in, e.g., the data migration (D-5), the integration (D-6), or the configuration (D-3). If a data migration error surfaces six months after Go-Live, Mukourt could argue the Deliverable was deemed accepted on the first day of production use.

**Recommended fix:**
- Negotiate to delete the production-use deemed acceptance trigger, or limit it to the specific Deliverable being used (e.g., production use of the Genomic Prediction Engine constitutes acceptance of D-3 configuration of that module only, not D-4, D-5, or D-6).
- Add a survival period: deemed acceptance does not apply to latent defects not reasonably discoverable through the Acceptance Period testing.
- Clarify that § 4.5 (acceptance does not waive warranty rights) also preserves rights under the Quality Agreement for Deviations that manifest after Go-Live.

---

## Issue 7 – Liability Cap Is Inadequate for Terask's Risk Profile (MODERATE-HIGH)

**Where:** License Agreement § 12.3; Side Letter § 3.1 (amending § 12.4(a)).

**Issue:** The aggregate liability cap is "Fees paid or payable in the twelve months preceding the claim" (§ 12.3). With an Annual License Fee of $640,000 and Implementation Fees of $285,000 (reduced to $235,000 by the Side Letter), the cap is approximately $640,000–$875,000 depending on timing.

As noted in Issue 2, the Side Letter further subjects Data Incidents to this cap (and to the indirect-damages exclusion), removing what was the most important uncapped category.

**Why it matters:** Terask's breeding programs represent decades of investment in proprietary germplasm. The downside of a platform failure, data breach, or quality deviation that causes Terask to make incorrect advancement decisions (e.g., advancing inferior lines, eliminating superior ones) could far exceed $875,000. A single wrong selection decision in a corn hybrid program can cost millions in lost revenue over the product's lifecycle.

**Recommended fix:**
- Seek to increase the cap to at least 2× or 3× annual fees (i.e., $1.28M–$1.92M), or to a fixed dollar amount reflecting the commercial value of the data at risk.
- Ensure the cap does not apply to: (a) Data Incidents caused by Licensor's failure to meet Exhibit C requirements; (b) breach of the exclusivity in § 2.4 (if Terask is the non-breaching party and Mukourt's breach causes Terask to lose the benefit of the license); (c) indemnification obligations (§ 12.4(b) already carves these out — confirm this survives the Side Letter amendment).
- Pair with adequate insurance (see Issue 12).

---

## Issue 8 – Terask Not an Additional Insured on TEO or Cyber Policies (MODERATE-HIGH)

**Where:** Mukourt Certificate of Insurance § 4.1 (Summary Table); § 5.2; License Agreement § 14.1.

**Issue:** The Summary Table shows "Addl. Insd.: N" for both the Technology E&O policy (Insurer D) and the Cyber Liability policy (Insurer E). Only the CGL, Auto, and Umbrella policies (all Insurer A) provide additional insured status for Terask.

Section 5.2 of the certificate confirms: "Terask Seed Genetics, Inc., its Affiliates, and their respective officers, directors and employees are included as additional insureds under the Commercial General Liability, Automobile Liability and Umbrella Liability policies."

**Why it matters:** If a third party sues Terask alleging that the Platform (or Mukourt's processing of Terask's data) caused harm, Terask would look to Mukourt's TEO or cyber policy for defense and indemnity. But Terask is not an additional insured on those policies. Terask's only recourse is the contractual indemnification in License Agreement § 11.1, which requires Terask to pursue Mukourt directly and then rely on Mukourt's insurance. If Mukourt is insolvent or its insurer denies coverage, Terask bears the loss.

**Recommended fix:**
- Request that Mukourt add Terask (and its Affiliates, officers, directors, and employees) as additional insureds on the TEO and Cyber policies, or at minimum on the Cyber policy given the sensitivity of the data.
- If Mukourt resists, require that the policies name Terask as a "loss payee" or provide that Mukourt will not settle or modify the policies without Terask's consent.
- Confirm that the indemnification in § 11.1 is backed by the insurance (i.e., that the insurance covers the types of claims that would trigger indemnification).

---

## Issue 9 – Cyber Policy Sublimit for Extortion (MODERATE)

**Where:** Mukourt Certificate of Insurance § 4.7.3.

**Issue:** "Cyber extortion is subject to a sublimit of $2,500,000. That sublimit is part of, and not in addition to, the aggregate limit."

**Why it matters:** Ransomware is one of the most common cyber threats to hosted platforms. If Mukourt's platform is hit with ransomware and Terask's data is encrypted or held for ransom, the maximum the cyber policy will pay for extortion-related costs (negotiation, payment, associated response) is $2.5M, not the full $5M. Given that the policy also has a $100,000 retention (§ 4.7.6) and defense costs erode the limit (§ 4.7.7), the effective coverage for a ransomware event could be substantially less than $2.5M.

**Recommended fix:**
- Request that Mukourt increase the cyber extortion sublimit to the full $5M, or add a separate ransomware endorsement.
- Confirm that "breach response costs" (insuring agreement (d) in § 4.7.2) are not subject to the extortion sublimit and remain at the full $5M.
- Verify that the policy covers Terask as a "data subject" or "whose data was compromised" for first-party costs (forensics, notification, credit monitoring) even though Terask is not an additional insured.

---

## Issue 10 – TEO Policy Retention and Defense Costs Within Limit (MODERATE)

**Where:** Mukourt Certificate of Insurance §§ 4.6.4, 4.6.5.

**Issue:** The TEO policy has a $50,000 per-claim retention, and "defense costs are within the limit of liability."

**Why it matters:** In a typical IP infringement defense (the most likely TEO claim scenario under § 11.1(a) of the License Agreement), defense costs can consume a large portion of the $5M limit before any indemnity is paid. If defense costs reach $3M, only $2M remains for damages (minus the $50K retention). For a high-stakes IP case involving genomic prediction algorithms, this could be insufficient.

**Recommended fix:**
- Request a "defense outside the limits" endorsement, or at minimum confirm that the $5M limit is adequate for the types of claims likely to arise under this agreement.
- Confirm that the retention does not apply to claims where Mukourt is indemnifying Terask under § 11.1 (i.e., that Terask is not responsible for the retention).

---

## Issue 11 – Auto-Renewal for 5-Year Terms (MODERATE)

**Where:** License Agreement § 13.2; SOW § 5.1.

**Issue:** The Subscription Term is 5 years (SOW § 5.1: "five (5) years from the Software License Agreement Effective Date," i.e., through March 1, 2031). Upon expiration, the agreement "shall renew automatically for successive renewal terms, each equal in length to the Subscription Term" (License Agreement § 13.2), unless either party gives 60 days' notice of non-renewal.

**Why it matters:** Terask is locked in for 5-year blocks. The non-renewal notice deadline for the initial term is approximately December 31, 2030 (60 days before March 1, 2031). If Terask misses this deadline, it is committed for another 5 years (through 2036) plus the 24-month exclusivity tail (through 2038). There is no price protection for renewal terms — § 13.2 states the Annual License Fee "shall apply during each Renewal Term unless the Parties agree otherwise," but this could be read as the fee remaining flat or as Mukourt reserving the right to increase it (the language is ambiguous).

**Recommended fix:**
- Calendar the non-renewal notice deadline (60 days before each term end) with multiple reminders.
- Negotiate a price cap or escalation formula for renewal terms (e.g., CPI-linked, not to exceed 3% per year).
- Consider negotiating a right to reduce scope (e.g., drop soybean) at renewal without terminating the entire agreement.

---

## Issue 12 – Insurance Policy Renewal and Continuity (MODERATE)

**Where:** Mukourt Certificate of Insurance §§ 4.1 (policy periods), Schedule C § C.4; transmittal letter; License Agreement § 14.1.

**Issue:** All listed policies expire March 1, 2027. The transmittal letter states: "We will issue a renewal certificate to you at that time in the ordinary course." The Agreement requires coverage "during the Term and for at least one (1) year thereafter" (§ 14.1) — the Term is at least 5 years.

**Why it matters:** If Mukourt's policies lapse or are not renewed on equivalent terms, Terask has a gap in the insurance backing the indemnification and liability provisions. The TEO and Cyber policies are claims-made, meaning a claim must be both made and reported during the policy period (or extended reporting period). If the policy is not renewed and Mukourt does not purchase an extended reporting period (available for up to 36 months per §§ 4.6.7 and 4.7.9), claims arising from acts during the original policy period but reported after expiration would not be covered.

**Recommended fix:**
- Require Mukourt to provide the renewal certificate at least 30 days before the March 1, 2027 expiration (consistent with § 14.2's 30-day notice of cancellation or material reduction).
- Confirm that the renewal policies maintain the same retroactive dates (TEO: June 1, 2019; Cyber: full prior acts) so there is no gap in coverage for prior acts.
- If the agreement is still in effect at renewal, confirm that the extended reporting period provision is triggered automatically upon non-renewal, or that Mukourt is obligated to purchase it.

---

## Issue 13 – Side Letter Execution Status Unclear (MODERATE – CANNOT RESOLVE FROM DOCUMENTS ALONE)

**Where:** Side Letter signature blocks; Notice Letter § 1 (recital referencing "the side letter dated May 18, 2026").

**Issue:** The Side Letter in the folder shows Mukourt's signature (Daniel R. Okafor, May 18, 2026) but Terask's signature block is blank. The Side Letter states it becomes binding "Once countersigned by Licensee." However, the Notice Letter (Nov. 30, 2026) refers to the Side Letter as part of the operative agreement, and Terask's conduct (requesting the Credit Invoice, referencing the Side Letter in formal notice) suggests it was in effect.

**Why it matters:** If the Side Letter was never validly executed by Terask, then:
- The § 12.4(a) amendment (Data Incident carve-out) is not in effect, and Terask retains uncapped liability for all Section 9 breaches.
- The $50,000 Implementation Credit has no contractual basis.
- Mukourt could argue the Side Letter is a binding offer that Terask accepted by conduct (the Notice Letter reference), or that Terask's reference to it in the Notice Letter constitutes ratification.

**Recommended fix:**
- **Flag for partner:** Confirm with Terask's deal team whether a fully executed copy of the Side Letter exists. If it does, obtain it for the file. If it does not, assess whether Terask's conduct (Notice Letter reference, acceptance of the Credit Invoice) constitutes acceptance by performance under Delaware law.
- Regardless of execution status, the substantive issues in Issue 2 (Data Incident carve-out) and Issue 7 (liability cap) should be addressed in any renegotiation.

---

## Issue 14 – License Scope Limited to "Internal" Activities (MODERATE)

**Where:** License Agreement § 2.1.

**Issue:** The license grant is for "Licensee's internal breeding, research and product development activities."

**Why it matters:** If Terask ever wishes to (a) offer genomic selection services to its seed customers, (b) use the Platform in a joint venture or collaboration with another company, (c) provide Platform outputs to a contract breeding partner, or (d) use the Platform to support a customer-specific breeding program, these may fall outside "internal" activities. The restriction could be read to prohibit any use that benefits a third party, even if Terask retains ownership of the output.

**Recommended fix:**
- Clarify that "internal" includes activities performed for Terask's customers as part of Terask's seed business (e.g., custom breeding programs for contract growers).
- Alternatively, expand the license to cover "business" activities rather than "internal" activities.
- At minimum, add a carve-out for Terask's Affiliates (which § 2.2 already permits to access the Platform, but § 2.1's "internal" limitation could be read to restrict what they can do with it).

---

## Issue 15 – SOW Assumptions and Data Volume Risk (MODERATE)

**Where:** SOW § 9(a); Email Thread, Message 7 § 7.6.

**Issue:** The Implementation Fees are based on the assumption that corn data does not exceed ~1.2 million genotyped samples and 85,000 field trial plots per year, and soybean data does not exceed ~650,000 samples and 60,000 plots per year. The email thread records that "Terask's lab team gave **preliminary** volumes that fall within the assumptions."

**Why it matters:** If final data volumes exceed the assumptions, either party can request a change order (§ 9). Mukourt could use this to increase Implementation Fees or extend timelines. Because the volumes were only "preliminary" at kickoff, there is a risk that the full historical data (7 years for corn, 6 years for soybean) exceeds the assumed per-year volumes when aggregated.

**Recommended fix:**
- Before the data migration plan (D-4) is finalized, have Terask's lab team confirm exact record counts against the § 9(a) assumptions.
- If volumes are close to the threshold, negotiate a buffer (e.g., assumptions apply up to 110% of stated volumes without triggering a change order).
- Document the confirmed volumes in the Discovery Report (D-2) so they become part of the accepted baseline.

---

## Issue 16 – Reference Dataset Deadline and Schedule Slippage (MODERATE)

**Where:** Quality Agreement § 5.2 (60-day deadline); Side Letter § 4.1 (M2 still in Acceptance Period as of May 18); Email Thread, Message 7 § 7.9 (target sign-off April 24).

**Issue:** The Quality Agreement requires the parties to agree on Reference Datasets within 60 days of the Effective Date (by May 1, 2026). The email thread shows the parties targeted April 24 sign-off. The Side Letter (May 18) indicates M2 (Discovery Report, target May 1) was still in its Acceptance Period, suggesting schedule slippage. There is no document in the folder confirming that Reference Datasets were actually agreed by May 1.

**Why it matters:** Without agreed Reference Datasets, the pre-Go-Live Accuracy Tests (Quality Agreement § 5.5(a)) cannot be performed, which blocks Milestones M5 (Corn Production Readiness, target Sept. 4) and M6 (Soybean Production Readiness, target Oct. 2). This cascades to delay Go-Live and Hypercare (M7, target Nov. 6). If the delay is attributable to Mukourt, Terask may have a claim for schedule extension under SOW § 3.4, but the fixed Milestone dates in § 3.2 do not automatically adjust.

**Recommended fix:**
- Confirm whether Reference Datasets were agreed in writing (as required by Quality Agreement § 5.2 and § 8.1). If not, escalate immediately.
- If the schedule has slipped, document the cause and whether it triggers a change order under SOW § 10 or a schedule adjustment under SOW § 3.4.
- Assess whether the slippage affects the Subscription Term start (it should not, per SOW § 5.4, but confirm that Terask is not paying the Annual License Fee for a period in which the Platform is not yet validated).

---

## Issue 17 – Service Credits Are Modest Relative to Platform Criticality (MODERATE)

**Where:** License Agreement Exhibit B § 2; § 3.5.

**Issue:** The maximum service credit for a month in which availability falls below 95% is 30% of 1/12 of the Annual License Fee = 30% × $53,333 = $16,000. For the more likely scenario of availability between 99.0% and 99.5%, the credit is only 5% × $53,333 = $2,667 per month.

**Why it matters:** The Platform supports Terask's active breeding decisions. A 0.5% availability failure in a 30-day month is approximately 3.6 hours of downtime. If that downtime occurs during a critical selection window (e.g., just before an advancement decision deadline), the practical impact on Terask's breeding program could be significant, but the service credit would be only $2,667. The credits are a remedy for the SLA failure but do not compensate for the business impact.

**Recommended fix:**
- Negotiate higher service credit percentages (e.g., 10% for the first tier, 25% for the second, 50% for the third, 100% for the fourth).
- Add a "critical period" multiplier: if downtime occurs during a period designated by Terask as critical (e.g., the 2 weeks before a major advancement decision), the service credit is doubled.
- Clarify that service credits are the exclusive remedy for SLA failures only to the extent they are actually paid; if Mukourt fails to apply credits, the failure to meet SLAs remains a breach potentially supporting termination under § 13.4.

---

## Issue 18 – Data Export Format "Reasonably Agreed" (MODERATE)

**Where:** License Agreement § 4.5.

**Issue:** Upon termination, Terask must request export within 30 days, and Mukourt shall make data available "in a commonly used, machine-readable format **reasonably agreed by the Parties**."

**Why it matters:** The "reasonably agreed" standard introduces a negotiation point at the worst possible time (post-termination). If Mukourt proposes a format that is technically machine-readable but not compatible with Terask's replacement systems (e.g., a proprietary API format rather than standard VCF/CSV), Terask would need to negotiate or litigate. Given the 60-day deletion clock in § 4.6 (which starts after the export period), delay in agreeing on format could compress Terask's window to actually extract and validate the data.

**Recommended fix:**
- Pre-agree the export format now, while the relationship is cooperative. Specify in an amendment or side letter that the export format shall be VCF for genotype data, CSV for phenotype data, and a documented pedigree format, consistent with Schedule 2 of the Quality Agreement.
- Shorten the post-termination export request window from 30 days to 60 days (to give Terask more time to plan), or make the export automatic upon termination without requiring a request.

---

## Issue 19 – No Termination Right for Terask if Mukourt's Quality Performance Degrades (MODERATE)

**Where:** Quality Agreement §§ 5, 6, 7; License Agreement § 13.3 (termination for cause requires material breach + 30-day cure).

**Issue:** The Quality Agreement establishes detailed validation, accuracy testing, and deviation management processes. However, there is no explicit right for Terask to terminate the License Agreement if Mukourt repeatedly fails to meet the Acceptance Criteria in Schedule 1 or if Critical Deviations recur. Termination for cause (§ 13.3) requires a "material breach" — and one could argue that individual Deviations, even Critical ones, are addressed through the CAPA process (§ 7.3) rather than constituting a breach of the License Agreement.

The only performance-based termination right is § 13.4 (repeated Service Level failures), which addresses availability, not analytical accuracy.

**Why it matters:** If the Platform's prediction accuracy degrades below the Schedule 1 thresholds (e.g., corn predictive ability drops below 0.35) and Mukourt repeatedly fails to correct the issue through CAPA, Terask may be stuck in a 5-year subscription paying $640,000/year for a platform that is not performing to the agreed standard. The Quality Agreement's remedies (CAPA, regeneration of outputs under § 7.4) are corrective, not terminative.

**Recommended fix:**
- Add a termination right in the Quality Agreement (or as an amendment to the License Agreement) if: (a) a Critical Deviation is not resolved within 60 days of identification; or (b) the Platform fails to meet the analytical performance Acceptance Criteria for two consecutive quarterly Accuracy Test cycles; or (c) three or more Critical Deviations with the same root cause occur in any 12-month period.
- Make such termination a "termination for convenience" equivalent, with a pro-rata refund of prepaid Fees.

---

## Issue 20 – SOW Expense Cap and Rate Escalation (LOW-MODERATE)

**Where:** SOW §§ 6.4, 6.5.

**Issue:** The expense cap is $30,000 (SOW § 6.4). The first status report shows $4,612 in expenses for the initial kickoff trip alone (Email Thread, Message 9 § 9.6). With multiple on-site workshops planned (corn, soybean, genotyping lab, and potential additional visits), the $30,000 cap could be reached before the implementation is complete. Additionally, the professional services rates are fixed only for the first 2 years (through March 1, 2028); after that, they can increase.

**Why it matters:** If the expense cap is reached, Mukourt would need Terask's "prior written approval" for additional expenses. This creates a friction point during implementation. The rate escalation after 2 years is less concerning (the SOW should be complete by then) but could matter if the schedule slips.

**Recommended fix:**
- Monitor the expense tracker (referenced in Email Thread, Message 6) against the $30,000 cap.
- If the cap is likely to be exceeded, negotiate an increase before it is hit rather than dealing with individual approval requests.
- Confirm that the 2-year rate fix covers all anticipated change orders.

---

## Issue 21 – Confidentiality Period for Licensee Data (LOW-MODERATE)

**Where:** License Agreement § 9.11.

**Issue:** Section 9.11 provides that confidentiality obligations continue for 5 years post-term, "except that obligations with respect to trade secrets and Licensee Data shall continue for so long as such information remains a trade secret or remains in the Receiving Party's possession or control, respectively."

**Why it matters:** The "possession or control" standard for Licensee Data is favorable — it means Mukourt's confidentiality obligations regarding Terask's data last as long as Mukourt retains any copy, even after the 5-year general period. However, § 4.6 requires Mukourt to delete all Licensee Data within 60 days post-export (subject to routine backups). Once deleted, Mukourt no longer has the data "in its possession or control," and the confidentiality obligation for that data would end. The practical risk is in the backup exception: backups "not readily accessible" remain "subject to Section 9 until deleted in the ordinary course." If Mukourt's backup rotation is, say, 90 days, then data in backups could be retained for up to 90 days post-deletion, during which the confidentiality obligation persists. This is acceptable but worth confirming.

**Recommended fix:**
- Confirm Mukourt's backup retention and deletion cycle. Ensure that the "ordinary course" deletion of backups does not extend beyond 90 days.
- Consider adding a requirement that Mukortal certify (in the § 4.6 deletion certificate) that all backups containing Licensee Data have been purged.

---

## Issue 22 – Warranty Disclaimer for Breeding Outcomes (LOW – AWARENESS)

**Where:** License Agreement § 10.7 (last sentence).

**Issue:** "LICENSOR DOES NOT WARRANT THAT ANY PREDICTION GENERATED BY THE PLATFORM WILL RESULT IN ANY PARTICULAR GENETIC GAIN, YIELD OR COMMERCIAL OUTCOME."

**Why it matters:** This is standard for a decision-support tool and is consistent with § 8.5 (Terask acknowledges it remains responsible for its own breeding decisions). However, it means that if Terask advances lines based on the Platform's GEBVs and those lines underperform in the field, Terask has no warranty claim against Mukourt — only a Quality Agreement claim if the Platform failed to meet the Schedule 1 accuracy thresholds. The practical protection is the accuracy testing framework, not a warranty of outcome.

**Recommended fix:**
- No change needed to the disclaimer itself. Ensure that the Quality Agreement's accuracy thresholds (Schedule 1) are set at levels that provide meaningful protection (the 0.35 correlation for corn and 0.30 for soybean should be validated against Terask's historical performance during the Reference Dataset selection process).
- Confirm that the § 10.6 remedy (termination + refund for material nonconformity) is available if the Platform consistently fails to meet Schedule 1 thresholds, even though individual predictions are disclaimed.

---

## Issue 23 – Notice Letter Does Not Address Mukourt's Right to Terminate for Change of Control (LOW – AWARENESS)

**Where:** Notice Letter §§ 1, 10; License Agreement § 15.3.

**Issue:** The Notice Letter is carefully drafted to inform Mukourt of the merger and update notice details, but it does not:
- Request consent under § 15.3 (see Issue 1).
- Address what happens if Mukourt withholds consent.
- Confirm that the merger does not constitute a "breach" of any provision (e.g., the "internal" use restriction in § 2.1, if Pellworth's other business units could be seen as using the Platform).

The letter's tone is collaborative ("We value our relationship with Mukourt"), which is appropriate, but it may undersell the legal significance of the § 15.3 consent requirement.

**Why it matters:** If Mukourt interprets the Notice Letter as sufficient (i.e., that notification equals consent), and then later asserts that Terask breached § 15.3 by closing without consent, Terask would be in a difficult position. The letter's § 10 ("Nothing in this letter amends the Agreement") cuts both ways — it preserves Terask's rights but also means the letter does not constitute a consent request.

**Recommended fix:**
- Send a separate, explicit consent request under § 15.3 (see Issue 1). Do not rely on the Notice Letter to serve this function.
- In the consent request, address potential Mukourt concerns: confirm that Terask's corporate structure, operations, and data security posture remain unchanged; confirm that Pellworth will be bound by the confidentiality provisions; offer to execute a joinder or acknowledgment if Mukourt requires one.

---

## Items Flagged as Unresolvable from the Documents Alone

| # | Item | Why It Can't Be Resolved |
|---|---|---|
| A | Whether the Side Letter was validly executed by Terask | The folder contains a version with Terask's signature block blank, but the Notice Letter references it as operative. Need to confirm with Terask's deal team whether a signed copy exists. |
| B | Whether Reference Datasets were agreed by the May 1, 2026 deadline | No document in the folder confirms agreement. The Side Letter (May 18) suggests schedule slippage but does not address this specifically. |
| C | Whether the M2 Discovery Report was ultimately accepted | The Side Letter says it was "within its Acceptance Period" as of May 18. No subsequent document confirms acceptance or rejection. |
| D | Current status of Milestones M3–M7 | The most recent project document is the Side Letter (May 18) and the Notice Letter (Nov. 30). There is a 6-month gap with no status reports in the folder. |
| E | Whether Mukourt has responded to the Notice Letter | The Notice Letter requests acknowledgment (Annex A), but no response from Mukourt is in the folder. |
| F | Whether the Annual License Fee for Year 2 (due March 2, 2027) has been invoiced or is in dispute | No invoice or payment record is in the folder. |

---

## Priority Action Items

1. **Immediately:** Send formal § 15.3 consent request re: Pellworth merger (Issue 1).
2. **Before Closing (Jan. 15, 2027):** Confirm Side Letter execution status (Issue 13); if in effect, begin negotiation to restore or modify the Data Incident carve-out (Issue 2).
3. **Near-term:** Negotiate amendments to § 4.4 (Derived Outputs ownership, Issue 3) and § 2.4 (exclusivity scope, Issue 4) — ideally as part of the consent negotiation in Item 1, where Terask has maximum leverage.
4. **Before next Steering Committee:** Confirm Reference Dataset status and overall project schedule (Issues 16, D above).
5. **Calendar:** Non-renewal notice deadline (~Dec. 31, 2030 for initial term); insurance renewal (March 1, 2027); expense cap monitoring.