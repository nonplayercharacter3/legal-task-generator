# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Drolend Facade Systems, Inc. – Review of Supply Agreement Package with Lerun Glassworks LLC

---

## Summary

I have reviewed all seven documents in the matter folder: the Supply Agreement, the Side Letter (pricing and volume rebates), the Data Processing Addendum, the Parent Guaranty from Lerun Holdings Corp., Statement of Work No. 1 (Pier 9 Tower), Drolend's office lease at 31-10 Thomson Avenue, and the 2025 Mutual NDA. Below are the issues I identified, organized by severity.

---

## Issue 1: Order of Precedence Places the SOW at the Bottom

**Where:** Supply Agreement § 2.3.

**The problem.** The precedence order is: (1) Side Letter, (2) DPA (as to Personal Data only), (3) Supply Agreement master terms, (4) any SOW. This means that if a project-specific term in an SOW conflicts with a master-term provision, the master term controls. In a typical supply arrangement the SOW sits at or near the top because it contains the most specific, deal-particular terms. Here, the SOW is subordinate to the general master terms.

**Why it matters for Drolend.** SOW No. 1 contains several terms that are more specific and, in some cases, more protective than the master terms—for example, the detailed warranty replacement mechanics in SOW § 9.2 (which requires Supplier to reimburse removal, installation, re-glazing, and disposal costs), the partial-shipment rule in SOW § 5.3, and the project-specific flow-downs in SOW § 10.1. If any of these conflict with a master-term provision, the master term prevails. As drafted, the package does not present an obvious direct conflict, but the structure creates interpretive risk in any future dispute and makes it harder for Drolend to argue that a project-specific term was intended to override the general one.

**Recommended fix.** Amend § 2.3 to place each SOW above the master terms in the precedence order (i.e., Side Letter → DPA → SOW → master terms), or at minimum provide that where a SOW expressly states it is modifying or supplementing a specific master-term section, the SOW provision controls. If Supplier resists reordering the entire hierarchy, add a sentence: "Notwithstanding the foregoing order, where a Statement of Work expressly references and modifies a specific section of these master terms, the Statement of Work provision controls as to that section."

---

## Issue 2: "Covered Products" Is Defined So Broadly That the Exclusivity Commitment May Be Unworkable

**Where:** SOW No. 1 § 1.2 (defining "Covered Products"); Supply Agreement § 1.1 (incorporating that definition); Supply Agreement § 4.1 (100% exclusivity).

**The problem.** SOW § 1.2 defines "Covered Products" as "all architectural glass and glazing products of every type, including insulating glass units, laminated glass, and monolithic, tempered, heat-strengthened, fire-rated, spandrel and decorative glass, together with their components and accessories, whether or not listed in Annex A." The Supply Agreement then requires Drolend to purchase 100% of its US requirements of "Covered Products" from Lerun and prohibits purchasing them from anyone else (§ 4.1).

This means Drolend is locked out of buying *any* architectural glass—from monolithic storefront panels to fire-rated glazing to decorative glass—from any other supplier in the United States for the entire Term (three years, plus automatic five-year renewals). The definition is not limited to the specific laminated IGU make-ups in Annex A or even to insulating glass units generally.

**Why it matters for Drolend.** Drolend is a curtain wall fabricator that serves multiple project types. It may need specialty glass (e.g., bullet-resistant, acoustic, or custom decorative panels) that Lerun does not manufacture or cannot supply at a competitive price. The exclusivity as drafted could force Drolend to either (a) buy all glass from Lerun even where Lerun is not the right supplier, or (b) breach § 4.1. Section 4.3 provides that Drolend's requirements are determined by reference to projects for which it is "awarded curtain wall or glazing scope," but it does not carve out product types Lerun cannot or will not supply.

**Recommended fix.** Narrow the definition of "Covered Products" to the specific product categories Lerun actually manufactures and has certified to supply—e.g., "laminated insulating glass units and laminated safety glazing units of the types and make-ups described in the applicable Statement of Work, together with their components and accessories." Alternatively, add a carve-out in § 4.1: "provided that Buyer may purchase from other suppliers any glass product that Supplier has not represented in writing that it can manufacture and supply to the Specifications, or that Supplier has notified Buyer it cannot supply within the applicable lead time."

---

## Issue 3: Asymmetric Assignment Right Favors Supplier

**Where:** Supply Agreement § 17.2.

