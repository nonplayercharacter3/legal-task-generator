# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Nogon Orthopedics, Inc. – Peipart Surgical Systems License: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all eight documents in the matter folder. The most urgent issue is that Nogon's termination notice of October 9, 2026 appears to fall six days outside the 30-day window prescribed by the Service Level Schedule, which may render the termination ineffective. A second critical issue is the extremely broad non-compete in the Order Form, which restricts Nogon from using any surgical planning software worldwide for 24 months after the Subscription Term ends, with no carve-out for termination for Licensor's breach. Below are all issues identified, in order of priority.

---

## Issue 1 – Termination Notice Likely Time-Barred (CRITICAL)

**Where:** Service Level Schedule §5.2; Termination Notice Letter §§1.2, 3.1, 4.1; Agreement §16.7

**Facts:** SLA §5.2 provides that Licensee may terminate for Chronic SLA Failure "by written notice to Licensor given within thirty (30) days after delivery of the Monthly Service Report showing the third consecutive failure." The August 2026 Monthly Service Report (showing the third consecutive monthly availability below 99.5%) was delivered to Nogon on September 3, 2026 (Termination Notice §3.1). Thirty calendar days after September 3 is **October 3, 2026**. The termination notice is dated and sent on **October 9, 2026** (Termination Notice letterhead and delivery line). Under Agreement §1.3(f), "days" means calendar days. Under §16.7(c), the e-mail notice was effective when sent on October 9.

**Why it matters:** If the termination is time-barred, Order Form No. 1 continues in effect for the balance of the 60-month Initial Term (through January 31, 2031). Because SLA §5.4 makes service credits and the §5.2 termination right the "sole and exclusive remedies" for Service Level failures, and Agreement §12.3 expressly excludes SLA failures from the material-breach termination right, Nogon would have no contractual exit and would be limited to the modest service credits (10% of Monthly Fees per failed month) for the remainder of the term. The non-compete (Issue 2) would also continue to apply for the full term plus 24 months.

**Recommended fix:**

1. **Immediately** contact Peipart's General Counsel to raise the timing discrepancy and seek written confirmation that Peipart accepts the termination as effective October 9, 2026, or agrees to a short extension of the window. Frame it practically: Peipart has not disputed the Monthly Service Reports or the underlying failures, and its own reports triggered the termination right.
2. If Peipart resists, evaluate a **fallback termination under Agreement §12.3** based on Peipart's separate breaches of SLA §7.3 (failure to deliver final root cause analyses for three Severity 1 incidents) and §7.4 (failure to deliver a remediation plan after two consecutive failed months). These reporting/analysis obligations are arguably not "Service Levels" (defined in Agreement §1.1 as "availability, support response and other performance commitments") and may not be covered by the §12.3 carve-out. If viable, Nogon would need to send a formal cure notice identifying those breaches and wait 30 days before terminating.
3. In parallel, assess whether the **August 19, 2026 Update deployment** (which caused a 4-hour-5-minute full platform outage, per Termination Notice Annex A.3) constitutes a breach of Agreement §2.4 ("Licensor shall not deploy any Update that materially reduces the functionality of a module"). If so, this is an independent material breach not subject to the SLA sole-remedy clause, supporting a §12.3 termination after cure notice.
4. Document everything. The termination notice already reserves all rights (§12.1–12.2), which is helpful, but avoid any communication that could be construed as affirming the Order Form.

---

## Issue 2 – Launch Partner Commitment / Non-Compete (CRITICAL)

**Where:** Order Form No. 1 §6.1

**Text:** "In consideration of the launch pricing set out in Section 3.5, during the Subscription Term and for twenty-four (24) months thereafter, Licensee shall not, and shall cause its Affiliates not to, directly or indirectly use, license, procure, develop or commercialize, or engage or assist any third party to develop or commercialize, any surgical planning, navigation or robotic-guidance software for any orthopedic procedure anywhere in the world, other than the Software licensed from Licensor."

**Why it matters:**

