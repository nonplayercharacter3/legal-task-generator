# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Danar Hospitality Group, LLC – Stelox StayDesk Software License: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all documents in the matter folder, including the Term Sheet (January 22, 2025), the Software License Agreement (March 3, 2025), Order Form No. 1, the Data Processing Addendum, Amendment No. 1 (September 15, 2025), the Implementation SOW, the Parent Guaranty, Stelox's Notice of Assignment (November 18, 2026), and the Certificate of Insurance (April 3, 2026). I have identified the following issues, in order of priority.

---

## Issue 1: Exclusivity Scope Is Materially Broader Than the Term Sheet

**Where it appears:**
- Term Sheet §6.1–6.2 (page 2): Exclusivity is "limited to property management software only, at the Licensed Properties, during the Term." The Term Sheet expressly states it would "not restrict the software Danar uses for other functions at the Licensed Properties, the software Danar or its affiliates use at hotels that are not Licensed Properties, or Danar's selection of software after the Term ends."
- Agreement §3.4 (page 2): "Customer shall not, and shall cause its Affiliates not to, procure, license, implement, subscribe to or use any Competing Product at any **Customer Property**."
- Agreement §1.1, definition of "Customer Property" (page 1): "any hotel, resort, inn or other lodging property, wherever located anywhere in the world, that is owned, managed, leased or franchised by Customer or any of its Affiliates, **whether at the Effective Date or at any time thereafter**."
- Agreement §1.1, definition of "Competing Product" (page 1): includes "property management, **revenue management, channel management or guest engagement** functionality."
- Agreement §3.4: exclusivity extends "during the Term **and for twelve (12) months after** the expiration or termination of this Agreement."

**Why it matters for Danar:**
The signed Agreement departs from the Term Sheet in three significant respects:

1. **Property scope.** The Term Sheet limited exclusivity to the 14 Licensed Properties. The Agreement extends it to *any* Customer Property, including hotels Danar acquires, leases, or franchises after the Effective Date. If Danar opens or acquires a new hotel in 2027, it cannot use a competing PMS, revenue management tool, channel manager, or guest engagement platform there.

2. **Functional scope.** The Term Sheet limited exclusivity to "property management software only." The Agreement's definition of "Competing Product" sweeps in revenue management, channel management, and guest engagement functionality—categories that often involve separate vendors (e.g., a revenue management system like IDeaS or Duetto, a channel manager like SiteMinder, or a guest engagement platform). Danar may currently use or wish to use such tools independently of its PMS.

3. **Temporal scope.** The Term Sheet stated exclusivity would not restrict "Danar's selection of software after the Term ends." The Agreement imposes a 12-month post-termination exclusivity tail.

**Recommended fix:**
Negotiate an amendment to §3.4 to: (a) limit the property scope to the Licensed Properties identified in Schedule A (as updated by mutual agreement); (b) narrow "Competing Product" to property management functionality only, or at minimum carve out standalone revenue management, channel management, and guest engagement tools; and (c) delete the 12-month post-termination tail. If Stelox resists, consider accepting the post-termination tail in exchange for the property and functional scope fixes.

---

## Issue 2: Liability Cap Carve-Out for Security Breaches Was Inadvertently Lost in Amendment No. 1

**Where it appears:**
- Agreement §10.3(b) (page 5): The exclusions and limitations in §§10.1–10.2 "shall not apply to… (b) Licensor's breach of **Section 8**."
- Original Agreement §8 (pages 4–5): "Information Security and Data Breach."
- Amendment No. 1 §2.1 (page 1): Deletes original Section 8 in its entirety and replaces it with a new Section 8 titled "Service Levels."
- Amendment No. 1 §2.2 (pages 1–2): Inserts new Section 15 titled "Information Security" (substantively identical to the old Section 8).
- Amendment No. 1 §3 (Conforming Amendments, page 2): Updates cross-references in §§7.2, 14.2, 17.7, and 14.6, but does **not** update §10.3(b).

