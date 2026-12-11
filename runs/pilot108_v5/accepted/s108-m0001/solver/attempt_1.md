# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Fousert Solar Installations, LLC – Review of Laikoun Solar Software Licensing Arrangement

---

## Summary

I have reviewed all eight documents in the matter folder: the Software License Agreement (March 2, 2026), Order Form No. LSS-2026-0117 (March 2, 2026), Statement of Work No. 1 (March 2, 2026), Amendment No. 1 (September 14, 2026), Side Letter (March 2, 2026), Laikoun's Notice of Assignment letter (November 3, 2026), the Mutual NDA (January 14, 2026), and the Certificate of Insurance (November 12, 2026). I identify twelve issues below, ordered roughly by materiality. Three items are flagged as requiring information not available in the folder.

---

## Issue 1 – Conflicting Definitions of "Project" Create Uncertain Fee Exposure

**Where:** Agreement § 1.14 vs. Order Form § 1.2; fee mechanics in Agreement § 4.2 and Order Form § 3.1.

**The problem.** The Agreement defines "Project" as "each solar site design file created in the Platform by or on behalf of Customer, including each design revision saved as a separate version" (Agreement § 1.14). The Order Form defines "Project" as "a residential solar installation for which Customer has executed a homeowner installation contract" (Order Form § 1.2). These are materially different: the Agreement's definition captures every design file and every revision from the moment a file is created in the Platform, while the Order Form's definition captures only closed deals.

The Platform Fee is $42 per Project (Order Form § 3.1). Fousert estimated approximately 2,400 installations per year (Order Form § 3.1), which at $42 would yield roughly $100,800 in annual Platform Fees. But if the Agreement's definition controls, the count includes all design files created during the sales process (including prospects who never sign) plus every saved revision. A typical residential solar sales cycle might generate 3–5 design iterations per prospect, and not every prospect converts. The actual "Project" count under the Agreement's definition could be 2–3× the number of closed installations.

**Why it matters.** Agreement § 2.2 provides that "capitalized terms that are defined in this Agreement have the meanings given to them in this Agreement when used in any Order Form." Agreement § 2.3 sets the order of precedence as: amendments > Agreement > Order Forms > SOWs. Both provisions point to the Agreement's broader definition controlling. Licensor determines the Project count "from the Platform's system records" (Agreement § 4.2), and Fousert's only recourse is a good-faith dispute under § 4.6. This creates a structural asymmetry: Licensor controls the counting mechanism and the definition that likely governs.

**Recommended fix.** Fousert should seek a clarifying amendment or side letter confirming that, for purposes of the Platform Fee in Order Form § 3.1, "Project" means a residential solar installation for which Customer has executed a homeowner installation contract, and that design revisions to the same site do not constitute separate Projects. If Licensor resists, Fousert should at minimum negotiate (a) a cap on the number of billable Projects per closed installation (e.g., one Project per executed contract regardless of revisions), and (b) a right to audit Licensor's Project count with supporting detail (strengthening the existing § 4.10 records obligation).

**Flag:** I cannot determine from the documents how Licensor has actually been counting Projects in the monthly invoices Fousert has received since April 2026. If Fousert can provide a sample of monthly invoices with the usage summary, we can assess whether the broader definition is being applied in practice.

---

## Issue 2 – Amendment No. 1 Removed Data Security Breach from Uncapped Liabilities

**Where:** Amendment No. 1 § 3.1 (replacing Agreement § 11.3).

**The problem.** Original Agreement § 11.3 excluded from the liability cap: (a) breach of Section 7 (Data Security); (b) breach of Section 8 (Confidentiality); and (c) gross negligence, fraud or willful misconduct. Amendment No. 1 § 3.1 deleted and replaced § 11.3 with a version that excludes only: (a) breach of Section 8 (Confidentiality); and (b) gross negligence, fraud or willful misconduct. Breach of Section 7 (Data Security) is no longer carved out of the cap.

