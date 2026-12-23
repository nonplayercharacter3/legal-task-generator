# MEMORANDUM

**To:** Partner of Record
**From:** Associate
**Re:** Movusk Interactive, Inc. / Kogouv Engine Technologies, Inc. — Review of License Agreement Document Set
**Date:** [Current Date]

---

## SUMMARY

I have reviewed all nine documents in the matter folder. I have identified **four critical issues**, **four high-priority issues**, and several moderate and minor items. The most serious problems are: (1) the engine exclusivity clause in the executed Agreement is dramatically broader than what was commercially agreed in the Term Sheet; (2) Movusk's November 2026 letter regarding the Tandrel acquisition incorrectly asserts that no consent is required under the Change of Control provision, exposing Movusk to a termination right; and (3) the Order Form contains a governing law and jurisdiction clause that conflicts with both the Term Sheet and the main Agreement, and which—under the order of precedence—would displace them.

---

## CRITICAL ISSUES

### Issue 1: Engine Exclusivity Clause Departs Materially from the Term Sheet

**Documents:** Software License Agreement § 2.5; Term Sheet §§ 5.1–5.5

**What the Term Sheet agreed:**

The Term Sheet (dated January 23, 2026) negotiated a narrow exclusivity:

- **Scope:** "console titles published in North America" only (Term Sheet § 5.1).
- **Platform carve-out:** "Titles on PC and mobile platforms, and titles published outside North America, are not subject to the exclusivity" (Term Sheet § 5.2).
- **Duration:** "during the Term only" (Term Sheet § 5.1). No post-term tail.
- **Existing titles:** "Titles in development or commercially released before the effective date of the definitive agreement, together with their patches, expansions, downloadable content and remasters, are not subject to the exclusivity" (Term Sheet § 5.3).
- **Internal tools and middleware:** "Nothing in this Section 5 restricts Movusk from maintaining its existing internal tools and technology for titles outside the agreed scope, or from using middleware (including physics, audio, animation and networking middleware) integrated with the Kogouv Forge Engine" (Term Sheet § 5.4).
- **Condition on Kogouv:** "The exclusivity is conditional on the Kogouv Forge Engine maintaining approved middleware status on the console platforms to which a relevant title is targeted. If Kogouv ceases to hold that status for a platform, the exclusivity will not apply to titles for that platform" (Term Sheet § 5.5).

**What the executed Agreement provides:**

Section 2.5 of the Agreement states:

> "during the Term **and for a period of eighteen (18) months thereafter**, Licensee shall not, and shall cause its Affiliates not to, develop, publish or distribute **any video game or other interactive software product, on any platform and anywhere in the world**, using any game engine other than the Licensed Engine. Licensee shall not license, acquire or commission the development of any game engine for use in any such product during that period."

**Comparison:**

| Dimension | Term Sheet | Agreement § 2.5 |
|---|---|---|
| Product scope | Console titles | Any video game or interactive software product |
| Platform | Console only | Any platform |
| Geography | North America | Anywhere in the world |
| Duration | Term only | Term + 18 months |
| Existing titles carve-out | Yes | No |
| Internal tools / middleware carve-out | Yes | No |
| Condition on Kogouv's middleware status | Yes | No |
| Prohibition on acquiring/licensing engines | Not stated | Express |

**Why it matters to Movusk:**

This is the single most commercially significant deviation in the document set. As drafted, Section 2.5 would prohibit Movusk from:

- Developing or publishing **any** game on **any** engine (including proprietary in-house engines) for **any** platform (PC, mobile, cloud) in **any** territory for the full Term plus 18 months;
- Acquiring or licensing **any** game engine technology during that period, even for projects outside the console/North America scope that was the basis for the pricing negotiation;
- Continuing existing titles on their current engines (no carve-out for titles in development before March 2, 2026).

The Term Sheet makes clear that the pricing (US$1,850,000/year, no royalties) was negotiated in consideration of a *limited* exclusivity. The Agreement's much broader restriction was not the deal Movusk's business team agreed. If Kogouv later argues that the broader exclusivity supports the fee structure or resists a reduction at renewal, Movusk is in a weak position because the executed Agreement is what it signed.

Additionally, the absence of the middleware-status condition (Term Sheet § 5.5) means that if Kogouv loses approved middleware status on a console platform, Movusk remains bound by the exclusivity for that platform—potentially unable to ship a console title while still contractually barred from using an alternative engine.

**Recommended fix:**