**Why it matters for Danar:**
After Amendment No. 1, §10.3(b) carves out "Licensor's breach of Section 8"—but Section 8 is now the Service Levels provision, not Information Security. The Information Security obligations are in new Section 15, which is **not** carved out from the liability cap. As a result:

- If Stelox suffers a data breach caused by its failure to maintain the security program (now §15), Danar's recoverable damages are capped at the Fees paid or payable in the 12 months preceding the event (§10.2)—approximately $412,800.
- The original intent (evident from the Term Sheet §10.2, which contemplated "customary exclusions" from the cap, and from the structure of the original Agreement) was for security breaches to be uncapped.
- The DPA §12.3 and Agreement §8.5(d) (now §15.5(d)) require Licensor to reimburse Danar for breach notification, credit monitoring, call center, and forensic costs. A data breach affecting 693 rooms across 14 properties could easily generate costs well in excess of $412,800, and those costs would now be subject to the cap.

**Recommended fix:**
Execute a corrective amendment to §10.3(b), changing "Section 8" to "Section 15" (or adding "Section 15" as an additional carve-out). This is a clear drafting error and should be straightforward to fix. Raise this with Stelox immediately; it is not a commercial negotiation point but a correction of an unintended consequence of their own amendment.

---

## Issue 3: Parent Guaranty May Not Cover the Assignee's Obligations

**Where it appears:**
- Parent Guaranty, Recital A (page 1): Identifies "Stelox Systems, Inc., a Delaware corporation ('**Licensor**')."
- Parent Guaranty §2.1 (page 1): Guarantees "every amount that **Licensor** is or becomes obliged to pay" and "the due and punctual performance and observance by **Licensor** of each of its other covenants… under or in connection with any Transaction Document."
- Parent Guaranty §1.1 (page 1): "Transaction Documents" means "the License Agreement, each Order Form, the DPA and each SOW, in each case as amended, supplemented, restated or replaced from time to time in accordance with its terms."
- Stelox Assignment Letter §1.2 (page 1): The Agreement, Order Form No. 1, DPA, and Implementation SOW are assigned to Stelox Hotel Collection LLC effective January 4, 2027.
- Stelox Assignment Letter §3.1 (page 1): Lists the Assigned Documents. The Parent Guaranty is **not** included.
- Stelox Assignment Letter §3.3 (page 1): "On and after the Assignment Effective Date, references in the Assigned Documents to 'Licensor' are to be read as references to the Assignee."
- Parent Guaranty §3.1(d) (page 2): Obligations are not affected by "any change in the corporate existence, structure, ownership or control of Licensor or the Guarantor."

**Why it matters for Danar:**
The Guaranty defines "Licensor" as Stelox Systems, Inc. (per the Recitals) and guarantees that entity's obligations. After the assignment, the entity performing under the Transaction Documents is Stelox Hotel Collection LLC. Because:

- The Guaranty is not an "Assigned Document" and was not amended by the assignment;
- "Licensor" in the Guaranty is defined by reference to Stelox Systems, Inc. in the Recitals, not by floating reference to whoever holds the Licensor role under the Agreement; and
- §3.1(d) addresses changes to Licensor's "corporate existence, structure, ownership or control," not a change in *which entity* is the obligor under the Transaction Documents;

there is a genuine argument that the Guaranty does not cover Stelox Hotel Collection LLC's obligations. If the Assignee defaults, Danar may find the Guarantor (Stelox Group Holdings, Inc.) resistant to a demand, asserting that the Assignee is not "Licensor" as defined in the Guaranty.

Mitigating factor: Both Stelox Systems, Inc. and Stelox Hotel Collection LLC are wholly owned subsidiaries of the Guarantor (Assignment Letter §2.1), so the Guarantor has an economic interest in its subsidiaries' performance. But the legal gap remains.

