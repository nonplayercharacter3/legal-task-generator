# MEMORANDUM

**TO:** Partner
**FROM:** Associate
**DATE:** [Current]
**RE:** Kovound Orthopedics, Inc. – Noutor Systems, LLC Software License Agreement: Issue Identification and Recommended Actions

---

## Summary

I have reviewed all nine documents in the matter folder. I identify twenty issues, prioritized below. The four most urgent are: (1) the pending Arbelon merger triggers a Change of Control consent requirement that the November 9 notice letter fails to address; (2) the DPA's liability cap silently overrides the Agreement's uncapped Security Incident remedy for the most sensitive data; (3) the exclusivity clause in the signed Agreement is materially broader than what the Term Sheet negotiated; and (4) the Licensee indemnity in Section 10.2(b) shifts all product liability risk to Kovound even where the software is alleged to be at fault.

---

## Priority 1 – Critical / Immediate Action Required

### Issue 1: Change of Control Consent Not Requested

| | |
|---|---|
| **Where** | Agreement § 15.2; Kovound Notice Letter ¶ 2.4 |
| **What** | Section 15.2 deems a Change of Control of Licensee to be an assignment requiring Noutor's *prior written consent*. The reverse triangular merger with Arbelon (expected close ~January 15, 2027) is squarely within the definition in § 15.2(a) (acquisition of >50% voting equity). The November 9 notice letter states "No action is required of Noutor in connection with the Merger" (¶ 2.4) and does not request consent. |
| **Why it matters** | If the merger closes without Noutor's written consent, Noutor may terminate the Agreement at any time within 180 days after it becomes aware of the Change of Control (§ 15.2). Noutor is already aware (it received the letter on November 9, 2026). Upon termination, "all licenses granted to Licensee under this Agreement shall cease" (§ 15.2). Kovound would lose access to the system running its validated knee implant production line. |
| **Recommended fix** | Send a supplemental letter to Noutor's General Counsel *before* the merger closes, expressly requesting written consent to the Change of Control under § 15.2. Acknowledge that the November 9 letter was informational and that consent is a contractual prerequisite. If Noutor conditions consent on renegotiation (e.g., fee increase, shortened exclusivity), Kovound should be prepared to negotiate from the position that the merger does not change operations, facility, or user counts (as the notice letter represents). |

---

### Issue 2: DPA Liability Cap Overrides Agreement's Uncapped Security Incident Remedy

| | |
|---|---|
| **Where** | DPA § 9.1; Agreement §§ 11.2, 11.3(b), 2.3(a) |
| **What** | Agreement § 11.3(b) carves out from the liability cap "Licensor's liability arising out of any Security Incident or any breach of Licensor's data security obligations under Section 13 or the DPA." However, DPA § 9.1 states that liability "arising out of or relating to this Addendum, including any Security Incident … is subject to the limitation set out in Section 11.2 of the Agreement" (i.e., 12 months of Fees = $1,840,000). Under the order of precedence in Agreement § 2.3(a), the DPA "shall prevail solely with respect to the Processing of Personal Data." |
| **Why it matters** | The Licensee Data includes patient names, dates of birth, implant dates, and health information (DPA Annex 1, ¶¶ 4–6). A Security Incident affecting that data is, by definition, "with respect to the Processing of Personal Data," so the DPA's cap controls. Kovound's uncapped remedy under § 11.3(b) is therefore unavailable for the most sensitive breach scenario. In a breach affecting thousands of implant recipients, $1.84M may be grossly inadequate for notification, credit monitoring, regulatory fines, and class-action defense. |
| **Recommended fix** | Raise with Noutor at the earliest opportunity (ideally bundled with the Change of Control consent request). Seek to amend DPA § 9.1 to provide that the cap in § 11.2 does not apply to a Security Incident caused by Licensor's breach, consistent with Agreement § 11.3(b). If Noutor resists, negotiate a super-cap (e.g., 3× or 5× the 12-month fee amount) for Security Incidents involving Personal Data. |

---

### Issue 3: Exclusivity Clause Far Broader Than Term Sheet

