# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Steipend Cold Chain Logistics, Inc. / Betil Thermal Systems, Inc. — Issue Identification

---

## Issue 1 (Critical): Change of Control Consent Not Requested

**Documents and Sections:**
- License Agreement § 1.1 (definition of "Change of Control"), § 15.2
- Side Letter ¶ 2.1 (60-month Initial Term)
- Notice Letter ¶¶ 1.2–1.3, 2.1–2.4

**The Problem:**

Section 15.2 of the License Agreement provides that "A Change of Control of Licensee is deemed an assignment of this Agreement for purposes of this Section 15.2 and requires Licensor's prior written consent." The defined term "Change of Control" (§ 1.1) expressly includes "the direct or indirect acquisition … of beneficial ownership of more than 50% of the voting equity interests of Licensee, whether by purchase of stock, membership or other equity interests, **by purchase of equity interests in any direct or indirect parent of Licensee**."

The Notice Letter (¶ 2.1) describes Norrwick acquiring *all* membership interests in Steipend Cold Chain Holdings LLC, Steipend's sole member — a direct parent. This is unambiguously a Change of Control under the agreement.

Yet the Notice Letter (¶ 1.3) states only that it is "provided as a courtesy" and "does not amend, waive or modify any term of the License Agreement." It does not request consent, does not acknowledge the consent requirement, and does not reference Section 15.2 at all.

**Why It Matters to Steipend:**

If the transaction closes on February 26, 2027 without Betil's prior written consent, Betil may terminate the entire agreement on 30 days' notice at any time within 12 months after it "first receives written notice of the Change of Control" (§ 15.2, second sentence). The Notice Letter itself — which describes the transaction in detail — almost certainly constitutes that "written notice," starting the 12-month window on or about December 4, 2026. Betil could therefore terminate as late as December 4, 2027.

The operational stakes are severe:

- Steipend is locked into a 60-month Initial Term (Side Letter ¶ 2.1, running through January 14, 2031). The 15% discount, hardware price hold, and other concessions were priced on the basis of that full term (¶ 2.2).
- All four Licensed Sites are in validated production (Notice Letter ¶ 10.1(a)). Loss of the monitoring system would require emergency revalidation on any replacement platform, during which Steipend could not demonstrate compliant storage conditions to the FDA or to its pharma/biologic customers.
- Transition assistance under § 13.5 is limited to 90 days and is available only if the termination is not for Steipend's non-payment — a condition that is met here, but 90 days is very short for a four-site cold chain migration.
- The read-only customer portal (§ 2.5) would go dark, breaching Steipend's customer quality agreements.

**Recommendation:**

Before the February 26, 2027 closing, Steipend should send Betil a formal letter that (a) expressly identifies the transaction as a Change of Control under § 1.1, (b) requests Betil's prior written consent under § 15.2, and (c) offers to provide any information Betil reasonably needs (e.g., Norrwick's corporate structure, financial statements, confirmation that Steipend will remain the contracting party). The letter should be sent well in advance of closing to allow time for negotiation if Betil raises conditions. If Betil withholds consent unreasonably, Steipend should be prepared to argue that the consent requirement is subject to an implied reasonableness standard, but the cleaner path is to obtain consent before closing.

---

## Issue 2 (High): ColdSentry 6.0 Major Release — Insufficient Advance Notice

**Documents and Sections:**
- License Agreement § 6.5 (Maintenance and Updates)
- Quality Agreement § 7.2 (Validation Package), § 7.3 (Change Notification)
- Side Letter ¶ 9.3 (Major Version Revalidation Support)
- Betil Press Release (October 13, 2026), §§ 1, 4.3, 6

**The Problem:**

The press release announces ColdSentry 6.0, a major version release, with general availability on November 2, 2026. The release is described as one that "many regulated operators will assess and validate … under their own change-control procedures before deploying it to production" (Press Release § 4.3). It adds new features (alarm analytics, audit-trail review workspace, SSO support, firmware update to gateways) and explicitly states that operators "will need to revalidate" (FAQ § 9.3).

Section 6.5 of the License Agreement requires: "Licensor shall give Licensee at least 30 days' prior written notice of any Update that requires revalidation by Licensee." Counting back 30 days from November 2, 2026, the notice was due by October 3, 2026. The press release was issued October 13, 2026 — only 20 days before GA. A public press release is not the same as the "prior written notice" directed to Licensee that § 6.5 contemplates, particularly because it contains a forward-looking-statements disclaimer (Press Release § 12) and does not include the validation package, release notes with risk classifications, or the specific information Steipend's quality team needs to perform its change control assessment.

