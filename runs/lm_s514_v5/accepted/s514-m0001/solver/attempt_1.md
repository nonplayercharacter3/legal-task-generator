# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Kimoul Dental Partners, LLC / Mibeir Practice Systems, Inc. – Chairside Platform: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all ten documents in the matter folder. I identify **nine issues** ranging from critical to moderate. Three of them require immediate attention: (1) the pending Ostrand change-of-control transaction triggers a material breach under the MSA that could allow Mibeir to accelerate roughly $1.9 million in fees; (2) the DPA silently caps Security Incident liability at 12 months of fees, directly contradicting the Term Sheet's statement that uncapped Security Incident liability was a "threshold requirement"; and (3) Kimoul's contractual right to terminate for chronic service-level failure appears to have lapsed before the Side Letter was signed.

---

## Issue 1 – Change of Control: Ostrand Transaction Triggers Material Breach and Fee Acceleration

**Where:** MSA § 14.3; Amendment No. 1, Recital D; MSA § 1.1 (definition of "Change of Control").

**What the documents say:**

- MSA § 14.3: "A Change of Control of Client without the prior written consent of Provider shall constitute a material breach of this Agreement. Upon such a breach, Provider may, by written notice to Client, terminate this Agreement and all Order Forms and SOWs, and all Fees payable for the remainder of the Initial Term of each Order Form then in effect shall become immediately due and payable."
- "Change of Control" is defined in MSA § 1.1 as any transaction by which a person acquires more than 50% of the voting equity of the party.
- Amendment No. 1, Recital D discloses that on September 1, 2026, Kimoul entered into a Membership Interest Purchase Agreement with Ostrand Dental Holdings, LLC under which Ostrand "will acquire all of the outstanding membership interests of Client." The Amendment is dated September 15, 2026—two weeks after the MIPA was signed.
- The Amendment does not include a waiver, consent, or amendment to § 14.3. It does not address the Change of Control at all beyond disclosing it in a recital.

**Why it matters to Kimoul:**

This is the single most dangerous provision in the agreement as it stands. When the Ostrand Transaction closes, it will be a Change of Control of Kimoul. Unless Mibeir has given prior written consent (there is none in the folder), the closing itself constitutes a material breach. Mibeir can then (a) terminate everything and (b) accelerate all remaining Initial Term fees. After Amendment No. 1, the annual run-rate is $967,200. If the Ostrand closing occurs, say, in Q1 2027, the remaining Initial Term runs to March 1, 2029—roughly two years of fees, or approximately **$1.9 million**, immediately due.

The fact that Mibeir disclosed the transaction in Recital D of the Amendment and nonetheless did not grant consent or amend § 14.3 suggests either (a) Mibeir is preserving its rights, or (b) the drafter overlooked the interaction. Either way, Kimoul is exposed.

**Recommended fix:**

Before the Ostrand Transaction closes, negotiate and execute a further amendment (or side letter) that:

1. Grants Mibeir's consent to the Change of Control, or amends § 14.3 to exclude the Ostrand Transaction;
2. Clarifies that the fee-acceleration remedy will not apply in connection with the Ostrand Transaction; and
3. Addresses whether Mibeir's consent right should extend to future changes of control of Ostrand (i.e., whether a sale of Ostrand would also trigger § 14.3).

If Mibeir resists, Kimoul should at minimum obtain a written acknowledgment that Mibeir will not treat the Ostrand closing as a breach, in exchange for a concession (e.g., a modest fee adjustment or a commitment to negotiate renewal terms in good faith).

---

## Issue 2 – DPA Caps Security Incident Liability, Contradicting the Term Sheet and MSA

**Where:** DPA § 11.1; MSA § 10.3(b); MSA § 1.4 (order of precedence); Term Sheet § 7.8.

**What the documents say:**

- DPA § 11.1: "Provider's total aggregate liability for all claims arising out of or relating to Security Incidents or to any breach of this DPA, whether in contract, tort (including negligence) or otherwise, shall not exceed the fees paid or payable by Client under the MSA in the 12 months preceding the claim."
- MSA § 10.3(b): The liability cap in § 10.2 "shall not apply to… (b) Security Incidents."
- MSA § 1.4 (order of precedence): "(b) the DPA (as to Personal Data processing and security)" prevails over "(c) this MSA."
- Term Sheet § 7.8: "The cap and the exclusion of indirect and consequential damages will not apply to liability for breach of confidentiality, Security Incidents, and indemnification obligations. **Client has made clear that uncapped liability for Security Incidents is a threshold requirement**, given the volume of protected health information and patient imaging that will be hosted on the platform."

