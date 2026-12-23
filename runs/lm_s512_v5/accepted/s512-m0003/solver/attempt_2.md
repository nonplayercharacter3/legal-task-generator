# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Seirous Releasing, LLC – Besund Cinema Labs Supply Agreement: Issue Identification and Recommended Fixes

---

## Priority 1 – Critical Exposure

### 1. Customer Indemnity for Exhibition Failures Is "Regardless of the Cause"

**Where:** Agreement §10.2(b); compare Draft v2 §10.2(b).

**Issue.** The executed Agreement requires Seirous to indemnify Supplier for any third-party claim "arising out of the exhibition, distribution, marketing or exploitation of any Title, **regardless of the cause**, including any claim by an exhibitor, festival, platform, sub-distributor or member of the audience alleging that a DCP, KDM or Subtitle File failed to play, decrypt, display or perform as intended."

The Draft v2 contained a critical carve-out: "except to the extent the claim arises from any matter for which Supplier is responsible under Section 10.1 or from any breach of this Agreement by Supplier." That carve-out was deleted in the final agreement. The word "exploitation" was also added, broadening the scope beyond "exhibition, distribution or marketing."

**Why it matters.** If a DCP fails to play at a theatre because of a Supplier encoding error, a bad KDM, or a defective subtitle file, the exhibitor or audience member sues Seirous, and Seirous must indemnify Supplier "regardless of the cause." Seirous would then need to turn around and sue Supplier for breach of warranty (§7.2(a)) or under the Supplier indemnity (§10.1(a)) to recover – a circular, costly process with no guarantee of recovery (subject to the liability cap in §11.1). For an independent distributor with limited reserves, a single high-profile exhibition failure at a festival or opening night could generate seven- or eight-figure exposure that the contract pushes entirely onto Seirous.

**Recommended fix.** Amend §10.2(b) to restore the Draft v2 carve-out: "except to the extent the claim arises from (i) any matter for which Supplier is responsible under Section 10.1, (ii) any breach of this Agreement or the Quality Agreement by Supplier, or (iii) any defect in a Deliverable that Supplier was obligated to correct under the Quality Agreement." If Supplier resists, at minimum add: "except to the extent the claim arises from Supplier's negligence or wilful misconduct."

---

### 2. Change of Control – Lanternfield Acquisition Will Trigger Supplier's Termination Right

**Where:** Agreement §15.2; §1.1 (definition of "Change of Control"); Order Form Recital B and §8.2.

**Issue.** Order Form Recital B records that Seirous Holdings, LLC (sole member of Seirous Releasing) has signed a Membership Interest Purchase Agreement with Lanternfield Media Partners, L.P., expected to close in Q3 2026. The definition of "Change of Control" in §1.1(a) captures "the acquisition by any person or group of persons acting in concert… of beneficial ownership of more than fifty percent (50%) of the voting interests of that party **or of any entity that directly or indirectly controls that party**." Lanternfield's acquisition of 100% of Seirous Holdings is a Change of Control of an entity that directly controls Seirous.

Section 15.2 provides: "Neither party may assign, delegate or otherwise transfer this Agreement or any of its rights or obligations under it, whether voluntarily, by operation of law, **by Change of Control** or otherwise, without the prior written consent of the other party." It further provides that if a party "undergoes a… Change of Control without the other party's prior written consent, the other party may terminate this Agreement on thirty (30) days' written notice."

The Order Form addresses the Lanternfield transaction only by updating notice details (§8.2). It does not obtain Supplier's consent to the Change of Control, does not waive the §15.2 termination right, and does not state that the transaction is permissible.

**Why it matters.** When Lanternfield closes, Supplier will have an immediate right to terminate the entire Agreement on 30 days' notice. This would disrupt all outstanding and future Orders, eliminate the capacity commitments in Order Form §2.2, and – as noted in Issue 4 below – trigger a non-prorated Minimum Annual Commitment for the remainder of the Contract Year. For a distributor in the middle of an awards season or release cycle, losing its mastering, KDM and screener provider on 30 days' notice is operationally catastrophic.

The Draft v2 contained an express carve-out: "A change in the ownership or control of a party is not an assignment for the purposes of this Section 15.2." That language was deleted in the final agreement, making the restriction absolute.

