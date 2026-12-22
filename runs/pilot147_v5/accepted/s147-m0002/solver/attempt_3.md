# MEMORANDUM

**TO:** [Partner]
**FROM:** [Associate]
**DATE:** [Current Date]
**RE:** Preipoun AgroAero, LLC / Vaveir Systems, Inc. — FieldLattice Platform License: Issue Identification and Recommended Fixes

---

## Summary

I have reviewed all eight documents in the matter folder. I identify **fourteen issues** ranging from a critical governing-law conflict to significant risk-allocation concerns in the spray-module Side Letter. The most urgent items are (1) the Delaware/New York governing-law split created by Order Form No. 1, (2) the uncapped indemnity Preipoun assumed for all Application Operations using the Variable-Rate Spray Module, and (3) a potential gap in the limitation-of-liability carve-out created by the DPA's deletion of Agreement Section 8.3. Details and recommended fixes follow.

---

## Issue 1: Governing Law and Forum Conflict Between Order Form and Agreement

**Where:** Order Form No. 1, Section 9; Software License Agreement, Sections 15.1–15.2; Term Sheet, Sections 17.1–17.2.

**The problem.** The Agreement provides for New York law and exclusive jurisdiction in New York County courts (Agreement §§ 15.1–15.2). The Term Sheet confirmed this was the negotiated position (Term Sheet §§ 17.1–17.2). But Order Form No. 1, Section 9 provides for **Delaware law** and exclusive jurisdiction in **New Castle County, Delaware** courts. Under the Agreement's order of precedence (§ 1.3), the Order Form ranks above the Agreement body, so Delaware law and forum would control for the subscription, fees, and implementation services under Order Form No. 1, while New York law and forum would control for everything else (IP, confidentiality, data protection, the Side Letter, the DPA, the Service Level Schedule).

This creates a split-governing-law regime in which a single commercial relationship is governed by two different states' laws and litigated in two different venues depending on the subject matter of the dispute. It is almost certainly a drafting error — no provision in the Term Sheet or the negotiation history supports a Delaware choice.

