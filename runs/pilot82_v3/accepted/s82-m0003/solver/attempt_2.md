# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [●]
**RE:** Review of Execution Drafts — Glebeisk / Sogeirt / Coldline Immersion Systems, Inc. Stock Purchase

---

## Issues Requiring Immediate Attention

I have flagged four items below that I believe need your attention before we respond to Seller's counsel. Each represents a material economic or risk-allocation issue that departs from what was agreed in the LOI or that creates an unacceptable exposure for Glebeisk.

---

## 1. Conflict in the Definition of "Cost" for Transition Services

**Where it appears:**
- SPA § 1.1 (Definitions): "Cost means Seller's actual out-of-pocket cost, **without markup or overhead allocation**, incurred in providing the applicable service to the Company, as reasonably documented by Seller."
- TSA § 1.1 (Definitions): "Cost means, with respect to any Transition Service, Provider's **fully burdened cost** of providing such Transition Service. Fully burdened cost includes the direct salaries, wages and benefits of Provider personnel performing the Transition Service (pro-rated by time spent), third-party fees and license charges, **and an allocation of Provider's general and administrative overhead, facilities, information technology and depreciation expense**, determined in accordance with Provider's internal cost allocation methodology as consistently applied to its business units during the 12 months before the Closing Date, **plus fifteen percent (15%)**."
- LOI § 4.1: services "would be priced at Seller's actual cost."
- SPA § 6.9: "Seller shall provide, or cause its Affiliates to provide, the Transition Services to the Company **at Cost** during the Transition Period."

**Why it matters to Glebeisk:**
SPA § 11.12 (Order of Precedence) provides that "the Transition Services Agreement shall control with respect to the terms, fees and performance of the Transition Services." The TSA's definition of "Cost" therefore governs. The practical effect is that the Company (now a Glebeisk subsidiary) will pay Seller's fully loaded cost—including allocated G&A overhead, facilities, IT and depreciation—plus a 15% margin. This is materially more expensive than the "actual out-of-pocket cost, without markup or overhead allocation" that the SPA defines and that the LOI contemplates. For a 120-day transition covering ERP, payroll, procurement and warehouse operations, the delta could be significant. More importantly, it contradicts the commercial deal as documented in the LOI and the SPA's own defined term.

**Recommended fix:**
Conform TSA § 1.1 to the SPA definition. Either (a) delete the TSA's standalone "Cost" definition so that the SPA definition applies by reference (TSA § 1.1 already states "Capitalized terms used but not defined in this Agreement have the meanings given to them in the Purchase Agreement"), or (b) replace the TSA definition with "Cost has the meaning set forth in Section 1.1 of the Purchase Agreement." If Seller resists eliminating the 15% entirely, a fallback would be to cap the overhead allocation at a documented percentage and remove the 15% add-on, but the starting position should be the SPA definition.

---

## 2. Product Warranty and Inventory Representations Survive Only 120 Days

**Where it appears:**
- SPA § 9.1 (Survival): "the representations and warranties in Section 3.17 (Product Warranty; Product Liability) and Section 3.18 (Inventory) shall survive the Closing until the earlier of (i) 18 months after the Closing Date and (ii) the last day of the Transition Period."
- SPA § 1.1: "Transition Period means the term of the Transition Services Agreement."
- TSA § 2.1: The Term is 120 days after the Closing Date.

**Why it matters to Glebeisk:**
The "earlier of" formulation means these representations survive only 120 days post-closing. The Company manufactures complex thermal equipment (CDUs, immersion tanks, heat exchangers) with an installed base at hyperscale data center sites. Product defects—coolant leaks, pump failures, seal degradation, thermal performance shortfalls (the very failure modes enumerated in SPA § 3.17(c))—may not manifest for months after a unit is deployed. A 120-day survival period is insufficient to protect Glebeisk against latent product defects that existed at closing.

This gap is compounded by the insurance program. The product recall policy (Insurance Cover Letter § 3.4) is subject to a retroactive date of [●], 2026 (presumably the Closing Date), and the Technology E&O policy (Insurance Cover Letter § 3.5) has "a retroactive date equal to the Closing Date." If the retroactive dates are the Closing Date, neither policy will respond to claims arising from pre-closing manufacturing defects. The result is a window in which Glebeisk has neither an indemnification claim against Seller nor insurance coverage for product defects that existed at closing but surface after day 120.

**Recommended fix:**
Delete clause (ii) from SPA § 9.1 so that Sections 3.17 and 3.18 survive for the full 18-month general period. If Seller insists on a shorter period for inventory (which is more reasonable given the Reno warehouse count within 10 days of closing per TSA Schedule A-4), we could accept a split: inventory reps survive until the earlier of 18 months or 90 days after the joint physical inventory count, but product warranty reps should survive the full 18 months. Separately, we should confirm with Ondermere that the product recall and Technology E&O retroactive dates extend back to at least January 1, 2024 (or the date of the earliest audited financials) to cover the installed base.

