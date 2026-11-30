# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Fainind Battery Recovery, Inc. – Dregor Systems LLC Software License: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all seven documents in the matter folder. The arrangement is broadly well-drafted in Fainind's favor on data protection, service levels and process-control continuity. However, three issues are critical and require immediate attention ahead of the Norvane Metals Corp. merger closing (expected Q1 2027), and several secondary issues warrant negotiation or operational follow-up.

---

## CRITICAL ISSUES

### 1. Change of Control Consent Not Obtained

**Where:** First Amendment, Recital B; Software License Agreement §14.2.

**Facts.** Recital B of the First Amendment (dated November 16, 2026) acknowledges that Fainind entered into an Agreement and Plan of Merger with Norvane Metals Corp. on October 20, 2026, with closing expected in Q1 2027. Section 14.2 of the Agreement provides that any Change of Control of Licensee "shall be deemed an assignment of this Agreement by Licensee for the purposes of Section 14.1 and shall require Licensor's prior written consent." It defines Change of Control to include "the acquisition by any person or group of persons acting in concert, directly or indirectly, of beneficial ownership of more than fifty percent (50%) of the voting securities of Licensee." The consequence of a Change of Control without consent: "Licensor may terminate this Agreement upon thirty (30) days' written notice to Licensee."

**Why it matters.** The merger with Norvane will almost certainly constitute a Change of Control under §14.2(b). The First Amendment—signed ten days after the non-renewal notice and while the merger was already agreed—does not seek, obtain, or even reference Dregor's consent to the Change of Control. If the merger closes without that consent, Dregor holds a termination right exercisable on 30 days' notice. Given that the Ohio Facility go-live is targeted for approximately April 2027 (First Amendment §3.4: five months after the November 16, 2026 Amendment Effective Date), a Dregor termination post-closing would strand Fainind mid-implementation with no contractual basis for continued Platform access.

**Recommended fix.** Before the Norvane merger closes, obtain Dregor's written consent to the Change of Control. This should be documented in a second amendment or a standalone consent letter that (a) expressly consents to the merger, (b) confirms the Agreement (as amended) continues in full force and effect post-closing, and (c) clarifies that the merged entity (or Fainind as surviving entity) is the continuing Licensee. If Dregor conditions consent on commercial changes (e.g., fee adjustment), negotiate those terms in the same instrument. Do not allow the merger to close without this consent in hand.

---

### 2. Non-Renewal Notice Appears to Be Late; Agreement Status Is Uncertain

**Where:** First Amendment, Recital C; Software License Agreement §12.2.

**Facts.** Section 12.2 provides that the Agreement renews for automatic successive two-year Renewal Terms "unless either Party gives the other Party written notice of non-renewal at least one hundred twenty (120) days before expiration of the then-current term." The Initial Term is three years from February 1, 2024 (Agreement §12.1), expiring January 31, 2027. One hundred twenty days before January 31, 2027 is approximately October 3, 2026. Recital C of the First Amendment states: "Licensee delivered to Licensor a written notice of non-renewal under Section 12.2 of the Agreement dated November 6, 2026. Each Party reserves all of its rights with respect to that notice."

November 6, 2026 is only 86 days before January 31, 2027—34 days short of the required 120. The notice appears to be late and therefore ineffective to prevent renewal. The "reserves all rights" language confirms the issue is unresolved.

**Why it matters.** This creates a direct conflict with the First Amendment's purpose. Fainind is investing $102,000 in Implementation Fees and $148,000 per year in Ohio Facility Fees to bring the Warren Recovery Facility online (targeted ~April 2027). If the non-renewal notice is invalid, the Agreement auto-renews for two years (through January 31, 2029), locking Fainind in at the current fee levels—which may be acceptable but eliminates leverage to renegotiate post-merger. If the notice is somehow deemed valid (e.g., Dregor waives the timing defect), the Agreement ends January 31, 2027, and the Ohio Facility implementation has no contractual home. Either outcome is problematic without a clear, agreed resolution. The ambiguity also complicates the Change of Control consent discussion (Issue 1) because Dregor's leverage depends on whether it can simply let the Agreement lapse.

