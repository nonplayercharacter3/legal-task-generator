# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Dreiloth / Stemer – Issue List from Transaction Document Review

---

## Summary

I reviewed all eight documents in the matter folder. I have identified fifteen issues, ranging from deal-critical to housekeeping. The three most urgent are: (1) the Wrenfield Key Employee Agreement's change-of-control provision automatically kills his restrictive covenants at Closing unless he consents; (2) the Transition Services Agreement makes the Company indemnify Seller for Seller's own negligence while capping Seller's liability at fees paid; and (3) the Side Letter's escrow security expires 24 months before the underlying indemnity does. Details and recommended fixes follow.

---

## Issue 1 – Wrenfield Restrictive Covenants Terminate at Closing

**Document:** `wrenfield_key_employee_agreement.md`, Sections 8.1–8.2
**Cross-reference:** `stock_purchase_agreement.md`, Section 7.2(d)

Section 8.1 defines "Change of Control" as the date Stemer ceases to own a majority of Pellcourt. The SPA transaction is, by definition, a Change of Control. Section 8.2 then provides that if a Change of Control occurs "without the Executive's prior written consent," his non-compete (Section 6.1), non-solicitation of customers (Section 6.2), and non-solicitation of employees (Section 6.3) "shall terminate automatically as of the date of the Change of Control and shall be of no further force or effect."

**Why it matters:** Wrenfield is VP of Operations. He oversees plant production, wastewater and utilities, route delivery, and operations staffing (Section 2.2). He has 18 months of post-employment non-compete coverage and knowledge of route-level profitability, customer relationships, and chemistry formulations. If his covenants die at Closing, he can resign the next day and take a route supervisor team to a competitor in Camden or Philadelphia with no contractual restraint. The SPA's own non-solicit of employees (Section 6.8(b)) runs against *Seller*, not against Wrenfield personally.

Additionally, SPA Section 7.2(d) makes it a closing condition that the Key Employee Agreement be "in full force and effect." If the covenants auto-terminate, there is an argument that the agreement is not in full force and effect in its entirety, creating closing-date ambiguity.

**Recommended fix:** Before going back to the other side, request that Seller deliver Wrenfield's written consent to the transaction (preserving his covenants under Section 8.2) as a closing deliverable. Add it to Section 3.2 of the SPA as a new item, and add it to the list in Section 7.2(d). If Seller resists, negotiate an amendment to the KEA that (a) deletes the auto-termination in Section 8.2 or (b) replaces it with a provision that the covenants survive a Change of Control for the remainder of the Restricted Period. As a fallback, at minimum confirm that Wrenfield's consent is obtained and document it.

---

## Issue 2 – TSA Indemnity Runs Against Buyer for Seller's Negligence

**Document:** `transition_services_agreement.md`, Section 8.1
**Cross-reference:** Sections 8.3, 8.4, 8.5

Section 8.1 provides that "Recipient shall indemnify, defend and hold harmless Provider… from and against all Losses arising out of or relating to the Services or this Agreement, **including Losses arising from Provider's negligence**," with only a carve-out for "Provider's willful breach." Meanwhile, Section 8.3 caps Provider's aggregate liability at total Service Fees actually paid (approximately $1.18 million over the 9-month term), and Section 8.4 eliminates all consequential damages for Provider. Section 8.5 makes correction, termination, and capped damages the *sole* remedies.

**Why it matters:** The Company will depend on Seller for billing, route dispatch, linen tracking (RFID), payroll, IT, fleet maintenance, boiler maintenance, and purchasing for 9 months. If Seller's billing platform posts incorrect invoices to a hospital customer, or if a data breach exposes Recipient Data, or if the linen-tracking system fails and par-level reports go out wrong, the Company (i.e., Buyer) would bear the loss *and* would have to indemnify Seller for any third-party claim arising from Seller's own negligent operation of those systems. The asymmetry is stark: Seller's maximum exposure is ~$1.18M with no consequential damages; the Company's exposure is uncapped.

