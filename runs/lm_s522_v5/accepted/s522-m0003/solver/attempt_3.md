# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Stutov AgriAerial, Inc. – Primix Sensing Technologies, LLC Supply Agreement: Document Review and Issue Identification

---

## I. PURPOSE AND SCOPE

You asked me to review all eight documents in the Stutov–Primix matter folder and identify issues before Stutov relies on the arrangement. The documents reviewed are:

| # | Document | Date |
|---|---|---|
| 1 | Supply Agreement (PST-STV, 9 pp.) | March 1, 2024 |
| 2 | Order Form No. 1 – MX-6 Payloads (PST-STV-OF-001, 4 pp. + Exhibit A) | March 1, 2024 |
| 3 | Quality Agreement (PST-STV-QA-001, 5 pp. + Exhibit 1) | March 1, 2024 |
| 4 | Stutov Letter to Primix (4 pp.) | November 20, 2026 |
| 5 | Primix Side Letter – Volume Rebates and Payment Terms (4 pp. + Annexes A–B) | April 8, 2024 |
| 6 | Data Processing Addendum (PST-STV-DPA-001, 5 pp. + Annexes 1–3) | June 15, 2024 |
| 7 | Mutual Nondisclosure Agreement (4 pp. + Schedules 1–2) | January 15, 2024 |
| 8 | Primix Certificate of Insurance (LCB-PST-2026-0117, 5 pp. + Schedules A–E) | December 4, 2026 |

I have identified **fifteen issues**, ranked by materiality. Each issue below states the document and section where it appears, why it matters for Stutov, and my recommended fix. Items I cannot resolve from the documents alone are flagged at the end.

---

## II. ISSUES

### A. HIGH PRIORITY

---

#### Issue 1: DPA Liability Cap Overrides the Supply Agreement's Data-Breach Carve-Out

**Where:**
- Supply Agreement § 12.3(b) carves out "Supplier's breach of its obligations regarding Personal Data, including under Section 10 and the DPA" from the liability cap and consequential-damages exclusion.
- DPA § 9.1 caps "each Party's aggregate liability arising out of or in connection with this DPA, including any Personal Data Breach" at the fees paid or payable in the 12 months preceding the claim.
- Supply Agreement § 1.4(b) provides that the DPA "shall prevail with respect to the processing of Personal Data."

**Why it matters:**
Read in isolation, Supply Agreement § 12.3(b) appears to give Stutov uncapped recovery for a Primix-caused data breach. But the order-of-precedence clause (§ 1.4(b)) subordinates the Supply Agreement to the DPA "with respect to the processing of Personal Data." A Personal Data Breach is squarely "with respect to the processing of Personal Data." The DPA's cap (§ 9.1) therefore likely governs, capping Stutov's recovery at approximately 12 months of fees (roughly $17.7 million at current volumes and pricing, or ~$20.2 million if the proposed 14% price increase takes effect).

For a serious breach affecting Stutov's grower customers—potentially triggering CCPA/CPRA statutory damages ($100–$750 per consumer per incident), PIPEDA complaints, and class-action exposure—this cap may be materially insufficient.

**Recommended fix:**
Negotiate an amendment to DPA § 9.1 to either (a) delete the cap for Personal Data Breaches caused by Supplier's or a Subprocessor's breach of the DPA, or (b) raise the cap to a multiple of the 12-month fee base (e.g., 3× or 5×) for data-breach claims specifically. Alternatively, add a sentence to DPA § 9.1 stating: "Notwithstanding the foregoing, the limitation in this Section 9.1 does not apply to Supplier's indemnification obligations under Section 7.5 or to Supplier's gross negligence or willful misconduct." This would align the DPA with the carve-outs already present in Supply Agreement § 12.3(b) and (d).

---

#### Issue 2: Kestrelline Merger Triggers Primix's Termination Right Under the Change-of-Control Clause

