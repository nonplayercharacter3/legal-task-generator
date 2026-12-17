# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Gaitex Flight Kitchens, LLC – Ponos Regional Airways MSA: Issue Identification and Risk Assessment

---

## Summary

I have reviewed all ten documents in the matter folder. I identify **twenty-three issues** ranging from a potentially deal-threatening consent gap in the pending Larkspur transaction to drafting errors, uncapped liability exposures, and commercial imbalances. The most urgent item is Issue 1 (Change of Control consent), which should be resolved before the expected February 15, 2027 closing.

---

## Issue 1: Change of Control of Provider Deemed an Assignment Requiring Ponos Consent

**Where:** MSA § 1.1 (definition of "Change of Control"), § 16.2, § 16.4; Gaitex Letter to Ponos (Nov. 2, 2026) §§ 3.1–3.2; Side Letter § 2.1 (context for Affiliate restrictions).

**The problem.** The MSA defines "Change of Control" to include the acquisition of more than 50% of the voting equity of Provider "or of any other Person that Controls that Person" (MSA § 1.1). Section 16.2 then provides: "Any direct or indirect Change of Control of Provider shall be deemed an assignment of this Agreement by Provider and shall require the prior written consent of Customer."

The pending Transaction—sale of 100% of Gaitex Holdings, Inc. stock to Larkspur—constitutes a Change of Control of Holdings, the entity that Controls Provider. Under the plain language of § 16.2, this is deemed an assignment requiring Ponos's prior written consent. Section 16.4 provides that any purported assignment in breach of § 16 is void, and § 14.2(c) gives Ponos a termination right if Provider assigns in breach of § 16.

Gaitex's November 2 letter, however, states in § 3.2: "no action is required of Ponos in connection with the Transaction. The Agreement will not be assigned, novated or amended because of the Transaction." This characterization directly contradicts the MSA language. The letter effectively asks Ponos to passively accept what the contract requires it to affirmatively consent to.

**Why it matters for Gaitex.** If Ponos withholds consent (or simply does not respond), Gaitex could be in breach of § 16 upon closing. Ponos would then have a termination right under § 14.2(c). Even if Ponos does not terminate, the cloud of a voidable assignment weakens Gaitex's position in any future dispute. The letter's assertion that no action is required may also be construed as a misrepresentation if Ponos later argues it relied on that statement.