- **Scope is extraordinarily broad.** It covers *any* orthopedic procedure (not just knee and hip), *anywhere in the world*, and extends to software Nogon might *develop in-house* or *procure from a competitor*. It also binds Affiliates.
- **Duration.** If the termination is effective October 9, 2026, the 24-month tail runs to approximately October 9, 2028. If the termination fails, the Subscription Term runs to January 31, 2031, and the tail extends to January 31, 2033.
- **No carve-out for Licensor breach.** The clause does not provide that the restriction falls away if the Subscription Term ends due to Licensor's material breach or Chronic SLA Failure.
- **Transition is blocked.** Nogon's entire purpose in terminating is to move to another surgical planning solution. The non-compete prevents Nogon from onboarding a replacement vendor for up to 24 months post-termination, which is longer than the 90-day Transition Period.
- **Consideration argument.** The restriction was given "in consideration of the launch pricing." If Peipart is in chronic breach, one could argue the consideration has failed or that enforcing the non-compete against a party that Peipart has effectively abandoned would be unconscionable. However, this is a fact-intensive equitable argument and not a clean contractual right.

**Recommended fix:**

1. In negotiations with Peipart (whether to resolve the timing issue or otherwise), **make release of the non-compete a condition of Nogon's acceptance of the termination.** Nogon should propose that, in exchange for Peipart's acceptance of the October 9 termination date, Peipart releases Order Form §6.1 in its entirety or limits it to the specific Knee and Hip Planning Modules (not "any orthopedic procedure") and to a period no longer than the Transition Period.
2. If Peipart refuses to release the clause, evaluate whether a court in New York (the governing law and venue under Agreement §16.1–16.2) would enforce a 24-month worldwide non-compete against an implant manufacturer as reasonable, particularly where the licensor is in chronic breach. New York courts enforce non-competes in the commercial context but scrutinize scope and duration. The "any orthopedic procedure anywhere in the world" language is vulnerable.
3. In the interim, Nogon should **not** take any visible step to procure or evaluate alternative surgical planning software until the clause's status is resolved, to avoid giving Peipart a breach claim.

---

## Issue 3 – "Planned Case" Definition Conflict (HIGH)

**Where:** Agreement §1.1 (definition of "Planned Case"); Order Form No. 1 §3.1; Amendment No. 1 §4.1; Agreement §16.4 (Order of Precedence)

**Facts:**

- Agreement §1.1 defines "Planned Case" as "each patient case file created in the Software by or for Licensee."
- Order Form §3.1 states: "Per-Case Fee of $210 per Planned Case **(each knee arthroplasty procedure actually performed using a surgical plan generated by the Software)**." The parenthetical narrows the fee trigger to procedures *actually performed*.
- Amendment §4.1 states: "For each Planned Case in the Hip Planning Module, Licensee shall pay a Per-Case Fee of $235." No parenthetical narrowing is included.
- Agreement §16.4 provides the order of precedence: Agreement first, then SLA, then Order Form.

**Why it matters:** Under the order of precedence, the Agreement's broader definition controls. This means Nogon potentially owes Per-Case Fees for *every case file created*, including cases where the procedure was cancelled, the patient was lost to follow-up, or the surgeon abandoned the plan. For the Hip Module, there is no textual narrowing at all. During the Transition Period, Nogon will still be creating case files for scheduled procedures, and any files created for procedures that ultimately do not go ahead would still be billable under the Agreement definition.

**Recommended fix:**

1. In the final reconciliation (Termination Notice §7.4), **dispute any Per-Case Fee invoices that include case files for procedures not actually performed**, citing the Order Form §3.1 parenthetical as the parties' agreed commercial understanding of the fee trigger.
2. If the issue is material (i.e., Peipart bills on the broader definition), raise it in the escalation process under Agreement §16.3 and, if necessary, in any negotiation regarding the termination timing or non-compete release.
3. For the Transition Period, instruct the billing team to review each monthly case report (required by Agreement §6.2) and flag any case files where no corresponding procedure was performed.

---

## Issue 4 – Service Credits Not Yet Paid (HIGH)

**Where:** SLA §§5.1, 5.3; Termination Notice §7.1

**Facts:** The Monthly Service Reports for June, July, and August 2026 each record an availability below the 99.5% commitment (98.62%, 98.91%, 98.37% respectively). Each falls in the "Less than 99.00% but at least 98.00%" band, triggering a 10% service credit of Monthly Fees for that month. Additional 2% credits may apply for each Severity 1 Incident where Response or Resolution targets were missed. The termination notice confirms Nogon has not received credit notes or invoice adjustments.

