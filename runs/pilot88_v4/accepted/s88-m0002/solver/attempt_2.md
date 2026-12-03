# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Zairask Cold Chain Logistics, Inc. – Taiseil Software, LLC: Issue Identification Across Contract Documents

---

## 1. CRITICAL – Termination Notice Delivered Outside the Contractual Window

**Where:** `schedule_b_service_levels.md`, Section 5.2; `notice_letter_2026-11-06.md`, Section 3.2 and Proof of Delivery.

**Issue.** Schedule B § 5.2 provides that Customer "may terminate the Agreement … by written notice to Taiseil delivered within forty-five (45) days after the end of the third consecutive calendar month in which Monthly Availability was below the commitment in Section 2.1." The third consecutive month of sub-99.9% availability was August 2026, which ended August 31, 2026. Forty-five days after August 31, 2026 is **October 15, 2026**. The notice letter was delivered by FedEx Priority Overnight on **November 6, 2026** (per the Proof of Delivery, Tracking No. 7791 4402 8836). The notice is therefore **22 days late**.

**Why it matters.** Taiseil will almost certainly argue the termination is a nullity because the condition precedent in § 5.2 was not satisfied. If the termination fails, Zairask remains bound by the Agreement (including the auto-renewal at Taiseil's list prices under § 12.2) and cannot invoke the Transition Period, data-export, or refund provisions. The Side Letter deferral also continues on its original schedule rather than accelerating.

**Recommended fix.**
- Immediately prepare and send a **supplementary termination notice** under Agreement § 12.3 (material breach). The three consecutive months of chronic platform failure, the repeated outages affecting core temperature-alarm functions, and Taiseil's failure to cure despite the August 5, 2026 remediation outline and the September 17, 2026 executive call collectively constitute a material breach of § 9.2 (Platform Warranty) and § 15.2 (Service Levels). Section 12.3 requires a 30-day cure period, so the supplementary notice should (a) describe the material breach in reasonable detail, (b) state Zairask's intention to terminate if not cured within 30 days, and (c) be delivered well before the 30-day period expires to preserve the right.
- Alternatively, or in addition, send a **waiver request** to Taiseil asking it to confirm in writing that it will not rely on the missed § 5.2 deadline and will treat the November 6 notice as effective. Given the strength of Zairask's factual record (Taiseil's own monthly reports concede the misses), Taiseil may prefer to avoid litigation and agree.
- Preserve all evidence of the repeated escalations (July 22 service review minutes, August 5 remediation outline, September 3 CIO letter, September 17 call) to support the material-breach theory and to demonstrate that Taiseil was on notice well before the § 5.2 deadline, which may support an equitable waiver or estoppel argument.

---

## 2. CRITICAL – Amendment No. 1 Gutted the "Customer Data" Definition

**Where:** `amendment_no_1.md`, Section 2.1 (replacing Agreement § 1.6); `software_license_agreement.md`, § 17.8 (Order of Precedence).

**Issue.** The original Agreement § 1.6 defined "Customer Data" broadly to include: (a) temperature, humidity, light, shock, and other environmental telemetry; (b) GPS, geofence, route, and dwell-time data; (c) inventory, lot, batch, expiry, and slotting records; (d) shipper, consignee, carrier, and supplier records; (e) excursion, alarm, and corrective-action records; (f) compliance, audit, and chain-of-custody reports; and (g) Personal Data.

Amendment No. 1 § 2.1 replaced that definition with:

> "Customer Data" means **only Personal Data** that is submitted, uploaded, transmitted, or otherwise made available to the Platform …

The word "only" is unambiguous. Because § 17.8 gives signed amendments first priority over the Agreement body and the DPA, this narrowed definition controls.

**Why it matters.** The consequences cascade through the entire contract:

