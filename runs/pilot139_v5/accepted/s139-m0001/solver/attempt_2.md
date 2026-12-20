# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Feiveirt Artisan Bakeries, Inc. – Valaith Software License: Issues Identified in Connection with Proposed Acquisition by Pellmont Foods Holdings, LLC

---

## Summary

I have reviewed all six documents in the matter folder. I identify **fteen issues** below, organized by severity. The two most urgent are (1) the Change of Control consent requirement in the Valaith license, which the Term Sheet appears to have overlooked, and (2) a definitional conflict between the Order Form and the master agreement that, if left unaddressed, would permit Valaith to use Feiveirt's recipe formulations and production data in benchmarking products sold to competitors.

---

## Issue 1 – Change of Control Requires Valaith's Consent; Term Sheet Omits This

**Where:** Software License Agreement § 14.2; § 1.5 (definition of "Change of Control"); Acquisition Term Sheet § 5.2(c).

**What it says:**

- SLA § 1.5 defines "Change of Control" to include, in clause (b), "any merger or consolidation of such party with or into another entity, including any merger of a subsidiary of another entity with or into such party, following which the holders of such party's voting securities immediately before the transaction hold fifty percent (50%) or less of the voting power of the surviving or resulting entity or its ultimate parent."
- SLA § 14.2 provides: "A Change of Control of Customer shall be deemed an assignment of this Agreement for purposes of this Section 14. Any assignment by Customer, including any Change of Control of Customer, made without the prior written consent of Licensor shall be null and void, and Licensor may terminate this Agreement and all Order Forms upon written notice to Customer."
- Term Sheet § 5.2(c) represents that "[n]o third-party consents are required in connection with the Transaction other than the consent of the Company's senior lender, Brandywine Commercial Bank, N.A."

**Why it matters:** The proposed reverse triangular merger (Term Sheet § 2.1) will cause the pre-transaction holders of Feiveirt stock to hold 0% of the surviving entity (Feiveirt becomes a wholly owned subsidiary of Pellmont). This squarely triggers the Change of Control definition in § 1.5(b). Under § 14.2, the merger is "deemed an assignment" that requires Valaith's prior written consent; without it, the assignment is "null and void" and Valaith may terminate the entire agreement and all Order Forms. The Term Sheet's representation at § 5.2(c) is therefore inaccurate as drafted. If the Definitive Agreement carries forward that representation without correction, Buyer could have a claim against the Sellers for a breach at signing or closing, and the deal could be exposed to a post-closing termination by Valaith.

**Recommended fix:**

1. Add Valaith's consent to the list of required third-party consents in the Definitive Agreement (and correct the Term Sheet representation).
2. Request Valaith's written consent (or a waiver of the § 14.2 restriction) as a condition to closing, or as a pre-signing deliverable. Given that Feiveirt is in an active dispute with Valaith (see Issue 4), this should be raised early and handled at the executive level.
3. Negotiate language in the consent that (a) confirms the agreement continues in full force post-closing, (b) confirms no fee increase or other change is triggered, and (c) is not conditioned on resolution of the Allergen-Scaling Module dispute.
4. Consider whether to include a specific indemnity or escrow holdback for the risk that Valaith refuses consent or terminates post-closing.

---

## Issue 2 – Order Form Redefines "Aggregated Data" to Include Customer Formulation Data

**Where:** Order Form § 7.3; Software License Agreement § 1.2 (definition of "Aggregated Data"); SLA § 5.3; SLA § 2.3 (order of precedence).

**What it says:**

- SLA § 1.2 defines "Aggregated Data" as data that (a) is derived from Customer's use of the Software, (b) has been aggregated with data from other customers and de-identified, and **(c) "excludes Customer's recipes, formulations, ingredient ratios, bake profiles, process parameters and any other Customer Formulation Data, in each case whether in raw, derived or aggregated form."**
- Order Form § 7.3 states: "'Aggregated Data,' as used in this Order Form and the Agreement, means all data and information derived from Customer's use of the Software, including system performance metrics, usage statistics, feature utilization rates, production-volume trends, **recipe formulations, ingredient ratios, bake profiles and yield data**, in each case **whether or not de-identified and whether or not combined with data from other Licensor customers**."
- SLA § 2.3 sets the order of precedence: (a) DPA, (b) Order Form, (c) body of the Agreement. The Order Form therefore controls over the SLA body.
- SLA § 5.3 grants Licensor ownership of all Aggregated Data and the right to use it "for any lawful purpose, during and after the term of this Agreement, including to … develop and offer benchmarking features to Licensor's other customers."

