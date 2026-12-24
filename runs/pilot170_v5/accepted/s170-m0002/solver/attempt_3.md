# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Gasask Water Utilities, Inc. / Douveth Chemical Company – Supply Arrangement: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all ten documents in the matter folder. I identify twenty issues, ranging from a critical change-of-control consent gap that must be addressed before the expected January 15, 2027 closing, to structural drafting conflicts between the SOW and the master Agreement, to insurance coverage gaps. Issues are listed in descending order of urgency and materiality.

---

## Issue 1 – Change of Control Consent Not Sought (Critical / Time-Sensitive)

**Where:** Supply Agreement § 18.4; § 1.1 (definition of "Change of Control"); Notice Letter § 2.1, § 3.1.

**Problem.** Section 18.4 provides that "[a]ny Change of Control of Customer shall be deemed an assignment of this Agreement requiring the prior written consent of Supplier. If a Change of Control of Customer occurs without the prior written consent of Supplier, Supplier may terminate this Agreement upon written notice to Customer." The "Change of Control" definition in § 1.1 is triggered by acquisition of more than 50% of Customer's voting equity by a non-Affiliate. The Notice Letter (§ 2.1) discloses that Gasask Holdings has agreed to sell 100% of Gasask's equity to Pellworth Infrastructure Partners, L.P., a private infrastructure fund that is not an Affiliate. Closing is expected January 15, 2027 (Notice Letter § 2.2).

Critically, the Notice Letter states at § 3.1: "No action is required on Douveth's part in connection with the Transaction, and you do not need to sign or return this letter." This is incorrect as a matter of contract. Section 18.4 requires Supplier's *prior written consent*. The letter is framed as informational only and does not request consent.

**Why it matters.** If the Transaction closes on January 15, 2027 without Douveth's written consent, Douveth has an immediate right to terminate the entire Supply Agreement (and, by extension, Order Form No. 1, the SOW, the Service Level Schedule, and the DPA). For a public water utility that depends on a continuous supply of disinfection and coagulation chemicals, this is an existential operational risk. Even if Douveth does not terminate, the absence of consent gives Douveth significant leverage to demand concessions (price increases, reduced service levels, etc.) as a condition of consent.

**Recommended fix.** Before closing, Gasask should:
1. Send a formal written request for consent under § 18.4, referencing the Transaction and providing reasonable information about Pellworth (financial strength, operating plans for Gasask).
2. Negotiate a consent letter or a short amendment in which Douveth consents to the Change of Control, ideally in exchange for a commitment that the Parent Guaranty will be replaced by comparable credit support from Pellworth or its holding entity (see Issue 10).
3. If Douveth withholds consent, evaluate whether to seek a court declaration that consent cannot be unreasonably withheld (the Agreement does not contain a "reasonableness" qualifier in § 18.4, which makes this uncertain under Delaware law) or to structure the Transaction to close after obtaining consent.

---

## Issue 2 – SOW Governing Law and Venue Conflict with the Agreement

**Where:** SOW § 11.1 (Texas law); § 11.2 (Harris County, Texas venue); Supply Agreement § 20.1 (Delaware law); § 20.2 (Wilmington, Delaware venue); § 1.3 (order of precedence).

**Problem.** The SOW specifies Texas governing law and exclusive venue in Harris County, Texas. The master Agreement specifies Delaware governing law and exclusive jurisdiction in Wilmington, Delaware. Under the order of precedence in § 1.3 of the Agreement, the SOW "shall prevail with respect to the Products or Services it covers." The SOW covers the Services (chemical feed system installation, maintenance, telemetry).

This creates a split: disputes about the Products (chemicals) are governed by Delaware law in Delaware; disputes about the Services (feed systems, telemetry) are governed by Texas law in Texas.

**Why it matters.** Many real-world failures will implicate both Products and Services simultaneously. For example, if Off-Specification ferric chloride crystallizes in a Feed System and causes a pump failure, the claim involves both the Product (specification non-conformity) and the Service (Feed System maintenance). The parties would litigate over which forum and body of law applies before reaching the merits. This increases cost, delays resolution, and creates uncertainty about which substantive rules (e.g., Texas vs. Delaware on warranty, indemnity, or limitation of liability) govern.

