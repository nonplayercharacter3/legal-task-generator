# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Preigosk Interactive, Inc. – Asset Acquisition from Presurt Games LLC: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all six documents in the matter folder. I identify thirteen issues, ranging from one critical timing defect that may have already cost Preigosk its right to dispute the Deferred Revenue Amount, to structural gaps in IP protection and employee covenants. Issues are prioritized below.

---

## CRITICAL

### 1. Adjustment Notice Delivered After the APA Deadline

**Where:** APA § 2.6(a)–(b); TSA § 12.14

**Issue.** APA § 2.6(a) gives Buyer 45 days after the Closing Date to deliver an Adjustment Notice disputing the Deferred Revenue Amount. The Closing occurred on June 30, 2026 (TSA Recital B). Forty-five days after June 30 is **August 14, 2026**. TSA § 12.14 confirms that Preigosk delivered its Adjustment Notice on **September 8, 2026**—25 days after the deadline.

APA § 2.6(b) provides that if Buyer does not deliver a timely Adjustment Notice, "the Estimated Closing Statement and the Deferred Revenue Amount in it shall be final and binding on the Parties for all purposes of this Agreement."

TSA § 12.14 attempts to preserve Preigosk's position by stating that "Nothing in this Agreement… waives or limits any of those rights or remedies." However, a unilateral reservation in a side agreement cannot override an express deadline in the APA. The APA is the governing document for the purchase-price adjustment mechanism, and its "final and binding" language is unambiguous.

**Why it matters.** The Deferred Revenue Amount directly reduces the $38 million Purchase Price dollar-for-dollar (APA § 2.5). If Preigosk's dispute is that Seller understated the Deferred Revenue Amount (i.e., Preigosk owes more post-Closing obligations than reflected), a final-and-binding determination at a lower number means Preigosk pays less at Closing but inherits more unfunded delivery obligations. Conversely, if Preigosk argued the amount was overstated, it has lost the right to recover the overpayment. In either case, the economic adjustment is locked in on terms Preigosk may not have accepted.

**Recommended fix.**
- **Immediate:** Assess whether Seller has affirmatively relied on the § 2.6(b) finality provision (e.g., by refusing to negotiate or by asserting the amount is final in correspondence). If Seller has not yet invoked § 2.6(b), Preigosk should raise the issue diplomatically and seek a written waiver or extension from Seller. Given the TSA was negotiated and signed by both parties on October 5, 2026—*after* the September 8 notice—there is an argument that Seller's execution of the TSA (which acknowledges the dispute is pending) constitutes a waiver of the strict deadline or at least an estoppel against asserting finality.
- **If waiver is obtained:** Proceed with the § 2.6(c) dispute process (30 days for Seller to respond, 20 days of negotiation, then Independent Accountant).
- **If waiver is denied:** Preigosk should evaluate the dollar magnitude of the dispute. If the difference is material, consider whether a claim for equitable estoppel or waiver based on Seller's course of performance (signing the TSA with full knowledge of the notice) is viable under New York law. Document all communications showing Seller's awareness.

---

## HIGH

### 2. Six-Month Survival Period for Non-Fundamental Representations

**Where:** APA § 9.1

**Issue.** All representations and warranties other than the Fundamental Representations survive only **six (6) months** after the Closing Date. The Fundamental Representations (APA § 1.1 definition) are limited to organization, authority, title to tangible assets/contracts, and brokers. Critically excluded from "Fundamental" status are:

- § 4.6 (Financial Information; Deferred Revenue)
- § 4.9 (Intellectual Property—ownership, employee assignments, open source, no-infringement)
- § 4.10 (IT Systems; Data Privacy)
- § 4.11 (Compliance with Laws, including loot box and age-rating regulations)
- § 4.12 (Litigation)
- § 4.13 (Employees and Contractors)
- § 4.14 (Taxes)

Six months from the June 30, 2026 Closing is **December 30, 2026**.

**Why it matters.** For a live-operations game franchise with player data, platform relationships, and ongoing content commitments, many material problems will not manifest within six months:

