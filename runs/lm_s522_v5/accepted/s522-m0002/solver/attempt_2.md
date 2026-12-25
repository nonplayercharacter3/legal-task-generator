# MEMORANDUM

**TO:** Partner in Charge
**FROM:** Associate
**DATE:** [Current]
**RE:** Bodux Imaging Systems, Inc. – Zarun Software Ltd License: Issue Identification and Recommended Actions

---

## 1. Fee Adjustment Notice Dispute Filed Outside the Contractual Window

**Where:** License Agreement § 4.4; Notice Letter §§ 1.1, 1.4

**Facts:** Zarun's Fee Adjustment Notice (proposing a 9% Royalty increase to US$20,165 for the Contract Year beginning 1 March 2027) was received by Bodux on **2 September 2026** (Notice Letter § 1.1). Section 4.4 requires that a dispute be raised "by written notice delivered to Licensor within thirty (30) days after its receipt." The 30-day deadline therefore expired on **2 October 2026**. Bodux's notice of dispute is dated **14 October 2026**—12 days late.

**Why it matters:** Section 4.4 provides that "[a]ny Fee Adjustment Notice not disputed in accordance with this Section 4.4 shall be deemed accepted and binding on Licensee from the Contract Year stated in it." On its face, the 9% increase is now contractually binding from 1 March 2027. Bodux's substantive arguments in the Notice Letter (regulatory costs already priced, model development is Zarun's own cost, no change in scope, market comparison) are commercially persuasive but contractually moot if the deemed-acceptance clause is enforced. At Bodux's forecast volume of ~120 units (Notice Letter Annex A), the increase costs approximately US$199,800 per Contract Year, compounding with each subsequent Fee Adjustment Notice.

**Recommended fix:**
- Immediately assess whether any argument exists that the notice was not validly "received" within the meaning of § 18.1 (e.g., if the courier delivery record shows a date later than 2 September, or if the email was not accompanied by a confirmatory courier copy within one Business Day as § 18.1(c) requires). Review the courier tracking and email metadata.
- If no technical defect in delivery exists, treat the increase as binding for planning purposes but continue the commercial negotiation. Zarun may accept a lower increase or a phased approach to preserve the relationship, particularly given the pending merger (see Issue 2).
- For future Fee Adjustment Notices, implement a calendar alert at day 20 of the 30-day window to ensure timely dispute.
- Consider whether the "deemed accepted" language is enforceable as a penalty or as an unreasonable restriction on Bodux's right to dispute, though under New York law (governing per § 17.1) such clauses are generally enforced if the parties had a reasonable opportunity to review and negotiate.

---

## 2. Change of Control Consent Not Requested for Kestrelline Merger

**Where:** License Agreement §§ 1.1 ("Change of Control"), 15.1, 15.2; Notice Letter § 3

**Facts:** Bodux entered into an Agreement and Plan of Merger with Kestrelline Diagnostics Corp. on 29 September 2026 (Notice Letter § 3.1). Upon closing (expected Q1 2027), Bodux will survive as a **wholly owned subsidiary** of Kestrelline. This squarely triggers the "Change of Control" definition in § 1.1(b): "any merger, consolidation, amalgamation or similar transaction involving that party after which that party becomes a subsidiary of another entity." Section 15.2 provides that a Change of Control "shall be deemed an assignment of this Agreement by that party and shall require the other party's prior written consent," and that if it occurs without consent, "the other party, as the non-consenting party, may terminate this Agreement upon written notice."

The Notice Letter informs Zarun of the merger (Notice Letter § 3) but **does not request consent**. It states that Bodux will "continue to operate as a separate legal entity" and that management, address, and contacts will remain the same (§ 3.4), but this is not a formal consent request under § 15.2.

