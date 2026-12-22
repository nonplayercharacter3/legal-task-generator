# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Trorosk Pharma Distribution LLC – Review of Tonun Cold Chain Logistics Agreement Package

---

## Summary

I have reviewed all seven documents in the matter folder: the Master Services Agreement (MSA), the Data Processing Addendum (DPA), the Service Level Schedule (SLS), the Side Letter re: Minimum Spend Deferral, Amendment No. 1, the Saltfern Packaging Supply Agreement, and the Mutual NDA. Below are the issues I identified, organized by severity. Each entry cites the document and section, explains why it matters for Trorosk, and offers a recommended fix.

---

## A. Critical Issues

### 1. Change of Control – Kelderwick Merger Triggers Triple Financial Exposure

**Where:** MSA § 16.2; MSA § 14.6; Side Letter § 5.1(c) and § 5.3.

**Issue:** MSA § 16.2 provides that any Change of Control of Customer requires Provider's prior written consent; if it occurs without consent, Provider may terminate on 30 days' notice and recover the Early Termination Fee (ETF) under § 14.6. The ETF equals 50% of the Minimum Spend that would have applied for the remainder of the Initial Term (i.e., up to 50% × $3.6M × remaining years, prorated daily).

The Side Letter (Recital B) confirms that Trorosk entered into a Merger Agreement with Kelderwick Health Partners on November 12, 2026, with closing expected in Q1 2027. The Side Letter does **not** obtain Provider's consent to that Change of Control, nor does it modify § 16.2.

Compounding this, Side Letter § 5.1(c) accelerates the entire unpaid Deferred Shortfall Amount if the Agreement "expires or is terminated for any reason" before the shortfall is paid in full. Section 5.2 carves out only Customer terminations under §§ 14.3, 14.4, 14.5, and 18.3 — a Provider termination under § 16.2 is **not** carved out. Section 5.3 then provides that the accelerated balance is payable *in addition to* the ETF.

**Why it matters:** If the Kelderwick merger closes without Provider's consent, Provider can (a) terminate the Agreement, (b) collect the ETF (potentially $1.8M+ depending on timing), and (c) accelerate the entire Deferred Shortfall Amount (up to $300K+ on the illustrative figures in Side Letter Annex 1). Total exposure could exceed $2M in a single event, on top of the operational disruption of losing the logistics provider mid-merger.

**Recommended fix:** Before the Kelderwick merger closes, Trorosk should negotiate a written consent or waiver from Provider under § 16.2, or amend the Side Letter to (i) expressly state that Provider consents to the Kelderwick transaction as a Change of Control, and (ii) add a Provider-termination-under-§ 16.2 carve-out to Side Letter § 5.2 so the Deferred Shortfall Amount is not accelerated in that scenario.

---

### 2. Provider's Unilateral Assignment Right Without Customer Termination Trigger

**Where:** Amendment No. 1, § 2.1 (adding a sentence to MSA § 16.1); MSA § 16 (no Provider CoC provision).

**Issue:** Amendment No. 1 § 2.1 adds to MSA § 16.1: "Provider may assign this Agreement, in whole or in part, without the consent of Customer, to any Affiliate or to any successor to all or any part of its business or assets." The original MSA § 16.2 addresses only *Customer's* Change of Control. There is no provision giving Trorosk a termination right, consent right, or any other protection if *Provider* undergoes a Change of Control or is sold to a competitor or an entity with inferior capabilities.

**Why it matters:** Trorosk is locked into a 5-year initial term (with auto-renewals) and an exclusivity obligation (MSA § 3.2). If Tonun is acquired by a competitor of Trorosk, by a financially weaker entity, or by a company that deprioritizes pharmaceutical logistics, Trorosk has no contractual right to exit. The assignment right means the Agreement simply follows the assets to the new owner.