**Recommended fix.** Before the Lanternfield closing, obtain Supplier's written consent to the Change of Control under §15.2, documented in a side letter or amendment to the Order Form. The consent should state that (a) the transaction does not constitute an assignment or breach, (b) Supplier waives its §15.2 termination right with respect to this transaction, and (c) the Agreement continues on its existing terms. If Supplier conditions consent on commercial concessions (e.g., a MAC increase), negotiate those terms now while Seirous has leverage, rather than after closing when Supplier holds the termination card.

---

### 3. "The Saltmarsh Hours" Re-Mastering Invoice – Likely Missed the Defect Notice Deadline by One Day

**Where:** Order Form §7.1; Quality Agreement §5.2, §1.1 (definition of "Defect Notice"), Annex B.1(d)–(e).

**Issue.** The facts recorded in Order Form §7.1:

- Delivery Date of the DCP: **March 9, 2026** (a Monday).
- Customer's defect notification: **March 19, 2026** (a Thursday).
- Supplier's re-delivery: March 31, 2026.
- Supplier's invoice: $38,500 (Invoice No. BCL-26-0388), "calculated at Rate Card prices."
- Customer disputes the invoice in full under Agreement §6.4.

The defects (intermittent macroblocking in reels 3 and 5; color-space shift in the final reel) are unambiguously **Critical Defects** under Quality Agreement Annex B.1(d) ("visible picture artifacts, including macroblocking") and B.1(e) ("color-space errors, including… visible color or luminance shifts").

Under Quality Agreement §5.2, Customer must give a Defect Notice "within five (5) Business Days after the Delivery Date." Counting from March 9 (Monday):

| Business Day | Date |
|---|---|
| 1 | March 10 (Tue) |
| 2 | March 11 (Wed) |
| 3 | March 12 (Thu) |
| 4 | March 13 (Fri) |
| 5 | March 16 (Mon) |

The deadline expired at the close of Business Day 5: **March 16, 2026**. Customer notified on **March 19, 2026** – the sixth Business Day.

Section 5.2 provides: "Any Critical Defect for which Customer does not give a Defect Notice within that period is **deemed accepted**, and any re-mastering, correction or re-delivery that Customer requests in respect of it will be charged at the rates in the Rate Card."

**Additional complication – Defect Notice delivery requirements.** The definition of "Defect Notice" in Quality Agreement §1.1 requires notice "by email from Customer's primary technical contact **to Supplier's Scheduling Desk and account management contacts**." Order Form §7.1(b) states only that "Customer notified Supplier by email from its designated technical contact." It does not confirm that the email was sent to *both* required recipients (scheduling@besundcinemalabs.com *and* accounts@besundcinemalabs.com / Priya Natarajan). If the notice went to only one, it may not qualify as a valid Defect Notice at all, regardless of timing.

**Rate Card discrepancy.** The invoice is $38,500 "calculated at Rate Card prices." However, Schedule 1 S1.1 lists "Feature re-master (partial), per reel" at $1,350 and "Feature re-master (full)" at $6,800 per version. A partial re-master of three affected reels would be $4,050; a full re-master would be $6,800. Even adding QC playback ($750) and encryption ($150), the total is well under $6,000. The $38,500 figure is not readily reconcilable with the Rate Card as printed, which independently supports Seirous's dispute.

**Why it matters.** If the Defect Notice was late (or procedurally defective), the defects are "deemed accepted" and Supplier is contractually entitled to charge for the re-master. The $38,500 invoice would be valid, and Seirous's good-faith dispute under §6.4 could fail. Seirous would also lose the argument that the re-master was performed at no charge as a matter of course.

**Recommended fix.**

