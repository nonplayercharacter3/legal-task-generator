# MEMORANDUM

**TO:** Partner of Record
**FROM:** Associate
**DATE:** [Current Date]
**RE:** Seibourt Battery Recovery, Inc. / Vapous Systems, LLC – Software License Agreement: Issue Identification

---

## Summary

I have reviewed all nine documents in the matter folder. I identify **four critical issues**, **four significant issues**, and **five moderate-to-minor issues**. The two most urgent items are (1) Seibourt's reduction notice appears to have been delivered outside the contractual deadline, and (2) Amendment No. 1 inadvertently (or deliberately) deleted the Data Incident carve-out from the liability cap exclusions. Both require immediate attention.

---

## CRITICAL ISSUES

### Issue 1: Reduction Notice Delivered Outside the 60-Day Deadline

**Where:** Order Form § 4.3; Side Letter § 1.1 (Go-Live Date); Seibourt Notice Letter (dated June 1, 2026), §§ 1.2, 3.1, 4.1.

**The problem.** Order Form § 4.3 provides:

> "Licensee may reduce the number of Licensed Lines by up to two (2) Processing Lines by written notice to Licensor **delivered no later than 60 days after the Go-Live Date**."

The Side Letter (§ 1.1) confirms the Go-Live Date as **March 16, 2026**. Sixty days after March 16, 2026 is **May 15, 2026**. The Notice Letter is dated and delivered **June 1, 2026**—77 days after Go-Live, i.e., **17 days past the deadline**.

Under § 15.1 of the License Agreement, notice by overnight courier is deemed given one business day after deposit, so even the deemed delivery date (June 2, 2026, a Tuesday) is well outside the window.

**Why it matters.** If the notice is invalid, Seibourt remains contractually committed to six Licensed Lines at $576,000 per Contract Year (rather than $384,000). Vapous can refuse to deactivate SPK-L2 and SPK-L6, continue to invoice for all six lines, and potentially assert that Seibourt is in breach of § 2.5 (license scope) if Seibourt unilaterally stops using the Software on those lines. Seibourt's Notice Letter (§ 3.4) states its position that the reduction is effective, but that unilateral assertion does not cure the missed deadline.

**Recommended fix.**

- **Immediately** contact Vapous (Daniel Okafor and General Counsel) to discuss the timing discrepancy and seek a written waiver or ratification of the notice. Vapous may be amenable given the cooperative tone of the Notice Letter and the commercial reality that Seibourt has placed two lines in care and maintenance.
- If Vapous resists, consider whether there is any factual basis for arguing the Go-Live Date should be treated differently (e.g., if acceptance testing was not truly "successful" until a later date, though the Side Letter is explicit).
- In the interim, ensure Seibourt continues to pay the full six-line quarterly invoice to avoid giving Vapous a suspension right under § 13.5 or a breach claim under § 5.3. Do **not** unilaterally stop using the Software on SPK-L2/SPK-L6 until the reduction is confirmed.
- Document all communications. If a waiver is obtained, execute it as a written amendment under § 15.9.

---

### Issue 2: Amendment No. 1 Deleted the Data Incident Carve-Out from the Liability Cap

**Where:** License Agreement § 11.3 (original); Amendment No. 1 § 2.1 (replacement); License Agreement § 11.2 (cap); Parent Guaranty § 2.5 (Guarantor subject to same cap).

**The problem.** Original § 11.3 excluded three categories from the liability cap and indirect damages waiver:

> (a) indemnification obligations under § 10;
> (b) gross negligence, fraud or wilful misconduct; or
> **(c) any Data Incident.**

Amendment No. 1, § 2.1, **deleted and replaced** § 11.3 in its entirety. The new § 11.3(c) reads:

> "Licensor's liability for any infringement, misappropriation or other violation of the Intellectual Property Rights of a third party by the Software or the Documentation, or by Licensee's use of either in accordance with the Agreement."

The Data Incident exclusion is **gone**. The Amendment's Recital B states the purpose was to "expand the exclusions…so that they also extend to claims of infringement of third-party intellectual property." The drafter added the IP carve-out but did not preserve the existing Data Incident carve-out.

