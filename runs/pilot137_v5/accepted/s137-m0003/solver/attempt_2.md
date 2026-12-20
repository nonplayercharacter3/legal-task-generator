# MEMORANDUM

**To:** [Partner]
**From:** Associate
**Date:** [Current Date]
**Re:** Peisain Flight Kitchens, Inc. / Daidoux Systems, LLC – GalleyPlan® Software License Agreement: Issue Identification and Recommendations

---

## ISSUE 1: Quality Agreement Redefines "Critical Defect" to Exclude Allergen Labeling Errors

**Where:** Quality Agreement § 3.1; SLA § 1.8; SLA § 16.3(c)

**The problem.** The SLA defines "Critical Defect" to include any defect that "causes the Software to output an incorrect allergen, dietary or special-meal designation on a label, manifest or galley loading instruction" (SLA § 1.8(b)). The Quality Agreement, effective February 16, 2026, replaces that definition with: a defect "that renders the Software unavailable at all Facilities for more than four (4) consecutive hours" (Quality Agmt. § 3.1). It then expressly provides that "Defects affecting data, calculations, Label Outputs, manifests or galley loading instructions, such as an incorrect allergen, dietary or special-meal designation" are merely "Standard Defects" (Quality Agmt. § 3.1). The section further states: "The definitions in this Section 3.1 apply for all purposes of the Agreement."

The SLA's order-of-precedence clause confirms this override: the Quality Agreement controls "with respect to Defect classification" (SLA § 16.3(c)).

**Why it matters for Peisain.** An incorrect allergen label on a meal served to a passenger with a life-threatening allergy is the single most dangerous failure mode in airline catering. Under the SLA's original definition, this would trigger:

| Metric | SLA Definition (Critical) | Quality Agreement Definition (Priority 2 Standard) |
|---|---|---|
| Response | 1 hour, any time | 4 hours |
| Workaround | 4 hours | 2 Business Days |
| Permanent fix | 5 Business Days | 30 days or next scheduled Update |
| Service credits (SLA § 6.6) | Yes (2%/hour, max 50%/month) | No (credits apply only to Critical Defects) |
| Termination trigger (SLA § 6.5) | Counts toward 3-in-90-days right | Does not count |

The practical effect is that the most safety-critical defect class is downgraded to a slower-response, no-service-credit, non-termination-triggering category. Peisain's airline customers and regulators will not view the contractual classification as relevant to their liability if a passenger is harmed by a mislabeled meal.

**Recommended fix.** Negotiate an amendment to Quality Agreement § 3.1 to carve out allergen and special-meal labeling errors from the "Standard Defect" category and restore them to "Critical Defect" status (or create a new "Safety-Critical Defect" tier with service levels at least as aggressive as the original SLA definition). Alternatively, add a provision that any Defect resulting in an incorrect allergen designation on a Label Output that reaches a passenger is deemed a Critical Defect regardless of the Software's availability status.

---

## ISSUE 2: Allergen Labeling Module Likely Deemed Accepted Due to Late Rejection Notice

**Where:** SLA § 4.3; Amendment No. 1, Recital C; Kickoff Minutes § 9.6

**The problem.** Daidoux issued its Delivery Notice for the Allergen Labeling Module on **April 6, 2026** (Amendment No. 1, Recital C). SLA § 4.3 gives Peisain **thirty (30) days** after the Delivery Notice to deliver a written notice of rejection; otherwise, "the Module shall be deemed accepted as of the last day of such period." Thirty days from April 6 is **May 6, 2026**. Peisain's notice of rejection is dated **May 19, 2026**—thirteen days late (Amendment No. 1, Recital C).

The consequence under SLA § 4.3 is that the Allergen Labeling Module was deemed accepted on May 6, 2026. Upon deemed acceptance, the $54,000 milestone payment became due (SLA § 4.3, second sentence), and the rejection/re-test remedies in SLA § 4.4 "shall no longer be available with respect to that Module" (SLA § 4.3, third sentence).

