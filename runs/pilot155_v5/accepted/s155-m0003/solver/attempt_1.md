# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Broulav Student Transit, LLC – Review of Supply Agreement Package with Brouvais Fleet Systems, Inc.: Identified Issues

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **thirteen issues** that affect Broulav's position, ranging from a critical redefinition of "Security Incident" in the First Amendment that substantially weakens the data protection framework, to a structural auto-renewal trap, to gaps in the insurance program. The issues are prioritized below by their impact on the client.

---

## Issue 1 (CRITICAL): First Amendment Narrows "Security Incident" Definition, Gutting Data Protection Obligations

**Where:** First Amendment, Section 2.2 (replacing Supply Agreement Section 1.15)

**What it says:** The original Agreement defined "Security Incident" as "any unauthorized access to, acquisition of or disclosure of Student Data in the possession of Supplier or its Subprocessors." The First Amendment replaces this with: "any unauthorized **acquisition** of Student Data resulting from Supplier's **gross negligence or willful misconduct**."

**Why it matters for Broulav:**

This single change has cascading effects across the entire data protection architecture:

- **DPA Section 8.1 (Notification):** Supplier's 72-hour notification obligation now triggers only for unauthorized *acquisition* caused by *gross negligence or willful misconduct*. An unauthorized *access* (e.g., a misconfigured API endpoint exposing Student Data) or an unauthorized *disclosure* (e.g., data sent to a wrong recipient through ordinary negligence) no longer requires notification. Broulav, as the data controller under New York Education Law § 2-d, may still have independent notification obligations to parents, schools, and the NYS Education Department Chief Privacy Officer, but will lose the contractual right to require Supplier to notify, cooperate, and reimburse notification costs.

- **Supply Agreement Section 10.5 (Cost Reimbursement):** Supplier's obligation to "reimburse Customer for the reasonable costs of notifications to students, parents, schools, districts and governmental authorities" applies only "as a result of a Security Incident." With the narrowed definition, Broulav would bear notification costs for the most common type of breach—ordinary negligence.

- **Supply Agreement Section 12.3(c) (Liability Cap Carve-Out):** "Supplier's liability arising from a Security Incident" is carved out of the 12-month-fee cap in Section 12.2. With the narrowed definition, most data breaches (which are typically the product of ordinary negligence, not gross negligence) now fall *within* the cap. For a fleet of several hundred buses carrying Student Data, a cap of 12 months' platform fees ($14/vehicle/month) is minimal relative to the regulatory exposure under Education Law § 2-d, FERPA, and potential class-action liability.

- **Parent Guaranty Section 2.5:** Because the Guarantor's liability is "subject to the same limitations and exclusions as, the liability of Supplier," the narrowed definition also limits the Guarantor's exposure for data-related claims.

**Recommended fix:** Delete First Amendment Section 2.2 in its entirety and restore the original Section 1.15 definition. If Supplier's concern is avoiding notification for trivial events, a more proportionate fix would be to add a materiality threshold (e.g., "affecting more than [X] students" or "resulting in actual or reasonably likely acquisition of Student Data") while retaining "access, acquisition or disclosure" and removing the "gross negligence or willful misconduct" qualifier. At minimum, the "gross negligence or willful misconduct" standard should be deleted; ordinary negligence should suffice to trigger Security Incident obligations.

---

## Issue 2 (CRITICAL): Auto-Renewal Trap with Narrow Non-Renewal Window

**Where:** Supply Agreement, Section 3.2

**What it says:** The Agreement renews automatically for successive **five (5) year** terms unless either Party delivers written notice of non-renewal "during the thirty (30) day period ending one hundred eighty (180) days before the expiration of the Initial Term or the then-current Renewal Term. A notice of non-renewal delivered before or after that period shall be of no effect."

**Why it matters for Broulav:**