**Why it matters.** This is potentially the most financially significant issue in the file. A Data Incident at a black mass refining facility could compromise Chain-of-Custody Records (which Seibourt relies on for DOT hazmat compliance, Nevada DEP waste tracking, customer certificates of recycling/destruction, and battery traceability obligations—see License Agreement § 6.7 and Order Form § 10.1). The consequences of a breach could include regulatory fines, customer contract penalties, loss of business, and remediation costs far exceeding the liability cap.

With the reduction (if valid) to four lines, the cap under § 11.2 would be the fees paid in the 12 months preceding the claim—approximately **$384,000** in Line Subscription Fees (plus any implementation or professional services fees). Even at six lines, the cap is only ~$576,000. Compare this to:

- The $5,000,000 cyber/technology E&O insurance requirement (§ 12.1(b));
- The potential regulatory and commercial exposure from compromised Chain-of-Custody Records.

The Parent Guaranty (§ 2.5) provides that "Any limitation or exclusion of liability in the Agreement that applies to the Licensor applies to the Guarantor on the same terms," so the Guarantor's exposure is also capped.

**Recommended fix.**

- **Escalate to Vapous immediately.** Request a further amendment (Amendment No. 2) that restores the Data Incident exclusion in § 11.3. Frame it as a drafting error: the Recital states the purpose was to *add* the IP carve-out, not to *replace* the existing carve-outs.
- If Vapous resists, negotiate a super-cap for Data Incidents (e.g., 2× or 3× the general cap, or alignment with the $5M insurance limit).
- In the alternative, negotiate that the cap for Data Incidents shall not be less than the limits of Licensor's technology E&O/cyber insurance ($5M per § 12.1(b)).
- Until resolved, ensure Seibourt's own cyber insurance program adequately covers first-party losses (business interruption, data remediation, regulatory fines where insurable) that would fall outside Vapous's capped liability.
- Review whether the DPA (§ 9.1) inadvertently incorporates the amended § 11.3: it states that DPA liability "is subject to the limitations and exclusions of liability set out in Section 11 of the License Agreement." So the Data Incident cap reduction also applies to personal data breaches under the DPA.

---

## SIGNIFICANT ISSUES

### Issue 3: Exclusivity Restriction Extends to All Seibourt Facilities Worldwide

**Where:** License Agreement § 2.4; Order Form § 1.1 (definition of "Covered Facility").

**The problem.** § 2.4 provides:

> "During the Term, Licensee shall not, directly or through any Affiliate or third party, license, deploy or use any Competing Product at any **Covered Facility**."

"Covered Facility" is defined in the Order Form (§ 1.1) as:

> "each battery recycling, black mass production, hydrometallurgical refining or materials recovery facility **owned, operated or managed by Licensee or any of its Affiliates anywhere in the world**, as such facilities exist from time to time during the Term."

This is not limited to the Deployment Site (Sparks, Nevada). It captures every current and future facility of Seibourt and its Affiliates globally for the entire Term (36 months Initial Term plus any 36-month Renewal Terms).

**Why it matters.** If Seibourt acquires another battery recycling company, opens a new facility in another state or country, or is asked by a joint venture partner to use a different chain-of-custody platform at a partner facility that Seibourt "manages," it could be in breach. The "Competing Product" definition (License Agreement § 1.1) is also broad: "any software, platform or software-as-a-service offering…that provides chain-of-custody tracking, materials traceability or hydrometallurgical process control functionality that is substantially similar to the core functionality of the Software."

**Recommended fix.**

- Negotiate a narrowing amendment limiting the exclusivity to the Deployment Site (or to facilities where the Software is actually deployed).
- If Vapous insists on broader exclusivity, at minimum carve out (a) facilities acquired by merger or acquisition that had a pre-existing competing product in place before the acquisition, and (b) facilities outside the United States.
- In the interim, flag this to Seibourt's corporate development team so that any M&A or new facility plans account for this restriction.