- Execute a Second Amendment restoring the exclusivity to the scope negotiated in the Term Sheet: console titles, North America, Term only, with the existing-titles carve-out, the internal-tools/middleware carve-out, and the condition on Kogouv's middleware status.
- If Kogouv resists, at minimum negotiate: (a) removal of the 18-month post-term tail; (b) limitation to console titles; (c) addition of the existing-titles carve-out; and (d) addition of the middleware-status condition.
- If the Agreement cannot be amended, document the discrepancy in a file note and raise it at the next renewal negotiation as evidence that the fee was not supported by the broader restriction.

**Flag:** The Term Sheet is non-binding (Term Sheet § 15.1), so Movusk cannot enforce it as a contract. However, it is strong evidence of the parties' commercial understanding and could support a claim of mutual mistake or rectification if the deviation was clerical rather than intentional. I would need to confirm with the business team whether this broader language was deliberately accepted during final negotiations or whether it was an error in Kogouv's drafting that went uncaught.

---

### Issue 2: Change of Control — Movusk's Letter Incorrectly Asserts No Consent Is Required

**Documents:** Software License Agreement §§ 1.5, 13.4; Movusk Letter (November 12, 2026) §§ 2.3–2.4; Term Sheet § 1.2

**The contractual requirement:**

Section 1.5(a) defines "Change of Control" to include:

> "the acquisition by any person or group of persons acting in concert, directly or indirectly, in a single transaction or a series of related transactions, of beneficial ownership of more than fifty percent (50%) of the voting securities of Licensee **or of any entity that directly or indirectly controls Licensee**."

Section 13.4 provides:

> "If Licensee undergoes a Change of Control, **including the acquisition by any person of more than fifty percent (50%) of the voting securities of any entity that directly or indirectly controls Licensee**, without the **prior written consent of Licensor**, Licensor may terminate this Agreement and all licenses granted under it by giving Licensee not less than 30 days' written notice, which notice may be given at any time within one hundred and eighty (180) days after Licensor becomes aware of the completion of the Change of Control."

**The Transaction:**

Per Movusk's own letter and Annex B: Tandrel Entertainment Group, S.A. is acquiring 100% of Movusk Holdings Group Ltd., which in turn owns 100% of Movusk Interactive, Inc. (the Licensee). Movusk Holdings "directly controls" Movusk. Tandrel's acquisition of Movusk Holdings is therefore a Change of Control under Section 1.5(a), and Section 13.4's express reference to "the acquisition by any person of more than fifty percent (50%) of the voting securities of any entity that directly or indirectly controls Licensee" removes any doubt.

**The error in Movusk's letter:**

Section 2.4 of the letter states:

> "Because the Transaction takes place at the parent level, and Movusk will remain the same legal entity and the licensee under the Agreement, **no consent is required from Kogouv under the Agreement in connection with the Transaction**. We are sending this letter as a courtesy."

This is legally incorrect. The Agreement does not distinguish between direct and indirect changes of control. The definition and the termination right both expressly capture parent-level acquisitions.

**Why it matters to Movusk:**

1. **Kogouv has a termination right.** Because Movusk has not obtained (and has not even requested) Kogouv's prior written consent, Kogouv may terminate the Agreement at any time within 180 days after it becomes aware of the completed Change of Control. If the Transaction closes on February 15, 2027, Kogouv could terminate as late as approximately August 14, 2027.

2. **Loss of post-term distribution rights.** Section 2.6 preserves post-term distribution rights for released games only "other than a termination by Licensor under Section 13.2, 13.3 or **13.4**." A termination for Change of Control therefore strips Movusk of its right to continue distributing, selling, patching and supporting any Licensed Game released before termination. This is existential for "Project Halcyon" if it has launched by the time Kogouv exercises its right.

3. **Loss of the Hosted Build Service.** Section 7.3 of the First Amendment provides that the Hosted Build Service "ends automatically on termination or expiration of the Agreement." Movusk would lose its CI/CD infrastructure for engine builds with only 30 days to export Build Data (First Amendment § 4.8).

4. **The letter undermines Movusk's position.** By affirmatively stating that "no consent is required," Movusk has put Kogouv on notice of the Transaction and simultaneously told Kogouv that Movusk does not believe consent is needed. If Kogouv objects, it can point to this letter as evidence that Movusk was aware of the obligation and chose to ignore it. This could support an argument of willful breach or bad faith.

