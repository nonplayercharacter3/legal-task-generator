# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Broulav Student Transit, LLC – Review of Supply Agreement Package with Brouvais Fleet Systems, Inc.: Identified Issues

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **fourteen issues**, ranging from a critical redefinition of "Security Incident" that gutts the client's data-breach protections to a timing defect in the client's price-increase objection that creates litigation vulnerability. Issues are ordered by priority.

---

## Issue 1 – CRITICAL: "Security Incident" Redefined to Require Gross Negligence or Willful Misconduct

**Where:** First Amendment § 2.2 (replacing Supply Agreement § 1.15); cascading effects throughout Supply Agreement §§ 10.5, 12.3(c); DPA §§ 8.1–8.5, 10.1.

**What changed:**

| | Original (Supply Agreement § 1.15) | As amended (First Amendment § 2.2) |
|---|---|---|
| Triggering event | "any unauthorized **access to, acquisition of or disclosure of** Student Data" | "any unauthorized **acquisition** of Student Data" |
| Fault standard | None (strict) | "resulting from Supplier's **gross negligence or willful misconduct**" |

**Why it matters for Broulav:**

- **Loss of uncapped liability.** Supply Agreement § 12.3(c) carves "Supplier's liability arising from a Security Incident" out of the 12-month-fee cap in § 12.2. With the narrowed definition, a data breach caused by ordinary negligence (e.g., an unpatched vulnerability, a misconfigured access control, a social-engineering success) is no longer a "Security Incident." Customer's recovery for such a breach is capped at trailing 12-month fees—roughly $14/vehicle/month plus hardware, a modest sum relative to the cost of notifying thousands of parents, regulatory fines under NY Education Law § 2-d, and reputational harm.
- **Loss of notification and cost-reimbursement rights.** Supply Agreement § 10.5 obligates Supplier to notify Customer of a "Security Incident" and to "reimburse Customer for the reasonable costs of notifications to students, parents, schools, districts and governmental authorities." Under the amended definition, Supplier has no contractual obligation to notify or reimburse for a negligently caused breach.
- **Loss of DPA incident-response machinery.** DPA § 8 (72-hour notification, content requirements, cooperation, root-cause analysis within 30 days) and DPA § 10.1 (additional audit right "following a Security Incident") are all keyed to the defined term. A negligent breach triggers none of these.
- **Loss of equitable-relief hook.** Supply Agreement § 19.4 acknowledges that "a breach of Section 10" may cause irreparable harm and supports injunctive relief. While § 10 as a whole still applies, the practical remedies within § 10 (notification, cost reimbursement) are now available only in the most egregious cases.

**Recommended fix:**

Restore the original definition, or at minimum: (a) include "access" and "disclosure" alongside "acquisition"; and (b) lower the fault standard to "negligence" (or delete it entirely, making the definition strict-liability). If Supplier resists, negotiate a middle ground: keep "gross negligence or willful misconduct" for the uncapped-liability carve-out in § 12.3(c), but use a lower threshold (simple negligence) for the notification, cooperation, and cost-reimbursement obligations in § 10.5 and DPA § 8. This preserves the operational protections Broulav needs while addressing Supplier's concern about uncapped exposure.

---

## Issue 2 – HIGH: Customer's Price-Increase Objection Was 16 Days Late

**Where:** Supply Agreement § 6.4; Pricing Side Letter ¶¶ 1.1, 2.1, 9.1.

**The problem:**

Section 6.4 provides: "Customer may object to any increase stated in a Price Adjustment Notice by written notice to Supplier delivered within **thirty (30) days** after its receipt of the Price Adjustment Notice. … Any increase stated in a Price Adjustment Notice to which Customer does not object within that period **shall be deemed accepted** and shall take effect on the date stated in the Price Adjustment Notice."

- Price Adjustment Notice delivered: **February 9, 2026** (Side Letter ¶ 1.1).
- 30-day objection deadline: **March 11, 2026**.
- Customer's Objection Letter dated: **March 27, 2026** (Side Letter ¶ 2.1)—**16 days late**.

Under the plain language of § 6.4, the 8.5% increase on stop-arm cameras and RFID readers was "deemed accepted" on March 11, 2026, and took effect April 1, 2026 (the Stated Effective Date).

