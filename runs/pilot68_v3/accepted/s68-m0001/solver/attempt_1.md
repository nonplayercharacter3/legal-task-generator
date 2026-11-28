# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Kaigen Outdoor Co. / Dreisur Fulfillment Services LLC – Contract Issue Identification

---

## Issue 1: Change of Control Consent Not Obtained (Critical – Time-Sensitive)

**Where:** MSA §1.1 (definition of "Change of Control"), §16.1, §16.3; Notice Letter §1, §2, §11.1.

**Problem.** The Sorrelpeak acquisition of Holdings (Kaigen's parent) is a Change of Control of Kaigen under clause (a) of the definition in MSA §1.1: it is the "direct or indirect acquisition by any person or group of persons acting in concert… of beneficial ownership of more than fifty percent (50%) of the voting securities of… any entity that Controls such party." Holdings Controls Kaigen; Sorrelpeak is acquiring 100% of Holdings.

MSA §16.3 provides that a Change of Control "shall be deemed an assignment of this Agreement by such party and shall require the prior written consent of the other party under Section 16.1." Without consent, the agreement is "null and void" as to the assignment, and Dreisur may terminate.

The Notice Letter (Sept. 14, 2026) informs Dreisur of the transaction but expressly disclaims any amendment or waiver (§11.1) and states "No action is required by Dreisur" (§2). It does not request consent. Closing is expected December 15, 2026.

**Why it matters.** If the transaction closes without Dreisur's prior written consent, Dreisur has a contractual right to terminate the Agreement—potentially during or immediately before Peak Season (which under the MSA definition begins October 15). Even if Dreisur does not terminate, the void-assignment language creates leverage for Dreisur in any future dispute.

**Recommended fix.** Before closing, send Dreisur a formal request for written consent under §16.3, referencing the Notice Letter. If Dreisur consents in writing, file it with the contract. If Dreisur refuses or does not respond, escalate: the consent right is the only mechanism, and Kaigen cannot unilaterally cure. Consider whether the HSR waiting period timeline allows for a short delay if consent is withheld. Note that the office lease (§9.3(c)) expressly carves out stock transfers of a controlling entity as a "Permitted Transfer" not requiring landlord consent—so the lease is not at risk, only the MSA.

---

## Issue 2: Peak Season Definition Conflict

**Where:** MSA §1.1 ("Peak Season" = October 15 – January 15); SLA Schedule §1.1 ("Peak Season" = November 20 – December 31); SOW §6.1 (incorporates MSA definition by reference).

**Problem.** The two documents use the same defined term with different meanings. Under MSA §2.3 (order of precedence), the SLA Schedule ranks above the body of the Agreement. So for SLA purposes (service credits, Chronic Service Failure triggers, Peak Season multipliers), the shorter Nov 20 – Dec 31 window governs. But the SOW §6.1 states that Peak Surge Services apply during "each Peak Season, as defined in Section 1.1 of the Agreement"—the longer Oct 15 – Jan 15 window. The SOW is last in the precedence order, so the MSA definition wins for the SOW.

**Practical effect:** Kaigen pays Peak Season rates (SOW Appendix 1) from October 15 through January 15, but receives the 3× service credit multiplier (SLA §3.3) and the Chronic Service Failure termination right (SLA §5.1) only from November 20 through December 31. The roughly 50 days of peak-rate pricing outside the SLA "Peak Season" window carry no enhanced SLA protection.

**Why it matters.** Kaigen's outerwear launch and early-holiday volume begin in mid-October. If service levels degrade in October or mid-January, Kaigen gets standard (not tripled) credits and no Chronic Service Failure termination trigger.

**Recommended fix.** Amend the SLA Schedule definition of "Peak Season" to conform to the MSA (Oct 15 – Jan 15), or add a sentence to SLA §1.1 stating that the SLA Schedule uses the MSA definition. Alternatively, if the parties intended the shorter window for SLA purposes, amend the SOW to use a separate defined term (e.g., "Peak Surge Period") for the rate-card trigger so the definitions don't collide.

---

## Issue 3: Liability Cap Gap for Data Security Breaches After Amendment No. 1

**Where:** MSA §11.3(b) (excludes "breach of Section 9.2 (Data Security)" from the cap); Amendment No. 1 §2.1 (deletes §9.2 in its entirety); DPA §10 (submits DPA liability to MSA §11).

**Problem.** MSA §11.3(b) carves data security breaches out of the 12-month-fees liability cap by cross-referencing "Section 9.2." Amendment No. 1 §2.1 deletes §9.2 and provides that security obligations are "governed exclusively by the DPA." The DPA (§10) then routes all DPA liability back to MSA §11. But §11.3(b) still says "breach of Section 9.2"—a section that no longer exists.

The result is ambiguous: does the uncapped-liability protection for data security breaches survive the deletion? A court could read §11.3(b) as inoperative (the referenced section is gone) or as referring to the DPA's security provisions by intent. The safer reading for Dreisur is that the exclusion is inoperative, meaning a data breach is now capped at 12 months of fees.

**Why it matters.** A significant data breach (e.g., exposure of millions of customer records) could generate costs—forensics, notification, credit monitoring, regulatory fines, class-action defense—well in excess of 12 months of fulfillment fees. If the cap applies, Kaigen's recovery is severely limited. The cyber insurance ($5M per claim, Certificate §4.6) helps, but has a $100,000 retention and is claims-made.

**Recommended fix.** Amend MSA §11.3(b) to read "breach of Section 5 of the DPA (Security) or Section 8 of the DPA (Personal Data Breach)" or, more broadly, "breach of the DPA." This should be done by a short Amendment No. 2 or a side letter. Given the Amendment is already in effect, this is a cleanup that both parties should agree is the original intent.

---

## Issue 4: Security Obligation Gap for Non-Personal Customer Data

**Where:** Amendment No. 1 §2.1 (security of "Customer Data" governed "exclusively by the DPA"); DPA §2.1 (scope: "all Processing of Customer Personal Data"); DPA §5 (security measures protect "Customer Personal Data"); MSA §1.1 ("Customer Data" includes order data, inventory records, customer lists, shipping information, returns data—broader than "Personal Data").

**Problem.** The Amendment routes all security obligations for "Customer Data" to the DPA. But the DPA's security provisions (Sections 5, Annex 2) are drafted to protect "Customer Personal Data," not "Customer Data" generally. Non-personal Customer Data—inventory records, order analytics, product master data, business performance metrics—falls outside the DPA's defined scope. After the Amendment, there is no express security obligation in the MSA covering that data (the old §9.2(a) referenced "Customer Data" broadly and is now deleted).

**Why it matters.** A breach exposing Kaigen's inventory levels, pricing data, or supplier information to a competitor would not clearly trigger the DPA's notification, remediation, or cost-reimbursement obligations. Kaigen would need to rely on general contract principles or the confidentiality clause (§9.1), which impose a duty of care but no specific technical security standards.

**Recommended fix.** Add a sentence to Amendment §2.1 (or a new Amendment) clarifying that the DPA's security standards in Section 5 and Annex 2 apply to all Customer Data, not only Customer Personal Data. Alternatively, re-insert a narrow MSA provision requiring Supplier to protect non-personal Customer Data with the same technical safeguards.

---

## Issue 5: Split Governing Law and Forum (DPA vs. MSA)

**Where:** MSA §17.1 (New York law; New York County courts); DPA §12 (Delaware law; Court of Chancery, then Superior Court); Guaranty §12.1 (New York law; New York County courts).

**Problem.** MSA §2.3 provides that the DPA prevails over the MSA "in any conflict or inconsistency concerning the Processing of Personal Data, including Section 17.1." So data-protection disputes go to Delaware; everything else goes to New York. The Guaranty follows New York.

**Why it matters.** In a complex dispute involving both a data breach and a service-level failure (a realistic scenario), Kaigen could face parallel or sequential proceedings in two different jurisdictions under two different bodies of law. The Court of Chancery is an equity court with limited jurisdiction over legal claims; if it declines jurisdiction, the case goes to the Delaware Superior Court. This adds cost, complexity, and strategic uncertainty.

**Recommended fix.** Negotiate a conforming amendment to DPA §12 to align with MSA §17.1 (New York). If Dreisur resists (Delaware may be its preference for corporate-governance-related disputes), at minimum add a provision permitting the parties to consolidate related claims in a single forum by stipulation.

---

## Issue 6: Cyber Insurance – No Additional Insured Status; $100K Retention

**Where:** MSA §14.1(e) (requires $5M cyber/tech E&O); MSA §14.2 (additional insured required only for §14.1(a), (c), and (f)–i.e., CGL, Auto, Umbrella); Certificate §4.1 (cyber: "N" for additional insured); Certificate §4.6 ($100,000 retention per claim/event).

**Problem.** Kaigen is not an additional insured under the cyber policy. The MSA does not require it to be. In a data breach, Kaigen's recovery path is: (1) contractual indemnity/cost-reimbursement from Supplier (DPA §8.5; MSA §10.1), subject to the liability cap (see Issue 3); and (2) its own cyber insurance, if any. The $5M cyber policy is for Supplier's benefit. The $100K retention means the first $100K of any breach claim is Supplier's out-of-pocket before the insurer responds.

**Why it matters.** If the liability cap applies to data breaches (Issue 3), and the cap is, say, $3M in trailing fees, Kaigen's contractual recovery is limited to $3M. The cyber policy's $5M limit is available to Supplier (and its insurer), not directly to Kaigen. Kaigen cannot tap the policy unless it is named as additional insured or loss payee.

**Recommended fix.** Request that Dreisur endorse the cyber policy to name Kaigen as additional insured (at least for third-party claims—i.e., claims by Kaigen's end customers or regulators brought against Kaigen that are actually caused by Supplier's breach). If Dreisur refuses, ensure Kaigen carries its own cyber/privacy policy with adequate limits to cover the gap.

---

## Issue 7: At-Risk Amount Excludes Pass-Through Charges

**Where:** SLA Schedule §1.1 ("Monthly Fees" excludes "pass-through carrier charges and packaging materials billed at cost"); SLA §3.1 (Service Level Credit = Weighting Factor × At-Risk Amount × fraction); SLA §1.1 (At-Risk Amount = 12% of Monthly Fees).

**Problem.** For a fulfillment provider, carrier charges (outbound shipping, return freight) are often the largest component of the invoice. By excluding them from "Monthly Fees," the At-Risk Amount—and therefore the maximum monthly service credit (capped at the At-Risk Amount per SLA §3.5, or 3× during Peak Season)—is calculated on a base that may be substantially lower than total spend.

**Why it matters.** If total monthly spend is $1M but $600K is pass-through carrier charges, Monthly Fees are $400K, At-Risk Amount is $48K, and the maximum Peak Season credit is $144K. If pass-throughs were included, the maximum would be $360K. The exclusion materially limits Kaigen's SLA credit recovery.

**Recommended fix.** At the next annual SLA review (MSA §6.5; SLA §6.7, due by June 30 each year), negotiate to include pass-through carrier charges in the "Monthly Fees" definition for At-Risk Amount purposes, or increase the 12% At-Risk Amount percentage. Alternatively, add a floor: "In no event shall the At-Risk Amount be less than $[X] per month."

---

## Issue 8: Umbrella Policy Does Not Excess Warehouse Legal Liability or Cyber

**Where:** MSA §14.1(f) (umbrella "following form over the coverages in Sections 14.1(a) through (c)"); Certificate §4.7 (scheduled underlying: CGL, Auto, Employer's Liability only).

**Problem.** The $5M umbrella sits above CGL, Auto, and Workers' Comp/EL. It does not provide excess coverage for the $5M Warehouse Legal Liability policy or the $5M Cyber policy. If a single event causes both a major inventory loss (e.g., fire destroying $8M of goods) and a data breach, the WLL and cyber limits are separate and neither has excess coverage above $5M.

**Why it matters.** Kaigen's inventory at two facilities during Peak Season could easily exceed $5M in landed cost. A catastrophic loss event (fire, flood) at a single facility would hit the $5M WLL per-location limit with no umbrella excess. The $25,000 deductible (Certificate §4.5) is minor, but the hard $5M ceiling is not.

**Recommended fix.** Request that Dreisur add the WLL policy as a scheduled underlying under the umbrella, or purchase a separate excess WLL policy. At minimum, confirm that Kaigen's own property/inventory insurance (if any) covers the gap, or that the contractual indemnity (MSA §5.3, uncapped for inventory loss per §11.3) provides adequate backstop.

---

## Issue 9: Auto-Renewal and Non-Renewal Notice Window

**Where:** MSA §12.2 (auto-renews for successive 3-year terms; non-renewal notice due 90–120 days before expiration).

**Problem.** Initial Term expires March 1, 2028. The non-renewal notice window is September 1 – October 1, 2027. If Kaigen misses this window, it is locked in for another three years (through March 1, 2031) on the terms in effect at that time.

**Why it matters.** Given the pending Sorrelpeak transaction and potential strategic changes post-close, Kaigen may want the option to renegotiate or transition. Missing the window eliminates that leverage.

**Recommended fix.** Calendar the notice window now (target: send non-renewal notice by September 1, 2027 if Kaigen intends to have the option). This is a date-certain administrative item.

---

## Issue 10: DPA Sub-processor – Parent Company as Sub-processor

**Where:** DPA Annex 3 (Dreisur Logistics Group, Inc. listed as sub-processor for "Shared IT services, WMS hosting administration and security operations"); Guaranty (same entity is the Guarantor).

**Problem.** The Guarantor processes Customer Personal Data as a sub-processor. This creates a structural tension: the entity whose financial strength Kaigen is relying on for the guaranty is also a data processor whose breach could trigger DPA obligations. If the parent suffers a security incident affecting the WMS hosting environment, both the DPA breach provisions and the guaranty could be implicated simultaneously.

**Why it matters.** In a worst-case scenario (parent bankruptcy + data breach), Kaigen would be asserting the guaranty against an entity that is itself the source of the breach, while the sub-processor obligations (DPA §6.3) require the parent to have agreed to data protection terms "no less protective" than the DPA. There is no evidence in the folder of a separate sub-processor agreement with the parent.

**Recommended fix.** Request a copy of the written sub-processor agreement between Dreisur Fulfillment Services LLC and Dreisur Logistics Group, Inc. (required by DPA §6.3). Confirm it contains data protection terms no less protective than the DPA. If it does not exist, this is a DPA compliance gap that should be cured.

---

## Issue 11: Invoice Submission Deadline Extends Payment Timeline

**Where:** Amendment No. 1 §5.1 (Supplier must submit all invoices for a calendar year by March 31 of the following year); MSA §7.3 (payment due 45 days after receipt).

**Problem.** Services performed in January could be invoiced as late as March 31, with payment due ~May 15. This is a ~4-month lag between service performance and payment. While not a legal defect, it extends Kaigen's accounts payable exposure and complicates financial reporting.

**Why it matters.** In a year with high volume (e.g., a strong holiday season), a significant portion of Q1 fees could be invoiced in late March, creating a payment spike.

**Recommended fix.** Negotiate a shorter deadline (e.g., February 28 for the prior calendar year) or require monthly invoicing without a year-end catch-up provision. At minimum, ensure Kaigen's AP team is prepared for a Q1 invoice spike.

---

## Issue 12: MSA §17.3 Escalation Delays Litigation

**Where:** MSA §17.3 (account manager meeting within 10 BD → senior executive referral within 10 BD → 30 days after referral before proceedings may commence).

**Problem.** The minimum escalation timeline is approximately 50 calendar days before Kaigen can file suit (excluding injunctive relief, which is carved out). For a non-urgent but financially significant dispute (e.g., a billing disagreement or a pattern of SLA failures short of Chronic Service Failure), this adds two months of delay.

**Why it matters.** If the dispute involves Peak Season performance and Kaigen wants to preserve evidence or act quickly, the escalation period could allow the season to pass before judicial relief is available.

**Recommended fix.** This is a standard provision and the injunctive-relief carve-out provides an escape valve for urgent matters. No immediate fix needed, but be aware of the timeline when planning dispute strategy. If a dispute arises, document the escalation steps meticulously to preserve the right to proceed after the 30-day period.

---

## Summary Table

| # | Issue | Severity | Action Needed |
|---|---|---|---|
| 1 | Change of Control consent not obtained | **Critical** | Obtain written consent before Dec 15 closing |
| 2 | Peak Season definition conflict | High | Amend SLA or SOW definition |
| 3 | Liability cap gap for data breaches | High | Amend §11.3(b) cross-reference |
| 4 | Security gap for non-personal data | Moderate | Clarify DPA scope or re-insert MSA provision |
| 5 | Split governing law / forum | Moderate | Align DPA §12 with MSA §17.1 |
| 6 | Cyber: no additional insured; $100K retention | Moderate | Request endorsement; verify own coverage |
| 7 | At-Risk Amount excludes pass-throughs | Moderate | Address at annual SLA review (by June 30, 2027) |
| 8 | No umbrella excess over WLL / Cyber | Moderate | Request excess coverage or confirm backstop |
| 9 | Auto-renewal notice window | Administrative | Calendar: Sept 1 – Oct 1, 2027 |
| 10 | Parent as sub-processor; no agreement on file | Low–Moderate | Request sub-processor agreement per DPA §6.3 |
| 11 | Invoice deadline extends payment lag | Low | Negotiate at next renewal or amendment |
| 12 | Escalation delays litigation | Low | Awareness; document if dispute arises |