- A former contractor's IP ownership claim could surface at any time (APA § 4.9(c)).
- A COPPA or GDPR violation discovered by a regulator typically takes 12–24 months to emerge (APA § 4.10(b)).
- A platform holder's audit of refund/chargeback patterns would likely occur in the first annual reconciliation cycle, potentially after month 6 (APA § 4.6(d)).
- Tax audits for the pre-Closing period can arise years later (APA § 4.14).

The $3.8 million Indemnity Cap (APA § 9.5(a)) applies to these representations, and the 6-month window means Preigosk must discover, quantify, and notify of any claim before December 30, 2026.

**Recommended fix.**
- **Before the survival period expires (by December 30, 2026):** Conduct a targeted post-Closing audit of (a) open-source compliance in the Hearthline Engine and Rimeward Source Code, (b) player data processing against GDPR/COPPA requirements, (c) platform refund/chargeback trends, and (d) any pending or threatened litigation. Document findings contemporaneously.
- **If issues are identified:** Deliver written notice of claim under APA § 9.1 before the survival period expires. The notice need not be a final quantification—APA § 9.1 states that a claim "noticed in that manner and within that period survives until finally resolved."
- **Going forward (for any amendment or renewal negotiations with Seller):** Seek to extend survival for IP representations (§ 4.9) and data privacy (§ 4.10) to at least 18–24 months, or tie them to the applicable statute of limitations.

---

### 3. IP Title Warranties Cover Only Registered IP

**Where:** IP Assignment Agreement § 3; APA § 1.1 (definition of "IP Title Warranties"); APA § 9.5(c)(ii)

**Issue.** The "IP Title Warranties" are defined in APA § 1.1 as "the representations and warranties of Seller in Section 3 of the IP Assignment Agreement." Section 3 of the IP Assignment Agreement contains only two representations:

- § 3.1: Assignor is the sole and exclusive owner of the **Registered Assigned IP**.
- § 3.2: Each item of **Registered Assigned IP** is properly recorded and fees are paid.

These are excluded from the Indemnity Cap and Basket (APA § 9.5(c)(ii)) and survive for six years (as Fundamental Representations would—but they are *not* listed as Fundamental Representations in APA § 1.1; they are separately excluded from the cap). However, they cover **only** the registered trademarks and copyrights in IP Assignment Schedule 1.

The following are **not** covered by the IP Title Warranties and therefore fall under the general APA § 4.9 representations, which are subject to the 6-month survival and $3.8 million cap:

- Unregistered trademarks (RIMEWARD word marks in unregistered jurisdictions, HEARTHLINE as a trade name)
- All copyrights in the Rimeward Source Code and Hearthline Engine (unless separately registered)
- Trade secrets, know-how, design documents, game design bibles
- Employee/contractor IP assignment agreements (APA § 4.9(c))
- Open source compliance (APA § 4.9(e))
- Non-infringement (APA § 4.9(f))

**Why it matters.** The most valuable assets in this acquisition—the Hearthline Engine source code, the Rimeward Source Code, and the unregistered trade secrets—are protected only by representations that expire in six months and are subject to a $3.8 million cap. If a former developer claims ownership of a core component of the engine, or if an open-source copyleft violation is discovered, Preigosk's indemnification recourse may be time-barred or capped well below the actual loss.

**Recommended fix.**
- **Immediate:** Before December 30, 2026, complete a comprehensive IP audit covering: (a) all employee and contractor assignment agreements (request copies under IP Assignment § 6.4), (b) open-source software inventory and license compliance (cross-reference APA § 4.9(e) Disclosure Schedule against actual code), and (c) any unregistered marks in active use.
- **If gaps are found:** Deliver a claim notice under APA § 9.1 before the survival period expires.
- **Structural (for any future negotiation with Seller):** The IP Title Warranties should have been drafted to cover all Purchased IP, not just registered items. If a side letter or amendment is possible, seek to expand the definition.

---

### 4. Key Employee Non-Compete Excludes Mobile Games

**Where:** Key Employee Agreement § 8.1 (definition of "Competing Business"); § 2.2 (Duties)

