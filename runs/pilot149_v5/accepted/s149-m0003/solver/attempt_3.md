# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Nailus Technical Fabrics, Inc. – Vosand Systems LLC Software License: Issue Identification and Recommended Fixes

---

## Scope

I have reviewed all ten documents in the matter folder: the Software License Agreement (10 pp.), Order Form No. 1 (3 pp.), Service Level Schedule (5 pp.), Data Processing Addendum (5 pp.), Quality Agreement (6 pp.), Amendment No. 1 (3 pp.), Vosand Fee Adjustment Notice (4 pp.), Parent Guaranty (5 pp.), License Agreement Prior Draft v2 (4 of 5 pp. available), and Implementation Kickoff Minutes (5 of 6 pp. available). This memo identifies issues material to Nailus as Licensee, with citations to the specific document and section, an explanation of why each matters, and a recommended fix. Items I could not resolve from the documents alone are flagged at the end.

---

## A. High-Priority Issues

### 1. Overly Broad Exclusivity / Platform Commitment

**Where:** Order Form No. 1, Part B, Special Term S-3.

**What it says:** During the 60-month Initial Term and for 24 months after expiration or termination for any reason, Nailus shall not "use, license, develop in-house or procure from any person other than Licensor any manufacturing execution, production analytics or quality inspection software, for use at any facility owned or operated by Licensee or its Affiliates anywhere in the world."

**Why it matters:** This is the single most restrictive commercial term in the contract suite. It locks Nailus to Vosand for a minimum of 84 months (60 + 24) and extends to all Nailus and Affiliate facilities globally. The prohibition on "develop[ing] in-house" software is particularly concerning for a manufacturing company that invests in continuous process improvement: even a simple internal analytics dashboard or a custom quality-inspection tool could arguably fall within "production analytics" or "quality inspection software." The clause has no exception for Licensor insolvency, material breach, or failure to meet service levels. If Vosand's software underperforms or the company fails, Nailus cannot migrate to an alternative without breaching S-3.

**Recommended fix:** Negotiate an amendment (or, if the relationship is still in implementation, raise it before Phase 2 approval) to: (a) limit the scope to software performing the same specific functions as the three licensed modules (line monitoring, operator log-in, vision defect inspection) rather than the broader categories "manufacturing execution, production analytics or quality inspection"; (b) limit the geographic and entity scope to the Licensed Sites rather than "any facility… anywhere in the world"; (c) reduce the post-termination tail from 24 months to 12 months; and (d) add carve-outs for cases where Licensor is in material breach, becomes insolvent, or the Agreement is terminated for Chronic Failure under Service Level Schedule § 11.

---

### 2. 60-Month Automatic Renewal

**Where:** Software License Agreement § 12.2; Order Form No. 1, Commercial Terms, Item 4 (Initial Term = 60 months).

**What it says:** Upon expiry of the Initial Term, the Agreement "shall automatically renew for successive renewal terms (each a 'Renewal Term'), each equal in length to the Initial Term," unless either party gives written notice of non-renewal at least 90 days before the end of the then-current term.

**Why it matters:** Each Renewal Term is 60 months. If Nailus misses the 90-day non-renewal window, it is locked in for another five years. Combined with the S-3 exclusivity tail (24 months post-termination), the effective lock-in could extend to 84 months beyond the Initial Term. The Prior Draft v2 (§ 12.2) provided for 12-month Renewal Terms; the final Agreement changed this to "equal in length to the Initial Term" without any annotation in the documents I have reviewed explaining the change.

**Recommended fix:** (a) Immediately calendar the non-renewal notice deadline (90 days before March 2, 2031, i.e., by approximately December 2, 2030) and set internal reminders well in advance. (b) At the first annual review under Service Level Schedule § 13.4 or the annual quality review under Quality Agreement § 11.2, raise the renewal term length and seek to amend § 12.2 to provide for 12-month renewal terms or, at minimum, a shorter non-renewal notice period. (c) Confirm with the deal team whether the change from 12-month to 60-month renewals was a deliberate negotiating concession.

