# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Fumar Architectural Glass, Inc. – Issues Identified in Preral Software License Arrangement

---

## Summary

I reviewed all eight documents in the matter folder. The core relationship is the Software License Agreement (the "Agreement") between Preral Fabrication Software, LLC ("Preral") and Fumar, as amended by the Side Letter (June 9, 2025), with the SOW No. 1, Service Level Schedule, and Nesbrook parent guaranty as ancillary documents. Fumar has delivered a guaranty demand letter (December 1, 2026) seeking a $412,500 refund of the Milestone 3 implementation fee. The Float Glass Supply Agreement (Ostrander) and the Mutual NDA (Kelderman) are separate commercial relationships included for context.

I have identified **eight issues** requiring attention, prioritized below.

---

## Issue 1 – Fort Worth Plant Is Not a Licensed Site

**Where:**
- Agreement, Exhibit A (lists only the Allentown Plant)
- Agreement § 3.1 (production instances limited to Licensed Sites)
- Agreement § 3.5 (excess-use fees at 150% of list price for use outside Licensed Sites)
- Agreement § 3.2 (addition of sites requires written amendment to Exhibit A)
- SOW § 2.2 (explicitly includes "the Fort Worth tempering and insulating-glass plant at 4700 Blue Mound Road, Fort Worth, Texas 76106" in deployment scope)
- SOW § 4.1 (Milestone 4 target date: June 30, 2026, for Fort Worth)

**Why it matters:**
The SOW commits Preral to deploy the Licensed Software at Fort Worth, but the Agreement permits production installation only at sites listed in Exhibit A. Under § 16.4 (Order of Precedence), the Agreement controls over the SOW in the event of conflict. If Fumar goes live at Fort Worth without first amending Exhibit A, Fumar would be in breach of § 3.1 and exposed to excess-use fees under § 3.5 at 150% of Preral's list price, running from the date excess use began. Given that Milestone 4's target date (June 30, 2026) has likely already passed or is imminent, this is an urgent gap.

**Recommended fix:**
Execute a written amendment to Exhibit A adding the Fort Worth Plant before any production go-live there, per § 3.2. The amendment should state any additional license fee. Preral is contractually obligated not to unreasonably withhold consent (§ 3.2, last sentence). If Preral resists, escalate through the Steering Committee (SOW § 8.2) and, if necessary, invoke the dispute-resolution process (Agreement § 16.3). Do not deploy at Fort Worth until the amendment is signed.

---

## Issue 2 – Side Letter Cross-Reference Strips IP Indemnity from Liability-Cap Exclusion

**Where:**
- Agreement § 11.3(a) (original): excludes "Licensor's obligations under Section 10.1" from the liability cap in § 11.1
- Side Letter § 2.1: deletes and restates Section 10 in its entirety
- Side Letter, Annex 1 § 10.1: now the "Licensor On-Site Indemnity" (bodily injury, death, tangible property damage)
- Side Letter, Annex 1 § 10.3: now the "Licensor Intellectual Property Indemnity"
- Side Letter § 3.1: "each reference in the Agreement … to Section 10, or to any subsection of Section 10, refers to Section 10, or to that subsection, as amended and restated by this Side Letter"

**Why it matters:**
Before the Side Letter, § 11.3(a) carved the IP indemnity (then § 10.1) out of the liability cap, meaning Preral's IP indemnity exposure was uncapped. After the Side Letter, the reference in § 11.3(a) to "Section 10.1" now points to the on-site indemnity. The IP indemnity moved to § 10.3, which is **not** referenced in § 11.3. As a result, Preral's IP indemnity obligation is now subject to the § 11.1 cap (total fees paid or payable in the 12 months preceding the claim). This is almost certainly a drafting error in the Side Letter's cross-reference provision, but as written it materially reduces Fumar's protection against third-party IP claims.

**Recommended fix:**
Negotiate a corrective amendment to the Side Letter (or a new side letter) that adds "Licensor's obligations under Section 10.3" to the list of exclusions in § 11.3. Given that the Side Letter already has the highest precedence under § 16.4, a clarifying side letter is the cleanest mechanism. If Preral resists, at minimum document the issue in a letter to Preral's CEO (per § 16.1 notice requirements) to preserve the argument that the original intent was to keep the IP indemnity uncapped.

---

## Issue 3 – Guaranty Demand May Be Outside the 60-Day Window