**Issue.** "Competing Business" is defined as "the business of developing or publishing tactical role-playing video games for play on personal computers or home video game consoles, **and not including games designed for play on smartphones or tablets**." Section 2.2 similarly limits Fenwright's duties to "Rimeward titles developed for personal computers and home video game consoles."

Schedule A to the APA lists *Rimeward: Pocket Tactics* as an Acquired Title on iOS and Android, with "live operations and in-app purchases ongoing."

**Why it matters.** Preigosk is paying $38 million for a franchise that includes a live mobile title. Fenwright, as creative director, has intimate knowledge of the Pocket Tactics game design, narrative, characters, and live-ops content pipeline. After her 12-month post-employment restricted period, she is free to join a competitor developing a mobile tactical RPG—or to develop one herself—without breaching the non-compete. Even during the restricted period, the covenant does not prevent her from working on a mobile game in a non-"leadership" capacity (e.g., as a consultant or designer without a "creative, design, development or production leadership" title, per § 8.2).

**Recommended fix.**
- **Before the restricted period begins (i.e., before Fenwright's employment ends):** Negotiate an amendment to § 8.1 to remove the mobile exclusion, or at minimum to include "tactical role-playing video games" without a platform limitation. Given that she is receiving $600,000 in retention awards and a $250,000 signing bonus, there is consideration to support the amendment.
- **If amendment is not possible:** Ensure that the confidentiality covenant (§ 7) and the IP assignment (§ 9) are airtight, and consider whether a separate, mobile-specific non-solicitation of players or community members is warranted (though this would be unusual).
- **Practical:** When Fenwright's employment ends, request that she certify compliance with § 7.4 (return of property, deletion of confidential information) and provide the § 8.7 notice to any new employer.

---

### 5. Inconsistent Governing Law and Jurisdiction Across Ancillary Agreements

**Where:** TSA § 11.1 (Delaware law); § 11.2 (Delaware Court of Chancery / Superior Court / D. Del.); APA § 11.9 (New York law); § 11.10 (New York County); IP Assignment § 7.6 (New York); Bill of Sale § 9.6 (New York); Key Employee § 11.8 (New York)

**Issue.** The TSA is governed by Delaware law and subject to exclusive jurisdiction in Delaware courts. Every other agreement is governed by New York law and subject to New York County courts. The TSA is the agreement through which Seller continues to operate Preigosk's live-operations infrastructure—a critical dependency through at least March 31, 2027.

**Why it matters.**
- **Litigation fragmentation:** If Preigosk faces a situation where a TSA breach (e.g., a security incident or service failure) is intertwined with an APA indemnification claim or an IP Assignment claim, it may need to file in two different jurisdictions under two different bodies of law.
- **Chancery Court limitation:** The TSA designates the Delaware Court of Chancery as the primary forum. The Chancery Court has jurisdiction only over matters of equity (contracts, fiduciary duties). A claim for breach of a service-level obligation or for damages would likely need to be filed in the Delaware Superior Court or the U.S. District Court for the District of Delaware. This creates uncertainty about the actual forum.
- **Substantive law differences:** Delaware and New York differ on issues such as the enforceability of service-level disclaimers, the scope of "commercially reasonable efforts," and the availability of certain remedies.

**Recommended fix.**
- **If the TSA can still be amended** (it is ongoing through March 2027): Seek to conform the governing law and jurisdiction to New York, consistent with the APA and all other Ancillary Agreements. APA § 11.14 provides that "An Ancillary Agreement controls as to its specific subject matter; otherwise the APA controls." A governing-law clause is arguably not "specific subject matter" of the services, so there is a textual argument that the APA's New York choice should prevail. Raise this with Seller.
- **If amendment is not feasible:** Ensure that any dispute strategy accounts for the split. For service-level or operational disputes, proceed in Delaware. For claims that implicate the APA's indemnification or the IP Assignment, proceed in New York. Consider whether a single integrated claim can be brought in New York by framing it as an APA claim rather than a TSA claim.

---

## MEDIUM

### 6. Disaster Recovery Testing Frequency Is Insufficient

**Where:** TSA Schedule B, Item 5

**Issue.** The schedule requires Provider to "test its restoration procedures **at least once** during the extended Service Term of the Live-Ops Hosting Services" (i.e., once between the Restatement Date of October 5, 2026 and March 31, 2027, or potentially through May 31, 2027 with extensions). The Recovery Time Objective is 8 hours.

**Why it matters.** Preigosk's live games—*Rimeward*, *Rimeward II: Ashen Crown*, and *Rimeward: Pocket Tactics*—are dependent on this infrastructure. A single DR test over a six-month period does not provide adequate confidence that the 8-hour RTO is achievable, particularly as the environment evolves with content updates and player growth. If a catastrophic failure occurs and the restoration procedure has not been tested recently, player downtime could exceed the 99.5% availability SLA and trigger significant reputational and financial harm.

**Recommended fix.**
- Request that Provider conduct DR tests **quarterly** (at least once every 90 days) during the extended Service Term, with written results delivered to Preigosk within 5 Business Days of each test.
- If Provider resists, at minimum require a test within the first 60 days of the extended term and another within 30 days before the scheduled Cutover, so that Preigosk has confidence in the recovery procedure before it must execute the migration itself.

---

### 7. Bill of Sale Inspection Window Is Only 10 Business Days

**Where:** Bill of Sale § 3.4

**Issue.** Preigosk has only 10 Business Days after delivery of the Transferred Assets to identify missing or materially damaged items. The Transferred Equipment includes development workstations, build servers, network equipment, audio gear, motion capture systems, and QA hardware (Bill of Sale Schedule 1, Part A). The Development Devices include PlayStation, Xbox, Nintendo, and mobile hardware (Schedule 1, Part B).

**Why it matters.** A full inventory and condition check of a studio's hardware—potentially hundreds of items across multiple categories—within 10 Business Days is aggressive. If items are discovered to be missing or damaged after the window closes, Preigosk's remedy is limited to the general APA indemnification (subject to the 6-month survival and $3.8M cap) rather than the specific delivery-receipt mechanism.

**Recommended fix.**
- **Operationally:** Assign a dedicated team to perform the inventory reconciliation immediately upon delivery, using the itemized list in Section 2.1(h) of the Disclosure Schedule (incorporated by reference in Bill of Sale Schedule 1). Do not wait until the 10th Business Day.
- **Contractually (if a post-Closing amendment or side letter is possible):** Extend the inspection period to 30 Business Days, or provide that the 10-day period runs from the later of (a) delivery of all items or (b) delivery of the complete inventory list with serial numbers.

---

### 8. Development Device Transfer Depends on Platform Holder Consent

**Where:** Bill of Sale § 4.2; APA § 2.9

**Issue.** Console development kits (PlayStation, Xbox, Nintendo) are typically licensed, not sold, by the platform holders. Bill of Sale § 4.2 acknowledges this: "To the extent any Development Device is leased or licensed to Seller by a platform holder, or its transfer requires the consent of or registration with a platform holder, Section 2.9 of the Purchase Agreement applies." APA § 2.9 provides that if consent is not obtained, Seller holds the asset for Buyer's benefit and the parties may use "subcontracting, sublicensing or subleasing" as interim arrangements.

**Why it matters.** If any platform holder delays or withholds consent to transfer development kits, Preigosk cannot directly use those kits for *Rimeward III* (in pre-production per APA Schedule A) or for patches to existing titles. The interim arrangements in APA § 2.9 are workable but create operational friction and dependency on Seller.

**Recommended fix.**
- **Confirm status:** Determine which platform holder consents were listed in Section 4.3 of the Disclosure Schedule and whether they were obtained before Closing (APA § 7.2(e) made this a condition to Buyer's closing obligation). If all consents were conditions to closing and Closing occurred, the consents should have been obtained. Verify.
- **If any consent is outstanding:** Escalate under APA § 6.4 (Seller's obligation to use commercially reasonable efforts to obtain consents) and § 6.10 (further assurances). Document the dependency and track it to resolution.
- **For mobile devices (Bill of Sale Schedule 1, Part B-4):** Confirm that iOS and Android development devices (which are typically owned, not licensed, by the developer) were properly transferred without platform holder involvement.

---

### 9. Key Employee Agreement Auto-Renewal Requires 90-Day Advance Notice

**Where:** Key Employee Agreement § 3.2

**Issue.** After the Initial Term (3 years from the Effective Date, i.e., through approximately June 30, 2029), the agreement "automatically renews for successive one-year periods" unless either party gives written notice of non-renewal at least 90 days before the end of the then-current term. Non-renewal by the Company is treated as a termination without Cause (triggering all § 6.4 benefits).

**Why it matters.** If Preigosk's business strategy changes and it wishes to restructure the Rimeward creative team after the Initial Term, it must give notice by approximately **April 1, 2029** (90 days before June 30, 2029). Missing this deadline locks Preigosk into another year with full termination-benefit exposure if it later decides to part ways.

**Recommended fix.**
- **Calendar the deadline:** Set an internal reminder for **January 1, 2029** (giving a 3-month buffer before the April 1 notice deadline) to assess whether Preigosk intends to renew or restructure.
- **If non-renewal is anticipated:** Ensure the decision is made well before the 90-day window so that any transition planning (successor creative director, knowledge transfer) can begin.

---

### 10. Seller Retains Source Code Access Through the TSA Period

**Where:** IP Assignment Agreement § 4.1; § 4.3; TSA Schedule A, Part 1 (end date March 31, 2027)

**Issue.** IP Assignment § 4.1 requires Seller to delete all copies of the Rimeward Source Code and Hearthline Engine after delivery, "except to the extent Assignor is required to access them to perform services under the Transition Services Agreement, and then only for the term of and in accordance with that agreement." The Live-Ops Hosting Services run through March 31, 2027 (extendable to May 31, 2027). The deletion certificate is due 30 days after the later of Closing or the end of the last TSA service requiring access (IP Assignment § 4.3).

**Why it matters.** Seller (a non-compete party under APA § 6.7, but still a separate entity with its own personnel) will have access to Preigosk's crown-jewel source code for at least 9 months post-Closing. While TSA § 7.1 confirms the code is owned by Preigosk and § 8.1–8.3 impose confidentiality and security obligations, the risk of unauthorized retention, copying, or disclosure during this period is non-trivial. APA § 6.6 (post-Closing confidentiality) applies, but it is a covenant, not a structural control.

**Recommended fix.**
- **Technical controls:** Require that Seller's access to the source code during the TSA period be limited to specific named individuals (cross-reference TSA Schedule A, Part 3 – Key Personnel), with all access logged and auditable. If the Hosting Environment includes build servers with source code checkout, ensure those are access-controlled.
- **Audit right:** Exercise the TSA § 5.6 audit right (once per 12 months) to verify that Seller's systems contain only the access necessary for TSA performance and no extraneous copies.
- **Deletion certificate:** When the TSA period ends, promptly request the deletion certificate under IP Assignment § 4.3 and verify it. If Seller has extended the TSA by one or two months, the deletion clock restarts.

---

## LOWER PRIORITY

### 11. Lease: Long-Term Commitment and Renewal Decision Deadline

**Where:** Lease § 1.1(h) (Expiration: June 30, 2033); § 3.4 (Renewal option: 5 years at 95% FMV; exercise window: 18–12 months before expiration)

**Issue.** Preigosk is committed to 14,200 RSF in Brooklyn through June 30, 2033 (7 years), with an option to extend 5 more years. The renewal option must be exercised between **December 31, 2031** (18 months before expiration) and **June 30, 2032** (12 months before expiration). If Preigosk wishes to renew, it must decide by end of 2031. If it wishes to exit, it is still obligated through 2033 (or potentially in holdover at 150–200% rent under § 18.2).

**Why it matters.** This is a $852,000–$1,017,430/year base rent commitment (plus operating expenses, taxes, and electricity) for a total potential exposure of 12 years. If the Rimeward franchise underperforms or Preigosk decides to consolidate studios, the lease is a significant fixed cost.

**Recommended fix.**
- **Calendar:** Set a reminder for **Q3 2031** to begin the renewal/exit analysis.
- **Flexibility:** Note that § 10.2 permits assignment to Affiliates or an acquirer of substantially all assets without Landlord consent. This provides an exit path if Preigosk is acquired or restructured.
- **Budget:** Model the total occupancy cost (base rent + operating expense pass-through + electricity + supplemental cooling at $850/ton/year per Exhibit C § 2) into the franchise's operating budget.

---

### 12. Lease: Subordination to Mortgage

**Where:** Lease § 15.1

**Issue.** The lease is subordinate to existing and future mortgages on the Building, subject to a SNDA (subordination, non-disturbance and attornment agreement) from the mortgage holder. Landlord must deliver the SNDA from the existing mortgage holder within 60 days after the Lease Date (i.e., by approximately July 31, 2026).

**Why it matters.** If the Landlord defaults on its mortgage and the property is foreclosed, Preigosk's tenancy could be extinguished unless the SNDA provides non-disturbance. Without a properly delivered SNDA, Preigosk's 7-year (potentially 12-year) studio commitment is at risk.

**Recommended fix.**
- **Verify:** Confirm that the SNDA from the existing mortgage holder was delivered within the 60-day window. If not, demand it immediately under § 15.1.
- **Review terms:** Ensure the SNDA provides that (a) Preigosk's possession will not be disturbed so long as no Event of Default is continuing, and (b) the successor mortgagee attorns to the lease.

---

### 13. APA § 6.12: 90-Day Deadline to Remove Seller's Name

**Where:** APA § 6.12

**Issue.** Preigosk must remove Seller's name and logos from "the credits, splash screens and storefront listings of the Acquired Titles" within 90 days after the Closing Date (i.e., by approximately **September 28, 2026**), other than historical credits and legal notices required by Law or a Platform Agreement.

**Why it matters.** This requires coordinated action across all platforms (Steam, PlayStation, Xbox, Nintendo, Apple, Google) and may require platform-holder approval for listing changes. If the deadline has already passed (given the TSA was signed October 5, 2026), Preigosk may be in technical breach of a covenant.

**Recommended fix.**
- **Confirm compliance:** Verify whether the name/logo removal was completed by September 28, 2026. If not, assess whether any Platform Agreement requirements or historical credit obligations excuse the delay, and document the basis.
- **If in breach:** This is a covenant (not a representation), so it survives until performed (APA § 9.1). The risk is that Seller could claim a breach of covenant as a basis for set-off against any amount Preigosk owes Seller (e.g., under the Deferred Revenue adjustment). Given the criticality of Issue 1 above, Preigosk should avoid giving Seller any additional leverage.

---

## Appendix: Issue Priority Matrix

| # | Issue | Document / Section | Priority | Deadline / Trigger |
|---|---|---|---|---|
| 1 | Late Adjustment Notice | APA § 2.6(a)–(b); TSA § 12.14 | **Critical** | Immediate |
| 2 | 6-month survival | APA § 9.1 | **High** | Dec 30, 2026 |
| 3 | IP Title Warranties gap | IP Assignment § 3; APA § 9.5(c) | **High** | Dec 30, 2026 |
| 4 | Non-compete excludes mobile | Key Employee § 8.1, § 2.2 | **High** | Before Fenwright's employment ends |
| 5 | Governing law inconsistency | TSA § 11.1–11.2 | **High** | Next amendment opportunity |
| 6 | DR testing frequency | TSA Schedule B § 5 | Medium | Next 60 days |
| 7 | 10-day inspection window | Bill of Sale § 3.4 | Medium | At delivery |
| 8 | Dev device platform consent | Bill of Sale § 4.2; APA § 2.9 | Medium | Confirm at Closing |
| 9 | Auto-renewal notice | Key Employee § 3.2 | Medium | Jan 1, 2029 |
| 10 | Seller source code access | IP Assignment § 4.1, § 4.3 | Medium | Ongoing through Mar 2027 |
| 11 | Lease renewal deadline | Lease § 3.4 | Lower | Q3 2031 |
| 12 | SNDA delivery | Lease § 15.1 | Lower | Verify by Jul 31, 2026 |
| 13 | Seller name removal | APA § 6.12 | Lower | Verify by Sep 28, 2026 |

---

*All references are to the documents as provided in the matter folder. I have not independently verified the Disclosure Schedule, which is referenced throughout but not included in the folder.*