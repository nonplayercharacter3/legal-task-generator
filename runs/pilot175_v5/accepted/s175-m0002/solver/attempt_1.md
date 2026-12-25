# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Gaivan Therapeutics, Inc. – Doutal Systems, LLC Software License: Issue Identification and Recommended Fixes

---

## 1. Chronic Failure Termination Notice Appears to Be Four Days Late — Potential Waiver of Termination Right

**Documents:** Schedule 2, § 5.2; Data Processing Addendum (DPA), § 14.1

**Issue.** Schedule 2 § 5.2 provides that, upon a Chronic Failure (Availability below 99.5% in three consecutive calendar months, per § 5.1), Licensee must deliver written notice of termination "within 45 days after the last day of the third consecutive month, failing which Licensee's right to terminate under this Section 5.2 in respect of that Chronic Failure shall be deemed waived."

The DPA § 14.1 references Gaivan's notice dated **September 18, 2026**, asserting a Chronic Failure for the calendar months of **May, June, and July 2026**. The last day of the third consecutive month is **July 31, 2026**. Forty-five days after July 31, 2026 is **September 14, 2026**. The notice was therefore delivered **four days after the deadline**.

The waiver language is express and unambiguous: the right "shall be deemed waived." The DPA's reservation-of-rights clause (§ 14.1) states that Gaivan enters the DPA "without prejudice to" the notice and its termination right, and § 14.2 confirms that execution of the DPA does not constitute a waiver. However, a reservation of rights in a subsequently negotiated document does not override an express contractual waiver that has already occurred by operation of the deadline.

**Why it matters.** This is Gaivan's principal negotiated exit right for sustained underperformance. If the termination right is deemed waived, Gaivan is locked into the Agreement (and the 5-year auto-renewal cycle) despite three consecutive months of sub-standard availability on a system that supports its FDA pharmacovigilance obligations. Gaivan would be limited to service credits (capped at 40% of the Monthly Fee per month under Schedule 2 § 4.3) and a potential material-breach termination under License Agreement § 12.3 (which requires a 30-day cure period and a different factual showing).

**Recommended fix.**
- (a) Immediately obtain the monthly service reports for May, June, and July 2026 to confirm the actual Availability figures and verify that the Chronic Failure threshold was in fact met in each month.
- (b) Assess whether the Chronic Failure also constitutes a **material breach** under License Agreement § 12.3. If so, Gaivan can terminate on 30 days' notice after a cure demand — a path that does not depend on the § 5.2 deadline. The DPA § 14.1 reservation of rights supports the position that Gaivan has not abandoned its remedies.
- (c) Consider whether the four-day delay is excusable under any theory (e.g., if the notice was prepared by September 14 but delivered by overnight courier on September 15, the "deemed given" rule in License Agreement § 18.4(b) — one Business Day after deposit — might pull the effective date back). This requires confirming the actual dispatch date and method.
- (d) If the § 5.2 right is lost, negotiate a **forbearance or standstill** with Doutal while Gaivan evaluates its options, leveraging the DPA's acknowledgment of the Chronic Failure as leverage.

**Flag:** I cannot resolve from the documents whether the notice was in fact late (the dispatch date and method are not stated) or whether the Availability figures truly fell below 99.5% in all three months. Both require confirmation from Gaivan's records.

---

## 2. Worldwide Exclusivity Restriction vs. US-Only License — Asymmetric Lock-In

**Documents:** License Agreement § 2.1, § 3.4, § 1.1 (definition of "Territory"); Schedule 2 § 1.3; Schedule 1 § 2

**Issue.** The license grant in § 2.1 is limited to use "solely at and from the Licensed Sites in the United States." Schedule 1 § 2 identifies two US sites (Lexington, MA and Morrisville, NC). However, § 3.4 provides: "During the Term, Licensee shall not, and shall cause its Affiliates not to, license, develop or use any Competing Solution **in the Territory**." The defined term "Territory" is incorporated by reference from Schedule 2 § 1.3, which states: "'Territory' means **worldwide**, being every jurisdiction in which Licensee or its Affiliates conduct pharmacovigilance activities."

