# MEMORANDUM

**To:** [Partner]
**From:** [Associate]
**Date:** [Current Date]
**Re:** Kimoul Dental Partners, LLC / Mibeir Practice Systems, Inc. — Chairside Platform Agreement: Issue Identification

---

## 1. DPA Caps Security Incident Liability in Direct Contradiction to the MSA and the Negotiated Position

**Where:** DPA § 11.1 (p. 4); MSA § 10.3(b) (p. 7); Term Sheet § 7.8 (p. 3).

**The problem:** DPA § 11.1 states: "Provider's total aggregate liability for all claims arising out of or relating to Security Incidents or to any breach of this DPA… shall not exceed the fees paid or payable by Client under the MSA in the 12 months preceding the claim." This directly contradicts MSA § 10.3(b), which carves Security Incidents out of the liability cap entirely, and Term Sheet § 7.8, which records that "Client has made clear that uncapped liability for Security Incidents is a threshold requirement, given the volume of protected health information and patient imaging that will be hosted on the platform."

Because MSA § 1.4(b) gives the DPA precedence over the MSA "as to Personal Data processing and security," DPA § 11.1 would control for any Security Incident involving Personal Data—which is virtually every Security Incident given that Client Data is defined (MSA § 1.1) to include Personal Data. The practical effect is that Provider's maximum exposure for a catastrophic data breach of 35 clinics' worth of PHI and dental images is approximately $967,200 (12 months of current fees), rather than unlimited.

**Why it matters to Kimoul:** A single breach affecting even a subset of the 35 Covered Locations could generate notification costs, regulatory penalties, patient litigation and remediation expenses well in excess of $1 million. Kimoul negotiated for uncapped liability as a "threshold requirement" and received a DPA that silently re-imposes the cap.

