# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Fodoux Water Chemistry, Inc. – Gekus Process Software, LLC: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all six documents in the matter folder: the Software License Agreement ("**Agreement**"), the Side Letter ("**Side Letter**"), Statement of Work No. 1 ("**SOW**"), Order Form No. 1 ("**Order Form**"), the Project Kickoff Meeting Notes ("**Kickoff Notes**"), and Gekus's Certificate of Insurance ("**COI**"). Below are the issues I have identified, ordered by priority. For each I note where it appears, why it matters for Fodoux, and a recommended fix.

---

## HIGH PRIORITY

### 1. Overly Broad Exclusivity Covenant

**Where:** Side Letter §2.1; Agreement §1.1 (definitions of "Facility," "Competing Product," "Gekus Product Catalog").

**Issue.** Side Letter §2.1 provides: "During the Term, Licensee shall not license, procure or use any Competing Product at any Facility." Three definitions make this restriction far broader than the scope of what Fodoux actually licensed:

- "Facility" means *any* plant, warehouse or laboratory owned or operated by Fodoux or its Affiliates *anywhere in the world* (Agreement §1.1). Fodoux has licensed the Dosing Optimizer at only four plants, but the covenant covers all of them.
- "Competing Product" means any software with functionality "substantially similar to *any* module listed in the Gekus Product Catalog" (Agreement §1.1). The Catalog includes the Dosing Optimizer, the Laboratory Information Management module, and the SCADA Historian module, among others. Fodoux is therefore restricted from using competing LIMS or historian software at any facility, even though it licensed only the Dosing Optimizer.
- The restriction runs for the full Term, which includes automatic renewals (see Issue 4 below), potentially locking Fodoux in for a decade or more.

Side Letter §2.2 confirms this was the consideration for Gekus's roadmap and pricing commitments, so Gekus will resist narrowing it.

**Why it matters.** Fodoux cannot adopt a competing LIMS, historian, or dosing tool at any of its plants for the life of the agreement. If Gekus's product underperforms or Fodoux's needs evolve, Fodoux has no exit without breaching the Side Letter.

**Recommended fix.** Negotiate an amendment to Side Letter §2.1 to limit the covenant to (a) the four Licensed Sites identified in Order Form §2.2, and (b) Competing Products that are substantially similar to the Dosing Optimizer module only (i.e., delete the reference to "any module listed in the Gekus Product Catalog"). If Gekus resists, at minimum add a carve-out permitting Fodoux to use a Competing Product at a Facility if the Dosing Optimizer is not deployed at that Facility.

---

### 2. One-Sided Environmental Indemnity in the SOW

**Where:** SOW §8.1 (Fodoux's indemnity to Gekus) compared with SOW §8.2 (Gekus's indemnity to Fodoux).

**Issue.** SOW §8.1 requires Fodoux to indemnify Gekus for "all claims, suits, proceedings, losses, damages, fines, penalties, costs and expenses, including reasonable attorneys' fees, arising from the operation of chemical feed equipment at any Site during the Project, including any actual or alleged exceedance or violation of any discharge permit, pretreatment permit or other environmental authorization applicable to a Site, any release or spill of water treatment chemicals, and any claim under environmental laws relating to a Site."

SOW §8.2, by contrast, requires Gekus to indemnify Fodoux only for "third-party claims for bodily injury, death or damage to tangible property to the extent caused by the negligent acts or omissions of Gekus personnel *while present at a Site*."

The asymmetry is stark:

- Fodoux's indemnity covers environmental and permit claims regardless of fault and regardless of whether Gekus personnel are on site. If the Dosing Optimizer's recommendations cause a permit exceedance, Fodoux must indemnify Gekus.
- Gekus's indemnity is limited to negligence, limited to tangible property and personal injury (not environmental damage), and limited to the period Gekus personnel are physically present. It does not cover software defects, remote support errors, or dosing model miscalculations.