**Recommended fix.** Resolve the non-renewal notice issue in writing before the merger closes. Two options:
- **If Fainind intends to continue the relationship** (most likely, given the Ohio investment): Have Dregor confirm in writing that it treats the November 6, 2026 notice as withdrawn or ineffective, and that the Agreement will renew (or, preferably, that the parties will negotiate a new term structure post-merger). Alternatively, amend §12.2 to extend the non-renewal notice deadline or to confirm the current term.
- **If Fainind genuinely intends to exit** after the Initial Term: Confirm the notice is valid (Dregor would need to waive the timing defect) and negotiate a transition plan under §12.6 that accommodates the Ohio Facility go-live. This is the less likely scenario given the First Amendment's structure.

In either case, the "reserves all rights" recital is insufficient. The parties need a clean, operative provision stating the Agreement's status through and beyond January 31, 2027.

---

### 3. Uncapped Licensee Indemnity for Facility Operations

**Where:** Software License Agreement §10.2(c)–(d), read with §11.4(a).

**Facts.** Section 10.2(c) requires Fainind to indemnify Dregor against "any claim relating to fire, explosion, thermal runaway, personal injury, death or property damage occurring at or emanating from a Licensed Facility." Section 10.2(d) extends this to "any actual or alleged violation of environmental, health and safety, hazardous-materials, waste-management or transportation laws, permits or regulations by Licensee, its Affiliates or their contractors, and any release or threatened release of hazardous substances at, on, under or from any Licensee facility." Critically, §11.4(a) carves "Licensee's obligations under Section 10.2" out of both the indirect-damages exclusion (§11.1) and the liability cap (§11.3). Fainind's indemnity exposure to Dregor is therefore **uncapped**.

**Why it matters.** Battery recycling and black-mass processing are inherently hazardous operations. Thermal runaway events, lithium dust explosions, and chemical releases are known industry risks. The indemnity in §10.2(c)–(d) is not limited to claims *caused by* Fainind's operations—it covers any claim "relating to" or "occurring at or emanating from" a Licensed Facility. If a thermal runaway event is partly attributable to a process-control setpoint transmitted by the Platform (see Agreement §3.5; Schedule 1, Part 3(c)), Fainind would still owe Dregor an uncapped indemnity under §10.2(c), while Dregor's own liability to Fainind for the same event would be capped at 12 months of fees (~$560,000) under §11.3. The risk allocation is heavily asymmetric.

Additionally, with the addition of the Ohio Facility (which includes black-mass *storage*, per First Amendment §2.2), the physical footprint and hazard profile increase.

**Recommended fix.** Negotiate a second amendment (or include in the Change of Control consent instrument) that:
- Adds a carve-out from §10.2(c)–(d) for claims to the extent caused by or resulting from Dregor's negligence, gross negligence, or the Platform's process-control instructions;
- Or, at minimum, subjects §10.2(c)–(d) to a super-cap (e.g., 3× the annual Fees) rather than leaving it fully uncapped;
- Clarifies that §10.2(c) does not apply where the claim is also subject to Dregor's indemnity under §10.1 or to Dregor's liability under §11 (i.e., no double recovery by Dregor).

If Dregor resists, ensure Fainind's own insurance program (property, environmental, liability) is sized to absorb the uncapped indemnity exposure, and confirm that Dregor's Technology E&O / cyber policy (see Issue 5 below) would respond to a Platform-caused incident before Fainind's indemnity is triggered.

---

## HIGH-PRIORITY ISSUES

### 4. Split Governing Law and Forum (Agreement vs. DPA)

**Where:** Software License Agreement §16.3 (New York law; New York County courts); DPA §10.1 (Delaware law); DPA §10.2 (Court of Chancery of Delaware, or Superior Court / District of Delaware).

**Why it matters.** Section 16.6 of the Agreement gives the DPA precedence "as to the processing of Personal Data." In a Security Incident involving Personal Data (e.g., a breach of battery-owner records described in DPA Annex A, §4(c)), the dispute could implicate both the Agreement's security provisions (§8) and the DPA's incident obligations (§7). The parties would face the prospect of parallel or sequential proceedings in New York and Delaware under different substantive laws. This increases defense costs and creates the risk of inconsistent outcomes. The Term Sheet (§13.3) contemplated a single New York forum for the Definitive Agreement; the DPA's Delaware choice was not flagged.

