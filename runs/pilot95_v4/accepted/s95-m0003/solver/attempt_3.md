# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Leikoth Trailworks, Inc. – Review of Baivin Systems Transaction Documents: Identified Issues

---

## Summary

I have reviewed all nine documents in the matter folder. I have identified **five critical issues**, **four significant issues**, and **three lesser issues**. The most consequential problems are: (1) the Side Letter's exclusivity obligation is dramatically broader than what the Term Sheet contemplated; (2) Amendment No. 1 silently narrows the definition of "Data Protection Obligations," gutting the uncapped liability protection for most DPA breaches; and (3) a definitional conflict between the License Agreement and the Quality Agreement makes Leikoth's termination right for repeated Severity 1 Defects nearly impossible to trigger.

---

## CRITICAL ISSUES

### Issue 1: Exclusivity Obligation Massively Expanded Beyond Term Sheet

**Where:** Side Letter, Sections 2.1–2.5 (particularly 2.1, 2.2, 2.3) compared to Term Sheet, Section 7.

**The Problem:**

The Term Sheet negotiated a narrow, time-limited exclusivity:

| Element | Term Sheet (Section 7) | Side Letter (Section 2) |
|---|---|---|
| Scope of software | PLM software only | PLM, merchandise planning, supply-chain, **and** retail analytics software |
| Geographic limitation | North American design operations only | **Anywhere in the world** |
| Duration | 24 months | Term (3 years minimum) **+ 2 years after expiration or termination for any reason** |
| Affiliates | Excluded if outside North America (Section 7.3(a)) | **All** Affiliates, wherever located, including those that become Affiliates during the Exclusivity Period (Section 2.2) |
| Business functions | Design teams only | **All** business functions: "design, product development, line planning, assortment planning, sourcing, production, logistics, inventory, wholesale, retail and e-commerce operations" (Section 2.2) |
| Internal development | Not addressed | Expressly prohibited: "develop" includes building software by Licensee's own personnel (Section 2.3) |
| Legacy systems | Carve-out for continued use and archival (Section 7.3(c)) | **No carve-out** |
| Evaluation of replacements | Carve-out for "evaluation, piloting or procurement of any replacement system in anticipation of the expiry or termination" (Section 7.3(d)) | **No carve-out** |
| Release on termination for cause | Automatic release (Section 7.4) | **No release provision**; exclusivity continues for 2 years after termination "for any reason" (Section 2.1) |
| Compliance monitoring | Not addressed | Annual officer-signed certification of compliance (Section 2.4); duty to self-report breaches (Section 2.5) |

**Why It Matters for Leikoth:**

Leikoth is an outdoor apparel and footwear company. The Side Letter as drafted would prohibit Leikoth from:
- Using any merchandise planning tool (e.g., a spreadsheet-based system or a competitor's planning module) for any of its global operations;
- Deploying a supply-chain or logistics analytics tool for its international operations;
- Building even an internal prototype or proof-of-concept for product development;
- Evaluating a replacement platform before the agreement ends;
- Continuing to use its legacy systems in any capacity.

The exclusivity runs for at least five years (3-year Initial Term + 2 years post-termination) and extends automatically with each 36-month Renewal Term. If the Agreement renews once, the exclusivity runs for at least 11 years. The annual certification requirement (Section 2.4) means an officer of Leikoth must personally sign a compliance statement every year, creating personal liability exposure if any Affiliate's use is later found to be non-compliant.

The Term Sheet's exclusivity was a 24-month, North America–only, PLM-only commitment with multiple carve-outs. The Side Letter bears little resemblance to that bargain.

**Recommended Fix:**

Before Leikoth takes any further action (including paying the Second Contract Year invoice or proceeding with the Sustainability Module configuration), it should:

1. Demand that Baivin conform the Side Letter to the Term Sheet's exclusivity parameters, or negotiate a material narrowing. At minimum, restore: (a) the geographic limitation to North American design operations; (b) the scope limitation to PLM software only; (c) the 24-month duration; (d) the legacy system carve-out; (e) the evaluation-of-replacement carve-out; (f) automatic release on termination for cause; and (g) the exclusion of Affiliates operating outside North America.
2. If Baivin refuses, assess whether the Side Letter's exclusivity is enforceable as drafted. The Term Sheet is non-binding (Section 16.1), so it cannot be used as a contractual basis to limit the Side Letter. However, if there is evidence that the Side Letter was negotiated in reliance on representations that it would track the Term Sheet, there may be arguments in equity or under New York contract law (e.g., unconscionability, or failure of consideration if the "pricing" justification in Section 2.1's recital was predicated on a narrower commitment).
3. If the exclusivity cannot be narrowed, negotiate a material reduction in License Fees or a termination right if Leikoth's business needs evolve (e.g., if Leikoth acquires a company outside North America that uses different planning tools).