**Why it matters:** If the merger closes in Q1 2027 without Zarun's written consent, Zarun has the right to terminate the entire Agreement. Termination would trigger § 12.6, giving Bodux only a 12-month sell-off period for inventory and binding orders, and ending the license to embed LumaRecon in new Covered Scanners. Given that Bodux forecasts ~120 units per Contract Year and has multi-year customer contracts (Notice Letter § 2.4), loss of the license would be operationally and commercially devastating. The Parent Guaranty does not protect against this outcome because the guaranty covers Licensor's obligations, not Bodux's right to continue using the software.

**Recommended fix:**
- **Before the merger closes**, send a formal written request to Zarun for consent to the Change of Control under § 15.2, accompanied by the representations in Notice Letter § 3.4 (continuity of management, operations, and product line).
- Offer to execute a side letter or amendment confirming that the merger does not constitute a material adverse change to Bodux's ability to perform, and that the existing Agreement terms (including the Royalty) will continue unchanged.
- If Zarun withholds consent, assess whether the consent could be argued to be "not to be unreasonably withheld." Note: the final Agreement's § 15.1 does **not** include the "not to be unreasonably withheld" language that appeared in the prior draft (compare prior draft § 15.1 with final § 15.1). This makes a reasonable-withholding argument weaker.
- Coordinate timing: the Non-Renewal Window for the Initial Term (see Issue 4) opens on 3 August 2027. If the merger closes before then and Zarun terminates under § 15.2, Bodux loses the benefit of the Side Letter's renewal structure. If Zarun does not terminate, Bodux should be mindful of the renewal window.

---

## 3. "Critical Defect" Defined Differently in the License Agreement and the Service Level Schedule

**Where:** License Agreement § 1.1; Service Level Schedule § 1.1; License Agreement § 1.3 (Order of Precedence)

**Facts:** The two documents define "Critical Defect" inconsistently:

| Document | Definition |
|---|---|
| License Agreement § 1.1 | "any Defect that renders **any** Covered Scanner unable to acquire or display diagnostic images" |
| Service Level Schedule § 1.1 | "a Defect that renders the Licensed Software inoperable **across all** Covered Scanners **at more than one Customer Site** and that Licensor **can reproduce** in its reference environment" |

Under § 1.3, the Service Level Schedule has **higher** precedence than the body of the License Agreement. For service-level purposes (response times, resolution times, service credits, and the persistent-failure termination right in SLA § 10.6), the narrower SLA definition applies.

**Why it matters:** A Defect that renders a single Covered Scanner at a single Customer Site unable to produce diagnostic images is a "Critical Defect" under the License Agreement (triggering the warranty in § 11.2(b), the indemnity in § 13.1(b) if it causes injury, and the 24/7 support obligation) but is **not** a "Critical Defect" under the SLA. It would be classified as a "Major Defect," receiving only 1 Business Day for Initial Response and 10 Business Days for Resolution, with a service credit of just 1% per failure. For a medical imaging product where a single scanner down at a single hospital is a patient-safety and revenue event, this gap is material. It also makes it significantly harder to trigger the "persistent failure" termination right in SLA § 10.6 (two consecutive quarters of missed Critical Defect Resolution Times).

**Recommended fix:**
- Raise this at the next service review (SLA § 11.2) or quality review meeting (Quality Agreement § 12.1, scheduled November 2026 per Notice Letter § 4.4(a)).
- Propose an amendment to conform the SLA definition to the License Agreement definition, or at minimum to lower the threshold to "across all Covered Scanners at **a** Customer Site" (removing the "more than one" requirement) and to delete the reproducibility requirement (which places the burden on Zarun to confirm it can reproduce before the clock starts at the Critical level).
- If Zarun resists, seek a compromise: retain the reproducibility element but provide that if Zarun cannot reproduce within the Acknowledgment window (30 minutes), the Defect is automatically classified as Critical for purposes of the Resolution Time.
- In the interim, ensure Bodux's support team logs Defects with the License Agreement definition in mind and escalates promptly under SLA § 6.2 when Zarun assigns a lower Severity Level.

---

## 4. Five-Year Auto-Renewal with a Narrow 30-Day Non-Renewal Window

**Where:** Side Letter ¶¶ 2.1–2.3; License Agreement § 12.2 (superseded); License Agreement § 1.3