**Recommended fix:** Negotiate an amendment adding a Provider Change of Control provision that (a) requires Customer's consent (or at minimum, notice and an opportunity to terminate without penalty) if Provider undergoes a Change of Control, and (b) carves out the ETF and any Shortfall Amount if Customer terminates in response. Alternatively, limit the unilateral assignment right in Amendment No. 1 § 2.1 to assignments to Affiliates that maintain equivalent financial and operational capacity, with a Customer termination right (without ETF) if the assignee fails to meet those standards within a cure period.

---

### 3. Liability Cap Inadequate for Specialty Pharmaceutical Product Loss

**Where:** MSA § 17.5 (cap); MSA § 15.1–15.2 (Product loss); SLS § 10.2 (credit cap of 15% of Monthly Fees).

**Issue:** MSA § 17.5 caps each Party's aggregate liability per Contract Year at the greater of (i) trailing 12-month Fees and (ii) the Minimum Spend ($3.6M). This cap applies to Product loss or damage under § 15.1. The measure of recovery under § 15.2 is replacement cost (acquisition cost plus freight, handling, disposal).

Separately, SLS § 10.2 caps cumulative Service Level credits at 15% of Monthly Fees per month. At an estimated ~$300K/month in Fees, the maximum monthly credit is ~$45K.

**Why it matters:** Specialty pharmaceutical products can be extremely high-value per unit. A single major temperature excursion at the Edison or Allentown Facility could render an entire warehouse of product unsaleable. The cost of that product (acquisition + freight + disposal) could easily exceed $3.6M. The Service Level credit for SL-1 (storage temperature compliance) is only 5% of Monthly Fees (~$15K) — a fraction of the actual harm. The cap means Trorosk's maximum recovery for a catastrophic Deviation is ~$3.6M, regardless of actual loss.

**Recommended fix:** Negotiate a super-cap or carve-out for Product loss resulting from a Deviation that causes destruction or unsaleability of product, setting the cap at a multiple of the Minimum Spend (e.g., 3× or 5×) or at the actual replacement cost of the affected product. At minimum, increase the SL-1 credit percentage and/or remove the 15% aggregate credit cap for Critical Service Levels. The warehouse legal liability insurance ($10M per location under MSA § 13.1(b)) should be cited as the backstop, but the contractual cap still limits Trorosk's direct recovery from Provider.

---

## B. Significant Issues

### 4. Governing Law and Forum Split Between MSA and DPA

**Where:** MSA § 19.1 (NY law), § 19.2 (New York County courts); DPA § 12.1 (NJ law), § 12.2 (Mercer County, NJ courts).

**Issue:** The MSA designates New York law and New York County (Manhattan) as the exclusive forum. The DPA designates New Jersey law and Mercer County (where Tonun is headquartered in Lawrenceville) as the exclusive forum for data-related disputes. MSA § 2.3(b) provides that the DPA prevails "with respect to all matters relating to Customer Data."

**Why it matters:** A Security Incident that also involves a Deviation (e.g., a cyberattack that disables temperature monitoring, causing a product excursion) could implicate both regimes. Trorosk would face the complexity of potentially litigating in two different jurisdictions under two different bodies of law. The split also creates uncertainty about which forum has jurisdiction over mixed claims.

**Recommended fix:** Amend DPA § 12 to conform to the MSA's governing law and forum (NY law, New York County), or at minimum add a provision stating that where a single dispute implicates both the MSA and the DPA, the MSA's forum and governing law apply. Alternatively, if NJ law is preferred for data matters (given state privacy statutes), add a carve-out in MSA § 19.2 acknowledging the DPA's forum for purely data-protection claims.

---

### 5. Subprocessor Identity Not Actually Disclosed

**Where:** DPA Annex C, ¶¶ 1–2; DPA § 6.1.

**Issue:** DPA § 6.1 states that approved Subprocessors are "listed in Annex C." Annex C ¶ 2 identifies them only generically: "the hosting provider for Provider's warehouse management and transportation management systems, and the provider of Provider's cloud-based temperature monitoring platform." It adds that they are identified "as identified by Provider to Customer in writing on or before the date of this Addendum." There is no evidence in the folder that Provider ever delivered that written identification. Annex C ¶ 1 similarly describes data center locations generically ("Provider's primary data center and secondary disaster recovery site within the United States, as identified by Provider to Customer in writing").

