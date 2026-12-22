# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Seidux Interactive Publishing, Inc. – Review of Taboth Game Services LLC Master Services Agreement and Related Documents

---

## Summary

I have reviewed all six documents in the matter folder. I identify nine issues, ranging from a critical timing defect in Seidux's non-renewal notice to insurance and IP-ownership gaps that could cost Seidux significant money or leave it without the protections it believes it has. Issues are prioritized below.

---

## Issue 1 – Non-Renewal Notice Is 11 Days Late (CRITICAL)

**Where:** Order Form No. 1, Section 4.2; Non-Renewal Letter, Sections 1.1–1.3.

**The problem.** Order Form Section 4.2 requires written notice of non-renewal "at least one hundred twenty (120) days before the end of the then-current term." The Initial Term runs from 1 March 2026 to 28 February 2027. Counting back 120 days from 28 February 2027 gives a deadline of **1 November 2026**. Seidux's non-renewal letter is dated **12 November 2026** and, under MSA Section 18.1, is effective one Business Day after dispatch (i.e., 13 November 2026, a Friday). The notice is therefore at least 11–12 days outside the contractual window.

**Why it matters.** If Taboth disputes the timeliness, the Order Form auto-renews for a **36-month Renewal Term** (to approximately 28 February 2030). During that period Seidux is bound by the exclusivity clause (Issue 5 below), the rate-adjustment mechanism (Order Form Section 10.6), and all other terms. Seidux also loses the ability to transition to a different vendor on the timeline it has already communicated internally (Schedule B of the non-renewal letter).

**Recommended fix.**

1. Immediately send a supplemental letter to Taboth (courier + email per MSA Section 18.1) acknowledging the late date, reaffirming the non-renewal election, and requesting that Taboth confirm in writing that it accepts the notice as effective. Frame it as a good-faith, commercially reasonable interpretation given the 11-day delta and the absence of any prejudice to Taboth (it still has ~107 days to wind down).
2. If Taboth resists, consider whether a waiver or estoppel argument is available: Taboth's Account Director (Ms. Venkataraman) is cc'd on the letter and is the relationship manager; if she has acted consistently with a wind-down (e.g., begun transition planning), that may support an argument that Taboth has accepted the notice.
3. In parallel, begin identifying an alternative vendor for QA/localization/player support so that Seidux is not caught without coverage on 1 March 2027 regardless of the outcome.

---

## Issue 2 – Amendment No. 1 Narrows the Definition of "Deliverables," Undermining IP Ownership and Post-Termination Delivery (HIGH)

**Where:** Amendment No. 1, Section 1.1 (replacing MSA Section 1.1 definition of "Deliverables"); MSA Sections 8.2, 5.1, 14.7(a); Order Form Section 5.1 (Deliverables D-1 through D-9).

**The problem.** The original MSA defined "Deliverables" as "all work product that Taboth creates for Seidux under any Order Form, in whatever form or medium." Amendment No. 1 Section 1.1 replaces this with: "the localized text and audio script files and test reports specified as deliverables in an Order Form, in whatever form or medium."

Under the MSA's order of precedence (Section 1.3), the Amendment controls over the Order Form. The narrowed definition captures D-2 (build test reports), D-3 (compliance reports), D-4 (LQA reports), D-5 (localized text), D-6 (audio scripts), and D-7 (recorded audio). It does **not** clearly capture:

- **D-1** – Master test plan and test case library (a "test plan," not a "test report");
- **D-8** – Translation memories and termbases (neither "localized text" nor a "test report");
- **D-9** – Voice talent agreements and releases (neither category).

**Why it matters.**

