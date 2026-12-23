# MEMORANDUM

**TO:** Partner
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Trouvaix Auto Exchange, LLC – Review of Stamind Vehicle Services Agreement Package: Identified Issues and Recommended Fixes

---

## Issue 1: Termination Notice Likely Outside the Contractual Deadline

**Where:** Service Level Schedule § 4.2; Trouvaix Notice Letter (Sept. 15, 2026) §§ 1.4, 2.1–2.2

**The Problem.** Section 4.2 of the Service Level Schedule provides that Trouvaix "may terminate the affected SOW for a Chronic SLA Failure **only** by written notice delivered **within forty-five (45) days after the end of the Measurement Quarter** in which the Chronic SLA Failure occurred," and that "[i]f not exercised in time, the right to terminate for that Chronic SLA Failure **lapses**."

The Chronic SLA Failure occurred in the Measurement Quarter ending June 30, 2026 (April–June 2026). Forty-five days after June 30, 2026 is **August 14, 2026**. The termination notice is dated and delivered **September 15, 2026**—61 days after the deadline.

**Why It Matters.** If the right has "lapsed" as the Schedule states, the termination is ineffective. Stamind could argue that SOW No. 1 remains in force, that Trouvaix is in breach for failing to pay fees after the purported Termination Effective Date (December 31, 2026), and that the Transition Period provisions do not apply. This would put Trouvaix in the position of either (a) continuing to pay the $186,500 Monthly Service Fee and all reconditioning and title fees, or (b) facing a counterclaim for wrongful termination.

**Recommended Fix.**

1. Immediately assess whether Stamind has acknowledged or accepted the termination (the letter requests a countersigned acknowledgment within five Business Days, § 12.4). If Stamind has performed consistently with the termination (e.g., begun wind-down, reduced staffing at Allentown), argue waiver or estoppel under MSA § 17.7 (which requires a written waiver—so this argument is weaker) or under general contract principles.
2. If Stamind disputes, evaluate whether an alternative termination ground exists: MSA § 12.3 (material breach with 30-day cure period). The chronic understaffing at Allentown (averaging fewer than four inspectors against a contractual minimum of five, per the termination letter § 4.3 and SOW No. 1 Attachment A) constitutes a continuing material breach of SOW No. 1 § 5.2 and MSA § 6.1. A new cure notice under § 12.3, dated now, would restart the 30-day cure clock and provide an independent, timely termination right.
3. In any event, continue to treat the termination as effective for operational planning purposes, but do not cease paying undisputed fees for services actually rendered through December 31, 2026, to avoid creating a payment-default argument for Stamind.
4. Seek a ratification or confirmation agreement from Stamind that the September 15 notice is accepted as valid, or that the parties agree the termination is effective as stated.

---

## Issue 2: Uncapped Indemnity for Title Claims, Including Stamind's Own Negligence

**Where:** Side Letter (Title Processing) ¶¶ 3.1, 3.3; MSA § 10.2; MSA § 2.3 (Order of Precedence)

**The Problem.** Side Letter ¶ 3.1 provides:

> "Trouvaix shall defend, indemnify and hold harmless the Stamind Indemnitees from and against **all Losses arising from Title Claims, including Losses caused by Stamind's negligence**."

Side Letter ¶ 3.3 then provides:

> "Sections 10.1 and 10.2 of the Agreement **shall not apply** to Trouvaix's obligations under this Paragraph 3."

Because the Side Letter ranks first in the order of precedence (MSA § 2.3(a)), it expressly overrides the MSA's consequential-damages exclusion (§ 10.1) and the 12-month-fees liability cap (§ 10.2). The net effect is that Trouvaix bears **unlimited** financial exposure for any Title Claim—even one caused entirely by Stamind's own error in preparing a payoff request, misreading a title brand, or submitting an incorrect form to a DMV.

