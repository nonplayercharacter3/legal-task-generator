# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Gaivan Therapeutics, Inc. – Doutal Systems, LLC Software License: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all six documents in the matter folder: the Software License Agreement (the "Agreement"), Schedule 2 – Service Level Schedule (the "SLS"), the Pentacrest Parent Guaranty (the "Guaranty"), the Data Processing Addendum (the "DPA"), the Mutual NDA, and the Certificate of Insurance. I have identified **fourteen issues** ranging from a potentially time-barred termination right to structural gaps in credit protection. The most urgent is Issue 1 below.

---

## Issue 1: Gaivan's Chronic Failure Termination Notice Appears to Be Four Days Late

**Documents and Sections:**
- Schedule 2, § 5.1 (definition of Chronic Failure)
- Schedule 2, § 5.2 (termination procedure and deadline)
- DPA, § 14.1 (reservation of rights referencing the notice)

**The Problem.**
Schedule 2, § 5.1 defines a "Chronic Failure" as Availability falling below 99.5% in each of three consecutive calendar months. Schedule 2, § 5.2 provides that Gaivan "may terminate the Agreement by written notice to Licensor given **within 45 days after the last day of the third consecutive month**, failing which Licensee's right to terminate under this Section 5.2 in respect of that Chronic Failure shall be **deemed waived**."

The DPA, § 14.1, confirms that Gaivan delivered a notice on **September 18, 2026**, asserting a Chronic Failure for the calendar months of **May, June, and July 2026**. The last day of the third consecutive month (July 2026) is July 31, 2026. Forty-five days after July 31, 2026 is **September 14, 2026**. Gaivan's notice is dated September 18, 2026 — **four days past the deadline**.

On a plain reading, Gaivan's right to terminate for that Chronic Failure is deemed waived.

**Why It Matters.**
This is Gaivan's principal leverage point if it wishes to exit the Agreement or renegotiate. If the termination right is waived, Gaivan is locked into a contract that auto-renews for 60-month terms (see Issue 8) and that carries an 8% annual fee escalation (see Issue 9). Given that the platform is a pharmacovigilance system on which Gaivan's regulatory compliance depends, the inability to walk away from chronic underperformance is a material commercial risk.

**Mitigating Factor (Unresolved).**
The DPA was signed by both parties on October 5, 2026 — 17 days after Gaivan's notice. By executing a document that expressly references the Chronic Failure and reserves Gaivan's termination right "without prejudice," Doutal may have effectively acknowledged the validity of the notice and waived its own lateness argument. However, this is a factual and legal question that cannot be resolved from the documents alone. The DPA's reservation of rights (§ 14.1) is a unilateral statement by Gaivan; it does not constitute Doutal's express waiver of the deadline defense.