**The problem.** Drolend may not assign the Agreement, any SOW, or any of its rights or obligations without Supplier's prior written consent. Supplier, by contrast, may assign the Agreement or any SOW "in whole or in part, to any Affiliate or third party upon written notice to Buyer and without Buyer's consent."

**Why it matters for Drolend.** The commercial relationship is built in part on Drolend's confidence in Lerun Glassworks' specific manufacturing capability, quality systems, and Toledo plant. If Lerun assigns to an unknown third party (or even to a different Affiliate), Drolend loses that confidence and has no contractual right to object. The Parent Guaranty remains in effect after an assignment (Guaranty § 4.1(g)), but the guaranty is only $6.5M (see Issue 5) and covers payment and performance obligations of "Supplier"—which after assignment would be the assignee. Drolend would be dealing with a new counterparty on terms it did not negotiate, with limited recourse.

**Recommended fix.** Make the assignment right mutual: neither party may assign without the other's prior written consent, not to be unreasonably withheld. If Supplier insists on a unilateral right, limit it to Affiliates (not "any third party"), require the assignee to assume all obligations in writing, and give Drolend the right to terminate any then-current SOW without penalty if the assignment is to a non-Affiliate.

---

## Issue 4: Data Breach Liability Is Likely Subject to the General Cap

**Where:** DPA § 10.2; Supply Agreement §§ 12.1–12.3; DPA § 10.1.

**The problem.** DPA § 10.2 provides that "[e]ach Party's liability arising out of or in connection with this DPA … is subject to the limitations of liability in the Agreement." The general cap (Supply Agreement § 12.2) is fees paid or payable in the 12 months preceding the claim. The carve-outs from the cap in § 12.3 include "a Party's liability for breach of Section 9 (Confidentiality)" (§ 12.3(b)). However, DPA § 10.1 expressly states that processing of Buyer Personal Data "is governed exclusively by this DPA and not by Section 9 (Confidentiality) of the Agreement."

The result is a gap: a data breach is governed by the DPA, not Section 9, so the § 12.3(b) carve-out for "breach of Section 9" may not apply. Drolend's recovery for a major data breach (notification costs, credit monitoring, regulatory fines, third-party claims) could be capped at 12 months of fees—potentially under $10M in the early years of the relationship, and less if the breach occurs before significant fees have been paid.

**Why it matters for Drolend.** Drolend's project files contain personal data of owners, GCs, architects, consultants, and site personnel (DPA Annex 1, ¶¶ 4–5). A breach at Lerun or its subprocessors (including Lerun Holdings' shared IT infrastructure) could expose Drolend to regulatory penalties under NY SHIELD Act and other state laws, as well as contractual liability to its own customers. The capped recovery may be far below actual losses.

**Recommended fix.** Add DPA breaches to the § 12.3 carve-out list. Specifically, amend § 12.3 to read: "(b) a Party's liability for breach of Section 9 (Confidentiality) or the DPA;" or, alternatively, add a new sub-clause: "(d) Supplier's liability for a Security Incident to the extent arising from Supplier's or a Subprocessor's breach of the DPA." If Supplier resists uncapping all DPA liability, at minimum carve out the costs in DPA § 7.6 (notification, credit monitoring) from the cap.

---

## Issue 5: Parent Guaranty Cap Is Inadequate Relative to Contract Value

**Where:** Guaranty § 2.3; SOW § 7.3; Supply Agreement § 3.1.

**The problem.** The Maximum Liability under the Parent Guaranty is $6,500,000. SOW No. 1 alone has an estimated value of approximately $9.7M–$10.3M (see Issue 6). Over a three-year Initial Term with multiple SOWs, Drolend's total purchases could easily reach $30M–$50M or more. The guaranty cap covers less than the value of a single SOW.

**Why it matters for Drolend.** The guaranty was a condition of Drolend entering the agreement (Guaranty Recital C). Its practical purpose is to backstop Supplier's performance if Lerun Glassworks LLC (a Delaware LLC with operations in Toledo) fails. If Supplier defaults on a large SOW, Drolend's recovery under the guaranty is capped at $6.5M, leaving a significant shortfall that Drolend would have to pursue against the LLC itself (which may have limited assets if it is in financial distress—precisely the scenario the guaranty is meant to address).