**Why It Matters.** Title processing covers every vehicle sold at all three auction sites. A single systemic error (e.g., a misconfigured ELT submission that results in hundreds of defective titles, or a failure to disclose a lien that leads to a buyer's foreclosure claim) could generate seven- or eight-figure losses. Trouvaix has no contractual ceiling on its exposure, and the Parent Guaranty (which covers Stamind's obligations to Trouvaix, not Trouvaix's obligations to Stamind) provides no offset.

**Recommended Fix.**

1. Negotiate a revised Side Letter (or a new side letter) that (a) limits Trouvaix's Title Claim indemnity to claims **not** caused by Stamind's negligence, gross negligence, or willful misconduct; and (b) subjects Trouvaix's indemnity to a cap (e.g., the greater of $5 million or 12 months of title processing fees).
2. In the interim, ensure that Trouvaix's title managers perform an independent review of a sample of Stamind's payoff requests and DMV submissions before remitting funds or releasing titles, to reduce the probability of Stamind-error claims.
3. Confirm that the Commercial Crime policy (Certificate of Insurance § 5.2, Policy TIC-CR-7720461-05) and the Technology E&O/Cyber policy (Policy SSI-TEC-0615528-02) would respond to a Title Claim arising from Stamind's error. The E&O policy includes "technology and professional errors and omissions" (Certificate § 5.8(b)(i)), which should cover title processing errors, but the $100,000 retention (Certificate § 5.2) means the first $100K of any claim is Stamind's, not Trouvaix's.

---

## Issue 3: "Security Incident" Definition Is Unusually Narrow

**Where:** Quality Agreement § 1.4; MSA § 10.3(c); MSA § 8.7–8.8; SOW No. 1 § 3.4, § 6.2

**The Problem.** Quality Agreement § 1.4 defines "Security Incident" as:

> "any **unauthorized acquisition** of Customer Data from the **production servers** of the **Stamind Auction Platform** at **Stamind's Secaucus, New Jersey data center**."

This definition excludes, at minimum:
- **Unauthorized access, use, or disclosure** (only "acquisition" is covered);
- **Data held by Northvale Cloud Services, Inc.** (the subcontractor that hosts Field Tablet images and data under SOW No. 1 § 3.4 and § 6.2);
- **Data on Field Tablets** before successful transmission;
- **Data in any other Stamind system or location** (development, test, backup, or other data centers);
- **Data held by any other subcontractor** (Keystone Dent Works, Capital Region Glass & Trim).

**Why It Matters.** MSA § 10.3(c) carves "Losses arising from a Security Incident" out of the liability cap. If a breach at Northvale or on a Field Tablet does not qualify as a "Security Incident," the cap applies, and Trouvaix's recovery is limited to 12 months of fees. The 24-hour notification obligation (Quality Agreement § 8.2), the incident response procedures (§ 8.4), and the root-cause reporting requirement all key off the same narrow definition. In practical terms, a ransomware attack on the Northvale environment—where all inspection photos, VIN data, Consignor driver's license images, and Title Document images are stored—would trigger none of the contractual incident-response machinery.

**Recommended Fix.**

1. Amend Quality Agreement § 1.4 to define "Security Incident" as any unauthorized or unlawful access, acquisition, use, disclosure, alteration, destruction, or loss of Customer Data, regardless of the system, location, or subcontractor involved. Align the definition with the broader "Security Incident" or "Personal Information Breach" concepts in MSA § 8.7–8.8.
2. Require that Northvale Cloud Services, Inc. (and any future hosting provider) be bound by the same incident-response obligations as Stamind, with flow-down terms no less protective than Quality Agreement § 8.
3. Confirm that the Technology E&O/Cyber policy (Certificate § 5.8) covers breaches at Northvale and on Field Tablets. The policy includes "network security liability" and "privacy liability" for "personal information and third-party confidential information in the care, custody or control of the Named Insured **or of a service provider acting on its behalf**" (Certificate § 5.8(b)(iii)), which should cover Northvale. However, the $100,000 per-claim retention means Trouvaix bears the first $100K of any cyber loss.

---

## Issue 4: Change of Control of Trouvaix Lacks Express Stamind Consent

**Where:** MSA §§ 1.1 (Permitted Transferee, Change of Control), 15.1, 15.2, 15.3; Amendment No. 1, Recital B, § 2.1

**The Problem.** MSA § 15.2 provides that a Change of Control "shall be deemed an assignment of this Agreement by that party for purposes of Section 15.1." Section 15.1 permits assignment without consent only to a "Permitted Transferee." For Trouvaix, a Permitted Transferee is limited to "any **wholly owned subsidiary** of Trouvaix."

Amendment No. 1, Recital B, discloses that Trouvaix Holdings Corp. (Trouvaix's sole member) has agreed to sell 100% of Trouvaix to **Dellacort Remarketing Partners, L.P.**, with closing expected on or about January 15, 2027. Dellacort is not a wholly owned subsidiary of Trouvaix; it is the acquirer of Trouvaix itself. Therefore, the Change of Control requires Stamind's consent under § 15.1.

Section 15.2 further requires that consent be "effective only if given in a writing **signed by an authorized officer** of the consenting party that **expressly states that it constitutes such consent**."

Amendment No. 1 § 2.1 states only that "Stamind **acknowledges** that Trouvaix has informed it of the Transaction." An acknowledgment is not an express consent. If the Transaction closes without a separate instrument meeting the § 15.2 standard, the assignment is void under § 15.3 and constitutes a material breach entitling Stamind to terminate the MSA and all SOWs immediately.

**Why It Matters.** If the MSA is voidable at Stamind's election post-closing, Stamind could walk away from its remaining obligations (including Transition Period services at Newark and Albany through March 31, 2027) or assert a breach claim. More critically, Dellacort as the new owner of Trouvaix would not have a valid contractual relationship with Stamind.

**Recommended Fix.**

1. Before the Dellacort closing (expected January 15, 2027), obtain a separate written instrument from an authorized officer of Stamind that expressly states it constitutes consent to the Change of Control and the resulting deemed assignment under MSA §§ 15.1–15.2.
2. Alternatively, negotiate an Amendment No. 2 that (a) expressly consents to the Transaction, (b) updates the Permitted Transferee definition to include Dellacort and its Affiliates, and (c) confirms that the MSA and all SOWs remain in full force post-closing.
3. Ensure the consent instrument is delivered **before** closing, not after, to avoid a gap in contractual authority.

---

## Issue 5: Insurance Coverage Gap During the Transition Period

**Where:** MSA § 13.1; Certificate of Insurance §§ 5.2, 6.1; Termination Letter § 6.1(a)

**The Problem.** The Certificate of Insurance (issued January 27, 2026) shows all policies expiring **February 1, 2027**. The Termination Letter requests a Transition Period at Newark and Albany through **March 31, 2027**. MSA § 13.1 requires Stamind to maintain the specified insurance "Throughout the Term **and any Transition Period**."

There is a **two-month gap** (February 1 – March 31, 2027) during which the Transition Period is in effect but no certificate evidences required coverage.

**Why It Matters.** If a Vehicle is damaged in Stamind's care during the Transition Period and the garagekeepers policy has lapsed, Trouvaix's recovery is limited to Stamind's (or the Parent Guarantor's) general assets, subject to the MSA liability cap. The same applies to a cyber incident, a bodily injury claim, or a crime loss during the gap.

**Recommended Fix.**

1. Require Stamind to deliver a renewed Certificate of Insurance (or a binder) evidencing continuous coverage through at least March 31, 2027, no later than January 15, 2027.
2. Make the Transition Period fee payments (see Termination Letter § 6.2) conditional on receipt of the renewed certificate, or include a provision in the transition plan (required within 15 Business Days of the termination letter, § 6.3) that addresses insurance continuity.
3. If Stamind cannot evidence coverage, Trouvaix should consider shortening the Transition Period or requiring Stamind to post a letter of credit for the uninsured exposure.

---

## Issue 6: Asymmetric Assignment and Change-of-Control Rights

**Where:** MSA § 1.1 (Permitted Transferee), § 15.1

**The Problem.** The "Permitted Transferee" definition is markedly asymmetric:

| Party | Permitted Transferee |
|---|---|
| Trouvaix | Any **wholly owned subsidiary** of Trouvaix |
| Stamind | Any **Affiliate** of Stamind, **or any Person that acquires all or any part of the assets** of Stamind |

Stamind can assign the MSA to a sister company in which it holds a minority stake, or to a buyer of a portion of its assets (potentially a shell entity with no operational capability), on notice alone. Trouvaix cannot even assign to a parent or to an entity in a joint venture.

**Why It Matters.** If Stamind is acquired or restructured, the new entity performing Trouvaix's critical auction-site operations may have weaker financials, different security controls, or competing customer relationships. Trouvaix has no consent right over such a transfer.

**Recommended Fix.**

1. In any renegotiation (e.g., the consent instrument for Issue 4), seek to amend the Permitted Transferee definition so that Stamind's permitted transferees are limited to (a) its parent (Stamind Holdings Group, Inc.) and (b) any successor that assumes the Parent Guaranty in a form and substance reasonably satisfactory to Trouvaix.
2. Add a requirement that any Permitted Transferee of Stamind maintain insurance, security, and personnel standards no less protective than those in the MSA, Service Level Schedule, and Quality Agreement.

---

## Issue 7: Parent Guaranty Is Subject to the MSA Liability Cap

**Where:** Parent Guaranty § 2.4; MSA §§ 10.1, 10.2, 10.3

**The Problem.** Parent Guaranty § 2.4 states:

> "The Guarantor is entitled to the benefit of **every limitation, exclusion and defense available to Stamind** under the express terms of the Transaction Documents, **including Section 10 of the Agreement**."

This means Stamind Holdings Group, Inc.'s liability as guarantor is capped at 12 months of fees (approximately $2.24 million based on the $186,500 Monthly Service Fee plus reconditioning and title fees), subject only to the § 10.3 carve-outs (Stamind's indemnity obligations under §§ 11.1(a)–(b) and 11.2(a); gross negligence/fraud/willful misconduct; Security Incident losses; fee payment).