**Facts:** Side Letter ¶ 2.1 (which governs "in place of Section 12.2") provides that the Agreement auto-renews for **five (5) year** terms. Renewal is prevented only if a notice of non-renewal is received within the "Non-Renewal Window," defined as "the thirty (30) day period ending one hundred eighty (180) days before expiry of the then-current term" (¶ 2.1). Side Letter ¶ 2.3 makes this strict: "A notice of non-renewal received before or after the Non-Renewal Window does not prevent the renewal."

For the Initial Term (expiring 28 February 2028):
- 180 days before expiry = **2 September 2027**
- Non-Renewal Window = **3 August 2027 through 2 September 2027** (30 days)

**Why it matters:** If Bodux misses this 30-day window, it is locked in for five additional years (to 28 February 2033) on the terms in effect at that time, including any Fee Adjustment increases. Given the pending merger (Issue 2), Bodux's strategic options may change significantly between now and August 2027. The narrow window leaves no room for administrative error. Additionally, if Zarun terminates the Agreement under § 15.2 (Change of Control) before the Initial Term expires, the Side Letter's renewal structure is moot—but if Zarun consents to the merger and the Agreement continues, the 5-year lock-in applies.

**Recommended fix:**
- Calendar the Non-Renewal Window immediately: **3 August 2027 (open) to 2 September 2027 (close)**. Set internal alerts at 6 months, 3 months, and 1 month before the window opens.
- Assign ownership of the renewal decision to a named executive (e.g., CEO or CFO) with a decision deadline of 1 July 2027 (one month before the window opens), so that if non-renewal is desired, the notice can be prepared and delivered within the window.
- In the consent request to Zarun (Issue 2), consider negotiating a provision that the Non-Renewal Window will be extended or that Bodux will have a one-time right to exit within 12 months after the merger closing if the integration does not proceed as planned.
- Review whether the 5-year renewal term is consistent with Bodux's product roadmap. If Bodux plans to develop or acquire alternative reconstruction technology (subject to the competing products restriction in Issue 7), the 5-year lock-in is a strategic constraint.

---

## 5. Technology E&O Insurance Excludes Patent Infringement and Service Credits

**Where:** Certificate of Insurance §§ 5.3, 9.3(b), 9.3(c), 9.3(d); License Agreement §§ 13.1(a), 8.6; Service Level Schedule § 10

**Facts:** The TEO policy (Section 5.3 of the certificate) contains two exclusions material to Bodux:
- **Patent infringement** is excluded (certificate § 9.3(c): "subject to the policy's exclusion for patent infringement"; § 9.3(d): "Principal Exclusions: ... patent infringement").
- **Service credits and liquidated damages** are excluded (certificate § 9.3(b): "subject to the policy's exclusion for liquidated damages, service credits and fee disputes"; § 9.3(d): "contractual penalties, service credits and liquidated damages").

**Why it matters:**
- **Patents:** Section 13.1(a) of the License Agreement requires Zarun to indemnify Bodux against claims that the Licensed Software infringes any third-party "Intellectual Property Rights," which includes patents. If a patent infringement claim is brought (e.g., by a competitor alleging LumaRecon's reconstruction algorithms infringe its patents), the TEO insurance will not respond. Bodux's recovery depends entirely on Zarun Software Ltd's (and the parent guarantor's) financial ability to pay. For an AI/ML reconstruction product, patent litigation risk is non-trivial.
- **Service credits:** If Zarun chronically misses SLAs, the service credits owed (up to 20% of quarterly Royalty per SLA § 10.3) are not covered by the TEO policy. In a worst-case scenario where Zarun becomes insolvent, the insurance would not respond to these claims, and the Parent Guaranty (which is subject to the same liability cap per Clause 2.5) would be the only recourse.

