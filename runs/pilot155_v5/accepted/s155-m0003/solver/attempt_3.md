# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Broulav Student Transit, LLC – Review of Supply Agreement Package with Brouvais Fleet Systems, Inc.: Identified Issues

---

## SUMMARY

I have reviewed all nine documents in the matter folder. I identify thirteen issues, three of which are critical to Broulav's position. The most serious is the First Amendment's narrowing of the "Security Incident" definition, which effectively strips Broulav of its data-breach protections for any breach not caused by Supplier's gross negligence or willful misconduct. The second is a likely missed objection deadline on the February 2026 Price Adjustment Notice, which under the plain language of the Agreement may have "deemed accepted" an 8.5% price increase. The third is the Parent Guaranty's subjection to the Agreement's liability cap, which substantially limits the additional credit support Broulav was given as a condition of the deal.

---

## CRITICAL ISSUES

### 1. First Amendment Narrows "Security Incident" to Gross Negligence / Willful Misconduct Only

**Where:** First Amendment § 2.2 (replacing Supply Agreement § 1.15); affects DPA § 8, Supply Agreement § 10.5, § 12.3(c), and DPA § 10.1.

**Original definition (Supply Agreement § 1.15):**
> "any unauthorized access to, acquisition of or disclosure of Student Data in the possession of Supplier or its Subprocessors."

**Amended definition (First Amendment § 2.2):**
> "any unauthorized acquisition of Student Data resulting from Supplier's gross negligence or willful misconduct."

**Why it matters:**

The amended definition is narrower in three independent respects:

- **Scope of harm:** "Access to, acquisition of or disclosure of" is replaced by "acquisition of" alone. A breach in which Student Data is accessed or disclosed but not exfiltrated (e.g., an insider views records, a misdirected API call exposes data to an unauthorized party) no longer qualifies.
- **Fault threshold:** The original definition was strict-liability in effect—any unauthorized event triggered the obligation. The amended definition requires Supplier's *gross negligence or willful misconduct*. A breach caused by ordinary negligence (a misconfigured server, a successful phishing attack, an unpatched vulnerability, a subprocessor's employee error) does not trigger it.
- **Subprocessor attribution removed:** The original definition covered events "in the possession of Supplier or its Subprocessors." The amended definition attributes causation to "Supplier's" own conduct. If a Subprocessor (e.g., Corvane Cloud Services, listed in DPA Annex 4) suffers a breach due to its own ordinary negligence, and Supplier was not itself grossly negligent in selecting or monitoring that Subprocessor, the event may not be a "Security Incident" at all.

The downstream consequences are severe:

| Provision | Effect if event is NOT a "Security Incident" |
|---|---|
| DPA § 8.1 | No 72-hour notification to Broulav |
| Supply Agreement § 10.5 | No obligation to reimburse Broulav's notification costs to parents, schools, NYSED |
| Supply Agreement § 12.3(c) | Security Incident carve-out from the liability cap does not apply; Broulav's recovery is capped at 12 months of fees (Supply Agreement § 12.2) |
| DPA § 10.1 | Broulav loses the right to conduct an additional audit "following a Security Incident" |

Broulav operates under District Contracts that flow down New York Education Law § 2-d notification obligations. If Brouvais suffers a data breach caused by ordinary negligence and is not contractually required to notify Broulav within 72 hours, Broulav risks missing its own regulatory deadlines to the NYSED Chief Privacy Officer, affected parents, and Educational Agencies. Broulav would bear the regulatory exposure while its contractual recovery from Brouvais is capped.

Under the order of precedence (Supply Agreement § 2.3(a)), the First Amendment as an "Amendment" controls over both the Supply Agreement body and the DPA. DPA § 1.1 incorporates the Agreement's definitions by reference, and DPA § 13.1 confirms that Supply Agreement § 2.3 governs conflicts. The narrowed definition therefore applies across the entire document suite.

**Recommended fix:**

Restore the original definition or, at minimum, amend First Amendment § 2.2 to read: "any unauthorized access to, acquisition of or disclosure of Student Data in the possession of Supplier or its Subprocessors, regardless of the degree of fault." If Supplier resists, negotiate a compromise that retains the original scope of harm (access, acquisition, disclosure) while perhaps adding a materiality threshold, but does not impose a gross-negligence fault requirement. Also add express language that Supplier's failure to exercise reasonable oversight over a Subprocessor constitutes Supplier's own negligence for purposes of the definition.

