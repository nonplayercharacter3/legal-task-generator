# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Trasur Thermal Operations, LLC – Mabind Controls, Inc. Software License: Issue Identification and Recommended Fixes

---

## 1. Exclusivity Clause Is Far Broader Than the Term Sheet

**Where:** SLA §2.5 (Exclusivity); compare Term Sheet §§5.1–5.2; SLA Schedule 1 §1.2 (definition of "Covered Facility").

**The problem.** The term sheet agreed to exclusivity for "CDU control only at the Ashburn Campus" (Term Sheet §5.1) and limited the restriction to "CDU supervisory control software" at "the Ashburn Campus" (Term Sheet §5.2). The executed SLA §2.5 instead provides:

> "During the Initial Term, Licensee shall not, and shall cause its Affiliates not to, license, **develop or deploy** any **cooling-control or thermal-management software** from or with any person other than Licensor **at any Covered Facility**."

Three deviations:

| Dimension | Term Sheet | SLA §2.5 |
|---|---|---|
| Software scope | CDU supervisory control | All "cooling-control or thermal-management software" |
| Geographic scope | Ashburn Campus | Any "Covered Facility" (defined in Schedule 1 §1.2 as any facility "wherever located" owned, leased or operated by Trasur or its Affiliates where the Software is "installed, accessed or used") |
| Activity restricted | License or deploy | License, **develop** or deploy |

The "develop" restriction could bar Trasur from building in-house thermal tools or collaborating with a university on cooling research at any facility where FlowMind is even accessed (e.g., via the hosted analytics portal under §2.1(b)). The "Covered Facility" definition is not limited to Licensed Sites; it captures any facility where the Software is "accessed or used," which could include Trasur's other data centers if personnel log into the FlowMind portal from there.

**Why it matters.** Trasur operates multiple cooling plants. If the exclusivity is read as written, it could restrict Trasur's technology choices well beyond the Ashburn Campus and beyond CDU control, for the full three-year Initial Term. This is a material competitive restriction that was not what the term sheet contemplated.

**Recommended fix.** Amend §2.5 to track the term sheet: limit the restriction to (a) CDU supervisory control software only, (b) the Ashburn Campus (i.e., the Licensed Sites in Exhibit A), and (c) delete "develop" or narrow it to "develop for deployment at the Licensed Sites." If Mabind insists on a broader scope, limit the geographic reach to Licensed Sites (not all Covered Facilities) and carve out in-house R&D that does not result in a deployed product.

---

## 2. Thermal Event Indemnity Runs Against Trasur's Interest

**Where:** SLA §10.3 (Licensee Indemnity); compare Term Sheet §14.2.

**The problem.** SLA §10.3 requires Trasur to defend and indemnify Mabind against any Third-Party Claim "arising out of or relating to any Thermal Event at a Licensed Site," including expressly "any claim by a colocation tenant or customer of Licensee." The only carve-out is "to the extent caused by Licensor's gross negligence or wilful misconduct."

A "Thermal Event" is defined broadly in §1.1 to include "any other failure or interruption of cooling." Because the FlowMind software *is* the cooling control system, a software defect that causes a cooling failure will produce a Thermal Event. In that scenario:

- A colocation tenant sues Trasur for breach of the tenant's cooling SLA.
- The tenant (or a regulator) also brings a claim against Mabind in negligence or product liability.
- Under §10.3, Trasur must defend and indemnify Mabind against that claim—even though the claim arose from Mabind's own software failing.
- Trasur can escape the indemnity only by proving Mabind's *gross* negligence or wilful misconduct, a high bar.

The term sheet (§14.2) provided only that "The Parties would negotiate any further indemnities, including for bodily injury and property damage at the Licensed Sites, in the Definitive Agreement." It did not signal that Trasur would indemnify Mabind for tenant claims caused by the software itself.

**Why it matters.** This inverts the natural risk allocation. The party that builds and maintains the control software should bear the risk that the software causes a thermal event. As drafted, Trasur carries the tenant-claim risk *and* must indemnify Mabind against the same event, with recovery from Mabind limited to the §11.1 cap (~$1.84M) for anything short of gross negligence.