**Recommended fix:**
- Request from Zarun (through the broker, Ashcombe Fenwick) a copy of the TEO policy to confirm the scope of the patent exclusion and whether any patent insurance is available as a separate cover.
- Assess whether the Parent Guaranty adequately protects against the patent gap. Clause 1.1(b) of the Guaranty includes "the Licensor's obligations to defend, indemnify and hold harmless the Licensee Indemnitees under Section 13" as a Guaranteed Obligation, so the guarantor is on the hook—but only up to the liability cap (Clause 2.5).
- For service credits, the practical risk is low (they are a percentage of Royalty, not a large absolute sum), but if SLA performance deteriorates, the credits accumulate. Monitor quarterly service reports (SLA § 11.1) and ensure credits are invoiced and collected promptly.
- At the next insurance renewal (1 March 2027), request that Zarun add patent infringement coverage or confirm that the products liability policy's "Vendors and Licensee Coverage" extension (certificate § 9.2(b)) would respond to a patent claim brought against Bodux as licensee.

---

## 6. Parent Guaranty Governed by English Law and English Courts

**Where:** Parent Guaranty Clauses 9.1–9.3; License Agreement § 17.1–17.2

**Facts:** The License Agreement is governed by New York law with exclusive jurisdiction in New York courts (§§ 17.1–17.2). The Parent Guaranty is governed by the laws of **England and Wales** with exclusive jurisdiction in the **courts of England** (Clauses 9.1–9.2).

**Why it matters:** If Bodux needs to enforce the Guaranty (e.g., Zarun Software Ltd becomes insolvent and cannot perform), Bodux must bring a separate proceeding in England under English law. This creates:
- **Cost and delay:** English litigation is expensive, and Bodux would need English counsel in addition to its New York team.
- **Inconsistent outcomes risk:** A New York court might find Zarun Software Ltd liable for breach, while an English court might reach a different conclusion on the scope of the Guaranteed Obligations or the effect of the liability cap.
- **Practical complexity:** The Guarantor (Zarun Group Holdings plc) is a public limited company. Enforcing a judgment against a UK public company may require recognition and enforcement proceedings.

**Recommended fix:**
- This is difficult to fix now (the Guaranty is already executed as a deed). However, at the next amendment or renewal, seek to align the Governing Law and Jurisdiction clauses with the License Agreement (New York law, New York courts).
- In the interim, ensure that any demand under the Guaranty is drafted with input from English counsel to comply with English procedural requirements.
- Note that Clause 4.2 (Immediate Recourse) waives the Guarantor's right to require Bodux to proceed against Licensor first, which is favorable. The practical risk is limited to enforcement cost and delay, not to the substance of the obligation.

---

## 7. Competing Products Restriction Is Extraordinarily Broad

**Where:** License Agreement § 2.6; Prior Draft (no equivalent provision)

**Facts:** Section 2.6 provides: "During the Term and for two (2) years thereafter, Licensee shall not, and shall cause its Affiliates not to, directly or indirectly, develop, license, acquire or distribute any software that performs image reconstruction, denoising or enhancement for **any medical imaging modality anywhere in the world**, other than the Licensed Software."

This provision was **not in the prior draft** (v3 of 10 February 2025 has no competing products restriction). It was added in the final agreement.

**Why it matters:**
- **Scope:** The restriction covers all medical imaging modalities (CT, ultrasound, X-ray, PET, etc.), not just MRI. It covers the entire world, not just the Territory. It binds Affiliates.
- **Duration:** The Term (which could be 3 + 5 + 5 + ... years under the Side Letter) plus 2 years. If the Agreement renews for five years in 2028, the restriction runs to at least 2035.
- **Merger impact:** After the Kestrelline merger, Kestrelline becomes Bodux's parent and therefore an "Affiliate" under § 1.1. If Kestrelline has any existing or pipeline software for image reconstruction, denoising, or enhancement in any modality, the merger could cause an immediate breach of § 2.6.
- **Acquisition impact:** The restriction prohibits Bodux (and its Affiliates) from **acquiring** competing software. This limits M&A options for the combined entity.

