# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Terask Seed Genetics, Inc. / Mukourt Genomics Software, LLC – Software License Agreement: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all seven documents in the matter folder. I identify ten issues ranging from critical (requiring immediate action) to moderate (requiring negotiation or monitoring). The three most urgent are: (1) Terask's pending merger with Pellworth Agronomics constitutes a Change of Control requiring Mukourt's prior written consent under Section 15.3 of the License Agreement, which has not been sought or obtained; (2) the May 18, 2026 side letter amends the liability cap to remove Data Incidents from the uncapped category, significantly limiting Terask's recovery in a data breach; and (3) Section 4.4 of the License Agreement vests ownership of all Derived Outputs (genomic estimated breeding values, predictions, selection indices) in Mukourt, which may use them to train models and serve Terask's competitors.

---

## Issue 1: Pending Merger Triggers Change of Control Consent Requirement (CRITICAL – IMMEDIATE ACTION)

**Where:** License Agreement § 1.1 (definition of "Change of Control"), § 15.3; Terask Notice Letter § 1.1–1.2, § 10.

**Facts:** The Terask Notice Letter (Nov. 30, 2026) discloses that Terask entered a Merger Agreement with Pellworth Agronomics, Inc. on Nov. 24, 2026, under which Merger Sub will merge with and into Terask, with Terask surviving as a wholly owned subsidiary of Pellworth. Anticipated Closing Date is January 15, 2027. Section 1.1 of the License Agreement defines "Change of Control" to include "any merger, consolidation, share exchange or other business combination involving that Party, whether or not that Party is the surviving entity." Section 15.3 provides that any Change of Control of Licensee "shall be deemed an assignment of this Agreement by Licensee requiring Licensor's prior written consent, which Licensor may grant or withhold in its sole discretion." If it occurs without consent, "Licensor may terminate this Agreement upon ten (10) days' written notice to Licensee."

**Why it matters:** The Notice Letter informs Mukourt of the transaction but does not request consent under § 15.3. Section 10 of the Notice Letter expressly states it does not amend the Agreement except for notice details. If the Merger closes on January 15, 2027 without Mukourt's prior written consent, Mukourt holds an unqualified right to terminate the entire Agreement (including the Quality Agreement and SOW) on ten days' notice. This would strand Terask mid-implementation (Milestone M7 – Hypercare completion – is targeted for November 6, 2026, but the SOW may not be fully complete by closing), forfeit its position under the Quality Agreement, and potentially trigger the 24-month exclusivity tail in § 2.4.

**Recommended fix:** Immediately send a supplemental letter to Mukourt (i) expressly identifying the Merger as a Change of Control under § 15.3, (ii) requesting Mukourt's prior written consent to the transaction, and (iii) proposing that consent be conditioned only on Terask's continued compliance with the Agreement (e.g., no change to Licensed Crops, Territory, or Authorized User count). If Mukourt withholds consent or imposes onerous conditions, evaluate whether to (a) seek a waiver as part of a broader commercial negotiation (e.g., offering a fee increase or extended term in exchange for consent), or (b) assess the business impact of a post-closing termination. Do not allow the Merger to close without resolving this issue.

**Flag:** We cannot determine from the documents whether Mukourt has informally signaled consent or objection. The Notice Letter requests only an acknowledgment of receipt (Annex A), not consent. Recommend confirming Mukourt's position before January 15, 2027.

---

## Issue 2: Side Letter Removes Data Incidents from Uncapped Liability (CRITICAL)

**Where:** Side Letter § 1.1 (definition of "Data Incident"), § 3.1 (amendment to Agreement § 12.4(a)); License Agreement §§ 12.1, 12.2, 12.3, 12.4.

**Facts:** Original § 12.4(a) provided that the liability cap in § 12.3 (12 months of Fees, approximately $640,000 plus any Implementation Fees paid in that period) does not apply to "breach of Section 9 (Confidentiality and Data Security)." The Side Letter amends § 12.4(a) to read: "breach of Section 9 (Confidentiality and Data Security), **other than a Data Incident**." "Data Incident" is defined as "any unauthorized access to, use, disclosure, alteration or loss of Licensee Data, howsoever caused" (Side Letter § 1.1). The amendment applies to claims first asserted on or after the Letter Effective Date (Side Letter § 3.4).

