# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Fousert Solar Installations, LLC – Review of Laikoun Solar Software Licensing Arrangement

---

## Summary

I have reviewed all eight documents in the matter folder: the Software License Agreement (the "Agreement"), Order Form No. LSS-2026-0117 (the "Order Form"), Statement of Work No. 1 (the "SOW"), Amendment No. 1, the Side Letter dated March 2, 2026 (the "Side Letter"), Laikoun's Notice of Assignment dated November 3, 2026 (the "Assignment Notice"), the Mutual NDA dated January 14, 2026 (the "NDA"), and the Certificate of Insurance dated November 12, 2026 (the "COI"). Below are the issues I identified, organized by severity.

---

## Issue 1 – Exclusivity Clause Combined with Solmerra Merger Creates Severe Competitive Lock-In

**Where:** Agreement § 3.5 (Exclusivity); Agreement § 1.4 (definition of "Competing Product"); Assignment Notice § 1.2 (About Solmerra); Order Form § 5.1 (Exclusive Use Scope).

**The problem:** Section 3.5 prohibits Fousert, during the Term and for 24 months thereafter, from "directly or indirectly, us[ing], licens[ing], subscrib[ing to], evaluat[ing], pilot[ing] or develop[ing], or engag[ing] any third party to develop, any Competing Product in the Territory." "Competing Product" is defined in § 1.4 as "any software, platform, application or service, whether hosted, installed or provided as a managed service, that provides any functionality offered by Licensor **or any of its Affiliates** in any product or service, **now or in the future**." "Territory" is the United States and Canada (§ 1.19).

The Assignment Notice (§ 1.2) discloses that Solmerra Holdings' subsidiaries include **Solmerra Home Energy, LLC**, a residential solar and battery storage installer operating in **New Jersey, Pennsylvania, Delaware, Maryland and New York** – directly overlapping Fousert's service area. After the Assignment Effective Date (expected January 1, 2027), Solmerra Digital becomes "Licensor," and Solmerra Home Energy becomes an "Affiliate" of Licensor (both under common control of Solmerra Holdings, per the § 1.1 definition of "Affiliate").

The practical effect: if Solmerra Home Energy uses or develops any software with even a single function overlapping the Platform (design, shade analysis, proposal generation, permit automation, or anything else it builds "in the future"), Fousert is prohibited from using, evaluating, or even engaging a third party to develop that software. The "now or in the future" language means Solmerra's product roadmap – which Fousert has no contractual right to approve – can unilaterally expand the scope of Fousert's restriction.

**Compounding factor – Order of Precedence:** Order Form § 5.1 states that "the exclusive use scope applicable to Customer under this Order Form is solar PV design and shade-analysis software in Delaware, Maryland and New Jersey." This appears to narrow the exclusivity to a specific category and geography. However, Agreement § 2.3 provides that in the event of a conflict, the Agreement governs over Order Forms. Because § 3.5 uses the broader "Competing Product" definition and "Territory" (US and Canada), there is a genuine conflict, and the Agreement's broader restriction likely controls. Fousert should not assume the Order Form's narrower language limits its obligation.

**Why it matters:** Fousert is a residential solar installer. If its former vendor's parent company now operates a competing installer in the same three-state market, and Fousert is contractually barred from using or evaluating any competing technology for the Term plus 24 months, Fousert's operational flexibility is severely constrained at the worst possible time.

**Recommended fix:**
- Before the non-renewal deadline (see Issue 3), Fousert should negotiate with Solmerra Digital (or Laikoun pre-closing) to (a) narrow "Competing Product" to exclude products or services offered by Solmerra Home Energy in its capacity as an installer (i.e., limit it to software products offered to other installers), and/or (b) conform § 3.5 to the narrower scope stated in Order Form § 5.1, and/or (c) obtain a termination right if the assignment results in Licensor's parent operating a direct competitor in Fousert's service territory.
- If negotiation fails, Fousert should seriously consider non-renewal at the end of the Initial Subscription Term to avoid locking into a 36-month Renewal Term under these conditions.

**Cannot resolve from documents alone:** Whether Solmerra Home Energy currently uses or has developed any software that would qualify as a "Competing Product" under the § 1.4 definition. Fousert should request this information as part of the transition process.

---

## Issue 2 – Amendment No. 1 Removes Data Security Breach from Liability Cap Exclusions

**Where:** Amendment No. 1 § 3.1 (replacing Agreement § 11.3); Agreement § 11.1 (liability cap); Agreement § 7.7 (Security Incident reimbursement); Agreement § 1.6 (Customer Data definition).