**Why it matters.** The entire purpose of the Dosing Optimizer is to control chemical feed. If a dosing error causes a permit violation or environmental release, Fodoux's indemnity in §8.1 could require it to hold Gekus harmless for the resulting fines, penalties, and third-party claims. Meanwhile, Gekus's narrow indemnity in §8.2 provides no protection for environmental damage caused by the software itself.

**Recommended fix.** Amend SOW §8.1 to exclude from Fodoux's indemnity any claim "to the extent arising from or caused by (a) a defect in the Licensed Module or its dosing models, (b) Gekus's negligence or willful misconduct, or (c) Gekus's failure to perform the Professional Services in accordance with the Solution Design." Correspondingly, expand SOW §8.2 to include environmental damage and to cover Gekus's remote activities (not just on-site presence). At minimum, add language making clear that Fodoux's indemnity does not apply where the chemical feed equipment was operating in closed-loop mode under setpoints generated by the Licensed Module.

---

### 3. Perpetual, Irrevocable License to Fodoux's Operational Data

**Where:** Agreement §7.3.

**Issue.** Fodoux grants Gekus a "non-exclusive, worldwide, royalty-free, perpetual and irrevocable license to collect, copy, store, analyze, aggregate and otherwise use Operational Data to provide, maintain, support and improve the Software and Licensor's products and services, to train and calibrate dosing models, and to develop benchmarking and analytics."

The license is perpetual and irrevocable — it survives termination of the Agreement (see Agreement §12.7, which lists Section 7 as surviving). The only restriction is that Gekus "shall not disclose Operational Data to any third party in a form that identifies Licensee or any Facility."

**Why it matters.** Fodoux's Operational Data includes dosing rates, chemical feed records, sensor readings, and plant operating data (Agreement §1.1). This is competitively sensitive information about Fodoux's formulations, process conditions, and chemical consumption. Even in aggregated or anonymized form, Gekus can use this data indefinitely to:

- Improve the Dosing Optimizer for Fodoux's competitors (who are also Gekus customers);
- Develop "benchmarking and analytics" products that may reveal Fodoux's relative performance or chemical costs;
- Train dosing models that encode Fodoux's process knowledge.

The "perpetual and irrevocable" language means Fodoux has no ability to claw back this data even if the relationship sours.

**Recommended fix.** Negotiate a limitation on the license in Agreement §7.3. Options, in order of preference:

1. Make the license co-terminous with the Agreement (delete "perpetual and irrevocable"; replace with "for the Term and for [90] days thereafter for data export and transition").
2. If Gekus insists on a longer tail for model training, limit it to a fixed period (e.g., three years post-termination) and prohibit use of the data to develop products or services offered to Fodoux's direct competitors.
3. At minimum, add a requirement that "benchmarking and analytics" outputs be truly de-identified such that no single customer's data can be reverse-engineered, and prohibit Gekus from using Fodoux's data to set pricing or service levels for Fodoux's named competitors.

---

### 4. Automatic Renewal for 60-Month Terms

**Where:** Agreement §12.2; Order Form §3.1.

**Issue.** Agreement §12.2 provides that upon expiration of the Initial Term, the Agreement and each Order Form "shall renew automatically for successive renewal terms, each equal in length to the Initial Term, unless either party gives the other written notice of non-renewal at least sixty (60) days before the end of the then-current term."

The Initial Term is 60 months (Order Form §3.1), ending March 1, 2031. If Fodoux does not give notice by approximately January 1, 2031, it is locked in for another 60 months (through March 2036). Each subsequent renewal is also 60 months.

**Why it matters.** A 60-month auto-renewal is unusual and creates significant lock-in risk. Fodoux could inadvertently commit to a decade of subscription fees ($4,120,000 over two renewal cycles) simply by missing a 60-day notice window. The renewal fees are set by Agreement §5.8: if the Order Form doesn't specify renewal fees, they default to "the Fees in effect at the end of the immediately preceding term" — so no increase, but also no decrease even if market rates fall.