**Why it matters:** A data breach of Terask's proprietary genomic data (genotype calls, pedigree files, field trial observations) is the most likely and most damaging type of Section 9 breach. After the amendment, Terask's recovery for such an incident is:
- Capped at 12 months of Fees (~$640,000 + Implementation Fees);
- Limited to "direct damages" as defined in § 12.2 (remediation costs, data restoration, replacement services);
- Excluded of all indirect, consequential, and lost-profits damages under § 12.1;
- Subject to the $100,000 per-claim retention on Mukourt's cyber policy (Certificate of Insurance § 4.7.6).

For a seed company whose competitive advantage depends on the confidentiality of its germplasm data and breeding pipelines, a cap of ~$640,000 for a data breach is grossly inadequate. The cost of a single serious breach (forensics, notification, regulatory response, loss of trade-secret value, competitive harm) could exceed this by orders of magnitude. The "howsoever caused" language in the Data Incident definition means even a breach caused by Mukourt's gross negligence is capped (because § 12.4(c) for gross negligence/willful misconduct still applies, but the practical effect is that the uncapped treatment for Section 9 breaches is gutted for the most common scenario).

**Recommended fix:** Negotiate a restoration of the original § 12.4(a) language, or at minimum: (a) raise the cap for Data Incidents to a multiple of annual fees (e.g., 3× or 5×); (b) exclude from the cap any Data Incident caused by Licensor's gross negligence or willful misconduct (this is partially preserved by § 12.4(c), but the interaction with the "howsoever caused" definition should be clarified); (c) require Mukourt's cyber insurance to name Terask as additional insured (currently it does not – see Issue 8); and (d) add a specific obligation for Mukourt to maintain cyber insurance with a retention no greater than $25,000. If Mukourt refuses, consider whether the $50,000 Implementation Credit (which is the apparent quid pro quo for this amendment) is adequate consideration for the risk transfer, and whether Terask should price its own cyber insurance accordingly.

**Flag:** The Side Letter's Terask signature block is blank in the document provided (see Issue 9). If the Side Letter was not properly countersigned, the amendment may not be effective. However, the Notice Letter references the Agreement "as amended, including by the side letter," suggesting Terask has treated it as binding. We need the fully executed copy.

---

## Issue 3: Mukourt Owns Derived Outputs and May Use Them to Serve Competitors (CRITICAL – COMPETITIVE RISK)

**Where:** License Agreement § 4.4 (Platform Data); Quality Agreement § 1.3 (definition of "Derived Outputs"); License Agreement § 7.2 (Licensee IP).

**Facts:** Section 4.4 provides: "Licensor owns all right, title and interest in and to the Platform and to all data, models, outputs and insights generated by the Platform, **other than Licensee Data**, and may use, reproduce, modify, commercialize and otherwise exploit the same for any purpose, **including to develop, train, improve and validate Licensor's prediction models and algorithms and to offer products and services to other customers**."

"Licensee Data" is defined in Quality Agreement § 1.3 as "the raw genotypic and phenotypic data files uploaded by Licensee to the Platform, including marker genotype calls, sequencing-derived variant files, pedigree files, field trial observations and trait measurements." "Derived Outputs" (Quality Agreement § 1.3) are "the genomic estimated breeding values, predictions, selection indices, marker-trait association results and statistical or machine-learning models trained on Licensee Data that the Platform generates in the course of processing Licensee Data."

Derived Outputs are not "Licensee Data" (they are generated, not uploaded). Therefore, under § 4.4, Mukourt owns them and may use them to train its models and serve other customers.

Section 7.2 protects Terask's ownership of "its germplasm, plant varieties, breeding lines, hybrids, inbreds, breeding methods and Licensee Data, and all varieties and lines developed by Licensee using the Platform." But this does not address the predictions, GEBVs, and selection indices themselves, which Mukourt can reuse.

**Why it matters:** Terask is feeding its proprietary training populations (breeding cycles 2019–2025 for corn, 2020–2025 for soybean) into a platform where the outputs belong to Mukourt. Mukourt can:
- Use Terask's GEBVs and prediction models to improve its platform for other seed companies;
- Offer genomic prediction services to Terask's direct competitors using models trained on or validated against Terask's data;
- Retain this right indefinitely (the ownership grant in § 4.4 is not limited to the Term).

