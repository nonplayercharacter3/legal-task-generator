# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Zairask Cold Chain Logistics, Inc. – Taiseil Software, LLC: Issue Identification and Recommended Actions

---

## Issue 1: Termination Notice Delivered Outside the Contractual Window (Potentially Fatal)

**Where:** Schedule B (Service Level Schedule), Section 5.2; Notice Letter, dated November 6, 2026, Section 3.

**Problem:** Schedule B § 5.2 provides that Customer "may terminate the Agreement…by written notice to Taiseil delivered within forty-five (45) days after the end of the third consecutive calendar month in which Monthly Availability was below the commitment." The third consecutive month of missed availability was August 2026, which ended August 31, 2026. Forty-five days after August 31, 2026 is **October 15, 2026**. The termination notice was delivered by FedEx Priority Overnight on **November 6, 2026** (see Proof of Delivery, Notice Letter, p. 4), which is 22 days past the deadline.

**Why it matters:** If Taiseil challenges the termination, it has a strong argument that the notice was untimely and the termination is ineffective. The Agreement contains no grace period, extension mechanism, or equitable tolling provision for the Chronic Failure termination right. If the termination fails, Zairask remains bound to the Agreement through the end of the Initial Term (May 31, 2027) and into auto-renewal (see Issue 8 below), and the Side Letter's acceleration trigger (§ 7.1(d)) does not fire.

**Recommended fix:**
- Immediately assess whether September, October, and/or November 2026 also missed the 99.9% Monthly Availability commitment. If so, a *new* Chronic Failure may have arisen with a fresh 45-day window. Obtain Taiseil's monthly service level reports for September and October 2026 (and Zairask's own monitoring data) urgently.
- If a new Chronic Failure exists, deliver a conforming termination notice well within the applicable window.
- If no new Chronic Failure exists, consider whether Taiseil's continued underperformance constitutes a material breach under Agreement § 12.3 (30-day cure period), which would provide an alternative termination path. Document all outages meticulously to support a material-breach claim.
- In parallel, send a letter to Taiseil putting it on notice that Zairask considers the termination effective and reserving all rights, while requesting confirmation of continued access under § 13.2 to preserve the operational status quo.

---

## Issue 2: Amendment No. 1 Destroys the "Customer Data" Definition

**Where:** Amendment No. 1, § 2.1 (replacing Agreement § 1.6); Agreement § 17.8 (Order of Precedence).

**Problem:** Amendment No. 1 § 2.1 deletes the original Customer Data definition and replaces it with:

> "Customer Data" means **only Personal Data** that is submitted, uploaded, transmitted, or otherwise made available to the Platform…

The original definition (Agreement § 1.6) encompassed all operational data: temperature telemetry, GPS/location data, inventory and lot records, shipper/consignee records, excursion and corrective-action records, compliance reports, *and* Personal Data. The Amendment narrows the term to Personal Data alone.

Because Agreement § 17.8 gives signed amendments top precedence over the Agreement body, the broken definition currently governs.

**Why it matters:** This single drafting error cascades through the entire Agreement:

- **§ 6.2 (Data Ownership):** Zairask's ownership right and Taiseil's license would extend only to Personal Data. Temperature records, inventory data, GPS history, and compliance reports would fall outside "Customer Data," creating ambiguity about ownership and Taiseil's right to use them.
- **§ 8 (Security):** Taiseil's security obligations (encryption, access controls, incident notification, etc.) would protect only Personal Data. Non-personal operational data would have no contractual security floor.
- **§ 13 (Transition/Return):** Taiseil's obligation to export, return, and delete "Customer Data" would cover only Personal Data. Zairask's Notice Letter (§ 5.1) requests export of "complete historical temperature telemetry, location and route data, inventory and lot records, excursion and corrective-action records, and audit-trail records" – none of which are "Personal Data." Taiseil could argue it has no contractual obligation to provide those exports.
- **DPA cross-reference:** The DPA's framework (e.g., § 4.1, Annex 1) assumes Customer Data is broader than Personal Data. The narrowed definition creates an internal inconsistency.

The Amendment's Recital C states the purpose was to "harmonize those definitions so that the Agreement and the DPA use consistent terminology." The result is the opposite of harmonization – it creates a fundamental conflict.