---

### Issue 2: Amendment No. 1 Narrows "Data Protection Obligations," Gutting Uncapped Liability for Most DPA Breaches

**Where:** Amendment No. 1, Section 2.1; License Agreement, Sections 1.1 (definition of "Data Protection Obligations"), 11.3(c), and 10.5; DPA, Sections 6, 7, 8, 9, 10, and 11.

**The Problem:**

The original License Agreement defined "Data Protection Obligations" as:

> "all of Licensor's obligations under the DPA, including the security and breach-notification obligations set out in Section 6 of the DPA."
> *(License Agreement, Section 1.1)*

Section 11.3(c) of the License Agreement provides that the liability cap and consequential damages exclusion **do not apply** to "Licensor's breach of its Data Protection Obligations." Under the original definition, this meant that **any** breach of the DPA—security failures, missed breach notifications, subprocessor violations, international transfer violations, failure to assist with data subject requests, failure to delete data—was **uncapped**.

Amendment No. 1, Section 2.1 replaces the definition with:

> "Data Protection Obligations" means Licensor's obligations under Section 4 (Processing on Instructions) of the DPA.

Section 4 of the DPA covers only: documented instructions, permitted purposes, processing required by law, unlawful instructions, no sale or sharing, and compliance notices. It does **not** cover:

- **Section 5** (Licensor Personnel – confidentiality, access controls, training)
- **Section 6** (Security and Security Incidents – security measures, incident notification within 48 hours, containment, post-incident reports)
- **Section 7** (Subprocessors – due diligence, flow-down requirements, responsibility)
- **Section 8** (Data Location and International Transfers – US-only storage, SCCs, onward transfers, government access)
- **Section 9** (Assistance to Licensee – data subject requests, impact assessments, regulatory inquiries)
- **Section 10** (Audits and Records – records of processing, SOC 2 reports, audit rights, remediation)
- **Section 11** (Return and Deletion – export, deletion, certification)

**Why It Matters for Leikoth:**

The most likely and most damaging DPA breaches are security failures and missed breach notifications (Section 6). If Baivin suffers a data breach and fails to notify Leikoth within 48 hours, or fails to implement the security measures in Annex 2, or engages an unauthorized subprocessor, Leikoth's recovery would now be **capped at 12 months of fees** (approximately $702,263 for the Second Contract Year, plus the $128,593 in additional user fees and $46,500 Sustainability Module Fee, for a total cap of roughly $877,356). Under the original definition, that recovery would have been **uncapped**.

For a company whose Licensee Data includes product designs, costing information, supplier identities, and personal data of fit models and consumers, a data breach could cause damages (reputational harm, regulatory fines, customer notification costs, lost business) that far exceed the cap.

The Term Sheet (Section 10.3(c)) explicitly contemplated uncapped liability for "Baivin's breach of its obligations under the DPA, **including its security and breach-notification obligations**." The Amendment is directly inconsistent with this.

**Recommended Fix:**