**Recommended fix.** Calendar the non-renewal notice deadline immediately. The notice must be given at least 60 days before March 1, 2031, i.e., by **January 1, 2031**. Set an internal reminder for no later than November 1, 2030 to allow time for business review. Additionally, consider negotiating an amendment to reduce the renewal term to 12 or 24 months, or to add a right of termination for convenience at the end of the Initial Term with 90 days' notice and a pro-rata refund.

---

### 5. No Warranty on Dosing Outcomes

**Where:** Agreement §11.6 (Disclaimer); Agreement §11.2 (Software Warranty).

**Issue.** Agreement §11.6 states: "Licensor does not warrant that the Software will be error-free or operate without interruption, or that dosing recommendations generated by the Software will achieve any particular treatment outcome, permit limit or chemical consumption level."

The only positive warranty is in §11.2: each Licensed Module will "perform materially in accordance with its Documentation." The Documentation (Agreement §1.1) consists of user guides, installation guides, technical specifications, and release notes — not performance guarantees.

**Why it matters.** Fodoux's stated business objectives (Kickoff Notes §3.1) are to "reduce over-dosing of coagulant and corrosion inhibitor and to improve the record of operator decisions." If the Dosing Optimizer's recommendations are suboptimal — leading to chemical waste, permit non-compliance, or product quality issues — Gekus has disclaimed all responsibility. The §11.2 warranty would only be triggered if the software doesn't do what the *Documentation* says it does, not if it fails to achieve the *business outcome* Fodoux expects.

**Recommended fix.** This is difficult to change post-signing, but Fodoux should:

1. Ensure the Solution Design (SOW §2.2(c)) and the approved operating limits and alarm thresholds (SOW §4.1(h)) are documented in detail, so that "material conformance with Documentation" has a meaningful benchmark.
2. Use the 10-day advisory-mode period (SOW §2.4(d)) and the 30-day stabilization period (SOW §3.4) to validate dosing performance against historical baselines before switching to closed-loop mode.
3. Consider negotiating a service-level commitment in a future Order Form or amendment: e.g., if chemical consumption exceeds a defined baseline by more than X% over a 90-day period, Gekus will provide additional tuning at no charge.

---

### 6. Subscription Fees Accrue Before Go-Live

**Where:** Order Form §3.2; SOW §3.1 (deliverable schedule).

**Issue.** Order Form §3.2: "The subscription to the Licensed Module begins on the first day of the Initial Term. It begins on that date whether or not Go-Live has occurred at any Licensed Site."

The first invoice for $412,000 was issued March 2, 2026 (Kickoff Notes §7.2). Go-Live at Site 1 (Cuyahoga Falls) is targeted for September 11, 2026 (SOW §3.1, D-5). Go-Live at the last site (Geismar) is targeted for January 29, 2027 (SOW §3.1, D-8).

**Why it matters.** Fodoux is paying the full annual subscription from day one, but the software will not be in production use at any site for approximately 6.5 months. At the last site, Fodoux will have paid for nearly 11 months of subscription before the software is live. If the implementation is delayed (and the Kickoff Notes identify several risks — server hardware lead times, Sarnia data gaps, Pasadena turnaround), Fodoux could be paying for 12+ months before full deployment.

**Recommended fix.** This is already signed and the first invoice is issued. For future Order Forms or renewals, negotiate a provision that the subscription fee for the first Subscription Year is prorated from the date of Go-Live at the first Licensed Site, or that a credit is issued if Go-Live at all sites does not occur within [X] months of the Effective Date. In the near term, track the implementation schedule closely and raise any delay under the SOW change control process (SOW §10) to preserve the record.

---

### 7. Liability Cap Is Low Relative to Operational Risk

**Where:** Agreement §10.1 (cap); Agreement §10.3 (exceptions).

**Issue.** The aggregate liability cap is "the fees paid or payable in the 12 months preceding the event giving rise to the claim" (Agreement §10.1). For the subscription, that is $412,000. Adding SOW fees in the same period, the cap is roughly $450,000–$500,000.

