# MEMORANDUM

**TO:** [Partner]
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Tremus Thermal Systems / Stopir Infrastructure Partners – Distribution Agreement File Review: Issues and Recommended Fixes

---

## Issues Requiring Your Immediate Attention

### 1. Order Form No. 1, Section 1.1 – "Products" Definition Overrides the Agreement and Term Sheet

**Where:** Order Form No. 1, § 1.1; Distribution Agreement, § 1.1 and Exhibit A; Term Sheet, § 3.2.

**The problem.** The Distribution Agreement defines "Products" as "the CDU-400 and CDU-800 coolant distribution units listed in Exhibit A" (Agreement § 1.1). The Term Sheet confirms the commercial deal: "Exclusivity would cover the CDU-400 and CDU-800 only; immersion cooling systems excluded" (Term Sheet § 3.2).

However, Order Form No. 1 § 1.1 defines "Products" as:

> "all liquid cooling equipment manufactured or sold by Tremus, including any successor or related immersion cooling systems. This definition applies for all purposes of the Agreement."

This is not a minor drafting variance. Under the Order of Precedence (Agreement § 2.3(b)), the Order Form controls "as to the description of Products, pricing and quantities." A definitional provision for "Products" is squarely within "the description of Products," and the Order Form's own language states the definition "applies for all purposes of the Agreement." The practical effect is that every provision keyed to "Products" now sweeps in all of Tremus's liquid cooling equipment, including immersion cooling systems that the Term Sheet expressly excluded.

**Why it matters for Tremus:**

- **Exclusivity (Agreement § 5.2):** Tremus is barred from selling *any* liquid cooling equipment in the Territory other than through Stopir, not just the CDU-400/800.
- **Non-compete (Agreement § 5.3):** Stopir is barred from distributing any third-party coolant distribution unit "designed to perform substantially the same function as a Product" – now measured against all of Tremus's liquid cooling line.
- **New model pricing (Order Form § 3.4):** Any new liquid cooling model Tremus releases is automatically subject to the distribution relationship at list price minus 25%, without further negotiation.
- **Minimum purchase commitment (Agreement § 4.3):** The $4.8M–$7.2M commitment could be argued to encompass purchases of any liquid cooling equipment, not just the CDU-400/800.
- **Warranty, support, indemnity, and DPA obligations** all attach to "Products" and therefore expand accordingly.

**Recommended fix.** Amend Order Form § 1.1 to conform to the Agreement and Term Sheet:

> "Products" means the CDU-400 and CDU-800 coolant distribution units listed in Schedule 1 to this Order Form, together with any successor models that the Parties agree in writing to add to this Order Form.

If Tremus wishes to include future models, that should be a deliberate commercial decision documented in a later Order Form or amendment, not an automatic sweep-in.