**Why it matters for Preipoun.** Preipoun is a New York LLC operating from Geneseo, New York. New York law was the negotiated position. A Delaware forum is inconvenient (though not prohibitively so, given Vaveir's Wilmington address). More importantly, the split creates uncertainty about which state's law applies to mixed disputes (e.g., a claim that Vaveir's implementation failure caused a data security breach implicating both the Order Form and the DPA). It also complicates the escalation procedure in Agreement § 15.3, which is written on the assumption of a single forum.

**Recommended fix.** Amend Order Form No. 1, Section 9 to conform to Agreement § 15 (New York law, New York County forum). This should be done by a short amendment signed by both parties under Agreement § 16.7. If Vaveir resists, Preipoun should at minimum confirm in writing that the parties' intent was New York law throughout, to support a reformation argument if the issue is not corrected before a dispute arises.

---

## Issue 2: Uncapped Indemnity for All Application Operations Using the Spray Module

**Where:** Side Letter, § 3.1 (adding new Agreement § 10.2(c)); Agreement, § 11.3(a).

**The problem.** The Side Letter amends Agreement § 10.2 to add a new subsection (c) requiring Preipoun to indemnify Vaveir against any Third-Party Claim "arising out of or relating to" an Application Operation performed using a Prescription Map. The enumerated claims are sweeping: crop loss, chemical drift, off-target deposition, damage to crops, livestock, apiaries, water, real property or personal property, bodily injury or death, environmental contamination, or violation of any pesticide label, regulation or licensing requirement.

Critically, Agreement § 11.3(a) carves out "a party's obligations under Section 10" from both the consequential-damages exclusion (§ 11.1) and the liability cap (§ 11.2). This means Preipoun's indemnity obligation under the new § 10.2(c) is **uncapped and includes consequential damages**. There is no carve-out for claims caused by Vaveir's own negligence, a defect in the Module, or Vaveir's breach of the Agreement.

The indemnity also survives the Beta Period indefinitely with respect to any Application Operation performed using a Prescription Map (Side Letter § 3.3), meaning Preipoun carries this exposure for the life of the Agreement (36 months plus renewals) and beyond for operations already performed.

**Why it matters for Preipoun.** Preipoun is an aerial applicator. The entire business model involves dispensing chemicals over crops. A single drift event affecting a neighboring organic farm, an apiary, or a waterway could generate a claim well in excess of the $486,000 annual fee. Under the current drafting, Preipoun must indemnify Vaveir for that claim even if the Module generated a defective Prescription Map (e.g., an incorrect rate or a missing exclusion zone) that contributed to the drift. The Module's own Schedule 1, § 4(a) concedes it "does not model drift, droplet behavior or deposition, and does not account for wind or other weather conditions." Preipoun is therefore bearing full third-party operational risk for a tool that has known, disclosed limitations, with no warranty (see Issue 3) and no cap.

**Recommended fix.** Negotiate the following changes to Side Letter § 3.1 / new Agreement § 10.2(c):

1. **Carve-out for Vaveir fault:** The indemnity should not apply to the extent the Third-Party Claim arises from (a) Vaveir's breach of the Agreement or this Side Letter, (b) gross negligence or willful misconduct of Vaveir, or (c) a defect in the Module that is the proximate cause of the claim.
2. **Cap or super-cap:** Either bring the new § 10.2(c) within the general liability cap (by amending § 11.3(a) to exclude it), or negotiate a separate super-cap (e.g., 2× or 3× annual fees) for operational indemnity claims, distinct from IP indemnity.
3. **Proportionate fault:** If New York law applies (see Issue 1), consider whether a comparative-fault limitation is appropriate, given that Preipoun's pilots make the final go/no-go decision (Side Letter § 4.1).

If Vaveir will not move on the cap, Preipoun should ensure its own aviation liability and CGL insurance (required by Agreement § 16.3) provides adequate coverage for the types of claims enumerated in § 10.2(c), and should confirm with its insurer that the policy responds to claims where Preipoun is indemnifying a software vendor.

---

## Issue 3: No Warranties for the Spray Module During Beta Period

**Where:** Side Letter, § 5.2; Agreement, §§ 12.2–12.3.

**The problem.** Side Letter § 5.2 provides that the warranties in Agreement §§ 12.2 (Platform Warranty) and 12.3 (Services Warranty) "do not apply to the Module during the Beta Period, and the Module is provided 'as is' during the Beta Period." This means:

- No warranty that the Module will perform in accordance with the Documentation;
- No warranty that Vaveir will not materially decrease the Module's functionality or security;
- No warranty that Vaveir will use industry-standard measures to prevent Malicious Code in the Module;
- No warranty that Module-related support will be performed in a professional and workmanlike manner.

The Module is simultaneously (a) the tool Preipoun uses to generate Prescription Maps for aerial application, (b) subject to an uncapped indemnity (Issue 2), and (c) excluded from service levels (Issue 4). Preipoun is using an untested, unwarrantied software feature to make decisions that affect real-world chemical applications, while bearing full financial risk for the outcomes.

**Why it matters for Preipoun.** If the Module generates a Prescription Map with an incorrect rate (e.g., exceeding the label maximum because the Crop Input library is stale — a known limitation per Schedule 1, § 4(b)), and that causes crop damage or a regulatory violation, Preipoun has no warranty claim against Vaveir. Its only recourse would be a negligence claim, which is subject to the consequential-damages exclusion (Agreement § 11.1) and the liability cap (§ 11.2) — and even that recourse is undermined by the broad indemnity in Issue 2, which could require Preipoun to pay Vaveir for the same event.

**Recommended fix.**

1. **Restore at minimum the § 12.2(a) warranty** (material conformance to Documentation) for the Module, or alternatively negotiate a specific warranty that the Module will not generate Prescription Maps with application rates exceeding the maximum label rate for the selected Crop Input where the rate is present in the Crop Input library.
2. **Add a Module-specific remedy:** If the Module fails to conform, Preipoun should be entitled to a service credit or fee abatement, not just the general § 12.4 remedy (which requires a 30-day cure period and then termination of the affected subscription — but the Module has no separate subscription fee during Beta, so termination is the only remedy, which is operationally devastating mid-season).
3. **If Vaveir insists on "as is,"** Preipoun should negotiate a corresponding narrowing of the § 10.2(c) indemnity (see Issue 2) so that the risk allocation is at least internally consistent.

---

## Issue 4: Module Excluded from Service Levels During Beta

**Where:** Side Letter, § 5.3; Service Level Schedule, §§ 2.1, 6.1.

**The problem.** The Module is excluded from the 99.5% availability commitment and all service credits during the Beta Period. Only unavailability of the Module that also takes down the rest of the Platform counts as Downtime under the Service Level Schedule.

**Why it matters for Preipoun.** Aerial application is weather-dependent and time-critical. If the Module is down on the one day per week when conditions permit spraying, Preipoun cannot generate or load a Prescription Map, cannot log as-applied data, and may miss the application window entirely. There is no service credit, no termination right, and no warranty (Issue 3) to compensate for this. The Service Level Schedule's Peak Season enhancements (extended support hours, increased credits, seasonal escalation contact) all apply to the Platform generally but not to the Module.

**Recommended fix.**

1. **Include the Module in the availability commitment** at a reduced threshold (e.g., 99.0%) during the Beta Period, with corresponding service credits.
2. **Alternatively,** provide a "Module Downtime" definition that triggers a pro-rata credit against the next year's Module fee (once GA pricing is set) or against the general subscription fee.
3. **At minimum,** require Vaveir to provide advance notice of any planned Module maintenance or known instability, and to offer a manual workaround (e.g., export of zone data for use in a third-party application) if the Module is down for more than 4 hours during Peak Season.

---

## Issue 5: Vaveir May Terminate Module Access on 30 Days' Notice Mid-Season

**Where:** Side Letter, § 9.2.

**The problem.** Vaveir may terminate Preipoun's access to the Module on 30 days' written notice if it "decides not to release the Module generally." It may also suspend access immediately if it "reasonably determines" that a particular version presents a "material safety risk."

The 2026 spray season runs roughly April through October. If Vaveir makes the termination decision in, say, May, Preipoun would lose the Module by June — in the middle of the application season — with only 30 days' notice. The immediate-suspension right for "material safety risk" is even more concerning because the standard is subjective ("reasonably determines") and there is no cure period, no independent assessment, and no requirement that the risk be specific to Preipoun's use.

**Why it matters for Preipoun.** Preipoun has configured its 10 spray-configuration multirotors for the Module, trained its pilots, and built its 2026 application workflow around it. A mid-season termination would strand that investment and force Preipoun to either (a) fall back to manual rate application (reducing precision and increasing liability risk), or (b) find an alternative platform on extremely short notice.

**Recommended fix.**

1. **Extend the termination notice to 90 days** and provide that it cannot be exercised during Peak Season (April 1 – October 31) except for the safety-suspension ground.
2. **Narrow the safety-suspension right:** Require that the determination be based on a specific, identified defect (not a general "version" concern), that Vaveir provide a written explanation, and that the suspension be lifted within a defined period (e.g., 10 business days) once the defect is patched.
3. **Add a transition obligation:** If Vaveir terminates the Module, it should provide a data export and a reasonable transition period (e.g., 60 days) during which the Module remains available, at no charge.
4. **Confirm the MFN pricing window (Side Letter § 6.3):** If Vaveir terminates rather than making the Module GA, the 60-day MFN window in § 6.3 is triggered by "the end of the Beta Period" — confirm that a Vaveir-initiated termination counts as the end of the Beta Period for this purpose (it should, per the definition in § 1.2(b)(iii), but the interaction with § 6.3's "generally available" trigger in § 1.2(b)(i) should be clarified).

---

## Issue 6: DPA Deletion of Agreement § 8.3 Creates Potential Gap in Liability Carve-Out

**Where:** DPA, § 1.2; Agreement, §§ 8.3, 11.3(b), 16.2.

**The problem.** DPA § 1.2 deletes Agreement § 8.3 in its entirety and replaces it with DPA §§ 6–7 and Annex 2. Agreement § 11.3(b) carves out "a party's breach of Section 8 or Section 9" from the consequential-damages exclusion and the liability cap. The question is whether a breach of the DPA's security provisions (which have replaced § 8.3) constitutes a "breach of Section 8" for purposes of § 11.3(b).

Arguments that it does:
- The DPA is incorporated into the Agreement (Agreement § 8.6; DPA preamble).
- DPA § 1.2 states that "the reference in Section 8.1 of the Agreement to Section 8.3 is a reference to this DPA," suggesting the DPA's security provisions are treated as part of Section 8.
- The order of precedence (§ 1.3) treats the DPA as part of the Agreement.

Arguments that it does not:
- § 11.3(b) specifically says "Section 8," not "Section 8 as supplemented by the DPA" or "the DPA."
- The DPA is a separate document with its own section numbering. A breach of DPA § 6.1 is literally a breach of "Section 6.1 of the DPA," not "Section 8 of the Agreement."
- If the drafters intended DPA breaches to be uncapped, they could have said "breach of Section 8 or the DPA."

This ambiguity is significant because a data breach of Customer Data (which includes Field Data, Grower Customer information, and Customer Personal Data) could generate substantial damages — regulatory fines, notification costs, customer claims — that Preipoun would want to recover without being subject to the $486,000 cap.

**Why it matters for Preipoun.** If a court or arbitrator reads § 11.3(b) narrowly, Preipoun's recovery for a Vaveir-caused data breach would be capped at 12 months of fees ($486,000) and would exclude consequential damages (lost profits, reputational harm, customer attrition). For a company whose core asset is its Grower Customer relationships and field data, this is an inadequate remedy.

**Recommended fix.**

1. **Amend DPA § 1.2** to add: "For purposes of Section 11.3(b) of the Agreement, a breach of this DPA (including Annex 2) shall be treated as a breach of Section 8 of the Agreement."
2. **Alternatively, amend Agreement § 11.3(b)** to read: "a party's breach of Section 8, Section 9, or the DPA."
3. **If neither party will amend,** document the parties' shared understanding (via email or a side note) that DPA security obligations are within the scope of the § 11.3(b) carve-out, to support a contra proferentem or course-of-dealing argument if the issue is litigated.

---

## Issue 7: Term Sheet "Open Point" on Customer Data Super-Cap Never Resolved

**Where:** Term Sheet, § 14.3; Agreement, §§ 11.2–11.3.

**The problem.** Term Sheet § 14.3 expressly flags: "Preipoun has asked for a higher cap, or a separate super-cap, for claims involving Customer Data. Vaveir has not yet agreed to this. The parties will address the point in negotiating the Definitive Agreement." The final Agreement contains no super-cap. The only relevant carve-out is § 11.3(b) (breach of Section 8 or 9), which as noted in Issue 6 may not clearly cover DPA breaches.

**Why it matters for Preipoun.** Preipoun's Customer Data includes field imagery, grower customer identities, flight logs, and geospatial data representing years of operations. A loss or corruption of this data (e.g., through Vaveir's failure to maintain backups, or a subprocessor breach) could be existential for Preipoun's business. The general cap of $486,000 is less than one year's subscription fee and would not compensate for the loss of Preipoun's data assets or the cost of rebuilding them.

**Recommended fix.**

1. **Negotiate a super-cap** of at least 3× annual fees (≈ $1.46M) for claims arising from Vaveir's breach of its data protection, security, or data return/deletion obligations (Agreement § 8, DPA, and related provisions).
2. **If Vaveir resists a super-cap,** at minimum ensure the § 11.3(b) carve-out is unambiguous (see Issue 6) so that data security breaches are fully uncapped.
3. **Confirm that the Aggregated Data provision (Agreement § 8.4)** does not expose Preipoun's data to competitive harm. The current standard ("cannot reasonably be re-identified") is appropriate, but Preipoun should monitor Vaveir's use of Aggregated Data, particularly if Vaveir develops products targeting Preipoun's geographic market or customer base.

---

## Issue 8: Insurance — Claims-Made Policy, No Additional Insured, No Cancellation Notice Obligation

**Where:** Insurance Certificate Cover Letter, §§ 3.4, 6.1–6.3, 7.3, 8.1.

**The problem.** Three related concerns:

**(a) Claims-made structure.** The technology E&O and cyber liability policy (the most important coverage for a data breach or platform failure claim) is written on a claims-made and reported basis with a retroactive date of March 1, 2019. Coverage exists only if the claim is both made *and* reported during the policy period (or an extended reporting period). The current policy period ends March 1, 2027. If Vaveir fails to renew, or renews with a gap, or renews with a later retroactive date, claims arising from Vaveir's acts during the current policy period but first made after the gap would be uncovered. The cover letter (Section 7.3) states only that Vaveir "intends to keep the March 1, 2019 retroactive date on renewal" — this is not a contractual commitment.

**(b) No additional insured status.** Preipoun is a certificate holder only (Section 6.1). It cannot directly access Vaveir's insurance. If Vaveir is insolvent or disputes a claim, Preipoun must rely on its own insurance and a judgment against Vaveir.

**(c) No cancellation notice to Preipoun.** The ACORD 25 form does not require the insurer or broker to notify the certificate holder of cancellation (Section 8.1). The broker's "courtesy notice" (Section 8.2) is explicitly not a guarantee and carries no liability if not given.

**Why it matters for Preipoun.** If a data breach occurs in February 2027 and is not discovered until April 2027 (after the policy has expired and before a renewal is in place), the claim may fall in a coverage gap. Preipoun would then be relying on Vaveir's assets (uncertain) and its own insurance (which may not cover third-party vendor data breaches).

**Recommended fix.**

1. **Require Vaveir to maintain tail coverage** (an extended reporting period of at least 60 days) upon any non-renewal or replacement of the claims-made policy, at Vaveir's expense. This can be added by amendment to Agreement § 16.3.
2. **Require Vaveir to provide 30 days' prior written notice to Preipoun** of any cancellation, non-renewal, or material reduction of the policies required by § 16.3, as a contractual obligation (not just a broker courtesy).
3. **Consider requiring additional insured status** on the CGL policy for Preipoun, at minimum for claims arising from Vaveir's on-site activities (implementation, training). This is a common request and the broker has indicated it can be arranged if the parties agree (Section 6.2).
4. **Calendar the renewal dates** (January 1 and March 1) and request renewal certificates promptly. Confirm the retroactive date is maintained on each renewal.

---

## Issue 9: Aggressive Implementation Timeline with Limited Remedies for Delay

**Where:** Order Form No. 1, §§ 5.2, 5.7; Exhibit B; Implementation Kickoff Email, § 7.2.

**The problem.** The Go-Live target is April 13, 2026 — approximately five weeks after the March 11 kickoff. In that window, Vaveir must complete account configuration, integrate and connection-test 40 aircraft across three classes, migrate up to 4,500 field boundaries, build up to 12 flight-plan templates, configure analytics, and deliver the first on-site training session. The only remedy for Vaveir-caused delay is a credit of 5% of the $38,500 implementation fee per week of delay, capped at 50% (i.e., a maximum credit of $19,250). There is no termination right for implementation delay, no service credit against the subscription fee, and no specific performance remedy.

**Why it matters for Preipoun.** The 2026 spring survey season begins in April. If Go-Live slips to May, Preipoun loses weeks of its most revenue-critical operating period. The $19,250 maximum delay credit is trivial compared to the revenue Preipoun would lose from a delayed start to the survey season. Preipoun has no contractual lever to force timely performance short of a material breach claim (which requires a 30-day cure period under § 13.3 and is unlikely to succeed for a delay of a few weeks).

**Recommended fix.**

1. **Negotiate a "longstop date"** for Go-Live (e.g., April 30, 2026). If Vaveir has not achieved Go-Live by the longstop date for reasons attributable to Vaveir, Preipoun may terminate Order Form No. 1 with a full refund of prepaid fees and no further liability.
2. **Increase the delay credit** to a percentage of the *subscription* fee (not just the implementation fee) for each week of delay beyond the target date.
3. **Require Vaveir to provide a weekly burn-down report** during implementation so Preipoun can identify slippage early and escalate.
4. **Confirm at the kickoff** that Vaveir's resource allocation (Solutions Architect, Data Migration Specialist) is dedicated to Preipoun's implementation and not shared across multiple concurrent go-lives.

---

## Issue 10: Side Letter § 4.7 — Incident Reporting Obligation May Conflict with Privilege and Regulatory Strategy

**Where:** Side Letter, § 4.7.

**The problem.** Preipoun must notify Vaveir within five business days of becoming aware of "any complaint, claim, regulatory inquiry or investigation alleging off-target application, drift or crop damage arising from an Application Operation," and must provide "the relevant Prescription Map and application log." The only qualification is "subject to any confidentiality obligations Licensee owes to its Grower Customers."

This obligation does not account for:
- **Attorney-client privilege:** If Preipoun has engaged counsel to investigate a potential drift claim, the investigation findings and legal analysis may be privileged. The clause does not carve out privileged information.
- **Work product:** Similarly, documents prepared in anticipation of litigation may be protected.
- **Regulatory strategy:** In an ongoing EPA or state pesticide board investigation, early disclosure of internal documents to a third party (Vaveir) could be prejudicial.
- **Grower customer confidentiality beyond the stated limitation:** The clause carves out "confidentiality obligations" to Grower Customers, but a Prescription Map may reveal application rates, products used, and field-specific strategies that a Grower Customer considers competitively sensitive even absent a formal confidentiality agreement.

**Why it matters for Preipoun.** If Preipoun fails to comply with § 4.7, it could be in breach of the Side Letter, potentially affecting its rights under the Agreement (e.g., the indemnity in § 10.2(c) could be argued to be triggered by Preipoun's breach). Conversely, if Preipoun complies and discloses privileged material to Vaveir, it may waive privilege.

**Recommended fix.**

1. **Add a privilege carve-out:** "Licensee shall not be required to disclose any information that is protected by the attorney-client privilege, the work-product doctrine, or a similar protection, provided that Licensee discloses the non-privileged facts underlying the complaint or inquiry."
2. **Extend the Grower Customer confidentiality carve-out** to cover any information that Licensee is obligated to keep confidential to any third party (not just Grower Customers), including insurers and regulators.
3. **Clarify that the five-business-day deadline runs from when Licensee's legal counsel (if engaged) first assesses the matter,** not from when a complaint is first received, to avoid forcing premature disclosure before legal strategy is established.

---

## Issue 11: DPA Drafting Error — Incorrect CCPA Citation

**Where:** DPA, § 2(a).

**The problem.** The DPA defines "Applicable Data Protection Laws" to include "the California Consumer Privacy Act of 1996 as amended by the California Privacy Rights Act of 2020." The CCPA was enacted in 2018 (Cal. Civ. Code § 1798.100 et seq., effective January 1, 2020). There is no "California Consumer Privacy Act of 1996." This is a clear drafting error.

**Why it matters for Preipoun.** While any court would almost certainly identify the intended statute, the error reflects a lack of precision in the DPA that could, in an extreme case, be exploited by Vaveir to argue that the CCPA restrictions in DPA § 4.4 (service provider obligations) do not apply because the referenced law does not exist. More practically, it undermines confidence in the overall quality of the DPA's drafting and should be corrected to avoid any ambiguity.

**Recommended fix.** Amend DPA § 2(a) to read: "the California Consumer Privacy Act of 2018 (Cal. Civ. Code § 1798.100 et seq.) as amended by the California Privacy Rights Act of 2020." This can be done by a simple scrivener's amendment under Agreement § 16.7.

---

## Issue 12: Side Letter § 2.3 — Agreement § 4.7 (Aircraft Compatibility) Does Not Apply to Module

**Where:** Side Letter, § 2.3; Agreement, § 4.7.

**The problem.** Agreement § 4.7 requires Vaveir to maintain Platform compatibility with the aircraft models and sensor payloads listed in the Documentation throughout the Initial Term. Side Letter § 2.3 expressly provides that "Section 4.7 of the Agreement does not apply to the Module during the Beta Period." The Module's compatible equipment is defined in Schedule 1, § 2 as those items identified as "VRS Beta Supported" in the Documentation "as of the Module Activation Date," with Vaveir allowed to add items but not remove them "while [the item] remains installed on an Enabled Drone Seat."

**Why it matters for Preipoun.** The protection in Schedule 1, § 2 (no removal while installed) is narrower than § 4.7 (maintain compatibility throughout the Initial Term). If Vaveir updates the Documentation to remove a spray aircraft model from the "VRS Beta Supported" list after the Module Activation Date, and Preipoun has not yet installed that model on an Enabled Drone Seat, Vaveir would have no obligation to support it. This could become an issue if Preipoun plans to add new spray aircraft during the 2026 season (per Order Form § 6.2, new models are supported only if "listed as supported in the Documentation").

**Recommended fix.**

1. **Extend the no-removal protection in Schedule 1, § 2** to cover all aircraft models in Preipoun's fleet register (Exhibit A to the Order Form) that are spray-capable, regardless of whether they have been activated on an Enabled Drone Seat.
2. **Require Vaveir to give 60 days' prior notice** before removing any equipment from the "VRS Beta Supported" list, even if the no-removal-while-installed protection applies.
3. **Clarify the interaction with Order Form § 6.2:** If Preipoun adds a new spray aircraft model during the season and it is not on the "VRS Beta Supported" list, confirm whether Vaveir is obligated to add it (the Order Form's general support obligation) or whether the Module's separate compatibility regime controls.

---

## Issue 13: Service Level Schedule — Processing Time Objectives Are Non-Binding

**Where:** Service Level Schedule, § 7.1; Agreement, § 12.2(a).

**The problem.** The processing time objectives (45 minutes to 8 hours depending on dataset size) are stated as "commercially reasonable efforts" only. They are not Service Credit commitments except in the narrow case where processing exceeds 3× the objective for more than 60 consecutive minutes (Schedule § 2.5, which then counts as Downtime of the analytics Core Function).

**Why it matters for Preipoun.** Preipoun's value proposition to Grower Customers includes timely analytics — detecting crop stress, generating variable-rate prescriptions, and delivering reports. If Vaveir's processing routinely takes 2× the stated objective (e.g., 90 minutes for a 500-image flight instead of 45), Preipoun has no remedy. The Platform still "performs materially in accordance with the Documentation" (Agreement § 12.2(a)) as long as it produces correct outputs, even if slowly. In a time-sensitive agricultural context, slow processing can be as damaging as no processing.

**Recommended fix.**

1. **Convert the processing time objectives into binding commitments** with service credits for missed targets (e.g., 1% of Monthly Fee for each hour beyond the objective during Peak Season).
2. **Alternatively, lower the Downtime trigger in § 2.5** from 3× the objective to 2× the objective, so that sustained slow processing counts as unavailability.
3. **At minimum, require Vaveir to report processing times in the monthly report** (which it already does under § 8.1(d)) and to provide a root-cause analysis if processing times exceed the objective by more than 50% for three consecutive months.

---

## Issue 14: Side Letter § 6.3 — Most-Favored Pricing Window Is Narrow and Based on List Price

**Where:** Side Letter, § 6.3.

**The problem.** The MFN pricing protection provides that for any additional Order Form for the Module executed within 60 days after the end of the Beta Period, "the first-year fees for the Module shall be no greater than eighty percent (80%) of Licensor's then-current list price for the Module for a comparable number of Drone Seats."

Two concerns:
1. **The 60-day window is short.** If the Beta Period ends on December 31, 2026 (the latest possible end date), the window closes February 28, 2027. If Vaveir makes the Module GA in, say, September 2026, the window closes November 2026. Preipoun must negotiate and execute a new Order Form within that window or lose the pricing protection entirely.
2. **"List price" is not "price actually charged."** Vaveir could set a high list price and offer substantial discounts to other customers, while Preipoun's 80%-of-list-price protection is calculated against the inflated list price. A true MFN clause would reference the price actually charged to comparable customers.

**Why it matters for Preipoun.** Once the 60-day window closes, Preipoun is at Vaveir's mercy on Module pricing for the remainder of the Initial Term and any Renewal Terms. Given that the Module is integral to Preipoun's aerial application business, this is a significant commercial risk.

**Recommended fix.**

1. **Extend the MFN window to 120 days** after the end of the Beta Period.
2. **Change the benchmark from "list price" to "the lowest price charged by Licensor to any customer for a comparable number of Drone Seats in the 12 months preceding the additional Order Form"** (a true most-favored-customer clause), with appropriate confidentiality protections for the referenced customer.
3. **Add a price-protection clause for the Initial Term:** If Vaveir reduces the Module's GA pricing for new customers during the Initial Term, Preipoun should be entitled to the reduced pricing on a prospective basis.

---

## Items I Cannot Resolve From the Documents

| # | Item | Why I Can't Resolve It |
|---|---|---|
| A | **Crop Input library accuracy and currency.** Side Letter Schedule 1, § 4(b) acknowledges the library "may not reflect state-specific labeling, supplemental labels or recent label amendments." I cannot determine from the documents how frequently Vaveir updates the library, what sources it uses, or whether it covers New York-specific pesticide registrations. Preipoun should request a sample of the library entries for the products it plans to use in 2026 and confirm accuracy before the Module Activation Date. |
| B | **Fair-use limits on concurrent processing.** Order Form § 8.4 references "the Documentation's fair-use limits on concurrent processing jobs per Drone Seat as in effect on the Order Form Effective Date." The Documentation is not in the folder. Preipoun should obtain and review the specific concurrent-processing limits to ensure they are adequate for its 40-drone fleet operating in parallel during Peak Season. |
| C | **Vaveir's SOC 2 Type II report.** Term Sheet § 10.5 and Agreement § 8.3(e) / DPA § 6.3 provide for Preipoun to review Vaveir's SOC 2 report. The report itself is not in the folder. Preipoun's security team should obtain and review it before the Module Activation Date, paying particular attention to any exceptions related to the Module's development environment or the subprocessors listed in DPA Annex 3. |
| D | **Preipoun's own insurance adequacy.** Agreement § 16.3 requires Preipoun to maintain CGL and aviation liability insurance "in amounts customary for operators of its size and type." The documents do not evidence Preipoun's actual coverage. Given the uncapped indemnity in Issue 2, Preipoun should confirm with its broker that its aviation liability policy provides adequate coverage for third-party claims arising from aerial application (crop damage, drift, environmental contamination, bodily injury) and that the policy does not exclude claims where the insured is indemnifying a technology provider. |
| E | **Fleet register (delivered February 6, 2026).** Order Form Exhibit A, § 2 references a fleet register with specific aircraft models, serial numbers, FAA registrations, and firmware versions. This document is not in the folder. Preipoun should confirm the register is accurate and that all 40 aircraft are correctly listed, as this is the baseline for the § 4.7 compatibility obligation and the Module's Schedule 1, § 2 equipment list. |

---

## Priority Action List

| Priority | Action | Deadline |
|---|---|---|
| **1** | Raise governing-law conflict (Issue 1) with Vaveir's GC and request amendment to Order Form § 9 | Before next billing cycle (March 2, 2027) but ideally immediately |
| **2** | Negotiate Side Letter amendments: indemnity carve-out and cap (Issue 2), warranty restoration (Issue 3), service level inclusion (Issue 4), termination protection (Issue 5) | Before Module Activation Date |
| **3** | Confirm DPA/§ 11.3(b) interaction in writing (Issue 6) or amend | Before any data is loaded into the Platform |
| **4** | Request and review Vaveir's SOC 2 Type II report (Item C) | Before Module Activation Date |
| **5** | Confirm Preipoun's aviation liability insurance responds to the § 10.2(c) indemnity (Item D) | Before first Application Operation using the Module |
| **6** | Obtain Documentation and confirm fair-use processing limits (Item B) | Before Go-Live (April 13, 2026) |
| **7** | Correct DPA CCPA citation (Issue 11) | Scrivener's amendment, no urgency |
| **8** | Calendar insurance renewal dates and request renewal certificates (Issue 8) | January 22, 2027 and March 22, 2027 |