The non-renewal window for the Initial Term (expiring June 30, 2028) opens on **January 1, 2028** and closes on **January 30, 2028** (180 days before June 30, 2028 is approximately January 1, 2028; the 30-day period ending on that date is December 2, 2027 through January 1, 2028—let me recalculate: 180 days before June 30, 2028 is January 1, 2028. The 30-day period *ending* January 1, 2028 is December 2, 2027 through January 1, 2028). If Broulav misses this 30-day window by even one day, it is locked into a five-year renewal at the then-current fees, with no exit right short for cause under Section 16.1.

For a school bus operator whose District Contracts are typically awarded on multi-year cycles, a five-year lock-in creates significant operational and financial risk. If the relationship sours, if Supplier's service quality degrades below (but not to the point of) Chronic Service Failure, or if Broulav's fleet or route structure changes, the auto-renewal eliminates negotiating leverage.

**Recommended fix:** (a) Extend the non-renewal notice window to at least 90 days; (b) reduce the Renewal Term from five years to one or two years; (c) add a right to non-renewal on 12 months' notice at any time during a Renewal Term (a "break" right); or (d) at minimum, implement a calendar reminder system internally for the January 2028 window and any subsequent renewal windows.

---

## Issue 3 (HIGH): Parent Guaranty Is Subject to the Same Liability Cap as Supplier

**Where:** Parent Guaranty, Section 2.5

**What it says:** "Guarantor's liability under this Guaranty is not greater than, and is subject to the same limitations and exclusions as, the liability of Supplier for the relevant Guaranteed Obligation under the Supply Agreement."

**Why it matters for Broulav:**

The purpose of a parent guaranty is to provide Broulav with a creditworthy backstop if the operating subsidiary (Brouvais Fleet Systems, Inc.) cannot perform. But Section 2.5 makes the Guarantor's exposure no greater than Supplier's own capped exposure. Under Supply Agreement Section 12.2, Supplier's aggregate liability is capped at 12 months of fees. For Broulav's fleet (at $14/vehicle/month for the platform alone, plus hardware), this cap is modest. The Guarantor—Brouvais Group Holdings, Inc., a holding company—therefore provides little incremental financial protection for the most likely scenarios (service failures, quality issues, moderate data incidents).

The practical value of the Guaranty is limited to: (a) ensuring someone pays if Supplier enters bankruptcy (Section 3.2(e) and 4.1(d) address this), and (b) covering the uncapped items in Section 12.3 (indemnification, gross negligence/willful misconduct/fraud, Security Incidents [now narrowly defined per Issue 1], and death/bodily injury). For the capped items, the Guaranty adds no meaningful protection.

**Recommended fix:** Negotiate a separate, higher cap for the Guarantor (e.g., 24 months of fees, or a fixed dollar amount), or at minimum carve out the indemnification obligations in Section 13 and the data protection obligations in Section 10 from the cap as applied to the Guarantor. If Supplier resists, ensure the financial statement delivery covenant in Guaranty Section 7.1 is monitored so Broulav can assess Guarantor's creditworthiness annually.

---

## Issue 4 (HIGH): First Amendment Permits Unilateral Changes to Documentation, Which Feeds into the Defect Definition

**Where:** First Amendment, Section 2.3 (replacing Supply Agreement Section 1.8)

**What it says:** The new definition of "Documentation" adds: "as updated by Supplier from time to time in accordance with Section 7.5."

**Why it matters for Broulav:**

"Documentation" is incorporated into two critical definitions:
- **"Defect" (Section 1.7):** "any failure of a Product to conform to its Specifications or **Documentation**."
- **"Specifications" (Section 1.18):** references "the requirements of Applicable Law" and Exhibit A, but the Defect definition independently references Documentation.

Section 7.5 restricts Supplier from making updates that "materially reduce the functionality, security or performance of the **Hosted Platform**." But this restriction is specific to the Hosted Platform. It does not explicitly restrict changes to Documentation for hardware Products (e.g., installation guides, wiring diagrams, technical specifications). If Supplier updates the Documentation to, say, reduce a stated performance parameter for a stop-arm camera unit, that change would alter the standard against which a "Defect" is measured, potentially narrowing Broulav's warranty claims under Section 9.1.

