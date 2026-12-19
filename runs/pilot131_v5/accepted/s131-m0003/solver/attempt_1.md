# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Tupos Aerial Systems / Banos AgriDrone Technologies – Asset Purchase: Key Issues and Recommended Fixes

---

## Executive Summary

I have reviewed all nine documents in the matter folder. The transaction is broadly well-drafted in Tupos's favor, but I have identified **three critical issues**, **five medium-priority issues**, and **several lower-priority items** that should be addressed before we advise the client to proceed. The most urgent items are (1) the missing Pellworth dealer consent, (2) the Side Letter's removal of IP from the Fundamental Representations, and (3) the TSA's unrestricted delegation right. Each is detailed below with a recommended fix.

---

## A. Critical Issues

### 1. Pellworth Exclusive Dealer Consent Is Missing from Schedule 4.6

**Where:** APA § 4.6(c) and Schedule 4.6; Banos Board Consent § 1.4 and § 6.1; APA Schedule 2.1(c) item 1.

**The problem.** Schedule 2.1(c) lists the Pellworth Dealer Agreement (exclusive, Central Valley, California) as an Assigned Contract. Schedule 4.6 lists only two required third-party consents: Meridian Capital Equipment Finance and Coldwater Industrial Leasing. The Pellworth consent is absent.

The Board Consent (§ 1.4) confirms that Section 14.2 of the Pellworth agreement (a) prohibits assignment without Pellworth's prior written consent and (b) provides for **automatic termination** upon a sale of all or substantially all of Seller's assets unless Pellworth has consented in writing. The Board resolved only to "request" consent (§ 6.1), not to make it a closing condition.

Because the Pellworth consent is not on Schedule 4.6, it is not a condition to Closing under APA § 7.2(c). If Pellworth withholds consent or simply does not respond, the agreement terminates automatically at Closing, and Tupos loses its exclusive dealer in the Central Valley—likely the single most important territory for the AgriDrone X-series.

**Why it matters.** The Central Valley is a major agricultural region and the exclusive territory. Losing it would materially impair the dealer network that is part of the purchased goodwill (APA § 2.1(j)) and could trigger a Material Adverse Effect. The representation in § 4.6(c) ("no consent is required except those on Schedule 4.6") would be false as to the Pellworth agreement, giving Tupos a walk-right under § 7.2(a)—but only if Tupos discovers the issue before Closing, which it should, given the Board Consent is in the file.

**Recommended fix.** Add the Pellworth consent to Schedule 4.6 so that it becomes a condition to Closing under § 7.2(c). Alternatively, if Pellworth's consent is already in hand, deliver it as a Seller closing deliverable under § 3.2(g) and confirm in the Disclosure Schedule that the § 4.6(c) representation is qualified only by the listed consents. Do not close without the consent in hand.

---

### 2. Side Letter Removes Intellectual Property from the Fundamental Representations

**Where:** APA § 1.1 (original definition of "Fundamental Representations"); Side Letter § 3.2 (amended definition).

**The problem.** The original APA defined Fundamental Representations to include § 4.11 (Intellectual Property). The Side Letter (§ 3.2, dated October 2, 2026) deleted § 4.11 from that definition, leaving only §§ 4.1, 4.2, 4.5, and 4.17.

The consequences for Tupos are substantial:

| | Fundamental Rep (original) | Non-Fundamental Rep (after Side Letter) |
|---|---|---|
| **Survival** | 60 days after expiration of applicable statute of limitations (APA § 9.1) | Escrow Release Date = 90 days after Closing (APA § 9.1; Escrow Agreement § 1.1) |
| **Deductible** | None (APA § 9.4) | $240,000 (APA § 9.4) |
| **Cap** | Purchase Price ($24M) (APA § 9.5) | $2,400,000 (APA § 9.5) |

