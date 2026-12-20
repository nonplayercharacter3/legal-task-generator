# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Peisain Flight Kitchens, Inc. / Daidoux Systems, LLC – Review of Software License Agreement and Related Documents: Identified Issues

---

## Summary

I have reviewed all six documents in the matter folder: the Software License Agreement (SLA) with Schedules A–C (effective January 12, 2026), the Data Processing Addendum (DPA, effective March 2, 2026), Amendment No. 1 (effective June 18, 2026), the Quality Agreement (effective February 16, 2026), the press release (January 27, 2026), and the kickoff meeting minutes (January 20, 2026). I identify ten issues below, ordered roughly by significance to the client.

---

## Issue 1 – Quality Agreement Redefines "Critical Defect" to Exclude Incorrect Allergen Labels

**Where:** Quality Agreement §3.1; SLA §1.8; SLA §16.3(c)

**What it says:**

The SLA defines "Critical Defect" at §1.8 to include any Defect that "(b) causes the Software to output an incorrect allergen, dietary or special-meal designation on a label, manifest or galley loading instruction." A Critical Defect triggers a 1-hour response, 4-hour workaround, and 5-Business-Day permanent fix (SLA §6.3(a)), service credits for late workarounds (SLA §6.6), and counts toward the termination right for three Critical Defects in 90 days (SLA §6.5).

The Quality Agreement §3.1 redefines "Critical Defect" as only "a Defect that renders the Software unavailable at all Facilities for more than four (4) consecutive hours." It then expressly states that "Defects affecting data, calculations, Label Outputs, manifests or galley loading instructions, such as an incorrect allergen, dietary or special-meal designation" are "Standard Defects." Section 3.1 closes with: "The definitions in this Section 3.1 apply for all purposes of the Agreement."

The SLA's order-of-precedence clause (§16.3(c)) provides that the Quality Agreement controls "with respect to Defect classification."

**Why it matters for Peisain:**

This is the single most consequential issue in the file. An incorrect allergen label on a flight is the highest-risk failure mode in airline catering—it can cause a passenger medical emergency, regulatory action, and loss of airline contracts. Under the SLA as originally drafted, such an error was a Critical Defect with the tightest service levels and the strongest termination trigger. Under the Quality Agreement as executed, the same error is demoted to a "Priority 2 Standard Defect" at best (4-hour response, 2-Business-Day workaround, 30-day fix under SLA §6.3(b)), earns no service credits (SLA §6.6 applies only to Critical Defects), and does not count toward the §6.5 termination right. In practical terms, Peisain could be dispatching flights with incorrect allergen labels for up to two Business Days without triggering any enhanced remedy, and would need a total multi-facility outage of more than four hours before the "Critical" service levels engage.

**Recommended fix:**

Negotiate an amendment to Quality Agreement §3.1 to restore the SLA's original definition of Critical Defect, or at minimum to provide that any Defect resulting in an incorrect allergen, dietary, or special-meal designation on a Label Output is classified as a Critical Defect (or a new "Priority 1" category with service levels equivalent to the current Critical Defect tier). If Daidoux resists, seek a compromise: retain the "all Facilities / 4 hours" definition for availability outages but add a separate category (e.g., "Safety-Critical Defect") for incorrect Label Outputs with the 1-hour/4-hour/5-day service levels, service credit eligibility, and inclusion in the §6.5 termination count.

---

## Issue 2 – Exclusivity Clause Is Extraordinarily Broad in Scope, Duration, and Geographic Reach

**Where:** SLA §3.5; SLA §1.7 ("Competing Solution"); SLA §1.27 ("Territory"); Recital C

**What it says:**

Section 3.5 provides: "During the Term and for twenty-four (24) months thereafter, Licensee shall not, and shall cause its Affiliates not to, license, use, develop or procure any Competing Solution in the Territory."

- "Competing Solution" (§1.7) means any software performing "food production planning, inventory, procurement, menu costing, labeling or logistics functions for any food service operation."
- "Territory" (§1.27) means "worldwide."
- "Affiliate" (§1.1) includes entities under common control.
- Recital C confirms that Peisain is under common control with "Peisain Lounge & Rail Provisions, LLC, which provides catering to airport lounges and intercity passenger rail services, and with other entities engaged in food service operations."

**Why it matters for Peisain:**