**Why it matters.** The Platform processes highly sensitive Customer Data: Homeowner names, addresses, utility account numbers, consumption histories, site photographs, roof imagery, electrical panel information, and financing pre-qualification inputs (Agreement § 1.6). A Security Incident (defined in § 1.15) could trigger regulatory notification obligations, credit monitoring costs, class-action litigation, and reputational harm. Under the amended cap, Fousert's maximum recovery for a data security breach is limited to "fees paid or payable in the 12 months preceding the claim" (Agreement § 11.1). Based on the fee structure, that cap is approximately $147,000–$170,000 (Base Subscription $24,000 + Platform Fees ~$100,800 + Permit Automation $22,200 + any additional user fees). A single significant breach affecting thousands of homeowners could generate notification and remediation costs well in excess of that amount.

This change appears to have been a negotiating concession extracted in exchange for adding the Permit Automation module, but it materially shifts data-breach risk to Fousert.

**Recommended fix.** Fousert should seek to restore the original § 11.3(a) carve-out for Data Security breaches, or at minimum negotiate a super-cap (e.g., 2× or 3× the standard cap) for Section 7 breaches. If Licensor refuses, Fousert should consider whether its own cyber insurance (if any) covers third-party vendor failures, and whether the contractual reimbursement in § 7.7 (notification costs, credit monitoring, call-center support) provides adequate backstop. Note that § 7.7 reimbursement is itself subject to the cap unless it constitutes "gross negligence, fraud or willful misconduct."

---

## Issue 3 – Assignment to Solmerra Digital Creates Direct Competitive Conflict

**Where:** Laikoun Letter §§ 1.2, 2.1–2.5; Agreement §§ 1.1 (Affiliate), 3.5, 7.1, 7.2, 8.3(b); Order Form § 5.1.

**The problem.** Laikoun is being acquired by Solmerra Holdings, Inc. The assignment will transfer all of Laikoun's rights and obligations under the Agreement to Solmerra Digital, LLC (Laikoun Letter § 2.2). Critically, Solmerra Holdings' other subsidiary, Solmerra Home Energy, LLC, is "a residential solar and battery storage installer that operates in New Jersey, Pennsylvania, Delaware, Maryland and New York" (Laikoun Letter § 1.2) — Fousert's exact service territory (Order Form § 5.1: "Delaware, Maryland and New Jersey").

After the Assignment Effective Date (expected January 1, 2027), Fousert's Customer Data and Confidential Information will be held by an entity whose sister company competes head-to-head with Fousert for the same homeowners in the same three states.

**Why it matters.**

- **Customer Data:** Agreement § 7.1 prohibits Licensor from selling Customer Data or using it "to market to Homeowners," but § 7.2 permits Licensor to use "de-identified and aggregated data" to "develop benchmarks and statistics." In a market as small as Delaware (population ~1M, limited number of active residential installers), de-identified installation data (rooftop sizes, system configurations, production outputs, geographic clusters) could be commercially valuable to Solmerra Home Energy. The § 7.2 prohibition on re-identification may be difficult to enforce in practice.

- **Confidential Information:** Agreement § 8.3(b) permits disclosure to "Affiliates' employees, officers, directors, contractors... who need to know it." After the merger, Solmerra Home Energy is an Affiliate of Solmerra Digital (common control by Solmerra Holdings, per the definition in § 1.1). Fousert's sales pipelines, pricing practices, and homeowner lists (all Confidential Information under § 8.1) could potentially be shared with Solmerra Home Energy personnel under a "need to know" assertion.

- **No termination right:** Agreement § 15.3 permits Licensor to assign to an acquirer without Customer consent. There is no termination-for-assignment provision in § 13. Fousert is contractually locked in.

- **Exclusivity compounds the risk:** Fousert is prohibited from using any Competing Product during the Term and for 24 months after (Agreement § 3.5). If Fousert wanted to leave the platform because of the competitive conflict, it would face a 24-month post-termination exclusivity period during which it could not use any alternative design software.

