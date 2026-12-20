# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Dromoth Seed Genetics, Inc. / Keidusk Genomics, LLC – Review of Master Services Agreement Package: Identified Issues and Recommended Fixes

---

## Issue 1: Exclusivity Scope Is Dramatically Broader Than the Term Sheet

**Where:** MSA § 3.4; compare Term Sheet §§ 5.1–5.3.

**What the documents say:**

- **Term Sheet § 5.1** proposed exclusivity limited to "SNP array genotyping of maize and soybean samples **in the United States**." Section 5.2 expressly carved out sequencing, gene-editing verification, trait validation, genotyping of other crops, and samples outside the United States. Section 5.3 conditioned exclusivity on Provider maintaining sufficient capacity, with an express right for Customer to place affected samples elsewhere during any shortfall.

- **MSA § 3.4** provides: "During the Term, Customer shall not engage or permit any person other than Provider to perform, **and shall not itself or through any of its Affiliates perform in-house**, any genotyping, sequencing, gene-editing verification or trait-validation services **for any crop species anywhere in the world**."

**Why it matters for Dromoth:**

The executed MSA strips out every limitation and condition that was in the Term Sheet. Dromoth is now prohibited from (a) performing genotyping, sequencing, gene-editing verification or trait-validation in-house, (b) doing so for any crop (not just maize and soybean), and (c) doing so anywhere in the world (not just the US). There is no capacity condition. If Keidusk loses capacity for a month during a critical breeding window, Dromoth has no contractual right to send samples elsewhere short of a Chronic Failure under the Service Level Schedule (which requires multiple months of missed service levels) or a Force Majeure Event lasting more than 30 days (MSA § 14.4).

The Side Letter § 5.1 requires Provider to plan for 115% of forecast volume, but the remedy for a failure to do so is not specified. It is not a Service Level in the SLS, so no automatic credit accrues. It would be a breach of the Side Letter, enforceable only through the general material-breach termination right (MSA § 13.3), which requires a 30-day cure period.

**Recommended fix:**

Negotiate a side letter or amendment to MSA § 3.4 that:
- Restores the geographic and service-type limitations from the Term Sheet (SNP array genotyping of maize and soybean in the US; excludes in-house sequencing, gene-editing verification, and trait validation); or at minimum carves out in-house performance;
- Adds a capacity condition mirroring Term Sheet § 5.3: if Provider cannot meet turnaround times for forecast volumes in a given quarter despite the Side Letter § 5.1 obligation, Customer may direct the affected samples to a third party for the duration of the shortfall without breach; and
- Clarifies that the Side Letter § 5.1 capacity obligation is a Service Level for purposes of the SLS, with an associated credit.

---

## Issue 2: Definition of "Results" Creates a Gap That Lets Provider Use Dromoth's Genotype Data for Its Own Benefit

