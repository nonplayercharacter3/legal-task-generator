# MEMORANDUM

**To:** Partner
**From:** Associate
**Re:** Draigair Thermal Services, LLC – Review of Glorond Controls Software License Arrangement
**Date:** [Current]

I have reviewed all nine documents in the matter folder. Below are the issues I identified, in order of materiality.

---

## 1. Draigair's Rejection of the 18% Price Increase Was 17 Days Late – The Increase Is Deemed Accepted

**Where:** Amendment No. 1, §2.3; Draigair Letter (June 20, 2026), §§1.1, 2.4.

**Why it matters:** Amendment No. 1 §2.3 gives Draigair 30 days after receipt of a Price Adjustment Notice to deliver a Rejection Notice, or the increase is "deemed accepted." The notice was received May 4, 2026 (Draigair Letter §2.4). The deadline was June 3, 2026. Draigair's rejection letter is dated June 20, 2026—17 days late. Under the plain language of §2.3, the 18% increase (to $1,463,200) is deemed accepted and takes effect on the Adjustment Effective Date (March 1, 2027, the next Contract Year start after the 90-day minimum).

Draigair's reservation in §8.3 of its letter (that it does not acknowledge the notice is "valid, effective or in accordance with Amendment No. 1") does not cure the missed deadline. The amendment's deemed-acceptance mechanism is automatic and does not require the notice to include a cost justification.

**Recommendation:** Immediately assess whether there is any colorable argument that the notice was defective (e.g., improper delivery under SLA §15.5, or that the signer was not an "officer" as required by Amendment No. 1 §2.2(d)). If the notice is valid, Draigair should consider whether to (a) accept the increase and negotiate other concessions, (b) seek a mutual amendment to undo the deemed acceptance (which Glorond has no obligation to grant), or (c) evaluate the economics of non-renewal before the notice window in SLA §12.2 (see Issue 9 below). In any event, Draigair should calendar the rejection deadline for any future Price Adjustment Notice well in advance and ensure internal routing is fast enough to meet a 30-day window.

---

## 2. Severity 1 Definition Conflict – Quality Agreement's Broader Definition Prevails and Gutts Draigair's Protections

**Where:** SLA §1.1 ("Severity 1 Defect"); Quality Agreement §3.1; SLA §15.4 (order of precedence).

**Why it matters:** The SLA defines Severity 1 as loss of automated cooling control at "any single Licensed Site." The Quality Agreement defines it as the software being "simultaneously unavailable across all Licensed Sites." Section 15.4 provides that the Quality Agreement prevails over the Agreement "as to defect classification." Therefore, the QA's all-sites-simultaneously definition controls.