5. **Assignment restriction.** Section 15.2 prohibits assignment "whether voluntarily, by operation of law or otherwise, without Licensor's prior written consent." While a parent-level stock deal is unlikely to constitute an assignment of the contract (the contracting entity is unchanged), the "by operation of law" language gives Kogouv an additional argument if it wishes to resist the Transaction.

**Recommended fix:**

- **Immediately** send a supplemental letter to Kogouv (a) correcting the statement in Section 2.4, (b) expressly requesting Kogouv's prior written consent to the Change of Control under Section 13.4, and (c) providing any additional information Kogouv may need to make its decision. Do this before the Transaction closes if at all possible.
- If Kogouv consents in writing, obtain and file the consent. The consent should be in a form that satisfies Section 16.7 (written, signed by authorized representatives).
- If Kogouv withholds consent or does not respond before closing, assess the risk that Kogouv will terminate post-closing. Consider whether to seek a standstill or a negotiated transition period as a condition of closing the Tandrel deal.
- Brief Tandrel's deal team on this risk. The Tandrel acquisition agreement may need to be reviewed to confirm whether the Kogouv contract is a material contract whose loss would affect closing conditions or post-closing indemnities.
- **Do not** allow the November 12 letter to remain uncorrected in the file. If Kogouv later asserts breach, the letter is an adverse document.

**Flag:** I cannot determine from the documents alone whether Kogouv has responded to the November 12 letter or whether any consent discussion has taken place. Please confirm with the client.

---

### Issue 3: Governing Law and Jurisdiction Conflict — Order Form Displaces the Agreement

**Documents:** Order Form § 8; Software License Agreement § 16.1; Term Sheet § 13.1; Agreement § 16.6 (Order of Precedence)

**The conflict:**

| Document | Governing Law | Jurisdiction |
|---|---|---|
| Term Sheet § 13.1 (agreed position) | New York | State and federal courts, New York County |
| Agreement § 16.1 | New York | State and federal courts, New York County |
| **Order Form § 8.1–8.2** | **California** | **State courts only, San Mateo County** |

**The order of precedence:**

Section 16.6 of the Agreement provides:

> "In the event of any conflict or inconsistency between these documents, the following order of precedence applies: any Amendment, then the **Order Form**, then the Agreement, then the Service Level Schedule."

Because the Order Form ranks above the Agreement, its California governing law and San Mateo County jurisdiction clause controls. This means:

- Disputes involving the Order Form (which contains the fees, seats, platforms, delivery terms, and all the key commercial parameters) will be governed by **California law** and heard in **San Mateo County state courts**.
- The Agreement's New York law and New York County jurisdiction apply only to disputes that do not implicate the Order Form.
- The Order Form limits jurisdiction to "state courts" (omitting federal courts), while the Agreement includes "state and federal courts." This means Movusk cannot remove a case to federal court in San Mateo County even if it otherwise would have diversity jurisdiction.

**Why it matters to Movusk:**

1. **The Term Sheet clearly negotiated for New York.** Section 13.1 states the definitive agreement "will be governed by the laws of the State of New York, with exclusive jurisdiction in the state and federal courts located in New York County, New York." The Order Form's California clause is inconsistent with this agreed position.

2. **Practical disadvantage.** Movusk is a New York corporation headquartered in New York. Litigating in San Mateo County, California, under California law, is more costly and less convenient than litigating in New York County under New York law. California law may also differ from New York law on issues relevant to this Agreement (e.g., interpretation of limitation of liability clauses, enforceability of jury trial waivers, and the treatment of software licenses in bankruptcy).

3. **Jury trial waiver.** Section 16.2 of the Agreement waives jury trial. California courts generally enforce such waivers, but the interplay with the California clause in the Order Form (which does not contain its own jury waiver) creates uncertainty about whether the waiver applies to Order Form disputes.

4. **The First Amendment does not resolve the conflict.** The First Amendment (which ranks highest in the precedence order) does not contain its own governing law or jurisdiction clause. It incorporates the Agreement by reference (First Amendment § 9.1: "each reference in the Agreement, the Order Form and the Service Level Schedule to 'this Agreement' or 'the Agreement' includes the Agreement as amended by this First Amendment"). This does not override the Order Form's Section 8.

**Recommended fix:**

- Execute a Second Amendment (or a corrected Order Form) that either (a) deletes Order Form § 8 and provides that the Agreement's § 16.1 governs all disputes, or (b) amends Order Form § 8 to conform to New York law and New York County jurisdiction (state and federal courts).
- If Kogouv resists, argue that the Order Form's California clause is a drafting error inconsistent with the parties' clearly documented agreement in the Term Sheet and the main Agreement, and that it should be rectified.
- In the interim, be aware that any dispute notice should reference the correct forum. If Movusk sends a dispute notice under Section 14.1 of the Agreement, Kogouv could argue that the Order Form's jurisdiction clause controls and that the dispute must be brought in San Mateo County.