The exceptions in §10.3 (uncapped liability) cover: breach of confidentiality (§8), Fodoux's breach of use restrictions (§3.1) or payment obligations, and gross negligence, willful misconduct, or fraud. Ordinary negligence in the software's performance — e.g., a dosing model error that causes a permit violation — falls within the cap.

**Why it matters.** A single environmental incident at a water treatment plant can generate six- or seven-figure regulatory penalties, third-party claims, and remediation costs. Fodoux's recovery from Gekus for a software-caused incident is limited to approximately $450,000, and Gekus's Technology E&O insurance (COI §5.5) has a $50,000 retention per claim. The practical recovery for Fodoux could be as low as $400,000.

**Recommended fix.** The cap is difficult to reopen post-signing, but Fodoux should:

1. Ensure its own insurance program (CGL, pollution liability) adequately covers the gap.
2. Verify that Gekus's Technology E&O policy (COI §5.5) is maintained throughout the Term and that the $5M limit is sufficient. The claims-made nature of the policy (COI §24.2) means Gekus must maintain continuous coverage; a lapse would create a gap.
3. In any future amendment or renewal, seek to raise the cap to 2x or 3x annual fees, or to carve out software performance failures from the cap.

---

## MEDIUM PRIORITY

### 8. Weak Remedy for Roadmap Delays

**Where:** Side Letter §3.1 (Target Dates); Side Letter §3.5 (Delay Credits).

**Issue.** Gekus commits to five Roadmap Enhancements with Target Dates ranging from June 30, 2026 to March 31, 2027 (Side Letter §3.1). If Gekus misses a Target Date by more than 90 days, the sole remedy is "five (5) days of Professional Services" per enhancement (Side Letter §3.5). These credits have no cash value, are not refundable, and lapse at the end of the Term.

At the SOW rate card (SOW Attachment A), 5 days for a Lead Process Engineer is $2,050 and for a Project Manager is $1,860. Even at the highest rate (Engagement Director, $2,400/day), 5 days is $12,000. If Gekus misses all five Target Dates, Fodoux's total remedy is 25 days of credits — worth roughly $45,000–$60,000 — against a $2,060,000 subscription commitment.

**Why it matters.** Several of the Roadmap Enhancements are operationally significant: the OPC UA connector (due September 30, 2026) is needed for robust DCS integration; the multi-chemical optimization (due December 31, 2026) is core to Fodoux's objective of reducing over-dosing; the French-language interface (due December 31, 2026) is needed for the Sarnia site. Delays directly impact Fodoux's ability to achieve its business case.

**Recommended fix.** Negotiate an amendment to Side Letter §3.5 to:

1. Increase the credit to 15 days per enhancement (or a percentage of the annual subscription fee, e.g., 2%).
2. Add a termination right: if more than two Roadmap Enhancements are delayed by more than 180 days, Fodoux may terminate the affected Order Form with a pro-rata refund.
3. Make the credits assignable to any SOW or change order, not just those "executed during the Term" (the current language is ambiguous about whether a credit can be applied to a SOW executed after the credit is earned).

---

### 9. Assignment Restriction Creates M&A Risk

**Where:** Agreement §15.1.

**Issue.** "Licensee may not assign this Agreement, or any of its rights or obligations under this Agreement, whether voluntarily, by operation of law or otherwise, without Licensor's prior written consent, which shall not be unreasonably withheld."

The phrase "by operation of law" means that a merger, acquisition, or even a change of control that results in the agreement being transferred to a successor entity could constitute an assignment requiring Gekus's consent.

**Why it matters.** If Fodoux is acquired or merges with another entity, it needs Gekus's consent to continue the agreement. Gekus could use this as leverage to renegotiate pricing or terms. The "not unreasonably withheld" standard provides some protection but is fact-specific and potentially litigable.

**Recommended fix.** Negotiate an amendment to §15.1 to add: "Notwithstanding the foregoing, Licensee may assign this Agreement to a successor in interest in connection with a merger, acquisition, or sale of all or substantially all of Licensee's assets, provided that the successor assumes Licensee's obligations under this Agreement." This is a standard carve-out and Gekus should accept it.