**Why it matters:** SLA §5.3 requires that if no further invoice is large enough to absorb the credit, Peipart shall "pay the unapplied amount to Licensee within thirty (30) days after delivery of the relevant Monthly Service Report or the effective date of expiration or termination of the Order Form, whichever is later." Because the Order Form is being terminated, the 30-day clock runs from the later of (a) the report delivery dates (July 2, August 4, September 3) or (b) the termination effective date (October 9). The latest trigger is October 9, so Peipart has until **November 8, 2026** to pay the unapplied credits.

**Recommended fix:**

1. Track the November 8 deadline. If Peipart has not paid or credited the amounts by then, issue a formal demand and, if necessary, a **Guaranty Demand** under Parent Guaranty §2.3 (Peipart Holdings must pay within 10 Business Days of a demand).
2. Calculate the exact credit amounts now using the Monthly Fees formula (1/12 of the applicable annual platform fee + Per-Case Fees invoiced that month) so Nogon is prepared to verify Peipart's math.
3. Include the service credit amounts in the final reconciliation requested in Termination Notice §7.4.

---

## Issue 5 – Root Cause Analyses Not Delivered (HIGH)

**Where:** SLA §7.3; Termination Notice Annex A.4

**Facts:** SLA §7.3 requires, for each Severity 1 Incident, (a) a preliminary RCA within 3 Business Days after Resolution and (b) a final written RCA within 10 Business Days after Resolution. Three incidents were clearly Severity 1 (full platform outages or total authentication failure): June 11, August 19, and August 27, 2026. As of the termination notice date (October 9), Peipart has provided only a *preliminary* analysis for June 11. No final RCA has been delivered for any of the three, and no preliminary or final RCA has been delivered for August 19 or August 27.

The August 19 incident was resolved by August 20 (the rollback recurrence ended). Ten Business Days after August 20 would be approximately September 3. The August 27 incident was resolved the same day. Ten Business Days after August 27 would be approximately September 10. Both deadlines have passed.

**Why it matters:** Beyond the immediate operational concern (Nogon cannot assess whether the root causes have been fixed during the Transition Period), the failure to deliver RCAs is a **separate contractual breach** that may support an alternative termination under Agreement §12.3 if the RCAs are not characterized as "Service Levels" (see Issue 1, fallback strategy). It also undermines Peipart's ability to demonstrate that the Transition Period will be stable.

**Recommended fix:**

1. Demand final RCAs for all three incidents immediately, with a specific deadline (e.g., 5 Business Days). Make clear that continued failure is a breach of SLA §7.3.
2. Preserve this breach as part of the record for the fallback §12.3 termination argument (Issue 1).
3. Use the RCAs to assess whether the Transition Period is likely to be stable or whether Nogon should accelerate its migration timeline.

---

## Issue 6 – Remediation Plan Not Delivered (HIGH)

**Where:** SLA §7.4

**Facts:** SLA §7.4 requires that if Monthly Availability falls below the commitment in any two Measurement Months within a rolling six-month period, Licensor shall deliver a written remediation plan within 15 Business Days after delivery of the report showing the second failure. June 2026 was the first failure; July 2026 was the second. The July report was delivered August 4, 2026. Fifteen Business Days after August 4 is approximately **August 25, 2026**. There is no evidence in the file that a remediation plan was delivered.

**Why it matters:** Same as Issue 5 – this is a separate breach that supports the fallback termination argument and raises concerns about whether Peipart has taken meaningful steps to fix the underlying problems during the Transition Period.

**Recommended fix:**

1. Demand the remediation plan immediately.
2. Include in the record for the fallback §12.3 argument.
3. At the transition planning call (Termination Notice §5.4), require Peipart to present its remediation plan and confirm that the fixes are in place before the Transition Period begins in earnest.

---

## Issue 7 – Insurance: Claims-Made Policies and Extended Reporting Period (MEDIUM)

**Where:** Agreement §§14.1, 14.3; Certificate of Insurance §§5.2, 5.3, 8.5