---

### Issue 4: Auto-Renewal at Uncapped List Prices

**Where:** License Agreement § 3.2.

**The problem.** § 3.2 provides for automatic 36-month renewals unless either party gives 180 days' notice of non-renewal. Critically:

> "The Fees for each Renewal Term shall be **Licensor's then-current list prices** for the Software and Support Services in effect at the commencement of that Renewal Term."

There is no cap on price increases, no most-favored-nation clause, and no requirement that renewal prices be tied to the Order Form rates. The 180-day notice window is long and easy to miss.

**Why it matters.** At the end of the Initial Term (approximately February 2, 2029), if Seibourt has not given non-renewal notice by approximately August 6, 2028 (180 days prior), it will be locked into another 36 months at whatever Vapous's list prices are then. Given that the software supports critical regulatory compliance functions, Seibourt may have limited practical ability to walk away, giving Vapous significant pricing leverage at renewal.

**Recommended fix.**

- **Calendar the non-renewal notice deadline** (180 days before the end of each term) immediately. For the Initial Term ending ~February 2, 2029, the deadline is ~August 6, 2028.
- Negotiate an amendment capping renewal price increases (e.g., CPI + 2%, or no more than 5% per renewal).
- Alternatively, negotiate a right to reduce Licensed Lines at renewal without the 60-day post-Go-Live restriction (which, per Issue 1, has already been missed).

---

## MODERATE ISSUES

### Issue 5: Amendment Effective Date Cannot Be Verified from the Documents

**Where:** Amendment No. 1 § 1.2 (definition); signature blocks (blank).

**The problem.** The "Amendment Effective Date" is defined as "the date on which this Amendment has been signed by authorized representatives of both Parties, being the later of the dates set out beneath the Parties' signatures." The signature blocks in the copy in the folder are blank. Multiple obligations run from this date:

| Obligation | Deadline | Amendment Section |
|---|---|---|
| WMS project plan delivery | 15 business days | § 4.3 |
| Battery Traceability Data Set Update | 120 days | § 3.4 |
| Escrow agreement execution | 45 days | § 6.2 |
| Initial escrow deposit | 30 days after escrow agreement | § 6.2 |

**Why it matters.** If any of these deadlines have passed and the obligation has not been performed, Seibourt has a breach claim. But we cannot confirm whether the deadlines have passed without knowing the execution date.

**Recommended fix.**

- Obtain the fully executed copy of Amendment No. 1 from the client file to confirm the Amendment Effective Date.
- Once confirmed, verify that (a) the WMS project plan was delivered within 15 business days; (b) the escrow agreement was signed and the initial deposit made within the required periods; and (c) the Battery Traceability Data Set functionality was made available within 120 days (or, if not yet due, calendar the deadline).
- If any deadline has been missed, send a written notice of breach under § 13.1 (with 30-day cure period).

---

### Issue 6: Technology E&O / Cyber Policy Is Claims-Made

**Where:** Insurance Certificate Cover Letter § 5.1; License Agreement § 12.1(b).

**The problem.** The $5M technology E&O/cyber policy (Meridian Specialty, policy no. MSI-TEO-2260183) is "written on a claims-made and reported basis" (Cover Letter § 5.1). The policy period is January 1, 2026 to January 1, 2027. A claims-made policy only covers claims **made and reported** during the policy period (subject to the retroactive date, which here is January 1, 2019).

**Why it matters.** If a Data Incident occurs in December 2026 but the third-party claim is not made until 2027 (after the policy period ends), the claim may not be covered unless Vapous renews with the same carrier and maintains the retroactive date, or purchases a tail/extended reporting period. The Cover Letter (§ 5.5) states the policy "has been renewed annually with the same insurer since January 1, 2019, and the retroactive date has been carried forward at each renewal," which is reassuring but not a guarantee of future renewals.

The License Agreement (§ 12.1) requires Vapous to maintain the insurance "during the Term, and for not less than two (2) years after its expiry or termination." The Term runs to ~February 2029 (plus 2 years = ~February 2031). Vapous must maintain a claims-made policy (or equivalent) for that entire period.