**Recommended fix:**
- Prepare and deliver a written notice to Taiseil identifying the error and demanding a corrective amendment restoring the original § 1.6 definition (or a properly harmonized version that preserves the full scope of Customer Data while aligning terminology with the DPA).
- Cite Agreement § 17.7 (amendments must be in writing signed by both Parties) – the defective Amendment is itself a written instrument, so a corrective Amendment No. 2 is the proper mechanism.
- If Taiseil resists, argue that the Amendment is void for ambiguity or that it is a scrivener's error that should be reformed under New York law (the governing law under § 17.9). The recital's stated purpose (harmonization) is irreconcilable with the operative text (narrowing Customer Data to Personal Data), supporting reformation.
- In the interim, include the data-export request in the Notice Letter as a contractual obligation under § 13.1 (which refers to "Customer Data" but also specifically references "the export functionality described in the Documentation" and "complete historical temperature telemetry and audit-trail records"), and as a course-of-dealing / implied obligation.

---

## Issue 3: Kestrelholt Merger Triggers Deemed Assignment Under the License Agreement

**Where:** Agreement § 17.2 (Assignment) and § 1.3 (Change of Control); Parent Guaranty, Recital C; Office Lease § 13.2.

**Problem:** Agreement § 17.2 provides: "A Change of Control of a Party is deemed an assignment of this Agreement by that Party for purposes of this Section 17.2," and no assignment is permitted without the other Party's prior written consent. The Change of Control definition (§ 1.3(a)) captures "the direct or indirect acquisition…of more than 50% of the voting securities of that Party **or of any entity that Controls that Party**."

Zairask Holdings, Inc. owns 100% of Zairask Cold Chain Logistics, Inc. (Parent Guaranty, Recital D). Kestrelholt's merger with Zairask Holdings (Merger Agreement dated August 27, 2026, referenced in Parent Guaranty Recital C) constitutes an indirect acquisition of more than 50% of the voting securities of an entity that Controls Zairask Cold Chain. This is a Change of Control of Zairask Cold Chain, deemed an assignment, requiring Taiseil's consent.

No consent from Taiseil appears anywhere in the file.

**Why it matters:**
- Taiseil could argue Zairask is in breach of § 17.2 the moment the Kestrelholt merger closes, giving Taiseil the right to terminate on 30 days' notice (§ 17.2, last sentence).
- If Taiseil terminates for this breach, § 13.2's continued-access obligation may not apply (it is carved out where Taiseil terminates for Customer's failure to pay, but the language is specific; a termination for assignment breach is not expressly excluded, so § 13.2 likely still applies – but the dynamic shifts to Taiseil controlling the timeline).
- The Office Lease (§ 13.2) and the NDA (§ 11.5) both explicitly permit the Kestrelholt merger without consent, creating an inconsistency across Zairask's contract portfolio that Taiseil may exploit.

**Recommended fix:**
- Before the Kestrelholt merger closes, obtain Taiseil's written consent to the Change of Control under § 17.2. Frame it as a condition to closing in the Merger Agreement if possible, or seek a standalone consent letter.
- If the merger has already closed (confirm status), immediately notify Taiseil and request ratification/consent to avoid a technical breach.
- Note that the Parent Guaranty (§ 9.1) contemplates the merger and provides that the Guaranty survives, but it does not address the License Agreement's assignment restriction. The Guaranty's execution (September 15, 2026) with full knowledge of the pending merger could be argued as implied consent, but this is a weak position – § 17.2 requires "prior written consent."
- If Taiseil refuses consent, assess whether the refusal is reasonable and whether Zairask has leverage (e.g., the Chronic Failure termination, outstanding Service Credits, the data-return obligations).

---

## Issue 4: Side Letter Acceleration on Termination – Zairask Pays for Service It Did Not Receive

**Where:** Side Letter (Fee Deferral), §§ 7.1(d) and 7.2; Schedule B § 5.3(b); Agreement § 12.6(c).

**Problem:** Side Letter § 7.1(d) makes "the Agreement expires or is terminated for any reason before the Deferred Amount has been paid in full" an Acceleration Event. Upon acceleration, the entire unpaid Deferred Amount (the full Q4 2026 Subscription Fees of $187,500, per Amendment No. 1 Exhibit 1 § A.4(b)) becomes immediately due.

The offset in § 7.2 applies only to "any refund of prepaid Fees owed by Taiseil to Customer under Section 12.6(c) of the Agreement in respect of the fourth calendar quarter of 2026." But the Q4 2026 fees were *deferred*, not *paid*. They were never prepaid. Therefore, there is no "prepaid Fee" to refund, and the offset is zero.

