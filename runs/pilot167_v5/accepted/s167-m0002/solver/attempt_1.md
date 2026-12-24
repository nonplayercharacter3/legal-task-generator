# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Kovound Orthopedics, Inc. — Noutor Systems, LLC Software License Agreement: Issue Identification and Recommended Actions

---

## Summary

Review of all nine documents in the matter folder reveals three critical issues requiring immediate attention, three high-priority issues that should be addressed in the near term, and several moderate items to monitor. The most urgent matter is the intersection of the pending Arbelon merger with the Agreement's change-of-control and exclusivity provisions, which together create significant termination and operational risk for Kovound.

---

## CRITICAL ISSUES

### 1. Change of Control: Merger Notice Does Not Secure Required Consent

**Where:** Agreement § 15.2; Kovound Notice Letter (Nov. 9, 2026) ¶¶ 2.1–2.4, 12.1

**Issue:** Section 15.2 provides that a Change of Control of Licensee "shall be deemed an assignment of this Agreement by Licensee and shall require Licensor's prior written consent." The Arbelon reverse triangular merger (expected closing January 15, 2027) is unambiguously a Change of Control under § 15.2(a) (acquisition of >50% voting equity) and § 15.2(b) (merger after which pre-transaction holders hold <50% of the surviving entity's parent). Kovound's November 9 notice letter states "No action is required of Noutor in connection with the Merger" (¶ 2.4) and reserves all rights (¶ 12.1), but it does not request or obtain Noutor's written consent.

**Why it matters:** If the merger closes without Noutor's consent, Noutor may terminate the Agreement at any time within 180 days of becoming aware of the Change of Control (§ 15.2). Noutor became aware on November 9, 2026, so its termination window runs to approximately **May 8, 2027** — well after the expected January 15 closing. Termination would cut off Kovound's access to the validated MES platform mid-production, with transition assistance under § 14.6 available only for up to 12 months at prorated fees. For a regulated implant manufacturer, loss of the system of record for device history records, lot/serial genealogy and UDI labeling is an existential operational and regulatory risk.

**Recommended fix:**
- Immediately send a follow-up letter to Noutor's General Counsel explicitly requesting written consent to the Change of Control under § 15.2, citing the November 9 notice as the disclosure of the transaction. Frame it as a condition to closing.
- If Noutor withholds consent or is unresponsive, negotiate a consent agreement that also addresses the exclusivity issue below (see Issue 2). A reasonable ask: consent in exchange for confirmation that the exclusivity scope will be conformed to the Term Sheet (Issue 2) or, at minimum, that Arbelon's non-orthopedic-reconstruction affiliates are carved out.
- Calendar the 180-day deadline (May 8, 2027) as a hard drop-dead date. If consent is not obtained by then, Kovound is in breach and Noutor has an unqualified termination right.

---

### 2. Exclusivity Clause Is Dramatically Broader Than Negotiated

**Where:** Agreement § 4.4; Term Sheet § 10.1–10.2

**Issue:** The negotiated position in the Term Sheet was narrow:

> "Kovound will agree that the Software will be its exclusive **UDI traceability software** at Licensee's **Warsaw, Indiana facility only**, during the **initial term**." (§ 10.1)
>
> "The exclusivity will **not apply to any other facility** of Kovound or its Affiliates, or to **any other category of software**, and will **expire at the end of the Initial Term**." (§ 10.2)

The executed Agreement § 4.4 provides:

> "Licensee shall not, and shall cause its **Affiliates** not to, license, use, **develop or procure the development of** any **manufacturing execution, quality management or traceability software** other than the Software at **any facility owned or operated by Licensee or any of its Affiliates anywhere in the world**," for the Term **plus 24 months**.

Every material limitation from the Term Sheet has been removed or expanded:

| Dimension | Term Sheet | Agreement § 4.4 |
|---|---|---|
| Software scope | UDI traceability only | All MES, quality management, and traceability software |
| Geographic/facility scope | Warsaw facility only | All facilities of Licensee and Affiliates, worldwide |
| Affiliate coverage | Excluded | Expressly included |
| Duration | Initial Term only | Term + 24 months |
| Activity restricted | License/use | License, use, develop, procure development |

**Why it matters:** Post-merger, Arbelon becomes Kovound's parent, and Arbelon's operating subsidiaries (spinal, trauma, extremity device companies per Notice Letter ¶ 3.1) become Kovound's Affiliates. Section 4.4 would prohibit all of them from using, or even developing, any competing MES, QMS or traceability software anywhere in the world for the remainder of the Term (through March 2031) plus 24 months (through March 2033). This is a multi-year, multi-entity, multi-category lock-in that was never agreed. It also gives Noutor enormous leverage in any future negotiation: if Kovound/Arbelon wants to use a different system at any affiliate facility, it is in breach.

**Recommended fix:**
- Raise this as the central bargaining chip in the consent negotiation (Issue 1). Propose conforming § 4.4 to the Term Sheet scope (UDI traceability, Warsaw facility, Initial Term only, no affiliate restriction) or, as a fallback, limiting it to Kovound's orthopedic reconstruction facilities and excluding Arbelon's non-orthopedic subsidiaries.
- If Noutor resists, consider whether the 24-month tail and the "develop" restriction are the most negotiable elements. At minimum, secure a carve-out for Arbelon entities that do not manufacture orthopedic implants.
- Document the discrepancy between the Term Sheet and the executed Agreement for potential reformation or as evidence of mutual mistake if the issue becomes litigated.

---

### 3. DPA Liability Cap Overrides Agreement's Security Incident Carve-Out

**Where:** DPA § 9.1; Agreement § 11.2, § 11.3(b); Agreement § 2.3(a) (order of precedence)

**Issue:** The Agreement provides that the liability cap does **not** apply to "Licensor's liability arising out of any Security Incident or any breach of Licensor's data security obligations under Section 13 or the DPA" (§ 11.3(b)). However, DPA § 9.1 states:

> "Each Party's liability arising out of or relating to this Addendum, **including any Security Incident**, whether in contract, tort (including negligence) or under any other theory of liability, **is subject to the limitation set out in Section 11.2 of the Agreement**."

Under the order of precedence in Agreement § 2.3(a), the DPA "shall prevail solely with respect to the Processing of Personal Data." Because a Security Incident at this deployment will almost invariably involve Personal Data (implant recipient names, dates of birth, health information per DPA Annex 1 ¶¶ 4–6), the DPA's language capping liability at 12 months' fees ($1,840,000) will govern, nullifying the uncapped remedy that § 11.3(b) was intended to provide.

**Why it matters:** If Noutor suffers a data breach exposing implant recipient records, Kovound's maximum recovery under the DPA would be $1,840,000 — regardless of actual damages, which for a regulated medical device manufacturer could include FDA notification costs, patient notification, credit monitoring, regulatory fines, and product recall. The Agreement's structure (uncapped for Security Incidents) was presumably negotiated to address exactly this scenario, but the DPA's later-drafted language inadvertently (or deliberately) overrides it.

**Recommended fix:**
- Amend DPA § 9.1 to provide: "Notwithstanding the foregoing, the limitations in Section 11.2 of the Agreement shall not apply to Licensor's liability arising out of a Security Incident or a breach of Section 4 of this Addendum, consistent with Section 11.3(b) of the Agreement."
- Alternatively, amend Agreement § 2.3(a) to clarify that the DPA's precedence applies to the *obligations* of the DPA but not to the *liability allocation* in § 11, which should be read as a whole.
- This is a clean, targeted fix that does not disturb the rest of the DPA. Raise it in the same negotiation as the consent request.

---

## HIGH-PRIORITY ISSUES

### 4. Order Form Governing Law and Venue Conflict with the Agreement

**Where:** Order Form § 7.1–7.2; Agreement § 17.1–17.2; Term Sheet § 23.3; Agreement § 2.3 (precedence)

**Issue:** Order Form § 7.1 selects **New York** law and § 7.2 selects **New York County** courts. The Agreement § 17.1 selects **Delaware** law and § 17.2 selects **Delaware** courts. The Term Sheet § 23.3 stated the Parties "expect the Definitive Agreements to be governed by the laws of the State of Delaware, with exclusive jurisdiction in the Court of Chancery of the State of Delaware." Under Agreement § 2.3(b), the Order Form prevails over the Agreement body in the event of conflict.

**Why it matters:** This creates a bifurcated dispute resolution regime. Disputes about fees, subscription term, user quantities, Licensed Facilities or implementation milestones (i.e., anything "relating to" the Order Form) are governed by New York law in New York courts. Disputes about the license grant, IP, confidentiality, data protection, indemnification or termination (i.e., Agreement body issues) are governed by Delaware law in Delaware courts. For Kovound, an Indiana company, this means potentially litigating in two different jurisdictions under two different bodies of law for a single commercial relationship. It also creates threshold jurisdictional fights about which forum has authority over mixed claims.

**Recommended fix:**
- Amend Order Form § 7 to delete the New York governing law and venue provisions and confirm that Agreement § 17 governs all disputes under the Order Form, consistent with the Term Sheet's stated expectation.
- If Noutor resists (it may have selected New York for its own commercial reasons), at minimum add a provision that disputes "relating to" the Order Form that also implicate the Agreement body shall be resolved in the Delaware forum under Delaware law.

---

### 5. Licensee Indemnity for Product Claims Is Overbroad

**Where:** Agreement § 10.2(b); Term Sheet § 15.1

**Issue:** Section 10.2(b) requires Kovound to indemnify Noutor for any Claim relating to a Kovound device "manufactured, inspected, labeled, packaged or distributed by or for Licensee using the Software, including any Claim for personal injury, death, product liability, recall or regulatory action relating to such device, **regardless of whether such Claim alleges a defect in or failure of the Software**."

The Term Sheet described only "customary" indemnities with scope "to be negotiated." A customary software licensor agreement would limit the licensee's product indemnity to claims arising from the device itself, not from the software. The "regardless of whether" language means that even if a patient injury claim is caused by a software failure (e.g., the system prints the wrong lot number on a label, leading to an incorrect implant being used), Kovound must still defend and indemnify Noutor.

**Why it matters:** This effectively shifts all product liability risk to Kovound, including risk caused by Noutor's own software errors. For an implantable device manufacturer, product liability exposure is the single largest insurance and legal risk. Having to indemnize the software vendor for claims that the software vendor's own product caused is commercially unreasonable and may not be supported by Kovound's product liability insurance (which typically excludes the insured's obligation to indemnify another for that other's negligence).

**Recommended fix:**
- Amend § 10.2(b) to delete "regardless of whether such Claim alleges a defect in or failure of the Software" and replace with: "provided that Licensee shall have no obligation under this clause (b) to the extent the Claim arises from a defect in, failure of, or Security Incident affecting the Software."
- Alternatively, add a carve-out: "Notwithstanding the foregoing, where a Claim arises in whole or in part from a breach of Licensor's obligations under Section 6, 9, 10.1, 13 or the DPA, Licensor shall indemnify Licensee for the portion of the Claim attributable to such breach."
- Confirm with Kovound's insurance broker that the product liability policy responds to indemnification obligations of this type.

---

### 6. Source Code Escrow: No Evidence of Deposit

**Where:** Agreement § 18.8; Term Sheet § 11.5, § 18.1(f)

**Issue:** Section 18.8 requires Noutor to deposit the source code with a recognized escrow agent "within sixty (60) days after the Effective Date" (i.e., by approximately May 15, 2026), under a three-party escrow agreement. The Term Sheet listed the escrow agreement as one of the expected Definitive Agreements (§ 18.1(f)). No escrow agreement appears in the folder, and there is no evidence the deposit was made.

**Why it matters:** The Software is the system of record for regulated manufacturing. If Noutor becomes insolvent, ceases business, or materially breaches its support obligations and fails to cure for 60 days (the release conditions in § 18.8), Kovound needs the source code to maintain the system. Without a confirmed escrow deposit, Kovound has no assured access. Given that the software is hosted by Noutor (Order Form § 5.1), a Noutor insolvency event could simultaneously take down the hosted environment and leave Kovound without the means to reconstruct or migrate.

**Recommended fix:**
- Request written confirmation from Noutor that the escrow deposit was made by the 60-day deadline, including the name of the escrow agent and the escrow agreement reference number.
- If the deposit was not made, this is a current breach of § 18.8. Issue a cure notice under § 14.3 (30-day cure period) and demand immediate compliance.
- Review the escrow agreement (once produced) to confirm the release conditions are as stated in § 18.8 and that the deposit includes build instructions and is updated with each major release.

---

## MODERATE ISSUES

### 7. Insurance: Claims-Made Policies Without Continuous Coverage or Tail Requirement

**Where:** Certificate of Insurance §§ 5.5, 5.6, 10.2(e); Agreement § 16.3

**Issue:** The TEO and Cyber policies are claims-made and reported (retroactive date 06/01/2015). They expire January 1, 2027. The Agreement requires Noutor to maintain these policies "during the Term and for two (2) years thereafter" (§ 16.3) and to give 30 days' notice of cancellation or material reduction. However, the Agreement does not require Noutor to (a) maintain continuous claims-made coverage without gaps, or (b) purchase an extended reporting period ("tail") if it cancels or non-renews.

**Why it matters:** If Noutor lets the policies lapse on January 1, 2027 and renews with a new retroactive date, any claim first reported after the new policy's inception but arising from an error that occurred during the prior policy period would be uninsured. The optional 36-month extended reporting period noted in the certificate (§ 10.2(e)) is not mandatory.

**Recommended fix:**
- In the next certificate of insurance (due at the January 2027 renewal per § 16.3), confirm that the new policy maintains a retroactive date no later than 06/01/2015 (or the inception of the prior policy).
- Consider adding a requirement (by amendment or side letter) that Noutor shall not cancel or allow to expire its TEO or Cyber policies during the Term without either (a) securing replacement coverage with a retroactive date no later than the prior policy's retroactive date, or (b) purchasing an extended reporting period of no less than the remaining Term plus two years.

---

### 8. Press Release: Content Approval and Confidential Information

**Where:** Agreement § 18.4, § 12.1; Press Release (Oct. 29, 2026) §§ 3, 4, 13.3

**Issue:** Section 18.4 permits Noutor to issue a go-live press release only "with Licensee's prior written approval of the content." The press release includes: (a) a quote attributed to "a member of Kovound's computer system validation team" (§ 3) — it is unclear whether this individual authorized the quote; (b) detailed descriptions of Kovound's specific module configuration, integration architecture and validation process (§§ 4, 5) that may implicate Kovound's "manufacturing processes" (Confidential Information under § 12.1); and (c) the statement "The Kovound name and any Kovound marks appear in this press release with Kovound's permission" (§ 13.3), which evidences name approval but not the broader content approval § 18.4 requires.

**Why it matters:** If the press release disclosed Confidential Information without proper approval, Noutor is in breach of § 18.4. More practically, the detailed operational information now in the public domain (specific modules, integration points, validation approach) reduces Kovound's competitive differentiation and could be used by Noutor in marketing to Kovound's competitors. The unattributed employee quote also creates an internal relations issue.

**Recommended fix:**
- Confirm internally whether the validation team member authorized the quote and whether Kovound's communications team provided the specific content approval required by § 18.4 (as distinct from name/logo permission).
- If content approval was not given, send a polite but firm reminder to Noutor that future press releases require written content approval per § 18.4, and request that Noutor not reuse the operational details in future marketing materials without approval.
- Do not treat this as a termination-level issue; it is a process correction.

---

### 9. Insurance: Kovound Not an Additional Insured on Noutor's CGL

**Where:** Certificate of Insurance § 5.2 ("Additional Insured: Not evidenced"); Agreement § 16.3

**Issue:** The CGL policy does not name Kovound as an additional insured. If a third party (e.g., a hospital or patient) brings a claim that names both Kovound and Noutor, Kovound cannot look to Noutor's CGL for a direct defense. Kovound's recourse is contractual indemnity under the Agreement, which is subject to the liability cap and the product-claim indemnity issue in Item 5 above.

**Why it matters:** This is a secondary concern because the primary coverage for software-related claims is the TEO policy, not the CGL. However, for on-site incidents (e.g., a Noutor contractor injures someone at the Warsaw facility), the CGL would be the relevant policy, and Kovound as the host facility would likely be named. Additional insured status would provide a direct defense right.

**Recommended fix:**
- At the January 2027 renewal, request that Noutor add Kovound as an additional insured on the CGL policy for on-site operations at the Warsaw facility. This is a standard request and should not be commercially significant for Noutor.
- Confirm that the TEO policy's insuring agreement (§ 10.2(a)) is broad enough to cover claims where Kovound is the injured party (i.e., first-party-style coverage for Kovound's losses caused by Noutor's software error). If not, this reinforces the need to fix the DPA cap issue (Item 3).

---

### 10. Workers' Compensation: Part One Limited to Delaware

**Where:** Certificate of Insurance § 5.7, § 5.7.1

**Issue:** Statutory workers' compensation (Part One) covers only Delaware. Indiana is covered under Part Three (employer's liability) for employees who "travel to or perform services temporarily in Indiana." If Noutor assigns personnel to be based at or regularly working from the Warsaw facility (beyond temporary visits), those individuals may not have statutory Indiana workers' compensation coverage.