---

### 10. Deemed Acceptance Risk in SOW

**Where:** SOW §6.3.

**Issue.** "A Deliverable is deemed accepted if Fodoux does not accept it or give notice of non-conformity within the applicable review period, or if Fodoux uses the Deliverable in production at a Site for more than fifteen (15) consecutive days other than for testing or stabilization."

The 15-day production use trigger is particularly risky. During the stabilization period (SOW §3.4, 30 days post-Go-Live), the software is in production use. If Fodoux does not formally accept the site acceptance test report (D-5 through D-8) within 5 Business Days of the test (SOW §6.2), and the software continues running in production for more than 15 days, the deliverable is deemed accepted — even if there are outstanding issues.

**Why it matters.** Deemed acceptance triggers milestone payment (SOW §5.2) and limits Fodoux's ability to claim non-conformity. If a site goes live with known issues and Fodoux continues operating for more than 15 days without formally objecting, it loses leverage.

**Recommended fix.** Operational mitigation: ensure Fodoux's project team (Rafael Castellanos and site coordinators) calendar the 5-Business-Day acceptance window for each test deliverable and either sign the test report or issue a written non-conformity notice before the deadline. Consider requesting an amendment to SOW §6.3 to exclude the stabilization period from the 15-day production use trigger, since SOW §2.6 expressly contemplates that the software will be in production during stabilization.

---

### 11. DCS Platform Support Tied to Software Version Lifecycle

**Where:** Order Form §8.5; Agreement §6.5.

**Issue.** Order Form §8.5 requires Gekus to "maintain support for the distributed control system platforms in use at the Licensed Sites, as identified in Statement of Work No. 1, for each version of the Licensed Module supported under Section 6.5 of the Agreement." Agreement §6.5 states Gekus supports "the current major version of each Licensed Module and the immediately preceding major version for at least eighteen (18) months after the release of the current major version."

**Why it matters.** The four sites use three different DCS platforms: Emerson DeltaV v14.3 (Sites 1 and 4), Honeywell Experion PKS R520 (Site 2), and Yokogawa CENTUM VP R6.09 (Site 3). If Gekus releases a new major version of the Dosing Optimizer that does not support one of these platforms (or a specific version), Fodoux would be forced to either (a) remain on the older software version (supported for only 18 months), (b) upgrade its DCS (a capital-intensive, disruptive project), or (c) lose support for that site.

The Kickoff Notes (§8.3) already flag that Sarnia's OPC UA server is "licensed but not yet enabled" — a sign that DCS compatibility is a live issue.

**Recommended fix.** Negotiate an amendment to Order Form §8.5 to extend the DCS platform support commitment: "Licensor shall maintain support for the DCS platforms identified in SOW §1.2 for the entire Initial Term, and for any renewal term, provided that Licensor gives at least twelve (12) months' prior written notice before discontinuing support for any platform." Alternatively, require Gekus to provide 24 months' notice before dropping support for any DCS platform version.

---

### 12. 30-Day Uninstallation Window on Termination

**Where:** Agreement §12.5(a).

**Issue.** Upon termination, "Licensee shall cease all use of the Software and, within thirty (30) days, uninstall and destroy all copies of the Software in its possession or control and certify such destruction to Licensor in writing."

**Why it matters.** The Dosing Optimizer is integrated with Fodoux's DCS at each site. Uninstalling it means reverting chemical feed control to manual operation or a legacy system. A 30-day window is tight for a safe, orderly transition across four sites, particularly if the termination is for cause and the relationship is adversarial. The transition assistance in Agreement §12.6 (up to 90 days) is available only "upon Licensee's written request made *before* expiration or termination" and is charged at Gekus's "then-current professional services rates" — which could be high if the relationship has broken down.