**Recommended fix:** Amend the Documentation definition to add: "provided that no update to Documentation shall reduce any specification, performance parameter, safety requirement or regulatory compliance standard applicable to a hardware Product without Customer's prior written consent." Alternatively, add this restriction to Section 7.5 to cover Documentation generally, not just the Hosted Platform.

---

## Issue 5 (HIGH): Deemed Acceptance of Price Increases If Objection Deadline Is Missed

**Where:** Supply Agreement, Section 6.4

**What it says:** "Any increase stated in a Price Adjustment Notice to which Customer does not object within that period [30 days] shall be **deemed accepted** and shall take effect on the date stated in the Price Adjustment Notice."

**Why it matters for Broulav:**

This is an automatic-acceptance mechanism. If Broulav's contracts team misses the 30-day window (e.g., the notice is sent to an email address that is not monitored, or the responsible person is on leave), the price increase becomes contractually binding without any affirmative act of acceptance. The Pricing Side Letter (Paragraph 2.1) shows that Broulav did object to the February 2026 notice within the deadline (objected March 27; notice was February 9; the 30-day period ended approximately March 11—wait, let me check: the notice was delivered February 9, 2026. Thirty days after receipt is March 11, 2026. The Objection Letter was dated March 27, 2026. **This is 16 days late.**)

**Critical sub-issue:** The Objection Letter was dated March 27, 2026, but the 30-day objection period under Section 6.4 expired on March 11, 2026 (30 days after the February 9 notice). This means the Proposed Increase may have been **deemed accepted** under Section 6.4 before Broulav objected. The Pricing Side Letter (Paragraph 2.1) states Customer "objected" but does not address whether the objection was timely. If the objection was late, the 8.5% increase is contractually effective as of April 1, 2026, and the Side Letter's "interim pricing" arrangement (Paragraph 3.1) may be a voluntary concession by Supplier rather than Broulav's contractual right to the Pre-Adjustment Fees.

**Recommended fix:** (a) Immediately confirm whether the March 27 Objection Letter was timely. If it was not, assess the legal effect: does the Side Letter's express provision that Customer "will pay... the Pre-Adjustment Fees" (Paragraph 3.1) operate as a new agreement overriding the deemed acceptance? The Side Letter states it is "not an Amendment" (Paragraph 9.1), but it is a bilateral agreement that could be construed as a waiver of the deemed acceptance or a new pricing arrangement. (b) Implement an internal process to calendar all 30-day objection deadlines from any Price Adjustment Notice. (c) In any future amendment, negotiate to replace "deemed accepted" with "the Parties shall continue to negotiate in good faith, and the Fees then in effect shall continue to apply until a resolution is reached."

---

## Issue 6 (HIGH): Waiver of Subrogation in Insurance Is Conditional and May Not Be Effective

**Where:** Certificate of Insurance, Section 14.1; Schedule A (endorsements CG 24 04 and MRC-UMB 24 02)

**What it says:** Section 14.1 of the certificate states the insurers waive subrogation against Broulav "to the extent the named insured has agreed in a written contract executed before the loss to waive those rights." The umbrella endorsement is titled "Waiver of Subrogation – **Where Required Under Contract**."

**Why it matters for Broulav:**