**Recommended fix.** Increase the Maximum Liability to at least 150% of the estimated annual purchase volume (i.e., $15M–$18M), or tie it to a formula such as "the greater of $6,500,000 or 125% of the fees paid or payable by Buyer in the 12 months preceding the demand." Alternatively, if the cap cannot be raised, negotiate a step-up: the cap increases automatically if Supplier's financial condition deteriorates (e.g., if the annual financial statements delivered under Guaranty § 8.1 show a material adverse change).

---

## Issue 6: SOW Estimated Value Does Not Match Annex A Pricing

**Where:** SOW § 7.3 (stated estimate: $9,746,000); SOW Annex A (unit prices and estimated areas); SOW § 6.2 (LD cap tied to "total price … calculated at the estimated quantities in Annex A").

**The problem.** Multiplying the Annex A unit prices by the estimated areas yields:

| Make-up | Est. Area (sq ft) | Unit Price ($/sq ft) | Subtotal |
|---------|-------------------|----------------------|----------|
| GL-1 | 148,500 | $48.75 | $7,239,375 |
| GL-1A | 21,200 | $56.40 | $1,195,680 |
| GL-2 | 18,700 | $61.90 | $1,157,530 |
| GL-3 | 6,400 | $72.30 | $462,720 |
| GL-4 | 4,100 | $53.80 | $220,580 |
| **Total (base)** | **198,900** | | **$10,275,885** |

This is approximately $530,000 higher than the $9,746,000 stated in § 7.3, before accounting for adders (oversize, shape cut, mock-ups) which would increase the total further.

**Why it matters for Drolend.** SOW § 6.2 caps liquidated damages at "ten percent of the total price of Products under this SOW, calculated at the estimated quantities in Annex A." If "calculated at the estimated quantities in Annex A" means the actual arithmetic from Annex A (~$10.3M+), the LD cap is ~$1.03M. If it means the stated figure in § 7.3 ($9,746,000), the cap is $974,600. The difference is modest (~$53,000), but the ambiguity creates an unnecessary dispute risk. More importantly, if the stated estimate was derived from a different (lower) set of assumptions, it may signal that the unit prices or areas in Annex A were revised after § 7.3 was drafted, and the parties may not be aligned on the true contract value.

**Recommended fix.** Reconcile § 7.3 with Annex A. Either correct the stated estimate to match the Annex A arithmetic (including a reasonable estimate of adders), or add a clarifying sentence to § 6.2: "For purposes of this Section 6.2, 'total price of Products under this SOW, calculated at the estimated quantities in Annex A' means the sum of the estimated areas in Annex A multiplied by the corresponding unit prices and adders in Annex A."

---

## Issue 7: RZ-0 Delivery Date Is at Risk Due to Submittal Timing

**Where:** SOW § 3.2 (submittals due within 15 Business Days of SOW Effective Date); SOW § 4.3 (lead time runs from the later of PO receipt or submittal approval); SOW Annex B (RZ-0: PO release March 23, 2026; delivery May 11, 2026).

**The problem.** The SOW Effective Date is March 2, 2026. Fifteen Business Days later is approximately March 23, 2026—the same date as the RZ-0 PO release. The lead time (35 Business Days) starts on the *later* of PO receipt or submittal approval. If Supplier's submittals are returned with comments (a common occurrence), Supplier has 10 Business Days to revise and resubmit (§ 3.2), pushing approval to early-to-mid April. Thirty-five Business Days from April 7, for example, lands around May 21—ten days after the May 11 delivery date.

**Why it matters for Drolend.** RZ-0 includes the visual and performance mock-ups, which are prerequisites for the entire project. A delay in RZ-0 cascades into all subsequent release zones and could trigger delay damages under Drolend's Prime Subcontract. While SOW § 6.4(d) excuses LDs for "a delay in the approval of submittals beyond fifteen Business Days after a complete submittal is delivered," this protects Supplier, not Drolend—it means Drolend cannot recover LDs if the submittal process runs long.

**Recommended fix.** (a) Move the RZ-0 PO release date in Annex B to at least 10 Business Days after the submittal deadline (i.e., early April 2026), or (b) require Supplier to deliver submittals within 10 Business Days (rather than 15) to create more buffer, or (c) add a provision that if submittal approval occurs later than the date assumed in Annex B, the delivery date for the affected release zone is extended by the same number of Business Days (this is already implicit in the lead-time formula, but should be made express in Annex B with a note). Practically, Drolend should also track the submittal timeline closely and escalate if Supplier's initial submittals are incomplete.