| | |
|---|---|
| **Where** | Agreement § 4.4; Term Sheet §§ 10.1–10.2 |
| **What** | The Term Sheet negotiated exclusivity limited to (a) the Warsaw facility only, (b) UDI traceability software only, (c) during the Initial Term only, and (d) not extending to Affiliates. The signed Agreement § 4.4 expands this to: all facilities of Kovound *and its Affiliates* "anywhere in the world"; all "manufacturing execution, quality management or traceability software"; and the Term *plus 24 months*. |
| **Why it matters** | Kovound manufactures hip implants at other facilities (the Recitals and Term Sheet reference "knee and hip implant systems"). Under § 4.4, Kovound cannot deploy a different MES or QMS at its hip implant sites, or at any Affiliate site, for the entire 5-year Term plus 24 months (i.e., through ~March 2033). If Arbelon (post-merger) has its own manufacturing software stack for spinal/trauma/extremity products, those Affiliates are also bound. This is a significant competitive and operational restriction that was not in the negotiated deal. |
| **Recommended fix** | This is difficult to fix post-signing without Noutor's agreement. However, it becomes a bargaining chip in the Change of Control consent negotiation (Issue 1). Kovound should seek to narrow § 4.4 to the Warsaw facility and to UDI traceability/MES software only (matching the Term Sheet), or at minimum to exclude Arbelon Affiliates that do not manufacture orthopedic implants. If Noutor will not agree to a narrowing, Kovound should calendar the 24-month post-Term expiry and ensure the non-renewal notice under § 14.2 is given well before the exclusivity tail begins, to avoid a second lock-in. |

---

### Issue 4: Licensee Indemnity Covers Product Liability Regardless of Software Fault

| | |
|---|---|
| **Where** | Agreement § 10.2(b) |
| **What** | Kovound indemnifies Noutor for "any Claim for personal injury, death, product liability, recall or regulatory action relating to such device, **regardless of whether such Claim alleges a defect in or failure of the Software**." |
| **Why it matters** | If a knee implant fails in a patient and the plaintiff's complaint mentions the MES software (even speculatively, e.g., "the manufacturing records were generated by computer software that may have failed to flag a defect"), Kovound must defend and indemnify Noutor. Noutor's own indemnity (§ 10.1) covers only IP infringement. There is no reciprocal indemnity from Noutor for software-caused product defects. Combined with the liability cap (§ 11.2), Kovound bears essentially all product liability risk alone, even where the software contributed to the harm. |
| **Recommended fix** | Seek to amend § 10.2(b) to exclude Claims "to the extent arising from or caused by a defect in, Error in, or failure of the Software." Alternatively, add a cross-indemnity: Noutor indemnifies Kovound for product liability Claims to the extent caused by a Software defect. This is a hard ask post-signing but should be raised, particularly given the regulatory context (FDA could issue a warning letter citing the software as a contributing factor in a quality system failure). At minimum, document this as a known risk exposure in Kovound's product liability insurance program. |

---

## Priority 2 – High / Should Address Within 30–60 Days

### Issue 5: Source Code Escrow – No Evidence of Execution

| | |
|---|---|
| **Where** | Agreement § 18.8; Term Sheet § 18.1(f) |
| **What** | Section 18.8 requires Noutor to deposit source code with a recognized escrow agent "within sixty (60) days after the Effective Date" (i.e., by ~May 15, 2026) under a three-party escrow agreement. The Term Sheet lists the escrow agreement as a separate Definitive Agreement. No escrow agreement appears in the folder. |
| **Why it matters** | If the escrow was never established, Kovound has no recourse if Noutor becomes insolvent, ceases business, or materially fails to provide support. For a hosted manufacturing system running a validated production line, loss of access to source code could be catastrophic. The release conditions in § 18.8 (insolvency, cessation of business, 60-day uncured support failure) are the only backstop. |
| **Recommended fix** | Request confirmation from Noutor that the escrow agreement has been executed and the initial deposit made. If not, demand immediate compliance. If Noutor resists, treat as a material breach under § 14.3 (30-day cure). |

---

### Issue 6: Governing Law Conflict – Order Form Selects New York

| | |
|---|---|
| **Where** | Order Form § 7.1–7.2; Agreement §§ 17.1–17.2; Term Sheet § 23.3 |
| **What** | The Agreement specifies Delaware law and the Court of Chancery. The Order Form specifies New York law and New York County courts. The Term Sheet § 23.3 states the Parties "expect the Definitive Agreements to be governed by the laws of the State of Delaware." Under Agreement § 2.3, the Order Form prevails over the Agreement body in the event of a conflict. |
| **Why it matters** | This creates a split governing law: disputes about fees, subscription term, and user quantities (Order Form topics) are governed by New York law in New York courts, while disputes about the license grant, IP, and confidentiality (Agreement body topics) are governed by Delaware law in the Court of Chancery. This is almost certainly a drafting error (Noutor prepared the first drafts per Term Sheet § 18.2) and creates unnecessary complexity and cost in any dispute. |
| **Recommended fix** | Raise with Noutor and seek a conforming amendment to Order Form § 7 to match the Agreement (Delaware law, Court of Chancery). This is a low-stakes fix that Noutor should accept readily. If bundled with the Change of Control consent request, it strengthens Kovound's position by demonstrating good faith. |