The Supply Agreement Section 14 does not contain an express waiver of subrogation. It requires additional insured status, primary and non-contributory wording, and notice of cancellation, but is silent on subrogation. Because the waiver endorsements are conditional on a contractual requirement that does not exist in the Supply Agreement, the insurers may not be contractually bound to waive subrogation. In a loss scenario where Broulav bears some fault (e.g., a driver's action contributes to an incident involving a stop-arm camera), the insurers could pursue Broulav for contribution, undermining the purpose of the additional insured coverage.

**Recommended fix:** Add to Supply Agreement Section 14.2 (or a new Section 14.4): "Supplier shall cause its insurers to waive subrogation against Customer and its Affiliates to the fullest extent permitted by law, and shall include such waiver in all policies required under this Section 14." Then request a revised certificate of insurance reflecting the unconditional waiver.

---

## Issue 7 (MODERATE): Insurance Cancellation Notice Period May Be Inadequate for Non-Payment Cancellations

**Where:** Certificate of Insurance, Section 15.1; Supply Agreement Section 14.2

**What it says:** The insurer will give Broulav 30 days' notice of cancellation or non-renewal, but only **10 days' notice for cancellation for non-payment of premium**. Supply Agreement Section 14.2 requires Supplier to give Broulav "at least thirty (30) days' prior written notice of cancellation or non-renewal of any required policy."

**Why it matters for Broulav:**

If Supplier fails to pay a premium and the insurer cancels on 10 days' notice, Supplier may not have sufficient time to (a) learn of the cancellation and (b) provide Broulav with the 30 days' notice required by the Agreement. In the interim, Broulav would be operating without the required insurance coverage, potentially in breach of its own District Contracts (which typically require proof of insurance) and exposed to uninsured loss.

**Recommended fix:** Add to Supply Agreement Section 14.2: "Supplier shall maintain a premium payment escrow or irrevocable letter of credit sufficient to cover at least one policy period, or shall provide Broulav with direct notice from its insurers of any premium payment delinquency within five (5) Business Days." Alternatively, require the insurers to give 30 days' notice for all cancellations (including non-payment) through an endorsement.

---

## Issue 8 (MODERATE): Asymmetric Assignment Rights

**Where:** Supply Agreement, Section 17.2

**What it says:** "Customer shall not assign or transfer this Agreement, in whole or in part, by operation of law or otherwise, without the prior written consent of Supplier. Supplier may assign or transfer this Agreement, in whole or in part, without Customer's consent in connection with a Permitted Transfer."

**Why it matters for Broulav:**

Broulav cannot assign the Agreement (e.g., in connection with a merger, acquisition, or reorganization of its own business) without Supplier's consent. But Supplier can freely assign to an Affiliate or to an acquirer of its business line. If Broulav is acquired by a larger transportation company, the acquirer would need Supplier's consent to step into the Agreement. Meanwhile, if Supplier is acquired by a competitor or a financially weaker entity, Broulav has no consent right—only a 30-day notice after the fact (Section 17.2).

The "Permitted Transfer" definition (Section 1.13) includes transfer to "any other person that assumes Supplier's obligations in writing," which is broad.

**Recommended fix:** (a) Add a carve-out permitting Customer to assign to an Affiliate or to a successor in a merger or sale of substantially all assets without Supplier's consent (mirroring Supplier's Permitted Transfer right); (b) require Supplier to give Customer **prior** written notice (not after-the-fact notice) of any Permitted Transfer, with a right to object if the assignee's creditworthiness or operational capability is materially inferior; (c) add a requirement that any assignee execute a new Parent Guaranty (or the existing Guarantor confirm the Guaranty continues) as a condition of the assignment.

---

## Issue 9 (MODERATE): Service Credit Cap Is Low Relative to Operational Impact

**Where:** Service Level Schedule, Section 7.4

**What it says:** "The total Service Credits issued under Sections 7.1, 7.2 and 7.3 for any Measurement Period shall not exceed fifty percent (50%) of the Monthly Platform Fees for that Measurement Period."

**Why it matters for Broulav:**

Monthly Platform Fees are $14 per vehicle. For a fleet of, say, 300 vehicles, that is $4,200 per month. The maximum service credit is $2,100 per month. If the Hosted Platform is down for an extended period during route operating hours—disrupting parent notifications, stop-arm evidence generation, and ridership tracking—the financial remedy is capped at a trivial amount relative to the operational and regulatory consequences (e.g., inability to generate stop-arm violation evidence packages required by District Contracts, or failure to provide ridership data for billing).

The service credits are characterized as "a price adjustment reflecting the reduced value of the services received" (Section 7.6), not as liquidated damages, and they are "without prejudice to Customer's other rights and remedies." But in practice, the Chronic Service Failure termination right (Section 11) requires sustained failures over multiple months, and the liability cap (Section 12.2) limits any damages claim to 12 months of fees.

**Recommended fix:** (a) Increase the service credit cap to 100% of Monthly Platform Fees; (b) add a specific credit for failure to generate stop-arm violation evidence packages within the time required by the applicable photo violation program (since this has direct regulatory consequences); (c) clarify that service credits for a Priority 1 Incident affecting Critical Functions during route operating hours are in addition to (not in lieu of) any damages for breach of warranty under Section 9.2.