**Facts:** The Technology E&O and Cyber Liability policies are written on a **claims-made** basis (Certificate §§5.2, 5.3). Agreement §14.3 requires that for claims-made policies, Licensor "shall maintain that coverage, or purchase an extended reporting period, for at least two (2) years after expiration or termination of this Agreement." The certificate notes that each policy includes an optional extended reporting period of up to 36 months (Certificate §8.5). The current policy period ends **January 1, 2027**.

**Why it matters:** If the Transition Period ends January 7, 2027, the current policies will have expired six days earlier. More critically, any claim made after January 1, 2027 (e.g., a data breach discovered in 2027 relating to processing that occurred in 2026) will not be covered unless Peipart has purchased the extended reporting period or renewed the policies. Given the chronic reliability issues and the data involved (PHI, Implant Templates), a late-discovered security incident is a realistic risk.

**Recommended fix:**

1. Request written confirmation from Peipart (or its broker, Halverson Crane) that the extended reporting period has been purchased or that the claims-made policies have been renewed, covering at least two years from the end of the Transition Period (i.e., through at least January 7, 2029).
2. Include this as a specific item in the transition planning call agenda (Termination Notice §5.4).
3. If Peipart has not secured the extended reporting period, treat this as a breach of Agreement §14.3 and raise it in the escalation process.

---

## Issue 8 – Insurance Policy Period Gap (MEDIUM)

**Where:** Certificate of Insurance §5 (all policies); Termination Notice §5.1

**Facts:** All policies listed in the certificate expire **January 1, 2027**. The Transition Period runs through **January 7, 2027**. For those six days, if any covered event occurs (e.g., a bodily injury claim at a Site, a data breach), there may be no active policy in force.

**Why it matters:** Although the gap is short, it creates a coverage hole during a period when Peipart is still hosting Licensee Data and providing access at eight Sites. A security incident or on-site injury during those six days could fall outside the policy period.

**Recommended fix:**

1. Confirm with Peipart that the policies have been renewed effective January 1, 2027, or that a short-term extension is in place to cover the Transition Period gap.
2. Request the renewal certificate under Agreement §14.2 (which requires delivery "upon each renewal of the policies").

---

## Issue 9 – Platform Subscription Fee Refund (MEDIUM)

**Where:** SLA §5.2; Agreement §12.6(c); Termination Notice §7.2

**Facts:** Nogon prepaid the $48,000 annual platform fee for the contract year beginning February 1, 2026, plus the prorated $12,000 Hip Module increase from July 1, 2026 (Amendment §4.2). SLA §5.2 provides that on termination for Chronic SLA Failure, "Licensor shall refund any Fees prepaid for the period after the effective date of termination." The Termination Notice requests a refund for the period after the end of the Transition Period (January 7, 2027), which is the correct approach because Nogon is paying Fees during the Transition Period under Agreement §12.7.

The refundable period is January 8–31, 2027 (24 days). Approximate refund: ($48,000 + $12,000) × 24/365 ≈ **$3,945**.

**Why it matters:** The dollar amount is modest, but the principle matters. If Peipart disputes the refund (e.g., by arguing the termination is time-barred and the Order Form continues), this becomes part of the broader dispute. Also, the refund right under SLA §5.2 is independent of Agreement §12.6(c), which lists specific termination triggers that do not include Chronic SLA Failure – so if there is any ambiguity, the SLA's express refund language controls.

**Recommended fix:**

1. Include the refund calculation in the final reconciliation statement requested under Termination Notice §7.4.
2. If Peipart disputes, the refund is a "Guaranteed Obligation" under Parent Guaranty §2.1(c) ("refund prepaid Fees"), enforceable via Guaranty Demand.

---

## Issue 10 – TEO Policy: Defense Costs Erode Limits (MEDIUM)

**Where:** Certificate of Insurance §5.2; Agreement §14.1(b)

**Facts:** The Technology E&O policy provides: "Defense Costs: In addition to limits for the first $1,000,000 of defense costs; thereafter within limits." This means that once defense costs exceed $1 million, they begin to erode the $5 million per-claim/aggregate limit available for actual damages.