**Flag:** I cannot determine from the documents whether this was a deliberate Kogouv drafting choice or an error. Given that Kogouv is a Delaware corporation headquartered in San Mateo, California, it is possible that Kogouv's standard Order Form template included its home-jurisdiction clause and it was not caught in negotiation. Please confirm with the business team.

---

### Issue 4: Build Data Excluded from Confidential Information Regime

**Documents:** First Amendment § 3.3 (inserting Agreement § 8.7); First Amendment § 1.1(c) (definition of "Build Data"); Agreement § 8.1 (definition of "Confidential Information")

**The problem:**

First Amendment § 3.3 inserts new Section 8.7 into the Agreement:

> "Build Data shall **not** constitute Confidential Information for the purposes of this Agreement. Licensor's obligations with respect to the hosting, processing, security, use and protection of Build Data are set out **exclusively** in Section 4 of the First Amendment."

"Build Data" is defined (First Amendment § 1.1(c)) as:

> "all source code (including Licensee Modifications and Licensee's copies of Engine Source Code), **Licensee Content**, project files, configuration files, **unreleased builds of Licensed Games**, Build Artifacts and other data and materials uploaded to, stored in, or generated by the Hosted Build Service by or for Licensee or its Affiliates."

Under the Agreement's existing confidentiality definition (Section 8.1), the following are expressly listed as Licensee's Confidential Information:

> "unreleased Licensed Games and builds of them, Licensee Content not yet made public, game design documents, development schedules, product and release roadmaps, sales and player data and **Licensee Modifications**."

**The consequence:**

When any of these materials exist as "Build Data" on the Hosted Build Service, they fall outside the Agreement's confidentiality regime. This means:

1. **No Section 8 protections apply.** The obligations in Sections 8.3 (use limitation, non-disclosure, standard of care), 8.4 (permitted disclosures), 8.5 (compelled disclosure), and 8.6 (return/destruction, duration, injunctive relief) do not apply to Build Data.

2. **No injunctive relief without bond.** Section 8.6 provides that a party "is entitled to seek injunctive relief, without posting a bond" for breach of confidentiality. This remedy is unavailable for Build Data because Build Data is not Confidential Information.

3. **No 5-year (or indefinite) confidentiality tail.** Section 8.6 provides that confidentiality obligations continue for 5 years post-termination (and indefinitely for trade secrets and unreleased games). These durations do not apply to Build Data.

4. **The only protections are in First Amendment Section 4.** These include the purpose limitation (§ 4.1), the security program (§ 4.2), and the deletion obligation (§ 4.8). While these are substantial, they are security/processing obligations, not confidentiality obligations in the contractual sense. They do not, for example, prohibit Kogouv from *disclosing* Build Data to a third party (other than a Subprocessor) in circumstances not covered by the security program. The purpose limitation in § 4.1 says Kogouv shall not "disclose Build Data to any third party other than a Subprocessor," which helps, but it is a narrower and different obligation than the full confidentiality regime.

5. **Liability cap applies.** Because Build Data is not Confidential Information, a breach of First Amendment Section 4 is not an exception to the liability cap under Agreement § 11.3(a) (which carves out only "breach of Section 8 (Confidentiality)"). So Kogouv's liability for a data breach involving Build Data is capped at 12 months of fees (~$1,850,000 + $264,000 HBS fee = ~$2,114,000), whereas a breach of Section 8 would be uncapped.

**Why it matters to Movusk:**

Movusk is uploading its unreleased game builds, Licensee Content, and Engine Source Code modifications to Kogouv's cloud infrastructure. These are among Movusk's most sensitive assets. The exclusion from the confidentiality regime significantly reduces Movusk's legal protections if Kogouv (or a Subprocessor) mishandles or discloses this data.

**Recommended fix:**

- Negotiate an amendment to First Amendment § 3.3 / Agreement § 8.7 to provide that Build Data *is* Confidential Information of Licensee for the purposes of Section 8, in addition to the protections in First Amendment Section 4. Alternatively, provide that a breach of First Amendment Section 4 is treated as a breach of Section 8 for purposes of the liability cap exception in § 11.3(a) and the injunctive relief provision in § 8.6.
- At minimum, ensure that the liability cap exception in § 11.3 is amended to include "breach of Section 4 of the First Amendment" alongside "breach of Section 8."
- Confirm that the Subprocessor flow-down requirements in First Amendment § 4.5 include confidentiality obligations (not just security obligations) for Build Data.