---

## Issue 10 (MODERATE): Brouvais Group Holdings (the Guarantor) Is Also an Approved Subprocessor with Access to Customer Data

**Where:** DPA, Annex 4 (Approved Subprocessors)

**What it says:** "Brouvais Group Holdings, Inc. | United States | Shared information technology security monitoring and help desk support for Supplier."

**Why it matters for Broulav:**

The parent company—whose primary role in this transaction is as the Guarantor providing a financial backstop—is also an approved Subprocessor with access to Customer Data (including Student Data) for "shared information technology security monitoring and help desk support." This creates two concerns:

1. **Concentration of risk:** If Brouvais Group Holdings experiences a security incident (e.g., a ransomware attack on its shared IT infrastructure), it could affect both the Guarantor's ability to perform and the security of Student Data. A single event could simultaneously impair the financial backstop and trigger a data breach.

2. **Narrowed Security Incident definition (Issue 1):** Because the First Amendment limits "Security Incident" to unauthorized *acquisition* through *gross negligence or willful misconduct*, a negligent security failure at the parent's shared IT monitoring function would not trigger notification or cost-reimbursement obligations, even though the parent has direct access to Student Data.

**Recommended fix:** (a) Require that the parent company's access to Customer Data be limited to security monitoring logs and metadata, not content-level access to Student Data; (b) add specific security requirements for the parent's shared IT environment in Annex 2 of the DPA; (c) if the narrowed Security Incident definition is not restored (see Issue 1), at minimum add a provision that any security failure at a Subprocessor that results in unauthorized access to Student Data (regardless of fault standard) triggers the notification and cooperation obligations in DPA Section 8.

---

## Issue 11 (MODERATE): No Escalation Mechanism for Unresolved Product Change Objections

**Where:** Quality Agreement, Section 8.2

**What it says:** "If Customer objects, the Parties' Quality Representatives shall meet promptly to discuss the objection in good faith, and Supplier shall not ship Hardware Products incorporating the Product Change to Customer until the objection is resolved. Supplier shall continue to supply the unchanged Hardware Product during that period."

**Why it matters for Broulav:**

The provision protects Broulav by preventing shipment of the changed product and requiring continued supply of the unchanged product. However, there is no mechanism if the Quality Representatives cannot resolve the objection. There is no deadline for resolution, no escalation to senior management, no right for Customer to terminate the affected Purchase Orders, and no specification of what happens if Supplier's "continued supply of the unchanged Hardware Product" becomes impossible (e.g., the unchanged version is discontinued at the component level). In a worst case, Broulav could be in a stalemate where it cannot accept the change but Supplier eventually cannot supply the old version.

**Recommended fix:** Add: "If the objection is not resolved within sixty (60) days, either Party may escalate the matter under Section 19.3 of the Agreement. If the matter remains unresolved for more than ninety (90) days, Customer may (a) cancel any affected Purchase Orders without liability, or (b) accept the Product Change with a corresponding adjustment to the Fees or Specifications as the Parties agree."

---

## Issue 12 (LOW): Infringement Refund Subject to Five-Year Depreciation

**Where:** Supply Agreement, Section 13.2

**What it says:** If none of Supplier's infringement remedies (procure rights, modify, replace) is commercially reasonable, "Supplier shall refund the Fees paid for the returned hardware Products, **less straight-line depreciation over a five (5) year life**, and any prepaid Hosted Platform Fees for the unexpired period."

**Why it matters for Broulav:**

If Broulav has used stop-arm camera units for three years and must return them due to an IP infringement claim, it recovers only 40% of the original purchase price ($2,450 × 2/5 = $980 per unit). For a fleet of 300 buses, this represents a significant unrecovered investment. The five-year depreciation period is longer than the three-year Warranty Period (Section 9.1), meaning Broulav could be in year four of the Initial Term (or a Renewal Term) and still be depreciating the hardware.