**Recommended fix:**
- **Immediately** conduct an internal inventory of all software products and pipelines at Bodux and (to the extent shareable pre-closing) at Kestrelline that could be characterized as performing "image reconstruction, denoising or enhancement for any medical imaging modality." This includes AI/ML tools, even if they are in early R&D.
- In the consent request to Zarun (Issue 2), specifically address § 2.6: confirm that the merger will not cause a breach, or request a carve-out for Kestrelline's existing products (identified by name) that predate the merger.
- If the inventory reveals potential overlaps, negotiate a waiver or amendment to § 2.6 as a condition of Zarun's consent to the Change of Control.
- For the longer term, consider whether the restriction is reasonable and enforceable under New York law. A non-compete of this breadth (all modalities, worldwide, 7+ years) may be challenged as an unreasonable restraint, but the analysis is uncertain in the context of a commercial license agreement between sophisticated parties.

---

## 8. Bodux Is Not an Additional Insured on Products Liability, TEO, or Cyber Policies

**Where:** License Agreement § 16.2; Certificate of Insurance §§ 5.1–5.4, 7, 9.2(b)

**Facts:** Section 16.2 requires only that "Licensor shall cause Licensee to be named as an additional insured under the policy described in Section 16.1(a)"—the CGL policy. The certificate confirms this: the Additional Insured endorsement (CG-AI-ZSL-01) applies only to Section 5.1 (CGL). Bodux is **not** an additional insured on:
- Products Liability (Section 5.2)
- Technology E&O (Section 5.3)
- Cyber Liability (Section 5.4)

The Products Liability policy does include a "Vendors and Licensee Coverage" extension (certificate § 9.2(b)), which covers "vendors and licensees of the Named Insured's products, where the Named Insured has agreed in writing to provide that coverage." However, this extension is "subject to the policy's vendors' exclusions, including exclusions for repackaging or modification of the product by the vendor."

**Why it matters:** If a patient is injured by a reconstruction error (e.g., the AI hallucinates a lesion or suppresses a real one), the resulting product liability claim would be brought against Bodux as the device manufacturer. Bodux's primary protection is the indemnity in § 13.1(b) (Defect causing bodily injury). But if Zarun Software Ltd cannot pay (insolvency), Bodux cannot directly access the products liability insurance. The "Vendors and Licensee" extension might help, but the "repackaging or modification" exclusion creates risk: Bodux integrates LumaRecon into its scanner platform, which could be characterized as "modification."

Similarly, for a cyber incident involving PHI, Bodux cannot directly claim under Zarun's cyber policy. It must rely on § 13.1(c) (indemnity for breach of § 9/DPA) and the Parent Guaranty.

**Recommended fix:**
- Request from Zarun (via the broker) a copy of the Products Liability policy to review the exact wording of the "repackaging or modification" exclusion and the "Vendors and Licensee" extension.
- At the next renewal (1 March 2027), request that Bodux be added as an additional insured on the Products Liability and Cyber policies, or that the "Vendors and Licensee" extension be confirmed in writing to apply to Bodux specifically (satisfying the "agreed in writing" requirement).
- Ensure Bodux's own product liability and cyber insurance programs are adequate to cover the gap if Zarun's policies do not respond.

---

## 9. Claims-Made Insurance Policies Create a Coverage Gap on Non-Renewal

**Where:** Certificate of Insurance §§ 5.2, 5.3, 5.4, 12

**Facts:** Three of the four required policies are on a **claims-made** form:
- Products Liability: claims-made, retroactive date 1 March 2019, automatic 60-day extended reporting period (ERP)
- Technology E&O: claims-made, retroactive date 1 March 2017, (ERP not stated but presumably similar)
- Cyber Liability: claims-made (third-party), retroactive date 1 March 2018

Only the CGL policy is on an **occurrence** form.

The certificate confirms continuity: "Each policy listed at Sections 5.2, 5.3 and 5.4 has been renewed with the same Insurer, on substantially the same terms, and with the same retroactive date as the previous policy. As a result, continuity of claims-made coverage has been maintained" (§ 12).

