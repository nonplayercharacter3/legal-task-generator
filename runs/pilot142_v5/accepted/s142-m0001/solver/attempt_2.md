# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Seidux Interactive Publishing, Inc. – Review of Taboth Game Services LLC Master Services Agreement and Related Documents

---

## Summary

I have reviewed all six documents in the matter folder. I identify **four critical issues**, **four high-priority issues**, and **five medium-to-lower priority issues**. The most urgent matter is that Seidux's non-renewal notice appears to have been sent **12 days after the contractual deadline**, which likely means Order Form No. 1 has automatically renewed for a 36-month term.

---

## CRITICAL ISSUES

### 1. Non-Renewal Notice Appears Late – Order Form Likely Auto-Renewed for 36 Months

**Where:** Order Form No. 1, § 4.2; Non-Renewal Letter, § 1.1–1.2

**Issue:** Section 4.2 of Order Form No. 1 requires written notice of non-renewal "at least one hundred twenty (120) days before the end of the then-current term." The Initial Term runs from 1 March 2026 for 12 months, ending **28 February 2027**. Counting back 120 days from 28 February 2027 gives a deadline of **31 October 2026**. The non-renewal letter is dated **12 November 2026** – 12 days after the deadline.

**Why it matters:** If the notice was not timely, the Order Form has likely renewed automatically for a **36-month Renewal Term** (i.e., until approximately 28 February 2030). This would lock Seidux into the exclusivity obligation (MSA § 2.4), the rate adjustment mechanism (Order Form § 10.6), and all other terms for three years. It also undermines the transition plan set out in the non-renewal letter.

**Recommended fix:**
- **Immediately** confirm whether Taboth has accepted the notice as effective (e.g., by acknowledging it or continuing to perform as if the term is ending). If Taboth treats the Order Form as expiring on 28 February 2027, document that acceptance in writing.
- If Taboth asserts the renewal, evaluate whether the 12-day delay is curable (e.g., by argument that the notice was dispatched before the deadline even if dated after it – check the courier tracking date).
- In parallel, prepare a fallback: if the 36-month renewal has triggered, Seidux's exit options are (a) termination for material breach under MSA § 14.3, (b) negotiating a mutual release, or (c) exercising the partial termination right for Player Support Services under Amendment No. 1, § 8.2 (60 days' notice) to at least shed that component.
- Going forward, implement a contract management calendar with alerts at 180, 150, and 120 days before any auto-renewal deadline.

---

### 2. Amendment No. 1 Narrows the Definition of "Deliverables," Creating IP and Contractual Gaps

**Where:** Amendment No. 1, § 1.1; MSA §§ 5, 8.2, 10.1, 14.7(a); Order Form No. 1, § 5.1

**Issue:** The original MSA defined "Deliverables" as "all work product that Taboth creates for Seidux under any Order Form, in whatever form or medium." Amendment No. 1, § 1.1 replaces this with: "the localized text and audio script files and test reports specified as deliverables in an Order Form, in whatever form or medium."

The Order Form lists nine deliverables (D-1 through D-9). Under the narrowed definition, the following items are arguably **not** "Deliverables":

| Deliverable | Description | Likely excluded? |
|---|---|---|
| D-1 | Master test plan and test case library | Yes – not a "test report" |
| D-3 | Compliance reports | Possibly – "compliance reports" ≠ "test reports" |
| D-4 | Linguistic QA reports | Possibly |
| D-7 | Recorded and mastered localized audio | Yes – not "audio script files" |
| D-8 | Translation memories and termbases | Yes |
| D-9 | Voice talent agreements and releases | Yes |

**Why it matters:** The term "Deliverables" is load-bearing throughout the MSA:
- **§ 8.2 (IP ownership):** Seidux owns "all Deliverables" from creation. If D-7 (recorded audio), D-8 (translation memories), or D-1 (test case library) are not "Deliverables," Seidux may not own them.
- **§ 5 (Acceptance):** The acceptance/rejection regime applies to "Deliverables." Excluded items have no acceptance process.
- **§ 10.1 (Indemnification):** Taboth's IP indemnity covers claims that "the Deliverables" infringe third-party IP. Excluded items fall outside the indemnity.
- **§ 14.7(a) (Termination):** Taboth must deliver "all Deliverables" on termination. Excluded items are not subject to this obligation.

Under MSA § 1.3 (order of precedence), the amended MSA ranks above the Order Form, so the narrower definition controls even though the Order Form labels all nine items as "Deliverables."

