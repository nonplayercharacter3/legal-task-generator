# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Review of Kogouv Engine Technologies License Documents – Issues Identified

I have reviewed all nine documents in the matter folder. Below are the issues I identified, organized by severity. For each, I cite the relevant document and section, explain why it matters to Movusk, and recommend a fix. Items I cannot resolve from the documents alone are flagged at the end.

---

## CRITICAL ISSUES

### 1. Engine Exclusivity in Agreement §2.5 Is Dramatically Broader Than What Was Negotiated in the Term Sheet

**Documents:** Agreement §2.5; Term Sheet §§5.1–5.5

**The problem.** The Term Sheet agreed to a narrow, conditional exclusivity:

- *Scope:* "console titles published in North America" only (Term Sheet §5.1). PC, mobile, and non-North American titles were expressly excluded (§5.2).
- *Duration:* "during the Term only" (§5.1) — no tail period.
- *Condition:* Exclusivity was conditional on Kogouv maintaining approved middleware status on the relevant console platform (Term Sheet §5.5).
- *Existing titles:* Titles in development or released before the effective date, plus their patches, DLC and remasters, were carved out (Term Sheet §5.3).
- *Internal tools / middleware:* Movusk was free to maintain existing internal tools and use middleware (physics, audio, animation, networking) (Term Sheet §5.4).

The Agreement as signed replaces all of this with a single, unconditional, worldwide, all-platform prohibition that extends 18 months beyond the Term:

> "during the Term and for a period of eighteen (18) months thereafter, Licensee shall not, and shall cause its Affiliates not to, develop, publish or distribute any video game or other interactive software product, on any platform and anywhere in the world, using any game engine other than the Licensed Engine. Licensee shall not license, acquire or commission the development of any game engine for use in any such product during that period." (Agreement §2.5)

None of the Term Sheet's limitations, conditions, or carve-outs appear in §2.5.

**Why it matters to Movusk.**

- Movusk is locked into the Kogouv Forge Engine for *every* game it develops, publishes or distributes — on any platform (console, PC, mobile), in any territory — for 4.5 years (3-year Term + 18-month tail).
- If Kogouv loses middleware certification on a console platform, Movusk has no contractual right to use an alternative engine for that platform (the Term Sheet §5.5 condition was dropped).
- If Movusk has any title in development on a different engine as of March 2, 2026, it cannot publish that title during the exclusivity period (the Term Sheet §5.3 carve-out was dropped).
- The prohibition on licensing, acquiring or commissioning *any* game engine means Movusk cannot even develop or evaluate a fallback engine for strategic optionality.
- Section 2.5 is listed in the survival clause (Agreement §13.7), so it survives termination — including termination by Kogouv.

**Recommended fix.** This is the most significant issue in the file. Movusk should seek to amend §2.5 to restore the Term Sheet's negotiated scope:

- Limit to console titles published in North America;
- Delete the 18-month tail (or limit it to 6 months);
- Reinsert the platform-support condition (exclusivity lapses for any platform where Kogouv does not hold middleware status);
- Reinsert the existing-titles carve-out;
- Reinsert the middleware/internal-tools carve-out;
- Clarify that the prohibition does not extend to evaluation or prototyping of alternative engines.

If Kogouv resists, Movusk should at minimum negotiate the platform-support condition and the existing-titles carve-out, as those protect against the worst practical outcomes (being locked to an engine that cannot certify on a platform, or being unable to ship a title already in development).

---

### 2. Movusk's November 12, 2026 Letter Incorrectly States No Consent Is Required for the Tandrel Transaction

**Documents:** Agreement §§1.5, 13.4, 15.2; Movusk Letter §§2.1–2.4, Annex B

**The problem.** The letter states:

> "Because the Transaction takes place at the parent level, and Movusk will remain the same legal entity and the licensee under the Agreement, no consent is required from Kogouv under the Agreement in connection with the Transaction." (Movusk Letter §2.4)