**Why it matters:** In a complex IP infringement defense or a major data breach involving PHI, defense costs can easily exceed $1 million. In that scenario, the effective coverage for damages to Nogon (as indemnitee under Agreement §11.1) would be reduced dollar-for-dollar by the excess defense spend. The Agreement requires $5 million in TEO coverage (§14.1(b)), but the structure of the policy means the *available* coverage for damages may be significantly less than $5 million in a serious case.

**Recommended fix:**

1. Note this for the file. It does not require immediate action but is relevant if a claim arises.
2. If the relationship with Peipart continues (e.g., during the Transition Period or if the termination is disputed), consider requesting at the next renewal that the policy be structured with defense costs fully outside limits, or that the limit be increased to compensate.
3. The Parent Guaranty (Peipart Holdings) provides a backstop for indemnification obligations, which are Excluded Claims not subject to the liability cap (Agreement §13.4(a)).

---

## Issue 11 – August 19 Update Deployment: Potential Agreement §2.4 Breach (MEDIUM)

**Where:** Agreement §2.4; Termination Notice Annex A.3 (August 19 and 20, 2026 incidents)

**Facts:** Agreement §2.4 provides: "Licensor shall not deploy any Update that materially reduces the functionality of a module licensed under an Order Form." The August 19 incident was a "Full platform outage following deployment of Update" lasting 4 hours 5 minutes, affecting both Modules. The August 20 incident was a "Recurrence of August 19 outage during rollback" lasting 3 hours 10 minutes. Combined, over 7 hours of unavailability caused directly by an Update deployment.

**Why it matters:** If the Update materially reduced functionality (a 7-hour total outage arguably does), this is a breach of §2.4 independent of the Service Level framework. It is not a "failure to meet a Service Level" and therefore not subject to the SLA §5.4 sole-remedy clause or the §12.3 carve-out. This gives Nogon a potential independent ground for material-breach termination under §12.3 (after 30-day cure notice) or, at minimum, a claim for damages outside the SLA credit framework.

**Recommended fix:**

1. Preserve this argument. In communications with Peipart, reference the §2.4 breach explicitly alongside the SLA failures.
2. If the fallback termination strategy (Issue 1) is needed, include the §2.4 breach in the cure notice as one of the material breaches.
3. Request the release notes and deployment record for the Update that caused the August 19 outage to confirm whether it was a "material" change.

---

## Issue 12 – Products Liability Deductible (LOW)

**Where:** Certificate of Insurance §5.4; Agreement §14.1(d)

**Facts:** The Products Liability policy carries a **$50,000 per-occurrence deductible**. The Agreement requires products liability coverage of not less than $5,000,000 per occurrence but does not address deductibles.

