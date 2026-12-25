# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** April 14, 2026
**RE:** Paikund Vertical Holdings, LLC / Zuguv Industrial Group, Inc. — Stock Purchase of Brannick Lift & Escalator Service, Inc.: Issues Requiring Buyer's Attention

---

## ISSUES REQUIRING IMMEDIATE PARTNER ATTENTION

### 1. Working Capital Dispute Notice May Be Timely-Barred

**Where:** Stock Purchase Agreement § 2.5(b); § 11.2(c); Buyer Working Capital Letter (dated April 7, 2026)

**Issue.** Section 2.5(b) provides that if Buyer does not deliver a Dispute Notice "before the expiration of the Review Period" (30 calendar days after delivery of the Closing Statement), the Closing Statement "shall be final and binding on the parties." Seller emailed the Closing Statement to Buyer on March 3, 2026 at 2:14 p.m. Eastern Time (a Tuesday). Under § 11.2(c), an email sent before 5:00 p.m. New York time on a Business Day is "deemed delivered when sent." The Review Period therefore expired on **April 2, 2026**. Buyer's Dispute Notice is dated **April 7, 2026**—five days after the Review Period lapsed.

A courier copy of the Closing Statement was received March 9, 2026. If "delivery" is measured by actual receipt of the courier copy rather than the email, the Review Period would have expired April 8, 2026, and the April 7 notice would be timely. However, § 11.2(c) is unambiguous that email constitutes delivery when sent before 5:00 p.m. on a Business Day, and § 11.2 governs "all notices, requests, consents, claims, demands, waivers and other communications hereunder." The Closing Statement is a communication under the Agreement.

**Why it matters.** If the Dispute Notice is barred, the Closing Statement is final. Seller's position is that Buyer owes Seller **$612,400**. Buyer's position is that Seller owes Buyer **$929,300**. The swing is **$1,541,700**.

**Recommended fix.**

- Assess whether there is a colorable argument that § 11.2's deemed-delivery rule does not apply to the Closing Statement (e.g., that the Closing Statement is a "deliverable" under § 2.5(a) rather than a "notice" or "communication" under § 11.2, and that delivery should be measured by actual receipt). The SPA does not define "deliver" separately from the notice provisions, which cuts against this argument.
- If the argument is weak, consider whether to (a) raise the issue with Seller's counsel and propose a waiver or extension based on the courier-receipt date, or (b) proceed on the assumption the notice is late and negotiate a commercial resolution of the underlying disputes.
- In any event, preserve all evidence of when and how the Closing Statement was transmitted and received.
- **This should be raised with the client today.** The client may not appreciate the timing risk.

---

### 2. Monitoring Platform Definition Mismatch — IP Assignment Agreement Is Narrower Than the SPA

**Where:** SPA § 1.1 (definition of "Monitoring Platform"); IP Assignment Agreement § 1.1 (definition of "Monitoring Platform") and Exhibit A; SPA § 4.11(b); SPA § 6.9

**Issue.** The SPA defines "Monitoring Platform" to include four components:

> (a) the embedded controller firmware installed on the elevators serviced by the Company, (b) the sensor software, (c) the dispatch application, and (d) all source code for each of the foregoing.

The IP Assignment Agreement defines "Monitoring Platform" as:

> "the dispatch application identified in Exhibit A, in source code and object code form, together with all versions, releases, updates, modifications and derivative works of it made by or for Assignor on or before the Effective Date."

Exhibit A to the IP Assignment Agreement lists only the **LiftPulse Dispatch** components (dispatch server, dispatch console, field app, customer portal, dispatch API, and reporting module). The **embedded controller firmware** and **sensor software** are absent from both the IP Assignment Agreement's definition and its Exhibit A.

**Why it matters.** The embedded controller firmware is installed on approximately 1,140 elevator units (Disclosure Schedule § 4.2). The sensor software feeds data from those units into the dispatch system. Without ownership of the firmware and sensor software, the Company cannot maintain, update, or modify the monitoring system on the elevators it services. The SPA representation in § 4.11(b) (that Zuguv Controls LLC owns the Monitoring Platform free and clear of Liens) uses the SPA's broader definition, creating a mismatch between what Seller represented and what was actually assigned.