**Why it matters:** Trorosk cannot verify that its data (including Patient Personal Information under Amendment No. 1) is being processed only by known, vetted entities. If a Security Incident occurs at an unidentified subprocessor, Trorosk may not learn of it promptly or be able to assess the risk. This is also a compliance gap if Trorosk is required to maintain a vendor/subprocessor inventory for its own regulatory obligations (e.g., DSCSA, state privacy laws).

**Recommended fix:** Send a written request to Provider under DPA § 9.1 (information to demonstrate compliance) demanding the specific names, locations, and data categories for each Subprocessor and data center referenced in Annex C. If Provider has not delivered the written identification, treat this as a compliance gap to be remediated before the Go-Live Date for Patient-Direct Delivery Services.

---

### 6. Exclusivity Obligation Is Broad and Long-Term

**Where:** MSA § 3.2; SLS § 1.2 (Territory = US and Canada); MSA § 14.1–14.2 (5-year Initial Term + auto-renewals).

**Issue:** During the Term, Trorosk "shall obtain all Covered Services exclusively from Provider within the Territory" and "shall not … engage any other Person to perform Covered Services within the Territory, or perform Covered Services within the Territory for its own account using its own facilities or fleet." The Territory is the entire United States and Canada. The Initial Term is five years, with automatic one-year renewals absent 180 days' notice.

**Why it matters:** Trorosk is prohibited from using its own warehouse, its own fleet, or any third-party 3PL for temperature-controlled pharma logistics anywhere in North America for at least five years (and potentially longer with renewals). If Provider underperforms in a way that doesn't meet the threshold for termination (e.g., chronic but sub-critical Service Level misses), Trorosk has no ability to supplement with another provider. This also constrains Trorosk's strategic flexibility in the event of the Kelderwick merger (e.g., if the combined entity wants to consolidate logistics with a different provider).

**Recommended fix:** Negotiate a carve-out from exclusivity for (a) volumes in excess of Provider's committed capacity under MSA § 3.4, (b) product types or storage conditions that Provider does not currently support, and (c) a termination right (without ETF) if Provider fails to meet a threshold number of non-Critical Service Levels over a rolling period. Alternatively, reduce the Territory to the specific lanes and Facilities actually in use.

---

### 7. Auto-Renewal with 180-Day Non-Renewal Notice

**Where:** MSA § 14.2.

**Issue:** The Agreement auto-renews for successive one-year terms unless either Party gives written notice of non-renewal at least 180 days before the end of the then-current term. The Initial Term ends February 28, 2031 (five years from March 1, 2026). To avoid the first renewal, Trorosk must give notice by approximately September 1, 2030.

**Why it matters:** A 180-day notice period is unusually long. If Trorosk's business needs change (e.g., post-merger integration, a new logistics strategy, or Provider's performance deteriorates below the termination threshold), Trorosk could be locked in for an additional year simply by missing the notice deadline. The exclusivity obligation (§ 3.2) continues during any renewal term.

**Recommended fix:** Reduce the non-renewal notice period to 90 or 120 days. Alternatively, add a provision that the auto-renewal does not apply if (a) Provider has failed to meet Critical Service Levels in more than four months during the preceding Contract Year, or (b) a Change of Control of either Party has occurred during the then-current term.

---

### 8. No Consequence for Provider's Failure to Complete Patient-Direct Readiness

**Where:** Amendment No. 1, § 3.2 (Go-Live Date); § 3.3 (Readiness Activities); Schedule 1 (Readiness Checklist).

**Issue:** The Go-Live Date for Patient-Direct Delivery Services is the later of the Amendment Effective Date (September 15, 2026) and the date the Parties complete all readiness activities in § 3.3. The relationship managers "shall confirm the Go-Live Date in writing." There is no deadline, no milestone schedule, and no consequence (termination right, fee credit, or liquidated damages) if Provider fails to complete the readiness activities in a timely manner.