**Recommended fix:**
Before the Assignment Effective Date (January 4, 2027), require Stelox Group Holdings, Inc. to execute a supplemental guaranty or an amendment to the existing Guaranty that: (a) expressly identifies Stelox Hotel Collection LLC as a guaranteed party; (b) confirms that the assignment does not release the Guarantor; and (c) clarifies that "Licensor" in the Guaranty includes any permitted assignee under Agreement §16.2. Alternatively, require the Assignee to provide a direct guaranty from the Guarantor in the same form.

---

## Issue 4: Auto-Renewal for 36-Month Terms with a Narrow Notice Window

**Where it appears:**
- Term Sheet §4.3 (page 2): "the subscription would renew for successive **12-month** renewal terms unless either party gives the other written notice of non-renewal at least **sixty (60) days** before the end of the then-current term."
- Order Form No. 1 §4.1 (page 2): "the subscription… shall automatically renew for successive **thirty-six (36) month** Renewal Terms… unless either party delivers written notice of non-renewal… **no more than ninety (90) and no less than sixty (60) days** before the expiration."

**Why it matters for Danar:**
Two changes from the Term Sheet, each unfavorable:

1. **Renewal term length.** A 36-month auto-renewal (vs. 12-month) means that if Danar misses the non-renewal window, it is locked in for three additional years at $412,800/year ($1,238,400 total) rather than one additional year.

2. **Notice window.** The Term Sheet required notice "at least 60 days before" expiration—an open-ended window. The Order Form requires notice "no more than 90 and no less than 60 days before"—a 30-day window. If Danar's legal team sends a non-renewal notice at 91 days before expiration (thinking "at least 60 days" means any time before the 60-day mark), the notice is invalid and the subscription renews for 36 months.

The first renewal deadline will be approximately 90–60 days before March 31, 2028, i.e., between December 31, 2027 and January 30, 2028.

**Recommended fix:**
- **Immediate:** Calendar the non-renewal notice window for the end of the Initial Term (target: deliver notice by January 15, 2028, to be safely within the 60–90 day window). Set internal reminders at 120 days and 100 days before expiration.
- **Negotiated:** Seek to amend Order Form §4.1 to either (a) reduce the renewal term to 12 months (as per the Term Sheet), or (b) eliminate the 90-day outer limit so that notice may be given at any time more than 60 days before expiration. If Stelox insists on 36-month renewals, consider negotiating a right to terminate for convenience on 180 days' notice at the end of any Renewal Term.

---

## Issue 5: DPA Governing Law and Jurisdiction Inconsistent with the Agreement

**Where it appears:**
- Agreement §17.1 (page 7): Delaware law governs.
- Agreement §17.2 (page 8): Exclusive jurisdiction in New Castle County, Delaware.
- DPA §11.1 (page 3): "the laws of the State of **New York**" govern the DPA and "any dispute, claim or controversy arising out of or relating to the Processing of Personal Data under the Agreement."
- DPA §11.2 (page 3): Exclusive jurisdiction in "state and federal courts located in **New York County, New York**."
- Agreement §1.3 (page 2): "In the event of any conflict or inconsistency among them, the DPA shall prevail with respect to the Processing of Personal Data."

**Why it matters for Danar:**
In a data breach dispute, the governing law and forum for the data protection claims (NY) will differ from the governing law and forum for all other claims (DE). This creates:

- **Split proceedings risk.** If a breach also involves, e.g., a warranty claim or a service level failure, Danar may need to litigate in two forums under two bodies of law.
- **Inconsistent outcomes.** New York and Delaware law may differ on issues such as the scope of "consequential damages," the enforceability of liability caps, or the standard for "commercially reasonable" security measures.
- **Increased cost and complexity.** Danar would need counsel in both jurisdictions.

The Term Sheet §12.5 contemplated a single governing law and forum (Delaware / New Castle County) for the definitive agreements. The DPA's New York provisions appear to be a Stelox template artifact that was not conformed.

