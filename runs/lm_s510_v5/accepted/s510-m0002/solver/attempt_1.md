# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Vapax Dental Partners, LLC / Kamer Clinical Software, Inc. — Review of Transaction Documents: Identified Issues and Recommended Fixes

---

## Summary

I have reviewed all ten documents in the matter folder. I have identified **fifteen issues** ranging from critical drafting errors that would render the software contractually unusable to moderate gaps in risk allocation. The three most urgent items are: (1) the Order Form's definition of "Authorized User" contradicts the Term Sheet and would exclude most of the staff who actually need to use the system; (2) the Side Letter's amendment to the DPA's definition of "Security Incident" narrows coverage in a way that creates gaps in breach notification, liability cap exclusions, and audit rights; and (3) there is no data-breach indemnity from Kamer, leaving Vapax exposed to patient and regulator claims with only a cost-reimbursement obligation.

Details follow, organized by severity.

---

## Issue 1 — Order Form "Authorized User" Definition Excludes Most Actual Users

**Where:** Order Form §2.1; compare Term Sheet §4.3 and License Agreement §1.

**The problem.** The Order Form defines "Authorized User" as:

> "an individual who is a dentist, dental hygienist or dental assistant, who holds a current state license, certification or registration required to practice in that capacity in the state in which the relevant Licensed Site is located, and who is employed by Customer at a Licensed Site."

This excludes front-desk staff, scheduling coordinators, central billing personnel, administrative staff, and Vapax's outsourced revenue-cycle contractor. It also excludes contractors (the definition requires being "employed by Customer") and, read strictly, employees of Vapax's affiliated professional corporations (who are not "employed by Customer" but by the Affiliate).

The Term Sheet §4.3 expressly contemplates the opposite:

> "Customer's users will include its dentists, hygienists and clinical assistants, together with front-desk, scheduling, central billing and administrative personnel, and Customer's outsourced revenue-cycle contractor."

Under License Agreement §17.3(b), the Order Form controls "with respect to the scope of the license, quantities and Fees, including… the number and categories of Authorized Users." So the narrow Order Form definition prevails over the broader License Agreement definition in §1.

**Why it matters.** If the Order Form definition controls, then:

- Front-desk staff cannot legally schedule appointments in the system.
- Billing staff cannot submit claims or post payments.
- The revenue-cycle contractor cannot access the system at all.
- Any use by these individuals is a "material breach" under License Agreement §3.2 ("Any access to or use of the Software by a person who is not an Authorized User constitutes a material breach of this Agreement").
- Vapax would be in ongoing material breach the moment its non-clinical staff log in, exposing it to termination under §13.3 and potentially voiding its own rights.

In practical terms, the software would be unusable for its core administrative and billing functions.

**Recommended fix.** Amend Order Form §2.1 to conform to the Term Sheet. The definition should read substantially as follows:

> "'Authorized User' means any employee, contractor, or agent of Customer or its Affiliates whom Customer authorizes to access and use the Software at a Licensed Site, including clinical staff, front-desk and scheduling personnel, central billing and revenue-cycle staff (including any outsourced revenue-cycle contractor), and administrative personnel."

Delete the licensure and employment requirements. Add a sentence confirming that the site-based enterprise pricing in §2.2 is not per-user and that no additional fees apply for the categories of users described.

---

## Issue 2 — Side Letter Narrows "Security Incident" Definition, Creating Gaps in Notification, Liability, and Audit Rights

**Where:** Side Letter §2.1 (replacing DPA §1.1); compare original DPA §1.1, DPA §5.1, License Agreement §7.6, License Agreement §11.4(b), and DPA §7.2.

**The problem.** The original DPA §1.1 defined "Security Incident" as:

> "any breach of security leading to unauthorized access to Customer Data processed by Licensor **or any Subprocessor**."

The Side Letter replaces this with:

> "any breach of security leading to the accidental or unlawful destruction, loss or alteration of, or unauthorized disclosure of or access to, Customer Data **within Licensor's production environment**."