**Recommended fix.**

- Request that Vapous confirm in writing that it will maintain the claims-made policy (or a replacement with no later retroactive date) for the full period required by § 12.1, including the 2-year tail.
- Ask whether the policy includes an extended reporting period (tail) option and, if so, whether Vapous will purchase it if the policy is not renewed.
- Diarize the January 1, 2027 renewal date and request the renewal certificate (the Cover Letter § 11.1 commits to delivery within 10 business days after renewal).
- Given Issue 2 (Data Incident cap), the insurance is Seibourt's primary recourse for a large data breach. Ensure continuous coverage is a condition of the relationship.

---

### Issue 7: Nevada Sales Tax Exemption Certificate – Timing Unclear

**Where:** Order Form § 6.5; Remittance Instructions Letter § 9.2; Side Letter § 9.2 (first Implementation Fee milestone invoiced February 13, 2026).

**The problem.** Order Form § 6.5 requires: "Licensee shall provide Licensor with any applicable Nevada sales tax exemption certificate for qualifying components **before the first invoice is issued**." The first invoices were issued on or about February 2, 2026 (Line Subscription Fees, per Order Form § 7.2) and February 13, 2026 (Implementation Fee milestone 1, per Side Letter § 9.2).

There is no document in the folder evidencing that Seibourt delivered a Nevada sales tax exemption certificate before those dates.

**Why it matters.** If Seibourt is exempt from Nevada sales tax (as a manufacturer or under another exemption) but did not provide the certificate in time, Vapous may have charged and collected tax that was not properly due. The Remittance Letter (§ 9.2) provides that "Where a certificate is received after an invoice has been issued, Vapous will issue a credit note for any tax on that invoice that the certificate covers." So the remedy exists, but Seibourt must act to trigger it.

**Recommended fix.**

- Confirm with Seibourt's tax team whether a Nevada sales tax exemption certificate was provided to Vapous before February 2, 2026, and if so, obtain a copy for the file.
- If not, prepare and deliver the certificate immediately and request credit notes for any tax erroneously charged on invoices to date.
- Going forward, ensure the certificate is on file with Vapous's tax department (tax@vapoussystems.com) so that future invoices are issued without tax.

---

### Issue 8: Severity Classification for Issues Affecting Deactivated Lines

**Where:** Seibourt Notice Letter § 9.2; License Agreement Exhibit A, § A.2; Order Form § 4.4.

**The problem.** After the reduction takes effect (if valid), SPK-L2 and SPK-L6 are no longer Licensed Lines. Exhibit A § A.2 defines Severity 1 as an issue that is "materially impairing operation of **one or more Licensed Lines**." An issue affecting only the historical Chain-of-Custody Records of a deactivated line would not meet this definition. It would likely be classified as Severity 2 or 3 at best.

However, Seibourt's Notice Letter (§ 6.1) confirms that it needs access to historical records on the deactivated lines to generate regulatory reports (Order Form § 10.1), and § 9.2 specifically asks Vapous to "take into account" the compliance implications in classification. This is a request, not a contractual right.

**Why it matters.** If the hosted components experience an outage that prevents Seibourt from generating a Nevada DEP annual report or a DOT shipping paper that relies on historical data from SPK-L2, the issue would be classified as Severity 2 or 3 (response: 4 business hours or 1 business day; resolution: 10 business days or next maintenance release). For a regulatory deadline, that may be too slow.

**Recommended fix.**

- Negotiate an amendment to Exhibit A § A.2 (or a side letter with higher precedence—though per § 1.3, side letters have the lowest precedence, so an amendment is preferable) to provide that an inability to access Chain-of-Custody Records needed to meet a regulatory deadline constitutes a Severity 1 issue regardless of whether the records relate to a current or former Licensed Line.
- In the interim, ensure Seibourt exports and retains local copies of all critical regulatory reports well in advance of filing deadlines, so that a software outage does not create a compliance gap.

---