1. **Immediately verify** whether the March 19 email was sent to both the Scheduling Desk *and* the account management contact, and whether it was sent by the primary technical contact (Kieran Moss). Preserve all email headers.
2. **Develop the "deemed accepted" argument.** Even if the notice was one day late, argue that (a) Supplier was on actual notice of the defects and performed the re-master without objection to the chargeability at the time, (b) Supplier's acceptance of the re-master request and performance of the work constituted a waiver of the deadline, and (c) the Rate Card does not support the $38,500 figure, so even if chargeable, the amount is wrong.
3. **Request the itemization** of Invoice BCL-26-0388. If it cannot be reconciled to Schedule 1, the invoice is not properly stated under Agreement §6.2 and the dispute is strengthened.
4. **Going forward:** Implement an internal protocol requiring Defect Notices to be sent to *both* named recipients within 4 Business Days of delivery (leaving a one-day buffer), with automated calendar alerts tied to each Delivery Date.

---

## Priority 2 – Significant Structural Gaps

### 4. "Content Leak" Definition Is Too Narrow to Protect Seirous

**Where:** Quality Agreement §1.1; Agreement §11.2(c), §14.3; compare Draft v2 §1.1 ("Security Incident"), §14.3.

**Issue.** "Content Leak" is defined as "the unauthorized **public availability** of a **Screener** that is **traceable through the Forensic Watermark to Supplier Personnel**."

This definition has four limiting elements, each of which creates a gap:

| Element | Gap |
|---|---|
| "Screener" only | Does not cover DCPs, source masters, KDMs, Subtitle Files, or any other Film Material. A stolen DCP master is not a "Content Leak." |
| "Public availability" | Does not cover unauthorized copying, internal theft, or transfer to a third party that has not yet been made public. |
| "Traceable through the Forensic Watermark" | If the watermark cannot be extracted (e.g., heavy re-encoding, short clip), the incident is not a Content Leak even if it originated at Supplier. |
| "To Supplier Personnel" | Does not cover leaks by approved subcontractors, cloud hosting providers, or other third parties with access. |

The consequences of this narrow definition are severe because it is the trigger for:
- **Uncapped liability** (Agreement §11.2(c): the liability cap does not apply to "Losses arising from a Content Leak"); and
- **Immediate termination right** (Agreement §14.3: Customer may terminate "if a Content Leak occurs").

For any security breach that falls outside the definition – which is most breaches – Seirous is limited to the general liability cap (Fees paid or payable in the preceding 12 months, likely $240,000–$400,000) and must prove a "material breach" of Section 8 to terminate.

The Draft v2 used a much broader "Security Incident" definition: "any actual or reasonably suspected unauthorized access to, or acquisition, copying, use, disclosure, alteration, loss or destruction of, **any Film Materials or Personal Data** in the possession, custody or control of Supplier or any Supplier Personnel." The final agreement replaced this with the DPA's narrow Personal-Data-only definition and the Quality Agreement's Screener-only "Content Leak."

**Why it matters.** Seirous's most valuable assets are its source masters and DCPs. A breach that exposes a pre-release DCP to a piracy network – before it is publicly available, or if the watermark cannot be traced to a specific Supplier employee – would not be a "Content Leak." Seirous would be capped at roughly one year's Fees for what could be a multi-million-dollar loss.

**Recommended fix.** Amend the Quality Agreement definition of "Content Leak" (or add a parallel defined term "Film Material Security Breach") to cover: "any unauthorized access to, acquisition, copying, disclosure, alteration, loss or destruction of any Film Materials in the possession, custody or control of Supplier or any Supplier Personnel or approved subcontractor, whether or not such Film Materials become publicly available." Extend the §11.2(c) and §14.3 triggers to this broader term. If Supplier resists expanding "Content Leak" itself, create a new category with the same uncapped-liability and termination consequences.

---

### 5. "Security Incident" Covers Only Personal Data – Film Material Breaches Have No Defined Category

**Where:** Agreement §1.1 ("Security Incident" has the meaning given in the DPA); DPA §1.1; Agreement §8.3, §10.1(b).

**Issue.** The Agreement defines "Security Incident" by reference to the DPA, which limits it to "a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or access to, **Personal Data**." A breach that compromises Film Materials (e.g., DCPs, source masters, content keys) but does not involve Personal Data is not a "Security Incident" under the defined term.