**Recommended fix:**
- Negotiate a further amendment restoring the original broad definition of "Deliverables," or at minimum adding "test plans, compliance reports, linguistic QA reports, recorded audio, translation memories, termbases, and voice talent agreements" to the enumerated categories.
- If Taboth resists, add a savings clause in the Order Form: "For the avoidance of doubt, each item listed in Section 5.1 of this Order Form is a 'Deliverable' within the meaning of the Agreement." (This would work only if the order of precedence were reversed, so it is a weaker fix.)
- In the interim, ensure that IP assignments for D-7, D-8, and D-9 are captured in the underlying performer agreements and TM/TBX licenses, so Seidux has direct rights even if the MSA definition is narrow.

---

### 3. Taboth's Insurance Policies Expire Before the End of the Initial Term – Coverage Gap

**Where:** Certificate of Insurance, § 6.1 (all policies expire 1 January 2027); MSA § 13.1; Order Form No. 1, § 4.1

**Issue:** All five policies listed on the certificate (CGL, TEO, Cyber, Workers' Comp/EL, Umbrella) expire on **1 January 2027**. The Initial Term of Order Form No. 1 ends on **28 February 2027**. MSA § 13.1 requires Taboth to maintain the specified insurance "during the Term and for at least two (2) years after it." There is therefore a **minimum 2.5-month gap** (1 January – 28 February 2027) during which Taboth will not have the required coverage while the Order Form is still in effect. If the non-renewal notice was late (Issue 1), the gap extends for up to 36 months.

**Why it matters:** During the gap, Seidux has no insurance backstop for:
- A data breach or Security Incident (cyber policy lapsed);
- A professional services error (TEO policy lapsed);
- A bodily injury or property damage claim (CGL and umbrella lapsed).

The MSA liability cap (§ 12.1) is only 12 months of fees, and the insurance is the practical source of recovery above that.

**Recommended fix:**
- Send a formal notice to Taboth under MSA § 13.2 requiring immediate evidence of renewed or replacement policies covering the period from 1 January 2027 forward.
- If Taboth cannot produce renewed certificates within 10 Business Days, treat this as a material breach under MSA § 14.3 (failure to maintain required insurance is a breach of § 13.1, which is a covenant running through the Term).
- Add a condition to the transition plan: no transition assistance or final deliverable acceptance until current certificates are in hand.

---

### 4. Technology E&O Policy Does Not Cover Player Support Services

**Where:** Certificate of Insurance, § 7.2(e) (Professional Services Covered); § 12.1 (Description of Operations); Amendment No. 1 (Player Support Services added 15 July 2026)

**Issue:** The TEO policy (EMI-TEO-2286415) defines covered professional services as: "quality assurance testing, compliance testing, linguistic quality assurance, localization, translation, audio script adaptation, voice-over casting, direction and recording, and related consulting services for interactive entertainment software and video games." **Player support is not listed.** The certificate's description of operations (§ 12.1) similarly omits player support.

The certificate was issued on 25 February 2026, before Amendment No. 1 (15 July 2026) added Player Support Services. No updated certificate evidencing coverage for player support has been provided.

**Why it matters:** Player Support Services involve direct interaction with consumers – refund decisions, account changes, compensation grants. A single agent error (e.g., an unauthorized refund of $50,000, or a data mishandling incident during account verification) could generate a claim that falls outside the TEO policy. MSA § 10.3 (added by Amendment No. 1) makes Seidux the indemnifying party for claims arising from Player Support Policies, but if Taboth's own agent makes an error outside the policies (e.g., misidentifies a player, discloses account data), Seidux would look to Taboth's TEO insurance – which may not respond.

**Recommended fix:**
- Require Taboth to obtain a policy endorsement adding "player support services, including customer service, account management, refund processing, and related activities" to the covered professional services, or to procure a separate professional liability policy for the player support function.
- Request an updated certificate of insurance evidencing the expanded coverage before the Player Support Services generate significant volume (i.e., before or shortly after the 1 September 2026 commencement date).
- If Taboth resists, consider whether the risk is acceptable given the service credit mechanism (Amendment No. 1, § 4.1) and the indemnity in MSA § 10.3 (which covers Seidux's own policy instructions but not Taboth's operational errors).

---

## HIGH-PRIORITY ISSUES

### 5. MSA Exclusivity Clause Is Overly Broad

**Where:** MSA § 2.4; MSA § 1.1 (definitions of "Covered Services" and "Covered Title")

**Issue:** Section 2.4 provides: "During the Term and for twelve (12) months after the end of the Term, Seidux shall not, and shall cause its Affiliates not to, engage any third party to perform, or perform internally, any Covered Services for any Covered Title."

- "Covered Services" = QA testing, localization, **and player support**.
- "Covered Title" = **any** title developed, published or distributed by Seidux **or any of its Affiliates**, in **any territory worldwide**.
- The restriction includes performing the services **internally**.

**Why it matters:** Seidux is a game publisher with (presumably) multiple titles and Affiliates. This clause prevents Seidux from:
- Hiring its own QA staff for any of its other games;
- Using a different localization vendor for a different title;
- Running an internal player support team for any Affiliated title;
- All of the above for 12 months after the MSA term ends.

This is far broader than a typical exclusivity or non-compete. It effectively gives Taboth a franchise over all of Seidux's QA, localization, and player support needs, across all entities and all titles, for the duration of the relationship plus 12 months.

**Recommended fix:**
- Negotiate to narrow "Covered Title" to the specific title(s) referenced in the applicable Order Form (i.e., Ashfall Reckoning only).
- Remove the restriction on performing services "internally" – Seidux should be free to build in-house capability.
- Reduce the post-term tail from 12 months to 6 months, or eliminate it.
- If the clause cannot be narrowed before the current term, ensure that any new Order Form for a different title is structured to avoid triggering the exclusivity (e.g., by using a different entity or by arguing the services fall outside "Covered Services").

---

### 6. Kestrovia Early Termination Charge Creates Significant Financial Lock-In

**Where:** Kestrovia Agreement, § 13.5; Schedule 4, ¶¶ 4–5

**Issue:** The Initial Term is 24 months from the Ready Date (14 September 2026), i.e., until **14 September 2028**. Termination for convenience (§ 13.5) requires 90 days' notice plus an early termination charge equal to **50% of the minimum commitment for each remaining month**. The minimum commitment is 70% of baseline Monthly Fees.

Baseline Monthly Fees (calculated from Schedule 1, ¶ 2 and Schedule 4, ¶ 1):

| Data Center | Game Servers | Matchmaking | Network | DDoS | Monitoring | Total |
|---|---|---|---|---|---|---|
| ASH-2 | 40 × $1,150 = $46,000 | 6 × $1,400 = $8,400 | $6,500 | $3,200 | $1,100 | $65,200 |
| SEA-1 | 30 × $1,150 = $34,500 | 4 × $1,400 = $5,600 | $6,500 | $3,200 | $1,100 | $50,900 |
| FRA-3 | 40 × $1,150 = $46,000 | 6 × $1,400 = $8,400 | $6,500 | $3,200 | $1,100 | $65,200 |
| TYO-1 | 24 × $1,150 = $27,600 | 4 × $1,400 = $5,600 | $6,500 | $3,200 | $1,100 | $44,000 |
| **Total** | | | | | | **$225,300/month** |

- 70% minimum commitment: **$157,710/month**
- 50% of minimum (ETC rate): **$78,855/month**
- If terminated at month 6 (18 months remaining): ETC ≈ **$1.42 million**
- If terminated at month 12 (12 months remaining): ETC ≈ **$946,000**

**Why it matters:** If Ashfall Reckoning underperforms at launch and Seidux needs to scale down or migrate to a different hosting provider, the ETC is a substantial penalty. The 70% minimum commitment also means Seidux pays for capacity it may not use.

**Recommended fix:**
- Negotiate a reduction in the ETC (e.g., 25% instead of 50%, or a declining scale that reaches zero by month 18).
- Add a termination right for chronic underperformance of the Game (e.g., if concurrent players fall below a threshold for 60 consecutive days, Seidux may terminate without ETC).
- Ensure the launch freeze periods (§ 4.4) and the chronic failure termination right (Schedule 2, ¶ 3.4) are clearly documented and exercised if needed.
- Model the total hosting cost for the 24-month term and confirm it fits within the Ashfall Reckoning budget.

---

### 7. Kestrovia Data Breach Liability Cap Is Likely Inadequate

**Where:** Kestrovia Agreement, § 12.1, § 12.3

**Issue:** The general liability cap is 12 months of fees (≈ $2.7 million). For breach of Section 7 (Security and Data Protection), the cap is 3× that amount (≈ **$8.1 million**). However, a data breach affecting player Personal Data across four regions (including the EEA via Frankfurt) could expose Seidux to:
- GDPR fines (up to 4% of global turnover or €20 million, whichever is higher);
- UK GDPR and other regional regulator fines;
- Class action or representative action damages;
- Notification and credit monitoring costs for potentially millions of players;
- Platform holder penalties (Sony, Microsoft, Steam).

**Why it matters:** The $8.1 million sub-cap for data breaches is a fraction of potential regulatory exposure. Seidux, as the data controller, bears the primary regulatory risk; the Kestrovia cap limits Seidux's ability to pass that cost through.

**Recommended fix:**
- Negotiate to raise the Section 7 sub-cap to at least 5× the general cap, or to an uncapped amount for regulatory fines and notification costs.
- Confirm that Kestrovia's cyber insurance (required at $5 million per § 14.3) is in place and that Seidux is an additional insured or loss payee for first-party data restoration costs.
- Ensure the DPA (required under § 7.4) includes appropriate liability allocation and that Kestrovia's insurance is sufficient to backstop its obligations.

---

### 8. Claims-Made Insurance Policies Create a Reporting Deadline Risk

**Where:** Certificate of Insurance, §§ 7.2(b), 7.3(b) (claims-made and reported basis); § 13.2 (retroactive date); MSA § 13.1 (2-year post-Term coverage requirement)

**Issue:** The TEO and Cyber policies are written on a **claims-made and reported** basis. A claim must be both made **and reported** to the insurer during the policy period (1 January 2026 – 1 January 2027) to be covered. The MSA requires Taboth to maintain insurance for 2 years after the Term. If the current policies are not renewed (see Issue 3), or if a claim arises from work performed in late 2026 but is not reported until 2027, there is no coverage.

The optional Extended Reporting Period (ERP) of up to 36 months is available (§ 7.2(g)) but requires payment of additional premium and must be elected before the policy lapses.

**Why it matters:** The most likely period for a claim to surface is during or after the transition (February–May 2027), which falls after the current policy period. Without a renewal or ERP, Seidux has no insurance recovery for errors or breaches that occurred during the Order Form term but are discovered later.

**Recommended fix:**
- Require Taboth to either (a) renew the claims-made policies with the same or earlier retroactive date, or (b) purchase a 36-month ERP before 1 January 2027.
- Include this as a condition in the transition plan: no final acceptance of deliverables or release of hardware until proof of continued coverage (or ERP) is provided.
- Calendar the 1 January 2027 policy expiration and set a reminder at 60 days prior to chase renewal certificates.

---

## MEDIUM-TO-LOWER PRIORITY ISSUES

### 9. MSA Order of Precedence Favors the MSA Over Order Forms

**Where:** MSA § 1.3

**Issue:** The order of precedence is: (1) amendments, (2) the MSA, (3) Order Forms. This means that if an Order Form contains a specific term that conflicts with a general MSA provision, the MSA wins. This is the reverse of the more common structure (where deal-specific documents override the master agreement).

**Why it matters:** This was already problematic in the "Deliverables" redefinition (Issue 2). It could also affect service levels, acceptance periods, or fee structures if the Order Form is more specific than the MSA but the MSA language is broader.

**Recommended fix:** For any future Order Form, include an express override clause: "To the extent any provision of this Order Form is more specific than a provision of the Agreement, this Order Form shall control." Alternatively, negotiate to reverse the order of precedence in a future amendment.

---

### 10. Kestrovia Minimum Commitment Limits Scaling Flexibility

**Where:** Kestrovia Agreement, Schedule 4, ¶ 4

**Issue:** Seidux must pay at least 70% of baseline Monthly Fees ($157,710/month) during the Initial Term, even if it reduces server counts under § 2.3. Reductions only take effect at the end of the following calendar month.

**Why it matters:** If launch demand is lower than forecast, Seidux cannot quickly reduce costs. The 70% floor means Seidux pays for ~30% idle capacity at minimum.

**Recommended fix:** Negotiate a lower minimum (e.g., 50%) or a step-down schedule that reduces the minimum over time (e.g., 70% for months 1–6, 50% for months 7–12, 30% thereafter). Alternatively, add a right to terminate individual Data Centers (not just the whole agreement) if utilization at that center falls below a threshold for 60 days.

---

### 11. Seidux's Development Kits Are Not Covered Under an Additional Insured Property Policy

**Where:** Certificate of Insurance, § 12.4; MSA § 4.2

**Issue:** Section 12.4 of the certificate states that Seidux's platform hardware (28 development/test kits) is covered under Taboth's "separate commercial property policy, which is not evidenced by this certificate and is not required by the written contract." Seidux is not named as an additional insured or loss payee on that property policy.

**Why it matters:** If kits are lost, stolen, or damaged (e.g., fire at the Austin or Madrid facility), Seidux's recovery is a contractual bailee claim against Taboth, not a direct insurance claim. Given the MSA liability cap (§ 12.1), Seidux's recovery may be limited to 12 months of fees, which may not cover the full replacement cost of 28 next-generation development kits.

**Recommended fix:**
- Request a copy of Taboth's commercial property policy and confirm the kits are specifically scheduled or that the policy has adequate coverage for high-value bailee property.
- Negotiate to be added as a loss payee on the property policy for the loaned hardware.
- In the transition plan, require Taboth to provide a detailed condition report and photos of each kit before return, to support any future claim.

---

### 12. Cross-Border Data Transfer Compliance (Kestrovia – Frankfurt and Tokyo)

**Where:** Kestrovia Agreement, Schedule 1, ¶ 1 (Data Centers in Frankfurt, Germany and Tokyo, Japan); § 7.4 (DPA requirement); MSA § 15.5 (cross-border transfers)

**Issue:** Player Personal Data will be hosted in Frankfurt (EEA) and Tokyo (Japan). The Kestrovia agreement requires a DPA with SCCs "before Personal Data is hosted at any Data Center" (§ 7.4). The MSA restricts Taboth from transferring Personal Data outside the collection country except to approved facilities (§ 15.5). If player data collected in the EEA is replicated to Tokyo via the "private interconnects" (Schedule 1, ¶ 4), this is a transfer to a non-adequacy jurisdiction (Japan has an adequacy decision from the EU, but the UK does not recognize it in the same way, and the transfer mechanism still needs to be documented).

**Why it matters:** Without a properly executed DPA and transfer mechanism in place before go-live, Seidux (as controller) faces regulatory exposure under GDPR/UK GDPR for unlawful international transfers.

**Recommended fix:**
- Confirm that the Kestrovia DPA has been executed (the agreement contemplates it but I do not see it in the folder). If not, make execution a precondition to hosting any Personal Data.
- Verify that the SCC modules are correctly selected (Module 2: controller-to-processor) and that the supplementary measures assessment for the Tokyo transfer is documented.
- Confirm that the Taboth DPA under MSA § 15.2 is also in place, given that Taboth will access player data through the Support Platform.

---

### 13. Service Credit Remedy Is Modest and May Be the Exclusive Practical Remedy for SLA Failures

**Where:** Order Form No. 1, § 6.5; Amendment No. 1, § 4.1

**Issue:** Service credits are 5% of monthly Fees per missed SLA, capped at 15% of monthly Fees. For Player Support Services (estimated at ~$640,000 over the Initial Term, or roughly $53,000/month), the maximum monthly credit is ~$8,000. This is a small amount relative to the potential business impact of poor player support (reputation damage, platform holder penalties, player churn).

**Why it matters:** The service credit mechanism is described as "without prejudice to Seidux's other rights and remedies" (Order Form § 6.5), but in practice, for ongoing SLA misses short of material breach, the credit is the only readily available remedy. Seidux would need to build a case of material breach over time to trigger termination under MSA § 14.3.

**Recommended fix:**
- Add a "chronic SLA failure" termination right: if Taboth misses service levels in 3 or more consecutive months, Seidux may terminate the affected Services without penalty.
- Increase the credit percentage (e.g., 10% per missed SLA, capped at 30%) to create stronger financial incentives.
- For Player Support Services specifically, add a reputation-based remedy: if customer satisfaction falls below 70% for two consecutive months, Seidux may require Taboth to submit a remediation plan within 10 Business Days.

---

## Recommended Action Items (Prioritized)

| Priority | Action | Deadline |
|---|---|---|
| **1** | Confirm whether Taboth has accepted the non-renewal notice as effective; if not, assess cure arguments or negotiate mutual release | **Immediate** |
| **2** | Demand renewed or replacement insurance certificates from Taboth covering the period from 1 January 2027 | **Within 10 Business Days** |
| **3** | Demand TEO policy endorsement covering Player Support Services | **Within 10 Business Days** |
| **4** | Negotiate further amendment to restore broad "Deliverables" definition | **Before 1 February 2027 (transition start)** |
| **5** | Execute Kestrovia DPA and confirm transfer mechanisms for Frankfurt/Tokyo | **Before any Personal Data is hosted** |
| **6** | Request copy of Taboth's commercial property policy; negotiate loss payee status for loaned kits | **Before 15 January 2027 (hardware return)** |
| **7** | Negotiate Kestrovia ETC reduction or additional termination triggers | **Before 14 March 2027 (90 days before any convenience termination)** |
| **8** | Implement contract management calendar for all auto-renewal and insurance expiration dates | **Within 30 days** |

---

*This memo is based solely on the six documents provided. I have not reviewed any side letters, email correspondence, or the Kestrovia DPA. If any of those exist, they should be added to the file and this analysis updated.*