**Where:**
- Guaranty § 4.2: Guarantor is released unless Beneficiary delivers a Demand "within sixty (60) days after the date on which Beneficiary first notifies Licensor in writing of Licensor's failure to pay or perform that Guaranteed Obligation"
- Demand Letter § 2.1: Default Notice delivered to Preral on August 17, 2026
- Demand Letter § 2.2: Default Notice stated Fumar "would require refund of the Milestone 3 Fee" if breaches were not cured
- Demand Letter § 2.4: Cure period expired September 16, 2026
- Demand Letter § 2.5: "Fumar has demanded that Preral refund the Milestone 3 Fee" (no date given)
- Demand Letter dated December 1, 2026

**Why it matters:**
Nesbrook will likely argue that Fumar's "first written notification" of Preral's failure to perform was the August 17 Default Notice, which made the refund conditional on non-cure. Sixty days from August 17 is October 16. The December 1 demand would then be 46 days late, releasing Nesbrook from liability under § 4.2.

Fumar's counter-argument is that the Default Notice was a notice of *breach*, not a notice of *failure to pay or perform the refund obligation*. The refund obligation only crystallized after the cure period expired (September 16). If Fumar's first specific written demand for the refund from Preral came in late September or October, the 60-day window may still be open as of December 1. But the demand letter does not state the date Fumar first specifically demanded the refund from Preral, leaving the record ambiguous.

**Recommended fix:**
- Immediately confirm the exact date Fumar first sent Preral a written, unconditional demand for the $412,500 refund (distinct from the conditional Default Notice). If that date is on or after October 2, 2026, the December 1 demand is within 60 days and the window is satisfied.
- If the date is earlier than October 2, prepare a fallback position: argue that the Default Notice was a notice of breach (not of failure to perform the refund obligation), and that the refund obligation was not "due" until after the cure period expired. Cite Guaranty § 2.2, which conditions the Demand on Licensor's failure to perform "when due."
- In either case, send a supplemental letter to Nesbrook (copy to Preral) that (a) reiterates the demand, (b) expressly states the date Fumar first notified Preral of the failure to perform the refund obligation, and (c) makes clear that Fumar considers the demand timely under § 4.2. This creates a record that is harder for Nesbrook to dispute.

---

## Issue 4 – Liability Cap May Limit Recovery for Additional Losses

**Where:**
- Agreement § 11.1: cap = "total fees paid or payable in the 12 months preceding the claim"
- Agreement § 11.3: exclusions from cap (as analyzed in Issue 2, the IP indemnity is no longer excluded)
- Demand Letter § 4.1: Fumar reserves rights for "additional losses" including overtime, remade glass, expedited freight, and consultant fees
- Guaranty § 2.4: "Guarantor's liability … is no greater than Licensor's liability … and Guarantor is entitled to the benefit of every limitation of liability … available to Licensor"

**Why it matters:**
The $412,500 refund demand is likely within the cap (total fees paid in the preceding 12 months include at least the $385,000 Annual License Fee plus the $412,500 Milestone 3 Fee, for a cap of roughly $797,500 or more). But Fumar's reserved "additional losses" (overtime, remade glass, expedited freight, consultant fees) could push total damages above the cap. Because Guaranty § 2.4 gives Nesbrook the benefit of the same cap, Fumar cannot recover above the cap from either Preral or Nesbrook unless an § 11.3 exclusion applies.

The most plausible exclusion is § 11.3(c) (gross negligence, fraud, or willful misconduct). If Preral certified Milestone 3 as complete and passed acceptance testing while knowing the Equipment Interfaces were defective, that could support a willful-misconduct or fraud argument that would take the claim outside the cap.

**Recommended fix:**
- Quantify the additional losses now. If total damages (refund + losses) exceed the cap, Fumar needs a theory to get outside it.
- Develop the factual record on Preral's state of mind at the time of the Milestone 3 certification. The demand letter's enclosure list (item 4: "Preral's written certification of completion") and the summary log of failures (item 7) are the starting point. If internal Preral communications show awareness of the defects before certification, preserve them via the litigation hold already requested (Demand Letter § 5).
- In any litigation, plead § 11.3(c) as an alternative theory to avoid the cap.
- As a negotiating lever: the cap is mutual and applies to Fumar's payment obligations as well (§ 11.3(d)), so Preral/Nesbrook have an interest in resolving the dispute within the cap structure.

---

## Issue 5 – Auto-Renewal with a Narrow 30-Day Non-Renewal Window

**Where:**
- Agreement § 12.2: automatic renewal for successive 3-year terms unless either Party gives written notice of non-renewal "during the period beginning 120 days and ending 90 days before the expiration"
- Agreement § 4.1: Annual License Fee of $385,000
- Agreement § 12.2 (last sentence): "The Annual License Fee stated in Section 4.1 applies during each Renewal Term" (no escalation)