**Recommended fix.** Fousert should:
1. Before the Assignment Effective Date, send a written request (under § 16.5) for Solmerra Digital to confirm in writing that (a) Customer Data will not be shared with or made accessible to Solmerra Home Energy or any other Solmerra Holdings subsidiary engaged in residential solar installation, and (b) Fousert's Confidential Information will not be disclosed to Solmerra Home Energy personnel.
2. Negotiate a data-use restriction or firewall provision as a condition of Fousert's acknowledgment of the assignment, or as a post-assignment amendment.
3. Evaluate whether the competitive conflict, combined with the exclusivity clause, gives Fousert a colorable argument for termination (e.g., frustration of purpose, or a claim that the assignment fundamentally alters the risk allocation the parties bargained for). This is a weaker position given the express permission in § 15.3, but it preserves leverage for negotiation.
4. Calendar the non-renewal notice deadline (see Issue 4) so Fousert is not locked into a 36-month renewal with a competitor's affiliate.

**Flag:** I do not have the Solmerra Merger Agreement or any information about whether Solmerra Home Energy currently uses Laikoun's Platform or any other design software. If Solmerra Home Energy is already a Laikoun customer, the competitive data risk is more acute.

---

## Issue 4 – 36-Month Auto-Renewal with 90-Day Notice Deadline

**Where:** Order Form §§ 4.1, 4.2, 4.3.

**The problem.** The Initial Subscription Term is 12 months (April 1, 2026 – March 31, 2027) (Order Form § 4.1). Thereafter, the subscription "automatically renew[s] for successive thirty-six (36) month renewal terms" unless either party gives written notice of non-renewal "at least ninety (90) days before the end of the then-current Initial Subscription Term or Renewal Term" (Order Form § 4.2).

**Why it matters.** To avoid the first 36-month renewal (which would run April 1, 2027 – March 31, 2030), Fousert must deliver non-renewal notice by approximately January 1, 2027 (90 days before March 31, 2027). This deadline falls just two days after the expected Assignment Effective Date (January 1, 2027). If Fousert misses the deadline — whether due to the transition confusion, the Laikoun letter's request for acknowledgment by November 17, 2026, or any other administrative lapse — it will be locked in for three years with Solmerra Digital, a competitor's affiliate.

Even if Fousert does not want to leave, the 36-month term is long for a SaaS platform. Combined with the exclusivity tail (24 months post-term, Agreement § 3.5), Fousert could be restricted from using competing software for up to 60 months (5 years) from the start of a renewal term.

**Recommended fix.**
1. **Immediately** calendar the non-renewal notice deadline (January 1, 2027) with multiple internal reminders. Even if Fousert intends to renew, it should preserve the option by giving notice and then negotiating a new Order Form on better terms.
2. If Fousert decides to stay, use the renewal negotiation to address Issues 2, 3, and 5 (restore data security carve-out, add competitive firewall, narrow exclusivity).
3. Seek to amend Order Form § 4.2 to reduce the renewal term from 36 months to 12 months, or to extend the non-renewal notice period from 90 to 120 days.

---

## Issue 5 – Exclusivity Clause Is Overly Broad and One-Sided

**Where:** Agreement §§ 1.4, 1.19, 3.5.

**The problem.** Section 3.5 prohibits Fousert, during the Term and for 24 months thereafter, from "directly or indirectly, use[ing], licens[ing], subscrib[ing to], evaluat[ing], pilot[ing] or develop[ing], or engag[ing] any third party to develop, any Competing Product in the Territory."

"Competing Product" is defined as "any software, platform, application or service, whether hosted, installed or provided as a managed service, that provides any functionality offered by Licensor or any of its Affiliates in any product or service, **now or in the future**" (§ 1.4). "Territory" is "the United States and Canada" (§ 1.19).

**Why it matters.**

- **"Now or in the future":** If Solmerra Digital (or any Solmerra Holdings Affiliate) launches a battery-storage design tool, a home-charging management app, or an EV infrastructure planning module tomorrow, Fousert is prohibited from using or evaluating any competitor's version of that functionality for 24 months after the Term ends. This is effectively an open-ended non-compete that expands whenever Licensor expands its product line.
- **"Any functionality":** The Platform has four (soon five) modules covering design, shade analysis, proposal generation, mobile survey, and permit automation. A "Competing Product" could be any software that does *any* one of these things. A generic CAD tool with a solar panel placement feature, or a proposal generator that includes a shade-analysis widget, could arguably be a Competing Product.
- **Territory is US and Canada:** Fousert operates only in DE, MD, and NJ. The exclusivity restriction, however, applies across the entire United States and Canada, preventing Fousert from using alternative software even if it expands into other states or if a parent entity or affiliate operates elsewhere.
- **One-sided:** There is no reciprocal restriction on Licensor. After the merger, Solmerra Digital can offer the Platform (or competing features) to Solmerra Home Energy's competitors, to utilities, to financing partners — anyone — without restriction.
- **24-month tail:** Even after Fousert pays for and transitions off the Platform, it cannot use competing software for two years. This is unusually long for a SaaS non-compete.