**Recommended fix:** Amend DPA § 11.1 to delete the cap for Security Incidents, conforming it to MSA § 10.3(b). Alternatively, add a "super-cap" (e.g., 3× annual fees or the Provider's cyber insurance limit of $10 million) for Security Incidents, with the balance uncapped. This should be raised immediately; it is the most material deviation from the agreed commercial terms in the document set.

---

## 2. MSA Grants Provider a Unilateral Right to Assign to Any Third Party

**Where:** MSA § 14.2 (p. 8); Term Sheet §§ 8.1–8.3 (p. 3).

**The problem:** Term Sheet § 8.1 provides: "Neither party may assign without the other's consent; no assignment to a Client competitor." Term Sheet § 8.3 defines "Client competitor" to include any dental support organization, dental service organization, multi-location dental practice group, and any entity that develops or markets practice-management software principally to them. The MSA as executed, however, provides in § 14.2: "Provider may assign this Agreement or any Order Form or SOW, in whole or in part, to any of its Affiliates or to any third party, without Client's consent, upon written notice to Client."

The MSA contains no competitor restriction and no consent requirement for Provider. The negotiated mutual-consent framework was not carried into the definitive document.

**Why it matters to Kimoul:** Provider could sell or transfer the Chairside business (or the Kimoul account) to a direct competitor of Kimoul—another DSO, a competing practice-management vendor, or a private-equity-backed dental platform—without Kimoul's approval. Kimoul's PHI, patient imaging, billing data and clinic operational information would transfer to that competitor. This is particularly acute given that Kimoul is itself in the process of being acquired by Ostrand (see Issue 3 below), and the post-closing entity may have different competitive dynamics.

**Recommended fix:** Amend MSA § 14.2 to require Client's prior written consent (not to be unreasonably withheld) for any assignment by Provider, and to add the "Client competitor" prohibition from Term Sheet § 8.3. At minimum, require consent for assignment to any entity that develops or markets dental practice-management software.

---

## 3. Change of Control of Client Triggers Material Breach and Fee Acceleration — Directly Implicated by the Ostrand Transaction

**Where:** MSA § 14.3 (p. 8); Amendment No. 1, Recital D (p. 1).

**The problem:** MSA § 14.3 provides: "A Change of Control of Client without the prior written consent of Provider shall constitute a material breach of this Agreement. Upon such a breach, Provider may, by written notice to Client, terminate this Agreement and all Order Forms and SOWs, and all Fees payable for the remainder of the Initial Term of each Order Form then in effect shall become immediately due and payable."

Amendment No. 1, Recital D, acknowledges that on September 1, 2026, Kimoul entered into a Membership Interest Purchase Agreement under which Ostrand Dental Holdings, LLC will acquire all of Kimoul's outstanding membership interests. The Amendment does not obtain Provider's consent to the Ostrand Transaction, does not modify or waive § 14.3, and does not address what happens to the agreement at closing.

A "Change of Control" is defined in MSA § 1.1 as any transaction by which a person other than an existing holder acquires more than 50% of voting equity. Ostrand's acquisition of all membership interests is squarely within that definition.

**Why it matters to Kimoul:** At the Ostrand closing, Provider will have the right to terminate the entire agreement and demand immediate payment of all remaining fees for the Initial Term (through March 1, 2029). Based on the amended fee schedule (Amendment § 4.4), that is approximately $967,200 × 2.4 years ≈ $2.3 million in accelerated fees, plus the loss of the platform at a time when Kimoul is integrating four new locations and completing data migration. Provider could use this as leverage to extract a consent fee or renegotiate terms. The Term Sheet contains no change-of-control provision at all—this was added in the MSA draft.

**Recommended fix:** Before the Ostrand closing, obtain Provider's written consent to the Change of Control (satisfying § 14.3) or amend § 14.3 to (a) eliminate the fee-acceleration remedy, (b) limit Provider's remedy to a reasonable termination right without acceleration, or (c) carve out acquisitions by strategic dental industry participants. Given that the Amendment already references the Ostrand Transaction in its recitals, Provider is on notice and the consent should be a condition to closing.

---

## 4. Amendment No. 1 Subjects Itself to New York Law and Forum, Creating a Split-Law Regime

**Where:** Amendment No. 1, §§ 6.1–6.2 (p. 3); MSA §§ 15.1–15.2 (p. 9).

**The problem:** The MSA specifies Delaware governing law and exclusive jurisdiction in New Castle County, Delaware (MSA §§ 15.1–15.2). Amendment No. 1, § 6.1 specifies New York governing law, and § 6.2 specifies exclusive jurisdiction in New York County, New York, for "any action or proceeding arising out of or relating to this Amendment." Because Amendments have the highest precedence under MSA § 1.4(a), disputes about the Additional Locations, Additional Users, or the fees for them would be governed by New York law in New York courts, while all other disputes (availability, security, data protection, the original 31 locations) remain in Delaware.

The Side Letter (§ 9.4) expressly states it is governed by MSA § 15 (Delaware), confirming the parties know how to avoid this problem.

**Why it matters to Kimoul:** This creates threshold jurisdictional and choice-of-law disputes in any litigation. A single incident (e.g., a data breach affecting both original and Additional Locations) could implicate both regimes. New York law may interpret certain provisions (indemnification, limitation of liability, consequential damages waivers) differently from Delaware law. It also increases Kimoul's litigation cost and complexity, as it would need counsel in two jurisdictions. There is no apparent commercial reason for the New York provision—both parties are Delaware entities with Delaware addresses.

**Recommended fix:** Amend Amendment No. 1, § 6 to delete the New York governing law and forum provisions and confirm that MSA § 15 applies. If Provider resists, at minimum add a savings clause providing that where a dispute implicates both the Amendment and the underlying MSA/Order Form, Delaware law and forum apply.

---

## 5. Subscription Fees Accrue from the Subscription Start Date for All Locations Regardless of Go-Live

**Where:** Order Form § 2.4 (p. 2); SOW § 6.2 (p. 3); Order Form § 5.4 (p. 3).

**The problem:** Order Form § 2.4 provides: "Subscription Fees accrue from the Subscription Start Date for all Covered Locations whatever the go-live date, except as provided in Section 5.4." The Subscription Start Date is March 2, 2026. But the SOW § 6.2 shows go-live occurring in waves from April 13, 2026 (Wave 0, one location) through August 24, 2026 (Wave 4B, four locations). Kimoul was paying the full $68,600/month for all 31 locations from March 2, 2026, even though only one location went live in April and the last four didn't go live until August.

The sole offset is the one-time Implementation Credit of $68,600 (Order Form § 5.4), equal to exactly one month of fees. This means Kimoul effectively paid for roughly five months of service (March–July) at locations that were not yet in production, with only one month credited back.

**Why it matters to Kimoul:** The net economic cost of the phased go-live is approximately 4 months × $68,600 = $274,400 in fees for locations not yet in production. For the Additional Locations under the Amendment, the same issue recurs: fees accrue from October 1, 2026, but go-live is targeted for November 2–30, 2026 (Amendment § 5.3), with no additional credit.

**Recommended fix:** This is a commercial point that is largely baked in, but going forward Kimoul should (a) negotiate a per-location fee start date tied to actual go-live for any future additions, and (b) ensure the Amendment's four Additional Locations receive a proportional credit for the October–November period before go-live. If Provider will not agree to a structural change, document the business rationale (enterprise tenant pricing, provisioning costs) so the client understands the trade-off.

---

## 6. Authorized User Definition Creates Excess-Use Risk for Dentist-Owned P.C. Locations

**Where:** MSA § 1.1 (definition of "Authorized User") (p. 1); Order Form § 4.1 (p. 1); Order Form § 4.3 (p. 2); MSA § 3.4 (p. 3).

**The problem:** Covered Locations 23–31 (nine New Jersey clinics) are operated by dentist-owned professional corporations (e.g., Cherry Hill Family Dentistry, P.C.), not by Kimoul or its subsidiaries. Order Form § 4.1 describes Authorized Users as "the dentists, hygienists, dental assistants, front-office staff, billing personnel and other personnel of Client and its Affiliates who are authorized by Client to use the Subscription Services at or in support of the Covered Locations." The P.C. staff are not "personnel of Client and its Affiliates"—they are employees of the P.C.s.

The MSA's broader definition (§ 1.1) covers "an individual whom Client or one of its Affiliates authorizes to access and use the Subscription Services." Under the order of precedence (MSA § 1.4(c)–(e)), the MSA definition prevails over the Order Form's narrower description. However, the ambiguity creates a risk that Provider could assert in an audit or excess-use dispute (MSA § 3.4) that P.C. staff are not properly authorized users, triggering retroactive excess-use fees "from the date the excess use began" (MSA § 3.4(b)).

**Why it matters to Kimoul:** If Provider successfully characterizes the nine P.C. locations' staff as unauthorized users, the excess-use fees would be calculated at $2,100/location/month (Order Form § 5.3) retroactively from the date those locations first logged in. For nine locations over, say, 12 months, that exposure is approximately $226,800. More importantly, it would constitute a breach of the Agreement (MSA § 3.4, final sentence), giving Provider termination rights.

**Recommended fix:** Amend Order Form § 4.1 to expressly include "personnel of the operating entities identified in Section 4.3, including dentist-owned professional corporations, who are authorized by Client in its capacity as management services provider" as Authorized Users. Alternatively, add a sentence confirming that use by staff at P.C.-operated Covered Locations is within the scope of the Order Form and does not constitute excess use.

---

## 7. Excess-Use Fees Are Calculated Retroactively from the Date Use Began

**Where:** MSA § 3.4(b) (p. 3).

**The problem:** MSA § 3.4(b) provides that if use exceeds the scope of an Order Form, "Client shall pay, within thirty (30) days of invoice, excess-use Fees for that use calculated at the rates in the applicable Order Form (or, if none are stated, at Provider's then-current list prices) from the date the excess use began." The fee runs from when the excess use started, not from when Provider notified Client or from the invoice date. Provider may discover the excess use at any time (it is not limited to the once-per-year certification in § 3.4), and the look-back period is unspecified.

**Why it matters to Kimoul:** Combined with Issue 6 (P.C. staff ambiguity), a single audit finding could generate a large retroactive invoice. Even for straightforward overages (e.g., a clinic adds two extra users without updating the Order Form), the fee runs from the date those users first logged in, which could be months earlier. The "then-current list prices" fallback (if no rate is stated in the Order Form) gives Provider pricing discretion for novel types of excess use.

**Recommended fix:** Amend MSA § 3.4(b) to provide that excess-use fees are calculated from the date of Provider's written notice to Client (or from the date of the certification request, if earlier), not from the date the excess use began. Add a cap on the look-back period (e.g., no more than 90 days). This is a standard market provision that protects the client from open-ended retroactive exposure.

---

## 8. Provider's Security Posture Lacks HITRUST Certification

**Where:** Vendor Security Questionnaire § 3.2 (p. 1); MSA § 7.4(e) (p. 5).

**The problem:** The questionnaire (dated December 12, 2025) confirms that Mibeir does not hold HITRUST CSF certification or ISO 27001. It relies solely on its SOC 2 Type II report. The MSA (§ 7.4(e)) requires only a SOC 2 Type II report, so this is not a contractual breach. However, for a platform hosting PHI and dental images for 35 clinics (and potentially more post-Ostrand), the absence of HITRUST—a certification specifically designed for healthcare information security—represents a gap in independent assurance.

**Why it matters to Kimoul:** If Kimoul (or its successor post-Ostrand) is subject to a state AG inquiry, payer audit, or patient class action following a security incident, the absence of HITRUST may be cited as evidence that Kimoul did not exercise reasonable diligence in vendor selection. The SOC 2 report is a good baseline but is not healthcare-specific. This is a reputational and regulatory risk rather than a contractual gap.

**Recommended fix:** Not a contractual fix, but Kimoul should (a) request a timeline for HITRUST certification from Provider and document the response, (b) ensure the annual audit right (MSA § 13.2) is exercised in the first year to verify that the SOC 2 report's scope actually covers all subprocessors listed in DPA Annex B, and (c) consider requiring HITRUST certification as a condition of any renewal term.

---

## 9. SOW Assumptions on Data Volume Create Cost-Escalation Risk

**Where:** SOW § 11(b)–(c) (p. 5).

**The problem:** The SOW fees ($412,000 fixed) are based on assumptions that (b) total image volume does not exceed 42 TB and (c) total patient records do not exceed 600,000 before de-duplication. Section 11 provides: "If any assumption proves materially inaccurate, either party may request a change order under Section 9." Out-of-scope work is billed at $195/hour (SOW § 8.6).

If the actual legacy data exceeds these thresholds—plausible given seven years of appointment history and full imaging at 31 locations—Provider can request additional fees. The "materially inaccurate" standard is not defined.

**Why it matters to Kimoul:** Data migration is the highest-risk phase of the implementation. If Provider profiles the data (SOW § 3.2) and finds, for example, 55 TB of images or 750,000 patient records, it could argue the assumption is "materially inaccurate" and request a change order adding tens of thousands of dollars. The fixed-fee structure that Kimoul negotiated (Term Sheet § 4.7) would erode.

**Recommended fix:** Before the Data Profiling Report is delivered (SOW § 5.2, Milestone M2), Kimoul's data owners should independently verify actual volumes against the assumptions. If volumes are close to the thresholds, negotiate a buffer (e.g., assumptions apply up to 110% of stated volume) or a fixed additional fee for overage, rather than hourly billing. Document the actual volumes in the Data Profiling Report acceptance to lock in the baseline.

---

## 10. NDA Term Expires Before the MSA Term, Creating a Potential Gap for Pre-Contract Information

**Where:** NDA § 8.1 (p. 3); MSA § 8.5 (p. 6).

**The problem:** The NDA has a 2-year term from October 27, 2025, expiring October 27, 2027. Post-termination confidentiality obligations run 3 years (NDA § 8.2), i.e., until October 27, 2030. The MSA's confidentiality obligations run 5 years post-termination (MSA § 8.5). MSA § 8.1 defines Confidential Information to include information disclosed "in connection with this Agreement, whether before or after the Effective Date."

Information shared during the evaluation phase (November 2025–March 2026) under the NDA—such as Kimoul's legacy system architecture, clinic financials, expansion plans, and Provider's product roadmaps—was disclosed "in connection with" the transaction that became the MSA. It should be covered by MSA § 8. However, if a dispute arises over whether particular pre-MSA information was disclosed "in connection with" the MSA (versus the broader NDA "Purpose"), the NDA's shorter 3-year tail (expiring 2030) could be argued to control instead of the MSA's 5-year tail.

**Why it matters to Kimoul:** Kimoul shared detailed information about its clinic operations, financials, legacy systems and expansion strategy during the evaluation. If the MSA terminates in 2029 (end of Initial Term), the MSA's 5-year tail would protect that information until 2034. But if Provider argues the NDA governs pre-MSA disclosures, protection ends in 2030—a 4-year gap. Given that the Ostrand Transaction will make Kimoul's strategic information even more sensitive, this gap matters.

**Recommended fix:** Low urgency, but at the next amendment opportunity (e.g., when addressing Issue 3 above), add a sentence to MSA § 8.1 confirming that all information disclosed under the NDA is expressly included in the definition of Confidential Information under the MSA and subject to MSA § 8.5's duration. Alternatively, have the parties execute a brief confirmatory letter to that effect.

---

## Summary Table

| # | Issue | Document(s) | Severity | Action Urgency |
|---|---|---|---|---|
| 1 | DPA caps Security Incident liability | DPA § 11.1; MSA § 10.3(b); Term Sheet § 7.8 | **Critical** | Immediate |
| 2 | Provider unilateral assignment right | MSA § 14.2; Term Sheet § 8.1 | **High** | Before Ostrand closing |
| 3 | Change of Control = breach + fee acceleration | MSA § 14.3; Amendment Recital D | **Critical** | Before Ostrand closing |
| 4 | Amendment governed by New York law | Amendment § 6; MSA § 15 | **High** | Next amendment cycle |
| 5 | Fees accrue before go-live | Order Form § 2.4; SOW § 6.2 | **Moderate** | Commercial awareness |
| 6 | Authorized User gap for P.C. staff | Order Form § 4.1; MSA § 1.1; MSA § 3.4 | **High** | Before next audit/certification |
| 7 | Retroactive excess-use fees | MSA § 3.4(b) | **Moderate** | Next amendment cycle |
| 8 | No HITRUST certification | Questionnaire § 3.2 | **Low** | Ongoing monitoring |
| 9 | Data volume assumptions | SOW § 11 | **Moderate** | Before M2 acceptance |
| 10 | NDA/MSA confidentiality gap | NDA § 8.1–8.2; MSA § 8.1, 8.5 | **Low** | Next amendment cycle |

---

**Note on the Ostrand Transaction:** Issues 2 and 3 are interrelated and time-sensitive. The Amendment's Recital D puts Provider on notice of the transaction, but the Amendment does not obtain consent or modify § 14.3. If the Ostrand closing occurs before these are addressed, Provider will hold a contractual right to terminate the entire agreement and accelerate approximately $2.3 million in fees. I recommend treating Provider's written consent to the Change of Control (and ideally a conforming amendment to §§ 14.2 and 14.3) as a condition to the Ostrand closing.