**Why it matters:**

The Side Letter (¶ 9.1) expressly states it "is not an Amendment and does not amend the Agreement." Therefore § 6.4 remains in force. When the Interim Period ends (no earlier than August 30, 2026, per Side Letter ¶ 8.1(c)), the Agreement governs. Supplier can argue that the increase was contractually accepted on March 11 and that the Side Letter was merely a temporary commercial accommodation. Customer would then face a claim for the Differential (the difference between Pre-Adjustment and Adjusted Fees) for all Affected Products delivered from April 1 forward, plus potentially a termination-for-non-payment argument under § 16.1 if Customer continues to pay only Pre-Adjustment Fees.

Additionally, Supply Agreement § 16.5 (transition assistance) does not apply if Supplier terminates for Customer's "uncured failure to pay undisputed Fees." If Supplier successfully argues the higher Fees are "undisputed" (because the increase was deemed accepted), it could terminate without providing the 180-day transition period.

**Recommended fix:**

- **Immediate:** Confirm whether Supplier has raised the timeliness issue. If not, do not draw attention to it. The Side Letter's mutual reservation of rights (¶ 6.1) and the "without prejudice" language (¶ 3.3) provide some protection, but they are not a waiver of the § 6.4 time limit.
- **Negotiated resolution:** In any settlement of the pricing dispute, include an express mutual waiver of the § 6.4 deemed-acceptance provision as applied to the February 9, 2026 Notice, or a stipulation that the increase was not accepted.
- **Systemic:** Implement a contractual-calendar alert for all notice deadlines (objections, non-renewal, cure periods). The 30-day objection window in § 6.4 is short and easily missed. Consider negotiating an extension to 45 days in the next amendment, or at minimum a provision that a late objection is effective if Supplier has not yet billed at the increased rate.

---

## Issue 3 – HIGH: Cyber/Technology E&O Policy Is Claims-Made with No Tail or Extended Reporting Period

**Where:** Certificate of Insurance § 9.1 (form: "claims-made and reported basis"); Supply Agreement § 14.1(d) (required coverage); Supply Agreement § 14.1 (duration: "throughout the Term and for three (3) years afterwards").

**The problem:**

The Technology E&O and Cyber Liability policy (Insurer D, Kestrel Point Specialty) is written on a **claims-made and reported** basis with a retroactive date of July 1, 2019 (Certificate § 9.5). For coverage to attach, the claim must be both made *and reported* during the policy period (or any applicable extended reporting period).

The Supply Agreement requires Supplier to maintain this coverage "throughout the Term and for three (3) years afterwards" (§ 14.1). The current policy period is 07/01/2026–07/01/2027 (Certificate § 5.2). The Initial Term ends June 30, 2028, and the 3-year tail runs to June 30, 2031.

**Gap:** If a data breach occurs in, say, 2028 (during the Term) but the claim is not made and reported until 2029 (after the then-current policy period has expired), coverage depends on whether the 2028–2029 policy was in force when the claim was reported. More critically, if the Agreement terminates in 2028 and a breach that occurred in 2027 is not discovered until 2030 (within the 3-year tail period), the claim must be reported during a policy period that is still in force. The Agreement requires the policy to be maintained, but it does not require:

- An **extended reporting period (tail)** of at least 3 years following the last policy in force; or
- That the claims-made policy include a **prior-acts / retroactive-date protection** that survives beyond the policy period for acts occurring during the Term.

The $50,000 per-claim retention (Certificate § 9.4) also means the first $50,000 of any cyber claim is borne by Supplier, not the insurer. While this is Supplier's problem financially, it creates an incentive for Supplier to resist settling or acknowledging smaller breaches.

**Why it matters for Broulav:**