**Why it matters to Kimoul:**

Because the DPA has precedence over the MSA for security matters, DPA § 11.1 controls. The practical effect is that Mibeir's maximum exposure for a Security Incident—however catastrophic, however many patients affected, however large the regulatory fines or notification costs—is capped at 12 months of fees (currently $967,200). This directly defeats what Kimoul negotiated as a non-negotiable position. A single breach affecting the PHI of 600,000+ patients across 35 locations could generate response costs (forensics, notification, credit monitoring, regulatory penalties, class-action defense) well in excess of $967,200, and Kimoul would bear the shortfall.

**Recommended fix:**

Amend DPA § 11.1 to delete the cap for Security Incidents, conforming it to MSA § 10.3(b). The DPA should provide that the limitations in MSA § 10 do not apply to Security Incidents or to Provider's breach of the DPA, consistent with the Term Sheet. If Mibeir insists on some cap for DPA breaches generally (e.g., for non-security administrative failures), that is negotiable, but Security Incidents must be carved out.

This should be raised as a priority in the next amendment cycle, ideally bundled with the § 14.3 consent (Issue 1) to create leverage.

---

## Issue 3 – Chronic Failure Termination Right Has Likely Lapsed

**Where:** Service Level Schedule § 6.1–6.2; Side Letter § 2.2, § 2.3; MSA § 12.6.

**What the documents say:**

- SLS § 6.1: A "Chronic Failure" occurs if Availability falls below the Service Level in 3 months in any rolling 6-month period.
- SLS § 6.2: "Client may terminate the affected Order Form by written notice to Provider given **within thirty (30) days after Provider delivers the Service Level Report showing the third failure**."
- Side Letter § 2.2: The June 2026 Service Level Report (showing the third consecutive month below 99.9%) was delivered on **July 6, 2026**.
- Side Letter § 2.3: "Client reserves all rights and remedies… including the right to terminate the Order Form under the Service Level Schedule."
- The Side Letter is dated **August 24, 2026**.

**Why it matters to Kimoul:**

The 30-day window expired on or about **August 5, 2026**. The Side Letter was not signed until August 24. A reservation-of-rights clause in a subsequent document does not revive a contractual termination right that has already lapsed by its own terms. Kimoul likely no longer has the right to terminate for Chronic Failure based on the Q2 2026 failures.

This matters because the Q2 incidents (database failover, imaging storage degradation, expired authentication certificate) were severe—125, 259, and 354 minutes of downtime respectively, affecting all live locations. If similar failures recur in Q3 or Q4, the rolling 6-month window will reset, but Kimoul has lost its leverage from the Q2 pattern.

**Recommended fix:**

1. **Document the lapse internally** so the client understands it cannot retroactively invoke § 6.2 for Q2.
2. **Monitor the rolling 6-month window going forward.** If any 3 of the next 6 months fall below 99.9%, Kimoul must act within 30 days of the triggering Service Level Report. Calendar the deadline the day each monthly report arrives.
3. **In the next amendment or renewal negotiation**, seek to extend the Chronic Failure notice window (e.g., to 60 days) or to provide that a Chronic Failure termination right, once triggered, survives until the end of the then-current subscription term rather than expiring 30 days after the report.
4. **Preserve the material-breach argument.** Even though the specific Chronic Failure remedy has lapsed, the Q2 failures may still support a termination for material breach under MSA § 12.3 (30-day cure period). The Side Letter's reservation of rights is more effective for this purpose because § 12.3 does not have the same short triggering window. However, Kimoul should be prepared to argue that the pattern of failures constituted a material breach that Mibeir failed to cure.

---

## Issue 4 – Mibeir May Assign the Agreement to Any Third Party Without Consent

**Where:** MSA § 14.2; Term Sheet § 8.1, § 8.3.

**What the documents say:**

- Term Sheet § 8.1: "Neither party may assign without the other's consent; no assignment to a Client competitor."
- Term Sheet § 8.3: Defined "Client competitor" to include "any dental support organization, dental service organization or multi-location dental practice group, and any entity that owns or controls one, or that develops or markets practice-management software principally to them."
- MSA § 14.2: "Provider may assign this Agreement or any Order Form or SOW, in whole or in part, **to any of its Affiliates or to any third party, without Client's consent**, upon written notice to Client."