**Recommended fix:** Amend Section 8.1 to delete "including Losses arising from Provider's negligence" and replace with a mutual structure: each party indemnifies the other for third-party claims to the extent caused by that party's negligence or willful misconduct. Alternatively, at minimum, carve out Provider's gross negligence and willful misconduct from the Recipient indemnity. Also consider raising the cap in Section 8.3 to at least 2× total Service Fees or a fixed dollar amount (e.g., $2.5M), and carve out data security breaches from the consequential damages exclusion in Section 8.4.

---

## Issue 3 – Side Letter Escrow Security Expires 24 Months Before the Indemnity Does

**Document:** `side_letter_camden_wastewater.md`, Sections 3.2(b) and 6.2
**Cross-reference:** `stock_purchase_agreement.md`, Section 2.3

The Wastewater Holdback ($1.5M) is released at 36 months post-Closing (the "Holdback Release Date" in Section 3.2(b)). But Seller's indemnity obligations under the Side Letter survive until the "Survival Date," which is 5 years (60 months) post-Closing (Section 6.2). For the 24-month tail between months 36 and 60, Buyer has no escrow security and must rely entirely on Seller's credit.

**Why it matters:** The Side Letter covers pretreatment system inadequacy, PFAS and surfactant exceedances, surcharge assessments, and compliance work (Section 1.2, definition of "Pre-Closing Wastewater Condition"). Wastewater and environmental liabilities are notoriously slow to manifest. A chronic pretreatment deficiency or a PFAS-related enforcement action could surface in year 4 or 5. By then, the $1.5M holdback is gone, and Stemer (which is concentrating on its uniform rental business per the Board Consent) may have distributed its proceeds to its members (Board Consent Section 8.3(c)).

**Recommended fix:** Extend the Holdback Release Date in Section 3.2(b) from 36 months to 60 months to align with the Survival Date. If Seller resists a full 5-year holdback of $1.5M (which reduces its net proceeds at Closing), propose a tiered release: $750,000 at 36 months and $750,000 at 60 months. Alternatively, require Seller to provide a letter of credit or surety bond for the tail period.

---

## Issue 4 – TSA Allows Seller to Assign or Subcontract Without Buyer's Consent

**Document:** `transition_services_agreement.md`, Section 11.2

"Provider may assign this Agreement or any of its rights or obligations under this Agreement, and may subcontract or delegate the performance of any of the Services, in whole or in part, to any Person **without the consent of Recipient**."

**Why it matters:** The Services include processing Recipient Data (customer billing records, RFID scan data, payroll records, route profitability data). Seller could subcontract the IT or billing services to a third party with weaker security controls, or assign the entire agreement to an affiliate that is less motivated to perform. There is no consent right, no qualification standard for subcontractors, and no notice requirement.

**Recommended fix:** Require Recipient's prior written consent (not to be unreasonably withheld) for any assignment or for subcontracting of any Service that involves Recipient Data. For other Services, require at least 15 days' prior notice and a representation that the subcontractor is bound by confidentiality and data security obligations no less protective than Section 6.2.

---

## Issue 5 – Effective General Indemnity Escrow Is Only $1.725M

**Documents:** `stock_purchase_agreement.md`, Section 2.3; `side_letter_camden_wastewater.md`, Section 3.1

The total Indemnity Escrow Fund is $3,225,000 (5% of the Purchase Price). The Side Letter designates $1,500,000 of that as the Wastewater Holdback. This leaves $1,725,000 as the practical source of recovery for general SPA indemnity claims under Article IX (representation breaches, covenant breaches, unpaid indebtedness, pre-Closing taxes).

**Why it matters:** The general indemnity cap is 10% of the Purchase Price ($6,450,000) per Section 9.5(a). The basket is $322,500. General reps survive 18 months. If multiple moderate claims arise in the first 18 months (e.g., a customer contract dispute, an undisclosed liability, a tax item), the $1.725M escrow could be exhausted, forcing Buyer to pursue Seller directly for the balance. Given that Seller will have distributed proceeds to its members (Board Consent Section 8.3), collection risk is real.