The restriction binds all Peisain Affiliates worldwide. Peisain Lounge & Rail Provisions—which serves airport lounges and intercity rail, not flights—cannot use, license, develop, or procure any software for food production planning, inventory, procurement, menu costing, labeling, or logistics, anywhere in the world, for the entire Term (3 years, auto-renewing in 3-year blocks) plus 24 months. If the Initial Term runs to January 2029 and renews, the exclusivity tail could extend past 2033. The word "develop" means Peisain's Affiliates cannot even build internal tools for these functions. This is far broader than a typical non-compete and could impair the Peisain group's ability to operate its non-flight businesses or to respond if Daidoux's service deteriorates.

**Recommended fix:**

Negotiate a narrowing amendment: (a) limit the restriction to Peisain Flight Kitchens, Inc. itself (delete "shall cause its Affiliates not to"); (b) limit "Competing Solution" to software used for flight catering operations (delete "for any food service operation"); (c) limit the Territory to the northeastern United States or to the Facilities; and (d) reduce the post-Term tail from 24 months to 12 months. At minimum, carve out Peisain Lounge & Rail Provisions and any Affiliate that does not operate flight kitchens.

---

## Issue 3 – Allergen Labeling Module Rejection Remains Unresolved; Amendment Adds New Facility Without Addressing the Open Defect

**Where:** Amendment No. 1, Recital C; SLA §4.4; Amendment Annex 2, milestone table

**What it says:**

Amendment Recital C records that Daidoux issued a Delivery Notice for the Allergen Labeling Module on April 6, 2026 (release 7.4.2), and that Peisain rejected it on May 19, 2026, citing "incorrect special-meal designations on tray cards and catering manifests for gluten-intolerant and nut-free meal codes generated during testing at the JFK Kitchen and the Logan Kitchen." The Recital states the module "has not been accepted" and that each party "reserves all of its rights."

Under SLA §4.4, after a first rejection Daidoux must correct and re-deliver within 20 Business Days (i.e., by approximately June 16, 2026). The Amendment is dated June 18, 2026—two days after that deadline—and is silent on whether a corrected Delivery Notice was issued or whether re-testing has occurred.

Meanwhile, Amendment Annex 2 includes a milestone payment of $11,000 for "Acceptance of Allergen Labeling Module for the Albany Facility," implying the module will be deployed and accepted at Albany as part of the Albany Implementation Services.

**Why it matters for Peisain:**

The module that failed acceptance at two of Peisain's highest-volume kitchens is now being rolled out to a third. If the underlying defect (incorrect gluten-intolerant and nut-free designations) has not been fixed and re-validated, Peisain risks repeating the same failure at Albany. The $11,000 milestone creates a payment obligation tied to acceptance at Albany, but the Amendment does not condition Albany acceptance on resolution of the original rejection. Additionally, the 20-Business-Day re-delivery deadline may have already passed as of the Amendment date, which could itself constitute a breach giving Peisain rights under §4.4(b)–(c) (equitable fee reduction or termination).

**Recommended fix:**

Before proceeding with Albany implementation of the Allergen Labeling Module: (a) confirm in writing whether Daidoux issued a corrected Delivery Notice within the 20-Business-Day window and, if so, whether re-testing has been completed and passed; (b) if the re-delivery was late, send a reservation-of-rights notice and consider exercising the §4.4(b) or (c) options; (c) require that the Albany Allergen Labeling Module milestone be conditioned on the module having been accepted (or deemed accepted) at the original Facilities; and (d) expand the Albany acceptance test set to include the specific gluten-intolerant and nut-free meal codes that failed at JFK and Logan.

---

## Issue 4 – Personal Data Carved Out of Confidential Information; Loss of Equitable Relief

**Where:** DPA §9.2; SLA §8.1; SLA §8.6; SLA §16.3(b)

**What it says:**

SLA §8.1 expressly includes "passenger and crew personal information" in the definition of Licensee's Confidential Information. SLA §8.6 provides that the Disclosing Party "shall be entitled to seek injunctive or other equitable relief to prevent or restrain" unauthorized use or disclosure "without the necessity of posting a bond."

DPA §9.2 provides: "Personal Data processed under this Addendum shall be governed solely by this Addendum and shall not constitute Confidential Information for any purpose of the Agreement." The order of precedence (SLA §16.3(b)) gives the DPA control "with respect to Personal Data."