**Why it matters to Kimoul:**

The definitive MSA departed materially from the agreed Term Sheet. Kimoul negotiated mutual consent and a competitor restriction; the MSA gives Mibeir unilateral assignment rights to anyone. This matters for several reasons:

- If Mibeir is acquired by or assigns to a competitor of Kimoul (or of Ostrand post-closing), Kimoul's PHI and business data would be in the hands of a strategic rival.
- If Mibeir assigns to a smaller or less capable entity, service quality and security posture could degrade without Kimoul's agreement.
- The "Client competitor" definition in the Term Sheet was specifically tailored to the dental DSO/PSO ecosystem and is entirely absent from the MSA.

**Recommended fix:**

Amend MSA § 14.2 to restore the Term Sheet position: Provider may not assign without Client's prior written consent (not to be unreasonably withheld), and in no event may Provider assign to a Client competitor as defined in the Term Sheet. At minimum, add a competitor restriction and require consent for assignments to non-Affiliates. Given the Ostrand Transaction, also clarify that an assignment by Mibeir to an Affiliate of Ostrand (or to Ostrand itself) would require consent.

---

## Issue 5 – Amendment No. 1 Changes Governing Law and Forum to New York

**Where:** Amendment No. 1 § 6.1–6.3; MSA § 15.1–15.2; Term Sheet § 13.1–13.2.

**What the documents say:**

- MSA § 15.1: Delaware law. § 15.2: Exclusive jurisdiction in New Castle County, Delaware.
- Term Sheet § 13.1–13.2: Same—Delaware.
- Amendment No. 1 § 6.1: "This Amendment… shall be governed by and construed in accordance with the laws of the State of **New York**."
- Amendment No. 1 § 6.2: Exclusive jurisdiction in **New York County, New York**.

**Why it matters to Kimoul:**

This creates a split in governing law and forum across the agreement documents. Under MSA § 1.4, Amendments have the highest precedence. So disputes "arising out of or relating to" the Amendment (e.g., the fees for the four additional locations, the go-live schedule for those locations, or the data-migration change order) would be governed by New York law and litigated in New York, while all other disputes remain in Delaware.