---

### 3. Conflict Between DPA § 9.4 and Agreement § 11.4(c) on Liability Cap

**Where:** Data Processing Addendum § 9.4 ("Each party's liability arising out of or in connection with this DPA is subject to Section 11 of the Agreement"); Software License Agreement § 11.4(c) (the limitations in §§ 11.1 and 11.3 "do not apply to… any liability of either party arising under the Data Processing Addendum").

**Why it matters:** These two provisions directly contradict each other. DPA § 9.4 subjects DPA liability to the Agreement's cap (12 months of fees ≈ $412,000–$430,540). Agreement § 11.4(c) carves DPA liability out of the cap entirely. Under the order of precedence in Agreement § 1.3, the Agreement body prevails over the DPA, so § 11.4(c) should control and DPA liability should be uncapped. But the express language in DPA § 9.4 creates ambiguity that Vosand could exploit in a dispute, particularly after a biometric data breach where statutory damages could be substantial.

**Recommended fix:** Amend DPA § 9.4 to read: "Each party's liability arising out of or in connection with this DPA is subject to Section 11 of the Agreement, except that, pursuant to Section 11.4(c) of the Agreement, the exclusions in Section 11.1 and the cap in Section 11.3 do not apply to liability arising under this DPA." This removes the ambiguity without changing the substantive allocation.

---

### 4. DPA § 9.2 – One-Way Controller Indemnity for Biometric Privacy with No Processor-Fault Carve-Out

**Where:** Data Processing Addendum § 9.2.

**What it says:** Nailus (Controller) indemnifies Vosand (Processor) for all claims "arising out of or relating to… (b) the collection of Operator Biometric Data and the lawfulness of the processing of Operator Biometric Data, including any claim by an Authorized User, a class of Authorized Users or a governmental authority alleging a failure to provide notice, obtain consent or release, publish a retention policy or otherwise comply with Biometric Privacy Laws."

**Why it matters:** This indemnity is not limited to Nailus's own failures. If Vosand's software has a defect that causes fingerprint templates to be retained beyond the period Nailus specified under DPA § 5.3, or if the operator log-in module transmits raw fingerprint images contrary to Annex 2, item 3, the resulting claim by an employee or regulator would still trigger Nailus's indemnity to Vosand. There is no carve-out for claims "to the extent caused by Processor's breach of this DPA." Compare DPA § 9.1, which gives Nailus a Processor indemnity for breach of the DPA or Applicable Data Protection Law – but § 9.2 does not mirror that limitation.

**Recommended fix:** Amend DPA § 9.2(b) to add: "provided that this indemnity does not apply to the extent the claim is caused by Processor's or any Subprocessor's breach of this DPA, failure to implement the technical and organizational measures in Annex 2, or processing of Personal Data other than in accordance with Controller Instructions."

---

### 5. Bodily Injury / Property Damage Indemnity Now Subject to the Liability Cap

**Where:** Software License Agreement § 10.3 (Bodily Injury and Property Damage); § 11.4 (Exclusions from Limitations). Compare License Agreement Prior Draft v2 § 11.3(c).

**What it says:** In the Prior Draft v2, § 11.3(c) excluded "either party's obligations under Section 10.3" from the liability cap. In the final Agreement, § 11.4 lists five exclusions from the cap, and Section 10.3 is not among them. The cap in § 11.3 is 12 months of fees (approximately $412,000–$430,540).

**Why it matters:** If a Vosand employee's negligence at a Nailus plant causes a serious workplace injury or significant equipment damage, Nailus's contractual recovery from Vosand is capped at roughly $412,000. While the insurance requirements in § 14.1 (CGL of $2M per occurrence) provide a backstop, insurance is not the same as a direct contractual obligation, and there may be gaps (e.g., if the insurer denies the claim or if the loss exceeds policy limits). The removal of this exclusion between the draft and the final appears to have been made without a corresponding increase in insurance limits or a super-cap for personal injury.