This creates a gap in several provisions:
- **§8.3 (Notification):** "Supplier will notify Customer in writing within twenty-four (24) hours after becoming aware of any Security Incident affecting Film Materials." Read literally, this requires the incident to be both a "Security Incident" (i.e., a Personal Data breach) *and* to affect Film Materials. A pure Film Material breach (no Personal Data involved) triggers no 24-hour notification obligation under this clause.
- **§10.1(b) (Supplier Indemnity):** Supplier indemnifies for "any Security Incident." If the incident doesn't involve Personal Data, there's no indemnity.
- **§11.2(c) (Uncapped Liability):** Applies only to "Content Leak" (see Issue 4). A Film Material breach that isn't a Content Leak and isn't a Security Incident falls within the cap.

**Why it matters.** Content keys and DCPs are the crown jewels. A ransomware attack on Supplier's mastering systems that encrypts Seirous's source masters but doesn't exfiltrate any recipient emails would not be a "Security Incident" (no Personal Data) and would not be a "Content Leak" (no Screener, no public availability, no watermark trace). Seirous would have no 24-hour notification right, no indemnity, no uncapped liability, and no immediate termination right – only a general breach of contract claim subject to the cap.

**Recommended fix.** Add a defined term "Film Material Security Event" (or similar) to the Agreement covering any unauthorized access to, acquisition, copying, disclosure, alteration, loss or destruction of Film Materials. Extend the 24-hour notification obligation (§8.3), the Supplier indemnity (§10.1(b)), and the uncapped liability carve-out (§11.2) to this new term. Alternatively, amend the DPA definition of "Security Incident" to encompass both Personal Data and Film Materials, with the understanding that the DPA's Personal-Data-specific obligations (Data Subject rights, regulator notification) apply only to the Personal Data component.

---

### 6. Supplier Indemnity for Section 8 and 9 Breaches Was Deleted

**Where:** Agreement §10.1(b); compare Draft v2 §10.1(b).

**Issue.** Draft v2 §10.1(b) provided that Supplier indemnifies Customer for claims "arising out of any Security Incident **or any breach by Supplier of Section 8 or Section 9**." The final Agreement §10.1(b) indemnifies only for "any Security Incident" (which, per Issue 5, means only Personal Data breaches).

The indemnity for breach of Section 8 (Content Security) and Section 9 (Confidentiality) – to the extent those breaches don't constitute a "Security Incident" – was silently deleted.

**Why it matters.** If Supplier's security program fails (e.g., it allows a contractor to copy DCPs to a personal drive, in breach of §8.1(e)) and a third party (a piracy group, a competing distributor) sues Seirous for the resulting harm, Seirous has no indemnity from Supplier. It must pursue a direct breach of contract claim, subject to the liability cap, and bear the cost of defending the third-party suit in the interim.

**Recommended fix.** Restore the Draft v2 language in §10.1(b): "any Security Incident or any breach by Supplier of Section 8 or Section 9." At minimum, add "or any breach by Supplier of Section 8" to capture content security failures.

---

### 7. Minimum Annual Commitment Not Prorated If Supplier Terminates Under §15.2

**Where:** Order Form §4.1; Agreement §15.2.

