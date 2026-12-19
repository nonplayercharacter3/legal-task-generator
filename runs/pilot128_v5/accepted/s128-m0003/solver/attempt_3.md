# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Pabour Renewables Holdings, LLC – Prasel Rooftop Solar, Inc. Asset Purchase: Issue Identification and Risk Assessment

---

## I. CRITICAL ISSUES

### 1. IP Representations Survive Only Six Months, Not Eighteen

**Where:** IP Assignment Agreement § 6.1; APA § 4.12, § 9.1, § 11.12; Escrow Agreement § 3.1(a)

**Issue.** APA § 9.1 provides that Seller's representations and warranties "contained in this Agreement" survive for 18 months post-Closing. However, APA § 4.12 states that IP representations "are set forth exclusively in the IP Assignment Agreement, and no other representation or warranty in this Article IV shall be deemed to address the ownership, validity, enforceability or non-infringement of the Assigned IP." The IP Assignment Agreement § 6.1 then provides its own survival: "Those representations and warranties shall survive until the Escrow Release Date." The Escrow Release Date is six months after Closing (Escrow Agreement § 3.1(a)).

The APA's order-of-precedence clause (§ 11.12) provides that the APA controls over Ancillary Agreements, *except* "with respect to the release of Escrow Funds, the Escrow Agreement shall control." It is arguable that the APA's 18-month survival should control over the IP Assignment Agreement's 6-month survival because (a) the APA is the master document, and (b) the carve-out is limited to escrow release mechanics, not survival periods. But the counterargument is strong: the IP reps are not "contained in" the APA (per § 4.12's express language), so § 9.1's 18-month period may simply not apply to them.

**Why it matters for Pabour.** The Assigned IP includes a patented racking design, a pending continuation-in-part, a provisional application, and the SolarSight monitoring platform (source code, cloud infrastructure, mobile apps, databases of historical production data). Latent IP defects—undisclosed third-party licenses, missing inventor assignments, open-source contamination, or infringement claims—often surface only after integration is underway. A six-month survival window is inadequate. If a competitor asserts infringement of the racking patent at month eight, Pabour may have no contractual remedy.

**Recommended fix.** Amend IP Assignment Agreement § 6.1 to provide that Article 5 representations survive for 18 months after the Closing Date, consistent with APA § 9.1. Alternatively, add a sentence to APA § 4.12 stating that the survival period in § 9.1 applies to the IP representations notwithstanding the IP Assignment Agreement's own survival clause. If Seller resists, consider extending the escrow release date for IP claims specifically (e.g., a separate "IP Escrow Tranche" released at 18 months).

---

### 2. Buyer's Indemnification for Assumed Liabilities Is Uncapped

**Where:** APA § 9.5(b); § 9.3(c); Disclosure Schedule, Schedule 2.3, Items 4–7

**Issue.** APA § 9.5(b) caps Buyer's indemnification to Seller for breaches of Buyer's representations at the Cap ($4,850,000), but expressly carves out "claims in respect of Assumed Liabilities" from that cap. Section 9.3(c) makes Buyer indemnify Seller for "any Assumed Liability." The Assumed Liabilities include:

- Item 4: *All* warranty, workmanship, and roof-penetration repair obligations under Customer Installation Contracts, "whether arising before or after the Closing" (i.e., covering the entire 3,082-system installed base with 10- to 15-year warranties);
- Item 5: Obligation to complete 117 open installations (aggregate remaining contract price $4,014,680);
- Item 6: All remote monitoring obligations post-Closing;
- Item 7: Fleet lease obligations post-Closing.

**Why it matters for Pabour.** Pabour is assuming open-ended, uncapped liability for pre-Closing installations. The Disclosure Schedule shows 250 warranty claims in three years ($662,050), with the annual rate accelerating (58 → 81 → 94 → ~102 annualized for 2026). The installed base dates to January 2016, and the 15-year workmanship warranty (for contracts on or after January 1, 2023) means claims can arise for up to 15 years from installation. There is no cap, no basket, and no time limit on Pabour's exposure for these items. A single catastrophic roof failure or a systemic racking defect could generate claims well in excess of the Purchase Price.

**Recommended fix.** Negotiate a cap on Assumed Liability indemnification, or at minimum a sub-cap for pre-Closing warranty obligations (e.g., limited to the warranty reserve reflected in the Financial Statements plus a reasonable increment). Alternatively, require Seller to maintain a dedicated warranty reserve or supplemental insurance (beyond the § 6.14 tail) specifically for pre-Closing installations. If Seller will not agree to a cap, consider a purchase price reduction reflecting the present value of expected warranty claims over the remaining warranty period.