**Why it matters:** Trorosk has contracted for and is presumably planning its business around Patient-Direct Delivery Services. If Provider delays qualification testing, system integration, or personnel training indefinitely, Trorosk has no leverage to compel completion or exit. The SL-12 stabilization period (Amendment No. 1 § 4.3) runs from the Go-Live Date, so a delayed Go-Live also delays the point at which Service Level credits begin to apply.

**Recommended fix:** Add a longstop date (e.g., 180 days after the Amendment Effective Date) by which the Go-Live Date must occur. If Provider has not achieved Go-Live by that date, Trorosk should have the right to (a) terminate the Patient-Direct Delivery Services portion without penalty, or (b) require Provider to bear the cost of an alternate solution. Alternatively, establish monthly milestone dates with specific deliverables and a cure/termination mechanism.

---

## C. Moderate Issues

### 9. Service Level Credit Structure Disproportionate to Risk

**Where:** SLS § 10.1 (credit table); § 10.2 (15% cap); § 10.3 (1.5× multiplier for repeated failures).

**Issue:** The four Critical Service Levels carry credits of 5% (SL-1), 4% (SL-2), 2% (SL-3), and 2% (SL-4) of Monthly Fees. Even if all four are missed in the same month, the total credit is 13% — below the 15% cap. The 1.5× multiplier for repeated failures (§ 10.3) brings SL-1 to 7.5% on the second consecutive miss, but the aggregate cap still limits total recovery.

**Why it matters:** For a specialty pharmaceutical distributor, the cost of a temperature excursion (product destruction, recall, regulatory notification, customer claims) dwarfs a 5% credit on monthly fees. The credit structure provides a token remedy that does not align with the actual risk. MSA § 8.3 correctly states that credits are "not an exclusive remedy," but the liability cap (§ 17.5) still limits Trorosk's total recovery.

**Recommended fix:** Increase credits for Critical Service Levels (e.g., SL-1 to 10–15%, SL-2 to 8–10%). Remove or raise the 15% aggregate cap for months in which a Critical Service Level is missed. Add a provision that a single Deviation affecting more than a specified threshold of product (e.g., >5% of inventory value at a Facility) triggers an enhanced credit or a separate liquidated damages amount.

---

### 10. Term Mismatch Between MSA and Saltfern Packaging Agreement

**Where:** MSA § 14.1 (5-year Initial Term); Saltfern § 13.1 (3-year Initial Term, auto-renewing for 1-year periods with 90-day non-renewal notice).

**Issue:** Trorosk's MSA with Tonun runs for at least 5 years (March 2026 – February 2031, plus renewals). Its packaging supply agreement with Saltfern runs for 3 years (April 2026 – April 2029), then auto-renews for 1-year periods. If Trorosk misses the 90-day non-renewal notice for Saltfern (by ~January 2029), it is locked in for another year. If it does not renew, it loses its packaging supplier 2+ years before the MSA expires.

Conversely, if Tonun's performance deteriorates and Trorosk terminates the MSA (e.g., under § 14.5), it may still be committed to Saltfern for the remainder of that term.

**Why it matters:** Thermal packaging is critical to the integrity of the cold chain. A disruption in packaging supply could force Trorosk to use unqualified packaging (risking Deviations) or to halt shipments. The term mismatch creates a window where Trorosk is committed to one counterparty but not the other.

**Recommended fix:** Align the Saltfern term with the MSA Initial Term (extend to 5 years or add a renewal mechanism tied to the MSA). Alternatively, add a provision in the Saltfern agreement that allows Trorosk to terminate without penalty if its primary logistics provider (Tonun) terminates or is terminated, so that Trorosk is not locked into packaging purchases it no longer needs.

---

### 11. MSA § 4.4 Minimum Spend Reductions Are Narrow

**Where:** MSA § 4.4 (reductions for failed Services, Force Majeure, and SL credits); Side Letter § 2.4 (Year 1 Minimum Spend not reduced).