---

## 3. Buyer Indemnifies Seller for All Losses Under the Vantorre Parent Guaranty, Including Pre-Closing

**Where it appears:**
- SPA § 1.1: "Seller Credit Support means the Parent Guaranty dated as of March 3, 2023, made by Seller in favor of Vantorre Cloud Infrastructure, LLC, guaranteeing the obligations of the Company under the Vantorre MSA, including the Company's obligations in respect of performance credits and liquidated damages thereunder."
- SPA § 9.3(c): "Buyer shall indemnify, defend and hold harmless Seller Indemnitees from and against any and all Losses incurred by any Seller Indemnitee arising out of or resulting from: … (c) any and all Losses under or in respect of the Seller Credit Support, **whether arising before or after the Closing**."
- SPA § 5.1(h): The Seller Credit Support is carved out from the requirement to terminate intercompany contracts at closing (it survives).
- SPA § 3.24: The Seller Credit Support is the sole disclosed affiliate transaction.

**Why it matters to Glebeisk:**
The Vantorre MSA is the Company's principal customer agreement (it is specifically identified in SPA § 3.9(a)(i) as a Material Contract involving payments in excess of $1,000,000). The MSA includes performance credits and liquidated damages. Seller's Parent Guaranty backs the Company's obligations under that MSA.

Section 9.3(c) requires Buyer to indemnify Seller for *all* losses under the guaranty, "whether arising before or after the Closing." This means that if Vantorre asserts a claim for a pre-closing performance failure (e.g., a missed delivery in Q4 2025 that triggers liquidated damages) and recovers from Seller under the guaranty, Buyer must reimburse Seller in full. This effectively strips the Vantorre MSA out of the general indemnification framework: Buyer cannot look to Seller under § 9.2(a) (breach of the § 3.9(b) representation that no Material Contract is in material breach) because § 9.3(c) makes Buyer the ultimate bearer of that risk.

The "exclusive remedies" provision (SPA § 9.9) further compounds the problem: post-closing, the indemnification article is the sole remedy. If § 9.3(c) channels all Vantorre MSA risk to Buyer, the § 3.9(b) representation becomes illusory with respect to the Vantorre MSA.

**Recommended fix:**
Amend SPA § 9.3(c) to delete "whether arising before or after the Closing" and replace with "arising after the Closing." Pre-closing losses under the Seller Credit Support should remain subject to Seller's general indemnification under § 9.2(a) (breach of the § 3.9 representation) and § 9.2(c) (pre-closing taxes, if applicable). Alternatively, if Seller's position is that the guaranty is a credit enhancement for the Company's ongoing obligations (and therefore naturally Buyer's risk post-closing), we should at minimum confirm through diligence that the Company is not currently in breach of the Vantorre MSA and that no performance credits or liquidated damages are accrued or accruing as of the Closing Date. If any are, they should be reflected in the Estimated Closing Working Capital or deducted from the Purchase Price.

---

## 4. TSA Permits Seller to Subcontract All Services Without Company Consent

**Where it appears:**
- TSA § 11.3 (Assignment): "Provider may assign, delegate or subcontract this Agreement or any of its rights or obligations hereunder, **including the performance of any Transition Service, in whole or in part, to any Person without the consent of Recipient**."

**Why it matters to Glebeisk:**
The Transition Services include ERP (with access to the Company's general ledger, BOMs, production planning and inventory data), payroll (with access to employee personal information and tax data), procurement (issuing POs in the Company's name) and warehouse operations (physical custody of Company inventory). TSA § 11.3 allows Seller to hand any or all of these functions to an unknown third party—potentially a competitor or a financially unstable entity—without the Company's approval. The data protection and confidentiality provisions (TSA Articles 6 and 7) would bind the subcontractor only if the subcontractor agrees to them, and TSA § 3.3 states that "Provider shall determine the personnel who perform the Transition Services" with only a "commercially reasonable efforts" standard for continuity.

**Recommended fix:**
Amend TSA § 11.3 to require that Provider obtain Recipient's prior written consent (not to be unreasonably withheld) before assigning or subcontracting any Transition Service, or at minimum before subcontracting any service that involves access to Recipient Data. If Seller resists a consent requirement, accept a requirement that any subcontractor (a) be bound by confidentiality and data protection obligations no less protective than TSA Articles 6 and 7, (b) have no conflict of interest with the Company's business, and (c) be financially capable of performing the service. Provider should remain primarily liable for subcontractor performance.

---

## Additional Issues

### 5. Target Working Capital Is a Placeholder

**Where it appears:** SPA Schedule 2.5, ¶ 1: "[●] (to be inserted from the agreed working capital model delivered by Seller and accepted by Buyer prior to execution)."