For a company whose business model depends on the secrecy and exclusivity of its genomic predictions, this is an existential competitive risk. The logical segregation requirement in § 4.3(b) addresses raw data, not the trained models or outputs derived from it.

**Recommended fix:** Negotiate a material revision to § 4.4:
- Carve out Derived Outputs generated specifically for Licensee from Mukourt's ownership, or at minimum restrict Mukourt's use of such outputs to improving the Platform for Licensee's benefit only;
- Add a covenant that Mukourt will not use Licensee-specific Derived Outputs, training data, or model configurations to provide services to any entity that is a competitor of Licensee in the seed or plant breeding industry;
- Clarify that the "models trained on Licensee Data" referenced in the Derived Outputs definition are Licensee-specific model instances that cannot be transferred to other customers;
- If Mukourt resists full ownership transfer, require that any use of Licensee Data to train general models be done only in anonymized/aggregated form that does not permit reconstruction of Licensee-specific predictions.

**Flag:** This is likely the most commercially sensitive issue in the agreement. Mukourt will resist because its business model depends on cross-customer model improvement. Terask should assess whether it can accept this risk given the 5-year lock-in, or whether it needs contractual protections as a condition of continuing the relationship.

---

## Issue 4: Exclusivity Restriction Extends to Non-Licensed Crops (MAJOR)

**Where:** License Agreement § 1.1 (definition of "Competing Product"), § 2.1 (license scope), § 2.4 (exclusivity), Recital B.

**Facts:** The license covers only "Licensed Crops" (defined as corn and soybean) in the Territory (U.S. and Canada). Terask also operates wheat and canola breeding programs (Recital B). However, "Competing Product" is defined as "any software, software-as-a-service offering, analytical service or method, whether commercially available, developed internally or obtained from a third party, that performs or supports genomic prediction, marker-assisted selection or phenotype analysis **of any plant species anywhere in the world**." Section 2.4 prohibits Terask (and its Affiliates) from licensing, using, developing, or commissioning any Competing Product during the Term and for 24 months thereafter.

**Why it matters:** Terask is contractually barred from using any genomic prediction or MAS software for its wheat and canola programs – crops that are not licensed, for which Terask pays no fee, and which Mukourt provides no service. The restriction also covers internally developed tools ("developed internally"), meaning Terask cannot build its own genomic selection pipeline for wheat or canola without breaching the Agreement. The 24-month post-termination tail extends this restriction well beyond the commercial relationship.

**Recommended fix:** Amend § 2.4 to limit the exclusivity to the Licensed Crops (corn and soybean) in the Territory. Alternatively, if Mukourt insists on a broader restriction, negotiate: (a) a carve-out for internally developed tools; (b) a carve-out for crops not covered by the license; (c) a reduction of the post-termination tail from 24 months to 12 months; and (d) a most-favored-customer provision if Mukourt later licenses the Platform for wheat or canola.

---

## Issue 5: Asymmetric Assignment Rights (MAJOR)

**Where:** License Agreement §§ 15.1, 15.2, 15.3.

**Facts:** Section 15.1 permits Mukourt to assign the Agreement without Terask's consent to any Affiliate or successor/acquirer. Section 15.2 prohibits Terask from assigning without Mukourt's consent. Section 15.3 deems any Change of Control of Terask to be an assignment requiring Mukourt's consent in its "sole discretion."

**Why it matters:** Mukourt can sell the business (or be acquired) and transfer the Agreement to a competitor of Terask, a less capable provider, or an entity with different security practices, without Terask's approval. Terask has no consent right and no termination right in response. Combined with Issue 1 (the pending Pellworth merger), Terask is in a structurally weaker negotiating position: it needs Mukourt's consent for its own change of control, but Mukourt can change control freely.

**Recommended fix:** Amend § 15.1 to require that any assignee (a) be of comparable financial and technical capability, (b) assume all obligations under the Agreement including data security and confidentiality, and (c) not be a direct competitor of Licensee in the seed or plant breeding industry. Add a termination right for Terask if Mukourt assigns to a competitor. If Mukourt resists, at minimum require 30 days' prior notice (currently only post-hoc notice within 30 days after the effective date) and a right to terminate without penalty if the assignee is a competitor.