Quality Agreement § 7.3 separately requires "at least 30 days' prior written notice" of any change to the hosting environment or data center location that "could affect the accuracy, reliability or validated state of the monitoring system." The press release references "infrastructure and security enhancements to the hosted components" (Press Release § 1). If the hosting environment changed, § 7.3 was also triggered, and the same 30-day shortfall applies.

**Why It Matters to Steipend:**

- Steipend's four sites are in a validated state. If 6.0 was pushed to Steipend's hosted environment on November 2 without the required advance notice and validation materials, Steipend's validated state may be compromised. Its quality team cannot document a proper impact assessment or revalidation if it did not have 30 days to plan.
- The new SSO feature (Press Release § 5.1) could alter the access-control model that Steipend's Quality Agreement § 6.1 (unique credentials, role-based permissions) is built around. Deploying SSO without Steipend's change control review creates a data-integrity and 21 C.F.R. Part 11 compliance gap.
- The over-the-air firmware update to the GW-50 gateways (Press Release § 3, FAQ § 9.2) changes Hardware that "forms part of the Software" (§ 2.2). This too should have been covered by the advance notice.
- If an FDA inspection or customer audit occurs in early 2027 and Steipend cannot show that it performed a documented change control assessment before accepting 6.0, that is a citatable observation.

**Recommendation:**

1. Confirm with Betil whether 6.0 has already been deployed to Steipend's hosted environment, and if so, when. Request the specific written notice, release notes with risk classifications, and updated validation package that §§ 6.5 and 7.2 of the License Agreement and Quality Agreement require.
2. If the 30-day notice was not provided, document the gap and put Betil on notice that Steipend reserves its rights. This does not necessarily mean terminating — it means Steipend should not be held to have accepted the update through silence.
3. Steipend's quality team should perform (or document the completion of) its change control impact assessment for 6.0, using the risk-based testing guide referenced in the press release and the Side Letter ¶ 9.3 entitlement to two days of remote validation support at no charge.
4. If the hosting environment changed, request the specific details under Quality Agreement § 7.3 and assess whether revalidation is required.

---

## Issue 3 (Medium): Notice Letter Framing Undermines Steipend's Position on Consent

**Documents and Sections:**
- Notice Letter ¶ 1.3, ¶ 3.1, ¶ 12.2
- License Agreement § 15.2

**The Problem:**

Paragraph 1.3 of the Notice Letter states the letter is "provided as a courtesy" and "does not amend, waive or modify any term of the License Agreement." Paragraph 3.1 emphasizes continuity ("Steipend will continue to exist as the same legal entity"). Paragraph 12.2 provides that "Nothing in this letter is an admission by Steipend … of any matter, or a waiver of any right, remedy or privilege."

The overall tone is that of an informational heads-up about a routine ownership change. It does not:
- Acknowledge that the transaction is a Change of Control under § 1.1;
- Reference the consent requirement in § 15.2;
- Request consent; or
- Flag any risk to the agreement.

**Why It Matters to Steipend:**

This framing cuts both ways. On one hand, ¶ 12.2 preserves Steipend's rights and prevents the letter from being construed as a waiver of the consent requirement. On the other hand, by characterizing the letter as a mere "courtesy" and not requesting consent, Steipend has effectively put the ball in Betil's court to raise the issue. If Betil's counsel reads the letter and does not respond with a consent request or objection, and the deal closes, Betil could later argue that it relied on Steipend's representation that no consent was needed (¶ 1.3: "does not amend, waive or modify any term"), or alternatively that Steipend breached § 15.2 by closing without consent.

More practically, if the relationship with Betil is strained after closing (e.g., Betil feels it was not given a meaningful opportunity to consent), Betil has the contractual right to terminate within the 12-month window. The "courtesy" framing does not create estoppel, but it does not help Steipend in a negotiation.

**Recommendation:**

Supplement the Notice Letter with a focused consent request (see Issue 1). The supplement should:
- Expressly state that the transaction constitutes a Change of Control under § 1.1;
- Request Betil's prior written consent under § 15.2;
- Confirm that Steipend remains the same legal entity and that all other terms are unchanged;
- Offer to provide Norrwick's organizational chart and a brief description of its business for Betil's vendor-management files (consistent with Notice Letter ¶ 11.2).