**Why it matters:** Read together, the Order Form's definition strips out both the de-identification requirement and the Formulation Data exclusion from the SLA definition. Under the order of precedence, Valaith could lawfully collect Feiveirt's actual recipes, ingredient ratios, bake profiles and yield data (whether or not de-identified, whether or not combined with other customers' data), own it, and use it to build benchmarking features offered to Feiveirt's competitors. For an artisan bakery whose competitive advantage rests on proprietary formulations, this is an existential trade-secret risk. The data is also designated as Customer Confidential Information under SLA § 6.1, but § 5.3 expressly carves Aggregated Data out of the confidentiality obligations ("The obligations in Section 6 shall not apply to Licensor's use or disclosure of Aggregated Data in accordance with this Section 5.3").

**Recommended fix:**

1. Amend Order Form § 7.3 to conform to the SLA definition in § 1.2, or add an express exclusion of Customer Formulation Data from the Order Form's definition of Aggregated Data.
2. If Valaith resists, negotiate a narrower compromise: permit Aggregated Data to include production-volume trends and utilization statistics (de-identified and aggregated), but expressly exclude recipe formulations, ingredient ratios, allergen profiles, bake profiles, proofing/fermentation parameters, and yield data.
3. Add a covenant that Valaith will not use any Customer Formulation Data (as defined in SLA § 1.9) to develop products or features offered to any third party, regardless of whether the data is de-identified or aggregated.
4. This amendment should be a condition to closing or a post-closing integration item with a short deadline, given that the data is already being generated and transmitted.

---

## Issue 3 – Active Dispute Over Allergen-Scaling Module; $120,000 Withheld

**Where:** Acquisition Term Sheet § 5.3(a); Order Form §§ 3.3(b), 4.3(c), 4.5; SLA § 4.3–4.4.

**What it says:**

- Term Sheet § 5.3(a) discloses that Valaith made the Allergen-Scaling Module available on June 2, 2026. On July 20, 2026, Feiveirt delivered a written rejection notice citing nonconformities in "the module's allergen label-data generation and changeover sequencing functions." Feiveirt "continues to withhold the second $120,000 installment of the Implementation Fee." No legal proceeding has been commenced.
- Order Form § 4.3(c) sets acceptance criteria for the Allergen-Scaling Module: it must "correctly apply the configured allergen matrix to each migrated recipe; sequence production runs to observe the configured allergen changeover rules; generate allergen label data that matches the allergen declarations in Customer's master recipes; and preserve allergen attributes when recipes are scaled."
- Order Form § 4.5 confirms the second $120,000 installment "shall become invoiceable upon acceptance of the OvenPath Allergen-Scaling Module, whether such acceptance is actual or deemed."
- SLA § 4.4 provides that if Valaith fails to correct identified nonconformities after two redeliveries, Customer may terminate the affected Order Form and receive a refund.

**Why it matters:**

- **Food safety exposure.** The Allergen-Scaling Module is the component that generates allergen label data and sequences changeovers to prevent cross-contact. If it is nonconforming, Feiveirt's allergen labeling and changeover procedures may be unreliable. This implicates FDA allergen labeling requirements (FALCPA) and the Company's representation in Term Sheet § 5.2(g) that it is in "material compliance with … applicable allergen labeling requirements." A defective module could mean mislabeled product already in the marketplace.
- **Financial exposure.** The $120,000 is withheld. If Valaith argues the module was deemed accepted (SLA § 4.3: acceptance is deemed if Customer uses the module in live production for any purpose other than testing), the dispute could go the other way and Feiveirt could owe the $120,000 plus interest (SLA § 11.3).
- **Deal risk.** The dispute is disclosed, but the Term Sheet does not allocate responsibility for resolving it pre- or post-closing, nor does it address whether the module's nonconformity constitutes a material adverse effect or a breach of a representation that would give Buyer a walk-right or indemnity claim.
- **Leverage with Valaith.** Feiveirt's willingness to withhold payment is its principal leverage in the dispute. If the deal closes and the entity structure changes, that leverage may be diluted, and Valaith may take the position that the new parent must pay or the agreement is in breach.

**Recommended fix:**

1. Require management to provide a detailed status update on the rejection notice, including whether Valaith has attempted the first or second redelivery under SLA § 4.4, and whether Feiveirt has used the module in live production (which could trigger deemed acceptance).
2. In the Definitive Agreement, address the dispute in the disclosure schedule and consider: (a) a specific indemnity from the Sellers for any loss arising from the module's nonconformity (including any product recall, regulatory action, or mislabeling claim); (b) a covenant requiring the Company to use commercially reasonable efforts to resolve the dispute pre-closing; or (c) an escrow holdback sufficient to cover the $120,000 plus potential recall costs.
3. Confirm that Feiveirt has implemented manual allergen verification procedures as a risk mitigation (the Support Escalation Matrix § 5.2 and § 7.3 acknowledge that "Feiveirt remains responsible for its own food safety, allergen control and labeling compliance decisions").
4. Coordinate the resolution of this dispute with the request for Change of Control consent (Issue 1) – approaching Valaith on both matters simultaneously will be more effective than handling them separately.

---

## Issue 4 – Term Sheet Consent Representation Is Incomplete

**Where:** Acquisition Term Sheet § 5.2(c); SLA § 14.2.

**What it says:** Term Sheet § 5.2(c) states: "No third-party consents are required in connection with the Transaction other than the consent of the Company's senior lender, Brandywine Commercial Bank, N.A., under the Company's Amended and Restated Credit Agreement."

**Why it matters:** As analyzed in Issue 1, the SLA requires Valaith's consent for a Change of Control. The Term Sheet's representation, if carried into the Definitive Agreement without correction, would be false at signing. This creates (a) a potential breach-of-representation claim by Buyer against the Sellers, (b) a risk that the R&W insurance policy excludes the loss (if the matter was known to the Sellers and not properly disclosed), and (c) negotiating leverage for Buyer to reduce the purchase price or increase the escrow.

**Recommended fix:**

1. Correct the Term Sheet (or ensure the Definitive Agreement disclosure schedule) identifies the Valaith consent as a required third-party consent.
2. Obtain Valaith's consent pre-signing if possible, or make it a closing condition.
3. Confirm with the R&W insurance broker that the Valaith consent requirement is disclosed in the underwriting questionnaire so it is not later treated as a known, excluded matter.

---

## Issue 5 – Split Governing Law and Jurisdiction Between SLA and DPA

**Where:** Software License Agreement § 15.1–15.2 (Delaware law; New Castle County, Delaware courts); Data Processing Addendum § 12.1–12.2 (New York law; New York County, New York courts).

**What it says:** The SLA is governed by Delaware law with exclusive jurisdiction in Delaware. The DPA is governed by New York law with exclusive jurisdiction in New York. SLA § 2.3 provides that the DPA controls "with respect to matters within its scope."

**Why it matters:** A data-security or privacy dispute could implicate both the SLA (e.g., § 7 Data Security obligations, § 10 liability limitations) and the DPA (e.g., § 7 Security Incident procedures, § 9 liability cap). The parties could end up litigating related claims in two different forums under two different bodies of law. For the acquirer, this adds cost and complexity to any post-closing data-breach claim and makes it harder to consolidate proceedings. It also creates ambiguity about which law governs the interaction between the two documents (e.g., whether the DPA's liability cap in § 9.1 or the SLA's cap in § 10.1 applies to a claim that straddles both documents).

**Recommended fix:**

1. In the consent/waiver negotiation with Valaith (Issue 1), request that the DPA's governing law and jurisdiction be conformed to Delaware to match the SLA. If Valaith resists, at minimum negotiate a provision that related claims arising out of the same transaction may be consolidated in a single forum.
2. If the DPA cannot be amended pre-closing, flag the issue in the Definitive Agreement's disclosure schedule and in post-closing integration planning so the acquirer's legal team is prepared for the dual-forum risk.

---

## Issue 6 – DPA Liability Cap May Be Inadequate for a Data Breach

**Where:** Data Processing Addendum § 9.1; SLA § 10.1, § 10.3(c).

**What it says:**

- DPA § 9.1 caps Processor's total aggregate liability under the DPA (including any Security Incident) at "the Fees paid by Controller under the Agreement in the twelve (12) months preceding the event giving rise to the claim."
- SLA § 10.3(c) carves out "Licensor's breach of Section 7 (Data Security) or of the DPA" from the SLA's own liability limitations. This means the DPA's cap in § 9.1 is the operative limit for data-breach claims.
- Current annual fees are $186,000 (license) + $37,200 (support) = $223,200.

**Why it matters:** A data breach at a multi-state food manufacturer could trigger notification obligations under the Delaware, Pennsylvania, New Jersey, and California privacy laws (all listed in DPA § 1.1(a)), regulatory fines, class-action exposure, and credit-monitoring costs for affected employees and customers. A cap of ~$223,000 is almost certainly insufficient to cover these costs. DPA § 7.5 requires Valaith to reimburse specific breach-response costs, but only "to the extent a Security Incident results from Processor's or a Sub-processor's breach" of the DPA or SLA § 7 – a fault-based trigger that could be disputed.

**Recommended fix:**

1. Negotiate a super-cap for data-security and privacy claims (e.g., 3x–5x the 12-month fee cap, or a fixed dollar amount aligned with Valaith's $5M Tech E&O policy limit).
2. Alternatively, require Valaith to maintain the $5M Tech E&O policy (which it currently does, per the Insurance Certificate) and confirm that the policy names Feiveirt (or its successor) as an additional insured or that the policy proceeds are available to satisfy the DPA cap.
3. Ensure the acquirer's own cyber insurance program post-closing is sized to cover the gap between the DPA cap and potential loss.

---

## Issue 7 – Insurance Policy Period Ends Before Target Closing Date

**Where:** Insurance Certificate Cover Letter § 7.1; Acquisition Term Sheet § 6.1.

**What it says:**

- Cover Letter § 7.1: "Each policy described in Section 5 runs from January 1, 2026 to January 1, 2027."
- Term Sheet § 6.1: "The target closing date for the Transaction is January 29, 2027."

**Why it matters:** The current insurance policies expire on January 1, 2027 – twenty-eight days before the target closing date. Valaith states it "expects to renew each policy on substantially similar terms" (§ 7.2) and will send renewal certificates within 15 business days after each January 1 renewal (§ 7.3). However, there is a window (January 1–29, 2027) in which the required coverage under SLA § 13.1 may not be in force if the renewal is delayed or the terms change. If the deal closes on or after January 29 and Valaith's renewal has lapsed or been modified, Feiveirt (or its successor) could be in breach of the insurance covenant, or at minimum lose the protection of the $5M Tech E&O and $5M umbrella policies during a critical transition period.

**Recommended fix:**

1. Request that Valaith confirm in writing (as part of the consent process in Issue 1) that its insurance policies will be renewed on or before January 1, 2027 on terms that meet or exceed SLA § 13.1, and that it will deliver the renewal certificate to Feiveirt before closing.
2. Make delivery of the post-renewal certificate a closing deliverable or a post-closing covenant with a short drop-dead date.
3. Verify that the Tech E&O policy's retroactive date remains January 1, 2015 (or earlier) on renewal, so that prior-acts coverage is not lost.

---

## Issue 8 – Claims-Made Tech E&O Policy Creates a Coverage Gap Risk

**Where:** Insurance Certificate Cover Letter § 5.2.2, § 5.2.8; SLA § 13.1.

**What it says:**

- The Technology E&O policy is "written on a claims-made and reported basis" (§ 5.2.2).
- SLA § 13.1 requires Valaith to maintain the coverage "during the term of this Agreement and for at least one (1) year thereafter."
- Cover Letter § 5.2.8: "If the policy is cancelled or not renewed and not replaced, Valaith will buy an extended reporting period endorsement long enough to meet the post-term coverage requirement in Section 13.1 of the Agreement."

**Why it matters:** A claims-made policy only covers claims that are both made and reported during the policy period (or an extended reporting period). If Valaith lets the policy lapse after the SLA term ends and fails to purchase an extended reporting period, any claim arising from a defect or breach that occurred during the policy period but is not reported until after the gap would be uninsured. The SLA term is at least 3 years (initial License Term per Order Form § 2.3) plus auto-renewals, so the "one year thereafter" tail is relatively short. For the acquirer, the practical risk is that a software defect or data-security failure that manifests post-closing (e.g., a latent allergen-labeling error discovered months later) may fall outside the claims-made window if the policy has been allowed to lapse.

**Recommended fix:**

1. In the consent/waiver negotiation, require Valaith to confirm in writing that it will maintain the claims-made policy continuously (or purchase a sufficient extended reporting period) for the duration of the SLA term plus one year, and that it will notify Feiveirt of any cancellation or non-renewal at least 30 days in advance (as SLA § 13.2 already requires).
2. Consider requiring Valaith to purchase a 3-year extended reporting period endorsement at the end of the License Term as a condition of the consent, given the long-tail nature of food-safety and data-privacy claims.
3. Confirm the $100,000 retention (§ 5.2.6) is acceptable – for smaller claims, Feiveirt would have no insurance recovery and would need to pursue Valaith directly under the SLA.

---

## Issue 9 – Support "Working Objectives" for Fixes Are Non-Binding

**Where:** Support Escalation Matrix § 4.6; SLA § 8.6; Order Form § 6.3.

**What it says:**

- Escalation Matrix § 4.6 sets "working objectives" for workaround and permanent fix timelines (e.g., Severity 1: "continuous effort until a workaround restores the affected function"; Severity 2: workaround within 2 business days). The section expressly states: "These objectives guide Valaith's internal staffing and escalation decisions."
- The only contractual response targets are the initial response times in Order Form § 6.3 (e.g., 1 hour for Severity 1). There is no contractual deadline for delivering a workaround or permanent fix.
- SLA § 8.6 requires Valaith to provide Support Services "in accordance with Licensor's then-current support services policy" and not to "materially reduce the level of Support Services." The Escalation Matrix is part of that policy, but the working objectives are framed as internal guidance, not commitments.

**Why it matters:** If the Allergen-Scaling Module has a Severity 1 defect (e.g., incorrect allergen data, which is the definition of Severity 1 in Order Form § 6.3), Valaith is contractually obligated to respond within 1 hour and provide status updates every 2 hours, but it has no contractual deadline to deliver a fix or workaround. For a food manufacturer, an unresolved allergen-labeling defect could mean continued production of mislabeled product, regulatory exposure, or a voluntary recall. The acquirer inherits this operational risk.

**Recommended fix:**

1. Negotiate a contractual resolution deadline for Severity 1 issues (e.g., a workaround or fix within 24 hours, or the right to terminate the affected Order Form and receive a pro-rata refund if the issue is not resolved within 72 hours).
2. If Valaith will not accept a hard deadline, at minimum require that the "working objectives" in the Escalation Matrix be treated as minimum service levels for purposes of the "material reduction" test in SLA § 8.6, so that chronic failure to meet them constitutes a material breach.
3. Ensure the acquirer's post-closing integration plan includes a review of the module's defect status and a contingency plan (manual allergen verification, alternate labeling process) if the defect persists.

---

## Issue 10 – Asymmetric Assignment Rights

**Where:** SLA § 14.1.

**What it says:** "Neither party may assign … without the prior written consent of the other party, **except that Licensor may assign this Agreement in its entirety, without Customer's consent, to an Affiliate or to a successor in connection with a merger, acquisition, corporate reorganization or sale of all or substantially all of its assets or business relating to the Software**, provided that the assignee agrees in writing to be bound by this Agreement."

**Why it matters:** Valaith can be acquired by or merge into another entity and assign the license to its successor without Feiveirt's consent. Feiveirt has no reciprocal right. This means that if Valaith is sold to a competitor of Feiveirt or to an entity with weaker financials, Feiveirt is stuck with the new counterparty. In the context of the current acquisition, this asymmetry also means that if Valaith undergoes its own Change of Control, it can assign the agreement freely, and Feiveirt's (or its acquirer's) protections under § 14.2 would not apply to Valaith's side.

**Recommended fix:**

1. In the consent negotiation, request that the asymmetry be removed: either (a) delete the Licensor's free-assignment right, or (b) add a proviso that any assignee of Licensor must have a net worth or credit rating no less than Valaith's at the time of assignment, and that Customer may terminate if the assignee is a direct competitor.
2. If Valaith resists, at minimum require notice of any assignment and the right to terminate (with a pro-rata refund) if the assignment is to a competitor or to an entity that has experienced a material adverse change in financial condition.

---

## Issue 11 – Broad Customer Indemnity for Food Safety Claims

**Where:** SLA § 9.2.

**What it says:** "Customer shall defend Licensor … from and against any claim, suit or proceeding brought by a third party arising out of or relating to Customer's use of the Software, Customer Data, or any products manufactured, labeled, packaged, distributed or sold by or on behalf of Customer, **including any claim for personal injury, illness, death, property damage, product recall or violation of food safety or labeling laws**."

**Why it matters:** This indemnity is extremely broad. It covers any product recall or food-safety claim that "arises out of or relates to" Feiveirt's use of the Software. If the Allergen-Scaling Module produces incorrect label data (the subject of the current dispute) and a consumer is harmed or a recall is initiated, Valaith could argue the claim "arises out of" Feiveirt's use of the Software and seek indemnification from Feiveirt. Combined with the disclaimer in SLA § 8.8 ("Customer remains responsible for its food safety, allergen control and labeling compliance programs"), the contractual architecture places the food-safety risk squarely on Feiveirt even where the Software may be the root cause.

**Recommended fix:**

1. Negotiate a carve-out from § 9.2 for claims to the extent arising from a defect in the Software or a breach of the Software warranty in § 8.2. In other words, if the allergen-labeling error is caused by the module's nonconformity, Feiveirt should not have to indemnify Valaith.
2. Ensure the acquirer's product liability and recall insurance covers the scenario where a software defect triggers a recall, and that the policy does not exclude losses for which the insured has an indemnification obligation to a third party.
3. In the Definitive Agreement, include a specific representation (beyond the general food-safety rep in Term Sheet § 5.2(g)) that, to the Company's knowledge, no product manufactured using the Allergen-Scaling Module has been the subject of a recall, complaint, or regulatory inquiry attributable to the module's output.

---

## Issue 12 – Auto-Renewal and Fee Escalation Create Post-Closing Lock-In

**Where:** SLA § 12.2; SLA § 11.6; Order Form § 2.3–2.4.

**What it says:**

- SLA § 12.2: After the initial 3-year License Term, the agreement "automatically renews for successive one-year periods unless either party gives the other written notice of non-renewal at least ninety (90) days before the end of the then-current License Term."
- SLA § 11.6: At renewal, Valaith may increase fees by up to 5% with 90 days' notice.
- Order Form § 2.4: The fee is fixed during the Initial License Term (3 years from March 16, 2026, i.e., through March 15, 2029).

**Why it matters:** The initial term runs through March 15, 2029. The acquisition closes (target) January 29, 2027. The acquirer will be bound by auto-renewal unless it gives notice by approximately December 15, 2028 (90 days before March 15, 2029). If the acquirer wants to replace the OvenPath Suite with a different platform as part of post-closing integration, it must either (a) negotiate an early termination or assignment with Valaith, or (b) give non-renewal notice before the 90-day window closes. The 5% annual escalation compounds the cost of staying. There is no termination-for-convenience right in the SLA.

**Recommended fix:**

1. Calendar the non-renewal notice deadline (approximately December 15, 2028) as a post-closing integration milestone.
2. In the consent negotiation with Valaith, request that the consent include a provision allowing the acquirer (as successor) to terminate the agreement on 180 days' notice after the first renewal term without penalty, to facilitate platform migration.
3. Model the 5% annual fee increases in the post-closing budget.

---

## Issue 13 – Insurer Admission Status in Operating States

**Where:** Insurance Certificate Cover Letter § 4.2.

**What it says:** "Each insurer is authorized to write the relevant coverage in North Carolina, and is **either admitted or eligible as a surplus lines insurer** in each other state where Valaith performs Services, including Delaware, Pennsylvania and New Jersey."

**Why it matters:** The use of "either admitted or eligible" means that at least one of the insurers (likely Meridian Specialty for the Tech E&O, given its A XIII size category) may be writing on a surplus-lines basis in Delaware, Pennsylvania, or New Jersey. Surplus-lines policies are generally valid but may be subject to different regulatory oversight, and in some states there are consumer-protection differences (e.g., no state guaranty fund backing). If a claim arises out of operations at a Feiveirt facility in one of those states, there is a small but non-zero risk that the surplus-lines status could complicate the claim process or that a regulator could challenge the placement.

**Recommended fix:**

1. Request confirmation from Valaith (or its broker) of which specific insurer is admitted versus surplus-lines in each of Delaware, Pennsylvania, and New Jersey.
2. If the Tech E&O insurer (Meridian) is surplus-lines in any of those states, request that Valaith confirm the policy was placed in compliance with the applicable surplus-lines statutes (e.g., documented good-faith effort to place with admitted insurers) and that the Feiveirt facilities are properly listed on the policy.
3. This is a lower-priority item but should be verified as part of the insurance due-diligence workstream.

---

## Issue 14 – Version Support Sunset and Forced Upgrade Risk

**Where:** Support Escalation Matrix § 9.3; SLA § 8.7(d); Order Form § 1.3.

**What it says:**

- Escalation Matrix § 9.3: "Valaith provides Support Services for the current major version of the OvenPath Suite and the immediately preceding major version. Valaith will notify Feiveirt at least twelve (12) months before ending support for any major version."
- SLA § 8.7(d): The warranty does not apply to nonconformities caused by "Customer's failure to install an Update provided by Licensor at no additional charge that would have prevented the nonconformity."
- Order Form § 1.3: Updates and Upgrades are included only "for so long as Customer pays the Annual Support Fee."

**Why it matters:** If Valaith releases a new major version and Feiveirt (or its acquirer) declines to upgrade for operational, cost, or integration reasons, it will lose support after the 12-month notice period. Once support ends, the Software is effectively stranded – no more Updates, no more Upgrades, no more warranty coverage (since the warranty runs from acceptance of each module), and any new defect is not covered. For a production-critical system in a food manufacturing environment, this is a significant operational risk. The acquirer should understand that it cannot simply "run the software as-is" indefinitely without paying for support and accepting upgrades.

**Recommended fix:**

1. Confirm with Valaith the current major version and the planned release cadence. Ask whether any end-of-support notice has been given or is expected during the acquirer's planned integration horizon.
2. Budget for the cost of upgrading (which may require professional services at the rates in Order Form § 3.7) and for any re-acceptance testing under SLA § 4.3.
3. If the acquirer plans to replace the platform, factor the version sunset into the migration timeline.

---

## Issue 15 – No Termination for Convenience; Limited Exit Rights

**Where:** SLA § 12 (Term and Termination); SLA § 11.1.

**What it says:**

- The SLA provides for termination only for: material breach (§ 12.3, with 30-day cure), insolvency (§ 12.4), or by either party if no Order Form is in effect (§ 12.1). There is no termination for convenience.
- SLA § 11.1: "All Fees are non-cancellable and non-refundable, and all payment obligations survive any expiration or termination of this Agreement to the extent accrued before such expiration or termination."
- SLA § 12.6: Transition assistance is available only if Customer requests it "before the effective date of any expiration or termination other than termination by Licensor for Customer's uncured breach," and is provided "at Licensor's then-current professional services rates" (i.e., not free).

**Why it matters:** If the acquirer determines post-closing that the OvenPath Suite does not fit its integrated operations (e.g., it wants to consolidate on a different ERP or planning platform), it cannot walk away without paying the full remaining term fees. The only exit paths are: (a) wait for the term to expire and give non-renewal notice (Issue 12), (b) negotiate a buyout with Valaith, or (c) establish that Valaith is in material breach (which is difficult given the current dispute is over a module that Feiveirt rejected – Valaith could argue it is curing). The non-refundability of fees (§ 11.1) means even a mutual termination would not return prepaid amounts.

**Recommended fix:**

1. In the consent negotiation, request that the consent include a one-time right for the acquirer to terminate the agreement on 180 days' notice within the first 12 months post-closing, with a pro-rata refund of prepaid fees (a "deal-related exit right"). This is a reasonable ask given that the consent is being given in connection with a Change of Control.
2. If Valaith will not grant an exit right, model the worst-case cost (full remaining term fees + transition assistance at Order Form § 3.7 rates) in the acquisition's post-closing integration budget.
3. Ensure the Definitive Agreement's ordinary-course covenant (Term Sheet § 7.2(d)) does not prevent the Company from negotiating a termination or amendment with Valaith pre-closing without Buyer's consent – or, if it does, that Buyer's consent is not unreasonably withheld for this purpose.

---

## Summary Table

| # | Issue | Document(s) / Section | Severity | Action Required |
|---|---|---|---|---|
| 1 | Change of Control consent required | SLA § 14.2, § 1.5; Term Sheet § 5.2(c) | **Critical** | Obtain Valaith consent pre-closing |
| 2 | Aggregated Data redefinition exposes trade secrets | Order Form § 7.3; SLA § 1.2, § 5.3, § 2.3 | **Critical** | Amend Order Form § 7.3 |
| 3 | Allergen-Scaling Module dispute; $120K withheld | Term Sheet § 5.3(a); Order Form § 4.3(c) | **Critical** | Specific indemnity; resolve pre-closing |
| 4 | Term Sheet consent rep incomplete | Term Sheet § 5.2(c) | **High** | Correct in Definitive Agreement |
| 5 | Split governing law (DE / NY) | SLA § 15.1; DPA § 12.1 | **High** | Conform DPA to DE or add consolidation clause |
| 6 | DPA liability cap inadequate | DPA § 9.1; SLA § 10.3(c) | **High** | Negotiate super-cap or confirm insurance alignment |
| 7 | Insurance expires before closing | Cover Letter § 7.1; Term Sheet § 6.1 | **Medium** | Confirm renewal; make certificate a closing deliverable |
| 8 | Claims-made policy gap risk | Cover Letter § 5.2.8; SLA § 13.1 | **Medium** | Require continuous coverage or ERP endorsement |
| 9 | Fix deadlines non-binding | Escalation Matrix § 4.6 | **Medium** | Negotiate contractual SLA for Sev 1 fixes |
| 10 | Asymmetric assignment | SLA § 14.1 | **Medium** | Request reciprocity or competitor carve-out |
| 11 | Broad food-safety indemnity | SLA § 9.2, § 8.8 | **Medium** | Carve out Software-defect claims |
| 12 | Auto-renewal / fee escalation | SLA § 12.2, § 11.6 | **Low** | Calendar notice deadline; model costs |
| 13 | Surplus-lines insurer status | Cover Letter § 4.2 | **Low** | Verify admission status in DE, PA, NJ |
| 14 | Version support sunset | Escalation Matrix § 9.3; SLA § 8.7(d) | **Low** | Confirm current version and EOL timeline |
| 15 | No termination for convenience | SLA § 12, § 11.1 | **Medium** | Negotiate deal-related exit right in consent |

---

## Recommended Next Steps

1. **Immediately** flag Issue 1 and Issue 4 to the deal team: the Term Sheet's consent representation is wrong, and this needs to be corrected before the Definitive Agreement is drafted.
2. **Before signing** the Definitive Agreement: (a) open a dialogue with Valaith regarding consent to the Change of Control, bundling the request with (b) the Order Form § 7.3 amendment (Issue 2) and (c) a resolution framework for the Allergen-Scaling Module dispute (Issue 3).
3. **In the Definitive Agreement:** add a specific indemnity for the module dispute; correct the consent representation; add a closing condition or post-closing covenant for the Valaith consent; and include the Aggregated Data amendment as a post-closing integration item with a 90-day deadline.
4. **Post-closing integration plan:** calendar the insurance renewal verification, the non-renewal notice deadline, and the version support sunset; budget for potential platform migration costs.