The DPA contains no equivalent equitable-relief or no-bond injunction provision.

**Why it matters for Peisain:**

Passenger and crew data (names, PNR locators, seat assignments, special meal codes, food allergy information, religious meal preferences) is excluded from the SLA's confidentiality regime and governed solely by the DPA. If Daidoux or a Subprocessor were to misuse or disclose that data, Peisain cannot invoke SLA §8.6 to obtain a no-bond injunction. It would need to seek equitable relief under general principles, which typically require showing irreparable harm and may require posting a bond. Given that the data includes Sensitive Personal Data (food allergies, religious beliefs inferred from meal codes—DPA §1.1(g)), the risk of harm from unauthorized disclosure is significant.

**Recommended fix:**

Add a provision to the DPA (or amend DPA §9.2) to provide that, notwithstanding the exclusion from "Confidential Information," either Party may seek injunctive or other equitable relief for unauthorized Processing or disclosure of Personal Data in breach of the DPA, without the necessity of posting a bond. Alternatively, amend SLA §8.6 to expressly cover breaches of the DPA.

---

## Issue 5 – Auto-Renewal Combined with Exclusivity Tail Creates Extended Lock-In

**Where:** SLA §12.1–12.2; SLA §3.5

**What it says:**

The Initial Term is three years from January 12, 2026 (expiring January 11, 2029). The Agreement auto-renews for successive three-year terms unless either Party gives non-renewal notice between 210 and 180 days before expiration (i.e., between approximately June 15 and July 15, 2028 for the first renewal). The exclusivity restriction in §3.5 runs for the Term "and for twenty-four (24) months thereafter."

**Why it matters for Peisain:**

If Peisain misses the narrow 30-day non-renewal window in mid-2028, it is locked in for another three years (to January 2032), and the exclusivity tail then extends to January 2034. During that entire period, Peisain and its Affiliates cannot use or develop any competing food-service software worldwide (see Issue 2). The combination of auto-renewal, a long exclusivity tail, and the broad scope of the exclusivity means Peisain could be constrained for over eight years from the Effective Date if it is not diligent about the renewal notice deadline.

**Recommended fix:**

(1) Calendar the non-renewal notice window (June 15 – July 15, 2028) immediately and assign internal ownership. (2) Negotiate a reduction of the exclusivity tail from 24 months to 12 months, or a deletion of the tail if the exclusivity scope is narrowed per Issue 2. (3) Consider negotiating a right to terminate for convenience on 180 days' notice after the Initial Term, with a pro-rata refund, to reduce the penalty for missing the auto-renewal window.

---

## Issue 6 – Source Code Escrow: No Evidence of Completion

**Where:** SLA §13.4; Kickoff Minutes Item 13.1

**What it says:**

SLA §13.4 requires Daidoux to deposit source code with a recognized independent escrow agent "within sixty (60) days after the Effective Date"—i.e., by March 13, 2026. The escrow is a three-party agreement naming Peisain as beneficiary, with release triggers including Daidoux's insolvency, cessation of business, or discontinuance of support in breach.

Kickoff Minutes Item 13.1 (January 20, 2026) records that Mr. Castellanos "confirmed that Daidoux has engaged an escrow agent" and that he "will circulate a draft three-party escrow agreement to Peisain for review by February 6, 2026" (Action Item 17). No document in the folder evidences that the draft was circulated, that the escrow agreement was executed, or that the deposit was made by March 13, 2026.

**Why it matters for Peisain:**

The source code escrow is Peisain's primary protection against Daidoux's insolvency or abandonment of the product. Without a confirmed deposit, Peisain has no enforceable right to the source code if Daidoux fails. Given that the Software is embedded in Peisain's production operations at six facilities and that transition assistance under SLA §12.6 is limited to six months, a Daidoux failure without an escrow release would create a severe operational risk.

**Recommended fix:**

Request immediate written confirmation from Daidoux that (a) the three-party escrow agreement has been executed, (b) the initial source code deposit was made by March 13, 2026, and (c) the deposit has been updated for any major releases since. If the deposit was not made, send a notice of breach under SLA §12.3(a) (material breach, 30-day cure) and require immediate compliance. Obtain a copy of the escrow agreement for the file.