**Recommended fix:** (a) Confirm with the deal team whether this change was intentional. (b) If it was not deliberate, seek an amendment to add § 10.3 back to the exclusions in § 11.4. (c) If it was a deliberate trade-off, ensure that the insurance requirements in § 14.1 are adequate (the $2M CGL limit may be insufficient for a multi-plant manufacturing environment) and that Nailus's own workers' compensation and employer's liability coverage is coordinated with the contractual cap.

---

### 6. Amendment No. 1 – Implementation Fee Amortization Period Shorter than the Term

**Where:** Amendment No. 1 § 2.1 (replacing Agreement § 10.1(c)).

**What it says:** If Licensor terminates the license due to an unresolvable IP infringement, the refund includes "the unamortized portion of the Implementation Fees, calculated on a straight-line basis over five (5) years from acceptance."

**Why it matters:** The Initial Term is 60 months. If acceptance at a site occurs at month 6, the Implementation Fees are fully amortized by month 66 (5 years post-acceptance). If an IP claim forces termination at month 70, the "unamortized portion" is zero – Nailus recovers no Implementation Fees despite having 10+ years of the Term remaining (including any Renewal Terms). The same issue existed in the original Agreement § 10.1(c) and was carried forward unchanged in the Amendment.

**Recommended fix:** Amend the amortization period to "the shorter of five (5) years from acceptance or the remainder of the then-current Term (including any Renewal Term to which the Agreement has renewed)." Alternatively, amortize over the full Initial Term (60 months from acceptance).

---

### 7. Ambiguity in "All Fees Paid for That Licensed Site" on Acceptance Failure

**Where:** Software License Agreement § 3.6 (last sentence); Quality Agreement § 5.6 (linking validation failure to acceptance failure); Order Form No. 1, Item 5 (Annual License Fee is a single amount covering both Licensed Sites).

**What it says:** If the Licensed Software fails acceptance after a second resubmission at a Licensed Site, "Licensee may… terminate this Agreement with respect to the affected Licensed Site and receive a refund of all Fees paid for that Licensed Site."

**Why it matters:** The Annual License Fee of $412,000 (now $430,540) is a single fee covering both the Greenville and Dalton plants. It is not allocated per site. "All Fees paid for that Licensed Site" could mean: (a) only the Implementation Fees attributable to that site (Milestones M2–M3 for Greenville, M4–M6 for Dalton), or (b) a pro rata share of the Annual License Fee plus the Implementation Fees. If Vosand interprets it as (a), Nailus loses its Annual License Fee payment (which was invoiced in advance for both sites) when it terminates for one site's failure.

**Recommended fix:** Amend § 3.6 to clarify that "all Fees paid for that Licensed Site" includes a pro rata share of the Annual License Fee (allocated equally between the two Licensed Sites, or in such other proportion as the parties agree) plus all Implementation Fees invoiced for that site. Alternatively, allocate the Annual License Fee per site in the Order Form.

---

## B. Medium-Priority Issues

### 8. Service Credit Cap May Be Inadequate Relative to Production Loss

**Where:** Service Level Schedule § 10.2 (cap = 25% of Monthly Fee per Measurement Period).

**Why it matters:** At the current Monthly Fee of $34,333.33, the maximum monthly credit is $8,583.33. At the adjusted Monthly Fee of $35,878.33, it is $8,969.58. For a geotextile manufacturing operation, a single day of unplanned line stoppage could cost well in excess of this amount in lost production, overtime to catch up, and customer penalty exposure. The Service Credits are expressly characterized as a "price adjustment" (Agreement § 11.6), not compensation for loss. While Nailus can pursue damages above the credit for a material breach (subject to the cap in § 11.3), the practical effect is that for recurring-but-not-"chronic" service failures, Nailus's monetary remedy is modest.