**Recommended fix:** Increase the Indemnity Escrow Amount in SPA Section 2.3 to $4,725,000 so that, after the $1.5M Wastewater Holdback, $3.225M remains for general claims. If Seller won't increase the total escrow, consider reducing the Wastewater Holdback to $1,000,000 (still meaningful security for the 36-month holdback period) to free up $2,225,000 for general claims.

---

## Issue 6 – Side Letter Governed by New York Law; SPA Governed by Delaware Law

**Documents:** `side_letter_camden_wastewater.md`, Sections 7.1–7.2; `stock_purchase_agreement.md`, Sections 11.9–11.10

The Side Letter is governed by New York law with exclusive jurisdiction in New York County state or federal courts. The SPA is governed by Delaware law with exclusive jurisdiction in the Court of Chancery. SPA Section 11.4 gives the Side Letter priority in the order of precedence, meaning that in a conflict, the Side Letter (and its NY law / NY forum) controls.

**Why it matters:** If a dispute involves both the Side Letter indemnity and an SPA representation (e.g., the Section 4.14 environmental reps), the parties could end up litigating in two forums under two bodies of law. NY and Delaware differ on issues like the enforceability of indemnity caps, the scope of "willful misconduct" exceptions, and the availability of specific performance. The priority rule in Section 11.4 makes this worse: the Side Letter's NY-law interpretation would control over the SPA's Delaware-law interpretation in any overlap.

**Recommended fix:** Amend Side Letter Sections 7.1 and 7.2 to conform to the SPA: Delaware governing law and exclusive jurisdiction in the Court of Chancery. If there is a substantive reason for NY law (e.g., a particular NY environmental indemnity doctrine), at minimum align the forum so both documents are litigated in the same court.

---

## Issue 7 – TSA 90-Day Window for Additional Services Is Too Short

**Document:** `transition_services_agreement.md`, Section 2.4

Recipient may request Additional Services only "within ninety (90) days after the Closing Date." After that, there is no contractual mechanism to require Seller to provide a service that was actually being performed pre-Closing but was omitted from Schedule A.

**Why it matters:** The Business is complex (healthcare and hospitality linen, multi-state routes, RFID tracking, par-level management). It is realistic that a service dependency is discovered in month 4 or 5 (e.g., a specific reporting function for a hospital customer, a chemical ordering workflow, a year-end audit support function). If it falls outside Schedule A and the 90-day window has passed, Seller has no obligation to provide it, and the Company is stranded.

**Recommended fix:** Extend the Additional Services window to the full Term (9 months). Alternatively, add a "catch-all" provision: if a Service that Provider or its Affiliates provided to Recipient during the 12 months before Closing is not in Schedule A and is reasonably necessary for the Business, Provider shall provide it for the remainder of the Term at fully loaded cost, upon Recipient's written request at any time during the Term.

---

## Issue 8 – Bill of Sale: Fleet Operating Under Seller's Credentials Post-Closing

**Document:** `bill_of_sale_route_assets.md`, Section 3.4

Until DOT numbers, IRP/IFTA credentials, and motor carrier registrations are transferred to the Company's name, "Seller shall permit the Company to continue to operate the affected Route Vehicles under Seller's existing credentials, to the extent permitted by applicable Law."

**Why it matters:** The 24 Route Vehicles operate in five states (NJ, PA, DE, MD per Schedule 1). Transferring multi-state DOT and IRP/IFTA credentials can take 30–60 days. During that window, the Company's entire delivery operation depends on Seller's goodwill to maintain those credentials. If a dispute arises (e.g., over the working capital adjustment or an indemnity claim), Seller could theoretically allow credentials to lapse or not cooperate on transfers, grounding the fleet.