**Recommended fix.** Amend SOW § 11 to conform to the Agreement: Delaware governing law and Wilmington, Delaware venue. If the Texas venue was negotiated for the convenience of the field service team, consider a compromise: Delaware law governs, but the parties consent to non-exclusive venue in Harris County for Services-only disputes. At minimum, add a clarifying sentence: "To the extent any dispute arises solely from the Services and does not involve the Products, the provisions of this Section 11 apply. To the extent a dispute involves both Products and Services, Section 20 of the Agreement applies."

---

## Issue 3 – Order Form Liability Cap May Override Agreement Exceptions

**Where:** Order Form No. 1 § 6.1 (Supplier cap); § 6.2 (cap determination); Supply Agreement § 14.1 (mutual cap); § 14.3 (exceptions); § 1.3 (precedence).

**Problem.** Order Form § 6.1 caps Supplier's aggregate liability for claims "arising under or relating to this Order Form or the Products supplied under it" at fees paid in the preceding 12 months. It does not reference or incorporate the exceptions in Agreement § 14.3 (which carve out indemnification, Off-Specification Product liability, confidentiality breaches, gross negligence/willful misconduct/fraud, and Customer's payment obligation).

Under § 1.3, the Order Form prevails "with respect to the Products or Services it covers." A literal reading of § 6.1 as a complete statement of the cap for Products—without the § 14.3 exceptions—would cap even Off-Specification Product claims at roughly $200,000 per month (based on the $2.4M Annual Minimum divided by 12).

**Why it matters.** The entire risk allocation in the Agreement is built on the premise that Off-Specification Product claims are uncapped (§ 14.3(b)) and that Supplier's indemnity obligations are uncapped (§ 14.3(a)). If the Order Form cap overrides these exceptions, Gasask's protection against a contaminated chemical delivery (e.g., perchlorate exceeding limits, causing a public health event and regulatory enforcement) is reduced to a modest sum.

**Recommended fix.** Add to Order Form § 6.1: "Notwithstanding the foregoing, the exceptions set out in Section 14.3 of the Agreement apply to the limitation in this Section 6.1." Alternatively, restate the exceptions within § 6.1 itself.

---

## Issue 4 – Customer Indemnity for Facility Releases Is Overbroad

**Where:** Supply Agreement § 13.2 (Customer indemnity); § 13.1(b) (Supplier indemnity for Off-Spec Product); § 13.1(d) (Supplier indemnity for pre-title Releases); § 6.1–6.2 (title and risk of loss).

**Problem.** Section 13.2 requires Customer to indemnify Supplier for "any Claim, including any Environmental Claim, arising from the storage, handling, use or discharge of Products at the Facilities, **whether or not caused in part by the negligence of Supplier**." Title and risk of loss pass at the Delivery Point (§ 6.1–6.2). Once Product is in Customer's tank, any Release is "at the Facilities" and triggers Customer's indemnity.

Consider this scenario: Supplier delivers Off-Specification sodium hypochlorite with perchlorate above the 0.5 mg/L limit (Schedule 1, Order Form No. 1). Title passes at the Delivery Point. The contaminated product is dosed into the treatment process and a Release occurs. Supplier's indemnity under § 13.1(d) (pre-title Release) does not apply because title has passed. Supplier's indemnity under § 13.1(b) (Off-Specification Product) does apply. But Customer's indemnity under § 13.2 *also* applies because the Release arose from "use of Products at the Facilities." Douveth could argue that § 13.2 offsets or supplants § 13.1(b), or that the two indemnities must be apportioned.

**Why it matters.** The "whether or not caused in part by the negligence of Supplier" language is particularly dangerous. It means that even if Supplier's negligence (delivering Off-Spec Product) was a contributing cause of the Release, Customer still owes an indemnity. This inverts the expected risk allocation.

**Recommended fix.** Amend § 13.2 to add: "Customer's indemnification under this Section 13.2 shall not apply to the extent a Claim arises from or is contributed to by (a) Off-Specification Product, (b) Supplier's breach of its representations, warranties or obligations under this Agreement, or (c) the negligence or willful misconduct of Supplier, its subcontractors or their personnel." This preserves Customer's indemnity for Releases caused by its own operations (e.g., a tank overfill due to operator error) while carving out Supplier-caused events.