**Recommended fix.** Amend §10.3 to exclude from Trasur's indemnity obligation any Thermal Event "to the extent caused by or resulting from" (i) a failure of the Software to perform in accordance with the Documentation, (ii) a breach of the Service Levels, or (iii) Licensor's negligence (not just gross negligence). Alternatively, make the indemnity mutual: each party indemnifies the other for Third-Party Claims to the extent caused by that party's negligence. At minimum, lower the carve-out threshold from "gross negligence or wilful misconduct" to "negligence or wilful misconduct."

---

## 3. Data Protection Liability Is Capped Despite the SLA's Uncapped Exception

**Where:** DPA §10.1; SLA §11.1 (cap), §11.3(b) (exception for Data Protection Obligations), §16.2(a) (order of precedence).

**The problem.** Three provisions interact:

1. **SLA §11.3(b)** provides that the liability cap in §11.1 does *not* apply to "a party's breach of its Data Protection Obligations" (defined in §1.1 as "the obligations of a party under the DPA").
2. **DPA §10.1** states: "Each party's total aggregate liability arising out of or in connection with this Addendum… shall not exceed the amount set out in Section 11.1 of the Agreement."
3. **SLA §16.2(a)** provides that for "the processing of Personal Data or liability therefor, the DPA shall prevail."

Read together, the DPA's cap (which incorporates the §11.1 amount of ~$1.84M) prevails over the SLA's exclusion of Data Protection Obligations from the cap. The result: if a Security Incident exposes badge-access records, credentials, or shift data of Trasur's technicians, Trasur's recovery from Mabind is capped at roughly $1.84M—regardless of regulatory fines (e.g., under the Virginia CDPA), notification costs, or third-party claims.

**Why it matters.** The Personal Data at issue includes security-sensitive information (credentials, badge-access events, door and zone identifiers—DPA Annex 1, §6). A breach could trigger Virginia CDPA enforcement, individual claims, and contractual obligations to colocation tenants who may require breach notification. Costs can easily exceed $1.84M. The cap was likely intended to apply to general commercial liability, not to data protection, where statutory exposure is open-ended.

**Recommended fix.** Amend DPA §10.1 to provide that the cap does not apply to (a) Licensor's breach of its obligations under Sections 6 (Security), 7 (Security Incidents), or 11 (Return and Deletion) of the DPA, or (b) Licensor's indemnification obligations, or (c) fines or penalties imposed on Licensee by a Regulator to the extent resulting from Licensor's breach. Alternatively, add a super-cap for data protection liability (e.g., 2× or 3× the general cap, or a fixed dollar amount tied to the Technology E&O insurance limit of $10M).

---

## 4. Kestrune Sub-processor: Missed Objection Window Creates Ambiguity

**Where:** SLA §9.4; DPA Recital C; DPA Annex 3 (Kestrune row: "Disputed; not approved by Licensee").

**The problem.** The timeline:

| Date | Event |
|---|---|
| April 1, 2026 | Mabind notifies Trasur of intent to engage Kestrune (DPA Recital C) |
| April 16, 2026 | 15-day objection window under SLA §9.4 expires |
| May 4, 2026 | Trasur objects in writing (DPA Recital C) |
| May 18, 2026 | DPA executed; Kestrune listed as "Disputed; not approved" (Annex 3) |

SLA §9.4 provides: "Any new Sub-processor to which Licensee does not object in writing within that period [15 days] shall be **deemed approved**." Trasur's objection on May 4 was 33 days after the April 1 notice—18 days outside the window. On the plain language of §9.4, Kestrune is deemed approved, and Trasur's right to terminate under §9.4 (if the objection is not resolved) has been lost.

However, the DPA—executed 14 days *after* the missed deadline—records the objection as still "under discussion" and lists Kestrune as "Disputed; not approved by Licensee." Recital C states the DPA is entered "without prejudice to that objection." This creates a direct conflict: §9.4 says Kestrune is deemed approved; the DPA says it is not approved and the dispute is live.

Under SLA §16.2(a), the DPA prevails for "the processing of Personal Data or liability therefor." One could argue the DPA's characterization of Kestrune's status controls for data-processing purposes. But §9.4's deemed-approval mechanism is a general contractual provision, not solely a data-protection one, and §16.2(b) provides that "in all other respects, this Agreement shall prevail over the Schedules and the DPA."

