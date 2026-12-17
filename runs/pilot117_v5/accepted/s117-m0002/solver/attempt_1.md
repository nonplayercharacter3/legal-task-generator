# MEMORANDUM

**TO:** [Partner]
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Zibouth Agronautics Holdings, Inc. / Brurein Capital Partners, LLC – Acquisition of Skyfurrow Robotics, Inc.: Document Review Issues

---

## I. CRITICAL ISSUES REQUIRING PARTNER ATTENTION BEFORE RETURNING TO BRUREIN

### A. Bill of Sale Conveys Object Code Only; Source Code and AgriSight Models Are Entirely Absent

**Where it appears:**
- Letter of Intent, § 3.2(a)–(b) and § 3.3 (defining "Contributed Technology" to include flight-control software "in both source and object code" plus "the AgriSight crop-imaging models, including all trained and untrained machine-learning models, model weights and parameters, training and validation data sets, data labels and annotations, feature-engineering and image-processing pipelines, calibration files for multispectral and thermal sensors, and related documentation")
- Letter of Intent, § 3.3 (stating that ownership of source code and AgriSight models "to be fundamental to [Buyer's] valuation")
- Bill of Sale, § 1.1 (defining "Contributed Assets" as "the flight-control software listed in Annex A, **in object code form only**")
- Bill of Sale, Annex A (listing ten flight-control software modules, all identified by binary build number and SHA-256 hash; no source code, no AgriSight models)
- Stock Purchase Agreement, § 1.1 (defining "Contributed Assets" by reference to the Bill of Sale)
- Stock Purchase Agreement, § 4.10(a) (representing that "Company Intellectual Property includes the Contributed Assets")
- Disclosure Schedule, § 4.10(a) (listing "The Contributed Assets, as identified in Annex A to the Bill of Sale" as unregistered Company IP; AgriSight models appear nowhere)

**Why it matters for Zibouth:**
The LOI is unambiguous: Zibouth's $48.5 million valuation was premised on receiving the flight-control source code and the AgriSight crop-imaging models. LOI § 3.3 states this was "fundamental to [Buyer's] valuation and to the Company's ability to maintain, update and certify its aircraft and to operate its imaging services business after the Closing." The Bill of Sale, which is the operative transfer instrument, conveys only compiled binary files. The AgriSight models are not mentioned anywhere in the Bill of Sale, the SPA, or the Disclosure Schedule.

Without source code, the Company cannot independently maintain, patch, or certify its flight-control firmware. Without the AgriSight models, the Company's imaging services business (a core revenue driver—Prairieline alone pays $3.15/acre for multispectral imaging plus $1.10/acre for thermal imaging) may be inoperable or dependent on Seller.

Because the IP representation (SPA § 4.10) is **not** a Fundamental Representation, it carries only an 18-month survival period (SPA § 9.1). If Zibouth discovers post-closing that the source code or models were never delivered, it may have as little as 18 months to bring an indemnification claim, subject to the $485,000 deductible and $4,850,000 cap (SPA § 9.4(b)).

**Recommended fix:**
Before returning to Brurein, we need to:
1. Demand that the Bill of Sale be amended (or a supplemental bill of sale executed) to include (a) all source code, development branches, build scripts, compilers, toolchain configurations, libraries, APIs, and technical documentation for the flight-control software, and (b) the complete AgriSight crop-imaging model stack as described in LOI § 3.2(b).
2. Confirm where the AgriSight models currently reside. If they are held by Seller or a Seller affiliate, they must be contributed to the Company before closing, with confirmatory assignments from all holders.
3. Add the AgriSight models and source code to the Disclosure Schedule § 4.10(a) listing of Company IP.
4. Consider elevating the IP representation (SPA § 4.10) to a Fundamental Representation so it survives for the full statute of limitations, or at minimum extend its survival to match the Seller Note maturity (36 months).
5. Verify at closing (under SPA § 3.2(j) and § 6.9) that all source repositories, model files, and training data have been delivered and are accessible.