**Recommended fix:** (a) At the annual Service Level review (SLS § 13.4), propose increasing the cap to 50% of Monthly Fee or adding a separate uncapped remedy for Severity 1 Incidents that cause Live Production downtime exceeding 8 hours. (b) Ensure the Chronic Failure threshold (SLS § 11.1) is calibrated so that a pattern of serious but individually non-chronic failures still triggers a termination right.

---

### 9. Termination for Non-Payment of Any Undisputed Amount

**Where:** Software License Agreement § 12.5.

**What it says:** Licensor may terminate the entire Agreement if Licensee fails to pay "any undisputed amount" within 30 days after written notice referencing § 12.5.

**Why it matters:** There is no materiality threshold. A $500 expense invoice that is paid late (e.g., due to an AP processing error) could, in theory, give Vosand the right to terminate the entire Agreement after 30 days' notice. While § 5.4 protects good-faith disputes, a simple payment delay on an undisputed amount is not a "dispute."

**Recommended fix:** Amend § 12.5 to add a materiality qualifier: "any undisputed amount exceeding $[X] or representing more than [Y]% of the Annual License Fee." Alternatively, require that the notice under § 12.5 specifically identify the amount and that the failure continue for 60 days (not 30) after notice.

---

### 10. Transition Services at Undefined "Then-Current Professional Services Rates"

**Where:** Software License Agreement § 13.2 (last sentence).

**What it says:** "Transition services beyond the provision of Licensee Data under Section 6.5 shall be charged at Licensor's then-current professional services rates."

**Why it matters:** "Then-current professional services rates" are not defined anywhere in the Agreement or Order Form. In a contested termination scenario, Vosand could set these rates at a level that makes transition prohibitively expensive, effectively holding Nailus's operations hostage during the 6-month transition window. The same language appears in § 4.5 (chargeable support for excluded Errors).

**Recommended fix:** Add a schedule of professional services rates to the Order Form (or a cap, e.g., "not to exceed $[X] per hour for engineers and $[Y] per hour for project managers"), or provide that rates shall be "reasonable and not to exceed the rates set out in [reference]." At minimum, require 30 days' prior written notice of any rate increase applicable to transition services.

---

### 11. First Invoice Compliance and Payment Clock

**Where:** Implementation Kickoff Minutes § 9.4; Order Form No. 1, Item 7(d); Agreement § 5.3.

**What it says:** The first Annual License Fee invoice of $412,000 was issued on March 2, 2026, but "will be reissued with Nailus's purchase order number once received, so that it meets the invoice requirements in Item 7(d)." Item 7(d) requires each invoice to reference the Order Form and Nailus's PO number. Payment terms are 45 days from receipt (§ 5.3).

**Why it matters:** If the 45-day clock runs from the March 2 invoice (which lacked the PO number and was therefore non-compliant with Item 7(d)), the payment was due approximately April 16, 2026. If it runs from the reissued invoice, the due date is later. The documents do not confirm when the reissued invoice was sent or whether Nailus has already paid. If Nailus paid based on the reissue date but Vosand considered the March 2 date controlling, there could be a latent late-payment issue (interest under § 5.5, or even a § 12.5 termination trigger).

**Recommended fix:** Confirm with Nailus AP whether the first Annual License Fee has been paid and, if so, the date of payment and which invoice it was applied against. If there is any ambiguity, send a written confirmation to Vosand's finance contact (Lorraine Beckett) that payment was made in response to the reissued (compliant) invoice and that the 45-day period ran from that invoice's date.

---

### 12. Fee Adjustment Notice – Amended Purchase Order Deadline

**Where:** Vosand Fee Adjustment Notice § 6.2(c); Schedule 2.

**What it says:** Vosand requests that Nailus issue "a new or amended purchase order reflecting the adjusted Annual License Fee before February 15, 2027, so that the invoice can be issued with the correct purchase order number."