---

### 3. Seller May Assign the APA Without Buyer's Consent

**Where:** APA § 11.4

**Issue.** Section 11.4 provides: "Seller may assign this Agreement, or any of its rights or obligations hereunder, to any Person without the consent of Buyer." This is highly unusual. In a typical asset purchase, the buyer's indemnification recourse is against the seller, and the seller's ability to transfer that obligation to a third party without the buyer's approval is a material risk.

**Why it matters for Pabour.** After Closing, Pabour's primary remedy for Seller's indemnification obligations (beyond the escrow) is a direct claim against Seller (APA § 9.6(b)). If Seller assigns the Agreement to an affiliate, a management holding company, or a shell entity with no assets, Pabour's practical recourse evaporates. This risk is compounded by the fact that the escrow is released at six months (Issue 1 above), leaving months 7–18 of the survival period entirely dependent on Seller's creditworthiness.

**Recommended fix.** Delete or revise the second sentence of § 11.4 to require Buyer's prior written consent for any assignment by Seller of its indemnification obligations under Article IX. At minimum, require that any assignee of Seller's obligations have a net worth no less than the Cap and that the assignment not relieve Seller of its obligations (i.e., make it joint and several).

---

### 4. Pre-Closing Warranty Obligations Are Assumed Without an Indemnification Backstop

**Where:** APA § 2.4(c); Disclosure Schedule, Schedule 2.3, Item 4; APA § 9.2(c)–(d)

**Issue.** APA § 2.4(c) excludes from Assumed Liabilities "any Liabilities arising out of the design, sale, installation, workmanship, maintenance or service of any rooftop solar photovoltaic system by or on behalf of Seller prior to the Closing," *except to the extent set forth on Schedule 2.3.* Schedule 2.3, Item 4 then expressly assumes "All warranty, workmanship and roof-penetration repair obligations under the Customer Installation Contracts, whether arising before or after the Closing." Because these obligations are Assumed Liabilities, they are not Excluded Liabilities, and therefore:

- § 9.2(c) (indemnity for Excluded Liabilities) does not cover them; and
- § 9.2(d) (indemnity for pre-Closing third-party claims) excludes claims relating to "the Purchased Assets or Assumed Liabilities."

The result: if a customer from a 2019 installation files a $50,000 roof-leak claim in 2027, Pabour pays it as an Assumed Liability with no right of indemnification from Seller.

**Why it matters for Pabour.** The installed base is 3,082 systems. The warranty claim data shows 83 roof-leak/water-intrusion claims in three years. With 15-year warranties, Pabour is inheriting a multi-year liability stream with no recourse to Seller. The § 6.14 insurance tail (completed operations/products liability, 3 years) covers third-party bodily injury and property damage but does not cover Pabour's first-party obligation to repair or replace its own workmanship.

**Recommended fix.** Add a specific indemnity in § 9.2 for pre-Closing warranty obligations: "Notwithstanding Section 2.3, Seller shall indemnify Buyer for all Losses arising from warranty, workmanship, or roof-penetration repair obligations under Customer Installation Contracts for installations completed prior to the Closing Date, to the extent such Losses exceed [a threshold, e.g., $100,000 in the aggregate]." Alternatively, treat pre-Closing warranty obligations as Excluded Liabilities (reversing Schedule 2.3, Item 4) and have Pabour perform them as a matter of commercial practice without contractual assumption, preserving the § 9.2(c) indemnity.

---

### 5. Escrow Released at Six Months; Indemnity Survival Extends to Eighteen Months

**Where:** Escrow Agreement § 3.1(a)–(b); APA § 9.1

**Issue.** The Escrow Release Date is six months after Closing. At that point, the Escrow Agent disburses to Seller all funds exceeding the Pending Claim Amount (Escrow Agreement § 3.1(b)). APA § 9.1 provides 18-month survival for general representations. For the 12-month gap between escrow release and survival expiration, Pabour's sole remedy is a direct claim against Seller (or its assignee, per Issue 3).

**Why it matters for Pabour.** After Seller receives $43,650,000+ in cash at Closing (Purchase Price less escrow) and the remaining escrow at month six, it has every incentive to distribute proceeds to its shareholders and wind down. By month twelve, Seller may be a shell with no assets. Pabour would then hold an unsecured, uncollateralized claim against an empty corporation.