Amendment No. 1, Recital C states that "Licensee maintains that the Allergen Labeling Module has not been accepted" and that "[e]ach Party reserves all of its rights." A mutual reservation of rights is not a waiver by Daidoux of the deemed acceptance. It preserves the dispute but does not resolve it in Peisain's favor.

**Why it matters for Peisain.** If the module is deemed accepted:

- The $54,000 milestone is payable (SLA § 4.3).
- Peisain loses the right to reject, re-test, or terminate under SLA § 4.4—including the right to terminate the entire Agreement if the Allergen Labeling Module fails a second time (SLA § 4.4(c)).
- The Performance Warranty (SLA § 9.2) remains, but the remedy is limited to SLA § 6 support obligations and SLA §§ 4.4, 6.5, 12.3. With § 4.4 no longer available, the practical remedy is the (weakened, per Issue 1) defect-resolution process.
- Peisain is contractually in the position of having "accepted" a module it knows produces incorrect gluten-intolerant and nut-free designations (Amendment No. 1, Recital C), which undermines its position if an airline customer or regulator later asks why Peisain was using a module with known labeling errors.

The Kickoff Minutes (§ 9.6) confirm that Peisain "does not intend to rely on Allergen Labeling Module outputs in live production at any Facility until acceptance of that Module" and would continue its existing labeling process in parallel. This operational caution is wise but does not cure the contractual problem.

**Recommended fix.**

