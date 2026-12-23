# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Seibourt Battery Recovery, Inc. – Vapous Systems, LLC Software License Agreement: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **four critical issues**, **five significant issues**, and **four items requiring follow-up or that I cannot resolve from the documents alone**. The two most urgent matters are (1) Seibourt's line-reduction notice appears to be 16 days past the contractual deadline, and (2) Amendment No. 1 inadvertently removed Data Incidents from the exclusions to the liability cap.

---

## Critical Issues

### Issue 1: Line-Reduction Notice Is Late Under Order Form § 4.3

**Where:** Order Form § 4.3; Seibourt Notice Letter (June 1, 2026) §§ 2.2, 3.1, 4.1; Side Letter § 1.1.

**The problem.** Order Form § 4.3 provides that Licensee may reduce Licensed Lines "by written notice to Licensor delivered **no later than 60 days after the Go-Live Date**." The Side Letter (§ 1.1) confirms the Go-Live Date as **March 16, 2026**. Sixty days after March 16, 2026 is **May 15, 2026**. Seibourt's notice letter is dated and delivered **June 1, 2026**—77 days after Go-Live, i.e., 16 days past the deadline.

**Why it matters.** If Vapous treats the notice as ineffective, Seibourt remains contractually obligated to pay Line Subscription Fees for six (6) lines ($576,000/Contract Year; $144,000/quarter) rather than four (4) lines ($384,000/Contract Year; $96,000/quarter). The delta is $192,000 per Contract Year. Section 15.9 of the License Agreement provides that no waiver is effective unless in writing, so Vapous is not deemed to have waived the deadline by accepting the notice or by failing to object promptly.