**Issue:** The Minimum Spend is reduced only by (a) Fees for Services Provider fails or refuses to perform, (b) Fees for volume Provider cannot accept due to Force Majeure, and (c) Service Level credits. It is **not** reduced by: product destroyed in a Deviation (for which Trorosk still pays the Minimum Spend even though it received no benefit), time during which Provider is in material breach but has not yet been terminated, or periods of reduced service due to Provider's capacity constraints (as long as Provider accepts the tender).

Side Letter § 2.4 confirms that the Year 1 Minimum Spend is not reduced by the deferral — Trorosk still owes the full $3.6M, just on a deferred schedule.

**Why it matters:** If a major Deviation destroys $500K of product, Trorosk receives a Service Level credit (max 5% of Monthly Fees ≈ $15K) and a product loss claim (capped at $3.6M under § 17.5), but its Minimum Spend obligation is reduced only by the $15K credit. Trorosk effectively pays the Minimum Spend for product it lost.

**Recommended fix:** Add to MSA § 4.4 a reduction for the value of any Product rendered unsaleable or unusable by a Deviation for which Provider is responsible under § 15.1. This aligns the Minimum Spend with the actual benefit received.

---

### 12. NDA Non-Solicitation May Be Superseded but Creates Ambiguity

**Where:** NDA § 3.1 (no use of CI to compete or solicit customers/consignees/suppliers); MSA § 11.5 (confidentiality for Term + 5 years); DPA § 3.2(f) (no use of Customer Data to solicit Customer's consignees, customers, or competitors).

**Issue:** The NDA (effective October 20, 2025, expiring October 20, 2027, with obligations continuing 3 years thereafter to October 20, 2030) contains a non-solicitation restriction in § 3.1. The MSA (effective March 1, 2026) and DPA contain their own confidentiality and data-use restrictions that run for the Term + 5 years (i.e., at least through February 2031, or longer with renewals) and, for Customer Data and trade secrets, indefinitely (MSA § 11.5).

The NDA's non-solicitation is broader in scope (covering "any customer, consignee or supplier identified in" the Confidential Information) but shorter in duration. The DPA's restriction in § 3.2(f) is narrower (limited to Customer Data) but longer in duration.

**Why it matters:** After the NDA obligations expire (October 2030), but while the MSA/DPA are still in effect (potentially well beyond 2030 with renewals), the non-solicitation protection for Trorosk's consignee and customer lists depends entirely on whether that information qualifies as "Customer Data" under the DPA. If Tonun argues that a particular consignee list is not "Customer Data" (e.g., because it was derived from Tonun's own operational records), the DPA restriction may not apply. The NDA's broader non-solicitation would have covered this gap, but it expires first.

**Recommended fix:** Add a non-solicitation covenant to the MSA (or as a new section in the DPA) that prohibits Provider from soliciting or providing services to any of Customer's consignees, customers, or trading partners identified in Customer Data during the Term and for a specified period thereafter (e.g., 3 years post-termination). This ensures the restriction survives regardless of the NDA's expiration.

---

### 13. MSA § 19.2 Forum – New York County Is Inconvenient

**Where:** MSA § 19.2; Side Letter § 10.2; Amendment No. 1 § 9.1; Saltfern § 17.2.

**Issue:** The MSA, Side Letter, Amendment No. 1, and Saltfern agreement all designate New York County (Manhattan) as the exclusive forum. Both Trorosk (Mahwah, NJ) and Tonun (Lawrenceville, NJ) are in New Jersey. The DPA designates Mercer County, NJ.

**Why it matters:** While not a substantive legal issue, litigating in Manhattan adds cost and inconvenience for Trorosk. More importantly, the split between NY County (MSA) and Mercer County (DPA) compounds Issue 4 above.

**Recommended fix:** If Trorosk is amending the agreement package (e.g., to address the Change of Control issue), consider moving the forum to a New Jersey county (e.g., Bergen County, where Trorosk is located, or Mercer County, where Tonun is located) to reduce cost and complexity. At minimum, conform the DPA forum to the MSA forum.