**Why It Matters.** The practical value of the Parent Guaranty is significantly less than it appears. For a claim arising from, say, a Vehicle damaged in Stamind's care (not covered by the § 10.3 carve-outs unless gross negligence is shown), Trouvaix's maximum recovery from both Stamind and its parent is 12 months of fees. For a data breach that does not meet the narrow "Security Incident" definition (see Issue 3), the cap also applies. The guaranty is most valuable for the § 10.3(a) indemnity carve-outs and for gross negligence/willful misconduct, but those are fact-specific and hard to prove.

**Recommended Fix.**

1. In any renegotiation, seek to amend Parent Guaranty § 2.4 to exclude the § 10.2 cap from the limitations the Guarantor can invoke, or to set a separate, higher cap for the Guarantor (e.g., 24 months of fees or a fixed dollar amount).
2. At minimum, confirm that the § 10.3(c) carve-out for Security Incident losses is as broad as possible (tied to the fix in Issue 3) so that data-breach losses are uncapped and the Guarantor cannot invoke the cap for them.
3. Monitor the Guarantor's financial covenants (Parent Guaranty § 9.1: annual audited financials within 120 days; quarterly within 60 days). Request the most recent deliverables and assess whether Stamind Holdings Group remains a creditworthy backstop.

---

## Issue 8: Garagekeepers Deductible Creates a First-Loss Exposure