1. Demand that Baivin restore the original definition of "Data Protection Obligations" or, at minimum, expand it to include Section 6 (Security and Security Incidents) of the DPA. The Term Sheet's language makes clear that the parties intended security and breach-notification obligations to be uncapped.
2. If Baivin resists, negotiate a super-cap for data protection breaches (e.g., 2x or 3x the general cap, or a fixed dollar amount such as $5 million or $10 million, aligned with the TEO/cyber insurance limit).
3. In the interim, ensure that the TEO/cyber insurance policy (which has a $10 million limit) is the primary source of recovery for a data breach, and confirm that the policy's retroactive date protection (full prior acts, no later than April 1, 2025) is maintained at each renewal.

---

### Issue 3: Conflicting Definitions of "Severity 1 Defect" Make Termination Right Near-Impossible to Trigger

**Where:** License Agreement, Section 1.1 (definition of "Severity 1 Defect"); Quality Agreement, Section 1.1 (definition of "Severity 1 Defect"); License Agreement, Sections 1.4 (order of precedence) and 13.3 (termination right).

**The Problem:**

The two documents define "Severity 1 Defect" differently:

- **License Agreement, Section 1.1:** "any Defect that renders **any Core Module inoperable**."
- **Quality Agreement, Section 1.1:** "a Defect where the **entire Platform is unavailable to all Authorized Users**."

License Agreement Section 1.4 provides that the Quality Agreement "prevails on defect classification." Therefore, the Quality Agreement's definition controls: a Severity 1 Defect requires the **entire Platform** to be down for **all** Authorized Users.

License Agreement Section 13.3 gives Leikoth the right to terminate immediately (no cure period) if "three (3) or more Severity 1 Defects **affecting any Core Module** occur in any rolling ninety (90) day period and are not resolved within the applicable Resolution Time."

Because the Quality Agreement's definition controls, Section 13.3 can only be triggered if the **entire Platform** is unavailable to **all users** on three separate occasions within 90 days, each time beyond the 4-hour workaround Resolution Time. A scenario in which, for example, the Product Lifecycle Management module is down for 8 hours (which would be a Severity 2 under the Quality Agreement) three times in 90 days would **not** trigger the termination right.

**Why It Matters for Leikoth:**

The Term Sheet (Section 12.2) contemplated termination for "three or more Severity 1 Defects" without the "affecting any Core Module" qualifier or the entire-Platform requirement. The practical effect of the current drafting is that Leikoth's most important service-failure termination right is triggered only in the most extreme scenario: a total platform outage, repeated three times in 90 days, each lasting more than 4 hours. For a company whose operations depend on the Platform for seasonal line-builds, this is an inadequate protection.

**Recommended Fix:**

1. Negotiate a clarification or amendment that either: (a) conforms the Quality Agreement's Severity 1 definition to the License Agreement's broader definition (any Core Module inoperable), or (b) adds a separate termination right for repeated Severity 2 Defects (e.g., five or more Severity 2 Defects in any rolling 90-day period affecting the same Core Module).
2. In the interim, track all Severity 2 Defects carefully. While they don't trigger Section 13.3, a pattern of repeated Severity 2 failures could support a material breach termination under Section 13.1 (30-day cure period) or a warranty breach under Section 10.3.
3. Consider whether the Quality Agreement's definition is commercially reasonable. A "Severity 1" that requires total platform unavailability is a very high bar for a multi-module SaaS platform. Most SaaS agreements treat the loss of any core function as the highest severity.

---

### Issue 4: Renewal Term Changed from 12 Months to 36 Months

**Where:** Term Sheet, Section 5.3; License Agreement, Section 1.1 (definition of "Renewal Term") and Section 12.2.

**The Problem:**

- **Term Sheet, Section 5.3:** "the license will renew automatically for successive renewal terms of **12 months** each."
- **License Agreement, Section 1.1:** "'Renewal Term' means **thirty-six (36) months**."
- **License Agreement, Section 12.2:** "this Agreement shall automatically renew for successive Renewal Terms."

**Why It Matters for Leikoth:**