**Why it matters:** Low practical risk given that Noutor's support model is primarily remote (hosted environment) with periodic on-site visits. However, during implementation and hypercare, Noutor had personnel on-site for extended periods. If a Noutor contractor is injured at the Warsaw facility and is not covered by Indiana statutory workers' comp, the claim could fall on Kovound's premises liability or the gap in coverage.

**Recommended fix:**
- Confirm with Noutor that any personnel expected to be on-site at Warsaw for more than a brief visit are covered under Indiana workers' compensation (either through Noutor's Part Three or a separate Indiana policy).
- No amendment to the Agreement is needed; this is a confirmation item for the next insurance certificate.

---

## ISSUE TRACKING SUMMARY

| # | Issue | Priority | Document(s) | Action Owner | Target Date |
|---|---|---|---|---|---|
| 1 | Merger consent not obtained | **Critical** | Agreement § 15.2; Notice Letter ¶ 2.4 | GC (Marchetti) | Before Jan. 15, 2027 closing |
| 2 | Exclusivity overbroad vs. Term Sheet | **Critical** | Agreement § 4.4; Term Sheet § 10 | GC + COO | Negotiate with #1 |
| 3 | DPA cap overrides Security Incident carve-out | **Critical** | DPA § 9.1; Agreement §§ 11.3(b), 2.3(a) | GC | Negotiate with #1 |
| 4 | Order Form NY governing law conflict | High | Order Form § 7; Agreement § 17 | GC | Next amendment cycle |
| 5 | Product indemnity "regardless of software defect" | High | Agreement § 10.2(b) | GC + Risk Mgmt | Next amendment cycle |
| 6 | Source code escrow not evidenced | High | Agreement § 18.8 | GC + VP Mfg Systems | Immediate confirmation request |
| 7 | Claims-made insurance continuity | Moderate | Cert. of Ins. §§ 5.5–5.6; Agreement § 16.3 | Risk Mgmt | Jan. 2027 renewal |
| 8 | Press release content approval | Moderate | Agreement § 18.4; Press Release | GC + Corp Comm | Process correction |
| 9 | No additional insured on CGL | Moderate | Cert. of Ins. § 5.2 | Risk Mgmt | Jan. 2027 renewal |
| 10 | Workers' comp Indiana coverage | Moderate | Cert. of Ins. § 5.7 | Risk Mgmt | Confirm at next certificate |

---

## Suggested Next Steps

1. **This week:** Draft and send the consent request letter to Noutor (Issue 1), bundling the exclusivity conforming amendment (Issue 2) and the DPA cap fix (Issue 3) as conditions of consent. This gives Kovound leverage: Noutor wants the consent to avoid the termination risk it creates for itself (losing a $1.84M/year customer), and Kovound wants the fixes before the merger closes.

2. **Before January 15, 2027 closing:** Obtain Noutor's written consent. If Noutor is unresponsive or unreasonably withholds consent, escalate to Noutor's CEO (Hathaway) directly, referencing the commercial relationship and the press release's public commitment to the partnership.

3. **In parallel:** Send a short letter to Noutor requesting (a) confirmation of the source code escrow deposit (Issue 6) and (b) the January 2027 insurance certificates with the additional insured and retroactive date confirmations (Issues 7, 9, 10).

4. **Post-closing:** Once the merger is complete and Arbelon is Kovound's parent, circulate the exclusivity analysis (Issue 2) to Arbelon's legal and commercial teams so they understand the restriction on their other operating subsidiaries and can plan accordingly.