**Recommended fix:**
Amend DPA §§11.1 and 11.2 to conform to the Agreement: Delaware law and New Castle County, Delaware jurisdiction. This should be a non-controversial fix given that the Term Sheet contemplated a uniform forum and that the DPA is ancillary to the Agreement.

---

## Issue 6: Customer Indemnity Is Broader Than the Term Sheet Contemplated

**Where it appears:**
- Term Sheet §10.4 (page 3): "Stelox to defend and indemnify Danar against third-party claims that the Platform infringes third-party intellectual property rights… **Any indemnity from Danar to be discussed and agreed in the definitive license agreement.**"
- Agreement §11.2 (page 5): "Customer shall defend Licensor… against **any and all Claims arising out of or relating to Customer's use of the Software, the Customer Data, or any Third-Party Integration**, and shall indemnify and hold them harmless from all losses, damages, liabilities, costs and expenses (including reasonable attorneys' fees) arising out of or relating to any such Claim."

**Why it matters for Danar:**
The Term Sheet left the customer indemnity open for negotiation. The executed Agreement includes a broad one-way indemnity from Danar covering:
- Danar's "use of the Software" (which could encompass misuse or misconfiguration);
- "the Customer Data" (which could encompass claims that guest data was collected unlawfully or that Danar failed to obtain required consents—see also Agreement §6.2, where Danar represents it has provided all notices and obtained all consents); and
- "any Third-Party Integration" (which could encompass claims arising from Danar's payment processor, door-lock vendor, or channel manager).

This indemnity is not subject to the liability cap (it falls within the §10.3(a) carve-out for indemnification obligations). Danar's exposure is uncapped.

**Recommended fix:**
Negotiate a narrowing amendment to §11.2 to: (a) limit the indemnity to Claims arising from Danar's *material breach* of the Agreement (rather than any "use"); (b) exclude Claims arising from the inherent functionality of the Software or the Hosted Platform; and (c) exclude Claims arising from Third-Party Integrations that were *recommended or required* by Licensor. At minimum, seek to bring the customer indemnity within the liability cap by deleting it from the §10.3(a) carve-out or adding a sub-cap.

---

## Issue 7: Insurance Certificate Does Not Name the Assignee

**Where it appears:**
- Certificate of Insurance §3 (page 1): Named Insured is "Stelox Systems, Inc."
- Certificate of Insurance §7.5 (page 3): Additional insured status is granted to "Danar Hospitality Group, LLC and its Affiliates… with respect to liability arising out of the Named Insured's operations or services described in Section 7.1."
- Stelox Assignment Letter §8.1 (page 3): "From the Assignment Effective Date, the Assignee will maintain the insurance required of Licensor under Section 9.5 of the Agreement. A certificate of insurance evidencing the Assignee's coverage will be furnished **on request**."
- Agreement §9.5 (page 4): Requires Licensor to maintain insurance and "furnish Customer with a certificate of insurance evidencing that coverage upon Customer's request."

**Why it matters for Danar:**
After January 4, 2027, the entity performing under the Agreement will be Stelox Hotel Collection LLC. The current certificate (policy period April 1, 2026 – April 1, 2027) names Stelox Systems, Inc. as the insured. There is a gap between the Assignment Effective Date (January 4, 2027) and the expiration of the current policy (April 1, 2027) during which:

- The Named Insured (Stelox Systems, Inc.) is no longer the party performing;
- The Assignee (Stelox Hotel Collection LLC) may not yet be covered under a policy in its own name; and
- Danar's additional insured status (which tracks the Named Insured's operations) may be in limbo.

Additionally, the TEO/cyber policy is claims-made (Certificate §6.6). If the policy is not renewed or if the Assignee obtains a new policy with a later retroactive date, there could be a coverage gap for claims arising from acts during the transition period.