**Why it matters:** If Zarun allows any of these policies to lapse (non-renewal, cancellation, or failure to pay premium), Bodux loses coverage for claims first made after the policy expires (plus the short ERP). The 60-day automatic ERP on the products liability policy is particularly short: if a patient is injured in February 2028 but does not file a claim until May 2028, and the policy was not renewed on 1 March 2028, the claim falls outside coverage. The optional 72-month ERP is available "on non-renewal" but presumably at additional cost to Zarun, which may not be purchased.

**Recommended fix:**
- Track the policy renewal date (1 March 2027) and confirm receipt of the next renewal certificate by that date, as required by § 16.2.
- Request confirmation from Zarun that it will maintain the same retroactive dates and will purchase the optional extended reporting period if it decides to non-renew any policy.
- Include in the consent request for the Change of Control (Issue 2) a representation that Zarun will maintain all required insurance throughout the Term and for three years thereafter, and that it will notify Bodux at least 90 days before any non-renewal.
- Note that § 16.2 requires 30 days' notice of cancellation or material reduction. The certificate confirms this via endorsement NC-30-ZSL. However, 30 days is short for Bodux to arrange alternative protection. Seek to extend this to 90 days at the next amendment.

---

## 10. Software Safety Class B May Be Inadequate for Diagnostic AI

**Where:** Quality Agreement § 4.1; IEC 62304

**Facts:** Quality Agreement § 4.1 states: "The parties have agreed that the Licensed Software shall be developed and maintained to the requirements applicable to **software safety class B** under IEC 62304, unless Licensee's system-level risk analysis requires a higher class and Licensee notifies Licensor in writing."

Under IEC 62304, Class B is for software that could result in **minor injury** if it fails. Class C is for software that could result in **death or serious injury**. An AI reconstruction engine that produces diagnostic images—where a hallucinated artifact could lead to a missed diagnosis or a false positive—plausibly falls within Class C.

**Why it matters:** If the FDA (or Health Canada) determines during an inspection or 510(k) review that the software should be Class C, and Zarun has been developing to Class B, there could be a significant compliance gap. This could delay regulatory submissions, require rework, or result in inspection observations. The Quality Agreement places the determination on Bodux ("unless Licensee's system-level risk analysis requires a higher class"), but Bodux must actually perform that analysis and notify Zarun if Class C is warranted.

**Recommended fix:**
- Confirm with Bodux's regulatory team whether the system-level risk analysis for the Covered Scanners has been completed and whether it supports Class B or requires Class C for the LumaRecon component.
- If Class C is required (or if the analysis is not yet complete), send written notice to Zarun under § 4.1 promptly, triggering the obligation to "agree in writing a reasonable plan for Licensor to meet the higher class."
- At the November 2026 quality review meeting (Notice Letter § 4.4(a)), raise the safety class question and request Zarun's current IEC 62304 compliance documentation.
- Ensure that the DHF (Quality Agreement § 4.6) reflects the correct safety class and that verification/validation activities are commensurate.

---

## 11. Prior Draft Comparison: Key Changes Favorable to Zarun That Bodux Should Be Aware Of

**Where:** Prior Draft v3 (10 February 2025) vs. Final License Agreement (1 March 2025)

The following changes from the prior draft to the final agreement were **not** flagged in the Notice Letter and may warrant Bodux's attention:

| Change | Prior Draft | Final Agreement | Impact on Bodux |
|---|---|---|---|
| § 15.1 Assignment | Consent "not to be unreasonably withheld" | No reasonableness qualifier; adds "by operation of law or otherwise" | Zarun can withhold consent to assignment/CoC for any reason (or none) |
| § 15.2 Change of Control | **Not present** | CoC deemed assignment; non-consenting party may terminate | New termination right for Zarun triggered by Bodux's merger |
| § 2.6 Competing Products | **Not present** | 2-year post-Term worldwide, all-modality restriction | New non-compete obligation on Bodux and Affiliates |
| § 3.5 Escrow fees | "[Escrow fees: allocation to be agreed.]" | "Escrow fees shall be borne by Licensee" | Bodux pays all escrow costs |
| § 11.2(b) Warranty period | "[twelve (12)] months after acceptance" | "Longer of 12 months after acceptance **and** the support period under § 8.5" | **Favorable to Bodux** – warranty extends 7+ years |
| § 12.6(d) Post-termination support | Bracketed exception for § 12.3 termination | Same exception, but clarified | Neutral |
| § 4.4 Fee Adjustment | **Not present** | Up to 10% annual increase with 30-day dispute window | New cost-inflation mechanism (now in dispute – see Issue 1) |
| § 17.5 Continued Performance | **Not present** | Both parties must continue performing during disputes | Neutral/favorable (prevents Zarun from withholding support during the fee dispute) |