**Flag:** The word "exclusively" in § 8.7 ("Licensor's obligations...are set out exclusively in Section 4 of the First Amendment") suggests the drafter intended to create a self-contained regime. This may have been a deliberate choice by Kogouv to avoid the broader confidentiality framework. Please confirm with the client whether this was discussed during First Amendment negotiations.

---

## HIGH-PRIORITY ISSUES

### Issue 5: IP Indemnification Subject to the Liability Cap

**Documents:** Agreement §§ 10.1, 11.2, 11.3; Term Sheet § 10.2

**The problem:**

Section 11.2 caps each party's aggregate liability at "the fees paid or payable in the 12 months preceding the claim." It expressly includes liability "UNDER SECTION 10.1" (Kogouv's IP indemnity) within the cap.

Section 11.3 lists exceptions to the cap. None of them carve out Kogouv's IP indemnification obligation. The exceptions are:
- (a) breach of Section 8 (Confidentiality) — *Licensor's* breach;
- (b) Licensee's obligations under Section 10.2 — *Licensee's* indemnity;
- (c) gross negligence, fraud, willful misconduct;
- (d) Licensee's payment obligations;
- (e) Licensee's IP infringement of Licensor's rights.

So if a third party sues Movusk claiming that the Kogouv Forge Engine infringes its patent, and the judgment exceeds ~$2,114,000 (12 months of fees including the HBS fee), Kogouv's indemnity obligation is capped and Movusk bears the excess.

**Why it matters:**

A single patent infringement judgment in the gaming industry can easily exceed $5–50 million. The cap renders the IP indemnity largely illusory for any significant claim. The Term Sheet (Section 10.2) stated that "the scope of each indemnity and its interaction with the limitation of liability are to be agreed in the definitive agreement," indicating this was to be negotiated. The final result favors Kogouv.

**Recommended fix:**

- Negotiate an amendment to Section 11.3 to add a new exception: "Licensor's obligations under Section 10.1 (Indemnification by Licensor)." This is a standard market provision for enterprise engine licenses.
- If Kogouv resists a full carve-out, seek a super-cap for IP indemnification (e.g., 3x or 5x the annual fees).
- In the interim, ensure that Kogouv's technology E&O insurance (required at $5,000,000 under Agreement § 12.1(b)) specifically covers IP infringement claims. Request a certificate of insurance confirming this.

---

### Issue 6: IP Indemnification May Not Cover the Hosted Build Service

**Documents:** Agreement §§ 1.14, 10.1; First Amendment §§ 1.1(f), 2.1, 3.2

**The problem:**

Section 10.1 indemnifies against claims that "the Licensed Products, as delivered by Licensor...infringe or misappropriate any United States patent, copyright, trademark or trade secret."

"Licensed Products" is defined in Section 1.14 as "the Licensed Engine, the Developer Tools and the Documentation." The Hosted Build Service is *not* included in this definition. The First Amendment adds the Hosted Build Service as a separate service (defined in § 1.1(f)) and amends Section 4.1 to include it in the support obligations, but it does not amend Section 1.14 to add it to "Licensed Products" or amend Section 10.1 to extend the IP indemnity to it.

**Why it matters:**

The Hosted Build Service is a software product developed and operated by Kogouv. If it incorporates third-party technology (e.g., open-source build tools, cloud infrastructure SDKs) that gives rise to an IP claim, Movusk may have no indemnity. Given that Movusk is running its CI/CD pipeline through this service, an IP claim could disrupt build operations for all titles in development.

**Recommended fix:**

- Amend First Amendment (or the Agreement) to either (a) add "Hosted Build Service" to the definition of "Licensed Products" in Section 1.14, or (b) add a specific sentence to Section 10.1 extending the IP indemnity to the Hosted Build Service.
- Alternatively, confirm that Kogouv's E&O insurance covers the Hosted Build Service and obtain a certificate.

---

### Issue 7: No Chronic Failure / Material Breach Trigger for the Hosted Build Service

**Documents:** Service Level Schedule § 10.6; First Amendment § 5

**The problem:**

Section 10.6 of the Service Level Schedule provides that if (a) the Severity 1 Workaround Target is missed on 3+ Incidents in a rolling 6-month period, or (b) Portal availability falls below 97.0% in 2 consecutive calendar months, the failure "is a material breach of the Agreement for the purposes of Section 13.2."