---

## Issue 6: Five-Year Subscription Term with Automatic Renewal (MODERATE)

**Where:** SOW § 5.1 (Subscription Term = 5 years); License Agreement § 13.2 (automatic renewal for successive terms equal to the Subscription Term, i.e., 5 years each, unless 60 days' non-renewal notice).

**Facts:** The initial subscription runs from March 2, 2026 to March 2, 2031. It then auto-renews for successive 5-year terms unless either party gives 60 days' notice of non-renewal.

**Why it matters:** Terask is locked in for a minimum of 5 years ($3.2 million in Annual License Fees) with the possibility of indefinite 5-year renewals. The 60-day notice window is short and easy to miss. Combined with the broad exclusivity (Issue 4) and the Derived Outputs ownership issue (Issue 3), the long term amplifies Terask's exposure. If the Platform underperforms or Mukourt's practices become unacceptable, Terask's earliest exit is March 2, 2031 (or the start of any renewal term, with 60 days' prior notice).

**Recommended fix:** (a) Calendar the non-renewal notice deadline (60 days before each term end) and assign ownership to a specific individual; (b) negotiate a right to terminate for convenience on 12 months' notice after the second year, with a pro-rata refund of prepaid fees; (c) add a termination right if Mukourt's Platform fails to meet a defined minimum predictive ability threshold for two consecutive quarters (building on the Quality Agreement's Acceptance Criteria in Schedule 1); (d) consider whether the 5-year term is justified given that the Platform is still in implementation.

---

## Issue 7: Subscription Term Starts Before Implementation Complete (MODERATE)

**Where:** SOW § 5.4; License Agreement § 6.1; SOW § 3.2 (Milestone dates).

**Facts:** The Subscription Term begins on the Effective Date (March 2, 2026). The first Annual License Fee of $640,000 was invoiced on that date. However, the Platform will not be in production for corn until at least September 4, 2026 (M5) and for soybean until at least October 2, 2026 (M6). Hypercare completes November 6, 2026 (M7). Terask is therefore paying the full annual fee for approximately 6–7 months before the Platform is in production.

**Why it matters:** Terask is paying $640,000 for a year of service but will not have production access for most of the first year. If implementation is delayed (a risk given the complexity of data migration and integration), the gap widens. There is no provision for a reduced fee or fee credit during the implementation period.

**Recommended fix:** This is largely a commercial point that has already been agreed (the fee was invoiced and presumably paid). Going forward, ensure that any implementation delays that push Go-Live past the target dates trigger a service credit or fee abatement. If the Milestone M5 or M6 dates slip significantly, consider invoking the change order process (SOW § 10) to adjust the commercial terms. Document any delays and their causes to preserve leverage.

---

## Issue 8: Insurance Gaps – No Additional Insured on TEO/Cyber; Significant Retentions (MODERATE)

**Where:** Certificate of Insurance § 4.1 (Summary Table), §§ 4.6, 4.7; License Agreement § 14.1.

**Facts:**
- Terask is an additional insured only on the CGL, Automobile, and Umbrella policies. It is **not** an additional insured on the Technology E&O policy (Insurer D) or the Cyber Liability policy (Insurer E) (Summary Table, "Addl. Insd." column shows "N" for both).
- The TEO policy has a $50,000 per-claim retention (§ 4.6.4).
- The Cyber policy has a $100,000 per-claim retention and an 8-hour waiting period for business interruption (§ 4.7.6).
- Cyber extortion is subject to a $2,500,000 sublimit (§ 4.7.3).
- Both TEO and Cyber policies are claims-made (§§ 4.6.1, 4.7.1).

**Why it matters:** The TEO and Cyber policies are the ones most likely to respond to claims arising from this relationship (software failure, data breach, security incident). Because Terask is not an additional insured, it cannot make a direct claim under those policies. It must sue Mukourt and rely on Mukourt to tender the claim to its insurers. Combined with the liability cap (Issue 2), Terask's practical recovery in a data breach is: (a) capped at ~$640,000; (b) reduced by the $100,000 cyber retention (which Mukourt bears, but which may affect its willingness to settle); and (c) subject to the claims-made nature of the policy (if the policy is cancelled or non-renewed, coverage for new claims may be lost).

**Recommended fix:** (a) Require Mukourt to add Terask (and its Affiliates) as additional insured on the TEO and Cyber policies, or at minimum provide a direct right of recovery under those policies; (b) negotiate a reduction in the cyber retention to $25,000 or less; (c) require the cyber policy to include a "tail" or extended reporting period of at least 2 years following termination of the Agreement (the current 36-month extended reporting is available at Mukourt's election – make it mandatory); (d) require annual delivery of the certificate and prompt notice of any change in coverage, retention, or insurer rating (partially addressed by § 14.2 and the certificate's Schedule A § A.3, but the 30-day notice of cancellation should be shortened to 15 days for claims-made policies).

---

## Issue 9: Side Letter Execution Status Unclear (ADMINISTRATIVE – VERIFY)

**Where:** Side Letter, signature blocks; Terask Notice Letter, preamble.

**Facts:** The Side Letter is dated May 18, 2026. It states: "Once countersigned by Licensee, it will be a binding agreement between the Parties." The Terask signature block in the document provided shows "Date: ______________________________" (blank). However, the Terask Notice Letter (Nov. 30, 2026) refers to the Agreement "as amended, including by the side letter dated May 18, 2026," suggesting Terask has treated the Side Letter as in effect.

**Why it matters:** If the Side Letter was not properly countersigned, it may not be a binding amendment. This creates uncertainty about: (a) whether the $50,000 Implementation Credit is valid; (b) whether the § 12.4(a) amendment is effective; and (c) the overall order of precedence under § 18.4 (which gives side letters top priority). If the Side Letter is unenforceable, the original (more favorable to Terask) § 12.4(a) would apply, and the credit would not be owed.

**Recommended fix:** Obtain and file the fully executed Side Letter with both signature blocks completed. If it was never countersigned, determine whether the parties' conduct (Mukourt issuing the Credit Invoice, Terask referencing the Side Letter in the Notice Letter) constitutes acceptance by performance. In any event, the execution status should be resolved before the Change of Control consent negotiation (Issue 1), because the liability amendment affects Terask's bargaining position.

---

## Issue 10: "Competing Product" Definition Is Unreasonably Broad (MAJOR – Related to Issue 4)

**Where:** License Agreement § 1.1 (definition of "Competing Product"), § 2.3(e), § 2.4.

**Facts:** "Competing Product" means "any software, software-as-a-service offering, analytical service or method, whether commercially available, developed internally or obtained from a third party, that performs or supports genomic prediction, marker-assisted selection or phenotype analysis of any plant species anywhere in the world." This definition is used in both § 2.3(e) (prohibition on using the Platform to build a competitive product or benchmark it) and § 2.4 (exclusivity covenant).

**Why it matters:** The definition captures:
- Any method (not just software) – so a manual statistical approach to genomic prediction could be a "Competing Product";
- Any plant species – so tools for wheat, canola, rice, or any other crop are covered;
- Internally developed tools – so Terask's own R/Python scripts for GBLUP are restricted;
- Services "obtained from a third party" – so hiring a consulting firm to run genomic selection analyses is restricted.

Combined with § 2.4's 24-month post-termination tail, Terask is effectively barred from developing or using any genomic selection capability (for any crop) for nearly the entire Term plus 2 years. This is far broader than a typical non-compete and may be unenforceable as applied to internally developed tools for non-licensed crops, but the risk of a dispute is real.

**Recommended fix:** Narrow the definition to "any software or SaaS offering that is commercially available and that performs genomic prediction or marker-assisted selection specifically for corn or soybean." Remove "developed internally" and "method." Remove "any plant species anywhere in the world." If Mukourt insists on breadth, limit § 2.4 to the Licensed Crops and the Territory, and reduce the post-termination tail to 12 months.

---

## Additional Observations (Lower Severity)

**A. Service Credits Are Modest.**
Exhibit B, § 2: Maximum service credit is 30% of 1/12 of the Annual License Fee = ~$16,000 per month. For a Platform that is critical to Terask's breeding cycle (where timing matters for planting decisions), this is a weak remedy. The termination right in § 13.4 (3 months of SLA failures in a rolling 6-month period) is the only meaningful leverage. Consider negotiating higher credit percentages or a termination right after 2 months of failures.

**B. Data Export Format Is "Reasonably Agreed."**
§ 4.5: Upon termination, Licensor shall make data available "in a commonly used, machine-readable format reasonably agreed by the Parties." The word "agreed" creates a potential stalemate. Recommend specifying VCF, CSV, and the Platform's native format as the minimum export formats in the agreement now, rather than negotiating under time pressure at exit.

**C. Force Majeure Does Not Excuse Business Continuity Obligations.**
§ 18.7: A force majeure event "shall not excuse Licensor's obligations under its business continuity and disaster recovery plan described in Exhibit C." This is favorable to Terask but creates an interesting tension: if a force majeure event (e.g., a natural disaster at the data center) prevents compliance with the BCP, Mukourt is still liable. This is not an issue for Terask to fix, but it strengthens Terask's position in a dispute.

**D. Terask's Wheat and Canola Programs Are Unaddressed.**
The Agreement, Quality Agreement, and SOW cover only corn and soybean. Terask's wheat and canola programs are mentioned only in Recital B (describing Terask's business) and in the Notice Letter (confirming they will continue). If Terask later wants to add wheat or canola to the Platform, it will need a new Order Document or amendment. The exclusivity restriction (Issues 4 and 10) means Terask cannot use a competing product for those crops in the interim.