The result is that Gaivan and its Affiliates are prohibited from using any competing pharmacovigilance platform **anywhere in the world**, yet Gaivan is only licensed to use VigilCore at **two US facilities**. If Gaivan or an Affiliate has (or develops) pharmacovigilance operations outside the United States, it cannot use VigilCore there (no license) and cannot use a competing solution there (exclusivity restriction).

**Why it matters.** This is a significant strategic constraint. If Gaivan acquires a foreign product, expands into international markets, or has an Affiliate conducting PV activities abroad, it is contractually barred from implementing an alternative PV system in that jurisdiction. The restriction also covers Gaivan's Affiliates, which could capture entities Gaivan does not currently control but may acquire. The "Competing Solution" definition (§ 1.1) is broad: "any software, platform or hosted service... that performs or is designed to perform adverse-event intake, case-processing or safety-reporting functions."

**Recommended fix.**
- Negotiate an amendment to § 3.4 to limit the exclusivity to the **Licensed Sites** or to the **United States**, aligning it with the territorial scope of the license grant.
- Alternatively, add a carve-out permitting Gaivan and its Affiliates to use Competing Solutions in jurisdictions where the Licensed Software is not made available under this Agreement.
- If Doutal resists, seek a mutual agreement that the Territory for purposes of § 3.4 is coextensive with the Licensed Sites.

**Flag:** I cannot determine from the documents whether Gaivan currently has any non-US pharmacovigilance activities or Affiliates conducting such activities. If it does not, the practical risk is lower, but the restriction still impairs future flexibility.

---

## 3. Parent Guaranty Terminates Automatically on Any Permitted Assignment — Combined with Licensor's Unrestricted Assignment Right

**Documents:** Pentacrest Parent Guaranty § 6.1(b); License Agreement § 17.2

**Issue.** Guaranty § 6.1(b) provides that the Guaranty terminates automatically on "the effective date of any assignment or transfer of the License Agreement by the Licensor that is permitted under the License Agreement." License Agreement § 17.2 permits Licensor to assign "to any person without Licensee's consent, including by way of merger, consolidation, change of control or sale of all or any part of its assets or equity."

These two provisions operate together to mean: if Doutal is acquired, merges, sells its assets, or undergoes any change of control, Pentacrest's guaranty of Doutal's obligations **disappears automatically**, and Gaivan has no consent right, no notice-and-objection mechanism, and no replacement-guaranty requirement. Gaivan would then be looking solely to the credit of whatever entity holds Doutal's obligations — which could be a shell, a distressed acquirer, or a foreign entity with no US assets.

**Why it matters.** Gaivan negotiated a parent guaranty (Recital D of the License Agreement; Guaranty Recital C) as a condition of entering the deal. The guaranty is Gaivan's primary credit protection given that Doutal is an LLC subsidiary. The automatic termination on assignment eviscerates that protection at the moment of greatest risk (a change of control often precedes service degradation or abandonment of the product line). Given that Gaivan is already experiencing Chronic Failure, the risk of a distressed sale or strategic pivot by Pentacrest/Doutal is elevated.

**Recommended fix.**
- Negotiate an amendment to Guaranty § 6.1(b) to require that, as a condition to any permitted assignment, the assignee (or its parent) deliver a **replacement guaranty** on terms no less favorable to Gaivan, or that the assignment be subject to Gaivan's **prior written consent** (which Gaivan may withhold if no replacement guaranty is provided).
- Alternatively, amend License Agreement § 17.2 to require Licensor's consent for assignments to entities that do not maintain a parent guaranty in favor of Licensee.
- Add a **change-of-control notification** obligation with a cure period (e.g., 60 days to deliver a replacement guaranty) before the assignment becomes effective.