With 12-month renewals, Leikoth had an annual decision point to assess performance and market alternatives. With 36-month renewals, once the Initial Term expires (March 31, 2028) and Leikoth misses the Non-Renewal Window, it is locked in for **three additional years** before the next exit opportunity. Combined with Issue 5 below (the narrow Non-Renewal Window), this creates a significant lock-in risk.

The 36-month renewal also extends the Side Letter's exclusivity (which runs for the Term + 2 years). If the Agreement renews for 36 months, the exclusivity extends by 36 months as well.

**Recommended Fix:**

1. Negotiate to restore 12-month renewal terms, or at minimum 18-month terms.
2. If Baivin insists on 36-month renewals, negotiate: (a) a right to terminate for convenience on 12 months' notice during any Renewal Term (with payment of a break fee); (b) a lower indexation cap for renewal terms; or (c) a performance-based renewal condition (e.g., renewal is automatic only if Baivin met a minimum availability threshold during the preceding term).
3. Calendar the Non-Renewal Window (see Issue 5) well in advance.

---

### Issue 5: Non-Renewal Window Narrowed to 15 Days

**Where:** Term Sheet, Section 5.4; License Agreement, Section 1.1 (definition of "Non-Renewal Window") and Section 12.2.

**The Problem:**

- **Term Sheet, Section 5.4:** "Either party may prevent renewal by written notice to the other given **at any time up to 90 days before** the end of the Initial Term or the then-current renewal term."
- **License Agreement, Section 1.1:** "'Non-Renewal Window' means the **fifteen (15) day period ending ninety (90) days before** the end of the then-current Term."

Under the Term Sheet, Leikoth could give non-renewal notice on any day from the start of the contract through 90 days before expiry—a window of roughly 2+ years. Under the final Agreement, Leikoth has only a **15-day window** (from 105 days before expiry to 90 days before expiry). If Leikoth misses that window by even one day, it is locked in for the full Renewal Term.

**Why It Matters for Leikoth:**

For the Initial Term (ending March 31, 2028), the Non-Renewal Window is **December 17, 2027 through January 1, 2028** (15 days ending 90 days before March 31, 2028). If Leikoth's decision-makers are on holiday, if the GC is unavailable, or if the notice is sent on January 2, 2028, the Agreement renews for 36 months.

**Recommended Fix:**

1. Negotiate to restore the Term Sheet's formulation: notice may be given "at any time up to 90 days before the end of the then-current Term."
2. If that is not achievable, extend the window to at least 60 days.
3. Regardless of negotiation outcome, **calendar the Non-Renewal Window immediately** with multiple reminders (e.g., 6 months, 3 months, 60 days, 30 days, and 15 days before the window opens). Assign ownership to the General Counsel's office with a backup to the CFO's office (both are notice recipients under Exhibit C).

---

## SIGNIFICANT ISSUES

### Issue 6: No Specific Remedy for Failure to Deliver Roadmap Items

**Where:** Side Letter, Sections 3.1–3.5.

**The Problem:**

The Side Letter commits Baivin to deliver three Roadmap Items by specific dates:
- Supplier Portal Localization: by September 30, 2025
- Footwear Last and Size-Run Management: by December 31, 2025
- Seasonal Carry-Over Workflow: by March 31, 2026

Section 3.3 requires Baivin to notify Leikoth of expected delays and to review status at quarterly service reviews. However, **there is no express remedy** if a Roadmap Item is not delivered by its deadline. Section 3.5 states that the Roadmap Items are "commitments additional to Licensor's obligations under the Agreement" and that nothing in Section 3 "limits Licensor's obligations regarding the functionality of the Platform described in Exhibit A." But the Roadmap Items are **not** described in Exhibit A—they are additional features.

If a Roadmap Item is late or never delivered, Leikoth's remedies are limited to:
- General material breach termination (Section 13.1 of the Agreement), which requires a 30-day cure period and a high threshold of "materiality";
- The warranty in Section 10.2(a) (Platform performs in accordance with Documentation), which may not cover features not yet in the Documentation;
- A claim for damages, subject to the liability cap.