**Where:**
- Supply Agreement § 17.2: "Any Change of Control of Customer is deemed an assignment of this Agreement." Change of Control is defined to include "the acquisition by any person or group, directly or indirectly, of more than fifty percent (50%) of Customer's voting securities."
- Supply Agreement § 17.2 (final sentence): "If a Change of Control of Customer occurs without Supplier's prior written consent, Supplier may terminate this Agreement by written notice to Customer."
- Stutov Letter ¶ 4.1: Stutov entered into an Agreement and Plan of Merger with Kestrelline Aerial Holdings, Inc. on November 10, 2026; Kestrelline will acquire all outstanding shares of Stutov; closing expected January 2027.

**Why it matters:**
The Kestrelline transaction is unambiguously a Change of Control under § 17.2(a). Unless Stutov obtains Primix's prior written consent before closing, Primix has the right to terminate the entire Agreement upon closing. Termination would:
- End the 5-year Initial Term and all remaining purchase commitments;
- Trigger the 24-month exclusivity tail (§ 3.1, which survives under § 16.7);
- Require transition under § 16.6 (12 months of continued supply at then-current prices);
- Potentially disrupt Stutov's 2027 growing-season operations, for which rate cards have already been issued to growers (Letter ¶ 3.6).

Stutov's letter (¶ 4.3) emphasizes operational continuity, but the contract does not give Stutov a right to prevent termination—only a right to seek consent. The letter does not request consent; it merely "informs" Primix of the transaction.

**Recommended fix:**
Stutov must request Primix's written consent under § 17.2 **before** the Kestrelline merger closes (expected January 2027). The request should be made now, not at closing. I recommend:
1. A formal written consent request from Stutov's Chief Legal Officer to Primix's General Counsel, referencing § 17.2, attaching the merger agreement (or a summary), and affirming that Stutov will continue as the contracting entity with the same Delivery Points, contacts, and operations.
2. If Primix conditions consent on commercial concessions (e.g., accepting the 14% price increase, or a higher AMPC), Stutov should evaluate whether those concessions are preferable to the alternative of Primix terminating and Stutov having to re-source sensors on an emergency basis during the 24-month exclusivity tail.
3. Consider whether a side letter or amendment can narrow the Change of Control definition to exclude transactions in which Stutov remains a subsidiary with the same management and operations (a "permitted change of control" concept). This would require Primix's agreement and is best raised as part of the consent negotiation.

**Timing note:** The merger is expected to close in January 2027. The Price Adjustment Notice for Contract Year 4 (beginning March 1, 2027) is already in dispute. Primix may use the consent request as leverage in the pricing negotiation. Stutov should be prepared to decouple the two issues.

---

#### Issue 3: Exclusivity Clause Is Overly Broad and Lacks a Capacity-Failure Escape

**Where:**
- Supply Agreement § 3.1: During the Term and for 24 months thereafter, Customer shall not "purchase, develop, manufacture or commercialize any imaging sensor, LiDAR unit, flight controller or agronomic analytics software other than from Supplier," anywhere in the world, directly or through any Affiliate or third party.
- Supply Agreement § 3.4: Reduces the AMPC for Supplier's failure to deliver, allocation, Force Majeure, or Customer rejection—but does not release Customer from § 3.1.
- Supply Agreement § 18.3: Permits substitute procurement only during a Force Majeure Event.
- Supply Agreement § 4.5: Requires pro rata allocation if Supplier cannot meet total demand—but does not permit Customer to source the unallocated balance from third parties.

**Why it matters:**
The exclusivity restriction covers four product categories (imaging sensors, LiDAR, flight controllers, agronomic analytics software) far beyond the MX-6 Payload. If Primix experiences a capacity shortfall that does not qualify as Force Majeure (e.g., a component supply disruption that is not "beyond reasonable control" under § 18.1, or a labor dispute excluded by § 18.2(a)), Stutov:
- Receives only its pro rata allocation (§ 4.5);
- Has its AMPC reduced (§ 3.4(a)) so it owes no shortfall fee;
- But **cannot** purchase the unallocated units from any other supplier (§ 3.1).

For a precision-agriculture operator whose revenue depends on the growing season (March–October), a multi-week supply gap could mean lost contracts with growers. The 24-month post-Term tail compounds the risk: even if the Agreement ends, Stutov cannot source alternative sensors for two years.