---

## Issue 8: Allocation Formula Disadvantages Drolend Early in the Term

**Where:** Supply Agreement § 4.4.

**The problem.** If Supplier anticipates it cannot meet aggregate demand, it must allocate so that Buyer receives "no less than its proportionate share of Supplier's output of that Product, determined by reference to Buyer's purchases in the preceding twelve months." In the first year of the relationship, Drolend's "preceding twelve months" of purchases will be minimal or zero (the agreement starts March 2, 2026). If a glass shortage occurs in, say, mid-2026, Drolend's proportionate share calculated on trailing purchases could be very small, even though its committed requirements under SOW No. 1 are substantial.

**Why it matters for Drolend.** Drolend has a 100% exclusivity commitment (§ 4.1) and fixed delivery schedules under SOW No. 1 with LD exposure. If a market shortage hits and the allocation formula gives Drolend a tiny share, Drolend faces LDs under the SOW and potential back-charges under the Prime Subcontract, while being contractually barred from buying from another source.

**Recommended fix.** Amend § 4.4 to provide that for the first twelve months of the Term, the proportionate share is determined by reference to Buyer's committed requirements under all then-effective Statements of Work and accepted Purchase Orders, rather than trailing purchases. After the first twelve months, the trailing-purchase formula can apply.

---

## Issue 9: Auto-Renewal with Narrow Opt-Out Window Locks in Exclusivity

**Where:** Supply Agreement §§ 3.1–3.2, 4.1; definition of "Opt-Out Window" in § 1.1.

**The problem.** The Initial Term is three years (ending March 2, 2029). The agreement then auto-renews for successive five-year Renewal Terms unless a Non-Renewal Notice is delivered during the Opt-Out Window—the 15-day period ending 180 days before the end of the then-current term. For the Initial Term, the Opt-Out Window is approximately August 19–September 3, 2028. If Drolend misses that 15-day window, it is locked in for five more years (to March 2, 2034), with the 100% exclusivity in § 4.1 continuing.

**Why it matters for Drolend.** Combined with the broad "Covered Products" definition (Issue 2), a missed opt-out means Drolend cannot buy any architectural glass from anyone else in the US for five additional years. The window is short (15 days) and falls roughly 18 months before the term end—a date that is easy to lose track of in the normal course of project management.

**Recommended fix.** (a) Extend the Opt-Out Window to 30 days and move it to 270 days before term end (giving more lead time). (b) Add a requirement that Supplier send a written reminder to Drolend's General Counsel at least 200 days before the end of the then-current term, noting that the Opt-Out Window opens on a specified date. (c) Consider whether the Renewal Term should be three years rather than five, to reduce the stake in each renewal decision.

---

## Issue 10: Most-Favored-Pricing Clause Lacks an Independent Audit Right

**Where:** Side Letter §§ 4.5, 4.6, 3.4.

**The problem.** Side Letter § 4.5 requires Supplier to notify Drolend within 30 days if it sells comparable products to another US customer at a lower net price, and to extend that price to Drolend. Section 4.6 requires an annual officer's certificate confirming compliance. However, the audit right in Side Letter § 3.4 (which incorporates Supply Agreement § 7.8) is expressly limited to verifying "Net Purchases and the Rebate." There is no independent right for Drolend to audit Supplier's pricing to other customers to verify MFN compliance.

**Why it matters for Drolend.** The MFN clause is self-policed. If Supplier fails to disclose a lower price it gave to another customer, Drolend's only remedy is to discover the discrepancy independently (e.g., through market intelligence) and then claim a credit. The officer's certificate provides some assurance but is not a substitute for verification. Given that the Side Letter is at the top of the precedence order (§ 2.3), the MFN clause is a significant economic term, and its enforceability depends on Drolend's ability to detect non-compliance.

**Recommended fix.** Add a sentence to Side Letter § 4.6 or § 3.4: "Buyer may, on fifteen Business Days' notice and not more than once in any twelve-month period, verify Supplier's compliance with Section 4.5 by inspecting Supplier's pricing records for comparable products sold to other United States customers during the relevant period, subject to reasonable confidentiality protections for those customers' identities and pricing." If Supplier resists full access, at minimum require the officer's certificate to include a statement that Supplier has compared its US pricing for the relevant product categories and identified the customer receiving the lowest net price (without naming that customer).