**Why it matters:** If Nailus misses the February 15 deadline, the March 2, 2027 invoice for the adjusted fee of $430,540 may lack the required PO reference under Item 7(d). This repeats the issue in paragraph 11 above and could delay the start of the 45-day payment period or create a dispute about whether the invoice is "compliant."

**Recommended fix:** Diarize the February 15, 2027 deadline and ensure Nailus's procurement team issues the amended PO well in advance. Confirm in writing with Vosand that the 45-day payment period for the adjusted fee invoice runs from receipt of the compliant (PO-referenced) invoice.

---

### 13. Dalton Testing in Greenville Test Environment

**Where:** Implementation Kickoff Minutes § 4.3(c).

**What it says:** "a production environment at Dalton, with Dalton testing to be carried out in the Greenville test environment unless the Implementation Plan provides otherwise."

**Why it matters:** The two plants have different production lines (14 at Greenville, 9 at Dalton), potentially different PLC platforms (the minutes note legacy controllers at Greenville, § 7.2), and different product mixes. Testing Dalton's configuration in Greenville's test environment may not replicate Dalton-specific conditions (line speeds, web widths, ambient conditions). If configuration issues are not caught until on-site testing at Dalton, this could delay Phase 2 acceptance (Milestone M5) and Milestone M6 (30 days of clean production).

**Recommended fix:** In the Implementation Plan (due April 1, 2026 per Action Item A10), require a dedicated test configuration for Dalton that mirrors its specific line and PLC environment, or at minimum a documented gap analysis identifying which aspects of Dalton's environment cannot be tested in Greenville and how those will be validated on-site.

---

### 14. Guarantor Is Also a Subprocessor

**Where:** Data Processing Addendum, Annex 3 (Vosand Group Holdings, Inc. listed as Subprocessor for "Shared corporate IT services and Level 3 engineering support"); Parent Guaranty (Vosand Group Holdings, Inc. is the Guarantor).

**Why it matters:** The same entity that backs Vosand's obligations under the Guaranty is also processing Nailus's Personal Data as a Subprocessor. This creates a structural concentration risk: if a data breach occurs at Vosand Group Holdings' IT infrastructure, it triggers both (a) a Personal Data Breach notification and potential indemnity under the DPA, and (b) a Performance Demand under the Guaranty. While not a legal defect, it means that a single incident at the parent company could simultaneously implicate data protection obligations and the guaranty, potentially straining the relationship at the worst possible time.

**Recommended fix:** No contractual fix required, but ensure that Nailus's information security team (Wesley Albrecht) is aware of this arrangement and that the DPA audit rights (§ 13.2) are exercised with respect to Vosand Group Holdings' IT environment at least once during the Term.

---

## C. Lower-Priority Issues and Observations

### 15. Component Register Designated as Licensor's Confidential Information

**Where:** Amendment No. 1 § 3.2 (new Agreement § 2.11(c)).

**Why it matters:** The Component Register (identifying all Third-Party Components, their open-source licenses, known vulnerabilities, etc.) is Licensor's Confidential Information. Nailus may share it only with "its auditors and its customers' quality auditors in accordance with Section 14.3." This could restrict Nailus's ability to share component vulnerability information with its own IT security team's external consultants, or with regulators if a critical vulnerability is discovered.

**Recommended fix:** Clarify that § 2.11(c) does not restrict disclosure to Nailus's own personnel (including IT security) or disclosure required by law or regulatory obligation. The existing compelled-disclosure provision in Agreement § 8.4 should cover the latter, but express language would reduce ambiguity.

---

### 16. Licensee Responsible for All Affiliates' Acts and Omissions

**Where:** Software License Agreement § 2.2.

**Why it matters:** "Licensee is responsible for the acts and omissions of its Authorized Users and Affiliates in connection with the Licensed Software as if they were its own." The definition of "Affiliate" (§ 1.1) captures any entity under common 50%+ control. If a Nailus Affiliate in another country uses the software in a way that violates § 2.4 restrictions (e.g., reverse engineering), Nailus is in breach.