This converts the "courtesy" into a proper contractual exercise and starts the consent clock.

---

## Issue 4 (Medium): Technology E&O / Cyber Policy Does Not Name Steipend as Additional Insured

**Documents and Sections:**
- License Agreement § 14.1(b), § 14.2
- Certificate of Insurance § 5.2 (summary table), § 5.7, § 6.2, Annex 1

**The Problem:**

Section 14.1(b) of the License Agreement requires Betil to maintain "technology errors and omissions liability insurance, including network security and privacy liability (cyber) coverage, with limits of not less than $5,000,000 per claim and in the aggregate." Section 14.2 requires Betil to have Steipend "named as an additional insured on the policy described in Section 14.1(a)" — which is the CGL policy. The contract does not require additional insured status on the Tech E&O policy.

The Certificate of Insurance confirms this: in the § 5.2 summary table, the "Addl Insd" column shows "Y" for CGL and Umbrella, but "N" for Technology E&O. Steipend is not an additional insured on the policy that is most likely to respond to the claims Steipend would actually face (data breach, software failure causing product loss, security incident).

**Why It Matters to Steipend:**

The Tech E&O policy is the primary coverage for:
- A Security Incident under § 7.5 (data breach affecting Licensee Data);
- A software failure causing Steipend to lose monitoring of temperature-controlled pharmaceuticals;
- A third-party claim by Steipend's customers alleging that the monitoring system failed, resulting in product spoilage.