**Recommended fix.** Fousert should negotiate:
1. Narrow "Competing Product" to exclude the "now or in the future" language, or limit it to products that are "substantially similar" to the Subscribed Modules as of the Order Form Date.
2. Narrow "Territory" to Fousert's actual service area (DE, MD, NJ).
3. Reduce the post-term tail from 24 months to 12 months.
4. Add a carve-out for Fousert's internal development of non-software processes (e.g., manual spreadsheet-based design for a small number of sites during a transition).
5. Make the restriction mutual or at least add a provision that Licensor will not offer the Platform to Solmerra Home Energy's direct competitors in Fousert's service area without notice.

---

## Issue 6 – Installation Claims Indemnity Is Uncapped and Extremely Broad

**Where:** Side Letter §§ 1.2(b), 2.2, 2.3, 2.4, 2.7, 9.2(b); Agreement §§ 10.4, 10.5, 11.4.

**The problem.** Side Letter § 2.2 requires Fousert to "defend" and "indemnify and hold harmless" Laikoun (now Solmerra Digital) from any "Installation Claim." "Installation Claims" (§ 2.3) are any claim by a Homeowner, subcontractor, or Utility against Laikoun "arising out of Installation Work performed by or for Customer." "Installation Work" (§ 1.2(b)) encompasses the full scope of Fousert's business: site surveys, roof inspections, structural assessments, all electrical and mechanical work, trenching, interconnection, commissioning, inspections, repairs, maintenance, removal, and reinstallation — including work by subcontractors.

The claimed losses include property damage, electrical fires, bodily injury, permit failures, code violations, utility equipment damage, subcontractor nonpayment and mechanics' liens, and workmanship claims (§ 2.3(a)–(h)).

**Why it matters.**

- **Uncapped:** Side Letter § 2.4 characterizes this as "an indemnification obligation under Section 10 of the Agreement." Agreement § 11.4 provides that the liability cap and consequential damages exclusion "shall not apply to amounts payable under Section 10." Fousert's indemnity exposure is therefore unlimited.
- **Survives termination:** Side Letter § 9.2(b) provides that §§ 2.2–2.6 "survive expiration or termination of the Agreement with respect to Installation Work performed before the effective date of expiration or termination." This is a perpetual tail for any installation Fousert ever performs while under the Agreement.
- **Not limited by insurance:** Side Letter § 2.7 expressly states that "Customer's insurance does not limit its obligations under this Section 2."
- **Practical trigger risk:** A homeowner whose house catches fire due to a wiring defect might name both Fousert and the software vendor (Laikoun/Solmerra) in a single complaint, even if the software was not causally responsible. Under § 2.3, any claim "arising out of Installation Work" triggers the indemnity. The question is whether a claim that merely *mentions* the software platform in a boilerplate party list "arises out of" the Installation Work. The broad language suggests yes.
- **Competitive conflict amplifies risk:** After the merger, Solmerra Home Energy (a competitor) is an Affiliate of the indemnified party. If a dispute arises between Fousert and Solmerra Home Energy (e.g., over a shared subcontractor, a poached employee, or a disputed territory), and a homeowner claim names Solmerra Digital, the indemnity could be invoked in a commercially charged context.

