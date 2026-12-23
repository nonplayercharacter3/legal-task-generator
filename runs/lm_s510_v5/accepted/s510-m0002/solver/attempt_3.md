# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Vapax Dental Partners, LLC / Kamer Clinical Software, Inc. — Review of Transaction Documents; Identification of Issues

---

## I. CRITICAL ISSUES

### Issue 1: Side Letter Narrows "Security Incident" Definition, Excluding Subprocessor and Backup Environment Breaches

**Where:** Side Letter, Section 2.1 (replacing DPA Section 1.1); DPA, Sections 1.1 and 5.1; License Agreement, Sections 7.6 and 11.4(b)

**Description:** Side Letter Section 2.1 deletes and replaces DPA Section 1.1. The original DPA defined "Security Incident" as "any breach of security leading to unauthorized access to Customer Data processed by Licensor or any Subprocessor." The Side Letter replaces this with: "any breach of security leading to the accidental or unlawful destruction, loss or alteration of, or unauthorized disclosure of or access to, Customer Data **within Licensor's production environment**."

The Side Letter purports to be a valid amendment to the DPA under DPA Section 12.2 (written instrument signed by both parties), and both parties have executed it. It takes effect retroactively from the DPA Effective Date (March 2, 2026).

**Why It Matters for Vapax:**

This narrowing has cascading consequences:

- **DPA Section 5.1 (48-hour notification):** The notification obligation is triggered by a "Security Incident." Under the amended definition, a breach at Granitefield (the new backup/DR Subprocessor) or at Northvale's backup environment would not be a "Security Incident" because it does not occur "within Licensor's production environment." DPA Section 5.1 explicitly states the obligation "applies whether the event occurs within systems operated by Licensor or within systems operated by any Subprocessor, including any backup, storage or disaster recovery environment," but the defined term that triggers the obligation no longer covers those environments.

- **License Agreement Section 7.6 (breach cost reimbursement):** Licensor's obligation to reimburse Vapax for reasonable costs of responding to a Security Incident (notification, call center, credit monitoring) is keyed to the defined term. A Subprocessor breach would fall outside it.

- **License Agreement Section 11.4(b) (liability cap carve-out):** The cap does not apply to "damages arising from a Security Incident." If a ransomware attack hits the Granitefield backup vault and destroys Vapax's only recoverable copies of 41 clinics' patient data, the damages would be subject to the $684,000 cap because the event is not a "Security Incident" under the amended definition.

- **DPA Section 10.3 (termination for DPA violation):** Vapax's right to terminate for a material DPA violation depends on whether the event constitutes a breach of the DPA. If the notification obligation was never triggered (because the event wasn't a "Security Incident"), Licensor may argue it did not violate the DPA.

The practical effect is that the party with the least direct control over the data (a third-party backup vendor) is the environment where Vapax has the weakest contractual protection.

**Recommended Fix:**

Delete Side Letter Section 2 in its entirety, or amend it to restore the original DPA Section 1.1 definition. If Kamer insists on conforming to its internal WISP terminology, the definition should read: "any breach of security leading to unauthorized access to, or accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or unauthorized access to, Customer Data processed by Licensor or any Subprocessor, whether in production, staging, backup, disaster recovery or any other environment." Vapax should not accept the current language. This is a non-negotiable item given that Vapax holds PHI for 41 clinics and the entire backup/DR function is being moved to a new Subprocessor (Granitefield) as of January 2027.

---

### Issue 2: Order Form Defines "Authorized User" Too Narrowly, Excluding Non-Clinical Staff and Contractors

**Where:** Order Form, Section 2.1; License Agreement, Section 1 (definition of "Authorized User") and Section 3.2; Term Sheet, Section 4.3; License Agreement, Section 17.3(b) (order of precedence)

**Description:** The License Agreement defines "Authorized User" as "any employee or contractor of Customer whom Customer authorizes to use the Software." The Order Form defines it as "an individual who is a dentist, dental hygienist or dental assistant, who holds a current state license, certification or registration required to practice in that capacity in the state in which the relevant Licensed Site is located, and who is employed by Customer at a Licensed Site."