**Recommended fix:** Ensure that all Affiliates that will have access to the Licensed Software are made aware of their obligations (or those of their personnel) under the Agreement. Consider whether a flow-down requirement (Affiliate must agree to be bound by equivalent terms) should be added.

---

### 17. Aggregated Data Permission

**Where:** Software License Agreement § 6.2.

**Why it matters:** Licensor may compile "anonymized usage statistics… such as uptime, error rates and feature usage" provided they do not include "production volumes, recipes, process parameters, defect images or other information about Licensee's manufacturing processes." The line between "error rates" (permitted) and information that reveals production patterns (prohibited) can be blurry. For example, a high error rate on a specific module at a specific time could indicate a production issue.

**Recommended fix:** Low risk given the specific carve-outs. If Nailus is concerned, request at the annual review that § 6.2 be amended to require that aggregated statistics be compiled only across a minimum number of licensees (e.g., no fewer than 10) to prevent re-identification.

---

### 18. Exclusive Jurisdiction in Wilmington, Delaware

**Where:** Software License Agreement § 16.3; Parent Guaranty § 13.2.

**Why it matters:** Any litigation must be brought in Wilmington, Delaware. For Nailus (headquartered in Greenville, SC), this adds travel and logistical cost. The Governing Law is also Delaware (§ 16.1), which is at least consistent.

**Recommended fix:** Not worth the negotiating capital to change at this stage. Ensure that outside counsel in Wilmington is identified and engaged on a standby basis.

---

### 19. Fee Adjustment Takes Effect During Implementation

**Where:** Vosand Fee Adjustment Notice § 4.4; Order Form No. 1, Item 11 (Phase 2 target: March 31, 2027; Phase 3 target: June 30, 2027).

**Why it matters:** The adjusted Annual License Fee of $430,540 applies from March 2, 2027, regardless of whether Phase 2 (Dalton) or Phase 3 (stabilization) is complete. Nailus pays the full increased fee for both sites even though Dalton may not be in Live Production until late March 2027 at the earliest.

**Recommended fix:** This is consistent with the Agreement's structure (the Annual License Fee covers both Licensed Sites from the Effective Date). It was not a negotiated issue at signing. If Nailus wants to address this going forward, it could raise it at the annual review, but the leverage is limited given that the fee structure was agreed at the outset.

---

### 20. Operator Biometric Data Retention – Internal Action Item

**Where:** Data Processing Addendum § 5.3; Implementation Kickoff Minutes, Action Item A22.

**Why it matters:** DPA § 5.3 requires Nailus to "establish the retention periods for Operator Biometric Data and shall notify them to Processor in writing before Go-Live of the operator log-in module at each Licensed Site." Action Item A22 (owner: G. Ostrander) is due "Before Go-Live of operator log-in module at Greenville." If this is not completed, Nailus is in breach of the DPA, and under DPA § 9.2, Nailus indemnifies Vosand for claims arising from failure to comply with Biometric Privacy Laws (which in several states require a retention schedule).

**Recommended fix:** Confirm with Garrett Ostrander and Nailus HR/Legal that the retention periods have been established and notified to Vosand in writing before Greenville Go-Live. If not yet done, escalate immediately – this is a hard precondition under the DPA.

---

## D. Items I Cannot Resolve from the Documents Alone