- **IP ownership (MSA Section 8.2):** Only "Deliverables" are owned by Seidux from the moment of creation, with a work-made-for-hire / assignment backstop. If D-1, D-8, and D-9 fall outside the definition, Taboth may argue it retains ownership of the test case library, translation memories, and termbases. These are valuable assets Seidux will need for post-launch updates and any successor vendor.
- **Acceptance (MSA Section 5):** The acceptance/rejection regime applies to "Deliverables." If the test plan is not a Deliverable, Seidux loses the structured acceptance process for it.
- **Post-termination delivery (MSA Section 14.7(a)):** Taboth's obligation on expiration is to deliver "all Deliverables (complete or in progress)." A narrower definition means Taboth's contractual obligation to hand over the test case library, TMs, and termbases is weaker. The non-renewal letter (Section 4.1) requests these items, but a request is not the same as a contractual entitlement.
- **Player support content:** The Amendment's Schedule 1 (paragraphs 5.1–5.3) requires Taboth to prepare and maintain knowledge base articles, FAQs, and response macros. These are not "localized text," "audio script files," or "test reports," so they likely fall outside the narrowed definition as well.

**Recommended fix.**

1. Negotiate a further amendment (or a side letter) restoring the broader "Deliverables" definition, or at minimum adding "test plans, test case libraries, translation memories, termbases, voice talent agreements, and player support content" to the enumerated categories.
2. If Taboth resists a definition change, add an express IP-assignment and delivery obligation in the Order Form (which, while lower in the precedence hierarchy, can still create a freestanding covenant) covering each of the affected asset types.
3. In the interim, ensure the non-renewal letter's Section 4.1 requests are treated as contractual (not merely aspirational) by obtaining Taboth's written acknowledgment of Schedule A, which already lists TMs, termbases, and test assets.

---

## Issue 3 – Technology E&O Policy Does Not Cover Player Support Services (HIGH)

**Where:** Certificate of Insurance, Section 7.2(e) ("Professional Services Covered") and Section 12.1 ("Operations"); Amendment No. 1, Section 3.1 and Schedule 1; MSA Section 13.1(b).

**The problem.** The TEO policy (EMI-TEO-2286415) covers claims arising from "quality assurance testing, compliance testing, linguistic quality assurance, localization, translation, audio script adaptation, voice-over casting, direction and recording, and related consulting services for interactive entertainment software and video games." **Player support services are not listed.** The certificate was issued 25 February 2026, before Amendment No. 1 (15 July 2026) added player support. The "Operations" description in Section 12.1 likewise omits player support.

MSA Section 13.1(b) requires Taboth to maintain TEO insurance of not less than USD 2,000,000. The policy meets the dollar limit, but if the professional-services description excludes player support, a claim arising from a botched refund, a data mishandling incident in the support queue, or a wrongful account suspension handled by a Taboth agent may fall outside coverage.

**Why it matters.** Player support involves direct consumer interactions, refund decisions, and access to player Personal Data. A single viral incident (e.g., an agent granting a refund outside policy, or a data breach from the support platform) could generate significant liability. If the TEO policy doesn't respond, Seidux's recourse is against Taboth's general assets, subject to the MSA liability cap (Issue 7 below).

**Recommended fix.**

1. Request that Taboth confirm in writing, before the Player Support Commencement Date (1 September 2026), that the TEO policy has been endorsed to include "player support services" or "customer support services for interactive entertainment software" within the covered professional services. Obtain an updated certificate or endorsement.
2. If the insurer will not extend coverage, require Taboth to obtain a separate policy or rider for player support, or negotiate a higher liability cap / additional indemnity in the Amendment for that service line.
3. Add player support to the "Operations" description in the certificate and confirm the cyber policy's "Data Held for Others" provision (Section 7.3(g)) expressly encompasses player Personal Data processed through the Support Platform.

---

## Issue 4 – Insurance Policies Expire Before the Order Form's Initial Term Ends (HIGH)

**Where:** Certificate of Insurance, Section 6.1 (all policies expire 1 January 2027); Order Form Section 4.1 (Initial Term ends 28 February 2027); MSA Section 13.1 (insurance required "during the Term and for at least two (2) years after it").

**The problem.** Every policy on the certificate expires **1 January 2027**. The Initial Term runs to **28 February 2027**. That leaves a gap of approximately two and a half months during which Taboth would be performing Services (including post-launch support and the start of transition) without the insurance the MSA requires. If the non-renewal notice is rejected (Issue 1), the gap extends into a 36-month Renewal Term.

**Why it matters.** A security incident, IP infringement claim, or professional error during January–February 2027 would find no policy response. Seidux's additional-insured status, waiver of subrogation, and the 30-day cancellation notice all lapse with the policies.