There is no fee credit, no termination right specific to Roadmap Item failure, and no escalation mechanism beyond the quarterly service review.

**Why It Matters for Leikoth:**

The Seasonal Carry-Over Workflow (due March 31, 2026) is particularly important because it directly supports Leikoth's seasonal planning operations. The Supplier Portal Localization (due September 30, 2025) is critical for Leikoth's supplier base in Asia. If these are not delivered, Leikoth has no quick exit or financial remedy.

**Recommended Fix:**

1. Confirm the delivery status of all three Roadmap Items at the next quarterly service review. If any are late, document the delay and Baivin's revised timeline.
2. Negotiate an amendment to the Side Letter adding: (a) a service credit or fee reduction for each month a Roadmap Item is late; (b) a termination right (or right to a pro-rata refund) if a Roadmap Item is not delivered within 90 days of its original deadline; and (c) an express statement that failure to deliver a Roadmap Item constitutes a material breach.
3. In the interim, ensure that the quarterly service review performance reports (required by Section 6.5 of the Agreement and Section 8.2 of the Quality Agreement) specifically track Roadmap Item status.

---

### Issue 7: Sustainability Module Is an Additional Module, Not a Core Module

**Where:** Amendment No. 1, Sections 4.1 and 4.7; License Agreement, Exhibit A, Section A.3 (as amended); License Agreement, Section 13.3.

**The Problem:**

The Amendment adds the Sustainability Data and Traceability Module to Exhibit A, Section A.3 (Additional Modules), not Section A.2 (Core Modules). This has several consequences:

1. **Termination right (Section 13.3):** Leikoth's right to terminate for repeated Severity 1 Defects applies only to defects "affecting any Core Module." The Sustainability Module is not a Core Module, so repeated outages of that module alone cannot trigger Section 13.3.
2. **Acceptance criteria (Exhibit A, Section A.6):** The original acceptance criteria reference "All Core Modules." The Amendment provides separate acceptance criteria for the Sustainability Module (Section 4.6), which is appropriate.
3. **Service levels:** The Quality Agreement applies to all modules (Section 2.1), so service levels and credits do cover the Sustainability Module. This is confirmed by Amendment Section 4.7.
4. **Warranty:** The warranty in Section 10.2(a) covers the Platform (which includes all modules), so the Sustainability Module is warranted.

**Why It Matters for Leikoth:**

If Leikoth becomes operationally dependent on the Sustainability Module (for regulatory reporting, customer requirements, or supply chain traceability), it has no specific termination right if that module repeatedly fails. The module is also subject to a separate fee ($46,500/year) that could be argued to be non-refundable if the module underperforms, because the specific refund provisions in Section 14.1(c) reference termination under Sections 10.3, 13.1, 13.3, 13.4, or 13.6.

**Recommended Fix:**

1. If the Sustainability Module is strategically important, negotiate to reclassify it as a Core Module (or add it to the list of modules covered by Section 13.3).
2. Alternatively, negotiate a module-specific termination right: if the Sustainability Module fails to meet its acceptance criteria within 90 days of the target completion date (June 30, 2026), Leikoth may terminate the module subscription with a full refund of the Sustainability Module Fee.
3. Ensure that the Module Configuration Services project plan (due within 10 Business Days of the Amendment Date, i.e., by approximately March 29, 2026) is agreed promptly and that the June 30, 2026 target is realistic.

---

### Issue 8: Technology E&O / Cyber Policy Is Claims-Made with a $250,000 Retention

**Where:** Certificate of Insurance, Sections 5.7(a)–(f); License Agreement, Section 15.1(b).

**The Problem:**

The Technology Errors and Omissions policy (which includes cyber/privacy coverage) is a **claims-made and reported** policy (Certificate, Section 5.7(a)). This means it only covers claims that are **made and reported** during the policy period (or during an extended reporting period). Key features:

- **Retroactive date:** "Full prior acts" with a floor of April 1, 2025 (Section 5.7(d)). This is favorable—it means acts from the Effective Date are covered.
- **Retention:** $250,000 per claim, payable by Baivin (Section 5.7(e)). This means Baivin absorbs the first $250K of each claim before the policy responds.
- **Extended reporting period:** Optional, minimum 36 months. Baivin "has instructed the producer that it will purchase that period if the policy is cancelled or non-renewed and is not replaced" (Section 5.7(f)).
- **Defense costs erode limits:** "Defense costs are within, and erode, the limits of liability" (Section 5.7(g)). This means that in a large defense, the $10 million limit could be substantially consumed by legal fees before any indemnity payment is made.

**Why It Matters for Leikoth:**

1. **Claims-made risk:** If Baivin lets the policy lapse between renewals (even briefly), claims arising from prior acts that are first reported after the lapse may not be covered. The "full prior acts" retroactive date protects against this only if the new policy also has a retroactive date no later than April 1, 2025.
2. **Eroding limits:** In a major data breach involving class-action litigation, defense costs could consume a significant portion of the $10 million limit, leaving less for actual damages.
3. **The $250,000 retention** means that for smaller claims (e.g., a modest data breach affecting a limited number of records), Baivin's insurance will not respond at all, and Leikoth's recovery depends entirely on Baivin's ability to pay.

**Recommended Fix:**

1. Request confirmation (in writing, as a condition of the Second Contract Year) that Baivin will maintain the TEO/cyber policy on a claims-made basis with a retroactive date no later than April 1, 2025 for the full duration of the Agreement plus the two-year tail required by Section 15.1.
2. Request that the extended reporting period commitment in Section 5.7(f) be made a direct contractual obligation of Baivin to Leikoth (not merely an instruction to the producer).
3. At each renewal, verify the new certificate of insurance and confirm the retroactive date has not been pushed forward.
4. Consider whether the $250,000 retention is acceptable given the nature of the data at risk. If not, negotiate a lower retention or require Baivin to maintain a separate self-insured reserve.

---

### Issue 9: Side Letter Exclusivity Includes a Self-Reporting Obligation with No Safe Harbor

**Where:** Side Letter, Sections 2.4 and 2.5.

**The Problem:**

Section 2.4 requires Leikoth to deliver an annual officer-signed certification of compliance with the exclusivity obligation. Section 2.5 requires Leikoth to "notify Licensor in writing promptly upon becoming aware of any act or omission of Licensee or any of its Affiliates that is inconsistent with Section 2.1."

There is no safe harbor for inadvertent or de minimis non-compliance. There is no cure period. The obligation extends to **all** Affiliates (including those that become Affiliates during the Exclusivity Period), and Section 2.2 makes it apply to software procured "directly or through a contractor, agent or other third party acting on its behalf."

**Why It Matters for Leikoth:**

If any Affiliate (e.g., a subsidiary in Europe or Asia) uses a different planning tool, or if a contractor engaged by an Affiliate uses a competing system, Leikoth is in breach. The self-reporting obligation (Section 2.5) creates a dilemma: reporting a breach triggers Baivin's remedies (including injunctive relief under Section 10.7), but failing to report could be characterized as a separate breach or as fraud. The annual certification (Section 2.4) requires an officer to personally attest to compliance, creating personal professional risk.

**Recommended Fix:**

1. Negotiate a materiality threshold: the exclusivity should not be breached by use of software that is incidental, de minimis, or used by a small number of users outside Leikoth's core design operations.
2. Negotiate a cure period: if a breach is identified (self-reported or otherwise), Leikoth should have 30 days to remediate before Baivin can exercise remedies.
3. Limit the certification to Leikoth's direct operations (not all Affiliates worldwide), or at minimum to Affiliates that actually use the Platform.
4. Ensure that the exclusivity obligation (if it survives in any form) does not apply to software used for functions outside Leikoth's product development and merchandise planning (e.g., enterprise resource planning, warehouse management, e-commerce platform).

---