---

### B. Prairieline Change-of-Control Consent Is Missing from Required Consents

**Where it appears:**
- Prairieline Side Letter, § 3.1 (requiring prior written consent of Prairieline for any change in ownership of 50% or more of Skyfurrow's voting securities)
- Prairieline Side Letter, § 3.3 (consequences of change without consent: Prairieline may terminate and demand refund of "all Prepaid Service Fees, without set-off or deduction")
- Disclosure Schedule, Schedule 6.4 (listing only two Required Consents: Ag-Lift landlord consent and Heartland Plains Bank consent under the Treasury Management Agreement; **no Prairieline consent**)
- Stock Purchase Agreement, § 4.3(c) (representing that no Material Contract consent is required "except for the Required Consents and as set forth in Section 4.3 of the Disclosure Schedule")
- Stock Purchase Agreement, § 7.2(d) (making receipt of all Required Consents a condition to Buyer's closing obligation)
- Disclosure Schedule, § 4.7(a)(ii) (listing the Prairieline Side Letter as a Material Contract)

**Why it matters for Zibouth:**
The acquisition of 100% of Skyfurrow's shares by Zibouth is unambiguously a "change in the ownership of fifty percent (50%) or more of the outstanding voting securities" within the meaning of Side Letter § 3.1. Prairieline's consent is therefore required. Because it is not listed in Schedule 6.4, it is not a "Required Consent" under the SPA, and Buyer's closing condition in § 7.2(d) does not protect against its absence.

If the closing occurs without Prairieline's consent, Prairieline may terminate the Master Agreement and Side Letter within 180 days after it becomes aware of the change (Side Letter § 3.3). Upon termination, Skyfurrow must refund **all** Prepaid Service Fees "without set-off or deduction" within 15 business days. By the expected closing date of April 24, 2026, Prairieline will have paid at least $3,700,000 (the 2025 and 2026 prepayments of $1,850,000 each under Side Letter § 2.3(a)–(b)). The "without set-off or deduction" language in § 3.3(a) appears to require refund of the full amount paid, not merely the unapplied balance (contrast with § 7.3, which expressly references "the unapplied balance" for other terminations).

Prairieline is Skyfurrow's largest customer ($6,310,000 in FY 2025 revenue per Disclosure Schedule § 4.17). Loss of this relationship would be materially adverse.

Additionally, SPA § 4.3(c) is currently inaccurate as a matter of fact because the Prairieline Side Letter (a Material Contract) does require consent for this transaction, and that requirement is not disclosed in Section 4.3 of the Disclosure Schedule or in Schedule 6.4.

**Recommended fix:**
1. Add Prairieline's consent to Schedule 6.4 as a Required Consent immediately. This will bring it within the SPA § 7.2(d) closing condition and the SPA § 6.4 covenant.
2. Correct the Disclosure Schedule § 4.3 to disclose the Prairieline change-of-control consent requirement.
3. Begin the consent process with Prairieline now. Side Letter § 3.2 requires notice "not less than 30 days before" completion. If closing is targeted for April 24, 2026, notice to Prairieline should be given by mid-March 2026 at the latest.
4. Do not close without Prairieline's written consent.

---

### C. Uncapped Buyer Indemnity for the Meridian Fleet Lease Guaranty ($22 Million Exposure)

**Where it appears:**
- Disclosure Schedule, § 1.1(c), Item 5 (listing a "Guaranty and Suretyship Agreement" given by Seller in support of Brurein Fleet Finance LLC's obligations under a Master Fleet Lease Facility with Meridian Equipment Leasing Trust; "Maximum Amount: Unlimited (guaranty of payment and performance); facility commitment $22,000,000")
- Stock Purchase Agreement, § 1.1 (defining "Seller Support Obligations" by reference to Disclosure Schedule § 1.1(c))
- Stock Purchase Agreement, § 9.3(b) (Buyer indemnifies Seller for "any Seller Support Obligation, including any demand, draw or claim made after the Closing against Seller or any of its Affiliates under any Seller Support Obligation")
- Stock Purchase Agreement, § 9.4(a) (the $4,850,000 Buyer Cap "shall not apply to Losses based upon … any Seller Support Obligation under Section 9.3(b)")

**Why it matters for Zibouth:**
If Brurein Fleet Finance LLC (a Seller affiliate) defaults on the $22 million fleet lease, Meridian can call the guaranty against Brurein (Seller). SPA § 9.3(b) then requires Zibouth to indemnify Seller for that call. The Buyer Cap does not apply (§ 9.4(a) carve-out). Zibouth's potential exposure is therefore **unlimited**—up to the full $22 million facility commitment plus any stipulated loss values, return condition charges, and indemnities under the Meridian lease.

This is a credit risk on a Seller affiliate's debt that Zibouth did not underwrite and has no visibility into. The LOI does not appear to have contemplated this exposure.

**Recommended fix:**
1. Request a copy of the Meridian Master Fleet Lease Facility and the Guaranty and Suretyship Agreement from the data room. Review the scope of the guaranty, the fleet composition, and the current outstanding balance.
2. Negotiate one or more of the following:
   - (a) Carve the Meridian guaranty out of the "Seller Support Obligations" definition so it does not trigger the § 9.3(b) indemnity; or
   - (b) Subject the § 9.3(b) indemnity to the Buyer Cap (delete the carve-out in § 9.4(a) for this particular obligation); or
   - (c) Require Seller to terminate or novate the Meridian facility before closing so the guaranty is released; or
   - (d) Require Seller to provide a representation that Brurein Fleet Finance LLC is not in default and that the fleet is performing, with a specific indemnity for pre-closing defaults.
3. If none of the above is achievable, require a specific escrow or holdback from the Cash Consideration sufficient to cover the exposure.

---

## II. SIGNIFICANT ISSUES

### D. SPA Section 4.3(c) Representation Is Inaccurate

**Where it appears:**
- Stock Purchase Agreement, § 4.3(c)
- Disclosure Schedule, § 4.3 (disclosing only the Heartland Plains Bank change-of-control issue)
- Prairieline Side Letter, § 3.1

**Why it matters for Zibouth:**
As noted in Issue B above, the Prairieline Side Letter requires consent for this transaction. The SPA § 4.3(c) representation states that no Material Contract consent is required except for the Required Consents and as set forth in Disclosure Schedule § 4.3. Neither the Required Consents (Schedule 6.4) nor Disclosure Schedule § 4.3 mentions Prairieline. The representation is therefore inaccurate as of the signing date.

While this gives Zibouth a technical indemnification claim, the practical risk is that the inaccuracy signals a broader diligence or disclosure gap. More importantly, it means the SPA's consent mechanics (Section 6.4, Section 7.2(d)) do not protect Zibouth.

**Recommended fix:**
Correct Disclosure Schedule § 4.3 and add Prairieline to Schedule 6.4 (see Issue B). If Brurein resists, consider adding a specific closing condition that Prairieline's consent be obtained.

---

### E. Insurance Coverage Gap: April 1–24, 2026

**Where it appears:**
- Disclosure Schedule, § 4.16 (all major policies expire April 1, 2026)
- Insurance Certificate Cover Letter, § 3.1 (confirming April 1, 2026 expiry for Policies 1–6 and 9)
- Insurance Certificate Cover Letter, § 6.2 (renewal quotations expected by March 25, 2026; renewals "will not bind … without the Company's written instruction")
- Payoff Letter, preamble (Anticipated Payoff Date: April 24, 2026)
- Disclosure Schedule, § 6.1, Item 1 (permitting the Company to renew policies "on substantially similar terms, with premium increases not exceeding 12%" without Buyer's consent)

**Why it matters for Zibouth:**
If the April 1 renewals are not bound before that date, the Company will operate without aviation liability, chemical drift, general liability, property, umbrella, or D&O coverage for the 23 days between April 1 and the expected April 24 closing. Given the Company's business (aerial pesticide application over third-party crops), an uninsured incident during that gap could produce catastrophic, unrecoverable liability.

The Disclosure Schedule § 6.1 permission allows the Company to renew without Zibouth's consent, which is helpful, but the Insurance Cover Letter confirms that Plainsview "will not bind any renewal without the Company's written instruction." Someone at the Company must give that instruction before April 1.

**Recommended fix:**
1. Confirm immediately with the Company's CFO that written instructions to bind the April 1 renewals have been or will be given to Plainsview before March 31, 2026.
2. Request evidence of binding (bound coverage confirmations or new declarations pages) as a closing deliverable under SPA § 3.2(k).
3. Verify that the renewed policies maintain Prairieline as an additional insured (required by Side Letter § 6.1) and that the new certificates will be issued to Prairieline (Insurance Cover Letter § 6.4).

---

### F. Seller Note: Broad Information Rights and Aggressive Events of Default

**Where it appears:**
- Seller Note, § 5.1 (monthly Company balance sheet, income statement, cash flow, revenue by top-10 customer, spray/imaging acres)
- Seller Note, § 5.2 (quarterly and annual **consolidated** financials of Maker and **all** Subsidiaries, including audited annuals)
- Seller Note, § 5.3 (annual Company operating budget)
- Seller Note, § 5.5 (open-ended right to request "other information about the business, operations, customers, contracts and financial condition")
- Seller Note, § 7.1(e) (Bankruptcy Event affecting Maker **or the Company** is an automatic Event of Default)
- Seller Note, § 7.1(f) (sale of >50% of Company stock or substantially all Company assets is an Event of Default)
- Seller Note, § 7.1(g) (final judgments >$5,000,000 against Maker or the Company, to the extent not insured)

**Why it matters for Zibouth:**
- The consolidated financial reporting (Section 5.2) gives Brurein visibility into Zibouth's entire corporate group, not just Skyfurrow. If Zibouth has other operating subsidiaries or is pursuing other acquisitions, Brurein will see that information monthly/quarterly for three years.
- The open-ended "other information" right (Section 5.5) could be used to extract competitively sensitive information about Zibouth's other agricultural equipment and agronomy services operations.
- The Company-bankruptcy trigger (Section 7.1(e)) means that if Skyfurrow were to face financial distress and file for protection, Zibouth's $7 million note to Brurein would accelerate automatically. This is more aggressive than typical seller notes, which usually trigger only on the maker's bankruptcy.
- The sale-of-Company trigger (Section 7.1(f)) constrains Zibouth's ability to sell or restructure Skyfurrow within the three-year note term without triggering a default.

**Recommended fix:**
1. Narrow Section 5.2 to require only Company-level (not consolidated) financials, or limit consolidated reporting to annual only.
2. Add a confidentiality provision to Section 5 limiting Brurein's use of the information to monitoring its credit exposure under the Note.
3. Delete the Company from the bankruptcy trigger in Section 7.1(e), or at minimum add a cure period.
4. Raise the judgment threshold in Section 7.1(g) to $10,000,000 or tie it to a percentage of the note balance.
5. Carve out from Section 7.1(f) any sale to an Affiliate of Zibouth or any transaction that does not reduce Zibouth's equity ownership in the Company below 100%.

---

### G. D&O Tail Policy Not Yet Purchased; SPA Uses "May" Not "Shall"

**Where it appears:**
- Stock Purchase Agreement, § 6.11 ("Before the Closing, the Company **may** obtain, at Seller's expense, a six-year 'tail' policy")
- Insurance Certificate Cover Letter, § 7.1 (quotation requested; expected with April 1 renewals)
- Insurance Certificate Cover Letter, § 7.2 ("Whether and when to purchase the run-off extension is a decision for the Company and Brurein")

**Why it matters for Zibouth:**
The current D&O policy (Keystone, $5,000,000, claims-made) expires April 1, 2026. If it is not renewed or extended with a tail, there will be no D&O coverage for pre-closing wrongful acts of the Company's current directors and officers after the policy period ends. SPA § 6.11 also requires Zibouth to cause the Company to maintain indemnification provisions for six years post-closing. Without a tail, the indemnification obligation is unbacked by insurance.

The use of "may" rather than "shall" in SPA § 6.11 means Zibouth has no contractual right to require the tail. The decision is left to "the Company and Brurein" (Insurance Cover Letter § 7.2).

**Recommended fix:**
1. Amend SPA § 6.11 to change "may" to "shall" and make delivery of the bound tail policy a Seller closing deliverable under SPA § 3.2.
2. Confirm the tail premium and require Brurein to pay it before closing (it is "at Seller's expense" per the SPA).
3. If the tail quotation is not available by closing, require a specific indemnity from Seller for any D&O claim arising from pre-closing acts that would have been covered by the tail.

---

## III. MODERATE ISSUES

### H. Payoff Letter Expiration and Breakage Fee Waiver

**Where it appears:**
- Payoff Letter, § 1.4 (payoff figures valid only through April 30, 2026)
- Payoff Letter, § 1.2 (breakage fee waived only if payment received on or before April 30, 2026)
- Payoff Letter, § 1.3 (per diem of $433.89/day after April 24)

**Why it matters for Zibouth:**
If closing slips past April 30, 2026, the payoff figures expire and a new letter is required. Additionally, the breakage fee waiver (which saves Zibouth money on the SOFR interest period ending April 30) is lost if payment is not received by that date. The per diem accrual begins April 24.

**Recommended fix:**
Confirm the closing timeline with all parties. If there is any risk of closing after April 30, request an updated payoff letter early and build the potential breakage fee into the closing funds flow.

---

### I. Kansas Department of Agriculture Inquiry Not Reported to Insurer

**Where it appears:**
- Disclosure Schedule, § 4.11, Item 2 (KSA Pesticide and Fertilizer Program requested application records on October 8, 2025, relating to the same June 19, 2025 application at issue in *Schreiber*)
- Insurance Certificate Cover Letter, § 5.1 ("That inquiry has not been reported to any insurer as a separate claim")

**Why it matters for Zibouth:**
The KSA inquiry relates to the same spray application that is the subject of the *Schreiber* lawsuit. If the inquiry escalates to a formal enforcement action or citation, it could (a) trigger a separate coverage claim under the chemical drift policy, (b) affect the Company's pesticide applicator licenses (Disclosure Schedule § 4.12, Items 3–4), and (c) constitute a regulatory action that was not fully disclosed. The failure to report it to the insurer could create a coverage issue if it later develops into a claim.

**Recommended fix:**
1. Request a status update from the Company on the KSA inquiry. Confirm in writing that no further action is contemplated.
2. Consider whether the inquiry should be reported to Prairie Mutual as a "circumstance" under Policy 2, to preserve coverage.
3. Ensure the SPA § 4.12 (Compliance with Laws; Permits) representation is understood to cover this matter, and that the Disclosure Schedule § 4.11 disclosure is adequate.

---

### J. Bill of Sale: No Source Code Delivery Mechanism

**Where it appears:**
- Bill of Sale, § 4.1 (delivery of "binary files" by "secure electronic transfer to a repository designated by the Company's Chief Technology Officer")
- Bill of Sale, § 4.2 (delivery of "User Documentation and all license keys, activation codes and digital signing certificates")

**Why it matters for Zibouth:**
Even if the scope issue (Issue A) is resolved to include source code, the delivery mechanism in the Bill of Sale contemplates only binary files and documentation. Source code delivery typically requires transfer of version control repositories (e.g., Git), access to development environments, CI/CD pipelines, and build infrastructure. The current Section 4 is not adequate for that.

**Recommended fix:**
If source code is added to the Contributed Assets, amend Bill of Sale § 4 to include delivery of source code repositories (with full commit history), access credentials for all development and build systems, and any associated infrastructure (e.g., internal package registries, license servers).

---

### K. Prairieline Side Letter: Territory Restriction Limits Post-Closing Expansion

**Where it appears:**
- Prairieline Side Letter, § 8.1 (Skyfurrow shall not provide aerial spray services to grain cooperatives or agricultural retailers in Saline, Ellsworth, Lincoln, Ottawa, McPherson, or Dickinson counties, Kansas during the Program Seasons, i.e., through November 30, 2027)

**Why it matters for Zibouth:**
This restricts Zibouth's ability to use Skyfurrow's fleet to serve other customers in six Kansas counties for the next ~18 months (through the end of the 2027 season). If Zibouth's integration plan includes deploying Skyfurrow aircraft to serve Zibouth's other agricultural customers in that region, this is a constraint.

**Recommended fix:**
This is a business decision. Flag to the client team. If the restriction is problematic, consider whether to seek a waiver from Prairieline as part of the change-of-control consent negotiation (Issue B).

---

## IV. ITEMS FOR AWARENESS (NO ACTION REQUIRED BUT NOTED)

| # | Item | Reference | Note |
|---|------|-----------|------|
| 1 | Purchase Price and Cash/Note split | SPA § 2.1–2.3; LOI § 2.1–2.2 | $48.5M total; $7M Seller Note; remainder cash less debt and expenses. Consistent across documents. |
| 2 | Seller Note interest rate | Seller Note § 1.3 ("Interest Rate" = 6.50%) | LOI § 2.3(c) said "to be agreed." 6.50% fixed is within market range. |
| 3 | Outside Date | SPA § 10.1(b) | June 30, 2026. Consistent with LOI § 7.1. |
| 4 | Governing law | SPA § 11.8; Seller Note § 10.7; Bill of Sale § 10.6 | All New York. Prairieline Side Letter § 11.6 is Nebraska (expected, as it is a Company contract). |
| 5 | Non-compete | SPA § 6.10 | Five years, US and Canada, agricultural UAS. Blue-pencil provision included. Consistent with LOI § 5.5. |
| 6 | Indemnification caps | SPA § 9.4 | Seller Cap $4.85M (10% of PP); Deductible $485K (1% of PP); Buyer Cap $4.85M. Consistent with LOI § 5.4. |
| 7 | Set-off right | SPA § 9.7; Seller Note § 9 | Zibouth may set off indemnification amounts against the Seller Note. Good protection. |
| 8 | Order of precedence | SPA § 11.12 | SPA > Disclosure Schedule > other Ancillary Agreements. |

---

## V. RECOMMENDED NEXT STEPS (PRIORITY ORDER)

1. **Escalate to partner/client today:** The Bill of Sale scope issue (source code + AgriSight models) is a deal-critical gap. If Brurein's position is that the object-code-only delivery was intentional, Zibouth should reconsider whether the valuation still supports.
2. **Send consent request to Prairieline immediately** (30-day notice requirement under Side Letter § 3.2). Add Prairieline to Schedule 6.4.
3. **Request the Meridian fleet lease documents** from the data room and quantify the exposure. Prepare a redline of SPA § 9.3(b)/§ 9.4(a).
4. **Confirm insurance renewal binding** before April 1.
5. **Prepare a comprehensive redline** of the Bill of Sale, Disclosure Schedule, and Seller Note reflecting the fixes above for delivery to Brurein's counsel.

---

*This memo is based solely on the eight documents in the matter folder. I have not independently verified any facts (e.g., current outstanding balance on the Meridian facility, status of the KSA inquiry, or whether source code repositories exist and where they are hosted). Those items should be confirmed during the next round of diligence or through direct inquiry to the Company.*