The Order Form's definition excludes:
- Front desk and reception staff
- Billing and revenue cycle personnel
- Administrative and office management staff
- All contractors (including Vapax's outsourced revenue-cycle contractor, which the Term Sheet at Section 4.3 explicitly contemplates)
- Any employee who is not a licensed dentist, hygienist, or dental assistant

License Agreement Section 17.3(b) gives the Order Form precedence "with respect to the scope of the license, quantities and Fees, including the Software modules, the Licensed Sites, and the number and categories of Authorized Users." The Order Form's narrow definition therefore controls.

**Why It Matters for Vapax:**

- **Material breach from day one.** License Agreement Section 3.2 provides that "Any access to or use of the Software by a person who is not an Authorized User constitutes a material breach of this Agreement." The Software's Billing module (patient ledgers, claims submission, remittance posting, statements) and Scheduling module (appointment scheduling, patient recall, waitlist management) are operated by non-clinical staff. If those staff members are not "Authorized Users" under the Order Form, every time they log in, Vapax is in material breach. Licensor could terminate under Section 13.3 (30-day cure period) or assert the breach in a dispute.

- **License verification trap.** License Agreement Section 15.6 allows Licensor to request annual confirmation of Licensed Sites and Authorized Users. If Vapax certifies its actual user population (which includes billing and front desk staff), the certification will show "usage beyond the quantities set out in the Order Form," triggering a requirement to pay for additional quantities. But the Order Form says there is no per-user fee (Section 2.2). The provisions are internally inconsistent.

- **Contradicts the commercial deal.** The Term Sheet (Section 4.3) and the site-based enterprise pricing model ($684,000/year for all 41 sites, all modules, unlimited users) clearly contemplate that all clinic staff—clinical and administrative—will use the Software. The Order Form definition undermines the basis of the bargain.

**Recommended Fix:**

Amend Order Form Section 2.1 to conform to the License Agreement's broader definition: "any employee or contractor of Customer or its Affiliates whom Customer authorizes to use the Software at a Licensed Site." If Kamer's concern is limiting access to individuals with a legitimate business need, that is already addressed by License Agreement Section 3.4 (role-based access) and Vapax's internal policies. The Order Form should not redefine a term in a way that makes the system unusable by the very staff who need it.

---

## II. SIGNIFICANT ISSUES

### Issue 3: DPA Governed by New York Law; All Other Documents Governed by Delaware Law

**Where:** DPA, Sections 11.1–11.2; License Agreement, Section 17.1; Quality Agreement, Section 17.1; Parent Guaranty, Section 13.1; Side Letter, Section 9.6

**Description:** The DPA specifies New York governing law and exclusive jurisdiction in New York County courts. Every other document in the transaction (License Agreement, Quality Agreement, Parent Guaranty, Side Letter) specifies Delaware governing law and exclusive jurisdiction in Wilmington, Delaware.

License Agreement Section 17.3(a) gives the DPA precedence "with respect to personal data matters, including the Processing of Customer Data that constitutes personal data or protected health information."

**Why It Matters for Vapax:**

A data breach at a Subprocessor would likely give rise to claims under both the DPA (notification, security measures, individual rights) and the License Agreement (warranty of security program, indemnification, limitation of liability). The split governing law and forum creates:

- **Threshold disputes:** The parties may disagree about whether a particular claim is a "personal data matter" (New York, DPA forum) or a general contract claim (Delaware, License Agreement forum).
- **Inconsistent standards:** New York and Delaware differ on issues like the enforceability of liability caps, the scope of implied warranties, and the interpretation of indemnification clauses.
- **Litigation complexity:** Vapax could be forced to litigate in two forums simultaneously, increasing cost and creating the risk of inconsistent outcomes.
- **Guaranty enforcement:** The Parent Guaranty is governed by Delaware law. If Vapax's claim against Licensor is a "personal data matter" governed by New York law, there is a question of whether the Guarantor can assert that the underlying obligation is unenforceable under New York law (even though the Guaranty itself is a Delaware document).

**Recommended Fix:**

Conform DPA Section 11 to Delaware governing law and Wilmington jurisdiction, consistent with all other transaction documents. If Kamer's position is that New York law is required for its data protection commitments (perhaps because its DPA form is a New York-based template), Vapax should push back: the DPA is a bespoke document negotiated for this transaction, not a form. Alternatively, if the split must remain, add a provision to DPA Section 11 stating that the DPA's governing law applies only to the interpretation of data protection obligations and that all other disputes (including indemnification, liability caps, and guaranty enforcement) are governed by the License Agreement's Delaware choice of law.

---

### Issue 4: Parent Guaranty Is "Coextensive" With Licensor's Liability, Including the Cap

**Where:** Parent Guaranty, Section 2.5; License Agreement, Section 11.3

**Description:** Parent Guaranty Section 2.5 provides: "The Guarantor's liability under this Guaranty is coextensive with Licensor's liability under the Agreement." License Agreement Section 11.3 caps each party's aggregate liability at "the Fees paid or payable in the 12 months preceding the event giving rise to the claim" (approximately $684,000), subject to the carve-outs in Section 11.4.

**Why It Matters for Vapax:**

For claims that fall within the cap (e.g., a material warranty breach under Section 9.2(a) that is not a Security Incident, not gross negligence, not fraud, and not a confidentiality breach), Vapax's maximum recovery from both Licensor and Kamer Holdings combined is $684,000 in direct damages. For a 41-site dental practice, this may be insufficient to cover:

- The cost of emergency migration to an alternative platform
- Lost billing revenue during a prolonged Software failure (though lost profits are excluded as consequential damages under Section 11.1)
- Implementation costs already paid that are wasted

The guaranty is strongest for the carve-out claims (Security Incidents, indemnification, gross negligence/willful misconduct/fraud, confidentiality breaches), where liability is uncapped. But for the most common commercial disputes—warranty failures, service level shortfalls beyond the credit mechanism, and implementation failures—the guaranty adds no value beyond what Licensor's own balance sheet provides.

**Recommended Fix:**

This is harder to fix without undermining the commercial deal. Options:

1. **Negotiate a higher cap.** For a 41-site enterprise deployment, a cap of 12 months' fees ($684,000) is low. Industry practice for healthcare software of this scale is 2× or 3× annual fees, or a fixed dollar amount (e.g., $2,000,000–$5,000,000). Vapax should push for at least 2× annual fees.

2. **Add a super-cap for specific obligations.** Even if the general cap stays at 12 months' fees, consider a separate, higher cap (e.g., 3× annual fees) for Licensor's obligations under Section 4 (Hosted Services), Section 5 (Implementation), and Section 14 (Transition).

3. **Require the Guarantor to be liable for the full uncapped amount for Security Incidents.** This is already the case under Section 11.4(b), but it depends on fixing Issue 1 (the Security Incident definition). If the definition is restored, the guaranty is effectively uncapped for data breaches, which is the scenario most likely to produce catastrophic losses.

---

### Issue 5: Customer Indemnification Is Overly Broad ("Regardless of the Cause")

**Where:** License Agreement, Section 10.2

**Description:** Section 10.2 requires Vapax to indemnify Licensor against "all third-party claims, suits and proceedings, and all resulting damages, judgments, settlements, fines, penalties, costs and expenses (including reasonable attorneys' fees), arising out of or relating to use of the Software by Customer or any Authorized User, **regardless of the cause**."

**Why It Matters for Vapax:**

The phrase "regardless of the cause" means Vapax must indemnify Licensor even if a third-party claim arises because the Software itself is defective. For example:

- If the Software's billing module generates an incorrect claim that causes a patient to be billed wrongly, and the patient sues Vapax, Vapax would have to indemnify Licensor for any claim the patient brings against Licensor (e.g., for the Software defect that caused the overbilling).
- If a clinical charting error in the Software leads to a patient injury, and the patient names both Vapax and Licensor in a malpractice/product liability suit, Vapax's indemnity to Licensor would cover Licensor's share "regardless of the cause"—even though the cause is the Software defect.

This is one-sided. The standard formulation is for the customer to indemnify the vendor for claims arising from the customer's *use* of the software (e.g., improper configuration, unauthorized users, violation of law), not for claims arising from the software's own defects.

**Recommended Fix:**

Amend Section 10.2 to delete "regardless of the cause" and replace it with "to the extent arising from or relating to: (a) Customer's or any Authorized User's use of the Software other than in accordance with this Agreement; (b) Customer's violation of Applicable Law; or (c) Customer's combination of the Software with non-Licensor hardware, software or data (where the claim would not have arisen but for that combination)." This aligns with the exclusions already in Licensor's indemnity (Section 10.3) and creates a fair allocation: each party indemnifies the other for claims caused by its own side.

---

## III. MODERATE ISSUES

### Issue 6: Per-Site Rate Arithmetic Discrepancy in the Order Form

**Where:** Order Form, Sections 3.1 and 3.4

**Description:** Section 3.1 states the annual subscription fee is $684,000. Section 3.4 states the per-site unit rate is $16,683 per Licensed Site per year. However, 41 × $16,683 = $684,003, which is $3 more than the stated annual fee.

**Why It Matters for Vapax:**

The per-site rate is used to calculate fees for additional sites (Section 7.1) and for proration when sites are removed (Section 7.2). If the rate is $16,683, Vapax pays that amount for each added site. The $3 discrepancy is immaterial in practice, but it creates an internal inconsistency in the document that could be exploited in a billing dispute (e.g., Licensor arguing the "true" annual fee is $684,003 based on the unit rate).

**Recommended Fix:**

Correct Section 3.4 to state the per-site rate as $16,682.93 (or round to $16,683 and add a sentence: "The per-site unit rate is for calculation purposes only; the total annual subscription fee for the Licensed Sites listed in Annex A is $684,000 as stated in Section 3.1."). Alternatively, adjust the annual fee to $684,003. The cleanest fix is to add a controlling-language sentence.

---

### Issue 7: Automatic Renewal Creates a Compliance Risk

**Where:** License Agreement, Section 13.2

**Description:** After the 36-month Initial Term, the Agreement automatically renews for successive 12-month periods unless either party gives written notice of non-renewal at least 90 days before the end of the then-current term.

**Why It Matters for Vapax:**

If Vapax's legal or operations team fails to calendar the 90-day deadline, the Agreement renews for another year with no opportunity to renegotiate. Given the price protection in Section 6.6 (increases capped at the lesser of 3% and CPI-U), the financial exposure of an unintended renewal is limited. But the operational exposure is real: Vapax would be locked in for another 12 months and unable to transition to a different platform without paying for the Transition Period.

**Recommended Fix:**

This is a standard provision and the 90-day notice period is reasonable. The practical fix is internal: Vapax should calendar the non-renewal deadline (90 days before the end of the Initial Term, i.e., approximately December 1, 2028, for a March 2, 2026 start) and set a reminder at 120 days before to allow time for a go/no-go decision. No contractual change needed.

---

### Issue 8: Quality Agreement Error Auto-Closure

**Where:** Quality Agreement, Section 9.6

**Description:** If Licensor requests Customer's confirmation that an Error is resolved, and Customer does not respond within five (5) Business Days, "the Error may be closed." Customer can reopen it within 30 days if it recurs.

**Why It Matters for Vapax:**

During a busy implementation period with 41 sites going live in waves, Vapax's staff may not respond to resolution confirmations within 5 Business Days. If an Error is auto-closed and then recurs, Vapax has 30 days to reopen it. But if it recurs after 30 days, it is a new Error with a new clock. More importantly, auto-closed Errors may not count toward the "recurring Severity 2" threshold that triggers root-cause analysis under Section 10.1, potentially depriving Vapax of a CAPA report.

**Recommended Fix:**

Amend Section 9.6 to extend the response period to ten (10) Business Days, or to provide that the auto-closure does not affect the Error's status for purposes of Sections 10.1 (root-cause analysis for recurring Errors) and 13.3 (performance improvement plan). Alternatively, require Licensor to send a second reminder before auto-closing.

---

### Issue 9: Claims-Made Insurance Policies Require Active Monitoring

**Where:** Certificate of Insurance, Sections 5.7 and 5.8

**Description:** Both the Technology E&O policy (Insurer B) and the Cyber Liability policy (Insurer C) are written on a claims-made and reported basis. The Tech E&O has a retroactive date of February 1, 2016; the Cyber policy has a retroactive date of February 1, 2018. Both policies expire February 1, 2027, and must be renewed for continuous coverage.

**Why It Matters for Vapax:**

Claims-made policies only cover claims that are both made and reported during the policy period (or during an extended reporting period, if purchased). If Kamer lets either policy lapse and does not purchase the extended reporting period, Vapax would have no insurance recovery for a claim arising from an incident that occurred during the policy period but was not reported until after the lapse. The 36-month extended reporting period is "optional" and must be purchased by the insured (Kamer), not by Vapax.

The Certificate of Insurance (Section 9.1) provides for 30-day notice of cancellation or non-renewal, which gives Vapax some warning. But Vapax has no direct right to require Kamer to purchase the extended reporting period.

**Recommended Fix:**

Add a covenant to License Agreement Section 12.1 (or the next amendment) requiring Licensor to: (a) maintain continuous claims-made coverage without any gap in the retroactive date; and (b) if Licensor cancels or non-renews any claims-made policy before the end of the Term plus two years, purchase the maximum available extended reporting period (36 months) at its own cost. Vapax should also calendar the February 1, 2027 policy expiration and request a renewal certificate at that time (as required by Section 12.2 and Certificate of Insurance Section 11.1).

---

### Issue 10: NDA Security Materials Protection May Be Superseded

**Where:** NDA, Section 9.3 (third sentence); Term Sheet, Section 14.8(a); License Agreement, Section 8.6

**Description:** NDA Section 9.3 provides that for information described in paragraph (d) of the Confidential Information definition (security materials: SOC 2 reports, penetration test results, risk analyses, incident response plans, etc.), the Receiving Party's obligations continue "for as long as the Receiving Party or its Representatives retain the information." This is effectively indefinite.

Term Sheet Section 14.8(a) provides that upon execution of the Definitive Agreements, "the confidentiality obligations in the Definitive Agreements will govern." License Agreement Section 8.6 provides for 5 years of post-termination protection (plus indefinite for trade secrets).

**Why It Matters for Vapax:**

If the Term Sheet's supersession language is read to replace the NDA's confidentiality regime with the License Agreement's, then security materials Kamer provided during diligence (SOC 2 report, pen test summary, risk analysis, incident response plan) would be protected for only 5 years after the License Agreement ends, rather than indefinitely. This is a minor issue for Vapax (it is more likely to be the recipient of Kamer's security materials than the discloser), but it cuts both ways. More practically, if Vapax shared its own security architecture or vulnerability information with Kamer during diligence, that information would lose its indefinite protection upon signing.