**Recommended fix.** Seek to conform the DPA's governing law and forum to New York (matching the Agreement), or at minimum add a provision permitting the parties to consolidate related claims in a single forum. If Dregor resists (Delaware is its state of organization), consider a provision that, where a single incident gives rise to claims under both the Agreement and the DPA, the Agreement's forum clause governs all such claims.

---

### 5. Claims-Made Technology E&O / Cyber Policy – Continuity Risk

**Where:** Certificate of Insurance §4.2 (policy MSI-TEO-5530918, claims-made and reported, retroactive date 03/01/2019, policy period 07/01/2026–07/01/2027); Certificate §9.2; Agreement §15.1 (insurance required "during the Term and for at least two (2) years thereafter").

**Why it matters.** The Technology E&O / Network Security / Privacy policy is the primary coverage for a data breach or Platform failure causing loss to Fainind. It is written on a **claims-made and reported** basis. The current policy period ends July 1, 2027. If the Agreement renews (see Issue 2), the Term extends to at least January 31, 2029, and §15.1 requires insurance for two years thereafter (to at least January 31, 2031). For claims-made coverage to respond, a claim must be both made *and reported* during the policy period (or an applicable extended reporting period). If Dregor lets the current policy lapse or replaces it with a new policy carrying a later retroactive date, there is a coverage gap for incidents that occur after July 1, 2027 but are not reported until later.

The certificate notes an "optional extended reporting period of up to thirty-six (36) months" (Certificate §4.2.2), but this is optional and its terms are stated in the policy, not the certificate. Fainind has no visibility into whether Dregor will purchase it.

Additionally, Fainind is **not** an additional insured under this policy (Certificate §4.2: "Additional Insured: No"). Fainind's recovery for a Dregor-caused data breach depends on Fainind's own contractual claim against Dregor, which is then subject to Dregor's insurance.

**Recommended fix.**
- Require Dregor to provide, as a condition of the Change of Control consent or in a second amendment, a written commitment (or rider to the certificate) that it will maintain claims-made Technology E&O / cyber coverage with a retroactive date no later than 03/01/2019 for the full period required by §15.1 (Term + 2 years).
- Request that the certificate be supplemented to confirm the extended reporting period will be purchased at each renewal, or that the new policy will carry the same retroactive date.
- Confirm with Fainind's own cyber insurer that Fainind's policy will respond to a first-party data breach even if Dregor's claims-made policy has a gap (i.e., no subrogation issue).

---

### 6. Ohio Workers' Compensation – No Third-Party Cancellation Notice

**Where:** Certificate §4.3.2; Certificate Annex B (footnote); Agreement §15.2.

**Facts.** Ohio is a monopolistic workers' compensation state. Dregor's Ohio coverage is through the Ohio Bureau of Workers' Compensation (Policy No. 2091447-0). The certificate expressly states: "The Ohio BWC does not issue notice of cancellation endorsements to third parties." The employer's liability stop-gap for Ohio is provided by Endorsement BWC-SG-OH to the Texas policy (Certificate Annex A, §A.7), which does carry a 30-day notice endorsement (WC 42 06 01 (TX)).

**Why it matters.** Section 15.2 of the Agreement requires Dregor to give Fainind "at least thirty (30) days' prior written notice of the cancellation or non-renewal of any required policy that is not replaced without a lapse in coverage." The Ohio BWC workers' compensation policy cannot provide that notice. If Dregor's Ohio BWC coverage is cancelled (e.g., for non-payment) and Dregor's personnel are on site at the Warren Recovery Facility performing implementation or support, those workers would be unprotected, and Fainind could face a gap in the indemnity chain for a workplace injury.

**Recommended fix.** This is a gap that cannot be fully cured by contract (the Ohio BWC simply does not issue third-party notices). Mitigations:
- Require Dregor to provide Fainind with a copy of its Ohio BWC policy or a certificate from the Ohio BWC confirming active coverage, renewed annually.
- Add a representation in a second amendment that Dregor will notify Fainind within five Business Days of becoming aware of any lapse or cancellation of its Ohio BWC coverage.
- Confirm that Fainind's own workers' compensation / employer's liability policy covers Dregor personnel on site (most site-access provisions in industrial settings require the host to confirm this).

---

### 7. Security Incident Cost Reimbursement Subject to Liability Cap

**Where:** DPA §7.5 (reimbursement of notification and credit-monitoring costs); DPA §12.1 (liability subject to Agreement §11); Agreement §11.3 (cap at 12 months of Fees).