## LESSER ISSUES

### Issue 10: Fee Indexation Notice Is Compliant but Leikoth Should Verify CPI-U Figures

**Where:** Baivin Fee Indexation Notice Letter, Sections 3 and Annex A; License Agreement, Section 4.3.

**The Problem (or lack thereof):**

The indexation notice dated January 22, 2026 appears compliant:
- It was delivered before the 60-day deadline (January 31, 2026). ✓
- It uses the correct CPI-U series (CUUR0000SA0, not seasonally adjusted, U.S. City Average, All Items). ✓
- It applies the lesser of the CPI-U increase (2.67%) and the 5% cap. ✓
- It rounds down (favorable to Leikoth). ✓
- It correctly identifies which fees are adjusted and which are not. ✓
- It provides the calculation worksheet and offers to supply further verification. ✓

**Why It Matters:**

The notice is facially compliant, but Leikoth should independently verify the CPI-U figures against the BLS database before the invoice is paid. The December 2025 CPI-U figure (324.054) should have been published by the BLS in mid-January 2026. If the figure is incorrect (even by a small amount), the adjusted fee changes.

**Recommended Fix:**

1. Have Leikoth's finance team independently pull the CPI-U figures for December 2024 and December 2025 from the BLS website (series CUUR0000SA0) and confirm they match the notice.
2. If the figures match, acknowledge receipt (Annex E) to preserve the record, but note that acknowledgment does not waive dispute rights (as stated in Annex E).
3. If the figures do not match, dispute the invoice under Section 4.5 within 30 days of receipt.

---

### Issue 11: Insurance Certificate Notice Address Does Not Include the Deputy General Counsel

**Where:** Certificate of Insurance, Section 9.5 and Section 11; Amendment No. 1, Section 5.1 (amended Exhibit C, Section C.2).

**The Problem:**

The Certificate of Insurance (issued March 20, 2026) provides that cancellation and material change notices will be sent to:
- Legal@leikoth.com (Section 9.5)
- The address in Section 11.1 (General Counsel)
- Copies to CFO and Deputy General Counsel (Section 11.2)

However, Section 11.2 lists the Deputy General Counsel, Commercial and Technology (commercial.legal@leikoth.com) as a copy recipient for the certificate itself, but Section 9.5 (which governs cancellation notices) only references "the address in Section 11.1, with a copy by email to legal@leikoth.com." It does not expressly include the Deputy General Counsel or the CFO for cancellation notices.

The Amendment No. 1 (Section 5.1) updated Exhibit C to add the Deputy General Counsel as a copy recipient for formal notices under the Agreement. But the insurance certificate's notice provisions (Section 9.5) are governed by the certificate itself, not by Exhibit C.

**Why It Matters:**

This is a minor administrative gap. If Baivin's insurer sends a cancellation notice only to legal@leikoth.com and the physical address, and the General Counsel is unavailable, the Deputy General Counsel (who is now a key contact under the amended Exhibit C) might not see it in time to respond. The 30-day notice period for cancellation is short.

**Recommended Fix:**

1. Request that Baivin's producer update the certificate (or issue a supplemental notice) to confirm that cancellation and material change notices will also be sent to commercial.legal@leikoth.com and finance.notices@leikoth.com.
2. Internally, set up email forwarding or monitoring so that all three notice recipients (GC, Deputy GC, CFO) see insurance-related communications.

---

### Issue 12: DPA Section 13.1 Subordinates All DPA Liability to the Agreement's Cap (Compounding Issue 2)

**Where:** DPA, Section 13.1; License Agreement, Section 11.

**The Problem:**

DPA Section 13.1 states: "Each party's liability arising out of or relating to this DPA, including under the Standard Contractual Clauses as between the parties, is subject to Section 11 of the Agreement."

This means that **all** DPA liability flows through the Agreement's liability framework (Section 11), including the cap in Section 11.2 and the consequential damages exclusion in Section 11.1. The only DPA breaches that escape the cap are those that constitute a breach of "Data Protection Obligations" as defined in Section 11.3(c)—which, after the Amendment, means only Section 4 of the DPA.