**Why it matters:** The addition of the Change of Control provision (§ 15.2) and the competing products restriction (§ 2.6) are the two most significant changes that create new obligations and risks for Bodux that did not exist in the draft. The removal of "not to be unreasonably withheld" from § 15.1 compounds the CoC risk.

**Recommended fix:**
- No immediate action required (the Agreement is already signed), but these changes should inform the negotiation strategy for the CoC consent (Issue 2) and the competing products inventory (Issue 7).
- If Bodux seeks any amendment to the Agreement (e.g., to fix the Critical Defect definition or the insurance additional insured status), it should consider whether to also seek to reinstate the "not to be unreasonably withheld" language in § 15.1 as a quid pro quo.

---

## 12. Insurance Certificate: Coverage Territory and Suits Requirement

**Where:** Certificate of Insurance § 5.1 (CGL), § 5.2 (Products Liability)

**Facts:**
- CGL (§ 5.1): "Coverage Territory: Worldwide, **provided that suit is brought in the United States, its territories and possessions, Puerto Rico or Canada**, or in any other country if the Named Insured so elects."
- Products Liability (§ 5.2): "Coverage Territory: Worldwide, **including suits brought in the United States and Canada**."

**Why it matters:** The CGL policy's coverage is conditional on where the suit is brought. If a claim arises from a Covered Scanner in Canada and the suit is brought in a Canadian court, coverage applies. But if for some reason the suit is brought in a third country (e.g., a patient sues in their home country outside the US/Canada), the CGL would not respond unless Zarun elects to extend coverage. The Products Liability policy is broader ("Worldwide, including suits in the US and Canada") and does not appear to have the same limitation.

In practice, this is low-risk because the Territory is limited to the US and Canada (§ 2.1) and the governing law/forum is New York (§ 17.2). But it is worth noting.

**Recommended fix:** No action required. Monitor if the Territory is ever expanded.

---

## Summary of Priority Actions

| Priority | Issue | Action | Deadline |
|---|---|---|---|
| **Critical** | Fee Adjustment dispute late (Issue 1) | Review delivery metadata for technical defect; plan for binding increase | Immediate |
| **Critical** | CoC consent not requested (Issue 2) | Send formal consent request to Zarun | Before merger closing (Q1 2027) |
| **High** | Critical Defect definition mismatch (Issue 3) | Propose amendment at Nov 2026 quality review | November 2026 |
| **High** | 5-year renewal / narrow window (Issue 4) | Calendar Non-Renewal Window; assign decision owner | By 1 July 2027 |
| **High** | TEO excludes patents and service credits (Issue 5) | Request policy copy; assess gap | Before 1 March 2027 renewal |
| **Medium** | Parent Guaranty English law (Issue 6) | Engage English counsel for any demand | As needed |
| **Medium** | Competing products breadth (Issue 7) | Internal software inventory; address in CoC consent | Before merger closing |
| **Medium** | Not additional insured on key policies (Issue 8) | Request policy copies; seek endorsement at renewal | Before 1 March 2027 |
| **Medium** | Claims-made coverage gap (Issue 9) | Confirm renewal; request ERP commitment | By 1 March 2027 |
| **Low** | Safety class B vs. C (Issue 10) | Confirm risk analysis; notify Zarun if Class C | At Nov 2026 quality review |