**Recommended fix.**
1. Immediately write to Vapous (copy Daniel Okafor) acknowledging the timing issue and requesting Vapous's written confirmation that it accepts the reduction as of July 1, 2026, or alternatively its written waiver of the 60-day deadline under § 15.9.
2. If Vapous resists, negotiate a commercial compromise (e.g., Seibourt pays the two removed lines for the period from May 16 through June 30, 2026, in exchange for Vapous's written acceptance of the reduction from July 1).
3. Do not rely on the notice being "duly given" (Notice Letter § 3.4) without Vapous's written confirmation (requested in Notice Letter § 13.1). Track the 10-business-day response window.

---

### Issue 2: Amendment No. 1 Removed "Data Incident" from the Liability Cap Exclusions

**Where:** License Agreement § 11.3 (original); Amendment No. 1 § 2.1 (replacement).

**The problem.** Original § 11.3 excluded from the liability cap and indirect-damages waiver: (a) indemnification obligations, (b) gross negligence/fraud/wilful misconduct, and **(c) any Data Incident**. Amendment No. 1 § 2.1 replaces § 11.3 in its entirety with: (a) indemnification obligations, (b) gross negligence/fraud/wilful misconduct, and **(c) Licensor's liability for IP infringement**. The Data Incident exclusion is gone.

Amendment No. 1, Recital B states the purpose is to "**expand** the exclusions…so that they **also extend** to claims of infringement of third-party intellectual property." The word "also" indicates the parties intended to add IP infringement without removing the existing Data Incident exclusion. The drafting error is the use of a full replacement rather than an insertion of a new sub-paragraph (d).

**Why it matters.** A Data Incident is defined (License Agreement § 1.1) to include unauthorized access to, or corruption, loss or destruction of, Licensee Data, **including Chain-of-Custody Records**. Seibourt relies on those records to meet obligations to customers, OEMs, and regulators (License Agreement § 6.7; Order Form § 10.1). A Data Incident that corrupts or destroys chain-of-custody data could trigger regulatory penalties, customer claims, and operational disruption with consequences far exceeding 12 months' fees (the cap under § 11.2). Currently, Seibourt's recovery for such an incident is capped at the fees paid in the preceding 12 months—approximately $576,000 (or $384,000 post-reduction)—regardless of actual loss.

This cap also flows through to the Parent Guaranty via § 2.5 ("Any limitation or exclusion of liability in the Agreement that applies to the Licensor applies to the Guarantor on the same terms"), so the guarantor's exposure is equally limited.

**Recommended fix.**
1. Raise this with Vapous immediately as a drafting error inconsistent with the stated intent in Recital B. Request an Amendment No. 2 (or a corrected restatement of Amendment No. 1 § 2.1) that restores "any Data Incident" as a separate exclusion (e.g., new sub-paragraph (d)) alongside the IP infringement exclusion.
2. In the interim, document Seibourt's position that the original § 11.3(c) was not intended to be deleted, citing Recital B.
3. If Vapous resists, consider whether the insurance program (tech E&O/cyber, $5M limit) provides adequate backstop, and whether a super-cap or uncapped treatment for Data Incidents involving Chain-of-Custody Records is negotiable.

---

## Significant Issues

### Issue 3: Exclusivity Restriction Applies to All Covered Facilities Worldwide

**Where:** License Agreement § 2.4; Order Form § 1.1 (definition of "Covered Facility").

**The problem.** Section 2.4 prohibits Seibourt from "directly or through any Affiliate or third party, licens[ing], deploy[ing] or us[ing] any Competing Product at **any Covered Facility**." The Order Form defines "Covered Facility" as "each battery recycling, black mass production, hydrometallurgical refining or materials recovery facility **owned, operated or managed by Licensee or any of its Affiliates anywhere in the world**, as such facilities exist from time to time during the Term."

**Why it matters.** The license is for six lines at one facility in Sparks, Nevada, but the exclusivity restriction extends to every facility Seibourt or its Affiliates own, operate, or manage globally for the entire Term (initial 36 months plus automatic 36-month renewals). If Seibourt opens a new facility, acquires another recycler, or has an Affiliate operating a competing process, it cannot deploy an alternative chain-of-custody or process-control platform there without breaching the License Agreement. This could constrain M&A activity, joint ventures, or expansion into new geographies.

**Recommended fix.**
1. Negotiate a narrowing of § 2.4 to the Deployment Site only, or to facilities where the Software is actually deployed (i.e., the Deployment Site plus any Additional Facility under Order Form § 5).
2. If Vapous insists on a broader restriction, seek a carve-out for facilities in jurisdictions where the Software is not available or where local law requires a different solution, and a termination right if Vapous fails to make the Software available at a new Seibourt facility within a reasonable period.
3. Flag this to Seibourt's corporate development team so they are aware of the constraint before pursuing any acquisition or new facility.

---

### Issue 4: Automatic Renewal at Uncapped "Then-Current List Prices"

**Where:** License Agreement § 3.2.

**The problem.** The agreement auto-renews for successive 36-month terms unless either party gives 180 days' notice of non-renewal. Renewal-term fees are "Licensor's **then-current list prices**…in effect at the commencement of that Renewal Term." There is no cap, no collar, and no most-favored-customer provision.

**Why it matters.** For a mission-critical system embedded in regulatory compliance, Seibourt is in a weak negotiating position at the renewal notice deadline (180 days before term expiry). Vapous could increase list prices substantially (e.g., 30–50%) and Seibourt would face the choice of paying the increase or initiating a costly and operationally risky transition. The 180-day notice window also means Seibourt must calendar this deadline well in advance (first renewal notice due approximately 180 days before February 2, 2029, i.e., by approximately August 6, 2028).

**Recommended fix.**
1. At the next amendment opportunity (e.g., when raising Issue 2), negotiate a renewal price cap (e.g., not to exceed the then-current fees plus the lesser of 5% or CPI).
2. Internally, calendar the non-renewal notice deadline (180 days before each term expiry) with a 24-month lead-time alert so Seibourt has time to evaluate alternatives.
3. Consider negotiating a right to terminate at the end of the Initial Term without penalty if renewal prices exceed a stated threshold.

---

### Issue 5: Source Code Escrow Covers Only On-Premises Components

**Where:** License Agreement § 15.8; Amendment No. 1 § 6.2; Order Form § 11.1; License Agreement Exhibit A § A.5.

**The problem.** The escrow (requested under § 15.8 and confirmed in Amendment § 6) covers "the source code for the **on-premises components** of the Software." It does not cover the hosted components, the Hosted Environment architecture, or the database schema. All Licensee Data, including the full historical Chain-of-Custody Records (including the 211,900 migrated legacy records per Side Letter § 5.2), resides in the Hosted Environment (Order Form § 11.4: storage included in Line Subscription Fees).

**Why it matters.** If Vapous becomes insolvent or the Hosted Environment is permanently lost, Seibourt can compile and run the on-premises components from escrow, but it would lose access to the hosted database containing historical records, reports, and the full audit trail. The 90-day export window in § 6.10 is useful only if Seibourt can still access the system during that window. In a bankruptcy scenario, the automatic stay and the practical unavailability of the hosted environment could mean Seibourt never gets its data out.

**Recommended fix.**
1. Request that the escrow deposit be expanded to include: (a) the database schema and migration scripts for the Hosted Environment; (b) the API documentation and interface specifications for the hosted components; and (c) a "break-the-glass" data export that Seibourt can trigger upon a Vapous insolvency event, independent of the 90-day post-termination window.
2. As a practical matter, institute a policy of regular (e.g., monthly) full data exports from the Hosted Environment to Seibourt's own storage, so that a local copy of all Chain-of-Custody Records always exists outside Vapous's control.
3. Confirm that the escrow agreement has actually been executed (see Issue 9 below).

---

### Issue 6: Technology E&O / Cyber Policy Is Claims-Made

**Where:** Insurance Certificate Cover Letter § 5.1; License Agreement § 12.1(b).

**The problem.** The $5M technology E&O and network security/privacy liability policy (Meridian Specialty, policy MSI-TEO-2260183) is written on a **claims-made and reported** basis. The current policy period runs January 1, 2026 to January 1, 2027. A claim must be both made **and reported** to the insurer during the policy period to be covered.

**Why it matters.** If a Data Incident occurs in December 2026 but the third-party claim is not made until February 2027 (after the policy expires), coverage could be denied unless (a) the incident was reported to the insurer before January 1, 2027 as a "circumstance," or (b) the renewal policy carries forward the same retroactive date and the claim is made during the new policy period. The retroactive date (January 1, 2019) is preserved at renewal (Cover Letter § 5.5), which helps, but the claim must still be made during a policy period.

Additionally, because the Amendment removed Data Incidents from the liability cap exclusions (Issue 2), Seibourt's contractual recovery is capped at 12 months' fees. The insurance is therefore the primary source of recovery for a large Data Incident. If the claims-made structure creates a coverage gap, Seibourt's protection is materially weakened.

**Recommended fix.**
1. Confirm with Vapous (or its broker, Calloway Brennan) that the policy includes a "prior acts" or "extended reporting" provision, or that the renewal will be on the same claims-made form with the retroactive date preserved (the Cover Letter § 5.5 indicates this has been the case since 2019).
2. Implement an internal protocol: any suspected Data Incident must be reported to Vapous (triggering its obligation under § 6.6) **and** flagged to Vapous's insurer within the policy period. Seibourt should request confirmation from Vapous that it has reported the circumstance to its carrier.
3. When renewal certificates are due (January 1, 2027), verify that the new policy maintains the same or better limits, the same retroactive date, and claims-made form with no gap.

---

### Issue 7: Parent Guarantor's Liability Is Subject to the Same Cap as Licensor

**Where:** Parent Guaranty § 2.5; License Agreement § 11.2; Amendment No. 1 § 2.1.

**The problem.** Guaranty § 2.5 states: "Any limitation or exclusion of liability in the Agreement that applies to the Licensor applies to the Guarantor on the same terms." Because the Amendment removed Data Incidents from the § 11.3 exclusions, the Guarantor's exposure for a Data Incident is also capped at 12 months' fees.

**Why it matters.** The purpose of the parent guaranty (License Agreement § 15.3) is to provide Seibourt with a credit-worthy backstop if Vapous Systems, LLC (a subsidiary) cannot perform. If the most likely scenario for a large loss—a Data Incident affecting Chain-of-Custody Records—is subject to the same low cap, the guaranty provides limited additional protection for that scenario. The guaranty is most valuable for payment defaults and service failures, less so for data incidents.

**Recommended fix.**
1. This is addressed by fixing Issue 2 (restoring Data Incident to the § 11.3 exclusions). Once the cap no longer applies to Data Incidents, the guaranty will backstop uncapped Data Incident liability.
2. Separately, consider requesting that the Guaranty include a "carve-up" provision stating that the Guarantor's liability for Data Incidents is not subject to the § 11.2 cap, even if the underlying Agreement is amended to cap such claims.

---

## Items Requiring Follow-Up / Cannot Be Resolved from the Documents Alone

### Item 8: Amendment No. 1 Effective Date Unknown

**Where:** Amendment No. 1 § 1.2 (definition of "Amendment Effective Date"); signature blocks (blank in the document).

**The issue.** The Amendment Effective Date is "the date on which this Amendment has been signed by authorized representatives of both Parties, being the later of the dates set out beneath the Parties' signatures." The signature blocks in the document provided to me are blank. Without the executed copy, I cannot determine:
- When the 120-day deadline for the Battery Traceability Data Set (Amendment § 3.4) starts and ends;
- When the 15-business-day deadline for the WMS project plan (Amendment § 4.3) started;
- When the 45-day deadline for the source code escrow agreement (Amendment § 6.2) started and ended.

**Action.** Obtain the fully executed Amendment No. 1 with signature dates. Calendar all resulting deadlines.

---

### Item 9: Source Code Escrow – No Evidence of Completion

**Where:** Amendment No. 1 § 6.2 (45 days for escrow agreement; 30 days for initial deposit); License Agreement § 15.8.

**The issue.** There is no document in the folder evidencing that the three-party escrow agreement was signed or that the initial deposit was made. If the Amendment was signed in, say, April 2026, the escrow agreement was due by approximately May/June 2026 and the deposit by approximately June/July 2026.

**Action.** Confirm with Seibourt's project manager (Marisa Lenhart) whether the escrow agreement has been executed and the deposit made. If not, send a reminder to Vapous citing Amendment § 6.2 and the right to verify under § 6.3.

---

### Item 10: Battery Traceability Data Set and WMS Integration – Status Unknown

**Where:** Amendment No. 1 §§ 3.4, 4.2–4.3.

**The issue.** The Amendment requires (a) the Battery Traceability Data Set functionality within 120 days of the Amendment Effective Date, with a test version 30 days before production release; and (b) a WMS project plan within 15 business days of the Amendment Effective Date. Without the Amendment Effective Date (Item 8), I cannot determine whether these deadlines have passed. No document in the folder confirms delivery of either.

**Action.** Once the Amendment Effective Date is confirmed, calculate the deadlines. If they have passed, request status updates from Vapous. The Battery Traceability Data Set is important for Seibourt's customer-facing supply chain due diligence (Order Form § 10.1(d); Amendment § 3.1(f)).

---

### Item 11: Nevada Sales Tax Exemption Certificate

**Where:** Order Form § 6.5; Remittance Instructions Letter § 9.2.

**The issue.** Order Form § 6.5 requires Seibourt to provide a Nevada sales tax exemption certificate "before the first invoice is issued." The first quarterly Line Subscription Fee invoice was issued on the Effective Date (February 2, 2026) per Order Form § 7.2. The Remittance Letter (February 4, 2026) reiterates the requirement. There is no document in the folder confirming the certificate was provided.

**Why it matters.** If the certificate was not provided before the first invoice, Vapous may have charged Nevada sales/use tax on the software fees. Software tax treatment in Nevada can be complex (preloaded vs. custom software). An incorrect tax charge would overstate Seibourt's invoice amounts.

**Action.** Confirm with Seibourt's Accounts Payable team whether the exemption certificate was submitted and whether any tax was charged on the February 2026 invoice. If tax was charged in error, request a credit note per Remittance Letter § 9.2.

---

## Additional Observations (Lower Priority)

### Observation A: Side Letter Countersignature

**Where:** Side Letter § 12.6; signature block.

The Side Letter asks Seibourt to countersign to confirm the Go-Live Date. The signature block for Seibourt appears blank in the document provided. However, the Go-Live Date is referenced as a fait accompli in the Amendment No. 1 Recital C ("Since the Software has entered production use at the Deployment Site") and in the Notice Letter. The practical risk is low, but for strict contract hygiene, Seibourt should ensure a countersigned copy is in the file.

### Observation B: Acceptance Testing Observations – No Confirmation of Resolution

**Where:** Side Letter §§ 3.1–3.3.

Three observations (OBS-01 through OBS-03) were identified during acceptance testing, with a target correction date of "Next maintenance release, expected April 10, 2026." There is no document confirming the maintenance release was delivered or the observations resolved. OBS-01 (genealogy truncation for lots with >40 inbound lots) is operationally relevant to chain-of-custody tracing.

**Action.** Confirm with Marisa Lenhart whether the April 10, 2026 maintenance release was delivered and the observations closed. If not, raise as a support ticket.

### Observation C: DPA Covers Only US State Law

**Where:** DPA § 1.1 (definition of "Data Protection Laws"); DPA § 11.1–11.2.

The DPA is limited to US state data protection laws and restricts data to US data centers with no remote access from outside the US. If Seibourt's operations or its customers' requirements ever involve non-US data protection regimes (e.g., a customer in the EU requesting data subject access to information about its employees whose data is in the System), the current DPA provides no framework. This is a forward-looking risk, not a current breach.

### Observation D: Service Credits Calculated on Reduced Fees

**Where:** Seibourt Notice Letter § 4.6; License Agreement Exhibit A § A.6.

The Notice Letter states that service credits will be calculated by reference to monthly Fees as adjusted (i.e., on four lines). This is correct under the Order Form's fee structure, but it means the dollar value of service credits decreases proportionally with the line reduction. Not an error, but worth noting for Seibourt's internal risk assessment.

---

## Recommended Next Steps (Priority Order)

| Priority | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Write to Vapous re: late reduction notice; request written acceptance or waiver | Seibourt CLO (Helena Varga) | Immediately |
| 2 | Write to Vapous re: Amendment § 11.3 drafting error (Data Incident exclusion); request Amendment No. 2 | Seibourt CLO | Immediately |
| 3 | Obtain executed Amendment No. 1 with signature dates; calendar all deadlines | Seibourt project manager | This week |
| 4 | Confirm escrow agreement status; if not executed, demand performance | Seibourt project manager | This week |
| 5 | Confirm Nevada tax exemption certificate was submitted; request credit note if tax was erroneously charged | Seibourt AP | This week |
| 6 | Confirm resolution of OBS-01/02/03 | Seibourt project manager | This week |
| 7 | Implement monthly full data export from Hosted Environment to Seibourt storage | Seibourt IT | Within 30 days |
| 8 | Calendar renewal non-renewal notice deadline (~August 2028) and insurance renewal (January 2027) | Seibourt CLO / risk manager | Now |
| 9 | Raise exclusivity scope (Issue 3) and renewal pricing cap (Issue 4) in next amendment negotiation | Seibourt CLO | Next amendment cycle |