DPA Section 13.2 preserves Data Subjects' direct rights under the SCCs and Applicable Data Protection Laws, but this does not help Leikoth as a controller/business seeking to recover its own losses (regulatory fines, notification costs, reputational damage) from Baivin.

**Why It Matters:**

This provision, read together with the Amendment's narrowing of "Data Protection Obligations," means that if Baivin breaches the DPA's security obligations (Section 6), subprocessor obligations (Section 7), data location requirements (Section 8), or deletion obligations (Section 11), Leikoth's recovery is capped at 12 months of fees and excludes consequential damages. For a data breach, the most significant damages (regulatory fines, class-action settlements, customer attrition) are precisely the types of consequential damages that Section 11.1 excludes.

**Recommended Fix:**

This is addressed in Issue 2 above. The fix is to restore the broader definition of "Data Protection Obligations" or to add DPA Section 6 (Security) specifically to the list of uncapped obligations in Section 11.3. Additionally, negotiate a carve-out from the consequential damages exclusion (Section 11.1) for regulatory fines and data breach response costs to the extent they are covered by Baivin's cyber insurance.

---

## PRIORITY SUMMARY AND RECOMMENDED NEXT STEPS

| Priority | Issue | Action | Urgency |
|---|---|---|---|
| 1 | Exclusivity (Issue 1) | Send letter to Baivin demanding conforming amendment or negotiating session | Before Second Contract Year invoice is paid (April 1, 2026) |
| 2 | Data Protection Obligations definition (Issues 2, 12) | Demand restoration of original definition or negotiate super-cap | Before Second Contract Year invoice is paid |
| 3 | Severity 1 definition conflict (Issue 3) | Raise at next quarterly service review; seek amendment | Before next quarterly review |
| 4 | Renewal term and Non-Renewal Window (Issues 4, 5) | Calendar the window immediately; raise at renewal negotiation | Window opens ~December 17, 2027 |
| 5 | Roadmap Items (Issue 6) | Confirm delivery status; negotiate remedy if late | Immediate (items were due Sep 2025, Dec 2025, Mar 2026) |
| 6 | Sustainability Module classification (Issue 7) | Raise before Module Configuration Services begin | Before project plan is agreed (due ~March 29, 2026) |
| 7 | Insurance (Issues 8, 11) | Verify retroactive date at each renewal; request notice address update | Ongoing; next renewal April 1, 2027 |
| 8 | Fee indexation (Issue 10) | Verify CPI-U figures independently | Before paying Second Contract Year invoice |

---

## OPEN ITEMS REQUIRING CLIENT CONFIRMATION

1. **Roadmap Item delivery status:** Have the Supplier Portal Localization (due September 30, 2025), Footwear Last and Size-Run Management (due December 31, 2025), and Seasonal Carry-Over Workflow (due March 31, 2026) been delivered? If not, has Baivin given notice of delay under Side Letter Section 3.3?
2. **Amendment No. 1 negotiation history:** Was the change to the "Data Protection Obligations" definition (Amendment Section 2.1) discussed with Leikoth's team before execution? If it was raised and Leikoth agreed, that weakens any argument that it was an unintentional drafting error. If it was not discussed, there may be an argument for reformation or rectification.
3. **Side Letter negotiation history:** Was the expansion of the exclusivity from the Term Sheet's 24-month/North America/PLM-only scope to the current worldwide/all-functions/Term+2-years scope a deliberate trade-off for the pricing, or was it a drafting error? This goes to enforceability and to Leikoth's leverage in renegotiation.
4. **Current user counts:** How many Additional Users and Supplier Accounts were added during the First Contract Year? This affects the Second Contract Year invoice amount.
5. **Sustainability Module project plan:** Has the project plan required by Amendment Section 4.5 been agreed? If not, it is overdue (10 Business Days from March 15, 2026 = approximately March 29, 2026).