**Recommended fix.**

1. Send a written request to Taboth (and its broker, Brannock Halverson) confirming that all required policies will be renewed on or before 1 January 2027, with the same or higher limits, the same additional-insured and waiver-of-subrogation endorsements, and the same 30-day notice provision. Request the renewal certificate by 15 December 2026.
2. If Taboth cannot confirm renewal, treat this as a material breach of MSA Section 13.1 and reserve rights under Section 14.3.
3. Calendar a reminder to request the renewal certificate and to verify that the TEO policy's professional-services description has been updated to include player support (Issue 3).

---

## Issue 5 – Exclusivity Clause Locks Seidux Out of All QA, Localization, and Player Support for Every Title (MEDIUM-HIGH)

**Where:** MSA Section 2.4; MSA Section 1.1 (definitions of "Covered Services" and "Covered Title").

**The problem.** Section 2.4 provides: "During the Term and for twelve (12) months after the end of the Term, Seidux shall not, and shall cause its Affiliates not to, engage any third party to perform, or perform internally, any Covered Services for any Covered Title."

- "Covered Services" = QA testing, localization, **and** player support.
- "Covered Title" = **any** interactive entertainment title developed, published, or distributed by Seidux **or any of its Affiliates**, in **any territory worldwide**.
- "Term" = until the last Order Form expires (MSA Section 14.1).

If the Order Form renews for 36 months (Issue 1), the Term extends to ~2030, and the exclusivity tail runs to ~2031. Even in the base case (Order Form expires 28 February 2027), Seidux cannot use any other vendor—or its own staff—for QA, localization, or player support on **any** of its games until **28 February 2028**.

**Why it matters.** Seidux is a multi-title publisher. This clause effectively gives Taboth a 12-month post-termination monopoly over Seidux's entire QA, localization, and player support function across its whole catalogue. If Seidux launches a new title in 2027, it cannot source QA or localization from anyone else (or do it in-house) for a year after the Taboth relationship ends. This is commercially unreasonable and likely overbroad.

**Recommended fix.**

