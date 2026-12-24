# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Draigair Thermal Services, LLC – Glorond Controls Software License: Issue Identification

---

## 1. Late Rejection of Price Adjustment – Deemed Acceptance Risk

**Where:** Amendment No. 1, § 2.3; Draigair Letter (June 20, 2026), §§ 1.1, 2.4

**Issue:** The Price Adjustment Notice was received by Draigair on May 4, 2026. Section 2.3 of Amendment No. 1 requires a Rejection Notice within **thirty (30) days** after receipt, i.e., by **June 3, 2026**. Draigair's rejection letter is dated **June 20, 2026** — 17 days late. Section 2.3 provides that if no timely Rejection Notice is delivered, "the Price Adjustment is deemed accepted by Licensee and becomes effective on the Adjustment Effective Date."

**Why it matters:** The 18% increase ($1,240,000 → $1,463,200) may already be contractually binding, effective March 1, 2027 (the next Contract Year start date ≥ 90 days after the May 4, 2026 delivery, per § 2.2(c)). Draigair's substantive objections (no cost basis, no scope change, market pricing) do not cure the procedural default. The Price Adjustment Notice need only satisfy § 2.2's four content requirements (identify itself, state the percentage, specify the effective date, be signed by an officer); the absence of justification that Draigair's letter highlights is not a defect under the Amendment's terms.