**Recommended fix.** Before the February 15, 2027 closing:
- Seek Ponos's express written consent to the Change of Control, referencing § 16.2. The November 2 letter can serve as the notice required by § 16.2 ("as soon as practicable"), but it should be supplemented with a specific request for consent.
- Alternatively, negotiate a short amendment to § 16.2 clarifying that a Change of Control at the level of Provider's parent's stockholder (where Provider's immediate parent, management, and operations are unchanged) does not trigger the consent requirement.
- If Ponos resists, assess whether the commercial relationship can withstand a termination threat. Given the five-year term and Gaitex's exclusivity obligations, loss of the Ponos contract would be material.

**Cannot resolve from documents:** Whether Ponos will consent, and whether the SPA between Ostrander and Larkspur contains any provision addressing the MSA consent requirement (e.g., a closing condition or covenant to obtain consent). The SPA is not in the folder.

---

## Issue 2: Data Incident Indemnity Is Uncapped

**Where:** DPA § 8.3 (last two sentences); MSA § 12.2 (cap), § 12.3(a) (exclusion from cap).

**The problem.** DPA § 8.3 provides that "Provider's indemnity for Data Incident Losses is added to and forms part of Section 11.1(a) of the Agreement." MSA § 12.3(a) excludes from the liability cap "Provider's obligations under Section 11.1(a)." The general cap in § 12.2 is Fees paid or payable in the 12 months preceding the claim.

The practical effect: Gaitex's indemnity for Data Incident Losses—defined in DPA § 8.3 to include Third-Party Claims by Data Subjects, regulatory investigations, fines and penalties, and the costs in DPA § 7.5 (notification, call center, 24 months of credit/identity monitoring, forensics, outside counsel)—is **not subject to any cap**.

**Why it matters for Gaitex.** The DPA covers Sensitive Data, including health/medical dietary information and religious beliefs inferred from special-meal codes (DPA Annex 1, ¶ 3). A breach involving this data across four stations could trigger:
- CCPA/CPRA statutory damages ($100–$750 per consumer per incident, or $1,000 for intentional breaches involving minors);
- Washington My Health My Data Act exposure (consumer health data);
- FTC Act action;
- State breach notification costs across Idaho, Montana, Washington, and potentially other states;
- Class action litigation.

The $5M cyber policy (Certificate of Insurance § 6.5) may be insufficient for a multi-state, multi-station breach involving sensitive data.

**Recommended fix.**
- Negotiate a separate cap or super-cap for Data Incident Losses (e.g., 2× or 3× the general cap, or a fixed dollar amount aligned with the cyber insurance limit).
- If Ponos will not agree to a cap, consider increasing the cyber insurance limit to $10M or more, and confirm the policy's adequacy with the broker.
- Implement the DPA's security measures (Annex 2) rigorously to reduce breach probability.

---

## Issue 3: Cyber Insurance Is Claims-Made; Continuity Risk Over Multi-Year Term

**Where:** Certificate of Insurance § 6.5; MSA § 13.1 (coverage required "During the Term and for not less than two (2) years after its expiry or termination"); DPA § 8.4.

**The problem.** The cyber and privacy liability policy (Bridgeline Indemnity, Policy BIC-CYB-26-0390016) is a **claims-made and reported** policy with a one-year term (April 1, 2026 – April 1, 2027). The MSA requires this coverage for the Term (5 years, potentially longer with renewals) plus 2 years post-termination—i.e., potentially 7+ years.

Claims-made policies cover only claims made and reported during the policy period (or an extended reporting period/tail). If a Data Incident occurs in year 1 but the claim is not reported until year 3, coverage depends on whether the year-3 policy has the same or earlier retroactive date and whether the claim was reported within the year-3 policy period.

**Why it matters for Gaitex.** Given the uncapped Data Incident indemnity (Issue 2), a gap in claims-made coverage could leave Gaitex personally liable for a breach that occurred during a prior policy year but was reported during a gap. The "full prior acts" retroactive date on the current policy is helpful, but it only matters if there is continuous coverage.

**Recommended fix.**
- Confirm with the broker (Cascade Ridge Insurance Brokers) that the cyber policy will be renewed annually without change to the retroactive date.
- Negotiate a contractual commitment (or at minimum a certificate covenant) that Gaitex will maintain continuous claims-made cyber coverage with no later retroactive date than April 1, 2026, for the full required period.
- At the end of the required coverage period, ensure a tail/extended reporting period of at least 2 years is purchased.
- Calendar the annual renewal date (April 1) and the 30-day prior notice of cancellation obligation (MSA § 13.3).

---

## Issue 4: CCPA Mis-cited as "Act of 1977"

**Where:** DPA § 1.2 (definition of "Data Protection Laws").

**The problem.** The DPA defines Data Protection Laws to include "the California Consumer Privacy Act of 1977, as amended by the California Privacy Rights Act of 2020." The CCPA was enacted in 2018 (Statute No. 1195, approved September 2018, effective January 1, 2020). There is no "California Consumer Privacy Act of 1977." This is a clear drafting error.

**Why it matters for Gaitex.** While the intent is unambiguous, the error creates a technical defect in the definition of the laws to which the DPA's obligations apply. In a regulatory or litigation context, a counterparty could argue the reference is inoperative or ambiguous. More practically, it reflects a quality-control issue in the document set that may indicate other errors.

**Recommended fix.** Amend DPA § 1.2 to read "the California Consumer Privacy Act of 2018, as amended by the California Privacy Rights Act of 2020." This can be done by written amendment under MSA § 21.1. Low urgency, but should be corrected to avoid any argument about the scope of Data Protection Laws.

---

## Issue 5: Side Letter Exclusivity Is Dramatically Broader Than MSA Section 3.1

**Where:** Side Letter §§ 2.1–2.6; MSA § 3.1.

**The problem.** MSA § 3.1 restricts Gaitex from catering "other regional carriers at Covered Stations" during the Term. "Regional carrier" is defined as 76 or fewer seats.

Side Letter § 2.1, which expressly overrides § 3.1 ("Notwithstanding Section 3.1"), restricts Gaitex and its Affiliates from providing in-flight catering services to **any air carrier** (mainline, regional, charter, or all-cargo) at **any airport within 300 miles of any Covered Station**, during the Term **and for 24 months thereafter**.

The 300-mile radius from Boise, Spokane, Missoula, and Billings encompasses most of Idaho, Montana, and eastern Washington, and reaches into Oregon, Wyoming, Nevada, and Utah. The 24-month post-Term tail extends the restriction to approximately 2033.

Section 2.2 broadens "indirect provision" to include supplying prepared meals to another caterer, licensing recipes or processes, or owning/operating any business providing those services.

**Why it matters for Gaitex.**
- Gaitex is locked out of a vast geographic area for all carrier types, not just regional carriers at four airports.
- After the Larkspur Transaction, Larkspur becomes an Affiliate of Provider. If Larkspur's other aviation services businesses (ground handling, cargo, etc.) at airports within 300 miles involve any catering-adjacent activity, Side Letter § 2.2 could be implicated.
- The 24-month tail means Gaitex cannot immediately pivot to other customers in the region after the Ponos relationship ends.
- A breach is a material breach (Side Letter § 2.5) triggering equitable relief (MSA § 20.4) and termination rights (MSA § 14.2(a)).

**Recommended fix.**
- This is a signed, negotiated term. Gaitex should operate within its constraints but should:
  - Map the 300-mile radius from each Covered Station using FAA airport reference points (Side Letter § 2.3) and identify all airports within range.
  - Implement a commercial development screening process: any inbound RFP or approach from an air carrier must be checked against Side Letter § 2.1 before engagement (and § 2.6 notice given within 10 Business Days).
  - After the Larkspur Transaction, confirm with Larkspur that its existing business lines do not fall within Side Letter § 2.1–2.2, and establish information barriers if needed.
- If the relationship is renegotiated (e.g., at the first annual review under SLS § 7.3), consider whether the 300-mile radius and 24-month tail are still appropriate.

---

## Issue 6: No Minimum Volume Commitment Despite Gaitex's Capacity Investment

**Where:** Side Letter §§ 3.1–3.5, 5.1–5.3; MSA § 3.2.

**The problem.** Side Letter § 3.3 states expressly: "The Baseline Volume and the indicative station split are good-faith planning estimates. They are not a minimum purchase commitment... Customer does not guarantee any number of departures, passengers or meals in any period."

Gaitex's only protection for volume decline is § 3.5: if actual departures fall below 75% of Baseline Volume (16,500) for non-FM reasons, Gaitex may *request a meeting* to discuss Fee adjustments. "Neither Party is obliged to agree to one."

Meanwhile, Gaitex is contractually required to maintain capacity for peak daily departures plus 15% surge (Side Letter § 5.1), open satellite facilities at MSO and BIL by October 1, 2026 (§ 5.2), and hold reserve high-lift vehicles at each station (§ 5.3).

**Why it matters for Gaitex.** Gaitex is making significant capital and operational investments based on the 22,000-departure Baseline Volume, with broad exclusivity preventing it from serving other carriers in the region, but no contractual floor on volumes. If Ponos exits a station (permitted on 180 days' notice under MSA § 3.4) or significantly reduces frequencies, Gaitex bears the fixed-cost burden with no remedy beyond a non-binding discussion.

**Recommended fix.**
- In any renegotiation or at the annual executive review (Side Letter § 7.2), seek a minimum volume commitment (e.g., 80% of Baseline Volume) with a meaningful remedy for shortfall (automatic Fee adjustment, release from exclusivity, or early termination right for Gaitex).
- In the interim, ensure capacity investments are phased and tied to actual forecast volumes. The "commercially reasonable efforts" standard in § 5.2 for the satellite facilities provides some flexibility.
- Document all forecast changes from Ponos to build a record if volumes decline.

---

## Issue 7: Service Failure Termination Trigger Is Narrowly Above the SL-1 Target

**Where:** MSA § 14.2(b); SLS §§ 1.2, 3.1 (SL-1 target: 99.5%), 4.3.

**The problem.** MSA § 14.2(b) allows Ponos to terminate if there are "more than six (6) Service Failures at any Covered Station in a calendar month." A Service Failure is any Flight that departs without the full ordered Catering Uplift (SLS § 1.2).

At Boise (~675 flights/month based on 8,100 annual), six Service Failures represents a 99.11% complete uplift rate. The SL-1 target is 99.5% (which at 675 flights allows ~3.4 failures). So the termination trigger is only marginally above the SL target—Gaitex could be meeting the Service Level target in one month and triggering termination rights the next.

The rolling provision is more concerning: if the >6 threshold is met at two or more stations in the same month, or at any station in two months within a rolling six-month period, Ponos can terminate the **entire Agreement** (all four stations), not just the affected station.

**Why it matters for Gaitex.** A single bad month (weather event, staffing shortage, vehicle breakdown) at one station, followed by another at a different station within six months, could give Ponos the right to terminate the entire contract. Given Gaitex's exclusivity obligations and capacity investments, loss of the Ponos relationship would be severe.

**Recommended fix.**
- Implement internal real-time monitoring of Service Failures by station by month. Set an internal alert at 4 failures (giving a buffer of 2 before the trigger).
- Ensure Excused Delay documentation is meticulous. SLS § 4.3 requires Gaitex to identify each Flight for which it claims Excused Delay benefit, the category, and supporting evidence. Incomplete documentation means the failure counts.
- At the monthly station reviews (SLS § 7.1), proactively discuss any near-miss events with Ponos to build a record of good faith.
- Consider whether the 60-day notice window in § 14.2(b) ("within sixty (60) days after the end of the calendar month") provides any practical protection (it limits Ponos's time to act but does not prevent termination).

---

## Issue 8: Replacement Catering Costs Are Not Subject to the Monthly Service Credit Limit

**Where:** SLS §§ 4.2(a), 4.4, 4.6; MSA § 12.1 (last sentence), § 12.2.

**The problem.** SLS § 4.4 caps aggregate Service Credits under §§ 4.2(a)–(d) at 15% of Monthly Station Fees per station per month. However, § 4.6 (replacement catering reimbursement) is a separate obligation: "Provider shall reimburse Customer's reasonable documented cost of those items **in addition to** the Service Credit under Section 4.2(a)." Section 4.6 is not listed in § 4.4's scope ("Sections 4.2(a) to 4.2(d)").

MSA § 12.1 confirms replacement catering costs are "direct damages" (not excluded as consequential). They are subject to the annual liability cap in § 12.2 (12 months' Fees), but not to the 15% monthly limit.

**Why it matters for Gaitex.** In a month with multiple Service Failures (e.g., a facility disruption affecting 20+ flights), Gaitex could owe:
- Service Credits up to 15% of Monthly Station Fees (capped); **plus**
- Replacement catering costs for each affected flight (uncapped at the monthly level).

If Ponos procures emergency catering from a competitor at premium prices, the replacement costs could significantly exceed the Service Credit cap.

**Recommended fix.**
- Negotiate to include § 4.6 costs within the § 4.4 monthly limit, or at minimum subject them to a separate monthly sub-cap.
- Operationally, minimize the circumstances that give rise to Service Failures (see Issue 7).
- If a Service Failure occurs, engage with Ponos promptly (SLS § 5.7 real-time notification) to discuss whether replacement is truly necessary or whether a partial solution (e.g., reduced load) is acceptable, reducing the replacement cost.

---

## Issue 9: Governing Law and Forum Split Between MSA and Parent Guaranty

**Where:** MSA §§ 20.1–20.2 (Delaware law; Delaware Court of Chancery/Superior Court/federal court); Parent Guaranty §§ 10.1–10.2 (New York law; New York County courts/SDNY).

**The problem.** The MSA is governed by Delaware law with exclusive jurisdiction in Delaware courts. The Parent Guaranty is governed by New York law (including NY GOL §§ 5-1401 and 5-1402) with exclusive jurisdiction in New York courts.

**Why it matters for Gaitex.** If Ponos asserts claims against both Gaitex (under the MSA) and Gaitex Holdings (under the Guaranty), the proceedings will be in different states under different laws. This creates:
- Risk of inconsistent outcomes;
- Increased defense costs (two jurisdictions, two sets of counsel);
- Strategic complexity (e.g., a Delaware court might stay proceedings pending the New York action, or vice versa).

For Gaitex specifically, the MSA claims will be in Delaware (where Gaitex is comfortable, as a Delaware LLC). The Guaranty claims against Holdings will be in New York. After the Larkspur Transaction, Holdings will be owned by a Colorado-based company, adding a further layer of removal.

**Recommended fix.** This is a structural issue in signed documents that is difficult to change retroactively. Be aware of the split in any dispute strategy. If a multi-party dispute arises, consider whether the Delaware court would consolidate or stay, and whether the New York GOL provisions (which favor the beneficiary/guarantor relationship) create any asymmetry.

---

## Issue 10: Side Letter Not Listed in Order of Precedence

**Where:** MSA § 2.3; Side Letter §§ 1.3, 9.1.

**The problem.** MSA § 2.3 sets out the order of precedence: (a) DPA, (b) SLS, (c) master agreement, (d) Quality Agreement, (e) Order Form. The Side Letter is not listed. Side Letter § 9.1 states it "forms part of the Agreement" and § 1.3 states it "amends and supplements the Agreement in accordance with Section 21.1."

**Why it matters for Gaitex.** Where the Side Letter and another document conflict (as it does with MSA § 3.1 on exclusivity), the precedence order does not clearly resolve which prevails. The Side Letter uses "Notwithstanding" language (§ 2.1), which suggests it should override the MSA, but this is an interpretive argument, not a clear contractual rule.

**Recommended fix.** Seek a clarifying amendment to MSA § 2.3 inserting the Side Letter in the hierarchy (e.g., between the master agreement and the Quality Agreement, or as part of the "master agreement" tier). If Ponos is uncooperative, at minimum document the Parties' understanding in a side email or meeting minutes that the Side Letter prevails where it expressly overrides another provision.

---

## Issue 11: Satellite Facility Deadline and Insurance Notification

**Where:** Side Letter § 5.2 (deadline: October 1, 2026); Certificate of Insurance § 5.4 (60-day notification of new locations); Quality Agreement § 3.4 (90-day certification grace period).

**The problem.** Gaitex must have satellite facilities at MSO and BIL "licensed and operational by October 1, 2026" (using "commercially reasonable efforts"). The Certificate of Insurance provides that these facilities are covered under "automatic newly acquired or newly opened location provisions," but Gaitex "has agreed to report each such location to the Producer within sixty (60) days after it begins operations."

**Why it matters for Gaitex.**
- If the facilities open after October 1, 2026, Gaitex should be in technical breach of Side Letter § 5.2 (though the "commercially reasonable efforts" qualifier provides some protection).
- The 60-day insurance notification is a hard deadline. Missing it could create a coverage gap or a breach of the insurance covenant in MSA § 13.
- The Quality Agreement gives 90 days from first production to obtain GFSI certification, but Gaitex must give Ponos "written notice of the facility's start date."

**Recommended fix.**
- Track construction/licensing progress against the October 1, 2026 deadline. If delays are anticipated, notify Ponos in writing (per Side Letter § 5.2's quarterly progress update requirement) and document the commercially reasonable efforts being made.
- Calendar the 60-day insurance notification deadline from the date each facility first operates.
- Provide written notice to Ponos of each facility's start date (Quality Agreement § 3.4) and begin the GFSI certification process before opening.

---

## Issue 12: Post-Closing Affiliate Restrictions (Larkspur as Affiliate)

**Where:** Side Letter §§ 2.1–2.2 (restricts Provider and its Affiliates); MSA § 1.1 (definition of "Affiliate"); Gaitex Letter § 4.1 (Larkspur's existing businesses).

**The problem.** After the Larkspur Transaction closes, Larkspur will Control Holdings, which Controls Provider. Larkspur will therefore be an Affiliate of Provider under MSA § 1.1. Side Letter § 2.1 restricts Provider **and its Affiliates** from providing covered services to any air carrier at any airport within 300 miles of a Covered Station.

Larkspur currently provides "ground handling, aircraft cleaning, fueling coordination and cargo handling services" (Letter § 4.1). These are not "in-flight catering, meal or beverage production or assembly, or aircraft uplift or offload services" and should not fall within Side Letter § 2.1. However, Larkspur has stated it is acquiring Holdings "to add in-flight catering to its range of airport services" (Letter § 4.2).

**Why it matters for Gaitex.** If Larkspur later expands into catering or uplift services at any of its existing airport locations within 300 miles of a Covered Station, it would breach Side Letter § 2.1 through its Affiliate (Gaitex/Holdings). Even Larkspur's existing ground handling operations could be argued to include "uplift" if they involve loading items onto aircraft.

**Recommended fix.**
- Before closing, obtain written confirmation from Larkspur that its existing business lines do not fall within Side Letter § 2.1–2.2.
- Establish an information barrier between Larkspur's non-catering aviation services and Gaitex's catering operations.
- Include in any post-closing integration plan a specific review of Larkspur's airport locations against the 300-mile radius.
- If Larkspur plans to offer catering at any of its airports, assess whether those airports are within 300 miles of a Covered Station and, if so, whether a waiver or amendment is needed.

---

## Issue 13: Volume Rebate Is a Cost to Gaitex on High-Volume Years

**Where:** Side Letter § 4.1–4.6; Schedule 1.

**The problem.** If actual departures exceed 22,000 in a Contract Year, Gaitex must rebate 1.0% to 2.5% of Fees to Ponos. This is a cost to Gaitex that increases with volume—paradoxically, the more Gaitex earns, the more it gives back.

**Why it matters for Gaitex.** At the top tier (30,000+ departures), Gaitex gives back 2.5% of all qualifying Fees. If annual Fees are approximately $4M (rough estimate: 22,000 departures × ~$140 average per-departure charge + food costs), the top-tier rebate would be ~$100,000. The rebate is calculated on "Fees invoiced for that Contract Year (excluding taxes, pass-through charges and charges for irregular operations)"—so it applies to a substantial base.

**Recommended fix.**
- Track departures by station monthly (required by Side Letter § 7.3 and SLS § 5.3(a)) to monitor progress toward rebate thresholds.
- Ensure the annual rebate statement (Side Letter Schedule 1) is prepared accurately and certified by the CFO.
- In any Fee renegotiation, consider whether the rebate structure should be modified (e.g., a lower percentage or a higher threshold).

---

## Issue 14: MSA Section 14.2(b) 60-Day Termination Notice Window

**Where:** MSA § 14.2(b).

**The problem.** If the Service Failure threshold (>6 at a station in a month) is met, Ponos must give notice of termination "within sixty (60) days after the end of the calendar month in which the threshold was last exceeded." This is a deadline for Ponos, not a cure period for Gaitex.

**Why it matters for Gaitex.** Gaitex has no explicit right to cure a Service Failure-based termination. The 30-day cure period in § 14.2(a) applies to "material breach" generally, but § 14.2(b) is a separate, specific termination right tied to the numerical threshold. Once the threshold is crossed, Ponos can terminate within 60 days of month-end regardless of whether Gaitex has implemented corrective measures.

**Recommended fix.**
- Monitor Service Failures in real time (see Issue 7).
- If the threshold is approached, proactively engage with Ponos to discuss remediation before the month ends.
- Consider whether § 14.2(a)'s cure period could be argued to apply to § 14.2(b) as a general "material breach"—this is uncertain and should not be relied upon without legal analysis.

---

## Issue 15: Order of Precedence Places DPA First, But DPA References MSA Indemnity

**Where:** MSA § 2.3(a); DPA § 8.1, § 8.3.

**The problem.** MSA § 2.3(a) gives the DPA first precedence "as to the processing and protection of Personal Data." DPA § 8.1 states that "The indemnification provisions of Section 11 of the Agreement apply to the processing of Personal Data under this DPA, **as supplemented by this Section 8**." DPA § 8.3 then adds the Data Incident indemnity to § 11.1(a).

The interaction between the precedence rule and the cross-referencing indemnity provisions creates a question: if the DPA and MSA § 11 conflict on data-related indemnification, the DPA prevails (per § 2.3(a)). But DPA § 8.3 incorporates MSA § 11.1(a) by reference and adds to it. The net effect is clear (Data Incident Losses are indemnified under § 11.1(a) and are uncapped per § 12.3(a)), but the drafting is circular.

**Why it matters for Gaitex.** The circularity does not change the substantive outcome (uncapped data indemnity), but it could create argument in a dispute about whether other MSA § 11 protections (e.g., the mitigation procedure in § 11.4, the contribution provision in § 11.5) apply to Data Incident claims. DPA § 8.3 states that "The procedures in Section 11.4 of the Agreement apply," but does not address § 11.5 (contribution for concurrent fault).

**Recommended fix.** Clarify in a DPA amendment whether MSA § 11.5 (contribution) applies to Data Incident Losses where Ponos's own conduct contributed to the incident (e.g., Ponos failed to provide adequate security credentials, or Ponos's own systems were compromised). As drafted, it is unclear.

---

## Issue 16: Press Release Discloses Menu Specifications (Confidential Information)

**Where:** Press Release §§ 3.2–3.3, 4.1; MSA § 9.3 (Confidential Information includes "menu specifications"); MSA § 21.7.

**The problem.** The press release (dated April 1, 2026) publicly discloses the specific buy-on-board menu items, premium cabin menu items, and special-meal categories. MSA § 9.3 defines "menu specifications" as Confidential Information. However, § 9.3(a) carves out information that "is or becomes generally available to the public other than through the Recipient's breach."

The press release was "reviewed and approved for publication by both" parties (Press Release § 16.3), so the disclosure was consensual. Once public, the menu items lose their confidential status.

**Why it matters for Gaitex.** The immediate practical impact is limited (the menus are now public knowledge). However, it sets a precedent: future menu changes will also be public. This reduces the competitive moat that confidentiality might have provided. More importantly, it means that the "menu specifications" element of Confidential Information is effectively hollow for the items disclosed in the press release.

**Recommended fix.** No action needed for the already-published items. For future menu cycles, ensure that press releases or public communications do not disclose detailed specifications (recipes, portion standards, supplier names) beyond what is necessary for passenger-facing marketing. The Side Letter § 8.2 separately prohibits public reference to the Side Letter's terms.

---

## Issue 17: DPA Section 2.3 – Unilateral Data Volume Increases Require Fee Agreement

**Where:** DPA § 2.3 (last sentence); MSA § 4.8.

**The problem.** DPA § 2.3 provides that if Customer updates Annex 1 in a way that "materially increases the volume or sensitivity of Personal Data processed, or Provider's cost of performance," the update "takes effect only once the Parties agree any resulting adjustment under Section 4.8 of the Agreement."

**Why it matters for Gaitex.** If Ponos unilaterally decides to send more passenger data (e.g., adding frequent flyer tiers, more detailed medical information, or expanding the data to include connecting flights), Gaitex is not obligated to process it until a Fee adjustment is agreed. This could create operational friction: Ponos expects the data to flow, Gaitex is contractually entitled to hold it until pricing is agreed.

Conversely, if Gaitex simply accepts the increased data without a Fee adjustment, it is performing above its contractual obligation at its own cost.

**Recommended fix.**
- Establish an internal process to flag any change in the type or volume of data received from Ponos.
- If a material increase is identified, notify Ponos in writing and request a Fee adjustment before implementing the change.
- Document the baseline data flows (as described in DPA Annex 1) to have a clear reference point for what constitutes a "material increase."

---

## Issue 18: MSA Section 16.1 – Asymmetric Assignment Rights

**Where:** MSA § 16.1.

**The problem.** Neither Party may assign without the other's consent, **except** Customer may assign without Provider's consent to an Affiliate or to a successor to all or substantially all of Customer's business. Provider has no equivalent right.

**Why it matters for Gaitex.** If Ponos is acquired by or merges with another airline, the MSA (including all of Gaitex's exclusivity obligations, Service Levels, and the Parent Guaranty's benefit) transfers to the acquirer without Gaitex's consent. Gaitex could find itself contractually bound to a new customer it did not choose, with the same (or different) commercial dynamics.

This asymmetry is common in customer-favorable contracts but is worth flagging. Combined with the Change of Control issue (Issue 1), Gaitex has consent rights over its own ownership changes but not over Ponos's.

**Recommended fix.** Difficult to change in a signed agreement. Be aware that if Ponos undergoes a Change of Control or assignment, Gaitex's exclusivity, capacity, and Service Level obligations continue with the new entity. Monitor Ponos's corporate developments. If a Ponos acquisition is announced, assess whether the new owner's network plans are compatible with Gaitex's capacity commitments.

---

## Issue 19: Quality Agreement CAPA Timelines Are Aggressive for Critical Failures

**Where:** Quality Agreement § 9.4 (table); MSA § 14.2(e).

**The problem.** For a Critical Food Safety Failure, Gaitex must deliver:
- Root Cause Report: 3 Business Days
- CAPA: 5 Business Days
- Corrective Actions Completed: 15 Business Days

MSA § 14.2(e) allows Ponos to terminate if Gaitex "commits a critical food safety failure... that results in illness to passengers or crew, and fails to implement corrective actions in accordance with the Quality Agreement." Quality Agreement § 9.7 defines "implements corrective actions in accordance with this Quality Agreement" as complying with §§ 9.3–9.6 "within the periods in Section 9.4."

**Why it matters for Gaitex.** A single Critical Food Safety Failure resulting in passenger illness gives Ponos a termination right if Gaitex misses any of the CAPA deadlines. The 3-Business-Day root cause report is extremely tight for a complex food safety investigation (e.g., tracing a pathogen through multiple production steps, reviewing temperature logs, interviewing staff). If Gaitex needs 4 days to complete the root cause analysis, it is in breach of the Quality Agreement, and if the failure resulted in illness, Ponos can terminate.

**Recommended fix.**
- Pre-position investigation templates and protocols so that the root cause analysis can begin immediately upon identification of a Critical Failure.
- Assign a dedicated incident response team with authority to act within the 3-day window.
- If a Critical Failure occurs, notify Ponos's Quality Contact immediately (Quality Agreement § 9.2: "immediately, and in any event within four (4) hours") and communicate a realistic timeline. If 3 Business Days is genuinely insufficient, seek Ponos's written agreement to extend (the table says "15 Business Days, **or as agreed in writing**" for corrective actions, but the root cause and CAPA columns do not have this qualifier—only the corrective actions column does).
- Note: The "or as agreed in writing" flexibility appears only in the "Corrective Actions Completed" column, not in the Root Cause Report or CAPA Delivered columns. This asymmetry should be flagged.

---

## Issue 20: MSA Section 12.5 – Risk Allocation Acknowledgment

**Where:** MSA § 12.5.

**The problem.** "The Parties acknowledge that the Fees reflect the allocation of risk in this Section 12 and that each Party has had the opportunity to obtain insurance against the risks it bears."

**Why it matters for Gaitex.** This provision is designed to prevent Gaitex from later arguing that the liability cap is unconscionable or that the Fees were set without regard to the risk allocation. It forecloses certain equitable arguments. If Gaitex suffers a loss that exceeds the cap (e.g., a foodborne illness event causing $2M in damages when the cap is $1.5M), this provision makes it harder to argue that the cap should not apply.

**Recommended fix.** No action needed. This is a standard risk-allocation acknowledgment. Be aware that it limits Gaitex's ability to challenge the cap's applicability in extreme scenarios.

---

## Issue 21: Parent Guaranty Section 9.3 – Corporate Existence Covenant

**Where:** Parent Guaranty § 9.3; Gaitex Letter § 2.3 (Transaction structure).

**The problem.** Guaranty § 9.3 requires the Guarantor (Holdings) to "maintain its corporate existence and good standing, and shall not merge or consolidate with any other Person, or sell, lease or transfer all or substantially all of its assets, unless the surviving or transferee Person... expressly assumes all of the Guarantor's obligations under this Guaranty by written instrument delivered to the Beneficiary."

The Transaction is a **stock sale** of Holdings. Holdings continues to exist as a separate corporation (Letter § 2.3). It does not merge, consolidate, or sell its assets. Therefore, § 9.3 is **not triggered** by the Transaction.

**Why it matters for Gaitex.** This is actually favorable to Gaitex—the Guaranty survives the Transaction without requiring Larkspur to assume it. However, it means that Ponos's guarantor is now an entity owned by Larkspur, and if Larkspur later restructures Holdings (e.g., merges it into a Larkspur subsidiary), § 9.3 would be triggered and would require the surviving entity to assume the Guaranty.

**Recommended fix.** No immediate action needed. Be aware that any future restructuring of Holdings by Larkspur that involves a merger or asset sale will trigger § 9.3 and require a written assumption by the successor. Calendar this as a constraint on Larkspur's post-closing integration options.

---

## Issue 22: Service Level Schedule Section 3.2 – Ready Time vs. Uplift Cutoff Interaction

**Where:** SLS §§ 1.3 (Uplift Cutoff: 45 min before STD), 3.2 (Ready Times: 30–50 min before STD), 2.5 (changes after Uplift Cutoff).

**The problem.** The Uplift Cutoff is 45 minutes before Scheduled Departure Time. The Ready Time for a CRJ200 is 30 minutes before STD. This means Gaitex's vehicle must be at the aircraft 30 minutes before departure, but the Uplift Cutoff (after which changes are "Excused Delay" territory for Gaitex) is 45 minutes before departure.

The 15-minute gap between the Uplift Cutoff and the Ready Time for a CRJ200 means: if Ponos changes the order at 44 minutes before STD (after the Cutoff), Gaitex must use "commercially reasonable efforts" to accommodate (SLS § 2.5), but its vehicle is not required to be at the aircraft for another 11 minutes. This is workable.

However, for the E175 (Ready Time: 40 min before STD), the gap is only 5 minutes. If Ponos changes the order at 44 minutes before STD, Gaitex has only 5 minutes before its vehicle must be at the aircraft. This is extremely tight.

For first departures of the day (Ready Time: 50 min before STD for all types), the Ready Time is actually **before** the Uplift Cutoff (45 min). This means that for first-of-day flights, Gaitex's vehicle must be positioned at the aircraft 5 minutes before the Uplift Cutoff. Any change Ponos makes between 50 and 45 minutes before STD is still a "change before the Uplift Cutoff" (SLS § 2.4), which Gaitex must accommodate. But Gaitex's vehicle is already at the aircraft.

**Why it matters for Gaitex.** The tight timing for E175 first-of-day flights creates operational pressure. If Ponos makes a last-minute change at 46 minutes before STD (before the Cutoff, so not an Excused Delay), Gaitex must accommodate it with its vehicle already positioned at the aircraft. This could lead to loading errors or delays that count as Service Failures.

**Recommended fix.**
- Flag the E175 first-of-day timing issue to Ponos at the next quarterly business review.
- Consider whether the Ready Time for first-of-day E175 flights should be adjusted (SLS § 7.3 provides for annual review of Ready Times).
- Operationally, ensure that for first-of-day E175 flights, the galley build is completed before the vehicle departs the kitchen, so that last-minute changes can be accommodated at the aircraft without returning to the kitchen.

---

## Issue 23: MSA Section 14.7 – Transition Assistance at Gaitex's Cost

**Where:** MSA § 14.7; Order Form § 7.6.

**The problem.** For up to 90 days after expiry or termination "for any reason," Gaitex must continue to perform the Services and provide transition cooperation "at the rates in the Order Form." Additional transition support (handover documentation, meetings with successor caterer beyond 4 hours per station) is chargeable at $110/person-hour (Order Form § 7.6).

**Why it matters for Gaitex.** If Ponos terminates for cause (e.g., under § 14.2(b) for Service Failures), Gaitex must still provide 90 days of transition assistance. This means Gaitex continues to operate at the stations (incurring fixed costs) while also supporting a competitor's onboarding. The "for any reason" language includes terminations for Gaitex's own breach.

The 4-hour limit on handover meetings per station is reasonable, but the obligation to transfer "menu specifications, galley loading diagrams and inventory records" (MSA § 14.7) means Gaitex is helping its replacement.

**Recommended fix.**
- In the event of termination, carefully scope the transition assistance to what is contractually required.
- Ensure all additional support beyond the 4-hour meeting limit is billed at $110/person-hour.
- Do not voluntarily provide competitive information (e.g., cost structures, supplier relationships beyond what is required) to the successor caterer.
- The Confidential Information provisions (MSA § 9.6) require return or destruction of Ponos's confidential information, but Gaitex's own proprietary information (recipes, processes, costings) is protected by MSA § 10.2. Ensure the transition does not inadvertently disclose Provider Materials.

---

## Items Flagged as Unresolvable from the Documents

| # | Item | Reason |
|---|---|---|
| A | Whether Ponos will consent to the Change of Control under MSA § 16.2 | Requires negotiation; Ponos's position is not in the folder |
| B | Terms of the Ostrander–Larkspur Stock Purchase Agreement | Not in the folder; may contain covenants regarding the MSA consent, regulatory approvals, or post-closing integration that affect Gaitex's obligations |
| C | Whether the MSO and BIL satellite facilities will be operational by October 1, 2026 | The Side Letter deadline has passed as of the letter date (Nov. 2, 2026); the letter does not confirm whether the facilities opened on time. Gaitex's letter § 5.1 states Gaitex "will continue to provide the Services at each Covered Station" but does not explicitly confirm the satellite facilities are operational |
| D | Current Service Level performance data | No monthly Service Level Reports are in the folder; cannot assess whether Gaitex is meeting SL targets or approaching the § 14.2(b) termination threshold |
| E | Whether the GFSI certification for the Boise facility (and any satellite facilities) is currently in place | Quality Agreement § 3.4 requires it; the press release states facilities "will also hold" certification (future tense as of April 1, 2026); no certificate is in the folder |
| F | The current state of the Parent Guaranty's financial reporting obligations | Guaranty § 9.1 requires annual audited and quarterly financials from Holdings; no evidence of delivery is in the folder. After the Larkspur Transaction, it is unclear whether the first post-closing report (for Holdings' fiscal year ending before Feb. 15, 2027) will be timely |
| G | Whether any data incidents have occurred since the Effective Date | No incident reports are in the folder; cannot assess Gaitex's practical compliance with DPA § 7 |

---

## Priority Action Items

| Priority | Action | Deadline / Trigger |
|---|---|---|
| **1 (Urgent)** | Obtain Ponos written consent to Change of Control under MSA § 16.2, or negotiate amendment | Before February 15, 2027 closing |
| **2 (High)** | Assess and address uncapped Data Incident indemnity (Issue 2); confirm cyber insurance adequacy and continuity (Issue 3) | Before next policy renewal (April 1, 2027) |
| **3 (High)** | Implement internal Service Failure monitoring with alert at 4 failures/station/month (Issue 7) | Immediate |
| **4 (Medium)** | Confirm satellite facility status at MSO and BIL; if delayed, document commercially reasonable efforts (Issue 11) | Immediate (deadline was Oct. 1, 2026) |
| **5 (Medium)** | Correct DPA CCPA citation (Issue 4); clarify Side Letter precedence (Issue 10) | Next amendment opportunity |
| **6 (Medium)** | Establish Larkspur Affiliate screening process for Side Letter § 2.1 compliance (Issue 12) | Before closing |
| **7 (Low)** | Calendar auto-renewal non-renewal notice date (180 days before March 31, 2031 = ~October 1, 2030) (Issue 31 in analysis) | October 2030 |
| **8 (Low)** | Calendar annual CPI adjustment notice (30 days before each April 1) (Order Form § 8.3) | March 1 annually |