Two material narrowings result:

1. **Subprocessor environments are excluded.** A breach at Granitefield's backup vault in New Albany, Ohio—or at Northvale's DR site—would not be a "Security Incident" under the amended definition because it occurs in a subprocessor's environment, not "Licensor's production environment."

2. **Non-production environments are excluded.** The DPA and License Agreement contemplate that Customer Data resides in production, staging, backup, and disaster-recovery environments (see DPA Annex B §6.1; License Agreement §4.7). A breach in any of those non-production environments falls outside the amended definition.

**Why it matters.** The defined term "Security Incident" is used in:

- **License Agreement §7.6** (notification and cost reimbursement): "Licensor shall notify Customer of Security Incidents… Licensor shall reimburse Customer for the reasonable costs… to the extent required by Applicable Law." If a breach at Granitefield is not a "Security Incident," this reimbursement obligation may not be triggered.

- **License Agreement §11.4(b)** (liability cap exclusion): The cap in §11.3 does not apply to "damages arising from a Security Incident." If the term is narrowed, damages from a subprocessor breach may fall *within* the ~$684,000 cap rather than being uncapped.

- **DPA §7.2** (customer audit rights): Customer may audit "following an event reported under Section 5.1." While DPA §5.1 uses its own broader language (not the defined term), the internal inconsistency creates dispute risk. Kamer could argue that a subprocessor-environment event is not a "Security Incident" and resist audit.

- **DPA §5.1** (48-hour notification): This section uses independent language ("any actual or reasonably suspected unauthorized access to… Customer Data") and explicitly states it "applies whether the event occurs within systems operated by Licensor or within systems operated by any Subprocessor." So §5.1 likely still covers subprocessor events. But the conflict between §5.1's broad trigger and §1.1's narrow definition is a drafting error that invites litigation.

The Side Letter §2.2 justification—that the change "conforms" the DPA to Kamer's internal security documentation—actually raises a red flag: if Kamer's SOC 2 report and incident response plan only cover "production environment" events, Kamer may not have tested or documented its response to a breach in its backup or DR infrastructure.

**Recommended fix.**

1. Delete Side Letter §2.1 in its entirety. Restore the original DPA §1.1 definition, or replace it with a definition that expressly covers all environments in which Customer Data is Processed, including subprocessor, backup, DR, and staging environments.

2. If Kamer insists on conforming to its internal terminology, the correct fix is to broaden Kamer's internal definitions (and its SOC 2 scope) to cover all environments, not to narrow the contractual definition to match a gap in Kamer's operations.

3. Add a clarifying sentence to DPA §1.1: "For the avoidance of doubt, a Security Incident includes any event occurring in systems operated by any Subprocessor, and in any production, staging, backup, or disaster-recovery environment in which Customer Data is Processed or stored."

4. Confirm that License Agreement §11.4(b) and §7.6 are intended to apply to all Security Incidents regardless of where they occur.

---

## Issue 3 — No Data-Breach Indemnity from Licensor

**Where:** License Agreement §10 (Indemnification); Term Sheet §11.5 (open item); DPA §5 (notification and cooperation only).

**The problem.** The License Agreement contains only two indemnities:

- §10.1: Licensor indemnifies Customer for third-party **IP infringement** claims.
- §10.2: Customer indemnifies Licensor for **all** third-party claims "arising out of or relating to use of the Software by Customer or any Authorized User, **regardless of the cause**."

There is no provision in which Licensor indemnifies Customer for third-party claims arising from a data breach, HIPAA violation, or Licensor's negligence in protecting Customer Data. The only financial protection for a breach is:

- License Agreement §7.6: Licensor "reimburses" Vapax for response costs "to the extent required by Applicable Law" (not all reasonable costs, and not third-party damages).
- License Agreement §11.4(b): Security Incident damages are excluded from the liability cap (so Vapax can recover uncapped direct damages from Kamer for a breach—but must prove Kamer's fault).
- DPA §5: Notification, investigation, and cooperation obligations (not financial remedies).

The Term Sheet §11.5 flagged this as an open item: "Any other indemnities to be given by either party will be addressed in the Definitive Agreements." It was never resolved.

**Why it matters.** As the covered entity, Vapax bears primary regulatory and litigation exposure for a breach. Patients, state AGs, and HHS OCR will look to Vapax first. In a significant breach:

- Patients may sue Vapax for negligence or breach of the implied duty of confidentiality.
- State attorneys general may bring enforcement actions.
- HHS may impose civil monetary penalties.
- Vapax's own cyber insurance (if any) may have subrogation rights against Kamer, but Vapax has no contractual indemnity to assert.

Vapax's only recourse is to sue Kamer for direct damages (negligence, breach of contract), prove fault, and hope the damages are characterized as arising from a "Security Incident" (uncapped) rather than ordinary breach (capped at ~$684,000). Given Issue 2, that characterization is now contested.

**Recommended fix.** Add a new §10.3 to the License Agreement:

> "Licensor shall defend, indemnify, and hold harmless the Customer Indemnitees from and against any third-party claim, suit, or proceeding, and any regulatory fine, penalty, or assessment, to the extent arising from or relating to (a) a Security Incident caused by Licensor's or any Subprocessor's breach of the DPA or the security obligations in Section 7.4 of this Agreement, or (b) Licensor's failure to comply with its obligations under HIPAA or other Applicable Data Protection Law. This indemnity is in addition to, and not limited by, the cost-reimbursement obligation in Section 7.6."

Make this indemnity subject to the same procedure in §10.5 but exclude it from the liability cap in §11.3 (add to §11.4).

---

## Issue 4 — DPA Governing Law and Jurisdiction Inconsistent with License Agreement

**Where:** DPA §§11.1–11.2 (New York law; New York County courts); License Agreement §17.1 (Delaware law; Wilmington, Delaware courts).

**The problem.** The DPA selects New York law and exclusive jurisdiction in New York County. Every other document in the Agreement—License Agreement, Order Form, Quality Agreement, Parent Guaranty, Side Letter—selects Delaware law and Wilmington, Delaware. The Term Sheet §13.3 contemplated a single governing law (Delaware) for the transaction.

**Why it matters.**

- **Split proceedings.** If a data breach gives rise to both a contract claim under the License Agreement (e.g., availability failure, service credits) and a data-protection claim under the DPA (e.g., failure to notify, security measure violations), the claims would be subject to different governing laws and potentially different forums. Vapax could be forced to litigate in two jurisdictions.
- **Conflicting interpretations.** New York and Delaware courts may interpret key terms (e.g., "material breach," "reasonable care," "consequential damages") differently. The DPA controls over the License Agreement for "personal data matters" under §17.3(a), so a New York interpretation of a DPA term could conflict with a Delaware interpretation of the same concept in the License Agreement.
- **Practical burden.** Vapax is headquartered in Pennsylvania. Litigating in New York County is more convenient than Wilmington, Delaware, but the inconsistency means Vapax's counsel must manage two potential forums.
- **Parent Guaranty mismatch.** The Guaranty is governed by Delaware law (§13.1) and covers obligations "under or in connection with the Agreement." If a DPA obligation is interpreted under New York law, the Guarantor (also a Delaware entity, sued in Delaware) might argue the underlying obligation is different from what it guaranteed.

**Recommended fix.** Amend DPA §11.1 to Delaware law and §11.2 to Wilmington, Delaware, conforming to the rest of the Agreement. If Kamer insists on New York for the DPA (perhaps because its privacy counsel is New York-based), at minimum add a provision that, in the event of a conflict between the DPA and the License Agreement on a point of contract interpretation (as distinct from data-protection substance), the License Agreement's governing law controls.

---

## Issue 5 — Vapax Is Not an Additional Insured Under Technology E&O or Cyber Policies

**Where:** Certificate of Insurance §5.2 (Addl Insd column: "N" for both Tech E&O and Cyber); Schedule A (endorsements add Kamer Holdings and Kamer Support Services LLC as "Additional Named Insureds" but not Vapax).

**The problem.** The certificate shows:

| Policy | Additional Insured? |
|---|---|
| Commercial General Liability | Yes |
| Automobile Liability | Yes |
| Umbrella | Yes |
| Workers' Comp | N/A |
| **Technology E&O** | **No** |
| **Cyber Liability** | **No** |

Vapax is an additional insured under the CGL, Auto, and Umbrella policies (relevant for bodily injury or property damage at a clinic during on-site implementation). But it is **not** an additional insured under the two policies most relevant to this transaction: Technology E&O (covering software failures) and Cyber (covering data breaches).

**Why it matters.** In a data breach or software failure:

- Vapax cannot file a claim directly under Kamer's cyber or tech E&O policies.
- Vapax must pursue Kamer contractually (and the Guarantor), then hope Kamer's insurer responds.
- If Kamer is insolvent or the claim exceeds the liability cap, Vapax has no direct access to the insurance proceeds.
- The $10M cyber policy and $5M tech E&O policy are the primary financial backstops for the risks this contract creates, and Vapax has no direct right to them.

**Recommended fix.** Request that Kamer add Vapax (and its Affiliates) as additional insureds under the Technology E&O and Cyber policies, or alternatively require Kamer to name Vapax as a "loss payee" or provide a direct right to make claims under those policies for losses arising from the Agreement. If Kamer resists (additional insured status on claims-made tech/cyber policies is uncommon), negotiate:

1. A requirement that Kamer's cyber policy include Vapax as a "covered entity" or "insured" for purposes of first-party breach response costs (forensics, notification, credit monitoring) incurred by Vapax.
2. A contractual obligation that Kamer maintain the policies for the full Term plus two years and provide Vapax with direct access to the policy forms (not just the certificate).
3. Confirmation that the Parent Guaranty covers any amounts Kamer's insurer pays on Kamer's behalf (so Vapax is not left chasing a guarantor for what the insurer already paid).

---

## Issue 6 — Customer Indemnity in License Agreement §10.2 Is Overly Broad

**Where:** License Agreement §10.2.

**The problem.** Vapax indemnifies Kamer for "all third-party claims, suits and proceedings… arising out of or relating to use of the Software by Customer or any Authorized User, **regardless of the cause**."

The phrase "regardless of the cause" means Vapax must indemnify Kamer even when the claim is caused by Kamer's own defective software. For example, if a billing-module error causes Kamer to submit incorrect claims to an insurance payer, and the payer sues Kamer for overpayment, Vapax would have to indemnify Kamer—even though the root cause was Kamer's software defect.

**Why it matters.** This inverts the normal risk allocation. The party that builds and maintains the software should bear the risk of claims caused by the software's defects. As drafted, Vapax carries that risk.

**Recommended fix.** Delete "regardless of the cause." Replace with:

> "…arising out of or relating to (a) Customer's or an Authorized User's negligent or wrongful use of the Software in a manner not contemplated by the Documentation, or (b) Customer's violation of Section 3.1 (Use Restrictions)."

This preserves Kamer's protection against customer misuse while ensuring Kamer bears the risk of its own product defects.

---

## Issue 7 — Parent Guarantor Can Assert Licensor's Defenses, Including the Liability Cap

**Where:** Parent Guaranty §2.5.

**The problem.** The Guaranty is styled as "absolute, unconditional and irrevocable" (§2.1) and a "guaranty of payment, not collection" (§2.2). But §2.5 provides:

> "The Guarantor may assert against Customer any defense to the Guaranteed Obligations that Licensor could assert under the terms of the Agreement."

This includes the liability cap in License Agreement §11.3 (~$684,000). So if Vapax makes a demand on Kamer Holdings for $5M in breach-related damages, Kamer Holdings can respond: "Kamer's liability is capped at $684,000, and we assert that cap as our defense."

The cap exclusion for Security Incidents (§11.4(b)) helps, but only if the event qualifies as a "Security Incident"—which, per Issue 2, is now a contested question.

**Why it matters.** The entire purpose of the Parent Guaranty is to give Vapax a creditworthy obligor behind the potentially undercapitalized subsidiary. If the guarantor can invoke the subsidiary's contractual defenses (including the cap), the guaranty provides less protection than it appears. In a worst-case scenario (major data breach at a subprocessor, disputed "Security Incident" characterization), Vapax's recovery from Kamer Holdings could be limited to ~$684,000.

**Recommended fix.** Amend Guaranty §2.5 to exclude the liability cap and the consequential-damages waiver from the defenses the Guarantor may assert:

> "The Guarantor may assert against Customer any defense to the Guaranteed Obligations that Licensor could assert under the terms of the Agreement, **other than** (a) the limitations and exclusions in Section 11 of the License Agreement, and (b) any defense based on the characterization of an event as not constituting a 'Security Incident' where the event involved unauthorized access to, or destruction, loss, alteration or disclosure of, Customer Data."

Alternatively, add to §11.4 of the License Agreement: "The limitations in this Section 11 do not apply to any obligation of Licensor that is Guaranteed under the Parent Guaranty."

---

## Issue 8 — Side Letter Is Not Part of the Defined "Agreement"

**Where:** License Agreement §1 (definition of "Agreement"); Side Letter §9.1; Parent Guaranty §1.1 (definition of "Agreement").

**The problem.** The License Agreement defines "Agreement" as "collectively, this License Agreement, the Order Form, the DPA and the Quality Agreement." The Side Letter is not included. The Parent Guaranty's definition of "Agreement" (Guaranty §1.1) also lists only those four documents.

The Side Letter §9.1 states it is "supplemental to the Agreement" and that "nothing in this Side Letter amends the License Agreement, the Order Form, the DPA or the Quality Agreement" except for the DPA definition in §2. Side Letter §9.2 attempts to bridge the gap for the Guaranty: "The obligations of Licensor under this Side Letter are obligations of Licensor under or in connection with the Agreement for the purposes of the Parent Guaranty."

**Why it matters.**

- **Guaranty coverage.** The Guaranty covers obligations "under or in connection with the Agreement." Side Letter obligations (e.g., the 12 additional training days, key-personnel continuity, legacy vendor coordination) are arguably "in connection with" the Agreement, but the circularity of §9.2 (Side Letter says its obligations are "under the Agreement" for Guaranty purposes, but the Agreement doesn't include the Side Letter) creates an avoidable ambiguity.
- **Order of precedence.** License Agreement §17.3 sets out the precedence among the four documents. The Side Letter's position is unclear. If the Side Letter conflicts with the Order Form (as it does on training, per Side Letter §5 vs. Order Form §5.3), which controls?
- **Survival.** License Agreement §14.6 lists surviving provisions. The Side Letter's survival is addressed in its own §9.3, but if the Side Letter isn't part of the "Agreement," its survival clause may be harder to enforce.

**Recommended fix.** Add the Side Letter to the definition of "Agreement" in License Agreement §1 (and conforming references in the Guaranty §1.1). Alternatively, add a sentence to Side Letter §9.1: "This Side Letter forms part of the Agreement as defined in Section 1 of the License Agreement, and Section 17.3 of the License Agreement applies to it, with this Side Letter having precedence over the Order Form and the Quality Agreement but subordinate to the DPA for personal data matters."

---

## Issue 9 — Disaster Recovery Runbook Not Finalized at Time of Subprocessor Notice

**Where:** Subprocessor Notice, Attachment 2, Finding (b); Attachment 4, Phase "Pre-transition readiness."

**The problem.** The due-diligence summary states:

> "Granitefield's standard disaster recovery runbook did not include a Licensor-specific contact escalation path. A joint runbook has been prepared and **will be finalized during the transition** described in Attachment 4."

The transition begins January 4, 2027. The parallel-operation phase runs January 15–February 28, 2027. During this entire period, Customer Data will be stored at Granitefield, but the DR runbook governing how to restore from that environment will not be finalized until the transition is complete.

**Why it matters.** If a disaster occurs during the parallel-operation window (e.g., a ransomware attack on the production environment at Northvale), the DR procedure for restoring from Granitefield would be based on an unfinalized runbook. The 4-hour RPO / 8-hour RTO commitments in License Agreement §4.7 would be at risk. For a 41-site dental operation, an 8-hour recovery target that is not yet tested against a finalized procedure is unacceptable.

**Recommended fix.**

1. Require Kamer to deliver the finalized joint DR runbook to Vapax **before** the initial seeding phase begins (i.e., before January 4, 2027), for Vapax's review and approval.
2. Require a full DR test from the Granitefield environment **before** cutover (March 1, 2027), with results delivered to Vapax. The transition plan already contemplates "restore validation" by February 15, 2027—confirm this is a full restore, not a partial test.
3. Add a condition to the transition: if the restore validation fails or the runbook is not finalized, cutover does not proceed and Northvale remains the backup/DR provider.

---

## Issue 10 — DPA §3.7 AI/ML Language Is Ambiguous

**Where:** DPA §3.7.

**The problem.** The provision states:

> "Licensor shall not use Customer Data for marketing, for training any machine-learning or artificial intelligence model **other than for Customer's exclusive use**, or for any purpose other than providing the Services."

The phrase "other than for Customer's exclusive use" creates two possible readings:

- **Reading A (permissive):** Kamer may train AI models on Vapax's data, so long as the resulting model or feature is made available exclusively to Vapax and not to other customers.
- **Reading B (prohibitive):** Kamer may not train AI models on Vapax's data at all, except in the narrow case where the training is for a feature that Vapax exclusively uses (e.g., a custom configuration).

**Why it matters.** Under Reading A, Kamer could use Vapax's clinical data (including de-identified data, per DPA §3.6) to train an AI model that improves its product, then offer that improved product to Vapax exclusively. This raises concerns:

- Vapax's patients' data (even de-identified) is being used to develop a commercial product.
- "Exclusive use" is not defined—does it mean only Vapax can access the feature, or that the model was trained only on Vapax's data?
- If Kamer later acquires another dental group, is the feature still "exclusive" to Vapax?

**Recommended fix.** Replace with unambiguous language:

> "Licensor shall not use Customer Data, whether in identified or de-identified form, to train, develop, test, or improve any machine-learning model, artificial-intelligence algorithm, or analogous technology, except with Customer's prior written consent in each instance. Any such consent may specify the scope, purpose, and duration of the permitted use."

If Kamer needs the ability to improve the Software using aggregate, anonymized usage patterns, that should be addressed separately in License Agreement §7.8 (Usage Data) with a clear standard that no patient-identifiable or clinical information is included.

---

## Issue 11 — No Convenience Termination in a 36-Month Commitment

**Where:** License Agreement §§13.1–13.6; §6.1 (fees "non-cancellable and non-refundable").

**The problem.** The Initial Term is 36 months. Fees are non-cancellable and non-refundable (§6.1). Termination is available only for: material breach (with 30-day cure), chronic availability failure, insolvency, regulatory change, exclusion from federal programs, force majeure >10 days, or DPA material violation. There is no termination for convenience.

**Why it matters.** If Vapax's business strategy changes (e.g., it decides to bring scheduling in-house, consolidates sites below a threshold that makes the enterprise price uneconomical, or a competitor offers materially better terms), Vapax is locked in for up to 36 months with no exit. The only leverage is to argue a "material breach" or to wait for the 90-day non-renewal notice window at the end of the term.

For a 41-site operator paying $684,000/year, this is a $2M+ commitment with no off-ramp.

**Recommended fix.** Negotiate a termination-for-convenience right effective after month 12 (or month 18), exercisable on 180 days' written notice, with a declining early-termination fee (e.g., 50% of remaining subscription fees if exercised in year 1; 25% if exercised in year 2; 0% if exercised in year 3). Alternatively, if Kamer will not agree to convenience termination, negotiate a most-favored-customer clause or a price-matching right that gives Vapax leverage if the market shifts.

---

## Issue 12 — Transition Period Request Deadline Is Too Short

**Where:** License Agreement §14.2.

**The problem.** Vapax must request the 180-day Transition Period "no later than thirty (30) days after the effective date of expiration or termination."

**Why it matters.** If Vapax terminates for cause (e.g., a data breach, a chronic availability failure, or a regulatory exclusion), the immediate priorities will be incident response, regulatory notification, patient communication, and potentially litigation. In the chaos of a termination event, a 30-day deadline to make a contractual request is easy to miss. If Vapax misses it, it loses the right to continued access and the structured data-export process, and must negotiate transition assistance ad hoc.

**Recommended fix.** Extend the deadline to 90 days after the effective date of termination. Alternatively, make the Transition Period automatic upon any termination other than for Vapax's uncured payment default, with Vapax having the right to decline it.

---

## Issue 13 — Technology E&O Retroactive Date Is Ambiguous

**Where:** Certificate of Insurance §5.7(a).

**The problem.** The retroactive date is stated as:

> "February 1, 2016, **or full prior acts, as stated in the policy declarations**."

This is internally contradictory. A retroactive date of February 1, 2016 means the policy does not cover claims arising from acts before that date. "Full prior acts" means there is no retroactive date—the policy covers all prior acts. The certificate does not resolve which applies.

**Why it matters.** If the retroactive date is February 1, 2016, and a software defect introduced in 2014 causes a billing error that is discovered in 2027, the tech E&O policy may not respond. Vapax would then be relying on the contractual indemnity (which, per Issue 6, Vapax currently gives to Kamer, not the other way around) or on direct damages (subject to the cap).

**Recommended fix.** Request a copy of the policy declarations page (the certificate §11.2(b) provides this right) to confirm whether the retroactive date is February 1, 2016 or full prior acts. If it is a finite retroactive date, request that Kamer confirm in writing that all Software and Services provided under the Agreement constitute "new acts" for purposes of the policy, so the retroactive date is not triggered.

---

## Issue 14 — Clinical Safety Review Function Is Under-Specified

**Where:** Quality Agreement §12.1.

**The problem.** The provision requires Licensor to "maintain a clinical safety review function, **staffed or advised by** at least one licensed dental professional."

The "or advised by" language permits Kamer to satisfy this requirement by occasionally consulting a dentist, rather than embedding one in the development and release process. For software that creates and maintains clinical charts, treatment plans, prescriptions, and diagnostic images, this is a weak standard.

**Why it matters.** A clinical safety review that is advisory rather than structural is less likely to catch errors that could affect patient care (e.g., a charting template change that misattributes a prescription to the wrong tooth, or an imaging annotation bug). Quality Agreement §12.2 requires Kamer to treat patient-safety defects as Severity 1, but the prevention mechanism (§12.1) is too weak.

**Recommended fix.** Amend §12.1 to require that the clinical safety review function include "at least one licensed dental professional who is a member of Licensor's release approval team and whose sign-off is required before any Change affecting clinical charting, treatment planning, prescription, or imaging functionality is deployed to production." Delete "or advised by."

---

## Issue 15 — Subprocessor Notice: Vapax's Objection Deadline Is Time-Sensitive

**Where:** Subprocessor Notice §6.1; DPA §4.3.

**The problem.** The notice is dated November 20, 2026. Vapax has 30 days from receipt to object. If the letter was delivered by overnight courier on November 20, the deadline is approximately **December 20, 2026**. After that, the right to object is lost, and Granitefield begins processing on January 4, 2027.

**Why it matters.** This is not a drafting issue but an action item. If Vapax has concerns about the Granitefield transition (e.g., the unfinalized DR runbook in Issue 9, or a desire to review Granitefield's SOC 2 report before the deadline), it must act now. The DPA §4.3 objection right is the only contractual lever Vapax has to slow down or block this change.

**Recommended fix (immediate action).**

1. Confirm the date Vapax actually received the letter (the 30-day clock runs from receipt, not from the letter date).
2. If Vapax wants to review Granitefield's SOC 2 Type II report and HITRUST certification before deciding, request them immediately under Subprocessor Notice §6.5 and DPA §4.4.
3. If Vapax objects, do so in writing before the deadline, citing the unfinalized DR runbook (Attachment 2, Finding (b)) as a reasonable data-protection ground.
4. If Vapax does not object, confirm in writing that it has reviewed the notice and raises no objection, to create a clear record.

---

## Additional Observations (Lower Priority)

| # | Observation | Location | Comment |
|---|---|---|---|
| A | Service credits max out at 30% of monthly fees (~$17,100) even for total outage | License Agreement §4.4 | Modest relative to the revenue loss from a multi-day outage at 41 sites. The termination right for chronic failure (§4.4, last sentence) is the real protection. |
| B | License Agreement §15.6 (license verification) is somewhat redundant given Order Form §2.2 (unlimited users) | License Agreement §15.6; Order Form §2.2 | The verification provision makes sense for site counts but is incoherent for user counts when there is no user limit. Clean up in the same amendment that fixes Issue 1. |
| C | DPA §5.5 (unsuccessful attempts) deems the section itself as notice of ongoing unsuccessful attempts | DPA §5.5 | Standard, but confirm Vapax's security team is comfortable with this—no additional notification is required for pings, port scans, etc., as long as none results in unauthorized access. |
| D | Order Form Annex B milestones are "indicative" and not binding | Order Form Annex B, preamble | The binding dates will be in the implementation plan (§5.2). Ensure the implementation plan is negotiated carefully—once signed, it becomes the operative schedule. |
| E | Side Letter §6.3 (Product Advisory Council) — feedback is "Feedback" under License Agreement §2.6 | Side Letter §6.3; License Agreement §2.6 | Kamer can use Vapax's feedback "without restriction or obligation." Confirm Vapax is comfortable with this, particularly if feedback includes workflow insights that could be applied to competing products. |
| F | Insurance certificate shows all policies expire February 1, 2027 | Certificate of Insurance §5.2 | Only 11 months into the 36-month Initial Term. Track renewal certificates per §11.1 of the certificate and §12.2 of the License Agreement. Set a calendar reminder for January 2027. |

---

## Recommended Next Steps (Priority Order)

1. **Before December 20, 2026:** Decide whether to object to the Granitefield subprocessor change. If objecting, send written notice under DPA §4.3. If not, request and review Granitefield's SOC 2 report before the deadline.
2. **Immediately:** Draft amendment to Order Form §2.1 fixing the "Authorized User" definition (Issue 1). This is a deal-breaker—if not fixed, Vapax is in material breach from day one.
3. **Before next governance meeting:** Raise the Side Letter DPA definition issue (Issue 2) and the missing data-breach indemnity (Issue 3) with Kamer's counsel. These require contractual amendments.
4. **In parallel:** Request the tech E&O policy declarations page (Issue 13), confirm the DR runbook finalization date (Issue 9), and add Vapax as additional insured under the cyber and tech E&O policies (Issue 5).
5. **For the implementation plan negotiation:** Ensure the plan reflects the corrected "Authorized User" definition, includes the finalized DR runbook as a pre-cutover deliverable, and sets binding (not merely indicative) milestone dates.

---

*I am available to draft the specific amendment language for any of the above if you would like to proceed.*