**Why it matters:** For any products liability claim (e.g., a surgical complication allegedly caused by a defect in the Software's templating output), the first $50,000 of each occurrence is not covered by the policy. As an additional insured, Nogon would bear that deductible indirectly if Peipart's indemnification obligation is triggered but the insurance does not respond for the first $50,000.

**Recommended fix:** Note for the file. In any claim scenario, ensure Peipart is made aware of the deductible and that its indemnification obligation (Agreement §11.1(d)) covers the deductible amount. The Parent Guaranty backstops this.

---

## Issue 13 – Bulk Export "Once Per Contract Year" Limitation (LOW)

**Where:** Order Form §8.3; Termination Notice §6.1

**Facts:** Order Form §8.3 provides a no-charge bulk export right "no more than once per contract year." The Termination Notice requests a bulk export within 15 Business Days.

**Why it matters:** If Nogon needs more than one bulk export during the Transition Period (e.g., one for the knee module data and one for the hip module data, or a re-export if the first is incomplete), Peipart could argue the "once per contract year" limit has been used. However, Agreement §7.8 provides a separate, broader right to export during the Subscription Term and to receive a complete copy within 30 days after termination, which is not subject to the once-per-year limit.

**Recommended fix:**

1. Rely on Agreement §7.8 as the primary export mechanism (as the Termination Notice already does in §6.2).
2. If the §8.3 bulk export is needed for operational reasons (e.g., a formatted export that §7.8's "commonly used machine-readable format" does not provide), request it early in the Transition Period and document that it is the single annual export.
3. If Peipart resists a second export, invoke §7.8, which is not limited in frequency.

---

## Issue 14 – Arclight Template Loading Error (LOW)

**Where:** Implementation Email Thread, Messages 15–17 (February 18–23, 2026)

**Facts:** During implementation, Peipart's load script incorrectly mapped the size 3 posterior slope geometry file to both sizes 3 and 4 on the medial side of the Arclight Partial Knee system. Nogon identified the error during its §5.4 review, and Peipart corrected it within the 5-Business-Day window.

**Why it matters:** The error was caught and fixed, so it does not give rise to a current claim. However, it is relevant context for the pattern of Peipart's operational reliability. If Peipart argues that Nogon accepted the Software and its outputs without reservation, the template error (and the subsequent chronic SLA failures) undercut that position. It also supports the argument that Peipart's quality controls are inadequate.

**Recommended fix:** No action required beyond preserving the email thread in the file. Reference it if Peipart raises any "acceptance" or "course of dealing" argument.

---

## Issue 15 – Additional Insured Status Does Not Cover TEO or Cyber Policies (LOW / Informational)

**Where:** Agreement §14.2; Certificate of Insurance §6.1

**Facts:** Agreement §14.2 requires additional insured status only under the CGL (§14.1(a)), Products Liability (§14.1(d)), and Umbrella (§14.1(f)) policies. The certificate confirms this. Nogon is **not** an additional insured under the TEO or Cyber policies.

**Why it matters:** If a data breach occurs, Nogon cannot make a direct claim under Peipart's cyber policy. Its recovery would be through (a) Peipart's indemnification obligation under Agreement §11.1(b) (Security Incident resulting from breach of Section 7), (b) the enhanced liability cap in §13.3 (3× the standard cap), and (c) the Parent Guaranty. This is consistent with the Agreement as drafted, but it means Nogon's practical recovery in a cyber event depends on Peipart's (and Peipart Holdings') financial ability to pay, not on direct insurance access.

**Recommended fix:** No contractual fix available without an amendment. Ensure the Parent Guaranty is treated as the primary backstop for cyber/data breach scenarios. Monitor Peipart Holdings' financial statements delivered under Guaranty §7.1.

---

## Issue 16 – Insurance Obligations Continue Through Transition Period (INFORMATIONAL)

**Where:** Termination Notice §8.4; Agreement §14.1

**Facts:** The Termination Notice correctly states that Peipart's insurance obligations continue in accordance with their terms, including the tail coverage requirements. Agreement §14.1 requires insurance "during the term of this Agreement and for at least two (2) years thereafter."

**Why it matters:** This is properly flagged in the Termination Notice. No additional action is needed beyond confirming (per Issues 7 and 8) that the claims-made tail is in place and that the policy period gap is covered.

**Recommended fix:** Track as part of the transition planning call agenda.

---

## Summary of Immediate Actions

| Priority | Action | Deadline / Trigger |
|----------|--------|-------------------|
| 1 | Contact Peipart GC re: termination timing; seek acceptance or waiver | Immediately |
| 2 | Prepare fallback §12.3 cure notice (RCAs, remediation plan, §2.4 Update breach) in case Peipart disputes termination | Within 5 Business Days |
| 3 | Demand final RCAs and remediation plan in writing | Immediately |
| 4 | Confirm claims-made extended reporting period / policy renewal for Jan 1–7, 2027 gap | Within 10 Business Days |
| 5 | Calculate and verify service credit amounts for June–August 2026 | Before final reconciliation |
| 6 | Do not take visible steps to procure alternative surgical planning software (non-compete risk) | Ongoing until Issue 2 resolved |
| 7 | Schedule transition planning call per Termination Notice §5.4 | Within 5 Business Days of notice |

---

*All citations are to the documents in the matter folder. Section references to "Agreement" are to the Software License and Subscription Agreement dated January 15, 2026; "Order Form" is to Order Form No. 1 (PSS-NOG-2026-001); "SLA" is to Schedule 1 – Service Level Schedule; "Amendment" is to Amendment No. 1 (PSS-NOG-2026-A1); "Guaranty" is to the Parent Guaranty dated January 15, 2026; "Certificate" is to the Certificate of Liability Insurance CHI-PSS-2026-0147; "Termination Notice" is to the letter dated October 9, 2026; "Email Thread" is to the implementation email thread exported May 20, 2026.*