1. Negotiate an amendment narrowing Section 2.4 to apply only to the specific title(s) identified in an Order Form (i.e., "Covered Title" should mean the title(s) in the applicable Order Form, not all of Seidux's titles).
2. Alternatively, reduce the post-Term tail from 12 months to 3–6 months, and exclude in-house performance (the "or perform internally" language is particularly restrictive for a publisher that may want to build internal QA capacity).
3. If the non-renewal notice is accepted and the Order Form expires in February 2027, the exclusivity still runs to February 2028. Ensure any alternative vendor engagement for Ashfall Reckoning post-launch or for other titles is structured to avoid a breach during that window (e.g., scope the new engagement to "post-28 February 2028" or to titles not yet in development).

---

## Issue 6 – Data Processing Agreements Not Evidenced (MEDIUM)

**Where:** Amendment No. 1, Section 7.2 (Taboth DPA required before 1 September 2026); Kestrovia Agreement, Section 7.4 (DPA required before Personal Data is hosted).

**The problem.**

- **Taboth:** Amendment No. 1 Section 7.2 requires the parties to "enter into those terms under Section 15.2 of the Agreement before the Player Support Commencement Date" (1 September 2026). From that date, Taboth will process player Personal Data (names, emails, platform IDs, purchase histories, device info, communication content) in seven languages across EU and Asian jurisdictions. No DPA or standard contractual clauses appear in the folder.
- **Kestrovia:** Section 7.4 requires "Customer's standard data processing addendum, including any standard contractual clauses required for transfers from the European Economic Area, the United Kingdom or Switzerland, before Personal Data is hosted at any Data Center." The game servers are in Frankfurt (EU) and Tokyo (Japan). Multiplayer player data will be hosted there from the Ready Date (14 September 2026) at the latest. No DPA appears in the folder.

**Why it matters.** Processing EU player data without valid SCCs or an adequate transfer mechanism exposes Seidux to regulatory action (GDPR fines up to 4% of global turnover), player claims, and platform-holder compliance issues. The same applies under UK GDPR and the Swiss FADP. For Kestrovia, the Frankfurt data center makes this particularly acute.

**Recommended fix.**

1. Confirm immediately whether DPAs have been executed but simply not placed in the folder. If not, execute them before the respective go-live dates (1 September 2026 for Taboth player support; 14 September 2026 for Kestrovia hosting).
2. For Kestrovia, ensure the DPA includes SCCs (2021/914 module 2, controller-to-processor) for the Frankfurt and Tokyo data centers, and that Kestrovia's sub-processors (if any) are scheduled.
3. For Taboth, ensure the DPA covers the Madrid facility and any remote freelance translators who may access player data (though Order Form Section 8.3 limits freelancers to text translation with no build access, the player support agents in Madrid will have full data access).

---

## Issue 7 – Liability Cap May Be Inadequate for Early-Term Incidents (MEDIUM)

**Where:** MSA Section 12.1; Order Form Section 10.7 (estimated Initial Term fees ~USD 1,850,000); Amendment No. 1 Section 5.2 (estimated player support fees ~USD 640,000).

**The problem.** The cap is "Fees paid or payable in the 12 months preceding the event giving rise to the claim." If a security incident or IP infringement claim arises in the first few months of the engagement (e.g., a leak of pre-release content in March–April 2026), the "Fees paid or payable in the 12 months preceding" the event could be very small—potentially only a few months of invoices. The cap would be correspondingly low.

The exceptions in Section 12.3 (indemnification, confidentiality breach, data protection breach, fraud/gross negligence/willful misconduct) provide some relief, but a negligent (not grossly negligent) security failure that doesn't rise to a "breach of Section 7 or Section 15" as framed could still be capped at a low number.

**Why it matters.** A pre-release leak of Ashfall Reckoning could cause Seidux to lose millions in marketing spend, platform relationships, and consumer goodwill. If the cap is, say, $200,000 (a few months of fees), Seidux's recovery is trivial relative to its loss.

**Recommended fix.**

1. Negotiate a super-cap for security incidents and confidentiality breaches (e.g., 3× the general cap, or a fixed dollar floor of USD 5,000,000), similar to the Kestrovia agreement's approach in Section 12.3 (3× cap for Section 7 breaches).
2. Alternatively, agree that the cap for the first 12 months of the Order Form shall be no less than the estimated annual Fees (i.e., the $1.85M + $640K estimate), so the cap doesn't ratchet up slowly from zero.
3. Ensure the insurance limits (Issue 4) are calibrated to backstop the cap: the $2M TEO and $2M cyber limits should be sufficient for most scenarios, but a super-cap above $2M would exceed the policy limits.

---

## Issue 8 – Kestrovia Minimum Commitment and Early Termination Charge Create Significant Financial Exposure (MEDIUM)

**Where:** Kestrovia Agreement, Schedule 4, Paragraphs 4 and 5; Section 13.5.

**The problem.**

- **Minimum commitment (Schedule 4 ¶4):** During the 24-month Initial Term (ending ~14 September 2028), Seidux's Monthly Fees cannot fall below 70% of the baseline. The baseline is 134 game servers × $1,150 + 20 matchmaking servers × $1,400 + 4 × ($6,500 + $3,200 + $1,100) = $154,300 + $28,000 + $46,400 = **$228,700/month**. Seventy percent = **$160,090/month** minimum, or ~$38.4M over 24 months.
- **Early termination charge (Schedule 4 ¶5):** If Seidux terminates for convenience under Section 13.5 (90 days' notice), it pays 50% of the minimum commitment for each remaining month. If Seidux terminates at month 12, the charge is 50% × $160,090 × 12 = **~$960,540**.
- **Fees are fixed for the Initial Term** (Schedule 4 ¶7), so there is no inflation adjustment, but there is also no step-down for reduced player counts.

**Why it matters.** If Ashfall Reckoning underperforms at launch and Seidux wants to scale down server capacity or exit the hosting agreement, the minimum commitment and early termination charge create a substantial sunk cost. The 24-month term also extends well beyond the Taboth Order Form (which, if not renewed, ends February 2027), meaning Seidux is committed to Kestrovia even after it has replaced Taboth.

**Recommended fix.**

1. Negotiate a step-down in the minimum commitment after month 12 (e.g., 50% after month 12, 30% after month 18), reflecting the natural decline in server demand post-launch.
2. Add a termination right for chronic underperformance of the game (e.g., if concurrent player count falls below a threshold for 60 consecutive days, Seidux may reduce servers without breaching the minimum commitment).
3. Clarify the interaction between the Kestrovia term and the Taboth Order Form: if Seidux replaces Taboth and the game's service model changes, ensure the hosting agreement can be adjusted without triggering the early termination charge.
4. Designate the launch freeze period under Section 4.4 promptly (30 days' advance notice required). If launch is in Q4 2026, the freeze notice should go out by early October 2026 at the latest.

---

## Issue 9 – Hardware (Development Kits) Insurance Not Evidenced to Seidux (LOW)

**Where:** Certificate of Insurance, Section 12.4; Order Form Section 9.2; MSA Section 4.2.

**The problem.** Seidux is loaning 28 development/test kits (14 PS5, 14 Xbox Series X|S) to Taboth. The certificate notes in Section 12.4 that "physical loss of or damage to that hardware is insured under the Named Insured's separate commercial property policy, which is not evidenced by this certificate and is not required by the written contract." Seidux has not seen that property policy or confirmed the limits, deductibles, or whether the kits are specifically scheduled.

**Why it matters.** PS5 and Xbox development kits are expensive (typically $500–$2,000+ each for dev kits, plus the platform holder's terms may impose replacement obligations). If a kit is lost or damaged and Taboth's property policy has a high deductible or excludes certain perils, Seidux may bear the cost. The MSA makes Taboth a bailee (Section 4.2), which creates a common-law duty of care, but the practical recovery depends on insurance.

**Recommended fix.**

1. Request a copy of Taboth's commercial property policy (or a certificate) confirming that the loaned kits are covered, the sum insured, the deductible, and any exclusions (e.g., theft, accidental damage, transit).
2. Confirm that the kits are covered during transit back to Seidux (the non-renewal letter, Section 5.3, has Seidux arranging collection; the in-transit risk should be clear).
3. Ensure the asset register extract requested in the non-renewal letter (Section 5.2(a), due 15 January 2027) is actually delivered and reconciled.

---

## Additional Observations (No Action Required but Noted)

| Item | Reference | Note |
|---|---|---|
| MSA Section 17.4 (Jury Waiver) | MSA p. 8 | Both parties waived jury trial. Standard for NY commercial agreements. No issue. |
| Order Form Section 6.5 (Service Credits) | Order Form p. 2 | 5% per missed SL, max 15% of monthly fees. Modest but workable. Ensure credits are tracked and applied per the non-renewal letter Section 9.3. |
| Amendment No. 1, Section 8.2 (Partial Termination) | Amendment p. 3 | Seidux can terminate player support alone on 60 days' notice. Useful flexibility if player support underperforms. |
| Kestrovia Section 14.4 (Force Majeure carve-out) | Kestrovia p. 4 | Infrastructure failure and DDoS within mitigation capacity are not force majeure. Favors Seidux. |
| Non-Renewal Letter, Section 13.2 | Letter p. 3 | Correctly states that the letter's logistical requests do not amend the Agreement. Good hygiene. |

---

## Recommended Next Steps (Priority Order)

1. **Today:** Send supplemental non-renewal letter (Issue 1) and request Taboth's written acceptance.
2. **This week:** Request updated TEO endorsement covering player support (Issue 3) and confirmation of insurance renewal before 1 January 2027 (Issue 4).
3. **Before 1 September 2026:** Execute Taboth DPA (Issue 6).
4. **Before 14 September 2026:** Execute Kestrovia DPA with SCCs (Issue 6); designate Kestrovia launch freeze period (Issue 8).
5. **Before 15 December 2026:** Open negotiation on the "Deliverables" definition (Issue 2) and exclusivity scope (Issue 5). Frame as conditions of an orderly transition.
6. **Ongoing:** Track Kestrovia minimum commitment exposure and model step-down scenarios (Issue 7, 8).