**Recommended fix.** Negotiate an amendment to §12.5(a) to extend the uninstallation period to 90 days where the Software is integrated with Licensee's control systems, and to clarify that the transition assistance in §12.6 is available regardless of whether the request was made before or after termination. Alternatively, add a provision that in the event of termination for Gekus's material breach, Fodoux may continue to use the Software for up to 180 days at no charge while transitioning to an alternative solution.

---

### 13. Technology E&O Policy Is Claims-Made

**Where:** COI §5.5 (coverage form); COI §24.2 (claims-made basis); COI §24.3 (extended reporting period).

**Issue.** The Technology E&O policy is "claims-made and reported" with a policy period of February 1, 2026 – February 1, 2027. Coverage applies only to claims "first made against the named insured during the policy period and reported to the insurer in accordance with the policy."

While the policy has "full prior acts coverage" (no retroactive date), meaning acts performed before February 1, 2026 are covered if the claim is made during the policy period, a claim first made after February 1, 2027 would not be covered by this policy — even if the underlying software defect existed during the policy period.

**Why it matters.** Software defects can manifest slowly. A dosing model error introduced during implementation (2026) might not cause a detectable permit exceedance until 2028 or later. If the claim is first made after the policy period (and after any renewal), there may be no insurance coverage. The optional extended reporting period (up to 36 months, COI §24.3) requires payment of additional premium and must be purchased at cancellation or non-renewal.

**Recommended fix.** Require Gekus to:

1. Maintain the Technology E&O policy (or equivalent) for the entire Term, with continuous coverage (no gaps between policy periods).
2. Provide Fodoux with 30 days' prior notice of any cancellation or non-renewal (this is already required by Agreement §13.3, but Fodoux should monitor compliance).
3. If Gekus cancels or non-renews, require Gekus to purchase the extended reporting period at its own expense for the remainder of the Term.

Add a condition precedent in a side letter or amendment: Gekus's obligation to maintain insurance is a material obligation, and a failure to maintain coverage is a material breach entitling Fodoux to terminate under Agreement §12.3.

---

### 14. New York Jurisdiction and Jury Waiver

**Where:** Agreement §16.1 (governing law); Agreement §16.2 (jurisdiction and jury waiver).

**Issue.** The Agreement is governed by New York law and requires exclusive jurisdiction in "the state and federal courts located in New York County, New York." Both parties waive jury trial.

**Why it matters.** Fodoux is headquartered in Akron, Ohio. Litigating in New York County is expensive and inconvenient. The jury waiver means any dispute will be decided by a judge, which can be advantageous for complex technical disputes but eliminates the possibility of a sympathetic jury.

**Recommended fix.** This is unlikely to be reopened post-signing. For future agreements or amendments, negotiate for jurisdiction in the state or federal courts of Ohio (Fodoux's home state) or Delaware (both parties' state of incorporation), or for arbitration under AAA or JAMS rules in a mutually convenient city.

---

## LOWER PRIORITY / OPERATIONAL

### 15. Training Hours Lapse After 24 Months

**Where:** Side Letter §5.1 (120 hours); Side Letter §5.5 (lapse).

**Issue.** Fodoux has 120 hours of free training and enablement, but they "lapse" 24 months after the Effective Date (i.e., March 2, 2028). The last site (Geismar) is not expected to go live until January 29, 2027. That leaves less than 13 months after the final go-live to use all 120 hours, which must cover refresher training, new-user training, update training, and workshops.

**Recommended fix.** Operational: build a training plan now that front-loads Enablement Hours during the implementation period (2026–early 2027) to ensure they are used before the lapse date. Track hours used in the quarterly business reviews (Side Letter §6.3). If the implementation is delayed, consider requesting an extension of the lapse date in writing.

---

### 16. Expansion Pricing Window Closes Before Term Ends

**Where:** Side Letter §4.1–4.2 (36-month window); Order Form §3.1 (60-month Initial Term).

**Issue.** The preferred expansion pricing (15% discount for additional sites, 10% for additional modules) applies only to Order Forms "executed within thirty-six (36) months after the Effective Date" — i.e., by March 2, 2029. The Initial Term runs to March 1, 2031. For the final 24 months of the Initial Term, Fodoux pays list price for any expansion.