**Why it matters:**
The fixed-fee provision is favorable to Fumar (no inflationary adjustment). But the non-renewal window is only 30 days long (from 120 to 90 days before expiration). The Initial Term expires March 1, 2028. The non-renewal window is therefore **November 1, 2027 through December 1, 2027**. If Fumar misses that window, it is locked in for another three years (through March 1, 2031) at $385,000/year. Given that Fumar is already experiencing significant implementation problems, it may want the option to walk away at the end of the Initial Term, but a missed calendar date eliminates that option.

**Recommended fix:**
- Calendar the non-renewal window now: **November 1, 2027 (open) – December 1, 2027 (close)**. Set internal reminders at 150 days and 135 days before expiration.
- Consider whether to negotiate a broader window (e.g., 180 to 90 days) as part of any amendment package (see Issue 1 and Issue 2). If Preral is amenable to the Exhibit A amendment for Fort Worth, bundle the renewal-window expansion.
- If Fumar intends to renew, the fixed fee is a benefit; if Fumar intends to exit, the narrow window is a trap. The decision should be made well before November 2027, informed by whether Preral has resolved the Milestone 3 issues and completed Fort Worth.

---

## Issue 6 – SOW Acceptance Process: Discrepancy Between Contract Requirement and Actual Payment Trigger

**Where:**
- SOW § 5.3: "Licensor may invoice each Milestone Fee upon **Licensee's issuance of the Acceptance Certificate** for that Milestone"
- SOW § 6.4: Licensee issues the Acceptance Certificate or a written rejection notice
- SOW § 6.6: "Issuance of an Acceptance Certificate does not waive Licensee's rights under Sections 13.2 and 13.4 of the Agreement"
- Demand Letter § 1.3: "Fumar paid the Milestone 3 Fee after **Preral certified in writing** that Milestone 3 was complete and that the applicable acceptance tests had been passed"

**Why it matters:**
The SOW requires Fumar's own Acceptance Certificate as the invoicing trigger. The demand letter describes payment as following Preral's Completion Certificate (which is a different document under SOW § 1.2 – it states the work is "ready for acceptance testing," not that acceptance has occurred). If Fumar never issued an Acceptance Certificate for Milestone 3, then Preral had no contractual right to invoice, and Fumar's payment was voluntary. This strengthens Fumar's position that the payment was made in reliance on Preral's misrepresentation, not as a condition of acceptance.

However, if Fumar's project manager did sign an Acceptance Certificate (perhaps under time pressure or misunderstanding the process), Preral could argue Fumar accepted the deliverable. SOW § 6.6 protects Fumar's warranty rights even after acceptance, but it does not protect against a Preral argument that acceptance estops a refund claim.

**Recommended fix:**
- Confirm internally whether Fumar's Project Manager issued an Acceptance Certificate for Milestone 3. If not, this is a strong point in Fumar's favor and should be emphasized in any response to Nesbrook or in litigation.
- If an Acceptance Certificate was issued, assess the circumstances. SOW § 6.6 preserves warranty claims, and the demand letter already relies on §§ 13.2 and 13.4. The refund claim under § 12.6(d) (upon termination for cause) is the stronger path, and acceptance does not bar termination for a material breach that was not cured.
- In any event, the demand letter's framing (reliance on Preral's certification) is appropriate. Do not concede that Fumar issued an Acceptance Certificate unless the record clearly shows it.

---

## Issue 7 – Service Credit Monthly Cap Limits Remedies for Ongoing Failures

**Where:**
- Service Level Schedule § 6.1: Monthly Fee = 1/12 of Annual License Fee ≈ $32,083
- Service Level Schedule § 6.4: "The total Service Credits for any calendar month shall not exceed thirty-five percent (35%) of the Monthly Fee. Credits above that amount are not carried forward."
- Maximum monthly credit: ~$11,229