**Why it matters.** If Kestrune is deemed approved, Trasur cannot block its engagement or terminate for the sub-processor change. If Kestrune is not approved, Mabind may be in breach of §9.4 by engaging a sub-processor that Trasur has not accepted. Either way, the uncertainty is unworkable for a live deployment. Kestrune is listed as providing "Cloud hosting services for the Hosted Platform"—the same function as the existing primary host, Corvanta. If Kestrune is in fact hosting Personal Data, the DPA's security and location obligations apply to it, but Trasur has not affirmatively approved it.

**Recommended fix.** Execute a short side letter or amendment that (a) confirms whether Kestrune is or is not an approved Sub-processor, (b) if not approved, sets a deadline by which Mabind must either withdraw Kestrune or obtain Trasur's approval, and (c) clarifies that the DPA Annex 3 status is the operative record. Going forward, calendar the 15-day objection window the day any sub-processor notice is received so the deadline is not missed again.

---

## 5. Aggregated Data: Third-Party Disclosure Permitted Beyond Term Sheet

**Where:** SLA §6.4(c); compare Term Sheet §10.3.

**The problem.** Term Sheet §10.3 provided: "Mabind may use aggregated and de-identified telemetry to improve FlowMind, provided that the data contains no personal data and cannot identify Trasur, any Trasur site or any Trasur tenant." It authorized *use to improve the software*, not disclosure to third parties.

SLA §6.4 adds: "Licensor shall not sell Aggregated Data or disclose it to any third party, other than in a form combined with data from at least five (5) other unrelated licensees."

Once Mabind has five other data-center cooling customers (a plausible scenario in the colocation market), it can share Trasur's aggregated thermal data—capacity, utilization patterns, setpoint ranges, alarm frequencies—with those third parties or with other recipients, so long as the combined dataset contains data from at least five unrelated licensees and cannot "reasonably be used to identify" Trasur.

**Why it matters.** Even aggregated and de-identified thermal data can reveal commercially sensitive information: the size and density of Trasur's IT loads, its cooling architecture, its operational patterns, and potentially the identity of its colocation tenants (if a tenant's load signature is distinctive). In a competitive market, this data has value to other data center operators, equipment vendors, and real estate investors.

**Recommended fix.** Amend §6.4 to (a) delete the third-party disclosure right entirely, limiting Mabind to internal use for software improvement; or (b) if disclosure is retained, require that the combined dataset contain data from at least ten (not five) unrelated licensees, that the data be statistically aggregated (not merely de-identified), and that Trasur receive prior written notice of any disclosure with the identity of the recipient and the categories of data shared. Add a right to object on reasonable commercial-confidentiality grounds.

---

## 6. One-Way Assignment: Mabind Can Transfer Freely; Trasur Cannot

**Where:** SLA §15.1 (Licensee assignment requires Licensor consent) vs. §15.2 (Licensor may assign to any Affiliate or successor without consent).

**The problem.** Trasur cannot assign the Agreement—whether by merger, change of control, or operation of law—without Mabind's prior written consent (§15.1). Mabind can assign to any Affiliate or to "any successor to all or any part of its business" without Trasur's consent (§15.2), with only 30 days' after-the-fact notice.

The term sheet (§18.1) said the parties "would address assignment and change of control in the Definitive Agreement" without specifying the direction of the restriction.

**Why it matters.** If Mabind is acquired by a competitor of Trasur, by a financially weaker entity, or by a company that deprioritizes the FlowMind product line, Trasur has no consent right and no termination trigger. The software controls critical cooling infrastructure; the identity and capability of the licensor matters. Conversely, if Trasur is acquired (e.g., by a larger data center operator), it cannot transfer the Agreement to the acquirer without Mabind's consent, giving Mabind leverage in any Trasur M&A transaction.

**Recommended fix.** Amend §15.2 to require that (a) the assignee assumes all obligations under the Agreement in writing, (b) the assignee has financial and technical capability substantially equivalent to Mabind's, and (c) Trasur may terminate the Agreement (with a pro-rata refund) if the assignment is to a direct competitor of Trasur or if the assignee materially fails to perform within 60 days after the assignment. Reciprocally, amend §15.1 to permit assignment to an Affiliate or successor in a merger or change of control without consent, subject to notice.