The First Amendment adds availability targets and service credits for the Hosted Build Service (Sections 5.3–5.4) but does **not** extend the chronic failure provision to the Hosted Build Service. There is no equivalent provision stating that chronic unavailability of the Hosted Build Service constitutes a material breach.

**Why it matters:**

If the Hosted Build Service is below 97% availability for two consecutive months (or more), Movusk's only remedy is a service credit of 50% of the monthly HBS fee ($11,000 per month). It cannot terminate the Agreement for material breach based on the HBS performance alone. Given that Movusk is using the HBS for continuous integration builds on two titles in development (per Movusk's letter, Section 4.5), chronic unavailability could severely impact development schedules without giving Movusk a contractual exit.

**Recommended fix:**

- Amend First Amendment Section 5 to add a chronic failure provision: "If the Hosted Build Service availability falls below 97.0% in any two (2) consecutive calendar months, that failure is a material breach of the Agreement for the purposes of Section 13.2."
- Alternatively, add a right for Movusk to terminate the Hosted Build Service (under § 7.2) without the 60-day notice period if availability is below 97% for two consecutive months.

---

### Issue 8: Additional Seats Automatically Continue into Subsequent Contract Years

**Documents:** Order Form § 3.4

**The provision:**

> "Additional seats activated during a Contract Year continue into each subsequent Contract Year of the Term at the rates in this Section 3.4 unless Licensee deactivates them by written notice not less than thirty (30) days before the start of the next Contract Year."

**Why it matters:**

If Movusk adds, for example, 50 additional Authorized Developer seats during Contract Year 1 to support a project peak, those 50 seats (at $4,200 each = $210,000/year) automatically continue into Contract Years 2 and 3 unless Movusk sends a deactivation notice at least 30 days before the start of each subsequent Contract Year (i.e., by January 30, 2027 for CY2, and by January 30, 2028 for CY3).

This creates a "use it or lose your deadline" trap. If Movusk's project management team is not tracking additional seat activations and the corresponding deactivation deadlines, Movusk could be paying for seats it no longer needs.

**Recommended fix:**

- Implement an internal calendar reminder for the deactivation deadlines (30 days before each Contract Year anniversary: January 30, 2027 and January 30, 2028).
- Assign ownership of this task to the technical contact (Tobias Lindqvist) or the relationship manager (Marguerite Osei).
- At each quarterly business review, confirm with Kogouv the current count of additional active seats and whether any should be deactivated.
- Consider negotiating an amendment to make additional seats expire at the end of the Contract Year in which they are activated unless expressly renewed.

---

## MODERATE ISSUES

### Issue 9: "Business Day" Definition Creates Ambiguity for Kraków Coverage

**Documents:** Service Level Schedule §§ 2.1, 3.3(c)

Section 2.1 defines "Business Day" as a day other than Saturday, Sunday or a public holiday in **New York, New York**. Section 3.3(c) provides extended Severity 3 coverage "from 8:00 a.m. to 5:00 p.m. Central European Time on each day that is a business day in **Poland**."

These two standards can diverge. For example, a Polish holiday that is not a New York holiday would be a "business day" under the Section 2.1 definition but not "a business day in Poland" for purposes of Section 3.3(c). Conversely, a New York holiday (e.g., Thanksgiving) that is not a Polish holiday would not be a "Business Day" under Section 2.1 but would be a day on which Kraków coverage is required under Section 3.3(c).

The practical impact is limited (it affects only Severity 3 coverage timing), but it could generate disputes about whether a particular day is a covered day.

**Recommended fix:** Clarify in a service level amendment that Section 3.3(c) coverage applies on days that are business days in Kraków, Poland (regardless of whether they are Business Days under Section 2.1), and that all other references to "Business Day" in the SLS use the New York definition.

---

### Issue 10: Pro-Rated HBS Fee Calculation Inconsistency

**Documents:** First Amendment § 6.2 and § 6.6

Section 6.2 states that the period from August 17, 2026 to August 31, 2026 is "treated as one-half month." Counting forward: 0.5 (Aug) + 1 (Sep) + 1 (Oct) + 1 (Nov) + 1 (Dec) + 1 (Jan) + 1 (Feb) = **6.5 months**. At $264,000/12 = $22,000 per month, 6.5 months = **$143,000**.

However, the fee schedule in Section 6.6 states: "US$134,750 (pro-rated: 6.125 months)." At 6.125 × $22,000 = $134,750. ✓