**Recommended Fix:**

Add a sentence to License Agreement Section 8.6: "Notwithstanding the foregoing, any information that was Confidential Information under the Mutual Nondisclosure Agreement dated October 14, 2025 between the Parties remains subject to the terms of that NDA for so long as it would otherwise remain in effect under its own terms." This preserves the NDA's longer protection period for pre-signing disclosures without creating a conflict.

---

### Issue 11: Subprocessor Notice — Objection Deadline Is Imminent

**Where:** Kamer Subprocessor Notice Letter, Section 6.1; DPA, Section 4.3

**Description:** Kamer's notice letter dated November 20, 2026 gives Vapax 30 days from receipt to object to the engagement of Granitefield Data Vaulting, Inc. as a Subprocessor for backup and disaster recovery. If the letter was received around November 20–25, 2026, the objection deadline falls approximately December 20–25, 2026.

**Why It Matters for Vapax:**

If Vapax does not object by the deadline, Granitefield becomes an approved Subprocessor as of January 4, 2027, and Vapax's only remedy for any future data protection concern with Granitefield is to terminate the affected Services without penalty (DPA Section 4.3(b))—a drastic step for a 41-clinic operation. The due diligence summary in Attachment 2 is favorable (no high-risk findings; two low-risk items remediated), and the transition plan in Attachment 4 is thorough (parallel operation, restore validation, rollback). However, Vapax should use the remaining time to:

