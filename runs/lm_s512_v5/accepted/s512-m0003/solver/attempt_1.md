# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Seirous Releasing, LLC – Besund Cinema Labs Supply Agreement: Issue Identification and Recommendations

---

## Priority 1 – Immediate Action Required

### 1. Change of Control: Lanternfield Acquisition Lacks Supplier Consent

**Where:** Agreement §15.2; Order Form Recital B and §8.2; Agreement §1.1 (definition of "Change of Control")

**Issue.** The executed Agreement §15.2 provides that neither party may assign or transfer the Agreement "whether voluntarily, by operation of law, by Change of Control or otherwise" without the other party's prior written consent, and that any purported transfer without consent is void. The defined term "Change of Control" (§1.1) expressly captures the acquisition of more than 50% of "any entity that directly or indirectly controls" the party.

Order Form Recital B discloses that Seirous Holdings, LLC (Customer's sole member) has signed a Membership Interest Purchase Agreement with Lanternfield Media Partners, L.P., with closing expected in Q3 2026. Order Form §8.2 updates Customer's notice address effective on the Closing Date. However, nowhere in the Order Form (or any other document) does Supplier grant written consent to the Change of Control.

The draft v2 (§15.2) was materially more permissive—it expressly stated that "a change in the ownership or control of a party is not an assignment" and allowed assignment to successors without consent. The executed Agreement deleted both protections.

**Why it matters.** If the Lanternfield closing occurs without Supplier's consent, Supplier can argue (a) the Change of Control is a void unauthorized transfer, or (b) it is entitled to terminate on 30 days' written notice under the second sentence of §15.2. Given that the agreement is in its first three-year term and Seirous has a $240,000 minimum annual commitment, loss of the relationship mid-term would be operationally disruptive and could trigger the non-prorated MAC under Order Form §4.1 (since termination by Supplier under §15.2 is not one of the enumerated exceptions in that section).

**Recommended fix.** Before the Closing Date, obtain Supplier's written consent to the Change of Control, either as a standalone consent letter or as an amendment to the Order Form. Frame it as a condition to the notice-address update in §8.2. If Supplier resists, negotiate a provision that a Change of Control of Customer's parent does not constitute an assignment so long as Customer's entity, management of the account, and payment obligations remain unchanged.

---

### 2. "The Saltmarsh Hours" Re-Mastering Invoice – Likely Lost on Deemed Acceptance

**Where:** Order Form §7.1; Quality Agreement §5.2, Annex B.1(d)–(e); Agreement §6.4

**Issue.** The facts recorded in Order Form §7.1 are:

- Delivery Date: March 9, 2026 (a Monday).
- Customer's Defect Notice: March 19, 2026 (a Thursday).
- Defects: intermittent macroblocking (reels 3 and 5) and a color-space shift (final reel).

Under QA §5.2, Customer must notify Supplier of a Critical Defect "within five (5) Business Days after the Delivery Date." Counting from March 9: March 10 (1), 11 (2), 12 (3), 13 (4), 16 (5). The deadline was **March 16, 2026**. Customer's notice on March 19 was three Business Days late.

Both defect types are expressly listed as Critical Defects in Annex B.1(d) (macroblocking) and B.1(e) (color-space errors). QA §5.2 provides that a Critical Defect not notified within the period "is deemed accepted, and any re-mastering, correction or re-delivery that Customer requests in respect of it will be charged at the rates in the Rate Card."

Supplier re-mastered and invoiced $38,500 (Order Form §7.1(c)). Customer disputed the invoice under Agreement §6.4.

**Why it matters.** On the face of the recorded facts, Supplier has a strong contractual position. The invoice appears to be for work Customer "requested" after deemed acceptance. Unless Customer can show that (a) the defects were not discoverable within 5 Business Days (e.g., they only manifest under specific playback conditions not available during initial QC), or (b) Supplier waived the deadline by agreeing to re-master before the dispute was raised, the $38,500 is likely payable.

Note that Supplier did re-master and re-deliver on March 31 before invoicing on April 3. If Customer's defect notice (March 19) was followed by a request to re-master, and Supplier performed the work without objecting to the lateness until invoicing, there is an argument of waiver or course of performance. But this is fact-dependent and weaker than the plain text.

**Recommended fix.**
- **Short term:** In the ongoing §16.5 negotiation, press the waiver/course-of-performance argument: Supplier accepted the re-master request, performed the work, and only raised the lateness point when invoicing. Seek a partial compromise (e.g., Customer pays 50%, or Customer pays the Rate Card cost of the re-encode but not the QC playback fee).
- **Structural fix:** In the next Quality Agreement amendment, extend the Critical Defect notification period from 5 to 10 Business Days, or provide that the period runs from the later of (a) 5 Business Days after delivery or (b) 2 Business Days after Customer's first theatrical QC screening of the Deliverable. Also add a provision that Supplier's performance of re-work without timely objection constitutes a waiver of the deemed-acceptance defense.

---

### 3. "Security Incident" Definition Excludes Film-Material-Only Breaches

**Where:** Agreement §1.1 ("Security Incident has the meaning given in the DPA"); DPA §1.1; Agreement §§8.3, 10.1(b), 11.2(c); Quality Agreement §8.1

**Issue.** The DPA defines "Security Incident" as "a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or access to, **Personal Data** transmitted, stored or otherwise processed by Supplier or any Sub-processor." It does not encompass Film Materials.

The Agreement incorporates that definition by reference (§1.1). Yet the Agreement uses "Security Incident" in contexts that clearly contemplate Film Material breaches:

- §8.3: "Supplier will notify Customer in writing within twenty-four (24) hours after becoming aware of any Security Incident **affecting Film Materials**."
- §10.1(b): Supplier indemnifies for "any Security Incident" (uncapped under §11.2(a)).
- §14.3: Customer may terminate if Supplier "materially breaches Section 8."

The Quality Agreement's incident-response protocol (§8.1) applies to "any Content Leak and any Security Incident." But "Content Leak" is defined even more narrowly (QA §1.1): only the unauthorized public availability of a **Screener** traceable through the Forensic Watermark to **Supplier Personnel**.

**Result:** If someone steals a DCP master or a content key from Supplier's systems, and no Personal Data is involved, that event is:
- Not a "Security Incident" (DPA definition covers only Personal Data);
- Not a "Content Leak" (limited to Screeners, and only if traceable to Supplier Personnel);
- Therefore outside the uncapped indemnity in §10.1(b);
- Therefore outside the uncapped liability exclusion in §11.2(c);
- Subject to the 12-month-fee liability cap in §11.1.

The draft v2 defined "Security Incident" broadly to cover "any Film Materials or Personal Data." The executed documents narrowed it to Personal Data only, creating this gap.

**Why it matters.** For a film distributor, the most damaging security events are typically content leaks (DCPs, masters, keys), not Personal Data breaches. The current drafting means that for the most likely and most damaging scenario, Seirous's recovery from Supplier is capped at roughly $240,000 (12 months of fees at the MAC level).

**Recommended fix.** Amend Agreement §1.1 to provide a standalone definition of "Security Incident" that covers both Film Materials and Personal Data, or add a new defined term "Content Security Incident" for Film Material events and cross-reference it in §§8.3, 10.1(b), 11.2(c), and 14.3. Alternatively, amend the DPA definition to read "Personal Data **or Film Materials**." The DPA's first position in the order of precedence (Agreement §1.3) means the DPA definition currently controls, so the fix must go into the DPA or must override it via a specific Agreement provision.

---

### 4. Customer Indemnity §10.2(b): "Regardless of the Cause" Swallows Supplier's Technical Errors

**Where:** Agreement §10.2(b); compare Draft v2 §10.2(b)

**Issue.** Executed Agreement §10.2(b) requires Customer to indemnify Supplier for "any third-party claim arising out of the exhibition, distribution, marketing or exploitation of any Title, **regardless of the cause**, including any claim by an exhibitor, festival, platform, sub-distributor or member of the audience alleging that a DCP, KDM or Subtitle File failed to play, decrypt, display or perform as intended."

The draft v2 contained a critical carve-out: "except to the extent the claim arises from any matter for which Supplier is responsible under Section 10.1 or from any breach of this Agreement by Supplier." The executed version deleted that carve-out.

**Why it matters.** Scenario: Supplier delivers a DCP with an incorrect color-space conversion (a Critical Defect under Annex B.1(e)). The film plays with visible color errors in 200 theatres on opening night. Exhibitors claim damages from Seirous for lost revenue and audience refunds. Under §10.2(b), Seirous must indemnify Besund for those claims—even though the root cause was Besund's own technical error. Seirous's recovery from Besund for the underlying defect would be limited to the Quality Agreement remedies (re-mastering, service credits) and the general liability cap (§11.1), because a DCP that "failed to display as intended" due to a technical error is not an IP infringement claim, not a Security Incident (as currently defined), not gross negligence, and not a Content Leak.

In effect, Seirous bears the third-party exposure for Supplier's own workmanship failures.

**Recommended fix.** Reinstate the carve-out from the draft: add "except to the extent the claim arises from (i) any matter for which Supplier is responsible under Section 10.1, or (ii) any breach of this Agreement or the Quality Agreement by Supplier or any Supplier Personnel." This is a non-negotiable fix—without it, the indemnity is one-directional in practice for the most common failure mode (technical defects in Deliverables).

---

## Priority 2 – Address at Next Amendment or Renewal

### 5. "Content Leak" Definition Is Too Narrow for Uncapped Liability

**Where:** Quality Agreement §1.1; Agreement §§11.2(c), 14.3

**Issue.** "Content Leak" means "the unauthorized public availability of a **Screener** that is traceable through the Forensic Watermark to **Supplier Personnel**." This excludes:
- Leaks of DCPs, source masters, or content keys (the most valuable assets);
- Screener leaks where the watermark identifies a *recipient* (not Supplier Personnel) as the source;
- Leaks where the source cannot be determined;
- Leaks by subcontractors (unless they qualify as "Supplier Personnel," which they do under Agreement §1.1, but the traceability requirement still applies).

Agreement §11.2(c) excludes "Losses arising from a Content Leak" from the liability cap. Given the narrow definition, this uncapped exposure is far less meaningful than it appears.

**Recommended fix.** Broaden the definition to: "the unauthorized access, copying, disclosure, distribution or public availability of any Film Materials, whether or not traceable to a specific person." Alternatively, create a tiered structure: (a) any unauthorized public availability of Film Materials = uncapped; (b) any unauthorized access to Film Materials = uncapped if gross negligence is shown, otherwise capped at 2× the standard cap.

---

### 6. Defect Notification Period Is Operationally Unrealistic

**Where:** Quality Agreement §5.2 (5 Business Days for Critical Defects)

**Issue.** As demonstrated by the Saltmarsh Hours dispute, five Business Days is insufficient for a distributor that may not perform a full theatrical QC screening until the DCP is loaded in a production server, which can take longer. Subtle defects (color-space shifts, audio sync errors of one frame) may not be apparent until a calibrated screening room playback.

**Recommended fix.** Extend to 10 Business Days for Critical Defects in DCPs, or provide that the period runs from the later of (a) 10 Business Days after delivery or (b) 3 Business Days after Customer's first calibrated QC screening. For KDMs, the 5-day period is appropriate because a KDM either works or it doesn't, and the test is immediate.

---

### 7. Watermarking System Change: Notice Only, No Consent Right

**Where:** Quality Agreement §7.2

**Issue.** "Supplier will notify Customer in writing at least thirty (30) days before it changes its watermarking vendor or system." There is no right to object, no requirement that the replacement system meet the same specifications (extraction from ≥5 minutes of camcorded content), and no transition period during which both systems operate in parallel.

For an awards-season distributor, the forensic watermark is the primary anti-piracy tool. A change to a less effective system could go undetected until a leak occurs.

**Recommended fix.** Amend to require: (a) the replacement system must meet or exceed the specifications in §7.2 (including the 5-minute extraction standard); (b) Customer has the right to object on reasonable grounds if the replacement does not meet those specifications; (c) a 60-day parallel-operation period during which both systems are active for new Screener campaigns.

---

### 8. Post-Termination Key Destruction Prevents Ongoing KDM Generation

**Where:** Quality Agreement §9.3; Agreement §§8.6, 14.5; Agreement §1.1 (Film Materials definition includes "content keys")

**Issue.** Content keys are defined as part of "Film Materials" (Agreement §1.1). On termination, §8.6 requires Supplier to return or destroy all Film Materials. Transition assistance under §14.5 lasts only 90 days and covers "bookings already confirmed." After 90 days, if Supplier has destroyed the content keys, Seirous cannot generate new KDMs for any encrypted DCP still in circulation (e.g., a film in a long tail run, a festival re-screening, or a late-window booking).

**Recommended fix.** Add a provision that, on termination, Supplier will (a) transfer all content keys and KDM signing certificates for Customer's Titles to Customer in a format Customer can use with a replacement key-management system, or (b) hold them in escrow for a period of at least two years post-termination, generating KDMs on Customer's request at Rate Card prices. Destruction should require Customer's written confirmation that it no longer needs the keys.

---

### 9. Sub-Processor Hosting vs. Facility Restriction

**Where:** Agreement §3.4 (Services performed only at QA-identified facilities); Agreement §8.7 (no subcontractor access to Film Materials without prior written consent); DPA Annex 3 (Northvale Cloud Services in Oregon/Virginia hosts Screener platform); Quality Agreement §3.1 (approved facilities: Primary and Recovery, both Burbank)

**Issue.** The Screener platform's infrastructure is hosted by Northvale Cloud Services in Oregon and Virginia (DPA Annex 3). If the Screener content (Film Materials) resides on or transits through that infrastructure, this appears to conflict with Agreement §3.4 (facilities restriction) and §8.7 (subcontractor consent for Film Materials access). The DPA is first in the order of precedence, but its sub-processor authorization is framed in terms of Personal Data processing, not Film Materials.

**Recommended fix.** Clarify in the next Order Form amendment or a side letter that (a) the Screener platform infrastructure at Northvale is an approved location for the storage and delivery of Screener Film Materials; (b) Northvale's access to Film Materials is consented to under §8.7; and (c) the content security obligations in Agreement §8.1 apply to Northvale's handling of that content. Alternatively, require Supplier to confirm in writing that Screener content is not stored at Northvale (only metadata and credentials are), in which case no amendment is needed.

---

## Priority 3 – Monitor / Negotiate on Renewal

### 10. Liability Cap May Be Inadequate for Content-Related Claims

**Where:** Agreement §11.1 (cap = 12 months of fees); §11.2 (exclusions)

**Issue.** At the $240,000 MAC, the cap is approximately $240,000. A single failed opening night (e.g., all DCPs in a wide release fail to decrypt) could generate exhibitor claims well in excess of that amount. The current exclusions from the cap (indemnity, gross negligence/fraud/wilful misconduct, Content Leaks [narrowly defined], payment obligations) do not cover ordinary negligence in service delivery.

**Recommended fix.** On renewal, seek to either (a) raise the cap to 24 months of fees or a fixed dollar amount (e.g., $1,000,000), or (b) add an exclusion for "Losses arising from Supplier's failure to deliver conforming Deliverables on or before the Delivery Date where the failure affects a Title's scheduled theatrical release." At minimum, ensure the insurance requirements in §12.1 (particularly the $5M cyber and $3M media E&O policies) are backstopped by a requirement that Supplier maintain those limits for the full Term plus any Renewal Term.

---

### 11. SCC Disputes Go to Irish Courts

**Where:** DPA §7.2(b) (SCC Clauses 17–18 governed by Irish law and courts); DPA §11.4 (Delaware law applies "except to the extent the SCCs provide otherwise")

**Issue.** If a data protection dispute arises under the SCCs (e.g., a GDPR data subject claim or a supervisory authority enforcement action), the forum is Ireland, not Delaware. This creates a split-forum risk: the same factual scenario (e.g., a security breach involving both Personal Data and Film Materials) could generate parallel proceedings in Delaware (contract claims) and Ireland (SCC/data protection claims).

**Recommended fix.** Low risk in practice (SCC disputes are rare between US-based parties processing US data), but on the next DPA renewal, consider whether the SCC module selection is still appropriate. If Seirous's international Screener campaigns shrink, the Restricted Transfer provisions may become inapplicable and the Irish forum clause would fall away.

---

### 12. Minimum Annual Commitment Not Prorated on Supplier-Initiated Termination

**Where:** Order Form §4.1

**Issue.** The MAC is not prorated for a short Contract Year "except where Customer terminates the Agreement under Section 14.1, 14.2 or 14.3." If *Supplier* terminates for Customer's breach (§14.1), or if the parties mutually agree to terminate, Customer still owes the full MAC for the partial year. This is a modest but real exposure.

**Recommended fix.** Add: "The Minimum Annual Commitment for a short Contract Year will be prorated on a daily basis where the Agreement is terminated by either party under Section 14.1, 14.2, or 14.3, or by mutual written agreement."

---

### 13. On-Call KDM Engineer: Only 4 Opening Weekends Included

**Where:** Order Form §6.4; Rate Card S1.2 ($185/hour for additional weekends)

**Issue.** If Seirous releases more than four titles with US theatrical openings in a Contract Year, the on-call KDM engineer costs $185/hour per additional opening weekend (Thursday–Sunday, 6 p.m. to midnight = up to 28 hours per weekend = up to $5,180 per additional weekend).

**Recommended fix.** On the next Order Form renewal, negotiate to include 6 or 8 opening weekends at no charge, given that an active independent distributor typically releases 4–8 titles per year. Alternatively, cap the on-call rate at $150/hour.

---

## Summary Table

| # | Issue | Document(s) | Risk Level | Action |
|---|---|---|---|---|
| 1 | Change of Control – no Supplier consent | Agreement §15.2; Order Form Recital B, §8.2 | **Critical** | Obtain consent before Lanternfield closing |
| 2 | Saltmarsh Hours – late Defect Notice | QA §5.2; Order Form §7.1 | **High** | Negotiate compromise; fix notification period |
| 3 | Security Incident excludes Film Materials | DPA §1.1; Agreement §§1.1, 8.3, 10.1(b) | **High** | Amend definition to include Film Materials |
| 4 | Customer indemnity "regardless of cause" | Agreement §10.2(b) | **High** | Reinstate Supplier-fault carve-out |
| 5 | Content Leak definition too narrow | QA §1.1; Agreement §11.2(c) | **Medium** | Broaden to cover all Film Materials |
| 6 | 5-Business-Day defect notice period | QA §5.2 | **Medium** | Extend to 10 BD or tie to first screening |
| 7 | Watermarking system change – no consent | QA §7.2 | **Medium** | Add spec-matching requirement + objection right |
| 8 | Key destruction post-termination | QA §9.3; Agreement §§8.6, 14.5 | **Medium** | Require key transfer or escrow |
| 9 | Sub-processor vs. facility restriction | Agreement §§3.4, 8.7; DPA Annex 3 | **Medium** | Clarify in writing / side letter |
| 10 | Liability cap adequacy | Agreement §11.1 | **Lower** | Negotiate on renewal |
| 11 | SCC Irish forum | DPA §7.2(b) | **Low** | Monitor |
| 12 | MAC not prorated (Supplier termination) | Order Form §4.1 | **Low** | Fix on next amendment |
| 13 | On-call KDM engineer limit | Order Form §6.4 | **Low** | Negotiate on renewal |

---

## Recommended Next Steps

1. **This week:** Draft a consent request to Supplier regarding the Lanternfield Change of Control. Time it to arrive well before the expected Q3 2026 closing. If Supplier is unresponsive, escalate through the §16.5 dispute resolution process.

2. **Before the next quarterly quality review (§5.4):** Prepare a position paper on the Saltmarsh Hours invoice for internal alignment. The deemed-acceptance problem is real; manage client expectations accordingly. Use the review to also raise the Security Incident definition gap and the §10.2(b) indemnity issue as proposed amendments.

3. **Q3 2026 (pre-closing):** Circulate a redline of the Order Form or a side letter addressing items 1, 3, 4, 8, and 9. Bundle them as "conditions to the Change of Control consent" to give Supplier an incentive to agree quickly.

4. **Renewal cycle (2028):** Address items 5, 6, 7, 10, 12, and 13 in the renewal negotiation, when there is more leverage and the relationship has (hopefully) settled into routine.