**Why it matters:** The entire purchase price adjustment mechanism (SPA § 2.5) turns on this number. If it is not agreed and inserted before execution, the Closing Payment calculation in § 2.3(a) cannot be completed, and the post-closing true-up will be disputed by definition.

**Recommended fix:** Confirm that the working capital model has been agreed and that the Target Working Capital figure is inserted in Schedule 2.5 before we circulate for signature. If it has not been agreed, this is a condition to our signing.

---

### 6. Mexican Subsidiary Variable Capital Is a Placeholder

**Where it appears:** Side Letter § 2.2 (new SPA § 3.25(f)): "the variable portion is MXN [●]." Side Letter Annex A: "Variable social capital | MXN [●]."

**Why it matters:** The capitalization representation (which is a Fundamental Representation under SPA § 1.1, surviving six years and outside the cap and deductible) cannot be verified if the variable capital amount is blank.

**Recommended fix:** Require Seller to insert the actual variable social capital amount before execution. Confirm the figure against the Partners' Registry copy to be delivered at closing under Side Letter § 3.1(a).

---

### 7. Product Recall and Technology E&O Retroactive Dates

**Where it appears:**
- Insurance Cover Letter § 3.4: "Coverage is also subject to a retroactive date of [●], 2026."
- Insurance Cover Letter § 3.5: "It is subject to a retroactive date equal to the Closing Date."

**Why it matters:** If both retroactive dates are the Closing Date, the policies will not respond to claims arising from defects in products manufactured or firmware written before closing. For a company with an installed base of CDUs and immersion tanks deployed at hyperscale data centers, pre-closing manufacturing defects can surface well after closing. Combined with the 120-day survival of the product warranty rep (Issue 2 above), Glebeisk could be left without recourse.