---

## 7. Claims-Made Technology E&O: Continuity Risk Not Contractually Secured

**Where:** Cover Letter §§6.1, 6.5; SLA §12.1(b), §12.3.

**The problem.** The Technology E&O policy (Arlenford Specialty, $10M) is written on a **claims-made and reported** basis (Cover Letter §6.1). It responds only to claims "first made against Mabind and reported to the insurer during the policy period." The retroactive date is January 1, 2019 (§6.2).

Cover Letter §6.5 states: "Mabind has **told us that it intends** to renew the policy each year, keeping the January 1, 2019 retroactive date." This is the broker's characterization of Mabind's stated intention. It is not a contractual obligation running to Trasur.

SLA §12.3 requires 30 days' notice of "cancellation, non-renewal or material reduction of the required coverage." A change in the retroactive date (e.g., resetting it to the new policy inception date) could be argued to be a "material reduction," but the line is not clear. If Mabind lets the current policy lapse and replaces it with a new policy having a later retroactive date, claims arising from wrongful acts between January 1, 2019 and the new retroactive date would be uninsured.

**Why it matters.** A software defect that causes a thermal event in month 14 of the contract might not be discovered or claimed until month 20, after a policy renewal. If the renewed policy has a later retroactive date, the claim falls in the gap. Trasur's tenant would look to Trasur; Trasur's recovery from Mabind would be limited by the §11.1 cap; and Mabind's insurance might not respond.

**Recommended fix.** Add a provision to §12 (or a side letter) requiring Mabind to (a) maintain the Technology E&O policy on a claims-made form with a retroactive date no later than January 1, 2019 (or the original retroactive date) for the Term plus two years, (b) if the policy is replaced, ensure the replacement has a retroactive date no later than the outgoing policy's retroactive date, and (c) provide Trasur a copy of the renewal declarations page each year confirming the retroactive date. Treat any reset of the retroactive date as a "material reduction" triggering the 30-day notice in §12.3 and giving Trasur the right to require an extended reporting period of at least two years at Mabind's expense.

---

## 8. Service Credits Erode the Liability Cap

**Where:** SLA §11.4; §3.4 (set-off); Schedule 1 §8.4 (monthly maximum 35% of Monthly Fee).

**The problem.** SLA §11.4 provides: "Service credits issued under the Service Level Schedule count toward the cap in Section 11.1." Section 3.4 adds that "any service credit paid or credited shall be set off against any damages later awarded to Licensee for the same failure."

The Monthly Fee is $1,840,000 ÷ 12 ≈ $153,333. The maximum monthly service credit is 35% of that, or ≈ $53,667. If service credits are issued in, say, four months of a contract year, approximately $214,668 is consumed from the $1,840,000 annual cap before any damages claim is even assessed.

**Why it matters.** In a year with chronic service level failures (the kind that might also trigger a Chronic Failure termination under Schedule 1 §9), the service credits reduce the pool available for Trasur to recover actual damages (e.g., costs of emergency workarounds, tenant credits passed through, reputational harm). The double effect—set-off against same-failure damages *and* counting toward the global cap—compounds the reduction.

**Recommended fix.** Amend §11.4 to provide that service credits do not count toward the cap in §11.1. Service credits are already a form of compensation for the specific failure; they should not also reduce the ceiling for other losses. If Mabind resists, at minimum provide that service credits issued for a given failure are set off against damages for *that same failure* (per §3.4) but do not reduce the cap available for *other* failures or claims.

---

## 9. Security Patch "Prompt Deployment" Tension with Change Management

**Where:** SLA §3.5 (second sentence); EHS Letter §§7.1–7.3 (MOP and CAB process).

**The problem.** SLA §3.5 provides that Trasur "may decide when to deploy Updates to on-premises components, **except that Licensor may require prompt deployment of security patches that address critical vulnerabilities**." The EHS Letter §7.2 requires that any work on live control systems be performed under an MOP submitted to the Change Advisory Board at least 10 Business Days before the work date. The CAB meets Tuesdays and Thursdays (§7.3).

