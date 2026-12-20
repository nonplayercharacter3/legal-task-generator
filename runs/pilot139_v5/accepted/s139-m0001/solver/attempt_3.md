# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Feiveirt Artisan Bakeries, Inc. – Software License Agreement with Valaith Software Systems, Inc.: Issue Identification for Proposed Acquisition by Pellmont Foods Holdings, LLC

---

## Summary

I have reviewed all six documents in the matter folder. I identify **twelve issues** that require attention before we advise the client on the deal. The two most urgent are (1) the Change of Control provision that gives Valaith a termination right upon closing, and (2) a Term Sheet representation that appears to be incorrect because it omits Valaith's consent as a required third-party consent. Both are deal-critical.

---

## Issue 1: Change of Control Triggers Termination Right – Deal-Critical

**Where:** Software License Agreement § 14.2; § 1.5 (definition of "Change of Control"); Acquisition Term Sheet § 2.1 (reverse triangular merger structure).

**What it says:** Section 14.2 provides that "A Change of Control of Customer shall be deemed an assignment of this Agreement for purposes of this Section 14. Any assignment by Customer, including any Change of Control of Customer, made without the prior written consent of Licensor shall be null and void, and Licensor may terminate this Agreement and all Order Forms upon written notice to Customer." Section 1.5 defines Change of Control to include "the acquisition, directly or indirectly, by any person, entity or group of persons acting in concert, of beneficial ownership of more than fifty percent (50%) of the outstanding voting securities of such party, whether by purchase, merger, consolidation, share exchange or otherwise."

**Why it matters:** The Term Sheet contemplates a reverse triangular merger in which Merger Sub merges into Feiveirt and Feiveirt survives as a wholly owned subsidiary of Pellmont (Term Sheet § 2.1). Even though the legal entity does not change, Pellmont will acquire 100% of Feiveirt's voting securities, squarely triggering the § 1.5(a) definition. Valaith would then have the right to terminate the entire agreement and all Order Forms upon written notice. The OvenPath Suite is production-critical: it handles allergen scaling, production planning, and label-data generation across four facilities. Loss of the software at closing would disrupt operations and create food-safety exposure.

**Recommended fix:** Before signing the Definitive Agreement, obtain Valaith's written consent to the Change of Control, or negotiate an amendment to § 14.2 that carves out reverse triangular mergers in which the target survives. At minimum, the Definitive Agreement should include a closing condition requiring delivery of Valaith's consent (or a waiver) and a covenant requiring Feiveirt to seek such consent between signing and closing. If Valaith refuses consent, the buyer should price in the cost and timeline of replacing the system (see Issue 10 on transition assistance).

---

## Issue 2: Term Sheet Omits Valaith Consent as Required Third-Party Consent

**Where:** Acquisition Term Sheet § 5.2(c) ("No Conflicts; Consents").

**What it says:** The Term Sheet provides that the Company will represent that "[n]o third-party consents are required in connection with the Transaction other than the consent of the Company's senior lender, Brandywine Commercial Bank, N.A., under the Company's Amended and Restated Credit Agreement."

**Why it matters:** As analyzed in Issue 1, Feiveirt's Change of Control requires Valaith's prior written consent under § 14.2 of the Software License Agreement. The Term Sheet's representation is therefore incorrect. If this language carries into the Definitive Agreement as a representation of the Company, it will be breached at closing (or at signing, depending on bring-down), giving the buyer a technical walk right or, more likely, creating a dispute over the disclosure schedule and the R&W insurance policy. It also signals to the buyer's underwriters that the Company's contract diligence was incomplete.

**Recommended fix:** Add Valaith Software Systems, Inc. to the list of third-party consents in § 5.2(c) of the Term Sheet (and the corresponding representation in the Definitive Agreement). Alternatively, if the parties intend to obtain consent before signing, note that in the disclosure schedule and add a closing condition for delivery of the consent.

---

## Issue 3: Order Form Redefines "Aggregated Data" to Include Recipe and Formulation Data – Business-Critical