1. **Immediately:** Confirm whether the $54,000 milestone has been invoiced or paid. If not yet paid, invoke SLA § 5.5 (Disputed Amounts) to withhold payment pending resolution, with written notice of the dispute and its basis (the late-rejection issue and the underlying defects).
2. **Negotiate:** Seek a bilateral amendment or side letter in which Daidoux confirms that the Allergen Labeling Module has not been accepted and that the rejection/re-test process under SLA § 4.4 remains available. Leverage: Daidoux has a commercial interest in not having a known-defective module formally "accepted" (it would weaken Daidoux's own quality position with other customers and in any regulatory inquiry). The Amendment No. 1 Recital C reservation of rights provides a basis for this discussion.
3. **Process:** Implement an internal tracking protocol so that all Delivery Notices are logged on receipt and a hard deadline (e.g., day 25) triggers an internal review to ensure any rejection notice is sent well within the 30-day window.

---

## ISSUE 3: Exclusivity Clause Is Overly Broad and Captures Affiliate Operations Outside Flight Kitchens

**Where:** SLA § 3.5; SLA § 1.7; SLA Recital C

**The problem.** SLA § 3.5 prohibits Licensee and its Affiliates from licensing, using, developing or procuring any "Competing Solution" during the Term and for 24 months thereafter. "Competing Solution" is defined (SLA § 1.7) as "any software, platform, application or service, whether provided on premises, hosted or as a service, that performs food production planning, inventory, procurement, menu costing, labeling or logistics functions **for any food service operation**."

Recital C identifies that Peisain is under common control with "Peisain Lounge & Rail Provisions, LLC, which provides catering to airport lounges and intercity passenger rail services, and with other entities engaged in food service operations." These entities are Affiliates under SLA § 1.1 (common control = ownership of >50% or power to direct management).

The phrase "for any food service operation" means the restriction is not limited to flight catering. If Peisain Lounge & Rail Provisions uses a spreadsheet-based production planner, a simple inventory app, or a menu-costing tool, it could be a "Competing Solution" within the definition. The 24-month post-term tail extends the restriction well beyond the relationship.

**Why it matters for Peisain.** Peisain's group includes operations (lounge and rail catering) that are not served by the GalleyPlan license (which is limited to "the Facilities located in the northeastern United States" and "Licensee's internal flight catering production operations" under SLA § 2.1). Yet the exclusivity clause captures those operations. A breach of § 3.5 is listed in SLA § 10.4(e) as an exception to the liability cap—meaning uncapped liability for an overbroad restriction.

**Recommended fix.** Amend SLA § 3.5 to limit the exclusivity obligation to (a) Licensee's flight catering operations at the Facilities, and (b) only with respect to software that performs the same integrated functions as GalleyPlan (i.e., meal-count forecasting, production planning, allergen labeling, and galley cart loading as a combined platform for airline catering). Carve out Affiliates whose operations do not involve airline flight catering. Alternatively, if Daidoux resists narrowing, at minimum add a carve-out for "off-the-shelf software used for a single function (e.g., inventory or procurement) that does not perform the integrated production-planning-and-labeling functions of the Software."

---

## ISSUE 4: Liability Cap and Consequential Damages Waiver Are Inadequate for Allergen-Labeling Risk

**Where:** SLA § 10.2, § 10.3, § 10.4

**The problem.** Peisain's aggregate recovery from Daidoux is capped at "the fees paid or payable by Licensee under this Agreement in the twelve (12) months preceding the event giving rise to the claim" (SLA § 10.3). With an Annual License Fee of $486,000 plus the Albany Facility Fee of $58,000, the cap is approximately $544,000 (plus any Implementation Fees still in the 12-month lookback). All consequential damages—lost profits, lost revenue, loss of business or goodwill—are excluded (SLA § 10.2).

The exceptions in SLA § 10.4 do not include a failure of the Software to produce correct allergen labels. The exceptions cover: confidentiality breach, indemnification obligations, gross negligence/fraud/willful misconduct, Licensee's payment obligations, and Licensee's IP infringement. A software bug that causes an incorrect allergen designation is none of these (absent gross negligence or willful misconduct, which would be difficult to prove).

**Why it matters for Peisain.** If the Allergen Labeling Module outputs a "nut-free" designation on a meal containing tree nuts, and a passenger with anaphylaxis is hospitalized or dies, Peisain faces:

- Direct liability to the passenger (medical costs, pain and suffering, potentially wrongful death).
- Liability to the airline customer under the catering agreement (indemnification, contract termination, lost future revenue).
- Regulatory exposure (FDA, state AG).
- Reputational damage affecting all airline relationships.

Peisain's recovery from Daidoux for the underlying software failure is capped at roughly $544,000, and it cannot recover the lost airline contract revenue (consequential). The insurance Daidoux must carry (SLA § 14.1) includes $5M technology E&O, which may respond, but the contractual cap still limits Peisain's direct claim against Daidoux.

**Recommended fix.**

1. Negotiate a "super-cap" or uncapped liability for defects in the Allergen Labeling Module that result in an incorrect allergen or special-meal designation reaching a passenger. At minimum, raise the cap for this category to the technology E&O insurance limit ($5M under SLA § 14.1(b)).
2. Add to SLA § 10.4 an exception for "Licensor's breach of Section 9.5 (Compliance Warranty)" so that the FALCPA/FASTER Act warranty is not subject to the general cap.
3. Confirm that Daidoux's technology E&O policy (SLA § 14.1(b)) explicitly covers claims arising from incorrect allergen output, and request a certificate confirming this.

---

## ISSUE 5: Automatic Renewal With a Narrow and Distant Notice Window

**Where:** SLA § 12.2

**The problem.** The Agreement auto-renews for successive three-year terms unless either party gives written notice of non-renewal "not more than two hundred ten (210) days and not less than one hundred eighty (180) days before the expiration of the then-current term" (SLA § 12.2). The Initial Term expires January 11, 2029. The non-renewal notice window is therefore approximately **June 24, 2028 through July 24, 2028** (180–210 days before January 11, 2029).

If Peisain misses this 30-day window, it is locked in for another three years at the same fee (SLA § 12.2: "The terms and conditions of this Agreement, including the Annual License Fee set out in Section 5.1, shall apply during each Renewal Term"). There is no price-adjustment mechanism, so the fee is flat—but there is also no right to exit if the software underperforms over the Initial Term.

**Why it matters for Peisain.** Given the current state of the Allergen Labeling Module (Issue 2) and the weakened defect-classification regime (Issue 1), Peisain may want the option to exit at the end of the Initial Term if the relationship has not improved. The narrow window creates a trap: if the business team is focused on operations in mid-2028 and misses the deadline, Peisain is committed through 2032.

**Recommended fix.**

1. Calendar the non-renewal notice window immediately (June 24 – July 24, 2028) with multiple reminders starting Q1 2028.
2. Negotiate an amendment to extend the window (e.g., 270 days to 120 days before expiration) or to add a right of non-renewal for convenience on 12 months' notice at the end of any term.
3. Add a provision that material uncured breaches by Daidoux during the final 12 months of a term give Peisain the right to non-renew regardless of the notice window.

---

## ISSUE 6: Source Code Escrow Deposit Not Confirmed

**Where:** SLA § 13.4; Kickoff Minutes § 13.1

**The problem.** SLA § 13.4 requires Daidoux to deposit the source code with a recognized independent escrow agent "within sixty (60) days after the Effective Date"—i.e., by **March 13, 2026**. The Kickoff Minutes (§ 13.1) record that Daidoux "has engaged an escrow agent" and would circulate a draft three-party escrow agreement by February 6, 2026. However, no document in the folder confirms that (a) the escrow agreement was executed, (b) the source code was actually deposited, or (c) the deposit was updated after any major release.

**Why it matters for Peisain.** The escrow is Peisain's primary protection against Daidoux's insolvency, cessation of business, or discontinuance of support (SLA § 13.4 release triggers). Without a confirmed deposit, Peisain has no source code fallback if Daidoux becomes unable or unwilling to support the Software. Given that the Software is embedded in Peisain's production operations at six facilities, loss of access would be operationally catastrophic.

**Recommended fix.**

1. Request written confirmation from Daidoux that the escrow deposit was made by March 13, 2026, including the name of the escrow agent and the date of deposit.
2. Request confirmation that the deposit was updated within 30 days after each major release (SLA § 13.4), with the release version identified.
3. If the deposit was not made, issue a notice of breach under SLA § 12.3(a) (material breach, 30-day cure) and make completion of the escrow a condition of any further milestone payments.

---

## ISSUE 7: Personal Data Excluded from Confidential Information Regime

**Where:** DPA § 9.2; SLA § 8.1

**The problem.** DPA § 9.2 provides: "Personal Data processed under this Addendum shall be governed solely by this Addendum and shall not constitute Confidential Information for any purpose of the Agreement." This means passenger and crew personal data—including food allergies, medical dietary conditions, and religious meal requests (DPA Annex 1, § 6)—is not protected by the SLA's confidentiality provisions (Section 8), including the equitable relief provision (SLA § 8.6) and the longer survival for trade secrets (SLA § 8.7).

**Why it matters for Peisain.** The DPA provides its own protections (restricted use, security measures, breach notification, audit rights), but it does not include an equitable relief/injunctive remedy provision comparable to SLA § 8.6. If Daidoux were to improperly disclose passenger allergy data to a third party (e.g., in a support ticket visible to another customer's personnel), Peisain's contractual remedy is limited to the DPA's provisions. The DPA's liability is subject to the SLA's cap (SLA § 10.3), and the DPA does not expressly carve out data breaches from the cap.

Additionally, SLA § 10.4(a) excludes "breach of Section 8 (Confidentiality)" from the cap—but since Personal Data is not Confidential Information, a breach involving Personal Data may not qualify for this uncapped exception.

**Recommended fix.**

1. Amend DPA § 9.2 to provide that Personal Data is also Confidential Information under SLA § 8, with the DPA providing supplementary (not exclusive) protection. Alternatively, add to DPA a provision that unauthorized disclosure of Personal Data is subject to uncapped liability (mirroring SLA § 10.4(a)).
2. Add an equitable relief provision to the DPA (injunctive relief without bond for unauthorized disclosure of Personal Data).
3. Confirm with Daidoux that its cyber liability insurance (SLA § 14.1(c), $5M) covers third-party claims arising from unauthorized disclosure of Personal Data.

---

## ISSUE 8: Gap Between SLA Effective Date and DPA Effective Date

**Where:** SLA § 7.3; DPA preamble; Kickoff Minutes § 12.1

**The problem.** The SLA became effective January 12, 2026, and § 7.3 requires Daidoux to process Personal Data "in accordance with the Data Processing Addendum." The DPA was not signed until March 2, 2026—a 7-week gap. During this period, the SLA was in force and implementation had begun (Kickoff Minutes dated January 20, 2026).

The Kickoff Minutes (§ 12.1) mitigate this: the parties agreed that "production airline booking feeds containing passenger-level personal data will not be connected until that addendum has been signed" and that "interface configuration and testing will use synthetic or de-identified data" in the interim.

**Why it matters for Peisain.** If any personal data was processed during the gap (e.g., if a booking feed was connected early, or if test data was not fully de-identified), Daidoux's processing would have been without the contractual protections of the DPA. Peisain could face exposure to its airline customers, who may contractually require their caterers to have a compliant DPA in place before any passenger data is shared.

**Recommended fix.**

1. Obtain written confirmation from Daidoux that no production personal data was processed between January 12 and March 2, 2026, and that all test data used during that period was synthetic or fully de-identified.
2. If any personal data was processed during the gap, assess whether any airline customer notification is required and document the remediation.

---

## ISSUE 9: Press Release Forward-Looking Statements May Create Expectations Inconsistent with Contractual Position

**Where:** Press Release §§ 1, 4, 12, 14.4; Amendment No. 1, Recital C

**The problem.** The press release (dated January 27, 2026) states that "the two companies expect to bring the first GalleyPlan modules into live production at Peisain's kitchens over the course of 2026" (§ 1) and that "Each module will go live at each kitchen after testing and acceptance by Peisain" (§ 14.4). Peisain approved this release (Press Release § 8).

However, as of the Amendment No. 1 date (June 18, 2026), the Allergen Labeling Module has been rejected (or deemed accepted, per Issue 2) and is not in live production. If the module is not accepted and corrected by year-end, the public statement that modules would enter "live production... over the course of 2026" will have proven inaccurate.

**Why it matters for Peisain.** Peisain's airline customers read these releases. If the Allergen Labeling Module is not live by the end of 2026, Peisain's airline customers may question whether the platform is fit for purpose, potentially affecting contract renewals. The forward-looking statement disclaimer (Press Release § 12) provides some protection but does not eliminate commercial reputational risk.

**Recommended fix.**

1. If the Allergen Labeling Module is not expected to be accepted and in production by year-end 2026, consider issuing a brief update to key airline customers explaining the timeline without disclosing contractual details.
2. Ensure that any future public statements about implementation progress are reviewed against the actual contractual status (accepted vs. rejected vs. deemed accepted) to avoid creating inconsistent public and private positions.

---

## ISSUE 10: Service Credit Calculation for Albany Facility Excludes Albany Fee

**Where:** Amendment No. 1, § 3.5; SLA § 6.6

**The problem.** SLA § 6.6 provides service credits of "two percent (2%) of the monthly equivalent of the Annual License Fee" for each hour a Critical Defect workaround is late. Amendment No. 1, § 3.5 specifies that for the Albany Facility, "the monthly equivalent of the Annual License Fee shall be calculated on the basis of the Annual License Fee as set out in Section 5.1 of the Agreement"—i.e., $486,000/12 = $40,500/month, not including the $58,000 Albany Facility Fee ($4,833/month).

**Why it matters for Peisain.** This is a minor financial point: the service credit base for Albany-related Critical Defects is $40,500/month rather than $45,333/month (a difference of ~$4,833 × 2% = ~$97 per hour of delay). However, given Issue 1 (allergen errors are no longer "Critical"), service credits for the most likely defect type at Albany (labeling errors) will not apply at all.

**Recommended fix.** Low priority. If negotiating the Issue 1 fix (restoring allergen errors to Critical status), also amend Amendment No. 1 § 3.5 to include the Albany Facility Fee in the service credit calculation base.

---

## ISSUE 11: No Escrow Release Trigger for Chronic Service Level Failures

**Where:** SLA § 13.4; SLA § 6.5

**The problem.** The source code escrow releases only upon: (a) Daidoux's insolvency/bankruptcy; (b) Daidoux's cessation of business in the ordinary course; or (c) Daidoux's "discontinuance of support for the Software in breach of this Agreement" (SLA § 13.4). There is no trigger for a pattern of chronic service level failures short of outright discontinuance.

SLA § 6.5 gives Peisain a termination right if 3+ Critical Defects occur in 90 days—but as noted in Issue 1, the Quality Agreement redefinition makes it far harder to accumulate 3 "Critical" Defects. Even if Peisain terminates under § 6.5, the escrow does not release (termination for cause by Licensee is not a listed trigger).

**Why it matters for Peisain.** If Daidoux remains solvent and technically "supporting" the Software but consistently fails to meet service levels for allergen labeling, Peisain is trapped: it cannot terminate (the § 6.5 trigger is hard to meet under the Quality Agreement definitions), and even if it could terminate, it would not get the source code.

**Recommended fix.** Add to SLA § 13.4 a release trigger for: (a) termination by Licensee under SLA § 6.5 or § 4.4(c); or (b) Daidoux's failure to meet the service levels in SLA § 6.3 for three consecutive months (as measured by the account manager's service reviews under SLA § 6.8).

---

## ISSUE 12: DPA Does Not Address Airline Customer Contractual Flow-Down Requirements

**Where:** DPA § 7.4; Kickoff Minutes § 12.1; SLA § 3.3

**The problem.** DPA § 7.4 requires Daidoux to provide "reasonable cooperation... in responding to written security and privacy questionnaires issued by Licensee's airline customers concerning the Software, not more than twice in any twelve (12) month period per airline customer." This is a cooperation obligation, not a compliance obligation. It does not require Daidoux to *meet* the airline customers' data protection requirements, only to help Peisain answer questionnaires.

SLA § 3.3 places compliance with "airline customer requirements" on Peisain: "Licensee shall remain responsible for compliance with food safety, labeling and airline customer requirements applicable to its operations."

**Why it matters for Peisain.** Peisain's airline customers likely have their own data protection and security requirements for catering vendors (e.g., specific breach notification timelines, data residency requirements, audit rights, or contractual flow-downs). The DPA's 48-hour breach notification (DPA § 8.1) may be longer than what an airline customer requires of Peisain. If Peisain's airline contract requires notification within 24 hours of a breach, Peisain is contractually obligated to its airline customer but can only get 48 hours from Daidoux. Peisain bears the gap.

**Recommended fix.**

1. Review Peisain's airline customer contracts to identify any data protection or security requirements that are stricter than the DPA (shorter breach notification, specific audit rights, data residency, etc.).
2. If any airline customer requires breach notification shorter than 48 hours, negotiate DPA § 8.1 to provide for notification within the shorter period (or at minimum, "without undue delay and in any event within 24 hours where Licensee's airline customer contract requires shorter notification").
3. Add a DPA provision requiring Daidoux to comply with reasonable data protection requirements imposed by Peisain's airline customers, to the extent those requirements are communicated to Daidoux in writing.

---

## SUMMARY OF PRIORITY ACTIONS

| Priority | Issue | Action | Timeline |
|---|---|---|---|
| **1** | Issue 2 (Deemed acceptance) | Withhold $54K milestone under § 5.5; open negotiation with Daidoux on module status | Immediate |
| **2** | Issue 1 (Critical Defect redefinition) | Propose amendment to Quality Agmt. § 3.1 | Next amendment cycle |
| **3** | Issue 4 (Liability cap) | Negotiate super-cap for allergen labeling failures | Next amendment cycle |
| **4** | Issue 6 (Escrow) | Request written confirmation of deposit | Immediate |
| **5** | Issue 3 (Exclusivity) | Negotiate narrowing of § 3.5 / § 1.7 | Next amendment cycle |
| **6** | Issue 5 (Auto-renewal) | Calendar the 2028 notice window; negotiate extended window | Q1 2028 (calendar now) |
| **7** | Issue 7 (Personal Data / Confidentiality) | Amend DPA § 9.2 | Next DPA amendment |
| **8** | Issue 12 (Airline flow-downs) | Review airline contracts; negotiate DPA adjustments | 30 days |