---

### 14. Saltfern FCA Terms – Risk of Loss in Transit

**Where:** Saltfern § 4.1 (FCA Supplier's facility; title and risk pass upon delivery to carrier).

**Issue:** Under FCA terms, Trorosk bears the risk of loss from the moment the packaging is loaded onto the carrier at Saltfern's Dayton, Ohio facility. If thermal packaging is damaged in transit (e.g., crushed, punctured, or exposed to extreme heat) and Trorosk does not discover the damage until the packaging is in use, Trorosk bears the loss.

**Why it matters:** Damaged or compromised thermal packaging can lead to temperature excursions in the pharmaceutical products it contains. The Saltfern indemnification (§ 10.1(a)) covers "any Defect, including any Defect that causes loss of or damage to pharmaceutical products shipped in the Products," but a transit damage claim may be characterized as a risk-of-loss issue rather than a "Defect" (i.e., the product conformed to Specifications at the time of delivery to the carrier).

**Recommended fix:** Change the delivery term to DAP (Delivered at Place) the Tonun Facilities, so that risk of loss remains with Saltfern until the packaging is delivered to the warehouse. Alternatively, require Saltfern to purchase transit cargo insurance naming Trorosk as loss payee, or add a specific warranty that Products will arrive at the Delivery Location free from transit damage.

---

### 15. MSA § 3.4 Capacity Commitment Is Forecast-Based and Limited

**Where:** MSA § 3.4; Side Letter § 6.4.

**Issue:** Provider commits to maintain capacity for volumes up to 120% of Customer's "most recent forecast." Forecasts are non-binding rolling 6-month projections (MSA § 3.3). If Customer's actual volumes exceed the forecast by more than 20%, Provider is only required to use "commercially reasonable efforts" to accommodate the excess.

Side Letter § 6.4 provides that Provider shall not reduce capacity "because of any temporary reduction in volumes during Contract Year 1, unless Customer agrees in writing." This protects against capacity reduction but does not guarantee capacity *expansion* beyond the 120% threshold.

**Why it matters:** In the post-merger integration period, Trorosk's volumes may be volatile. If volumes spike above the forecast (e.g., due to a product launch or a one-time inventory build), Provider has no hard obligation to accommodate the excess. Combined with the exclusivity requirement (§ 3.2), Trorosk cannot turn to another provider for the overflow.

**Recommended fix:** Negotiate a higher capacity commitment (e.g., 150% of forecast) or a mechanism for Provider to provide surge capacity on short notice at pre-agreed rates. Alternatively, add a carve-out from exclusivity (§ 3.2) for volumes exceeding Provider's committed capacity, so Trorosk can use a backup provider for the overflow.

---

## D. Lower-Priority / Housekeeping Issues

### 16. MSA § 14.9 Survival – Section 4.4 (Minimum Spend True-Up) Survives Termination

**Where:** MSA § 14.9.

**Issue:** Section 4.4 is listed as a surviving provision. This means the Minimum Spend true-up obligation survives termination. However, § 14.7(e) provides that no Shortfall Amount is payable if Customer terminates under §§ 14.3, 14.4, 14.5, or 18.3. The interaction between these two provisions is clear for Customer-initiated terminations for cause, but less clear for expiration or Provider-initiated terminations (where the Shortfall Amount for the final prorated year would still be due under § 4.4 as survived by § 14.9).

**Why it matters:** If the Agreement expires by its terms (without renewal), Trorosk still owes the Shortfall Amount for the final Contract Year. This is consistent with the bargain but worth confirming that the proration mechanism in § 4.3 works as intended for a partial final year.

**Recommended fix:** No change needed, but confirm operationally that the proration calculation for the final Contract Year is understood by both parties' finance teams.

---

### 17. DPA § 5.3 – Provider May Unilaterally Update Security Measures

**Where:** DPA § 5.3.

**Issue:** Provider may update the Security Measures "from time to time, provided that no update materially reduces the overall level of protection." Provider must notify Customer of "any material change." The standard is subjective — what constitutes a "material reduction" or a "material change" is not defined.

**Why it matters:** If Provider migrates to a new cloud platform, changes its encryption implementation, or modifies its access controls, it need only notify Customer if the change is "material." A series of individually non-material changes could cumulatively reduce security without triggering the notification obligation.

**Recommended fix:** Add a requirement that Provider provide Customer with a summary of all Security Measure changes (not just "material" ones) on an annual basis, and give Customer the right to object to any change that it reasonably determines reduces the security posture. Alternatively, require that changes be made in accordance with the framework referenced in § 5.2 (ISO 27001 or NIST CSF) and that Provider certify annual compliance.

---

### 18. Saltfern § 6.2 – Price Adjustment Tied to Producer Price Index for Plastics

**Where:** Saltfern § 6.2.

**Issue:** After the first year, Supplier may adjust prices once per 12-month period by a percentage not exceeding the increase in the Producer Price Index for Plastics Material and Resins Manufacturing. There is no floor (prices can only go up, not down, under this mechanism) and no cap other than the index itself.

**Why it matters:** If plastics prices spike (e.g., due to a supply disruption), Saltfern can pass through 100% of the increase. Over a 3-year term, repeated adjustments could significantly increase Trorosk's packaging costs. There is no mechanism for Trorosk to terminate or renegotiate if prices increase beyond a threshold.

**Recommended fix:** Add a cap on any single adjustment (e.g., not to exceed 5% per year) and a cumulative cap over the term (e.g., not to exceed 10% in the aggregate). Add a Trorosk termination right (without penalty) if the cumulative price increase exceeds the cap.

---

### 19. MSA § 13.2 – Insurance Does Not Name Trorosk's Affiliates on All Policies

**Where:** MSA § 13.2.

**Issue:** Only the CGL (§ 13.1(a)), auto liability (§ 13.1(d)), and umbrella (§ 13.1(g)) policies must name Customer *and its Affiliates* as additional insureds. The warehouse legal liability (§ 13.1(b)) and motor truck cargo (§ 13.1(c)) policies name Customer as "loss payee with respect to the Products" but do not name Affiliates as additional insureds. The cyber liability policy (§ 13.1(f)) has no additional insured or loss payee requirement at all.

**Why it matters:** If a Kelderwick affiliate is involved in the distribution chain (e.g., as a manufacturer or co-distributor) and is named in a third-party claim arising from a warehouse incident or cargo loss, it may not be covered under the warehouse or cargo policies. The cyber policy gap means that if a data breach affects a Kelderwick affiliate's data held by Tonun, there is no contractual requirement that the cyber policy cover that affiliate.

**Recommended fix:** Amend MSA § 13.2 to name Customer and its Affiliates as additional insureds under all policies, and to add a loss payee or additional insured provision for the cyber liability policy.

---

### 20. NDA § 4.1 – Prohibition on Individually Identifiable Health Information Now Potentially Inconsistent with DPA

**Where:** NDA § 4.1; DPA Annex A ¶ 5(c); Amendment No. 1 § 3.6.

**Issue:** NDA § 4.1 states: "Trorosk shall not disclose to Tonun any individually identifiable health information under this Agreement. Any such disclosure requires the Parties first to enter into a separate written agreement governing that information." The DPA (which post-dates the NDA) and Amendment No. 1 (Patient-Direct Delivery Services) contemplate the sharing of Patient Personal Information, including "the identity of the Product shipped, which may constitute health information under Data Protection Laws" (DPA Annex A ¶ 5(c)).

**Why it matters:** The DPA and Amendment No. 1 likely constitute the "separate written agreement" referenced in NDA § 4.1, so the prohibition is satisfied. However, the NDA is still in effect (through October 2027, with obligations to October 2030), and its language could be invoked by Tonun to argue that certain Patient data disclosures were not properly authorized under the NDA. This is a low-risk issue but could create confusion in a dispute.

**Recommended fix:** Add a sentence to the DPA or Amendment No. 1 stating expressly that the DPA and Amendment No. 1 constitute the "separate written agreement" contemplated by NDA § 4.1 for purposes of Patient Personal Information. Alternatively, upon the NDA's expiration, confirm in writing that the MSA/DPA/Amendment package supersedes the NDA for all information exchanged in connection with the commercial relationship.

---

## E. Summary Table

| # | Issue | Document(s) / Section | Severity |
|---|---|---|---|
| 1 | Change of Control / Merger – triple exposure | MSA § 16.2, § 14.6; Side Letter § 5.1(c), § 5.3 | Critical |
| 2 | Provider unilateral assignment, no Customer CoC right | Amend. 1 § 2.1; MSA § 16 | Critical |
| 3 | Liability cap inadequate for product loss | MSA § 17.5, § 15.1–15.2; SLS § 10.2 | Critical |
| 4 | Governing law / forum split (NY vs. NJ) | MSA § 19.1–19.2; DPA § 12.1–12.2 | Significant |
| 5 | Subprocessors not identified by name | DPA Annex C; § 6.1 | Significant |
| 6 | Broad exclusivity, long term | MSA § 3.2; SLS § 1.2; § 14.1–14.2 | Significant |
| 7 | 180-day auto-renewal notice | MSA § 14.2 | Significant |
| 8 | No deadline for Patient-Direct readiness | Amend. 1 § 3.2–3.3; Sched. 1 | Significant |
| 9 | SL credits disproportionate to risk | SLS § 10.1–10.3 | Moderate |
| 10 | Term mismatch MSA vs. Saltfern | MSA § 14.1; Saltfern § 13.1 | Moderate |
| 11 | Minimum Spend not reduced for Deviation losses | MSA § 4.4; Side Letter § 2.4 | Moderate |
| 12 | NDA non-solicit expires before MSA/DPA | NDA § 3.1, § 9.2; MSA § 11.5; DPA § 3.2(f) | Moderate |
| 13 | NY forum inconvenient for NJ parties | MSA § 19.2; Side Letter § 10.2; Saltfern § 17.2 | Lower |
| 14 | Saltfern FCA – risk of loss in transit | Saltfern § 4.1 | Lower |
| 15 | Capacity commitment only 120% of forecast | MSA § 3.4; Side Letter § 6.4 | Lower |
| 16 | § 4.4 survival – confirm proration | MSA § 14.9, § 14.7(e) | Housekeeping |
| 17 | Provider may unilaterally update security measures | DPA § 5.3 | Lower |
| 18 | Saltfern price adjustments – no cap | Saltfern § 6.2 | Lower |
| 19 | Insurance – Affiliates not on all policies | MSA § 13.2 | Lower |
| 20 | NDA § 4.1 vs. DPA Patient data – confirm supersession | NDA § 4.1; DPA Annex A ¶ 5(c); Amend. 1 § 3.6 | Housekeeping |

---

## F. Recommended Next Steps (Priority Order)

1. **Immediately:** Address Issue 1 (Change of Control). Before the Kelderwick merger closes, obtain Provider's written consent under MSA § 16.2 or amend the Side Letter to eliminate the acceleration and ETF trigger. This is time-sensitive given the expected Q1 2027 closing.

2. **Before Go-Live Date for Patient-Direct Delivery:** Address Issue 5 (Subprocessor identification) and Issue 8 (readiness deadline). Send a formal request under DPA § 9.1 for Subprocessor details and propose a longstop date amendment.

3. **At next renewal or amendment opportunity:** Address Issues 2, 3, 4, 6, 7, and 9 in a comprehensive amendment package. The auto-renewal notice deadline for the first renewal is approximately September 2030, but earlier is better given the merger integration timeline.

4. **Operational:** Calendar the 180-day non-renewal notice date (Issue 7), the Saltfern 90-day non-renewal notice date (Issue 10), and the quarterly forecast delivery dates (MSA § 3.3; Side Letter § 6.1).