**Where:** MSA § 13.1(c); Certificate of Insurance § 5.2 (Garagekeepers row), § 5.5(e)

**The Problem.** The MSA requires garagekeepers legal liability insurance with limits of not less than $2,000,000 per location but is silent on deductibles. The Certificate shows a **$2,500 per-vehicle / $10,000 per-occurrence deductible** on the Garagekeepers policy (Certificate § 5.5(e)).

**Why It Matters.** For every Vehicle damaged while in Stamind's care, the first $2,500 of the loss is not covered by insurance. In a month with, say, 20 damaged vehicles, that is $50,000 of first-loss exposure before the policy responds. In a single-occurrence event (e.g., a fire in a reconditioning bay affecting 10 vehicles), the $10,000 per-occurrence deductible applies. Trouvaix's contractual remedy under MSA § 3.3 (repair at Stamind's cost or reimbursement) is subject to the MSA liability cap, and the insurance is meant to backstop that cap—but the deductible creates a gap.

**Recommended Fix.**

1. Negotiate a requirement in the MSA (or a side letter) that the Garagekeepers policy carry a deductible of no more than $1,000 per vehicle / $5,000 per occurrence, or that Stamind maintain a deductible buy-down endorsement.
2. In the transition plan, require Stamind to confirm in writing the current deductible and whether any claims have reduced the available limits.
3. For the Transition Period, consider requiring Stamind to post a small escrow or letter of credit covering the aggregate deductible exposure (e.g., $10,000 per site per month × 3 months × 2 sites = $60,000).

---

## Issue 9: MSA Auto-Renewal and 180-Day Non-Renewal Notice

**Where:** MSA § 12.1; Termination Letter § 5.5

**The Problem.** The MSA has a 3-year Initial Term (February 1, 2025 – January 31, 2028) and then renews automatically for successive 12-month terms unless either party gives **180 days' written notice of non-renewal** before the end of the then-current term. The Termination Letter (§ 5.5) confirms that the MSA itself is not terminated—only SOW No. 1 is.

If Trouvaix does not have any SOW in effect after December 31, 2026 (or March 31, 2027, if the Transition Period is the last activity), the MSA continues in force through January 31, 2028 and beyond, with all its confidentiality, data-security, insurance, and indemnity obligations running.

**Why It Matters.** Trouvaix may want to exit the MSA entirely once the transition is complete and a replacement provider is in place. The 180-day notice means that to prevent renewal after the Initial Term (ending January 31, 2028), Trouvaix must give notice by **approximately August 4, 2027**. If Trouvaix misses that date, it is locked in for another 12 months (through January 31, 2029).

**Recommended Fix.**

1. Calendar the non-renewal notice deadline (August 4, 2027) now.
2. Decide whether Trouvaix wants to keep the MSA in place (e.g., for a future SOW with Stamind at other sites, or to preserve the confidentiality and data-security protections during the transition). If not, prepare and deliver a non-renewal notice well before the deadline.
3. Note that the MSA's survival provisions (§ 12.9) mean that confidentiality, data-security, indemnity, and limitation-of-liability obligations continue even after the MSA expires. The 5-year confidentiality tail (§ 8.11) and the indefinite Customer Data/trade-secret tail will protect Trouvaix post-expiration.

---

## Issue 10: Press Release Issued Without Documented Prior Written Approval

**Where:** MSA § 17.5; Press Release (Feb. 18, 2025)

**The Problem.** MSA § 17.5 provides: "Neither party shall use the other party's name, logo or trademarks, or issue any press release or public announcement regarding this Agreement, **without the other party's prior written approval**."

The Press Release is dated February 18, 2025—17 days after the MSA Effective Date. The folder contains no written approval from either party. While the release includes quotes from both companies' executives (suggesting mutual cooperation), the MSA requires "prior written approval," which is a higher standard than informal agreement.

**Why It Matters.** This is a low-severity issue in practice (both parties clearly wanted the release), but it sets a precedent that the publicity restriction is not being enforced. More importantly, the release discloses operational details (staffing numbers, facility layouts, grading methodology, technology architecture) that are Confidential Information under MSA § 8.1. If a dispute arises, Stamind could argue that Trouvaix's failure to enforce § 17.5 constitutes a waiver (though § 17.7 requires written waiver, which limits this argument).

**Recommended Fix.**

1. No immediate action required.
2. For any future public communications (including about the termination or the Dellacort transaction), ensure written approval is documented before release.
3. Note that the termination itself is not subject to § 17.5 (it is a contractual notice, not a "public announcement"), but any press release about the termination would require Stamind's approval.

---

## Issue 11: Side Letter Title Processing Fees Are Outside the SOW "No Other Charges" Provision Until the Amendment Takes Effect

**Where:** SOW No. 1 § 4.6; Side Letter ¶¶ 4.1, 5.3

**The Problem.** SOW No. 1 § 4.6 originally stated: "Except as set out in this Section 4, no other fees, charges, surcharges or reimbursable expenses are payable under this SOW." The Side Letter ¶ 5.3 amends § 4.6 to add: "and in Paragraph 4 of the Side Letter dated May 12, 2025." The amendment is effective from the Title Processing Commencement Date (June 2, 2025).

Between the SOW Effective Date (February 1, 2025) and the Title Processing Commencement Date (June 2, 2025), Stamind's title obligations were limited to intake, logging, safekeeping, and delivery (SOW No. 1 § 3.5). No title processing fees were payable during that period. This is consistent.

However, the Side Letter was executed May 12, 2025, and the Title Processing Commencement Date is June 2, 2025. If any title processing work was performed between May 12 and June 2 (during onboarding under Side Letter ¶ 6.1), it is unclear whether fees would apply. The Side Letter ¶ 4.1 says fees are payable "in consideration of the Title Processing Services," which commence on the Title Processing Commencement Date. Onboarding work (recruiting, training, obtaining registrations) is at Stamind's cost (¶ 6.1). This appears to be drafted correctly, but the boundary is worth confirming.

**Why It Matters.** Low severity. A minor ambiguity that could generate a dispute if Stamind bills for pre-June 2 title-related activities.

**Recommended Fix.** Confirm in the transition plan or a side correspondence that no title processing fees are payable for activities performed before June 2, 2025, and that all onboarding costs were borne by Stamind as required.

---

## Issue 12: Data Return and Destruction Obligations Extend to Northvale Cloud Services

**Where:** Termination Letter §§ 7.1–7.2; SOW No. 1 § 3.4, § 6.2; Quality Agreement § 9; MSA § 7.5

**The Problem.** The Termination Letter (§ 7.1) elects return of all Customer Data, including "all data and images captured on the Field Tablets and stored with Northvale Cloud Services, Inc." Section 7.2 requires Stamind to "procure that Northvale Cloud Services, Inc. and each other Subcontractor" destroys the data after Trouvaix confirms receipt of each export.

Stamind's obligation to Northvale is contractual (SOW No. 1 § 6.3 flow-down), but Trouvaix has no privity with Northvale. If Northvale resists or is slow to delete, Trouvaix's only recourse is against Stamind.

**Why It Matters.** Customer Data includes Consignor and buyer identities, driver's license images, VINs, Title Document images, and condition reports. If Northvale retains copies after the contractual destruction deadline, Trouvaix faces ongoing data-protection and privacy exposure (particularly for Personal Information under MSA § 8.9). The officer's certificate required by MSA § 7.5 and Quality Agreement § 9.3 must confirm destruction, but it is signed by a Stamind officer, not by Northvale.

**Recommended Fix.**

1. In the transition plan (due within 15 Business Days of the termination letter, § 6.3), require Stamind to include a specific workstream for Northvale data deletion, with named responsible individuals and dates.
2. Require that the officer's certificate (Quality Agreement § 9.3) specifically identify Northvale as the entity that performed the deletion and attach Northvale's own written confirmation.
3. If Northvale is a continuing subcontractor of Stamind for other customers, confirm that the deletion is scoped to Trouvaix data only and that Northvale's ongoing security controls (Quality Agreement § 7.7) remain in place for any residual archival copy permitted by MSA § 7.5.

---

## Issue 13: Transition Period Fee Reduction Is Only a Proposal

**Where:** Termination Letter § 6.2; Service Level Schedule § 3.2, § 4.5; MSA § 12.7

**The Problem.** The Termination Letter proposes that the Monthly Service Fee for the Transition Period (January–March 2027) be reduced to reflect the withdrawal of Allentown, using the allocation method in Service Level Schedule § 3.2 (proportionate to Check-In volumes). The letter states: "Trouvaix **proposes** that the parties **confirm** the resulting monthly amount in writing no later than December 15, 2026."

MSA § 12.7 says Transition Period services are payable "at the Fees in effect immediately before expiration or termination." It does not expressly provide for a per-site fee reduction. Service Level Schedule § 4.5 (Partial Site Withdrawal) provides a mechanism for reducing the fee when Trouvaix withdraws a site "instead of terminating the affected SOW"—but here Trouvaix is terminating the SOW in its entirety, not withdrawing a single site under § 4.5.

**Why It Matters.** If the parties cannot agree on the reduced amount by December 15, 2026, Stamind may invoice the full $186,500 Monthly Service Fee for January–March 2027 (arguing that MSA § 12.7 requires the pre-termination fee), while Trouvaix may withhold the Allentown allocation (arguing that it is not paying for services at a site where no services are being performed). This could create a payment dispute during the Transition Period, at a time when Trouvaix needs Stamind's cooperation.

**Recommended Fix.**

1. Engage Stamind now to agree on the reduced Transition Period fee and document it in a change order under MSA § 2.4 (or in the transition plan). The letter's proposed methodology (volumes averaged over the three Measurement Months ending November 30, 2026) is reasonable and consistent with § 3.2.
2. If agreement is not reached by December 15, 2026, Trouvaix should pay the undisputed portion (the Newark + Albany allocation) and withhold the Allentown portion under MSA § 5.4 (Disputed Amounts), with written notice of the dispute.
3. Note that MSA § 5.4 also provides that "Stamind shall not suspend performance of the Services by reason of any good faith invoice dispute," which protects Trouvaix if Stamind threatens to walk away from the Transition Period over a fee disagreement.

---

## Issue 14: MSA Section 12.2 – Agreement Continues to Govern Terminated SOW

**Where:** MSA § 12.2; Termination Letter § 5.5

**The Problem.** MSA § 12.2 provides: "If this Agreement expires or is terminated while any SOW remains in effect, this Agreement shall continue to govern that SOW until the SOW expires or is terminated, **except where this Agreement is terminated under Section 12.3, 12.4 or 15.3** and the terminating party elects in its termination notice to terminate all SOWs."

The Termination Letter terminates SOW No. 1 (not the MSA) under the Service Level Schedule § 4.1/4.2 right (a Chronic SLA Failure termination), which is exercised through MSA § 12.5. Section 12.5 is not one of the enumerated exceptions in § 12.2 (which lists only § 12.3, 12.4, and 15.3). Therefore, the MSA continues to govern SOW No. 1 during the Transition Period, which is the intended result.

However, the practical effect is that the MSA's obligations (insurance, confidentiality, data security, indemnity, limitation of liability, records retention, audit rights) all continue to apply to the Transition Period and to post-termination matters (surviving obligations under § 12.9). This is correct and favorable to Trouvaix, but it means the MSA cannot be allowed to lapse without addressing the surviving obligations.

**Why It Matters.** This is not a defect but a point of awareness. Trouvaix should not assume that terminating SOW No. 1 ends all contractual obligations. The MSA's confidentiality, data-security, indemnity, and limitation-of-liability provisions survive (MSA § 12.9), and the Side Letter's Title Claim indemnity survives "for all Processed Vehicles" (Side Letter ¶ 3.5).

**Recommended Fix.** No fix required. Ensure that the post-transition compliance team tracks all surviving obligations (records retention for 7 years under MSA § 14.1; confidentiality for 5 years under § 8.11; Title Claim indemnity in perpetuity for Processed Vehicles under Side Letter ¶ 3.5).

---

## Issue 15: Quality Agreement Inspector Certification Standard May Contribute to Staffing Failures

**Where:** Quality Agreement § 3.4; SOW No. 1 § 5.3, Attachment A; Termination Letter § 4.1

**The Problem.** Quality Agreement § 3.4 requires each condition report inspector to: (a) complete 40+ hours of training; (b) complete Trouvaix's grading orientation; (c) pass a written exam at 85%+; and (d) complete 25+ supervised condition reports graded within 0.5 points of the reviewer. Certification is valid for 12 months and requires annual recertification.

The Termination Letter (§ 4.1) records that Stamind's corrective action plans committed to "certify additional inspectors under the Inspector Certification Standard," with a target date of July 15, 2026 that was missed. The chronic understaffing at Allentown (averaging fewer than 4 inspectors against a minimum of 5) suggests that the certification pipeline is a bottleneck.

**Why It Matters.** For the Transition Period, Trouvaix needs Stamind to maintain adequate staffing at Newark and Albany. If the certification standard makes it difficult for Stamind to quickly replace departing inspectors, there is a risk of further service level failures during the transition, which would complicate an already contentious exit.

**Recommended Fix.**

1. In the transition plan, require Stamind to confirm that all inspectors at Newark and Albany are currently certified and to provide a roster (SOW No. 1 § 5.3: "Stamind shall provide Trouvaix with a current roster of certified inspectors for each Auction Site on request").
2. Require Stamind to identify any inspectors whose certification expires during the Transition Period and to confirm that recertification will be completed before the expiry date.
3. If staffing falls below the Attachment A minimum at Newark or Albany during the Transition Period, Trouvaix should document the shortfall promptly to preserve its rights (service credits, and potentially a new material-breach termination under MSA § 12.3 if the SOW were still in effect).

---

## Summary Table

| # | Issue | Severity | Primary Document(s) |
|---|---|---|---|
| 1 | Termination notice 61 days past § 4.2 deadline | **Critical** | Service Level Schedule § 4.2; Termination Letter |
| 2 | Uncapped Title Claim indemnity covering Stamind's negligence | **Critical** | Side Letter ¶¶ 3.1, 3.3; MSA § 10.2 |
| 3 | "Security Incident" definition excludes Northvale, Field Tablets, non-acquisition events | **High** | Quality Agreement § 1.4; MSA § 10.3(c) |
| 4 | Dellacort Change of Control lacks express written consent | **High** | MSA §§ 15.1–15.3; Amendment No. 1 § 2.1 |
| 5 | Insurance gap Feb 1 – Mar 31, 2027 during Transition Period | **High** | Certificate of Insurance § 5.2; MSA § 13.1; Termination Letter § 6.1 |
| 6 | Asymmetric Permitted Transferee definition | **Medium** | MSA § 1.1 |
| 7 | Parent Guarantor benefits from MSA liability cap | **Medium** | Parent Guaranty § 2.4; MSA § 10.2 |
| 8 | Garagekeepers deductible ($2,500/vehicle; $10,000/occurrence) | **Medium** | Certificate § 5.5(e); MSA § 13.1(c) |
| 9 | MSA auto-renews; 180-day non-renewal notice due ~Aug 4, 2027 | **Medium** | MSA § 12.1 |
| 10 | Press release without documented prior written approval | **Low** | MSA § 17.5; Press Release |
| 11 | Title fee boundary between SOW and Side Letter (pre-June 2, 2025) | **Low** | SOW No. 1 § 4.6; Side Letter ¶¶ 4.1, 5.3 |
| 12 | Data destruction at Northvale depends on Stamind's flow-down | **Medium** | Termination Letter §§ 7.1–7.2; SOW No. 1 § 6.3 |
| 13 | Transition Period fee reduction is a proposal, not yet agreed | **Medium** | Termination Letter § 6.2; MSA § 12.7 |
| 14 | MSA continues to govern post-SOW-termination; surviving obligations | **Informational** | MSA §§ 12.2, 12.9; Termination Letter § 5.5 |
| 15 | Inspector certification pipeline may constrain Transition Period staffing | **Medium** | Quality Agreement § 3.4; Termination Letter § 4.1 |