---

### 2. Customer's Objection to Price Adjustment Notice Was Likely 16 Days Late

**Where:** Supply Agreement § 6.4; Pricing Side Letter §§ 1.1, 2.1; First Amendment (no relevant modification).

**Facts:**

- Price Adjustment Notice delivered by email: **February 9, 2026** (Pricing Side Letter § 1.1). February 9, 2026 is a Monday (a Business Day), so under Supply Agreement § 18.2(d) the notice is deemed received on February 9.
- Objection deadline under § 6.4: "within thirty (30) days after its receipt." February 9 + 30 days = **March 11, 2026**.
- Customer's Objection Letter dated: **March 27, 2026** (Pricing Side Letter § 2.1). This is **16 days after the deadline**.

**Why it matters:**

Supply Agreement § 6.4 states: "Any increase stated in a Price Adjustment Notice to which Customer does not object within that period shall be **deemed accepted** and shall take effect on the date stated in the Price Adjustment Notice."

On its face, the 8.5% increase to stop-arm camera units ($2,450 → $2,658.25) and RFID readers ($385 → $417.73) was deemed accepted on April 1, 2026. The Pricing Side Letter (dated April 20, 2026) establishes interim pricing at Pre-Adjustment Fees, but it does not cure the missed deadline. Section 2.4 of the Side Letter states that "Neither the Notice nor the Objection Letter is amended, withdrawn or supplemented by this Letter," and Section 9.1 confirms the Side Letter "is not an Amendment and does not amend the Agreement."

If the dispute proceeds to litigation after the Interim Period ends (no earlier than August 30, 2026, per Side Letter § 8.1(c)), Supplier will argue that the price increase is contractually binding because Broulav failed to object within the 30-day window. Broulav's late objection would be treated as a nullity under § 6.4.

**Mitigating considerations:**

- The Side Letter's recital that "Customer continues to dispute the Proposed Increase and has not accepted it" (§ 2.3) and its interim pricing mechanism (§ 3.1) could support an argument that Supplier, by entering the Side Letter, waived the deemed-acceptance consequence or that the parties' course of dealing superseded the strict deadline.
- Supplier's continued acceptance of Pre-Adjustment Fee invoices during the Interim Period (Side Letter §§ 3.1, 3.5, 6.2(b)) may support an estoppel or waiver argument.
- However, Side Letter § 6.2(b) and (c) expressly state that Customer's payment and Supplier's acceptance of Pre-Adjustment Fees "do not affect, enlarge or diminish either Party's position concerning the Proposed Increase." This undercuts the waiver argument.

**Recommended fix:**