Practical consequences:
- If a dispute involves both the Amendment and the base MSA (e.g., a service-level failure at one of the four new locations), the parties will litigate threshold choice-of-law and venue questions before reaching the merits.
- New York and Delaware differ on several contract issues (e.g., interpretation of limitation-of-liability clauses, enforceability of forum-selection clauses, attorney's-fee shifting).
- The Term Sheet agreed on Delaware; this appears to be an unexplained departure that may have been inserted by Mibeir's counsel without Kimoul's team flagging it.

**Recommended fix:**

Delete Amendment No. 1 § 6 in its entirety and replace with a provision stating that the Amendment is governed by MSA § 15 (Delaware law, New Castle County forum). If Mibeir resists, at minimum add a savings clause: "Notwithstanding the foregoing, any dispute that arises under both this Amendment and the MSA or any other document incorporated into the MSA shall be governed by Section 15 of the MSA."

---

## Issue 6 – Excess Use Constitutes a "Breach," Not Just a Fee Trigger

**Where:** MSA § 3.4 (last sentence); MSA § 12.3.

**What the documents say:**

MSA § 3.4 provides a mechanism for excess use: Mibeir notifies, Kimoul pays excess-use fees within 30 days, and Kimoul ceases the excess use or executes an amendment. Then, the final sentence: "**Use of the Subscription Services beyond the scope of an Order Form constitutes a breach of this Agreement.**"

**Why it matters to Kimoul:**

Labeling excess use as a "breach" (rather than a fee-triggering event) exposes Kimoul to Mibeir's termination right under § 12.3 (material breach, 30-day cure). In a multi-location DSO environment with 700 authorized users, 35 locations, and third-party auditors and outsourced billing providers who also count as users (Order Form § 4.6), inadvertent scope overages are likely. For example:

- A user at a location that has not yet been activated accesses the platform during transition.
- A consultant from an outsourced billing vendor uses a credential beyond the expected scope.
- A reallocation of users among locations temporarily exceeds the per-location expectation (though § 4.2 permits reallocation "without notice to Provider").

If Mibeir characterizes any of these as a "material breach" rather than a minor excess-use event, it could demand termination or use the claim as leverage in a fee negotiation.

**Recommended fix:**

Amend the last sentence of § 3.4 to provide that excess use constitutes a breach **only if** Client fails to cure it (by paying the excess-use fees and ceasing the use or executing an amendment) within thirty (30) days after Provider's written notice. This aligns the breach characterization with the cure mechanism already in the section and prevents a technical overage from becoming a termination trigger.

---

## Issue 7 – Deemed Acceptance Through "Live Production" Use

**Where:** MSA § 2.4 (last sentence); SOW § 7.1.

**What the documents say:**

MSA § 2.4: "A Deliverable shall be deemed accepted if Client does not provide a notice of nonconformity within the applicable acceptance period **or uses the Deliverable in live production for patient care or billing operations**."

**Why it matters to Kimoul:**

During the phased go-live, clinics come online in waves. If a clinic begins seeing patients on a data set that still has unresolved migration defects (e.g., a missing image, a ledger discrepancy), the act of using the system in live production deems the deliverable accepted. This forfeits Kimoul's right to demand re-performance under § 9.3 of the MSA (90-day post-acceptance warranty) and the SOW's own warranty in § 13.

The SOW § 7.1 attempts to address this by stating that a "go" decision under § 6.3 is acceptance of the Production Reconciliation Report. But the MSA's broader "live production" language could be read to trigger deemed acceptance of *other* deliverables (e.g., the Data Maps, the Cutover Runbook) the moment any clinic goes live, even if those deliverables have their own separate acceptance criteria.

**Recommended fix:**

Add a sentence to MSA § 2.4 (or to the SOW as an override, since SOWs have the lowest precedence and the MSA governs): "For Deliverables under a Statement of Work, use in live production shall not constitute deemed acceptance unless the Deliverable is specifically identified in the SOW as being accepted by use." Alternatively, limit the "live production" deemed acceptance to the Production Reconciliation Reports only, which is what the SOW contemplates.

---

## Issue 8 – SOW Assumptions Create Open-Ended Change Order Risk

**Where:** SOW § 11 (Assumptions); SOW § 9 (Change Control); Term Sheet § 4.7.

**What the documents say:**

SOW § 11 lists assumptions including:
- (b) Total image volume ≤ 42 TB;
- (c) Total patient records ≤ 600,000 before de-duplication;
- (d) Network bandwidth ≥ 500 Mbps sustained.

"If any assumption proves materially inaccurate, either party may request a change order under Section 9."

SOW § 8.6: Out-of-scope work at $195/hour blended rate.

**Why it matters to Kimoul:**

The SOW is fixed-fee ($412,000) based on these assumptions. If actual image volume exceeds 42 TB or patient records exceed 600,000, Mibeir can request a change order and charge at $195/hour for the additional work. The term "materially inaccurate" is undefined. Mibeir could argue that 45 TB is "materially" different from 42 TB (7% overage) and open a change order.

For a 31-location (now 35-location) DSO with 7+ years of appointment history and full imaging archives, exceeding these thresholds is plausible. Kimoul's legacy systems (DentaTrak v9.4 and ClearView Imaging Server v7) may contain more data than estimated.

**Recommended fix:**

1. Before go-live is complete, have Kimoul's IT team run a final data-volume census and compare it to the SOW assumptions. If volumes are close to or above the thresholds, negotiate a change order now (when Mibeir still has an incentive to keep the relationship smooth post-Q2) rather than after a dispute arises.
2. In the change order, seek to fix the additional fee (rather than hourly) and to define "materially inaccurate" as a threshold (e.g., >20% overage) to prevent trivial variances from triggering change orders.
3. Note that the Amendment No. 1 Migration Change Order (for the four new locations) will be subject to the same assumptions analysis. Ensure the change order for those locations includes its own volume estimates and a fixed fee.

---

## Issue 9 – "Unlimited Storage" Is Limited to the Initial Term

**Where:** Order Form § 3.4; Term Sheet § 2.4.

**What the documents say:**

Order Form § 3.4: "The Subscription Services include unlimited storage of Client Data, including images, for the subscription term. Provider will not impose storage-based surcharges **during the Initial Term**."

**Why it matters to Kimoul:**

The Initial Term is 36 months (March 2, 2026 – March 1, 2029). At renewal, Mibeir can impose storage-based surcharges. For a dental imaging platform with CBCT volumes, panoramic series and intraoral camera images across 35 locations, storage consumption will grow over time. If Mibeir introduces a storage cap or surcharge at renewal, it could be a significant cost increase that was not part of the original commercial deal.

The 5% cap on renewal fee increases (MSA § 5.7) applies to "subscription Fees" but it is unclear whether a new storage surcharge would be treated as a "subscription Fee" subject to the cap or as a new charge entirely.

**Recommended fix:**

1. At the renewal negotiation (which should begin no later than December 31, 2028, to meet the 60-day non-renewal notice deadline), insist that "unlimited storage" continues at renewal or that any storage-based pricing is subject to the 5% cap.
2. In the interim, monitor storage consumption through the Enterprise Analytics module. If usage is approaching a level where Mibeir might claim "unlimited" is being abused, document that the Order Form contains no storage cap.
3. Consider adding a provision (in the next amendment) that clarifies "unlimited storage" means no storage-based fees or caps for the duration of the subscription term (including Renewal Terms), or that any change to storage terms requires a mutual amendment.

---

## Additional Observations (Lower Priority)

| # | Observation | Where | Note |
|---|---|---|---|
| A | NDA term is 2 years with 3-year tail (5 years total); MSA confidentiality is Term + 5 years | NDA § 8.1–8.2; MSA § 8.5 | Pre-MSA negotiation information loses protection ~5 years from October 2025 (i.e., October 2030), while MSA information is protected until ~2036. The MSA § 8.1 definition ("whether before or after the Effective Date") should pick up most pre-MSA disclosures, but there is a theoretical gap for information shared during negotiations that is not clearly "in connection with" the MSA. Low risk. |
| B | DPA § 3.5 requires prior written consent for any non-U.S. access, but does not define a process or timeline for granting such consent | DPA § 3.5 | If Mibeir ever needs to provide support from a non-U.S. location (e.g., during a holiday or for a specialized escalation), it must get Kimoul's written consent first. This could create operational friction. Consider adding a pre-authorized list of circumstances (e.g., "access from a non-U.S. location by Mibeir personnel for emergency support, provided no PHI is viewed, is pre-authorized"). |
| C | Order Form § 4.6 allows third-party auditors, consultants, and outsourced billing/IT providers to be Authorized Users, each counting toward the 700-user cap | Order Form § 4.6 | As Kimoul's vendor ecosystem grows (especially post-Ostrand), the 700-user cap may be reached. The excess-use rate is $45/user/month, which is reasonable, but the "breach" characterization in MSA § 3.4 (see Issue 6) makes this more than a pricing issue. |
| D | Side Letter § 5.6: Mibeir's CTO is executive sponsor through June 2027 | Side Letter § 5.6 | This is a governance commitment that expires mid-renewal-term. If service issues persist beyond June 2027, there is no contractual requirement for executive-level oversight. Consider extending in the next amendment. |

---

## Recommended Priority of Action

| Priority | Issue | Action | Timing |
|---|---|---|---|
| **1** | Change of Control (Issue 1) | Negotiate consent/waiver with Mibeir before Ostrand closing | **Immediately** – before MIPA closing conditions are satisfied |
| **2** | DPA Security Incident cap (Issue 2) | Amend DPA § 11.1 to carve out Security Incidents from the cap | Bundle with Issue 1 negotiation |
| **3** | Chronic Failure lapse (Issue 3) | Calendar forward-looking SLA deadlines; preserve material-breach argument | Ongoing; next SLA report cycle |
| **4** | Assignment rights (Issue 4) | Amend MSA § 14.2 to restore mutual consent and competitor restriction | Next amendment cycle |
| **5** | Governing law conflict (Issue 5) | Delete Amendment § 6; conform to MSA § 15 | Next amendment cycle |
| **6** | Excess use as breach (Issue 6) | Amend MSA § 3.4 to require cure period before breach characterization | Next amendment cycle |
| **7** | Deemed acceptance (Issue 7) | Clarify in SOW or MSA that live-production use does not deemed-accept non-reconciliation deliverables | Before final SOW acceptance |
| **8** | SOW assumptions (Issue 8) | Run data-volume census; pre-negotiate change order if thresholds are close | Before Wave 4 Final Acceptance (target: September 30, 2026) |
| **9** | Storage at renewal (Issue 9) | Monitor usage; address at renewal negotiation | By December 31, 2028 |

---

*This memo is based solely on the ten documents in the matter folder. I have not reviewed the Membership Interest Purchase Agreement with Ostrand, the management services agreements with the professional corporations operating Covered Locations 23–31, or any correspondence between the parties outside the documents listed.*