**The problem:** The original Agreement § 11.3 excluded three categories from the 12-month-fee liability cap: (a) breach of § 7 (Data Security), (b) breach of § 8 (Confidentiality), and (c) gross negligence, fraud, or willful misconduct. Amendment No. 1 § 3.1 deleted and replaced § 11.3 to exclude only (a) breach of § 8 (Confidentiality) and (b) gross negligence, fraud, or willful misconduct. **Breach of the Data Security provisions (§ 7) is now subject to the cap.**

Customer Data (§ 1.6) includes Homeowner names, addresses, contact details, utility account numbers, consumption histories, site photographs, roof and aerial imagery, electrical panel information, and financing pre-qualification inputs. A Security Incident involving this data could trigger:
- Legally required notification to affected Homeowners and regulators
- Credit monitoring for up to 24 months (per § 7.7)
- Call-center support
- Regulatory fines (e.g., under state data breach laws)
- Third-party claims by affected Homeowners

Section 7.7 obligates Licensor to reimburse these costs "to the extent the Security Incident results from Licensor's breach of this Section 7." But because breach of § 7 is now capped at 12 months of fees, Fousert's maximum recovery for a data breach caused by Licensor's security failure is approximately $147,000 (estimated: $24,000 base + ~$100,800 platform fees at 2,400 projects/year × $42 + $22,200 Permit Automation module fees). This is almost certainly far below the cost of a meaningful breach involving thousands of Homeowners' personal and financial data.

**Why it matters:** This is a material adverse change in risk allocation that Fousert agreed to in September 2026, likely in exchange for the Permit Automation module. The risk is now concentrated on Fousert, which bears the downstream regulatory and consumer-protection exposure as the data controller.

**Recommended fix:**
- Negotiate to restore breach of § 7 to the § 11.3 exclusions, or at minimum raise the cap for data security breaches to a multiple of fees (e.g., 3× or 5×) or a fixed dollar amount aligned with Licensor's cyber insurance limit ($5,000,000 per the COI).
- If Solmerra Digital is unwilling to restore the exclusion, Fousert should consider whether its own cyber insurance (if any) covers third-party processor failures, and whether the gap is insurable.
- As a fallback, ensure that Fousert's Homeowner-facing agreements and privacy notices do not create direct regulatory exposure that exceeds the capped recovery.

**Cannot resolve from documents alone:** Whether Fousert carries its own cyber or technology liability insurance that would cover a gap created by the capped recovery. The COI in the folder is Laikoun's, not Fousert's.

---

## Issue 3 – 36-Month Auto-Renewal with 90-Day Non-Renewal Deadline Coincides with Assignment

**Where:** Order Form § 4.1 (Initial Subscription Term: 12 months from April 1, 2026); Order Form § 4.2 (auto-renewal for successive 36-month terms); Order Form § 4.3 (non-renewal notice at least 90 days before end of term); Assignment Notice § 2.2 (Assignment Effective Date: first day of calendar month following Closing, expected January 1, 2027).

**The problem:** The Initial Subscription Term ends March 31, 2027. To avoid auto-renewal into a 36-month commitment, Fousert must provide written notice of non-renewal at least 90 days before that date – i.e., by approximately **January 1, 2027**. The Assignment Effective Date is also expected to be **January 1, 2027**. Fousert is therefore making its most consequential commercial decision (renew for 3 years or exit) on the same day its counterparty changes from Laikoun to Solmerra Digital – a company whose parent operates a direct competitor in Fousert's market.

If Fousert misses the deadline by even a day, it is locked in for 36 months (through approximately March 31, 2030), during which the exclusivity in § 3.5 continues to apply against the expanded Solmerra family of companies.

**Why it matters:** The timing creates a significant practical risk that Fousert will inadvertently renew before it has fully assessed the competitive implications of the Solmerra merger.

**Recommended fix:**
- **Calendar the non-renewal deadline immediately.** The notice must be sent by January 1, 2027 (90 days before March 31, 2027). Given that the Assignment Effective Date is the same day, Fousert should send the non-renewal notice (or a hold-harmless / reservation-of-rights letter) well before January 1, 2027, directed to both Laikoun and Solmerra Digital, to ensure it is not lost in the transition.
- If Fousert wishes to renew, it should use the negotiation leverage of the renewal decision to address Issues 1 and 2 above.
- The notice must comply with Agreement § 16.5 (written, delivered personally, by overnight courier, or by email with confirming hard copy within 2 business days).

---

## Issue 4 – Side Letter Installation Claims Indemnity Is Uncapped