Meanwhile, Schedule B § 5.3(b) provides that upon termination for Chronic Failure, "no early termination fee, cancellation charge, or other payment for the remainder of the Initial Term or any Renewal Term will be payable by Customer." This protects Zairask from paying for the *remainder of the term*, but the Side Letter's acceleration mechanism operates independently and captures the already-invoiced (but deferred) Q4 amount.

**Why it matters:** Zairask would owe $187,500 for Q4 2026 subscription fees even though:
- The Platform was terminated for Taiseil's own Chronic Failure (three consecutive months of missed SLAs);
- Zairask received degraded or no service for a portion of that quarter; and
- Schedule B § 5.3(b) expressly eliminates early-termination payments.

The Parent Guaranty (§ 2.1) backs this accelerated amount, exposing Zairask Holdings to a $187,500+ obligation.

**Recommended fix:**
- Assert that Side Letter § 7.1(d) should not operate where the termination is *for Taiseil's breach*. The Side Letter is silent on this distinction, but the principle that a party should not profit from its own breach (and that acceleration should not convert a terminated-for-cause scenario into a full-payment obligation) supports Zairask's position.
- Argue that Schedule B § 5.3(b) ("no…other payment for the remainder of the Initial Term") overrides the Side Letter's acceleration to the extent it would require payment for the post-termination portion of Q4 2026. The order of precedence (§ 17.8) puts the Agreement body (and its Schedules) above SOWs but does not expressly rank the Side Letter. However, the Side Letter itself (§ 8.3) states that "except as expressly set out in this Letter Agreement, the Agreement remains unchanged and in full force and effect," and § 8.1 confirms the Deferred Amount "remains a Subscription Fee payable under the Agreement" – subject to the Agreement's termination provisions.
- In the alternative, negotiate a release or reduction of the Deferred Amount as part of a global settlement with Taiseil (see Issue 1 – if the termination is challenged, a settlement may be the practical path).
- Ensure the final accounting requested in Notice Letter § 7.1 explicitly addresses the Q4 2026 Deferred Amount and asserts Zairask's position that it is not payable (or is payable only for the period from October 1 through the Termination Date, i.e., approximately 5/75 of the quarter).

---

## Issue 5: Parent Guaranty Is Broader Than the Side Letter Requires

**Where:** Parent Guaranty, §§ 2.1, 3.1, 11.1; Side Letter, § 1.3.

**Problem:** The Side Letter (§ 1.3) states that Taiseil's "one condition" for the deferral was the Parent Guaranty. But the Guaranty's scope (§ 2.1) is not limited to the Deferred Amount. It covers "all Fees, deferred amounts, late-payment interest, reimbursable expenses, and other sums now or in the future owing by Customer to Taiseil under or in connection with the Transaction Documents" – which includes the License Agreement, the Side Letter, and "each SOW and Order."

This is a continuing guaranty (§ 3.1) that remains in effect until the later of (a) expiry/termination of the License Agreement (including the Transition Period) and (b) indefeasible payment in full of all Guaranteed Obligations (§ 11.1).

**Why it matters:**
- Zairask Holdings is guaranteeing *all* of Zairask Cold Chain's payment obligations under the entire contract stack, not just the Q4 2026 deferral. This includes Transition Period fees (Notice Letter § 4.1 requests continued access at the pre-termination rate for 90 days – approximately $187,500 × (90/365) ≈ $46,000), any Professional Services fees for transition assistance (§ 13.3), and any amounts Taiseil invoices during the dispute period.
- The Guaranty is a guaranty of payment, not collection (§ 2.2). Taiseil need not exhaust remedies against Zairask Cold Chain first.
- The Guarantor's obligations are not affected by the Kestrelholt merger (§ 3.2(d)), so Zairask Holdings (as a subsidiary of Kestrelholt) remains fully exposed.
- The financial reporting covenants (§ 8.1) give Taiseil ongoing visibility into the combined Kestrelholt/Zairask financials for as long as the Guaranty is in effect.