**Recommended fix:** Add a covenant in the Bill of Sale (or the SPA) that Seller shall (a) use commercially reasonable efforts to complete all credential transfers within 30 days after the Contribution Date, (b) not revoke, suspend, or allow to lapse any credential used by the Company during the transition, and (c) promptly notify the Company of any regulatory inquiry or deficiency affecting those credentials. Consider making completion of credential transfers a post-closing covenant with a specific deadline and a liquidated damages remedy.

---

## Issue 9 – Non-Compete Carve-Out for Seller's Uniform Rental Business Is Broad

**Document:** `stock_purchase_agreement.md`, Section 6.8(a), proviso clause (i)

Seller is carved out from the 5-year non-compete for "the continued operation by Seller and its Affiliates of their uniform rental and industrial garment laundry business as conducted on the date of this Agreement."

**Why it matters:** "As conducted on the date of this Agreement" is a snapshot that could include serving hospital and hotel customers with uniform/garment services. Many of the Company's healthcare and hospitality customers also need uniform rental. If Stemer continues to service those same accounts for uniforms, it maintains a foothold in the customer relationship and could cross-sell or poach linen business over time. The non-solicit in Section 6.8(b) helps, but it only covers solicitation to "cease doing business" or to "obtain Restricted Business services from any other Person"—it doesn't prevent Stemer from leveraging its uniform relationship to influence linen purchasing decisions.

**Recommended fix:** Narrow the carve-out to specify that it covers only uniform rental and industrial garment laundry services *not provided to the Company's existing customers* as of the Closing Date. Alternatively, add a covenant that Seller will not, during the Restricted Period, use its uniform rental relationship with any of the Company's top 20 customers (per Section 4.19 of the Disclosure Schedule) to solicit or influence linen or laundry services.

---

## Issue 10 – Wrenfield "Good Reason" Trigger Creates Post-Closing Severance Exposure

**Document:** `wrenfield_key_employee_agreement.md`, Section 4.4
**Cross-reference:** Section 7.2

"Good Reason" includes "a material diminution in the Executive's title, authority, duties or responsibilities" (Section 4.4(b)). If Wrenfield resigns for Good Reason, he is entitled to 12 months' base salary ($212,000), a pro-rata bonus (target $63,600), and 12 months of COBRA premiums (Section 7.2). Total exposure: roughly $300,000–$350,000.

**Why it matters:** Post-Closing integration will almost certainly involve some restructuring—combining Newark and Camden operations, changing reporting lines, consolidating functions. If Wrenfield's role is diminished in any way he characterizes as "material," he can trigger Good Reason and collect severance while his (now-terminated, per Issue 1) restrictive covenants give him freedom to compete.

**Recommended fix:** In conjunction with obtaining Wrenfield's consent to the transaction (Issue 1), negotiate a side letter or amendment confirming that specific post-Closing integration steps (e.g., reporting to a new COO, combined plant operations) will not constitute Good Reason. At minimum, ensure that any post-Closing role changes are communicated carefully and documented as consistent with his existing duties.

---

## Issue 11 – NDA No-Contact Provision Has No Stated Expiration

**Document:** `mutual_nda_dreiloth_stemer.md`, Section 5.3

"Without the prior consent of Stemer, Dreiloth shall not… initiate or maintain contact with any officer, employee, customer, supplier, landlord or lender of the Company regarding the Company or the Transaction, except contacts in the ordinary course of business unrelated to the Transaction."

The NDA has no explicit term or expiration date in the visible text. Section 6.2 references "the Term" but it is not defined. The non-solicitation in Section 5.1 runs 18 months from March 16, 2026 (expiring ~September 16, 2027).

**Why it matters:** If the No-Contact provision survives Closing, it would be nonsensical—Dreiloth *owns* the Company post-Closing and must contact its employees, customers, suppliers, and landlords. Even pre-Closing, the provision could impede legitimate diligence (e.g., calling a supplier to confirm terms, or contacting the landlord about the Camden Lease). The "ordinary course of business unrelated to the Transaction" exception is narrow.