**Recommended fix:** Shorten the depreciation period to three years (matching the Warranty Period), or provide for a full refund if the infringement claim arises within the first two years. Alternatively, negotiate that the refund be calculated on a "useful life" basis tied to the actual expected service life of the product in a school bus fleet (which may be longer than five years, supporting a lower depreciation rate).

---

## Issue 13 (LOW): Press Release Potentially Near-Miss on Publicity Restrictions

**Where:** Brouvais Press Release (August 12, 2025); Supply Agreement Section 20.6

**What it says:** Section 20.6 provides: "Neither Party shall issue any press release or public announcement that **names the other Party** or **describes this Agreement** without the other Party's prior written approval."

**Analysis:** The press release does not name Broulav Student Transit and does not describe the specific terms of the Agreement. It discusses Brouvais's product line, the Elmsford service center, and the platform release in general terms. However, it describes capabilities and features that correspond closely to what Broulav has contracted for (stop-arm evidence packages, parent notifications, RFID ridership, depot-based field service, background checks for personnel entering depots). A reasonable reader in the Westchester County school transportation market could infer the Brouvais-Broulav relationship.

**Why it matters for Broulav:** While this likely does not constitute a technical breach of Section 20.6, it sets a precedent. If Brouvais can publicly describe product capabilities that are specific to Broulav's deployment without Broulav's approval, the restriction is weakened. Additionally, if Broulav's District Contracts contain confidentiality provisions, the indirect identification could create compliance issues.

**Recommended fix:** Send a polite notice to Brouvais acknowledging the press release and confirming Broulav's understanding that it does not name Broulav or describe the Agreement. Going forward, request that Brouvais provide draft press releases for Broulav's review before publication if they reference the New York market or capabilities deployed at Broulav's depots.

---

## Additional Observations (Not Standalone Issues but Worth Noting)

- **Pricing Side Letter, Paragraph 8.1(c):** Broulav cannot end the Interim Period by notice before July 31, 2026. This means the price dispute (and the associated uncertainty) will persist for at least three more months. Broulav should use this period productively to evaluate the cost information Supplier is required to provide under Paragraph 5.1.

- **First Amendment, Section 5.2 (Supporting Detail for Invoices):** The payment clock under Section 6.3 does not start until Broulav receives both the invoice and the supporting schedule. This is favorable to Broulav and should be enforced strictly—do not pay until both documents are received.

- **DPA, Section 6.3(c) (SOC 2 and Penetration Test Reports):** Broulav's right to receive a copy or summary of Supplier's SOC 2 Type II report and penetration test results is limited to once per calendar year (unless following a Security Incident). Given the narrowed Security Incident definition (Issue 1), Broulav should exercise this right annually without fail, as it may be the only visibility into Supplier's security posture.

- **Service Level Schedule, Section 10.3 (School Year Readiness):** Supplier must confirm by August 1 each year that it is ready for the school year. Broulav should treat this as a formal checkpoint and document any failures in writing, as they could support a Chronic Service Failure claim under Section 11.1 if the school year gets off to a bad start.

---

## Recommended Next Steps (Priority Order)

1. **Immediately:** Confirm whether the March 27, 2026 Objection Letter was timely under Section 6.4 (30 days from February 9 = March 11). If it was late, assess the legal effect of the Pricing Side Letter's interim pricing provisions and consider whether a clarifying letter or amendment is needed. (Issue 5)

2. **Before the next renewal cycle (by December 2, 2027):** Calendar the non-renewal notice window for the Initial Term. Begin internal discussion about whether Broulav wants to renew or exit. (Issue 2)

3. **In the next amendment or side letter:** Restore the original Security Incident definition or negotiate a proportionate alternative. (Issue 1)

4. **In the next amendment or side letter:** Address the Documentation definition (Issue 4), the subrogation waiver gap (Issue 6), and the assignment asymmetry (Issue 8).

5. **Ongoing:** Monitor Supplier's compliance with the Pricing Side Letter's cost information delivery (due within 15 Business Days of April 20, 2026 = approximately May 11, 2026) and the monthly Differential statements (Paragraph 4.2).