---

## Issue 5 – Supplier's Unilateral Assignment Right

**Where:** Supply Agreement § 18.1 (general anti-assignment); § 18.3 (Supplier's assignment right); § 18.4 (Customer Change of Control).

**Problem.** Section 18.3 permits Supplier to assign the Agreement "in whole or in part, and delegate any or all of its obligations under this Agreement, to any third party upon written notice to Customer." No consent is required. No financial-strength or capability standard applies. This is sharply asymmetric: Customer cannot assign without consent (§ 18.1), and a Change of Control of Customer triggers the consent requirement (§ 18.4).

**Why it matters.** Douveth could sell its municipal water solutions business to a smaller, less capitalized entity, or to a direct competitor of Gasask's other suppliers, and Gasask would be bound. For a regulated public water utility, the identity and financial strength of the chemical supplier is material to permit compliance, continuity of supply, and insurance.

**Recommended fix.** Amend § 18.3 to provide: "Supplier may assign this Agreement, in whole or in part, to a third party upon not less than thirty (30) days' prior written notice to Customer, provided that (a) the assignee is an entity with a net worth of not less than $[X] and an A.M. Best or equivalent rating of not less than [Y]; (b) the assignee assumes all of Supplier's obligations under this Agreement in writing; and (c) Customer may object on reasonable grounds relating to the assignee's financial strength, technical capability, or compliance history, in which case the Parties shall discuss the objection in good faith."

---

## Issue 6 – CGL Policy Does Not Cover Contractual Indemnity (Missing Endorsement)

**Where:** Certificate of Insurance § 5.3 (CGL coverage details); Supply Agreement § 12.1(a) (requires "contractual liability coverage"); § 13.1 (Supplier's indemnity obligations).

**Problem.** The CGL policy (CGL 7720418-06) states: "Contractual liability coverage | Included (insured contract definition amended per CG 24 26 04 13 is **not** attached; standard insured contract definition applies, including tort liability assumed under a contract)."

The standard ISO "insured contract" definition (CG 00 01) covers only: (i) settlement contracts; (ii) indemnity for the insured's employees; (iii) indemnity arising from a contract that the insured would have in the absence of the contract (i.e., tort liability); and (iv) certain other narrow categories. Supplier's broad indemnity under § 13.1 (covering Off-Spec Product, negligence, IP infringement, etc.) is a contractual assumption of liability that goes well beyond tort. Without CG 24 26 04 13 (which defines "insured contract" as any contract that imposes liability on the insured), the CGL carrier has a colorable argument that § 13.1 indemnity claims are not covered.

**Why it matters.** If Gasask makes a claim under Supplier's § 13.1 indemnity (e.g., for an Off-Spec Product incident), and the CGL carrier denies coverage on the "insured contract" ground, Gasask is left pursuing an unsecured judgment against Douveth. The $2M CGL limit is effectively unavailable for the most likely indemnity scenarios.

**Recommended fix.** Require Douveth to attach CG 24 26 04 13 (or an equivalent endorsement that broadens "insured contract" to include the indemnity obligations under the Supply Agreement) to the CGL policy. Confirm this in writing with the producer (Harwell Gentry Risk Advisors) and require an updated certificate. Alternatively, request that the CGL policy include a specific "scheduled contract" endorsement naming the Supply Agreement.

---

## Issue 7 – Umbrella Does Not Exceed Pollution Legal Liability Layer

**Where:** Certificate of Insurance § 5.7 (Umbrella); Schedule B (underlying insurance); Supply Agreement § 12.1(c) (PLL $10M); § 12.1(e) (Umbrella $10M "following form over the coverages in clauses (a), (b) and (d)").

**Problem.** The umbrella policy (UMB 6602215-05) follows form over CGL, Auto, and Employer's Liability only (Schedule B). The PLL policy (PLL 3304882-03, $10M) is *not* scheduled as underlying insurance for the umbrella. This is consistent with the Agreement, which requires the umbrella to follow form over clauses (a), (b), and (d)—not (c).

The result: maximum pollution coverage is $10M (the PLL limit). There is no excess layer above $10M for pollution claims.

**Why it matters.** A significant Release of water treatment chemicals (e.g., a large sodium hypochlorite spill into a receiving waterway) could generate natural resource damages, cleanup costs, and third-party bodily injury claims well in excess of $10M. The PLL policy also has a $50,000 self-insured retention per claim (Certificate § 5.5), further reducing effective coverage.

**Recommended fix.** Request that Douveth add the PLL policy as scheduled underlying insurance for the umbrella, or purchase a separate $10M excess pollution layer. If Douveth resists on cost grounds, assess whether Gasask's own environmental impairment liability (EIL) policy, if any, fills the gap, and document the risk acceptance.

---

## Issue 8 – Term Sheet Renewal Terms Differ Materially from the Agreement

**Where:** Term Sheet § 5.2 (one-year renewals, 60 days' notice); Supply Agreement § 3.2 (renewals "equal in length to the Initial Term" = 5 years, 120–90 days' notice).

**Problem.** The Term Sheet contemplated one-year renewal terms with 60 days' non-renewal notice. The executed Agreement provides for five-year renewal terms with a 90–120 day notice window. The Term Sheet is non-binding (§ 22.1), so the Agreement controls. However, the discrepancy suggests the parties negotiated to different endpoints, and Gasask may have accepted 5-year renewals without fully appreciating the difference from the 1-year renewals it expected.

**Why it matters.** If the Initial Term (ending January 31, 2030) expires and Gasask wants to exit, it must give notice between 90 and 120 days before that date (i.e., between approximately October 2 and November 2, 2029). Miss that window and Gasask is locked in for another five years. The 1-year renewal in the Term Sheet would have provided annual exit flexibility.

**Recommended fix.** If 5-year renewals are acceptable, no amendment is needed, but the commercial team should calendar the non-renewal notice deadline (no later than approximately October 2, 2029). If 1-year renewals were the business deal, negotiate an amendment to § 3.2 before the first renewal window opens.

---

## Issue 9 – Parent Guaranty Post-Transaction Uncertainty

**Where:** Notice Letter § 7.1; Parent Guaranty Recital B; § 3.1(c); § 6.2; § 8.3.

**Problem.** The Parent Guaranty was given by Gasask Holdings, LLC on the basis that it "owns, directly or indirectly, all of the issued and outstanding equity interests of the Customer" (Recital B). After the Pellworth Transaction closes, Holdings will no longer own Gasask. The Guaranty does not automatically terminate—§ 3.1(c) provides that it is not affected by "any change in the corporate existence, structure or ownership of the Customer," and § 8.1 keeps it in effect until the later of Agreement expiration or payment in full. However, the commercial rationale for the Guaranty (parent supporting subsidiary) evaporates.

The Notice Letter (§ 7.1) states: "We will write to you separately about credit support arrangements following closing." No such letter is in the file.

**Why it matters.** If Holdings has no economic stake in Gasask post-closing, its incentive to honor the Guaranty is reduced. Conversely, if Holdings merges into or is acquired by Pellworth as part of the Transaction structure, § 6.2 (maintain legal existence) could be triggered. Douveth may demand replacement credit support as a condition of its § 18.4 consent (see Issue 1), creating a negotiation point.

**Recommended fix.** Before closing:
1. Determine the post-closing structure for Holdings. Will it continue as a separate entity? Will it merge into a Pellworth holding company?
2. If Holdings continues, confirm in writing that the Guaranty remains in effect and that Holdings' obligation is unaffected by the change in ownership of Gasask.
3. If Holdings will merge or dissolve, arrange replacement credit support (a new parent guaranty from the Pellworth holding entity, or a standby letter of credit) and deliver it to Douveth before or simultaneously with closing, invoking § 8.3.
4. Coordinate this with the § 18.4 consent request (Issue 1) so that both are resolved in a single package.

---

## Issue 10 – Order Form Cap Determined at Notice Date; Erodes with Each Claim

**Where:** Order Form No. 1 § 6.2.

**Problem.** Section 6.2 provides: "The amount available under Section 6.1 shall be determined as of the date on which Customer first gives Supplier written notice of the claim, and amounts paid by Supplier in respect of any claim shall reduce the amount available for subsequent claims."

This means the cap is a single pot. If Gasask makes a $150,000 claim in month one and a $200,000 claim in month two, the second claim has only the remainder of the 12-month cap available.

**Why it matters.** In a year with multiple delivery failures or quality incidents, the cap erodes quickly. By the time a serious Off-Spec Product event occurs (which, if Issue 3 is not fixed, would be subject to this cap), the available amount may be significantly reduced by prior smaller claims.

**Recommended fix.** Amend § 6.2 to provide that the cap is determined separately for each distinct claim or incident, or that the 12-month measurement period runs from the date of the loss (not the date of notice). At minimum, clarify that the cap does not erode for claims that are the subject of a good-faith dispute.

---

## Issue 11 – SOW Term Tied to Order Form; Product Termination Kills Services

**Where:** SOW § 2.1; Supply Agreement § 17.3(a) (termination for three Off-Spec deliveries).

**Problem.** SOW § 2.1 states: "This SOW begins on the SOW Effective Date. It continues until the expiration or termination of Order Form No. 1." If Gasask terminates Order Form No. 1 under § 17.3(a) because of repeated Off-Spec Product deliveries, the SOW also terminates. This means the Feed System maintenance, telemetry, and Corrective Maintenance obligations end simultaneously.

**Why it matters.** The Feed Systems are installed at Gasask's facilities and are integral to safe operation. If the SOW terminates, Supplier is no longer obligated to maintain them. Supplier would remove its Telemetry Equipment (§ 8.2) and could walk away from the maintenance relationship, leaving Gasask to find a new service provider for pumps that are now Gasask-owned (§ 8.1) but for which Supplier has the expertise, spare parts, and documentation.

**Recommended fix.** Amend SOW § 2.1 to provide: "This SOW continues until the later of (a) the expiration or termination of Order Form No. 1, and (b) the completion of the Maintenance Phase for all Feed Systems. Termination of Order Form No. 1 for reasons relating to the Products (including under Section 17.3(a) or (b) of the Agreement) shall not terminate this SOW as to Feed Systems already Accepted."

---

## Issue 12 – SOW Corrective Maintenance Parts Approval Gap at Wastewater Site

**Where:** SOW § 9.3.

**Problem.** Section 9.3 requires Customer's written approval before Supplier installs any non-warranty, non-wear-part costing more than $5,000, "except in an emergency affecting a disinfection or coagulation Feed System at a drinking water Site." Clear Fork is a wastewater site. There is no emergency exception for Clear Fork.

**Why it matters.** If a critical component (e.g., a diaphragm pump drive motor) fails at Clear Fork on a Saturday and the replacement part costs $6,000, Supplier could argue it needs written approval before installing it. The 24/7 Corrective Maintenance obligation (§ 4.5) is undercut by the approval requirement.

**Recommended fix.** Extend the emergency exception to all Sites: "except in an emergency affecting a disinfection or coagulation Feed System at any Site." Alternatively, lower the approval threshold for emergency work to $10,000 or eliminate it for emergencies entirely.

---

## Issue 13 – PLL Self-Insured Retention ($50,000 per Claim)

**Where:** Certificate of Insurance § 5.5; Supply Agreement § 12.1(c).

**Problem.** The Pollution Legal Liability policy carries a $50,000 self-insured retention per claim. The Agreement requires PLL coverage "with limits of not less than $10,000,000 per claim and in the aggregate" but does not address SIRs or deductibles.

**Why it matters.** For any pollution claim, the first $50,000 is borne by Douveth (not the insurer). As additional insured, Gasask's recovery from the policy is reduced by the SIR. In a small Release event (e.g., a 200-gallon ferric chloride spill during unloading), the total cleanup and third-party costs might be $80,000. After the $50,000 SIR, only $30,000 is available from the policy.

**Recommended fix.** Request that the SIR be waived for claims in which Gasask (as additional insured) is the claimant, or that the SIR be reduced to $10,000. If Douveth resists, document the gap and ensure Gasask's own environmental insurance (if any) accounts for it.

---

## Issue 14 – Service Level Termination Window (90 Days) Is Easy to Miss

**Where:** Service Level Schedule § 6.2 (90-day window); § 7.1 (Performance Report due 10 Business Days after month-end).

**Problem.** Customer's termination right for a Critical Service Level Failure expires 90 days after receipt of the Performance Report showing the failure. There is no cure period, but there is a strict deadline. If Gasask's operations team receives a Performance Report in, say, March showing an SL-1 failure at Cypress Bend in February, the termination right expires in June. If no one tracks this, the right is lost.

**Why it matters.** The termination right under § 6.2 is one of Gasask's most powerful levers for addressing chronic underperformance. Losing it by inaction weakens Gasask's position significantly.

**Recommended fix.** Implement an internal process: upon receipt of each monthly Performance Report, the Director of Procurement (or designee) should review it for Critical Service Level Failures and calendar the 90-day deadline. If a failure is identified, escalate to the General Counsel within 10 Business Days to preserve the option.

---

## Issue 15 – "Fees Paid or Payable" Cap Language Is Ambiguous

**Where:** Supply Agreement § 14.1.

**Problem.** The cap is "fees paid or payable in the 12 months preceding the claim." "Payable" is not defined. Does it include: (a) the Annual Minimum shortfall payment (Order Form § 4.5)? (b) disputed invoices? (c) service credits that reduce what is "payable"? (d) fees for Services under the SOW?

**Why it matters.** For Gasask (the likely claimant against Supplier), a broader cap is better (more money available for recovery). If "payable" is read to include only undisputed Product invoices, the cap is roughly $200,000/month. If it also includes SOW maintenance fees (~$5,700–$17,100/month across all Sites) and the shortfall payment, the cap is somewhat higher. The difference may matter in a close case.

**Recommended fix.** Clarify in an amendment that "fees paid or payable" means the sum of (a) invoiced prices for Products delivered, (b) invoiced fees for Services performed, and (c) any shortfall payment due under Order Form § 4.5, in each case whether or not disputed, less any service credits applied.

---

## Issue 16 – DPA Subprocessor Access to Customer Data at Facilities

**Where:** DPA Annex 3 (Gulf Coast Controls; Bayou Mechanical Services); § 5.3 (subprocessor terms); SOW Attachment A.3 (approved subcontractors); Supply Agreement § 11.3 (no subcontracting without consent).

**Problem.** Two SOW subcontractors—Gulf Coast Controls & Instrumentation and Bayou Mechanical Services—are listed as authorized Subprocessors in DPA Annex 3 with access to "Facility contact details and site access records." They are also listed as approved subcontractors in SOW Attachment A.3. The DPA requires that before any Subprocessor processes Customer Personal Data, Supplier must have a written agreement imposing data protection obligations "no less protective" than the DPA (§ 5.3).

**Why it matters.** These subcontractors are on-site at critical infrastructure facilities and have access to operator identities, site access records, and potentially telemetry data. If their security practices are inadequate, a breach could expose Gasask's personnel and facility information. Gasask has no direct contractual relationship with them.

**Recommended fix.** Request that Douveth confirm in writing that data protection agreements meeting DPA § 5.3 have been executed with both subcontractors. Consider requiring that the agreements include the Security Measures in DPA Annex 2 and the incident notification obligations in DPA § 7. If the subcontractors' scope changes, require updated DPA Annex 3 and re-consent under SOW § 11.3 / Agreement § 11.3.

---

## Issue 17 – Notice Letter Does Not Address § 18.4 Consent (Related to Issue 1)

**Where:** Notice Letter § 3.1; Supply Agreement § 18.4.

**Problem.** This is the practical mechanism by which Issue 1 arises. The Notice Letter was delivered to the address in § 21.1 (VP, Contracts) with copies to the account manager, credit manager, and Gasask's CFO and operations team. It does not request consent, does not reference § 18.4, and affirmatively states no action is required.

**Why it matters.** Beyond the termination risk (Issue 1), there is a procedural risk: if Douveth argues it never received a proper "request for consent" (as distinct from a "notice"), it could claim the § 18.4 condition was never triggered and that the Transaction is an unconsented assignment that is "null and void" under § 18.2. This would create uncertainty about whether the Agreement is still in effect post-closing.

**Recommended fix.** Send a supplemental letter expressly requesting consent under § 18.4, referencing the November 16 letter, and stating that Gasask considers the Transaction a Change of Control requiring Supplier's consent. Request written consent by a date before the expected closing.

---

## Issue 18 – SOW § 9.6 Maintenance Fee Adjustment vs. Order Form § 5.3 Product Price Adjustment: Different Indices

**Where:** SOW § 9.6 (CPI-U, Houston area); Order Form No. 1 § 5.3(a) (PPI for Industrial Inorganic Chemicals; PPI for Plastics Materials and Resins).

**Problem.** Product prices adjust based on Producer Price Indices (which track wholesale input costs), while maintenance fees adjust based on the Consumer Price Index (which tracks retail inflation). These indices move differently. In a period of high input-cost inflation but moderate consumer inflation, product prices could rise 5% while maintenance fees rise only 2–3%. Conversely, in a deflationary period, product prices could fall while maintenance fees remain flat (CPI rarely goes negative for long).

**Why it matters.** This is not an error per se—the parties negotiated different indices for different cost bases. But Gasask should be aware that the two adjustment mechanisms can diverge, and the annual review of the Service Level Schedule (SLS § 7.6) and the price adjustment notice (Order Form § 5.3(c)) will come at the same time (February 1), creating a concentrated negotiation point.

**Recommended fix.** No amendment required, but ensure that the Director of Procurement reviews both the product price adjustment notice and the maintenance fee adjustment notice together each January, and that the annual SLS review (SLS § 7.6) addresses whether the service level targets remain appropriate given any fee changes.

---

## Issue 19 – Certificate of Insurance: Prior Certificate Gap

**Where:** Certificate of Insurance, Schedule E (Prior Certificates).

**Problem.** Schedule E lists three certificates:
- HGR-DCC-2025-0112: January 24, 2025, covering July 1, 2024 – July 1, 2025 (initial).
- HGR-DCC-2025-0386: June 27, 2025, covering July 1, 2025 – July 1, 2026 (renewal).
- HGR-DCC-2026-0417: June 26, 2026, covering July 1, 2026 – July 1, 2027 (renewal, current).

The Supply Agreement became effective February 1, 2025. The first certificate (HGR-DCC-2025-0112) was issued January 24, 2025, and covers the period from July 1, 2024. This means that from February 1, 2025 through June 30, 2025, the insurance in force was the July 2024 – July 2025 policy. The certificate was issued before the Agreement's effective date, which is consistent with § 12.2 ("before the first delivery").

However, the first delivery under Order Form No. 1 was "on and after February 3, 2025" (Order Form § 2.3). The certificate was issued January 24, 2025—nine days before the first delivery. This appears compliant.

No gap is identified. This issue is noted for completeness.

**Recommended fix.** None. File the certificate with the contract records.

---

## Issue 20 – Email Thread: Telemetry Reorder Point Change Not Yet Confirmed by Supplier

**Where:** Email Thread, Message 12 (Dec 1, 2026) – telemetry instruction; Message 17 (Dec 14, 2026) – Tamsin's response.

**Problem.** In Message 12, Ruben Castellanos instructed Tamsin Haldorsen to change the telemetry reorder point for ferric at Clear Fork from 6,500 to 5,000 gallons and the order quantity from 10 to 22 wet tons, effective December 16, 2026. In Message 17 (December 14), Tamsin confirms the change is scheduled and notes that the FT-1 level transmitter is due for its annual inspection in December. She asks Ruben to "confirm by reply when the change has been made" (actually, she asks *him* to confirm the instruction, and *she* will confirm when done).

As of the last message in the thread (December 14), Tamsin has not yet confirmed that the configuration change was made. The new delivery window takes effect December 16. If the telemetry change is not live by then, the first Tuesday/Thursday delivery under the new schedule could be triggered by the old reorder point (6,500 gallons) and old order quantity (10 wet tons), resulting in a partial load on the new full-load schedule.

**Why it matters.** A mismatch between the delivery schedule (full loads, Tue/Thu) and the telemetry settings (partial loads, triggered at 6,500 gallons) could result in: (a) a partial load arriving on a Tuesday when the tank is at 6,500 gallons (too high to accept a full 22-ton load per Carla's note in Message 2); or (b) the driver unloading only what fits and noting a shortfall, which could affect SL-2 measurement (though § 4.1(b) of the SLS provides that a shortfall due to insufficient usable storage does not prevent the delivery from being "in full").

**Recommended fix.** Confirm with Tamsin Haldorsen (by email to tamsin.haldorsen@douvethchem.com) that the telemetry configuration change was made before December 16, 2026. If it was not, request immediate implementation and confirm the first delivery under the new settings. Document the confirmation in the file.

---

## Summary Table

| # | Issue | Document(s) | Severity | Action Deadline |
|---|---|---|---|---|
| 1 | Change of Control consent not sought | Supply Agt § 18.4; Notice Letter § 3.1 | **Critical** | Before Jan 15, 2027 closing |
| 2 | SOW governing law/venue conflict | SOW § 11; Supply Agt § 20 | High | Next amendment cycle |
| 3 | Order Form cap may override § 14.3 exceptions | Order Form § 6.1; Supply Agt § 14.3 | High | Next amendment cycle |
| 4 | Customer indemnity overbroad (§ 13.2) | Supply Agt § 13.2 | High | Next amendment cycle |
| 5 | Supplier unilateral assignment right | Supply Agt § 18.3 | Medium | Next amendment cycle |
| 6 | CGL missing contractual liability endorsement | Cert. of Insurance § 5.3 | High | Before next policy renewal (Jul 1, 2027) |
| 7 | No excess layer above $10M PLL | Cert. of Insurance Sch. B; Supply Agt § 12.1(e) | Medium | Before next policy renewal |
| 8 | Renewal term discrepancy (5-yr vs. 1-yr) | Term Sheet § 5.2; Supply Agt § 3.2 | Medium | Calendar notice deadline (~Oct 2029) |
| 9 | Parent Guaranty post-transaction | Notice Letter § 7.1; Guaranty § 6.2, § 8.3 | High | Before Jan 15, 2027 closing |
| 10 | Cap erodes with each claim | Order Form § 6.2 | Medium | Next amendment cycle |
| 11 | SOW terminates with Order Form | SOW § 2.1 | Medium | Next amendment cycle |
| 12 | No emergency exception at wastewater site | SOW § 9.3 | Low | Next amendment cycle |
| 13 | PLL $50K SIR | Cert. of Insurance § 5.5 | Low | Before next policy renewal |
| 14 | 90-day termination window | SLS § 6.2 | Medium | Ongoing process |
| 15 | "Fees paid or payable" ambiguity | Supply Agt § 14.1 | Low | Next amendment cycle |
| 16 | Subprocessor data access | DPA Annex 3; SOW Att. A.3 | Medium | Confirm DPAs executed |
| 17 | Notice letter doesn't request § 18.4 consent | Notice Letter § 3.1 | **Critical** | Immediately (supplemental letter) |
| 18 | Different adjustment indices (PPI vs. CPI) | Order Form § 5.3; SOW § 9.6 | Low | Awareness only |
| 19 | Insurance certificate continuity | Cert. of Insurance Sch. E | None | No action |
| 20 | Telemetry change not confirmed live | Email Thread Msgs. 12, 17 | Medium | Confirm before Dec 16, 2026 |

---

## Recommended Immediate Actions (Next 30 Days)

1. **Send supplemental letter to Douveth** requesting written consent under Supply Agreement § 18.4 to the Pellworth Transaction, and proposing replacement credit support for the Parent Guaranty (Issues 1, 9, 17).
2. **Confirm telemetry configuration change** at Clear Fork is live before December 16 (Issue 20).
3. **Request updated CGL certificate** with CG 24 26 04 13 or equivalent attached (Issue 6).
4. **Calendar** the 90-day termination window for any Critical Service Level Failure identified in the next Performance Report (Issue 14).
5. **Prepare a redline** of the SOW (§ 11), Order Form (§ 6.1), and Supply Agreement (§ 13.2, § 18.3) for the next amendment opportunity (Issues 2, 3, 4, 5).