The stated rule (one-half month for August) produces 6.5 months, but the calculation uses 6.125 months. The difference is $8,250 in Movusk's favor (it is being charged less than the formula would produce).

**Recommended action:** No action needed by Movusk (the error reduces its bill). However, if Kogouv later discovers the discrepancy and seeks to correct it, Movusk should resist, arguing that the invoiced amount is the agreed amount and that Section 16.7 requires a written amendment to change it. File a note flagging the inconsistency.

---

### Issue 11: Press Release Discloses Order Form Terms

**Documents:** Press Release §§ 1.2, 1.3, 1.4, 3; Agreement § 8.1; Order Form § 10.2

The press release discloses: engine source code access, the specific Developer Tools (DT-1 through DT-8), the Enterprise support tier, the onboarding services, the studio locations, and the supported platforms. Under Section 8.1 of the Agreement and Section 10.2 of the Order Form, "The terms of this Agreement and the Order Form are the Confidential Information of both Parties."

The press release states it was "approved by both companies for publication" (final line), which constitutes mutual consent to disclosure under Section 8.4. However, the scope of what was disclosed goes well beyond a simple "customer list" reference (which Section 6.5 permits without approval).

**Why it matters:**

Once public, this information cannot be un-disclosed. If the relationship sours (e.g., Kogouv terminates for the Change of Control), the public record of source code access, specific tools, and support commitments could be used by Kogouv in litigation or by competitors in the market. It also sets public expectations about the scope of the partnership that may be difficult to manage if the Agreement is later amended or terminated.

**Recommended action:** No legal remedy is available for voluntarily approved disclosure. However, going forward, ensure that any future press releases or public statements about the Agreement are reviewed against the confidentiality provisions and limited to what Section 6.5 permits without approval (i.e., identifying Movusk as a licensee).

---

### Issue 12: Term Sheet Exclusivity Condition on Middleware Status Has No Remedy in the Agreement

**Documents:** Term Sheet § 5.5; Agreement § 4.3; Order Form § 2.5

The Term Sheet made the exclusivity conditional on Kogouv maintaining approved middleware status. The Agreement drops this condition (see Issue 1). Separately, Agreement § 4.3 obligates Kogouv to "use commercially reasonable efforts to...obtain and maintain any platform holder middleware approvals." But this is only a "commercially reasonable efforts" obligation with no specific remedy if Kogouv fails. If Kogouv loses middleware status on a console platform, Movusk's remedies are:

- A support Incident under the SLS (but loss of middleware status is not defined as an "Error" under SLS § 2.4);
- A claim for breach of § 4.3 (but "commercially reasonable efforts" is a low threshold);
- Potentially a material breach claim under § 13.2 if the failure is deemed material (uncertain).

There is no specific right to terminate, no service credit, and no fee reduction if Kogouv loses platform middleware status.

**Recommended fix:** If the exclusivity is narrowed (per Issue 1), reinstate the Term Sheet condition. If it is not, add a specific remedy: if Kogouv ceases to hold approved middleware status on a platform listed in Order Form § 2.5 for more than 60 days, Movusk may (a) terminate the Agreement without penalty, or (b) receive a pro-rata fee reduction for the affected platform.

---

## MINOR / ADMINISTRATIVE ISSUES

### Issue 13: Invoice Lacks Purchase Order Number

**Document:** Invoice, header ("Customer Purchase Order No.: Not provided as at Invoice Date")

Section 3.7 of the Order Form permits Movusk to provide a PO number. The invoice was issued without one. If Movusk's accounts payable system requires a PO number for payment processing, this could cause administrative delay. The invoice (Section 8.1) provides that Kogouv will reissue with the PO number on request, without changing the due date.

**Recommended action:** If Movusk's AP process requires a PO number, request a reissued invoice. Confirm that the reissue does not reset the payment clock (the invoice states it will not).

---

### Issue 14: Wire Instructions Not Yet Delivered

**Document:** Invoice, Annex B ("Licensor wire instructions delivered and verified — To be delivered and verified under Order Form § 9.3")

As of the invoice date (March 2, 2026), Kogouv's wire instructions had not yet been delivered and verified. Section 9.3 of the Order Form requires them to be provided "on Licensor letterhead, signed by Licensor's Chief Financial Officer, and verbally confirmed by telephone." The payment due date is April 1, 2026 (30 days after receipt). If the wire instructions were not delivered and verified before the due date, Movusk should not be in late payment.