**Where:** Side Letter § 2.2 (Indemnity); § 2.3 (Installation Claims – scope); § 2.4 (Characterization as Section 10 obligation); Agreement § 11.4 (Section 10 amounts excluded from liability cap); Agreement § 11.1 (12-month fee cap).

**The problem:** Side Letter § 2.2 requires Fousert to defend and indemnify Laikoun (and its Affiliates, officers, directors, and employees) against any "Installation Claim" – defined in § 2.3 as any claim by a Homeowner, subcontractor, or Utility arising out of Installation Work, including property damage, electrical faults, fires, bodily injury, permit failures, code violations, utility equipment damage, subcontractor nonpayment, and workmanship claims.

Critically, § 2.4 states that this obligation "shall constitute an indemnification obligation under Section 10 of the Agreement as if set out in Section 10 in full." Agreement § 11.4 provides that the liability cap and consequential damages exclusion "shall not apply to amounts payable under Section 10." **Fousert's indemnity to Laikoun/Solmerra for Installation Claims is therefore uncapped.**

The consideration for this obligation is the $15,000 First-Year Credit (Side Letter § 2.1) and the reference customer accommodations in § 4. A $15,000 credit in exchange for an uncapped indemnity covering fires, bodily injury, and property damage claims is a severely lopsided risk transfer.

**Why it matters:** A single serious installation incident (e.g., a roof fire causing bodily injury) could generate a multi-million-dollar claim. Fousert would be contractually obligated to defend and indemnify Solmerra Digital (the new Licensor) for that claim, with no cap. After the assignment, this means Fousert is indemnifying a subsidiary of a company whose parent is Fousert's direct competitor.