Because Steipend is not an additional insured on this policy, it cannot make a direct claim against Betil's Tech E&O insurer. Steipend's protection is limited to:
- The indemnification in § 10.1 (which is uncapped per § 11.3, but only as good as Betil's balance sheet); and
- Steipend's own cyber/technology insurance (if it carries any).

If Betil becomes insolvent or if there is a coverage dispute between Betil and its insurer, Steipend has no direct right to the Tech E&O proceeds.

Additionally, the Tech E&O policy has a $100,000 per-claim retention (Certificate § 5.7). The first $100,000 of any claim is Betil's to absorb. In a data breach scenario, breach response costs can exceed $100,000 quickly, but the retention means the insurer won't respond until that threshold is met.

**Recommendation:**

1. Request that Betil endorse the Tech E&O policy to add Steipend as an additional insured, or at minimum as a "certificate holder with direct claim rights." This would require an amendment to § 14.2 or a side agreement.
2. If Betil resists (insurers often resist additional insured status on claims-made tech policies), negotiate a provision requiring Betil to maintain the Tech E&O policy with a retroactive date no later than the Effective Date and to provide Steipend with 60 days' notice of any non-renewal or material change.
3. In the interim, confirm that Steipend's own insurance program includes technology/cyber coverage adequate to fill the gap, particularly for third-party claims arising from a monitoring failure at the Licensed Sites.

---

## Issue 5 (Medium): Quality Agreement Obligations Designated as Section 4.3 Requirements Creates Disproportionate Termination and Indemnification Risk

**Documents and Sections:**
- Quality Agreement § 8.1
- License Agreement § 4.3(e), § 10.2(a), § 13.2

**The Problem:**

Quality Agreement § 8.1 states: "For purposes of Section 4.3(e) of the License Agreement, each obligation of Licensee under Sections 4 through 6 of this Quality Agreement is designated a Section 4.3 requirement."

Section 4.3(e) of the License Agreement incorporates by reference any obligation the parties designate in a signed writing. Once designated, a breach of that obligation is a breach of § 4.3.

The consequences of breaching § 4.3 are:
- **Termination:** A material breach of § 4.3 gives Betil the right to terminate under § 13.2 (30-day cure period).
- **Indemnification:** § 10.2(a) requires Steipend to indemnify Betil for Third-Party Claims "to the extent arising out of Licensee's breach of Section 4.3."

Sections 4 through 6 of the Quality Agreement impose detailed operational obligations on Steipend, including:
- 15-minute alarm acknowledgment, 24/7/365 (§ 4.2);
- 30-minute determination of alarm cause (§ 4.3(a));
- 90-day sensor recalibration (§ 5.1);
- Monthly gateway inspection (§ 5.5);
- Monthly physical integrity check of sensors (§ 5.6);
- Quarterly user access review (§ 6.3);
- Monthly audit trail review (§ 6.4).

**Why It Matters to Steipend:**

A single missed alarm acknowledgment (e.g., a 16-minute response during a holiday weekend) or a single sensor recalibrated on day 91 instead of day 90 is technically a breach of § 4.3 of the License Agreement. If that breach causes a Third-Party Claim (e.g., a customer sues Steipend for product spoilage, and the customer's complaint references the late alarm response), Steipend could be required to indemnify Betil under § 10.2(a) for Betil's defense costs and any settlement attributable to the § 4.3 breach.

This is a significant risk amplifier. The Quality Agreement obligations are operational and granular; they are the kind of thing that slips in a busy warehouse environment. The contractual consequence of a slip is not merely a Deviation under the Quality Agreement's own CAPA process (§ 9.1) — it is a License Agreement breach with termination and cross-indemnification exposure.

**Recommendation:**

1. In the next periodic review of the Quality Agreement (§ 11.2, due by February 1, 2028), negotiate a carve-out: a single or isolated failure to meet a Quality Agreement time standard (e.g., one alarm acknowledged at 16 minutes) should constitute a Deviation under § 9 but not a material breach of § 4.3 of the License Agreement, unless it is part of a pattern or results in actual product loss.
2. In the interim, ensure Steipend's SOPs and staffing are robust enough to meet the 15-minute and 90-day standards consistently. The quarterly alarm testing (§ 4.6) and monthly audit trail review (§ 6.4) are the best early-warning tools — make sure they are actually performed and documented.
3. Brief Steipend's operations and quality teams on the fact that a Quality Agreement miss is not just a quality event — it is a contract breach with indemnification consequences.

---

## Issue 6 (Lower): 60-Month Lock-In Amplifies All Other Risks

**Documents and Sections:**
- Side Letter ¶¶ 2.1–2.2, 3.1, 3.3, 4.3
- License Agreement § 12.1, § 13.1

**The Problem:**

The Side Letter extends the Initial Term to 60 months (¶ 2.1), and § 13.1 of the License Agreement prohibits termination for convenience. Steipend cannot walk away from this relationship before January 14, 2031 except for cause (material breach, insolvency) or by mutual agreement.

This means that every issue identified above — the Change of Control termination right, the ColdSentry 6.0 notice gap, the insurance gap, the Quality Agreement risk amplifier — has a longer tail of exposure. A problem that arises in year 2 or year 3 cannot be resolved by simply not renewing at the end of a 12-month term.

**Why It Matters to Steipend:**

The 60-month term was the quid pro quo for the 15% discount (saving approximately $72,900 per year, or roughly $364,500 over the term), the hardware price hold, and the other concessions. Steipend should be aware that it has traded flexibility for cost savings, and that any relationship deterioration (e.g., Betil asserting its termination right after the Change of Control, or a pattern of service-level misses) will be more costly to exit than it would have been under the original 12-month term.

**Recommendation:**

This is not something to "fix" in the documents as they stand, but it is context for the partner's advice to the client. When advising Steipend on the Change of Control consent request (Issue 1), the client should understand that obtaining Betil's consent is not just a formality — it is the difference between a secure 5-year monitoring platform and a potential termination that would force an emergency migration of a validated cold chain system across four sites. The cost of that migration (implementation, revalidation, potential product exposure during transition) would dwarf the $364,500 in discounts received.

---

## Summary Table

| # | Issue | Severity | Key Documents | Recommended Action |
|---|---|---|---|---|
| 1 | Change of Control consent not requested | Critical | License Agmt § 15.2; Notice Letter ¶ 1.3 | Send formal consent request before Feb 26, 2027 closing |
| 2 | ColdSentry 6.0 deployed without 30-day notice | High | License Agmt § 6.5; QA § 7.3; Press Release | Confirm deployment status; request validation package; document gap |
| 3 | Notice Letter "courtesy" framing | Medium | Notice Letter ¶¶ 1.3, 12.2 | Supplement with express consent request |
| 4 | Tech E&O policy lacks additional insured status | Medium | Cert. of Ins. § 5.2; License Agmt § 14.1(b), 14.2 | Request endorsement or negotiate notice of non-renewal |
| 5 | QA obligations = § 4.3 breach (termination + indemnity) | Medium | QA § 8.1; License Agmt § 10.2(a), § 13.2 | Negotiate carve-out at next QA review; train ops team |
| 6 | 60-month lock-in amplifies all risks | Context | Side Letter ¶ 2.1; License Agmt § 13.1 | Factor into client advice on consent strategy |