**Recommended action:** Confirm that the wire instructions were delivered and the verification call took place before April 1, 2026. If not, document the delay as Kogouv's responsibility and ensure no late payment interest accrues under Section 5.4.

---

### Issue 15: Onboarding Services Lapse Date

**Document:** Order Form § 5.4

"Onboarding services not used within the first six (6) months after the Order Effective Date lapse, unless the delay is caused by Licensor."

Six months after March 2, 2026 is September 2, 2026. The Movusk letter (Annex C) confirms onboarding services as "Completed." No action needed, but confirm that all three components (5 days on-site, 10 remote sessions, 1 source code walkthrough) were actually delivered before September 2, 2026. If any were not, Movusk may have lost that entitlement.

---

### Issue 16: First Amendment — Security Incident Notice Goes to CTO, Not Legal

**Document:** First Amendment § 4.6, Annex 2

Security Incident notices go to "Tobias J. Lindqvist, Chief Technology Officer, with a copy to the notice address in Section 16.3 of the Agreement." The Section 16.3 notice address is "Attention: Chief Legal Officer." This is appropriate, but confirm that the CLO (Renata Albrecht, per the Movusk letter) is actually receiving the copy. A Security Incident involving Build Data could have legal, regulatory, and public relations implications that the CTO alone may not be positioned to handle.

**Recommended action:** Confirm that the operational process ensures the CLO is notified of any Security Incident in addition to the CTO. Consider amending First Amendment Annex 2 to add the CLO as a primary (not just copy) recipient for Security Incident notices.

---

## ITEMS I CANNOT RESOLVE FROM THE DOCUMENTS ALONE

1. **Has Kogouv responded to the November 12, 2026 letter?** The documents do not include any response from Kogouv. I need to know whether Kogouv has (a) consented to the Change of Control, (b) objected, (c) requested a meeting, or (d) remained silent. This is critical to assessing the termination risk under Issue 2.

2. **Was the broader exclusivity clause (Issue 1) deliberately negotiated or a drafting error?** The Term Sheet is clear on the intended scope. I need to confirm with the business team (Marguerite Osei, Tobias Lindqvist) whether the Section 2.5 language was seen and accepted during final negotiations, or whether it appeared in Kogouv's final draft without being flagged.

3. **Was the Order Form's California governing law clause (Issue 3) a known and accepted deviation, or an oversight?** Same question as above — need confirmation from the deal team.

4. **Has the Tandrel acquisition agreement been reviewed for interplay with the Kogouv contract?** Specifically: does the SPA identify the Kogouv Agreement as a material contract? Are there closing conditions or covenants related to maintaining key vendor relationships? Does the SPA give Tandrel any rights or obligations regarding the Kogouv consent?

5. **What is the current status of the DT-8 console platform modules?** The invoice (Annex B) shows them as "Pending evidence" as of March 2, 2026. I need to confirm that Movusk has since provided the platform developer agreement evidence and that the modules have been enabled.

6. **Has the Target Release Date for Project Halcyon been notified to Kogouv?** The side letter (Section 2.4) requires Movusk to notify Kogouv of the Target Release Date. The Movusk letter (Section 5.1) says the Launch Window notification is expected "in the coming weeks" (i.e., around November/December 2026). I need to confirm whether this has occurred, as it triggers the Launch Support Period (T − 120 days).

7. **What is Kogouv's current middleware status on each console platform?** The Term Sheet's due diligence request (Annex C, item C.2) asked for this, but the documents do not include Kogouv's response. This is relevant to both the exclusivity condition (Issue 12) and the platform support obligations.

---

## RECOMMENDED NEXT STEPS (PRIORITY ORDER)

1. **Send supplemental letter to Kogouv regarding the Change of Control** (Issue 2). Correct the "no consent required" statement and request written consent. Do this before the Tandrel closing if possible.
2. **Open negotiation for a Second Amendment** addressing Issues 1, 3, 4, 5, 6, and 7. Package these as a single amendment request. Lead with the exclusivity and governing law issues as the most material.
3. **Confirm wire instructions were delivered and verified** before the April 1, 2026 payment due date (Issue 14).
4. **Confirm onboarding services were fully delivered** before September 2, 2026 (Issue 15).
5. **Confirm Target Release Date notification** for Project Halcyon and track the Launch Support Period timeline (Flag item 6).
6. **Implement internal calendar** for additional seat deactivation deadlines (Issue 8).
7. **Brief Tandrel's deal team** on the Kogouv contract risk (Issue 2, Flag item 4).