- **Immediately** document the basis for the late objection (e.g., internal routing delay, COO's travel, miscommunication). While this does not cure the contractual defect, it supports an equitable argument (unconscionability, mutual mistake as to the deadline's operation, or waiver by Supplier's conduct in negotiating the Side Letter on the premise that the objection was timely).
- In any settlement of the pricing dispute, ensure the written resolution expressly states that the Price Adjustment Notice is withdrawn or that the Pre-Adjustment Fees are confirmed as the contractual Fees going forward, thereby eliminating the deemed-acceptance issue.
- **Going forward:** Implement an internal protocol so that any Price Adjustment Notice triggers a same-day escalation to outside counsel. The 30-day objection window in § 6.4 is the single most time-sensitive deadline in the Agreement.
- Consider negotiating a Second Amendment that (a) extends the objection period to 45 or 60 days, and (b) provides that a late objection is effective if Supplier has not yet delivered products at the adjusted price.

---

### 3. Parent Guaranty Is Subject to the Agreement's Liability Cap

**Where:** Parent Guaranty § 2.5; Supply Agreement §§ 12.1–12.3; Supply Agreement § 20.1.

**Text:**

Parent Guaranty § 2.5: "Guarantor's liability under this Guaranty is not greater than, and is **subject to the same limitations and exclusions as**, the liability of Supplier for the relevant Guaranteed Obligation under the Supply Agreement, except that Guarantor's liability is not reduced or affected by any matter described in Section 3.2 or any defense available to Supplier by reason of an Insolvency Proceeding."

**Why it matters:**

Supply Agreement § 20.1 made the Parent Guaranty "a condition to the effectiveness of this Agreement." Broulav accepted this structure presumably because Brouvais Fleet Systems, Inc. is a subsidiary with limited standalone assets, and the parent (Brouvais Group Holdings, Inc.) was expected to provide meaningful credit support.

However, because the Guaranty is "subject to the same limitations and exclusions" as Supplier's liability:

- The **exclusion of indirect damages** (Supply Agreement § 12.1) applies to the Guaranty. Broulav cannot recover lost profits, lost revenue, or consequential damages from the parent.
- The **12-month-fees cap** (Supply Agreement § 12.2) applies to the Guaranty for all claims other than those carved out in § 12.3.
- The **Security Incident carve-out** from the cap (Supply Agreement § 12.3(c)) is itself undermined by Issue 1 above: if a data breach is not a "Security Incident" under the narrowed definition, the cap applies, and the Guaranty is subject to that same cap.

The practical effect is that for most claims (warranty failures, service-level shortfalls, quality nonconformances, ordinary-negligence data breaches), Broulav's maximum recovery from the parent is 12 months of fees. Given the fee structure in Exhibit B (hardware at $2,450 + $385 + $640 per vehicle; platform at $14/vehicle/month), 12 months of fees for a typical fleet is a modest sum relative to the potential harm from a fleet-wide product failure or a data breach affecting thousands of students.

The one scenario where the Guaranty provides full, uncapped protection is Supplier's **indemnification obligations** (Supply Agreement § 12.3(a) carves indemnification out of the cap). So for third-party claims (e.g., a parent sues after a stop-arm camera fails and a child is injured), the Guaranty is fully effective. But for Broulav's own direct claims (e.g., platform outage costs, data breach response costs not meeting the gross-negligence threshold, warranty repair costs), the Guaranty adds little beyond what Supplier's own balance sheet provides.

**Recommended fix:**

Negotiate an amendment to Parent Guaranty § 2.5 to provide that the Guaranty is **not** subject to the limitations in Supply Agreement §§ 12.1 and 12.2, except that the exclusions in § 12.3 (which expand coverage) continue to apply. At minimum, carve out from the cap: (a) Supplier's data protection and security obligations under the DPA; (b) Supplier's warranty obligations; and (c) Supplier's indemnification obligations (already carved out, but confirm expressly). If Supplier resists uncapping the Guaranty entirely, seek a separate, higher cap for the Guaranty (e.g., 24 or 36 months of fees, or a stated dollar amount).

---

## HIGH-PRIORITY ISSUES

### 4. Five-Year Auto-Renewal with a Narrow 30-Day Opt-Out Window

**Where:** Supply Agreement § 3.2.

**Text:** The Agreement renews automatically for successive **five-year** terms unless either Party gives written notice of non-renewal "during the thirty (30) day period ending one hundred eighty (180) days before the expiration of the Initial Term or the then-current Renewal Term. A notice of non-renewal delivered before or after that period shall be of no effect."

**Why it matters:**

The Initial Term ends **June 30, 2028** (three years from July 1, 2025). The non-renewal notice window therefore opens **January 2, 2028** (180 days before June 30) and closes **January 31, 2028** (30 days). If Broulav misses this 30-day window, it is locked in for five additional years (through June 30, 2033), and the next opportunity to exit is a 30-day window in early 2033.

The clause "A notice of non-renewal delivered before or after that period shall be of no effect" eliminates any equitable or reasonable-notice argument. This is a binary trap.

For a school bus operator, a five-year lock-in is significant: District Contracts are typically awarded on multi-year cycles, Broulav's fleet composition changes, and technology evolves. Being unable to switch suppliers for five years on account of a missed calendar deadline is a material commercial risk.

**Recommended fix:**

- **Calendar the deadline immediately.** The non-renewal window for the Initial Term is January 2–31, 2028. Set multiple internal reminders (18 months out, 12 months out, 6 months out, 3 months out, and 30 days before the window opens).
- Negotiate a Second Amendment to (a) extend the notice window to 60 or 90 days, (b) reduce the Renewal Term from five years to one or two years, and/or (c) add a termination right for convenience on 12 months' notice after the Initial Term.

---

### 5. Asymmetric Assignment Rights

**Where:** Supply Agreement § 17.2; § 1.13 (Permitted Transfer definition).

**Text:** "Customer shall not assign or transfer this Agreement, in whole or in part, by operation of law or otherwise, without the prior written consent of Supplier. Supplier may assign or transfer this Agreement, in whole or in part, without Customer's consent in connection with a Permitted Transfer."

"Permitted Transfer" (§ 1.13) includes: (a) transfer to an Affiliate; (b) transfer to "a person that acquires all or substantially all of the assets of Supplier's business line that manufactures or supplies the Products"; or (c) transfer to "any other person that assumes Supplier's obligations in writing."

**Why it matters:**

- Broulav cannot assign the Agreement even in connection with a merger or sale of its own business without Brouvais's consent. If Broulav is acquired by a larger transit company, the acquirer could be forced to renegotiate or lose the contract.
- Brouvais can transfer to any acquirer of "substantially all" of its relevant business line with only 30 days' post-closing notice. Broulav has no approval right, no termination right, and no ability to require the assignee to post additional security.
- Clause (c) of "Permitted Transfer" is particularly broad: "any other person that assumes Supplier's obligations in writing." This could include a distressed-asset buyer or a competitor.

The Parent Guaranty partially mitigates this: Guaranty § 3.2(g) provides that the Guaranty is not released by a Permitted Transfer "unless Customer releases Guarantor in writing." So the parent remains on the hook after an assignment. However, if the assignee is a shell company with no assets, the practical value of the Guaranty depends entirely on the parent's willingness and ability to perform.

**Recommended fix:**

Negotiate an amendment to § 17.2 to provide that: (a) Customer may assign to an Affiliate or to a successor in a merger or sale of substantially all assets without Supplier's consent (with notice); (b) Supplier's right to assign is subject to Customer's right to terminate the Agreement on 90 days' notice if the assignee's financial condition is materially weaker than Supplier's or if the assignee is a direct competitor of Customer; and (c) any Permitted Transfer requires the assignee to assume the Parent Guaranty or provide equivalent credit support.

---

### 6. Inadequate Service Credit Remedy Relative to Operational Risk

**Where:** Service Level Schedule § 7.4 (Maximum Credits); Exhibit B § B.3 (Platform Fee: $14/vehicle/month).

**Why it matters:**

Service Credits are capped at **50% of Monthly Platform Fees** per Measurement Period (SLS § 7.4). At $14 per vehicle per month, the maximum credit for a fleet of 200 vehicles is $1,400 per month. A Priority 1 outage during Route Operating Hours (e.g., the platform is down for 4 hours on a Monday morning, preventing Broulav from confirming student boarding for district reporting) would generate a service credit of perhaps $700–$1,400—trivial relative to the operational disruption, the risk of District Contract non-compliance, and the potential for parent complaints.

More importantly, SLS § 7.6 states that Service Credits are "without prejudice to Customer's other rights and remedies under the Agreement, except that, where Customer recovers damages for a failure to meet a service level in a Measurement Period, the amount of any Service Credit issued for that failure shall be deducted from those damages." Combined with the liability cap (Supply Agreement § 12.2: 12 months of fees), Broulav's total recoverable damages for a severe platform failure are limited to approximately 12 months of all fees (hardware + platform + installation), minus any service credits already issued.

The Chronic Service Failure termination right (SLS § 11) provides a longer-term exit but requires sustained underperformance (e.g., three months below 99.5% availability in a six-month window). A single catastrophic outage, however severe, does not trigger termination.

**Recommended fix:**

- Negotiate an increase in the service credit cap (e.g., 100% of Monthly Platform Fees) or a minimum dollar floor per incident.
- Add a specific remedy for Priority 1 Incidents during Route Operating Hours that exceed 2 hours: a per-vehicle-per-day credit that reflects the operational cost of dispatching backup transportation or manually tracking students.
- Clarify that the Chronic Service Failure termination right in SLS § 11 is available for a single Measurement Period if Availability falls below 95% (currently the single-period trigger is 98%, per SLS § 11.1(b)).

---

### 7. Jurisdictional Split Between Agreement and Guaranty

**Where:** Supply Agreement § 19.2 (New York County courts); Parent Guaranty § 9.2 (Delaware courts).

**Why it matters:**

If Broulav needs to enforce both the Supply Agreement and the Parent Guaranty (e.g., Supplier fails to perform and Broulav demands performance from the parent), it must file separate actions in New York and Delaware. This doubles litigation costs, creates the risk of inconsistent rulings, and allows the parent to invoke Delaware procedural defenses not available in New York. The Guaranty's Delaware governing law (§ 9.1) compounds the issue: Delaware law may interpret guaranty defenses (e.g., the economic duress or unfair surprise doctrines) differently than New York law would.

**Recommended fix:**

Amend Parent Guaranty § 9 to conform to the Supply Agreement: New York governing law and New York County exclusive jurisdiction. If Supplier insists on Delaware law (perhaps for tax or corporate-governance reasons), at minimum negotiate concurrent jurisdiction (i.e., either party may sue in New York or Delaware) so Broulav can choose the forum.

---

## MODERATE-PRIORITY ISSUES

### 8. Parent Company Listed as a Data Subprocessor

**Where:** DPA Annex 4 (Approved Subprocessors).

**Text:** "Brouvais Group Holdings, Inc. | United States | Shared information technology security monitoring and help desk support for Supplier."

**Why it matters:**

The parent company—the same entity that executed the Parent Guaranty—has authorized access to Student Data for "shared IT security monitoring and help desk support." This creates a structural conflict:

- The guarantor's financial health is relevant to Broulav's credit protection (Guaranty § 7.1 requires annual financial statements).
- The guarantor is also processing the very data whose protection Broulav is most concerned about.
- If the parent experiences a security incident in its "shared" IT environment, the DPA's Security Incident notification obligations (as narrowed by Issue 1) may not be triggered.
- The parent's access to Student Data is not subject to the same operational controls as a dedicated subprocessor; it is described as "shared" infrastructure, suggesting commingling with other business units' data.

**Recommended fix:**

- Require a detailed description of the specific data elements the parent accesses, the systems through which it accesses them, and the security controls applied.
- Add the parent to the background check and training requirements in DPA § 5 (currently applicable to "Authorized Personnel" of Supplier; confirm it extends to parent-company personnel).
- Consider whether the parent's role as subprocessor should be removed entirely, with security monitoring performed by a dedicated, independent subprocessor.

---

### 9. No Escalation Mechanism for Unresolved Subprocessor Objections

**Where:** DPA § 7.2.

**Text:** "Customer may object on reasonable data protection grounds within that thirty (30) day period. If Customer objects, the Parties shall discuss the objection in good faith. Supplier shall not permit the proposed Subprocessor to Process Customer Data until the objection is resolved."

**Why it matters:**

If Broulav objects to a proposed subprocessor and the parties cannot resolve the objection, the clause provides no consequence. Supplier simply cannot use that subprocessor, but there is no:
- Deadline after which Broulav may terminate the affected portion of the Agreement;
- Right to require Supplier to use an alternative subprocessor at Supplier's cost;
- Escalation to executive level or dispute resolution under Supply Agreement § 19.3.

If the proposed subprocessor is critical to Supplier's operations (e.g., a cloud hosting provider), an impasse could effectively paralyze the service without giving Broulav a contractual exit.

**Recommended fix:**

Add to DPA § 7.2: "If the objection is not resolved within sixty (60) days after Customer's notice of objection, Customer may terminate the Hosted Platform portion of the Agreement under Section 16.3 of the Agreement without penalty, and Supplier shall refund prepaid Fees for the unexpired period."

---

### 10. Press Release: Compliance with Publicity Restriction

**Where:** Supply Agreement § 20.6; Brouvais Press Release dated August 12, 2025.

**Analysis:**

Section 20.6 prohibits either Party from issuing "any press release or public announcement that names the other Party or describes this Agreement without the other Party's prior written approval." The press release:

- Does **not** name Broulav Student Transit, LLC.
- Does **not** describe the specific terms of the Supply Agreement.
- Does describe Brouvais's products, the Elmsford facility, and its service to "school bus operators in Westchester, Rockland, Putnam and Orange Counties, New York City and Long Island"—which is Broulav's service territory.
- States that "Brouvais technicians operating out of temporary space in Westchester County completed installations across several downstate depots" during the 2025 summer (§ 3.1), which is a factual description of work performed for Broulav (or possibly other customers in the region).

On its face, the press release appears compliant with § 20.6 because it does not name Broulav or describe the Agreement's terms. However, the detailed description of the Elmsford facility's role in serving Broulav's specific geographic market, combined with the timing (two months after the Agreement's Effective Date), could be perceived by Broulav's District Contract counterparties as Brouvais using the relationship for marketing purposes.