**Recommended fix.** Extend the Escrow Release Date to 18 months to align with the general survival period. If Seller resists, consider a tiered release: 50% at six months, 50% at 18 months. Alternatively, require Seller to maintain a minimum net worth or not distribute proceeds to shareholders until the survival period expires (a "no-distribution" covenant).

---

## II. SIGNIFICANT ISSUES

### 6. Governing Law and Jurisdiction Conflict Between APA and Escrow Agreement

**Where:** APA § 11.10(a)–(b); Escrow Agreement § 12.1–12.2; APA § 11.12

**Issue.** The APA is governed by New York law with exclusive jurisdiction in New York County courts. The Escrow Agreement is governed by Delaware law with exclusive jurisdiction in the Delaware Court of Chancery (or Superior Court / federal court). The APA's precedence clause (§ 11.12) provides that the APA controls over Ancillary Agreements "except ... with respect to the release of Escrow Funds, the Escrow Agreement shall control." The Escrow Agreement's governing law clause (§ 12.1) is broader than just "release of Escrow Funds"—it covers "all claims and disputes arising out of or relating to this Agreement or the Escrow Funds."

**Why it matters for Pabour.** If a dispute arises over, e.g., the Escrow Agent's failure to disburse an undisputed claim (Escrow Agreement § 4.3) or a fee dispute, the governing law and forum are ambiguous. Pabour would face threshold litigation over which law and court apply, delaying resolution.

**Recommended fix.** Amend Escrow Agreement § 12.1 to provide: "This Agreement is governed by the laws of the State of New York, except that the release and disbursement of Escrow Funds shall be governed by the laws of the State of Delaware." Conform § 12.2 accordingly, or simply make the entire Escrow Agreement subject to New York law and New York County jurisdiction to eliminate the conflict.

---

### 7. Lease Assignment: Seller Remains Secondarily Liable; Landlord Consent Standards

**Where:** Office/Warehouse Lease § 16.2–16.3; APA § 7.2(g); Disclosure Schedule, Schedule 3.6(a)(vi), Item 1

**Issue.** Lease § 16.3 provides: "Unless Landlord otherwise agrees in writing, the assigning Tenant remains liable for the obligations under this Lease." This means Prasel remains on the lease as a secondary obligor even after assignment to Pabour. Separately, § 16.2 provides a safe harbor: it is *not* reasonable for Landlord to withhold consent if the assignee "has a tangible net worth after the acquisition at least equal to Tenant's tangible net worth on the Effective Date" (i.e., April 12, 2021).

**Why it matters for Pabour.** (a) Pabour must demonstrate its post-acquisition tangible net worth meets or exceeds Prasel's 2021 tangible net worth to invoke the § 16.2 safe harbor. If Pabour's balance sheet after the $48.5M purchase (less $30M capital call, plus assumed liabilities) falls short, the landlord could argue consent is not mandatory. (b) Seller's continued secondary liability is actually *favorable* to Pabour (an additional source of recovery), but if the landlord conditions its consent on a release of Seller, Pabour loses that backstop.

**Recommended fix.** Before requesting landlord consent, calculate Pabour's projected post-closing tangible net worth and compare it to Prasel's tangible net worth as of April 12, 2021 (obtain from the Financial Statements or a balance sheet snapshot). If Pabour meets the threshold, cite § 16.2 in the consent request to make denial unreasonable. In the Lease Assignment (Exhibit E), seek to preserve Seller's secondary liability rather than releasing it.

---

### 8. Capital Call Timing May Create a Funding Gap

**Where:** Buyer Board Consent § 6.2; APA § 5.4

**Issue.** The Board Consent authorizes a capital call "with a funding date no earlier than ten Business Days after the notice and no later than the anticipated Closing Date." APA § 5.4 represents that Buyer "has sufficient cash on hand or other sources of immediately available funds to enable it to make payment of the Purchase Price." If the capital call is issued on, say, April 15 and the Closing occurs on April 28 (11 Business Days later), the funds arrive on time. But if the Closing is delayed and rescheduled to a date less than 10 Business Days after the call, there is a gap.

**Why it matters for Pabour.** A failure to fund at Closing would be a material breach of § 5.4 and could give Seller termination rights under § 8.1(c).

**Recommended fix.** Issue the capital call no later than 15 Business Days before the anticipated Closing Date to build in a buffer. Confirm with the members that the 10-business-day funding period is a maximum, not a target, and that members can fund early if requested.