**Recommended fix:** Confirm that the NDA terminates in its entirety at Closing, superseded by the SPA (Section 6.7), the TSA (Section 7), and the Side Letter (Section 8.7). Add a sentence to Section 5.3: "This Section 5.3 shall terminate automatically at the Closing." If the NDA is not being amended, raise this at the next negotiation and get confirmation from Seller's counsel that the No-Contact provision does not survive Closing.

---

## Issue 12 – Bill of Sale: Linen Quantities Are "Approximate"

**Document:** `bill_of_sale_route_assets.md`, Schedule 2, introductory paragraph

"Quantities are approximate. The Pre-Closing Contribution conveys all Linen Inventory as defined in Section 1.2, whether or not reflected in the quantities below."

**Why it matters:** The definition of Linen Inventory in Section 1.2 is broad (all linen "used or held for use in the Business, wherever located"), so the "approximate" qualifier in Schedule 2 is backstopped by the definitional language. However, in practice, if a post-Closing count reveals significantly less linen than the ~1.2 million pieces listed, the shortfall could affect working capital (linen inventory is a current asset) and the par-level commitments to hospital customers. The "approximate" language gives Seller an argument that any discrepancy is immaterial.

**Recommended fix:** Add a provision in the Bill of Sale or the SPA that if a post-Closing physical count (to be conducted within 30 days after Closing) reveals a shortfall of more than 5% in any category listed in Schedule 2, the parties shall adjust the Closing Working Capital calculation accordingly. Alternatively, require Seller to certify the linen count as of the Contribution Date with a specific tolerance (e.g., ±3%).

---

## Issue 13 – SPA Section 9.5(f): Working Capital Offset Could Eliminate Indemnity Claims

**Document:** `stock_purchase_agreement.md`, Section 9.5(f)

"No Loss shall be recoverable under this Article IX to the extent included as a liability in the final determination of Closing Working Capital, Closing Indebtedness or Transaction Expenses."

**Why it matters:** If a pre-Closing liability (e.g., an accrued but unpaid surcharge from the Authority, or an unpaid vendor invoice) is properly reflected in the Closing Statement as a current liability, it reduces Closing Working Capital and thus reduces the Purchase Price. But it also means Buyer cannot *also* claim indemnity for that same item under Section 9.1(a). The risk is that Seller's Estimated Closing Statement (delivered 3 days before Closing per Section 2.4(a)) may understate liabilities, and by the time Buyer's Closing Statement (due 90 days post-Closing) corrects them, the item is "included in the final determination" and the indemnity claim is barred.

**Recommended fix:** This is standard mechanics, but flag it for the deal team: ensure that the 90-day Closing Statement process is resourced to catch all pre-Closing liabilities. If a liability is discovered that was *not* in the Estimated Closing Statement and *not* in the final Closing Statement (because it was unknown), it should remain available as an indemnity claim. The key is to document the timeline of when each liability was known or discoverable.

---

## Issue 14 – Stemer Board Consent: Single-Officer Authority to Amend

**Document:** `stemer_board_consent.md`, Section 3.2(a)

Each Authorized Officer (CEO, CFO, General Counsel, or Secretary), "acting alone," is authorized to execute the SPA "with such changes as the Authorized Officer executing it approves, that approval to be conclusively evidenced by that Authorized Officer's execution."

Section 11.2 requires Board approval only for: (a) reducing the Purchase Price, (b) increasing the Indemnity Escrow, (c) increasing limitations on Seller's liability, or (d) extending the Restricted Period.

**Why it matters:** A single Seller officer could, without Board approval, agree to amendments that are adverse to Buyer but not captured by the four carve-outs—for example, shortening the survival period for environmental reps, increasing the Basket, adding a new exclusion to the MAE definition, or reducing the Side Letter cap. SPA Section 11.8 requires Buyer's written consent for any amendment, so Buyer has a gate. But the point is that Seller's internal governance does not require elevated approval for many changes that would be material to Buyer, which could create pressure dynamics in negotiations (a Seller officer might "quickly" agree to something adverse to Buyer without full Board awareness).