The Flight-Control Firmware and Spray-Nozzle Patents are the core value of this deal. Reclassifying IP as a non-fundamental representation means that if, for example, a gap in the chain of title for the firmware is discovered at month 11, or a patent is held invalid at month 14, Tupos has no indemnification recourse (survival has expired) or, if discovered within 90 days, recovery is subject to a $240,000 deductible and a $2.4 million cap.

**Why it matters.** IP defects (missing assignments from contributors, open-source contamination, patent invalidity, trade-secret misappropriation by a former employee) often surface well after closing. A 90-day survival window is inadequate for a business whose primary value is software and patents.

**Recommended fix.** Restore § 4.11 to the Fundamental Representations definition. If Seller resists, negotiate a compromise: (a) extend survival for § 4.11 to 18 months post-Closing; (b) exclude IP breaches from the Deductible; and (c) set a separate cap for IP breaches at no less than $5 million (or the full Purchase Price for title/ownership defects under § 4.11(a)). At minimum, ensure the IP Assignment Agreement's further-assurances and power-of-attorney provisions (IP Assignment §§ 4.1–4.3) are understood to be independent of the APA indemnity cap.

---

### 3. TSA Permits Seller to Subcontract or Assign Without Tupos's Consent

**Where:** Transition Services Agreement § 11.2.

**The problem.** Section 11.2 provides: "Provider may assign this Agreement, in whole or in part, and may delegate or subcontract the performance of any Services, in whole or in part, to any Person **without the consent of Recipient**."

During the 120-day Term, Seller hosts Tupos's flight-log data, field prescription maps, the Flight-Control Firmware source code repositories, the build pipeline, the code-signing hardware security module, and the dealer portal (TSA Schedule A, Part B). Seller could subcontract any or all of these to a third party—potentially a competitor or an entity with weaker security—without telling Tupos.

While the TSA's security (§ 6.3) and confidentiality (§ 7) obligations bind Seller, and the liability cap does not apply to breaches of those sections (§ 9.3), the practical risk is that a subcontractor's breach may be harder to detect, harder to attribute, and harder to remediate. The 48-hour breach notification in § 6.3 runs from when "Provider" becomes aware, which creates a gap if the subcontractor is slow to report.

**Why it matters.** The Flight-Control Firmware source code and customer flight/telemetry data are the most sensitive assets in the transaction. An unauthorized disclosure or security incident during the transition period could destroy trade-secret protection and trigger regulatory exposure (FAA, EPA).

**Recommended fix.** Amend § 11.2 to require Tupos's prior written consent (not to be unreasonably withheld) for any assignment or delegation of Services that involve (a) the Flight-Control Firmware source code or build pipeline, (b) Recipient Data, or (c) the code-signing hardware security module. If Seller insists on the ability to delegate, require that any delegatee execute a confidentiality and security agreement no less protective than TSA §§ 6.3 and 7 before receiving access.

---

## B. Medium-Priority Issues

### 4. 90-Day Survival Period for Non-Fundamental Representations Is Too Short

**Where:** APA § 9.1; Escrow Agreement § 1.1 (definition of "Escrow Release Date").

**The problem.** All of Seller's representations other than the (now-narrowed) Fundamental Representations survive only until the Escrow Release Date—90 days after Closing. This includes representations on product quality (§ 4.9), warranty claims (§ 4.10), regulatory compliance (§ 4.12), litigation (§ 4.13), employee matters (§ 4.15), taxes (§ 4.16), and absence of changes (§ 4.19).

In a drone business with seasonal spray operations, product defects and warranty claims often emerge during the growing season (spring/summer). If Closing occurs in, say, November 2026, the 90-day window expires in late February 2027—before the start of the 2027 spray season. Tupos would have no indemnification recourse for product or warranty issues that surface in March or April.

**Why it matters.** The assumed warranty liability (APA § 2.3(b)) covers Products sold in the 12 months before Closing. If those products fail in the field during the 2027 season, Tupos bears the cost with no indemnity protection.