**Flag:** The Guaranty § 3.4 consent-to-amendments provision states that the Guarantor consents to amendments of the Obligor Documents, "provided that no such amendment or modification shall increase the Maximum Liability without the Guarantor's prior written consent." This means Gaivan can amend the License Agreement's assignment clause without Pentacrest's consent (as long as the Maximum Liability doesn't increase), which is helpful for the fix above.

---

## 4. Data Processing Addendum Executed 18 Months After the License Agreement — Gap in Data Protection Terms

**Documents:** License Agreement (Effective Date: February 1, 2025), § 10.1; DPA (Addendum Date: October 5, 2026), Recital C

**Issue.** The License Agreement took effect on **February 1, 2025**. Section 10.1 requires Licensor to "Process Personal Data only on Licensee's documented instructions and in accordance with Applicable Law **and the DPA**." However, the DPA was not executed until **October 5, 2026** — approximately **20 months** later. During the interim period (from Go-Live through October 4, 2026), Licensor was Processing Personal Data (including Sensitive Data such as patient health information, per DPA Annex A § 7) without the benefit of the DPA's specific terms on subprocessors, security measures, data location, breach notification procedures, data subject rights, and deletion standards.

**Why it matters.**
- **Regulatory exposure for Gaivan.** As the controller/business, Gaivan is responsible under state privacy laws (CCPA/CPRA, VCDPA, etc., as enumerated in DPA § 1.1) for ensuring its service providers process data lawfully. The absence of a DPA during the initial 20 months could be cited by a regulator as a failure of Gaivan's vendor management and data governance.
- **Ambiguity in Licensor's obligations.** Without the DPA in force, the security and processing standards were governed only by License Agreement § 10 (which is less detailed than the DPA and its Annexes). If a data breach occurred during the gap period, there would be arguments about which standards applied.
- **Subprocessor authorization.** DPA § 6.1 authorizes specific subprocessors "as of the Addendum Date." It is unclear whether the subprocessors listed in Annex C (Ardent, Tessaline, Brightmeadow) were in use before October 5, 2026, and if so, under what authorization.

**Recommended fix.**
- Confirm with Gaivan's PV and information security teams whether any data incidents or regulatory inquiries arose during the February 2025 – October 2026 gap period.
- If the gap is confirmed, consider whether Gaivan should seek a **retroactive acknowledgment** from Doutal that the DPA terms apply to Processing from the Go-Live Date (or at minimum from the date the system first processed Personal Data), to close the regulatory gap.
- Going forward, ensure that any future DPA amendments or new subprocessor additions are documented promptly.

**Flag:** I cannot determine from the documents when the Go-Live Date actually occurred (License Agreement § 4.4 defines it as the date Licensee accepts the final Implementation deliverable and completes validation). The Implementation Plan is not in the folder.

---

## 5. Guaranty Maximum Liability ($3.72M) Is Lower Than Potential Uncapped Exposure Under the License Agreement

**Documents:** Guaranty § 2.2; License Agreement §§ 15.2, 15.3, 14.1

**Issue.** The Guaranty caps Pentacrest's aggregate liability at **$3,720,000** (§ 2.2), which equals 3× the Annual License Fee. The License Agreement's general liability cap (§ 15.2) is also 3× the Annual License Fee. However, § 15.3 carves several categories **out** of the cap, including:
- (a) indemnification obligations (§ 14);
- (c) Licensor's breach of § 10 (data protection, security, GxP compliance) or the DPA;
- (d) gross negligence, fraud, or willful misconduct.

For these carved-out items, Gaivan's contractual recovery from Doutal is theoretically **uncapped**. But the Guaranty's Maximum Liability remains fixed at $3,720,000 regardless. In a catastrophic security incident or GxP compliance failure (e.g., loss of audit trail integrity, failure of electronic signature controls), Gaivan's actual losses could substantially exceed $3.72M (regulatory fines, re-entry of data, business interruption, notification costs), yet its recovery from Pentacrest would be capped.

**Why it matters.** The gap between uncapped contractual liability and the capped guaranty means that for the most severe failure scenarios — precisely those most likely in a pharmacovigilance context — Gaivan's credit protection is insufficient. The Tech E&O insurance ($5M per claim) partially fills this gap, but insurance is subject to policy exclusions, the claims-made structure, and the insurer's creditworthiness.

**Recommended fix.**
- Negotiate an increase in the Maximum Liability, or a carve-out from the Maximum Liability for the same categories that are carved out from the License Agreement's cap (i.e., § 15.3 items).
- If Pentacrest resists increasing the cap, require that the Tech E&O policy limits be increased to at least $10M, or that Gaivan be named as an additional insured under the Tech E&O policy (see Issue 6 below).
- At minimum, confirm that the $3.72M cap is calculated on the **then-current** Annual License Fee (which increases 8% per Renewal Term under § 7.4), not the initial $1,240,000. The Guaranty § 2.2 states "$3,720,000" as a fixed number, which suggests it is tied to the initial fee. If the fee increases to $1,339,200 in the first Renewal Term, the 3× multiplier would yield $4,017,600, but the Guaranty cap would remain at $3,720,000.

**Flag:** I cannot confirm from the documents whether the Maximum Liability was intended to be fixed or to track the Annual License Fee. The use of a specific dollar amount rather than a formula suggests it is fixed, but this should be clarified.

---

## 6. Gaivan Is Not an Additional Insured Under the Technology E&O / Cyber Policy — The Most Relevant Coverage

**Documents:** License Agreement § 16.2; Certificate of Insurance § 5.2, § 10.2

**Issue.** License Agreement § 16.2 requires Licensor to name Gaivan as an additional insured only under the policies in § 16.1(a) (CGL) and § 16.1(d) (Umbrella). The Certificate of Insurance confirms this: Gaivan is additional insured under the CGL (endorsement CG 20 26) and the Umbrella (endorsement ASE-UMB AI 04), but the Technology E&O / Network Security and Privacy Liability policy (Insurer B, Halberd Specialty, Policy No. TEO-HS-0094417) shows **"N"** in the "Addl Insd" column.

The Tech E&O / Cyber policy is the most directly relevant coverage for the risks Gaivan faces under this Agreement: software failure, data breach, privacy violation, and regulatory penalties. By not being an additional insured, Gaivan cannot make a direct claim under that policy. It must rely on (a) the contractual indemnity in License Agreement § 14.1(b) (for Security Incidents caused by Licensor's breach of § 10 or the DPA), (b) the Guaranty (capped at $3.72M), and (c) the general liability cap (which does not apply to § 10/DPA breaches per § 15.3(c)).

**Why it matters.** In a data breach scenario, Gaivan would need to sue Doutal for indemnification, then hope that Doutal is solvent and that the Halberd policy responds. If Doutal is insolvent (a Bankruptcy Event), Gaivan's claim becomes an unsecured creditor claim in bankruptcy, and the Guaranty (if still in force) is the only direct recovery path — but it is capped at $3.72M. Being an additional insured under the Tech E&O policy would give Gaivan a direct right to claim on the $5M policy without depending on Doutal's solvency.

**Recommended fix.**
- Negotiate an amendment to License Agreement § 16.2 to require Gaivan to be named as an additional insured under the Tech E&O / Cyber policy as well.
- If the insurer will not agree to additional insured status (some cyber policies are resistant), request that the policy include a **loss payee** or **direct action** provision in favor of Gaivan.
- At minimum, require that the Tech E&O policy include a **waiver of subrogation** in favor of Gaivan (the current certificate shows "N" for subrogation waiver on the Tech E&O policy as well).

**Flag:** The Certificate of Insurance § 10.5 states that the Tech E&O policy's network security and privacy insuring agreements "are not subject to any sublimit below the Each Claim limit," which is favorable. However, the policy is **claims-made** (§ 7.1), meaning coverage depends on the claim being made and reported during the policy period (or an extended reporting period). If the policy is cancelled or not renewed, there is a risk that late-reported claims fall outside coverage.

---

## 7. Auto-Renewal into Five-Year Terms with a Narrow 10-Business-Day Non-Renewal Window

**Documents:** License Agreement §§ 1.1 (definitions of "Renewal Term" and "Non-Renewal Window"), 12.1, 12.2, 7.4

**Issue.** The Initial Term is **3 years** (§ 12.1), expiring February 1, 2028. Upon expiration, the Agreement auto-renews for successive **60-month (5-year) Renewal Terms** (§ 1.1, "Renewal Term"). The only way to avoid renewal is to deliver written notice of non-renewal during the **Non-Renewal Window**: 10 consecutive Business Days beginning 210 days before the last day of the then-current term (§ 1.1).

For the Initial Term ending February 1, 2028, the Non-Renewal Window opens approximately **July 16, 2027** (210 days before February 1, 2028) and closes approximately **July 29, 2027** (10 Business Days later). If Gaivan misses this ~2-week window, it is locked in for **5 additional years** at an **8% fee increase** (§ 7.4), with the same (or worse) service levels.

**Why it matters.** The asymmetry between the 3-year Initial Term and the 5-year Renewal Terms, combined with the narrow window, creates a significant "lock-in" risk. Given that Gaivan is already experiencing Chronic Failure, the risk that service levels will not improve by mid-2027 is real. A 5-year commitment at escalating fees for an underperforming system is a poor outcome. Additionally, the 8% annual fee increase compounds: the Renewal Term fee would be $1,339,200, and the next would be $1,446,336.

**Recommended fix.**
- Calendar the Non-Renewal Window immediately (target: begin internal review by **April 2027** to ensure notice is prepared and delivered well before July 2027).
- Negotiate an amendment to reduce the Renewal Term to **3 years** (matching the Initial Term) or to extend the Non-Renewal Window to **30 Business Days**.
- Add a provision that if a Chronic Failure occurs during the final 12 months of a term, the Non-Renewal Window is extended by 60 days (to account for the time needed to evaluate and prepare notice).
- Consider negotiating a **most-favored-nation** or **price-protection** clause so that the 8% increase does not apply if Doutal offers lower pricing to comparable customers.

---

## 8. Implementation Plan Not in the Folder — Acceptance Criteria and Milestones Unknown

**Documents:** License Agreement § 4.1, § 4.3; Schedule 1 § 4

**Issue.** Section 4.1 required the parties to agree on a written Implementation Plan within 30 days of the Effective Date (by **March 3, 2025**). The Plan was to set out "tasks, deliverables, milestones, acceptance criteria, data migration activities, interfaces and respective responsibilities." The Implementation Plan is **not in the folder**. Schedule 1 § 4 sets the fixed Implementation fee at $385,000 with at least 20% payable upon acceptance of the final deliverable, but the milestone payment schedule is to be "in accordance with the Implementation Plan."

**Why it matters.** Without the Implementation Plan, I cannot assess:
- Whether all milestones were met or accepted;
- The acceptance criteria that govern whether deliverables conform;
- The data migration specification (relevant to License Agreement § 4.2, which requires migration of historical ICSR records and audit trail data);
- The basis for any fee disputes or acceptance failures.

Given that the system is in production (evidenced by the Chronic Failure assertion for May–July 2026), the Implementation Plan was presumably agreed and executed. But its absence from the deal folder is a documentation gap.

**Recommended fix.**
- Request the executed Implementation Plan from Gaivan's file.
- Confirm that all milestones were accepted and that the final 20% of the Implementation fee was paid (or that the acceptance conditions were met).
- Verify that the data migration reconciliation reports required by § 4.2 were delivered and that Gaivan verified completeness and accuracy.

**Flag:** Cannot be resolved from the documents provided.

---

## 9. Tech E&O Policy Is Claims-Made — Risk of Coverage Gap on Termination

**Documents:** Certificate of Insurance §§ 7.1, 7.4, 7.5

**Issue.** The Halberd Tech E&O / Cyber policy is written on a **claims-made and reported** basis (§ 7.1). Coverage applies only to claims that are both made **and reported** during the policy period (February 1, 2026 – February 1, 2027) or during an extended reporting period. The retroactive date is June 1, 2019 (§ 7.4), which is favorable (covers all relevant occurrences). However, if the policy is not renewed after February 1, 2027, or if it is cancelled, claims arising from events during the policy period but **reported after expiration** would not be covered unless Gaivan or Doutal purchases the optional 36-month extended reporting period (§ 7.5).

**Why it matters.** If Gaivan terminates the Agreement (e.g., for Chronic Failure or material breach) and the transition period extends beyond February 1, 2027, there is a window in which a data breach or service failure occurring during the transition might not be covered by the Tech E&O policy if the claim is not reported before the policy expires. This is particularly acute given that § 13.2 provides for up to 12 months of transition assistance — a transition starting in, say, November 2026 would run through November 2027, well past the current policy period.

**Recommended fix.**
- Require that License Agreement § 16.1 be amended to obligate Licensor to maintain the Tech E&O / Cyber policy (with the same or greater limits) **throughout the Transition Period**, not just the Term.
- Alternatively, require that Licensor purchase the extended reporting period at its own cost if the Agreement is terminated before the policy period ends.
- Confirm that the next renewal certificate (due around January/February 2027) is received and that the retroactive date is maintained without interruption.

---

## 10. DPA Subprocessor List May Not Reflect Current State

**Documents:** DPA § 6.1, Annex C; License Agreement § 10.7

**Issue.** DPA Annex C lists three authorized subprocessors "as of the Addendum Date" (October 5, 2026): Ardent Cloud Infrastructure, Tessaline Support Services, and Brightmeadow Translation Partners. License Agreement § 10.7(b) requires 30 days' prior written notice of any new subprocessor with access to Licensee Data, and DPA § 6.2–6.3 provide an objection mechanism.

However, the system has been in production since at least early 2026 (given the Chronic Failure for May–July 2026). It is possible that subprocessors were added or changed between Go-Live and the DPA execution date without the notice-and-objection process that the DPA (and § 10.7) requires. The DPA § 6.1 authorizes the listed subprocessors "as of the Addendum Date," which could be read as a retroactive ratification of any subprocessors in use at that time — but it does not address subprocessors that were used and then removed before October 5, 2026.

**Why it matters.** If an unauthorized subprocessor accessed Personal Data (particularly Sensitive Data) before the DPA was in force, Gaivan may have a data protection compliance issue under state privacy laws, and the subprocessor's actions may not be covered by the security measures in DPA Annex B or the insurance policies.

**Recommended fix.**
- Request from Doutal a complete log of all subprocessors that have had access to Licensee Data since Go-Live, with dates of onboarding and offboarding.
- Confirm that each subprocessor was bound by written data protection obligations no less protective than the DPA (per § 10.7(c) and DPA § 6.4).
- If any unauthorized subprocessor is identified, assess whether a Personal Data Breach notification obligation was triggered.

**Flag:** Cannot be resolved from the documents provided.

---

## 11. NDA Non-Solicitation Period Expiring — Personnel Mobility Risk

**Documents:** NDA §§ 10.1, 12.1

**Issue.** The NDA's Disclosure Period is 2 years from September 16, 2024, expiring **September 16, 2026**. The non-solicitation restriction (§ 12.1) applies "during the Disclosure Period and for twelve (12) months thereafter," i.e., until **September 16, 2027**. After that date, either party may solicit the other's employees without restriction.

**Why it matters.** Given the current performance issues and the possibility of termination or transition, Gaivan may need to hire Doutal personnel (e.g., for knowledge transfer during a transition). Conversely, if Gaivan terminates and moves to a new vendor, Doutal personnel with institutional knowledge of Gaivan's PV workflows could be recruited by that new vendor. The non-solicitation protection expires in roughly 11 months.

**Recommended fix.**
- If Gaivan anticipates needing to hire Doutal personnel for transition purposes, do so before September 16, 2027 (while the non-solicitation is still in force, which protects Gaivan's existing employees from being solicited by Doutal).
- Consider whether to negotiate a separate non-solicitation or non-compete in connection with any termination or transition agreement.
- Note that the NDA's confidentiality obligations (§ 10.2) continue for 5 years after the Disclosure Period (until September 16, 2031) for general Confidential Information, and indefinitely for Personal Information and Safety Information — so the protection against misuse of Gaivan's data outlasts the non-solicitation.

---

## 12. License Agreement § 18.6 Order of Precedence Does Not Address the Guaranty or NDA

**Documents:** License Agreement § 18.6; Guaranty § 1.1; NDA § 9.2

**Issue.** The order of precedence in § 18.6 covers only three documents: DPA → License Agreement → Service Level Schedule. The Guaranty and the NDA are not included in the precedence chain. The Guaranty § 1.1 states that capitalized terms "have the meanings given to them in the License Agreement," and the NDA § 9.2 states that rights and obligations "shall be only those set out in the Definitive Agreement" (i.e., the License Agreement).

In practice, this is unlikely to create a conflict because the Guaranty and NDA are ancillary documents. However, if a dispute arises over, e.g., the definition of "Security Incident" (defined in the License Agreement § 1.1) and the Guarantor argues that the term should be construed differently in the context of the Guaranty, there is no express precedence rule to resolve it.

**Why it matters.** Low practical risk, but worth noting for completeness. The Guaranty's definition of "Obligor Documents" (§ 1.1) includes the License Agreement, its Schedules, and the DPA — so the DPA's precedence over the License Agreement (for Personal Data matters) flows through to the Guaranty.

**Recommended fix.** No immediate action required. If a dispute arises, the general principle that specific terms control over general ones, and the Guaranty's incorporation of License Agreement definitions, should resolve most issues.

---

## 13. User Entitlements — 25-User Cap for Third-Party Service Providers May Be Insufficient

**Documents:** Schedule 1 § 3; License Agreement § 2.3, § 3.3

**Issue.** The Annual License Fee includes 150 named Authorized Users, of which **not more than 25** may be employed or engaged by third-party service providers (CROs, PV outsourcing vendors) under § 2.3. Additional users cost $4,800 per user per contract year (§ 3.3, Schedule 1 § 3).

**Why it matters.** Pharmacovigilance operations at a specialty pharma company often rely heavily on CROs for case processing, medical writing, and signal detection. If Gaivan's CROs require more than 25 named users on the system, the overage costs add up quickly (e.g., 50 additional CRO users = $240,000/year). Moreover, the 25-user cap is for **named** users — if CRO personnel turn over frequently, Gaivan must manage credential deactivation (§ 3.2) and re-provisioning, which is operationally burdensome.

**Recommended fix.**
- Assess current and projected CRO user needs. If the 25-user cap is likely to be exceeded, negotiate an increase in the included CRO user entitlement or a reduction in the per-user overage rate.
- Consider whether a "floating user" or "concurrent user" model would be more appropriate for CRO access (the current model appears to be named-user only).
- Confirm that the 25-user cap applies per contract year and resets annually (the documents are silent on whether unused CRO user entitlements carry over).

**Flag:** I cannot determine from the documents how many CRO users Gaivan currently has or projects to need.

---

## 14. DPA § 14.1 Reservation of Rights — Strategic Implication for Negotiations

**Documents:** DPA §§ 14.1, 14.2

**Issue.** The DPA was executed on October 5, 2026, and includes an express reservation of rights (§ 14.1) referencing the September 18, 2026 Chronic Failure notice. Section 14.2 confirms that execution of the DPA, continued performance, or acceptance of any Service Credit does not constitute a waiver.

The strategic implication is that **Doutal agreed to execute a new DPA while acknowledging that Gaivan had asserted a Chronic Failure and reserved termination rights.** This is significant because:
- It provides evidence that Doutal was on notice of the performance issues when it agreed to the DPA terms (including the security measures in Annex B and the subprocessor authorizations in Annex C).
- It limits Doutal's ability to argue that Gaivan "cured" the relationship by entering into the DPA or by continuing to use the system.
- It supports Gaivan's position that the Chronic Failure was real and material, even if the § 5.2 termination deadline was missed.

**Why it matters.** This reservation of rights is Gaivan's strongest card in any negotiation with Doutal regarding the Chronic Failure. It should be leveraged to extract concessions (e.g., a service improvement plan, a fee credit, an amendment to the exclusivity clause, or a negotiated exit).

**Recommended fix.**
- Do not take any action that could be construed as a waiver (e.g., do not accept a "cure" from Doutal without reserving rights in writing).
- Use the DPA's acknowledgment as leverage in any renegotiation.
- If pursuing a material-breach termination under § 12.3, cite the DPA § 14.1 as evidence that the Chronic Failure was not cured and that Gaivan has consistently asserted its rights.

---

## 15. Missing Documents and Unresolved Questions

The following items cannot be resolved from the six documents in the folder:

| # | Item | Why It Matters |
|---|---|---|
| 15.1 | **Implementation Plan** (required by License Agreement § 4.1) | Needed to verify milestone acceptance, data migration completeness, and fee payment status. |
| 15.2 | **Monthly Service Reports for May, June, July 2026** (Schedule 2 § 8.1) | Needed to confirm actual Availability figures and verify the Chronic Failure assertion. |
| 15.3 | **Gaivan's September 18, 2026 notice** (referenced in DPA § 14.1) | Needed to confirm the exact dispatch date, method, and content of the Chronic Failure notice (critical for the late-notice analysis in Issue 1). |
| 15.4 | **Go-Live Date** (License Agreement § 4.4) | Needed to determine when service levels commenced (Schedule 2 § 1.5) and when the DPA gap period began. |
| 15.5 | **Any Change Orders or SOWs** for Professional Services | Needed to assess total fees paid and any scope changes. |
| 15.6 | **Doutal's current corporate structure / Pentacrest's financial statements** (Guaranty § 9.2) | Needed to assess Guarantor's ability to perform. |
| 15.7 | **Whether Gaivan has any non-US PV activities or Affiliates with PV operations** | Critical to assess the practical impact of the worldwide exclusivity (Issue 2). |
| 15.8 | **Current CRO user count and projected needs** | Needed to assess the 25-user cap (Issue 13). |

---

## Summary of Recommended Actions (Priority Order)

| Priority | Action | Deadline / Trigger |
|---|---|---|
| **1** | Confirm dispatch date and method of the September 18, 2026 Chronic Failure notice; assess whether the 4-day delay is excusable | Immediately |
| **2** | Obtain monthly service reports for May–July 2026 to verify Availability figures | Immediately |
| **3** | Calendar the Non-Renewal Window (opens ~July 16, 2027); begin internal renewal/non-renewal decision by April 2027 | April 2027 |
| **4** | Negotiate amendment to § 3.4 (exclusivity) to align Territory with Licensed Sites | Next amendment opportunity |
| **5** | Negotiate amendment to Guaranty § 6.1(b) to require replacement guaranty on assignment | Next amendment opportunity |
| **6** | Negotiate additional insured status under Tech E&O policy | Next insurance renewal (Jan/Feb 2027) |
| **7** | Request executed Implementation Plan and data migration reconciliation reports from Gaivan's file | Immediately |
| **8** | Request subprocessor log from Go-Live to present from Doutal | Immediately |
| **9** | Assess whether to pursue material-breach termination under § 12.3 as alternative to the (potentially waived) § 5.2 right | Within 30 days of confirming the late-notice issue |
| **10** | Negotiate amendment to License Agreement § 16 to require Tech E&O coverage through the Transition Period | Before any termination decision |