A school-transportation data breach can take months or years to fully manifest (e.g., identity theft claims by parents surface well after the initial incident). If the claims-made policy has lapsed and no tail is in place, Broulav's recovery under the indemnity (§ 13.1) and the uncapped-liability carve-out (§ 12.3(c)) depends entirely on Supplier's (or the Parent Guarantor's) balance sheet, not on insurance.

**Recommended fix:**

- Require Supplier to evidence, at each renewal, that the claims-made policy includes a **retroactive date no later than July 1, 2025** (the Effective Date) and that the policy will be maintained (or a tail purchased) for the full 3-year post-Term period.
- Add to § 14.1(d) or a future amendment: "The technology errors and omissions and cyber liability policy shall include an extended reporting period of not less than three (3) years following the expiration or termination of the last policy in force during the Term, at Supplier's cost."
- Request a copy of the actual policy (not just the certificate) to confirm the claims-made mechanics, reporting-period language, and any prior-acts coverage.

---

## Issue 4 – HIGH: Five-Year Automatic Renewal with a 30-Day Notice Window

**Where:** Supply Agreement § 3.2.

**The problem:**

At the end of the 3-year Initial Term (June 30, 2028), the Agreement "shall renew automatically for successive **five (5) year** Renewal Terms" unless either party gives non-renewal notice "during the **thirty (30) day period ending one hundred eighty (180) days before** the expiration."

This means Broulav must deliver non-renewal notice between **January 1, 2028 and January 30, 2028** (180 to 210 days before June 30, 2028) to avoid a 5-year lock-in through 2033. If it misses that 30-day window, it is bound for five more years at the then-current Fees.

**Why it matters:**

- Five years is an extremely long commitment for technology that evolves rapidly (platform features, hardware generations, regulatory requirements).
- The notice window is narrow (30 days) and falls in the middle of the school year (January), when operations staff are focused on route service, not contract administration.
- There is no "for convenience" termination right in the Agreement. The only termination rights are for breach (§ 16.1), insolvency (§ 16.2), and chronic service failure (§ 16.3 / SLS § 11).
- The Fees "then in effect" apply during the Renewal Term (§ 3.2), meaning any price increases accepted (or deemed accepted) before the renewal carry forward for five years.

**Recommended fix:**

- **Calendar the deadline immediately.** Set an internal alert for **no later than December 1, 2027** to begin the non-renewal decision process, with a hard deadline of January 15, 2028 for delivery of notice (providing a 2-week buffer before the January 30 outside date).
- **Negotiate now (or at the next amendment):** Reduce the Renewal Term from 5 years to 1 or 2 years; widen the notice window to 60 days; or add a termination-for-convenience right exercisable at the end of any Renewal Term on 12 months' notice.
- **At minimum**, ensure the notice is sent by a method that creates an unambiguous record of delivery (certified mail + email, per § 18.1), and confirm receipt.

---

## Issue 5 – MEDIUM: One-Sided Assignment Rights

**Where:** Supply Agreement § 17.2; § 1.13 ("Permitted Transfer").

**The problem:**

Customer **cannot** assign without Supplier's consent. Supplier **can** assign without Customer's consent to: (a) an Affiliate; (b) a person acquiring "all or substantially all of the assets of Supplier's business line"; or (c) "any other person that assumes Supplier's obligations in writing." Supplier need only give notice within 30 days *after* the assignment is effective.

**Why it matters:**

- If Brouvais Group Holdings sells the school-bus product line to a competitor of Broulav (e.g., another transit operator that also supplies equipment), or to a financially weaker entity, Broulav is locked in.
- The "assumes obligations in writing" prong (c) is broad: a shell entity could paper over the assumption while lacking operational capacity.
- The Parent Guaranty protects against this to some extent (Guaranty § 3.2(g): the guaranty survives assignment unless Customer releases it), but the Parent Guarantor is a holding company (see Issue 7 below).
- Broulav has no right to terminate upon a Permitted Transfer, even if the assignee's credit profile, security posture, or operational capability is materially inferior.

**Recommended fix:**

- Negotiate a **termination right for Customer** if Supplier assigns to a person that is not an Affiliate and that does not have a credit rating or financial condition reasonably acceptable to Customer (determined in good faith).
- Alternatively, require **Customer's prior written consent** (not to be unreasonably withheld) for any Permitted Transfer other than to an Affiliate.
- At minimum, require that the assignee deliver financial statements and a security assessment to Customer within 30 days after the assignment, and that Customer may terminate within 60 days if the assignee fails to meet the insurance, security, and quality requirements of the Agreement.

---

## Issue 6 – MEDIUM: "Documentation" Redefined to Include Unilaterally Updated Online Help Center Content

**Where:** First Amendment § 2.3 (replacing Supply Agreement § 1.8); Supply Agreement § 7.5; § 9.1 (warranty).

**The problem:**

The amended definition of "Documentation" now includes "those made available through the Hosted Platform's online help center, **as updated by Supplier from time to time** in accordance with Section 7.5." Section 7.5 permits Supplier to update the platform "provided that no update materially reduces the functionality, security or performance."

The Product Warranty (§ 9.1) states that each hardware Product will "conform to its Specifications **and Documentation**." Specifications are fixed in Exhibit A, but Documentation is now a moving target that Supplier can change unilaterally (subject only to the "no material reduction" standard).

**Why it matters:**

- If Supplier updates the online help center to, for example, reclassify a feature from "standard" to "premium" or to remove a performance specification from the user manual, the warranty conformance standard shifts.
- The "no material reduction" qualifier is subjective and would require Broulav to monitor every Documentation update and object in real time.
- In a dispute, Supplier could argue that the current Documentation (as updated) is the applicable standard, not the version in effect at delivery.

**Recommended fix:**

- Amend the definition to provide that "Documentation" means the Documentation **in effect as of the date of delivery or installation** of the applicable Product, and that subsequent updates do not alter the warranty standard for already-delivered Products.
- Alternatively, require that any update to Documentation that affects Specifications or warranty conformance criteria be treated as a "Product Change" subject to the 90-day notice and Customer review process in Quality Agreement § 8.1–8.2.

---

## Issue 7 – MEDIUM: Parent Guarantor Is a Holding Company with Limited Operational Capacity

**Where:** Parent Guaranty § 2.3 (Performance on Demand); Supply Agreement § 20.1; Press Release § 12 (describing Brouvais Group Holdings as "a holding company").

**The problem:**

If Supplier fails to perform a non-payment Guaranteed Obligation (e.g., provide the Hosted Platform, install equipment, respond to a recall), the Parent Guarantor must "perform that obligation **or cause it to be performed**" within 10 Business Days (Guaranty § 2.3). Brouvais Group Holdings, Inc. is a Delaware holding company. It likely has no technicians, no data centers, no manufacturing capacity, and no platform of its own.

**Why it matters:**

- In a practical sense, the "performance" remedy is illusory for operational obligations. The Guarantor will almost certainly fall back on the indemnity ("Guarantor shall indemnify Customer against all losses"), which is monetary, not specific performance.
- For Broulav, a monetary indemnity is not a substitute for a working platform before the school year starts. If the Hosted Platform goes dark in August and the Guarantor cannot "cause it to be performed" for 10 days, Broulav's routes are affected.
- The 10-Business-Day period is also long in operational terms (2 calendar weeks).

**Recommended fix:**

- This is difficult to fix without renegotiating the Guaranty. However, Broulav should:
  - Monitor the Parent's financial statements (delivered quarterly under Guaranty § 7.1) for signs of distress.
  - Ensure the insurance program (particularly the cyber and technology E&O policies) is robust, since insurance is the most likely source of actual recovery if Supplier fails.
  - In any future amendment, seek a provision that if Supplier's failure to perform continues for more than 5 Business Days, Customer may engage a third party to perform and charge the cost to Supplier (and the Guaranty), rather than waiting for the Guarantor to "cause performance."

---

## Issue 8 – MEDIUM: Potential Breach of SLS § 10.3 (School Year Readiness Confirmation)

**Where:** Service Level Schedule § 10.3; Brouvais Press Release (August 12, 2025) §§ 4.7, 9.2.

**The problem:**

SLS § 10.3 requires: "On or before **August 1** of each year, Supplier shall confirm to Customer in writing that it has **completed** any Hosted Platform changes planned before the start of the school year, that it has tested the Hosted Platform against Customer's projected Vehicle count… and that Help Desk and Field Service staffing is sufficient…"

The Press Release, dated **August 12, 2025**, states that the platform release "is being deployed to all customers during scheduled maintenance windows outside route operating hours **over the coming two weeks**" (§ 4.7) and that it "is generally available as of the date of this announcement" (§ 9.2). Two weeks from August 12 is approximately August 26—**after** the August 1 confirmation deadline.

**Why it matters:**

If Supplier sent its § 10.3 confirmation on or before August 1, 2025, stating that planned changes were "completed," that statement was factually inaccurate given the deployment was still two weeks away. While this may not rise to a "material breach" triggering termination under § 16.1, it:
- Undermines Supplier's credibility on service-level commitments;
- Could be relevant if a deployment issue causes a Priority 1 Incident in the first weeks of the school year (Supplier might argue the issue was "known" and Customer was "on notice");
- Suggests Supplier's change-management process may not be as disciplined as the SLS requires.

**Recommended fix:**

- Request from Supplier a copy of the § 10.3 confirmation letter for the 2025–2026 school year. If it states changes were "completed" by August 1, document the discrepancy.
- In the next quarterly service review (SLS § 10.2), raise the issue and request confirmation that the 2026–2027 school year readiness process will be completed by August 1, 2026, with the deployment schedule provided in advance.

---

## Issue 9 – MEDIUM: Liability Cap May Be Inadequate for Loss of District Contracts

**Where:** Supply Agreement § 12.1 (exclusion of indirect/consequential damages), § 12.2 (cap at 12 months' fees).

**The problem:**

If a prolonged platform failure or a string of hardware defects causes Broulav to lose a District Contract (or be assessed liquidated damages under one), the lost revenue and the district's damages claim are likely "indirect, incidental, special, consequential" losses excluded by § 12.1. Even if characterized as direct damages, recovery is capped at trailing 12-month fees.

For a fleet of, say, 200 buses at $14/vehicle/month, platform fees alone are ~$33,600/year. Hardware and installation add perhaps $500,000–$1,000,000 depending on the refresh cycle. The 12-month cap is therefore in the low-to-mid six figures. A single lost District Contract could be worth seven or eight figures annually.

**Mitigating factors:** The cap does not apply to indemnification obligations (§ 12.3(a)), gross negligence/willful misconduct (§ 12.3(b)), Security Incidents (§ 12.3(c)—though see Issue 1), or death/bodily injury (§ 12.3(e)). So the cap is most relevant for commercial/operational failures short of those categories.

**Recommended fix:**

- Negotiate a **super-cap** (e.g., 2× or 3× the general cap) for failures that cause Customer to lose or be penalized under a District Contract.
- Alternatively, add an express provision that Supplier's liability for breach of the Service Level Schedule (beyond service credits) is not subject to the § 12.1 consequential-damages waiver, given that the SLS already contemplates operational disruption as the core risk.
- At minimum, ensure Broulav's District Contracts include flow-down indemnities from the districts that are capped at levels consistent with what Broulav can recover from Supplier.

---

## Issue 10 – MEDIUM: No Waiver of Subrogation on Cyber Policy

**Where:** Certificate of Insurance § 5.2 (Insurer D column: "Waiver of subrogation: **No**"); compare § 5.2 for Insurers A, B, C, E (all "Yes").

**The problem:**

The Technology E&O/Cyber policy (Kestrel Point Specialty) does not include a waiver of subrogation in favor of Broulav. If the cyber insurer pays a claim and then determines that Broulav's own negligence (e.g., a misconfigured firewall at Broulav's depot that allowed lateral movement) contributed to the breach, the insurer could seek recovery from Broulav.

All other policies (CGL, Auto, Workers' Comp, Umbrella) include waiver of subrogation endorsements (Certificate Schedule A).

**Why it matters:**

This creates a residual subrogation exposure for Broulav in a data-breach scenario. While the likelihood is low (the breach would need to originate from or be significantly contributed to by Broulav's systems), the consequences could be material given the $5M policy limit.

**Recommended fix:**

- Request that Supplier cause the cyber insurer to add a waiver of subrogation endorsement in favor of Broulav and its Affiliates, consistent with the other policies. This should be a condition of the next renewal certificate.
- In the interim, ensure Broulav's own network security at depots is robust (segmentation of bus-network devices from corporate IT, MFA on all platform access, etc.) to minimize any argument of contributory negligence.

---

## Issue 11 – MODERATE: Field Service Rates for Excluded Damage Are Unspecified

**Where:** Service Level Schedule § 5.5; Supply Agreement § 9.6.

**The problem:**

SLS § 5.5 provides that Field Service for damage "excluded under Section 9.6 of the Agreement" (accident, misuse, vandalism, unauthorized modification) "shall be charged at Supplier's **standard rates notified to Customer in writing**." No such rates are set out in the Agreement, any exhibit, or any document in the folder.

**Why it matters:**

Vandalism of stop-arm cameras and GPS units is a known risk in the school-bus industry. If a camera is smashed, Broulav would need to pay Supplier's "standard rates" for the repair or replacement, plus the hardware cost. Without a pre-agreed rate card, this invites disputes—particularly during time-sensitive situations (e.g., a camera is vandalized the week before the school year starts).

**Recommended fix:**

- Request that Supplier provide its standard rates for out-of-warranty Field Service (labor, travel, parts markup) in writing, and that those rates be incorporated by reference into the SLS or a future amendment.
- Alternatively, negotiate a fixed per-visit rate for vandalism/accident repairs, with hardware charged at the Exhibit B unit price.

---

## Issue 12 – MODERATE: Brouvais Group Holdings (the Parent/Guarantor) Is Also a Subprocessor

**Where:** DPA Annex 4 (Approved Subprocessors); Parent Guaranty (identifying Brouvais Group Holdings as Guarantor).

**The problem:**

Brouvais Group Holdings, Inc.—the same entity that is the Parent Guarantor—is listed as an approved Subprocessor for "Shared information technology security monitoring and help desk support for Supplier" (DPA Annex 4). This means the holding company has contractual access to Customer Data (at least security-monitoring data and help-desk tickets that may reference Student Data).

**Why it matters:**

- **Conflict of roles.** The Guarantor is supposed to be a financially independent backstop. If the Guarantor is also processing Customer Data, a security incident at the Guarantor's IT infrastructure could simultaneously (a) trigger the Guarantor's own data-protection obligations as a Subprocessor and (b) impair its ability to perform as Guarantor.
- **Expanded attack surface.** More entities with access to Student Data means more potential vectors for a breach.
- **Concentration risk.** If Brouvais Group Holdings experiences financial distress, both the guaranty and the subprocessor data-protection obligations are affected simultaneously.

**Recommended fix:**

- Request that Supplier provide a description of the specific data Brouvais Group Holdings accesses as a Subprocessor and the security controls in place at the parent's facility.
- In the next DPA amendment or subprocessor review, consider requiring that the parent's access be limited to aggregated security-alert data (no Student Data content) or that the parent be removed as a Subprocessor and its functions performed by a dedicated entity.
- Monitor the parent's financial statements (Guaranty § 7.1) with particular attention to any indicators of distress that could affect both its guaranty capacity and its subprocessor security obligations.

---

## Issue 13 – LOWER: Customer's Obligation to Notify School Calendars Could Excuse Supplier from Service Levels

**Where:** Service Level Schedule § 12.3(c).

**The problem:**

"Customer shall… (c) notify Supplier of its school calendars, summer session dates and other days on which routes will operate, so that Route Operating Hours can be determined. **Supplier is excused from a commitment in this Schedule only to the extent its failure is caused by Customer's failure to perform these responsibilities**, and only if Supplier promptly notifies Customer of that failure."

**Why it matters:**

If Broulav fails to notify Supplier of a summer session day or a special-education route day, and the platform is down on that day, Supplier could argue it is "excused" from the Availability commitment because it did not know the day was a Route Operating Hours day. The definition of "Route Operating Hours" (SLS § 1.2(n)) is "each day on which Customer operates any route under a District Contract, including school days, summer session days and days on which Customer operates extracurricular or special education routes **notified to Supplier**."

**Recommended fix:**

- Designate a single owner (e.g., the Director of Fleet Maintenance) responsible for delivering the annual school calendar, summer session dates, and any mid-year route changes to Supplier by a fixed deadline (e.g., June 1 for the upcoming school year, and within 5 Business Days of any change).
- Maintain a written log of all calendar notifications sent to Supplier.
- In the quarterly service reviews, confirm that Supplier's system reflects the current calendar.

---

## Issue 14 – LOWER: Quality Metrics "Annualized" Language Is Ambiguous

**Where:** Quality Agreement Annex 4 (Field Failure rate row).

**The problem:**

The Field Failure rate target is "Not more than 2.0% per Hardware Product," measured as "Field Failures in the quarter, divided by units installed and active, **annualized**." It is unclear whether:
- (a) the quarterly failure count is multiplied by 4 to project an annual rate, then compared to 2.0% (meaning the actual quarterly rate must be ≤ 0.5%); or
- (b) the rate is simply expressed on an annual basis (i.e., failures in the quarter ÷ units × 4), with a 2.0% annualized threshold (same as (a)); or
- (c) the quarterly rate (failures ÷ units, without multiplication) is compared directly to 2.0%.

Interpretations (a) and (b) are the same and very strict (0.5% quarterly). Interpretation (c) is more lenient (2.0% quarterly = 8% annualized).

**Why it matters:**

This affects when Supplier is triggered to open a CAPA (Quality Agreement § 10.2) and when Broulav can demand an improvement plan (§ 11.2, after two consecutive quarters of missed targets). If the target is 0.5% quarterly, a single failure in a 200-unit fleet in a quarter (0.5%) is at the threshold; two failures (1.0%) triggers a CAPA. If the target is 2.0% quarterly, the threshold is much higher.

**Recommended fix:**

- Seek clarification from Supplier's Quality Representative (Desmond Achterberg, per Quality Agreement Annex 3) at the next quarterly quality review (Quality Agreement § 2.4).
- Propose a conforming amendment to Annex 4 that states the formula explicitly, e.g., "(Field Failures in the Measurement Quarter ÷ Units Installed and Active at Quarter End) × 4 ≤ 2.0%."

---

## Additional Observations (Not Numbered as Issues)

- **Press Release compliance with § 20.6:** The August 12, 2025 press release does not name Broulav or any District Contract counterparty and does not describe the Agreement. It appears compliant with Supply Agreement § 20.6. However, it does announce expanded service capacity in Broulav's exact operating area (Westchester County), which could be used by Broulav's competitors. No action required, but worth being aware of.

- **Spare Pool mechanics (First Amendment § 4.7):** The 2-Business-Day recording requirement for removals (§ 4.7(c)) is tight for depot operations. Ensure depot managers are trained on the process. The default calculation (3% of installed units, rounded up) is reasonable for three depots.

- **Insurance certificate currency:** The current certificate (HSIB-BFS-2026-0418, issued June 26, 2026) covers the policy period 07/01/2026–07/01/2027. The next renewal certificate is due by July 1, 2027. Calendar this.

- **DPA § 6.3 (SOC 2 report):** Supplier must obtain a SOC 2 Type II report at least every 12 months and provide a copy or summary to Customer on request. Broulav should make this request annually (or upon any Security Incident) to verify ongoing compliance.

---

## Priority Action Items

| # | Action | Owner | Deadline |
|---|---|---|---|
| 1 | Negotiate restoration of Security Incident definition (or fault-standard compromise) | Legal | Before next amendment cycle |
| 2 | Implement contractual-calendar alert for § 6.4 objection deadlines and § 3.2 non-renewal window | Legal / COO | Immediate |
| 3 | Request actual cyber/technology E&O policy form; negotiate tail coverage requirement | Legal | Before 07/01/2027 renewal |
| 4 | Calendar non-renewal decision process for January 2028 | COO / Legal | Set alert for December 1, 2027 |
| 5 | Request Supplier's out-of-warranty Field Service rate card | Fleet Maintenance | Next quarterly review |
| 6 | Request § 10.3 confirmation letter for 2025–2026; document discrepancy | Legal | Immediate |
| 7 | Clarify "annualized" Field Failure rate formula with Supplier's Quality Rep | Fleet Maintenance | Next quarterly quality review |
| 8 | Designate calendar-notification owner and process | COO | Before 2026–2027 school year planning |