**Where:** Order Form § 7.3 (redefined "Aggregated Data"); Software License Agreement § 1.2 (original definition); § 5.3 (Licensor's rights in Aggregated Data); § 2.3 (Order of Precedence).

**What it says:** The Agreement defines "Aggregated Data" (§ 1.2) as data that is (a) derived from Customer's use, (b) aggregated with other customers' data and de-identified, and (c) **excludes** "Customer's recipes, formulations, ingredient ratios, bake profiles, process parameters and any other Customer Formulation Data." The Order Form, however, redefines "Aggregated Data" (§ 7.3) as "all data and information derived from Customer's use of the Software, including system performance metrics, usage statistics, feature utilization rates, production-volume trends, **recipe formulations, ingredient ratios, bake profiles and yield data**, in each case **whether or not de-identified and whether or not combined with data from other Licensor customers**."

Under § 2.3 (Order of Precedence), the Order Form ranks second and the Agreement body ranks third. The Order Form's broader definition therefore controls.

Section 5.3 then grants Valaith ownership of Aggregated Data and the right to use it "for any lawful purpose, during and after the term of this Agreement, including to operate, maintain, analyze and improve the Software and Licensor's other products and services, to develop industry reports, and to develop and offer benchmarking features to Licensor's other customers." Critically, § 5.3 provides that "The obligations in Section 6 [Confidentiality] shall not apply to Licensor's use or disclosure of Aggregated Data in accordance with this Section 5.3."

**Why it matters:** Feiveirt is an artisan bakery. Its recipes, formulations, and process parameters are core trade secrets (confirmed by § 6.7, which extends confidentiality for trade secrets "for so long as such information remains a trade secret"). As drafted, Valaith can collect Feiveirt's recipe data through the Software, label it "Aggregated Data," and use or disclose it to competitors without breaching confidentiality. The de-identification requirement in the Agreement's definition has been stripped out by the Order Form. This is a material competitive risk that the buyer should not inherit silently.

**Recommended fix:** Negotiate an amendment to Order Form § 7.3 to conform to the Agreement's definition in § 1.2, or at minimum to exclude Customer Formulation Data (as defined in § 1.9) from the "Aggregated Data" definition. If Valaith resists, consider whether the buyer will accept this risk or whether it should be addressed in the Definitive Agreement as a specific indemnity or a condition to closing. Flag for the R&W insurance underwriter as well.

---

## Issue 4: Pending Allergen-Scaling Module Dispute – $120,000 Exposure

**Where:** Acquisition Term Sheet § 5.3(a); Order Form §§ 4.2, 4.5; Software License Agreement §§ 4.3, 4.4.

**What it says:** The Term Sheet discloses that Valaith made the Allergen-Scaling Module available for download on June 2, 2026. The Order Form sets a 30-day Acceptance Period (§ 4.2), which expired July 2, 2026. Feiveirt delivered its written rejection notice on July 20, 2026—18 days after the Acceptance Period lapsed. Under § 4.3 of the Agreement, failure to deliver a rejection notice within the Acceptance Period results in deemed acceptance. Order Form § 4.5 provides that the second $120,000 Implementation Fee installment "shall become invoiceable upon acceptance of the OvenPath Allergen-Scaling Module, whether such acceptance is actual or deemed."

Feiveirt "maintains that the module is nonconforming and continues to withhold" the $120,000. No legal proceeding has been commenced.

**Why it matters:** Valaith has a strong contractual argument that the module is deemed accepted and the $120,000 is now due. If Valaith invoices and Feiveirt (or post-closing, the surviving entity) does not pay, the amount becomes overdue, accruing interest at 1% per month (§ 11.3) and potentially triggering suspension of Support Services (§ 11.4). More importantly, the underlying dispute is about whether the allergen-scaling functions work correctly—a food-safety issue. If the module truly is defective, Feiveirt's allergen label data may be unreliable, creating regulatory and product-liability exposure that the buyer would inherit.

**Recommended fix:** (a) Require Feiveirt's management to provide a detailed technical assessment of the nonconformities and the business impact. (b) In the Definitive Agreement, address this as a specific indemnity under § 4.4(d) of the Term Sheet (matters identified in diligence and agreed by the parties), or include it in the disclosure schedule with a corresponding adjustment to the Working Capital Target. (c) If the buyer wants to resolve the dispute pre-closing, consider a condition to closing that the parties either (i) pay the $120,000 and pursue a warranty claim under § 8.2/8.4, or (ii) reach a settlement with Valaith. (d) Confirm whether Feiveirt has been using the module in live production (which would independently trigger deemed acceptance under § 4.3 and undermine any argument that the rejection was timely).

---

## Issue 5: Customer Indemnification Is Extraordinarily Broad – Contingent Liability

**Where:** Software License Agreement § 9.2.

**What it says:** Feiveirt must indemnify Valaith against "any claim, suit or proceeding brought by a third party arising out of or relating to Customer's use of the Software, Customer Data, or **any products manufactured, labeled, packaged, distributed or sold by or on behalf of Customer**, including any claim for personal injury, illness, death, property damage, product recall or violation of food safety or labeling laws."

**Why it matters:** This is not a standard software indemnity. It effectively makes Feiveirt the insurer of its entire product line against any claim that can be loosely connected to the software. If a consumer suffers an allergic reaction and the defense involves whether the OvenPath Allergen-Scaling Module correctly flagged the allergen in the recipe, Feiveirt must defend and indemnify Valaith. The scope is unlimited by the liability cap in § 10.1 because § 10.3(a) carves out "each party's obligations under Section 9" from the cap. This is a potentially uncapped contingent liability that transfers to the buyer at closing.

**Recommended fix:** In the Definitive Agreement, include this indemnity obligation in the disclosure schedule and consider a specific indemnity from the Sellers for pre-closing product claims that implicate the Software. Post-closing, the buyer should evaluate whether to negotiate a narrowing of § 9.2 with Valaith (e.g., limiting it to claims "to the extent caused by a defect in the Software") as part of the consent request under Issue 1.

---

## Issue 6: DPA Imposes Its Own Liability Cap, Undermining the Agreement's Carve-Out

**Where:** Data Processing Addendum § 9.1; Software License Agreement § 10.3(c); § 2.3 (Order of Precedence).

**What it says:** Agreement § 10.3(c) provides that the liability cap and consequential damages exclusion "shall not apply to... Licensor's breach of Section 7 (Data Security) or of the DPA." Read in isolation, this would make Valaith's liability for a data breach uncapped. However, DPA § 9.1 independently caps "Processor's total aggregate liability arising out of or relating to this DPA, including any Security Incident" at "the Fees paid by Controller under the Agreement in the twelve (12) months preceding the event giving rise to the claim." Under the Order of Precedence (§ 2.3), the DPA has first priority "with respect to matters within its scope." A liability cap in the DPA is squarely within its scope.

**Why it matters:** The practical cap for a data breach is 12 months of fees: $186,000 (license) + $37,200 (support) = **$223,200**. A single Security Incident involving employee and customer Personal Data (names, credentials, work records per DPA Annex A.5) could generate notification costs, credit-monitoring costs, forensic investigation costs, and regulatory penalties well in excess of $223,200. DPA § 7.5 requires Valaith to reimburse those costs, but § 9.1 caps the total recovery. The buyer should not assume the Agreement's uncapped language in § 10.3(c) provides meaningful protection.

**Recommended fix:** Negotiate an amendment to DPA § 9.1 to either (a) raise the cap to a fixed dollar amount (e.g., $2,000,000 or the Valaith E&O policy limit of $5,000,000), or (b) carve out Security Incident costs (notification, credit monitoring, forensics) from the cap, consistent with the detail in DPA § 7.5. At minimum, confirm that the Valaith E&O policy (which includes network security and privacy liability up to the full $5M limit per Cover Letter § 5.2.5) will respond to a breach claim and that Feiveirt/the buyer can look to the insurance for the excess.

---

## Issue 7: Technology E&O Policy Is Claims-Made with a Fixed Policy Period

**Where:** Insurance Certificate Cover Letter §§ 5.2.2, 5.2.8, 7.1; Software License Agreement § 13.1.

**What it says:** The Technology E&O policy (Meridian Specialty, Policy No. MSI-TEO-0558214) is written on a "claims-made and reported basis" (§ 5.2.2). The current policy period runs January 1, 2026 to January 1, 2027 (§ 7.1). Agreement § 13.1 requires Valaith to maintain the required coverage "during the term of this Agreement and for at least one (1) year thereafter." The initial License Term is three years (Order Form § 2.3), expiring March 15, 2029, so coverage must remain in force through at least March 15, 2030.

The cover letter states that Valaith "intends to keep it, or a successor policy with a retroactive date no later than January 1, 2015, in force continuously" and will purchase an extended reporting period if the policy is cancelled (§ 5.2.8). This is an expression of intent, not a contractual obligation.

**Why it matters:** If Valaith lets the policy lapse or is itself acquired and changes its insurance program, claims-made coverage for prior acts (including acts during the License Term) could disappear. The buyer would then have no insurance recourse for a software defect or data breach that manifests after the policy period. The contractual obligation in § 13.1 requires Valaith to maintain coverage, but the remedy for breach is a damages claim against Valaith—subject to the § 10.1 cap of $223,200—rather than a direct claim under the lapsed policy.

**Recommended fix:** (a) Request that Valaith confirm in writing, as part of the Change of Control consent process (Issue 1), that it will maintain the E&O policy (or a successor with the same or earlier retroactive date) for the full period required by § 13.1. (b) Consider requiring Valaith to provide an extended reporting period endorsement (e.g., 6 years) as a condition of consent. (c) Calendar the annual certificate delivery (Cover Letter § 7.3) and the January 1 renewal date for ongoing monitoring post-closing.

---

## Issue 8: Feiveirt Is Certificate Holder Only, Not Additional Insured

**Where:** Insurance Certificate Cover Letter § 6.1; Schedule 1.5.

**What it says:** The certificates name "Feiveirt Artisan Bakeries, Inc." as "certificate holder." The cover letter does not indicate that Feiveirt is named as an additional insured on any policy.

**Why it matters:** A certificate holder has the right to receive the certificate and be notified of cancellation, but no direct right to make a claim under the policy. If Valaith personnel cause property damage or bodily injury at a Feiveirt plant during on-site implementation or go-live support (Cover Letter § 5.1.5 confirms on-site work is covered), Feiveirt would need to pursue a third-party claim against Valaith rather than filing directly under Valaith's CGL policy. In a food manufacturing environment with ovens, dough lines, and high-temperature equipment, this is a meaningful gap.

**Recommended fix:** Request that Valaith endorse Feiveirt (and post-closing, the surviving entity) as an additional insured on the CGL and umbrella policies for on-site operations. This can be addressed in the same negotiation as the Change of Control consent.

---

## Issue 9: Split Governing Law and Jurisdiction (Delaware vs. New York)

**Where:** Software License Agreement §§ 15.1, 15.2; Data Processing Addendum §§ 12.1, 12.2; § 2.3 (Order of Precedence).

**What it says:** The Agreement is governed by Delaware law with exclusive jurisdiction in New Castle County, Delaware. The DPA is governed by New York law with exclusive jurisdiction in New York County, New York. Under § 2.3, the DPA has first priority "with respect to matters within its scope."

**Why it matters:** A Security Incident or data protection dispute would be litigated in New York under New York law, while a software warranty, indemnification, or fee dispute would be litigated in Delaware under Delaware law. If a single event (e.g., a data breach caused by a software defect) gives rise to both types of claims, the parties could face parallel or sequential proceedings in different forums under different substantive laws. This increases cost and creates the risk of inconsistent outcomes.

**Recommended fix:** This is difficult to fix post-signature without Valaith's agreement. As part of the Change of Control consent negotiation, request that the DPA's governing law and jurisdiction be conformed to Delaware. If Valaith refuses, the buyer should factor the added litigation complexity into its risk assessment and ensure its post-closing legal team has New York counsel on retainer for data protection matters.

---

## Issue 10: Transition Assistance May Be Insufficient for a Production-Critical System

**Where:** Software License Agreement § 12.6; Order Form § 3.7 (professional services rates); § 12.5(a) (uninstall within 30 days of termination).

**What it says:** If Valaith terminates upon the Change of Control (Issue 1), § 12.6 provides transition assistance for up to 90 days at Valaith's professional services rates ($160–$265/hour per Order Form § 3.7). Section 12.5(a) requires Feiveirt to cease use and uninstall within 30 days of termination.

**Why it matters:** Ninety days is likely insufficient to select, implement, and validate a replacement production-planning and allergen-scaling system across four facilities, particularly one that must meet FDA allergen labeling requirements. The 30-day uninstall deadline in § 12.5(a) is even shorter. The buyer would face a window of operational vulnerability in which the bakery cannot reliably plan production or verify allergen compliance.

**Recommended fix:** If Valaith consent is not obtained, negotiate (as a condition of consent or in a side letter) an extended transition period of at least 180 days, with the right to continue using the Software during that period at a pro-rated fee. Alternatively, require Feiveirt to begin evaluating alternative solutions pre-closing so that a parallel implementation can proceed immediately upon termination.

---

## Issue 11: Support Services Are Tied to Valaith's "Then-Current" Policy, Which It Can Unilaterally Update

**Where:** Software License Agreement § 8.6; Order Form § 6.4; Support Escalation Matrix §§ 1.1, 1.5.

**What it says:** Support Services are provided "in accordance with Licensor's then-current support services policy" (§ 8.6). The Escalation Matrix "forms part of Valaith's then-current support services policy" (Matrix § 1.1). Valaith "will update this Matrix when contacts, telephone numbers or internal routing change" (Matrix § 1.5). The only contractual constraint is that Valaith "shall not materially reduce the level of Support Services provided to Customer during any paid support term" (§ 8.6, last sentence).

**Why it matters:** "Materially" is undefined. Valaith could, for example, extend response times from 1 hour to 2 hours for Severity 1 issues, reduce the 24×7 coverage window, or eliminate the post-incident report requirement, and argue that none of these changes is "material." For a system that handles allergen-critical production scheduling, even small degradations in support responsiveness have outsized consequences.

**Recommended fix:** As part of the Change of Control consent negotiation, request that the current Escalation Matrix (Version 1.2, April 6, 2026) be attached to the Order Form as an exhibit and that § 8.6 be amended to provide that the support services policy in effect as of the Effective Date (as set forth in the attached Matrix) shall not be modified without Customer's written consent during the then-current License Term. At minimum, define "materially reduce" to include any increase in Severity 1 response time or any reduction in the 24×7 coverage window.

---

## Issue 12: Auto-Renewal and Fee Escalation Post-Closing

**Where:** Software License Agreement § 12.2; § 11.6; Order Form § 2.3.

**What it says:** The initial License Term is three years from March 16, 2026 (i.e., through March 15, 2029). Thereafter, the License Term "shall automatically renew for successive one-year periods unless either party gives the other written notice of non-renewal at least ninety (90) days before the end of the then-current License Term" (§ 12.2). Annual fees may increase by up to 5% per renewal (§ 11.6).

**Why it matters:** If the acquisition closes on the Target Closing Date of January 29, 2027, the buyer inherits a license that will auto-renew on March 16, 2029 unless it gives notice by December 15, 2028. The buyer may not want to be locked into this relationship (particularly given Issues 3 and 5), but may not have sufficient lead time to implement a replacement. The 5% annual escalator, while modest, compounds over multiple renewal terms.

**Recommended fix:** Calendar the December 15, 2028 non-renewal notice deadline immediately upon closing. Model the total cost of ownership through the end of the initial term and one or two renewal terms (including the 5% escalator) for the quality-of-earnings analysis. If the buyer intends to replace the system, begin vendor evaluation no later than Q3 2028 to allow adequate implementation time before the March 2029 deadline.

---

## Additional Observations (Lower Priority)

| # | Observation | Where | Note |
|---|---|---|---|
| A | Diagnostic telemetry flows to Valaith's support environment and sub-processors | Order Form § 7.2; DPA §§ 5.2, Annex C | Employee Personal Data (names, credentials, work records per DPA Annex A.5) is transmitted to Northgate Cloud Services (VA), Ticketline (TX), and SecureBridge (CO). Buyer should confirm these sub-processors are acceptable under its own vendor risk management policies. |
| B | Usage limits: 12 production lines, 75 named users | Order Form § 5.2 | If Pellmont integrates Feiveirt into a broader operational platform or adds lines, usage limits will be exceeded. Additional capacity costs are $9,800/line/year and $6,250 per 5 users/year (Order Form § 5.3). Model in the deal. |
| C | § 8.8 disclaimer: "Customer remains responsible for its food safety, allergen control and labeling compliance programs" | Agreement § 8.8 | Reinforces that even if the software fails, regulatory and product-liability risk stays with Feiveirt/the buyer. Relevant to the Allergen-Scaling Module dispute (Issue 4). |
| D | Insurance policies expire January 1, 2027—before the Target Closing Date of January 29, 2027 | Cover Letter § 7.1; Term Sheet § 6.1 | The renewal certificates should arrive within 15 business days after January 1 (Cover Letter § 7.3), i.e., by approximately January 22, 2027. Confirm receipt before closing. If the renewal is on different terms or with a different insurer, reassess. |

---

## Recommended Next Steps

1. **Immediately:** Flag Issue 2 (Term Sheet consent representation) to the deal team so it is corrected before the Term Sheet is finalized or relied upon in the Definitive Agreement.
2. **Before signing the Definitive Agreement:** Open a dialogue with Valaith (through Feiveirt's COO or legal department) to request Change of Control consent. Use the consent request as leverage to negotiate fixes for Issues 3, 5, 6, 7, 8, 11, and 10.
3. **In the Definitive Agreement:** Add Valaith consent as a closing condition; include the Allergen-Scaling Module dispute as a specific indemnity or escrow item; disclose the Aggregated Data issue in the disclosure schedule; and add a post-closing covenant to calendar the auto-renewal and insurance renewal dates.
4. **Post-closing (Day 1):** Confirm receipt of Valaith's January 2027 renewal insurance certificates; verify sub-processor list against buyer's vendor risk policies; calendar all key dates (renewal notice, insurance renewal, fee escalation).