---

## Issue 7 – Deployment Windows May Delay Fixes for Incorrect Label Outputs

**Where:** Quality Agreement §6.4; SLA §6.3(b) (as applied to Priority 2 Standard Defects)

**What it says:**

Quality Agreement §6.4 provides: "Except for Emergency Changes, Licensor shall deploy Changes to the production environment only during maintenance windows agreed by the Quality Contacts. These windows shall be scheduled to avoid peak production periods at the Facilities, including the period from 02:00 to 06:00 Eastern Time."

An "Emergency Change" (§6.2(c)) is one that "must be deployed promptly to correct a Critical Defect or a security vulnerability." Because the Quality Agreement redefines "Critical Defect" to exclude incorrect labels (Issue 1), a fix for an incorrect allergen label is not an Emergency Change. It is at most a fix for a "Priority 2 Standard Defect," which requires a "Change" going through the standard change control procedure (§6.1) and deployment during an agreed maintenance window (§6.4).

**Why it matters for Peisain:**

If the Allergen Labeling Module outputs an incorrect designation in production, the fix cannot be deployed outside a maintenance window unless it qualifies as an "Emergency Change" (which it does not under the current definitions). If the next agreed maintenance window is, say, 48–72 hours away, Peisain must either continue operating with the defect (risking incorrect labels on live flights) or invoke the rollback provision (§6.5) and fall back to manual labeling. The 02:00–06:00 blackout (final meal count processing) further constrains available windows during a 24/7 operation.

**Recommended fix:**

Amend Quality Agreement §6.2(c) to provide that a Change correcting a Defect that results in an incorrect allergen, dietary, or special-meal designation on a Label Output in the production environment constitutes an "Emergency Change" deployable outside maintenance windows. Alternatively, amend §6.4 to carve out fixes for Label Output defects from the maintenance window requirement.

---

## Issue 8 – DPA Gap Period (January 12 – March 1, 2026)

**Where:** SLA §7.3; DPA (Addendum Effective Date: March 2, 2026); Kickoff Minutes Item 12.1

**What it says:**

SLA §7.3 (effective January 12, 2026) requires Daidoux to process Personal Data "in accordance with the Data Processing Addendum." The DPA was not executed until March 2, 2026. For the roughly seven-week gap, the SLA referenced a document that did not yet exist.

Kickoff Minutes Item 12.1 records that the Parties agreed "production airline booking feeds containing passenger-level personal data will not be connected until that addendum has been signed" and that "interface configuration and testing will use synthetic or de-identified data" in the interim.

**Why it matters for Peisain:**

The practical safeguard (no live passenger data before DPA signature) mitigates the risk. However, if any Personal Data was processed during the gap (e.g., if a feed was connected early, or if test data included real passenger records), it was processed without the contractual protections of the DPA (security measures, breach notification, subprocessor controls, deletion obligations). There is no document in the file confirming that no Personal Data was processed before March 2, 2026.

**Recommended fix:**

Request written confirmation from Daidoux that no production Personal Data (passenger or crew) was processed in the Software environment before March 2, 2026. If any was processed, assess whether the DPA's protections apply retroactively (DPA §13.1 says it "takes effect on the Addendum Effective Date," suggesting no retroactivity) and consider whether a supplemental data protection assessment is warranted.

---

## Issue 9 – Tension Between DPA Aggregated Data Provision and Prohibition on Model Training

**Where:** DPA §3.5; DPA §3.2(e)

**What it says:**

DPA §3.2(e) prohibits Licensor from using Personal Data "to train any model or algorithm used for any other customer."

DPA §3.5 permits Licensor to "generate aggregated, de-identified statistics regarding the performance of the Software (for example, system response times and Module usage volumes) solely to maintain and improve the Software," provided the statistics do not contain Personal Data, cannot reasonably identify any Data Subject, Licensee, or airline customer, and Licensor commits not to attempt re-identification.

**Why it matters for Peisain:**

The boundary between "aggregated statistics to maintain and improve the Software" and "training a model or algorithm" is unclear. If Daidoux uses Module usage volumes, response time patterns, or defect frequencies across its customer base to retrain or tune the Software's algorithms (e.g., the forecasting model or the allergen derivation logic), that activity could be characterized as "improving the Software" under §3.5 even though it effectively uses data derived from Peisain's operations to benefit other customers. The "cannot reasonably be used to identify...Licensee" safeguard helps, but in a market with a limited number of flight kitchen customers, usage patterns could be distinctive.