**Recommended fix:**
Before the Assignment Effective Date:
1. Send a written request to Stelox (and copy the Assignee) demanding a certificate of insurance naming Stelox Hotel Collection LLC as the Named Insured (or as an additional insured under Stelox Systems, Inc.'s policy) effective no later than January 4, 2027, with limits meeting Agreement §9.5.
2. Confirm that the TEO/cyber policy will be renewed (or replaced) with a retroactive date no later than January 1, 2015 (matching the current policy) to preserve prior-acts coverage.
3. Confirm that Danar's additional insured status will continue under the Assignee's policy.
4. If Stelox cannot confirm coverage continuity, consider requiring the Assignee to deliver the certificate as a condition to the assignment taking effect (though the assignment is already effective by its terms, so leverage is limited—this would be a post-assignment remediation request).

---

## Issue 8: No Termination for Convenience

**Where it appears:**
- Agreement §14 (pages 7): Provides termination rights only for (a) material breach (§14.1), (b) chronic availability failures (§14.2), (c) insolvency (§14.3), and (d) prolonged force majeure (§17.7).
- Order Form No. 1 §4.1 (page 2): 36-month auto-renewal.
- Agreement §5.1 (page 3): "Fees are non-cancellable and non-refundable."

**Why it matters for Danar:**
Danar has no right to exit the subscription before the end of the then-current term (Initial or Renewal) absent a Stelox breach, chronic availability failure, Stelox insolvency, or a 15+ day force majeure event. If Danar's business strategy changes (e.g., it decides to consolidate to a different PMS, sells a portfolio of hotels, or experiences a downturn), it remains obligated to pay $412,800/year for the remainder of the term. Combined with the 36-month auto-renewal (Issue 4), a missed notice window could lock Danar in for an additional 36 months.

**Recommended fix:**
This is a structural feature of the deal that is difficult to change post-signing. However, in connection with the corrective amendment for Issue 2 (liability cap) or the response to the assignment (Issue 3), Danar could propose adding a termination for convenience right exercisable on 180 days' notice at the end of any 12-month period within a Renewal Term, with a break fee of 50% of the remaining subscription Fees for that period. Alternatively, negotiate a right to reduce the Licensed Properties (and corresponding Fees) on 90 days' notice, which would provide flexibility if Danar divests properties.

---

## Issue 9: Assignment Transition – Operational Items for Danar

**Where it appears:**
- Stelox Assignment Letter §4.2 (page 1): Transition timetable.
- Stelox Assignment Letter §7.3 (page 2): Payment fraud protections.
- Stelox Assignment Letter §11.1 (page 3): Requested actions.
- Stelox Assignment Letter, Acknowledgment of Receipt (page 3): Countersignature block.

**Why it matters for Danar:**
The assignment is effective January 4, 2027. Danar needs to take the following operational steps:

| Deadline | Action |
|---|---|
| Before December 31, 2026 | Reconcile account balance with Stelox (Letter §7.1) |
| Before March 1, 2027 | Complete supplier onboarding for Stelox Hotel Collection LLC in Danar's AP system (Letter §11.1(b)) |
| January 4, 2027 | Assignment Effective Date – update contract management records (Letter §11.1(a)) |
| January 31, 2027 | Last date payments to Stelox Systems, Inc.'s account will be accepted (Letter §7.3) |
| April 1, 2027 | Year 3 invoice due from Assignee |

Regarding the Acknowledgment of Receipt: signing it does **not** constitute consent to the assignment or a waiver of any rights. The assignment was effective upon notice under Agreement §16.2, which does not require Danar's consent. Danar should sign the acknowledgment to maintain good relations and ensure the transition proceeds smoothly, but should do so with a reservation-of-rights notation (e.g., "Signed for administrative purposes only; Danar reserves all rights and remedies under the Agreement and the Guaranty").

**Recommended fix:**
- Assign internal owners for each transition task.
- Verify the Assignee's remittance details by telephone (using the existing customer success manager's number) before processing the Year 3 payment, per Letter §7.3(b).
- Sign the acknowledgment with a reservation-of-rights notation.
- Use the transition as leverage to raise Issues 2, 3, and 7 with Stelox in a single communication.