**Where:** Quality Agreement § 1.1 (definition of "Results"); SOW No. 1 § 6.1 (definition of "Results"); MSA §§ 1.1 (definition of "Laboratory Data"), 2.3 (order of precedence), 6.1 (Customer ownership of Results), and 6.3 (Provider's right to use Laboratory Data).

**What the documents say:**

- **Quality Agreement § 1.1** defines "Results" as "the summary trait-call report released by Provider's Quality Unit under Section 6.3 … **and excluding raw intensity files, sequence reads and per-marker genotype calls**."

- **SOW No. 1 § 6.1** defines "Results" (for purposes of that SOW only) to include "(a) raw intensity files and scanner image files; (b) per-marker genotype calls for every Sample and marker on the Breeding Panel, including no-calls; (c) Sample-level and marker-level quality-control metrics …; (d) Event Zygosity Assay outputs …; (e) purity and identity reports …; and (f) the summary trait-call report …."

- **MSA § 2.3** sets the order of precedence as: DPA (as to Personal Data) → MSA → Quality Agreement → Service Level Schedule → Statement of Work.

- **MSA § 6.1** provides that Customer owns the "Results and Deliverables."

- **MSA § 6.3** provides that "Provider may retain and use **Laboratory Data other than Results**, including in aggregated or combined form with data generated for other customers, for the purposes of developing, validating and improving Provider's arrays, reference panels, imputation models, bioinformatics pipelines and services, **including services offered to other customers**."

- **MSA § 1.1** defines "Laboratory Data" to include "raw intensity files, image files, sequence reads, alignment files, quality-control metrics, per-marker genotype calls, haplotype calls, trait calls, summary reports and associated metadata."

**Why it matters for Dromoth:**

Because the Quality Agreement ranks above the SOW in the precedence order, the narrower Quality Agreement definition of "Results" (summary report only) controls. Everything else—raw intensity files, per-marker genotype calls, QC metrics, haplotype calls—falls into "Laboratory Data other than Results." Under MSA § 6.3, Provider may retain and use all of that data **in aggregated form with data from other customers** to develop and improve its arrays, reference panels, and imputation models, and to provide services to other customers (i.e., Dromoth's competitors).

The per-marker genotype calls for Dromoth's proprietary inbred lines are among the most sensitive data in the relationship. If Keidusk can use them (even in aggregate) to build a reference panel or improve its imputation model, it is directly leveraging Dromoth's germplasm to benefit competitors. The SOW clearly intended all of this data to be "Results" owned by Customer, but the precedence order defeats that intent.

**Recommended fix:**

- Amend MSA § 6.3 to add: "For the avoidance of doubt, 'Laboratory Data other than Results' does not include per-marker genotype calls, haplotype calls, raw intensity files, or any data derived from Customer's Germplasm that is delivered to Customer as a Deliverable under a Statement of Work."
- Alternatively (and preferably), add a sentence to MSA § 6.3: "Provider shall not use Laboratory Data derived from Customer's Germplasm, whether in raw, processed or aggregated form, for the benefit of any person other than Customer, including for reference panel construction, imputation model development, or the provision of services to any other person, except with Customer's prior written consent."
- Conforming amendment to the SOW to remove the "for purposes of this SOW only" qualifier on the "Results" definition, or to add a precedence override stating that the SOW definition of "Results" controls for purposes of MSA §§ 6.1 and 6.3.

---

## Issue 3: Side Letter Narrows the Uncapped-Liability Exclusion for Confidentiality Breaches

**Where:** MSA § 11.3(b) (original); Side Letter § 4.1 (amendment).

**What the documents say:**

- **Original MSA § 11.3(b):** The liability cap and indirect-damages exclusion do not apply to "breach of Section 8 (Confidentiality)." This means **any** breach of the entire confidentiality section—including use restrictions (§ 8.3), failure to return or destroy (§ 8.6), and non-disclosure obligations (§ 8.4)—carries uncapped liability.

- **Side Letter § 4.1** replaces it with: "a Party's **unauthorized disclosure of Confidential Information to a third party**."

**Why it matters for Dromoth:**

The amended language is materially narrower in two ways:

1. **Use without disclosure is no longer uncapped.** If Keidusk uses Dromoth's genotype data to improve its array (a breach of § 8.3 Use Restrictions) but does not disclose the data to a third party, the liability cap (12 months' fees, per § 11.1) and the indirect-damages exclusion (§ 11.2) now apply. Dromoth's actual harm from a competitor benefiting from its germplasm-derived data is almost entirely consequential (lost breeding advantage, lost market position), which § 11.2 excludes.

2. **Internal misuse is no longer uncapped.** If a Keidusk employee uses Dromoth's confidential breeding strategies for a personal venture, or if Keidusk uses the data for its own internal benchmarking, there is no "disclosure to a third party" and the cap applies.

Given that Dromoth's most valuable assets are its proprietary germplasm and the data derived from it, and given the risk identified in Issue 2 (Provider's right to use Laboratory Data under § 6.3), this narrowing is particularly dangerous. A breach of § 8.3 that involves use (not disclosure) is precisely the scenario Dromoth most needs uncapped recovery for.

**Recommended fix:**

Restore the original language: "breach of Section 8 (Confidentiality)." If Provider resists, accept a compromise that at minimum reads: "a Party's breach of Section 8.3 (Use Restrictions) or unauthorized disclosure of Confidential Information to a third party." The use-restriction breach should be uncapped because the harm is inherently consequential and the cap would render the remedy illusory.

---

## Issue 4: SOW No. 1 Expires After Two Years While the MSA Runs for Five

**Where:** SOW No. 1 § 11.1; Side Letter §§ 2.1, 2.3.

**What the documents say:**

- SOW No. 1 § 11.1: the SOW continues "until the earlier of (a) **the second anniversary of the SOW Effective Date**, and (b) the expiration or termination of the Agreement."
- Side Letter § 2.1 extends the MSA Initial Term to five years.
- Side Letter § 2.3: "Nothing in this Section 2 extends the stated duration or completion date of any Statement of Work."

**Why it matters for Dromoth:**

SOW No. 1 expires on March 2, 2028, two years before the MSA. Dromoth will need to negotiate a new SOW (or a Change Order extending the existing one) to continue maize genotyping services. This creates a leverage point for Provider to re-price or re-negotiate terms at year 2. It also creates operational risk: if negotiations stall, there is a gap in contractual coverage for Dromoth's maize breeding program.

**Recommended fix:**

- Negotiate now (or at the next quarterly business review under Side Letter § 5.3) a Change Order extending SOW No. 1 to align with the MSA Initial Term, or at minimum a 12-month auto-renewal for the SOW on the same terms.
- If Provider resists, ensure that the SOW renewal is addressed in the annual executive review (Side Letter § 5.4) with a target completion date well before March 2028.
- Document Dromoth's intent to continue on the same terms to avoid Provider using the renewal as an opportunity to increase fees beyond the CPI-U cap in MSA § 5.8 (which applies to the MSA, not necessarily to a new SOW).

---

## Issue 5: No Capacity Condition on Exclusivity (Term Sheet § 5.3 Dropped)

**Where:** Term Sheet § 5.3; MSA § 3.4; Side Letter § 5.1; SLS § 9.1(c).

**What the documents say:**