## MINOR / ADMINISTRATIVE ISSUES

### Issue 9: "Business Day" Defined by New York Holidays

**Where:** License Agreement § 1.4(f); Parent Guaranty § 1.1.

**The problem.** "Business day" is defined as "a day other than a Saturday, Sunday or public holiday in the State of **New York**." The Deployment Site is in **Nevada**. If a deadline falls on a Nevada holiday that is not a New York holiday (or vice versa), the parties may disagree on whether a day is a "business day."

**Why it matters.** Low practical risk, but could matter for tight deadlines (e.g., the 10-business-day WMS project plan delivery, or the 5-business-day Guarantor event notice under § 7.2).

**Recommended fix.** Note for the file. If a dispute arises, argue for the more generous interpretation. Not worth negotiating a change unless other amendments are being discussed.

---

### Issue 10: Guaranty – Evidence of Authority and Financial Statements Not in File

**Where:** Parent Guaranty § 13.6 (secretary's certificate); § 6.1(j) (audited financial statements delivered before Guaranty date); § 7.1 (ongoing financial information).

**The problem.** § 13.6 requires the Guarantor to deliver a secretary's certificate (with board resolutions and specimen signatures) "on or before the date of this Guaranty." § 6.1(j) represents that "the most recent audited consolidated financial statements of the Guarantor delivered to the Beneficiary before the date of this Guaranty" were prepared in accordance with US GAAP. Neither the secretary's certificate nor the financial statements are in the folder.

Additionally, § 7.1 requires ongoing delivery of annual audited financials (within 120 days of fiscal year end) and quarterly financials (within 60 days of quarter end). We cannot confirm whether the first annual delivery (for the Guarantor's fiscal year ending before February 2, 2026) has been made.

**Why it matters.** If the secretary's certificate was not delivered, there is a technical gap in the enforceability of the Guaranty (though § 6.1(b) represents that board authorization was obtained). If financial statements have not been delivered, Seibourt is not receiving the ongoing visibility into Guarantor creditworthiness that the Guaranty was designed to provide.

**Recommended fix.**

- Request from the client file: (a) the Guarantor's secretary's certificate; (b) the audited financial statements delivered before February 2, 2026; and (c) any subsequent quarterly or annual financials delivered under § 7.1.
- If not in the file, send a formal request to Vapous Group Holdings, Inc. (treasury@vapousgroup.com / legal@vapousgroup.com per § 11.1) for the outstanding deliverables.

---

### Issue 11: Side Letter Has Lowest Precedence

**Where:** License Agreement § 1.3 (order of precedence); Side Letter § 12.1.

**The problem.** § 1.3 establishes the order: "Amendments, then License Agreement, then DPA, then Order Form, then side letters." The Side Letter (Go-Live confirmation) is expressly a "side letter" (§ 12.1: "forms part of the Agreement as defined in Section 1.1"). It contains operational details—hypercare log requirements, daily stand-up meetings, observation tracking, data migration reconciliation—that are not in the main agreement.

**Why it matters.** If Vapous disputes an obligation stated only in the Side Letter (e.g., the hypercare log under § 4.4, or the close-out report under § 11.2), Vapous could argue that the Side Letter is subordinate to the main agreement and does not create independent obligations. In practice, this is unlikely to be a serious issue because the Side Letter confirms and elaborates on (rather than contradicts) the main agreement. But it is a structural weakness.

**Recommended fix.** Low priority. If any Side Letter obligation becomes contested, seek to confirm it by amendment or by a letter that is structured as an amendment rather than a side letter. For now, ensure the Side Letter is countersigned by Seibourt (the acknowledgment block at the end is blank in the folder copy).

---

### Issue 12: Source Code Escrow – Compliance Cannot Be Verified

**Where:** License Agreement § 15.8; Amendment No. 1 §§ 6.1–6.4.

**The problem.** Amendment § 6.2 requires the escrow agreement to be signed within 45 days of the Amendment Effective Date, with the initial deposit within 30 days after that. Because the Amendment Effective Date is unknown (Issue 5), we cannot confirm whether these deadlines have been met. The escrow covers only the **on-premises components** (per § 15.8), not the hosted components.

**Why it matters.** The escrow is Seibourt's protection against Vapous insolvency or abandonment. If the escrow was not established, Seibourt has no access to the source code for the on-premises components (which handle local Chain-of-Custody capture during hosted outages, per Order Form § 9.1(h) and Exhibit A § A.5). A gap in escrow coverage would be particularly concerning given the criticality of local operation.

**Recommended fix.**

- Once the Amendment Effective Date is confirmed (see Issue 5), verify that the escrow agreement was executed and the initial deposit made.
- Request a copy of the escrow agreement and the deposit confirmation from the escrow agent.
- If the escrow was not established, send a notice of breach under § 13.1.
- Consider whether the escrow should be extended to cover the hosted components' source code or, at minimum, the build instructions and deployment configurations for the Hosted Environment tenant.

---

### Issue 13: Remittance Letter Acknowledgment Not Countersigned

**Where:** Remittance Instructions Letter, Acknowledgment block (page 4).

**The problem.** The letter requests Seibourt to "acknowledge receipt of this letter by countersigning below." The acknowledgment block is blank in the folder copy.

**Why it matters.** Minimal. The letter states that "the designation in this letter takes effect on delivery" (§ 12.5), so the bank account designation is effective regardless of acknowledgment. However, for internal records and to confirm that Seibourt's AP team has the correct details, a countersigned copy should be in the file.

**Recommended fix.** Confirm with Seibourt's AP team whether they countersigned and returned the acknowledgment. If not, execute one for the file. Verify that the AP team has the correct bank details (Commonwealth Harbor Bank, ABA 011 304 572 wire / 011 304 589 ACH, account 4419 2207 6531) and the verification phone numbers in § 6.2.

---

## ITEMS REQUIRING CLIENT INPUT (CANNOT RESOLVE FROM DOCUMENTS ALONE)

| # | Item | Why We Need It |
|---|---|---|
| A | Fully executed copy of Amendment No. 1 (with signature dates) | To determine the Amendment Effective Date and verify compliance with §§ 3.4, 4.3, 6.2 deadlines (Issue 5) |
| B | Confirmation whether Nevada sales tax exemption certificate was provided before February 2, 2026 | To determine if credit notes are owed (Issue 7) |
| C | Copy of the source code escrow agreement and deposit confirmation | To verify escrow compliance (Issue 12) |
| D | Guarantor's secretary's certificate and most recent audited/quarterly financial statements | To verify Guaranty compliance (Issue 10) |
| E | Whether Vapous has responded to the June 1, 2026 reduction notice | To assess Vapous's position on the timing issue (Issue 1) |
| F | Countersigned Side Letter (Go-Live confirmation) | To confirm Seibourt's acceptance (Issue 11) |
| G | Countersigned Remittance Instructions acknowledgment | For file completeness (Issue 13) |
| H | Seibourt's corporate development / M&A plans for the next 36 months | To assess the practical impact of the worldwide exclusivity restriction (Issue 3) |
| I | Seibourt's own cyber/data breach insurance program details | To assess the gap created by the Data Incident cap (Issue 2) |

---

## Suggested Next Steps (Priority Order)

1. **Today:** Confirm the Go-Live Date and reduction deadline arithmetic with the client. Prepare a draft letter to Vapous raising the timing issue and requesting ratification/waiver (Issue 1).
2. **This week:** Draft a proposed Amendment No. 2 restoring the Data Incident carve-out in § 11.3 (Issue 2). Present to client for approval before sending to Vapous.
3. **This week:** Send information requests to the client for items A–I in the table above.
4. **Before end of month:** Calendar all key dates (renewal non-renewal notice deadline, insurance renewal, escrow verification, Battery Traceability Data Set deadline).
5. **Ongoing:** Monitor Vapous's response to the reduction notice. If Vapous invoices for six lines for Q3 2026 (July–September), raise a dispute under § 5.4 before the payment due date.