**Recommended fix:**
Negotiate an amendment to § 3.1 adding an escape valve: "Notwithstanding the foregoing, if Supplier is unable to deliver Products in accordance with an accepted Purchase Order for reasons other than Customer's act or omission, and the delay exceeds thirty (30) days, Customer may procure substitute products from third parties for the undelivered quantity, and Section 3.1 shall not apply to that procurement." This mirrors the Force Majeure carve-out in § 18.3 but extends it to non-FM supply failures.

Alternatively, if Primix resists, Stutov should at minimum negotiate a cap on the exclusivity tail (e.g., 12 months instead of 24) and a carve-out for "products that are not directly competitive with the Products" (to preserve Stutov's ability to use different sensor types for different crop applications).

---

### B. MEDIUM PRIORITY

---

#### Issue 4: Split Governing Law and Jurisdiction Between the Supply Agreement and the Side Letter

**Where:**
- Supply Agreement § 19.1: New York law. § 19.2: Exclusive jurisdiction in New York County.
- Side Letter § 6.1: Texas law. § 6.2: Exclusive jurisdiction in Travis County, Texas.
- Supply Agreement § 1.4(a): Side letters prevail over the Supply Agreement in case of conflict.

**Why it matters:**
The Side Letter governs rebates and payment terms—commercially significant provisions. A dispute over a Rebate Statement (e.g., whether certain units qualify as Eligible Units under Side Letter § 2.4) would be governed by Texas law in Travis County. A dispute over delivery or quality would be governed by New York law in New York County.

If a single factual scenario gives rise to claims under both documents (e.g., Stutov withholds payment under § 5.4 of the Agreement while also disputing a rebate calculation under the Side Letter), the Parties could face threshold litigation over which forum has jurisdiction, or could be forced to maintain parallel proceedings in two states.

**Recommended fix:**
Amend Side Letter § 6 to conform to the Supply Agreement's New York governing law and New York County jurisdiction. If Primix resists (it is a Texas company and may prefer home-court advantage), at minimum add a provision stating: "To the extent a dispute arises under both this Letter and the Agreement, the jurisdiction and governing law provisions of the Agreement shall apply." This avoids the split-forum problem without requiring Primix to abandon Texas law for pure rebate disputes.

---

#### Issue 5: Technology E&O / Cyber Policy Is Claims-Made With a Short Extended Reporting Period

**Where:**
- Certificate of Insurance § 5.4: Technology E&O and Cyber Liability policy is "Claims-made and reported" with a retroactive date of 01/01/2019.
- Certificate Schedule C.3: "The policy provides an automatic extended reporting period of sixty (60) days and an optional extended reporting period of up to thirty-six (36) months on non-renewal by either the insurer or the Named Insured."
- Supply Agreement § 15.1(c): Requires "technology errors and omissions and cyber liability insurance... with limits of not less than $5,000,000 per claim and in the aggregate."

**Why it matters:**
Unlike the CGL and Aviation Products Liability policies (which are occurrence-based and cover claims arising from incidents during the policy period regardless of when the claim is made), the cyber policy covers only claims **made and reported** during the policy period (or the extended reporting period).

If the policy is not renewed on December 1, 2027 (or at any future renewal), Stutov has only 60 days to report a claim arising from a data breach that occurred during the policy period. If Primix does not purchase the optional 36-month extension, coverage effectively ends 60 days after non-renewal.

This creates a "tail risk" for Stutov: a data breach that is discovered or reported after the policy period (e.g., a slow-breach that manifests 8 months after the policy lapses) would not be covered, even though the incident occurred during the policy period. Stutov's contractual right to reimbursement under DPA § 7.5 and Supply Agreement § 11.1 would then depend solely on Primix's balance sheet, not its insurance.

**Recommended fix:**
1. Add to Supply Agreement § 15.1(c) (or a side letter): "The Technology E&O and Cyber Liability policy shall be written on an occurrence basis, or, if written on a claims-made basis, Supplier shall maintain the policy (or a replacement with a no-later retroactive date) for the entire Term plus two (2) years, and shall purchase the extended reporting period (or 'tail' coverage) of not less than thirty-six (36) months at Supplier's cost upon any non-renewal or cancellation."
2. Require Primix to provide 60 days' prior notice (rather than the current 30 days under § 15.2(c)) of any non-renewal of the cyber policy, to give Stutov time to assess the risk.

---

#### Issue 6: Umbrella Policy Does Not Sit Above the Aviation Products Liability Layer

**Where:**
- Supply Agreement § 15.1(b): Requires "umbrella or excess liability insurance with limits of not less than $5,000,000 per occurrence and in the aggregate."
- Supply Agreement § 15.1(d): Requires "aviation products liability insurance with limits of not less than $5,000,000 per occurrence."
- Certificate § 5.2: Umbrella is "follow form over scheduled underlying insurance" — scheduled underlying is CGL (§ 5.1) and Employer's Liability (§ 5.5) only.
- Certificate Schedule C.2: "The Umbrella Liability policy... does not schedule the Aviation Products Liability policy as underlying insurance. The Aviation Products Liability limit in Section 5.3 is a separate primary limit."

**Why it matters:**
The contractual structure suggests $5M APL (primary) + $5M Umbrella (excess) = $10M total for aviation products claims. In practice, the APL policy is a standalone primary layer. The umbrella responds only above the CGL and EL layers. For a typical MX-6 Payload products liability claim (e.g., a sensor failure causes crop damage or injury), the APL policy's $5M limit is the primary and potentially only available coverage. The $5M umbrella would not drop down unless the APL policy excludes the claim for some reason.

Stutov's exposure as an integrator and operator is significant: if a sensor defect causes a drone to malfunction over a grower's field, the grower's claim could exceed $5M (crop loss, business interruption, personal injury). The gap between the $5M APL limit and Stutov's potential exposure is not backed by the umbrella.

**Recommended fix:**
Request that Primix (a) schedule the APL policy as underlying insurance for the umbrella, so the umbrella responds in excess of the APL layer for aviation products claims; or (b) increase the APL limit to $10M; or (c) add a separate excess aviation products liability policy above the $5M APL layer. This should be raised in the next insurance certificate renewal discussion (December 2027) or sooner if Stutov's operations scale.

---

#### Issue 7: Price Adjustment Mechanism Lacks an Objective Cap or Formula

**Where:**
- Order Form § 4.2: Supplier may adjust Unit Prices by notice 90 days before the Contract Year. Customer may reject within 30 days; if rejected, the prior price continues for that Contract Year. No objective formula, index, or cap on the magnitude of adjustment.
- Stutov Letter ¶ 2.2–2.3: Primix proposed a 14% increase ($9,850 → $11,229) with two sentences of justification and no supporting data.

**Why it matters:**
The mechanism gives Primix an annual option to propose any price increase. Stutov's only protection is the right to reject, which preserves the old price for one year but does not prevent Primix from proposing the same or a larger increase the following year. There is no ratchet, no CPI cap, no "most-favored-customer" provision, and no requirement that the increase be supported by documented cost data.

At Stutov's actual volumes (~2,200–2,400 units/year), a 14% increase adds approximately $3.1–$3.4 million in annual cost. Stutov's grower rate cards for 2027 are already issued on the basis of the current price (Letter ¶ 3.6), making absorption difficult.

**Recommended fix:**
Negotiate an amendment to Order Form § 4.2 adding:
1. An objective cap: "No Price Adjustment shall exceed the greater of (a) three percent (3%) or (b) the year-over-year change in the U.S. Producer Price Index for Industrial Commodities – Optical Instruments and Lens Manufacturing (PPI 28351), as published by the Bureau of Labor Statistics."
2. A documentation requirement: "Each Price Adjustment Notice shall include a good-faith summary of the cost changes supporting the adjustment, by category, and shall identify any index or benchmark relied upon."
3. A meeting-and-mediation step before the adjustment takes effect if rejected (the current mechanism simply reverts to the old price with no further process).

In the interim, Stutov's rejection of the current 14% notice (Letter ¶ 3.1) is timely and preserves the $9,850 price for Contract Year 4. Stutov should ensure the rejection notice was delivered within 30 days of receipt (received October 2, 2026; letter dated November 20, 2026 = 49 days). **This is a potential timing issue** — see Flag Item 1 below.

---

#### Issue 8: No Termination for Convenience; Narrow Non-Renewal Window

**Where:**
- Supply Agreement § 16: Termination only for material breach (§ 16.1), insolvency (§ 16.2), quality/security failure (§ 16.3), or extended Force Majeure (§ 18.4). No for-convenience termination.
- Supply Agreement § 2.2: Automatic renewal for successive terms equal to the Initial Term (5 years). Non-renewal notice must be delivered 120–90 days before expiration. Notice outside that window "has no effect."

**Why it matters:**
Stutov is locked in for a minimum of 5 years (Initial Term ending February 28, 2029) and potentially 10, 15, or more years through automatic renewals. The only exit before the end of a term is for cause. The non-renewal window is a 30-day corridor (120 to 90 days before expiration); missing it by even one day results in another 5-year lock-in.

For a company whose business model may evolve (new crop types, different sensor requirements, in-sourcing of calibration), the inability to exit for convenience is a significant strategic constraint.

**Recommended fix:**
1. Calendar the non-renewal notice deadline: for the Initial Term ending February 28, 2029, notice must be delivered between October 31, 2028 (120 days) and November 30, 2028 (90 days). Set internal reminders for September 2028 to begin the decision process.
2. Negotiate a termination-for-convenience right with a long notice period (e.g., 18 months) and a break fee (e.g., 50% of the remaining AMPC for the then-current Contract Year). This would provide an exit valve without giving Primix an easy way to unwind the deal.
3. Alternatively, negotiate a "sunset" on the automatic renewal: e.g., "This Agreement shall not renew for more than two (2) successive Renewal Terms unless both Parties agree in writing to extend."

---

#### Issue 9: Export Classification of the MX-6 Payload Has Not Been Confirmed in Writing

**Where:**
- Order Form, Exhibit A § A.1: "Export classification: To be confirmed by Supplier in writing under Section 6.5 of the Agreement."
- Supply Agreement § 6.5: "Supplier shall provide Customer with the export control classification of each Product and shall notify Customer promptly of any change in it."
- Mutual NDA § 5.3: Required Primix to identify, before disclosure, any technical data controlled under the EAR at a level other than EAR99.

**Why it matters:**
The MX-6 Payload is a multispectral sensor with global-shutter synchronization, GNSS timing, and radiometric calibration capabilities. Depending on its specifications, it could be subject to the U.S. Export Administration Regulations (EAR) under ECCN 6A003 (sensors) or 6A002 (imaging), or potentially ITAR if it has any military application. Stutov delivers units to Canada (Saskatoon Field Base, Order Form § 6.2) and operates in the United States. If the payload is export-controlled:
- Stutov may need a license or authorization to import into Canada (though CUSMA/USMCA may simplify this for EAR99 items);
- Stutov's own re-export or transfer of the payload (e.g., to a grower in a restricted country) could implicate export controls;
- The NDA's export control provision (§ 5.3) suggests the Parties contemplated this issue during negotiations, but no written confirmation appears in the folder.

**Recommended fix:**
Send a written request to Primix (via the Account Manager or General Counsel) confirming the export classification of the MX-6 Payload (ECCN or EAR99) and requesting written notice under § 6.5. If the classification is other than EAR99, Stutov should assess whether its Canadian delivery operations require any import licenses or end-use certifications. This should be resolved before the next shipment to Saskatoon.

---

### C. LOWER PRIORITY / MONITORING ITEMS

---

#### Issue 10: Quality Targets Are Aspirational With No Automatic Remedy

**Where:**
- Quality Agreement § 13.2: Sets targets (reject rate ≤ 2,500 ppm; field failure rate ≤ 1.5% annualized; on-time CAR response ≥ 95%; average Calibration Age ≤ 60 days).
- Quality Agreement § 13.2 (final sentence): "Missing a target does not of itself constitute a breach of the Agreement, but it may be the subject of a CAR under Section 10."

**Why it matters:**
If Primix's field failure rate runs at 3% annualized (double the target) but the failures are spread across different defect modes (so no single defect reaches the 3%-in-90-days Epidemic Failure threshold in Supply Agreement § 7.4), Stutov has no contractual remedy beyond issuing CARs. There is no service credit, no price reduction, and no termination right for chronic underperformance against targets.

**Recommended fix:**
Negotiate a "sustained underperformance" provision: "If Supplier misses two or more of the targets in Section 13.2 for three (3) consecutive quarterly business reviews, Customer may require Supplier to implement a quality improvement plan at Supplier's cost, and if the targets are still missed for two (2) additional consecutive reviews, Customer may terminate the affected Product line under Section 16.3." This creates a graduated escalation without giving Stutov an immediate termination right for a single bad quarter.

---

#### Issue 11: DPA Does Not Specify a Timeline for Supplier to Complete Data Subject Request Actions

**Where:**
- DPA § 8.1: Supplier must forward Data Subject requests to Customer within 5 Business Days and "provide Customer with the functionality within the FieldSync Services, or other reasonable assistance, needed to access, correct, export or delete Personal Data."
- No specific deadline for Supplier to complete the technical work once Customer instructs it.

**Why it matters:**
Under CCPA/CPRA, Stutov (as business) has 45 days to respond to a consumer's deletion or access request. Under PIPEDA, the timeline is "as soon as feasible." If Primix takes 30 days to technically delete a grower's data from FieldSync, Stutov may be unable to meet its regulatory deadline.

**Recommended fix:**
Add to DPA § 8.1: "Supplier shall complete the technical actions requested by Customer (access, correction, export or deletion) within ten (10) Business Days of Customer's instruction, or such shorter period as Customer specifies if required to meet a regulatory deadline."

---

#### Issue 12: NDA Residuals Clause Provides Weaker Protection for Pre-Agreement Information

**Where:**
- NDA § 7.4: "Nothing in this NDA restricts the Receiving Party from assigning its personnel to any project or development effort, provided that those personnel do not use or disclose the Disclosing Party's Confidential Information in breach of this NDA."
- NDA § 9.1: NDA term was 2 years from January 15, 2024 (expired January 15, 2026). § 9.3: Obligations continue 3 years post-expiration (to January 15, 2029).
- Supply Agreement § 13.3(a): Receiving Party shall use Confidential Information "only to perform its obligations or exercise its rights under this Agreement" — no residuals carve-out.

**Why it matters:**
Information disclosed during the NDA period (January 15, 2024 – January 15, 2026) — including Stutov's aircraft integration requirements, volume estimates, seasonal delivery patterns, and operational conditions (NDA Schedule 2.2) — is protected by the NDA's residuals clause until January 15, 2029. Under that clause, Primix personnel can work on other projects (including for Stutov's competitors) so long as they do not actively "use or disclose" the specific information. In practice, this makes it very difficult for Stutov to prove a breach, because the defense is always that the personnel "remembered" general concepts rather than using specific Confidential Information.

Information disclosed after the NDA expired (post-January 15, 2026) is protected only by Supply Agreement § 13, which has no residuals clause and a longer tail (5 years post-Term).

**Recommended fix:**
No immediate action required (the NDA is expired and its tail runs to January 15, 2029). However, Stutov should be aware that if a dispute arises involving information shared during the NDA period, Primix may invoke the residuals clause. Stutov should document, to the extent possible, which specific information was shared during the NDA period versus the Supply Agreement period, to support arguments that particularly sensitive information (e.g., grower-specific field boundaries) was shared "in connection with" the Supply Agreement and is therefore subject to the more protective § 13.

---

#### Issue 13: Firmware License Is Revocable for Breach of Section 14.2

**Where:**
- Supply Agreement § 14.2: Grants a "perpetual, irrevocable (except for uncured material breach of this Section 14.2)" license to the Firmware.
- Supply Agreement § 14.2 (final sentence): Prohibits reverse engineering, decompiling, or disassembling the Firmware "except to the extent Applicable Law expressly permits it notwithstanding this restriction."

**Why it matters:**
Stutov's integration team works closely with the Firmware to interface the MX-6 Payload with Stutov's aircraft and ground control systems. If a dispute arises over whether Stutov's integration work constitutes "reverse engineering" (e.g., Stutov's engineers decompile a Firmware module to understand an undocumented API), Primix could argue a material breach of § 14.2 and revoke the license. Revocation would potentially render Stutov's deployed aircraft inoperable.

The Bankruptcy Code § 365(n) protection (Supply Agreement § 20.10) would preserve the license in a Primix bankruptcy, but not in a voluntary revocation for breach.

**Recommended fix:**
Negotiate a clarification in § 14.2: "For the avoidance of doubt, Customer's integration of the Products into Customer's aircraft, ground control systems and software, including any analysis of Firmware interfaces necessary for that integration, does not constitute reverse engineering, decompilation or disassembly within the meaning of this Section 14.2." Also consider adding a cure period: "Supplier shall not revoke the license under this Section 14.2 unless the breach remains uncured for thirty (30) days after Supplier's written notice."

---

#### Issue 14: DPA Sensitive Data (Precise Geolocation) Lacks Enhanced Protections

**Where:**
- DPA Annex 1: Identifies "Precise geolocation associated with an identifiable operator" as Sensitive Personal Data.
- DPA § 6: Security Measures apply uniformly to all Personal Data; no enhanced protections specific to the sensitive category.
- DPA Annex 2: Technical measures (encryption, access control, etc.) are the same for all data.

**Why it matters:**
Drone operators' precise locations (flight paths, takeoff/landing points, field boundaries) could be sensitive in certain contexts (e.g., operations near military installations, critical infrastructure, or in regions with privacy-sensitive agricultural data). The DPA identifies this as "sensitive" but does not impose any additional safeguards (e.g., separate encryption keys, restricted access, shorter retention, or pseudonymization) beyond what applies to all Personal Data.

Under CCPA/CPRA, "sensitive personal information" triggers additional restrictions on use and disclosure (Cal. Civ. Code § 1798.121). The DPA's § 3.4 restrictions (no sale, no retention beyond business purpose, no combining) apply to all Personal Data, which is consistent. But the DPA does not explicitly restrict Supplier from using precise geolocation data for any purpose other than the stated business purposes in Annex 1.

**Recommended fix:**
Add a sentence to DPA § 6 or Annex 2: "Sensitive Personal Data (as identified in Annex 1) shall be subject to the additional restrictions in Section 3.4 and shall not be used for any purpose other than the business purposes stated in Annex 1. Supplier shall apply pseudonymization or equivalent de-identification techniques to Sensitive Personal Data in any analytics, testing or development environment."

---

#### Issue 15: CGL Policy Contains an Aircraft Products Exclusion (Manned Aircraft Only)

**Where:**
- Certificate Schedule C.1: "The policy contains an aircraft products exclusion that the insurer applies only to products installed as primary structure or flight-critical systems of manned aircraft."
- Certificate § 5.3 (APL policy): Covers products "for installation on or use with unmanned aircraft."

**Why it matters:**
The exclusion is limited to manned aircraft, so it does not affect Stutov's current drone operations. However, if Stutov's business model evolves to include manned agricultural aircraft (e.g., small crop-dusters or fixed-wing survey planes) and the MX-6 Payload is installed on such an aircraft, the CGL policy would exclude the claim, and the APL policy (limited to "unmanned aircraft") would not respond. There would be a coverage gap.

This is a low-probability, high-impact scenario. It is noted for awareness.

**Recommended fix:**
If Stutov plans to expand into manned aircraft operations within the Term, notify Primix in advance and request that the APL policy be amended to cover "unmanned and manned aircraft" or that a separate manned-aircraft products liability policy be added. Until then, no action is required.

---

## III. FLAG ITEMS — CANNOT BE RESOLVED FROM THE DOCUMENTS ALONE

1. **Price Adjustment Notice Rejection Timing.** Order Form § 4.2 requires Customer to reject a Price Adjustment Notice "within thirty (30) days after its receipt." The Price Adjustment Notice was received October 2, 2026 (Letter ¶ 2.1). Stutov's rejection letter is dated November 20, 2026 — 49 days after receipt. If the 30-day deadline is strictly applied, Stutov's rejection may be untimely, and the adjusted prices could be "deemed accepted" under § 4.2. **I recommend immediately confirming with Stutov's Procurement Lead whether any interim communication (email, phone call, or portal message) was sent to Primix within 30 days of October 2, 2026 that could constitute a "written notice" of rejection under § 20.1 of the Agreement.** If no such communication exists, Stutov should assess whether to (a) argue that the 30-day period is a condition rather than a jurisdictional bar and that Primix waived strict compliance by continuing to negotiate, or (b) accept the price increase for Contract Year 4 in exchange for concessions in the consent negotiation (Issue 2) or exclusivity amendment (Issue 3).

2. **Primix's Response to the Stutov Letter.** The folder contains Stutov's November 20, 2026 letter but no response from Primix. I cannot assess whether Primix has (a) consented to the Change of Control, (b) provided the export classification, (c) delivered the SOC 2 report, (d) confirmed safety stock levels, or (e) responded to the information request in Letter ¶ 3.7. **I recommend requesting a status update from Stutov's Chief Legal Officer on Primix's responses.**

3. **Intercompany Data Processing Agreement with Primix Canada.** DPA Annex 3 lists Primix Sensing Technologies Canada Ltd. as a subprocessor. DPA § 5.3 requires a written agreement with each subprocessor. **I do not have the intercompany agreement in the folder and cannot verify whether it imposes data protection obligations no less protective than the DPA.** Recommend requesting a copy from Primix.

4. **Grower-Facing Data Protection Terms.** DPA § 2.2 acknowledges that Stutov may act as a processor for its grower customers. **I do not have Stutov's grower service agreements in the folder and cannot verify whether they contain the data protection terms necessary to support Stutov's controller obligations under the DPA and applicable privacy laws.** Recommend reviewing Stutov's standard grower contract for CCPA/PIPEDA compliance.

5. **Primix's Financial Condition.** The insurance certificate confirms adequate coverage, but I have no financial statements, credit reports, or other indicators of Primix's financial health. Given the 5-year lock-in (Issue 8) and the exclusivity tail (Issue 3), Primix's financial stability is material. **Recommend obtaining Primix's most recent annual financial statements or a credit report before the Kestrelline closing.**

6. **FieldSync Services Actual Uptime History.** Supply Agreement § 10.3 provides service credits for monthly availability below 99.5%. **I have no data on actual FieldSync availability during the Term to date.** If there have been outages, Stutov may be entitled to unclaimed service credits. Recommend requesting FieldSync uptime reports from Primix for Contract Years 1–3.

---

## IV. SUMMARY OF RECOMMENDED ACTIONS (PRIORITY ORDER)

| Priority | Action | Deadline / Trigger |
|---|---|---|
| 1 | Confirm whether a timely rejection of the Price Adjustment Notice was communicated within 30 days of October 2, 2026 | **Immediate** |
| 2 | Request Primix's written consent to the Kestrelline Change of Control under § 17.2 | **Before January 2027 closing** |
| 3 | Request written export classification confirmation under § 6.5 | **Before next Saskatoon shipment** |
| 4 | Negotiate DPA § 9.1 amendment (data-breach cap) | Next amendment cycle or as part of consent negotiation |
| 5 | Negotiate § 3.1 exclusivity escape valve for non-FM supply failures | Next amendment cycle |
| 6 | Calendar non-renewal notice deadline (October 31 – November 30, 2028) | Internal |
| 7 | Request SOC 2 Type II report (Letter ¶ 6.4) and confirm receipt | Within 30 days |
| 8 | Request intercompany DPA with Primix Canada | Within 60 days |
| 9 | Review grower service agreements for data protection compliance | Within 90 days |
| 10 | Request FieldSync uptime reports for Contract Years 1–3 | Within 60 days |

---

*This memorandum is based solely on the eight documents in the matter folder. It does not constitute legal advice to Stutov and is prepared for internal firm use in connection with the partner's review.*