- Term Sheet § 5.3: "Customer's exclusivity commitment would be **conditioned on** Provider maintaining processing capacity sufficient to meet the agreed turnaround times for Customer's forecast volumes. If Provider is unable to process forecast volumes within the agreed turnaround times, **Customer may place the affected samples with another provider** for the period of the shortfall."

- MSA § 3.4: Absolute exclusivity with no condition.

- Side Letter § 5.1: Provider shall "maintain processing capacity sufficient to process at least 115% of the forecast volume." But no express right for Customer to go elsewhere if Provider fails.

- SLS § 9.1(c): Provider gets relief from service levels if Customer submits more than 115% of forecast. But there is no corresponding Customer right to source elsewhere if Provider cannot meet 115%.

**Why it matters for Dromoth:**

Dromoth's breeding program is seasonal. If Keidusk experiences a capacity shortfall during the summer nursery window (June–August) or the winter DP window (November–February), Dromoth cannot send samples to a backup provider without breaching § 3.4. Its only contractual levers are:
- Service credits (capped at 20% of monthly fees per SLS § 6.4);
- Chronic Failure termination (requires 3 consecutive months or 4-in-12 months of the same Critical SL failure, per SLS § 8.1); or
- Force Majeure > 30 days (MSA § 14.4).

None of these are adequate for a single-month capacity hiccup during a critical breeding window.

**Recommended fix:**

Add to the Side Letter (or by amendment to MSA § 3.4): "Notwithstanding Section 3.4 of the Agreement, if Provider notifies Customer under Side Letter Section 5.1 that it cannot process forecast volumes within the applicable turnaround times, Customer may direct the affected Samples to a third party for the duration of the shortfall without breach of Section 3.4. Samples processed by a third party under this paragraph shall not count toward the Volume Rebate calculation."

---

## Issue 6: IP Gap for Improvements Derived from Customer Data

**Where:** MSA §§ 1.1 (definition of "Provider Technology"), 6.1, 6.2, and 6.6.

**What the documents say:**

- "Provider Technology" (§ 1.1) includes "all improvements to them that **do not incorporate or derive from** Customer Materials or Customer Confidential Information."
- § 6.6 assigns to Customer any invention that "relates **specifically to** the Germplasm, Customer's traits or Customer's breeding programs."

**Why it matters for Dromoth:**

There is a gap. Suppose Keidusk's bioinformatics team develops an improved genotype-calling algorithm by training on data that includes Dromoth's samples. The improvement:
- Is not "Provider Technology" because it derives from Customer Materials (excluded by the § 1.1 definition); but
- Does not "relate specifically to" Dromoth's Germplasm, traits, or breeding programs (it's a general algorithmic improvement).