**Recommended fix:** Request that Ondermere negotiate retroactive dates of at least January 1, 2024 (the start of the earliest audited fiscal year) for both the product recall and Technology E&O policies. If the insurers will not agree, this should be a factor in the survival period negotiation (Issue 2) and in whether to pursue RWI (LOI § 3.4 referenced Buyer's evaluation of RWI; the SPA is silent on it).

---

### 8. Governing Law and Jurisdiction Split

**Where it appears:**
- SPA § 11.9: New York law; New York County courts.
- Side Letter § 7.6: New York law; New York County courts.
- TSA § 12.8: Delaware law; Delaware Court of Chancery.

**Why it matters:** A dispute about the quality of transition services (e.g., ERP data corruption, payroll error) would be litigated in Delaware, while a related indemnification claim under the SPA would be in New York. The TSA's liability cap (TSA § 9.3, total fees paid and payable) is likely far lower than the SPA cap ($18.6M). Seller could argue that a service failure is a TSA matter (capped, Delaware) rather than a SPA covenant breach (uncapped for covenants under § 9.2(b), New York).

**Recommended fix:** This is a lower-priority item, but if we are already asking Seller to conform the Cost definition (Issue 1), we should also request that the TSA be governed by New York law and submitted to New York County jurisdiction, consistent with the SPA. Alternatively, add a provision to the TSA stating that nothing in the TSA limits Recipient's rights under the SPA, including the indemnification provisions of Article IX.

---

### 9. TSA Term May Be Insufficient for ERP Migration

**Where it appears:** TSA § 2.1: Term is 120 days after the Closing Date.

**Why it matters:** Migrating a manufacturing ERP (general ledger, AP/AR, fixed assets, inventory, production planning, BOMs for multiple product lines) in 120 days is aggressive, particularly if the Company is moving to a new platform rather than simply extracting data. If the migration is not complete by day 120, the Company will be operating without ERP support and without the right to demand continued service (absent a negotiated extension under TSA § 3.6).

**Recommended fix:** Negotiate the Term to 180 days, or at minimum include a mechanism for automatic 30-day extensions if migration milestones are not met through no fault of Recipient. TSA § 3.7 (Omitted Services) provides a 60-day window to identify missing services, but does not address the situation where identified services cannot be migrated within the Term.

---

### 10. Procurement Services Depend on Seller's Enterprise Supply Agreements

**Where it appears:** TSA Schedule A-3: "access to pricing under Provider's enterprise supply agreements for pumps, brazed plate heat exchangers, valves, fittings and dielectric fluids, **to the extent permitted by those agreements**."

**Why it matters:** The Company's cost structure likely benefits from Seller's volume pricing under enterprise supply agreements. If those agreements contain change-of-control provisions, assignment restrictions, or most-favored-nation clauses that are triggered by the sale, the Company could lose access to preferred pricing during the 120-day transition. The "to the extent permitted" qualifier provides no remedy if permission is not given.

**Recommended fix:** Require Seller to confirm in writing (as a closing deliverable or in the Disclosure Schedule) that its enterprise supply agreements do not contain change-of-control or assignment restrictions that would be triggered by the transaction, or to obtain the necessary consents before closing. If consents are required, they should be added to the list in SPA § 5.1(i).

---

### 11. Seller's Secretary Certificate — Board Approved "Forms" with Officer Discretion

**Where it appears:** Seller Secretary Certificate § 4.4: "The forms of the Purchase Agreement, the Side Letter, the Transition Services Agreement and the Escrow Agreement presented to the Board in connection with the adoption of the Resolutions were the execution drafts circulated by counsel to the Corporation. The documents executed and delivered by the Corporation on the date hereof are in such forms, **with such changes as were approved by the Authorized Officer executing the same in accordance with the Resolutions**." Exhibit C, Resolution C-4: changes "not materially adverse to the Corporation."

**Why it matters:** The certificate confirms that Seller's Board approved specific drafts, but Seller's officers had authority to make changes at signing that they deemed "not materially adverse" to Seller. We have no visibility into what changes were made between the Board-approved draft and the execution version. Given that the execution version contains the issues identified above (particularly the TSA Cost definition and the 120-day survival for product warranty), there is a risk that one or more of these provisions were inserted or modified after Board approval.

**Recommended fix:** This does not require a document change, but we should be aware of it in our negotiations. If Seller resists fixes to the issues above by arguing that the terms were "agreed," we can note that the Secretary's Certificate contemplates officer-level changes. More practically, if we identify any provision that appears to have been added after the LOI terms without corresponding Buyer approval, we should raise it as a drafting error rather than a negotiated term.

---

### 12. No Addressed Run-Off for Sogeirt's Pre-Closing Insurance Policies

**Where it appears:** Insurance Cover Letter § 2.1: "Ondermere did not place, and does not service, any Sogeirt policy. This letter does not address the terms, continuation, run-off or claims-reporting provisions of any Sogeirt policy. Questions about those policies, including whether any of them respond to occurrences or claims arising before the Closing, should be directed to Sogeirt or its broker."

**Why it matters:** The Company was insured under Sogeirt's corporate program before closing. For occurrence-form policies (CGL, property), a pre-closing occurrence that gives rise to a post-closing claim would need to be reported under the Sogeirt policy. If Sogeirt cancels or non-renews those policies at closing (which is likely, since the Company is no longer a subsidiary), there may be no policy in force to respond to pre-closing occurrences. The new standalone CGL policy covers only occurrences during its policy period (post-closing).

The SPA does not appear to allocate responsibility for pre-closing insurance claims between Buyer and Seller, other than through the general representations (SPA § 3.23) and the indemnification framework. If a pre-closing occurrence gives rise to a claim after the Sogeirt policy is cancelled, the claim would fall to the Company (i.e., to Glebeisk) with no insurance recovery and, potentially, no indemnification from Seller if the relevant rep has expired.

**Recommended fix:** Request that Seller confirm in writing (or deliver as a closing item) that its pre-closing insurance policies will remain in force for the full policy period (or that a tail/run-off has been purchased) to respond to pre-closing occurrences. Alternatively, add a specific indemnity in the SPA for pre-closing insurance claims that are not recoverable under any policy. At minimum, confirm the terms of the Sogeirt policies listed in Disclosure Schedule § 3.23 to understand the cancellation and claims-reporting provisions.

---

## Summary of Recommended Actions

| Priority | Issue | Action |
|---|---|---|
| **1** | TSA "Cost" definition (15% markup + overhead) | Conform to SPA definition; non-negotiable |
| **2** | Product warranty/inventory survival (120 days) | Extend to 18 months for product warranty; confirm insurance retroactive dates |
| **3** | Buyer indemnity for Vantorre guaranty (pre- and post-closing) | Limit to post-closing; confirm no accrued LDs/performance credits |
| **4** | TSA free subcontracting | Require consent or minimum standards for subcontractors |
| 5 | Target Working Capital placeholder | Confirm figure before signature |
| 6 | Mexican variable capital placeholder | Require insertion before signature |
| 7 | Insurance retroactive dates | Negotiate earlier dates or address via survival/RWI |
| 8 | Governing law split (NY/DE) | Conform TSA to NY or add savings clause |
| 9 | TSA term (120 days) | Extend to 180 days or add extension mechanism |
| 10 | Enterprise supply agreement access | Require written confirmation or consents |
| 11 | Secretary Certificate — officer discretion | Note for negotiation leverage; no document change |
| 12 | Sogeirt pre-closing policy run-off | Request confirmation of continuation or tail |

Items 1–4 should be raised in our next turn to Seller's counsel as material deviations from the agreed deal. Items 5–6 are conditions to our signing. Items 7–12 can be addressed in the same letter but are of lower urgency.