**Recommended fix:**

Clarify in a DPA amendment that §3.5 does not permit the use of any data derived from Licensee's environment (whether aggregated or de-identified) to train, fine-tune, or improve any machine learning model, algorithm, or AI component of the Software that is made available to other customers. If Daidoux uses such techniques, require that they be performed exclusively on data from customers that have affirmatively opted in.

---

## Issue 10 – Service Credit Base Excludes Albany Facility Fee

**Where:** Amendment No. 1 §3.5; SLA §6.6; SLA §5.1

**What it says:**

Amendment §3.5: "For purposes of calculating service credits under Section 6.6 of the Agreement for any Critical Defect affecting the Albany Facility, the monthly equivalent of the Annual License Fee shall be calculated on the basis of the Annual License Fee as set out in Section 5.1 of the Agreement."

Section 5.1 sets the Annual License Fee at $486,000. The Albany Facility Fee is $58,000 per year (Amendment §3.1). The monthly equivalent used for service credit calculations is therefore $486,000 ÷ 12 = $40,500, rather than ($486,000 + $58,000) ÷ 12 = $45,333.

**Why it matters for Peisain:**

This is a modest financial point. Service credits are 2% of the monthly equivalent per hour of delay (capped at 50% of the monthly equivalent per month). Using the lower base reduces each credit by approximately 10.7%. In a month with a maximum credit, Peisain receives $20,250 rather than $22,667—a difference of about $2,417. More importantly, the principle is that the fee base for service credits should reflect the total amount Peisain pays for the affected service.

**Recommended fix:**

Amend Amendment §3.5 to provide that the monthly equivalent for service credit calculations includes both the Annual License Fee and the Albany Facility Fee (i.e., $544,000 ÷ 12 = $45,333). This is a low-priority item and could be raised in the next amendment or at the renewal negotiation.

---

## Additional Observations (Lower Priority)

| # | Observation | Where | Note |
|---|---|---|---|
| A | Press release lists five facilities; Amendment adds a sixth | Press Release §2; Amendment Annex 1 | Not a legal issue, but if the press release is used in airline customer due diligence, the facility count is now outdated. |
| B | Quality Agreement §3.5 (disputed classification): pending resolution, Licensor works at Licensee's proposed classification | Quality Agreement §3.5 | This is a useful safeguard for Peisain. Ensure site leads are trained to propose the highest appropriate classification when reporting label errors. |
| C | SLA §12.6 transition assistance excludes termination for non-payment | SLA §12.6 | Standard, but Peisain should ensure its AP process avoids any undisputed-fee disputes that could trigger this exclusion. |
| D | DPA §7.4 limits airline customer questionnaire responses to twice per 12 months per airline | DPA §7.4 | If Peisain has more than a few airline customers, this could become operationally constraining. Monitor and raise if needed. |
| E | Quality Agreement §10.2(b) allows for-cause audit after "three or more Priority 2 Standard Defects affecting Label Outputs in any period of ninety (90) consecutive days" | Quality Agreement §10.2(b) | Given Issue 1 (label errors are Priority 2, not Critical), this is Peisain's main audit trigger for recurring label problems. Ensure the Quality Contact tracks these. |

---

## Recommended Next Steps

1. **Immediately:** Send a letter to Daidoux requesting (a) written confirmation of source code escrow completion (Issue 6), (b) status of the Allergen Labeling Module re-delivery and re-test following the May 19 rejection (Issue 3), and (c) confirmation that no Personal Data was processed before March 2, 2026 (Issue 8).
2. **Before Albany go-live for the Allergen Labeling Module:** Resolve Issue 3 (condition Albany acceptance on resolution of the original rejection) and Issue 7 (Emergency Change carve-out for label defects).
3. **At next amendment or renewal:** Negotiate fixes for Issues 1, 2, 4, 5, 9, and 10.
4. **Internal:** Calendar the auto-renewal non-renewal notice window (June 15 – July 15, 2028) and assign ownership (Issue 5). Brief Peisain Lounge & Rail Provisions management on the exclusivity restriction (Issue 2).