---

### 9. Whitcombe "Good Reason" Trigger Risk

**Where:** Key Employee Agreement § 6.2(c)(ii), § 2.1, § 2.3; APA § 7.2(e)

**Issue.** "Good Reason" includes "a material diminution in Executive's title, authority, duties or responsibilities" (§ 6.2(c)(ii)). Whitcombe reports to "the Company's Chief Operating Officer or to another senior officer the Company designates" (§ 2.1). Section 2.3 requires her to "give priority to integrating the Business" for 12 months. After integration, if Pabour restructures the New York operations and assigns her reporting line to a mid-level director, or if her integration mandate ends and her duties are narrowed, she could argue a material diminution and resign for Good Reason, triggering 12 months of severance plus the retention bonus acceleration (§ 7.2(a)–(c)).

**Why it matters for Pabour.** The Key Employee Agreement is a condition to Closing (APA § 7.2(e)), and its termination for Good Reason would cost Pabour approximately: 12 months' salary ($235,000) + prorated bonus (up to ~$82,000) + unpaid retention installment ($75,000) + COBRA premiums ≈ $400,000+, plus the operational disruption of losing the VP of Operations during or shortly after integration.

**Recommended fix.** Add a clarification to § 6.2(c)(ii) that a change in reporting line to a senior officer of equivalent or higher rank does not constitute a "material diminution in authority." Also consider adding that the completion of the 12-month integration mandate described in § 2.3, and any resulting reallocation of integration-specific duties, does not constitute Good Reason absent a concurrent reduction in base salary or title.

---

### 10. Permit Transfer and Re-Registration Requirements

**Where:** Disclosure Schedule § 4.3, Items 7–8; § 4.16, Part B; APA § 2.1(f), § 6.7

**Issue.** The NY-Sun Program Participation Agreement requires "contractor change-of-ownership notification and re-registration" (Disclosure Schedule § 4.3, Item 7). National Grid and Central Hudson interconnection registrations require "notice of change of installer of record" (Item 8). The Home Improvement Contractor Licenses (Albany County and Saratoga County) expire December 31, 2026 and must be transferred or re-applied for in Pabour's name.

**Why it matters for Pabour.** Without valid permits, Pabour cannot legally perform installations or collect NY-Sun incentives post-Closing. A gap in NY-Sun participation could delay incentive payments (which are Purchased Assets under Schedule 2.1(g)). The interconnection registrations are needed to complete the 29 residential installations "awaiting inspection or interconnection" (Disclosure Schedule § 4.10, Part A).

**Recommended fix.** Build a post-Closing permit transfer checklist with deadlines. File the NY-Sun change-of-ownership notification and the utility interconnection notices within 5 Business Days after Closing. Begin the HI license transfer applications immediately (they may have processing times). Confirm with NYSERDA and the utilities that the notification process does not create a coverage gap.

---

## III. MODERATE AND PROCEDURAL ISSUES

### 11. IP Assignment Agreement Is Undated

**Where:** IP Assignment Agreement, preamble ("dated as of [●], 2026")

**Issue.** The Effective Date is blank. APA § 3.6(a)(iv) requires delivery of the IP Assignment Agreement "duly executed" at Closing. An undated agreement may create ambiguity about when the assignment is effective and when the representations are made.

**Recommended fix.** Insert the Closing Date as the Effective Date before execution.

---

### 12. Escrow Agreement Schedules Are Incomplete

**Where:** Escrow Agreement, Schedules A, C, D

**Issue.** Schedule A (wire instructions) has placeholder brackets for ABA numbers and account numbers. Schedule C (Authorized Representatives) has no names, signatures, or telephone numbers populated. The Board Consent (§ 3.3) designates the CEO, CFO, and General Counsel as Authorized Representatives, but their names are not yet inserted in the Escrow Agreement.

**Why it matters for Pabour.** The Escrow Agent requires populated schedules to open the account and process disbursements. Incomplete schedules could delay the Closing or, worse, create a dispute over who is authorized to give instructions post-Closing.

**Recommended fix.** Populate all schedules before the Closing. Verify wire instructions via call-back (Escrow Agreement § 5.2) before any funds movement.

---

### 13. NY Tax Law § 1141(c) Filing Deadline

**Where:** APA § 6.10; Buyer Board Consent § 7.1