---

## Issue 11: Warranty Period May Start Before Project Completion

**Where:** SOW § 9.1.

**The problem.** The warranty periods (10 years for seal, laminate, coating, frit; 5 years for spontaneous breakage) are "measured from the date of Substantial Completion of the Project under the Prime Subcontract, but not later than eighteen months after the date of delivery of the last unit under this SOW." The last delivery under Annex B is RZ-8, scheduled for February 1, 2027. Eighteen months after that is August 1, 2028. If the project has not reached Substantial Completion by August 1, 2028, the warranty clock starts anyway.

**Why it matters for Drolend.** A 46-story tower with a podium is a complex project. If construction is delayed (for reasons outside Drolend's control—e.g., GC scheduling, Owner decisions, weather), the 10-year warranty could begin to run while the building is still under construction. Drolend would then have less than 10 years of warranty coverage during actual building occupancy.

**Recommended fix.** Extend the outside date from 18 months to 24 months after last delivery, or tie the outside date to the outside completion date in the Prime Subcontract (if known). Alternatively, add: "provided that if Substantial Completion has not occurred by the date eighteen months after last delivery due to a delay not caused by Buyer or Supplier, the warranty period shall be measured from the actual date of Substantial Completion."

---

## Issue 12: NDA Non-Solicitation Is Still in Effect

**Where:** NDA § 11.1.

**The problem.** The NDA's 12-month non-solicitation of engineers, project managers, estimators, and production supervisors runs from the NDA Effective Date (September 15, 2025) and therefore expires on September 15, 2026. As of the Supply Agreement Effective Date (March 2, 2026), this restriction is still in force for approximately six more months.

**Why it matters for Drolend.** If Drolend identifies a Lerun employee (e.g., a production supervisor or engineer) during the plant visits or technical evaluations covered by the NDA and wishes to hire that person, it cannot solicit them until September 15, 2026. This is a minor point but worth noting for workforce planning.

**Recommended fix.** No contractual fix needed—simply be aware of the September 15, 2026 expiry. Ensure that any recruiting activity targeting Lerun personnel is not initiated before that date.

---

## Issue 13: DPA Subprocessor List Includes the Parent Guarantor

**Where:** DPA Annex 1, ¶ 7 (Authorized Subprocessors); Guaranty Recital A.

**The problem.** Lerun Holdings Corp.—the parent guarantor—is listed as an authorized subprocessor for "Shared IT infrastructure, email and enterprise resource planning hosting." This means the entity that has guaranteed Supplier's performance also has access to Drolend's Personal Data (project directories, site contacts, personnel information) through shared IT systems.

**Why it matters for Drolend.** While not a direct legal risk (the DPA obligations bind the subprocessor through § 6.3), there is a practical governance concern: the guarantor has visibility into Drolend's project pipeline, customer contacts, and personnel data. If the relationship with Lerun Glassworks deteriorates and Drolend makes a demand on the guaranty, the guarantor will already have detailed knowledge of Drolend's projects and customers. This is not a confidentiality breach (the DPA permits it), but it is a competitive intelligence consideration.

**Recommended fix.** No immediate fix required, but Drolend should be aware of this access. If the relationship becomes adversarial, consider whether to require removal of Lerun Holdings from the subprocessor list under DPA § 6.2 (which requires 30 days' notice for new subprocessors but does not address removal of existing ones—another small gap). Consider adding a provision to the DPA that permits Buyer to require removal of any authorized subprocessor on reasonable grounds.

---

## Issue 14: Force Majeure Carve-Out for Sourcing May Be Disputed

**Where:** Supply Agreement § 15.1.

**The problem.** The following are expressly excluded from Force Majeure: "shortages of float glass or interlayers that a diligent supplier would have mitigated by alternative sourcing." This is favorable to Drolend in principle, but the standard—"a diligent supplier would have mitigated"—is subjective. In a genuine market-wide float glass shortage (e.g., a plant closure or shipping disruption), Supplier could argue that no amount of diligence would have mitigated the shortage, and thus the event is a valid Force Majeure.

**Why it matters for Drolend.** If a float glass shortage occurs and Supplier invokes Force Majeure, Drolend's ability to cancel and cover under § 15.3 is limited to shortages lasting more than 30 consecutive days. For the first 30 days, Supplier is excused from delivery but Drolend cannot cancel. Combined with the exclusivity in § 4.1, Drolend cannot buy from another source during that 30-day window.

**Recommended fix.** Add a specific allocation or priority provision for the first 30 days of a glass shortage: "During any period in which a Force Majeure Event affects the supply of float glass or interlayers, Supplier shall allocate its available inventory and production capacity to Buyer in proportion to Buyer's committed requirements under accepted Purchase Orders, and shall not redirect such inventory or capacity to other customers without Buyer's prior written consent." This ensures Drolend is not deprioritized during the 30-day window before the cover right kicks in.

---

## Issue 15: Office Lease – No Direct Conflict, but Note Address Consistency

**Where:** Lease § 1.1 (Premises at 31-10 Thomson Avenue, LIC); Supply Agreement, Side Letter, DPA, Guaranty, and NDA (all listing Drolend's principal place of business at 31-10 Thomson Avenue, LIC).

**The problem.** None. The address is consistent across all documents. The lease (term through December 31, 2034) comfortably extends beyond the Supply Agreement term. The permitted use (executive, administrative, engineering and design offices) is consistent with Drolend's role as a curtain wall fabricator whose actual fabrication occurs at the Kearny, NJ facility (SOW § 5.1(a)).

**Why it matters.** It does not, other than to confirm that Drolend's notice address in the supply documents is correct and that the lease does not restrict Drolend's ability to perform under the supply agreement.

**Recommended fix.** None.

---

## Items I Cannot Resolve From the Documents

1. **Prime Subcontract terms.** SOW No. 1 references the Prime Subcontract (dated January 19, 2026, with Harborline Construction Corp.) multiple times—flow-downs in § 10.1, warranty assignment in § 9.4, termination in § 11.2, lien waivers in § 7.4, and additional insureds in § 10.2. The Prime Subcontract is not in the folder. I cannot verify whether the flow-downs are accurate, whether the warranty form required by the Prime Subcontract is consistent with SOW § 9, or what Drolend's delay damages exposure actually is (which bears on whether the LD amounts in SOW § 6.1 are adequate).

2. **Lerun Holdings' financial condition.** Guaranty § 7.8 references audited consolidated financial statements for FY2025 "previously delivered to Beneficiary." Those statements are not in the folder. I cannot assess whether the $6.5M guaranty cap is adequate relative to Lerun Holdings' actual financial capacity, or whether the solvency representation in § 7.7 is well-founded.

3. **Supplier's code of conduct.** Supply Agreement § 14.3 requires Supplier to comply with "Buyer's supplier code of conduct as provided to Supplier in writing before the Effective Date." That document is not in the folder. I cannot assess what obligations it imposes.

4. **IGCC and SGCC certification status.** SOW § 3.2(c) requires current certification listings as a submittal. Supply Agreement § 8.1 requires maintenance of these certifications throughout the Term. I have no evidence in the folder that these certifications are currently in place or will be maintained.

5. **New Jersey exemption certificate.** SOW § 7.5 states that Drolend "shall provide Supplier with the applicable New Jersey exemption certificate before the first delivery." I cannot confirm from the folder whether this certificate has been obtained or is in process.

---

## Priority Ranking

| Priority | Issue | Risk Level |
|----------|-------|------------|
| 1 | Issue 2 – Breadth of exclusivity | High (commercial) |
| 2 | Issue 4 – DPA liability cap | High (financial/regulatory) |
| 3 | Issue 3 – Asymmetric assignment | High (counterparty risk) |
| 4 | Issue 5 – Guaranty cap too low | High (credit) |
| 5 | Issue 1 – Precedence order | Medium (structural) |
| 6 | Issue 8 – Allocation formula | Medium (operational) |
| 7 | Issue 9 – Auto-renewal / opt-out | Medium (commercial) |
| 8 | Issue 7 – RZ-0 timing | Medium (schedule) |
| 9 | Issue 6 – SOW value discrepancy | Low-Medium (drafting) |
| 10 | Issue 10 – MFN audit gap | Low-Medium (enforcement) |
| 11 | Issue 11 – Warranty start date | Low-Medium (coverage) |
| 12 | Issue 14 – FM sourcing carve-out | Low (contingent) |
| 13 | Issue 12 – NDA non-solicit | Low (time-limited) |
| 14 | Issue 13 – Guarantor as subprocessor | Low (governance) |
| 15 | Issue 15 – Lease | None |