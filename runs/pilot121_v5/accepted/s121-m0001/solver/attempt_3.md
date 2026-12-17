# MEMORANDUM

**TO:** [Partner Name], M&A Partner
**FROM:** [Associate Name]
**DATE:** October 14, 2026
**RE:** Project Vesper – Buyer Exposure Review: Stock Purchase from Peisath Holdings LLC (Olvenna Specialty Pharmaceuticals, Inc.)

---

## Purpose

Per your request, I have reviewed all eight documents in the matter folder. Below are the issues I identified, prioritized by significance to Tarin. For each issue I cite the document and section, explain why it matters, and recommend a fix.

---

## TIER 1 – Critical Issues

### Issue 1: Kestrel API Supply Agreement Not a Required Closing Consent

**Where:** SPA § 7.2(d) (Conditions to Buyer's Obligations); Disclosure Schedule, Schedule 3.4, Item 3; Schedule 3.8, Item 10(a); Schedule 3.8, Item 6(a)

**The Problem.** Section 7.2(d) lists only two Required Consents: Ostrander Properties (lease) and Norvel University (patent license). The Kestrel Supply Agreement is conspicuously absent. Yet the Disclosure Schedule reveals that Kestrel API Sciences GmbH is "the sole source of the active pharmaceutical ingredient for the Product named in the Regulatory Authorizations" (Schedule 3.4, Item 3), and Section 16.4 of the Kestrel Supply Agreement provides that "Supplier may terminate this Agreement upon thirty (30) days' notice to Purchaser upon any Change of Control of Purchaser effected without Supplier's prior written consent." The Kestrel agreement is also identified in Schedule 3.8, Item 10(a) as a contract whose termination "would reasonably be expected to have a Material Adverse Effect."

**Why It Matters.** If Tarin closes without securing Kestrel's consent, Kestrel can terminate the supply agreement on 30 days' notice post-Closing. The Company would then have no API source for Olvexa. Because this is an extended-release injectable with a proprietary microsphere formulation (Aubrecht Polymers excipient, Halvorsen fill-finish), qualifying a second API source would take years and likely require an NDA supplement. The loss of the Kestrel agreement would effectively destroy the value of the $412 million acquisition. Tarin currently has no contractual right to walk away if Kestrel signals it will not consent.

**Recommended Fix.** Before Closing: (a) add Kestrel's consent to Section 7.2(d) as a third Required Consent, or (b) at minimum, require Seller to deliver Kestrel's written confirmation of non-termination (or a consent) as a Seller closing deliverable under Section 2.6. If Seller resists making it a formal condition, require a specific indemnity in the SPA for loss of the Kestrel agreement post-Closing, and negotiate a side letter from Kestrel confirming it will not exercise its termination right. Given the sole-source nature of the API, I recommend we treat this as a walk-away item.

---

### Issue 2: TSA Section 8.2 – Overly Broad and Uncapped Indemnity from Tarin to Seller

**Where:** TSA § 8.2 (Indemnification by Recipient); TSA § 9.2(c) (Exclusions from Cap)

**The Problem.** Section 8.2 provides that Tarin (Recipient) shall indemnify Seller (Provider) for "any and all Losses arising out of or relating to the Services or Recipient's or the Company's receipt or use of the Services, **whether caused in whole or in part by the negligence of Provider**, except to the extent such Losses are finally determined to have resulted from the fraud of Provider." Section 9.2(c) then excludes Section 8.2 obligations from the liability cap in Section 9.1.

Compare this to Section 8.1, under which Seller indemnifies Tarin only for (a) gross negligence or willful misconduct, or (b) breach of confidentiality. The asymmetry is stark: Seller's indemnity to Tarin requires gross negligence; Tarin's indemnity to Seller triggers on ordinary negligence.

**Why It Matters.** The TSA covers pharmacovigilance services, including 15-day FDA alert reports and safety database management. If Seller's personnel negligently miss a reporting deadline or misprocess a case file, and a patient or the FDA brings a claim against the Company, Tarin would be contractually obligated to indemnify Seller for those losses—even though Seller's own negligence caused them. The indemnity is uncapped. In a product liability or regulatory enforcement scenario, this could expose Tarin to eight-figure losses for which Seller is at fault.

**Recommended Fix.** Amend Section 8.2 to track the standard in Section 8.1: Tarin's indemnity should cover only (a) Tarin's or the Company's own negligence or willful misconduct, or (b) Tarin's breach of the TSA. Delete the phrase "whether caused in whole or in part by the negligence of Provider." If Seller insists on retaining some broad language, at minimum add an exclusion for Losses "to the extent caused by the negligence, gross negligence, or willful misconduct of Provider or its personnel." Also remove Section 8.2 from the cap exclusions in Section 9.2(c) so that, if the broad language remains, at least the cap applies.

---

### Issue 3: Escrow Release at 18 Months Leaves Tarin Unsecured for 36-Month Regulatory Claims; Non-Recourse Provision Compounds the Risk

**Where:** SPA § 2.3 (Escrow; Escrow Release Date at 18 months); SPA § 10.1 (Survival: regulatory reps at 36 months; Regulatory Failure and Tax indemnities until 60 days after statute of limitations); SPA § 12.13 (Non-Recourse); Disclosure Schedule, Schedule 3.15, Item 1 (Company in Peisath Capital Partners consolidated tax group)

**The Problem.** The $20.6 million escrow is released to Seller at 18 months post-Closing (less pending claims). However:
- Regulatory representations (Section 3.11) survive 36 months (SPA § 10.1).
- The standalone Regulatory Failure indemnity (Section 10.2(c)) and pre-Closing Tax indemnity (Section 10.2(d)) survive until 60 days after the applicable statute of limitations (SPA § 10.1).

After month 18, Tarin's only security for these longer-surviving claims is an unsecured promise from Peisath Holdings LLC. Section 12.13 (Non-Recourse) provides that the SPA "may be enforced only against the Parties," with no recourse to Peisath's members, managers, or parent (Peisath Capital Partners, L.P.). Peisath Holdings LLC is a holding company that will have received the full Purchase Price (minus escrow) at Closing. There is no covenant requiring it to retain assets to secure post-escrow indemnification obligations.

**Why It Matters.** For a specialty pharmaceutical company, the most likely post-Closing claims will be regulatory (e.g., a latent FDA compliance issue, a product liability claim tied to a pre-Closing manufacturing defect, or a pre-Closing tax assessment from the consolidated group). These often surface 18–36 months post-Closing. If the escrow is released and Peisath Holdings LLC has distributed its proceeds to Peisath Capital Partners, Tarin's recovery may be illusory. The $20.6 million escrow (5% of the deal) is the only real security, and it walks at month 18.

**Recommended Fix.** Two options, in order of preference:
1. **Extend the escrow release for regulatory and tax claims.** Split the escrow: release 75% ($15.45M) at 18 months for general rep claims, and retain 25% ($5.15M) until 36 months (or the later of 36 months and 60 days after the applicable statute of limitations for tax) for regulatory and tax claims. This requires amending SPA § 2.3 and the Escrow Agreement § 4.3.
2. **If Seller resists a longer escrow, require a parent guarantee or letter of credit.** Given the non-recourse provision, a guarantee from Peisath Capital Partners, L.P. (the common parent identified in Schedule 3.15, Item 1) would provide real credit support. Alternatively, require Seller to maintain a minimum net worth or to post a standby letter credit for the regulatory/tax tail period.

If neither is achievable, at minimum confirm that the Pending Claim Amount mechanism in Escrow Agreement § 4.3–4.4 will effectively hold back funds for any regulatory claim noticed before month 18, and calendar a reminder to assess potential regulatory exposure at month 12 to ensure timely Claim Notices.

---

## TIER 2 – Significant Issues

### Issue 4: TSA Section 14.3 – Seller's Unilateral Right to Assign or Subcontract

**Where:** TSA § 14.3 (Assignment and Subcontracting)

**The Problem.** "Provider may assign this Agreement, in whole or in part, or delegate or subcontract the performance of any of the Services, to any Person without Recipient's consent." There is no quality, regulatory-compliance, or data-security condition on the assignee.

**Why It Matters.** The TSA covers pharmacovigilance (including safety database operation and FDA submissions) and regulatory affairs. These are highly regulated functions. If Seller assigns the PV services to a low-cost subcontractor with no FDA experience, the quality of adverse event processing could degrade, creating regulatory risk for the Company (the NDA holder). Tarin has no consent right and no standard to which the subcontractor must conform. Section 3.7 (Personnel) only requires "commercially reasonable efforts to keep continuity among the key personnel"—a weak standard.

**Recommended Fix.** Amend Section 14.3 to require Recipient's prior written consent (not to be unreasonably withheld) for any assignment or subcontracting of the Pharmacovigilance Services or Regulatory Affairs Services. For Distribution Services, consent may be less critical. Add a requirement that any subcontractor meet the Service Standard (TSA § 3.2) and comply with applicable Healthcare Laws, and that Provider remains fully liable for subcontractor performance.

---

### Issue 5: TSA Liability Cap Is Only Six Months of Fees

**Where:** TSA § 9.1 (Cap)

**The Problem.** The aggregate liability of each Party under the TSA is capped at "the total fees paid under the TSA in the 6 months preceding the claim." If monthly cost-plus fees are, for example, $400,000 (a reasonable estimate for PV + RA + Distribution on a product of this scale), the cap is approximately $2.4 million.

**Why It Matters.** While the exclusions in Section 9.2 (fraud, Regulatory Failure in PV, Section 8.2 obligations, confidentiality breach) provide important carve-outs, the base cap is very low for a 12-month transition of critical regulated services. If a non-excluded claim arises—for example, a distribution services error causing lost revenue or a data migration failure—the recovery is limited to roughly $2.4 million.

**Recommended Fix.** Increase the cap to the total fees paid or payable over the full Term (12 months), or to a fixed dollar amount (e.g., $5 million). At minimum, confirm that the Section 9.2(b) exclusion (Regulatory Failure in PV) is broad enough to cover any scenario where Provider's PV performance causes an FDA enforcement action, product recall, or patient harm claim.

---

### Issue 6: Back-Office Services Gap – No Transition Coverage for Finance, HR, and IT

**Where:** LOI § 5.1 (references "certain back-office services"); Disclosure Schedule, Schedule 3.8, Item 9 (Administrative and Shared Services Agreement covers "pharmacovigilance, regulatory affairs, distribution support, finance, human resources and information technology services"); SPA § 5.11 (terminates all intercompany arrangements at Closing); TSA (covers only PV, RA, and Distribution)

**The Problem.** The intercompany Administrative and Shared Services Agreement provides finance, HR, and IT services in addition to the three functions covered by the TSA. Section 5.11 terminates that agreement at Closing. The TSA does not include finance, HR, or IT services. The LOI referenced "back-office services" in the transition context, but the final TSA omitted them.

**Why It Matters.** On Day 1, the Company loses its finance, HR, and IT support infrastructure. If Tarin is not prepared to absorb these functions immediately, there is an operational gap. Payroll, accounts payable/receivable, IT helpdesk, and HR administration could experience disruption. For a company with active product distribution and regulatory obligations, even a brief finance or IT outage could create compliance or commercial issues.

**Recommended Fix.** Confirm with Tarin's integration team that finance, HR, and IT functions are fully stood up by the Closing Date. If there is any uncertainty, negotiate a short-term (30–60 day) extension of the relevant back-office services under the TSA or a separate side agreement. At minimum, require Seller to deliver a transition plan for these functions as part of the closing deliverables.

---

### Issue 7: Norvel University Patent License Consent – Timing and Leverage Risk

**Where:** SPA § 7.2(d)(ii); Disclosure Schedule, Schedule 3.4, Item 2; Deal Team Notes § 4.1(b)

**The Problem.** Norvel University's consent to the change of control under the Exclusive Patent License Agreement is a condition to Closing. The consent request was sent September 24; Norvel's office indicated a 3–4 week review, with a draft expected mid-to-late October. The license covers four patents (two U.S., one EP, one CA) that are essential to the Product, and U.S. Pat. No. 10,387,512 is listed in the Orange Book for the NDA. Under Section 13.2(d) of the license (as summarized in Schedule 3.4, Item 2), Norvel may terminate on 60 days' notice if the change of control occurs without consent.

**Why It Matters.** If Norvel delays beyond the target Closing window (second half of November per Deal Team Notes § 2.5), the Closing is pushed. More concerning, if Norvel uses the consent process to extract economic concessions (e.g., increased royalty rates, additional milestones, or a consent fee), Tarin's deal economics are affected. The SPA provides that "neither Buyer nor the Company shall be required to pay any consent fee or make any material concession" (SPA § 5.4), but "material" is ambiguous.

**Recommended Fix.** Monitor the Norvel process closely. If Norvel's draft consent includes any economic terms beyond a standard change-of-control acknowledgment, escalate immediately. The SPA gives Tarin the right to require the consent be "in form and substance reasonably satisfactory to Buyer" (§ 7.2(d)), so Tarin has leverage to reject a consent that imposes new obligations. Confirm the Outside Date (February 26, 2027) provides sufficient runway, and that the Board consent's authorization to extend to March 31, 2027 (Board Consent § 6.2 proviso) is available if needed.

---

## TIER 3 – Moderate Issues

### Issue 8: $3.09 Million Deductible and $75,000 De Minimis Threshold

**Where:** SPA § 10.5(b) (Deductible); § 10.5(c) (De Minimis)

**The Problem.** Tarin must absorb the first $3,090,000 in aggregate losses from general rep breaches before any recovery, and no individual claim under $75,000 counts. The deductible is a true deductible (not a tipping basket): Seller is liable only for losses "in excess of" the Deductible.

**Why It Matters.** In a pharmaceutical company acquisition, the most common post-Closing claims tend to be individual and moderate in size (a specific contract issue, a particular tax item, a regulatory filing gap). The $75,000 de minimis filters out small claims, and the $3.09 million deductible means Tarin bears the first significant tranche of losses. On a $412 million deal, 0.75% is within market, but combined with the 10% cap and the 18-month escrow release, Tarin's effective recovery protection is narrower than it appears.

**Recommended Fix.** This is a negotiated business term and likely not worth reopening at this stage. However, ensure the deal team is aware of the practical effect: Tarin should be aggressive in identifying and aggregating related claims (the de minimis applies to "any individual claim (or series of related claims arising from the same or substantially similar facts)") to maximize the chance of crossing the deductible threshold. Document all potential issues promptly post-Closing.

---

### Issue 9: $6.5 Million Pre-Signing Dividend Reduces Closing Cash

**Where:** Disclosure Schedule, Schedule 3.7, Item 1; SPA § 2.2(d) (Closing Payment formula includes Estimated Closing Cash)

**The Problem.** On July 31, 2026—after the June 30, 2026 Balance Sheet Date but before signing—the Company paid a $6.5 million cash dividend to Seller. This is disclosed as an exception to the "Absence of Certain Changes" representation. The dividend reduces the Company's cash at Closing, which flows through the Purchase Price adjustment (SPA § 2.2(d)(ii): the Closing Payment includes "the Estimated Closing Cash").

**Why It Matters.** The dividend is properly disclosed and should be reflected in the Target Working Capital and the Estimated Closing Statement. However, Tarin should confirm that (a) the financial model used for the fairness opinion and board approval accounts for the reduced cash, and (b) the Target Working Capital of $18,750,000 was set with full knowledge of the dividend. The Deal Team Notes (§ 5.4) indicate working capital is "tracking near target," which suggests the team is aware. This is a confirmatory item, not a defect.

**Recommended Fix.** Confirm with the financial advisor that the sources-and-uses and the fairness opinion reflect the post-dividend cash position. No contractual change needed.

---

### Issue 10: TSA Service Standard Uses "Substantially the Same" Language

**Where:** TSA § 3.2(a)

**The Problem.** The Service Standard requires Provider to perform services "with substantially the same scope, priority, quality, timeliness and level of care with which those services were performed for the Company in the twelve (12) months before the Closing Date." The word "substantially" introduces a materiality qualifier that could allow Seller to argue that minor degradations in service quality do not constitute a breach.

**Why It Matters.** For pharmacovigilance, "substantially the same timeliness" is not good enough—FDA reporting deadlines (e.g., 15-day alert reports) are absolute. A delay of even one day can constitute a regulatory violation. The "substantially" qualifier could give Seller an argument that a near-miss on a deadline was "substantially" compliant.

**Recommended Fix.** For the Pharmacovigilance Services specifically, add language that compliance with all Healthcare Law deadlines (including 21 C.F.R. § 314.80 reporting timelines) is an absolute requirement not subject to the "substantially" qualifier. Alternatively, define "Service Standard" for PV services to include "full and timely compliance with all applicable reporting deadlines under Healthcare Laws."

---

### Issue 11: Veritrace Safety Database License – Open Question for Parallel Run

**Where:** Disclosure Schedule, Schedule 3.8, Item 3(c) (Software License and Hosting Agreement with Veritrace Safety Systems, Inc.); Deal Team Notes § 7.3(a); TSA § 6.2 (Return of Data)

**The Problem.** The Company's safety database is hosted on a Veritrace system under a Software License and Hosting Agreement. The Deal Team Notes indicate that VP, Drug Safety plans a parallel run of the old and new safety databases by month 9 of the TSA term, and will "raise with Veritrace whether the Company's existing license... can be used during the parallel run." This question is unresolved.

**Why It Matters.** If the Veritrace license does not permit the Company (as opposed to Seller/Provider) to directly access or export the database for a parallel run, the migration could be delayed. A delay in safety database migration extends the period during which Seller controls the Company's safety data, increasing operational and regulatory risk. TSA § 6.2 requires Provider to deliver all Recipient Data (including "a complete export of the safety database and audit trails") within 30 days after the end of the service period, but the format and usability of that export for a validated system cutover is not specified.

**Recommended Fix.** Resolve the Veritrace license question before Closing. If the license restricts direct Company access, negotiate with Veritrace (through the Company, with Seller's cooperation under TSA § 3.4) to confirm that a parallel run is permitted. Add a specific milestone to the Migration Plan requiring Veritrace to cooperate with the export and validation process.

---

### Issue 12: Key Employee Agreement as Closing Condition – Deal Certainty Risk

**Where:** SPA § 7.2(f); Key Employee Agreement § 2.1–2.2; Deal Team Notes § 8.1

**The Problem.** The CTO's continued employment and the Key Employee Agreement's remaining in full force are conditions to Tarin's obligation to close. If Dr. Ashby resigns, is terminated, or repudiates the agreement between now and Closing, Tarin can walk away. Conversely, this gives Dr. Ashby (and by extension Seller, who has an interest in closing) leverage: if Dr. Ashby becomes dissatisfied with integration plans, the deal could be put at risk.

**Why It Matters.** The CTO leads manufacturing, CMC, and supply chain for the Product. His departure would be a significant operational and regulatory risk (the Product requires ongoing CMC oversight for the NDA). The condition is protective for Tarin, but it introduces a single-point-of-failure for deal certainty during the pre-Closing period. The Deal Team Notes (§ 8.1) indicate Dr. Ashby is "constructive in early integration conversations," which is reassuring.

**Recommended Fix.** No contractual change needed—the condition is appropriate. Operationally, ensure that (a) the bring-down confirmation (CEO email + Seller's officer's certificate) is airtight on the Closing Date, and (b) Tarin's integration communications with Dr. Ashby are managed carefully to avoid anything that could be characterized as a "material diminution in title, authority, duties or responsibilities" (Key Employee Agreement § 6.4(b)). Note that the Good Reason definition already carves out the expected integration into Tarin's org structure, which is protective.

---

## Summary Table

| # | Issue | Document / Section | Risk Level | Recommended Action |
|---|---|---|---|---|
| 1 | Kestrel API consent not a closing condition | SPA § 7.2(d); Disc. Sched. 3.4(3) | **Critical** | Add as Required Consent or require side letter; walk-away item |
| 2 | TSA § 8.2 broad, uncapped indemnity from Tarin | TSA §§ 8.2, 9.2(c) | **Critical** | Amend to exclude Provider negligence; cap the indemnity |
| 3 | Escrow releases at 18 mo; regulatory/tax claims survive longer; non-recourse | SPA §§ 2.3, 10.1, 12.13 | **Critical** | Split escrow or require parent guarantee / letter of credit |
| 4 | Seller can assign TSA without consent | TSA § 14.3 | Significant | Require consent for PV/RA services; subcontractor must meet Service Standard |
| 5 | TSA cap = 6 months of fees only | TSA § 9.1 | Significant | Increase to full Term fees or fixed $5M |
| 6 | No transition coverage for finance/HR/IT | LOI § 5.1; SPA § 5.11; TSA (scope) | Significant | Confirm Day 1 readiness or negotiate short-term extension |
| 7 | Norvel consent timing and potential concessions | SPA § 7.2(d)(ii); Disc. Sched. 3.4(2) | Significant | Monitor; reject any economic terms beyond standard CoC acknowledgment |
| 8 | $3.09M deductible; $75K de minimis | SPA §§ 10.5(b)–(c) | Moderate | No change; aggregate related claims post-Closing |
| 9 | $6.5M pre-signing dividend | Disc. Sched. 3.7(1) | Moderate | Confirm reflected in model and fairness opinion |
| 10 | "Substantially the same" service standard | TSA § 3.2(a) | Moderate | Add absolute deadline compliance for PV services |
| 11 | Veritrace database license for parallel run | Disc. Sched. 3.8(3)(c); Meeting Notes § 7.3(a) | Moderate | Resolve before Closing; add Migration Plan milestone |
| 12 | CTO as closing condition – deal certainty | SPA § 7.2(f); KEA §§ 2.1–2.2 | Moderate | No change; manage integration communications carefully |

---

## Additional Observations (No Action Required but Noted for Awareness)

- **Materiality Scrape (SPA § 10.4):** Favorable to Tarin. Materiality qualifiers are scraped for both breach determination and damages calculation, except in § 3.7(b) and the "Material Contracts" definition. This means even immaterial inaccuracies in Seller's reps are actionable (subject to the deductible and de minimis).

- **Regulatory Failure Indemnity (SPA § 10.2(c)):** This is a standalone indemnity not tied to a rep breach. It is not subject to the 10% cap, the deductible, or the de minimis. It survives until 60 days after the applicable statute of limitations. This is a strong protection for Tarin, but its value is diminished by the escrow release timing (Issue 3 above).

- **Non-Compete (SPA § 5.8):** Three years, limited to "extended-release injectable product containing the same active pharmaceutical ingredient." This does not prevent Seller from developing a different formulation (e.g., oral, subcutaneous) of the same API, or an extended-release injectable of a different API. Given that Seller is a larger pharmaceutical company (Peisath Capital Partners), this scope may be narrower than ideal, but it is consistent with the LOI and is enforceable under Delaware law with the reformation clause in § 5.8(c).

- **D&O Tail (SPA § 5.10; Disc. Sched. 3.17):** The six-year tail is to be bound at Seller's expense before Closing. The Deal Team Notes (§ 6.2) confirm the binder is in progress. Ensure it is added to Seller's closing deliverables.

- **HSR Timing (Deal Team Notes § 3):** Waiting period expires November 2, 2026. This is on track for a late-November Closing. No issues identified.

---

I am available to discuss any of these items in more detail or to begin drafting the proposed amendments for Issues 1–5.