**Recommended fix.**
1. Narrow "Installation Claims" to claims in which the plaintiff alleges that the Platform or Licensor's Professional Services were a proximate cause of the loss, or in which Licensor is named solely because it is the software vendor of record.
2. Add a cap or basket (e.g., Fousert's indemnity is limited to the amount of its CGL insurance coverage for the relevant claim, with Fousert responsible only for the deductible/retention).
3. Add a requirement that the claim actually allege negligence or fault on the part of Licensor/Solmerra Digital (as opposed to merely naming it as a party).
4. Limit the survival period to a reasonable number of years (e.g., 3–4 years, aligned with typical statutory limitations periods for construction defects in DE, MD, NJ).
5. Require Fousert's prior written consent before Solmerra Digital settles any Installation Claim (the existing § 10.5 consent right should apply, but confirm it is not overridden).

**Flag:** I do not have Fousert's CGL policy or its limits. The adequacy of Fousert's insurance to backstop this indemnity cannot be assessed from the folder.

---

## Issue 7 – Umbrella Policy Does Not Exceed the Cyber/Technology E&O Policy

**Where:** Certificate of Insurance §§ 7.4, 9.2; Agreement § 14.1(d).

**The problem.** The Certificate of Insurance confirms that the $5,000,000 umbrella policy (Insurer D, policy MES-UMB-2207731) "does not apply in excess of the Technology Errors and Omissions and Network Security and Privacy Liability policy described in Section 9" (COI § 7.4). The Tech E&O/Cyber policy (Insurer B) has a $5,000,000 each-claim and $5,000,000 aggregate limit (COI § 9.2).

**Why it matters.** For a technology or cyber claim (e.g., a data breach, a platform failure causing Fousert to miss installation deadlines, or a permit-automation error), the maximum insurance available is $5,000,000 — not $10,000,000. The Agreement § 14.1(d) requires "umbrella or excess liability insurance with limits of not less than $5,000,000" but does not specify that the umbrella must sit above the cyber policy. The current structure satisfies the letter of § 14.1(d) but leaves a gap: if a single cyber event generates losses exceeding $5M (plausible in a multi-state data breach affecting thousands of homeowners), there is no excess insurance above the Tech E&O policy.

This gap is compounded by Issue 2 (data security breaches are now subject to the liability cap) and Issue 3 (the new Licensor is affiliated with a competitor, increasing the sensitivity of any data incident).

**Recommended fix.** Fousert should request that Solmerra Digital (post-assignment) either (a) add the Tech E&O/Cyber policy as scheduled underlying insurance for the umbrella, or (b) increase the Tech E&O/Cyber limit to $10M, or (c) procure a separate excess cyber policy. This should be a condition of Fousert's acknowledgment of the assignment or a post-assignment amendment.

---

## Issue 8 – Claims-Made Cyber Policy: Continuity and Retroactive Date Risk

**Where:** Certificate of Insurance § 9.5, Important Notice 3, § 9.8; Laikoun Letter § 7.2; Agreement § 14.1.

**The problem.** The Tech E&O/Cyber policy is "claims-made and reported" (COI, Important Notice 3). Coverage applies only to claims "first made against the Insured during the policy period, or any applicable extended reporting period, and reported to the insurer in accordance with the policy, for wrongful acts or events occurring on or after the retroactive date" (July 1, 2019) (COI § 9.5). The current policy period is July 1, 2026 – July 1, 2027.

The Laikoun Letter states that Solmerra Digital will "maintain the insurance required by Section 14.1" after the Assignment Effective Date and will provide certificates within 30 days (Laikoun Letter § 7.2). But the letter does not confirm that Solmerra Digital will (a) renew with the same carrier, (b) maintain the same retroactive date, or (c) purchase an extended reporting period if it changes carriers.

**Why it matters.** If Solmerra Digital lets the current policy lapse on July 1, 2027 and places a new policy with a later retroactive date, claims arising from wrongful acts between July 1, 2019 and the new retroactive date would be uncovered. Even if the new policy has the same retroactive date, a gap in coverage (even a day) for a claims-made policy means that claims first made during the gap are not covered. The optional extended reporting period (up to 36 months, COI § 9.8) is at the Named Insured's discretion and requires additional premium — Fousert has no contractual right to require it.

**Recommended fix.**
1. Request from Solmerra Digital, before the Assignment Effective Date, written confirmation that it will renew the Tech E&O/Cyber policy (or place equivalent coverage) before July 1, 2027, with a retroactive date no later than July 1, 2019.
2. Seek an amendment to Agreement § 14.1 requiring Licensor to maintain claims-made policies with a retroactive date no later than the original inception date of the first policy placed under the Agreement, and to provide Fousert 60 days' advance notice of any non-renewal or material change to the cyber policy.
3. Request that the next COI (due within 30 days after January 1, 2027 per Laikoun Letter § 7.2) specifically confirm the retroactive date.

---

## Issue 9 – Side Letter Is Not Addressed in the Order of Precedence

**Where:** Agreement § 2.3; Side Letter § 9.1.

**The problem.** Agreement § 2.3 establishes the order of precedence as: "amendments, then the Agreement, then Order Forms, then Statements of Work." The Side Letter is not included in this hierarchy. The Side Letter § 9.1 states it "supplements" the Agreement but does not assign it a position in the precedence order.

**Why it matters.** If a term in the Side Letter conflicts with a term in the Agreement (or an amendment), there is no clear contractual rule for resolving the conflict. For example:
- The Side Letter's indemnity (§ 2.2) is broader than Agreement § 10.4. If a court finds them inconsistent, which controls?
- The Side Letter's First-Year Credit mechanics (§ 3) interact with the Agreement's fee and payment provisions (§ 4). If Amendment No. 1 changed a fee-related provision, does the Side Letter's credit application automatically adjust?
- The Side Letter's reference-customer obligations (§ 4) interact with the Agreement's publicity restriction (§ 9.5). The Side Letter grants a specific consent that carves out from § 9.5, but the interaction is not expressly stated.

Amendment No. 1 (which sits at the top of the precedence order) does not mention the Side Letter. If a future amendment conflicts with the Side Letter, the amendment would likely control under § 2.3, potentially overriding Side Letter protections without Fousert's specific awareness.

**Recommended fix.** Seek a clarifying provision (in the next amendment or a side letter addendum) that states: "In the event of a conflict between the Side Letter dated March 2, 2026 and any other document comprising the Agreement, the Side Letter shall control with respect to the specific subject matter it addresses." Alternatively, insert the Side Letter into the § 2.3 hierarchy (e.g., between amendments and the Agreement, or between the Agreement and Order Forms).

---

## Issue 10 – Portal Credentials Create a Concentrated Security Risk

**Where:** Amendment No. 1 §§ 1.2 (new Agreement § 1.26), 4.3 (new Agreement § 7.11), 2.1 (new Agreement § 5.6).

**The problem.** Fousert stores "Portal Credentials" — user names, passwords, tokens, and license numbers for AHJ permitting and interconnection portals — in Laikoun's encrypted credential vault (Amendment § 2.1, new § 1.26). Licensor uses these credentials to electronically submit Permit Packages and retrieve status on Fousert's behalf (new § 5.6). The security provisions require encrypted storage, restricted access, and logging (new § 7.11), but the practical risk is that a single breach of Licensor's systems could expose Fousert's credentials to every AHJ and utility portal in which it operates.

**Why it matters.**

- **Breadth of access:** The supported AHJ list in Amendment Exhibit A, Part 2 includes 9 Delaware jurisdictions, 10 Maryland jurisdictions, 8 New Jersey counties, and 7 utilities. A compromise of the credential vault could allow unauthorized submissions to, or data retrieval from, all of these portals.
- **Cap applies:** Because Amendment No. 1 removed Data Security from the uncapped-liability carve-out (Issue 2), a breach of the credential vault is subject to the 12-month-fee cap.
- **Competitive access:** Post-merger, Solmerra Home Energy (a competitor) is an Affiliate of the entity holding these credentials. While § 7.11 restricts access to "automated submission processes and Licensor support personnel acting at Customer's written request," the "Affiliate" access right in § 8.3(b) for Confidential Information creates an analogous concern. Portal Credentials are Customer Data (Amendment § 2.3), governed by § 7, not § 8, so the § 8.3(b) Affiliate access right does not directly apply. However, the competitive overlap still elevates the risk.
- **Fousert's responsibility:** New § 5.6(d) makes Fousert responsible for "maintaining the validity of any Portal Credentials." If credentials expire and Fousert fails to update them, submissions fail. If Fousert changes a password outside the vault, the vault copy becomes stale. The operational burden on Fousert is non-trivial across 30+ portals.

**Recommended fix.**
1. Negotiate a specific security commitment for the credential vault: annual penetration testing of the vault specifically, notification to Fousert within 24 hours (not 72) of any suspected compromise of Portal Credentials, and a right for Fousert to immediately revoke all Portal Credentials upon any Security Incident.
2. Implement an internal process for tracking Portal Credential expiration dates across all AHJs and utilities, with automated reminders.
3. Confirm in writing with Solmerra Digital that Solmerra Home Energy personnel will have no access to the credential vault or the logs.

---

## Issue 11 – Fousert Is Certificate Holder Only, Not Additional Insured

**Where:** Certificate of Insurance § 11.1; Agreement § 14.

**The problem.** The COI expressly states: "The Certificate Holder is named on this certificate as certificate holder only. Nothing on this certificate names the Certificate Holder as an additional insured or loss payee under any policy listed in Section 4" (COI § 11.1).

**Why it matters.** Fousert cannot directly file a claim under Laikoun's (or Solmerra Digital's) insurance policies. If a platform failure or data breach causes Fousert to lose revenue or incur costs, Fousert must first establish contractual liability against Licensor, collect the judgment, and then Licensor's insurer pays Licensor. If Licensor is insolvent or the claim exceeds the liability cap, Fousert has no direct right to the insurance proceeds.