| # | Item | What I Need |
|---|---|---|
| D-1 | **Prior Draft v2, page 5.** I have only pages 1–4 of the 5-page prior draft. Page 5 likely contains the remainder of § 14 (Insurance and Guaranty) and possibly §§ 15–17. I cannot confirm whether any other provisions were added, deleted or modified between the draft and the final Agreement beyond what I have already identified. | The full text of page 5 of `license_agreement_prior_draft_v2.md`. |
| D-2 | **Kickoff Minutes, page 6.** I have only pages 1–5 of the 6-page minutes. Page 6 likely contains the remainder of the approval section (§ 17) and possibly additional action items or a sign-off. | The full text of page 6 of `implementation_kickoff_minutes.md`. |
| D-3 | **Status of Action Items A1–A23.** The minutes set numerous deadlines (March–May 2026). I cannot determine from the documents whether these were completed on time. In particular: was the draft Implementation Plan delivered by April 1 (A10)? Was the hardware specification delivered by March 30 (A9)? Were the Defect Catalogues provided by March 27 (A8)? Was the biometric retention period notified (A22)? | A project status report or confirmation from Garrett Ostrander on which action items are complete. |
| D-4 | **First Annual License Fee payment.** The minutes indicate the invoice was reissued to include the PO number, but I cannot confirm whether and when payment was made, or whether any late-payment interest has accrued. | Confirmation from Nailus AP of payment date and amount for the first Annual License Fee invoice. |
| D-5 | **Component Register delivery.** Amendment No. 1 § 3.2(b) required delivery of the Component Register for Greenville within 20 Business Days after the Amendment Effective Date (September 14, 2026), i.e., by approximately October 6, 2026. I cannot confirm whether it was delivered. | Confirmation from Nailus IT/Security (Wesley Albrecht) whether the Component Register has been received and reviewed. |
| D-6 | **Vosand Quality Lead notification.** Quality Agreement § 3.1 required notification within 5 Business Days of March 2, 2026. The minutes (§ 6.1) confirm this was done on March 6, 2026. However, I note the minutes state this was by email – the Quality Agreement does not specify the method of notification, and Agreement § 17.1 requires formal notices to be by hand, courier, or email with courier confirmation. A Quality Lead appointment may not constitute a "notice" under § 17.1, so this is likely fine, but worth confirming. | Low risk; no action needed unless a dispute arises. |
| D-7 | **Nailus travel and expense policy.** Action Item A17 required Ostrander to send Nailus's T&E policy to Whitcombe by March 13, 2026. Agreement § 5.8 requires expenses to be incurred "in accordance with Licensee's travel and expense policy as provided to Licensor." If the policy was not provided, the basis for expense reimbursement is unclear. | Confirmation that the T&E policy was delivered to Vosand. |
| D-8 | **Insurance certificates.** Agreement § 14.1 requires Licensor to maintain specified insurance and provide certificates "on Licensee's request." I have no evidence in the folder that certificates have been requested or provided. | Confirm whether Nailus has requested and received current certificates of insurance from Vosand. |

---

## E. Summary of Recommended Actions (Priority Order)

1. **Immediately:** Confirm biometric retention periods have been notified to Vosand (DPA § 5.3 / Action Item A22). If not, do so before Greenville Go-Live.
2. **Immediately:** Confirm first Annual License Fee payment status and resolve any invoice-compliance ambiguity (Issue 11).
3. **Before Phase 2 approval (Nailus's written go-ahead for Dalton):** Raise Issue 1 (S-3 exclusivity) and Issue 2 (renewal term length) with Vosand. Phase 2 approval is Nailus's leverage point – without it, Phase 2 cannot start (Order Form, Item 11).
4. **Before February 15, 2027:** Issue amended purchase order for the adjusted Annual License Fee (Issue 12).
5. **At the first quarterly service review (SLS § 13.2) or annual review (SLS § 13.4):** Raise Issues 3 (DPA cap conflict), 4 (biometric indemnity carve-out), 8 (service credit cap), 9 (non-payment termination threshold), and 10 (transition rates).
6. **At the next Amendment opportunity:** Address Issues 5 (bodily injury cap), 6 (amortization period), 7 (per-site fee allocation), and 15 (Component Register confidentiality).
7. **Ongoing:** Calendar the 90-day non-renewal notice deadline (approximately December 2, 2030 for the Initial Term; then 90 days before the end of each subsequent 60-month Renewal Term).

---

*This memo is based solely on the ten documents in the matter folder. It does not constitute legal advice to Nailus and should be reviewed by the responsible partner before any communication with the client or counterparty.*