---

### Issue 7: TEO and Cyber Insurance – Defense Costs Erode Limits

| | |
|---|---|
| **Where** | Certificate of Insurance §§ 10.2(d), 10.3(e) |
| **What** | Both the $10M Technology E&O policy and the $10M Cyber Liability policy provide that defense costs are "included within, and reduce, the limits of liability." By contrast, the CGL policy provides defense costs "in addition to" the limits (§ 10.1(d)). |
| **Why it matters** | In a serious software failure or data breach, Noutor's defense counsel could consume $2–5M of the $10M limit before any indemnity payment to Kovound. Kovound's effective recovery could be substantially less than the stated limit. |
| **Recommended fix** | Request that Noutor's next renewal (policies expire 01/01/2027) convert the TEO and Cyber policies to defense-outside-the-limits structure, or increase the limits to account for expected defense costs. If Noutor refuses, factor the erosion into Kovound's risk assessment and consider whether Kovound's own technology/cyber insurance should include a vendor failure component. |

---

### Issue 8: No Additional Insured Status on CGL

| | |
|---|---|
| **Where** | Certificate of Insurance § 5.2 ("Additional Insured: Not evidenced"); Agreement § 16.3 |
| **What** | Kovound is not named as an additional insured on Noutor's CGL policy. Noutor personnel work on-site at the Warsaw facility (implementation, go-live support, hypercare, and ongoing services). |
| **Why it matters** | If a Noutor employee causes a bodily injury or property damage at the Warsaw facility, Kovound would need to rely on its own CGL or pursue a third-party claim against Noutor. Additional insured status would allow Kovound to be covered directly under Noutor's policy. |
| **Recommended fix** | Request that Noutor add Kovound as an additional insured on the CGL policy at the January 2027 renewal. This is a standard request for a customer with on-site vendor personnel. |

---

## Priority 3 – Moderate / Monitor and Address at Next Renewal or Amendment

### Issue 9: Deemed Acceptance Eliminates Milestone Rejection Rights

| | |
|---|---|
| **Where** | Agreement § 5.6; Press Release § 1 (go-live October 19, 2026) |
| **What** | A milestone is "deemed accepted" upon Licensee's use of the Software "in commercial production for the manufacture of finished devices for distribution." Kovound went live on October 19, 2026. All seven implementation milestones are now deemed accepted. |
| **Why it matters** | If a latent defect surfaces (e.g., a data integrity error in genealogy tracking that only manifests at scale), Kovound cannot reject the milestone or invoke § 5.7 (repeated failure → refund). Its remedy is limited to the § 9.2 warranty (correction, or termination + refund of prepaid fees if uncorrected within 60 days). |
| **Recommended fix** | No contractual fix available post-go-live. Mitigate by: (a) ensuring the hypercare period (Milestone M7) is thoroughly documented; (b) tracking all Priority 1 and 2 Incidents during hypercare to confirm they are Resolved before M7 acceptance; and (c) maintaining a robust change control and validation process so that new defects are caught early. |

---

### Issue 10: Auto-Renewal Plus Exclusivity Tail = Extended Lock-In