**Recommended fix:** This is primarily a Seller governance issue, and Buyer's consent right under SPA Section 11.8 is the real protection. No change to the Board Consent is needed. But be aware of it in negotiations: if a Seller officer makes a concession that seems beyond their authority, you can raise the point. More practically, ensure that any side discussions or "clean-up" amendments are documented in writing and signed by both parties per Section 11.8.

---

## Issue 15 – No Maintenance Agreement for Camden Facility Washers in the Folder

**Documents:** `ostrava_washer_maintenance_agreement.md` (context); `transition_services_agreement.md`, Schedule A-7

The Ostrava agreement covers maintenance of tunnel washers, dryers, ironers, and related equipment at Dreiloth's *Newark, Delaware* plant. It does not cover the Camden Facility. The TSA provides only "Boiler and Steam Plant Maintenance" (Schedule A-7) from Seller for 9 months—scheduled inspection, preventive maintenance, and emergency call-out for boilers and steam distribution. There is no equivalent washer, dryer, or ironer maintenance agreement for the Camden Facility in the folder.

**Why it matters:** The Camden Facility's tunnel washers, dryers, and ironers are the core production assets. After the 9-month TSA expires, if no maintenance agreement is in place, the Company will be operating critical production equipment without a service contract. The Ostrava agreement's assignment provision (Section 11.3) allows assignment to a successor, but Ostrava is contracted for the Newark plant's specific equipment (Schedule 1, asset tags DR-NW-XXXX). Extending it to Camden would require adding equipment under Section 2.5.

**Recommended fix:** Confirm whether (a) the Camden Facility equipment is covered by an existing OEM service contract that transfers with the asset, (b) Seller has a maintenance vendor for Camden that will be identified and transitioned, or (c) Buyer intends to extend the Ostrava agreement to Camden post-TSA. If none of these is in place, flag it as a post-Closing workstream item and consider adding a TSA service line for washer maintenance (beyond boilers) during the 9-month transition.

---

## Lower-Priority Observations

| # | Document / Section | Observation |
|---|---|---|
| A | `stock_purchase_agreement.md`, § 4.11 | "Good operating condition" warranty on Route Assets is qualified by "in all material respects, ordinary wear and tear excepted." For a 24-vehicle fleet with units dating to 2019, consider a pre-Closing vehicle inspection right or specific mileage/condition warranties. |
| B | `bill_of_sale_route_assets.md`, § 2.4 | Tax treatment references both § 118 and § 351 "as applicable." Since Seller owns 100% of the Company, § 351 is the correct provision. The reference to § 118 is imprecise but unlikely to cause an issue. Confirm with tax counsel. |
| C | `transition_services_agreement.md`, § 4.5 | Late payment interest at 1% per month (12% annualized) is on the higher end. Not a major issue given the 30-day payment term, but note for cash flow planning. |
| D | `mutual_nda_dreiloth_stemer.md`, § 4.2 | Clean Team access requires Disclosing Party approval of specific employees. Ensure the deal team identifies and submits Clean Team members early to avoid delays in accessing competitively sensitive data (route profitability, customer pricing). |
| E | `stemer_board_consent.md`, § 8.4 | Seller's CFO is directed to establish a reserve for indemnity obligations. This is prudent but does not create a fund that Buyer can access—Buyer's recovery is still limited to the escrow and Seller's general assets. |

---

## Suggested Priority for Next Call with Opposing Counsel

1. **Wrenfield consent** (Issue 1) – deal-critical; without it, the key employee is unrestricted at Closing.
2. **TSA indemnity fix** (Issue 2) – material economic exposure; the current allocation is indefensible.
3. **Side Letter holdback tail** (Issue 3) – significant given the nature of wastewater liabilities.
4. **TSA assignment/subcontracting consent** (Issue 4) – data security and operational risk.
5. **Escrow sizing** (Issue 5) – practical collection risk.

Items 6–15 can be addressed in the amendment draft or flagged for the next turn.