---

## Issue 10: DPA Subprocessor General Authorization

**Where it appears:**
- DPA §7.1 (page 2): "Customer grants a **general authorization** for Licensor to engage additional or replacement Subprocessors, subject to this Section 7."
- DPA §7.2 (page 2): 30 days' prior notice of new/replacement subprocessors.
- DPA §7.3 (page 2): Customer may object on "reasonable grounds relating to data protection" within 15 days; if unresolved in 30 days, Customer may terminate the affected Order Form without penalty.

**Why it matters for Danar:**
The general authorization means Stelox (and now the Assignee) can add subprocessors without Danar's prior consent—only notice and an objection right. The termination remedy in §7.3 is powerful but impractical: Danar would be terminating its entire PMS subscription because of a subprocessor change. In practice, Danar's leverage is limited to the 15-day objection window, after which the parties must "discuss… in good faith."

The current subprocessor list (DPA Annex C) includes four U.S.-based vendors. The risk is that a future subprocessor could be located outside the U.S., which would implicate DPA §12.1 (data must be stored and processed only in the U.S.). However, §12.1 binds Licensor and its Subprocessors, so a non-U.S. subprocessor would be a DPA breach regardless of the general authorization.

**Recommended fix:**
No immediate action required, but:
- Calendar a process to monitor the 30-day subprocessor notice (the notice goes to Danar's technical contact per DPA §7.2).
- If a subprocessor change is noticed, assess within the 15-day objection window whether the change raises data protection concerns (e.g., new geography, new data type, security posture).
- Consider negotiating (in connection with other amendments) to convert the general authorization to a specific authorization requiring Danar's written consent for any new subprocessor that will Process Personal Data, with the existing four subprocessors as the approved list.

---

## Issue 11: Insurance – Claims-Made Policy and Defense Cost Erosion

**Where it appears:**
- Certificate of Insurance §6.6 (page 2): TEO/cyber policy is "claims-made and reported basis," policy period April 1, 2026 – April 1, 2027, retroactive date January 1, 2015.
- Certificate of Insurance §6.6.4 (page 2): "Defense costs are included within, and erode, the each-claim and aggregate limit."
- Certificate of Insurance §6.6 (page 2): $100,000 retention per claim.
- Certificate of Insurance §6.6 (page 2): Optional Extended Reporting Period of 12, 24, or 36 months available on non-renewal or cancellation other than for non-payment.

**Why it matters for Danar:**
- **Claims-made structure:** If the policy is not renewed on April 1, 2027 (or if the Assignee's replacement policy has a later retroactive date), Danar could lose coverage for claims arising from acts that occurred during the policy period but are first reported after expiration. The Extended Reporting Period (ERP) option mitigates this, but it must be purchased by the Named Insured before the policy expires.
- **Defense cost erosion:** In a significant data breach, defense costs (forensics, legal, notification) could consume a substantial portion of the $5M limit, reducing the amount available for actual damages or regulatory penalties.
- **$100,000 retention:** For smaller claims (e.g., a single property's data breach with limited affected guests), Stelox absorbs the first $100,000. This is standard but means Danar's recovery for smaller incidents depends on Stelox's willingness and ability to pay the retention out of pocket.

**Recommended fix:**
- Request confirmation (in connection with the assignment, per Issue 7) that the TEO/cyber policy will be renewed or replaced with a policy having a retroactive date no later than January 1, 2015.
- If the policy is not renewed, request that Stelox/Assignee purchase the 36-month ERP to protect against late-reported claims.
- No action needed on the retention or defense cost erosion—these are market-standard features.

---

## Issue 12: Order of Precedence and DPA Supremacy

**Where it appears:**
- Agreement §1.3 (page 2): "the DPA shall prevail with respect to the Processing of Personal Data, and otherwise the following order of precedence shall apply: (a) the DPA (as to Processing of Personal Data), then (b) the Order Form, then (c) this Agreement, then (d) any SOW."

**Why it matters for Danar:**
The DPA prevails over all other documents for Personal Data processing. This is favorable to Danar in most respects (the DPA contains stricter data protection terms than the Agreement). However, it also means that if there is a conflict between the DPA and the Order Form on a data-related point, the DPA controls. For example:
- DPA §12.3 requires deletion of backup copies within 90 days after the Data Retrieval Period.
- Agreement §14.5 requires deletion "in accordance with its standard backup rotation" (no specific timeframe).
The DPA's 90-day limit prevails, which is better for Danar.

No fix needed, but Danar's team should be aware of this hierarchy when interpreting the documents.

---

## Summary Table

| # | Issue | Document / Section | Priority | Recommended Action |
|---|---|---|---|---|
| 1 | Exclusivity scope broader than Term Sheet | Agreement §3.4, §1.1; Term Sheet §6 | **High** | Amend §3.4 to limit to Licensed Properties, PMS only, no post-term tail |
| 2 | Security breach carve-out lost in Amendment | Agreement §10.3(b); Amendment §2.1–2.2 | **High** | Corrective amendment: change "Section 8" to "Section 15" in §10.3(b) |
| 3 | Guaranty may not cover Assignee | Parent Guaranty Recitals, §2.1; Assignment Letter §3.1 | **High** | Require supplemental guaranty or amendment naming Assignee before Jan 4, 2027 |
| 4 | 36-month auto-renewal; narrow notice window | Order Form §4.1; Term Sheet §4.3 | **High** | Calendar notice window (Dec 31, 2027 – Jan 30, 2028); negotiate 12-month renewals |
| 5 | DPA governing law / forum mismatch | DPA §11.1–11.2; Agreement §17.1–17.2 | **Medium** | Amend DPA to conform to Delaware law / New Castle County |
| 6 | Customer indemnity broader than Term Sheet | Agreement §11.2; Term Sheet §10.4 | **Medium** | Narrow §11.2; seek to bring within liability cap |
| 7 | Insurance certificate does not name Assignee | Certificate §3; Assignment Letter §8.1 | **Medium** | Request Assignee's COI before Jan 4, 2027; confirm retroactive date continuity |
| 8 | No termination for convenience | Agreement §14; Order Form §4.1 | **Medium** | Propose convenience termination or property reduction right in renewal negotiation |
| 9 | Assignment transition operations | Assignment Letter §§4.2, 7.3, 11.1 | **Operational** | Assign owners; verify remittance by phone; sign acknowledgment with reservation of rights |
| 10 | DPA subprocessor general authorization | DPA §7.1–7.3 | **Low** | Monitor 30-day notices; consider negotiating specific authorization |
| 11 | Claims-made cyber policy; defense cost erosion | Certificate §6.6 | **Low** | Confirm renewal / ERP; no other action |
| 12 | Order of precedence (DPA supremacy) | Agreement §1.3 | **Informational** | No fix; ensure team is aware |

---

## Suggested Next Steps

1. **Send a single letter to Stelox (and copy the Assignee)** raising Issues 2, 3, 5, and 7 as conditions to Danar's cooperation with the assignment transition. Frame Issue 2 as a drafting error correction (non-negotiable), Issue 3 as a necessary clarification, Issue 5 as a conforming amendment, and Issue 7 as a contractual obligation under Agreement §9.5.

2. **Internally calendar** the non-renewal notice window for the Initial Term (Issue 4) and the assignment transition tasks (Issue 9).

3. **Separately negotiate** Issues 1, 6, and 8 as part of a broader amendment package, ideally timed to the renewal notice period (late 2027) when Danar has maximum leverage.

4. **Confirm with Danar's operations team** whether any revenue management, channel management, or guest engagement tools are currently in use at the Licensed Properties or at non-Licensed Properties, to assess Danar's current exposure under the exclusivity clause (Issue 1).