The ownership of this improvement is unassigned. Keidusk will argue it owns it (it's an improvement to its pipeline). Dromoth will argue it's tainted by its data and should be shared or assigned. In the absence of clear language, this is a dispute waiting to happen, particularly if the improvement gives Keidusk a competitive advantage in serving other seed companies.

**Recommended fix:**

Add a new sentence to MSA § 6.6: "Any improvement to Provider Technology that incorporates or derives from Customer Materials or Customer Confidential Information shall be owned by Customer, and Provider is hereby assigned all right, title and interest in and to the same. Provider shall have a non-exclusive, perpetual, irrevocable, royalty-free license to use such improvement solely for the performance of Services for Customer under this Agreement."

Alternatively, if Provider resists full assignment, require that any such improvement be made available to Dromoth on the same terms as to any other customer, and that Provider not use it to provide services to Dromoth's direct competitors in maize or soybean seed without Dromoth's consent.

---

## Issue 7: Sample Identity Error Remedy Is Inadequate

**Where:** SLS § 3.3(d) and Annex 1 (SL-6); MSA § 11.1 (liability cap); Side Letter § 4.1 (narrowed § 11.3(b)); SLS § 8.3.

**What the documents say:**

- SLS Annex 1, SL-6: A sample identity failure (mix-up, plate inversion, cross-contamination) carries a 10% Service Credit on Affected Fees, classified as Critical.
- SLS § 8.3: A sample identity failure affecting more than one Plate, or recurring within 6 Measurement Periods, entitles Customer to terminate the affected SOW.
- MSA § 11.1: General liability cap = 12 months' fees.
- MSA § 11.3(d) (uncapped): "Provider's breach of Section 4.5 or **loss of or damage to Germplasm or Samples while in Provider's custody**."
- Side Letter § 4.1 (uncapped): "a Party's unauthorized disclosure of Confidential Information to a third party."

**Why it matters for Dromoth:**

A sample identity error in genotyping data is potentially catastrophic for a seed company. If Dromoth advances a line based on a wrong genotype call, or crosses two lines that are actually the same line (due to a mix-up), the cost is measured in lost breeding seasons, not in the fee for the affected plate. The 10% service credit is a rounding error against that harm.

The uncapped categories do not clearly cover a data-level identity error. "Loss of or damage to Germplasm or Samples while in Provider's custody" (§ 11.3(d)) refers to the physical material, not the data. A mislabeled plate that results in wrong data being delivered is not "damage to Samples." The narrowed § 11.3(b) (Side Letter) requires "disclosure to a third party," which a sample mix-up between Dromoth's own plates does not involve.

So the practical cap on Dromoth's recovery for a sample identity data error is 12 months' fees (likely several million dollars given the volumes in SOW § 4.1), and indirect/consequential damages (the actual breeding program harm) are excluded by § 11.2.

**Recommended fix:**

- Add to MSA § 11.3 a new sub-clause: "(f) a sample identity failure under Section 3.3(d) of the Service Level Schedule that results in the delivery of inaccurate Results to Customer."
- Alternatively, amend SLS § 3.3(d) to state that a sample identity failure is deemed a breach of MSA § 4.5 (Restricted Handling) for purposes of § 11.3(d), bringing it within the uncapped category.
- At minimum, increase the SL-6 service credit from 10% to 25% and remove it from the 20% monthly ceiling in SLS § 6.4.

---

## Issue 8: Split Governing Law and Forum (MSA vs. Parent Guaranty)

**Where:** MSA §§ 15.1–15.2 (Delaware law; Court of Chancery); Parent Guaranty §§ 9.1–9.2 (Iowa law; Polk County, Iowa courts).

**What the documents say:**

- The MSA is governed by Delaware law with exclusive jurisdiction in the Delaware Court of Chancery.
- The Parent Guaranty is governed by Iowa law with exclusive jurisdiction in Polk County, Iowa state and federal courts.

**Why it matters for Dromoth:**

If Dromoth needs to enforce both the MSA and the Guaranty (e.g., Provider breaches and Dromoth seeks to call on the Guaranty), it must litigate in two forums under two different bodies of law. This creates:
- Risk of inconsistent interpretations of the "Guaranteed Obligations" (which are defined by reference to the MSA, a Delaware-law contract);
- Delay and increased cost;
- Strategic complications (e.g., Provider could argue in Delaware that a particular obligation is not breached, while the Guarantor argues in Iowa that even if breached, the Guaranty's terms limit liability).

The Guaranty § 2.5 allows the Guarantor to assert "any defense, limitation or exclusion of liability that the Provider could assert under the express terms of the Provider Documents." If the Provider Documents are interpreted under Delaware law but the Guaranty is governed by Iowa law, the question of which law's interpretive principles apply to the Provider Documents when asserted as a guaranty defense in Iowa is unclear.

**Recommended fix:**

Amend Parent Guaranty § 9.1 to provide that the Guaranty is governed by Delaware law (consistent with the MSA), or at minimum provide that the "Provider Documents" are to be interpreted in accordance with Delaware law for purposes of the Guaranty. Amend § 9.2 to submit to Delaware jurisdiction (or, alternatively, to non-exclusive jurisdiction in both Delaware and Iowa, with Dromoth entitled to choose).

---

## Issue 9: Joint Press Release Discloses Non-Public Information

**Where:** Joint Press Release (issued March 4, 2026); MSA §§ 8.1 (Confidential Information definition), 8.2(a) (public-domain exclusion), 16.4 (Publicity); Term Sheet § 18.

**What the documents say:**

The press release discloses:
- The array name ("KG-Maize 25K") and marker count (~25,000 SNPs);
- The service modules in detail (DNA extraction, genotyping, event zygosity, purity/identity, bioinformatics support);
- The quality framework (independent quality unit, check lines, certificate of release);
- The data processing approach (pseudonymization, US-only processing, encryption);
- The business continuity plan structure;
- The Parent Guaranty;
- The seasonal submission pattern (summer nursery June–August; winter nursery/DP November–February);
- The location of Keidusk's facility relative to Dromoth's headquarters.

MSA § 8.1 defines Provider's Confidential Information to include "non-public Provider Technology." The array design, marker selection, and calling pipeline are almost certainly non-public Provider Technology before the press release.

**Why it matters for Dromoth:**

1. **Loss of confidentiality.** Once published, the array details are "generally available to the public" under § 8.2(a) and can no longer be protected as Confidential Information. Competitors now know the specifications of the array Dromoth is using.

2. **Competitive intelligence.** The seasonal submission pattern tells competitors when Dromoth makes its key breeding decisions. The detail on the quality framework and data processing tells competitors the operational parameters of Dromoth's genotyping pipeline.

3. **Lock-in signal.** Announcing a "multi-year" exclusive partnership (the press release says "multi-year master services agreement") signals to the market that Dromoth is contractually committed to Keidusk, reducing Dromoth's negotiating leverage and making it harder to switch providers.

4. **§ 16.4 compliance.** The MSA requires "prior written approval of the content." The Term Sheet § 18 contemplated a joint press release "on execution of the Definitive Agreements." It appears the parties agreed, but Dromoth should confirm that its approval was informed and that the content was reviewed by Dromoth's legal and communications teams before release.

**Recommended fix:**

- Confirm internally that Dromoth's approval of the press release content was documented (email, sign-off) to evidence compliance with § 16.4.
- Going forward, require that any future public statement about the relationship be approved by Dromoth's General Counsel and communications team, with a specific list of items that may not be disclosed (seasonal patterns, array specifications, volume forecasts, quality framework details).
- Consider whether the array name and marker count, now public, should be reclassified in Dromoth's internal confidentiality protocols.

---

## Issue 10: Five-Year Record Retention May Be Insufficient for Breeding Programs

**Where:** Quality Agreement § 10.2 (5-year retention); MSA § 6.4 (backup copies for "the retention period specified in the Quality Agreement"); SOW No. 1 § 11.3 (final data transfer within 30 days of SOW expiration).

**What the documents say:**

Provider retains Batch Records, Certificates of Release, chain of custody records, Deviation/CAPA records, and backup copies of delivered Results for **five (5) years** after release or delivery. After that, Provider may destroy them (with 30 days' notice under QA § 10.4).

**Why it matters for Dromoth:**

Maize breeding programs involve multi-year cycles. An inbred line developed today may not reach commercial release for 5–8 years. If a question arises about the genotype of a line that was processed 6 years ago (e.g., a seed purity dispute, a PVP examination, or a need to re-verify a historical cross), the underlying data may have been destroyed. Dromoth's only protection is SOW § 11.3 (final data transfer at SOW expiration) and MSA § 13.7(b) (delivery of all Results and Laboratory Data on termination). But during the term, Dromoth must proactively request and archive data before the 5-year retention period expires.

**Recommended fix:**

- Implement an internal data governance process to request and archive all Results and Laboratory Data from Keidusk at least 6 months before the 5-year retention period expires for any batch.
- Negotiate an extension of the retention period in the Quality Agreement to 8 years (or the duration of the MSA Term plus 3 years, whichever is longer), particularly for Certificates of Release and per-marker genotype calls.
- Add to the SOW a requirement that Provider deliver a complete data archive to Dromoth at the end of each Project Year (not just at SOW expiration), so Dromoth maintains its own copy.

---

## Issue 11: Provider Technology License Is Narrow

**Where:** MSA § 6.2.

**What the documents say:**

"Provider grants Customer a non-exclusive, perpetual, irrevocable, royalty-free, worldwide license to use that Provider Technology **as part of the Deliverable** for Customer's and its Affiliates' internal research, breeding, regulatory and commercial purposes."

**Why it matters for Dromoth:**

The license is limited to Provider Technology "incorporated into any Deliverable" and usable only "as part of the Deliverable." This creates two problems:

1. **Scope.** If Dromoth receives per-marker genotype calls generated by Keidusk's calling pipeline, the pipeline software itself is Provider Technology. But Dromoth's license is to use it "as part of the Deliverable"—i.e., to use the output. Dromoth may not be able to run the pipeline itself on new data, re-process historical data with an updated version, or integrate the pipeline into its own bioinformatics workflow.

2. **Platform changes.** If Keidusk updates its calling pipeline under MSA § 3.7, the new version is not "incorporated into" previously delivered Deliverables. Dromoth's license covers only the version that was in use when the data was generated. If Dromoth later wants to re-call historical data with the new pipeline (e.g., after a reference genome update), it may need a new license.

**Recommended fix:**

Broaden MSA § 6.2 to: "Provider grants Customer a non-exclusive, perpetual, irrevocable, royalty-free, worldwide license to use any Provider Technology incorporated into or used to generate any Deliverable, including in re-processing, re-analysis, and integration into Customer's own bioinformatics workflows, for Customer's and its Affiliates' internal research, breeding, regulatory and commercial purposes."

---

## Issue 12: Service Credit Ceiling May Be Inadequate for Breeding Timeline Harm

**Where:** SLS § 6.4 (20% monthly ceiling); MSA § 7.3; SLS § 6.7.

**What the documents say:**

Total Service Credits in any month are capped at 20% of the Fees under the relevant SOW for that month. Service Credits are "a price adjustment reflecting the reduced value of the Services" and are "without prejudice to Customer's other rights and remedies."

**Why it matters for Dromoth:**

If Keidusk misses turnaround times for an entire month during the summer nursery window, Dromoth's breeders cannot make advancement decisions on time. The cost of a delayed breeding decision (lost season, delayed hybrid testing) far exceeds 20% of the monthly genotyping fees. The "without prejudice" language preserves Dromoth's right to claim actual damages (subject to the § 11 cap and the § 11.2 indirect-damages exclusion) and to terminate for Chronic Failure. But in practice, the indirect-damages exclusion means Dromoth cannot recover the true economic harm of delayed data—only the direct fee refund/credit.

This is a structural limitation of the service credit model. It is not unique to this agreement, but it is worth understanding.

**Recommended fix:**

- Accept the 20% ceiling as a market-standard feature, but ensure that the Chronic Failure thresholds (SLS § 8.1) are calibrated so that Dromoth can exit the relationship before the cumulative harm becomes irrecoverable.
- Consider adding to MSA § 11.3 a new uncapped category: "Provider's failure to meet a Critical Service Level in three or more consecutive Measurement Periods, where such failure causes Customer to miss a planting or advancement deadline identified in a forecast." This is narrow but addresses the most acute scenario.
- Ensure that the quarterly business reviews (Side Letter § 5.3) include a specific discussion of any approach to Chronic Failure thresholds, so Dromoth has early warning.

---

## Issue 13: Conditional Release Shifts Risk to Customer

**Where:** Quality Agreement § 6.5.

**What the documents say:**

"Where **Customer requests it in writing** to meet a planting or advancement deadline, the Quality Unit may release Results for a Batch subject to an open Deviation that is not a Major Deviation."

**Why it matters for Dromoth:**

The default position is that Results are not released until all (non-Major) Deviations are closed. If a minor deviation is open and Dromoth's breeders need the data by a certain date, Dromoth must affirmatively request conditional release in writing. If Dromoth does not make the request, the data is not delivered, the turnaround clock continues to run (potentially generating service credits for Provider's "failure"), but Dromoth's breeders are still waiting.

This creates a perverse incentive: Dromoth may request conditional release to stop the clock, accepting data with a known (minor) quality issue, because the alternative is no data at all.

**Recommended fix:**

- Amend QA § 6.5 to provide that where a non-Major Deviation is open and the Turnaround Time has expired, Provider shall automatically deliver the Results with a clear annotation of the open Deviation, its potential effect, and the expected closure date, unless Customer instructs otherwise. This shifts the default to delivery-with-caveat rather than hold.
- Clarify that the Turnaround Time for service level measurement purposes is satisfied when Results are delivered under this provision (i.e., Provider does not get a service credit for the delay caused by the open Deviation, but Dromoth also does not suffer a service level failure).

---

## Issue 14: Expedited Processing Cap May Be Binding During Seasonal Peaks

**Where:** SOW No. 1 §§ 3.3, 4.3.

**What the documents say:**

- § 3.3: "Expedited Plates shall not exceed twenty percent (20%) of the Plates submitted in any calendar month without Provider's prior written agreement, which Provider shall not unreasonably withhold."
- § 4.3: Submissions are concentrated in two windows: summer nursery (June–August) and winter nursery/DP (November–February).

**Why it matters for Dromoth:**

During peak windows, Dromoth may need to expedite a higher proportion of plates to meet breeding decisions. The 20% cap means that in a month when Dromoth submits, say, 5,000 plates, only 1,000 can be expedited without Provider's agreement. While Provider "shall not unreasonably withhold" consent, this still requires a negotiation in the middle of a time-critical window.

**Recommended fix:**

- Increase the cap to 30% for the months identified in Dromoth's seasonal forecast (June–August, November–February), or
- Provide that the cap is automatically lifted for any month in which Dromoth's forecast (delivered under MSA § 2.6) identifies that month as a peak window, or
- Require Provider to pre-agree to a specified expedited percentage for each peak window at the quarterly business review (Side Letter § 5.3), so there is no mid-month negotiation.

---

## Issue 15: MSA § 13.5(d) Change-of-Control Trigger Is Narrow

**Where:** MSA § 13.5(d).

**What the documents say:**

Customer may terminate if "Provider undergoes a change of control in favor of a person that is engaged, **directly or through an Affiliate**, in the development or commercialization of maize or soybean seed."

**Why it matters for Dromoth:**

This protects Dromoth if Keidusk is acquired by a direct competitor (e.g., a maize or soybean seed company). But it does not protect against:
- Acquisition by a company that is not currently in seed but could enter (e.g., a agricultural chemical company, a biotech firm, or a financial sponsor that later pivots);
- Acquisition by a company in a related but not identical line (e.g., rice, wheat, or vegetable seed);
- A transaction in which the acquirer is not "engaged" in seed at closing but commits to entering the business within 12 months.

Given that the exclusivity in § 3.4 is so broad (any crop, anywhere in the world, including in-house), a change of control to even a tangentially related agricultural company could create competitive concerns.

**Recommended fix:**

Broaden § 13.5(d) to: "Provider undergoes a change of control in favor of a person that is engaged, directly or through an Affiliate, in the development, commercialization, or sale of any plant seed, plant genetic material, or crop protection product, or that controls a company so engaged." Alternatively, give Dromoth a right to terminate on any change of control of Provider, with the burden on Provider to demonstrate that the acquirer is not a competitor.

---

## Issue 16: DPA Indemnity Is One-Way (Customer Indemnifies Provider for Data Protection)

**Where:** DPA § 10.1.

**What the documents say:**

Customer indemnifies Provider for claims arising from Customer's failure to provide notices or obtain consents for Grower Personal Data. There is no corresponding Provider indemnity for claims arising from Provider's breach of the DPA (e.g., a data breach caused by Provider's security failure).

**Why it matters for Dromoth:**

If Keidusk suffers a cyber breach exposing grower personal data (names, farm locations, GPS coordinates), the affected growers could bring claims under state privacy laws (CCPA/CPRA, Iowa CDPA, etc.). DPA § 8.5 provides that Provider reimburses Dromoth's "reasonable documented costs of investigation, notification, credit monitoring and call-center support." But this is a cost-reimbursement provision, not a full indemnity. It does not cover:
- Regulatory fines or penalties imposed on Dromoth as the data controller/business;
- Third-party claims brought directly against Dromoth by affected growers;
- Dromoth's own legal defense costs in responding to those claims.

The MSA § 10.2(b) indemnity covers Provider's "gross negligence or willful misconduct," but a data breach resulting from a security failure may not rise to gross negligence.

**Recommended fix:**

Add to DPA § 10 a reciprocal Provider indemnity: "Provider shall defend, indemnify and hold harmless Customer from and against all claims, suits, proceedings, regulatory investigations, fines and penalties, losses, damages, liabilities, judgments, settlements, costs and expenses arising out of or relating to Provider's breach of this DPA or its processing of Personal Data other than in accordance with Customer's documented instructions."

---

## Issue 17: MSA § 16.5 Non-Solicitation Is Mutual but May Be One-Way in Practice

**Where:** MSA § 16.5.

**What the documents say:**

"During the Term and for twelve (12) months thereafter, neither Party shall directly solicit for employment any employee of the other Party who was **materially involved in the performance of this Agreement**."

**Why it matters for Dromoth:**

The Term is now 5 years (plus renewals). The non-solicitation runs for 12 months after expiration. So Dromoth is bound for at least 6 years. The provision is mutual, but in practice it is more likely to be an issue for Dromoth: Keidusk's relationship manager, bioinformatics staff, and quality personnel who work closely with Dromoth's team may be targets for recruitment by Dromoth (which has a larger headcount and more diverse roles). Dromoth's employees are less likely to be solicited by a specialized lab.

The "materially involved" qualifier helps, but it is subjective. A Keidusk technician who processes Dromoth's plates for two seasons is "materially involved."

**Recommended fix:**

- Narrow the scope to employees who have had "direct and regular contact with Customer's personnel for more than six (6) months in the preceding twelve (12) month period," and
- Add that the restriction does not apply to employees who have been actively seeking employment (as evidenced by engagement with a recruiter or public job postings) before the solicitation.

---

## Issue 18: Certificate of Insurance – Claims-Made Policies and Retroactive Date

**Where:** Certificate of Insurance §§ 6.5, 6.6, 7.2.

**What the documents say:**

The Professional Liability and Cyber Liability policies are **claims-made and reported**. The retroactive date is **January 1, 2019**. Coverage applies only to claims "first made against the Named Insured during the policy period, or any applicable extended reporting period, and reported to the insurer in accordance with policy terms."

The policy period is January 1, 2026 – January 1, 2027. On non-renewal or cancellation, there is an automatic 60-day extended reporting period, and an optional extended reporting period of up to 36 months (purchasable at Provider's cost).

**Why it matters for Dromoth:**

The MSA Term is 5 years (through March 2031) plus 2 years of post-termination insurance (through March 2033). But the current professional liability policy only covers claims first made by January 1, 2027 (plus 60 days ERP). If the policy is not renewed, or if it is renewed with a later retroactive date, there is a coverage gap.

More critically: if a genotyping error occurs in 2026 but is not discovered until 2028 (e.g., a line is advanced based on wrong data and the error is found in field testing two years later), the claim must be "first made" during the policy period in which the error occurred or during an extended reporting period. If the 2026–2027 policy has lapsed and no ERP was purchased, a claim first made in 2028 may not be covered.

MSA § 12.1 requires Provider to maintain insurance "throughout the Term and for at least two (2) years after." But the certificate only evidences coverage through January 2027. Dromoth should receive updated certificates at each renewal (MSA § 12.2 requires this).

**Recommended fix:**

- Track the renewal dates and ensure that replacement certificates are received within 30 days of each renewal, as required by MSA § 12.2.
- Require Provider to confirm in writing that the retroactive date will be maintained on each renewal (the certificate § 7.2 says this is "subject to underwriting acceptance"—Dromoth should push for a contractual commitment).
- Consider requiring Provider to purchase the optional 36-month extended reporting period at the end of the MSA Term (or to maintain tail coverage) as a condition of the insurance covenant. Add this to MSA § 12.1.

---

## Issue 19: MSA § 2.3 Order of Precedence – DPA Ranks First

**Where:** MSA § 2.3.

**What the documents say:**

"In the event of any conflict or inconsistency among them, the following order of precedence applies, in descending order: **DPA (as to Personal Data)**, then MSA, Quality Agreement, Service Level Schedule, Statement of Work."

**Why it matters for Dromoth:**

The DPA ranks first, but only "as to Personal Data." This is appropriate. However, the DPA contains provisions that go beyond Personal Data in scope. For example:
- DPA § 4.4 requires Provider to remove Grower Personal Data from Laboratory Data before using it under MSA § 6.3. This is a restriction on Provider's use of Laboratory Data, not just Personal Data. If there is a conflict between DPA § 4.4 and MSA § 6.3, which controls? The DPA ranks first only "as to Personal Data," so arguably MSA § 6.3 controls for the non-Personal-Data aspects of the Laboratory Data.
- DPA § 13.4 requires chain of custody records to be maintained in pseudonymized form. This conflicts with the Quality Agreement's chain of custody requirements (QA § 5.3), which do not mention pseudonymization. If the QA requires full identification and the DPA requires pseudonymization, the DPA should control (it's "as to Personal Data"), but the boundary is unclear.

**Recommended fix:**

- Clarify in the DPA that § 4.4 (separation from Laboratory Data) applies to all Laboratory Data, not just Personal Data, and that in the event of a conflict with MSA § 6.3, the DPA controls.
- Add to QA § 5.3 a cross-reference: "Chain of custody records shall be maintained in the form required by Section 13.4 of the DPA."
- (This cross-reference is actually already present in QA § 10.2: "Chain of custody records shall be maintained in the form required by Section 13.4 of the DPA." So this particular point is addressed. But the § 4.4 / § 6.3 tension remains.)

---

## Issue 20: No Soybean SOW in Place – Press Release Creates Expectations

**Where:** Joint Press Release §§ 1.3, 3.6, 6.3; Term Sheet § 3.2; SOW No. 1 § 2.2.

**What the documents say:**

- The press release states: "The two companies expect a soybean project to follow once Keidusk completes validation of its soybean array on Dromoth reference lines" and "Keidusk will continue validating its soybean array on Dromoth reference lines during 2026."
- SOW No. 1 § 2.2: "This SOW covers maize (*Zea mays* L.) Samples only. Services for soybean or for any other crop shall be ordered under a separate Statement of Work."
- Term Sheet § 3.2: "A soybean SOW is expected to follow once Provider completes validation of its soybean array on Customer reference lines."

**Why it matters for Dromoth:**

The press release has publicly announced a soybean project. Dromoth's competitors, growers, and business partners now expect a soybean genotyping capability. If the soybean SOW is delayed (e.g., because Keidusk's array validation is slow, or because Dromoth wants to negotiate different terms), Dromoth faces:
- Reputational risk (publicly announced capability not yet available);
- Breeder confusion (soybean program staff may expect genotyping support that is not yet contractually in place);
- Loss of leverage (Keidusk knows Dromoth has publicly committed to the soybean project and may be less flexible on pricing or terms).

Additionally, the exclusivity in MSA § 3.4 already covers soybean (it covers "any crop species anywhere in the world"). So Dromoth cannot send soybean samples to another provider while waiting for the Keidusk soybean SOW.

**Recommended fix:**

- Set a target date for the soybean SOW (e.g., Q3 2026) and track Keidusk's validation progress at the quarterly business reviews.
- If validation is not complete by the target date, negotiate a Change Order or interim SOW that allows Dromoth to submit soybean samples on a pilot basis, or a carve-out from § 3.4 exclusivity for soybean until the soybean SOW is executed.
- Ensure that any reference to the soybean project in future communications is qualified ("pending completion of array validation and execution of a separate SOW").

---

## Summary of Priority Actions

| Priority | Issue | Action | Timing |
|----------|-------|--------|--------|
| **Critical** | #2 – Results definition / § 6.3 data use | Negotiate amendment to MSA § 6.3 or precedence override | Before next SOW or Change Order |
| **Critical** | #1 / #5 – Exclusivity scope and capacity condition | Negotiate amendment to MSA § 3.4 | Before next SOW or Change Order |
| **High** | #3 – Narrowed uncapped liability | Restore or broaden MSA § 11.3(b) | Next amendment cycle |
| **High** | #7 – Sample identity error remedy | Add to MSA § 11.3 or amend SLS | Next amendment cycle |
| **High** | #4 – SOW 2-year term gap | Negotiate SOW extension or auto-renewal | By Q4 2027 (12 months before expiry) |
| **Medium** | #6 – IP gap for data-derived improvements | Amend MSA § 6.6 | Next amendment cycle |
| **Medium** | #8 – Split governing law/forum | Amend Guaranty § 9 | Next amendment cycle |
| **Medium** | #16 – One-way DPA indemnity | Add reciprocal Provider indemnity to DPA | Next DPA review |
| **Medium** | #18 – Claims-made insurance / retroactive date | Track renewals; require contractual retroactive date commitment | Ongoing; at each renewal |
| **Medium** | #20 – Soybean SOW timing | Set target date; add exclusivity carve-out if needed | Q2 2026 |
| **Lower** | #9 – Press release disclosure | Document approval; restrict future disclosures | Immediate (internal) |
| **Lower** | #10 – Record retention | Implement internal data archiving process; negotiate extension | By 2028 |
| **Lower** | #11 – Provider Technology license | Broaden MSA § 6.2 | Next amendment cycle |
| **Lower** | #13 – Conditional release | Amend QA § 6.5 | Next QA review (QA § 12.2) |
| **Lower** | #14 – Expedited cap | Pre-agree peak-window percentages | At next quarterly business review |
| **Lower** | #15 – Change-of-control trigger | Broaden MSA § 13.5(d) | Next amendment cycle |
| **Lower** | #17 – Non-solicitation | Narrow scope | Next amendment cycle |
| **Lower** | #19 – DPA/MSA precedence boundary | Clarify DPA § 4.4 scope | Next DPA review |