**Issue.** Buyer must file the notification of sale with the NYS Department of Taxation and Finance "at least ten days before the earlier of taking possession of the Purchased Assets or paying the Purchase Price." The Closing is deemed effective as of 12:01 a.m. on the Closing Date (APA § 3.5), so possession and payment occur simultaneously at Closing. The filing must therefore be made at least 10 calendar days before the Closing Date.

**Recommended fix.** Add to the closing checklist: file § 1141(c) notification no later than 10 calendar days before the anticipated Closing Date. Confirm with the NYS DTF that the filing has been received and note any required withholding.

---

### 14. Lease Renewal Option Window

**Where:** Office/Warehouse Lease § 3.3

**Issue.** The first 5-year renewal option must be exercised by notice given "at least nine (9) months, and not more than eighteen (18) months, before the then-scheduled Expiration Date" (April 30, 2031). The window is therefore October 30, 2029 through April 30, 2030.

**Why it matters for Pabour.** If Pabour misses the window, it loses the renewal right and faces a relocation of its Capital Region operations (warehouse, yard, 32 parking spaces, 800-amp electrical service) on short notice.

**Recommended fix.** Calendar the renewal option deadline (target: exercise by December 31, 2029 to allow time for FMV negotiation). Assign responsibility to the COO or facilities team.

---

### 15. Seller's Insurance Tail – Verification at Closing

**Where:** APA § 6.14; Buyer Board Consent § 9.2; Disclosure Schedule § 4.19

**Issue.** APA § 6.14 requires Seller to maintain completed operations and products liability insurance for three years post-Closing, with limits "not less than those in effect as of the date of this Agreement" (i.e., $1M per occurrence / $2M aggregate CGL plus $10M umbrella per Disclosure Schedule § 4.19). The Board Consent (§ 9.2) directs the General Counsel to "obtain, at or before the Closing, evidence that the Company has been named as an additional insured."

**Why it matters for Pabour.** Without verified tail coverage, Pabour is exposed to pre-Closing bodily injury and property damage claims (e.g., a roof collapse injuring a homeowner two years post-Closing) with no insurance backstop. The § 6.14 covenant is only as good as Seller's ability to perform it.

**Recommended fix.** Make delivery of the insurance binder (or tail policy) naming Pabour as additional insured a Closing deliverable under APA § 3.6(a). Add it to the closing checklist. Confirm the policy limits match or exceed the current limits.

---

### 16. Open Warranty Claims at Closing

**Where:** Disclosure Schedule § 4.10, Part C

**Issue.** As of February 28, 2026, 11 warranty claims remain open with an estimated cost of $34,200. These are Assumed Liabilities (Schedule 2.3, Item 4).

**Why it matters for Pabour.** The $34,200 estimate may be low (the largest single claim in the period was $28,500). Pabour should confirm the status of these 11 claims at Closing and ensure Seller provides a detailed claim file for each.

**Recommended fix.** Require Seller to deliver a status update on all 11 open claims as a Closing deliverable (add to § 3.6(a)(xii)). Confirm the $34,200 estimate is reflected in the Closing Working Capital calculation or separately addressed in the purchase price.

---

## IV. ITEMS I CANNOT RESOLVE FROM THE DOCUMENTS ALONE

### 17. Mutual Confidentiality Agreement – Not Reviewed

**Where:** Listed in the matter folder (mutual_confidentiality_agreement.md, ~3,965 words) but not provided in the review steps.

**Issue.** APA § 6.2 subjects all pre-Closing information access to the "mutual confidentiality agreement previously entered into between Buyer and Seller." The LOI (§ 13) also references it. I cannot assess whether the MCA has any provisions that conflict with the APA's confidentiality covenants (§ 6.6), that limit Pabour's use of the Business's information post-Closing, or that impose obligations on Pabour that survive the transaction.

**Action needed.** Please provide the MCA for review, or confirm that it is a standard mutual NDA with no post-closing restrictions on the acquirer's use of the target's business information.

---

### 18. Office/Warehouse Lease – Pages 4, 6, and 7 Not Reviewed

**Where:** office_warehouse_lease.md (7 pages total); pages 4, 6, and 7 were not provided in the review steps.

**Issue.** The missing pages likely include: alterations and improvements (§ 11), insurance requirements (§ 12 or § 13), additional covenants (e.g., environmental, signage, estoppel), and the signature/acknowledgment blocks. I cannot confirm whether the lease contains any provisions that would impair Pabour's use of the premises (e.g., restrictions on solar equipment storage, environmental indemnities broader than § 8.3, or landlord approval rights over Pabour's operations).