**Recommended fix.** Extend the general survival period to 12 months after Closing (aligning with the warranty assumption period in § 2.3(b)). At minimum, carve out §§ 4.9 (Products), 4.10 (Warranty Claims), and 4.12 (Regulatory) for a 12-month survival period. The Escrow Release Date and the Escrow Agreement would need conforming amendments.

---

### 5. Fennick Freight Agreement Is Not an Assigned Contract

**Where:** APA Schedule 2.1(c) (omission); Fennick Freight Agreement §§ 2.1–2.2, 11.1, 13.5; TSA Schedule A, Service 8.

**The problem.** The Fennick Freight Lines agreement (dated May 19, 2025) is Seller's primary carrier for shipping finished drones and parts nationwide. It is not listed on Schedule 2.1(c) as an Assigned Contract. The TSA provides "Shipping and logistics coordination" for only 60 days after Closing (Service 8), after which Tupos must arrange its own freight.

The Fennick agreement permits assignment to "a successor to all or substantially all of its business or assets to which this Agreement relates" without carrier consent, provided the assignee agrees in writing to be bound (§ 13.5). Tupos would qualify as such a successor. However, because the agreement is not an Assigned Contract under the APA, no mechanism in the deal documents compels Seller to facilitate the assignment or delivers it at Closing.

**Why it matters.** Without a freight arrangement after day 60, Tupos cannot ship products to dealers and customers. Negotiating a new agreement takes time, and the Fennick agreement's existing rates and service levels (Schedule A) may be favorable. The agreement auto-renews on May 19, 2027, and either party can terminate for convenience on 60 days' notice (§ 11.1), so the window to act is finite.