**Issue.** Order Form §4.1 provides that if a Contract Year is shortened by termination, the MAC "is not prorated, **except where Customer terminates the Agreement under Section 14.1, 14.2 or 14.3**." The exception covers only Customer's termination rights. It does not cover:
- Supplier's termination for Customer's breach (§14.1, exercised by Supplier);
- Supplier's termination for Customer's insolvency (§14.2, exercised by Supplier);
- **Supplier's termination under §15.2** (for unauthorized Change of Control); or
- Mutual expiry at the end of a term (though this wouldn't create a short year).

If Supplier terminates under §15.2 after the Lanternfield closing (see Issue 2), Seirous would owe the full $240,000 MAC for the remainder of that Contract Year, even though it no longer has the benefit of the Agreement.

**Why it matters.** This compounds the Change of Control issue. Not only could Supplier walk away, but Seirous could be on the hook for up to $240,000 in MAC shortfall for a year in which it received no (or reduced) services.

**Recommended fix.** Amend Order Form §4.1 to prorate the MAC where the Agreement is terminated by *either party* under §14.1, §14.2, §14.3, or §15.2. Alternatively, add: "The Minimum Annual Commitment for any Contract Year in which the Agreement is terminated other than by Customer's election shall be prorated on a daily basis for the portion of the Contract Year elapsed."

---

## Priority 3 – Important but Manageable

### 8. Order of Precedence Places Quality Agreement Last

**Where:** Agreement §1.3.

**Issue.** The precedence order is: (1) DPA, (2) Order Form, (3) Agreement, (4) Quality Agreement. If any provision of the Quality Agreement conflicts with the Agreement, the Agreement controls. The Quality Agreement contains many of Seirous's key operational protections: defect classification (Annex B), remediation times (§5.5), service credits (§6.4), incident response protocol (§8), and business continuity requirements (§9).

**Why it matters.** In a dispute over, e.g., whether a particular defect is "Critical" or "Major," or whether a remediation time has been met, Supplier could argue that the Agreement's general language (which is less specific) controls over the Quality Agreement's detailed provisions. This is an unusual and customer-unfavorable precedence order – typically the most specific document controls.

**Recommended fix.** Amend §1.3 to provide: "In the event of a conflict between this Agreement and the Quality Agreement on matters within the Quality Agreement's scope (technical specifications, quality control, delivery, acceptance, defect remediation, service levels, incident response and business continuity), the Quality Agreement controls." Alternatively, move the Quality Agreement above the Agreement in the precedence order.

---

### 9. No Termination Right for Chronic Service Level Failure

**Where:** Quality Agreement §5.8, §6.2, §6.4; Agreement §14.

**Issue.** The Agreement provides termination rights only for: material breach (§14.1), insolvency (§14.2), Content Leak or material Section 8 breach (§14.3), or unauthorized assignment/Change of Control (§15.2). There is no right to terminate for persistent failure to meet service levels.

Quality Agreement §5.8 requires an escalation meeting if 3+ Critical Defects occur across different Titles in 90 days, but the consequence is only a "remediation plan for Customer's review" – not termination. Service credits (§6.4) are capped at 25% of the affected Deliverable's Fees and are expressly "not Customer's exclusive remedy," but they provide no exit.

**Why it matters.** If Supplier chronically misses delivery dates (e.g., 95–97% on-time vs. the 98% SLA), produces recurring Major Defects, or provides slow KDM support, Seirous is locked in for the full term (3 years, auto-renewing for 3-year periods) with only modest service credits as compensation. For a distributor with hard release dates, this is operationally unacceptable.

**Recommended fix.** Add a provision (in the Quality Agreement or Order Form) stating: "If Supplier fails to meet the on-time delivery service level in Section 6.2 of the Quality Agreement for three (3) consecutive calendar quarters, or if the escalation meeting under Section 5.8 results in a remediation plan that Customer reasonably rejects, Customer may terminate the Agreement or any affected Order on thirty (30) days' written notice without liability for the Minimum Annual Commitment for the remainder of the Contract Year."

---

### 10. Translation Errors That Change Meaning Are Not Clearly Classified

**Where:** Quality Agreement Annex B.1(g), B.2(c).

**Issue.** Annex B.1(g) lists as Critical: "missing, mistimed or illegible subtitles, or subtitles in the wrong language." Annex B.2(c) lists as Major: "translation errors that do not change meaning." By negative implication, a translation error that *does* change meaning should be Critical – but it is not explicitly listed in B.1.

**Why it matters.** If a subtitle in a foreign-language version conveys the wrong meaning (e.g., a character says "I love you" but the subtitle reads "I hate you"), and this is discovered after the 5-Business-Day inspection window, Seirous could argue it is a Critical Defect (by implication) while Supplier argues it is at most a Major Defect (because B.1 doesn't explicitly list it). The classification determines whether the re-work is free or chargeable.

**Recommended fix.** Amend Annex B.1(g) to add: "or subtitles that, through translation error, convey a meaning materially different from the source dialogue." This removes the ambiguity.

---

### 11. DPA – Split Jurisdiction for SCC Disputes (Ireland vs. Delaware)

**Where:** DPA §7.2(b), §11.4.

**Issue.** For Restricted Transfers subject to the GDPR, the SCCs provide that "Clauses 17 and 18 are governed by the law of, and disputes are resolved by the courts of, **Ireland**." DPA §11.4 acknowledges this: the DPA is governed by Delaware law "except to the extent the Standard Contractual Clauses provide otherwise."

**Why it matters.** If a data protection dispute arises involving EU/UK Screener recipients (e.g., an awards voter in France whose data was mishandled), the dispute may need to be litigated in Irish courts under Irish/EU law, while all other commercial disputes go to Delaware. This creates a two-front litigation risk and increases the cost of enforcing data protection rights.

**Recommended fix.** This is difficult to change (the SCCs are a standard EU instrument), but Seirous should be aware of the risk and ensure its insurance program (media liability / E&O) covers data protection claims in EU jurisdictions. Consider whether the $5M cyber liability policy in Agreement §12.1(c) expressly covers SCC-related claims. If not, request a confirmation from Supplier's insurer.

---

### 12. Gap Between Agreement Effective Date and Quality Agreement Effective Date

**Where:** Agreement (Effective Date: November 3, 2025); Quality Agreement (QA Effective Date: December 1, 2025).

**Issue.** The Quality Agreement is incorporated into the Agreement by reference (§5.1) and governs "technical specifications, quality control, delivery, acceptance, defect remediation and incident response" (Agreement §1.1, definition of "Quality Agreement"). However, it did not take effect until December 1, 2025 – 28 days after the Agreement.

If any Orders were placed or Deliverables produced between November 3 and December 1, 2025, the Quality Agreement's specifications, defect procedures, service levels and remediation times would not technically apply. The Agreement's general obligations (§3.1: perform in accordance with "the Specifications," which includes "the technical specifications set out in the Quality Agreement") would be inoperative for that period because the Quality Agreement was not yet in effect.

**Why it matters.** This is likely a minor issue in practice (the parties were probably still ramping up), but if any defect or dispute arises from work performed in that window, Supplier could argue that the Quality Agreement's detailed protections (defect classification, remediation times, service credits) did not apply.

**Recommended fix.** Confirm whether any Orders were accepted or Deliverables produced between November 3 and December 1, 2025. If so, document that the parties intended the Quality Agreement's terms to apply retrospectively to that period, or execute a brief confirmatory amendment stating that the Quality Agreement applies to all Services performed under the Agreement from the Effective Date.

---

## Priority 4 – Housekeeping and Monitoring Items

### 13. NDA Expires August 12, 2027 – Confirm Sample Content Return

**Where:** NDA §8.1 (2-year term from August 12, 2025); §6.1–6.2; Schedule 1, S1.2.

**Issue.** The NDA expires on August 12, 2027 (two years from the NDA Effective Date), unless terminated earlier. Section 6.1 requires return or destruction of all Confidential Information "on expiry or termination." Section 6.2 requires Besund to certify destruction of Sample Content, signed by an officer.

**Why it matters.** If Besund still holds any Sample Content (test DCPs, test Screeners, proxies) at the NDA expiry date, it must return or destroy it and certify. Failure to do so would be a breach of the NDA, with obligations continuing under §8.2(a) "for as long as Besund or any of its Representatives retains any Sample Content." Seirous should proactively request the Sample Content Log (Schedule 1, S1.2) and the destruction certificate before August 2027.

**Recommended fix.** Calendar a reminder for June 2027 to request the Sample Content Log and confirm disposition of all items. If any Sample Content is still needed for the commercial relationship, it should be transitioned under the Agreement's confidentiality provisions (§9) rather than the NDA.

---

### 14. Auto-Renewal – 120/90-Day Non-Renewal Window

**Where:** Order Form §3.2.

**Issue.** The Agreement auto-renews for successive 3-year terms unless either party gives notice of non-renewal "not more than 120 days and not less than 90 days before the end of the Initial Term or the then-current Renewal Term." The Initial Term ends November 2, 2028. The non-renewal notice window is therefore approximately **May 6, 2028 through June 5, 2028** (90–120 days before November 2, 2028).

**Why it matters.** If Seirous misses this narrow 30-day window, it is locked in for another 3 years. Given the Change of Control issue (Lanternfield), Seirous's parent may want the flexibility to reassess the relationship post-acquisition.

**Recommended fix.** Calendar the non-renewal notice window immediately (set reminders for March 2028 and April 2028). If Seirous wants the option to exit at the end of the Initial Term, it should be prepared to issue non-renewal notice by May 6, 2028 at the latest.

---

### 15. Volume Discount Threshold May Be Unreachable

**Where:** Order Form §5.5.

**Issue.** The 3% volume discount applies only if Qualifying Fees exceed $400,000 in a Contract Year. The MAC is $240,000. Seirous would need to spend 67% above its minimum commitment to trigger any discount. For an independent distributor, this may not be realistic in every year.

**Why it matters.** The discount structure provides no incentive for moderate growth (e.g., spending $300,000–$399,999 earns no discount). It is all-or-nothing at the $400,000 line.

**Recommended fix.** In the next renewal negotiation, request a tiered discount structure (e.g., 2% above $300,000; 3% above $400,000; 5% above $500,000) or a lower threshold. This is a commercial point, not urgent.

---

### 16. Confirm Insurance Certificates Received

**Where:** Agreement §12.2.

**Issue.** Supplier was required to provide certificates of insurance "on the Effective Date and at each renewal." There is no indication in the folder that certificates were delivered on November 3, 2025, or at any subsequent renewal.

**Why it matters.** Without certificates, Seirous cannot verify that Supplier is actually maintaining the required coverage (particularly the $5M cyber liability and bailee's coverage, which are Seirous's primary recourse for a major content loss).

**Recommended fix.** Request current certificates of insurance from Supplier immediately, confirming all six policy types in §12.1 with the stated limits. Calendar annual follow-up at each policy renewal.

---

## Summary Table

| # | Issue | Document / Section | Priority | Action Needed |
|---|---|---|---|---|
| 1 | Customer indemnity "regardless of cause" | Agreement §10.2(b) | **Critical** | Amend to restore Supplier-fault carve-out |
| 2 | Change of Control / Lanternfield | Agreement §15.2; Order Form Recital B | **Critical** | Obtain Supplier consent before closing |
| 3 | Saltmarsh defect notice – 1 day late | Order Form §7.1; QA §5.2 | **Critical** | Verify notice compliance; develop waiver argument |
| 4 | "Content Leak" too narrow | QA §1.1; Agreement §11.2(c), §14.3 | **High** | Broaden definition or create parallel term |
| 5 | "Security Incident" = Personal Data only | Agreement §1.1; DPA §1.1 | **High** | Add Film Material Security Event definition |
| 6 | Supplier indemnity for §8/9 breach deleted | Agreement §10.1(b) | **High** | Restore Draft v2 language |
| 7 | MAC not prorated on §15.2 termination | Order Form §4.1 | **High** | Amend to prorate on any involuntary termination |
| 8 | QA ranks last in precedence | Agreement §1.3 | **Medium** | Amend precedence for QA-scope matters |
| 9 | No termination for chronic SLA failure | QA §5.8, §6.2; Agreement §14 | **Medium** | Add termination right after 3 consecutive failed quarters |
| 10 | Translation error classification gap | QA Annex B.1(g), B.2(c) | **Medium** | Add explicit Critical Defect for meaning-changing errors |
| 11 | SCC disputes in Irish courts | DPA §7.2(b), §11.4 | **Low** | Confirm insurance coverage; be aware of risk |
| 12 | 28-day gap before QA effective | Agreement; QA (effective dates) | **Low** | Confirm no Orders in Nov 2025 gap; if any, execute confirmatory amendment |
| 13 | NDA expires Aug 2027 | NDA §8.1, §6 | **Low** | Calendar request for Sample Content Log and destruction cert |
| 14 | Auto-renewal window May–Jun 2028 | Order Form §3.2 | **Low** | Calendar non-renewal decision deadline |
| 15 | Volume discount threshold | Order Form §5.5 | **Low** | Negotiate tiered structure at renewal |
| 16 | Insurance certificates | Agreement §12.2 | **Low** | Request current certificates now |

---

*Prepared from the six documents in the matter folder. All section references are to the executed versions unless otherwise noted. The Draft v2 (October 2025) is referenced for comparison purposes only and is not a binding document.*