**Action needed.** Please provide the remaining pages of the lease for completion of the review.

---

### 19. Mohawk Community Bank Payoff – Terms Not Confirmed

**Where:** APA § 3.2(b); Disclosure Schedule § 4.6; Schedule 2.2(b)(d)

**Issue.** The Disclosure Schedule confirms a blanket UCC-1 security interest in favor of Mohawk Community Bank (filed August 20, 2021) covering the Purchased Assets. APA § 3.2(b) provides for payoff "as set forth in customary payoff letters delivered by Seller." I do not have the payoff letter or the credit agreement itself. The outstanding balance, any prepayment penalty, and the mechanics of the UCC-3 termination filing are unknown.

**Action needed.** Request the payoff letter from Seller's counsel and confirm: (a) the payoff amount; (b) whether there is a prepayment penalty; (c) that the UCC-3 will be filed within a specified number of days after Closing; and (d) that the security interest covers no assets outside the Purchased Assets (i.e., no overreach into Excluded Assets).

---

### 20. Chain of Title for IP – Inventor/Developer Assignments

**Where:** IP Assignment Agreement § 5.3; Key Employee Agreement § 10.4

**Issue.** IP Assignment § 5.3 represents that all inventors and developers "have executed a valid and enforceable written agreement that presently assigns to Assignor all of that Person's rights." Key Employee Agreement § 10.4 has Whitcombe confirm she owns no IP from her Seller employment. However, I have not seen the actual invention assignment agreements from other employees or contractors (e.g., the structural engineer of record, the 4 independent contractors, or former employees who may have contributed to the Racking Design or Software).

**Action needed.** Request from Seller's counsel a list of all individuals who contributed to the Racking Design or Software, together with copies of their invention assignment agreements. Confirm that no contributor has departed without a signed assignment. If any gap exists, require Seller to obtain a confirmatory assignment or release as a condition to Closing.

---

## V. SUMMARY TABLE

| # | Issue | Severity | Document(s) |
|---|---|---|---|
| 1 | IP reps survive only 6 months | Critical | IP Assignment § 6.1; APA § 4.12, 9.1 |
| 2 | Buyer indemnity for Assumed Liabilities uncapped | Critical | APA § 9.5(b), 9.3(c); Disc. Sch. 2.3 |
| 3 | Seller may assign APA without Buyer consent | Critical | APA § 11.4 |
| 4 | Pre-Closing warranty assumed w/o indemnity backstop | Critical | APA § 2.4(c); Disc. Sch. 2.3(4); APA § 9.2 |
| 5 | Escrow released at 6 months; survival 18 months | Critical | Escrow § 3.1(a); APA § 9.1 |
| 6 | Governing law conflict (NY vs. DE) | Significant | APA § 11.10; Escrow § 12.1 |
| 7 | Lease: Seller secondary liability; consent standard | Significant | Lease § 16.2–16.3 |
| 8 | Capital call 10-day funding window | Significant | Board Consent § 6.2; APA § 5.4 |
| 9 | Whitcombe Good Reason trigger risk | Significant | Key Employee § 6.2(c), 2.1, 2.3 |
| 10 | Permit transfer/re-registration | Significant | Disc. Sch. § 4.3(7)–(8); § 4.16 |
| 11 | IP Assignment undated | Moderate | IP Assignment preamble |
| 12 | Escrow schedules incomplete | Moderate | Escrow Schedules A, C |
| 13 | NY Tax Law § 1141(c) filing deadline | Moderate | APA § 6.10 |
| 14 | Lease renewal option window (2029–2030) | Moderate | Lease § 3.3 |
| 15 | Insurance tail verification at Closing | Moderate | APA § 6.14; Board Consent § 9.2 |
| 16 | 11 open warranty claims at Closing | Moderate | Disc. Sch. § 4.10(C) |
| 17 | MCA not reviewed | Unresolved | — |
| 18 | Lease pages 4, 6–7 not reviewed | Unresolved | — |
| 19 | Bank payoff terms unconfirmed | Unresolved | APA § 3.2(b); Disc. Sch. § 4.6 |
| 20 | IP chain of title – inventor assignments | Unresolved | IP Assignment § 5.3 |

---

*This memo is based solely on the documents provided. It does not constitute a tax opinion or a confirmation of the financial statements. Items marked "Unresolved" require additional documents or information before I can complete the analysis.*