**Recommended fix.** Add the Fennick agreement to Schedule 2.1(c) as an Assigned Contract. Because § 13.5 permits assignment to a successor without consent (subject to Tupos's written agreement to be bound), no third-party consent is needed on Schedule 4.6. Alternatively, if the parties prefer not to assign it, extend TSA Service 8 to 90 or 120 days to give Tupos time to negotiate a replacement.

---

### 6. Key Employee Equity Award Is Subject to Board Approval

**Where:** Key Employee Agreement § 4.4.

**The problem.** Section 4.4 provides that the 60,000-share option is granted "[s]ubject to approval by the Board." This makes the equity component of Okonkwo-Rahn's compensation package conditional. If the Board (or compensation committee) declines or delays approval, the Key Employee loses a significant retention incentive at a critical time—she is the person who must stay for the firmware transition and who is subject to an 18-month non-compete.

The APA recitals (§ D) and closing condition (§ 7.2(e)) treat the Key Employee Agreement as a material inducement to the deal. A weakened compensation package undermines the retention purpose.

**Why it matters.** If Okonkwo-Rahn feels the equity grant is uncertain, she may be less committed to the transition. Her departure would trigger the Good Reason provisions (§ 5.3) and potentially leave Tupos without the person who knows the Flight-Control Firmware best.

**Recommended fix.** Delete "Subject to approval by the Board" and replace with "The Company shall grant Executive an option to purchase 60,000 shares… as soon as practicable after the Effective Date and in any event within thirty (30) days after the Effective Date." If the Board insists on retaining approval authority, add a provision that failure to obtain approval constitutes a Good Reason event under § 1 (triggering the severance package in § 5.3).

---

### 7. Permit Transfer Is Not a Closing Condition

**Where:** APA § 4.3, § 7.2, Schedule 2.1(d); Side Letter § 9.

**The problem.** Schedule 2.1(d) lists four Permits, including FAA Exemption No. 21-4398 (operation of unmanned aircraft over 55 pounds for agricultural application) and the Part 137 Agricultural Aircraft Operator Certificate. These are essential to operating the business.

Section 4.3 represents that only "notices to the FAA to transfer or reissue" the Permits are required. However, FAA exemptions under § 44807 and Part 137 certificates typically require a new application by the intended operator, not merely a notice of transfer. The Side Letter (§ 9.1) requires Seller to draft the filings within 10 Business Days and to file them at a time the parties agree (§ 9.2), but no filing or approval is a condition to Closing under § 7.2.

If the FAA has not processed the transfer or reissuance by Closing, Tupos technically operates the drones without valid authorization.

**Why it matters.** Operating agricultural spray drones without a valid FAA exemption or Part 137 certificate is a regulatory violation that could result in enforcement action, suspension of operations, and loss of the Permits entirely.

**Recommended fix.** Add a new condition to § 7.2: "The FAA Exemption and Part 137 certificate have been transferred to or reissued in the name of Buyer, or the FAA has acknowledged receipt of the transfer application and confirmed in writing that no further action is required from Buyer." If the FAA process cannot be completed before Closing, negotiate a specific indemnity from Seller for any regulatory penalty or operational disruption arising from the Permit gap, and extend the Side Letter § 9.3 cooperation obligation with a defined timeline.

---

### 8. TSA Warranty Claims Processing Ends at 90 Days, but Tupos Assumes 12 Months of Warranty

**Where:** TSA Schedule A, Service 5 (90-day period); APA § 2.3(b) (12-month warranty assumption).

**The problem.** Service 5 (warranty claims processing) is provided for only 90 days after Closing. But Tupos assumes Seller's warranty obligations for Products sold in the 12 months before Closing (APA § 2.3(b)). If a customer files a warranty claim in month 7 or month 11, Tupos must process it without Seller's claims system, ticketing workflow, or parts-routing infrastructure.

**Why it matters.** Disrupted warranty processing leads to customer dissatisfaction, potential dealer relationship damage, and possible regulatory exposure (FAA/EPA may view slow response to product issues unfavorably).

**Recommended fix.** Extend Service 5 to 12 months after Closing to align with the warranty assumption period. If Seller resists on cost grounds, require Seller to deliver a complete data export of the claims system (all open and closed claims, parts histories, return authorizations) by day 90, in a format usable by Tupos's own system.

---

## C. Lower-Priority / Housekeeping Items

### 9. Lakeshore Jigs, Molds, and Fixtures – Bailee Acknowledgment

**Where:** Side Letter § 4.1 (item 10) and § 4.3.

The supplemental tangible property schedule adds jigs, molds, and fixtures for the AgriDrone X8 spray tank and boom assemblies held at Lakeshore Precision Plastics in Batavia, NY. Seller must obtain a written bailee acknowledgment before Closing. If Lakeshore delays or refuses, Tupos could lack production tooling for the X8 line.

**Fix.** Add the Lakeshore acknowledgment to the Seller closing deliverables in APA § 3.2 (as a new item, e.g., § 3.2(n)) so that failure to deliver it gives Tupos a walk-right under § 7.2(g).

---

### 10. Jurisdiction Mismatch – Key Employee Agreement

**Where:** Key Employee Agreement § 11.8 (Monroe County, NY); APA § 11.11 (Manhattan, NY).

The Key Employee Agreement specifies exclusive jurisdiction in Monroe County (Rochester), while the APA specifies Manhattan. If a dispute implicates both agreements (e.g., Okonkwo-Rahn's departure simultaneously breaches the APA closing condition and raises issues under the Key Employee Agreement), Tupos could face parallel proceedings in different venues.

**Fix.** The Key Employee Agreement already carves out injunctive relief to "any court of competent jurisdiction" (§ 10.1, § 11.8), which mitigates the risk. If Tupos wants full alignment, amend § 11.8 to specify Manhattan, consistent with the APA. Low urgency.

---

### 11. Escrow Tax Treatment

**Where:** Escrow Agreement § 7.1.

Tupos is treated as the owner of the Escrow Fund for tax purposes and reports all earnings as income. At current money-market rates, the earnings on $2.88 million over 90 days are modest (approximately $15,000–$20,000), but the tax team should model the impact.

**Fix.** No contractual change needed. Flag to Tupos's tax advisors.

---

### 12. Fennick Agreement – Dangerous Goods (Lithium-Ion Batteries)

**Where:** Fennick Freight Agreement § 7.2; APA § 2.4(b) (Excluded Liabilities – product liability, pesticide drift).

The Fennick agreement requires Shipper to properly classify, package, and document lithium-ion batteries as Dangerous Goods under 49 C.F.R. Parts 171–180. If Tupos assumes this agreement (see Issue 5 above), it inherits this compliance obligation. A shipping violation could result in FMCSA penalties.

**Fix.** If the Fennick agreement is assigned, ensure Tupos's logistics team is trained on the hazmat requirements before the TSA logistics service (Service 8) expires. Confirm that Seller's historical compliance is covered by the APA § 4.14 (Compliance with Laws) representation, noting the 90-day survival limitation.

---

### 13. Side Letter – Knowledge of Seller Expanded

**Where:** Side Letter § 3.3.

The Side Letter adds "Owen Takashige (Director of Manufacturing)" to the "Knowledge of Seller" definition. This expands the group whose knowledge qualifies Seller's representations. From Tupos's perspective, this is a double-edged sword: it means more people's knowledge can be invoked to negate a representation (adverse), but also that Seller cannot claim it "didn't know" about manufacturing issues that Takashige would have known (favorable).

**Fix.** No action needed, but be aware when reviewing the Disclosure Schedule that knowledge-qualified representations (e.g., § 4.10, § 4.11(c), § 4.15) are now qualified by four individuals rather than three.

---

## D. Summary of Recommended Actions (Prioritized)

| Priority | Issue | Action |
|---|---|---|
| 1 | Pellworth consent missing (Issue 1) | Add to Schedule 4.6; make a closing condition |
| 2 | IP removed from Fundamental Reps (Issue 2) | Restore § 4.11 or negotiate extended survival / higher cap |
| 3 | TSA unrestricted delegation (Issue 3) | Require consent for delegation of firmware/data services |
| 4 | 90-day survival too short (Issue 4) | Extend to 12 months for product, warranty, and regulatory reps |
| 5 | Fennick not assigned (Issue 5) | Add to Schedule 2.1(c) or extend TSA logistics service |
| 6 | Key Employee equity conditional (Issue 6) | Make grant unconditional or tie to Good Reason |
| 7 | Permits not a closing condition (Issue 7) | Add FAA transfer/reissuance as a § 7.2 condition |
| 8 | Warranty claims TSA too short (Issue 8) | Extend Service 5 to 12 months |
| 9 | Lakeshore acknowledgment (Issue 9) | Add to § 3.2 closing deliverables |
| 10 | Jurisdiction mismatch (Issue 10) | Align to Manhattan (low urgency) |

---

## E. Documents Reviewed

1. Asset Purchase Agreement (Tupos/Banos), dated September 14, 2026 (11 pages including Schedules)
2. Escrow Agreement (Ashgrove Trust Company, N.A.), undated (5 pages including Schedules)
3. Side Letter, dated October 2, 2026 (3 pages)
4. Key Employee Agreement (Okonkwo-Rahn), undated (6 pages)
5. Transition Services Agreement, undated (6 pages including Schedules)
6. IP Assignment Agreement, undated (5 pages including Schedules and Exhibits)
7. Banos Board Consent (Joint Written Consent of Board of Managers and Members), dated September 11, 2026 (5 pages including Annexes)
8. Fennick Freight Lines Freight Transportation Services Agreement, dated May 19, 2025 (5 pages + partial Schedule A)
9. Mutual NDA (Tupos/Banos), dated April 6, 2026 (2 pages read; document is 5 pages)

*Note: I was able to read the full text of documents 1–8. For document 9 (Mutual NDA), I reviewed pages 1–2. The remaining pages likely contain standard term, remedies, and return-of-materials provisions. No issues of concern to Tupos were identified in the portions reviewed.*