**Recommendation:**
- Immediately confirm the exact date and method of delivery of the Price Adjustment Notice (email timestamp, courier receipt) to verify the May 4 receipt date and whether § 15.5's deemed-given rules were satisfied.
- Assess whether the notice failed to specify a valid Adjustment Effective Date as required by § 2.2(c) (must be the first day of a Contract Year and ≥ 90 days after delivery). If defective on its face, the 30-day clock may never have started.
- If no procedural defect exists, prepare a fallback position: negotiate the increase downward at the § 2.5 meeting (which Draigair's letter already triggers), and calendar the Initial Term non-renewal notice window (see Issue 3) as leverage.
- Do **not** pay the increased fee on the March 1, 2027 invoice without first exhausting the § 2.5 good-faith meeting and § 15.2 escalation.

---

## 2. Conflicting Severity 1 Defect Definitions – Quality Agreement Prevails

**Where:** Agreement § 1.1 ("Severity 1 Defect"); Quality Agreement § 3.1; Agreement § 15.4 (Order of Precedence)

**Issue:** The Agreement defines a Severity 1 Defect as loss of automated cooling control at **any single Licensed Site**. The Quality Agreement defines it as the Licensed Software being **simultaneously unavailable across all Licensed Sites**. Section 15.4 of the Agreement provides that, in the event of conflict, "the Quality Agreement prevails over this Agreement as to defect classification."

**Why it matters:** Under the prevailing (Quality Agreement) definition, a failure at one site — the most common and operationally critical scenario for Draigair — is at best a Severity 2 Defect. The consequences:

| | Severity 1 (Agreement def.) | Severity 2 (QA def. – what applies) |
|---|---|---|
| Initial response | 4 hours | 1 Business Day |
| Target workaround | 12 hours | 5 Business Days |
| Target resolution | 72 hours | 30 days |
| 24/7 dedicated engineering | Yes | No |
| Status updates every 2 hrs | Yes | No |
| Service credits (§ 7.4) | Yes | No |
| Termination right (§ 12.5) | 3 in 90 days at a site | Essentially untriggerable |

For a company whose customers rely on automated cooling for live IT load, a one-Business-Day response and five-Business-Day workaround target for a single-site control loss is operationally inadequate and leaves Draigair without service-credit recourse.

**Recommendation:**
- Raise this at the § 2.5 meeting or in a separate amendment negotiation. Propose conforming the Quality Agreement definition to the Agreement's (single-site) definition, or at minimum carving out "loss of automated cooling control at a single Licensed Site carrying live IT load" as Severity 1.
- In the interim, document all single-site control losses meticulously (timestamps, manual-control engagement, customer impact) to build a record supporting either a reclassification argument under QA § 3.5 or a material-breach claim under Agreement § 12.3 if the pattern persists.
- Consider whether the definition conflict could be characterized as rendering the Quality Agreement's provision unreasonable under Delaware law given the parties' stated purpose (Recital B of the QA acknowledges the software "directs the operation of liquid-cooling and air-cooling infrastructure supporting live data center operations").

---

## 3. Auto-Renewal Trap – 5-Year Lock-In

**Where:** Agreement § 12.2

**Issue:** The Initial Term (3 years from March 1, 2024) expires **February 28, 2027**. The Agreement auto-renews for successive **five (5) year** terms unless either Party delivers written notice of non-renewal during a 30-day window ending **180 days before** expiration. That window is approximately **August 2 – September 1, 2026**. A notice delivered outside that window "shall be ineffective."

**Why it matters:** If Draigair misses this narrow window, it is locked in for five years (through February 2032) on the terms then in effect — potentially including the deemed-accepted 18% price increase. Given the current pricing dispute and the service-level gaps identified above, Draigair needs the option to exit or renegotiate.

**Recommendation:**
- Calendar the non-renewal notice window immediately (August 2 – September 1, 2026) with multiple internal reminders.
- Decide strategically whether to send non-renewal notice. Sending it preserves Draigair's leverage in the price negotiation (Glorond knows Draigair can walk) but also signals intent to exit. Not sending it preserves the relationship but eliminates that leverage.
- If Draigair wants to keep the option open, it can send the non-renewal notice and then negotiate a new agreement or a renewal on different terms before the Initial Term ends. The notice only takes effect if no new agreement is reached.
- Ensure the notice complies with § 15.5 (email + same-day overnight courier to Glorond's General Counsel at the address in § 15.5).

---

## 4. Narrowed DPA Liability Carve-Out in Amendment No. 1

**Where:** Amendment No. 1, § 3.1 (replacing Agreement § 10.4(c)); DPA §§ 5, 6, 7

**Issue:** Original Agreement § 10.4(c) excluded "Licensor's breach of the Data Processing Addendum" from the liability cap — meaning **any** DPA breach (security failure, late breach notification, data-subject-request mishandling, improper sub-processing) was uncapped. Amendment No. 1 § 3.1 replaced this with "Licensor's breach of **Section 6** of the Data Processing Addendum" — i.e., only the **Sub-processors** section. All other DPA obligations (Security Measures in § 5, Breach Notification in § 5.5, Data Subject Requests in § 7, etc.) are now subject to the 12-month-fee cap (~$1,240,000 or ~$1,463,200 if the increase applies).

**Why it matters:** A security incident at Glorond's support infrastructure that exposes Personal Data of Draigair's employees, contractors, and site personnel (DPA Annex 1, ¶ 4) would now be capped at roughly one year's fees, even if the actual harm (regulatory fines, notification costs, customer claims) far exceeds that. The DPA itself contemplates significant downstream costs (DPA § 5.9: notification, call center, credit monitoring, forensics).

**Recommendation:**
- Flag this in the next amendment negotiation. Propose restoring the original carve-out ("Licensor's breach of the Data Processing Addendum") or at minimum adding DPA § 5 (Security and Personal Data Breaches) to the uncapped list.
- In the interim, ensure Draigair's own cyber insurance program adequately covers the gap between the contractual cap and potential data-breach exposure.
- Monitor Glorond's compliance with DPA § 5.2 (ISO 27001, IEC 62443, SOC 2 Type II) and exercise the annual audit right under DPA § 9.2 to verify security posture.

---

## 5. One-Way Site Indemnity Without Software-Defect Carve-Out

**Where:** SOW § 6.1

**Issue:** Draigair indemnifies Glorond against all "Site Claims" — third-party claims (including from Site Operators) for damage to IT Equipment, data loss, or downtime at a Licensed Site "arising out of or relating to the operation, performance or failure of the Cooling Infrastructure at that Licensed Site, **including the operation of the Cooling Infrastructure in response to Control Outputs**." There is no exception for claims caused by a Defect in the Licensed Software or by Glorond's negligence.

**Why it matters:** If a software bug causes the cooling system to shut down or overcool, damaging IT equipment, and the Site Operator sues both Draigair and Glorond, Draigair must defend and indemnify Glorond. Draigair's only recourse against Glorond would be the Performance Warranty (§ 8.2) and the liability cap (§ 10.3) — and the Site Operator's claim against Draigair is not capped. This creates an asymmetric risk: Draigair bears uncapped downstream exposure while its upstream recovery from Glorond is capped at 12 months' fees.

**Recommendation:**
- Negotiate a carve-out: Draigair's Site indemnity should not apply to the extent a Site Claim arises from a Defect in the Licensed Software, Glorond's breach of the Performance Warranty, or Glorond's gross negligence or willful misconduct.
- Alternatively, require Glorond to maintain the Tech E&O policy with Draigair as a full additional insured (not just vicarious liability — see Issue 7) so that the insurance responds to Site Claims before Draigair's indemnity obligation is triggered.
- Review Draigair's own CGL and technology E&O policies to confirm they respond to Site Claims and that the limits are adequate relative to the IT equipment values at the four Licensed Sites.

---

## 6. Exclusive Use Restriction – Overly Broad

**Where:** Agreement § 2.6; Agreement § 1.1 ("Licensee Facilities")

**Issue:** Section 2.6 prohibits Draigair from using "any cooling-control, thermal-orchestration or comparable software or platform supplied by any person other than Licensor at **any Licensee Facility**." "Licensee Facilities" is defined as "any data center facility owned, operated, managed or serviced by Licensee or any Affiliate, **anywhere in the world**."

**Why it matters:** Draigair services third-party data centers (Recital B). If a customer's existing facility uses a different vendor's controls platform and Draigair is engaged for mechanical work only (not controls), § 2.6 arguably still prohibits Draigair from touching or supporting that other platform at that facility. The restriction is not limited to Licensed Sites or to facilities where Draigair installs the Licensed Software. It could constrain Draigair's ability to serve existing customers or win new work that involves multi-vendor environments.

**Recommendation:**
- Seek to narrow § 2.6 to Licensed Sites only, or to facilities where Draigair has installed the Licensed Software. At minimum, add an exception for facilities where Draigair is not providing cooling-control services (e.g., purely mechanical or electrical work).
- Document current and pipeline projects that might be affected so the business impact can be quantified in negotiations.

---

## 7. Tech E&O Additional Insured Status – Vicarious Liability Only

**Where:** Certificate of Insurance, § 8.9; Annex A, Endorsement 15 (HSI-TPL 214)

**Issue:** Under the Technology E&O policy, Draigair is an additional insured "but only for its **vicarious liability** for a wrongful act of the Named Insured." This is the narrowest form of additional-insured status. It does not provide Draigair with direct coverage for its own losses caused by Glorond's technology services.

**Why it matters:** If a software defect causes damage at a Licensed Site and Draigair suffers direct losses (e.g., costs of manual intervention, customer claims, business interruption), Draigair cannot look to Glorond's Tech E&O policy for recovery. It must rely on (a) the contractual remedies (capped at 12 months' fees), and (b) its own insurance. The vicarious-liability-only endorsement helps only if a third party sues Draigair and alleges Draigair is liable for Glorond's acts — a narrower scenario.

**Recommendation:**
- In the next insurance certificate renewal or amendment negotiation, request that the Tech E&O additional-insured endorsement be expanded to cover Draigair's direct liability (not just vicarious), consistent with the CGL additional-insured endorsements (CG 20 10 / CG 20 37) which provide broader coverage.
- Ensure Draigair's own technology E&O or professional liability policy has adequate limits for the risk of software-related damage at the Licensed Sites.

---

## 8. Surplus Lines Placement of Tech E&O Policy

**Where:** Certificate of Insurance, § 2 (Insurer B note); § 13.4

**Issue:** The Technology E&O policy is written by Harrowgate Specialty Insurance Company on a **surplus lines** basis. Section 13.4 confirms: "Surplus lines insurers are not covered by the Delaware Insurance Guaranty Association."

**Why it matters:** If Harrowgate becomes insolvent, Draigair (as certificate holder and additional insured) has no access to a state guaranty fund. The $10M Tech E&O limit is a critical layer of protection given the operational risk of cooling-control software in live data centers. The A XIV rating is adequate but not as strong as the A+ XV rating on the CGL policy.

**Recommendation:**
- This is a risk-acceptance item rather than a contract defect. Note it in Draigair's risk register.
- At the next renewal, consider whether Glorond can be required (by amendment to § 14.1) to maintain the Tech E&O policy with an admitted insurer or one rated A+ or better, given the criticality of this coverage to Draigair's operations.
- Monitor Harrowgate's financial strength rating annually.

---

## 9. Separately Priced Modules Excluded from Upgrade Entitlement

**Where:** Agreement § 1.1 ("Upgrades"); Glorond Press Release (Oct. 14, 2025), § 7.5

**Issue:** The Agreement defines "Upgrades" as major version releases "excluding any product or module that Licensor markets and prices separately." The press release for ThermaGrid Orchestrator 6 announces two "separately priced add-on modules": (a) an advanced fleet-analytics dashboard, and (b) a water-usage reporting package. These are therefore excluded from Draigair's Upgrade entitlement under § 7.1(c) of the Agreement.

**Why it matters:** Draigair's customers in the sustainability and multi-site management space may expect these capabilities. If Draigair's customer contracts reference "the full ThermaGrid Orchestrator platform," the separately priced modules create a gap between what Draigair's customers expect and what Draigair's license actually delivers. Draigair would need to negotiate and pay for these modules separately.

**Recommendation:**
- Confirm with Draigair's commercial team whether any customer contracts or RFPs reference fleet-analytics or water-usage reporting capabilities.
- If needed, request that Glorond include these modules in the Upgrade at the next renewal or as part of the § 2.5 price-adjustment discussion (i.e., "if you want an 18% increase, include these modules at no additional charge").
- Verify that the core ThermaGrid Orchestrator 6 platform (predictive control, hybrid-cooling sequences, expanded integration adapters) is delivered as an Upgrade without additional charge, as § 7.1(c) requires.

---

## 10. Commissioning Support Period Has Expired

**Where:** Side Letter, § 1.1 ("Commissioning Support Period"); § 10.2

**Issue:** The Commissioning Support Period for each Licensed Site ends on the earlier of delivery of the Commissioning Report or **18 months after the Effective Date** (i.e., **August 31, 2025**). The Columbus, OH site had a Target Go-Live of January 31, 2025 (SOW § 2.1), meaning its commissioning window was the tightest. If integrated systems testing at any site had not completed by August 31, 2025, an extension under § 10.2 would have been required.

**Why it matters:** If the period lapsed without an extension, Glorond's obligation to provide Commissioning Support Services (including witness testing, integrated systems testing support, and the Commissioning Report) has ended. Any open commissioning items at a site would no longer be covered by the Side Letter's included allowance or Glorond's service obligations.

**Recommendation:**
- Confirm with Draigair's operations team whether Commissioning Reports were delivered for all four Licensed Sites before August 31, 2025, and whether any extensions were executed under § 10.2.
- If any site's commissioning is incomplete, raise this immediately — Glorond may have an obligation to extend if the delay was attributable to construction/equipment delivery or Force Majeure (§ 10.2).
- Verify that the Commissioning Reports (which are Site Deliverables under Side Letter § 7.3 and Agreement § 13.3) were delivered and that ownership vested in Draigair.

---

## 11. Confidentiality Cap Carve-Out Excludes Licensee Data

**Where:** Agreement § 10.4(d)

**Issue:** Section 10.4(d) excludes from the liability cap "a Party's breach of Section 9 (Confidentiality), **other than with respect to Licensee Data**." This means if Glorond misuses or discloses Draigair's Licensee Data (which includes facility layouts, capacities, configurations, and customer information per § 9.1), the liability cap **does** apply. The original intent was presumably that Licensee Data breaches would be caught by the DPA carve-out in § 10.4(c) — but as noted in Issue 4, Amendment No. 1 narrowed that carve-out to DPA § 6 only.

**Why it matters:** Draigair's Licensee Data includes competitively sensitive information about its customers' facilities. A breach of confidentiality with respect to that data (e.g., Glorond sharing facility configurations with a competitor of Draigair's customer) would be capped at 12 months' fees, which may be far below the actual harm.

**Recommendation:**
- Address in the same amendment negotiation as Issue 4. Propose either: (a) removing the "other than with respect to Licensee Data" qualifier from § 10.4(d), or (b) adding "Licensor's breach of Section 6 of the Agreement" (Licensee Data and Data Protection) to the § 10.4 list of uncapped items.

---

## Summary of Priority Actions

| Priority | Issue | Action | Deadline / Trigger |
|---|---|---|---|
| **Critical** | #1 – Late rejection | Verify delivery date; assess procedural defects; prepare fallback | Immediate |
| **Critical** | #3 – Auto-renewal | Calendar non-renewal window; decide strategy | **Aug 2 – Sep 1, 2026** |
| **High** | #2 – Severity 1 definition | Negotiate conforming amendment; document single-site failures | Next amendment cycle |
| **High** | #4 – DPA cap narrowing | Restore or expand carve-out | Next amendment cycle |
| **High** | #5 – Site indemnity | Add software-defect carve-out | Next amendment cycle |
| **Medium** | #6 – Exclusive use | Narrow to Licensed Sites | Next amendment cycle |
| **Medium** | #7 – AI status | Expand to direct liability | Next insurance renewal |
| **Medium** | #10 – Commissioning period | Confirm all reports delivered | Immediate |
| **Low** | #8 – Surplus lines | Risk register; monitor rating | Annual |
| **Low** | #9 – Separate modules | Confirm customer needs; negotiate inclusion | Next renewal |
| **Low** | #11 – Confidentiality cap | Address with #4 | Next amendment cycle |