**Recommended fix:**
- Negotiate to cap the Installation Claims indemnity at a stated dollar amount (e.g., aligned with Fousert's CGL insurance limits) or to exclude it from the "Section 10" characterization so that the § 11.1 cap applies.
- At minimum, confirm that Fousert's CGL and umbrella policies provide adequate coverage for the types of claims enumerated in § 2.3, and that the policies name Laikoun/Solmerra Digital as additional insureds (the current COI shows Fousert is certificate holder only, not additional insured – but that is Laikoun's COI, not Fousert's).
- If Fousert is unwilling to renegotiate, it should ensure its insurance program is sized to absorb an uncapped indemnity exposure and that its Homeowner contracts and subcontractor agreements flow down appropriate liability protections.

**Cannot resolve from documents alone:** The terms and limits of Fousert's own insurance program. Side Letter § 2.7 requires Fousert to provide certificates to Laikoun, but Fousert's COI is not in the folder.

---

## Issue 5 – Side Letter Is Not Contemplated by the Order of Precedence

**Where:** Agreement § 2.3 (Order of Precedence: "amendments, then the Agreement, then Order Forms, then Statements of Work"); Agreement § 1.2 (definition of "Agreement" includes "all Order Forms, Statements of Work and amendments"); Side Letter § 9.1 ("This Side Letter is entered into under the Agreement and supplements it").

**The problem:** The Side Letter is not an "amendment" (it does not modify the Agreement's text), not an "Order Form," and not a "Statement of Work." It is not included in the § 1.2 definition of "Agreement." Yet it imposes obligations (the uncapped indemnity, the reference customer commitments, the Product Advisory Council) that interact with the Agreement's liability framework. If a conflict arises between the Side Letter and the Agreement (e.g., the Side Letter's characterization of the indemnity as a "Section 10" obligation vs. the Agreement's actual Section 10 structure), the § 2.3 order of precedence does not resolve it because the Side Letter is not in the hierarchy.

**Why it matters:** In a dispute, Laikoun/Solmerra could argue the Side Letter is a separate contract not governed by the Agreement's precedence rules, or conversely that it is subsumed by the Agreement and subject to its limitations. The ambiguity cuts both ways but creates litigation risk.

**Recommended fix:**
- Execute a clarifying amendment that (a) adds the Side Letter to the § 1.2 definition of "Agreement" and (b) inserts it into the § 2.3 order of precedence (likely after amendments but before the Agreement, given its status as a negotiated supplement).
- Alternatively, fold the Side Letter's operative terms into a formal amendment to the Agreement.

---

## Issue 6 – Insurance Continuity Gap After Assignment

**Where:** Assignment Notice § 7.1 (Laikoun's coverage through Closing Date); § 7.2 (Solmerra Digital to provide certificates within 30 days after Assignment Effective Date); COI § 4 (policies expire July 1, 2027); COI Additional Remarks F.1 (coverage following merger/change in control); Agreement § 14.1 (Licensor insurance requirements); Agreement § 14.2 (certificates upon request; 30 days' notice of cancellation).

**The problem:** The current COI evidences Laikoun's policies incepting July 1, 2026 and expiring July 1, 2027. After the Assignment Effective Date (expected January 1, 2027), Solmerra Digital becomes Licensor and must independently satisfy § 14.1. The Assignment Notice (§ 7.2) commits Solmerra Digital to provide certificates "within thirty (30) days after the Assignment Effective Date" – i.e., by approximately February 1, 2027.

Between the Assignment Effective Date and delivery of Solmerra Digital's certificates, there is a period in which Fousert has no documentary evidence that the new Licensor maintains the required $5M cyber, $1M/$2M CGL, and $5M umbrella coverage. Additionally:
- The cyber policy is **claims-made** (COI § 9.1). If Solmerra Digital does not maintain a claims-made policy with a retroactive date no later than the Assignment Effective Date, there could be a coverage gap for claims arising from acts occurring before Solmerra Digital's policy inception but first made after it.
- COI Additional Remarks F.1 states that Laikoun's policies contain provisions for coverage following a change in control, but those provisions govern Laikoun's policies – not Solmerra Digital's.

**Why it matters:** If a Security Incident or service failure occurs in the first months after the assignment and Solmerra Digital's insurance is inadequate, lapsed, or has a retroactive date gap, Fousert's ability to recover (already limited by the cap in Issue 2) could be further impaired.

**Recommended fix:**
- Request Solmerra Digital's COI immediately upon the Assignment Effective Date (do not wait the full 30 days). Verify that (a) all § 14.1 coverages are in place, (b) the cyber policy's retroactive date is no later than July 1, 2019 (matching Laikoun's current retroactive date per COI § 9.5) or no later than the Assignment Effective Date, and (c) insurers meet the A- VII rating requirement.
- Confirm in writing that Solmerra Digital has elected (or will elect) an extended reporting period under Laikoun's existing claims-made policy to cover any gap.
- If Solmerra Digital fails to provide adequate coverage within 30 days, this constitutes a breach of § 14.1, giving Fousert a termination right under § 13.3 (material breach, 30-day cure).

---

## Issue 7 – NDA Not Addressed in Assignment Notice

**Where:** Assignment Notice § 2.3 (enumeration of assigned documents: Agreement, Order Form, SOW, Side Letter, Amendment No. 1); NDA § 12.5 (assignment to successor); NDA § 10.1 (term: one year from January 14, 2026).

**The problem:** The NDA is not listed among the documents assigned in the Assignment Notice. The NDA's term is one year from January 14, 2026, expiring January 14, 2027. Its confidentiality obligations survive for three years thereafter (§ 10.2), i.e., until January 14, 2030. The NDA was entered into for the "Purpose" of evaluating the commercial relationship, and information exchanged under it (product roadmaps, security documentation, Fousert's installation volumes, pricing practices, workflows) remains protected.

The NDA § 12.5 permits assignment to "a successor to all or substantially all of its business or assets to which this NDA relates," provided the successor agrees in writing to be bound. The Assignment Notice is silent on the NDA. It is unclear whether (a) Solmerra Digital has agreed in writing to be bound by the NDA, or (b) Laikoun intends to assign the NDA to Solmerra Digital.

**Why it matters:** If the NDA is not validly assigned, Laikoun (now a subsidiary of Solmerra Holdings) retains the right to enforce confidentiality against Fousert for information disclosed during the evaluation period. Conversely, Fousert's obligations to protect Laikoun's Confidential Information under the NDA continue, but Fousert's remedy for a breach by Laikoun/Solmerra may be uncertain if the NDA is not assigned. More practically, Fousert should confirm that the NDA's protections for Fousert's own Confidential Information (installation volumes, pricing, workflows – see NDA § 1.2(b)) are enforceable against Solmerra Digital, which now has access to the Platform and Fousert's operational data.

**Recommended fix:**
- Request written confirmation from Laikoun/Solmerra Digital that the NDA is assigned to Solmerra Digital and that Solmerra Digital agrees in writing to be bound, as required by NDA § 12.5.
- Confirm that Solmerra Digital's access to Fousert's data under the Agreement is governed by the Agreement's § 8 (Confidentiality) and § 7 (Data Security), which are broader and more protective than the NDA, and that the NDA does not create any gap.

---

## Issue 8 – Portal Credentials Stored by Licensor; Data Security Breach Now Capped

**Where:** Amendment No. 1 § 2.1 (definition of "Portal Credentials" – § 1.26); Amendment No. 1 § 4.3 (new Agreement § 7.11 – encrypted vault, access restrictions, logging); Amendment No. 1 § 3.1 (removal of § 7 breach from cap exclusions); Agreement § 5.6 (new – Customer authorizes Licensor to use Portal Credentials to transmit Permit Packages).

**The problem:** Portal Credentials are AHJ-issued usernames, passwords, tokens, and license numbers that allow electronic submission of permit applications. Amendment No. 1 § 7.11 requires Licensor to store them in an encrypted credential vault, restrict access, and log each use. However, because Amendment No. 1 § 3.1 removed breach of § 7 from the liability cap exclusions, if Portal Credentials are compromised (through a security breach at Licensor, a subprocessor, or an insider), and the credentials are used to submit fraudulent or erroneous permit applications, Fousert's recovery from Licensor is capped at 12 months of fees.

Fousert bears the downstream regulatory and reputational risk: AHJs may revoke Fousert's portal access, flag Fousert's contractor license, or impose penalties for erroneous submissions made using Fousert's credentials.

**Why it matters:** Portal Credentials are functionally equivalent to Fousert's government-issued identity for permitting purposes. A compromise could disrupt Fousert's entire permitting workflow across all supported AHJs (see Amendment No. 1, Exhibit A, Part 2 – dozens of jurisdictions).

**Recommended fix:**
- In connection with the negotiation recommended in Issue 2, specifically address Portal Credentials: require that breach of § 7.11 (Portal Credentials) be excluded from the cap, or that the cap for such breaches be set at a higher threshold.
- Operationally, Fousert should (a) monitor the credential access log in the administrative dashboard (permitted by § 7.11) on a regular basis, (b) rotate Portal Credentials periodically, and (c) ensure its AHJ relationships include a process for rapid credential revocation and reissuance.
- Confirm that the cyber insurance (COI § 9.4, "Network Security Liability" and "Privacy Liability" insuring agreements) would respond to a Portal Credentials compromise, and that the $50,000 retention (COI § 9.3) is the only out-of-pocket exposure.

---

## Issue 9 – Product Advisory Council Participation Constitutes Uncompensated Feedback

**Where:** Side Letter § 5.1–5.4 (Product Advisory Council); Agreement § 9.4 (Feedback); Side Letter § 5.3 (information exchanged is Licensor's Confidential Information; suggestions are "Feedback").

**The problem:** Side Letter § 5.3 provides that "Suggestions made by Customer's representative are Feedback under Section 9.4 of the Agreement." Agreement § 9.4 states that Licensor "may use the Feedback without restriction or obligation to Customer." Fousert's Director of Design Operations (Thomas Achebe) is the designated representative and attends quarterly meetings.

This means that any workflow insight, feature request, configuration idea, or competitive intelligence Fousert shares at these meetings becomes freely usable by Licensor (now Solmerra Digital, whose parent includes a direct competitor). Fousert receives no compensation, no IP assignment, no exclusivity, and no restriction on how the Feedback is used – including potentially to benefit Solmerra Home Energy.

Additionally, § 5.3 provides that product roadmaps and prototypes shared at these meetings are Licensor's Confidential Information, creating an asymmetry: Fousert's disclosures are freely usable, while Licensor's disclosures are restricted.

**Why it matters:** In the post-merger environment, this is particularly dangerous. Information Fousert shares about its design workflows, permitting strategies, or customer pain points could be used to improve Solmerra Home Energy's competing operations.

**Recommended fix:**
- If Fousert continues to participate, negotiate a bilateral feedback provision: Fousert's suggestions are usable by Licensor only for the Platform and not for the benefit of Licensor's Affiliate installers (i.e., not Solmerra Home Energy).
- Alternatively, Fousert may simply decline to continue participation. Side Letter § 5.4 states that participation "does not obligate Customer to purchase any additional module or service," and § 5.1 allows Fousert to replace its representative on written notice. Fousert could replace its representative with a less senior individual or provide minimal input.
- Brief Thomas Achebe (and any replacement) on the confidentiality and Feedback implications before the next council meeting (scheduled January 2027 per Assignment Notice § 3.4).

---

## Issue 10 – Reference Customer Obligations Create Ongoing Marketing Entanglement

**Where:** Side Letter § 4.1 (consent to identification on website and sales materials); § 4.2 (case study); § 4.3 (up to 6 reference calls); § 4.4 (no endorsement of results).

**The problem:** Fousert has consented to being identified by name and logo on Licensor's website and in sales materials during the Term (§ 4.1). Fousert may withdraw consent on 30 days' notice, but Licensor must then remove Fousert's name from the website "within that period" and from "newly printed materials after that period" – existing printed materials can retain Fousert's name indefinitely.

During the First Subscription Year (ending March 31, 2027), Fousert must make a knowledgeable manager available for up to 6 reference calls with prospective customers (§ 4.3). While Fousert can exclude "direct competitors," post-merger it is unclear whether Solmerra's other installer customers (if any) would qualify. More importantly, reference calls with Solmerra's prospective software customers could reveal Fousert's operational details to entities affiliated with its new competitor.

**Why it matters:** In the post-merger context, being a "reference customer" for Solmerra Digital's platform means Fousert is publicly associated with a company whose parent competes against it. This could confuse Fousert's Homeowner customers and undermine its independent brand.

**Recommended fix:**
- Exercise the withdrawal right in § 4.1 effective immediately upon the public announcement of the merger (expected ~November 10, 2026) or the Assignment Effective Date, whichever is earlier. Send written notice to both Laikoun and Solmerra Digital.
- Decline any reference calls scheduled after the Assignment Effective Date.
- If the case study (§ 4.2) has not yet been published, withhold approval.

---

## Issue 11 – Fee Escalation on 36-Month Renewal Terms

**Where:** Order Form § 3.5 (Fee Adjustments on Renewal: up to 5% increase per renewal with 120 days' notice); Order Form § 4.2 (36-month Renewal Terms).

**The problem:** If Fousert renews (or is locked into renewal by missing the non-renewal deadline), the 36-month Renewal Term is subject to fee increases of up to 5% per renewal. While fees are "fixed for the Initial Subscription Term" (§ 3.5), the structure permits a 5% increase at the start of each successive Renewal Term. Over multiple 36-month cycles, this compounds. Additionally, the Permit Automation module fee ($1,850/month) and submission fees ($18/submission over 100/month) are also subject to the 5% cap on renewal (Amendment No. 1 § 6.3).

**Why it matters:** At Fousert's current volume (~2,400 projects/year), annual fees are approximately $147,000. A 5% increase adds ~$7,350/year. Over three 36-month renewal cycles (10.5 years), cumulative increases could add substantially to costs. More importantly, the 5% cap is a maximum, not a guarantee of increase – but it removes Fousert's ability to negotiate pricing at renewal.

**Recommended fix:**
- If Fousert intends to renew, negotiate a fixed-price commitment for the full 36-month Renewal Term as a condition of renewal.
- Alternatively, negotiate a lower cap (e.g., 3%) or tie increases to a published index.
- If Fousert does not intend to renew, this issue is moot (see Issue 3).

---

## Issue 12 – Confidentiality Obligation on Merger Information

**Where:** Assignment Notice § 10.1 (Merger details are Laikoun's Confidential Information under Agreement § 8 until public announcement); Agreement § 8.6 (confidentiality obligations survive for 3 years post-termination).

**The problem:** Until the public announcement (expected ~November 10, 2026), Fousert is obligated to treat the existence and terms of the merger as Laikoun's Confidential Information. Fousert may share this only with its "Representatives" who need to know (Attorneys, accountants, financial advisors per § 8.3). After the announcement, the fact of the merger is public, but "the other contents of this letter, including the integration plans described in Sections 2 through 9, will remain Confidential Information to the extent they are not publicly disclosed" (§ 10.2).

**Why it matters:** Fousert's management team, board (if any), and key employees who need to plan for the transition (e.g., IT for SSO, finance for vendor onboarding) may exceed the narrow circle of "Representatives" permitted under § 8.3. Careless internal dissemination could constitute a breach.

**Recommended fix:**
- Limit internal distribution of the Assignment Notice to Margaret Fousert, Thomas Achebe, the IT Administrator, and outside counsel.
- After the public announcement, confirm in writing with Solmerra Digital which specific integration details remain confidential and which are now public.
- Ensure that Fousert's employees who access the Platform are aware that the underlying contractual relationship is now with Solmerra Digital, without disclosing non-public integration details.

---

## Issue 13 – Storage Cap with No Guaranteed Expansion

**Where:** Order Form § 6.4 (5 TB storage; if exceeded, "the parties shall discuss in good faith either archiving older records or purchasing additional storage at Licensor's then-current list price").

**The problem:** The 5 TB storage allocation covers site imagery, survey photographs, and design files in the Production Tenant. Amendment No. 1 § 6.5 adds that Permit Packages count toward this allocation (except AHJ-issued documents). At Fousert's volume of ~2,400 installations/year, each with aerial imagery, LiDAR data, roof photographs, electrical panel captures, and now full permit packages (plan sets, diagrams, spec sheets), 5 TB could be exhausted within 1–2 years.

The remedy for exceeding the cap is only a "good faith discussion" – there is no obligation on Licensor to provide additional storage, no agreed pricing, and no service-level commitment for what happens if storage is full (e.g., can new projects still be created? are uploads blocked?).

**Why it matters:** If storage is exhausted and Licensor is uncooperative, Fousert could be unable to create new designs or submit new permit packages, effectively losing access to core Platform functionality while still paying fees.

**Recommended fix:**
- Request that Licensor/Solmerra Digital confirm in writing what happens operationally when the 5 TB limit is reached (e.g., is there a hard stop or a soft warning?).
- Negotiate a pre-agreed overage rate for additional storage to avoid being held hostage by "then-current list price."
- Implement an internal data archiving policy: regularly export completed projects (per Order Form § 9.4, Fousert can export at any time) to local or third-party storage to free up Platform capacity.

---

## Issue 14 – COI Shows Fousert Is Certificate Holder Only, Not Additional Insured

**Where:** COI § 11.1 ("The Certificate Holder is named on this certificate as certificate holder only. Nothing on this certificate names the Certificate Holder as an additional insured or loss payee under any policy listed in Section 4."); Agreement § 14.1 (requires Licensor to maintain insurance but does not require Fousert to be named as additional insured).

**The problem:** Fousert cannot make a direct claim under Laikoun's (or Solmerra Digital's) insurance policies. If Laikoun/Solmerra is negligent and causes a loss to Fousert, Fousert must pursue a contractual claim and then rely on Laikoun/Solmerra to tender the claim to its insurer. If Laikoun/Solmerna is insolvent or its insurer denies coverage, Fousert has no direct right to the insurance proceeds.

**Why it matters:** This is standard in SaaS agreements and the risk is mitigated by the contractual indemnity and the insurance requirement. However, in the context of the capped data security liability (Issue 2) and the pending change of control, the absence of additional insured status means Fousert has no direct recourse to the insurance tower if Solmerra Digital disputes a claim.

**Recommended fix:**
- This is a lower-priority item given the contractual framework, but if Fousert is negotiating any amendment in connection with the assignment (per Issues 1–3), it could request to be named as an additional insured under the CGL and cyber policies. The COI shows that the CGL policy already includes blanket additional insured endorsements (COI § 5.6(d), CG 20 10 and CG 20 37) "where required by written contract executed prior to loss" – so if the Agreement required it, the endorsement would likely be in place. The current Agreement does not require it.
- At minimum, ensure that the cyber policy's contractual liability provision (COI § 9.7) adequately covers Fousert's claims under § 7.7 (Security Incident reimbursement).

---

## Issue 15 – Laikoun's Letter Requests Acknowledgment by November 17, 2026

**Where:** Assignment Notice § 11.1 (requests countersignature by November 17, 2026; "Customer's acknowledgment confirms receipt only").

**The problem:** The letter requests that Fousert acknowledge receipt by a specific date. While the letter correctly states that no consent is required under § 15.3, the request for a dated acknowledgment could create ambiguity about whether Fousert's silence (if it does not acknowledge) constitutes acceptance or waiver of any right to object.

**Why it matters:** Low risk, but Fousert should be deliberate in its response.

**Recommended fix:**
- If Fousert wishes to acknowledge, do so with a cover letter that states: "Fousert acknowledges receipt of the Notice of Assignment dated November 3, 2026. This acknowledgment is for record-keeping purposes only and does not constitute consent to, waiver of, or modification of any term of the Agreement. Fousert reserves all rights and remedies available to it under the Agreement and at law."
- If Fousert has not yet decided on its renewal strategy (Issue 3), it may prefer to acknowledge receipt without further comment and address substantive issues separately.

---

## Issue 16 – SOW Hypercare Period and Go-Live Timing (Historical – Confirm Completion)

**Where:** SOW § 1.5 (Hypercare: 20 business days after Go-Live); SOW Exhibit B (Target Go-Live: April 30, 2026; Hypercare: May 1–29, 2026; Closure Report: by June 5, 2026); SOW § 4.2 (Milestone M4: $16,000 upon acceptance of D-9 and completion of Hypercare); SOW § 11.1 (warranty period extends 30 days after end of Hypercare for configuration defects).

**The problem:** Based on the schedule, the Hypercare Period ended approximately May 29, 2026, and the 30-day warranty window for configuration defects closed approximately June 29, 2026. I cannot confirm from the documents whether Go-Live actually occurred on schedule, whether the Closure Report was delivered, or whether Milestone M4 was invoiced and paid.

**Why it matters:** If there are unresolved configuration defects from implementation, the warranty window may have closed. Fousert should confirm that all deliverables were accepted and that no open items from the Closure Report remain.

**Recommended fix:**
- Confirm internally whether Go-Live occurred on or near April 30, 2026, whether the Closure Report was received, and whether any configuration defects were identified during or after Hypercare.
- If any defects were identified but not cured within the warranty period, assess whether they constitute a material breach giving rise to a termination right under § 13.3 (though the 30-day cure period would likely have expired by now).
- Verify that all four Milestone invoices were paid and that no disputed amounts remain open.

**Cannot resolve from documents alone:** The actual Go-Live date, whether the Closure Report was delivered, and the status of any open defects.

---

## Issue 17 – First-Year Credit: Confirm Full Application

**Where:** Side Letter § 3.1 (12 monthly installments of $1,250, beginning with the May 1, 2026 invoice for April 2026); § 3.3 (invoice must show gross fees, installment applied, and net amount; remaining balance shown in monthly usage summary); Assignment Notice § 5.3 (credit continues through end of First Subscription Year regardless of whether Laikoun or Solmerra Digital issues the invoice).

**The problem:** The First-Year Credit ($15,000 total) should be fully applied by the March 2027 invoice. Fousert should verify that all 12 installments were actually applied and that the invoices and monthly usage summaries reflect the correct remaining balance. If the Subscription Term renews (i.e., Fousert does not give non-renewal notice), any unapplied balance after March 2027 would be applied against the April 1, 2027 Base Subscription Fee invoice (§ 3.2).

**Why it matters:** A $15,000 credit is material. If installments were missed or misapplied during the transition to Solmerra Digital invoicing (first Solmerra Digital invoice expected ~February 1, 2027 per Assignment Notice § 9.1), Fousert could lose the benefit.

**Recommended fix:**
- Reconcile all monthly invoices from April 2026 through the present against the expected $1,250/month credit application.
- Confirm with the billing contact (ap@fousertsolar.com) that the most recent invoice (January 2027, if issued by Solmerra Digital) correctly applies the credit.
- If any installment was missed, send a written dispute under Agreement § 4.6 before the invoice due date.

---

## Items Flagged as Unresolvable from the Documents Alone

| # | Item | Why it cannot be resolved |
|---|---|---|
| A | Whether Solmerra Home Energy currently uses or has developed software that qualifies as a "Competing Product" under § 1.4 | Requires information about Solmerra Home Energy's technology stack, which is not in the folder |
| B | Fousert's own insurance program (CGL, umbrella, cyber) and whether it covers the uncapped indemnity in Issue 4 | Fousert's COI is not in the folder |
| C | Actual Go-Live date, Closure Report delivery, and status of any implementation defects (Issue 16) | No post-implementation correspondence in the folder |
| D | Whether all 12 First-Year Credit installments were correctly applied (Issue 17) | No invoices in the folder |
| E | Whether Fousert has provided the tax exemption certificate referenced in Order Form § 7.5 | The Order Form states Fousert "has not provided" one as of March 2, 2026, but no later document confirms a change |
| F | The current status of the HSR waiting period and whether the merger has actually closed | The Assignment Notice (November 3, 2026) states closing is "expected" on or about December 15, 2026; no confirmation document is in the folder |
| G | Whether Solmerra Digital has agreed in writing to be bound by the NDA (Issue 7) | No such agreement is in the folder |

---

## Priority Action Items

1. **Immediately:** Calendar the non-renewal deadline (~January 1, 2027) and begin internal decision-making on whether to renew or exit (Issue 3).
2. **Before January 1, 2027:** Send a reservation-of-rights letter to both Laikoun and Solmerra Digital acknowledging the assignment notice while preserving all rights (Issue 15).
3. **Before January 1, 2027:** Withdraw reference customer consent (Issue 10) and brief Thomas Achebe on Feedback implications (Issue 9).
4. **Upon Assignment Effective Date:** Request Solmerra Digital's COI and verify coverage (Issue 6); request written confirmation of NDA assignment (Issue 7).
5. **Within 30 days of Assignment Effective Date:** Open negotiation with Solmerra Digital on exclusivity scope (Issue 1), data security cap (Issue 2), and indemnity cap (Issue 4), using the renewal decision as leverage.
6. **Ongoing:** Reconcile First-Year Credit application (Issue 17); monitor storage usage against 5 TB cap (Issue 13); monitor Portal Credentials access log (Issue 8).