This is a common structure in SaaS agreements and is not unusual, but it becomes more significant here because:
- The liability cap has been reduced (Issue 2).
- The counterparty is about to change to a subsidiary of a larger holding company (Issue 3).
- The cyber policy does not have umbrella excess (Issue 7).

**Recommended fix.** Fousert should request that Solmerra Digital add Fousert as an additional insured under the CGL policy (for premises/operations liability arising from on-site services) and, if possible, under the Tech E&O policy (for claims arising from the Platform). If additional insured status is not available, Fousert should at minimum require a direct-pay endorsement or a provision that Licensor's insurer will recognize Fousert as a loss payee for specified categories of claims (e.g., data breach notification costs under § 7.7).

---

## Issue 12 – NDA Term Expires January 14, 2027; Potential Gap for Pre-Agreement Disclosures

**Where:** NDA §§ 10.1, 10.2; Agreement § 8.1.

**The problem.** The NDA has a 1-year term from January 14, 2026, expiring January 14, 2027 (NDA § 10.1). Confidentiality obligations survive for 3 years post-expiration (NDA § 10.2), so they continue until January 14, 2030. The Agreement's confidentiality provisions (Agreement § 8.6) survive for 3 years after expiration/termination of the Agreement.

The NDA was signed approximately 7 weeks before the Agreement. Information disclosed during that window (e.g., in trial/sandbox environments, security questionnaires, pricing discussions) is protected by the NDA. Once the NDA expires on January 14, 2027, the survival provisions continue to protect that information, but the NDA's specific restrictions (e.g., the prohibition on reverse engineering in § 3.6, the trial-environment restrictions in § 4, the personal information safeguards in § 4.3–4.4) cease to apply prospectively.