- Request and review Granitefield's full SOC 2 Type II report (offered in Attachment 2, Section 4(a))
- Confirm that the Granitefield BAA's 24-hour notification to Licensor is sufficient given the DPA's 48-hour notification to Vapax (it is, but tight)
- Verify that the "immutable storage" claim in Section 4.2(b) of the notice is operationally true (i.e., that even Licensor's own administrators cannot alter or delete backups during the retention period)
- Confirm that the key management arrangement (Licensor retains keys, not Granitefield) means Granitefield cannot decrypt data even if compromised

**Recommended Fix:**

Before the objection deadline, Vapax should: (1) request the SOC 2 report and HITRUST certification letter from Kamer; (2) have its CISO or privacy team review them; (3) if satisfied, take no action (the objection period will lapse by operation); (4) if not satisfied, submit a written objection identifying specific concerns. Given the favorable due diligence summary, a formal objection is unlikely to be necessary, but the review should be documented internally.

---

## IV. SUMMARY OF RECOMMENDED ACTIONS (PRIORITY ORDER)

| Priority | Issue | Action | Deadline |
|---|---|---|---|
| 1 | Security Incident definition (Issue 1) | Demand deletion or amendment of Side Letter Section 2.1 before the Granitefield transition (Jan 4, 2027) | Immediately |
| 2 | Authorized User definition (Issue 2) | Amend Order Form Section 2.1 to conform to License Agreement definition | Immediately |
| 3 | DPA governing law (Issue 3) | Negotiate conforming amendment to DPA Section 11 | Before next renewal or amendment cycle |
| 4 | Customer indemnity scope (Issue 5) | Amend License Agreement Section 10.2 to delete "regardless of the cause" | Before next amendment cycle |
| 5 | Liability cap / guaranty (Issue 4) | Negotiate higher cap or super-cap for key obligations | Before next renewal (Dec 2028) |
| 6 | Subprocessor objection period (Issue 11) | Complete internal review of Granitefield SOC 2 and HITRUST materials | Before ~Dec 20–25, 2026 |
| 7 | Claims-made insurance (Issue 9) | Add continuous coverage covenant; calendar Feb 1, 2027 renewal | Before Feb 1, 2027 |
| 8 | Per-site rate discrepancy (Issue 6) | Correct Order Form Section 3.4 | Next amendment |
| 9 | Error auto-closure (Issue 8) | Amend Quality Agreement Section 9.6 | Next amendment |
| 10 | NDA supersession (Issue 10) | Add preserving sentence to License Agreement Section 8.6 | Next amendment |
| 11 | Auto-renewal calendar (Issue 7) | Internal: calendar Dec 1, 2028 non-renewal deadline | Internal |

---

## V. ADDITIONAL OBSERVATIONS (NO ACTION REQUIRED)

- **Certificate of Insurance** is in full compliance with License Agreement Section 12.1. All limits, insurer ratings, additional insured status, waiver of subrogation, and 30-day cancellation notice are properly evidenced. No issues identified.

- **Parent Guaranty** is well-drafted in Vapax's favor: primary obligor (not surety), guaranty of payment and not collection, broad waivers of defenses, subordination of intercompany obligations, financial reporting covenants, and maintenance of existence/ownership covenants. The secretary's certificate and board resolutions are in order. The only limitation is the coextensive-liability issue addressed in Issue 4.

- **Quality Agreement** is comprehensive and well-suited to a clinical software deployment. The severity levels, response/resolution targets, clinical safety review function (Section 12.1), data integrity checks (Section 8.4), and root-cause analysis requirements (Section 10) are all appropriate. No issues beyond those noted above.

- **Term Sheet** is non-binding and served its purpose as a negotiation framework. The discrepancies between the Term Sheet and the definitive agreements (Authorized User definition, Security Incident definition) are the subject of Issues 1 and 2 above.

- **Mutual NDA** is in good order. Its 2-year term (expiring October 14, 2027) and 3-year survival period are standard. The PHI protections in Section 5 are appropriate and were complied with during the negotiation (per Term Sheet Section 14.4).