**Why it matters.** If Fodoux plans to add sites or modules in years 4 or 5 of the Initial Term, it loses the negotiated discount. This could affect the business case for expansion.

**Recommended fix.** If Fodoux anticipates adding sites or modules, do so before March 2, 2029. If expansion is likely after that date, negotiate an extension of the pricing window in connection with any amendment or at the time of renewal.

---

### 17. Deliverables Owned by Gekus; Limited Post-Term Use

**Where:** Agreement §7.5; SOW §12.1.

**Issue.** All SOW deliverables (Solution Design, test reports, close-out report) are owned by Gekus (Agreement §7.5). Fodoux may "reproduce the Solution Design, test reports and close-out report for its internal purposes, including regulatory recordkeeping, during and after the Term" (SOW §12.1).

**Why it matters.** The Solution Design documents Fodoux's system architecture, DCS integration design, network segmentation, and dosing model configuration. If the agreement ends and Fodoux needs to transition to a replacement vendor, it cannot share the Solution Design with that vendor without potentially breaching the confidentiality provisions (Agreement §8). The "internal purposes" limitation is narrow.

**Recommended fix.** Negotiate an amendment to SOW §12.1 to add: "Fodoux may disclose the Solution Design and test reports to a successor vendor or service provider engaged to replace or maintain the Licensed Module, provided that such recipient is bound by confidentiality obligations no less protective than Section 8 of the Agreement." This is critical for exit planning.

---

### 18. Sarnia Historian Data Gap

**Where:** Kickoff Notes §6.5; SOW §9.1(c) (assumption of 5-minute interval data).

**Issue.** Sarnia's historian was migrated in mid-2024. Pre-migration data may be at 10-minute intervals for some tags, which does not meet the SOW assumption of "time-stamped readings at intervals of no more than five (5) minutes" (SOW §9.1(c)). Gekus's data scientist (Oliver Sandoval) will review a sample extract before the Sarnia discovery visit (Kickoff Notes, Action Item 8, due April 10, 2026).