**Recommended Fix.**
- Immediately assess whether to send a supplemental termination notice or to rely on the DPA signature as an acknowledgment. If Gaivan wishes to terminate, it should do so promptly and in a manner that addresses the lateness issue head-on (e.g., by arguing that Doutal's execution of the DPA constituted a waiver or ratification).
- If Gaivan does not wish to terminate but wants leverage, it should put Doutal on written notice that it considers the Chronic Failure cure period running and that it reserves all rights, and should begin evaluating alternative pharmacovigilance platforms in parallel.
- **Flag:** I cannot resolve from the documents whether the four-day lateness is fatal or whether Doutal's signature on the DPA cures it. This requires a legal opinion on Delaware contract law regarding waiver by conduct and the effect of a counterparty's acknowledgment in a subsequent instrument.

---

## Issue 2: Twenty-Month Gap Without a DPA

**Documents and Sections:**
- Agreement, § 1.1 (definition of "DPA")
- Agreement, § 10.1 (data protection obligations)
- Agreement, § 18.6 (order of precedence)
- DPA, Recital C and § 1.3 (relationship to the Agreement)
- DPA, first page (Addendum Date: October 5, 2026)

**The Problem.**
The Agreement was executed on **February 1, 2025**. It requires Licensor to process Personal Data "in accordance with Applicable Law and the DPA" (§ 10.1) and gives the DPA priority over the Agreement as to Personal Data (§ 18.6). However, the DPA was not executed until **October 5, 2026** — more than 20 months later. The defined term "DPA" in § 1.1 is "any data processing addendum entered into by the Parties from time to time," which means that before October 5, 2026, no DPA existed and § 10.1's reference to "the DPA" was inoperative.

**Why It Matters.**
For 20+ months, Gaivan's data protection protections were limited to what is in Agreement § 10 alone. The DPA adds materially more specific obligations: subprocessor controls with an objection right (DPA § 6.3), U.S.-only data location with a consent requirement for remote access (DPA § 7.1), detailed breach notification content requirements (DPA § 8.2), data subject request procedures (DPA § 9.1), and detailed technical security measures (DPA Annex B). If a data breach occurred during the gap period, Gaivan may have had fewer contractual hooks to pursue.

**Recommended Fix.**
- Determine whether any Security Incidents or Personal Data Breaches occurred between February 1, 2025 and October 5, 2026. If so, assess whether the weaker pre-DPA obligations affected Gaivan's remedies.
- Confirm that the DPA's Annex C subprocessor list is current as of today and that no subprocessors were added during the gap period without the 30-day notice and objection rights that DPA § 6.2–6.3 now provide.
- **Flag:** The documents do not indicate whether Gaivan raised the absence of a DPA with Doutal during the gap or whether there was an agreed timeline for execution. This is a process issue that may be relevant to any dispute.

---

## Issue 3: Guaranty Cap Does Not Cover Uncapped Obligations Under the Agreement

**Documents and Sections:**
- Agreement, § 15.2 (liability cap: 3× Annual License Fee)
- Agreement, § 15.3 (exceptions to cap: indemnification, confidentiality breach, Section 10/DPA breach, gross negligence/fraud/willful misconduct, payment obligations)
- Guaranty, § 2.1 (scope of Guaranteed Obligations)
- Guaranty, § 2.2 (Maximum Liability: $3,720,000)

**The Problem.**
The Agreement's liability cap is 3 × $1,240,000 = **$3,720,000** (§ 15.2). However, § 15.3 carves out several categories from the cap entirely, including:
- Indemnification obligations (§ 14) — uncapped
- Breach of confidentiality (§ 9) — uncapped
- Licensor's breach of data protection/security (§ 10 or the DPA) — uncapped, with damages "deemed direct damages" including regulatory fines, notification costs, and data reconstruction
- Gross negligence, fraud, or willful misconduct — uncapped

The Guaranty's Maximum Liability is also **$3,720,000** (§ 2.2). The Guaranteed Obligations expressly include "indemnification payments and damages" (§ 2.1(a)) and "obligations relating to … data protection and security" (§ 2.1(b)).

The result: if Doutal causes a catastrophic data breach or willfully misconducts itself, Gaivan's claim against Doutal is **uncapped** under the Agreement, but Gaivan's claim against Pentacrest under the Guaranty is **capped at $3,720,000**. The credit enhancement that was a condition of Gaivan entering the deal (Recital D of the Agreement; Recital C of the Guaranty) does not backstop the very scenarios that are most likely to produce losses exceeding $3.72 million.

**Why It Matters.**
A pharmacovigilance data breach could trigger FDA enforcement, class-action litigation, notification costs for thousands of patients, and regulatory fines easily exceeding $3.72 million. The Guaranty was presumably obtained because Doutal is a subsidiary with limited standalone assets. If the loss exceeds the cap, Gaivan is back to relying on Doutal's (potentially insolvent) balance sheet.

**Recommended Fix.**
- Negotiate an amendment to Guaranty § 2.2 to either (a) remove the cap for the same categories that are uncapped under Agreement § 15.3, or (b) increase the Maximum Liability to a level that reflects realistic worst-case data breach exposure (e.g., $10 million or more, consistent with the $5 million cyber insurance limit plus additional headroom).
- If Pentacrest resists, at minimum seek to exclude from the cap any amounts that Doutal's insurance does not pay (i.e., the retention and any coverage gaps).
- **Flag:** I cannot determine from the documents whether Pentacrest's board approved this cap with full understanding of the § 15.3 carve-outs, or whether this was a negotiated trade. The Guaranty's § 5(i) represents that Pentacrest "independently and fully informed itself of … the terms of the Obligor Documents," which cuts against Gaivan's ability to argue the cap was a drafting error.

---

## Issue 4: Guaranty Terminates Automatically on Licensor Assignment

**Documents and Sections:**
- Agreement, § 17.2 (Licensor may assign freely without consent, including by merger, change of control, or asset sale)
- Guaranty, § 6.1(b) (Guaranty terminates on "the effective date of any assignment or transfer of the License Agreement by the Licensor that is permitted under the License Agreement")

**The Problem.**
The Agreement permits Doutal to assign the Agreement to **any person** without Gaivan's consent, including via a change of control or sale of assets (§ 17.2). The Guaranty terminates automatically on the effective date of any such permitted assignment (§ 6.1(b)).

This means that if Pentacrest sells Doutal to a third party — a competitor, a private equity firm, or any other entity — the Guaranty evaporates the moment the assignment closes. Gaivan would then be dealing with an unknown counterparty with no parent credit support.

**Why It Matters.**
Doutal is a subsidiary. Its creditworthiness is presumably derived from Pentacrest. If Pentacrest divests Doutal, the new owner may have no relationship to Pentacrest and may be a shell or a distressed entity. Gaivan's pharmacovigilance operations — which are regulatory-critical — would be in the hands of an unknown party with no guaranty backstop.

**Recommended Fix.**
- Negotiate an amendment to either (a) Agreement § 17.2 to require Gaivan's consent for any assignment (or at minimum for a change of control), or (b) Guaranty § 6.1(b) to provide that the Guaranty survives assignment if the assignee assumes the Agreement's obligations and is of comparable creditworthiness, or if Pentacrest provides a replacement guaranty.
- In the interim, Gaivan should monitor Pentacrest's financial condition (the Guaranty requires annual delivery of audited financials under § 9.2) for any signals of a potential divestiture.
- **Flag:** The documents do not indicate whether Gaivan has any information about Pentacrest's strategic plans for Doutal.

---

## Issue 5: Assignment Rights Are Grossly Asymmetric

**Documents and Sections:**
- Agreement, § 17.1 (Licensee may not assign without Licensor's consent)
- Agreement, § 17.2 (Licensor may assign freely to any person without consent)

**The Problem.**
Gaivan cannot assign the Agreement (even in connection with a merger or sale of its pharmacovigilance division) without Doutal's consent. Doutal can assign to anyone, for any reason, without Gaivan's consent. The only protection is 30 days' post-closing notice (§ 17.2).

**Why It Matters.**
If Gaivan undergoes a corporate restructuring, is acquired, or spins off its pharmacovigilance operations, it may need to assign this Agreement to a successor entity. Doutal could hold that to ransom or refuse consent, forcing Gaivan to either (a) pay a premium for consent, (b) terminate and re-implement (with all the regulatory risk that entails), or (c) structure the transaction to avoid an assignment (which may not be possible).

Conversely, if Doutal is acquired by a competitor of Gaivan's other vendors or by an entity with a poor security track record, Gaivan has no say.

**Recommended Fix.**
- Amend § 17.1 to permit Gaivan to assign to a successor in interest in connection with a merger, acquisition, or sale of substantially all assets, upon notice (mirroring the standard in the NDA, § 13.4).
- Amend § 17.2 to require Gaivan's prior written consent (not to be unreasonably withheld) for any assignment by Doutal, or at minimum to give Gaivan a termination right with a full refund if the assignee is a competitor or fails to meet certain credit/security criteria.
- **Flag:** Given Issue 4 (Guaranty terminates on assignment), any amendment to § 17.2 should be negotiated in tandem with the Guaranty.

---

## Issue 6: Worldwide Non-Compete vs. U.S.-Only License

**Documents and Sections:**
- Agreement, § 1.1 (definition of "Territory" — cross-references the SLS)
- Schedule 2, § 1.3 (Territory defined as "worldwide, being every jurisdiction in which Licensee or its Affiliates conduct pharmacovigilance activities")
- Agreement, § 2.1 (license granted "solely at and from the Licensed Sites in the United States")
- Agreement, § 3.4 (Exclusive Use: "Licensee shall not, and shall cause its Affiliates not to, license, develop or use any Competing Solution in the Territory")
- Schedule 1, § 2 (Licensed Sites: two U.S. locations only)

**The Problem.**
The license is geographically limited to two U.S. sites. But the non-compete covenant (§ 3.4) applies in the "Territory," which is defined as **worldwide**. This means Gaivan and all its Affiliates are prohibited from using any competing pharmacovigilance platform anywhere in the world for the entire Term — even in jurisdictions where the Licensed Software is not available, not validated, or not compliant with local regulatory requirements.

**Why It Matters.**
If Gaivan has (or acquires) operations outside the U.S. that require pharmacovigilance case processing, it cannot use a local or global competing platform without breaching § 3.4. It also cannot develop an internal solution. Given that the Term includes potential 60-month renewal periods, this restriction could bind Gaivan for a decade or more.

The "Competing Solution" definition (§ 1.1) is broad: "any software, platform or hosted service, other than the Licensed Software, that performs or is designed to perform adverse-event intake, case-processing or safety-reporting functions." This could capture even a module within a larger enterprise system.

**Recommended Fix.**
- Amend § 3.4 to limit the non-compete to the United States (or to the jurisdictions in which the Licensed Software is actually made available and validated for GxP use).
- Alternatively, add an exception for Affiliates located outside the U.S. that are not using the Licensed Software and for which no U.S.-hosted instance is available.
- Clarify whether "develop" in § 3.4 prohibits internal R&D on a competing tool even if it is never deployed commercially.
- **Flag:** I cannot determine from the documents whether Gaivan currently has any non-U.S. pharmacovigilance operations or affiliates. If it does, this is an active compliance risk.

---

## Issue 7: Missing Implementation Plan

**Documents and Sections:**
- Agreement, § 4.1 (Implementation Plan to be agreed within 30 days of Effective Date)
- Agreement, § 4.3 (acceptance testing against Implementation Plan criteria)
- Agreement, § 4.4 (Go-Live Date defined by reference to acceptance of final deliverable)
- Schedule 2, § 1.5 (service levels commence first full calendar month after Go-Live Date)

**The Problem.**
The Implementation Plan was due by **March 3, 2025** (30 days after the February 1, 2025 Effective Date). No Implementation Plan is in the folder. Without it, we cannot determine:
- Whether implementation was completed
- What the Go-Live Date was
- When the service level commitments (and the Chronic Failure clock) actually started running
- What the milestone payment schedule was
- What the acceptance criteria were

**Why It Matters.**
The Go-Live Date is critical because it determines when the Availability Commitment, Service Credits, and termination rights under Schedule 2 § 5 begin to apply (§ 1.5). If the Go-Live Date was, for example, June 2025, then the May–July 2026 Chronic Failure period is well within the measurement window. But if implementation was delayed and Go-Live did not occur until, say, April 2026, the analysis changes. Additionally, the $385,000 implementation fee (Schedule 1, § 4) was payable against milestones in the Implementation Plan — without the Plan, we cannot verify whether payments were appropriate.

**Recommended Fix.**
- Request the Implementation Plan, all Change Orders, acceptance sign-offs, and the Go-Live notification from Gaivan's project files.
- Confirm the Go-Live Date in writing with the project team.
- If the Implementation Plan was never executed, this is itself a breach by both parties (or at minimum by Doutal, which had the primary obligation to propose it) and should be documented.
- **Flag:** This is a document gap, not a contractual defect. The issue is whether the missing document changes the analysis of any other issue (particularly Issue 1).

---

## Issue 8: 60-Month Auto-Renewal with Narrow Opt-Out Window

**Documents and Sections:**
- Agreement, § 1.1 (definition of "Renewal Term": 60 months)
- Agreement, § 1.1 (definition of "Non-Renewal Window": 10 Business Days beginning 210 days before term end)
- Agreement, § 12.1 (Initial Term: 3 years from February 1, 2025 = expires January 31, 2028)
- Agreement, § 12.2 (auto-renewal unless notice given during Non-Renewal Window)

**The Problem.**
The Initial Term expires **January 31, 2028**. Unless Gaivan delivers non-renewal notice during the Non-Renewal Window, the Agreement auto-renews for **60 months** (5 years) at a time. The Non-Renewal Window for the Initial Term opens 210 days before January 31, 2028, which is **August 4, 2027**, and closes 10 Business Days later, approximately **August 16, 2027**.

A 10-Business-Day window to make a decision that locks Gaivan in for five years is extremely narrow. If the window is missed, Gaivan is committed through January 31, 2033.

**Why It Matters.**
Combined with Issue 1 (potentially waived termination right) and Issue 6 (worldwide non-compete), a missed Non-Renewal Window could trap Gaivan in an underperforming relationship for five years with no exit.

**Recommended Fix.**
- Set an internal calendar alert for **no later than July 1, 2027** (giving a month's buffer before the window opens) to begin the renewal/non-renewal decision process.
- The decision should be driven by: (a) whether the Chronic Failure issue has been resolved, (b) whether Gaivan's regulatory landscape has changed, (c) market alternatives, and (d) the financial impact of the 8% fee escalation (Issue 9).
- Consider negotiating an amendment to extend the Non-Renewal Window to at least 30 days or to shorten the Renewal Term to 12 or 24 months.
- **Flag:** If Gaivan's Chronic Failure termination right is valid (see Issue 1), it could exercise that right before the Non-Renewal Window becomes relevant. But if the right is waived, the Non-Renewal Window is Gaivan's only contractual exit before January 31, 2033 (other than for cause under § 12.3 or regulatory termination under § 12.6).

---

## Issue 9: 8% Annual Fee Escalation on Renewal

**Documents and Sections:**
- Agreement, § 7.1 (Annual License Fee: $1,240,000)
- Agreement, § 7.4 (8% increase at commencement of each Renewal Term)
- Schedule 1, § 3 (per-user rate: $4,800)

**The Problem.**
At the start of the first Renewal Term (February 1, 2028, if the Agreement renews), the Annual License Fee increases to **$1,339,200** (+$99,200). At the start of the second Renewal Term (February 1, 2033), it increases again to **$1,446,336**. Over a full 3 + 5 + 5 = 13-year term, the cumulative fee would be approximately **$16.2 million** versus **$14.0 million** without escalations.

The per-user rate for additional Authorized Users ($4,800) is fixed only during the Initial Term (Schedule 1, § 5 states Professional Services rates "shall remain fixed during the Initial Term"; the per-user rate in § 3 does not have an explicit fix period, but the structure implies it may also increase).

**Why It Matters.**
The 8% escalation is above typical SaaS market rates (usually 3–5%) and is applied to a already-substantial base fee. Over the life of the contract, it represents a significant cost increase that Gaivan should factor into its renewal decision.

**Recommended Fix.**
- In any renegotiation (whether triggered by the Chronic Failure dispute or the Non-Renewal Window), seek to reduce the escalation to a CPI cap or a fixed 3% maximum.
- Confirm whether the per-user rate in Schedule 1, § 3 is subject to the same 8% escalation or is fixed for the entire Term. The documents are silent on this point.
- **Flag:** The interaction between § 7.4 and the per-user rate in Schedule 1, § 3 is ambiguous. Schedule 1, § 5 fixes Professional Services rates "during the Initial Term" but does not address what happens at renewal. Schedule 1, § 3 states the per-user rate without a time limitation. This should be clarified.

---

## Issue 10: Technology E&O / Cyber Policy Does Not Name Gaivan as Additional Insured

**Documents and Sections:**
- Agreement, § 16.1(b) (requires technology E&O with cyber coverage, $5M per claim and aggregate)
- Agreement, § 16.2 (requires Gaivan to be named as additional insured under § 16.1(a) CGL and § 16.1(d) Umbrella only)
- Certificate of Insurance, § 5.2 (Technology E&O row: "Addl Insd" = N)
- Certificate of Insurance, § 10.2 (confirms Gaivan is additional insured under CGL and Umbrella only)

**The Problem.**
Gaivan is an additional insured under the CGL and Umbrella policies but **not** under the Technology E&O / Cyber policy. The Agreement's § 16.2 only requires additional insured status under CGL and Umbrella, so Doutal is technically in compliance. However, the most likely significant claims arising from this relationship — data breach, system failure, loss of Licensee Data — would fall under the Technology E&O / Cyber policy, not the CGL.

**Why It Matters.**
If a data breach occurs, Gaivan's recovery path is: (1) claim against Doutal under the Agreement (uncapped per § 15.3(c)), (2) claim against Pentacrest under the Guaranty (capped at $3.72M per Issue 3), and (3) expect Doutal to make a claim under its own Technology E&O policy. Gaivan is not a direct beneficiary of that policy. If Doutal is insolvent or slow to pursue its insurance, Gaivan's recovery is delayed or impaired. As an additional insured, Gaivan could make a direct claim against the insurer, bypassing Doutal entirely.

**Recommended Fix.**
- Request that Doutal endorse the Technology E&O / Cyber policy to name Gaivan as an additional insured. This is a common and reasonable request in pharma software contracts.
- If the insurer will not grant additional insured status on a claims-made cyber policy (some will not), request that Gaivan be named as a "scheduled party" or "loss payee" with direct notice rights, or that the policy include a "direct action" provision permitting Gaivan to sue the insurer.
- At minimum, require Doutal to provide Gaivan with a copy of the policy (not just the certificate) so Gaivan can review exclusions, sublimits, and conditions.
- **Flag:** The certificate confirms the policy has a $100,000 per-claim retention (Certificate § 5.2) and that claims expenses erode the limits (Certificate § 7.7). These are standard but reduce the net available coverage.

---

## Issue 11: Claims-Made Insurance Requires Continuous Coverage

**Documents and Sections:**
- Certificate of Insurance, § 7.1 (Technology E&O is "claims-made and reported")
- Certificate of Insurance, § 7.4 (retroactive date: June 1, 2019)
- Certificate of Insurance, § 7.5 (optional extended reporting period: up to 36 months)
- Agreement, § 16.1 (insurance required "throughout the Term and for not less than two (2) years thereafter")

**The Problem.**
The Technology E&O / Cyber policy is claims-made. This means it only covers claims that are both made and reported during the policy period (or during an extended reporting period). The retroactive date is June 1, 2019, so acts before that date are not covered. If the policy is cancelled, non-renewed, or allowed to lapse, any claim arising from a pre-cancellation event but reported after the cancellation would not be covered.

The Agreement requires insurance for the Term (potentially 13+ years with renewals) plus 2 years. The current certificate covers only February 1, 2026 to February 1, 2027. Gaivan must ensure continuous claims-made coverage for the entire period.

**Why It Matters.**
A data breach that occurs in 2027 but is not discovered or reported until 2028 would not be covered if the 2027–2028 policy is different from the 2026–2027 policy and the retroactive date has moved. Or, if Doutal simply lets the policy lapse during a transition, there is a coverage gap.

**Recommended Fix.**
- Implement a process to receive and review a renewal certificate of insurance every January (the policy period runs February 1 to February 1).
- Verify at each renewal that the retroactive date remains June 1, 2019 (or earlier) and has not moved forward.
- If the Agreement is terminated, ensure that the 2-year post-termination insurance requirement is met and that any extended reporting period is purchased if needed.
- Request that the Agreement be amended to require Doutal to maintain a "tail" or extended reporting period at its own expense upon termination or non-renewal.
- **Flag:** The documents do not show whether Gaivan has received the 2025–2026 renewal certificate (the prior certificate, BRW-DSL-2025-0032, is referenced but not in the folder). Confirm it was received and that the retroactive date was maintained.

---

## Issue 12: Subprocessor Access to Sensitive Case Data

**Documents and Sections:**
- DPA, Annex C (authorized subprocessors)
- DPA, Annex A, § 7 (Sensitive Data includes medical history, diagnoses, adverse reactions, outcomes including death)
- Schedule 2, § 3.2 (Severity 1 support is 24/7)
- Agreement, § 10.7 (subprocessor requirements)

**The Problem.**
The DPA authorizes **Tessaline Support Services, LLC** (Raleigh, NC) to perform "After-hours Severity 1 help desk triage" with access to "Authorized User contact details; case data only as required to diagnose a reported Error" (DPA Annex C). "Case data" in this context includes Sensitive Data — patient medical histories, diagnoses, adverse reactions, and outcomes including death (DPA Annex A, § 7).

While the access is limited to "as required to diagnose a reported Error," a Severity 1 Error by definition involves the Production Environment being unavailable or a compromise of data integrity, audit trails, or electronic signature controls (Schedule 2, § 3.3). In those scenarios, the triage engineer may need to access broad swaths of case data to diagnose the issue.

**Why It Matters.**
More Personal Data (specifically Sensitive Data) is being exposed to a third party than is strictly necessary for simple triage. This increases the surface area for a data breach and complicates Gaivan's own data protection compliance (e.g., under state health data laws like Washington My Health My Data Act, which is listed in DPA § 1.1).

**Recommended Fix.**
- Request that Tessaline's access be limited to metadata, error logs, and system diagnostics only, with no access to case content (narratives, patient identifiers, clinical data). If case data access is truly necessary for diagnosis, require that it be pseudonymized before Tessaline personnel view it.
- Confirm that Tessaline is subject to the same security measures in DPA Annex B and that Gaivan has received Tessaline's security questionnaire responses.
- Review whether the "after-hours" limitation is meaningful — if Tessaline only works after hours, who performs Severity 1 triage during business hours? Is that in-house at Doutal? Confirm the staffing model.
- **Flag:** The DPA's subprocessor objection right (§ 6.3) applies only to *new* subprocessors. Gaivan cannot object to Tessaline without terminating the affected services. If Gaivan wants to remove Tessaline, it would need to negotiate an amendment to Annex C.

---

## Issue 13: NDA and Agreement Confidentiality Regimes Overlap with Different Durations

**Documents and Sections:**
- NDA, § 10.1 (Disclosure Period: 2 years from September 16, 2024 = expires September 16, 2026)
- NDA, § 10.2 (obligations continue 5 years after Disclosure Period = until September 16, 2031; trade secrets and Personal Information/Safety Information protected indefinitely)
- Agreement, § 9.6 (confidentiality obligations continue during Term and 5 years after termination; trade secrets and Personal Data protected indefinitely)

**The Problem.**
Information disclosed during the NDA period (September 16, 2024 – September 16, 2026) is protected under the NDA until September 16, 2031 (or indefinitely for trade secrets, Personal Information, and Safety Information). Information disclosed under the Agreement is protected until 5 years after the Agreement terminates.

If the Agreement terminates in, say, 2028, Agreement-protected information remains confidential until 2033. But NDA-protected information (disclosed before September 16, 2026) is only protected until September 16, 2031 — a 2-year gap.

More importantly, the NDA's Disclosure Period has **already expired** (September 16, 2026). No new information can be disclosed under the NDA. All confidentiality obligations going forward are governed by the Agreement. But information that was disclosed under the NDA and is not re-disclosed under the Agreement may fall into a gray area: is it protected by the NDA (until 2031) or the Agreement (until 5 years post-termination)?

**Why It Matters.**
This is a relatively minor issue in practice, because most information disclosed during the NDA period (product roadmaps, pricing, technical specifications) would also be disclosed or re-disclosed under the Agreement. But if there is information that was shared only during the NDA period (e.g., Gaivan's internal pharmacovigilance workflows shared under NDA § 4.3), its protection period may be shorter than Gaivan would prefer.

**Recommended Fix.**
- Confirm that all material information disclosed under the NDA has been re-disclosed or incorporated under the Agreement (e.g., via the Documentation or Implementation Plan).
- If there are gaps, consider a short-side letter confirming that the Agreement's confidentiality provisions apply to all information disclosed by either party in connection with the relationship, regardless of when or under what agreement it was first disclosed.
- **Flag:** This is a low-priority issue. I would not spend significant negotiation capital on it unless a specific information asset is at risk.

---

## Issue 14: Service Level Maximum Credits Are Modest Relative to Regulatory Risk

**Documents and Sections:**
- Schedule 2, § 4.1 (Availability credits: 5% to 30% of Monthly Fee)
- Schedule 2, § 4.2 (Resolution credits: 2% of Monthly Fee per 12 hours for Sev 1; 1% per Business Day for Sev 2)
- Schedule 2, § 4.3 (maximum: 40% of Monthly Fee per month)
- Agreement, § 5.5 (service credits are not sole remedy for material breach)

**The Problem.**
The Monthly Fee is $1,240,000 ÷ 12 = **$103,333**. The maximum monthly service credit is 40% × $103,333 = **$41,333**. Even in a month where the platform is down for the maximum compensable period, Gaivan recovers less than $42,000.

If the platform is unavailable during a period when Gaivan must file 15-day expedited adverse event reports with the FDA, the regulatory consequences (warning letter, consent decree, product withdrawal) could cost orders of magnitude more than $41,333. The service credit regime is a price adjustment, not a remedy for regulatory harm.

**Why It Matters.**
While Agreement § 5.5 preserves Gaivan's right to claim damages for material breach (and § 15.3(c) makes data protection breaches uncapped), the practical reality is that proving a service level failure rises to the level of a "material breach" triggering termination under § 12.3 is a high bar. The Chronic Failure termination right (Schedule 2, § 5) was presumably designed to address this, but as noted in Issue 1, it may have been waived.

**Recommended Fix.**
- In any renegotiation, seek to increase the maximum service credit cap (e.g., to 100% of Monthly Fee) and to add a specific credit for failures that prevent timely regulatory submissions (e.g., a flat $50,000 per missed filing deadline).
- Clarify in the SLS that a Severity 1 Error preventing the transmission of expedited reports for more than 24 hours constitutes a per se material breach of the Agreement (not just a service level failure), triggering Gaivan's § 12.3 termination right with a shorter cure period.
- Ensure that Gaivan's pharmacovigilance team has a documented manual fallback process for filing reports with the FDA if the system is down, to mitigate regulatory risk regardless of what Doutal does.
- **Flag:** The SLS, § 3.5 provides that where a Severity 1 Error affects expedited report transmission, Doutal "shall promptly assist Licensee in preparing and submitting those reports to the U.S. Food and Drug Administration by an alternative means until Resolution." This is helpful but vague — "promptly" and "alternative means" are not defined. Gaivan should confirm what this looks like in practice.

---

## Additional Observations (Lower Priority)

| # | Observation | Documents | Comment |
|---|---|---|---|
| A | The Agreement's § 18.6 order of precedence is: DPA → Agreement → SLS. But the SLS is incorporated into the Agreement as Schedule 2 (§ 1.3). If the SLS is "part of" the Agreement, the precedence between "Agreement" and "SLS" is circular. | Agreement §§ 1.3, 18.6 | Likely not an issue in practice because the SLS addresses different subject matter (service levels) than the main body, but the drafting is imprecise. |
| B | The NDA's non-solicitation clause (§ 12.1) runs for the Disclosure Period + 12 months = until September 16, 2027. If Gaivan wants to hire a Doutal engineer after that date, it is free to do so. | NDA § 12.1 | Not a problem, but worth noting for talent planning. |
| C | The Certificate of Insurance shows the CGL policy has a "Designated Location General Aggregate Limit" endorsement (CG 25 04), meaning the $2M general aggregate applies per location. | Certificate §§ 6.2, 13 | This is actually favorable to Gaivan — it means the aggregate limit is not shared across all of Doutal's operations. |
| D | The Guaranty requires Pentacrest to deliver audited annual financials within 120 days of fiscal year-end (§ 9.2). | Guaranty § 9.2 | Gaivan should confirm it has received Pentacrest's FY2025 financials (due by approximately June 30, 2026 if fiscal year = calendar year). If not, this is a technical default under the Guaranty. |
| E | Agreement § 7.8 limits Doutal's right to suspend services for non-payment to situations where an undisputed amount is 60+ days past written notice. | Agreement § 7.8 | Favorable to Gaivan. No action needed. |
| F | The DPA's "Data Protection Laws" definition (§ 1.1) is limited to U.S. federal and state laws. It does not include GDPR, UK GDPR, or other foreign data protection laws. | DPA § 1.1 | Consistent with the U.S.-only data location requirement (DPA § 7.1). If Gaivan ever processes EU patient data through the platform, the DPA would need to be amended. Not an issue currently based on the documents. |

---

## Items I Cannot Resolve from the Documents

1. **Whether Gaivan's September 18, 2026 Chronic Failure notice is valid despite being four days late.** This turns on Delaware law regarding waiver by conduct, the effect of Doutal's signature on the DPA (which acknowledges the notice), and whether the "deemed waived" language in SLS § 5.2 is a condition precedent or a forfeiture. I recommend obtaining a brief from Delaware counsel.

2. **The Go-Live Date.** No Implementation Plan, acceptance records, or Go-Live notification is in the folder. This is needed to confirm that the service level measurement period was in effect during May–July 2026.

3. **Whether any Security Incidents or data breaches occurred during the pre-DPA gap (February 2025 – October 2026).** The documents are silent.

4. **Pentacrest's current financial condition and any strategic plans for Doutal.** The Guaranty requires annual financials (§ 9.2), but none are in the folder.

5. **Whether Gaivan has any non-U.S. pharmacovigilance operations or Affiliates** that would be affected by the worldwide non-compete (Issue 6).

6. **The status of the $385,000 implementation fee** — whether it has been paid in full, whether all milestones were accepted, and whether any deliverables failed acceptance testing.

---

## Recommended Next Steps (Prioritized)

| Priority | Action | Owner |
|---|---|---|
| 1 | Determine Go-Live Date and confirm service levels were in effect during May–July 2026 | Gaivan project team |
| 2 | Obtain Delaware counsel's view on whether the 4-day-late Chronic Failure notice is cured by Doutal's DPA signature | Outside counsel |
| 3 | If termination is desired: send termination notice immediately, addressing the lateness issue | Gaivan Legal |
| 4 | If termination is not desired: send a "without prejudice" letter preserving all rights and demanding a service improvement plan under SLS § 8.5 | Gaivan Legal |
| 5 | Request the Implementation Plan, all Change Orders, and acceptance records from Gaivan's files | Gaivan Legal |
| 6 | Request Pentacrest's FY2025 audited financials under Guaranty § 9.2 | Gaivan Legal |
| 7 | Begin internal evaluation of alternative pharmacovigilance platforms (in parallel, without breaching § 3.4 — see Issue 6 analysis) | Gaivan PV leadership |
| 8 | Set calendar alert for July 1, 2027 (Non-Renewal Window preparation) | Gaivan Legal |
| 9 | Request Technology E&O policy endorsement naming Gaivan as additional insured | Gaivan Legal |
| 10 | Negotiate amendments to: Guaranty cap (§ 2.2), Guaranty termination on assignment (§ 6.1(b)), Assignment symmetry (Agreement §§ 17.1–17.2), Non-compete geography (§ 3.4) | Gaivan Legal (as part of broader renegotiation) |