| | |
|---|---|
| **Where** | Agreement §§ 4.4, 14.2 |
| **What** | The Agreement auto-renews for 1-year terms unless 180 days' notice is given (§ 14.2). The exclusivity clause runs for the Term *plus 24 months* (§ 4.4). If Kovound allows the Agreement to renew in 2031, the exclusivity tail extends further. |
| **Why it matters** | Kovound must calendar the non-renewal notice deadline (180 days before the end of each term) and decide well in advance whether to renew or transition. The 24-month exclusivity tail means that even if Kovound gives non-renewal notice, it cannot deploy alternative MES/QMS/traceability software at any of its (or its Affiliates') facilities for 2 years after the Term ends. |
| **Recommended fix** | Set an internal reminder for no later than June 2030 (to allow for the 180-day notice before the March 2031 Initial Term expiry) to begin evaluating alternatives. If the Arbelon merger introduces a group-wide software strategy, address the exclusivity scope in the Change of Control consent negotiation (Issue 3). |

---

### Issue 11: Cyber Policy First-Party Sublimits

| | |
|---|---|
| **Where** | Certificate of Insurance § 10.3(b) |
| **What** | The Cyber policy's first-party sublimits are: breach response $5M; business interruption $2.5M; data restoration $1M; cyber extortion $1M; funds transfer fraud/social engineering $250K. |
| **Why it matters** | The $250K social engineering sublimit is particularly relevant given the merger-related phishing risk flagged in the notice letter (¶ 7.4). If Noutor is successfully phished into redirecting a payment, its own insurance recovery is capped at $250K, which could affect its financial stability and its ability to perform under the Agreement. |
| **Recommended fix** | No direct contractual fix. Monitor Noutor's financial health. The notice letter's warning about phishing (¶ 7.4) is appropriate; ensure Kovound's own AP team follows the verification procedure described in ¶ 5.2. |

---

### Issue 12: DPA Subprocessor General Authorization – Weak Remedy

| | |
|---|---|
| **Where** | DPA §§ 6.1–6.3 |
| **What** | Kovound granted general authorization for Noutor to engage subprocessors. If Kovound objects to a new subprocessor and the parties cannot resolve the objection in 30 days, Kovound's only remedy is to terminate the affected Order Form for the services that cannot be provided without that subprocessor (§ 6.3(b)). |
| **Why it matters** | For a critical manufacturing system, the ability to force termination of the entire arrangement over a subprocessor change is a weak remedy. More practically, if Noutor migrates hosting to a new cloud provider with weaker security, Kovound's options are limited. |
| **Recommended fix** | At the next DPA amendment (which may be triggered by the Issue 2 fix), seek to change from general authorization to specific authorization (Kovound must approve each subprocessor in advance). If Noutor resists, at minimum require that any new subprocessor be located in the United States and subject to the same security standards in Annex 2. |

---

### Issue 13: Press Release – Verify Written Approval

| | |
|---|---|
| **Where** | Agreement § 18.4; Press Release (October 29, 2026) |
| **What** | Section 18.4 permits Noutor to issue a go-live press release only "with Licensee's prior written approval of the content." The press release includes quotes attributed to Kovound's COO and a CSV team member. |
| **Why it matters** | If Kovound did not provide written approval of the content (as distinct from general consent to the announcement), Noutor is in technical breach. This is a minor point but relevant to the pattern of Noutor's compliance with contractual notice/approval requirements. |
| **Recommended fix** | Confirm internally whether written approval of the press release content was provided. If not, document the breach (even if not worth pursuing) as part of the overall file. |

---

### Issue 14: Order Form Purchase Order – Confirm Issued

| | |
|---|---|
| **Where** | Order Form, header table ("To be issued by Licensee within ten (10) Business Days after the Order Form Effective Date") |
| **What** | Kovound was to issue a purchase order by ~March 30, 2026. No PO is in the folder. |
| **Why it matters** | Order Form § 9.2 provides that PO terms are administrative only and cannot modify the Agreement. The failure to issue a PO is therefore unlikely to have legal consequences, but it could create a minor administrative friction point (e.g., Noutor's AR team expecting a PO reference on invoices per § 6.5(a)). |
| **Recommended fix** | Confirm with Kovound's AP team whether the PO was issued. If not, issue one now for housekeeping purposes. |

---

## Priority 4 – Low / Informational

### Issue 15: Insurance Policy Period vs. Agreement Term

| | |
|---|---|
| **Where** | Certificate of Insurance (all policies expire 01/01/2027); Agreement § 16.3 (insurance required "during the Term and for two (2) years thereafter") |
| **What** | The Agreement runs to March 2031 (plus 2 years = March 2033). Current policies expire January 2027. |
| **Why it matters** | Noutor must renew and provide updated certificates. The notice letter (¶ 9.1) already requests this. Track compliance. |
| **Recommended fix** | Calendar the January 2027 renewal. If no updated certificate is received by mid-January 2027, send a reminder citing § 16.3. |

---

### Issue 16: Quality Agreement – ISO 9001 Certification Verification

| | |
|---|---|
| **Where** | Quality Agreement § 4.2; Press Release § 6 |
| **What** | Noutor's QMS must be certified to ISO 9001:2015. The press release confirms this. Noutor must notify Kovound within 10 Business Days of any suspension, withdrawal, or material change (§ 4.2). |
| **Why it matters** | If Noutor's certification lapses, it is a breach of the Quality Agreement and could affect Kovound's own FDA compliance (supplier qualification). |
| **Recommended fix** | Verify the ISO 9001 certificate as part of the Q1 2027 supplier review (which the notice letter already anticipates in ¶ 7.3). |

---

### Issue 17: Service Level Credits – 40% Monthly Cap

| | |
|---|---|
| **Where** | Service Level Schedule § 8.3 |
| **What** | Total service credits in any month are capped at 40% of Monthly Recurring Fees (~$61,333/month based on the $1.84M annual fee). |
| **Why it matters** | In a month with severe degradation (e.g., 97% availability + multiple missed P1 resolution targets), Kovound's maximum credit is $61,333. For a facility running 24/7/365 production, the actual cost of downtime (lost throughput, expedited shipping, overtime) likely far exceeds this. |
| **Recommended fix** | The cap is a standard limitation and difficult to change post-signing. Ensure the Chronic Service Level Failure termination right (§ 9.3) is well-understood internally as the primary remedy for persistent underperformance. |

---

### Issue 18: Agreement § 7.4 – Suspension Limited to Professional Services

| | |
|---|---|
| **Where** | Agreement § 7.4 |
| **What** | If Kovound is >60 days late on undisputed amounts, Noutor may suspend Professional Services but "shall not suspend Licensee's access to or use of the Software in its production environment for non-payment except by termination in accordance with Section 14." |
| **Why it matters** | This is protective of Kovound. No action needed, but worth confirming the client's AP team understands that even in a payment dispute, production access cannot be cut short of a formal termination. |
| **Recommended fix** | None. Informational. |

---

### Issue 19: DPA – Data Deletion Timeline vs. Regulatory Retention

| | |
|---|---|
| **Where** | DPA § 11.2 (deletion within 60 days after export); Agreement § 13.5 (records must be maintained for design and expected life of devices); Quality Agreement § 9.1 |
| **What** | Upon termination, Noutor deletes Personal Data within 60 days after the export period. However, device history records must be retained for the design and expected life of the devices (decades for orthopedic implants). |
| **Why it matters** | The DPA's deletion obligation is subject to § 11.3 (retention required by law), and the Agreement's § 13.5 explicitly acknowledges the long-term retention requirement. In practice, this should not be a conflict because the export under § 13.6 gives Kovound the data before deletion. But if the export is incomplete or corrupted, Kovound could lose records it is legally required to maintain. |
| **Recommended fix** | Ensure the § 13.6 data export is tested during the transition planning (if/when Kovound ever exits the Agreement). Include a data integrity verification step in the export. |

---

### Issue 20: Term Sheet – Non-Binding But Useful as Evidence of Intent

| | |
|---|---|
| **Where** | Term Sheet §§ 1.3, 10.1–10.2, 23.3 |
| **What** | The Term Sheet is non-binding (except § 20 Binding Provisions). However, it documents the Parties' negotiated positions on exclusivity (Warsaw only, Initial Term only, no Affiliates) and governing law (Delaware). |
| **Why it matters** | If Kovound ever needs to argue that § 4.4 of the Agreement was a drafting error or that the parties' intent was as reflected in the Term Sheet, the Term Sheet is key evidence. Under Delaware law (which the Agreement selects), extrinsic evidence may be admissible to resolve ambiguity, though § 18.12 (mutual negotiation, no strict construction) cuts both ways. |
| **Recommended fix** | Preserve the Term Sheet and all negotiation correspondence in the contract file. Do not destroy or alter. |

---

## Suggested Next Steps (in order)

1. **Immediately** (before January 15, 2027 merger close): Send supplemental letter to Noutor requesting written consent to the Change of Control under § 15.2. Bundle in: (a) request to conform Order Form § 7 governing law to Delaware; (b) request to narrow § 4.4 exclusivity to Warsaw facility / MES and traceability software only; (c) request to amend DPA § 9.1 to preserve the uncapped Security Incident remedy; (d) request to amend § 10.2(b) to exclude software-caused product liability. Frame as conditions of consent.

2. **Within 30 days**: Confirm source code escrow has been established (Issue 5). If not, issue a cure notice under § 14.3.

3. **By January 2027**: Track Noutor's insurance renewal. Request updated certificates with additional insured status and defense-outside-the-limits structure (Issues 7–8).

4. **Q1 2027**: Conduct the anticipated supplier review (SOC 2 report, pen test summary, ISO 9001 verification) per the notice letter ¶ 7.3 and Quality Agreement § 4.4.

5. **Ongoing**: Calendar the non-renewal notice deadline (180 days before end of each term) and the exclusivity tail expiry.