**Recommended fix:**
- In any negotiation or settlement with Taiseil, seek a release or material narrowing of the Guaranty. At minimum, argue that the Guaranty should be limited to the Deferred Amount (as the Side Letter's recital suggests was the bargained-for consideration) and should be released upon resolution of the termination dispute.
- If the termination is upheld, the Guaranty's term ends under § 11.1(a) (expiry/termination of the License Agreement, including the Transition Period). Ensure the Transition Period is managed to minimize additional Guaranteed Obligations.
- Confirm that the Kestrelholt merger agreement's disclosure schedules and indemnities account for this Guaranty exposure. The Guarantor's representation in § 7.4(c) (no breach of the Merger Agreement) should be verified.

---

## Issue 6: Sensor Equipment Cellular Connectivity May Have Lapsed

**Where:** SOW No. 1, § 5.3; Agreement § 13.2–13.3 (Transition).

**Problem:** SOW § 5.3 provides that the prices for ColdTrace Gateways (Item 4) and trailer data loggers (Item 5) "include activated cellular connectivity for each device for twelve (12) months after its installation. Connectivity after that period will be provided on terms agreed in an Order."

Sensor Equipment was installed in July–August 2024 (SOW § 6.2: delivery July 12, 2024; installation complete August 9, 2024). The 12-month connectivity period therefore expired in approximately **July–August 2025**. No Order for continued cellular connectivity appears in the file.

**Why it matters:** During the 90-day Transition Period (Notice Letter § 4.1), Zairask needs the Sensor Equipment to continue reporting to the Platform so that temperature monitoring is not interrupted. If the cellular connectivity lapsed, the Gateways and trailer loggers cannot communicate with the Platform, rendering the continued-access request in the Notice Letter meaningless. Zairask would lose real-time monitoring of its facilities and in-transit product.

**Recommended fix:**
- Immediately confirm with Taiseil whether cellular connectivity is still active on all Sensor Equipment. If it has lapsed, demand reactivation as part of the Transition Period obligations under § 13.2 (continued access "on the terms of this Agreement") and § 13.3 (transition assistance).
- If Taiseil argues that connectivity is a separate paid service, assert that § 13.2 requires Taiseil to "continue to provide Customer with access to the Platform on the terms of this Agreement" – which includes the Sensor Equipment integration that is part of the Platform (Agreement § 1.15).
- As a contingency, assess whether Zairask can bridge connectivity through its own cellular provider or whether the Gateways support Wi-Fi/Ethernet fallback (SOW § 5.1, Item 4 describes "Power-over-Ethernet, with cellular failover" – the primary connection may be Ethernet, with cellular as backup; confirm this).
- Document the issue in correspondence with Taiseil to preserve the claim.

---

## Issue 7: Typo in Proof of Delivery – "201026"

**Where:** Notice Letter, Proof of Delivery section (p. 4).

**Problem:** The certifying language reads: "I certify that on November 6, **201026**, I caused the foregoing Notice of Termination…" The year "201026" is a typographical error for "2026."

**Why it matters:** While clearly a scrivener's error, Taiseil could use it to create ambiguity about the delivery date, particularly given that the notice is already 22 days past the contractual deadline (Issue 1). A challenge to the validity of the proof of delivery could delay or complicate enforcement of the termination.

**Recommended fix:**
- Have the Legal Operations Coordinator (Annika J. Fairweather) execute and deliver a corrected Proof of Delivery with the proper year, referencing the original and noting the correction.
- Obtain and retain the FedEx delivery confirmation (Tracking No. 7791 4402 8836) showing the actual delivery date, which is independent evidence of when the notice was received.
- In all subsequent correspondence, reference the notice as "dated November 6, 2026" to reinforce the correct date.

---

## Issue 8: Auto-Renewal at Taiseil's List Prices (Contingent Risk if Termination Fails)

**Where:** Agreement § 12.2 (Renewal).

**Problem:** If the Chronic Failure termination is held ineffective (Issue 1), the Agreement continues. At the end of the Initial Term (May 31, 2027), it auto-renews for successive three-year terms "at Taiseil's then-current list prices." The non-renewal notice window is 30 days starting 150 days before term end – i.e., between approximately December 2, 2026 and January 1, 2027.

**Why it matters:** "Taiseil's then-current list prices" is entirely within Taiseil's control. There is no cap, no most-favored-customer clause, and no requirement that renewal prices be consistent with the amended Schedule A rates. Taiseil could increase prices significantly at renewal. Zairask would be locked in for three years at whatever price Taiseil sets, unless it gives non-renewal notice in the narrow December 2026 – January 2027 window.

**Recommended fix:**
- If the termination is challenged or fails, calendar the non-renewal notice deadline immediately (no later than December 2, 2026, to be safe) and deliver non-renewal notice to preserve the option to walk away at the end of the Initial Term.
- In the interim, use the pending termination dispute as leverage to negotiate a price cap or most-favored-customer provision for any renewal.
- If the termination is upheld, this issue is moot, but the analysis is relevant to settlement negotiations.

---

## Issue 9: Liability Cap Limits Recovery for Product Spoilage

**Where:** Agreement § 10.3 (Cap), § 10.2(c) (Direct Damages – Product Spoilage), § 10.4 (Exclusions).

**Problem:** § 10.2(c) expressly identifies "amounts paid to third parties for the value of temperature-sensitive product spoiled or rendered unsaleable as a direct result of the failure of the Platform's temperature-alarm or excursion-notification functions" as *direct* damages (not excluded by the indirect-damages waiver in § 10.1). However, § 10.3 caps total liability at "Fees paid or payable in the 12 months preceding the claim." The § 10.4 exclusions from the cap cover only (a) indemnification obligations, (b) breach of § 8 (Security), and (c) gross negligence/willful misconduct. A service-level failure (Chronic Failure) is none of these.

With the amended fees of $750,000/year (Amendment No. 1, Exhibit 1 § A.4(b)), the cap is approximately $750,000.

**Why it matters:** The Notice Letter (§ 10.1(b)) reserves claims for "amounts paid to third parties for temperature-sensitive product spoiled or rendered unsaleable." The July 7–8 outage required quarantine of a pharmaceutical consignment pending stability review. If that product (or other product affected by the outages) is written off, Zairask's recovery is capped at $750,000 *in the aggregate* for all direct damages, not just product spoilage. This cap applies across all claims arising from the Agreement.

**Recommended fix:**
- Quantify all product-spoilage and third-party claims now. If they approach or exceed $750,000, the cap is a material limitation.
- Assess whether any of the outages could constitute gross negligence (e.g., the repeated failure of the same alarm-delivery subprocessor integration defect – June 23 and August 26 incidents, per Notice Letter § 2.3(f) – might support a gross negligence argument if Taiseil knew of the defect and failed to fix it). Gross negligence is excluded from the cap under § 10.4(c).
- In settlement negotiations, the cap is a bargaining chip: Taiseil's exposure is limited, which may incentivize a global resolution.

---

## Issue 10: NDA Non-Solicitation / Non-Use Restriction May Impair Transition

**Where:** Mutual NDA (2024), § 3.1; Agreement § 7 (Confidentiality).

**Problem:** NDA § 3.1 provides that the Recipient "will not use the Discloser's Confidential Information to develop, market, or support any product or service, or to solicit or compete for the business of any of the Discloser's customers, shippers, or consignees." The NDA's obligations continue for three years after the end of the Disclosure Period (§ 9.2). The Disclosure Period ended no later than February 5, 2025 (12 months after the NDA Effective Date, per § 1.3(a)), so NDA obligations run to approximately **February 5, 2028**.

**Why it matters:** If Zairask uses information gained from Taiseil during the evaluation period (e.g., Taiseil's architecture, pricing methodology, or implementation approach) to build an in-house solution or to negotiate with a replacement vendor, Taiseil could assert a breach of NDA § 3.1. The restriction on soliciting Taiseil's "customers, shippers, or consignees" is less relevant (Zairask is Taiseil's customer, not the other way around), but the broader non-use restriction could be argued to cover Zairask's use of Taiseil's platform knowledge in selecting and implementing a replacement.

This is a secondary concern compared to the Agreement's own confidentiality provisions (§ 7), which have a 5-year post-termination tail and are more specific. But the NDA's non-use restriction is broader in one respect: it covers information disclosed *before* the Agreement was signed (during the evaluation period), which the Agreement's § 7 does not.

**Recommended fix:**
- Ensure that the transition team's work product (vendor evaluations, RFPs, implementation plans) does not incorporate or reference Taiseil's Confidential Information as defined in the NDA (product roadmaps, system architecture, source code, pricing proposals, implementation methodologies).
- If Zairask's replacement vendor asks about Taiseil's architecture or configuration, provide only information that Zairask independently developed or that is in the Documentation (which Zairask is licensed to use under Agreement § 2.4).
- The risk is low in practice but should be flagged to the transition team.

---

## Issue 11: Amendment No. 1 – Service Level Exclusion for Pre-Commissioning Downtime at New Facilities

**Where:** Amendment No. 1, § 3.5.

**Problem:** "Until Sensor Equipment supplied or approved by Taiseil has been installed and commissioned at an Additional Facility, Section 2.4(c) of the Service Level Schedule applies to Unavailability limited to that Additional Facility that is caused by Customer's existing equipment."

This means that at the Elizabeth Port and Lehigh Valley facilities, any downtime caused by Zairask's legacy monitoring equipment (which remains in place until Taiseil's sensors are installed) is Excluded Downtime and does not count against Monthly Availability.

**Why it matters:** If Taiseil delayed installation of Sensor Equipment at the new facilities (which requires a separate SOW under § 3.5), the exclusion could persist indefinitely, effectively removing those facilities from the SLA. This would also reduce the "Monthly Subscription Fee" base for Service Credit calculations if the facilities were not fully in scope. However, since the termination notice only cites outages at the Newark facility and in-transit monitoring, this issue did not affect the Chronic Failure analysis. It remains relevant if the termination fails and the Agreement continues.

**Recommended fix:**
- Confirm whether SOWs for sensor installation at Elizabeth Port and Lehigh Valley were executed. If not, and if the Agreement continues (because the termination fails), demand that Taiseil either install the sensors or remove the facilities from the subscription (with a corresponding fee reduction).
- Document the status of sensor deployment at each facility for use in any dispute.

---

## Issue 12: Order of Precedence Creates Ambiguity for the Side Letter

**Where:** Agreement § 17.8 (Order of Precedence); Side Letter, §§ 8.1, 8.3.

**Problem:** Section 17.8 establishes the order: "signed amendments, then Agreement body, then DPA, then Service Level Schedule, then SOWs." The Side Letter is not expressly included in this hierarchy. Side Letter § 8.3 states that "except as expressly set out in this Letter Agreement, the Agreement remains unchanged and in full force and effect," and § 8.5 confirms it is a valid amendment under § 17.7. This suggests the Side Letter is a "signed amendment" and should rank at the top of the precedence order. But this is not stated explicitly.

**Why it matters:** In the conflict between Side Letter § 7.1(d) (acceleration on termination) and Schedule B § 5.3(b) (no payment for remainder of term after Chronic Failure termination), the outcome depends on which document controls. If the Side Letter is a "signed amendment," it trumps the Service Level Schedule. If it is merely a side letter with independent contractual force, the analysis is less clear.

**Recommended fix:**
- In any dispute or settlement discussion, argue that Schedule B § 5.3(b) is a specific provision governing the consequences of Chronic Failure termination, while Side Letter § 7.1(d) is a general acceleration clause. Under the principle of *generalia specialibus non derogant* (general provisions yield to specific ones), the Chronic Failure consequences should control.
- Alternatively, argue that the Side Letter's acceleration was negotiated on the assumption that the Agreement would continue (the deferral was for working-capital reasons, not in anticipation of termination), and that applying it to a termination-for-cause scenario is contrary to the parties' intent.
- Seek a clarifying amendment or side agreement if the relationship continues in any form.

---

## Summary of Recommended Next Steps (Priority Order)

| Priority | Action | Deadline / Urgency |
|---|---|---|
| 1 | Determine whether a new Chronic Failure arose in Sep–Nov 2026; if so, prepare and deliver a timely termination notice | Immediately – check Taiseil's Sep and Oct monthly reports |
| 2 | Confirm status of Kestrelholt merger; if not yet closed, obtain Taiseil's § 17.2 consent before closing | Before merger closing |
| 3 | Send corrective amendment demand re: Customer Data definition (Amendment No. 1 § 2.1) | Within 5 business days |
| 4 | Confirm Sensor Equipment cellular connectivity status; demand reactivation if lapsed | Immediately – operational risk |
| 5 | Prepare corrected Proof of Delivery (fix "201026" typo) and obtain FedEx delivery confirmation | Within 2 business days |
| 6 | Quantify product-spoilage and third-party claims; assess gross negligence theory for cap avoidance | Within 15 days |
| 7 | Calendar auto-renewal non-renewal notice deadline (Dec 2, 2026) as contingency if termination fails | Now |
| 8 | Assess settlement posture: global resolution covering termination validity, Q4 fee acceleration, Guaranty release, and data return | Within 30 days |