"Prompt" is undefined. If Mabind declares a vulnerability "critical" and demands deployment within 48 hours, but Trasur's change management process requires a 10-Business-Day MOP review, the two provisions are in direct conflict. Trasur is caught between its contractual obligation to deploy "promptly" and its safety obligation not to work on live cooling equipment without an approved MOP.

**Why it matters.** In practice, this is most likely to arise during the implementation and early operations phase, when the system is new and any change carries elevated risk. If Trasur deploys a patch outside the CAB process to meet the "prompt" requirement and something goes wrong, it has waived its own safety controls. If it follows the CAB process and misses Mabind's "prompt" deadline, it is technically in breach of §3.5.

**Recommended fix.** Amend §3.5 to provide that "prompt deployment" means deployment within the timeframe established by Licensee's change-management process for security-critical changes, provided that timeframe does not exceed five (5) Business Days from Licensor's request. Add that Licensor's request shall include the vulnerability details, the CVSS score (or equivalent), and the specific risk if unpatched, so that Trasur's CAB can make an informed risk-based decision. Confirm that the EHS Letter §7.4 emergency-change process (with retrospective MOP within 2 Business Days) is the appropriate mechanism for truly urgent patches.

---

## 10. Insurance: Umbrella Does Not Excess the Technology E&O

**Where:** SLA §12.1(e); Cover Letter §3.6; Annex C (last row of §12.1(e) comparison).

**The problem.** SLA §12.1(e) requires umbrella coverage "sitting over the policies in clauses (a), (c) and (d)"—i.e., CGL, Workers' Comp/EL, and Auto. It does not require the umbrella to excess the Technology E&O policy (clause (b)). The cover letter confirms: "It does not sit over the Technology Errors and Omissions policy, which has its own limits" (§3.6).

This means the Technology E&O / cyber coverage is a standalone $10M limit with no excess layer above it. If a single cyber event or software failure results in a loss exceeding $10M (e.g., a catastrophic thermal event causing multi-tenant damages plus regulatory action plus breach response), the excess above $10M is uninsured.

**Why it matters.** The $10M limit is adequate for most scenarios, but for a critical-infrastructure software provider serving a live data center campus with multiple colocation tenants, a worst-case event could exceed it. The absence of an umbrella layer over the Technology E&O is a gap in the insurance tower.

**Recommended fix.** This is consistent with the Agreement as drafted, so it is not a discrepancy to correct. However, flag it to the client as a risk-retention point. If the client wants additional comfort, negotiate an amendment to §12.1(e) to add the Technology E&O policy to the list of underlying policies over which the umbrella sits, increasing the effective cyber tower to $15M. Alternatively, accept the $10M limit as the negotiated risk allocation and ensure the §11.1 cap and §10.3 indemnity (see Issue 2 above) are addressed so that Trasur is not left holding uninsured losses.

---

## Summary Table

| # | Issue | Document / Section | Severity |
|---|---|---|---|
| 1 | Exclusivity scope broader than term sheet | SLA §2.5; Schedule 1 §1.2 | High |
| 2 | Thermal event indemnity favors Mabind | SLA §10.3 | High |
| 3 | Data protection liability capped despite SLA exception | DPA §10.1; SLA §§11.3(b), 16.2(a) | High |
| 4 | Kestrune sub-processor: missed objection window | SLA §9.4; DPA Recital C, Annex 3 | High |
| 5 | Aggregated data third-party disclosure | SLA §6.4 | Medium |
| 6 | One-way assignment | SLA §§15.1–15.2 | Medium |
| 7 | Claims-made E&O continuity risk | Cover Letter §6.5; SLA §12.3 | Medium |
| 8 | Service credits erode liability cap | SLA §§11.4, 3.4 | Medium |
| 9 | "Prompt deployment" vs. change management | SLA §3.5; EHS Letter §§7.1–7.3 | Low–Medium |
| 10 | No umbrella over Technology E&O | SLA §12.1(e); Cover Letter §3.6 | Low (awareness) |

Issues 1–4 should be raised with Mabind before the implementation timeline in Exhibit B proceeds (Phase 2 Integration target: June 30, 2026). Issues 5–8 can be addressed in a cleanup amendment. Issues 9–10 are operational awareness points for the client's site and risk teams.