Because the IP Assignment Agreement is an Ancillary Agreement and the SPA has priority over Ancillary Agreements under § 11.10, one could argue the SPA's definition controls. However, the IP Assignment Agreement is the operative transfer instrument, and a court is likely to enforce the assignment as drafted—covering only the dispatch application. The SPA's priority clause resolves conflicts *between* documents, but it does not expand the scope of a conveyance in a separate instrument.

**Recommended fix.**

- Negotiate an amendment to the IP Assignment Agreement (or a supplemental assignment) to include the embedded controller firmware and sensor software within the Assigned Assets. Zuguv Controls LLC should be required to assign all right, title and interest in those components, deliver all source code, and update Exhibit A.
- In the alternative, if Seller resists, seek a specific indemnity from Seller for any Losses arising from the Company's inability to use, maintain or modify the firmware or sensor software, outside the Cap.
- Confirm whether the firmware and sensor software are actually owned by Zuguv Controls LLC or whether they were developed by a third party or the Company itself. If the Company already owns them, the issue is moot, but the SPA's representation that Zuguv Controls LLC is the "sole and exclusive owner" of the Monitoring Platform (including those components) would be inaccurate.

---

### 3. Side Letter Narrows "Specified Safety Liabilities" — Rosario Matter Falls in a Gap

**Where:** SPA § 1.1 (definition of "Specified Safety Liabilities"); Side Letter ¶ 3; SPA § 11.10 (order of precedence); Disclosure Schedule §§ 4.12(a) and 4.12(c); SPA § 9.2(d); SPA § 9.5(b)(iii)

**Issue.** The SPA defines "Specified Safety Liabilities" broadly:

> "any Liability arising out of any elevator or escalator incident, inspection deficiency or code violation occurring before the Closing Date."

Side Letter ¶ 3 overrides this definition:

> "For all purposes of the Purchase Agreement, the term 'Specified Safety Liabilities' means Liabilities arising out of the matters described in Section 4.12(a) of the Disclosure Schedule."