The practical effect is severe. A complete loss of cooling control at Ashburn (Draigair's largest site, with direct-to-chip liquid cooling) is *not* a Severity 1 under the governing definition. It would be classified as Severity 2 at best, carrying a 1-Business-Day initial response, 5-Business-Day workaround target, and 30-day resolution target (SLA §7.3)—rather than the 4-hour response, 12-hour workaround, 72-hour resolution, 24/7 dedicated engineering, and Service Credits that attach to a true Severity 1. Draigair's termination right under SLA §12.5 (three Severity 1s in 90 days at a single site) is effectively untriggerable unless all four sites go down simultaneously three times in 90 days.

**Recommendation:** Negotiate a correction to QA §3.1 to conform to the SLA definition (single-site loss = Severity 1), or add a provision that a single-site loss of cooling control is treated as Severity 1 for purposes of response times, Service Credits, and the §12.5 termination right regardless of the classification hierarchy. If Glorond resists, Draigair should at minimum secure a contractual commitment that a single-site Severity 1-equivalent event triggers the 4-hour/12-hour/72-hour SLA and Service Credits.

---

## 3. Amendment No. 1 Narrowed the DPA Carve-Out from the Liability Cap

**Where:** SLA §10.4(c) (original); Amendment No. 1 §3.1 (replacement).

**Why it matters:** Originally, §10.4(c) excluded "Licensor's breach of the Data Processing Addendum" from the liability cap—meaning any DPA breach (security failure, unauthorized processing, sub-processor issue, etc.) gave Draigair uncapped recovery. Amendment No. 1 §3.1 replaced this with "Licensor's breach of Section 6 of the Data Processing Addendum" (Sub-processors only). Now, if Glorond suffers a security breach, fails to notify within 48 hours (DPA §5.5), processes data outside the U.S. (DPA §8.1), or otherwise violates the DPA's security and processing obligations, Draigair's recovery is capped at 12 months of fees (~$1.24M or ~$1.46M if the price increase stands).

Given that the software controls live data center infrastructure and processes operational telemetry, a Glorond security failure could expose Draigair to significant third-party claims (from site owners, regulators, or data subjects) that would far exceed the cap.

**Recommendation:** Seek to restore the original broader carve-out, or at minimum add back "Licensor's breach of Section 5 of the Data Processing Addendum" (Security and Personal Data Breaches) to the uncapped list. If Glorond will not agree, Draigair should ensure its own cyber insurance program is calibrated to the gap between the cap and realistic worst-case exposure.

---

## 4. Site Indemnity Requires Draigair to Cover Glorond for Damage Caused by Glorond's Own Software

**Where:** SOW §6.1.

**Why it matters:** Draigair indemnifies Glorond against Site Claims, defined to include damage to IT Equipment, data loss, or downtime "arising out of or relating to the operation, performance or failure of the Cooling Infrastructure at that Licensed Site, **including the operation of the Cooling Infrastructure in response to Control Outputs**." Control Outputs are generated by Glorond's software (SLA §1.1). This means if Glorond's software sends a bad setpoint that overheats a rack and destroys servers, Draigair must defend and indemnify Glorond against the site owner's claim. Draigair's only recourse against Glorond would be a breach of the performance warranty (SLA §8.2), subject to the liability cap (SLA §10.3) and the exclusive-remedy structure of the indemnity (SOW §6.2 incorporates SLA §11.5 procedure).

The indemnity is one-way and uncapped (it falls within the §10.4 exclusions via SLA §11.1's structure—actually, the Site Indemnity is in the SOW, and SLA §10.4(b) excludes "any indemnity set out in a Statement of Work" from the cap). So Draigair's exposure under this indemnity is unlimited, while its recovery from Glorond for the same event is capped.

**Recommendation:** Negotiate a carve-out from the Site Indemnity for Site Claims to the extent caused by a Defect in the Licensed Software or by Glorond's negligence in generating Control Outputs. Alternatively, require that the Site Indemnity apply only where the Cooling Infrastructure failure is attributable to hardware, installation, or third-party systems—not to software-generated Control Outputs.

---

## 5. Exclusive Use Clause Extends Beyond Licensed Sites to All of Draigair's Facilities Worldwide

**Where:** SLA §2.6; SLA §1.1 ("Licensee Facilities").

**Why it matters:** Section 2.6 prohibits Draigair from using "any cooling-control, thermal-orchestration or comparable software or platform supplied by any person other than Licensor at any **Licensee Facility**." "Licensee Facilities" is defined as "any data center facility owned, operated, managed or serviced by Licensee or any Affiliate, **anywhere in the world**." Draigair services many data centers beyond the four Licensed Sites. This clause appears to prevent Draigair from using any competing cooling-control software at *any* facility it services, not just the four Licensed Sites where ThermaGrid Orchestrator is deployed.

This is an extraordinary restriction on Draigair's business. If a customer of Draigair (at a non-Licensed Site) wants to use a different vendor's cooling-control platform, Draigair appears contractually barred from doing so.

**Recommendation:** Amend §2.6 to limit the exclusive-use obligation to Licensed Sites only. If Glorond insists on broader exclusivity, negotiate a defined list of facilities or a cap on the number of sites, and ensure the restriction does not apply to facilities where Draigair does not deploy the Licensed Software.

---

## 6. Commissioning Support Period Has Likely Expired Without Resolution at All Sites

**Where:** Side Letter §1.1 ("Commissioning Support Period"); Side Letter §10.2; SOW §2.1 (Target Go-Live Dates).

**Why it matters:** The Commissioning Support Period for each site ends on the earlier of (a) delivery of the Commissioning Report or (b) 18 months after the Effective Date (March 1, 2024)—i.e., September 1, 2025. The latest Target Go-Live Date was Columbus, OH (January 31, 2025). If integrated systems testing at any site had not been completed by September 1, 2025, the Commissioning Support Period expired. Extension under §10.2 requires written agreement, and Glorond "shall not unreasonably withhold" only where the delay results from construction/equipment delivery or Force Majeure—not where it results from Glorond's own defects or resource constraints.

If the period has lapsed, Draigair has lost the right to commissioning support (including witness testing, integrated systems testing attendance, and the Commissioning Report) at no charge beyond the 30 Engineer-Day allowance, and may now be charged at the $1,950/Engineer-Day rate for any remaining commissioning activities.

**Recommendation:** Confirm with Draigair's project team whether integrated systems testing and Commissioning Reports were completed at all four sites before September 1, 2025. If not, immediately request a written extension under §10.2 and document the cause of delay. If Glorond's own defects caused the delay, argue that withholding agreement would be unreasonable even though §10.2 does not expressly cover that scenario (the clause says Glorond shall not unreasonably withhold where delay results from listed causes, but silence on other causes does not give Glorond the right to unreasonally withhold for its own fault).

---

## 7. ThermaGrid Orchestrator 6 Upgrade and Separately Priced Modules

**Where:** SLA §1.1 ("Upgrades"); SOW §2.2(e); Glorond Press Release (Oct. 14, 2025) §§1.1, 1.3, 7.3, 7.5.

**Why it matters:** The press release confirms that ThermaGrid Orchestrator 6 is generally available and that "existing licensees who are current on support can obtain it as an Upgrade under their license and support terms." Under the SLA, "Upgrades" excludes "any product or module that Licensor markets and prices separately." The press release identifies two such modules: (a) an "advanced fleet-analytics dashboard for operators managing multiple facilities" and (b) a "water-usage reporting package."

Draigair operates four Licensed Sites and would naturally use a fleet-analytics dashboard. If capabilities that were previously bundled in the "thermal analytics and optimization module" (SOW §2.2(e)) are now being split out into separately priced add-ons, Draigair is receiving less product for the same (or increased) fee. The press release also describes "predictive thermal control" as a headline feature of Release 6—if any aspect of that is in the fleet-analytics module rather than the base platform, Draigair may not receive it without paying extra.

**Recommendation:** Request from Glorond a written confirmation of exactly which components and capabilities are included in the ThermaGrid Orchestrator 6 Upgrade as it applies to Draigair's license, and which (if any) are in the separately priced modules. Compare against the "thermal analytics and optimization module" described in SOW §2.2(e) to identify any functionality that has been carved out. If functionality has been reduced, this supports Draigair's position in resisting the price increase (Issue 1) and may constitute a failure of the performance warranty (SLA §8.2) if the Documentation describes capabilities that are no longer included.

---

## 8. Liability Cap Is Inadequate for the Risk Profile

**Where:** SLA §10.3; SLA §10.4.

**Why it matters:** The cap is "Fees paid or payable in the twelve (12) months preceding the claim"—approximately $1.24M (or $1.46M post-increase). The software controls cooling for live data centers. A single sustained failure could cause multi-million-dollar IT equipment damage, tenant SLA penalties, and business interruption at the site owners. Draigair's Site Indemnity (SOW §6.1) is uncapped, creating an asymmetric risk: Draigair's exposure to site owners is unlimited, but its recovery from Glorond is capped at ~$1.24M.

The exclusions from the cap (§10.4) are narrow: indemnification obligations, SOW indemnities, DPA §6 breaches (sub-processors only, per Issue 3), confidentiality breaches (other than Licensee Data), gross negligence/willful misconduct/fraud, and fee payment obligations. A simple negligent software defect that causes a rack overheating event falls squarely within the cap.

**Recommendation:** Negotiate a super-cap (e.g., 2x or 3x annual fees) for claims arising from Glorond's negligence in the development, release, or support of the Licensed Software. Alternatively, require Glorond to maintain a higher Tech E&O limit or to name Draigair as additional insured for direct (not just vicarious) liability under the Tech E&O policy (see Issue 10).

---

## 9. Auto-Renewal Lock-In with Narrow Notice Window

**Where:** SLA §12.2.

**Why it matters:** The Initial Term ends February 28, 2027. The Agreement auto-renews for successive 5-year terms unless either party gives non-renewal notice during the 30-day window ending 180 days before expiration. For the Initial Term, that window is September 1, 2026 through September 30, 2026. If Draigair misses this window, it is locked in for five years (through February 28, 2032) at whatever fee is then in effect (including the deemed-accepted 18% increase from Issue 1, and any future Price Adjustment Notices).

Given the current dispute over pricing and the issues identified above, Draigair may want the option to exit or renegotiate. A missed notice window eliminates that leverage.

**Recommendation:** Calendar the September 1–30, 2026 window immediately. Decide strategically whether Draigair wants to preserve the option to non-renew. If Draigair wishes to stay, it should use the renewal as leverage to resolve the other issues in this memo (Severity 1 definition, DPA carve-out, Site Indemnity, exclusive use) as a condition of continued engagement.

---

## 10. Tech E&O Additional Insured Status Is Limited to Vicarious Liability

**Where:** Certificate of Insurance §8.9; SLA §14.1.

**Why it matters:** The SLA requires Glorond to maintain Tech E&O insurance of $10M but does not specify that Draigair must be an additional insured. The certificate provides additional insured status on the CGL, Auto, and Umbrella policies, but on the Tech E&O policy Draigair is covered "only for its vicarious liability for a wrongful act of the Named Insured" (endorsement HSI-TPL 214). This means if Draigair's customer sues Draigair directly for a data breach or cooling failure caused by Glorond's software, Draigair cannot look to Glorond's Tech E&O policy as an additional insured. Draigair would need to seek indemnification from Glorond contractually (subject to the cap), and Glorond would need to tender the claim to its own insurer.

The $250,000 per-claim retention on the Tech E&O (Certificate §8.5) further means Glorond bears the first $250K of any claim, creating a potential dispute over whether a claim is covered at all.

**Recommendation:** Request that Glorond endorse the Tech E&O policy to provide Draigair with direct additional insured status (not limited to vicarious liability), at least for claims arising out of the Licensed Software's operation at the Licensed Sites. Alternatively, negotiate a contractual provision requiring Glorond to defend and indemnify Draigair against third-party claims arising from software defects, with the Tech E&O policy as the funding mechanism, and clarify the treatment of the retention.

---

## 11. Service Credit Remedy Is Inadequate Relative to the Risk

**Where:** SLA §7.4.

**Why it matters:** Service Credits are the exclusive remedy for missed Severity 1 response/workaround times (and the only financial remedy tied to performance). The credit is 5% of the monthly fee per hour of delay, capped at 50% of the monthly fee per calendar month. At the current fee, the monthly equivalent is ~$103,333; the maximum monthly credit is ~$51,667. If a site loses cooling control for 72 hours and Glorond takes the full 72-hour resolution window (i.e., no breach), Draigair receives nothing. Even if Glorond breaches by 24 hours, the credit is only ~$51,667—trivial against the potential cost of a data center cooling failure.

Moreover, Service Credits count toward the liability cap (SLA §10.5), so they reduce Draigair's available recovery for other claims.

**Recommendation:** Negotiate (a) an increase in the per-hour credit percentage, (b) a higher or eliminated monthly cap, and (c) a provision that Service Credits are a minimum remedy and do not limit Draigair's right to claim damages for actual losses exceeding the credit amount. At minimum, ensure Service Credits do not erode the cap for other claims.

---

## 12. Unilateral Professional Services Rate Increases After the Initial Term

**Where:** Amendment No. 1 §4.2.

**Why it matters:** After the Initial Term (i.e., from March 1, 2027 onward, in any Renewal Term), Glorond may revise its professional services rates "not more than once in any Contract Year on not less than sixty (60) days' prior written notice." There is no cap on the percentage increase, no requirement to justify the increase, and no right for Draigair to reject. Combined with the Price Adjustment mechanism for the Annual License Fee (which Draigair can reject, albeit with the 30-day deadline issue), this creates a second, uncontrollable pricing lever.

**Recommendation:** Negotiate a cap on annual rate increases (e.g., CPI or a fixed percentage) and/or a right for Draigair to reject increases above a threshold, with the consequence that Draigair may engage an alternative provider for non-Glorond services.

---

## 13. Confidentiality Carve-Out Excludes Licensee Data from Uncapped Remedy

**Where:** SLA §10.4(d).

**Why it matters:** The liability cap does not apply to "a Party's breach of Section 9 (Confidentiality), **other than with respect to Licensee Data**." This means if Glorond wrongfully discloses Draigair's Licensee Data (telemetry, sensor readings, configuration settings, facility information), Draigair's recovery is capped at 12 months of fees. The carve-out from the cap applies only to other categories of Confidential Information (e.g., Draigair's customer list, business plans, site layouts as described in SLA §9.1).

While Licensee Data is operational rather than strategic, a leak of detailed thermal telemetry and configuration data for multiple data centers could still be commercially sensitive (it reveals capacity, utilization, and design to competitors or the public).

**Recommendation:** Remove the "other than with respect to Licensee Data" qualifier so that all confidentiality breaches are uncapped. If Glorond resists, at minimum ensure that the DPA's security obligations (which protect Licensee Data containing Personal Data) are covered by the §10.4(c) carve-out—though as noted in Issue 3, that carve-out was narrowed to DPA §6 only.

---

## 14. SOW Deemed Milestone Acceptance

**Where:** SOW §4.3.

**Why it matters:** If Draigair does not confirm or dispute a Milestone within 10 Business Days of Glorond's notice, the Milestone is deemed complete and Glorond may invoice. For M4 (Acceptance, 20% of the site implementation fee = $37,000 per site), this creates a risk that a site is deemed "accepted" (and the final payment triggered) simply because Draigair's project team was slow to respond, even if the SAT identified unresolved failures.

**Recommendation:** Negotiate an extension of the response period to 15 or 20 Business Days, and add a proviso that a Milestone is not deemed complete if the applicable SAT report (SOW §7.3) identifies open failures that have not been corrected.

---

## 15. Press Release References Draigair's Industry Without Identifying It – Confirm No Breach of Publicity Clause

**Where:** SLA §15.13; Glorond Press Release (Oct. 14, 2025) §9.3.

**Why it matters:** Section 15.13 prohibits either party from using the other's name or disclosing the agreement's existence without consent, except that Glorond may identify Draigair "in customer lists after obtaining Licensee's written approval of the form of identification." The press release does not name Draigair and §9.3 states "Glorond does not identify its licensees or partners publicly without their consent." This appears compliant. However, the press release describes the product in terms that are clearly tailored to Draigair's use case (hybrid liquid/air cooling, multi-hall facilities, AI data centers). If Glorond's marketing materials or sales pitches reference the type of deployment Draigair has without naming it, site owners or Draigair's customers could identify the relationship.

**Recommendation:** No immediate action required, but flag to Draigair's commercial team to monitor Glorond's marketing and sales activities for inadvertent identification. If identified, invoke §15.13 and §9.7 (equitable relief).

---

## Summary Table

| # | Issue | Document(s) | Severity |
|---|---|---|---|
| 1 | Late rejection – 18% increase deemed accepted | Amendment No. 1 §2.3; Draigair Letter | **Critical** |
| 2 | Severity 1 definition conflict (all-sites vs. single-site) | SLA §1.1; QA §3.1; SLA §15.4 | **Critical** |
| 3 | DPA carve-out narrowed to §6 only | SLA §10.4(c); Amendment No. 1 §3.1 | High |
| 4 | Site Indemnity covers Glorond's own software failures | SOW §6.1 | High |
| 5 | Exclusive use extends to all Licensee Facilities worldwide | SLA §2.6; §1.1 | High |
| 6 | Commissioning Support Period likely expired | Side Letter §1.1, §10.2 | Medium |
| 7 | Upgrade scope may be reduced by separately priced modules | SLA §1.1; Press Release §7.5 | Medium |
| 8 | Liability cap inadequate for risk profile | SLA §10.3 | Medium |
| 9 | Auto-renewal 5-year lock-in; notice window Sept 2026 | SLA §12.2 | **Critical (time-sensitive)** |
| 10 | Tech E&O additional insured limited to vicarious liability | Certificate §8.9 | Medium |
| 11 | Service Credits inadequate as sole performance remedy | SLA §7.4, §10.5 | Medium |
| 12 | Unilateral rate increases in Renewal Terms | Amendment No. 1 §4.2 | Low |
| 13 | Licensee Data excluded from uncapped confidentiality remedy | SLA §10.4(d) | Low |
| 14 | Deemed milestone acceptance on non-response | SOW §4.3 | Low |
| 15 | Publicity – monitor for inadvertent identification | SLA §15.13; Press Release §9.3 | Low |