**Why it matters.** DPA §7.5 obligates Dregor to reimburse Fainind's "reasonable, documented costs of notifying Data Subjects and providing credit monitoring or identity protection services" where a Security Incident results from Dregor's or its Subprocessor's breach. However, DPA §12.1 subjects this to Agreement §11, which caps aggregate liability at 12 months of Fees (~$560,000 with the Ohio Facility) and excludes consequential damages. A breach affecting the categories of Data Subjects in DPA Annex A §4—including "individual owners or prior owners of batteries, vehicles or devices" (§4(c))—could involve notification costs for tens of thousands of consumers, easily exceeding $560,000.

The cap exclusion for "gross negligence or willful misconduct" (§11.4(b)) provides some relief, but Fainind would bear the burden of proving gross negligence to pierce the cap.

**Recommended fix.** Negotiate a "data breach super-cap" or an exclusion from the cap for DPA §7.5 obligations. A market-standard approach is to set a separate cap for data protection liabilities at 2× or 3× the general cap, or to exclude the reimbursement obligation in §7.5 from the cap entirely (since it represents Fainind's actual regulatory compliance costs, not consequential loss). At minimum, confirm that Fainind's own cyber insurance will cover the gap between the capped reimbursement and actual notification costs.

---

## MODERATE-PRIORITY ISSUES

### 8. Plant Connector Update Installation Deadline Affects Excluded Downtime

**Where:** Service Level Schedule §4.1(e); Agreement §3.7.

**Facts.** Downtime is excluded from the Availability calculation where it results from "failure to install a Plant Connector Update within thirty (30) days after Licensor made it available with notice that it was required to maintain Availability" (SLS §4.1(e)). Section 3.7 of the Agreement requires only 10 Business Days' notice for Updates that "require changes to Licensee's plant control interfaces or hardware."

**Why it matters.** For a facility with active process control (all three Licensed Facilities), testing and deploying a Plant Connector update that changes plant control interfaces requires coordination with Fainind's control engineers, safety review, and potentially a planned shutdown window. Thirty days may be insufficient for a complex update, and if Fainind misses the deadline, any subsequent downtime is excluded from the SLA—meaning Fainind loses service credits and the chronic-failure termination right for that period.

**Recommended fix.** In the next Service Level Schedule amendment (which can be triggered under SLS §12.2 at the annual review), negotiate to extend the installation deadline to 45 or 60 days for updates requiring plant control interface changes, or to provide that the deadline runs from the later of (a) Licensor making the update available and (b) Licensee completing its internal safety review. Alternatively, add a provision that if Licensee requests an extension for safety reasons, the deadline is tolled during the extension period.

---

### 9. Transition Assistance Window Is Short

**Where:** Agreement §12.6.

**Facts.** Fainind must request transition assistance "before or within thirty (30) days after the expiration or termination" of the Agreement. The transition period is up to 180 days at pro rata fees.

**Why it matters.** If Dregor terminates under §14.2 following an unconsented Change of Control (see Issue 1), Fainind would have only 30 days from the termination notice (which itself can be effective immediately upon the 30-day notice period expiring) to request transition assistance. Given that the Platform is embedded in process control at three facilities, a 30-day decision window is operationally tight. The same risk applies if the non-renewal issue (Issue 2) resolves in favor of termination on January 31, 2027.

**Recommended fix.** Seek to extend the request window to 60 days, or to provide that the right to request transition assistance arises automatically upon any termination (no request needed) and that Dregor shall commence transition planning within 15 days of the termination notice. If this is not achievable, ensure Fainind's operations team has a pre-approved transition plan and identified alternative vendor so the 30-day window is sufficient in practice.

---

### 10. Maintenance Window at Ohio Facility Falls in Early Morning

**Where:** Service Level Schedule §3.1(a) (1:00–5:00 a.m. Pacific Time); First Amendment §6.5 (acknowledges 4:00–8:00 a.m. Eastern Time at Ohio).

**Why it matters.** The standing weekly maintenance window at the Ohio Facility is 4:00–8:00 a.m. Eastern Time. If the Warren Recovery Facility operates a first shift starting at 6:00 or 7:00 a.m. (common in continuous-process industrial facilities), the maintenance window overlaps with shift start. During this window, the Plant Connector operates in local fail-safe mode (SLS §3.6), meaning process-control instructions from the hosted Platform are unavailable. For a facility performing discharge, shredding and black-mass production, even a four-hour loss of automated setpoint management at shift start could require manual intervention and reduce throughput.

**Recommended fix.** At the annual Service Level review (SLS §12.2), request that Dregor shift the standing maintenance window for the Ohio Facility to a later time (e.g., 10:00 p.m.–2:00 a.m. Eastern Time, which is 7:00 p.m.–11:00 p.m. Pacific Time—still off-peak for Reno). Alternatively, negotiate a facility-specific maintenance window in the next amendment to the Service Level Schedule. In the interim, confirm with the Ohio Plant Manager that the 4:00–8:00 a.m. window does not conflict with the first shift schedule, and that operators are trained to manage the fail-safe transition.

---

## LOWER-PRIORITY / HOUSEKEEPING ITEMS

### 11. NDA Has Expired; Confirm No Information Gap

**Where:** Mutual NDA §10.1 (2-year term from September 18, 2023 → expired September 18, 2025); §10.2 (confidentiality obligations continue 3 years post-expiration → until September 18, 2028).

**Why it matters.** The NDA has expired as to its term, but confidentiality obligations survive until September 18, 2028 (and indefinitely for trade secrets). The Agreement's confidentiality provisions (§13.6) protect information for 5 years post-termination (and indefinitely for trade secrets and Licensee Data). There is a potential gap for information disclosed under the NDA between September 18, 2028 and the Agreement's confidentiality expiry (which would be 5 years after the Agreement ends—i.e., at least 2032 if the Initial Term ends in 2027). In practice, this is unlikely to be material because the NDA's scope was limited to the evaluation "Purpose," and most information of ongoing relevance is now captured by the Agreement's broader definition. No action required unless Fainind identifies specific pre-agreement disclosures that are not covered by the Agreement's Confidential Information definition.

### 12. Certificate of Insurance – Confirm Renewal Tracking

**Where:** Certificate §7.3 (policies next scheduled for renewal 07/01/2027); Agreement §15.2 (certificate due "upon each renewal").

**Why it matters.** The current certificate (Revision 3, issued 11/24/2026) covers the policy period 07/01/2026–07/01/2027. Dregor is obligated to deliver a renewal certificate by approximately 07/01/2027. Given the issues identified above (claims-made continuity, Ohio BWC gap), Fainind should calendar a reminder to request and review the renewal certificate in May 2027 (allowing time to raise issues before the policy period turns).

**Recommended fix.** Add to Fainind's contract management calendar: (a) May 2027 – request renewal certificate; (b) July 2027 – confirm coverage is in force; (c) January 2028 – confirm coverage continues if the Agreement has renewed.

---

## RECOMMENDED NEXT STEPS (In Priority Order)

| # | Action | Deadline |
|---|---|---|
| 1 | Draft and send request to Dregor for Change of Control consent, to be executed before Norvane merger closing | Immediately; no later than 30 days before anticipated merger close |
| 2 | Raise non-renewal notice issue with Dregor; propose resolution (withdrawal of notice or confirmation of renewal) in the same instrument as the CoC consent | With Item 1 |
| 3 | Negotiate modification of §10.2(c)–(d) indemnity (carve-out for Platform-caused events or super-cap) | With Item 1, or in a second amendment within 60 days |
| 4 | Request Dregor's written commitment on claims-made policy continuity (retroactive date, extended reporting period) | With Item 1 |
| 5 | Conform DPA governing law / forum, or add consolidation provision | Second amendment, target within 90 days |
| 6 | Negotiate data-breach super-cap or exclusion from §11.3 for DPA §7.5 | Second amendment, target within 90 days |
| 7 | Calendar insurance renewal review (May 2027) and Ohio BWC confirmation request | Administrative |
| 8 | Confirm Ohio first-shift schedule vs. 4:00–8:00 a.m. maintenance window; raise at next quarterly service review (SLS §12.1) | Before Ohio go-live |

---

*All references are to the documents in the matter folder. Section references to the "Agreement" are to the Software License Agreement dated February 1, 2024, as amended by the First Amendment dated November 16, 2026. "SLS" refers to the CellTrace Service Level Schedule. "DPA" refers to the Data Processing Addendum dated February 1, 2024.*