**Recommended fix:**

- Send a brief note to Brouvais's VP of Commercial Contracts acknowledging receipt of the press release and confirming that Broulav does not consider it a violation of § 20.6, while requesting that future marketing materials referencing the "downstate New York" market or the Elmsford facility's school-bus operations include prior written approval as required by § 20.6.
- Monitor for future releases that may more directly reference the relationship.

---

### 11. Cyber Insurance: $50,000 Per-Claim Retention

**Where:** Certificate of Insurance § 9.4; Supply Agreement § 14.1(d).

**Why it matters:**

The Technology E&O and Cyber Liability policy (required by Supply Agreement § 14.1(d) at $5,000,000 per claim and aggregate) has a **$50,000 per-claim retention**. This means that for any data breach or technology failure claim, the first $50,000 of loss is Supplier's (and thus, derivatively, the Guarantor's) responsibility before insurance responds.

While $50,000 is not a large amount in the context of a $5,000,000 policy, it is relevant in two scenarios:
- A small breach (e.g., affecting fewer than 100 students) where total response costs are under $50,000: no insurance responds, and Broulav's recovery depends entirely on Supplier's (or the Guarantor's) balance sheet, subject to the liability cap.
- The retention is per claim, so if a single breach generates multiple sub-claims (e.g., notification costs, forensic investigation, regulatory fines, parent class action), the $50,000 applies once to the aggregate claim, which is favorable.

The Certificate confirms the policy meets the minimum limits in Supply Agreement § 14.1(d) (Certificate Schedule B). No action is required, but the retention should be noted in Broulav's risk assessment.

**Recommended fix:**

None required. The coverage meets the contractual minimums. Broulav should be aware of the retention when assessing its own cyber insurance program to ensure it is not exposed to the first $50,000 of a Supplier-caused breach.

---

### 12. Interim Period Lock-In on Pricing Dispute

**Where:** Pricing Side Letter § 8.1(c).

**Text:** The Interim Period ends on the earliest of: (a) a written resolution; (b) a final non-appealable judgment; or (c) "the date that is thirty (30) days after either Party delivers to the other Party written notice ending the Interim Period, **which notice may not be delivered before July 31, 2026**."

**Why it matters:**

The earliest Broulav can end the Interim Period by notice is **August 30, 2026** (30 days after July 31). This is during the 2026–2027 school year. If the pricing dispute is not resolved by then, Broulav faces a choice:
- Continue paying Pre-Adjustment Fees under the Side Letter while the Differential accumulates (Side Letter § 4), creating a growing disputed balance; or
- End the Interim Period and revert to the Agreement, at which point (per Issue 2) Supplier may assert that the Adjusted Fees are the contractual Fees.

The Side Letter does not provide for interim dispute resolution (e.g., mediation) before the Interim Period ends. The escalation process in Supply Agreement § 19.3 (senior executive meeting, then 30 days to resolve) could be invoked, but if it fails, Broulav is in litigation.

**Recommended fix:**

- Use the Side Letter's cost-information delivery obligation (§ 5.1: due within 15 Business Days of April 20, 2026, i.e., by approximately May 11, 2026) as the basis for a data-driven negotiation. If Supplier's cost data does not support an 8.5% increase, press for a reduced adjustment or no adjustment.
- Consider proposing mediation under the Side Letter's executive meeting framework (§ 5.3) well before July 31, 2026, to resolve the dispute while the Interim Period is still in effect and both parties have an incentive to avoid litigation.
- If the dispute remains unresolved as of July 2026, evaluate whether to deliver the termination notice (ending the Interim Period August 30) or to allow it to run to its natural conclusion under a written resolution or judgment. The decision should be informed by the outcome of the cost-data review and the strength of Broulav's position on the late-objection issue (Issue 2).

---

### 13. Insurance Certificate: 10-Day Cancellation Notice for Non-Payment

**Where:** Certificate of Insurance § 15.1; Supply Agreement § 14.2.

**Text (Certificate § 15.1):** "For cancellation for non-payment of premium, the insurer will deliver notice at least **ten (10) days** before the cancellation takes effect, and the named insured has agreed under the Supply Agreement to give the certificate holder at least thirty (30) days' prior written notice of any cancellation or non-renewal of any required policy."

**Why it matters:**

Supply Agreement § 14.2 requires "at least thirty (30) days' prior written notice of cancellation or non-renewal of any required policy." The insurer's contractual obligation to notify the certificate holder is only 10 days in the non-payment scenario. The Certificate attempts to bridge this gap by stating that "the named insured has agreed under the Supply Agreement to give the certificate holder at least thirty (30) days' prior written notice." This is accurate—Supplier has a contractual obligation to Broulav to give 30 days' notice. However, if Supplier fails to pay its premium and the insurer cancels on 10 days' notice, Supplier may not learn of the cancellation in time to give Broulav the full 30 days.

In practice, this is a low-risk issue because: (a) Supplier is a going concern with a parent guarantor; (b) the Certificate's notice-of-cancellation endorsements (Schedule A) require the insurer to notify Broulav directly; and (c) Broulav can monitor coverage through the annual certificate delivery requirement.

**Recommended fix:**

None required at this time. Broulav should:
- Calendar the annual certificate delivery (due by July 1 each year per the policy renewal cycle shown in Certificate Schedule C).
- If a certificate is not received by July 15, send a reminder to Supplier's VP of Commercial Contracts and request confirmation of continuous coverage.
- Consider adding to the next amendment a requirement that Supplier provide Broulav with 30 days' notice of any premium payment difficulty or any communication from its insurer regarding potential cancellation.

---

## ADDITIONAL OBSERVATIONS (LOWER PRIORITY)

| # | Issue | Where | Note |
|---|---|---|---|
| A | Spare Pool title remains with Supplier until removal | First Amendment § 4.7(b) | If Broulais goes insolvent, Spare Pool units at Broulav's depots are Supplier's property and subject to the bankruptcy estate. Broulav should ensure its depots clearly mark Spare Pool units as Supplier's property (as required by § 4.7(c)) to avoid commingling claims. |
| B | Firmware rollback target is "Zero" | Quality Agreement Annex 4 | This is an absolute target. A single firmware rollback in a quarter triggers the improvement plan requirement (§ 11.2) if it persists for two consecutive quarters. Broulav should track this metric in quarterly quality reviews. |
| C | DPA § 6.3 limits Broulav's right to see SOC 2 reports to "a copy or summary" | DPA § 6.3(c) | The report is "Supplier's Confidential Information." Broulav's District Contract counterparties (Educational Agencies) may require direct access to the full SOC 2 report as part of their vendor risk assessments. Consider negotiating a right to share the report with Educational Agencies under NDA. |
| D | Supply Agreement § 4.6 (Supply Assurance) requires allocation "no less favorable than to any other customer purchasing similar quantities" | Supply Agreement § 4.6 | In a component shortage, Broulav is protected from discriminatory allocation, but the clause does not guarantee Broulav will receive any allocation at all if total supply is insufficient. The Force Majeure carve-out (§ 20.2) excludes "component shortages that could have been avoided by reasonable inventory planning," which is favorable, but the line between "reasonable" and "unreasonable" inventory planning is fact-specific. |
| E | First Amendment § 5.4A(e) restricts School Year installations to 9 a.m.–1 p.m. or after 6 p.m. | First Amendment § 5.4A(e) | This is a tight window for installation work. If a Hardware Fault occurs outside the Summer Installation Window, Field Service is governed by SLS § 5.3 (Priority 3: within 2 Business Days). The restriction on installation hours could delay repairs if the fault requires reinstallation rather than simple replacement. |

---

## RECOMMENDED NEXT STEPS (IN ORDER OF PRIORITY)

1. **Escalate Issue 1 (Security Incident definition) to Supplier immediately.** Propose a Second Amendment restoring the original definition or an agreed compromise. Frame the issue around Broulav's regulatory obligations under Education Law § 2-d and its District Contracts, which Brouvais is aware of (DPA Recital B; Quality Agreement § 10.3(e)).

2. **Preserve Broulav's position on Issue 2 (late objection).** Document internally the reason for the delay. In the next executive meeting under Side Letter § 5.3, raise the timing issue and seek Supplier's confirmation (in writing) that it does not rely on the deemed-acceptance provision. If Supplier refuses, assess litigation risk with outside counsel.

3. **Address Issue 3 (Guaranty cap) in the next amendment cycle.** This can be bundled with the Security Incident fix.

4. **Calendar the non-renewal window (January 2–31, 2028)** and the Side Letter notice deadline (July 31, 2026) in the firm's matter management system.

5. **Request the cost data** due under Side Letter § 5.1 (by approximately May 11, 2026) and prepare Broulav's response before the executive meeting under § 5.3.