**Why it matters.** The practical risk is low because the Agreement's broader confidentiality provisions (§ 8) and data security provisions (§ 7) cover most of the same ground. However:
- The NDA's § 4.5 restricts sharing of security documentation (SOC 2 reports, pen test summaries) with insurers or regulators without Laikoun's consent. The Agreement does not have an equivalent restriction. After the NDA expires, Fousert could share Laikoun's security documentation with its own insurers without Laikoun's consent (subject only to the Agreement's general confidentiality obligations, which permit disclosure to "financial advisors" under § 8.3(b)).
- The NDA's § 7.3 (feedback during evaluation) is broader than the Agreement's § 9.4 (feedback). Under the NDA, Laikoun could use Fousert's evaluation feedback "without obligation to Fousert" but not identify Fousert as the source. Under the Agreement, the same applies. No conflict, but the NDA's version applied only during the evaluation period.

The more significant issue is that the NDA's expiration coincides with the Solmerra transition. If any NDA-protected information is at issue in a post-assignment dispute, the applicable confidentiality regime (NDA survival vs. Agreement § 8) could be ambiguous.

**Recommended fix.** Low priority. Fousert should note the January 14, 2027 expiration in its contract management system. If Fousert anticipates needing to reference NDA-protected information in a post-assignment dispute, it should preserve all NDA-related communications and confirm in writing with Solmerra Digital that the NDA's survival provisions continue to apply post-assignment (the NDA § 12.5 permits assignment to a successor, so this should be automatic, but confirmation is prudent).

---

## Additional Observations (Lower Priority)

**A. Service credit amounts are modest.** Order Form § 8.1 calculates service credits on 1/12 of the Base Subscription Fee plus monthly Platform Fees. At estimated volumes, this yields approximately $10,400/month as the credit base. A 20% credit (the maximum tier) is only ~$2,080. For a company that depends on the Platform to generate homeowner proposals daily, this is a small remedy for a multi-day outage. The termination right in Agreement § 6.2 (availability below 98% in 3 of 6 rolling months) is the more meaningful protection, but it requires sustained poor performance.

**B. Laikoun Letter requests acknowledgment by November 17, 2026.** The acknowledgment form (Laikoun Letter § 11.1) states it "confirms receipt only." Fousert should sign and return it to preserve the relationship and document timely receipt, but should ensure the signed form does not include any language beyond "acknowledges receipt." Fousert should NOT sign anything that could be construed as consent to the assignment, waiver of objections, or acceptance of modified terms.

**C. SOW milestone M4 is $16,000, payable only upon Go-Live Readiness acceptance AND completion of Hypercare.** If Go-Live is delayed (the Target Go-Live Date was April 30, 2026), this milestone payment is deferred. Fousert should confirm the actual Go-Live date and whether all milestones have been achieved and paid.

**D. Order Form § 6.4 storage cap (5 TB) has no defined remedy for excess.** The provision says the parties "shall discuss in good faith either archiving older records or purchasing additional storage at Licensor's then-current list price." There is no obligation on Licensor to provide additional storage, no price cap, and no service-level consequence if Fousert hits the cap. If Fousert's site imagery and design files exceed 5 TB, it could be blocked from creating new Projects.

---

## Items Requiring Information Not in the Folder

| # | Item Needed | Why |
|---|---|---|
| 1 | Sample monthly invoices and usage summaries from April 2026 to present | To determine how Licensor is actually counting "Projects" (Issue 1) and whether the First-Year Credit is being applied correctly (Side Letter § 3) |
| 2 | Fousert's CGL and any cyber insurance policy | To assess adequacy of Fousert's own coverage against the uncapped Installation Claims indemnity (Issue 6) and to evaluate whether Fousert has any vendor-coverage for a Licensor data breach |
| 3 | Confirmation of actual Go-Live date and SOW milestone status | To verify whether all SOW deliverables have been accepted and whether any milestone payments are outstanding or disputed |
| 4 | Information on whether Solmerra Home Energy currently uses Laikoun's Platform or any competing design software | To assess the immediacy of the competitive data risk (Issue 3) |
| 5 | Fousert's list of direct competitors in DE, MD, NJ | To prepare the written identification required under Side Letter § 4.3 (reference call restriction) before Solmerra Digital begins using the reference-customer program post-assignment |

---

## Recommended Next Steps (Priority Order)

1. **Before January 1, 2027:** Decide whether to give non-renewal notice under Order Form § 4.2. Even if Fousert intends to continue, giving notice preserves negotiating leverage.
2. **Before January 1, 2027:** Send a written letter to Laikoun (pre-assignment) requesting: (a) confirmation of the Project counting methodology, (b) a data-firewall commitment regarding Solmerra Home Energy, (c) confirmation that the cyber policy will be renewed with the same retroactive date, and (d) confirmation that the umbrella will be structured to excess the cyber policy.
3. **By November 17, 2026:** Sign and return the acknowledgment of receipt (Laikoun Letter § 11.1), ensuring the form contains only the receipt acknowledgment language.
4. **Within 30 days of Assignment Effective Date:** Review Solmerra Digital's certificates of insurance (required by Laikoun Letter § 7.2) against the issues identified above.
5. **At the January 2027 QBR:** Raise the competitive conflict, the Project definition, and the data security cap as items for amendment. Use the QBR as a forum to negotiate the fixes identified above.