| Provision | Original Scope | Effect of Narrowed Definition |
|---|---|---|
| § 6.2 (Customer ownership) | All Customer Data | Zairask no longer has a contractual ownership right in its own telemetry, GPS, inventory, and compliance data |
| § 8 (Security obligations) | All Customer Data | Taiseil's encryption, access-control, backup, incident-response, and subprocessor obligations apply **only to Personal Data** |
| § 10.4(b) (Liability carve-out) | Breach of § 8 | The uncapped-liability carve-out for security breaches now covers only Personal Data; a breach exposing Zairask's operational data is subject to the 12-month-fee cap in § 10.3 |
| § 13 (Transition / data return) | All Customer Data | Taiseil's obligation to export, return, and delete applies only to Personal Data; Zairask has no contractual right to retrieve its temperature history, audit trails, or compliance records under § 13 |
| DPA § 6 (Subprocessors) | Personal Data | Unchanged (DPA always dealt with Personal Data), but the Agreement-level subprocessor protections in § 8.7 no longer extend to operational data |

For a cold-chain logistics company whose entire business depends on the integrity and availability of temperature telemetry, GPS tracking, and 21 C.F.R. Part 11 audit trails, this is an existential gap.

**Recommended fix.**
- Treat this as a **material drafting error** (the Amendment's own Recital C states the purpose was to "harmonize" terminology between the Agreement and the DPA, not to eliminate categories of data).
- Send Taiseil a **written notice of dispute** under Agreement § 5.4 / § 16.1, asserting that the amended § 1.6 is inconsistent with the parties' intent and with the commercial purpose of the Agreement, and requesting that Taiseil execute a **corrective amendment** restoring the original definition (or a definition that at minimum includes all data listed in the original § 1.6(a)–(f) in addition to Personal Data).
- If Taiseil refuses, preserve the argument that the amendment is **void for contradicting the Agreement's core purpose** (Recital B: the Platform is for "real-time temperature and environmental monitoring") or that it was procured by **mistake**. Under New York law, a mutual mistake as to a material term can render a provision unenforceable.
- In the interim, include in the transition demands (see the notice letter, § 5) an express request for export of **all data** (not just "Customer Data" as now defined), citing Zairask's ownership under general principles and the SOW deliverables provisions.

---

## 3. HIGH – Side Letter Acceleration and Parent Guaranty Exposure

**Where:** `side_letter_fee_deferral.md`, §§ 7.1(d), 7.2; `parent_guaranty.md`, §§ 2.1, 3.1, 11.1.

**Issue.** Side Letter § 7.1(d) makes "the Agreement expires or is terminated for any reason before the Deferred Amount has been paid in full" an Acceleration Event. Section 7.2 provides that upon such an event, "the entire unpaid balance becomes due and payable on the effective date of expiry or termination," reduced by "any refund of prepaid Fees owed by Taiseil to Customer under Section 12.6(c) … in respect of the fourth calendar quarter of 2026, to the extent Customer has not paid the corresponding portion of the Deferred Amount."

The Deferred Amount is the full Q4 2026 Subscription Fee: **$187,500** (per Amendment No. 1, Exhibit 1, § A.4(b)). If the termination is effective November 6, 2026, the post-termination portion of Q4 (November 7 – December 31 = 55 of 92 days) is approximately **$112,912**. The net accelerated amount would be roughly **$74,588**, plus interest under § 5.5 from the acceleration date.

The Parent Guaranty (§ 2.1) covers "all Fees, deferred amounts, late-payment interest, reimbursable expenses, and other sums now or in the future owing by Customer to Taiseil under or in connection with the Transaction Documents, including all amounts deferred under the Side Letter." It is a continuing, absolute, unconditional guaranty of payment (not collection), and Zairask Holdings must pay within 10 Business Days of a Payment Demand (§ 2.3).

**Why it matters.**
- Zairask Holdings (now or soon a subsidiary of Kestrelholt Logistics Partners) has a **guaranteed, accelerated payment obligation** of approximately $74,588 (plus interest and any enforcement costs under Guaranty § 2.5) if Taiseil makes a Payment Demand.
- The Guaranty § 3.2(a) provides that the obligation is not affected by "any amendment, modification, supplement, extension, renewal, or waiver of any term of any Transaction Document." So even if the Customer Data definition issue is resolved, the guaranty stands.
- Guaranty § 9.1 confirms the obligation survives the Kestrelholt Merger.
- If the termination is **invalid** (see Issue 1), the Acceleration Event under § 7.1(d) has not occurred, and the Side Letter continues on its original repayment schedule (January 29, February 26, March 31, 2027).

**Recommended fix.**
- **If the termination is upheld or Taiseil waives the deadline issue:** Negotiate with Taiseil to (a) confirm the net accelerated amount in writing, (b) agree that the Parent Guaranty is satisfied upon payment of that net amount, and (c) obtain a written release or partial release of the Guaranty. Given the relatively modest amount (~$75K), a clean pay-and-release is the most practical path.
- **If the termination is challenged:** The Side Letter remains in effect on its original terms. Ensure that Zairask's first Repayment Installment (due January 29, 2027) is paid on time to avoid triggering § 7.1(a) (payment default) and a separate Acceleration Event.
- In either scenario, notify Zairask Holdings' CFO and the Kestrelholt deal team of the contingent exposure so it can be reflected in post-closing financial reporting and any Kestrelholt representations.

---

## 4. MEDIUM – Sensor Cellular Connectivity May Have Expired

**Where:** `sow_1_newark_sensor_integration.md`, Section 5.3.

**Issue.** SOW 1 § 5.3 states: "The prices for Items 4 [ColdTrace GW-4 Gateways] and 5 [ColdTrace TL-500 trailer data loggers] include activated cellular connectivity for each device for twelve (12) months after its installation. Connectivity after that period will be provided on terms agreed in an Order."

Installation was completed and D-3 delivered by **August 9, 2024** (per the Target Schedule, § 6.2). Twelve months from that date is **August 9, 2025**. There is no Order in the file extending cellular connectivity.

**Why it matters.**
- If connectivity lapsed in August 2025, the Gateways and trailer data loggers at Newark (and potentially the Additional Facilities if they used the same model) may be unable to transmit telemetry to the Platform. This could be a contributing factor to some of the June–August 2026 outages (e.g., the June 9 telemetry ingestion failure, Ticket CT-2026-04418).
- Post-termination, when Zairask reconfigures the Sensor Equipment for the successor platform (notice letter § 5.3(b)), the devices will need active connectivity. If the cellular SIMs have been deprovisioned by Taiseil, Zairask may need to purchase new connectivity or replace the hardware.
- The Sensor Equipment title passed to Zairask on delivery (Agreement § 3.6; SOW § 5.4), so Zairask owns the hardware. But the cellular service was a Taiseil-provided component.

**Recommended fix.**
- Immediately confirm with Zairask's operations team whether the sensors are currently transmitting. If not, determine whether the cause is expired connectivity or a Platform-side issue.
- In the transition demands (notice letter § 5.3(b)), expressly request that Taiseil provide the **cellular account details, SIM identifiers, and any carrier agreements** needed for Zairask to maintain or transfer connectivity, and that Taiseil not deprovision the SIMs before the end of the Transition Period.
- If connectivity has already lapsed, assess whether Taiseil's failure to maintain it (or to notify Zairask of the expiration) constitutes a breach of the Platform warranty (§ 9.2(a): "the Platform will perform materially in accordance with the Documentation") or the Services warranty (§ 9.3), and add it to the list of claims reserved in the notice letter.

---

## 5. MEDIUM – Typo in Proof of Delivery

**Where:** `notice_letter_2026-11-06.md`, Proof of Delivery, first line.

**Issue.** The proof of delivery states: "I certify that on **November 6, 201026**, I caused the foregoing Notice of Termination …" The year "201026" is a typographical error for "2026."

**Why it matters.** While obviously a scrivener's error, Taiseil could exploit the ambiguity to argue that the proof of delivery is defective or that the actual delivery date is unclear. Given that the delivery date is already 22 days past the § 5.2 deadline (Issue 1), any argument that casts doubt on when the notice was received is harmful.

**Recommended fix.**
- Prepare and send a **corrected proof of delivery** (or a supplemental certification) with the date corrected to "November 6, 2026," signed by the same Legal Operations Coordinator. Attach the original FedEx delivery confirmation (Tracking No. 7791 4402 8836) showing the actual delivery timestamp.
- If the supplementary termination notice under § 12.3 (recommended in Issue 1) is sent, ensure its proof of delivery is flawless.

---

## 6. MEDIUM – Service Credit for August 2026 and Interaction with the Deferral

**Where:** `notice_letter_2026-11-06.md`, § 7.2; `side_letter_fee_deferral.md`, § 3.7; `software_license_agreement.md`, § 5.8.

**Issue.** The notice letter states that "The Service Credit for August 2026 remains outstanding" (§ 2.2) and demands its refund within 30 days (§ 7.2), citing § 5.8 ("if no further invoice will be issued, refunded to Customer within thirty (30) days"). However, Side Letter § 3.7 provides: "Taiseil will not apply any Service Credit against the Deferred Amount or any Repayment Installment unless Customer so directs in writing. Absent that direction, Service Credits will be applied against the next Subscription Fee invoice that is not subject to deferral under this Letter Agreement."

If the termination is effective, there is no "next Subscription Fee invoice that is not subject to deferral" (the only remaining invoice would be for continued access under § 13.2). The § 5.8 refund mechanism should therefore apply. But Taiseil may argue that because the Side Letter is still technically in effect (if the termination is challenged), the Service Credit should be held in abeyance.

**Why it matters.** The August 2026 Service Credit is 10% of the Monthly Subscription Fee (Schedule B § 4.1, for availability between 99.5% and 99.9%). The Monthly Subscription Fee post-Amendment is $187,500 ÷ 3 = $62,500. The credit is therefore **$6,250**. Additionally, the Alarm Delivery Service Credit (§ 4.2) may apply if the Alarm Delivery Service was Unavailable for more than 30 minutes cumulatively in August (the August 26 incident alone was 45 minutes), adding another **$6,250**. Total potential August credits: up to **$12,500** (subject to the 60% monthly cap in § 4.4, which is $37,500, so the cap is not binding here).

**Recommended fix.**
- In the final statement of account demand (notice letter § 7.1(b)), specifically itemize the August 2026 Service Credit calculation, including both the availability credit and the Alarm Delivery Service credit, with reference to the specific incidents (Ticket CT-2026-05520 for the 45-minute alarm failure).
- Make clear in writing that Zairask does **not** direct application of the credit against the Deferred Amount, and that it demands cash refund under § 5.8.
- If Taiseil withholds the credit pending resolution of the termination dispute, treat it as a disputed amount under § 5.4 and preserve the claim.

---

## 7. MEDIUM – Auto-Renewal at Taiseil's List Prices (Contingent Risk)

**Where:** `software_license_agreement.md`, Section 12.2.

**Issue.** If the termination is held invalid (see Issue 1), the Agreement continues. The Initial Term ends May 31, 2027. Section 12.2 provides for automatic renewal for successive three-year terms "at Taiseil's then-current list prices" unless either Party gives non-renewal notice during the 30-day window commencing 150 days before the end of the term. For the Initial Term ending May 31, 2027, the non-renewal notice window is **December 1, 2026 through December 31, 2026**.

**Why it matters.** If Zairask is still in the Agreement after the termination dispute is resolved (or if Taiseil successfully challenges the termination), Zairask must decide by December 31, 2026 whether to give non-renewal notice. If it does not, it locks into another three-year term at whatever prices Taiseil publishes, with no cap.

**Recommended fix.**
- **Calendar the December 1–31, 2026 window immediately.** Even if Zairask believes the termination is effective, send a **protective non-renewal notice** before December 31, 2026, expressly stating that it is given "in the alternative" and "without prejudice to Zairask's position that the Agreement was terminated effective November 6, 2026." This costs nothing and preserves the option to walk away at the end of the Initial Term if the termination is overturned.
- The non-renewal notice should be delivered in strict compliance with § 17.3 (overnight courier + email copy) to the address specified there.

---

## 8. LOW – Parent Guaranty: Post-Merger Notice Obligation

**Where:** `parent_guaranty.md`, Section 8.3(a); Recital C.

**Issue.** Guaranty § 8.3 requires the Guarantor to notify Taiseil in writing within five (5) Business Days after "the consummation of the Merger." The Merger Agreement is dated August 27, 2026, and the Guaranty is dated September 15, 2026. The file does not include evidence that the Merger has closed or that the § 8.3(a) notice has been sent.

**Why it matters.** Failure to give timely notice of the Merger closing is a technical default under the Guaranty. While unlikely to be material (Taiseil already knew of the Merger from Recital C), it could be raised as leverage in any dispute about the Guaranty's enforcement.

**Recommended fix.**
- Confirm with Zairask Holdings whether the Kestrelholt Merger has closed. If it has, verify that the § 8.3(a) notice was sent within 5 Business Days of closing. If not, send it immediately with a brief explanation.
- If the Merger has not yet closed, calendar the obligation for the closing date.

---

## 9. LOW – NDA Disclosure Period Has Expired; Confirm No Residual Restrictions on Successor Evaluation

**Where:** `mutual_nda_2024.md`, Sections 1.3, 8.4, 9.2.

**Issue.** The NDA's Disclosure Period ended on the earlier of 12 months after February 5, 2024 (i.e., February 5, 2025) or written notice ending discussions. Since the definitive Agreement was signed in June 2024, the Disclosure Period most likely expired **February 5, 2025**. The confidentiality obligations continue for 3 years after that, i.e., until **February 5, 2028** (§ 9.2).

Section 8.4 expressly states: "Taiseil acknowledges that Zairask may evaluate other monitoring and warehouse management providers."

**Why it matters.** Zairask is now selecting a successor platform. The NDA does not restrict this. However, Zairask must ensure that in evaluating and onboarding a successor, it does not disclose Taiseil's Confidential Information (e.g., Platform architecture, API specifications, security documentation) to the successor or its vendors. The NDA obligations remain in force until February 5, 2028.

**Recommended fix.**
- Brief the Zairask team involved in successor selection on the NDA's continuing confidentiality obligations.
- When sharing interface specifications or integration details with the successor provider (as contemplated in notice letter § 5.3(d)), ensure that any Taiseil proprietary information is either (a) independently documented by Zairask, or (b) shared under a confidentiality agreement with the successor that is at least as protective as the NDA.
- No action needed regarding the NDA itself; it will expire in early 2028.

---

## 10. LOW – Office Lease: After-Hours HVAC for the NOC

**Where:** `office_lease_secaucus.md`, Sections 7.1, 8.1(a), 8.2, 8.4.

**Issue.** The lease permits a "network operations and monitoring room" (§ 7.1) and allows Tenant to install supplemental HVAC for that room (§ 8.4). However, Building HVAC is provided only during "Building Hours" (business days 7:00 a.m.–7:00 p.m., Saturdays 8:00 a.m.–1:00 p.m.) (§ 8.1(a)). After-hours HVAC is at Tenant's cost: $65.00/hour per floor zone (§ 8.2).

**Why it matters.** A cold-chain logistics company's NOC must operate 24/7 to monitor temperature alarms. If the supplemental HVAC unit installed under § 8.4 is not functioning or was not installed, the NOC may be uncomfortable or non-compliant with occupancy standards during after-hours periods, potentially affecting Zairask's ability to staff 24/7 monitoring during the Transition Period.

**Recommended fix.**
- Confirm with Zairask's facilities team that the supplemental HVAC unit for the NOC is installed and operational.
- If it is not, assess whether the after-hours HVAC cost ($65/hour × 17 hours/day × 365 days ≈ $403K/year) is budgeted, or whether the unit can be installed as a minor alteration under § 9.1 (cosmetic alterations under $50K require only 10 days' notice).
- This is a minor operational item but worth confirming during the Transition Period when 24/7 monitoring is critical.

---

## Summary of Recommended Next Steps (Priority Order)

| # | Action | Deadline / Timing |
|---|---|---|
| 1 | Send supplementary termination notice under Agreement § 12.3 (material breach), with 30-day cure period | Immediately |
| 2 | Send protective non-renewal notice under § 12.2 (in the alternative) | Before December 31, 2026 |
| 3 | Send corrected proof of delivery for the November 6 notice | Immediately |
| 4 | Demand corrective amendment of § 1.6 (Customer Data definition) | Within 10 business days |
| 5 | Confirm sensor cellular connectivity status; add to transition demands | Within 5 business days |
| 6 | Itemize August 2026 Service Credits in final statement of account demand | With the § 7.1 demand (15 business days from notice) |
| 7 | Confirm Kestrelholt Merger closing status; send Guaranty § 8.3(a) notice if required | Within 5 Business Days of closing |
| 8 | Brief successor-selection team on NDA confidentiality obligations | Before engaging successor |
| 9 | Confirm NOC supplemental HVAC is operational | Before Transition Period begins |
| 10 | Notify Zairask Holdings / Kestrelholt of contingent Guaranty exposure (~$75K) | Immediately |