Section 4.12(a) of the Disclosure Schedule lists only **three open DOB violations** (items 5.1(a)–(c)). The **Rosario** personal injury matter (a resident's fractured wrist at an NYCHA building in March 2023, with $750,000 in alleged damages) is disclosed in Section 4.12(c), **not** Section 4.12(a). Under the Side Letter's narrowed definition, the Rosario matter is **not** a Specified Safety Liability.

Under SPA § 11.10, the Side Letter controls over the SPA in the event of conflict.

**Why it matters.**

- Under the SPA's original definition, the Rosario matter would be a Specified Safety Liability, indemnifiable under § 9.2(d) **without** the $315,000 Deductible or the $3,150,000 Cap (§ 9.5(b)(iii)).
- Under the Side Letter's narrowed definition, the Rosario matter is not a Specified Safety Liability. Because it was disclosed in the Disclosure Schedule, the § 4.12(c) representation is accurate as qualified, so there is no breach of representation to trigger § 9.2(a) indemnification.
- The result: the Rosario matter ($750,000 in alleged damages, with defense under reservation of rights as to punitive damages) falls into a **gap**—not covered by uncapped Specified Safety Liability indemnity, and not covered by a rep breach because it was disclosed. Buyer's only recourse is the insurance coverage (Kestrel Specialty, Policy No. KSG-4471028), which is under reservation of rights.

**Recommended fix.**

- Raise this with Seller's counsel. The narrowing in Side Letter ¶ 3 appears to have been drafted to limit Seller's exposure to the three disclosed DOB violations, but the practical effect is to remove the most significant pre-closing safety matter (Rosario) from the uncapped indemnity.
- Seek to amend Side Letter ¶ 3 to include Section 4.12(c) matters (i.e., pre-closing incidents) within the definition of Specified Safety Liabilities, or to add the Rosario matter specifically.
- If Seller resists, confirm that the Side Letter's insurance provisions (¶ 8.1–8.2) adequately protect Buyer with respect to the Rosario matter, and that Kestrel's reservation of rights is limited to punitive damages only (as stated in Disclosure Schedule § 6.1(a)).
- Evaluate whether the Rosario matter could be characterized as a breach of the § 4.12(b) representation (failure to perform required maintenance/testing) if the mis-leveling resulted from a maintenance deficiency. This is fact-intensive and may not be viable.

---

### 4. Buyer's Uncapped Indemnity for Seller Guarantees

**Where:** Side Letter ¶ 2.1; SPA § 9.5(a)–(b); Disclosure Schedule § 6.7

**Issue.** Side Letter ¶ 2.1 provides that Buyer indemnifies Seller and its Affiliates for **all** Losses arising from any Seller Guarantee, "notwithstanding Section 9.5 of the Purchase Agreement and without limitation as to amount." This means:

- No $315,000 Deductible.
- No $3,150,000 Cap.
- No survival limitation beyond the term of the underlying guarantee.

The Seller Guarantees (Disclosure Schedule § 6.7) include performance and payment bonds totaling at least **$7,460,000** in face amount, plus an **unlimited** parent guarantee in favor of Yonkers Municipal Housing Authority.

**Why it matters.** If a beneficiary draws on a bond or makes a demand under the Yonkers unlimited guarantee, Buyer's indemnity to Seller is uncapped. The Yonkers guarantee in particular exposes Buyer to the full amount of the Company's obligations under Contract No. YMHA-2022-11 (FY 2024 revenue: $987,400; the contract likely continues for additional years).

**Recommended fix.**

- This is likely a negotiated term that is difficult to reopen post-Closing. However, confirm that the 120-day replacement period (SPA § 6.7; Side Letter ¶ 4.1) is being actively managed. The sooner the Seller Guarantees are replaced with Buyer-affiliated credit support, the sooner the indemnity exposure is eliminated.
- Ensure that the Company's performance under the underlying contracts (NYCHA, DCAS, Yonkers MHA, Westchester County) is being monitored closely to avoid any default that could trigger a bond claim.
- Confirm that Buyer has obtained (or is in the process of obtaining) replacement bonds/guarantees from sureties willing to underwrite the Company's obligations. The Side Letter requires monthly status reports (¶ 4.2); ensure these are being delivered.

---

## OTHER ISSUES REQUIRING ATTENTION

### 5. Multiemployer Plan Withdrawal Liability — $11,860,000

**Where:** Disclosure Schedule § 8.1 (withdrawal liability estimate); SPA § 4.15(a)

**Issue.** The National Elevator Industry Pension Plan's most recent estimate (dated March 14, 2025, calculated as of December 31, 2024) puts the Company's withdrawal liability at **$11,860,000** assuming a complete withdrawal. The Disclosure Schedule notes that the stock sale "does not of itself constitute a withdrawal," which is correct under ERISA § 4291. However, if the Company later ceases to be an "operating" employer under the plan (e.g., by eliminating all union-represented positions or by a further divestiture), a withdrawal would be triggered and the liability would become payable.

**Why it matters.** $11.86M is approximately 38% of the Base Purchase Price. While not currently payable, it is a significant contingent liability that affects the Company's financial flexibility and could be triggered by operational decisions made by Buyer post-Closing.

**Recommended fix.**

- Confirm with Buyer's ERISA counsel the specific triggers for withdrawal under the plan's terms and the Multiemployer Pension Plan Amendments Act.
- Ensure that any post-Closing workforce decisions (particularly regarding the 118 union-covered employees) are made with awareness of the withdrawal liability.
- Consider whether the purchase price or the indemnification provisions should have addressed this contingency. It was disclosed, so it is likely priced in, but Buyer's management should be aware of the risk.

---

### 6. Insurance Program Transition

**Where:** Disclosure Schedule § 9.1; Side Letter ¶ 8.1

**Issue.** The Company's CGL, umbrella, pollution liability, and property policies are written under Seller's corporate program. Per Disclosure Schedule § 9.1, "Seller's corporate program coverage for the Company will terminate at the Closing, except as to occurrence-based coverage for occurrences prior to the Closing." Side Letter ¶ 8.1 provides for "reasonable access" to the occurrence-based coverage for pre-Closing occurrences.

There is no document in the folder confirming that the Company has secured a **replacement insurance program** effective at the Closing Date. The Key Employee Agreement (§ 5.5) references D&O insurance "maintained by Parent or the Company," but no policy is identified.

**Why it matters.** Without a new program, the Company would be uninsured for first-party losses (property, business interruption) and for third-party claims arising from post-Closing occurrences. For an elevator maintenance company with 1,140 monitored units and 118 union employees, this is a significant operational and financial risk.

**Recommended fix.**

- Confirm that the Company (or Buyer on its behalf) bound a replacement insurance program effective January 30, 2026. If not, this is an urgent gap.
- Verify that the new program provides at least comparable limits to the Seller's program (particularly the $15M umbrella and $5M pollution liability).
- Confirm that the occurrence-based tail coverage under Seller's program is properly documented and that the Company has a mechanism to tender pre-Closing claims (including Rosario) to Kestrel Specialty.

---

### 7. Seller Note — PIK Interest and Change of Control Prepayment

**Where:** Seller Note §§ 3.3, 5.3; Buyer Board Consent § 5.3

**Issue (a) — PIK.** If the Subordination Agreement prohibits cash interest payments (e.g., during a period when the Company's debt service coverage ratio falls below a threshold), interest is paid in kind, compounding the principal. At 7.00% on $6,000,000, annual cash interest is $420,000. If all interest is PIK'd for the full 36-month term, the outstanding principal at maturity would be approximately **$7,370,000** (vs. $6,420,000 with all-cash interest).

**Issue (b) — Change of Control.** Section 5.3 requires mandatory prepayment of the entire Note upon a Change of Control, defined to include a sale of all or substantially all assets of Maker and its subsidiaries or a sale of all Shares to a Person other than a wholly owned subsidiary. A pledge of the Shares to secure the Senior Indebtedness (and foreclosure on that pledge) is expressly excluded. This means Buyer cannot sell the Company or its assets without first repaying the $6M Note (plus accrued interest), which could constrain exit flexibility.

**Why it matters.** The PIK feature increases the effective cost of the Note if triggered. The Change of Control prepayment limits Buyer's ability to restructure or sell the business within the 36-month Note term without clearing the Seller Note.

**Recommended fix.**

- Model the Company's expected debt service coverage ratio under the Senior Financing to assess the likelihood of PIK being triggered.
- Ensure Buyer's management understands the Change of Control restriction when evaluating any future M&A or restructuring opportunities.
- Confirm that the Subordination Agreement (not in the folder) is consistent with the Note's terms and does not impose additional restrictions.

---

### 8. Key Employee Agreement — Signing Authority and Dual Role

**Where:** Key Employee Agreement, signature page; Buyer Board Consent § 7.2; SPA § 3.2(g)

**Issue.** The Key Employee Agreement is signed by **Renata V. Oduya** in two capacities: (1) as "Chair of the Board of Directors" of the Company (Brannick), and (2) as "Chief Executive Officer" of Buyer (Paikund) in the acknowledgment block for §§ 4.3 and 13.2.

The Buyer Board Consent (§ 7.2) authorizes Buyer, as sole shareholder post-Closing, to elect directors "designated by the Chief Executive Officer of Buyer." The SPA (§ 3.2(g)) requires resignations of existing directors and officers effective as of the Closing. There is no document in the folder showing (a) the resignation of the Company's prior board, (b) the election of Oduya (or any other individual) as a director of the Company, or (c) the appointment of Oduya as Chair of the Company's board.

**Why it matters.** If Oduya was not validly elected as a director of the Company before or at the Closing, her signature as "Chair of the Board of Directors" may be defective. This could raise questions about the validity of the Key Employee Agreement's execution on the Company's side. Additionally, the dual role (CEO of Buyer signing for both Buyer and the Company) creates a potential conflict-of-interest appearance, though it is common in single-shareholder structures.

**Recommended fix.**

- Confirm that the Company's board was validly reconstituted at or before the Closing and that Oduya was elected as a director and appointed Chair. Obtain the written consent or certificate of election for the file.
- If the board reconstitution occurred after the Closing, consider having the Company's board ratify the Key Employee Agreement.
- Document the corporate authority chain clearly to avoid any later challenge.

---

### 9. Customer Concentration and Change-of-Control Consents

**Where:** Disclosure Schedule §§ 2.1, 3.1, 10.1; SPA § 8.2(e)

**Issue.** The Company's top five customers (NYCHA, DCAS, Halberd, Westchester County, Yonkers MHA) generated approximately **$10.9M** in FY 2024 revenue. NYCHA alone represents $4.8M. Several of these contracts required change-of-control consents or notices (Disclosure Schedule § 2.1). SPA § 8.2(e) made receipt of these consents a condition to Closing.

Additionally, Tri-Borough Elevator Parts Supply (the Company's largest supplier at $1.64M in FY 2024) reserved the right to terminate on 60 days' notice following a change of control (Disclosure Schedule § 2.1(f)).

**Why it matters.** Loss of any top-five customer would materially impact the Company's revenue. The Tri-Borough termination right creates supply-chain risk in the 60-day window post-Closing.

**Recommended fix.**

- Confirm all change-of-control consents and notices were delivered at or before Closing. Obtain written evidence for the file.
- Monitor the Tri-Borough relationship during the 60-day post-Closing window. If Tri-Borough has not terminated, the risk has passed, but confirm.
- Review the status of the Halberd consent (Disclosure Schedule § 2.1(d): "prior written consent, not to be unreasonably withheld"). Halberd is the third-largest customer at $1.9M.

---

### 10. Retention Bonuses Not Disclosed Pre-Signing

**Where:** Buyer Working Capital Letter § 4.2 (Item 10); SPA § 1.1 (definition of "Transaction Expenses"); Disclosure Schedule

**Issue.** The Working Capital Letter discloses that, by letters dated **November 3, 2025** (before the SPA signing date of December 15, 2025), Seller promised retention bonuses to six employees, payable 60 days after a change of control. These bonuses (aggregate $85,000 including payroll taxes) were paid on March 31, 2026. The retention letters were **not included in the Data Room** and were located in the Company's personnel files only after the Closing.

The SPA definition of "Transaction Expenses" expressly includes "change-of-control, transaction or retention bonuses payable by the Company as a result of the Closing." Because these bonuses were known to Seller before Signing, they should have been (a) disclosed in the Disclosure Schedule, (b) included in the Estimated Closing Statement under § 2.4, or (c) reflected in the Estimated Closing Transaction Expenses.

**Why it matters.** This is part of the $1,541,700 Working Capital dispute, but it also raises a broader question about the completeness of Seller's disclosures. If other pre-Signing commitments were similarly omitted from the Data Room, there may be additional undisclosed Transaction Expenses or Indebtedness.

**Recommended fix.**

- Pursue this item in the Working Capital Resolution Period (or before the Independent Accountant).
- Request from Seller all pre-Signing communications regarding employee compensation, retention, or change-of-control bonuses (Buyer Working Capital Letter § 6.1(d)).
- Assess whether this omission, standing alone or in the aggregate with other Working Capital items, constitutes a breach of the § 4.7 (Undisclosed Liabilities) or § 4.9 (Material Contracts) representations that would support a separate indemnification claim outside the purchase price adjustment mechanism. Note § 9.5(g) prevents double recovery for the same Loss.

---

### 11. DOB Licensing Phase-In — Incomplete Disclosure

**Where:** Disclosure Schedule § 7.2

**Issue.** Section 7.2 states: "The State of New York elevator mechanic and contractor licensing program is being implemented in phases. Seller makes no disclosure under this item beyond the Permits listed in item 7.1." This is a non-disclosure disguised as a disclosure. It provides no information about (a) which phases are complete, (b) what additional licenses or registrations will be required, (c) when those requirements take effect, or (d) whether the Company or its employees are compliant with any phase-in requirements that have already taken effect.

**Why it matters.** If new licensing requirements take effect post-Closing and the Company or its employees are not in compliance, the Company could face operational restrictions, fines, or loss of Permits. The SPA representation in § 4.14 (Compliance with Laws; Permits) is qualified by this disclosure, potentially limiting Buyer's indemnification recourse.

**Recommended fix.**

- Request from Seller (or from the DOB/NYSDOL directly) a summary of the phase-in timeline and the Company's compliance status under each phase.
- If the phase-in creates near-term compliance obligations, assess the cost and operational impact and determine whether it supports a claim under § 4.14 or § 4.12(d) (licenses in good standing).

---

### 12. Garrison Park Revenue Decline and Contract Termination

**Where:** Disclosure Schedule §§ 6.1(b), 10.1, 10.3; Buyer Working Capital Letter § 3.1

**Issue.** Garrison Park Owners Corp. terminated its maintenance agreement effective February 28, 2025. FY 2024 revenue was $166,200; the ten-month 2025 figure is only $31,800. The Company has a pending collection action for $186,420 in unpaid modernization invoices, and Garrison Park has counterclaimed for $90,000 in delay damages.

**Why it matters.** This is a lost customer and a disputed receivable. The $186,420 receivable is the subject of Working Capital Item 1 (Buyer seeks a full reserve). The $90,000 counterclaim is a potential liability. The total net exposure is approximately $276,420.

**Recommended fix.**

- This is already captured in the Working Capital dispute. Ensure the collection action is being actively managed post-Closing.
- Assess the merits of the $90,000 counterclaim and reserve accordingly.
- Note that the loss of Garrison Park is not material to the overall business (approximately 1% of top-20 revenue), but the disputed receivable and counterclaim should be monitored.

---

### 13. SPA § 6.6 — Five-Year Non-Compete Enforceability

**Where:** SPA § 6.6

**Issue.** Seller is restricted from engaging in the Restricted Business (elevator/escalator maintenance, repair, modernization, inspection) in NY, NJ, and CT for **five years** post-Closing. New York courts generally enforce non-competes in the M&A context (sale of a business) where they are reasonable in scope and duration. Five years is at the outer end of what NY courts have upheld, though it is more defensible in a business-sale context than in an employment context.

**Why it matters.** If the non-compete is found unenforceable, Seller could re-enter the market and compete for the Company's customers and employees. The SPA includes a blue-pencil/reformation provision (§ 6.6(c)), which helps.

**Recommended fix.**

- No action required at this time. The provision is likely enforceable given the M&A context and the reformation savings clause.
- Monitor Seller's post-Closing activities for any potential competitive re-entry, particularly in NJ and CT where the Company may have a lighter presence.

---

### 14. Transition Services Agreement — Not in Folder

**Where:** Referenced in SPA § 1.1, § 3.2(c), § 4.10, § 6.8, § 6.9; IP Assignment Agreement § 3.4; Side Letter ¶ 9; Key Employee Agreement § 5.1

**Issue.** The Transition Services Agreement is referenced throughout the deal documents but is **not included in the folder**. It is identified as an Ancillary Agreement and a closing deliverable (SPA § 3.2(c)). Its terms will govern the post-Closing transition of payroll, IT, insurance procurement, HR administration, and the hosting migration of the Monitoring Platform.

**Why it matters.** Without reviewing the TSA, I cannot confirm that (a) the transition services are adequate for the Company's operations, (b) the fees are reasonable, (c) the term is appropriate, or (d) the TSA addresses the Monitoring Platform hosting migration in a manner consistent with the IP Assignment Agreement.

**Recommended fix.**

- Obtain and review the executed Transition Services Agreement.
- Confirm that the TSA term and scope are sufficient to bridge the gap until the Company has standalone capabilities (particularly for the Seller-sponsored medical plan transition under Side Letter ¶ 9.1 and the payroll transition under ¶ 9.3).

---

### 15. Mutual NDA — Not Reviewed

**Where:** SPA § 1.1 (definition of "Confidentiality Agreement"); SPA § 6.2, § 6.5

**Issue.** The Mutual NDA (4,576 words) is listed in the folder but was not included in the documents provided for review. The SPA provides that the Confidentiality Agreement terminates at Closing solely with respect to information relating to the Company (§ 6.5).

**Why it matters.** If the NDA contains provisions that survive Closing (e.g., with respect to Seller's proprietary information or the terms of the transaction), those obligations continue. I cannot confirm the scope of post-Closing confidentiality obligations without reviewing the NDA.

**Recommended fix.**

- Review the executed Mutual NDA to confirm its termination provisions and any surviving obligations.

---

### 16. Bill of Sale — Incomplete Review

**Where:** Bill of Sale (5 pages; only pages 1–2 provided)

**Issue.** I have reviewed only the first two pages of the Bill of Sale. The remaining three pages (likely including Annex A — the schedule of Shared Assets, and additional provisions) were not provided.

**Why it matters.** Without seeing Annex A, I cannot confirm that the Shared Assets are adequately described or that all assets needed for the Company's operations are included.

**Recommended fix.**

- Obtain and review the complete Bill of Sale, including Annex A.
- Cross-reference the Shared Assets list against the Company's asset register to confirm completeness.

---

## SUMMARY TABLE

| # | Issue | Document(s) | Severity | Status |
|---|---|---|---|---|
| 1 | Working Capital Dispute Notice potentially 5 days late | SPA §§ 2.5(b), 11.2(c); WC Letter | **Critical** | Active dispute; timing risk |
| 2 | Monitoring Platform IP gap (firmware + sensor software not assigned) | SPA § 1.1; IP Assignment § 1.1, Ex. A | **Critical** | Post-Closing; needs amendment |
| 3 | Side Letter narrows Specified Safety Liabilities; Rosario in gap | Side Letter ¶ 3; SPA §§ 1.1, 9.2(d), 9.5(b)(iii), 11.10 | **Critical** | Post-Closing; needs amendment |
| 4 | Buyer's uncapped indemnity for Seller Guarantees | Side Letter ¶ 2.1; DS § 6.7 | **High** | Active; manage replacement |
| 5 | $11.86M multiemployer plan withdrawal liability | DS § 8.1 | **High** | Contingent; monitor |
| 6 | No confirmation of replacement insurance program | DS § 9.1; Side Letter ¶ 8.1 | **High** | Verify immediately |
| 7 | Seller Note PIK and Change of Control prepayment | Seller Note §§ 3.3, 5.3 | **Medium** | Ongoing; model impact |
| 8 | Key Employee Agreement signing authority | Key Employee Agmt. sig. page; Board Consent § 7.2 | **Medium** | Confirm board reconstitution |
| 9 | Customer concentration; Tri-Borough termination right | DS §§ 2.1, 10.1 | **Medium** | Confirm consents; monitor |
| 10 | Retention bonuses undisclosed pre-Signing | WC Letter § 4.2; SPA § 1.1 | **Medium** | In Working Capital dispute |
| 11 | DOB licensing phase-in non-disclosure | DS § 7.2 | **Medium** | Request information |
| 12 | Garrison Park lost customer / disputed AR | DS §§ 6.1(b), 10.3; WC Letter § 3.1 | **Low** | In Working Capital dispute |
| 13 | 5-year non-compete enforceability | SPA § 6.6 | **Low** | Likely enforceable |
| 14 | TSA not in folder | Multiple references | **Medium** | Obtain and review |
| 15 | Mutual NDA not reviewed | SPA § 1.1 | **Low** | Obtain and review |
| 16 | Bill of Sale incomplete (Annex A not seen) | Bill of Sale | **Low** | Obtain full document |

---

*Prepared based on the ten documents in the matter folder. The Transition Services Agreement, Mutual NDA (full text), Subordination Agreement, Schedule 1.1(a) (Accounting Principles), Schedule 1.1(c) (Knowledge Individuals), Schedule 1.1(d) / Bill of Sale Annex A (Shared Assets), and pages 3–5 of the Bill of Sale were not available for review.*