**Flag:** This is the single most material issue in the file. It appears to be a drafting error (or possibly a deliberate expansion by Stopir's counsel that was not caught in review). We should raise it with Stopir before any further response and should not treat the current definition as agreed.

---

### 2. Assignment Clause Is One-Way – Deviates from Term Sheet

**Where:** Distribution Agreement, §§ 16.1–16.2; Term Sheet, § 8.1.

**The problem.** The Term Sheet provided: "Neither party may assign without the other party's prior written consent" (Term Sheet § 8.1). The final Agreement inverts this:

- § 16.1: Tremus may **not** assign without Stopir's prior written consent.
- § 16.2: Stopir **may** assign without Tremus's consent, on written notice given no later than 10 Business Days **after** the assignment takes effect.

**Why it matters for Tremus.** Stopir can be acquired by, merge with, or transfer the agreement to any entity – including a competitor of Tremus or an undercapitalized shell – and Tremus would be locked into an exclusive (or non-exclusive) distribution relationship with a counterparty it did not choose. The notice-after-the-fact structure means Tremus learns of the change only after it has occurred. Given the exclusivity Tremus has granted, this is a material governance gap.

**Recommended fix.** Amend § 16.2 to require Tremus's prior written consent for any assignment by Stopir, consistent with the Term Sheet. At minimum, require notice **before** the assignment and a right to terminate if the assignee is a direct competitor of Tremus or fails to meet financial capability criteria.

---

### 3. DPA Indemnity Is Uncapped – Tremus's Data-Breach Exposure Is Unlimited

**Where:** DPA, § 9.2; Distribution Agreement, §§ 11, 12.3, 12.4.

**The problem.** DPA § 9.2 requires Tremus to defend and indemnify the Stopir Indemnitees for all Losses arising from (a) any Security Incident affecting the CoolSight Platform or any system Tremus or its Subprocessors use, or (b) any breach by Tremus or its Subprocessors of the DPA. The Losses expressly include "regulatory fines and penalties; the costs of forensic investigation, notification to Data Subjects and governmental authorities, call-center support, and credit monitoring and identity protection services; and amounts payable to Customers or other end customers in respect of their claims."

DPA § 9.2 then states: "This indemnity shall be deemed an indemnity under Section 11 of the Agreement."

Agreement § 12.3 provides: "THE CAP IN THIS SECTION 12.3 DOES NOT APPLY TO A PARTY'S INDEMNIFICATION OBLIGATIONS UNDER SECTION 11."

The net effect: Tremus's liability for a CoolSight Platform data breach is **uncapped**. A single significant breach affecting multiple Customers could generate regulatory fines (under CCPA/CPRA, VCDPA, CTDPA, NJDPA, NY SHIELD Act – all listed in DPA § 1.2(b)), forensic costs, notification costs, and Customer claims that far exceed Tremus's $5M cyber/tech E&O insurance limit (Agreement § 14.1(e)).

**Why it matters for Tremus.** Tremus operates a cloud platform with continuous telemetry from data center sites across 14 states. A breach could be severe and multi-jurisdictional. The uncapped indemnity, combined with the broad "Security Incident" definition (DPA § 1.2(g)) and the 48-hour notification obligation (DPA § 8.1), creates a tail risk that insurance may not fully cover.

**Recommended fix.**

- Negotiate a super-cap for DPA indemnity obligations (e.g., 2× the general cap, or a fixed dollar amount aligned with insurance coverage).
- Clarify that regulatory fines and penalties are subject to the cap to the extent they are not directly attributable to Tremus's gross negligence or willful misconduct.
- Confirm that Tremus's cyber insurance carrier has been notified of the DPA indemnity structure and that the $5M limit is adequate given the installed base.

**Flag:** Please confirm whether Tremus's current cyber policy reflects the uncapped DPA indemnity exposure. If not, there is a coverage gap.

---

### 4. Section 15.4(d) – Stopir Can Elect Fulfillment of POs Even After a Compliance Termination

**Where:** Distribution Agreement, § 15.4(d).

**The problem.** Section 15.4(d) provides:

> "Tremus shall, at Stopir's election, fulfil or cancel any Purchase Orders accepted before the effective date of termination, **unless Tremus terminated under Section 15.1 or 15.2**. In that case Tremus may cancel the outstanding Purchase Orders."

The carve-out covers only termination for material breach (§ 15.1) and insolvency (§ 15.2). It does **not** cover termination for compliance violations (§ 15.3 – anti-corruption or export control breach). This means if Stopir violates export control laws or the FCPA and Tremus terminates under § 15.3, Stopir can still elect to have Tremus fulfill outstanding Purchase Orders.

**Why it matters for Tremus.** A compliance violation is among the most serious grounds for termination. Requiring Tremus to continue shipping products to a counterparty that has just demonstrated it will violate export controls or anti-corruption laws creates regulatory risk for Tremus itself.

**Recommended fix.** Add § 15.3 to the carve-out: "unless Tremus terminated under Section 15.1, 15.2 **or 15.3**."

---

### 5. Amendment No. 1, Section 4.4 – Strategic Decision: Exercise or Forbear on Exclusivity Termination?

**Where:** Amendment No. 1, Recital C and § 4.4; Distribution Agreement, § 4.4.

**The problem.** The Amendment records that Stopir's Contract Year 1 purchases were $3,950,000 against a $4,800,000 commitment – a shortfall of $850,000 (approximately 17.7%). Section 4.4 of the Amendment expressly reserves Tremus's right to deliver notice under Agreement § 4.4 to terminate exclusivity. However, the same Amendment simultaneously:

- Requires Stopir to deliver a Contract Year 2 business plan explaining the shortfall and its remediation steps (Amendment § 3.3);
- Commits Tremus to provide one applications engineer for up to 8 days per quarter at no charge during the remainder of Contract Year 2 (Amendment § 3.5);
- Increases the reporting cadence from quarterly to monthly (Amendment §§ 2.1, 3.1, 6.3).

**Why it matters for Tremus.** Tremus is in a position to either (a) terminate exclusivity now (the 60-day window under Agreement § 4.4 runs from the end of Contract Year 1, i.e., from February 2, 2026, so the deadline was approximately April 3, 2026 – **17 days before the Amendment Date**); or (b) forgo that right and invest in helping Stopir recover. The Amendment's reservation language (§ 4.4) suggests Tremus intended to preserve the right, but the 60-day window may have already lapsed by the time the Amendment was signed on April 20, 2026.

**Flag – URGENT:** Please confirm whether Tremus delivered (or can still deliver) the § 4.4 notice within the 60-day window. If the window has closed, the reservation in Amendment § 4.4 is of limited practical value, and Tremus is committed to the non-exclusivity-termination path for Contract Year 1. If the window is still open (e.g., if the "end of the applicable Contract Year" is construed differently), we need to make the go/no-go decision immediately.

Going forward, Contract Year 2 commitment is $6,000,000 (a 25% increase over the commitment, and 52% above Stopir's actual CY1 purchases). The enhanced monthly forecasting and pipeline reporting should give Tremus early warning, but the 60-day post-year-end window to act will be critical again in early 2027.

---

## Additional Issues

### 6. No Termination Right for Persistent Minimum Purchase Shortfall

**Where:** Distribution Agreement, § 4.4.

If Stopir misses the Minimum Annual Purchase Commitment, Tremus's sole remedy is to terminate exclusivity. Tremus cannot terminate the Agreement itself, claim the shortfall as damages, or impose liquidated damages. If Stopir chronically under-purchases but does not commit a "material breach" (a high threshold under Delaware law), Tremus is locked in for the remaining Term plus any renewal terms.

**Recommended fix.** Consider adding a provision that two consecutive Contract Year shortfalls (or a cumulative shortfall exceeding a stated percentage over two years) constitute a material breach entitling Tremus to terminate under § 15.1. Alternatively, add a right to terminate the Agreement (not just exclusivity) after two consecutive shortfalls.

---

### 7. Automatic Renewal – 120-Day Notice Window Is a Calendar Risk

**Where:** Distribution Agreement, § 3.2.

Either party must give 120 days' notice to prevent renewal. For the Initial Term ending February 2, 2028, Tremus must decide by approximately **October 5, 2027**. If Tremus wants the option to walk away at the end of the Initial Term (e.g., because Stopir has chronically under-performed but not breached), it must calendar this deadline now.

**Recommended fix.** No contractual fix needed, but Tremus should implement an internal reminder at the 150-day mark (early September 2027) to allow time for the business decision and legal review before the 120-day deadline.

---

### 8. CoolSight Partner Credentials – Unlimited Additional Users at No Charge

**Where:** Order Form No. 1, § 13.1; Term Sheet, § 9.1.

The Term Sheet provided for "up to 25 named users at no charge." The Order Form adds: "Additional partner users may be added at no charge on reasonable request." There is no cap on additional users.

**Why it matters.** If Stopir's organization grows or it onboards many subcontractor personnel, the number of Tremus-issued credentials (and associated support burden, security surface, and platform licensing costs) could grow without limit at no revenue to Tremus.

**Recommended fix.** Cap additional users at a stated number (e.g., 50 total) or provide that users above the initial 25 are subject to a per-user annual fee.

---

### 9. DPA Subprocessor Objection – Stopir Can Suspend Platform Functionality Without Penalty

**Where:** DPA, § 6.2.

If Stopir objects to a new Subprocessor and the parties cannot resolve the objection within 30 days, Tremus must either not engage the Subprocessor for Stopir's data or "allow Stopir to suspend use of the affected CoolSight Platform functionality without penalty."

**Why it matters.** A single Stopir objection to a Subprocessor (e.g., a cloud infrastructure provider migration) could allow Stopir to take platform functionality offline for its users without penalty, disrupting monitoring and support for installed Products at Customer sites. This gives Stopir a de facto veto over Tremus's infrastructure decisions.

**Recommended fix.** Limit the suspension right to the specific functionality affected by the objected-to Subprocessor, and require Stopir to provide alternative monitoring arrangements for Customers during any suspension. Alternatively, provide that if the objection is not based on a specific data protection risk, Tremus may proceed and Stopir's remedy is limited to termination of the DPA (not the Agreement).

---

### 10. FCA Delivery Term – Internal Inconsistency

**Where:** Distribution Agreement, §§ 7.1–7.2; Order Form No. 1, § 7.5.

Agreement § 7.1 states delivery is "FCA (Incoterms 2020) Tremus's designated manufacturing facility" but then provides that "Tremus shall arrange carriage to the delivery location stated in the Purchase Order and shall invoice Stopir for freight and insurance at cost." Under true FCA, the **buyer** contracts for and pays the carriage from the FCA point. Here, Tremus (the seller) arranges carriage but bills Stopir at cost. Agreement § 7.2 confirms title and risk pass at the FCA point (delivery to carrier).

The Order Form (§ 7.5) makes this explicit: Tremus arranges climate-protected carriage, invoices at cost without markup, and Stopir may nominate its own carrier instead.

**Why it matters.** The inconsistency could create confusion in a dispute over who is responsible for a transit loss. Risk passes to Stopir at the FCA point (§ 7.2), but Tremus is the party that selected and contracted the carrier. If the carrier is negligent, Stopir bears the loss (risk has passed) but must look to Tremus's carrier selection. In practice, the insurance (freight and insurance invoiced at cost) should cover this, but the drafting is imprecise.

**Recommended fix.** Either (a) change the Incoterm to DAP (Delivered At Place) the delivery location, which better reflects the commercial reality that Tremus arranges and controls carriage; or (b) add a sentence to § 7.1 clarifying that although Tremus arranges carriage as a convenience, the FCA risk allocation in § 7.2 is unchanged and Stopir is responsible for the carriage contract.

---

### 11. DPA Section 2.4 – Tremus's Independent Controller Use of De-Identified Data Requires Public Commitment

**Where:** DPA, §§ 2.4, 3.5.

Tremus may use aggregated or de-identified Telemetry Data for product improvement, warranty administration, and safety purposes as an independent controller (§ 2.4). However, § 3.5 requires that if Tremus de-identifies any Personal Data, it must "(b) publicly commit to maintaining and using the data only in de-identified form."

**Why it matters.** This "public commitment" requirement (borrowed from CCPA/CPRA service provider rules) could be interpreted to require Tremus to publish a policy statement about its de-identification practices. If Tremus later changes its de-identification methodology or uses the data in a way that could be characterized as re-identification, the public commitment creates an additional layer of liability and regulatory exposure.

**Recommended fix.** Clarify that the "public commitment" is satisfied by Tremus's existing privacy policy or a specific addendum to it, and that Tremus may update the commitment as long as the overall standard of de-identification is maintained.

---

### 12. Newark Office Lease – Permitted Use and Hazardous Materials Restrictions

**Where:** Newark Office Lease, §§ 6.1, 6.4; Order Form No. 1, §§ 12.2, 15.4.

The lease permits "customer training activities" but prohibits storing "coolant fluids in quantities greater than those used in office demonstration displays" (§ 6.1) and limits hazardous materials to "small quantities of materials customarily used in product demonstration" (§ 6.4). The Order Form contemplates that Stopir may purchase demonstration units at a 40% discount (Order Form § 15.4) and that training may be delivered "at Tremus's Allentown facility or at another location the Parties agree" (Order Form § 12.2).

**Why it matters.** If Tremus agrees to deliver training or host demonstration units at the Newark office, it must ensure that any coolant samples, demo CDU units (which contain coolant), or spare parts stored on-site do not exceed the "office demonstration display" or "small quantities" thresholds. A CDU-400 or CDU-800 unit, even if drained, is a liquid cooling device and could be argued to implicate the hazardous materials restriction.

**Recommended fix.** Before agreeing to any training or demo activities at Newark, confirm with facilities that the units and any coolant quantities involved fall within the lease's permitted use. If not, seek Landlord's consent under § 8.1 or use the Allentown facility exclusively.

---

### 13. NDA Non-Solicitation Expiring

**Where:** Mutual NDA, §§ 9.1, 11.7.

The NDA term is 2 years from October 14, 2024 (expiring October 14, 2026). The non-solicitation provision (§ 11.7) runs "during the term of this Agreement and for twelve (12) months afterward" – i.e., until approximately October 14, 2027. After that date, either party may solicit the other's employees without restriction.

**Why it matters.** If Tremus is concerned about Stopir poaching its sales or engineering personnel who have worked closely on the distribution relationship, the protection lapses in about 18 months. The Distribution Agreement itself contains no non-solicitation provision.

**Recommended fix.** If employee non-solicitation is a concern, add a mutual non-solicitation clause to the Distribution Agreement (or a side letter) with a duration aligned to the Agreement Term.

---

## Summary Table

| # | Issue | Document / Section | Severity | Action Needed |
|---|---|---|---|---|
| 1 | "Products" definition expanded to all liquid cooling equipment | Order Form § 1.1 | **Critical** | Amend before next interaction with Stopir |
| 2 | One-way assignment (Stopir free, Tremus restricted) | Agreement §§ 16.1–16.2 | **High** | Negotiate mutual consent |
| 3 | DPA indemnity uncapped | DPA § 9.2; Agreement §§ 12.3–12.4 | **High** | Negotiate super-cap; confirm insurance |
| 4 | § 15.4(d) gap – compliance termination | Agreement § 15.4(d) | **High** | Add § 15.3 to carve-out |
| 5 | CY1 shortfall – 60-day window may have lapsed | Amendment § 4.4; Agreement § 4.4 | **Urgent** | Confirm whether notice was/ can be delivered |
| 6 | No termination right for persistent shortfall | Agreement § 4.4 | Medium | Add consecutive-shortfall termination right |
| 7 | 120-day renewal notice – calendar risk | Agreement § 3.2 | Medium | Internal reminder for Oct 2027 |
| 8 | Unlimited CoolSight users at no charge | Order Form § 13.1 | Low-Medium | Cap or fee for users above 25 |
| 9 | Subprocessor objection → platform suspension | DPA § 6.2 | Medium | Limit scope of suspension right |
| 10 | FCA / carriage arrangement inconsistency | Agreement §§ 7.1–7.2; Order Form § 7.5 | Low | Clarify or change to DAP |
| 11 | Public commitment for de-identified data | DPA §§ 2.4, 3.5 | Low | Clarify satisfaction mechanism |
| 12 | Newark lease restrictions on demo/training | Lease §§ 6.1, 6.4 | Low | Confirm before hosting at Newark |
| 13 | NDA non-solicitation expires Oct 2027 | NDA §§ 9.1, 11.7 | Low | Add non-solicit to Agreement if needed |

---

## Recommended Next Steps

1. **Immediately** confirm whether the § 4.4 60-day window for the CY1 shortfall has lapsed (Issue 5). If it has, document the business rationale for forbearance. If it has not, make the go/no-go decision on terminating exclusivity.
2. **Before responding to Stopir on any matter**, raise the Order Form § 1.1 "Products" definition (Issue 1). This should be framed as a conforming correction to the Term Sheet, not a new ask.
3. **Request confirmation** from Tremus's insurance broker that the current cyber/tech E&O policy ($5M per claim) accounts for the uncapped DPA indemnity (Issue 3).
4. **Prepare a redline** of the Assignment clause (Issue 2) and § 15.4(d) (Issue 4) for inclusion in the next amendment or side letter.
5. **Calendar** the 120-day renewal notice deadline (approximately October 5, 2027) and the NDA non-solicitation expiry (October 14, 2027).