This is incorrect. The defined term "Change of Control" in Agreement §1.5(a) captures:

> "the acquisition by any person or group of persons acting in concert, directly or indirectly… of beneficial ownership of more than fifty percent (50%) of the voting securities of Licensee **or of any entity that directly or indirectly controls Licensee**"

Tandrel is acquiring 100% of Movusk Holdings Group Ltd., which directly controls Movusk (100% ownership, per Term Sheet §1.2 and the letter's own Annex B). This is squarely a Change of Control under §1.5(a).

Agreement §13.4 then provides:

> "If Licensee undergoes a Change of Control… **without the prior written consent of Licensor**, Licensor may terminate this Agreement and all licenses granted under it by giving Licensee not less than 30 days' written notice, which notice may be given at any time within one hundred and eighty (180) days after Licensor becomes aware of the completion of the Change of Control."

Additionally, Agreement §15.2 prohibits assignment "by operation of law" without consent, which could be argued to cover the indirect change in ultimate ownership.

**Why it matters to Movusk.**

- If Kogouv asserts that consent was required and was not obtained, Kogouv has a termination right exercisable for 180 days after closing (i.e., until approximately August 14, 2027).
- If Kogouv terminates under §13.4, Movusk loses post-term distribution rights under §2.6 (which expressly excludes terminations under §13.4). This means Movusk could not continue to sell, patch or support Project Halcyon after the Term — a catastrophic outcome for a title launching in H1 2027.
- The letter's incorrect legal position may be used against Movusk as evidence that it did not appreciate the consent requirement, weakening any argument that Kogouv waived or impliedly consented.
- The letter was sent as a "courtesy" and does not request consent. Kogouv has no obligation to respond, and silence is not consent.

**Recommended fix.**

- Immediately send a supplemental letter to Kogouv acknowledging that the Transaction constitutes a Change of Control under §1.5(a) and formally requesting Kogouv's prior written consent under §13.4.
- Frame the request in commercial terms: emphasize continuity of management, studios, payment, and security controls (all addressed in the original letter), and note that Tandrel intends to operate Movusk as a standalone studio group (Letter §6.2).
- Seek Kogouv's written consent before the February 15, 2027 closing date. If Kogouv declines or does not respond, assess whether to (a) seek a waiver, (b) negotiate a side agreement limiting Kogouv's termination right, or (c) consider whether the closing can be structured to avoid the Change of Control trigger (though this is difficult given the 100% parent-level acquisition).
- Do not rely on the original letter's statement that no consent is required.

---

## HIGH-PRIORITY ISSUES

### 3. Governing Law and Jurisdiction Conflict Between the Agreement and the Order Form

**Documents:** Agreement §16.1; Order Form §§8.1–8.2; Agreement §16.6 (Order of Precedence); Term Sheet §13.1

**The problem.**

- Agreement §16.1: New York law; exclusive jurisdiction in New York County state and federal courts.
- Order Form §8.1: California law; §8.2: exclusive jurisdiction in San Mateo County state courts (no federal court option).
- Agreement §16.6 (Order of Precedence): "any Amendment, then the Order Form, then the Agreement, then the Service Level Schedule."

Because the Order Form ranks above the Agreement in the precedence order, its California governing law and San Mateo County jurisdiction provision controls for any dispute "arising out of or relating to this Order Form or the licenses ordered under it" (Order Form §8.2). Since the Licensed Products, fees, seats and all commercial terms are in the Order Form, the vast majority of disputes would be governed by California law and heard in San Mateo County.

The Term Sheet §13.1 specified New York law and New York County for the definitive agreement. The Order Form's California provision appears to be a Kogouv drafting artifact (Kogouv is a Delaware corporation headquartered in San Mateo, California) that was not caught in negotiation.

**Why it matters to Movusk.**

- Loss of home forum. Movusk is a New York corporation; litigation in San Mateo County is costly and inconvenient.
- Different substantive law. California and New York differ on issues relevant to this Agreement (e.g., enforceability of non-competes/exclusivity, blue-pencil doctrine, interpretation of "commercially reasonable efforts," and treatment of liquidated damages vs. penalties).
- The Order Form §8.2 omits federal court jurisdiction (unlike Agreement §16.1, which includes "state and federal courts"). This could force removal issues or limit Movusk's forum options.
- The conflict creates uncertainty and potential threshold litigation over which law applies.

**Recommended fix.**

- Execute a Second Amendment (or a corrective Order Form) conforming Order Form §8 to Agreement §16.1: New York law, exclusive jurisdiction in New York County state and federal courts.
- If Kogouv resists, at minimum seek to add federal court jurisdiction to Order Form §8.2 and clarify that the Agreement's governing law applies to the Agreement as a whole, with the Order Form's §8 applying only to disputes uniquely arising from the Order Form's commercial terms (a narrow construction).
- This should be raised promptly, before any dispute arises, while the relationship is cooperative.

---

### 4. Build Data (Including Engine Source Code and Licensee Content) Excluded from Confidential Information

**Documents:** First Amendment §1.1(c) (definition of Build Data); First Amendment §3.3 (new Agreement §8.7); Agreement §8.1, §8.6

**The problem.** First Amendment §3.3 inserts a new §8.7 into the Agreement:

> "Build Data shall not constitute Confidential Information for the purposes of this Agreement. Licensor's obligations with respect to the hosting, processing, security, use and protection of Build Data are set out exclusively in Section 4 of the First Amendment."

"Build Data" is defined (First Amendment §1.1(c)) to include:

> "all source code (including Licensee Modifications and **Licensee's copies of Engine Source Code**), **Licensee Content**, project files, configuration files, **unreleased builds of Licensed Games**, Build Artifacts and other data and materials uploaded to, stored in, or generated by the Hosted Build Service"

So when Movusk uploads its game code, content, unreleased builds, and copies of Engine Source Code to the Hosted Build Service, that material is stripped of the Agreement's confidentiality protection and governed "exclusively" by First Amendment §4.

**Why it matters to Movusk.**

- Agreement §8 provides: broad non-disclosure obligations, 5-year post-termination duration (indefinite for trade secrets and unreleased games), injunctive relief without bond (§8.6), and covers disclosures to third parties. First Amendment §4 provides: specific technical security measures (encryption, segregation, access controls) but does not expressly provide for injunctive relief, does not specify a post-termination confidentiality duration (only a 30-day export window and then deletion under §4.8), and is framed as security obligations rather than confidentiality obligations.
- If a Kogouv employee leaks Movusk's unreleased game code or content that was stored as Build Data, Movusk's remedy may be limited to the security framework of §4 rather than the full confidentiality regime of §8.
- The word "exclusively" in §8.7 could be read to displace even §8's injunctive relief provision for Build Data, leaving Movusk to rely on §4's security obligations and general contract remedies.
- Engine Source Code is specifically identified as Licensor's Confidential Information in Agreement §8.1 and receives indefinite protection under §8.6. By uploading it to the HBS, it becomes Build Data and loses that status. While this primarily protects Kogouv (the source code owner), it creates an asymmetric and confusing regime.

**Recommended fix.**

- Negotiate a clarification that the exclusion in §8.7 applies to the *confidentiality obligations of the Receiving Party* (i.e., it clarifies that Licensor's protection of Build Data is governed by §4 rather than §8), but does not eliminate the applicability of §8's injunctive relief, duration, or remedies to the extent Build Data contains material that would otherwise be Confidential Information (e.g., Licensee Content, unreleased game builds).
- Alternatively, add to First Amendment §4 an express provision that Licensor's breach of §4 gives rise to the same remedies (including injunctive relief without bond) as a breach of §8, and that §4 obligations survive for the same period as §8 (5 years / indefinite for trade secrets).
- At minimum, confirm that the "exclusively" language does not prevent Movusk from asserting that certain Build Data (e.g., unreleased game content) remains subject to §8 when accessed outside the HBS context.

---

### 5. Launch Support Side Letter Appears Unexecuted by Movusk

**Documents:** Side Letter, signature page; Side Letter §12.1

**The problem.** The Side Letter's signature page shows:

- Kogouv: signed by Daniela R. Whitcombe, dated June 15, 2026.
- Movusk: "By: ______________________________ / Name: Elias T. Varga / Title: President and Chief Operating Officer / Date: ______________________________"

The Movusk signature and date are blank. Section 12.1 states: "This Letter takes effect on the date of Movusk's countersignature below."

There is no other document in the folder evidencing countersignature. The Movusk letter of November 12, 2026 discusses the upcoming launch and the First Amendment but does not reference the Side Letter or confirm its execution.

**Why it matters to Movusk.**

- If the Side Letter is not in effect, the 35 Included Engineer Days of Launch Support Services (readiness assessment, performance optimization sprint, certification reviews, launch-week on-site support, post-launch review) are not contractually committed.
- Project Halcyon's target release is H1 2027. The Launch Support Period begins 120 days before the Target Release Date (Side Letter §3.1). If the release is, say, June 2027, the Launch Support Period begins approximately February 2027. Movusk needs the Side Letter executed well before then to allow Kogouv to staff and schedule.
- Without the Side Letter, Movusk would need to negotiate professional services under Order Form §7 at the daily rates ($3,200–$2,400/day) with no committed scope, no included days, and no launch-specific SLAs.

**Recommended fix.**

- Confirm immediately whether the Side Letter was countersigned. If it was, obtain a fully executed copy for the file.
- If it was not, execute it as a matter of urgency. Given the H1 2027 launch timeline, countersignature should occur no later than Q1 2027 to allow adequate lead time for the 120-day Launch Support Period.
- If Kogouv has made changes since June 15, 2026, review and agree to the current version before signing.

---

### 6. Agreement §2.5 Lacks the Term Sheet's Platform-Support Condition and Existing-Titles Carve-Out (Sub-issues of Issue 1)

**Documents:** Agreement §2.5; Term Sheet §§5.3, 5.5; Agreement §4.3

**The problem.** As noted in Issue 1, the Term Sheet's condition that exclusivity lapses if Kogouv loses middleware status (Term Sheet §5.5) and the carve-out for existing titles (Term Sheet §5.3) are absent from Agreement §2.5.

Agreement §4.3 obligates Kogouv only to use "commercially reasonable efforts" to maintain platform compatibility and middleware approvals. There is no warranty of outcome, no service credit for loss of middleware status, and no termination right specific to that failure.

**Why it matters to Movusk.**

- If Kogouv loses middleware status on a console (e.g., due to a dispute with the platform holder, a security incident, or a business decision), Movusk is still contractually prohibited from using another engine for console titles, but Kogouv may be unable to certify Movusk's games on that platform.
- The SLS §8.2 (Platform SDK Updates) provides a 60-day update commitment and a service credit for late updates, but does not address the scenario where Kogouv simply does not hold (or loses) middleware status.
- For existing titles: if Movusk has any game in development on a non-Kogouv engine as of the Effective Date, §2.5 prohibits publishing it during the Term + 18 months. This could force a delay or re-engineering of a title already in production.

**Recommended fix.**

- As part of the amendment addressing Issue 1, specifically reinsert:
  - A condition that §2.5 does not apply to any platform for which Kogouv does not hold (or ceases to hold) approved middleware status, for so long as that status is not held (per Term Sheet §5.5).
  - A carve-out for titles in development or commercially released before the Effective Date, together with patches, expansions, DLC and remasters (per Term Sheet §5.3).
- If Kogouv resists the full Term Sheet restoration, the platform-support condition is the minimum acceptable protection, as it addresses the most likely real-world failure scenario.

---

## MEDIUM-PRIORITY ISSUES

### 7. First Amendment Pro-Rata Calculation Inconsistency

**Documents:** First Amendment §6.2 (methodology); First Amendment §6.6 (fee schedule)

**The problem.** Section 6.2 states the pro-ration method: "the period from August 17, 2026 to August 31, 2026 treated as one-half month." Applying that method to the period August 17, 2026 through March 1, 2027:

- August 17–31: 0.5 month
- September: 1 month
- October: 1 month
- November: 1 month
- December: 1 month
- January: 1 month
- February: 1 month
- **Total: 6.5 months**

At $264,000/12 = $22,000 per month, the pro-rated fee should be 6.5 × $22,000 = **$143,000**.

However, §6.6 states the Contract Year 1 fee as **$134,750**, described as "pro-rated: 6.125 months." The figure 6.125 does not follow from the methodology in §6.2.

The included Build Minutes are pro-rated "on the same basis" (§6.2). If the correct period is 6.5 months, the included minutes should be 3,600,000 × (6.5/12) = 1,950,000. If 6.125 months is used, it is 3,600,000 × (6.125/12) = 1,837,500.

**Why it matters to Movusk.**

- The discrepancy is $8,250 in Movusk's favor (it is being charged $134,750 rather than $143,000). So financially, Movusk is not harmed — if anything, it is undercharged.
- However, the inconsistency creates ambiguity about the included Build Minutes allocation. If a dispute arises about whether Movusk has exceeded the included minutes, the two sections point to different numbers (1,837,500 vs. 1,950,000).
- The error could be cited by Kogouv in a future audit or dispute to argue that the §6.6 figure controls (since it is the actual invoice amount), reducing Movusk's included minutes.

**Recommended fix.**

- Confirm with Kogouv's billing team which figure was actually invoiced for the Contract Year 1 HBS fee.
- If $134,750 was invoiced, accept it (it is in Movusk's favor) but seek a clarifying amendment or side note confirming that the included Build Minutes for the pro-rated period are 1,950,000 (based on the §6.2 methodology) rather than 1,837,500.
- If $143,000 was invoiced, the §6.6 table is simply in error and should be corrected.

---

### 8. Additional Seats Auto-Roll-Forward Without Affirmative Action

**Documents:** Order Form §3.4 (last paragraph)

**The problem.**

> "Additional seats activated during a Contract Year continue into each subsequent Contract Year of the Term at the rates in this Section 3.4 unless Licensee deactivates them by written notice not less than thirty (30) days before the start of the next Contract Year."

**Why it matters to Movusk.**

- If Movusk adds seats for a project peak (e.g., 20 additional Authorized Developer seats for a 3-month sprint), those seats continue to be charged at $4,200/seat/year for the remainder of the Term unless Movusk sends a deactivation notice at least 30 days before the next Contract Year anniversary.
- The 30-day advance notice requirement creates a "use it or lose the right to cancel" trap. If Movusk's finance team is not tracking seat activations and the 30-day window, it will pay for unneeded seats for up to two more Contract Years.
- At $4,200/seat, 20 unneeded seats cost $84,000 per Contract Year.

**Recommended fix.**

- Implement an internal process: calendar the 30-day pre-anniversary deadline for each Contract Year (February 1, 2027 and February 1, 2028) and review all additional seats activated during the prior year.
- Seek to amend Order Form §3.4 to provide that additional seats do not roll forward unless Movusk affirmatively renews them, or to extend the deactivation notice period to 60 days.
- In the absence of an amendment, ensure the CTO's office (Tobias Lindqvist) is responsible for the annual seat review.

---

### 9. Hosted Build Service – No Service Level for Agent Capacity Availability

**Documents:** First Amendment §2.5 (capacity); §5.3 (availability SLA); §5.4 (service credits)

**The problem.** First Amendment §2.5 guarantees "not fewer than one hundred and twenty (120) concurrent hosted build agents." However, the availability SLA in §5.3 measures whether the *service* is up (can Movusk submit jobs, do they start within 15 minutes, can artifacts be retrieved). It does not measure whether *sufficient capacity* is available.

If all 120 agents are occupied (e.g., because Kogouv is experiencing higher-than-expected demand from other tenants, or because a software update is being rolled out), Movusk's builds would queue. The service is technically "available" (Movusk can submit jobs), but jobs would not start within 15 minutes because no agent is free. Whether this triggers the §5.3 unavailability definition ("Build Jobs do not start within fifteen (15) minutes after submission despite available contracted capacity") depends on the interpretation of "despite available contracted capacity." If capacity is not available (all agents busy), the 15-minute clock may not run, and no service credit accrues.

**Why it matters to Movusk.**

- Movusk is using the HBS for continuous integration builds on two titles in development (Movusk Letter §4.5). Build queue times directly impact developer productivity.
- During a Launch Window, slow build turnaround could delay certification submissions or hotfix deployments.
- There is no specific remedy if Kogouv chronically fails to make the contracted 120 agents available.

**Recommended fix.**

- Seek to clarify in a Second Amendment (or operational addendum) that "available contracted capacity" in §5.3 means the 120-agent minimum in §2.5, and that if Build Jobs do not start within 15 minutes because fewer than 120 agents are available, the service is "unavailable" for that minute.
- Alternatively, add a specific SLA: "Licensor shall ensure that at least [X]% of contracted build agent capacity is available during Business Hours," with a service credit for failure.

---

### 10. Assignment Prohibition Extends to Transfers "by Operation of Law"

**Documents:** Agreement §15.2; Term Sheet §11.4

**The problem.**

> "Licensee shall not assign, delegate or otherwise transfer this Agreement or any of its rights or obligations under it, whether voluntarily, **by operation of law** or otherwise, without Licensor's prior written consent. Any attempted assignment, delegation or transfer in breach of this Section 15.2 is null and void."

The Term Sheet §11.4 called for "customary" assignment provisions. A prohibition on assignment "by operation of law" is broader than the market-standard formulation, which typically permits assignment to a successor in interest in connection with a merger or sale of substantially all assets (often with notice rather than consent).

**Why it matters to Movusk.**

- Combined with the Change of Control provision (§13.4), this gives Kogouv two independent levers to block or condition any corporate transaction involving Movusk or its parent.
- The "null and void" consequence for attempted assignment in breach is aggressive — it means that if a transaction closes without Kogouv's consent, the Agreement could be argued to have been voidly assigned, potentially unraveling the license.
- In the current Tandrel transaction, Movusk is not assigning the Agreement (it remains the same legal entity), so §15.2 is not directly triggered. But it would be triggered in a future asset sale or merger of Movusk itself.

**Recommended fix.**

- Negotiate an amendment to §15.2 to permit assignment without consent (but with notice) to an Affiliate or to a successor in interest in connection with a merger, consolidation, or sale of all or substantially all of Movusk's assets, provided the assignee assumes Movusk's obligations and is not a direct competitor of Kogouv.
- This is lower urgency given the current transaction structure (parent-level share deal), but should be addressed before the next renewal or any future corporate restructuring.

---

### 11. Post-Term Distribution Rights Lost if Kogouv Terminates for Change of Control

**Documents:** Agreement §2.6; §13.4; §13.5

**The problem.** Agreement §2.6 provides post-term distribution rights for released Licensed Games, but expressly excludes terminations under §13.4 (Change of Control):

> "Upon expiration of the Term, **other than a termination by Licensor under Section 13.2, 13.3 or 13.4**, Licensee may continue to distribute, sell, patch and support any Licensed Game that was commercially released before the expiration date…"

**Why it matters to Movusk.**

- If Kogouv terminates the Agreement following the Tandrel closing (because consent was not obtained, per Issue 2), and if Project Halcyon has been released by that point, Movusk would lose the right to continue distributing, selling, patching and supporting it.
- This would be an existential outcome for a commercial title: no further sales, no patches, no support, potentially no ability to fulfill existing platform holder obligations.
- Even if the termination occurs before release, Movusk loses the license to distribute the game at all.

**Recommended fix.**

- This is addressed by resolving Issue 2 (obtaining consent before closing). If consent is obtained, §13.4 termination is not triggered.
- As a secondary protection, negotiate an amendment to §2.6 to provide that post-term distribution rights survive a §13.4 termination if the Licensed Game was commercially released before the Change of Control (i.e., the game is already in the marketplace and consumers have purchased it).
- Alternatively, negotiate that a §13.4 termination triggers a buyout or transition period rather than immediate loss of distribution rights.

---

## LOWER-PRIORITY / HOUSEKEEPING ISSUES

### 12. Use Tax Self-Assessment Obligation

**Documents:** Invoice §5.2; Order Form §9.2; Agreement §5.5

**The problem.** The invoice states that no sales tax was charged and that "Licensee remains responsible… for any sales, use or similar tax that applies to the fees on this invoice… That includes any use tax that Licensee is required to self-assess." The Order Form records that no sales tax exemption was claimed.

Movusk is a New York corporation. New York imposes sales tax on pre-written software (which an enterprise game engine license likely qualifies as). The tax is typically collected by the seller if the seller has nexus, but if the seller does not collect, the buyer must self-assess use tax.

**Why it matters to Movusk.**

- Movusk may owe use tax on the $1,850,000 Annual License Fee (and the $264,000 HBS Fee) that was not collected by Kogouv. At New York's 4% state rate (plus local rates, potentially up to 8.875% in NYC), this could be $74,000–$164,000 per year.
- If Movusk has not been self-assessing, it has a potential tax exposure for Contract Year 1 (March 2026–March 2027).

**Recommended fix.**

- Confirm with Movusk's tax team whether use tax has been self-assessed on the Contract Year 1 fee.
- If not, assess the exposure and consider whether to (a) self-assess going forward, (b) request that Kogouv collect sales tax on future invoices (which would require Kogouv to register in New York), or (c) determine whether an exemption applies (e.g., if the software is considered a "service" rather than a taxable software product under N.Y. Tax Law §1105).
- Note that the HBS Fee may have a different tax characterization (cloud computing / SaaS) than the engine license (pre-written software).

---

### 13. Press Release Discloses Agreement Terms That Are Contractually Confidential

**Documents:** Press Release (entire); Agreement §8.1; Order Form §10.2

**The problem.** Agreement §8.1 provides that "The terms of this Agreement and the Order Form are the Confidential Information of both Parties." The press release (March 9, 2026) discloses: the initial term (3 years), source code access, Enterprise support tier, supported platforms, studio locations, the "Powered by Kogouv Forge" attribution, and the general scope of the license.

The press release states it was "approved by both companies for publication," and FAQ C.9 confirms financial terms were not disclosed. So both parties consented to the publication.

**Why it matters to Movusk.**

- The practical risk is low: both parties approved the release, so neither can later claim a breach.
- However, if the relationship sours, Kogouv could argue that the public disclosure of certain terms (e.g., source code access, the 3-year term, the platform list) weakened its confidentiality position in other contexts (e.g., in litigation with a third party, or in negotiations with other licensees).
- More practically, the press release publicly confirms that Movusk has source code access and is building its "next generation of titles" on Kogouv's engine. This is competitively sensitive information that Movusk's rivals now know.

**Recommended fix.**

- No immediate action required, given mutual approval.
- For future communications (e.g., the Tandrel announcement), ensure that any press release or public statement about the Kogouv relationship is reviewed against §8.1 and approved in writing by both parties before publication.
- Note that the Movusk letter §7.4 already requests that Kogouv not refer to the Transaction in publicity without approval — this is consistent with §6.5 of the Agreement.

---

### 14. SLS "Business Day" Definition Does Not Account for Non-New York Holidays

**Documents:** SLS §2.1; §3.3(c); Order Form §4.4

**The problem.** SLS §2.1 defines "Business Day" as "any day other than a Saturday, a Sunday or a public holiday in New York, New York." The Kraków extended coverage in §3.3(c) applies "on each day that is a business day in Poland." This creates a mismatch: a Polish public holiday (e.g., May 1, Labour Day) that is not a New York public holiday is still a "Business Day" under the SLS definition, but the Kraków extended coverage does not apply on that day.

**Why it matters to Movusk.**

- On Polish holidays, the Kraków studio's Severity 3 coverage (8:00 a.m.–5:00 p.m. CET) is not available, but the standard Business Hours (7:00 a.m.–7:00 p.m. ET) still apply. Since the Kraków studio operates in CET, there is limited overlap with ET Business Hours on Polish holidays.
- The practical impact is minor (Severity 3 only, and the Kraków team can still submit Incidents through the Portal, which is available 24/7).

**Recommended fix.**

- Low priority. If Movusk's Kraków studio experiences support gaps on Polish holidays, raise it at a quarterly business review and request that the SLS definition of "Business Day" be supplemented to include Polish public holidays for purposes of the §3.3(c) extended coverage.

---

## ITEMS I CANNOT RESOLVE FROM THE DOCUMENTS ALONE

| # | Item | What I Need |
|---|---|---|
| A | Whether the Side Letter was countersigned by Movusk after June 15, 2026. | A fully executed copy, or confirmation from Elias Varga / Marguerite Osei. |
| B | Whether Kogouv has responded to the November 12, 2026 letter, and whether it has raised the Change of Control / consent issue. | Any correspondence from Kogouv after November 12, 2026. |
| C | Whether Movusk has any titles in development on a non-Kogouv engine as of March 2, 2026 (relevant to the missing existing-titles carve-out in §2.5). | Confirmation from Tobias Lindqvist or the production team. |
| D | Whether Kogouv currently holds approved middleware status on all console platforms targeted by Project Halcyon, and whether any renewals are pending. | Confirmation from the technical account manager or the most recent quarterly business review minutes. |
| E | Whether the wire instructions under Order Form §9.3 were properly delivered and verified before the Contract Year 1 payment (the Movusk letter confirms payment was made, but the verification process is not documented in the folder). | Confirmation from Accounts Payable. |
| F | Whether Movusk has self-assessed any use tax on the Contract Year 1 fee. | Confirmation from Movusk's tax team. |
| G | The actual pro-rated HBS fee invoiced for Contract Year 1 (to resolve the §6.2/§6.6 discrepancy in Issue 7). | The HBS invoice issued on or after August 17, 2026. |
| H | Whether the Target Release Date for Project Halcyon has been formally notified to Kogouv under Side Letter §2.4 (required to trigger the Launch Support Period). | The notification letter or portal record. |

---

## SUMMARY OF RECOMMENDED ACTIONS (PRIORITY ORDER)

1. **Send supplemental letter to Kogouv requesting Change of Control consent** (Issue 2) — before February 15, 2027 closing.
2. **Execute the Side Letter** if not already done (Issue 5) — urgently, given H1 2027 launch.
3. **Open negotiation with Kogouv to amend Agreement §2.5** (Issues 1, 6) — restore Term Sheet scope, add platform-support condition and existing-titles carve-out.
4. **Negotiate corrective amendment to Order Form §8** governing law (Issue 3) — conform to New York.
5. **Clarify Build Data confidentiality treatment** (Issue 4) — seek amendment to First Amendment §3.3 or §4.
6. **Implement internal process for additional seat deactivation** (Issue 8) — calendar the 30-day pre-anniversary deadline.
7. **Confirm use tax position** (Issue 12) — with Movusk's tax team.
8. **Seek HBS capacity SLA clarification** (Issue 9) — at next quarterly business review.