**E. Quality Agreement Reference Dataset Deadline.**
Quality Agreement § 5.2 required the Parties to agree on Reference Datasets within 60 days of the Effective Date (by May 1, 2026). The email thread (Message 7, § 7.9) shows the Quality Contacts aimed to sign off by April 24, 2026. We do not have documentation confirming that written sign-off occurred. If it did not, there is a technical breach of the Quality Agreement (albeit by both parties). Recommend confirming the status and, if needed, documenting the agreement retroactively.

---

## Items I Cannot Resolve from the Documents Alone

1. **Whether Mukourt has consented (or will consent) to the Pellworth merger.** The Notice Letter requests acknowledgment of receipt but not consent. We need to know Mukourt's response.
2. **Whether the Side Letter was properly countersigned.** The document in the folder shows a blank Terask signature block. We need the executed copy.
3. **Whether the Reference Datasets were formally agreed in writing by May 1, 2026.** The email thread shows the process but not the final written sign-off.
4. **Whether Terask has paid the first Annual License Fee ($640,000, invoiced March 2, 2026) and the M1 Implementation Fee ($28,500).** The Side Letter § 4.1(a) confirms M1 was "invoiced" but does not confirm payment.
5. **The current status of Milestones M3 through M7.** The Side Letter (May 18, 2026) confirms M1 accepted and M2 in its Acceptance Period. The Notice Letter (Nov. 30, 2026) does not update milestone status. We need the latest status report.
6. **Whether Mukourt has provided the updated notice details acknowledgment (Annex A of the Notice Letter).** The Notice Letter requests it but we do not have a response.
7. **The terms of the Merger Agreement itself.** We have only Terask's summary in the Notice Letter. If the Merger Agreement contains covenants regarding material contracts (which is standard), it may address the Mukourt consent requirement.

---

## Recommended Next Steps (Priority Order)

| Priority | Action | Deadline |
|---|---|---|
| 1 | Send supplemental letter to Mukourt requesting § 15.3 consent to the Pellworth merger | Immediately (before Jan. 15, 2027 closing) |
| 2 | Obtain fully executed copy of the Side Letter | This week |
| 3 | Confirm current SOW milestone status (M3–M7) | This week |
| 4 | Begin negotiation on § 4.4 (Derived Outputs ownership) and § 2.4/Competing Product definition | Before merger closing, as part of consent negotiation |
| 5 | Request additional insured status on TEO and Cyber policies; negotiate lower cyber retention | Next policy renewal (March 1, 2027) |
| 6 | Calendar the § 13.2 non-renewal notice deadline (60 days before March 2, 2031) | Now |
| 7 | Confirm Reference Dataset written sign-off occurred | This week |