**Why it matters.** If the data is insufficient, the dosing model calibration for Sarnia (Site 3, target go-live December 4, 2026) could be compromised, potentially requiring a change order (SOW §10) that adds cost and delay. Sarnia is also the site that needs the French-language interface (Side Letter §3.1, Enhancement #3), compounding the risk.

**Recommended fix.** Track Action Item 8 closely. If the data is insufficient, decide early whether to (a) accept a reduced-quality calibration and document the limitation, (b) request a change order with a fixed-fee cap, or (c) adjust the deployment sequence (SOW §3.2) to give more time for data remediation. Ensure any decision is documented in writing to preserve the record under the change control process.

---

### 19. Executive Sponsor Designation Deadline

**Where:** Side Letter §6.1.

**Issue.** Each party was required to designate an Executive Sponsor "within fifteen (15) Business Days after the date of this Side Letter." The Side Letter is dated March 2, 2026, making the deadline approximately March 23, 2026. The Kickoff Notes (March 12, 2026) do not record any Executive Sponsor designations.

**Why it matters.** If Fodoux has not yet designated its Executive Sponsor in writing, it is in technical breach of the Side Letter. While the practical impact is minimal, it undermines Fodoux's position if it ever needs to assert that Gekus is in breach of its own obligations.

**Recommended fix.** Confirm immediately whether Fodoux has designated its Executive Sponsor in writing. If not, do so now and note the late designation. The Side Letter requires the sponsor to be "a senior operations or technology executive" — Margaret Ventris (SVP Operations) or a CTO-level individual would be appropriate.

---

### 20. Gekus May List Fodoux as a Customer Without Affirmative Consent

**Where:** Agreement §16.11; Side Letter §8.4.

**Issue.** Agreement §16.11 permits Gekus to "identify Licensee by name in a list of customers if Licensee has not objected in writing." Side Letter §8.4 expressly preserves this right: "This Section 8 does not affect Licensor's right under Section 16.11 of the License Agreement to identify Licensee by name in a list of customers."

**Why it matters.** Fodoux may not want to be publicly associated with Gekus, particularly if the relationship becomes contentious. The default is that Gekus *can* list Fodoux unless Fodoux objects.

**Recommended fix.** If Fodoux does not wish to be listed, send a written objection to Gekus under Agreement §16.5 (notices) promptly. The objection should be unambiguous: "Fodoux Water Chemistry, Inc. objects to its identification by name in any customer list under Section 16.11 of the Agreement." If Fodoux is comfortable being listed, no action is needed, but the commercial team should be aware.

---

## ADDITIONAL OBSERVATIONS

### 21. Order of Precedence Favors the Side Letter

**Where:** Agreement §16.4.

The order of precedence is: Side Letter → License Agreement → Order Form → Statement of Work. This means the Side Letter overrides the Agreement in case of conflict. In practice, this is favorable to Fodoux because the Side Letter contains the expansion pricing, training hours, and governance commitments that are more specific to Fodoux's deal. However, it also means that if the Side Letter and Agreement conflict on a restrictive term (e.g., the exclusivity covenant), the Side Letter controls. Fodoux should be aware that the Side Letter's broad exclusivity (§2.1) cannot be read down by reference to the Agreement's narrower license grant (§2.1).

### 22. COI Delivered Late (Minor)

**Where:** SOW §8.4 (COI due "before the first discovery visit"); Kickoff Notes §9.6 (Action Item 1, due March 24, 2026); COI dated March 20, 2026.

The first discovery visit is scheduled for March 31, 2026 (Kickoff Notes §6.1). The COI was issued March 20, 2026, which is before the discovery visit. However, the Action Item deadline was March 24, 2026, and the COI was delivered by electronic transmission on March 20 — so it appears compliant. No action needed, but file the COI in the project record.

### 23. No Availability SLA for Licensee-Controlled Deployment

**Where:** Order Form §6.1 (Licensee-controlled deployment); Agreement §6.3 (hosted availability SLA).

Because the deployment is Licensee-controlled (Order Form §6.1), the 99.5% monthly availability SLA in Agreement §6.3 does not apply. Fodoux is responsible for its own server uptime. There is no contractual availability commitment from Gekus for the software itself in this deployment model.

**Recommended fix.** Accept as a business decision, but ensure Fodoux's IT/OT team (Karen Holtz) has adequate redundancy and failover procedures for the Dosing Optimizer servers. Document the operational risk in the project risk register.

---

## RECOMMENDED NEXT STEPS (IN ORDER)

| # | Action | Owner | Timing |
|---|---|---|---|
| 1 | Calendar the auto-renewal non-renewal notice deadline (January 1, 2031) and set internal reminder for November 2030 | Fodoux Legal | Immediate |
| 2 | Confirm Executive Sponsor designation in writing (Side Letter §6.1) | Fodoux Legal / Ops | Immediate |
| 3 | Send written objection to customer listing under Agreement §16.11 (if desired) | Fodoux Legal / Commercial | Within 30 days |
| 4 | Track Sarnia data review (Action Item 8) and prepare contingency for change order | Fodoux Project Team | April 10, 2026 |
| 5 | Build Enablement Hours usage plan to consume 120 hours before March 2, 2028 | Fodoux Project Team | Q2 2026 |
| 6 | Prepare negotiation positions for Issues 1–7 for discussion at first quarterly business review (Side Letter §6.3) | Fodoux Legal + Commercial | Before QBR |
| 7 | Verify Gekus's Technology E&O policy renewal in January 2027; request confirmation of continuous coverage | Fodoux Legal / Risk | January 2027 |
| 8 | Assess whether Fodoux's own insurance program adequately covers the gap created by the $450K liability cap | Fodoux Risk / Insurance Broker | Q2 2026 |

---

*This memorandum is based solely on the six documents in the matter folder. It does not address tax, regulatory, or operational matters outside the scope of those documents.*