**Why it matters:**
Given the recurring Severity 1 and Severity 2 incidents described in the demand letter (furnace load transmission failures, autoclave double-booking, IG labeling errors), Fumar is likely entitled to substantial service credits. But the 35% monthly cap means Fumar recovers at most ~$11,229 per month, even if the actual value of lost productivity is far higher. Credits above the cap are forfeited ("not carried forward"). Over the months the failures persisted (June–November 2026, per the demand letter's enclosure item 7), Fumar may have left significant value on the table.

Additionally, Service Credits are characterized as a "price adjustment" and are "without prejudice to Licensee's other rights and remedies" (§ 6.6), so they do not cap Fumar's damages claim. But they are the only *automatic* remedy for SLA failures, and their modest size limits their practical value as a negotiating chip.

**Recommended fix:**
- Calculate the service credits Fumar was owed for each month from June 2026 through the present, using the incident log (enclosure item 7 to the demand letter). Even if the amounts are modest, they should be claimed and applied against the next invoice per Agreement § 4.8.
- Do not rely on service credits as the primary remedy. The stronger claims are the refund (via termination for cause under § 12.3) and damages for breach.
- If Fumar negotiates a settlement, include the accrued service credits as a component of the total amount owed.

---

## Issue 8 – Volume Commitment to Ostrander May Be Affected by Production Disruptions

**Where:**
- Float Glass Supply Agreement § 2.2: Fumar must purchase ≥ 70% of its Annual Forecast each Contract Year
- Float Glass Supply Agreement § 2.3: shortfall fee = 5% of Unit Price on shortfall volume
- Float Glass Supply Agreement § 2.3(iii): shortfall reduced by volumes Fumar "could not purchase because of … a force majeure event under Section 15.6"
- Float Glass Supply Agreement § 15.6: force majeure does not include a party's own operational failures
- Demand Letter § 4.1(a)–(c): Fumar incurred overtime, remade glass, and expedited freight due to Preral's breaches

**Why it matters:**
If the Milestone 3 failures reduced Fumar's production throughput (manual furnace load planning, remade glass, relabeling delays), Fumar's actual glass consumption may fall below 70% of its Annual Forecast to Ostrander. The shortfall fee is modest (5% of Unit Price on the shortfall), but it is an avoidable cost. Software failures are not a force majeure event under § 15.6, so Fumar cannot reduce the shortfall volume on that basis. The shortfall is reduced only by Ostrander's own failures, rejection of defective product, or true force majeure.

**Recommended fix:**
- Track Fumar's actual glass purchases against the Annual Forecast for the current Contract Year (January 6, 2025 – January 5, 2026, or the applicable period). If Fumar is trending below 70%, consider whether to increase purchases in the remaining period to avoid the shortfall fee, or whether the fee is immaterial.
- If Fumar ultimately owes a shortfall fee to Ostrander, assess whether Preral's breaches (which reduced production capacity) are a recoverable component of Fumar's damages from Preral. This would be a direct-damages claim (not consequential), strengthening the case for recovery within the liability cap.
- No action is needed on the Ostrander agreement itself; the issue is one of damage quantification in the Preral dispute.

---

## Priority Matrix

| # | Issue | Severity | Time Sensitivity |
|---|-------|----------|-----------------|
| 3 | Guaranty 60-day window | **Critical** – could void the demand | Immediate |
| 1 | Fort Worth not in Exhibit A | **High** – ongoing breach risk | Before Fort Worth go-live |
| 2 | IP indemnity cap exclusion lost | **High** – structural exposure | Next amendment opportunity |
| 4 | Liability cap on additional losses | **High** – limits recovery | Before filing suit |
| 6 | Acceptance Certificate discrepancy | **Moderate** – affects narrative | Before responding to Nesbrook |
| 5 | Auto-renewal window | **Moderate** – calendar risk | By September 2027 (decision); Nov 1 – Dec 1, 2027 (notice) |
| 7 | Service credit cap | **Low** – modest dollar impact | Claim at next invoice |
| 8 | Ostrander volume commitment | **Low** – secondary exposure | End of Contract Year |

---

## Suggested Next Steps

1. **Today:** Confirm the date Fumar first sent Preral an unconditional written demand for the $412,500 refund. If that date is uncertain, instruct the client to pull the communication record. This determines whether the Guaranty demand is timely (Issue 3).
2. **This week:** Draft a supplemental letter to Nesbrook (and copy to Preral) that (a) reiterates the demand, (b) states the date of Fumar's first written notification to Preral of the failure to perform the refund obligation, and (c) addresses any timing defense head-on (Issue 3).
3. **This week:** Confirm whether an Acceptance Certificate was issued for Milestone 3 (Issue 6). Adjust the demand narrative accordingly.
4. **Before Fort Worth go-live:** Prepare and send the Exhibit A amendment adding the Fort Worth Plant (Issue 1).
5. **Within 30 days:** Prepare a corrective side letter addressing the § 11.3(a) cross-reference error (Issue 2). Bundle with the Exhibit A amendment if Preral is receptive.
6. **Ongoing:** Quantify additional losses (overtime, remade glass, expedited freight, consultant fees) and assess whether total damages exceed the § 11.1 cap. If so, develop the willful-misconduct/fraud theory to invoke § 11.3(c) (Issue 4).